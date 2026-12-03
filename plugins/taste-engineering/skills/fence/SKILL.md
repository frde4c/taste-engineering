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

1. `[route, delete when: models map a repo's risky surfaces unprompted]` Skim the repo for candidates: data deletion and migrations, outbound messages (email, chat, push), payments and refunds, deploy and release scripts, permission and auth code, secret handling, anything public-facing.
2. `[goal]` Ask fork 1 ("what cannot be undone?") and fork 2 ("where does the same mistake hurt more?") using the candidates you found as options. One question per message.
3. `[goal]` For each agreed fence, choose the strongest structure available, in this order: a permission or access boundary, a test or CI check, a hook that blocks the action, a required confirmation step. A prose rule is the last resort.
4. `[goal]` Write the `## Fences` table into `TASTE.md` and add the structural checks. Show the diff before committing.
5. `[route, delete when: models keep fence lists short unprompted]` Keep the list short. If it passes about ten rows, ask which ones are really fatal; a thick fence leaves no room inside.

## Fences table format

```markdown
## Fences

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| No production deploy without a person | Customers see it at once | CI job requires manual approval | 2026-12-04, dry run blocked |
| No email to real customers from tests | Cannot be unsent | Test config points mail at a sink; test asserts it | 2026-12-04, test passes |
| Do not edit billing rates | Money | prose only (no test harness for billing yet) | — |
```
