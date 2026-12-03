#!/usr/bin/env python3
"""Check that every list item in instruction files starts with a label.

Labels: [fence], [goal], or [route, delete when: <condition>], placed right
after the list marker. Nested items need their own label.
Usage: check_labels.py FILE [FILE ...]   (exit 1 on any problem)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from labels import items, route_condition  # noqa: E402


def check_text(text, name="<text>"):
    problems = []
    for it in items(text):
        where = f"{name}:{it['start'] + 1}"
        if it["kind"] is None:
            problems.append(f"{where}: no label at start of item: {it['first_line'].strip()[:80]}")
        elif it["kind"] == "route" and not route_condition(it["args"]):
            problems.append(f"{where}: route without 'delete when:' condition")
    return problems


def check(path):
    with open(path, encoding="utf-8", newline="") as f:
        return check_text(f.read(), str(path))


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    problems = [p for f in argv for p in check(f)]
    for p in problems:
        print(p)
    print(f"{len(argv)} file(s), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
