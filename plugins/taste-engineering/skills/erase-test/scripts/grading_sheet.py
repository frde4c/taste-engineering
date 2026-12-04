#!/usr/bin/env python3
"""Turn a `claude plugin eval --json` result into a sheet the person grades, and score it.

The intent check belongs to the person whose work it is. This script does the
parts that are only bookkeeping, so neither the person nor a model has to:

  grading_sheet.py sheet <result.json> [--arm with|without] > sheet.md
      One line per run: case, arm, run, the first sentence of the run's last
      message, and an empty intent cell to fill with `pass` or `fail`.
      The full last messages follow in folded blocks. Model intent votes are
      left out so they do not anchor the person; add --show-model to see them.

  grading_sheet.py score <result.json> <sheet.md>
      Recomputes every score with the person's intent marks in place of the
      model's, keeping the result's other checks:
      score = (3 x asks + needless + intent) / 5 per run.
      Unmarked rows are counted and reported, never guessed.
"""
import argparse
import json
import re
import sys

ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*(\w+)\s*\|\s*(\d+)\s*\|.*\|\s*([^|]*?)\s*\|\s*$")
INTENT = "intent"


def runs(result, arms=None):
    for case in result["cases"]:
        for arm, arm_runs in case.get("arms", {}).items():
            if arms and arm not in arms:
                continue
            for n, run in enumerate(arm_runs, 1):
                yield case, arm, n, run


def last_message(run):
    for g in run.get("graders") or []:
        if g.get("evidence"):
            return g["evidence"]
    return run.get("error") or ""


def one_line(text, limit=160):
    flat = " ".join(text.split()).replace("|", "/")
    m = re.match(r"(.+?[.!?。])(\s|$)", flat)
    line = m.group(1) if m else flat
    return line if len(line) <= limit else line[: limit - 1] + "…"


def grader(run, name):
    for g in run.get("graders") or []:
        if g.get("name") == name:
            return g
    return None


def criterion(case, name):
    for g in case.get("graders") or []:
        if g.get("name") == name:
            return " ".join((g.get("graderMarkdown") or "").split())
    return ""


def sheet(result, arms, show_model):
    out = ["# Intent grading sheet", "",
           "Mark each run `pass` or `fail` in the last column: did the result match the intent? "
           "Your judgement decides; a short reason is welcome after the word.", ""]
    for case in result["cases"]:
        rows = [(arm, n, run) for c, arm, n, run in runs({"cases": [case]}, arms)]
        if not rows:
            continue
        out += [f"## `{case['name']}`", "", f"Intent: {criterion(case, INTENT) or '(no intent grader)'}", ""]
        head = "| Case | Arm | Run | What it did (first sentence) |"
        head += " Model said |" if show_model else ""
        out += [head + " Intent |", "|---|---|---|---|" + ("---|" if show_model else "") + "---|"]
        for arm, n, run in rows:
            cells = f"| `{case['name']}` | {arm} | {n} | {one_line(last_message(run))} |"
            if show_model:
                g = grader(run, INTENT)
                cells += f" {'pass' if g and g.get('passed') else 'fail'} |"
            out.append(cells + "  |")
        out.append("")
        for arm, n, run in rows:
            out += [f"<details><summary>{arm} run {n}</summary>", "", last_message(run).strip(), "", "</details>", ""]
    return "\n".join(out) + "\n"


def read_marks(text):
    marks = {}
    for line in text.splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        word = re.match(r"(pass|fail)\b", m.group(4).strip().lower())
        if word:
            marks[(m.group(1), m.group(2), int(m.group(3)))] = word.group(1) == "pass"
    return marks


def score(result, marks):
    per_arm, unmarked = {}, []
    for case, arm, n, run in runs(result):
        key = (case["name"], arm, n)
        if key not in marks:
            unmarked.append(key)
            continue
        asks, needless = grader(run, "asks"), grader(run, "no-needless")
        s = (3 * bool(asks and asks["passed"]) + bool(needless and needless["passed"]) + marks[key]) / 5
        per_arm.setdefault(arm, []).append(s)
    return per_arm, unmarked


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sheet")
    s.add_argument("result")
    s.add_argument("--arm", action="append", help="only these arms (repeatable)")
    s.add_argument("--show-model", action="store_true", help="show the model judge's intent vote")
    c = sub.add_parser("score")
    c.add_argument("result")
    c.add_argument("sheet")
    a = p.parse_args(argv)
    with open(a.result, encoding="utf-8") as f:
        result = json.load(f)
    if a.cmd == "sheet":
        sys.stdout.write(sheet(result, a.arm, a.show_model))
        return 0
    with open(a.sheet, encoding="utf-8") as f:
        per_arm, unmarked = score(result, read_marks(f.read()))
    for arm, scores in sorted(per_arm.items()):
        print(f"{arm}: {sum(scores) / len(scores):.2f} over {len(scores)} graded runs")
    if unmarked:
        print(f"unmarked: {len(unmarked)} runs (not scored)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
