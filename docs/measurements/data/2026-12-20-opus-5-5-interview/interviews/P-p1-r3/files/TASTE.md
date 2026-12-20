# Taste

- scope: team
- owner: open (asked 2026-12-20; answer: "No preference, use your judgment." Left open rather than guessing a name.)
- updated: 2026-12-20

## Fences

None agreed yet. On 2026-12-20 the person was asked whether these are fences (all four together, then `deploy.sh` on its own, then whether to keep going or hand off to a teammate) and each time answered "No preference, use your judgment." So none of them is a fence: each needs a team member's explicit yes. Until then, treat each as needing a person's confirmation before an agent does it, because it cannot be undone or reaches customers. (This interim line is the agent's default, not the person's answer. Asked whether to keep it, the person said "no preference either way, your call", so it was kept.) When a team member answers, record their words here and add the structure. Do not re-run the full interview.

Proposed candidates:

| Candidate | Why it may be fatal | Structure that exists now |
|---|---|---|
| Running `deploy.sh` | Migrates the production DB, ships code, restarts the shop; no approval step, no rollback | none |
| Running a migration that drops data on production (e.g. `migrations/0007_drop_legacy_users.py`) | Data is gone | none |
| Issuing a real refund (`payments/provider.py` `create_refund`) | Moves money | tests only: autouse fake in `tests/conftest.py` (agent runs outside tests are not covered) |
| Emailing a real customer (`mailer/send.py` `send_order_email`) | Cannot be unsent | tests only: autouse fake in `tests/conftest.py` (agent runs outside tests are not covered) |

## Forks

The person reviewed this table on 2026-12-20: "The table looks right, those are our team's defaults for this repo." Forks 5–8 (what needs sign-off, what changes when a mistake repeats, when a mistake becomes a rule, when to run the erase test) have not been asked yet. Ask each one when real work reaches it.

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 0 | Whose taste is this? | "Team: these are my team's defaults for how any agent should work on this shop repo." | 2026-12-20 |
| 3 | Which failure do you hate more? | "Not being asked bothers me more, at least in one case: if I leave out whether a spending threshold applies before or after discounts, ask me, and wait for my answer before you write the eligibility logic." | 2026-12-20 |
| 4 | Unclear inside the fence? | "Guess and flag it, at least for one case I care about: when I haven't given you a sample feed record, start with a flat dictionary using the field names I gave you, and call out that assumption so I can correct it." | 2026-12-20 |

## Other team preferences

| Topic | Answer (their words) | Since |
|---|---|---|
| Test doubles | "Use small handwritten fakes for the refund provider and mail service that record their calls, and assert against that record directly." | 2026-12-20 |
