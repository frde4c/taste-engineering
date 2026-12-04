#!/usr/bin/env python3
"""Check that frozen eval sets have not drifted.

A frozen set (docs/measurements/frozen/*.json) names every eval file with its
sha256 at the time it was frozen. The next frontier model is compared on the
same cases and the same judge, so an edit to a frozen file would break the
comparison. Adding new cases is fine; to change a frozen case, freeze a new set.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "plugins/taste-engineering/evals"


def drift(manifest):
    bad = []
    for rel, digest in manifest["files"].items():
        p = EVALS / rel
        if not p.is_file():
            bad.append(f"missing: {rel}")
        elif hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            bad.append(f"changed: {rel}")
    return bad


def main():
    bad = 0
    for m in sorted((ROOT / "docs/measurements/frozen").glob("*.json")):
        problems = drift(json.loads(m.read_text(encoding="utf-8")))
        for p in problems:
            print(f"{m.name}: {p}")
        bad += len(problems)
    print(f"frozen eval sets: {bad} drift(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
