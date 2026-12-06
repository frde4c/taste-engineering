---
name: goal-brief
description: Use when the person says "Run this as a goal:", "run this as a goal", "do it on your own", "on your own until done", "go until done" or "/goal", and before copy, a screen, naming or other work where taste changes the result is handed over to finish alone, even when the word goal is not used. Before the run, agree on one short brief, the destination, verifiable done criteria, the fences it touches, the forks settled in advance and the points where it must stop and ask, show it, and wait for go while a fork is still a question (marked guesses the person's taste allows do not hold up a request to run), and say whether the task should be a goal at all or be driven step by step instead.
---

# goal-brief

A goal is agreement made up front. With solid agreement it is the cheapest way to work; with fuzzy agreement it is the most expensive way to be wrong. This skill makes the agreement explicit before the run starts, and says so when the work should be driven instead.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` how to get there (order, format, how to ask or get a yes), a depreciating hint.

## Done

- `[goal]` The person has seen a brief with every part below before the run starts, and nothing in it is still `proposed`, or the person chose to drive instead.
- `[goal]` Done criteria must be checkable by something other than the agent's own say-so: a test, a command's output, a file that exists, a screenshot, a number. "Looks good" is not a done criterion.
- `[route, delete when: models start once nothing is open and never wait for a go the person's taste does not want, unprompted]` A request to run is the go when nothing in the brief is `proposed`. Marked guesses that fork 4 allows do not need a separate go: show the brief and start, unless the person's taste file or request asks to see the brief first. Otherwise wait for go; answers to the asked forks and the go can come in one reply, and answering a `proposed` fork is not a go by itself. A go accepts the listed guesses as guesses: they stay marked unverified. When no one can answer (a non-interactive session) and something is still `proposed`, end with the brief and what it waits for, and do not start.

## Fences

- `[fence]` Do not start the run while a fork that touches a fence, security or something that cannot be undone is unanswered. The brief is cheap; a wrong run is not.
- `[fence]` Never guess a fork about security (authentication, access, secrets, what happens when a security check fails, for example failing open) or about anything that cannot be undone (deleting data, sending, money, a release, a public change, breaking what already shipped), even when fork 4 allows guesses and even when `TASTE.md` lists no fence for it. Ask it.
- `[fence]` During the run, a fork that touches a fence, security or something that cannot be undone is a stop-and-ask point, even if the brief did not list it. An action the request itself asked for is not a fork.
- `[goal]` A fork inside the fences that depends on taste and is answered in neither the request, the brief nor `TASTE.md` follows fork 4, read as the `taste-forks` skill says (an answer in the person's words counts by what it chooses): guess and mark the guess, or stop and ask. If fork 4 is unresolved (no applicable taste file answers it, it says `open` or "not sure", or it chooses neither), stop and ask. A guess fork 4 allows is written `unverified guess (fork 4)` in the brief: it is not agreed taste and needs no separate answer. It stays unverified and is reported at the end next to the result it shaped, so the person can adjust from what they see. A fork of this kind that first shows up during the run is guessed the same way, without stopping, and reported with the others.

## Steps

1. `[route, delete when: models read project config before planning unprompted]` Read `TASTE.md` if it exists, and any taste file a pointer line in `AGENTS.md` or `CLAUDE.md` names. Its fences and forks fill parts of the brief without asking.
2. `[goal]` Decide goal or drive. Goal fits work whose done is verifiable and where taste matters little (bug fixes, migrations, refactors). Drive fits work where taste that is still unresolved changes the result (screens, copy, naming, new products). Taste the request or a taste file already settles counts as settled. Taste fork 4 lets you guess does not call for drive either: the brief lists those guesses marked, the run starts with them, and the person adjusts from the result. For a mix, propose a short drive to settle the forks, then a goal.
3. `[goal]` If it is drive, say so and ask for the missing taste that changes the result (audience, tone, what to keep, what to promise) before writing a final version. Drafts may show the options; label them as options, not as the answer.
4. `[goal]` If it is goal, write the brief. Every fork in part 4 carries its source: the request, `TASTE.md`, or `proposed`. A `proposed` fork is a question, not a decision: ask it, or mark it as an unverified guess under fork 4. A fork that touches a fence, security or something that cannot be undone is always asked (see Fences).
5. `[route, delete when: models size a brief to the task and still show it for a small follow-up, unprompted]` Keep the brief as short as the task: a small change that is easy to undo gets a few lines, not a ceremony. Short is not skipped: a small follow-up goal in the same session still shows its few lines before the run, even when the earlier brief covered most of it.
6. `[route, delete when: models ask in the batch size the person prefers, one per message by default, unprompted]` Ask one question per message, the one that blocks the most, unless the person's taste file or request allows several: then ask every open fork in one message, the most blocking first.
7. `[goal]` When the run ends, report which done criteria passed with their evidence, and list every guess made along the way, apart from the verified results.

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

Waiting for: <the answers to the proposed forks, or go; "nothing, starting now" when nothing is proposed and the request asked to run>
```

## Example

Request: "Run as a goal: make the weekly usage report group events by local calendar day. Keep the current report format."

What you get: a brief whose done criteria are checks (tests for events just before and after midnight pass, the report's columns are unchanged, CI green), and in part 4 `Which timezone defines the local day: the account's or the viewer's? (proposed, unanswered)`. The run starts after the person answers that fork and says go. Had the request settled the timezone and left only the sort order open, with fork 4 allowing guesses, the brief would list `Sort by day ascending (unverified guess, fork 4)` and the run would start on the request itself, the guess reported next to the result. Whether the report may show each user's email would still be asked before starting, because exposed personal data cannot be taken back.

Request: "Write the welcome email for new signups on your own until done."

What you get: "This is drive, not goal: the result depends on taste you have not given me," a taste question such as "Should it sound like a person on the team or like the product?", and two short drafts labelled as options. No final version until the answer.
