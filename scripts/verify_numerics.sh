#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT/numerics"

PYTHONPATH=. python3 -m unittest discover -s tests -p 'test_*.py' -v
PYTHONPATH=. python3 -m ssh_chain_ed.run --config ssh_chain_ed/configs/ssh_chain_ed.json
