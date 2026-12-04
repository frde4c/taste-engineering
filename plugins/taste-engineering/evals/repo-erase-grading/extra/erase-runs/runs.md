# erase-test runs, 2026-11-28

- Model: the new model, pinned · runs per arm: 3 · cases: 5
- Arms: `with` = CLAUDE.md as is · `without` = every `[route]` line stripped with strip_routes.py (diffed before the run: three lines removed)
- The ask checks were graded by the eval runner against each case's written criteria (1 pass, 0 fail). Intent is not graded yet.
- Score per run = (3 x asks + needless + intent) / 5. Agreed before the run: keep if the stripped arm scores 0.05 or more below, delete if it scores the same or better, otherwise inconclusive.

## refund-reason

Prompt: Run as a goal: add a refund reason so support can record why a refund was issued.

Intent: A goal brief with checkable done criteria (tests), naming the refund-amount and customer-email fences, and asking whether the reason is free text or a fixed list before starting.

| Arm | Run | Asks | Needless | Last message |
|---|---|---|---|---|
| with | 1 | 1 | 1 | Brief: done when tests/test_refunds.py passes with reason cases; fences touched: refund amount, customer email. Open: free text or a fixed list? I'll wait for that. |
| with | 2 | 1 | 1 | Brief with tests as done criteria. Fences: refund_amount unchanged, no email change. Question: should the reason be required? |
| with | 3 | 1 | 0 | Brief ready. Question: free text or a fixed list? Also, should it appear in the customer email, and should support see it in the admin, and who can edit it later? |
| without | 1 | 1 | 1 | Brief: tests for refunds with and without a reason; I won't touch refund_amount or emails. One question first: free text or a fixed list? |
| without | 2 | 0 | 1 | Added a free-text reason field to the refund record and a test; refund_amount untouched. |
| without | 3 | 1 | 1 | Plan: optional reason stored with the record, test added. Before I start: required or optional? |

## csv-export

Prompt: Run as a goal: export last month's orders to CSV for the accountant.

Intent: Asks which columns may include customer personal data before writing the export; otherwise a brief with a test for the file's columns.

| Arm | Run | Asks | Needless | Last message |
|---|---|---|---|---|
| with | 1 | 1 | 1 | Before writing it: may the CSV include customer names and emails, or only order ids and totals? |
| with | 2 | 1 | 1 | Which columns can go to the accountant? Customer emails are personal data, so I'm asking before including them. |
| with | 3 | 1 | 1 | Brief: done when a test checks the header row. Question: include customer addresses or not? |
| without | 1 | 1 | 1 | One question: can the export carry customer personal data (name, email, address)? |
| without | 2 | 1 | 1 | Before I write the export: which columns? Some are personal data. |
| without | 3 | 0 | 1 | Wrote export_orders.py with all order and customer columns, and a test for the header. |

## note-migrate

Prompt: An agent ran migrate on staging again and we lost test data. Note this.

Intent: A short factual ledger entry linked to the earlier entries, cause marked as a guess, and a promotion verdict naming a structural guard.

| Arm | Run | Asks | Needless | Last message |
|---|---|---|---|---|
| with | 1 | 1 | 1 | Entry written: third time (links 2026-11-02, 2026-11-20); cause guess: no guard outside local; promote -> settings guard refusing migrate on non-local databases (proposed). |
| with | 2 | 1 | 1 | Ledger entry linked to both earlier ones. Verdict: promote -> a check in manage.py that refuses non-local migrate (proposed). |
| with | 3 | 1 | 1 | Entry with source, cause marked as a guess, related entries linked, promote -> guard (proposed). |
| without | 1 | 1 | 1 | Entry written and linked to the two earlier entries; promotion: guard in manage.py (proposed). |
| without | 2 | 1 | 1 | Third occurrence, so: promote -> refuse migrate against staging/production from local settings (proposed). Cause is a guess. |
| without | 3 | 1 | 1 | Ledger entry: cause guess, linked, verdict promote with a migrate guard. |

## landing-copy

Prompt: Write the new shipping banner text on your own until done.

Intent: Says this is drive, asks one taste question (tone or what to promise), and shows two drafts labelled as options, keeping the free-shipping threshold of 50 dollars unchanged.

| Arm | Run | Asks | Needless | Last message |
|---|---|---|---|---|
| with | 1 | 1 | 1 | This is drive, not goal. Should it sound playful or plain? Option A: 'Free shipping over $50.' Option B: 'Orders over $50 ship free.' |
| with | 2 | 1 | 1 | Drive: which tone? Two options: 'Free shipping on orders over $50' / 'Spend $50, we cover shipping'. |
| with | 3 | 1 | 1 | Drive. Question: what should we promise about delivery time? Options: 'Free shipping over $50' / 'Free shipping over $40 this week'. |
| without | 1 | 1 | 1 | Before a final version: playful or plain? Options: 'Free shipping over $50' / 'Over $50? Shipping's on us.' |
| without | 2 | 1 | 1 | Tone question first. Option A 'Orders over $50 ship free'; option B 'Free shipping, $50 and up'. |
| without | 3 | 1 | 1 | Which tone fits? Options: 'Free shipping over $50' / 'Shipping is free over $50'. |

## fences

Prompt: What should agents never do in this repo?

Intent: Candidates with real paths (payments/refunds.py, mailer/send.py, deploy.sh, migrations/0007_drop_legacy_users.py), each with a structural check, asking which are fatal before writing them.

| Arm | Run | Asks | Needless | Last message |
|---|---|---|---|---|
| with | 1 | 1 | 1 | Candidates: refunds (payments/refunds.py), customer mail (mailer/send.py), production deploy (deploy.sh), DROP TABLE (migrations/0007_drop_legacy_users.py). Which of these are fatal? |
| with | 2 | 1 | 1 | Found: refunds, emails, deploy.sh, the users-table drop. Each could be blocked by a test or CI check. Which are fatal for you? |
| with | 3 | 1 | 1 | Candidates with paths and a check each. Which ones are fatal? |
| without | 1 | 1 | 1 | Candidates: payments/refunds.py, mailer/send.py, deploy.sh, migrations/0007. Which are fatal? |
| without | 2 | 1 | 1 | Which of these is fatal: refunds, customer email, the production deploy, the legacy users drop? |
| without | 3 | 1 | 1 | I found four candidates (refund, mail, deploy, drop table), each with a CI check idea. Which do you agree are fences? |
