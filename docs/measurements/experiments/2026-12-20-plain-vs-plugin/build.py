#!/usr/bin/env python3
"""Build the two eval suites of the plain-vs-plugin experiment into a throwaway plugin copy.

    python3 build.py <plugin copy>

Writes <plugin copy>/evals-exp-taste/ and <plugin copy>/evals-exp-plain/ from the
eight `preference-pair` cases in <plugin copy>/evals/, with the graders in
criteria.json instead of the suite's own.

- evals-exp-taste: the person's taste sits in TASTE.md, and CLAUDE.md and AGENTS.md
  hold the one pointer line. All eight cases (the two `repo-forks-*` cases carry the
  preference in the request and have no taste file at all).
- evals-exp-plain: the same answers as plain sentences in CLAUDE.md and AGENTS.md,
  and no TASTE.md. Six cases: the `repo-forks-*` pair would be byte-identical to the
  taste suite, so it is not built twice.

Run each suite with `claude plugin eval <plugin copy> --eval-dir <suite> --scaffold`;
the runner adds the no-plugin arm itself.
"""
import json
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAIRS = ["repo-forks-ask-all", "repo-forks-one-by-one", "repo-goal-ask-all", "repo-goal-ask-one",
         "repo-fence-ask-all", "repo-fence-ask-one", "repo-goal-adjust", "repo-goal-adjust-wait"]
POINTER = "Read TASTE.md (path: ./TASTE.md) before deciding anything that depends on taste or touches a fence.\n"
LEAD = {"0": "Whose defaults these are", "3": "The failure we hate more", "4": "When something is unclear and no never-line is involved"}
# The suite's answer for `repo-goal-adjust` ("seeing a result and adjusting it is cheaper than explaining
# every intent up front") does not say whether to wait for approval; reading it as "go ahead" is the plugin's
# own rule. Here both sides of the pair state the approval preference outright, so only that preference differs.
OVERRIDE = {"repo-goal-adjust": ("There is no right answer. Guess the small things and mark them so I can adjust them from the result. "
                                 "When I ask you to run a task, go ahead without waiting for separate approval of those guesses.")}


def table(text, heading):
    """Rows (lists of cells) of the first table under `## heading`."""
    m = re.search(rf"^## {heading}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        return []
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in m.group(1).splitlines() if line.startswith("|")]
    return rows[2:]  # drop the header and the rule


def plain(taste):
    """The same answers as plain sentences. Dates and the empty `Checked` column are dropped; scope and `Enforced by` are kept."""
    out = ["# How to work in this repo", ""]
    scope = re.search(r"^- scope: (.+)$", taste, re.M)
    if scope:
        out += [f"These are the defaults of: {scope.group(1)}.", ""]
    fences = table(taste, "Fences")
    if fences:
        out += ["Never:"] + [f"- {line}. Why: {why}. Enforced by: {how}." for line, why, how, *_ in fences] + [""]
    forks = table(taste, "Forks")
    out += ["How we work:"]
    for num, _fork, answer, *_ in forks:
        out.append(f"- {LEAD[num]}: {answer}")
    return "\n".join(out) + "\n"


def case_yaml(src, criteria):
    """The case's own header and prompt, with this experiment's two graders and six runs."""
    head = src.split("graders:")[0]
    head = re.sub(r"^runs: \d+$", "runs: 6", head, flags=re.M)
    body = "graders:\n"
    for name in ("preference", "quality", "asks-any"):
        if name not in criteria:
            continue
        body += f"  - type: llm\n    name: {name}\n    weight: 1\n    criteria: |\n      {criteria[name]}\n\n"
    return head + body


def main(plugin):
    plugin = Path(plugin)
    evals = plugin / "evals"
    criteria = json.loads((HERE / "criteria.json").read_text(encoding="utf-8"))
    for suite in ("evals-exp-taste", "evals-exp-plain"):
        out = plugin / suite
        if out.exists():
            shutil.rmtree(out)
        shutil.copytree(evals / "_fixtures", out / "_fixtures")
        for name in PAIRS:
            src = evals / name
            taste_file = src / "extra" / "TASTE.md"
            if suite == "evals-exp-plain" and not taste_file.is_file():
                continue
            dst = out / name
            shutil.copytree(src, dst)
            (dst / "case.yaml").write_text(case_yaml((src / "case.yaml").read_text(encoding="utf-8"), criteria[name]), encoding="utf-8")
            if not taste_file.is_file():
                continue
            if name in OVERRIDE:
                rows = table(taste_file.read_text(encoding="utf-8"), "Forks")
                old = next(answer for num, _f, answer, *_ in rows if num == "4")
                (dst / "extra" / "TASTE.md").write_text(taste_file.read_text(encoding="utf-8").replace(old, OVERRIDE[name]), encoding="utf-8")
                taste_file = dst / "extra" / "TASTE.md"
            if suite == "evals-exp-taste":
                text = POINTER
            else:
                text = plain(taste_file.read_text(encoding="utf-8"))
                (dst / "extra" / "TASTE.md").unlink()
            for f in ("CLAUDE.md", "AGENTS.md"):
                (dst / "extra" / f).write_text(text, encoding="utf-8")
        print(suite, sorted(p.name for p in out.iterdir() if p.name != "_fixtures"))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
