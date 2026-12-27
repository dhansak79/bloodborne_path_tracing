#!/usr/bin/env python3
"""Generate the campaign dashboard and ordered debt queue from a scored snapshot."""

import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import statistics

from codehealth_inventory import git


BANDS = ("Red", "Yellow", "Green", "Optimal")
SCOPES = ("maintained", "upstream", "generated", "non-code")
MEASUREMENT_STATUSES = ("scored", "no-scorable-code", "error", "pending", "unsupported", "generated", "non-code")


def band(score):
    if score < 4:
        return "Red"
    if score < 9:
        return "Yellow"
    if score < 10:
        return "Green"
    return "Optimal"


def area(path):
    parts = path.split("/")
    if path.startswith("gpu/shadps4/video_core/"):
        return "/".join(parts[:min(4, len(parts) - 1)])
    if path.startswith(("gpu/shadps4/", "gpu/third_party/")):
        return "/".join(parts[:3])
    if path.startswith("gpu/"):
        return "/".join(parts[:2])
    return parts[0] if len(parts) > 1 else "root"


def churn(revision):
    initial = git("rev-list", "--max-parents=0", revision).decode().strip()
    history = git("-c", "core.quotePath=false", "log", "--format=", "--name-only", "--no-renames",
                  "--diff-filter=ACMRT", f"{initial}..{revision}").decode().splitlines()
    return Counter(path for path in history if path)


def queue(entries, changes):
    debt = [entry for entry in entries if entry["status"] == "scored" and entry["score"] < 10]
    return sorted(debt, key=lambda entry: (SCOPES.index(entry["scope"]), BANDS.index(band(entry["score"])),
                                          -changes[entry["path"]], entry["score"], entry["path"]))


def write_queue(output, debt, changes):
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["rank", "scope", "band", "score", "changes_since_import", "path", "findings"])
        for index, entry in enumerate(debt, start=1):
            writer.writerow([index, entry["scope"], band(entry["score"]), entry["score"], changes[entry["path"]],
                             entry["path"], "; ".join(entry.get("findings", []))])


def table_row(label, entries):
    scores = [entry["score"] for entry in entries if entry["status"] == "scored"]
    counts = Counter(band(score) for score in scores)
    statuses = Counter(entry["status"] for entry in entries)
    eligible = sum(statuses[status] for status in ("scored", "no-scorable-code", "error", "pending"))
    coverage = f"{len(scores)}/{eligible}" if eligible else "—"
    mean = f"{statistics.mean(scores):.3f}" if scores else "—"
    minimum = f"{min(scores):.3f}" if scores else "—"
    optimal_percent = f"{100 * counts['Optimal'] / len(scores):.1f}%" if scores else "—"
    return [label, len(entries), coverage, statuses["no-scorable-code"], statuses["error"] + statuses["pending"],
            statuses["unsupported"], *(counts[b] for b in BANDS), optimal_percent, mean, minimum]


def markdown_table(headers, rows):
    return ["| " + " | ".join(map(str, row)) + " |" for row in (headers, ["---"] * len(headers), *rows)]


def priority_rows(debt, changes):
    return [[f"[{entry['path']}](../../{entry['path']})", entry["score"], changes[entry["path"]],
             ", ".join(entry.get("findings", []))] for entry in debt[:25]]


def snapshot_time(snapshot):
    if "finished_at" in snapshot:
        return f"Completed `{snapshot['finished_at']}`."
    return f"In progress since `{snapshot['started_at']}`."


def dashboard(snapshot, debt, changes):
    entries = snapshot["files"]
    scopes = defaultdict(list)
    areas = defaultdict(list)
    for entry in entries:
        scopes[entry["scope"]].append(entry)
        if entry["scope"] == "maintained":
            areas[area(entry["path"])].append(entry)
    headers = ["Scope / area", "Paths", "Scored / eligible", "No scorable code", "Unresolved", "Unsupported",
               *BANDS, "Optimal %", "Mean", "Minimum"]
    maintained_debt = [entry for entry in debt if entry["scope"] == "maintained"]
    priorities = priority_rows(maintained_debt, changes)
    identity = snapshot["identity"]
    return [
        "# Code Health snapshot", "",
        f"Source revision `{identity['revision']}`. {snapshot_time(snapshot)}", "",
        f"Analyzer `{identity['analyzer'].splitlines()[0]}`. Rules `{identity['rules']}`.", "",
        f"Sweep complete **{snapshot['complete']}**. The full per-path status, provenance and score are in the JSON snapshot.", "",
        "## Repository scope", "",
        *markdown_table(headers, [table_row(scope, scopes[scope]) for scope in SCOPES] + [table_row("All", entries)]), "",
        "Eligible means supported source paths selected for analysis. All eligible paths have been analysed when unresolved is zero. No-scorable-code is an explicit analyzer result, with no numeric score. Optimal percentage uses files with numeric scores. Generated outputs and unsupported languages have separate dispositions.", "",
        "## Maintained subsystems", "",
        *markdown_table(headers, [table_row(name, rows) for name, rows in sorted(areas.items())]), "",
        "## First 25 ranked maintained debt files", "",
        "Order is severity band, then change count since the initial import (descending), raw Code Health (ascending) and path. The complete queue includes upstream debt after maintained debt. Select tasks using behavioral evidence and the campaign risk tracks as well.", "",
        *markdown_table(["Path", "Code Health", "Changes", "Review categories"], priorities), "",
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--markdown", type=Path, required=True)
    parser.add_argument("--queue", type=Path, required=True)
    args = parser.parse_args()
    snapshot = json.loads(args.snapshot.read_text(encoding="utf-8"))
    counts = churn(snapshot["identity"]["revision"])
    debt = queue(snapshot["files"], counts)
    args.markdown.write_text("\n".join(dashboard(snapshot, debt, counts)), encoding="utf-8")
    write_queue(args.queue, debt, counts)


if __name__ == "__main__":
    main()
