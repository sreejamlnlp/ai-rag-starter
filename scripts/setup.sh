#!/usr/bin/env bash
# Local dev bootstrap (Linux / macOS).
# Usage:  ./scripts/setup.sh
set -euo pipefail

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -e ".[dev]"

if [ ! -f ".env" ]; then
  cp .env.example .env
  echo "Created .env from .env.example - fill in your secrets."
fi

echo "Setup complete. Run tests with: pytest"
