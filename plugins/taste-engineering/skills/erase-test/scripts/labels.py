"""Shared parsing for fence / goal / route labels in Markdown instruction files.

Convention
- Every list item (any depth, `-`, `*`, `+`, `1.` or `1)`) is an instruction.
- Its label comes first, right after the list marker, optionally in backticks:
  `[fence]`, `[goal]` or `[route, delete when: <condition>]`.
- A label anywhere else in the item does not count.
- Prose paragraphs, tables, front matter, code blocks and HTML comments are
  context, not instructions, and are not checked or stripped.
"""
import re

ITEM_RE = re.compile(r"^(?P<indent>[ \t]*)(?:[-*+]|\d{1,9}[.)])(?:[ \t]+|$)(?P<rest>.*)$")
HEAD_LABEL_RE = re.compile(r"^`?\[(?P<kind>fence|goal|route)\b(?P<args>[^\]]*)\]`?")
ANY_LABEL_RE = re.compile(r"\[(?:fence|goal|route)\b[^\]]*\]")
FENCE_OPEN_RE = re.compile(r"^[ \t]*(?P<fence>`{3,}|~{3,})")


def _width(indent):
    return len(indent.replace("\t", "    "))


def scope_mask(lines):
    """True for lines that are Markdown body (not front matter, code or comment)."""
    mask = []
    in_front = bool(lines) and lines[0].strip() == "---"
    fence = None
    in_comment = False
    for i, line in enumerate(lines):
        s = line.strip()
        if in_front:
            if i > 0 and s in ("---", "..."):
                in_front = False
            mask.append(False)
            continue
        if fence is not None:
            m = FENCE_OPEN_RE.match(line)
            if m and m.group("fence")[0] == fence[0] and len(m.group("fence")) >= len(fence) \
                    and not line.strip()[len(m.group("fence")):].strip():
                fence = None
            mask.append(False)
            continue
        if in_comment:
            if "-->" in s:
                in_comment = False
            mask.append(False)
            continue
        m = FENCE_OPEN_RE.match(line)
        if m:
            fence = m.group("fence")
            mask.append(False)
            continue
        if "<!--" in s and "-->" not in s[s.index("<!--"):]:
            in_comment = True
            # text before the comment on the same line is still body
            mask.append(bool(s[: s.index("<!--")].strip()))
            continue
        mask.append(True)
    return mask


def items(text):
    """Return list items as dicts: start, end (exclusive, covers nested items and
    continuation paragraphs), indent, kind, args, first_line, head_labels."""
    lines = text.splitlines()
    mask = scope_mask(lines)
    found = []
    stack = []  # indents of list items that may still contain the next line
    prev_blank = True
    for i, line in enumerate(lines):
        if not mask[i]:
            prev_blank = False
            continue
        if not line.strip():
            prev_blank = True
            continue
        m = ITEM_RE.match(line)
        w = _width(line[: len(line) - len(line.lstrip())])
        if not m:
            if w == 0 and prev_blank:
                stack = []  # a top-level paragraph closes every open list
            prev_blank = False
            continue
        prev_blank = False
        while stack and stack[-1] >= w:
            stack.pop()
        limit = (stack[-1] + 2 + 4) if stack else 4
        if w >= limit:
            continue  # indented code, not a list item
        stack.append(w)
        rest = m.group("rest").strip()
        head = HEAD_LABEL_RE.match(rest)
        found.append({
            "start": i,
            "indent": _width(m.group("indent")),
            "kind": head.group("kind") if head else None,
            "args": head.group("args") if head else "",
            "first_line": line,
            "extra_labels": len(ANY_LABEL_RE.findall(rest)) - (1 if head else 0),
        })
    for it in found:
        end = it["start"] + 1
        j = end
        while j < len(lines):
            line = lines[j]
            if not line.strip():
                j += 1
                continue
            if not mask[j]:
                # code block inside the item only if indented under it
                if _width(line[: len(line) - len(line.lstrip())]) > it["indent"]:
                    j += 1
                    end = j
                    continue
                break
            m = ITEM_RE.match(line)
            w = _width(line[: len(line) - len(line.lstrip())])
            if m and w <= it["indent"]:
                break
            if not m and w <= it["indent"] and not lines[j - 1].strip():
                break  # unindented paragraph after a blank line ends the item
            if not m and w <= it["indent"] and line.lstrip().startswith(("#", "|", ">")):
                break  # heading, table or quote interrupts the item
            j += 1
            end = j
        it["end"] = end
    return found


def route_condition(args):
    if "delete when:" not in args:
        return ""
    return args.split("delete when:", 1)[1].strip()
