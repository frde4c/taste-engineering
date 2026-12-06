#!/usr/bin/env python3
"""Build, or check, the plugin folder submitted to Anthropic's plugin directory.

The directory accepts only Markdown, text, JSON, YAML and images from an
organization that is not Verified, so it cannot take `evals/` (fixture code,
scaffold scripts) or `erase-test` (its Python scripts). `directory/taste-engineering/`
is therefore a copy of the main plugin with the four skills that are plain
Markdown, the license and the icon. Its README is written by hand and is not
touched here.

    python scripts/build_directory.py          # rewrite the generated files
    python scripts/build_directory.py --check  # exit 1 if they are out of date
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "plugins" / "taste-engineering"
OUT = ROOT / "directory" / "taste-engineering"
SKILLS = ("taste-forks", "fence", "goal-brief", "ledger")
DESCRIPTION = (
    "Ask for taste. Draw the fence. Hand over the rest. Skills for delegating to coding agents: "
    "record your taste, draw fences, agree before a goal runs, and keep a ledger."
)


def manifest():
    src = json.loads((SRC / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    out = {k: src[k] for k in ("name", "version")}
    out["description"] = DESCRIPTION
    for k in ("author", "homepage", "repository", "license", "keywords"):
        out[k] = src[k]
    out["keywords"] = [k for k in src["keywords"] if k != "evals"]
    out["icon"] = "./.claude-plugin/icon.png"
    return (json.dumps(out, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def wanted():
    """Every generated file: its path below OUT and its bytes."""
    files = {
        ".claude-plugin/plugin.json": manifest(),
        ".claude-plugin/icon.png": (SRC / "assets" / "icon.png").read_bytes(),
        "LICENSE": (ROOT / "LICENSE").read_bytes(),
    }
    for s in SKILLS:
        files[f"skills/{s}/SKILL.md"] = (SRC / "skills" / s / "SKILL.md").read_bytes()
    return files


HAND_WRITTEN = {"README.md"}


def problems():
    want = wanted()
    found = []
    for rel, data in want.items():
        p = OUT / rel
        if not p.is_file():
            found.append(f"missing: {rel}")
        elif p.read_bytes() != data:
            found.append(f"out of date: {rel}")
    if not (OUT / "README.md").is_file():
        found.append("missing: README.md (hand-written)")
    if OUT.is_dir():
        for p in sorted(OUT.rglob("*")):
            rel = p.relative_to(OUT).as_posix()
            if p.is_file() and rel not in want and rel not in HAND_WRITTEN:
                found.append(f"not generated: {rel}")
    return found


def build():
    for rel, data in wanted().items():
        p = OUT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)


def main(argv):
    if "--check" not in argv:
        build()
    found = problems()
    for f in found:
        print(f)
    print(f"directory/taste-engineering: {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
