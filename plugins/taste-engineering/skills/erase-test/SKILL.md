---
name: erase-test
description: When the model changes, test which route instructions (step-by-step hints that patched an older model's weaknesses) are still earning their place, by running the same eval cases with and without them and comparing needless questions, missed questions and intent match, with the person grading intent from a one-line-per-run sheet, then deleting the ones that do not win. Also labels unlabeled instruction files (CLAUDE.md, AGENTS.md, skills) as fence, goal or route first. Use when a new model ships, when instructions feel bloated, or when the person says "erase test", "which rules can we delete" or "do we still need these instructions".
---

# erase-test

Route instructions depreciate as models improve. Fences stay. Goals and checks grow. This skill measures which routes have outlived their use, so deleting is a decision backed by a run, not a feeling.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint.

## Done

- `[goal]` A dated result in `docs/measurements/` naming the model, the cases, who graded intent, both arms' scores and the verdict for each stripped set (all routes, or one route alone): keep, delete, or inconclusive.
- `[goal]` Deleted routes are removed in one change that links the result, and a `ledger` entry records the decision.

## Fences

- `[fence]` Never strip or weaken `[fence]` or `[goal]` lines. Only `[route]` lines are under test.
- `[fence]` Report results as they came out, including results that favour keeping the routes. Never round a loss into a tie.
- `[fence]` Never present a model's intent grades as the person's. Say who graded intent in the result.
- `[fence]` Say how many cases and runs the verdict rests on. Below five cases or three runs per arm, the verdict is `inconclusive`.
- `[fence]` Run every arm in a throwaway copy with the same fixtures and no live side effects (no real sends, deploys, payments or production data). Keep reports local unless the person asked to publish them.

## Steps

1. `[goal]` If the instruction file has no labels, label every instruction first as `[fence]`, `[goal]` or `[route, delete when: …]`, show the labels to the person and agree on them. Check with `python3 <skill dir>/scripts/check_labels.py <file>`, where `<skill dir>` is the folder this `SKILL.md` was loaded from.
2. `[goal]` Make the stripped arm in a copy, never in place: `python3 <skill dir>/scripts/strip_routes.py <file> > <copy>/<file>`. It removes every list item labelled `[route …]` and nothing else. To test one route alone, add `--only <line>`. The scripts see Markdown list items only, so write the instructions under test as labelled list items. Diff the two copies before running: a stripped arm that did not change is invalid.
3. `[goal]` Run the same cases on every arm with the same pinned model. Use cases from the person's real work where you can: a prompt, what a good answer asks or does, and what it must not do. For a Claude Code plugin, `claude plugin eval <plugin dir> --model <model> --no-publish` runs the suite and adds a no-plugin baseline; `--ablation none` skips the baseline for a stripped arm, and cases that build a fixture repo need `--scaffold` on every arm (read their scaffold scripts first). A case whose fixture was not built is invalid, not a result. Run each arm at least three times per case. If no runner can give every arm the same cases, write an `inconclusive` result naming what was missing, and delete nothing.
4. `[goal]` Score each run on three counts: asked when it did not need to, did not ask when it should have and got it wrong, and whether the result matched the intent written in the case. Unless the person set other weights before the run, score = (3 × ask check + needless-ask check + intent check) / 5, each check 1 for pass and 0 for fail. The two ask checks follow the criteria written in each case and a model may grade them.
5. `[goal]` The intent check belongs to the person whose work it is: intent is their taste, and a qualitative verdict is fine. Give them a sheet with one line per run (case, arm, run, a one-line summary of what the run did, an empty pass/fail cell) and score with their marks. For a `claude plugin eval --json` result, `python3 <skill dir>/scripts/grading_sheet.py sheet <result.json>` writes the sheet and `… score <result.json> <sheet.md>` recomputes the scores from it. Use a model to grade intent only when the person cannot (they said so, or cannot be reached during the run), and write that in the result's limits.
6. `[goal]` Verdict: delete when the stripped arm scores the same or better; keep when it scores clearly worse; otherwise inconclusive. "Clearly" is decided before the run and written in the result; a gain overall never hides a fence crossed in any run. A run that strips all routes at once gives one verdict for the whole set, not for each route: one route's loss can hide behind another's gain. Delete a single route only on a run that stripped that route alone.
7. `[goal]` Write the result file with the raw per-run results next to it, then open one change that deletes what lost.

## Example

Request: "A new model is out. Which instructions can we delete?"

What you get: first, a grading sheet with one line per run for the person to mark pass or fail on intent. Then a result file naming the model, the cases and runs, who graded intent, one score per arm, and a verdict per stripped set, for example `all routes: keep (0.80 → 0.70)` and `step 4 alone: keep`, with the raw results beside it. If a route lost on its own run, one change that deletes it and links the result.

## Result format

File: `docs/measurements/YYYY-MM-DD-<model>.md`

```markdown
# erase-test, YYYY-MM-DD, <model>

- Cases: <n> · runs per arm: <n> · intent graded by: <the person | a model, and why the person could not> · ask checks graded by: <who or which model>
- Arms: with routes · without routes · (no plugin baseline, if run)

| Arm | Needless asks | Missed asks (×3) | Intent match | Score |
|---|---|---|---|---|

| Routes stripped (all, or one by line) | Verdict | Evidence |
|---|---|---|

Limits: <what this run cannot tell you>
```
