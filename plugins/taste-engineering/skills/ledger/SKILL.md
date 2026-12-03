---
name: ledger
description: Record a failure or a judgment call as a short factual entry (what happened, why, what was decided) instead of adding a rule, and promote it to a rule only when it repeats, does real damage and can be blocked structurally, preferring tests and permissions over new instruction lines. Use after a mistake, a surprising agent decision, a review finding, or when someone says "add a rule so this never happens again", "note this", "record this" or "ledger".
---

# ledger

Records are case law; rules are statutes. Most mistakes should stay records. Rules pile up and are rarely removed, so promotion has a threshold.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint.

## Done

- `[goal]` An entry exists in `docs/ledger/` with what happened, the cause as far as it is known, and the decision, plus a promotion verdict: `stay a record`, or `promote` with the exact structural change.

## Fences

- `[fence]` Write facts, not blame. Say what happened and what was observed; mark guesses about cause as guesses.
- `[fence]` Never promote to a rule on one occurrence unless it crossed a fence in `TASTE.md`. Never make up a repeat threshold.
- `[fence]` No secrets, personal data or customer data in entries. Describe them, do not paste them.

## Steps

1. `[goal]` Search `docs/ledger/` for earlier entries about the same thing and link them.
2. `[goal]` Write the entry using the format below.
3. `[goal]` Judge promotion. Promote only if it did real damage, it can be blocked in structure, and either it crossed a fence in `TASTE.md` or it repeated as often as fork 7 says. If fork 7 is `open` and the call depends on it, ask fork 7 now and record the answer (see the `taste-forks` skill).
4. `[goal]` If promoting, pick the form in this order: a permission or access boundary, a test or CI check, a hook, and only last a line of instructions. A new instruction line gets the label `[route, delete when: …]` unless it guards a fence.
5. `[route, delete when: models keep entries short unprompted]` Keep an entry under about twenty lines.

## Entry format

File: `docs/ledger/YYYY-MM-DD-<slug>.md`

```markdown
# YYYY-MM-DD <what happened, in a few words>

- Happened: <facts>
- Cause: <known cause, or "guess: …">
- Decided: <what was done about it now>
- Related: <links to earlier entries, or "none">
- Promotion: stay a record | promote → <exact change: test/permission/hook/instruction>
```
