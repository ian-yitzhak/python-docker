#!/bin/sh
set -e

# Apply migrations before starting the server.
python manage.py migrate --noinput

exec "$@"
