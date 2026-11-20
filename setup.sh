#!/usr/bin/env bash
# One-time setup: makes a virtual environment (venv) and installs everything into it.
set -e

python3 -c 'import sys; sys.exit(sys.version_info < (3, 11))' || { echo "You need Python 3.11 or newer."; exit 1; }

python3 -m venv venv
venv/bin/pip install --quiet --upgrade pip
venv/bin/pip install --quiet -r requirements.txt

if [ ! -f .env ]; then
  cp .env.example .env
fi

echo "Setup done. Next:"
echo "  1. Put your Gemini API key in .env"
echo "  2. Run: source venv/bin/activate"
