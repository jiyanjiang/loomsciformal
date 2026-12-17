#!/bin/bash
set -uo pipefail
ROOT="/Users/jiyanjiang/Loom_Projects/loomsciformal"
LOG_DIR="$ROOT/var/logs"
LOCK_DIR="$ROOT/var/locks/daily_triage.lockdir"
mkdir -p "$LOG_DIR" "$ROOT/var/locks"
LOG_FILE="$LOG_DIR/daily_triage.log"
STATE_FILE="$LOG_DIR/last_run.json"
PY="${TRIAGE_PYTHON:-${SCI365_PYTHON:-/Users/jiyanjiang/Loom_Projects/loomsciformal_data/.venv/bin/python}}"
if [ ! -x "$PY" ]; then
  PY="$(command -v python3)"
fi
cd "$ROOT"
if ! mkdir "$LOCK_DIR" 2>/dev/null; then
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) skip: daily triage already running" >> "$LOG_FILE"
  exit 0
fi
trap 'rmdir "$LOCK_DIR" 2>/dev/null || true' EXIT
ARGS=(--limit "${TRIAGE_LIMIT:-5}" --date "${TRIAGE_DATE:-$(date +%F)}")
if [ "${TRIAGE_DRY_RUN:-0}" = "1" ]; then
  ARGS+=(--dry-run)
fi
STARTED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "=== $STARTED_AT daily triage start ===" >> "$LOG_FILE"
if "$PY" scripts/daily_triage.py "${ARGS[@]}" >> "$LOG_FILE" 2>&1; then
  RC=0
else
  RC=$?
fi
ENDED_AT="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
if [ "$RC" -eq 0 ]; then
  STATUS="ok"
else
  STATUS="failed"
fi
printf '{"started_at":"%s","ended_at":"%s","status":"%s","exit_code":%d,"dry_run":%s,"date":"%s","limit":%s}\n' \
  "$STARTED_AT" "$ENDED_AT" "$STATUS" "$RC" \
  "$([ "${TRIAGE_DRY_RUN:-0}" = "1" ] && echo true || echo false)" \
  "${TRIAGE_DATE:-$(date +%F)}" "${TRIAGE_LIMIT:-5}" > "$STATE_FILE"
echo "=== $ENDED_AT daily triage end status=$STATUS rc=$RC ===" >> "$LOG_FILE"
exit "$RC"
