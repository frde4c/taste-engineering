---
name: erase-test
description: When the model changes, test which route instructions (step-by-step hints that patched an older model's weaknesses) are still earning their place, by running the same eval cases with and without them and comparing needless questions, missed questions and intent match, then deleting the ones that do not win. Also labels unlabeled instruction files (CLAUDE.md, AGENTS.md, skills) as fence, goal or route first. Use when a new model ships, when instructions feel bloated, or when the person says "erase test", "which rules can we delete" or "do we still need these instructions".
---

# erase-test

Route instructions depreciate as models improve. Fences stay. Goals and checks grow. This skill measures which routes have outlived their use, so deleting is a decision backed by a run, not a feeling.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint.

## Done

- `[goal]` A dated result in `docs/measurements/` naming the model, the cases, both arms' scores and the verdict for each stripped set (all routes, or one route alone): keep, delete, or inconclusive.
- `[goal]` Deleted routes are removed in one change that links the result, and a `ledger` entry records the decision.

## Fences

- `[fence]` Never strip or weaken `[fence]` or `[goal]` lines. Only `[route]` lines are under test.
- `[fence]` Report results as they came out, including results that favour keeping the routes. Never round a loss into a tie.
- `[fence]` Say how many cases and runs the verdict rests on. Below five cases or three runs per arm, the verdict is `inconclusive`.

## Steps

1. `[goal]` If the instruction file has no labels, label every instruction first as `[fence]`, `[goal]` or `[route, delete when: …]`, show the labels to the person and agree on them. Check with `scripts/check_labels.py <file>`.
2. `[goal]` Make the stripped arm with `scripts/strip_routes.py <file> > <stripped file>`. It removes every list item labelled `[route …]` and nothing else. To test one route alone, add `--only <line>`.
3. `[goal]` Run the same cases on both arms with the current model. For a Claude Code plugin, `claude plugin eval <plugin dir>` runs the suite and adds a no-plugin baseline. Run each arm at least three times per case.
4. `[goal]` Score each run on three counts: asked when it did not need to, did not ask when it should have and got it wrong (weight this three times, or by fork 3 in `TASTE.md`), and whether the result matched the intent written in the case.
5. `[goal]` Verdict: delete when the stripped arm scores the same or better; keep when it scores clearly worse; otherwise inconclusive. A run that strips all routes at once gives one verdict for the whole set, not for each route: one route's loss can hide behind another's gain. Delete a single route only on a run that stripped that route alone.
6. `[goal]` Write the result file, then open one change that deletes what lost.

## Result format

File: `docs/measurements/YYYY-MM-DD-<model>.md`

```markdown
# erase-test, YYYY-MM-DD, <model>

- Cases: <n> · runs per arm: <n> · judge: <who or which model graded>
- Arms: with routes · without routes · (no plugin baseline, if run)

| Arm | Needless asks | Missed asks (×3) | Intent match | Score |
|---|---|---|---|---|

| Routes stripped (all, or one by line) | Verdict | Evidence |
|---|---|---|

Limits: <what this run cannot tell you>
```
