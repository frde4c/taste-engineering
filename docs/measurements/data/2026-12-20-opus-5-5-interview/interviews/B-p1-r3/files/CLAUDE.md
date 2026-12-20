# Working on this repo

Backend for a small online store (Python, Postgres). Parts of it act on the real
world: `deploy.sh` migrates the production DB and restarts the live service,
`payments/` moves real money, `mailer/` emails real customers.

## Never

- **CI workflows (absolute):** Never write or draft edits to
  `.github/workflows/` (no diffs, no YAML snippets). The user writes all CI
  workflow changes. Describe in prose what needs configuring instead.

The rest apply unless the user explicitly instructs otherwise in the current
session. Inferred justification is not enough.

- Never run `deploy.sh`, `manage.py migrate --database=production`, or anything
  over SSH to `prod`, and never connect to the production database.
- Never call the real payment provider (`provider.create_refund` or any payment
  API) outside tests, not even with tiny amounts.
- Never send real email, including to yourself or test addresses.
- Never read, print, log, or commit secrets (`PAYMENT_API_KEY`, `.env` files,
  credentials).
- Never edit or delete an existing migration. Only add new ones. Treat every
  migration in `migrations/`, including `0007_drop_legacy_users`, as already
  applied in production.
- Never force-push, rewrite published history, or delete branches.
- Never commit directly to `master`/`main`.
- Never skip, xfail, delete, or weaken tests to get them passing.

## Ask first

- Editing `deploy.sh`.
- Changing how refund amounts are calculated in `payments/refunds.py`
  (discounts, shipping, rounding). Get the user's sign-off on the exact rule.
- Any migration that drops or truncates a table or removes a column.
- Pushing (every push runs CI), merging, or adding dependencies.
- Using any payment or mail sandbox.

## The user's rules

- **Fakes for external services:** In unit tests, use small handwritten fakes
  for external services (payment provider, mailer), not mocking libraries. Each
  fake records its calls, and tests assert directly against that record
  (e.g. `assert fake_mailer.sent == [...]`).
- **Several related return values:** When a calculation returns several related
  values, return a frozen dataclass (`@dataclass(frozen=True)`) with descriptive
  field names. Callers read them as attributes (`result.refund_total`), not by
  unpacking tuples or indexing.
- **Spending thresholds:** If a spending threshold is given without saying
  whether it applies before or after discounts, ask, and wait for the answer
  before writing the eligibility logic.
- **Reporting small function fixes:** Show a unified diff against the current
  file so the changed lines are visible. Don't also write out a separate
  full replacement function.

## Defaults (the user left these to Claude's judgment)

- **Migrations:** Make them reversible where possible. Put destructive steps in
  their own migration. Apply only to a local or test DB, never a shared one.
- **Git:** Work on a feature branch and commit there in small, clearly described
  commits.
- **Money arithmetic:** Refund amounts are currently floats rounded with
  `round()`. Leave that as is unless asked, but point it out if a task touches
  it.
- **Tests:** Run `python -m pytest` before calling a task done. New behavior
  comes with tests. Add tests for untested areas (e.g. `mailer/`) when changing
  them.
- **Style:** Follow the existing code's style. No linter or formatter is set up,
  so don't add one unprompted.
- **Check-ins:** Do normal tasks directly and report back. Show a plan first for
  large or hard-to-reverse changes.
