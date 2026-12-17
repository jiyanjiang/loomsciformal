# Daily triage operations runbook v0.1.0

Date: 2026-12-15
Scope: local daily preprint triage scheduler (D3) on macOS launchd.

## Installed service

```text
label: com.loomsci.daily-triage
plist: ~/Library/LaunchAgents/com.loomsci.daily-triage.plist
repo template: ops/launchd/com.loomsci.daily-triage.plist
schedule: daily 00:30 local time
wrapper: scripts/run_daily_triage.sh
python: /Users/jiyanjiang/Loom_Projects/loomsciformal_data/.venv/bin/python (via env override TRIAGE_PYTHON / SCI365_PYTHON)
```

## Manual trigger / dry-run

```bash
cd /Users/jiyanjiang/Loom_Projects/loomsciformal
TRIAGE_DRY_RUN=1 scripts/run_daily_triage.sh   # selection only, no files written
scripts/run_daily_triage.sh                    # real daily batch for today
```

Optional env overrides: `TRIAGE_LIMIT` (3-5), `TRIAGE_DATE` (YYYY-MM-DD), `TRIAGE_CORPUS`
(default `/Users/jiyanjiang/Loom_Projects/loomsciformal_data/arxiv_delta`).

## Logs and state

```text
var/logs/daily_triage.log
var/logs/last_run.json
var/logs/daily_triage.launchd.out.log
var/logs/daily_triage.launchd.err.log
```

The wrapper uses a lock directory `var/locks/daily_triage.lockdir` to prevent
overlapping runs.

## Service control

```bash
launchctl print gui/$(id -u)/com.loomsci.daily-triage | grep -A8 'event triggers'
launchctl kickstart -k gui/$(id -u)/com.loomsci.daily-triage  # trigger once
launchctl bootout gui/$(id -u)/com.loomsci.daily-triage       # stop/unload
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.loomsci.daily-triage.plist
```

## Boundaries

- D3 only runs triage metadata/abstract selection + daily digest generation;
- it never launches reproduction or creates claims;
- Chinese translation overlays remain an agent translation step for the batch;
  missing overlay falls back to `中文译文待补`;
- feedback remains local CLI `scripts/triage_feedback.py`;
- public C1 pages must not show personal hardware details (`本地可行性` only).

## Path migration (2026-12-17)

The launchd agent previously failed with `Operation not permitted` because macOS
TCC blocked launchd-spawned `/bin/zsh` and `/bin/bash` from reading files under
`~/Downloads`. The runtime was migrated out of the protected folder:

```text
repo:     /Users/jiyanjiang/Loom_Projects/loomsciformal
python:   /Users/jiyanjiang/Loom_Projects/loomsciformal_data/.venv/bin/python
corpus:   /Users/jiyanjiang/Loom_Projects/loomsciformal_data/arxiv_delta
backups:  /Users/jiyanjiang/Loom_Projects/loomsciformal_backups
```

The installed plist `~/Library/LaunchAgents/com.loomsci.daily-triage.plist`
points to the new path; reload it with bootout/bootstrap after any path change.
