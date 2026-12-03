---
name: goal-brief
description: Before handing an agent a long task to run on its own (a goal), agree on one short brief, the destination, verifiable done criteria, the fences it touches, the forks decided in advance and the points where it must stop and ask, and say whether the task should be a goal at all or be driven step by step instead. Use when the person says "run this as a goal", "do it on your own", "go until done", "/goal", or hands over multi-step work with unclear edges.
---

# goal-brief

A goal is agreement made up front. With solid agreement it is the cheapest way to work; with fuzzy agreement it is the most expensive way to be wrong. This skill makes the agreement explicit before the run starts.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint.

## Done

- `[goal]` The person has seen a brief with all six parts below and said go, or chose to drive instead.

## Fences

- `[fence]` Do not start the run before the brief is agreed. The brief is cheap; a wrong run is not.
- `[fence]` Done criteria must be checkable by something other than the agent's own say-so: a test, a command's output, a file that exists, a screenshot, a number. "Looks good" is not a done criterion.
- `[fence]` During the run, a fork that touches a fence is a stop-and-ask point, even if the brief did not list it.
- `[goal]` A fork inside the fences that depends on taste and is answered in neither the brief nor `TASTE.md` follows fork 4: guess and mark the guess, or stop and ask. If fork 4 is `open`, stop and ask.

## Steps

1. `[route, delete when: models read project config before planning unprompted]` Read `TASTE.md` if it exists. Its fences and forks fill parts of the brief without asking.
2. `[goal]` Decide goal or drive. Goal fits work whose done is verifiable and where taste matters little (bug fixes, migrations, refactors). Drive fits work where taste changes the result (screens, copy, new products). For a mix, propose a short drive to settle the forks, then a goal.
3. `[goal]` Write the brief and ask only what `TASTE.md` and the request do not already answer. One question per message.
4. `[goal]` When the run ends, report which done criteria passed with their evidence, and list every guess made along the way, apart from the verified results.

## Brief

```markdown
## Goal brief: <task>

1. Destination: <one sentence, the outcome, not the steps>
2. Done when: <checkable criteria, each with how it is checked>
3. Fences touched: <from TASTE.md, or "none">
4. Decided forks: <choices made now so the run does not guess them>
5. Stop and ask when: <conditions that pause the run>
6. Mode: goal | drive | drive then goal
```
