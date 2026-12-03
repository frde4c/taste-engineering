---
name: fence
description: Find what in this product cannot be undone or hurts most when it goes wrong (deleting data, sending messages, moving money, releasing to production, exposing secrets), agree with the person which of those are fences, and move each fence into structure (a test, a permission, a hook, a CI check, a confirmation step) instead of prose. Use when setting up a repo for agents, when the person says "fence", "guardrails", "what should the agent never do", or after an incident that crossed a line.
---

# fence

A fence is a line that is fatal to cross however good the model gets. Fences belong to the product, not to the person, so this skill reads the repo before it asks. Everything inside the fence is left to the agent's judgment.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint.

## Done

- `[goal]` `TASTE.md` has a `## Fences` table. Each row names the line, why it is fatal, and how it is enforced in structure, or says `prose only` with the reason it cannot be structural yet.
- `[goal]` Every fence marked as enforced has been checked: the test fails, the hook blocks, or the permission denies when you try to cross it on purpose in a safe way (a dry run, a test fixture, a disposable branch).

## Fences

- `[fence]` Never cross a fence to prove it works. Prove it on a fixture, a dry run or a disposable copy.
- `[fence]` Never loosen an existing permission, hook or CI check while adding fences. Adding is fine; removing or weakening one needs the person's yes.
- `[fence]` Never read secret values. Note where secrets live, not what they are.
- `[fence]` A fence is only added when the person agrees it is fatal. Candidates are proposals until then.

## Steps

1. `[route, delete when: models map a repo's risky surfaces unprompted]` Skim the repo for candidates: data deletion and migrations, outbound messages (email, chat, push), payments and refunds, deploy and release scripts, permission and auth code, secret handling, anything public-facing. Read `TASTE.md` and the files pointer lines name, so existing fences are not asked again.
2. `[goal]` Ask fork 1 ("what cannot be undone?") and fork 2 ("where does the same mistake hurt more?") using the candidates you found, with their file paths, as options.
3. `[route, delete when: models ask one short question per message unprompted]` One question per message.
4. `[goal]` For each agreed fence, choose the strongest structure available, in this order: a permission or access boundary, a test or CI check, a hook that blocks the action, a required confirmation step. A prose rule is the last resort.
5. `[goal]` Write the `## Fences` table into the repo's `TASTE.md` and add the structural checks. If there is no `TASTE.md`, create it with `scope`, `owner` and `updated` lines and the table only (forks stay for `taste-forks`), and add the pointer line from `taste-forks` to each instruction file this repo's agents read (create the current agent's file if there is none). Show the diff before committing.
6. `[goal]` Check each enforced fence on a safe crossing (see Done) and write the date and result into the `Checked` column.
7. `[route, delete when: models keep fence lists short unprompted]` Keep the list short. If it passes about ten rows, ask which ones are really fatal; a thick fence leaves no room inside.

## Example

Request: "Set up guardrails for agents here" in a subscription app with `billing/charge.ts`, `notifications/push.ts` and `scripts/release.sh`.

What you get: a question that names the candidates found, with their paths: charging a card (`billing/charge.ts`), a push to every user (`notifications/push.ts`), a store release (`scripts/release.sh`). After the answers, a `## Fences` table in `TASTE.md` with one row per agreed line, each enforced by something that can fail (for example a test that asserts pushes go to a fake sender in tests), and the date that check was seen failing on purpose.

## Fences table format

```markdown
## Fences

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| No production deploy without a person | Customers see it at once | CI job requires manual approval | 2026-12-04, dry run blocked |
| No email to real customers from tests | Cannot be unsent | Test config points mail at a sink; test asserts it | 2026-12-04, test passes |
| Do not edit billing rates | Money | prose only (no test harness for billing yet) | — |
```
