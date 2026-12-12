#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT/numerics"

PYTHON="${PYTHON:-python3}"
PYTHONPATH=. "$PYTHON" -m unittest discover -s tests -p 'test_*.py' -v
PYTHONPATH=. "$PYTHON" -m ssh_chain_ed.run --config ssh_chain_ed/configs/ssh_chain_ed.json
PYTHONPATH=. "$PYTHON" -m heisenberg_dmrg.run --config heisenberg_dmrg/configs/heisenberg_dmrg.json
