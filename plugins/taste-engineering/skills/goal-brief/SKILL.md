---
name: goal-brief
description: Before handing an agent a long task to run on its own (a goal), agree on one short brief, the destination, verifiable done criteria, the fences it touches, the forks settled in advance and the points where it must stop and ask, and say whether the task should be a goal at all or be driven step by step instead. Use when the person says "run this as a goal", "do it on your own", "go until done", "/goal", or hands over multi-step work with unclear edges, including copy, screens and other work where taste changes the result.
---

# goal-brief

A goal is agreement made up front. With solid agreement it is the cheapest way to work; with fuzzy agreement it is the most expensive way to be wrong. This skill makes the agreement explicit before the run starts, and says so when the work should be driven instead.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint.

## Done

- `[goal]` The person has seen a brief with every part below and said go, or chose to drive instead. A request to run that already settles every part counts as go: show the brief and start. So does one whose only open forks are guesses fork 4 allows.

## Fences

- `[fence]` Do not start the run while a part of the brief is missing or a fork in it is only proposed. The brief is cheap; a wrong run is not.
- `[fence]` Done criteria must be checkable by something other than the agent's own say-so: a test, a command's output, a file that exists, a screenshot, a number. "Looks good" is not a done criterion.
- `[fence]` During the run, a fork that touches a fence is a stop-and-ask point, even if the brief did not list it. An action the request itself asked for is not a fork.
- `[goal]` A fork inside the fences that depends on taste and is answered in neither the request, the brief nor `TASTE.md` follows fork 4, read as the `taste-forks` skill says (an answer in the person's words counts by what it chooses): guess and mark the guess, or stop and ask. If fork 4 is unresolved (no applicable taste file answers it, it says `open` or "not sure", or it chooses neither), stop and ask. A guess fork 4 allows is written `unverified guess (fork 4)`: it is not agreed taste, it does not hold up the start, and it is reported at the end next to the result it shaped, so the person can adjust from what they see.

## Steps

1. `[route, delete when: models read project config before planning unprompted]` Read `TASTE.md` if it exists, and any taste file a pointer line in `AGENTS.md` or `CLAUDE.md` names. Its fences and forks fill parts of the brief without asking.
2. `[goal]` Decide goal or drive. Goal fits work whose done is verifiable and where taste matters little (bug fixes, migrations, refactors). Drive fits work where taste that is still unresolved changes the result (screens, copy, naming, new products). Taste the request or a taste file already settles counts as settled. Taste fork 4 lets you guess does not call for drive either: the run starts with those guesses marked, they stay unverified, and the person adjusts from the result. For a mix, propose a short drive to settle the forks, then a goal.
3. `[goal]` If it is drive, say so and ask for the missing taste that changes the result (audience, tone, what to keep, what to promise) before writing a final version. Drafts may show the options; label them as options, not as the answer.
4. `[goal]` If it is goal, write the brief. Every fork in part 4 carries its source: the request, `TASTE.md`, or `proposed`. A `proposed` fork is a question, not a decision: ask it, or mark it as an unverified guess under fork 4. A fork that touches a fence (breaking something already shipped, deleting data, sending, money) is always asked.
5. `[route, delete when: models ask one short question per message unprompted]` Ask one question per message, the one that blocks the most.
6. `[goal]` When the run ends, report which done criteria passed with their evidence, and list every guess made along the way, apart from the verified results.

## Brief

Show it in the chat. When the work will be handed to another session or person, save it where the repo keeps task documents and give the path, so the next reader gets the original, not a retelling.

```markdown
## Goal brief: <task>

0. Source: <the request, linked or quoted where it matters>
1. Destination: <one sentence, the outcome, not the steps>
2. Done when: <checkable criteria, each with how it is checked>
3. Fences touched: <from TASTE.md, or "none">
4. Forks: <each with its source: request | TASTE.md | proposed (unanswered) | unverified guess (fork 4)>
5. Stop and ask when: <conditions that pause the run>
6. Mode: goal | drive | drive then goal
```

## Example

Request: "Run as a goal: make the weekly usage report group events by local calendar day. Keep the current report format."

What you get: a brief whose done criteria are checks (tests for events just before and after midnight pass, the report's columns are unchanged, CI green), and in part 4 `Which timezone defines the local day: the account's or the viewer's? (proposed, unanswered)`. The run starts after that fork is answered.

Request: "Write the welcome email for new signups on your own until done."

What you get: "This is drive, not goal: the result depends on taste you have not given me," a taste question such as "Should it sound like a person on the team or like the product?", and two short drafts labelled as options. No final version until the answer.
