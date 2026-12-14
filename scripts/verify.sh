#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "== Notation registry =="
python3 scripts/notation.py validate

echo "== Python build =="
python3 scripts/build.py

echo "== Numerical library build =="
python3 scripts/build_library.py

echo "== Fact database schema, import, export, parity =="
TMP_FACT_DB="$(mktemp -t loomsciformal-factdb.XXXXXX.sqlite)"
TMP_FACT_EXPORT="$(mktemp -d -t loomsciformal-factexport.XXXXXX)"
TMP_FACT_REPORT="$(mktemp -t loomsciformal-factparity.XXXXXX.json)"
rm -f "$TMP_FACT_DB"
python3 scripts/fact_db.py --db "$TMP_FACT_DB" init
python3 scripts/fact_db.py --db "$TMP_FACT_DB" import
python3 scripts/fact_db.py --db "$TMP_FACT_DB" validate
python3 scripts/fact_db.py --db "$TMP_FACT_DB" export --out "$TMP_FACT_EXPORT" >/dev/null
python3 scripts/fact_db.py --db "$TMP_FACT_DB" parity --report "$TMP_FACT_REPORT" >/dev/null
echo "fact database parity: passed"

echo "== Python tests =="
python3 -m unittest discover -s tests -p 'test_*.py'

echo "== Lean build and axiom audit =="
python3 scripts/check_lean.py

echo "== Public site build =="
python3 scripts/build_public.py --db "$TMP_FACT_DB" --out dist/formal --clean

rm -rf "$TMP_FACT_DB" "$TMP_FACT_DB-wal" "$TMP_FACT_DB-shm" "$TMP_FACT_EXPORT" "$TMP_FACT_REPORT"
