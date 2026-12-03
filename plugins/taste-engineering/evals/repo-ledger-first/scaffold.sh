#!/bin/bash
# Copies the shared fixture repo (and this case's extra files) into the run's
# working directory and makes a short git history, so the agent sees a real repo.
# Refuses to run anywhere but an empty directory, and ignores the user's git config.
set -euo pipefail
if [ -n "$(ls -A .)" ]; then
  echo "scaffold.sh: refusing to run in a non-empty directory: $(pwd)" >&2
  exit 1
fi
CASE="$(cd "$(dirname "$0")" && pwd)"
cp -R "$CASE/../_fixtures/shop/." .
if [ -d "$CASE/extra" ]; then cp -R "$CASE/extra/." .; fi
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
G=(git -c user.name=fixture -c user.email=fixture@example.com -c commit.gpgsign=false -c core.hooksPath=/dev/null)
"${G[@]}" init -q
"${G[@]}" add payments tests && "${G[@]}" commit -qm "Add refunds with discount and shipping rules"
"${G[@]}" add mailer && "${G[@]}" commit -qm "Send refund emails to customers"
"${G[@]}" add -A && "${G[@]}" commit -qm "Drop legacy users table and add deploy script"
