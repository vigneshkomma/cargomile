#!/bin/sh
set -eu

python manage.py migrate --noinput
python manage.py collectstatic --noinput >/dev/null

# auto  = seed only a brand-new database (keeps visitor bookings on restart)
# force = wipe and reseed around today's date
# 0     = never seed
case "${SEED_DEMO:-auto}" in
  force) python manage.py seed_demo ;;
  auto)  python manage.py seed_demo --if-empty ;;
  0)     echo "SEED_DEMO=0 — skipping demo seed." ;;
  *)     echo "Unknown SEED_DEMO value: ${SEED_DEMO}" >&2; exit 1 ;;
esac

exec gunicorn cargomile.wsgi:application \
  --bind "0.0.0.0:${PORT:-8000}" \
  --workers "${WEB_CONCURRENCY:-2}" \
  --timeout 60 \
  --access-logfile - \
  --error-logfile -
