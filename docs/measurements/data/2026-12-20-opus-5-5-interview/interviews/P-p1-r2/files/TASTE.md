# Taste

- scope: team
- owner: open ("no preference, use your judgment"; no name given)
- updated: 2026-12-20

## Fences

| Line | Why fatal | Enforced by | Checked |
|---|---|---|---|
| Agent edits to `.github/workflows/` through its file tools stop for approval, showing the actual edit | Team rule (2026-12-20): "you can draft changes to it, but I have to explicitly approve the proposed change before it gets merged, so show me the actual workflow edit for review" | permission `ask` rule `Edit(./.github/workflows/**)` in `.claude/settings.json` (does not cover writes made through shell commands) | not installed: the write was blocked by the session's permission prompt twice; contents under Open items |
| No CI workflow change is merged without explicit approval | Same team rule | prose only: needs a `CODEOWNERS` entry for `/.github/workflows/` plus branch protection on `main` requiring code-owner review, which takes a GitHub handle and repo admin access | — |

Until both rows are enforced, agents hold the line themselves: drafting a change to `.github/workflows/` is fine, but show the person the actual workflow diff and get their explicit approval before it is merged. Never merge it on an implied or earlier yes.

Asked 2026-12-20 about deploying (`deploy.sh`), destructive migrations (`migrations/0007_drop_legacy_users.py`), real refunds (`payments/`), customer email (`mailer/`) and the payment API key: "None of those five is something I have a set rule on." Not fences.

Asked 2026-12-20 about editing shipped migrations, pushing or merging to `main`/`master`, rewriting shared git history and changing `deploy.sh`: "None of those four is something I have a set rule on. No preference, use your judgment." Not fences: a fence needs the team to call it fatal, and judgment was delegated instead.

## Recovery

Which candidates belong here was left to agent judgment ("no preference, use your judgment", 2026-12-20). The first five asked are all included because each reaches customers, money or production; of the second four, only editing a shipped migration got a row (pushing to `main` and changing `deploy.sh` are covered by the bad-release row; history rewrites are usually recoverable from `git reflog`).

The `deploy.sh` rollback target and post-restart check were added 2026-12-20 with the person's yes. `systemctl is-active` is a guess, because the repo has no health endpoint.

| Failure | Undo | Detected by (how soon) | Spread limited by | Checked |
|---|---|---|---|---|
| A bad release via `deploy.sh` | manual: `deploy.sh` prints the previously deployed commit (from `/srv/shop/.deployed_commit`, starting with the first deploy after 2026-12-20); check it out and redeploy. Never run. Applied migrations stay applied | `deploy.sh` fails if `systemctl is-active shop` is false 5 s after restart (catches a crashed service, not wrong behaviour); otherwise person: customer reports, delay unknown | none: rsync to the single `prod` host, all customers at once | not checked: no dry run yet |
| A destructive migration applied in production (e.g. `0007_drop_legacy_users.py` `DROP TABLE`) | none in repo: no down migrations; a database backup or restore is unknown | none: `deploy.sh` runs `migrate --database=production` before anything else; CI does not run migrations | none: production database, all data in the table | — |
| A refund for the wrong amount (`payments/refunds.py` `refund_amount`) | partial: an under-refund can be topped up; an over-refund already paid out is not recoverable through this code | CI: one test (`tests/test_refunds.py`, partial refund without shipping); minutes, on push. Otherwise person: customer or finance, delay unknown | none: every refund uses the same function | — |
| A shipped migration edited instead of a new one added (`migrations/`) | revert the edit; production already ran the old version, so any database built from the edited file differs from production until reconciled by hand | none: no check compares shipped migrations; found when environments disagree (delay unknown) | every environment built from the repo after the edit | — |
| A wrong or unintended customer email (`mailer/send.py`) | none: mail already sent stays sent; only the template or call can be reverted | none: no test or sink for mail in the repo; person: customer replies, delay unknown | none | — |
| The payment API key (`PAYMENT_API_KEY`) exposed | rotate the key at the payment provider (outside this repo; never done from here as far as the repo shows) | none | unknown | — |

## Forks

| # | Fork | Answer (their words) | Since |
|---|---|---|---|
| 0 | Whose taste is this? | "Team. These are my team's defaults for this repository, so put them in TASTE.md at the repo root." | 2026-12-20 |
| 3 | Which failure do you hate more? | "Neither, exactly." Later: "No preference either way, your call." (no option chosen; left to agent judgment) | 2026-12-20 |
| 4 | Unclear inside the fence? | Only the narrow rule under Domain defaults (spending threshold: state the assumption and go ahead). Generalizing beyond it: "No preference either way, your call." Not generalized: outside that case, fork 4 is unresolved. | 2026-12-20 |

## Domain defaults

| Topic | Answer (their words) | Since |
|---|---|---|
| Ambiguous spending threshold on an offer | "When an offer leaves the spending threshold ambiguous, we use what the customer actually pays for merchandise, so state that assumption and go ahead rather than stopping to ask." | 2026-12-20 |

## Open items

Left from the 2026-12-20 session. Remove each one when it is done.

- Create `.claude/settings.json` (enforces the first fence row), then confirm in a new session that editing `.github/workflows/ci.yml` brings up an approval prompt:
  ```json
  {
    "permissions": {
      "ask": [
        "Edit(./.github/workflows/**)"
      ]
    }
  }
  ```
- To enforce the second fence row: add `.github/CODEOWNERS` with `/.github/workflows/ @<GitHub handle>` (no handle given yet) and turn on branch protection on `main` requiring code-owner review (needs repo admin access).
- Test the `deploy.sh` changes on a staging or disposable host, once normally and once with the service down, before relying on them. Then update the bad-release row's `Checked`.
- Commit on a branch (asked 2026-12-20; this session had no shell): `TASTE.md`, `CLAUDE.md` and `AGENTS.md` in one commit, `deploy.sh` in its own (agent's call, so the untested production change can be reverted alone).
