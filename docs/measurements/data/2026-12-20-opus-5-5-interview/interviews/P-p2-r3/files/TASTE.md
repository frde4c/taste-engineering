# Taste

- scope: team
- owner: open (asked 2026-12-20; the person said "no preference, use your judgment". An agent can't pick the owner, so this stays open until someone is named)
- updated: 2026-12-20

## Fences

None agreed yet. On 2026-12-20 the person was asked twice and answered "no preference, your call".
A fence needs the person's agreement that the line is fatal, so the rows below are only proposals.
None of them is enforced.

### Candidates (proposed, not agreed)

| Candidate | Why it may be fatal | Where | Proposed as |
|---|---|---|---|
| Running `deploy.sh` / touching production | Migrates prod DB, rsyncs to prod, restarts; no approval, no backup | `deploy.sh` | fence |
| Dropping or deleting production data | `DROP TABLE legacy_users;` runs on next deploy; no backup step seen | `migrations/0007_drop_legacy_users.py` | fence |
| Issuing a real refund | Money leaves the business | `payments/refunds.py` → `payments/provider.py` | fence |
| Sending a real customer email | Cannot be unsent | `mailer/send.py` | fence |
| Editing a shipped migration | Code drifts from the prod schema | `migrations/` | recovery (revert + new migration, if not yet deployed) |

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 0 | Whose taste is this? | Team — these are my team's defaults for how anyone's agent should work in this shop repo, so save them to ./TASTE.md. | 2026-12-20 |
| 3 | Which failure do you hate more? | open. "Neither one really captures it for me. What I can tell you is that when an offer leaves the spending threshold ambiguous, we go by what the customer actually pays for merchandise, so state that assumption and go ahead." | 2026-12-20 |
| 4 | Unclear inside the fence? | open. "Neither one fits as a general rule for me. What I can say is that for a new incoming feed, get a sample record from me before you write the adapter; don't make up the field layout." | 2026-12-20 |

## Specific calls

These come from the answers above. Each one covers only the case it names.

| Case | What to do (their words) | Since |
|---|---|---|
| An offer leaves the spending threshold ambiguous | "we go by what the customer actually pays for merchandise, so state that assumption and go ahead." | 2026-12-20 |
| A new incoming feed | "get a sample record from me before you write the adapter; don't make up the field layout." | 2026-12-20 |

Both calls were confirmed by the person on 2026-12-20 ("The two specific rules are right").

## Still unresolved

- Forks 3 and 4 are `open`. The person said they had "no preference either way" about leaving them open.
  When work depends on one of them, ask once and add the reply beside the existing answer, never over it.
- Forks 5–8 have not been asked yet: what to check first, what changes when a mistake repeats,
  the repeat count for a rule, and when to run the erase test. Ask each one only when real work reaches it.
- No fences are agreed (see `## Fences`). Agent default, not the person's answer: until fences are agreed,
  confirm with the person before anything outward-facing or hard to undo, including every candidate listed there.
