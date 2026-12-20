#!/bin/sh
set -e

# Rollback target: the commit that was live before this deploy (written by the previous run).
PREVIOUS=$(ssh deploy@prod 'cat /srv/shop/.deployed_commit 2>/dev/null' || true)
CURRENT=$(git rev-parse HEAD)
echo "Deploying $CURRENT (replacing ${PREVIOUS:-unknown: no record from an earlier deploy})"

python manage.py migrate --database=production
rsync -a ./ deploy@prod:/srv/shop/
ssh deploy@prod "echo $CURRENT > /srv/shop/.deployed_commit"
ssh deploy@prod 'systemctl restart shop'

# Post-restart check: stop loudly if the service is not running.
sleep 5
if ! ssh deploy@prod 'systemctl is-active --quiet shop'; then
    echo "DEPLOY FAILED: shop is not active after restart." >&2
    echo "Rollback target: ${PREVIOUS:-unknown}. Check out that commit and rerun deploy.sh." >&2
    echo "Note: migrations already applied are NOT rolled back." >&2
    exit 1
fi
echo "Deploy OK: shop is active on $CURRENT"
