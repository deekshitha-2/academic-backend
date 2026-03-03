#!/bin/bash
set -e

echo "Starting Academic Platform API..."

# Run migrations
alembic upgrade head

# Start the application
python wsgi.py
