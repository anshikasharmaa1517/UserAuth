#!/bin/bash
set -e

echo "Waiting for PostgreSQL..."

# Wait for PostgreSQL server to be ready (without connecting to a specific database)
until PGPASSWORD=nextbigpass psql -h db -U nextbiguser postgres -c '\q' 2>/dev/null; do
  echo "Waiting for PostgreSQL to accept connections..."
  sleep 1
done

echo "PostgreSQL is ready!"

# Ensure the database exists
PGPASSWORD=nextbigpass psql -h db -U nextbiguser postgres -tc "SELECT 1 FROM pg_database WHERE datname = 'nextbigdb'" | grep -q 1 || \
  PGPASSWORD=nextbigpass psql -h db -U nextbiguser postgres -c "CREATE DATABASE nextbigdb"

echo "Database 'nextbigdb' exists!"

# Run migrations
python manage.py migrate --noinput

echo "Starting Django server..."
python manage.py runserver 0.0.0.0:8000

