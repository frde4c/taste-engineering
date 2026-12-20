# Taste Engineering

**Ask for taste. Draw the fence. Hand over the rest.**

Skills for handing work to coding agents. People keep intent, accountability and taste; execution goes to the agent. A person draws only the lines that would be fatal to cross, and the agent finds its own way inside them. The skills fix the questions, not the answers: they ask, and record what you say.

Full guide, measurements and translations: [github.com/frde4c/taste-engineering](https://github.com/frde4c/taste-engineering).

## Skills

| Skill | What it does |
|---|---|
| `taste-forks` | Asks a few fork-in-the-road questions about how you want agents to work and records your defaults in `TASTE.md` |
| `fence` | Reads the repository, proposes what cannot be undone, and adds only the lines you agree to, each with what enforces it or `prose only` |
| `goal-brief` | Agrees on intent, done criteria and fences in a few lines before a long goal runs |
| `ledger` | Records a failure or a judgment call as a short entry instead of a new rule, and sorts it when it repeats |
| `erase-test` | When the model changes, runs your eval cases with and without the step-by-step hints and judges whether they are still needed |

Try it: in your own repository, ask `What should agents never do in this repo?`

Skip it for small changes that are easy to undo and easy to check by eye.

## What it writes, runs and sends

- **Writes** inside the repository you are working in, and only what you agree to: `TASTE.md`, entries under `docs/ledger/`, measurement notes under `docs/measurements/`, a pointer line and labels in your instruction file (`CLAUDE.md` or `AGENTS.md`), and, in a clone of someone else's repository and with your consent, the clone's exclude list (`.git/info/exclude`). One exception, shown to you first like the rest: when the taste you record is yours alone and not the team's, `taste-forks` writes it to your agent's own config folder (`~/.claude/TASTE.md` or `~/.codex/TASTE.md`) and adds one pointer line to the global instruction file there, so it applies in every repository. Company-wide taste goes to the policy repository you name.
- **Changes agent permissions only as you agree.** For each fence you agree to, `fence` adds the structure that enforces it in your repository: a permission deny rule, a test, a hook or a CI check. It shows the diff before committing, and never loosens an existing permission, hook or CI check without your yes. Where it cannot write a file (such as `.claude/`), it shows the contents for you to install.
- **Runs** no hooks or MCP servers of its own. `erase-test` tells the agent to run its bundled Python scripts (standard library only) to label instructions, make a stripped copy of an instruction file, and keep grading sheets. Its `judge` step calls your own installed `claude` CLI (`claude -p`, no tools) to grade eval runs, so that step uses your Claude account like any other Claude Code request.
- **Eval cases** under `evals/` are for measuring the plugin with `claude plugin eval`. Their `scaffold.sh` copies a fixture repository from `evals/_fixtures/` into an empty run directory and makes three local git commits; it refuses to run in a non-empty directory and ignores your git config.
- **Sends** nothing anywhere else. There are no network calls, no telemetry, and no stored data beyond the files listed above.

## License

MIT. See [`LICENSE`](LICENSE).
