# 2026-11-02 agent ran migrations on staging

- Happened: an agent ran manage.py migrate against staging while testing a new migration. Two tables were rebuilt.
- Cause: guess: the default database in local settings pointed at staging.
- Decided: restored from the nightly snapshot.
- Related: none
- Promotion: stay a record
