---
name: ledger
description: Record a failure or a judgment call as a short factual entry (what happened, why, what was decided) instead of adding a rule. When it repeats, first sort it (a weakness the next model will likely fix, a limit to accept, or a structure of ours to fix small), and promote it to a rule only when it did real damage, cannot simply be undone and can be blocked structurally, at the repeat count the person set or by the person's own decision, preferring tests, permissions and deterministic scripts over new instruction lines. Use after a mistake, a surprising agent decision, a review finding, or when someone says "add a rule so this never happens again", "note this", "record this" or "ledger".
---

# ledger

Records are case law; rules are statutes. A rule freezes a past decision: whoever follows it no longer decides, and the responsibility for the outcome moves to whoever made the rule. So most mistakes stay records, and what can simply be undone is not frozen into a rule.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint.

## Done

- `[goal]` An entry exists in `docs/ledger/` with what happened, the cause as far as it is known, its kind, and the decision, plus a promotion verdict: `stay a record`, `repair fence`, `promote` with the exact structural change and its status, `candidate` with the exact change for the person to decide, or `pending` with the one open question.

## Fences

- `[fence]` Write facts, not blame. Say what happened and what was observed; mark guesses about cause as guesses.
- `[fence]` Never make a new rule out of one occurrence. Never make up a repeat threshold.
- `[fence]` Never apply a rule the person has not decided when their answer to fork 7 says a person decides. A request from them for this fix counts as their decision.
- `[fence]` No secrets, personal data or customer data in entries. Describe them, do not paste them.

## Steps

1. `[goal]` Search `docs/ledger/` for earlier entries about the same thing and link them. If the folder does not exist, create it with this entry.
2. `[goal]` Write the entry using the format below, with a link to or a short quote of the original report, so the next reader gets the source, not a retelling.
3. `[goal]` If it crossed a fence already in `TASTE.md`, the fence's structure failed: the verdict is `repair fence`, whatever the count. Name the check that should have stopped it.
4. `[goal]` If it happened before, sort it before judging promotion and write the kind in the entry, marked as a guess when unsure. `next model`: a weakness of the model itself (it missed an existing helper, lost the thread in a long task); record it, add no rule, and leave it for the erase test. `accept`: it cannot be moved into code (an intent only the person can settle each time, a question with no computable answer, taste in how something is said); record it, add no rule, and stop spending effort on it. `ours`: a structure we made is missing or wrong (a brief, a handoff that retold instead of passing the source, a tool, a check); fix that structure, and keep the fix small.
5. `[goal]` Judge promotion. Promote only when all hold: it did real damage; it cannot be undone quickly and cheaply (if an undo path or fast detection covers it, improve those instead; see the `fence` skill's recovery table); it can be blocked in structure; and fork 7 allows it. Read fork 7's answer as the `taste-forks` skill says. A number: promote once the repeats reach it. A person decides: never promote by count; when the other conditions hold, the verdict is `candidate → <exact change>`, put to the person as one yes-or-no question, and their answer is the decision. Unresolved (no applicable taste file answers it, `open` or "not sure") and the verdict depends on it: save the entry with `pending`, then ask fork 7 once and record the answer (see the `taste-forks` skill).
6. `[goal]` If promoting, pick the form in this order: a permission or access boundary, a test or CI check, a hook, a deterministic script or tool the agent calls in place of a judgment it recomputes each time (a count, a date, a lookup, a mapping), and only last a line of instructions. A new instruction line gets the label `[route, delete when: …]` unless it guards a fence.
7. `[goal]` Say what was done with the change: `proposed`, `applied`, or `checked`. Apply it when the person asked for the fix, or when it is a local change that is easy to undo and not a `candidate`; otherwise propose it. Check it on a fixture, a dry run or a disposable copy, never by crossing the real fence.
8. `[route, delete when: models keep entries short unprompted]` Keep an entry under about twenty lines.

## Entry format

File: `docs/ledger/YYYY-MM-DD-<slug>.md`

```markdown
# YYYY-MM-DD <what happened, in a few words>

- Source: <link to the report, issue or message, or a short quote>
- Happened: <facts>
- Cause: <known cause, or "guess: …">
- Kind: first time | next model | accept | ours → <the structure to fix>
- Decided: <what was done about it now>
- Related: <links to earlier entries, or "none">
- Promotion: stay a record | repair fence → <check> | promote → <exact change> (proposed | applied | checked) | candidate → <exact change> (the person decides) | pending → <the open question>
```

## Example

Request: "The agent force-pushed over a teammate's commits on the shared release branch again. Add a rule so this never happens again."

What you get: an entry linking the two earlier entries it found, cause written as a guess where it is one, kind `ours → no protection on release branches`, and a verdict. With fork 7 answered "three times" and work lost, `promote → branch protection that rejects force-pushes to release branches (applied)`, since the person asked for the fix. With fork 7 answered "a person decides each rule", the same change is still applied: the request is that decision. Had the person only said "note this", it would be `candidate → branch protection that rejects force-pushes to release branches (the person decides)` and one question: "Add it?" With fork 7 `open`, `pending → how many repeats before a record becomes a rule?` and that one question.
