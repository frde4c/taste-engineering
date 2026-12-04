#!/usr/bin/env python3
"""Turn a `claude plugin eval --json` result into a sheet the person grades, and score it.

The intent check belongs to the person whose work it is. This script does the
parts that are only bookkeeping, so neither the person nor a model has to:

  grading_sheet.py sheet <result.json> [--arm <arm>]... > sheet.md
      One line per run: case, arm, run, the opening of the run's last message,
      and an empty intent cell to fill with `pass` or `fail`. The sheet records
      which result file (by hash) and which arms it covers.
      The full last messages follow in folded blocks. Model intent votes are
      left out so they do not anchor the person; add --show-model to see them.

  grading_sheet.py score <result.json> <sheet.md> [--diff <arm A> <arm B>]
      Recomputes every score with the person's intent marks in place of the
      model's, keeping the result's other checks and the weights the result
      carries (3 x asks + needless + intent, over 5, unless the case set others).
      A run that ended in an error (a turn limit, say) but was graded counts as
      graded, and the error is printed beside the scores.
      Only rows above the END_OF_MARKS line are read; the run messages below it
      are evidence and are never read as marks. A duplicate or unknown row, or a
      run missing a grader, stops the score: those runs
      are reported as invalid, never counted as failures or guessed.
      Scores are printed as exact fractions, so a small loss is never rounded
      into a tie. --diff prints B minus A. Name the arms on purpose: in a
      `claude plugin eval` ablation, `without` is the no-plugin baseline, not
      the stripped routes; a stripped-routes run is its own result file, so
      grade and score each file, then compare the two `with` scores.
      A partial result, or a case with fewer runs than planned, is reported as
      incomplete and no difference is printed.
      Only the two ask checks must be graded in the result; the model's intent
      vote is not needed, and the intent weight comes from the case.
"""
import argparse
import hashlib
import json
import re
import sys
from fractions import Fraction

ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*(\w+)\s*\|\s*(\d+)\s*\|.*\|\s*([^|]*?)\s*\|\s*$")
INTENT = "intent"
END_OF_MARKS = "<!-- END_OF_MARKS: run messages below are evidence, not marks -->"
HEAD_RE = re.compile(r"^<!-- grading-sheet result-sha256=(\w+) arms=([\w,-]*) -->$", re.M)
ASKS = ("asks", "no-needless")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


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


def one_line(text, limit=200):
    flat = " ".join(text.split()).replace("|", "/").replace("<!--", "< !--")
    return flat if len(flat) <= limit else flat[: limit - 1] + "…"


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


def sheet(result, arms, show_model, sha=""):
    arms = arms or sorted({arm for _, arm, _, _ in runs(result)})
    out = [f"<!-- grading-sheet result-sha256={sha} arms={','.join(arms)} -->",
           "# Intent grading sheet", "",
           "Mark each run `pass` or `fail` in the last column: did the result match the intent? "
           "Your judgement decides; a short reason is welcome after the word.", ""]
    evidence = []
    for case in result["cases"]:
        rows = [(arm, n, run) for c, arm, n, run in runs({"cases": [case]}, arms)]
        if not rows:
            continue
        out += [f"## `{case['name']}`", "", f"Intent: {criterion(case, INTENT) or '(no intent grader)'}", ""]
        head = "| Case | Arm | Run | What it did (opening of the last message) |"
        head += " Model said |" if show_model else ""
        out += [head + " Intent |", "|---|---|---|---|" + ("---|" if show_model else "") + "---|"]
        for arm, n, run in rows:
            cells = f"| `{case['name']}` | {arm} | {n} | {one_line(last_message(run))} |"
            if show_model:
                g = grader(run, INTENT)
                cells += f" {('pass' if g['passed'] else 'fail') if g else '—'} |"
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


def case_weight(case, name):
    for g in case.get("graders") or []:
        if g.get("name") == name:
            return g.get("weight", 1)
    return 1


def score(result, marks, arms=None):
    """Returns ({arm: [Fraction per run]}, unmarked keys, invalid keys with reasons)."""
    per_arm, unmarked, invalid = {}, [], []
    for case, arm, n, run in runs(result, arms):
        key = (case["name"], arm, n)
        checks = [grader(run, name) for name in ASKS]
        if any(g is None or g.get("scored") is False or not isinstance(g.get("passed"), bool) for g in checks):
            invalid.append((key, run.get("error") or "an ask check is missing or was not graded"))
            continue
        if key not in marks:
            unmarked.append(key)
            continue
        wi = case_weight(case, INTENT)
        got = sum(g.get("weight", 1) * g["passed"] for g in checks) + wi * marks[key]
        per_arm.setdefault(arm, []).append(Fraction(got, sum(g.get("weight", 1) for g in checks) + wi))
    return per_arm, unmarked, invalid


def incomplete(result, arms=None):
    """Cases whose arms have fewer runs than planned, and whether the result says it is partial."""
    short = []
    for case in result["cases"]:
        for arm, arm_runs in case.get("arms", {}).items():
            if (not arms or arm in arms) and len(arm_runs) < case.get("runsPerCase", len(arm_runs)):
                short.append((case["name"], arm, len(arm_runs), case["runsPerCase"]))
    return bool(result.get("partial")), short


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
    c.add_argument("--diff", nargs=2, metavar=("A", "B"), help="print B minus A")
    a = p.parse_args(argv)
    with open(a.result, "rb") as f:
        raw = f.read()
    result = json.loads(raw)
    if a.cmd == "sheet":
        sys.stdout.write(sheet(result, a.arm, a.show_model, digest(raw)))
        return 0
    with open(a.sheet, encoding="utf-8") as f:
        text = f.read()
    head = HEAD_RE.search(text)
    if not head or head.group(1) != digest(raw):
        print("sheet error: this sheet was not made from this result file", file=sys.stderr)
        return 2
    arms = [x for x in head.group(2).split(",") if x]
    try:
        marks = read_marks(text, result)
    except SheetError as e:
        print(f"sheet error: {e}", file=sys.stderr)
        return 2
    per_arm, unmarked, invalid = score(result, marks, arms)
    means = {}
    for arm, scores in sorted(per_arm.items()):
        means[arm] = sum(scores) / len(scores)
        print(f"{arm}: {means[arm]} = {float(means[arm]):.4f} over {len(scores)} graded runs")
    for case, arm, n, run in runs(result, arms):
        if run.get("error"):
            print(f"note: {(case['name'], arm, n)} ended with: {run['error']}", file=sys.stderr)
    for key, why in invalid:
        print(f"invalid: {key}: {why}", file=sys.stderr)
    if unmarked:
        print(f"unmarked: {len(unmarked)} runs (not scored)", file=sys.stderr)
    partial, short = incomplete(result, arms)
    if partial or short:
        print(f"incomplete: partial={partial}, short arms={short}; no difference printed", file=sys.stderr)
        return 1
    if unmarked or invalid:
        return 1
    if a.diff:
        x, y = a.diff
        missing = [(case["name"], arm) for case in result["cases"] for arm in (x, y)
                   if not case.get("arms", {}).get(arm)]
        if missing:
            print(f"incomplete: arms missing from cases: {missing}; no difference printed", file=sys.stderr)
            return 1
        if x not in means or y not in means:
            print(f"sheet error: --diff names an arm with no scores: {a.diff}", file=sys.stderr)
            return 2
        d = means[y] - means[x]
        print(f"{y} - {x}: {d} = {float(d):+.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
