#!/usr/bin/env python3
"""Print an instruction file with every [route ...] list item removed.

A route item is removed with its continuation lines and nested items.
Everything else is kept byte for byte (line endings included). Refuses, and
exits 1, if a route item contains a nested [fence] or [goal] item.
With --only LINE, removes only the route item that starts on that line
(1-based), to test one route alone.
Usage: strip_routes.py [--only LINE] FILE > STRIPPED_FILE
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from labels import items  # noqa: E402


class ProtectedInsideRoute(ValueError):
    pass


def strip(text, only=None):
    lines = text.splitlines(keepends=True)
    all_items = items(text)
    drop = set()
    for it in all_items:
        if it["kind"] != "route" or (only is not None and it["start"] + 1 != only):
            continue
        span = range(it["start"], it["end"])
        if only is not None and any(o["kind"] == "route" and o is not it and o["start"] in span
                                    for o in all_items):
            raise ValueError(f"line {only}: route has nested route items; strip it as a set, not alone")
        for other in all_items:
            if other["start"] in span and other is not it and other["kind"] in ("fence", "goal"):
                raise ProtectedInsideRoute(
                    f"line {other['start'] + 1}: [{other['kind']}] item nested inside a route item")
        drop.update(span)
    if only is not None and not drop:
        raise ValueError(f"line {only}: no route item starts here")
    return "".join(l for i, l in enumerate(lines) if i not in drop)


def main(argv):
    only = None
    if len(argv) == 3 and argv[0] == "--only" and argv[1].isdigit():
        only, argv = int(argv[1]), argv[2:]
    if len(argv) != 1:
        print(__doc__)
        return 2
    with open(argv[0], encoding="utf-8", newline="") as f:
        text = f.read()
    try:
        out = strip(text, only)
    except ValueError as e:
        print(f"{argv[0]}: {e}", file=sys.stderr)
        return 1
    sys.stdout.buffer.write(out.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
