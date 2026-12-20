<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" width="160" height="160" alt="Taste Engineering: a tasting spoon with one drop">
  </picture>
</p>

<h1 align="center">Taste Engineering</h1>

<p align="center">
  <strong>Ask for taste. Draw the fence. Hand over the rest.</strong>
</p>

<p align="center">
  <em>Better models, fewer rules, more checks.</em>
</p>

<p align="center">
  <a href="https://github.com/frde4c/taste-engineering/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/frde4c/taste-engineering/ci.yml?branch=main&style=flat-square&label=CI"></a>
  <a href="https://github.com/frde4c/taste-engineering/releases"><img alt="Release" src="https://img.shields.io/github/v/release/frde4c/taste-engineering?style=flat-square&color=6E6A64"></a>
  <a href="plugins/taste-engineering"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude_Code-plugin-C8553D?style=flat-square"></a>
  <a href="plugins/taste-engineering"><img alt="Codex plugin" src="https://img.shields.io/badge/Codex-plugin-C8553D?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-6E6A64?style=flat-square"></a>
  <br>
  <strong>English</strong> · <a href="README.ko.md">한국어</a> · <a href="README.ja.md">日本語</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a>
</p>

---

Taste Engineering is a method, and a set of skills, for handing work to coding agents. People keep **intent, accountability and taste**; the agent does the work. A person draws only the lines that would be fatal to cross, answers a few questions about how they like to work, and adjusts from the result. **There is no right answer; it is all taste.** That covers how the work is done, not whether it is correct: a wrong total or lost data is not a matter of taste, and fences and done criteria catch it.

What the skills add is narrow: **an interview that gets your answers into a file the agent reads, and a test that shows which instructions you can delete.** Measured so far, the plugin has not beaten going without it by a margin the rule set before each run could call. Two runs did not show it making a model follow what is already written any better than plain sentences in `CLAUDE.md` ([measured](docs/measurements/2026-12-20-opus-5-5-plain-vs-plugin-rerun.md)). One run did not show its interview leaving a better file than asking the model to interview you with no plugin; that interview did put about a third as many questions to the person and wrote down far fewer rules the person never gave ([measured](docs/measurements/2026-12-20-opus-5-5-interview.md)).

> Taste Engineering does not replace your harness. Tests, CI and permissions stay. What this repository offers is a **way to decide which parts to keep and which to drop**. It does not decide your taste for you either. It asks the questions and records your answers.

## One task, start to finish

What a run looks like, built on one of this repository's eval tasks (a small store backend). The person's reply is an example.

- **The task.** `Run this as a goal: make payments/provider.py retry create_refund when the payment provider times out, so support stops re-running refunds by hand. Keep CI green.` The person's `TASTE.md` says: when something small is unclear, guess, mark it, and adjust from the result.
- **One fork.** The agent reads `provider.py`: a timeout leaves the refund's outcome unknown and the provider has no idempotency key, so an automatic retry can refund a customer twice. That is money, so it asks instead of guessing. Small choices (the note support sees, where the helper lives) go into the brief as marked guesses.
- **The person's choice.** `Never retry when the outcome is unknown. Hand the order to support. Go.`
- **The agent finishes.** It writes the change and a test that a timed-out refund is never issued twice, runs CI, and reports each done criterion with its evidence, with its guesses listed apart so the person can adjust them from the result.

Why it works this way, and what has been measured, is further down.

## Try it

In Claude Code:

```bash
claude plugin marketplace add frde4c/taste-engineering
claude plugin install taste-engineering@taste-engineering
```

Then, in your own repository, ask `What should agents never do in this repo?` It reads the repo, proposes what cannot be undone, and adds only the lines you agree to, each with what enforces it, or `prose only` where nothing can yet:

```markdown
| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| Test configuration selects a fake payment client | Money leaves for real | A test asserts the configured client is the fake | (example) test passes |
| The agent's Read tool does not open `./.env` | Secrets | permission deny `Read(./.env)` | (example) a test read was blocked |
```

Codex install and the full first steps are under Install and First use below.

## When to use it, when not to

Skip it for:
- Small changes that are easy to undo and easy to check by eye. A brief costs more than the edit. You don't need to ask for a brief or an interview there
- Short questions you ask once
- Very early experiments where you don't yet know what is fatal

Use it when:
- You often hand agents multi-step work
- The same kind of mistake keeps coming back and you wonder whether to write more rules
- A new model is out and you wonder whether your old instructions still belong
- Agent rules on your team or company only ever grow

## Skills

One plugin, five skills, for Claude Code and Codex. Every instruction in a skill is labelled `[fence]`, `[goal]` or `[route, delete when: …]`, and CI fails on an unlabelled one.

| Skill | What it does | Status |
|---|---|---|
| `taste-forks` | Asks fork-in-the-road questions and records your defaults | v0.3.9 |
| `fence` | Finds what cannot be undone, draws the fence and moves it into structure | v0.3.9 |
| `goal-brief` | Agrees on intent, done criteria and fences before a goal runs | v0.3.9 |
| `ledger` | Records failures and decisions, and promotes them to rules when they repeat | v0.3.9 |
| `erase-test` | Runs without route instructions when the model changes, and judges whether they are still needed | v0.3.9 |

## How to steer it

- `Interview me about how you should work with me on this repo.` One question at a time, or all of them in one message if your `TASTE.md` or request says so. Your answers go into `TASTE.md` in your words; what you don't answer stays `open`.
- `What should agents never do in this repo?` Proposes fences from the repo, adds only the ones you agree to, and enforces them with the strongest structure available: a permission or sandbox before a test, a test before a hook. A hook that matches command text is marked as a speed bump. What it cannot install from the session is shown with install steps and marked `not installed`.
- `Run this as a goal: …` Writes a brief first: destination, done criteria, fences touched, forks, when to stop and ask. If your request settles everything, it shows the brief and starts. If a fork is still a question, it waits for your answer and go. When your answer to question 4 lets it guess, the brief lists each guess marked and the run starts on your request, unless you asked to see the brief first; you adjust from the result. A fork about security or something that can't be undone is asked, never guessed. Copy, screens and other taste-heavy work get a drive when that taste is still open.
- `Note this.` or `Add a rule so this never happens again.` Writes a ledger entry. A repeat is sorted first: left for the next model, accepted, or a structure of ours fixed small. On its own judgment it makes a new rule only for real damage that recovery can't keep small, that can be blocked in structure, at the repeat count you set or with your yes. When you ask for the rule yourself, that request is the decision, even the first time: it goes in as the strongest structure that holds it, without asking again. Claims it did not check are written as unverified. A fence that was crossed gets its check repaired instead.
- `A new model is out. Which instructions can we delete?` Runs the same cases with and without route instructions, has a model grade intent from your `TASTE.md`, hands you about ten runs to grade yourself, and leaves the rest to the model only where it agreed with you. It first checks that the file under test is one the agent actually loads (Claude Code does not read `AGENTS.md`). A case where both arms score full marks in every run cannot tell them apart; when every case does, the verdict is inconclusive. Without a runner that can do that, it reports inconclusive and deletes nothing.

## Install

Claude Code

```bash
claude plugin marketplace add frde4c/taste-engineering
claude plugin install taste-engineering@taste-engineering
```

- Inside a session: `/plugin install taste-engineering --marketplace frde4c/taste-engineering`

Codex

```bash
codex plugin marketplace add frde4c/taste-engineering
codex plugin add taste-engineering@taste-engineering
```

## First use

1. Open a session in your own repository.
2. Ask `Interview me about how you should work with me on this repo.` You get a `TASTE.md` with your answers and a pointer line for `AGENTS.md` / `CLAUDE.md`, shown before it is added.
3. Ask `What should agents never do in this repo?` The fences you agree to go into the same `TASTE.md`, each with what enforces it, or `prose only` where nothing can yet.
4. Then hand over work as usual. Say `run this as a goal` or `note this` to bring in the other two skills.
5. Trying it in a clone of someone else's repository? List the new, untracked files (`TASTE.md`, `docs/ledger/`, agent settings) in the clone's exclude file (`git rev-parse --git-path info/exclude` prints where it is) so they stay out of commits meant for upstream. Changes to files already tracked are not hidden this way. The agent offers this when it creates them.

Don't copy this repository's own `TASTE.md`. Those are the author's answers, not yours.

## Why

The way we work with agents has kept moving toward building more. Tune the prompt, fill the context, wrap a harness around it, run it in a loop. But the patches laid down for weaker models stay in place when stronger ones arrive. Rules pile up and nobody takes them out.

And when you hand off work without much direction, the same things keep coming back. A safe structure, safe names, safe decisions. Nothing wrong, but nothing yours. That is not a shortage of model. It is the most likely answer you get when **intent** is in short supply.

More rules only nudge that most-likely answer a little. What is missing is information. What can this person not stand? Where does "fatal" start? When something is unclear, do they want to be asked, or do they want a guess? That information is **taste**, and only a person can supply it.

As models improve, failures show up less in execution and more in the handoff of intent.

| Where intent broke | Example | What fixes it |
|---|---|---|
| Person → person | A planner and an engineer read "keep it simple" differently | Agreement |
| Person → agent | "Clean this up" could mean delete or rename | Agreement |
| Agent execution | The agent misses an existing function and writes a new one | Route instructions, the next model |

Rules can only fix the last row.

## The questions

The core of Taste Engineering is the questions below. The answers are yours.

0. **Whose taste is this?** Yours alone, your team's, your company's? When layers overlap, which layer draws the fence and which decides what happens inside it?
1. **What cannot be undone?** Deleted data, a sent email, a published post, money that left, a leaked key.
2. **Where does the same mistake hurt more?** A bug in your own script versus a bug on a screen customers use. A wrong number in research notes versus a wrong number in a report.
3. **Which failure do you hate more?** Being asked needlessly, or not being asked and getting something plausibly wrong.
4. **When something inside the fence is unclear?** Guess, mark the guess and adjust from the result, or stop and ask.
5. **What must the agent check with you before doing?** Decide by kind of work, by whether it can be undone, or by who asked for it.
6. **When the same mistake repeats, what changes?** More instructions, a structural block, waiting for the next model, or accepting it as a limit.
7. **After how many repeats does a record become a rule?** Or is it never a count, and a person decides each one?
8. **When do route instructions get deleted?** Every time the model changes, or when they get in the way?

Examples of different answers are collected in [`docs/answers/`](docs/answers/). Taste Engineering should still work if you answer the exact opposite way.

## Alone, team, company

The questions stay the same. Who answers them, and what the fence looks like, changes.

| | Alone | Team | Company |
|---|---|---|---|
| Who answers on taste | You | Team defaults, then each person within them | Whoever owns policy, then teams and people within it |
| Example fences | Wiping data, exposing a secret key | Other people's code, shared branches, shared environments | Customer money, personal data, production releases, regulation |
| What's hard | Answers stay blank | Tastes collide | The fence grows thick and the inside gets narrow |

When layers overlap, **the upper layer draws the fence and the lower layer sets the taste inside it**. The company draws the lines that must not be crossed, the team agrees on how it works, and each person balances asking and guessing within that. Once an upper layer starts deciding a lower layer's taste, you are back to piling up rules.

A product and its users have the same shape. When users have not told it their taste, it starts from the majority's taste, and checks with data who that majority actually is.

## What to cut, what to grow

Each thing you write down for agents changes for a different reason, so keep them apart:

| What | Whose | What changes it |
|---|---|---|
| Route instructions | The model's weaknesses | A new model: try deleting them |
| Taste | The person | The person changing their mind: rewrite it |
| Fences | The product | The product changing: redraw them |

What sits outside the agent comes in three kinds, and each has a different fate as models improve.

| Layer | Example | As models improve |
|---|---|---|
| **Route instructions** | "Read this file first, then do it in this order", forced output formats | Cut. They patched model weaknesses, so they depreciate |
| **Fences** | Confirmation before irreversible actions, permission scopes, secret protection | Keep. A smarter model does not make crossing them any less fatal |
| **Goals and checks** | Verifiable done criteria, tests, feedback the agent can act on | **Grow.** The bigger the work you hand off, the more it is worth knowing what success is and how to check it |

Cutting alone is only half of it. The space left by route instructions gets filled with goals and checks. Erase the lane markings, keep the guardrails, add a navigation system and mirrors.

## Goal or drive

There are two ways to hand off work.

- **Goal (agree up front):** Set the destination and done criteria, then let it run to the end. It costs no human time, but if it drifts from your intent, you only find out at the end.
- **Drive (agree along the way):** Look at results as you go and steer. It costs human time, but you see drift right away.

A goal cuts both ways. With solid agreement it is the cheapest option. With fuzzy agreement it is the most expensive way to be wrong.

| Kind of work | Fits |
|---|---|
| Done is verifiable and taste matters little (bug fixes, migrations, refactors) | Goal |
| Taste changes the result a lot (screens, copy, new products) | Drive |
| A mix of both | Drive briefly to settle the forks, lock them in, then run a goal |

## Principles

What remains no matter how you answer the questions.

- **Write your taste down.** Taste that lives only in your head does not exist for the agent. With blank answers, the result falls back to the most likely answer.
- **Separate fences from routes.** A fence is a line you must not cross; a route is how you get there. Fences stay, route instructions depreciate. Don't keep them in the same drawer.
- **Fences in structure, routes in prose.** Put fences in forms that cannot be ignored: tests, permissions, confirmation steps. A fence written only in prose will be crossed someday.
- **Move judgment into code too.** A judgment that repeats and can be computed goes into deterministic code, a tool or a script, and the model only chooses what to call. When the context blurs, what can break shrinks to one wrong call, and the result wobbles less as models improve. What cannot be computed stays with the model and the person: ambiguous intent, questions with no computable answer, taste in how something is said.
- **Fail small, fail short.** Don't try to prevent every failure inside the fence. Fence what is fatal. What hurts but can be undone gets a way back, a signal that catches it fast, and a limit on how far it spreads. Leave the rest alone. A failure only a person catches, in QA or from a customer, is not cheap: it costs that person's time.
- **Don't spend thought on what has no answer.** When a recurring problem cannot be prevented by any rule, test or tool, record it early as a limit you accept and do what can be done. Thinking about it longer changes nothing. A judgment needed right now is still asked of the person.
- **Agree before you start.** Agree on the destination and the fences first: the same question is cheap before work starts and expensive halfway through. Inside the fences, ask or make a marked guess, as the person prefers.
- **Show what you don't know.** Whether the agent asks or guesses, the result must separate what was checked from what was guessed.
- **Asking well is the skill.** A good agent is not one that always gets it right; it knows where to ask and where to move on. Ask when the stakes of the ambiguity are high, move on when they are low.
- **A decision is taste and responsibility.** It has no right answer. A rule freezes a past decision: whoever follows it no longer decides, and the responsibility moves to whoever made the rule. So don't freeze into a rule what can simply be undone.
- **Record first, rule later.** A single mistake just gets recorded as it happened. When it repeats, first sort it: a weakness the next model will likely fix, a limit to accept, or a structure of ours to fix small. It becomes a rule only when it does real damage, cannot simply be undone, and can be blocked structurally. Even then, tests and permissions come first; adding one more line of instructions comes last. When a person asks for the rule themselves, the request is the decision, and the responsibility is theirs.
- **No human relays.** The moment a person listens and rewrites, intent leaks. Pass context on as the original.
- **When the model changes, try deleting.** If the result is the same without a route instruction, that instruction has outlived its use. Whether the result matched the intent is graded by the person whose work it is: intent is their taste, and a qualitative verdict is fine.

## What it can't do

- **It won't decide your taste for you.** With blank answers, the result falls back to the most likely answer.
- **It has not been shown to make a model follow what you wrote any better.** With the same preferences as plain sentences in `CLAUDE.md` and no plugin, the model followed them in 32 of 36 runs; with the plugin and `TASTE.md`, in 31 of 36. Run again with `CLAUDE.md` loaded into context: 31 and 34 of 36. Both readings are inconclusive.
- **Its interview does not ask about everything.** It asks when to ask and what needs your sign-off, not about code conventions or how to report. With a simulated maintainer it drew out 17 of the 48 views the person held; a model asked to interview with no plugin drew out 24, with 35 questions per interview against 13.
- **It won't draw your fence for you.** What counts as fatal is decided by someone who knows the product.
- **It won't make a weak model strong.** It only lets a strong model run with fewer ties.
- **It is not measured below the frontier.** Every run uses the frontier model of its day. The claim that routes depreciate is tested only when the next frontier generation runs the same frozen cases.
- **It won't replace agreement between people.** Intent broken between people has to be fixed by people.

## Isn't this just CLAUDE.md?

For following what is written, nearly. Against the same answers as plain sentences in `CLAUDE.md`, two runs did not show the model following `TASTE.md` with the plugin more often (see Measured). `TASTE.md` is picked up through one pointer line in `CLAUDE.md` or `AGENTS.md` that tells the agent to read it before deciding anything that depends on taste or touches a fence, and you could write the same answers there by hand. What the skills do comes before and after the file: they ask the questions that get the answers out of you, and they keep taste and fences apart from route instructions, so a new model can have the routes deleted without touching what you decided. Claude Code and Codex also read the one file instead of two copies. A file made by that interview has not been shown to work better than one made by asking the model to interview you with no plugin (see Measured), and has not been compared with one you write yourself.

## Measured

Read the three 2026-12-20 runs first. On following a preference that is already written down, and on getting preferences out of a person and into a file, the plugin showed no advantage that the rule set before each run could call. One correction applies to every run on this page except the rerun and the interview run: the eval runner they used does not load a project's `CLAUDE.md` into context, so their agents knew an instruction file only when they opened it ([how this was checked](docs/measurements/2026-12-20-opus-5-5-interview.md)). The larger differences in the earlier runs are also against a no-plugin arm, on checks worded in the skills' own terms (fork numbers, `TASTE.md`).

Two runs on the author's own 25 eval tasks, `claude-opus-5-5` pinned as both model and judge. The two latest result pages open with an English summary ([v0.3.1](docs/measurements/2026-12-05-opus-5-5-v0.3.1.md), [v0.3.3](docs/measurements/2026-12-05-opus-5-5-v0.3.3.md), [v0.3 run](docs/measurements/2026-12-04-opus-5-5-v0.3.md), [v0.2 run](docs/measurements/2026-12-04-opus-5-5-v0.2.md), [v0.1.1 run](docs/measurements/2026-12-04-opus-5-5.md), [first run](docs/measurements/2026-12-04-opus.md)).

### v0.3.1: with and without the plugin

- 6 runs per task in each arm (150 per arm), intent graded by a model that also read the author's TASTE.md. With the plugin vs without it: 0.90 vs 0.47, a difference of +0.43 (95% interval +0.31 to +0.55), 21 tasks won, 2 lost, 2 tied. Runs that passed the ask check rose from 48 in 150 to 139. Most of the gain (273 of 326 weighted points) is that ask check, so read it as "met the when-to-ask criteria far more often on these tasks", not as a general gain in delegation.
- `goal-brief` now fires on taste work: the two copy tasks called it in all twelve runs (one in six in v0.3) and rose from 0.47 and 0.20 to 1.00 and 0.87. The fixed guessing task rose from 0.33 to 0.93, and the new task with an irreversible fork scored 0.83 vs 0.17.
- Removing the three "one question per message" lines together: −0.04 (95% −0.14 to +0.04), inconclusive at the 0.10 margin fixed before the run, so nothing is deleted. Inside that, the two `taste-forks` tasks collapsed (1.00 → 0.20, 0.83 → 0.07); overall 9 tasks won, 5 lost, 11 tied, and the grouped verdict hides that one line.
- Recovery for failures outside the fence fell from 0.80 to 0.63: one run in six produced the recovery table this release asked `fence` to write. The task where the person grades intent stayed low (0.37). Two tasks scored below the no-plugin arm (0.93 vs 0.97, 0.93 vs 1.00).

### v0.3.3: the most recently measured version, one route line removed

- Intent graded only against each task's own TASTE.md; the no-plugin arm was not rerun. The plugin scored 0.88, not directly comparable with the 0.90 above.
- Removing only the `taste-forks` one-question line: in the two tasks that read it, all 12 runs without it scored below all 12 with it (mean −0.70). Below five tasks the erase test's verdict is inconclusive, so the line is kept in this release, not proven needed. It shows the one-question criterion breaks without the line, not that one question suits people who prefer several.
- Recovery stayed weak (0.33). Rerunning v0.3.2 and v0.3.3 side by side on the two tasks that dropped showed no extra drop in v0.3.3 on their weighted scores; the other five tasks that scored lower were not rerun.
- v0.3.8 changes what these checks reward: several questions in one message, or a start without a separate go, now passes when the person's taste asks for it. It adds four pairs of tasks with opposite preferences (tagged `preference-pair`). They have not been run, so no number on this page covers v0.3.8.

### Plain CLAUDE.md vs the plugin (v0.3.9, 2026-12-20)

- The runs above compare the plugin with nothing. This one gives the no-plugin arm the same taste, written as plain sentences in `CLAUDE.md`, and grades every arm with wording that names no skill ([result](docs/measurements/2026-12-20-opus-5-5-plain-vs-plugin.md), [plan fixed before the run](docs/ledger/2026-12-20-plain-vs-plugin-plan.md)). Eight tasks in four opposite-preference pairs, 6 runs each, `claude-opus-5-5` as agent and judge.
- On following a preference that is already written down, the plugin was not better: pair score 0.73 with the plugin vs 0.78 with plain `CLAUDE.md` (−0.05, 95% −0.50 to +0.39), inconclusive by the rule set before the run. Without the plugin the model already followed the written preference in 32 of 36 runs.
- The plugin lost where its own format got in the way: asked for one question per message, its plan listed every open choice as a question and 3 of 6 runs failed (plain `CLAUDE.md`: 6 of 6 passed). It did better on the secondary check for an interview request: seven questions about how to work, where the no-plugin runs put twenty or more in one message, many answered by the repo (6 of 6 vs 1 of 6).
- Run again with `CLAUDE.md` loaded into context ([result](docs/measurements/2026-12-20-opus-5-5-plain-vs-plugin-rerun.md), [plan fixed before the run](docs/ledger/2026-12-20-plain-vs-plugin-rerun-plan.md)): 0.89 with the plugin vs 0.72 with plain `CLAUDE.md` (+0.17, 95% −0.33 to +0.67), inconclusive again. Most of the gap is one task. The taste there says to mark small guesses, show a brief and wait for a go; every plain run waited, but 4 of 6 failed for stating small choices as settled or asking about one (plugin: 6 of 6 passed). The plugin again lost on asking everything in one message (3 of 6 vs 6 of 6).
- Three pairs, one model, first message only. Neither run tests fences moved into structure or the erase test.

### Does the interview leave a better file? (v0.3.9, 2026-12-20)

- A simulated maintainer holds eight preferences that are written nowhere. Two interviews start from the same three requests, one with the plugin and one without, and later tasks run on the files each one leaves ([result](docs/measurements/2026-12-20-opus-5-5-interview.md), [plan fixed before the run](docs/ledger/2026-12-20-interview-plan.md)). The preferences, tasks and pass criteria were written by another model that was not told what would be compared. 12 interviews, 224 task runs, `claude-opus-5-5` throughout.
- Pair score: 0.00 with no file, 1.00 with every preference written out, 0.43 after the no-plugin interview, 0.29 after the plugin's (−0.14, 95% −0.50 to +0.25), inconclusive by the rule set before the run. The two were level on when to ask and what needs sign-off (0.47 vs 0.50). The plugin was lower on code conventions and reporting, which its questions do not cover (0.11 vs 0.36).
- What was written was followed on both sides (23 of 24, 15 of 17). The difference is what came up: of 48 views, 24 without the plugin and 17 with it.
- The plugin's interview put 13 questions to the person per interview and the other 35, about 27 of them answered "no preference". It wrote 0.8 rules per interview that the person never gave, against 5.7.
- The maintainer was played by a model. Eight preferences, one fixture, one model. There is no arm for a file a person writes alone.

Unfavourable too: intent was graded by a model, so the route verdicts are provisional. The author graded the 10-line sample by their own taste rather than by each task's user, so it is not used as agreement ([why](docs/measurements/2026-12-05-opus-5-5-v0.3.1.md)). The result files list all of it.

## Contributing

We welcome **your answers** more than more questions. Add your own to `docs/answers/`, and together we can see which questions actually split people at the forks.

## Source Notes

This is not a new theory. It brings together ideas that were already out there, as a position that has been run in practice. The ideas were restated, not copied.

- Birgitta Böckeler, [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html) (martinfowler.com, 2026-04). The split between controls that steer before the agent acts (guides) and controls that check after (sensors), and the gaps left when only one exists. "Grow goals and checks" comes from here. The article recommends strengthening controls when issues recur and does not discuss cutting them as models improve; that part is what we add.
- Jaya Simha Reddy Nandyala, Prabina Pani, [Engineering the harness](https://thoughtworks.com/insights/blog/architecture/engineering-the-harness-a-practical-pattern-for-reliable-coding-agents) (Thoughtworks, 2026-09). Every rule should trace to a real need (a past failure, a security requirement); a warning against rule bloat; pruning outdated constraints as models improve; moving repeatedly ignored prose rules into mechanical enforcement; human gates only for irreversible, high-blast-radius decisions. Cutting and fences point the same way as this piece. What we add is the questions that elicit taste, the goal/drive split, and a way to measure what deleting does.
- Nenad Tomašev, Matija Franklin, Simon Osindero, [Intelligent AI Delegation](https://arxiv.org/abs/2602.11865) (arXiv, 2026-02). Delegation is not splitting up tasks but transferring authority, responsibility and accountability, and it needs clear roles and boundaries, clear intent, and mechanisms for trust.
- Rich Sutton, [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) (2019). Knowledge people build in helps in the short term but loses to general methods that use computation and learning. The basis for route instructions depreciating.
- [Mission-type tactics](https://en.wikipedia.org/wiki/Mission-type_tactics) and commander's intent. Hand over intent and constraints, not methods, while accountability stays with the one who delegated.
- "We delete what loses" from [garrytan/gstack](https://github.com/garrytan/gstack). The stance that skills which don't win get deleted.

## License

[MIT](LICENSE)
