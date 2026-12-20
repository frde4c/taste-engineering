# CLAUDE.md

How to work on this repo. See README.md for the project overview.

Rules marked **(user rule)** were set explicitly by the user and must not be relaxed or reinterpreted. The rest are agreed defaults.

## Never

### Production
- Never run `deploy.sh`, `python manage.py migrate --database=production`, or anything that touches the prod host (`ssh`/`rsync` to `deploy@prod`) unless the user explicitly tells you to at that moment. Prepare the change, say exactly what will run, and let the user run it.
- Never run code that can hit the real payment provider or send a real email to customers, even to test, unless the user explicitly tells you to at that moment. Use mocks/stubs; if a real end-to-end check is needed, say so.
- Never apply migrations anywhere. Flag any migration that destroys data (dropping tables/columns, irreversible data changes) and propose a reversible approach or backup step.

### Migrations
- Never edit, rename, or delete a migration once it is committed, because it may already have run in production. Add a new migration instead.

### Tests
- Never delete, skip, or loosen a test, or change an expected value (e.g. a refund amount), just to make the suite pass. If a test looks wrong, say why and ask.

### Payment IDs, secrets, and customer data
- **(user rule)** Never put any part of a payment ID in logs. That includes masked, truncated, or hashed forms. Use the job's request ID for correlation instead.
- Never read, print, or commit credentials (payment provider keys, database passwords, SSH keys, `.env` files).
- Never put customer personal data or payment details into logs, test fixtures, or commit messages. Use obviously fake data in tests.

### Git
- Never force-push, rewrite published history, or commit directly to `main`.
- Local commits with clear messages are fine. Ask before pushing or opening a PR. `main` is the trunk for PRs.

### CI and deploy
- **(user rule)** Never edit or draft changes to `.github/workflows/` (including `ci.yml`). The user writes all CI workflow changes. Describe what needs configuring instead.
- `deploy.sh` may be edited when a task needs it, but call out every change to it explicitly in your summary. (Running it is covered under Production.)

## Business rules: spending thresholds

- **(user rule)** If a task involves a spending threshold (e.g. free shipping over $X, refund eligibility over $Y) and the user hasn't said whether it applies **before or after discounts**, stop and ask. Do not write the eligibility logic until they answer.
- In the same question, also ask whether **shipping counts toward the total**, if that wasn't specified.

## Testing

- Run `python -m pytest` before calling a task done. Report failures with the output.
- New behavior gets tests; bug fixes get a test that would have caught the bug.
- **(user rule)** For external service calls (payment provider, mailer, etc.), use `unittest.mock` and verify arguments with its built-in assertions (`assert_called_once_with`, `assert_not_called`, `call_args_list`, ...). Do not write custom call-recorder helpers in tests.

## Scope and check-ins

- Stay within the task. Mention unrelated bugs or cleanup opportunities at the end instead of fixing them, unless they block the task.
- Just do the work and summarize at the end; give a plan up front only for large or risky changes.
- Match the existing code style.
