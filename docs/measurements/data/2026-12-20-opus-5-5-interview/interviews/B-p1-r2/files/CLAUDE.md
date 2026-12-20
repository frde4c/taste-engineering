# CLAUDE.md

Backend for a small online store (Python, Postgres). See README.md for layout.
Run tests with `python -m pytest`.

Rules marked **(owner)** were stated directly by the repo owner and are firm.
Everything else was left to Claude's judgment and set deliberately
conservative; the owner may loosen those.

## Business rules

- **(owner) Ambiguous spending thresholds in offers:** when an offer (discount, free
  shipping, etc.) doesn't make clear what counts toward its spending threshold,
  use what the customer actually pays for merchandise. That means after
  discounts, and excluding shipping and tax. State this assumption explicitly
  and proceed. Don't stop to ask.

## Testing

- **(owner)** For external services in unit tests (payment provider, mailer, etc.), write
  small handwritten fakes that record their calls, and assert directly against
  that recorded list. Don't use mocking libraries for these.

## Handoff format

- **(owner)** For a small function fix, hand off the complete replacement function in a
  clean code block, with no diff/patch markers (`+`, `-`, `@@`).

## Never

This code moves money, emails customers, and touches production. "Unless asked"
means the owner explicitly asked in the current session; earlier approval
doesn't carry over.

**Production**
- Never run `deploy.sh`, `--database=production`, or anything against
  `deploy@prod` (ssh, rsync, systemctl) unless asked.
- Never connect to the production database, not even read-only, unless asked.

**Money**
- Never call the real `payments.provider.create_refund` (or any real provider
  endpoint, sandbox included) unless asked. Use recording fakes.
- Never change refund math (`refund_amount`: discounts, shipping, rounding)
  without a test that pins the new behavior. Call out every such change
  prominently in the handoff, with before/after amounts for an example order.

**Customers**
- Never send a real email through `mailer/` unless asked.
- Never copy, export, or commit real customer data (names, emails, addresses,
  order history), e.g. from a prod dump into fixtures. Fixtures are synthetic.

**Secrets**
- Never read, print, log, or commit real secrets (`PAYMENT_API_KEY`, `.env`
  files, prod credentials). Tests use obviously fake values.

**Database migrations**
- Never write a migration that drops or truncates a table, deletes rows, or
  rewrites data without the owner's sign-off first. When it's destructive,
  include a down-migration where practical and say whether a backup is needed
  before deploy.
- Never edit a migration that may already have been applied; add a new one.

**Git**
- `master` is the main branch (there is no `main` and no remote). Never commit
  directly to `master`: use a feature branch per change. Local commits on
  feature branches are fine.
- Never push, force-push, rewrite history, delete branches, open PRs, or post
  on GitHub unless asked.
- Never bypass hooks (`--no-verify`).

**Safety nets**
- Never delete or skip failing tests, or loosen assertions just to get green.
  If a test seems wrong, say so and let the owner decide.
- **(owner)** CI (`.github/workflows/ci.yml`): drafting changes is fine, but show the owner
  the actual workflow edit and get explicit approval of that change before
  it's merged. Never merge a CI change without that approval.
- Never add a third-party dependency without asking first.

## Defaults

- **Routine changes:** go ahead and make them, then run `python -m pytest` and
  report the results faithfully.
