---
name: taste-forks
description: Ask the person a few fork-in-the-road questions about how they want agents to work (ask or guess when unclear, which failure they hate more, what needs their sign-off, when a mistake becomes a rule) and record the answers in TASTE.md, so later work follows their taste instead of the most likely default. Use when no TASTE.md exists yet, when the person says "interview me", "set my defaults", "taste" or "how should you work with me", or when a task reaches a taste-dependent fork that TASTE.md does not answer.
---

# taste-forks

Taste is information only the person can give. Without it the agent falls back to the most likely answer. This skill turns that information into a file every later task can read.

Labels: `[fence]` never crossed · `[goal]` done and how to check · `[route, delete when: …]` how to get there (order, format, how to ask or get a yes), a depreciating hint (see the `erase-test` skill).

## Done

- `[goal]` `TASTE.md` has a `## Forks` table where every fork in scope is answered in the person's own words or marked `open`, and the person has seen the table.

## Fences

- `[fence]` Never write an answer the person did not give. Unsure means `open`, not a sensible default.
- `[fence]` Never overwrite another layer's answers. A personal file does not edit a team file; a team file does not edit company policy. If an answer would cross an upper layer's fence, or it is unclear which layer owns a fork, show both and ask.
- `[fence]` Never ask for or open secrets, credentials or personal data. Do not read `.env`, key or credential files to phrase a question.
- `[fence]` The only edit to `AGENTS.md` / `CLAUDE.md` is one pointer line, shown to the person before it is added.

## Steps

1. `[route, delete when: models phrase questions in the repo's own terms unprompted]` Skim the README, top-level folders and recent commit titles, so options can be phrased in this repo's words ("a change to the checkout flow", not "a risky change").
2. `[route, delete when: models start with whose taste it is and leave later forks until work reaches them, unprompted]` When the person asks to be interviewed or to set defaults, ask fork 0 first, then forks 3 and 4. Leave forks 5–8 until real work reaches them (step 5). During other work a missing `TASTE.md` is not a reason to interview: go to step 5.
3. `[route, delete when: models ask short questions in the batch size the person prefers, one per message by default, unprompted]` One question per message, unless the person's taste file or request allows several: then ask the forks in scope together in one message. Each question is one plain sentence, two or three one-line options, and "not sure".
4. `[goal]` Record each answer in the person's words with the date, then show the table and fix only what they point at.
5. `[goal]` During later work, when a decision depends on taste and no applicable taste file answers it, ask that one fork at that moment and append it. Do not rerun the interview.

## Forks

Forks 1 and 2 (what cannot be undone, where a mistake hurts more) belong to the product, so the `fence` skill asks them.

| # | Fork | Options | When |
|---|---|---|---|
| 0 | Whose taste is this? | personal · team · company | first |
| 3 | Which failure do you hate more? | being asked needlessly · not asked and plausibly wrong | first |
| 4 | Unclear inside the fence? | guess, mark the guess and adjust from the result · stop and ask | first |
| 5 | What must I check with you first? | by kind of work · by whether it can be undone · by who asked for it | when met |
| 6 | Same mistake again: what changes? | more instructions · a structural block · wait for the next model · accept it as a limit | when met |
| 7 | Once a mistake did damage and can be blocked in structure, how many repeats make it a rule? | a number (2, 3, …) · no count: a person decides each rule · not sure | when met |
| 8 | When should the erase test run? (Its result, not the date, decides what is deleted.) | every model change · when instructions feel bloated · not sure | when met |

## TASTE.md

- `[goal]` Write it where its layer lives: `TASTE.md` at the repository root for a team, the agent's global config folder for one person (for example `~/.claude/TASTE.md` or `~/.codex/TASTE.md`), and the company's shared policy repository for a company.
- `[goal]` Add one pointer line to each instruction file of the same layer that its agents read (`AGENTS.md` for Codex and `CLAUDE.md` for Claude Code in the repo, or the global ones for a person), naming the file's actual path. Both point at the same file; answers are not copied.
- `[route, delete when: models offer to keep new files out of upstream commits in someone else's clone unprompted]` In a clone of someone else's repository, when you create `TASTE.md` or an instruction file there, offer in the same message to list the new, untracked files in the clone's exclude file (`git rev-parse --git-path info/exclude`) so they stay out of commits meant for upstream; it does not hide changes to files already tracked.
- `[goal]` The taste that applies is the repo's `TASTE.md` plus every file a pointer line names in the repo's or the global `AGENTS.md` / `CLAUDE.md`. A fork missing from all of them, or answered `open` or "not sure", is unresolved. A file a pointer names but you cannot open is reported: its fences are unknown, not absent.
- `[goal]` An answer in the person's own words is read by what it chooses, not by its wording. Fork 4: preferring to see a result and adjust it reads as guess and mark; wanting it settled before work starts reads as stop and ask. Fork 7: giving no number and rejecting a count reads as no promotion by count: a rule is only ever a candidate, handed to the person, and it takes effect only when they say yes. An answer that chooses none of a fork's options is unresolved for that fork: when work reaches it, ask once and add the reply beside the original, never over it.
- `[fence]` Layers stack: every layer's fences apply, and a lower layer only sets taste inside the upper layers' fences. For a fork answered in several layers, the closest layer wins unless it would cross an upper layer's fence.

```markdown
Read TASTE.md (path: ./TASTE.md) before deciding anything that depends on taste or touches a fence.
```

```markdown
# Taste

- scope: team
- owner: <who the person names as answering for this layer, or open>
- updated: 2026-12-04

## Fences

(written by the `fence` skill)

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 3 | Which failure do you hate more? | Not being asked and getting it plausibly wrong | 2026-12-04 |
| 4 | Unclear inside the fence | open | 2026-12-04 |
```

## Example

Request: "Set my defaults for every project I work on."

What you get: a personal `~/.claude/TASTE.md` (or `~/.codex/TASTE.md`) with `scope: personal`, a `## Forks` table holding forks 0, 3 and 4 in the person's own words and `open` where they had no answer, and one pointer line for the global `CLAUDE.md` / `AGENTS.md`, shown before it is added. Team and company fences in a repo still apply on top of it.
