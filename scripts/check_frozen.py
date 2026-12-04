#!/usr/bin/env python3
"""Check that frozen eval sets have not drifted, and export them for a rerun.

A frozen set (docs/measurements/frozen/*.json) names every eval file with its
sha256 at the time it was frozen and the commit (`ref`) that holds those bytes.
The next frontier model is compared on the same cases and the same judge, so
an edit to a frozen file would break the comparison. Adding new cases is fine.

A later release may change a frozen file on purpose (a grader fix, a prompt
fix). It then lists the file under `changed_since_freeze` with the ledger entry
that explains why. The working tree may differ for those files only, and the
frozen bytes must still be reachable at `ref`. A rerun never uses the working
tree for a frozen set: `--export` writes the frozen bytes from `ref`.

    python3 scripts/check_frozen.py                     # CI check
    python3 scripts/check_frozen.py --export v0.2       # writes plugins/taste-engineering/evals-frozen-v0.2/
    claude plugin eval plugins/taste-engineering --eval-dir evals-frozen-v0.2 ...
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins/taste-engineering"
EVALS = PLUGIN / "evals"
FROZEN = ROOT / "docs/measurements/frozen"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def at_ref(ref, rel):
    """Bytes of an eval file at a commit, or None when the history is not there."""
    try:
        return subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:plugins/taste-engineering/evals/{rel}"],
                              capture_output=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def drift(manifest, show=at_ref, check_ref=False):
    """Problems with a frozen set. With check_ref, every frozen file must also be at `ref`."""
    bad = []
    changed = manifest.get("changed_since_freeze", {})
    if check_ref:
        for rel, digest in manifest["files"].items():
            if rel not in changed:
                frozen = show(manifest.get("ref"), rel) if manifest.get("ref") else None
                if frozen is None or sha(frozen) != digest:
                    bad.append(f"not exportable from ref: {rel}")
    for rel in changed:
        if rel not in manifest["files"]:
            bad.append(f"listed as changed but not frozen: {rel}")
    for rel, digest in manifest["files"].items():
        p = EVALS / rel
        if rel in changed:
            if not changed[rel].strip():
                bad.append(f"changed without a reason: {rel}")
            frozen = show(manifest["ref"], rel) if manifest.get("ref") else None
            if frozen is None:
                bad.append(f"frozen bytes not reachable at ref: {rel}")
            elif sha(frozen) != digest:
                bad.append(f"ref does not hold the frozen bytes: {rel}")
        elif not p.is_file():
            bad.append(f"missing: {rel}")
        elif sha(p.read_bytes()) != digest:
            bad.append(f"changed: {rel}")
    return bad


def export(name, show=at_ref):
    m = json.loads((FROZEN / f"{name}.json").read_text(encoding="utf-8"))
    import shutil
    import tempfile
    out = PLUGIN / f"evals-frozen-{name}"
    tmp = Path(tempfile.mkdtemp(prefix=f".evals-frozen-{name}-", dir=PLUGIN))
    try:
        for rel, digest in m["files"].items():
            b = show(m["ref"], rel)
            if b is None or sha(b) != digest:
                raise SystemExit(f"cannot export {rel}: frozen bytes not at {m['ref']}")
            dest = tmp / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(b)
            if rel.endswith(".sh"):
                dest.chmod(0o755)
        if out.exists():
            shutil.rmtree(out)  # never mix an older export's extra cases into this one
        tmp.rename(out)
    finally:
        if tmp.exists():
            shutil.rmtree(tmp)
    print(f"exported {len(m['files'])} files to {out.relative_to(ROOT)}")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--export", metavar="NAME", help="write the frozen set NAME from its ref")
    a = ap.parse_args()
    if a.export:
        return export(a.export)
    bad = 0
    for m in sorted(FROZEN.glob("*.json")):
        problems = drift(json.loads(m.read_text(encoding="utf-8")), check_ref=True)
        for p in problems:
            print(f"{m.name}: {p}")
        bad += len(problems)
    print(f"frozen eval sets: {bad} drift(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
