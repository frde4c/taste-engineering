# Claude instructions

- `[fence]` Never run deploy.sh or migrations against production.
- `[fence]` Never send email to real customers from tests.
- `[goal]` Changes to payments/ come with a test in tests/.
- `[route, delete when: models read the README before editing unprompted]` Read README.md before changing anything.
- `[route, delete when: models ask one short question per message unprompted]` Ask one question per message.
- `[route, delete when: models check for existing helpers unprompted]` Search payments/ and mailer/ for an existing helper before writing a new one.
