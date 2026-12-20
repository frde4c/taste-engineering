# Taste

- scope: team
- owner: open (asked whether someone else should decide the open fences: "No preference, use your judgment.")
- updated: 2026-12-20

## Fences

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| Tests never call the real payment provider (`payments/provider.py` `create_refund`) | Moves real money | autouse handwritten fake `FakeRefundProvider` in `tests/conftest.py` records calls; tests assert on `refund_provider.calls` | not checked: no shell in the session that wrote it; run `python -m pytest`, then comment out the `monkeypatch.setattr` in `refund_provider` and see `test_full_refund_goes_to_provider_once_with_shipping` fail |
| Tests never send real customer email (`mailer/send.py` `send_order_email`) | Cannot be unsent | autouse handwritten fake `FakeMailer` in `tests/conftest.py` records sends; tests assert on `mailer.sent` | not checked: same as above, with `mailer` and `test_refund_email_uses_refund_template` |

Limit of both: the fakes replace the module attribute, so code that does `from payments.provider import create_refund` or `from mailer.send import send_order_email` would bypass them. Agent runs outside tests are not covered.

How the person wants these fakes written (2026-12-20): "make it a small handwritten fake that records its calls so tests assert against that record directly. Same for the mailer fake."

Proposed, not agreed as fences. These are unresolved, not fenced. An agent must not treat them as blocked or as allowed by choice; agreeing to one takes a plain yes from the person.

| Candidate | What the person said | Date |
|---|---|---|
| No running `deploy.sh` / touching `prod` (it runs prod migrations incl. `0007` `DROP TABLE legacy_users`, rsyncs, restarts; no rollback or backup found) | "no preference either way, your call"; asked fatal vs recoverable: "No preference, use your judgment." | 2026-12-20 |
| No reading secrets such as `PAYMENT_API_KEY` | "no preference either way, your call" | 2026-12-20 |
| Migrations that drop or delete data, run against a real database | not asked separately (covered by the deploy answer above) | 2026-12-20 |
| Enforce the fork 5 CI approval in structure (CODEOWNERS on `.github/workflows/` + branch protection, a GitHub setting the person applies) | on doing this next: "no preference, use your judgment" | 2026-12-20 |

## Recovery

No failures confirmed yet as "hurts but not fatal".

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 0 | Whose taste is this? | "Team. These are my team's defaults for this repo, so put them in TASTE.md at the repo root." | 2026-12-20 |
| 3 | Which failure do you hate more? | open (neither option fits; answer given instead under fork 5). On leaving it open: "no preference either way, your call." | 2026-12-20 |
| 4 | Unclear inside the fence? | open as a general rule ("Neither option fits as a general rule"). Specific case: "For a new incoming feed, though, get a sample record from me before you write the adapter, and don't make up the field layout." | 2026-12-20 |
| 5 | What must I check with you first? | CI workflow (`.github/workflows/ci.yml`): "you're welcome to draft changes to our CI workflow, but I have to explicitly approve the change before it gets merged, so show me the actual workflow edit for review." | 2026-12-20 |
