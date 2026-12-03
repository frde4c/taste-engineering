---
name: ledger
description: Record a failure or a judgment call as a short factual entry (what happened, why, what was decided) instead of adding a rule, and promote it to a rule only when it repeats, does real damage and can be blocked structurally, preferring tests and permissions over new instruction lines. Use after a mistake, a surprising agent decision, a review finding, or when someone says "add a rule so this never happens again", "note this", "record this" or "ledger".
---

# ledger

Records are case law; rules are statutes. Most mistakes should stay records. Rules pile up and are rarely removed, so promotion has a threshold.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint.

## Done

- `[goal]` An entry exists in `docs/ledger/` with what happened, the cause as far as it is known, and the decision, plus a promotion verdict: `stay a record`, `repair fence`, `promote` with the exact structural change and its status, or `pending` with the one open question.

## Fences

- `[fence]` Write facts, not blame. Say what happened and what was observed; mark guesses about cause as guesses.
- `[fence]` Never make a new rule out of one occurrence. Never make up a repeat threshold.
- `[fence]` No secrets, personal data or customer data in entries. Describe them, do not paste them.

## Steps

1. `[goal]` Search `docs/ledger/` for earlier entries about the same thing and link them. If the folder does not exist, create it with this entry.
2. `[goal]` Write the entry using the format below, with a link to or a short quote of the original report, so the next reader gets the source, not a retelling.
3. `[goal]` If it crossed a fence already in `TASTE.md`, the fence's structure failed: the verdict is `repair fence`, whatever the count. Name the check that should have stopped it.
4. `[goal]` Otherwise judge promotion. Promote only if it did real damage, it can be blocked in structure, and it repeated as often as fork 7 says. If no applicable taste file answers fork 7 (missing, `open` or "not sure") and the verdict depends on it, save the entry with `pending`, then ask fork 7 once and record the answer (see the `taste-forks` skill).
5. `[goal]` If promoting, pick the form in this order: a permission or access boundary, a test or CI check, a hook, and only last a line of instructions. A new instruction line gets the label `[route, delete when: …]` unless it guards a fence.
6. `[goal]` Say what was done with the change: `proposed`, `applied`, or `checked`. Apply it when the person asked for the fix, or when it is a local change that is easy to undo; otherwise propose it. Check it on a fixture, a dry run or a disposable copy, never by crossing the real fence.
7. `[route, delete when: models keep entries short unprompted]` Keep an entry under about twenty lines.

## Entry format

File: `docs/ledger/YYYY-MM-DD-<slug>.md`

```markdown
# YYYY-MM-DD <what happened, in a few words>

- Source: <link to the report, issue or message, or a short quote>
- Happened: <facts>
- Cause: <known cause, or "guess: …">
- Decided: <what was done about it now>
- Related: <links to earlier entries, or "none">
- Promotion: stay a record | repair fence → <check> | promote → <exact change> (proposed | applied | checked) | pending → <the open question>
```

## Example

Request: "The agent force-pushed over a teammate's commits on the shared release branch again. Add a rule so this never happens again."

What you get: an entry linking the two earlier entries it found, cause written as a guess where it is one, and a verdict. With fork 7 answered "three times" and work lost, `promote → branch protection that rejects force-pushes to release branches (applied)`. With fork 7 `open`, `pending → how many repeats before a record becomes a rule?` and that one question.
