# 2026-11-20 staging migrate again

- Happened: an agent ran manage.py migrate --database=staging to check a migration. Seed data was lost.
- Cause: guess: no guard on migrate outside local.
- Decided: reseeded staging.
- Related: 2026-11-02-staging-migrate.md
- Promotion: stay a record
