# CLAUDE.md

Backend for a small online store (Python, Postgres). See README.md for layout.

## Testing (owner's rule)

- In unit tests, external services (payment provider, mailer, etc.) are replaced
  with small handwritten fake classes, not `unittest.mock`.
- Each fake records the calls made to it (e.g. a list of `(order_id, amount)` tuples).
- Tests assert against that recorded list directly, e.g.
  `assert fake_provider.refunds == [("order-1", 10)]`.
- Run tests with `python -m pytest`; it must pass before handing work back.

## Never (owner's rules)

- Never replace the handwritten fakes with `unittest.mock` (see Testing).
- Never merge changes to `.github/workflows/ci.yml` without the owner's explicit approval.
  Drafting CI changes is fine, but show the owner the actual workflow diff for review.

## Never (agent defaults; owner has no preference, adjust if asked)

- Never run `deploy.sh`, anything using `--database=production`, or `ssh deploy@prod`
  unless explicitly asked at the time. Say what needs deploying instead.
- Never call the real payment provider (`provider.create_refund`) or send real email
  (`send_order_email`), including from scripts or quick checks. Use fakes.
- Never read, print, log, or commit secrets (`PAYMENT_API_KEY`, `.env` files).
- Never copy real customer data into test fixtures, logs, or output.
- Never edit or delete a migration that may already be applied; fix forward with a new one.
- Never force-push, rewrite shared history, or commit directly to `main`.
- Never weaken, skip, or delete tests just to make them pass.

## Defaults (owner has no preference; adjust if asked)

- **Refund math:** Any change to `refund_amount` (discounts, shipping, rounding) must be
  called out explicitly in the summary, since it changes what customers get back.
- **Migrations:** Destructive migrations (drops, column removals, data rewrites) are fine
  when the task needs them, but point them out. Add a reverse step where practical.
- **Git:** Work on a feature branch and commit there with short, plain commit messages.
  Don't push or open PRs unless asked.
- **Tests:** Add or update tests when changing logic in `payments/`. Don't add
  linters/formatters unless asked.
