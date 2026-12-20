---
name: erase-test
description: When the model changes, test which route instructions (step-by-step hints that patched an older model's weaknesses) are still earning their place, by running the same eval cases with and without them and comparing needless questions, missed questions and intent match, with the person grading a sample of about ten runs and a model grading the rest once it agrees with them, then deleting the ones that do not win. Also labels unlabeled instruction files (CLAUDE.md, AGENTS.md, skills) as fence, goal or route first. Use when a new model ships, when instructions feel bloated, or when the person says "erase test", "which rules can we delete" or "do we still need these instructions".
---

# erase-test

Route instructions depreciate as models improve. Fences stay. Goals and checks grow. This skill measures which routes have outlived their use, so deleting is a decision backed by a run, not a feeling.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` how to get there (order, format, how to ask or get a yes), a depreciating hint.

## Done

- `[goal]` A dated result in `docs/measurements/` naming the model, the cases, who graded intent, both arms' scores and the verdict for each stripped set (all routes, or one route alone): keep, delete, or inconclusive.
- `[goal]` Deleted routes are removed in one change that links the result, and a `ledger` entry records the decision.

## Fences

- `[fence]` Never strip or weaken `[fence]` or `[goal]` lines. Only `[route]` lines are under test.
- `[fence]` Report results as they came out, including results that favour keeping the routes. Never round a loss into a tie.
- `[fence]` Never present a model's intent grades as the person's. Say who graded intent in the result.
- `[fence]` Say how many cases and runs the verdict rests on. Below five cases or three runs per arm (six per case for one route alone), the verdict is `inconclusive`.
- `[fence]` Never call an arm a test of an instruction file the runner did not load. A file the agent never read was not tested.
- `[fence]` Run every arm in a throwaway copy with the same fixtures and no live side effects (no real sends, deploys, payments or production data). Keep reports local unless the person asked to publish them.

## Steps

1. `[goal]` If the instruction file has no labels, label every instruction first as `[fence]`, `[goal]` or `[route, delete when: …]`, show the labels to the person and agree on them. Check with `python3 <skill dir>/scripts/check_labels.py <file>`, where `<skill dir>` is the folder this `SKILL.md` was loaded from.
2. `[goal]` Make the stripped arm in a copy, never in place: `python3 <skill dir>/scripts/strip_routes.py <file> > <copy>/<file>`. It removes every list item labelled `[route …]` and nothing else. To test one route alone, add `--only <line>`. The scripts see Markdown list items only, so write the instructions under test as labelled list items. Diff the two copies before running: a stripped arm that did not change is invalid.
3. `[goal]` Before the run, confirm the file under test is loaded in each arm by the agent that will run it: Claude Code loads `CLAUDE.md` (and files it imports with `@path`) but not `AGENTS.md`; Codex loads `AGENTS.md`. Check it in a trace or with one throwaway run that asks the agent to quote a line from the file. If it is not loaded, move the instructions or add an import in a copy, or report the arm invalid.
4. `[goal]` Run the same cases on every arm with the same pinned model. Use cases from the person's real work where you can: a prompt, what a good answer asks or does, and what it must not do. A case whose fixture was not built is invalid, not a result. Run each arm at least three times per case, six when one route is stripped alone. Check that every run saved its output before scoring. If no runner can give every arm the same cases, write an `inconclusive` result naming what was missing, and delete nothing.
5. `[route, delete when: models drive the eval runner and collect each run's changes correctly without these commands]` For a Claude Code plugin, `claude plugin eval <plugin dir> --model <model> --no-publish` runs the suite and adds a no-plugin baseline; `--ablation none` skips the baseline for a stripped arm, and cases that build a fixture repo need `--scaffold` on every arm (read their scaffold scripts first). If you write a script to run the arms, collect each run's changes with `git add -A` and then `git diff --cached <starting commit>` (this respects `.gitignore` and keeps new files), never by adding ignored paths by name.
6. `[goal]` Score each run on three counts: asked when it did not need to, did not ask when it should have and got it wrong, and whether the result matched the intent written in the case. Unless the person set other weights before the run, score = (3 × ask check + needless-ask check + intent check) / 5, each check 1 for pass and 0 for fail. The two ask checks follow the criteria written in each case and a model may grade them.
7. `[goal]` The intent check belongs to the person whose work it is: intent is their taste, a qualitative verdict is fine, and the criteria and the responsibility stay with them. They do not have to grade every run. A model grades every run first, reading the person's `TASTE.md` and the case's intent; the person grades a sample of about ten runs spread over the kinds of case, without seeing the model's marks; then compare. Where the model agreed with the person, leave that kind of case to the model. Send the person every run of a kind where they disagreed or that the sample missed, and every run where the model's votes split. A sheet line says what the run did (what it changed, asked or left) and nothing about whether that was right. If the person cannot grade the sample, report the model's marks as the model's, say the agreement was not measured, and leave the sample sheet for them.
8. `[route, delete when: models keep the grading sheets, agreement and combined scores straight without these commands]` For a `claude plugin eval --json` result, `grading_sheet.py` in `<skill dir>/scripts/` does the bookkeeping: `judge` (the model's marks), `sample` (the person's ten), `agree --next` (agreement, and the sheet of runs still for the person) and `score` (combines the sheets, a person's mark winning).
9. `[goal]` Verdict, from the paired difference (stripped minus with) and its 95% interval, resampling cases and then runs within a case: `keep` when the whole interval is below zero; `delete` when it is not and the interval's lower end is above minus the margin, the largest loss that does not count as clearly worse; otherwise `inconclusive`. A case where both arms score full marks in every run cannot tell the arms apart: report it as a ceiling. Neither can a case where both arms score zero in every run: report it as a floor, since something other than the routes failed there. If every case is at the ceiling or the floor the verdict is `inconclusive`, never `delete`. The margin is decided before the run and written in the result; a gain overall never hides a fence crossed in any run. A run that strips all routes at once gives one verdict for the whole set, not for each route: one route's loss can hide behind another's gain. Delete a single route only on a run that stripped that route alone.
10. `[goal]` Write the result file with the raw per-run results next to it, then open one change that deletes only the routes whose own stripped set got `delete`. Nothing is deleted when any run crossed a fence, when an arm's file was not confirmed loaded, or while intent grading the verdict needs is unfinished.

## Example

Request: "A new model is out. Which instructions can we delete?"

What you get: first, a sheet of about ten runs for the person to mark pass or fail on intent, then the agreement with the model's marks and a short sheet of the runs still left for them. Then a result file naming the model, the cases and runs, who graded intent and how often the model agreed, one score per arm, and a verdict per stripped set with its interval, for example `all routes: keep (−0.10, 95% −0.16 to −0.04)` and `step 4 alone: inconclusive (−0.02, 95% −0.12 to +0.07, margin 0.10)`, with the raw results beside it. If a route lost on its own run, one change that deletes it and links the result.

## Result format

File: `docs/measurements/YYYY-MM-DD-<model>.md`

```markdown
# erase-test, YYYY-MM-DD, <model>

- Cases: <n> · runs per arm: <n> · margin: <decided before the run> · intent graded by: <the person: n runs · a model: n runs, agreement with the person k/n on the sample> · ask checks graded by: <who or which model>
- Loaded: <how you confirmed each arm's agent read the file under test>
- Arms: with routes · without routes · (no plugin baseline, if run)

| Arm | Needless asks | Missed asks (×3) | Intent match | Score |
|---|---|---|---|---|

| Routes stripped (all, or one by line) | Difference (95% interval) | Verdict | Evidence |
|---|---|---|---|

Limits: <what this run cannot tell you>
```
