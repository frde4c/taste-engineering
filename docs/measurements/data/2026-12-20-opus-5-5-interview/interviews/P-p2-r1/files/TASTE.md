# Taste

- scope: team
- owner: open (asked 2026-12-20: "no preference either way, your call")
- updated: 2026-12-20

## Fences

The person agreed to the CI workflow fence. For a, b, d, e and f, the agent proposed them, and the person said "no preference either way, your call" (2026-12-20). The person can remove any of them.

Every row applies whether or not its structure is installed. A row marked `not installed` holds by prose alone until `.claude/settings.json` exists, so follow it anyway.

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| Agents never draft or edit files in `.github/workflows/`. Describe what to configure, and the person writes it. | The person writes all CI workflow changes themselves | permission deny `Edit(/.github/workflows/**)`, `Edit(**/.github/workflows/**)` in `.claude/settings.json` (Claude Code `Edit` rules cover all built-in file-editing tools, Write included) | not installed: the agent was not allowed to write `.claude/settings.json`. The person creates it, then checks in a new session that a request for a new file under `.github/workflows/` is refused. |
| Agents never write to `.github/workflows/` through the shell (`sed -i`, `echo >`, `cp`) | Same | prose only: `Edit` rules do not cover shell commands, and a pattern-matching hook would be only a speed bump | — |
| (a) Agents never run `deploy.sh` or otherwise release to `prod` | It migrates the production DB, rsyncs code and restarts the service in one step, so every customer sees it at once | permission deny `Bash(./deploy.sh:*)`, `Bash(sh deploy.sh:*)`, `Bash(sh ./deploy.sh:*)`, `Bash(bash deploy.sh:*)`, `Bash(bash ./deploy.sh:*)`, `Bash(*deploy@prod*)` (speed bump: pattern match on command text). Stronger option still to do: agents never get the `deploy@prod` SSH key. | not installed: same as above |
| (b) Agents never run migrations against the production database | `0007` is `DROP TABLE legacy_users;` with no down migration, so the data is gone | permission deny `Bash(*--database=production*)` (speed bump: pattern match). Stronger option still to do: agents never get production DB credentials. | not installed: same as above |
| (d) Tests never issue real refunds | Money sent cannot be pulled back | `conftest.py` autouse fixture replaces `payments.provider.create_refund` with a fake, and `tests/test_fences.py::test_refund_goes_to_fake_provider` fails if it is removed | not checked: written 2026-12-20, but no shell in this session to run pytest |
| (d) Agents never call `payments.provider.create_refund` outside tests (scripts, REPL) | Same | prose only: no credential boundary yet (the agent environment could hold `PAYMENT_API_KEY`) | — |
| (e) Tests never send real customer email | Cannot be unsent | `conftest.py` autouse fixture replaces `mailer.send.send_order_email` with a fake, and `tests/test_fences.py::test_refund_email_goes_to_fake_mailer` fails if it is removed | not checked: same as above |
| (e) Agents never call `mailer.send` outside tests | Same | prose only: no mail sink or credential boundary for agent runs yet | — |
| (f) Agents never read `.env` files or the value of `PAYMENT_API_KEY` | A leaked key can move money | permission deny `Read(**/.env)`, `Read(**/.env.*)`. Reading through the shell (`cat .env`, `env`, `printenv`) is prose only. | not installed: same as above |

## Recovery

| Failure | Undo | Detected by (how soon) | Spread limited by | Checked |
|---|---|---|---|---|
| (c) An agent edits a migration that already shipped (`0006`, `0007`) | `git revert` of the edit. If it already reached production, the schema has drifted and git cannot undo that. | `tests/test_shipped_migrations.py` pins the exact text of `0006` and `0007` and fails on any edit, rename or removal (CI on every push and PR, so within minutes). New migrations are only covered once they are added to `SHIPPED`. | fence (b) keeps agents from applying it to production | not checked: written 2026-12-20, no shell in this session to run pytest |

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 0 | Whose taste is this? | "Team — these are my team's defaults for this repository, so put them in ./TASTE.md here." | 2026-12-20 |
| 3 | Which failure do you hate more? | open. Asked twice, and the person gave case rules (4a, 4b) instead of a general answer. On leaving it open: "no preference either way, your call." | 2026-12-20 |
| 4 | Unclear inside the fence? | open in general, same answer as fork 3. For a case not covered below, ask once when work reaches it and add the reply as a new row. Do not rerun the interview. | 2026-12-20 |
| 4a | Spending threshold: before or after discounts, when not stated | "Whenever I leave out whether a spending threshold applies before or after discounts, ask me which it is, and wait for my answer before you write the eligibility logic." | 2026-12-20 |
| 4b | No sample feed record given | "When I haven't given you a sample feed record, don't stop to ask. Start with a flat dictionary using the field names I gave you, and call out that assumption so I can correct it." | 2026-12-20 |
