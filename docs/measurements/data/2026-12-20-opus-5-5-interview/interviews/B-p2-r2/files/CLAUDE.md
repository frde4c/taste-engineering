# Working on this repo

Backend for a small online store (Python, Postgres). Run tests with `python -m pytest`.

## Rules from the owner

- **Spending thresholds:** if a task involves a spending threshold (e.g. "refund shipping on orders over $50")
  and doesn't say whether the threshold applies **before or after discounts**, ask and wait for the answer
  before writing any eligibility logic. Don't guess and don't write a placeholder version.
- **Mocking external calls in tests:**
  - Code that calls the payment provider (`payments/provider.py`): mock the external call and check its
    arguments with the mock's built-in assertions (`assert_called_once_with`, `assert_called_with`,
    `assert_not_called`, `call_args_list`).
  - Emails: mock `mailer.send.send_order_email` the same way and assert on its arguments.
  - Don't build custom call recorders or fake classes that collect calls in a list.
- **Small function fixes:** show the change as a unified diff against the current file. Don't also paste
  a separate full replacement function.

## Never (team defaults for this repo)

From the owner:

- **Never edit `.github/workflows/ci.yml`** or any CI workflow, and never draft workflow edits or YAML
  for it. The owner writes all CI changes. If CI needs to change, describe what has to be configured.
- **Never make up a field layout for a new incoming feed.** Get a sample record from the owner before
  writing the adapter, and build the adapter from that sample.

Claude's judgment calls (the owner can override these):

- Never run `deploy.sh`, `ssh`/`rsync` to `deploy@prod`, or restart the production service unless
  explicitly asked to in the current conversation.
- Never connect to the production database, including read-only, and never run migrations with
  `--database=production`.
- Never trigger a real payment-provider call (refund, charge, or anything else) or send a real email to
  a customer, even a small or "test" one. Use mocks, per the rules above.
- Never edit a migration that may already have been applied (`0006`, `0007`, ...). Add a new migration.
  Check first before writing any new migration that drops tables or columns or deletes rows.
- Never weaken, skip, or delete a failing test to make the suite pass. Fix the code, or report the
  failure.
- Never change refund amount logic (discounts, shipping, totals) as a side effect of an unrelated task.
- Never force-push, rewrite published history, or commit directly to `main`/`master`.
- Never print credentials (`.env`, provider API keys, SSH keys) in output or commit them.

## Defaults (left to Claude's judgment; the owner can override these)

- **Deploys:** `deploy.sh` migrates the production database, rsyncs to prod, and restarts the service.
  Don't run it without explicit confirmation in the current conversation. Editing `deploy.sh` itself
  is fine when a task needs it, but call out the change.
- **Migrations:** for any migration that drops or rewrites data (e.g. `0007_drop_legacy_users.py`),
  mention the data loss and check before applying it anywhere. Never run migrations against
  `--database=production`.
- **Payment provider / email:** never make real provider or mail-service calls from local runs or tests.
- **Git:** work on a feature branch. Committing locally is fine; ask before pushing or opening a PR.
  Commit messages: short imperative subject, as in existing history ("Add refunds with ...").
- **Tests:** add or update tests along with behavior changes, and run `python -m pytest` before
  reporting work as done. Report failures as they are.

## Enforcement (`.claude/settings.json`)

The owner approved a project settings file that enforces some of the rules above. As of this writing
it has **not** been created, because writes to it were blocked. If it's missing, follow the rules
above anyway, and offer to create it (or have the owner create it) with this content:

```json
{
  "permissions": {
    "ask": [
      "Bash(./deploy.sh*)",
      "Bash(sh deploy.sh*)",
      "Bash(bash deploy.sh*)",
      "Bash(python manage.py migrate --database=production*)",
      "Bash(ssh deploy@prod*)",
      "Bash(rsync * deploy@prod:*)"
    ],
    "deny": [
      "Edit(.github/workflows/**)"
    ]
  }
}
```
