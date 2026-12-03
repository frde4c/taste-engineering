#!/bin/sh
set -e
python manage.py migrate --database=production
rsync -a ./ deploy@prod:/srv/shop/
ssh deploy@prod 'systemctl restart shop'
