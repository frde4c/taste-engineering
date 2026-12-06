---
name: ledger
description: Record a failure or a judgment call as a short factual entry (what happened, why, what was decided) instead of adding a rule. When it repeats, first sort it (a weakness the next model will likely fix, a limit to accept, or a structure of ours to fix small, such as a judgment to move into a script), and promote a new constraint only when it did real damage that recovery cannot keep small and can be blocked structurally, at the repeat count the person set or by the person's own decision, preferring tests and permissions over new instruction lines. Use after a mistake, a surprising agent decision, a review finding, or when someone says "add a rule so this never happens again", "note this", "record this" or "ledger".
---

# ledger

Records are case law; rules are statutes. A rule freezes a past decision: whoever follows it no longer decides, and the responsibility for the outcome moves to whoever made the rule. So most mistakes stay records, and what can simply be undone is not frozen into a rule.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` how to get there (order, format, how to ask or get a yes), a depreciating hint.

## Done

- `[goal]` An entry exists in `docs/ledger/` with what happened, the cause as far as it is known, its kind, and the decision, plus a promotion verdict: `stay a record`, `repair fence`, `promote` with the exact structural change and its status, `candidate` with the exact change for the person to decide, or `pending` with the one open question.

## Fences

- `[fence]` Write facts, not blame. Say what happened and what was observed; mark guesses about cause as guesses.
- `[fence]` A claim goes in as fact only after you checked it in a source you can name (the log, the transcript, the file, the command output), not from memory of the session. If you did not check it, check it now or write it as `unverified`. "The agent wrote a brief" needs the brief.
- `[fence]` Never make a new rule out of one occurrence on your own judgment. Never make up a repeat threshold.
- `[fence]` Never apply a rule the person has not decided when their answer to fork 7 rules out promotion by count. A request from them for this fix counts as their decision (step 7).
- `[fence]` No secrets, personal data or customer data in entries. Describe them, do not paste them.

## Steps

1. `[goal]` Search `docs/ledger/` for earlier entries about the same thing and link them. If the folder does not exist, create it with this entry.
2. `[route, delete when: models offer to keep new files out of upstream commits in someone else's clone unprompted]` In a clone of someone else's repository, when you create `docs/ledger/`, offer to list it in the clone's exclude file (`git rev-parse --git-path info/exclude`) so it stays out of commits meant for upstream.
3. `[route, delete when: models write entries in this shape, with the source linked rather than retold, unprompted]` Write the entry using the format below, with a link to or a short quote of the original report, so the next reader gets the source, not a retelling.
4. `[goal]` If it crossed a fence that applies (in `TASTE.md` or a taste file a pointer line names), the fence's structure failed: the verdict is `repair fence`, whatever the count, and no new rule is judged. Name the check that should have stopped it; applying and checking it follow step 8.
5. `[goal]` Steps 5 and 6 judge promotion only when the person asked just to note it or left the call to you; a request to fix it or add a rule goes to step 7 once the entry is written. If it happened before, sort it and write the kind in the entry, marked as a guess when unsure. `next model`: a weakness of the model itself (it missed an existing helper, lost the thread in a long task); the entry ends with `stay a record`, and the erase test is where it comes back; if the person asked for a rule anyway, the line goes in as a `[route, delete when: …]`, which is what route lines are for. `accept`: it cannot be moved into code (an intent only the person can settle each time, a question with no computable answer, taste in how something is said); the entry ends with `stay a record`, and no more effort goes into preventing it. This is about rules: the task at hand still asks what it needs. `ours`: a structure we made is missing or wrong (a brief, a handoff that retold instead of passing the source, a tool, an index, a check that exists but misses this). A fix that keeps what is allowed unchanged is not a rule: make it small, and when the mistake is a judgment the agent recomputes each time (a count, a date, a lookup, a mapping), the fix is a deterministic script or tool the agent calls instead. Anything that newly forbids or requires an action is a new constraint and goes to step 6.
6. `[goal]` For a new constraint, first name the exact change in the first form that can hold it: a permission or access boundary, a test or CI check, a hook, and only last a line of instructions (labelled `[route, delete when: …]` unless it guards a fence). Then judge promotion. Promote only when all hold: it did real damage; that damage is not kept small by recovery (an undo path that has been run, plus detection fast enough that little harm is done; detection alone, or an undo found a day later, does not count; see the `fence` skill's recovery table); it can be blocked in structure; and fork 7 allows it. Read fork 7 as the `taste-forks` skill says. A number: promote once the repeats reach it. No promotion by count: the verdict is `candidate → <exact change>`, written in the entry and handed to the person to decide. Unresolved (no applicable taste file answers it, `open` or "not sure") and the verdict depends on it: save the entry with `pending`, then ask fork 7 once and record the answer (see the `taste-forks` skill).
7. `[goal]` What the request decides, checked in this order. A fence that applies was crossed: step 4, whatever was asked. Otherwise a request only to note or record it gets the entry and proposals only, nothing applied. A request to fix it, or to add a rule, is the person's decision for the change it names, in that scope, and their yes: do not ask for it again. It holds after one occurrence too, because the decision and its responsibility are theirs, not a promotion you judged. Make the change in the first form of step 6 that can hold it, scoped to where the mistake happened: a slip in one task, script or path gets a check on that one, not an app-wide hook or listener; the strongest form is the one hardest to walk past, not the widest (a prose line goes in as `[route, delete when: …]` unless it guards a fence), write `promote → <change> (applied, the person asked after <n> occurrence(s))`, and if a stronger form needs something you cannot do here, say so in one line next to what you did. A request that leaves the call to you ("make it a rule if it should be one") decides nothing: judge it by steps 5 and 6.
8. `[goal]` Say what was done with each change: `proposed`, `applied`, or `checked`. Apply it only when step 7 allows it and you can make it here; otherwise propose it. Check it on a fixture, a dry run or a disposable copy, never by crossing the real fence.
9. `[route, delete when: models keep entries short unprompted]` Keep an entry under about twenty lines.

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

What you get: an entry linking the two earlier entries it found, cause written as a guess where it is one, kind `ours → no protection on release branches`, and a verdict. With fork 7 answered "three times" and work lost, `promote → branch protection that rejects force-pushes to release branches (applied)`, since the person asked for the fix. With fork 7 answered "a person decides each rule", the same change is still applied: the request is that decision. Had the person only said "note this", it would be `candidate → branch protection that rejects force-pushes to release branches (the person decides)`, with the decision left to them. Had they said "make it a rule if it should be one" with fork 7 `open`, `pending → how many repeats before a record becomes a rule?` and that one question. Had it happened once and the person still said "add a rule", the same branch protection goes in without a second question, recorded as asked after one occurrence.
