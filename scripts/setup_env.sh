#!/usr/bin/env bash
set -euo pipefail

# Creates a local virtual environment at .venv and installs requirements
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

if [ -d ".venv" ]; then
  echo ".venv already exists. To recreate, remove .venv and run this script again."
else
  python -m venv .venv
  echo "Created virtualenv at .venv"
fi

source .venv/bin/activate
python -m pip install --upgrade pip
if [ -f requirements.txt ]; then
  pip install -r requirements.txt
  echo "Installed packages from requirements.txt"
else
  echo "No requirements.txt found — activate .venv manually and install packages."
fi

echo "Done. Activate the environment with: source .venv/bin/activate"
