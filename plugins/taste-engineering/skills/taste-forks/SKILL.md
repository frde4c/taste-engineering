---
name: taste-forks
description: Ask the person a few fork-in-the-road questions about how they want agents to work (ask or guess when unclear, which failure they hate more, what needs their sign-off, when a mistake becomes a rule) and record the answers in TASTE.md, so later work follows their taste instead of the most likely default. Use when no TASTE.md exists yet, when the person says "interview me", "set my defaults", "taste" or "how should you work with me", or when a task reaches a taste-dependent fork that TASTE.md does not answer.
---

# taste-forks

Taste is information only the person can give. Without it the agent falls back to the most likely answer. This skill turns that information into a file every later task can read.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` a depreciating hint (see the `erase-test` skill).

## Done

- `[goal]` `TASTE.md` has a `## Forks` table where every fork in scope is answered in the person's own words or marked `open`, and the person has seen the table.

## Fences

- `[fence]` Never write an answer the person did not give. Unsure means `open`, not a sensible default.
- `[fence]` Never overwrite another layer's answers. A personal file does not edit a team file; a team file does not edit company policy. If an answer would cross an upper layer's fence, or it is unclear which layer owns a fork, show both and ask.
- `[fence]` Never ask for or open secrets, credentials or personal data. Do not read `.env`, key or credential files to phrase a question.
- `[fence]` The only edit to `AGENTS.md` / `CLAUDE.md` is one pointer line, shown to the person before it is added.

## Steps

1. `[route, delete when: models check for existing config files unprompted]` Read `TASTE.md`, `AGENTS.md` and `CLAUDE.md` if they exist. Do not re-ask what is answered. Say in one line what you found.
2. `[route, delete when: models phrase questions in the repo's own terms unprompted]` Skim the README, top-level folders and recent commit titles, so options can be phrased in this repo's words ("a change to the checkout flow", not "a risky change").
3. `[goal]` Ask fork 0 first, then forks 3 and 4. Leave forks 5–8 until real work reaches them (step 6).
4. `[route, delete when: models ask one short question per message unprompted]` One question per message: one plain sentence, two or three one-line options, and "not sure".
5. `[goal]` Record each answer in the person's words with the date, then show the table and fix only what they point at.
6. `[goal]` During later work, when a decision depends on taste and `TASTE.md` has no answer, ask that one fork at that moment and append it. Do not rerun the interview.

## Forks

Forks 1 and 2 (what cannot be undone, where a mistake hurts more) belong to the product, so the `fence` skill asks them.

| # | Fork | Options | When |
|---|---|---|---|
| 0 | Whose taste is this? | personal · team · company | first |
| 3 | Which failure do you hate more? | being asked needlessly · not asked and plausibly wrong | first |
| 4 | Unclear inside the fence? | guess and mark the guess · stop and ask | first |
| 5 | What must I check with you first? | by kind of work · by whether it can be undone · by who asked for it | when met |
| 6 | Same mistake again: what changes? | more instructions · a structural block · wait for the next model | when met |
| 7 | How many repeats before a record becomes a rule? | a number · "when it does real damage" · not sure | when met |
| 8 | When do route instructions get deleted? | every model change · when they get in the way · not sure | when met |

## TASTE.md

- `[goal]` Write it where its layer lives: `TASTE.md` at the repository root for a team, the agent's global config folder for one person (for example `~/.claude/TASTE.md` or `~/.codex/TASTE.md`), and the company's shared policy repository for a company.
- `[goal]` Add one pointer line to the instruction file of the same layer (`AGENTS.md` or `CLAUDE.md` in the repo, or the global one for a person), naming the file's actual path.
- `[fence]` Layers stack: every layer's fences apply, and a lower layer only sets taste inside the upper layers' fences. For a fork answered in several layers, the closest layer wins unless it would cross an upper layer's fence.

```markdown
Read TASTE.md (path: ./TASTE.md) before deciding anything that depends on taste or touches a fence.
```

```markdown
# Taste

- scope: team
- owner: <who answers for this layer>
- updated: 2026-12-04

## Fences

(written by the `fence` skill)

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 3 | Which failure do you hate more? | Not being asked and getting it plausibly wrong | 2026-12-04 |
| 4 | Unclear inside the fence | open | 2026-12-04 |
```
