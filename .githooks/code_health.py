"""Enforce CodeScene Code Health on the exact Git index, including new files."""

import json
import os
from dataclasses import dataclass
from decimal import Decimal
from pathlib import Path
import subprocess
import sys


# Source extensions supported by the CodeScene CLI/MCP. Other languages are
# tracked separately in the campaign's verification matrix.
SUPPORTED_EXTENSIONS = frozenset("""
.c .cc .cpp .cxx .h .hh .hpp .hxx .ipp .cs .java .groovy .js .mjs .cjs .sj
.ts .mts .cts .jsx .tsx .vue .m .mm .scala .py .pyi .swift .go .dart .vb
.php .rs .rb .kt .kts .pl .pm .erl .hrl .ex .exs .clj .cljc .cljs .ps1
.psm1 .psd1 .tcl .cls .trigger .tgr .brs .bs .efx .emx
""".split())
OPTIMAL = Decimal("10.0")


@dataclass(frozen=True)
class Blob:
    path: str
    mode: str
    oid: str

    @property
    def scorable(self):
        return self.mode.startswith("100") and Path(self.path).suffix.lower() in SUPPORTED_EXTENSIONS

    def score(self):
        if not self.scorable:
            return None
        content = subprocess.check_output(["git", "cat-file", "blob", self.oid])
        result = subprocess.check_output(
            ["cs", "review", "--file-name", self.path, "--output-format", "json"],
            input=content,
        )
        score = json.loads(result, parse_float=Decimal, parse_int=Decimal)["score"]
        if score is not None:
            if not isinstance(score, Decimal) or not Decimal(1) <= score <= OPTIMAL:
                raise ValueError(f"Invalid Code Health score for {self.path}: {score!r}")
        return score


def staged_changes():
    diff = subprocess.check_output([
        "git", "diff", "--cached", "--raw", "-z", "--no-abbrev",
        "--find-renames", "--diff-filter=ACMRT",
    ])
    records = iter(diff.rstrip(b"\0").split(b"\0")) if diff else iter(())
    for header in records:
        old_mode, new_mode, old_oid, new_oid, status = header[1:].decode().split()
        old_path = os.fsdecode(next(records))
        new_path = os.fsdecode(next(records)) if status.startswith(("R", "C")) else old_path
        if status.startswith("C"):
            old_mode = "000000"  # A copy is a new file, even when Git detects its source.
        before = Blob(old_path, old_mode, old_oid)
        after = Blob(new_path, new_mode, new_oid)
        yield before, after


def check_change(before, after):
    score = after.score()
    if score is None:
        print(f"CodeScene: {after.path} has no scorable code.")
        return True
    baseline = before.score()
    required = OPTIMAL if baseline is None else baseline
    passed = score >= required
    verdict = "PASS" if passed else "FAIL"
    origin = "new scorable code" if baseline is None else f"was {baseline}"
    print(f"CodeScene {verdict}: {after.path}: {score} ({origin}, required >= {required})")
    return passed


def check_staged():
    changes = [(before, after) for before, after in staged_changes() if after.scorable]
    if not changes:
        print("CodeScene: no staged scorable source files.")
        return True
    results = [check_change(before, after) for before, after in changes]
    delta = subprocess.run(["cs", "delta", "--git-hook", "--staged"], check=False)
    return all(results) and delta.returncode == 0


def main():
    os.environ.setdefault("CS_DISABLE_VERSION_CHECK", "1")
    try:
        return 0 if check_staged() else 1
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError) as error:
        print(f"CodeScene check failed: {error}. Check 'cs version' and authentication.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
