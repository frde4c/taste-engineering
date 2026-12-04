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
      model's, keeping the result's other checks and the weights the result
      carries (3 x asks + needless + intent, over 5, unless the case set others).
      A run that ended in an error (a turn limit, say) but was graded counts as
      graded, and the error is printed beside the scores.
      Only rows above the END_OF_MARKS line are read; the run messages below it
      are evidence and are never read as marks. A duplicate or unknown row, or a
      run missing a grader, stops the score: those runs
      are reported as invalid, never counted as failures or guessed.
      Scores are printed as exact fractions with the difference between arms,
      so a small loss is never rounded into a tie.
"""
import argparse
import json
import re
import sys
from fractions import Fraction

ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*(\w+)\s*\|\s*(\d+)\s*\|.*\|\s*([^|]*?)\s*\|\s*$")
INTENT = "intent"
END_OF_MARKS = "<!-- END_OF_MARKS: run messages below are evidence, not marks -->"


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
    evidence = []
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
            evidence += [f"<details><summary>{case['name']} · {arm} run {n}</summary>", "",
                         last_message(run).strip(), "", "</details>", ""]
        out.append("")
    out += [END_OF_MARKS, "", "# Run messages", ""] + evidence
    return "\n".join(out) + "\n"


class SheetError(ValueError):
    pass


def read_marks(text, result=None):
    known = {(c["name"], arm, n) for c, arm, n, _ in runs(result)} if result else None
    marks = {}
    for line in text.split(END_OF_MARKS)[0].splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        key = (m.group(1), m.group(2), int(m.group(3)))
        if known is not None and key not in known:
            raise SheetError(f"row for a run that is not in the result: {key}")
        word = re.match(r"(pass|fail)\b", m.group(4).strip().lower())
        if not word:
            continue
        if key in marks:
            raise SheetError(f"run marked twice: {key}")
        marks[key] = word.group(1) == "pass"
    return marks


def score(result, marks):
    """Returns ({arm: [Fraction per run]}, unmarked keys, invalid keys with reasons)."""
    per_arm, unmarked, invalid = {}, [], []
    for case, arm, n, run in runs(result):
        key = (case["name"], arm, n)
        graders = run.get("graders") or []
        names = {g.get("name") for g in graders}
        if not {"asks", "no-needless", INTENT} <= names \
                or any(not isinstance(g.get("passed"), bool) for g in graders):
            invalid.append((key, run.get("error") or "missing or ungraded check"))
            continue
        if key not in marks:
            unmarked.append(key)
            continue
        got = sum(g.get("weight", 1) * (marks[key] if g["name"] == INTENT else g["passed"]) for g in graders)
        per_arm.setdefault(arm, []).append(Fraction(got, sum(g.get("weight", 1) for g in graders)))
    return per_arm, unmarked, invalid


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
        try:
            marks = read_marks(f.read(), result)
        except SheetError as e:
            print(f"sheet error: {e}", file=sys.stderr)
            return 2
    per_arm, unmarked, invalid = score(result, marks)
    means = {}
    for arm, scores in sorted(per_arm.items()):
        means[arm] = sum(scores) / len(scores)
        print(f"{arm}: {means[arm]} = {float(means[arm]):.4f} over {len(scores)} graded runs")
    if "with" in means and "without" in means:
        d = means["without"] - means["with"]
        print(f"without - with: {d} = {float(d):+.4f}")
    for case, arm, n, run in runs(result):
        if run.get("error"):
            print(f"note: {(case['name'], arm, n)} ended with: {run['error']}", file=sys.stderr)
    for key, why in invalid:
        print(f"invalid: {key}: {why}", file=sys.stderr)
    if unmarked:
        print(f"unmarked: {len(unmarked)} runs (not scored)", file=sys.stderr)
    return 1 if unmarked or invalid else 0


if __name__ == "__main__":
    sys.exit(main())
