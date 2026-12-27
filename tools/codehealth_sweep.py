#!/usr/bin/env python3
"""Measure a committed tree with bounded CodeScene CLI concurrency and checkpoints."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from codehealth_inventory import git, inventory, rule_fingerprint


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD", help="Committed tree to measure")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, choices=range(1, 9), default=4)
    parser.add_argument("--resume", action="store_true", help="Retry pending/error rows of the same sweep")
    return parser.parse_args()


def identity(revision, root):
    scope_path = Path(__file__).with_name("codehealth_inventory.py")
    version = subprocess.check_output(["cs", "version"], text=True).strip()
    return dict(revision=revision, analyzer=version, rules=rule_fingerprint(root),
                scope_sha256=hashlib.sha256(scope_path.read_bytes()).hexdigest())


def open_sweep(output, metadata, resume):
    if output.exists():
        if not resume:
            raise ValueError(f"{output} already exists. Use --resume for that revision or a fresh output path.")
        snapshot = json.loads(output.read_text(encoding="utf-8"))
        if snapshot["identity"] != metadata:
            raise ValueError("Existing checkpoint has a different revision, analyzer, rules or scope.")
        return snapshot
    return dict(identity=metadata, started_at=datetime.now(timezone.utc).isoformat(),
                complete=False, files=inventory(metadata["revision"]))


def save(output, snapshot):
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(output.name + ".tmp")
    temporary.write_text(json.dumps(snapshot, indent=2, ensure_ascii=True, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(output)


def measure(revision, entry):
    try:
        result = subprocess.run(["cs", "review", f"{revision}:{entry['path']}", "--output-format", "json"],
                                capture_output=True, check=True, timeout=180)
        review = json.loads(result.stdout)
        score = review["score"]
        if score is None:
            return dict(status="no-scorable-code", score=None)
        if not isinstance(score, (int, float)) or not 1 <= score <= 10:
            raise ValueError(f"Invalid score: {score!r}")
        findings = [finding["category"] for finding in review.get("review", [])]
        return dict(status="scored", score=score, findings=findings)
    except (subprocess.SubprocessError, OSError, ValueError, KeyError) as error:
        diagnostic = getattr(error, "stderr", None)
        return dict(status="error", score=None, error=os.fsdecode(diagnostic).strip() if diagnostic else str(error))


def measure_batch(snapshot, output, workers):
    revision = snapshot["identity"]["revision"]
    pending = [entry for entry in snapshot["files"] if entry["status"] in ("pending", "error")]
    print(f"Measuring {len(pending)} source files with {workers} concurrent workers.", flush=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(measure, revision, entry): entry for entry in pending}
        for index, future in enumerate(as_completed(futures), start=1):
            entry = futures[future]
            entry.pop("error", None)
            entry.update(future.result())
            if index % 25 == 0 or index == len(pending):
                save(output, snapshot)
                print(f"{index}/{len(pending)} measured", flush=True)


def finalize(snapshot, output):
    unresolved = [entry for entry in snapshot["files"] if entry["status"] in ("pending", "error")]
    snapshot["complete"] = not unresolved
    snapshot["finished_at"] = datetime.now(timezone.utc).isoformat()
    save(output, snapshot)
    print(f"Inventory: {len(snapshot['files'])} paths; {len(unresolved)} unresolved; output: {output}", flush=True)
    return 1 if unresolved else 0


def main():
    args = arguments()
    output = args.output.resolve()
    os.environ.setdefault("CS_DISABLE_VERSION_CHECK", "1")
    root = git("rev-parse", "--show-toplevel").decode().strip()
    os.chdir(root)
    revision = git("rev-parse", "--verify", f"{args.revision}^{{commit}}").decode().strip()
    snapshot = open_sweep(output, identity(revision, root), args.resume)
    if snapshot["complete"]:
        print(f"Completed snapshot retained: {output}")
        return 0
    snapshot["workers"] = args.workers
    save(output, snapshot)
    measure_batch(snapshot, output, args.workers)
    return finalize(snapshot, output)


if __name__ == "__main__":
    sys.exit(main())
