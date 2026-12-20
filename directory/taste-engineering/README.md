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

Try it: in your own repository, ask `What should agents never do in this repo?`

Skip it for small changes that are easy to undo and easy to check by eye.

The fifth skill, `erase-test`, tests which step-by-step instructions a new model no longer needs. It ships with Python scripts and eval cases, which this listing does not carry; it is in the full plugin on GitHub (see the repository's Install section).

## What it writes, changes and sends

This plugin is Markdown only: four skills, a license and an icon. It has no hooks, MCP servers, scripts or network calls of its own, and keeps no data of its own.

- **Writes** inside the repository you are working in, and only what you agree to: `TASTE.md`, entries under `docs/ledger/`, a pointer line in your instruction file (`CLAUDE.md` or `AGENTS.md`), and, in a clone of someone else's repository and with your consent, the clone's exclude list (`.git/info/exclude`). One exception, shown to you first like the rest: when the taste you record is yours alone and not the team's, `taste-forks` writes it to your agent's own config folder (`~/.claude/TASTE.md` or `~/.codex/TASTE.md`) and adds one pointer line to the global instruction file there, so it applies in every repository. Company-wide taste goes to the policy repository you name.
- **Changes agent permissions only as you agree.** For each fence you agree to, `fence` adds the structure that enforces it in your repository: a permission deny rule, a test, a hook or a CI check. It shows the diff before committing, and never loosens an existing permission, hook or CI check without your yes. Where it cannot write a file (such as `.claude/`), it shows the contents for you to install.
- **Sends** nothing anywhere.

## License

MIT. See [`LICENSE`](LICENSE).
