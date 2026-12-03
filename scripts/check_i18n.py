#!/usr/bin/env python3
"""Check that every README translation has the same structure as README.md.

The structure is a sequence of blocks outside code: headings with their depth,
list items with their nesting depth, table rows with their cell count, and code
blocks with their language. Link targets, and the bodies of shell and config
code blocks (bash, sh, json, yaml), must be identical since they are not
translated; prose code blocks such as prompt examples may be translated.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["README.md", "README.ko.md", "README.ja.md", "README.zh-CN.md", "README.zh-TW.md"]
FENCE_RE = re.compile(r"^(`{3,}|~{3,})(.*)$")
LINK_RE = re.compile(r"\]\(([^)\s]+)\)|<(https?://[^>]+)>")


def structure(text):
    blocks, links = [], []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        m = FENCE_RE.match(line.strip())
        if m:
            fence, lang = m.group(1), m.group(2).strip()
            body = []
            i += 1
            while i < len(lines) and not re.fullmatch(re.escape(fence[0]) + "{%d,}" % len(fence), lines[i].strip()):
                body.append(lines[i])
                i += 1
            keep = lang in {"bash", "sh", "shell", "json", "yaml", "toml"}
            blocks.append(("code", lang, "\n".join(body) if keep else None))
            i += 1
            continue
        h = re.match(r"^(#{1,6}) ", line)
        li = re.match(r"^(\s*)(?:[-*+]|\d+[.)]) ", line)
        if h:
            blocks.append(("heading", len(h.group(1))))
        elif li:
            blocks.append(("item", len(li.group(1).replace("\t", "    ")) // 2))
        elif line.startswith("|"):
            blocks.append(("row", line.count("|")))
        links += [a or b for a, b in LINK_RE.findall(line)]
        i += 1
    return blocks, links


def describe(block):
    return block[0] if block[0] != "code" else f"code block ({block[1] or 'no lang'})"


def compare(base, other):
    (bb, bl), (ob, ol) = base, other
    for n, (a, b) in enumerate(zip(bb, ob)):
        if a != b:
            return f"block {n + 1}: {describe(b)} {b[1:2]} where README.md has {describe(a)} {a[1:2]}" \
                if a[0] != "code" or b[0] != "code" else f"block {n + 1}: code block differs from README.md"
    if len(bb) != len(ob):
        return f"{len(ob)} blocks where README.md has {len(bb)}"
    if bl != ol:
        diff = sorted(set(bl) ^ set(ol)) or ["(order)"]
        return f"links differ from README.md: {diff[:3]}"
    return None


def main():
    base = structure((ROOT / FILES[0]).read_text(encoding="utf-8"))
    bad = 0
    for name in FILES[1:]:
        path = ROOT / name
        if not path.exists():
            print(f"missing: {name}")
            bad += 1
            continue
        problem = compare(base, structure(path.read_text(encoding="utf-8")))
        if problem:
            print(f"{name}: {problem}")
            bad += 1
    print(f"{len(FILES)} READMEs, {bad} mismatch(es)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
