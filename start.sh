#!/usr/bin/env bash
set -e

cd -- "$(dirname -- "$0")"

python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt

.venv/bin/gunicorn --daemon --worker-class gevent --bind 0.0.0.0:8001 \
    --pid lab2.pid --error-logfile lab2.log server:app
