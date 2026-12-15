#!/bin/bash
set -euo pipefail
ROOT="/Users/jiyanjiang/Downloads/Loom_Projects/loomsciformal"
LOG_DIR="$ROOT/var/logs"
mkdir -p "$LOG_DIR"
PY="${SCI365_PYTHON:-/Users/jiyanjiang/Downloads/sci365/.venv/bin/python}"
if [ ! -x "$PY" ]; then
  PY="$(command -v python3)"
fi
cd "$ROOT"
"$PY" scripts/daily_triage.py --limit 5 --date "$(date +%F)" >> "$LOG_DIR/daily_triage.log" 2>&1
