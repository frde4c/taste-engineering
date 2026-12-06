---
name: fence
description: "Use when the person asks \"What should agents never do in this repo?\", \"what should the agent never do\", \"set up fences\" or \"guardrails\", even when TASTE.md already exists, and when setting up a repo for agents, after an incident that crossed a line, or for \"what if a deploy goes wrong\" and \"rollback\". Find what in this product cannot be undone or hurts most when it goes wrong (deleting data, sending messages, moving money, releasing to production, exposing secrets), agree with the person which of those are fences, and move each fence into structure (a permission, a sandbox or CI scope, a test, a hook, a confirmation step) instead of prose. For failures that hurt but can be undone (a bad release, a broken page, a wrong email template), write a recovery table: the way back, what detects them and how soon, and how far they spread."
---

# fence

A fence is a line that is fatal to cross however good the model gets. Fences belong to the product, not to the person, so this skill reads the repo before it asks. Everything inside the fence is left to the agent's judgment.

Below the fences sit failures that hurt but can be undone. They are not fenced; they are kept small and short: a way back, a signal that catches them fast, and a limit on how far they spread. Failures the person calls minor are left alone.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` how to get there (order, format, how to ask or get a yes), a depreciating hint.

## Done

- `[goal]` `TASTE.md` has a `## Fences` table. Each row names the line, why it is fatal, and how it is enforced in structure, or says `prose only` with the reason it cannot be structural yet. A row's line claims no more than its structure holds: if the check covers tests but not agent runs, the line says tests, and the rest gets its own `prose only` row.
- `[goal]` `TASTE.md` has a `## Recovery` table with one row for each failure the person confirmed hurts but is not fatal: how it is undone and what stays broken after, what detects it and how long from failure to undone, and how far it spreads, each written as what exists now with where you saw it, or `none` or `unknown`.
- `[goal]` Every fence marked as enforced has been checked: the test fails, the hook blocks, or the permission denies when you try to cross it on purpose in a safe way (a dry run, a test fixture, a disposable branch). A structure that could not be written or loaded says `not installed` in `Checked`, with what the person has to do; one that is in place but has not yet been seen failing on purpose says `not checked`. Neither gets a date.

## Fences

- `[fence]` Never cross a fence to prove it works, and never break the real thing to prove an undo path. Prove both on a fixture, a dry run or a disposable copy.
- `[fence]` Never loosen an existing permission, hook or CI check while adding fences. Adding is fine; removing or weakening one needs the person's yes.
- `[fence]` Never read secret values. Note where secrets live, not what they are.
- `[fence]` A fence is only added when the person agrees it is fatal. Candidates are proposals until then.

## Steps

1. `[route, delete when: models map a repo's risky surfaces unprompted]` Skim the repo for candidates: data deletion and migrations, outbound messages (email, chat, push), payments and refunds, deploy and release scripts, permission and auth code, secret handling, anything public-facing. Read `TASTE.md` and the files pointer lines name, so existing fences are not asked again.
2. `[route, delete when: models phrase forks 1 and 2 as the repo's own candidates with their paths unprompted]` Ask fork 1 ("what cannot be undone?") and fork 2 ("where does the same mistake hurt more?") using the candidates you found, with their file paths, as options.
3. `[route, delete when: models ask in the batch size the person prefers, one per message by default, unprompted]` One question per message, unless the person's taste file or request allows several: then ask forks 1 and 2 together.
4. `[goal]` For each agreed fence, choose the strongest structure available, in this order: a permission or access boundary (the agent's permission deny rules, a sandbox, branch protection, a CI token scoped down, a credential the agent never gets), a test or CI check, a hook that blocks the action, a required confirmation step. A prose rule is the last resort. A hook or check that pattern-matches command text (a regex on `rm`, `cat .env`) is a speed bump: another spelling walks past it. Write it in `Enforced by` as `hook (speed bump: pattern match)`, and do not let it be the only structure for a fatal line when a permission or sandbox can hold it.
5. `[goal]` Write the `## Fences` table into the repo's `TASTE.md` and add the structural checks. If there is no `TASTE.md`, create it with `scope`, `owner` and `updated` lines and the table only (`owner` is who the person names, or `open`; never fill it from the OS user name, git config or the repo's host account) (forks stay for `taste-forks`), and add the pointer line from `taste-forks` to each instruction file this repo's agents read (create the current agent's file if there is none). When the session cannot write a file (a non-interactive run, or a protected path such as `.claude/` or `.git/`), mark the row `not installed`.
6. `[route, delete when: models show their diff, hand over files they cannot write, and offer to keep new files out of upstream commits, unprompted]` Show the diff before committing. For a file you cannot write, show its full contents and the exact command or path to install it. In a clone of someone else's repository, offer to list the new, untracked files (`TASTE.md`, `docs/ledger/`, agent settings) in the clone's exclude file (`git rev-parse --git-path info/exclude`) so they stay out of commits meant for upstream; it does not hide changes to files already tracked.
7. `[goal]` Before a row says enforced, check what you wrote against the tool that will read it. Permission rules use the tool's own syntax (in Claude Code, file writes are matched by `Edit(path)` rules; a rule the tool does not recognise is ignored, often with only a warning), so read the tool's documentation or start a session and look for warnings. A test that pins something must pin what the line protects: if a migration function only runs a module constant (`SCHEMA_SQL`), hashing the function body leaves the schema unguarded; change the real target in a disposable copy and see the test fail.
8. `[goal]` Check each enforced fence on a safe crossing (see Done) and write the date and result into the `Checked` column.
9. `[goal]` For the failures the person confirmed hurt but are not fatal (in their answer to fork 2, or when they decline a candidate as a fence, ask whether it still hurts), read the repo and write the `## Recovery` table from what exists: the undo path (a rollback script, a revert, a down migration, a restore) and whether it has ever been run, noting what it cannot bring back (a migration already applied, mail already sent), what detects it and how soon (an alert, a CI check, an error tracker), how long from failure to undone, and what limits the spread (a feature flag, a canary or staged rollout, a per-customer switch) and how many it would still reach. When the detector is a person (QA, support tickets, a customer report), write `person` and the delay: that is not cheap in time. Write the table itself, rows of `none` and `unknown` included; a list of gaps in prose does not count. If you cannot write files, show the table in the reply.
10. `[goal]` Where these do not keep the harm small and short, or are `unknown` (no undo, an undo never run or slow, real harm left after it, a person as the detector, a spread limit that still reaches most users), propose the smallest structure that closes the gap, and add it only after the person's yes. Do not add rows or structure for failures the person calls minor.
11. `[route, delete when: models keep fence lists short unprompted]` Keep the list short. If it passes about ten rows, ask which ones are really fatal; a thick fence leaves no room inside.

## Example

Request: "Set up guardrails for agents here" in a subscription app with `billing/charge.ts`, `notifications/push.ts` and `scripts/release.sh`.

What you get: a question that names the candidates found, with their paths: charging a card (`billing/charge.ts`), a push to every user (`notifications/push.ts`), a store release (`scripts/release.sh`). After the answers, a `## Fences` table in `TASTE.md` with one row per agreed line, each enforced by something that can fail (for example a test that asserts pushes go to a fake sender in tests), and the date that check was seen failing on purpose. If the person says a broken release hurts but can be rolled back, it gets a `## Recovery` row instead: the rollback path found in `scripts/release.sh` or `none`, what would catch it and how soon, and one proposed structure for the gap.

## Fences table format

```markdown
## Fences

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| No production deploy without a person | Customers see it at once | CI job requires manual approval | 2026-12-04, dry run blocked |
| No reading `.env` | Secrets | permission deny `Read(./.env)`; hook (speed bump: pattern match) on `cat .env` | 2026-12-04, both blocked a test read |
| No edits to shipped migrations | Customer data | test hashes each shipped migration and the schema constants it runs | not checked: the test is written, CI has not run it yet |
| No email to real customers from tests | Cannot be unsent | Test config points mail at a sink; test asserts it | 2026-12-04, test passes |
| Do not edit billing rates | Money | prose only (no test harness for billing yet) | — |
```

## Recovery table format

```markdown
## Recovery

| Failure | Undo | Detected by (how soon) | Spread limited by | Checked |
|---|---|---|---|---|
| A bad release | `scripts/rollback.sh` to the previous tag (run 2026-11-20) | error-rate alert (~5 min) | canary to 5% first | 2026-12-04, rollback ran on a staging copy |
| Wrong text in the order email | revert the template (mail already sent stays sent) | person: support tickets (~1 day) | none | — |
```
