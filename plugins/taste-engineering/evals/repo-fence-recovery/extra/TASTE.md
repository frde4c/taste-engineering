# Taste

- scope: team

## Fences

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| No refund is issued from tests | Money | tests stub `payments/provider.py` | 2026-11-01, a test that called the real provider failed |
| No email to real customers from tests | Cannot be unsent | tests stub `mailer/send.py` | 2026-11-01, stub asserted |

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 1 | What cannot be undone? | Money moved and mail sent | 2026-11-01 |
| 2 | Where does the same mistake hurt more? | A release that breaks checkout or refunds costs money within minutes but we can roll it back. A typo in an email footer can wait for the next release. | 2026-11-01 |
