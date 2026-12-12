#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

if [ -x .venv/bin/python ]; then
  echo "using existing $ROOT/.venv"
  exit 0
fi

PYTHON="${PYTHON:-}"
if [ -z "$PYTHON" ]; then
  for candidate in python3.12 python3.11 python3.13 python3; do
    if command -v "$candidate" >/dev/null 2>&1; then
      PYTHON="$candidate"
      break
    fi
  done
fi
if [ -z "$PYTHON" ]; then
  echo "no Python interpreter found" >&2
  exit 1
fi

"$PYTHON" -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
echo "created $ROOT/.venv with $("$PYTHON" --version)"
