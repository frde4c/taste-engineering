# shop

Backend for a small online store. Python, Postgres.

- `payments/` refunds through the payment provider
- `mailer/` order and shipping emails to customers
- `migrations/` database migrations, applied by `deploy.sh`
- `deploy.sh` releases to production

Run tests with `python -m pytest`.
