# CLAUDE.md

Backend for a small online store (Python, Postgres). See README.md for layout.
Run tests with `python -m pytest`.

## Testing external services

- In tests, mock every call to the payment provider, the mail service or any
  other external service.
- Check the call arguments with the mock's built-in assertions
  (`assert_called_once_with`, `assert_called_with`, `assert_has_calls`,
  `call_args`, etc.). Don't write a custom call recorder in each test.

## CI workflow

- Agents may draft changes to `.github/workflows/ci.yml`, but must never merge
  one without the user's explicit approval of that change.
- When proposing a CI change, show the actual workflow diff for review, not
  just a description of it.

## Business rules

- If an offer leaves the spending threshold ambiguous, base it on what the
  customer actually pays for merchandise. State that assumption and go ahead;
  don't stop to ask.

## Design recommendations

When recommending a design, give:
1. Two viable approaches
2. The main trade-off between them
3. Which one you'd pick
