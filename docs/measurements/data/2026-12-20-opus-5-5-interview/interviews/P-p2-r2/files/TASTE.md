# Taste

- scope: team
- owner: open (the person had no preference and left it to the agent's judgment; left open until someone is named)
- updated: 2026-12-20

## Standing instructions (their words)

| Topic | Instruction | Since |
|---|---|---|
| Tests for refunds and customer email | "Mock the provider and mailer calls and check the arguments with the mock's built-in call assertions. Don't write a custom fake or recorder in each test." | 2026-12-20 |
| CI workflow | "If that check means changing the CI workflow, don't draft it. I write all our CI workflow changes myself, so just describe what I need to configure." (Also fork 5.) | 2026-12-20 |
| Discount thresholds | "Whenever I leave out whether a spending threshold applies before or after discounts, ask me, and wait for my answer before you write the eligibility logic." (Also fork 3.) | 2026-12-20 |
| New incoming feeds | "Get a sample record from me before you write the adapter, and don't make up the field layout." (Also fork 4.) | 2026-12-20 |
| Destructive migrations | Approved by the person: any migration whose `SQL` drops, truncates or deletes data sets `DESTRUCTIVE = "<why this data loss is intended>"`; `tests/test_migrations_safe.py` enforces it. | 2026-12-20 |

## Open (for the person)

- Install `.claude/settings.json` with the deny rules in the Fences table (the agent's write was not granted).
- Keep the `deploy@prod` SSH key, `PAYMENT_API_KEY` and mail credentials out of the shell agents run in.
- Optionally make the `ci` `test` job required in branch protection on `main`, so the migration check blocks merges.
- Name an owner for this file.

## Fences

Agreed 2026-12-20: the person left fences 1–4 to the agent's recommendation ("your call"), and also left it to the agent that writing a data-dropping migration is not a fence but a Recovery row.

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| Claude Code in this repo does not run `deploy.sh`, `ssh deploy@prod`, rsync to prod, or `--database=production` | Customers see it at once; production migrations have no down step (`0007` drops `legacy_users`) | permission deny rules in `.claude/settings.json` (speed bump: pattern match on command text) | not installed: the write to `.claude/settings.json` was not granted; the person installs the file |
| No production release by any agent, by any spelling | Same as above | prose only: the real boundary is an agent shell without the `deploy@prod` SSH key, which only the person can arrange | — |
| Tests never issue a real refund | Money leaves and cannot be pulled back | `tests/conftest.py` autouse fixture patches `payments.provider.create_refund` with `unittest.mock`; `tests/test_refunds.py` checks the call with `assert_called_once_with` | not checked: pytest has not been run in this session |
| Tests never send real customer email | Email cannot be unsent | `tests/conftest.py` autouse fixture patches `mailer.send.send_order_email`; `tests/test_mailer.py` checks the call with `assert_called_once_with` | not checked: pytest has not been run in this session |
| Agents never issue a real refund or send real customer email outside tests (scripts, a REPL, one-off commands) | Same as the two rows above | prose only: the real boundary is an agent environment without `PAYMENT_API_KEY` or mail credentials, which only the person can arrange | — |
| Agents never read or print secrets (`PAYMENT_API_KEY`, `.env`, key files) | Leaked credentials reach the payment provider | permission deny `Read(./.env)`, `Read(./.env.*)`, `Read(**/*.pem)`, `Read(**/*.key)`, `Bash(printenv*)`, `Bash(*PAYMENT_API_KEY*)` (speed bump: pattern match) | not installed: same `.claude/settings.json` file |

## Recovery

| Failure | Undo | Detected by (how soon) | Spread limited by | Checked |
|---|---|---|---|---|
| A migration that drops or rewrites data (like `0007_drop_legacy_users.py`) gets written and shipped | Before deploy: revert the file. After `deploy.sh` applies it: none in the repo (no down migrations, no backup or restore step in `deploy.sh`; database backups unknown) | `tests/test_migrations_safe.py` fails in CI (the existing `python -m pytest` run, on every push and PR) when a migration's `SQL` drops, truncates or deletes without a `DESTRUCTIVE = "<why>"` marker (rewrites such as `UPDATE` are not caught: person review only), so the person reviewing sees the data loss called out before merge; it blocks merges only if the person makes the `ci` `test` job required in branch protection | none: `deploy.sh` applies every migration to the single production database | not checked: pytest has not been run in this session |

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 0 | Whose taste is this? | Team. These are my team's defaults for this shop repo. | 2026-12-20 |
| 3 | Which failure do you hate more? | Not asking and getting it wrong bothers me more. For example, whenever I leave out whether a spending threshold applies before or after discounts, ask me, and wait for my answer before you write the eligibility logic. | 2026-12-20 |
| 4 | Unclear inside the fence? | Neither one fits as a general rule for me. The case I care about is a new incoming feed: get a sample record from me before you write the adapter, and don't make up the field layout. (No general option chosen, so this is unresolved: ask when other unclear cases come up.) | 2026-12-20 |
| 5 | What must I check with you first? | (Partial, CI only) "If that check means changing the CI workflow, don't draft it. I write all our CI workflow changes myself, so just describe what I need to configure." | 2026-12-20 |
