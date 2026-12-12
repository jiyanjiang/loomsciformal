#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "== Python build =="
python3 scripts/build.py

echo "== Numerical library build =="
python3 scripts/build_library.py

echo "== Python tests =="
python3 -m unittest discover -s tests -p 'test_*.py'

echo "== Lean build and axiom audit =="
python3 scripts/check_lean.py

echo "== Public site build =="
python3 scripts/build_public.py --out dist/formal
