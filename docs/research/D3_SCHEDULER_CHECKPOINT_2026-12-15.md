# D3 scheduler and operations checkpoint

Date: 2026-12-15
Status: D3 implemented and scheduler activated; awaiting acceptance.

## Scope

Activate the 00:30 local daily triage scheduler and harden the wrapper with
locking, dry-run, logs and last-run state. No heavy reproduction and no claim
creation.

## Acceptance criteria

- [x] launchd plist valid and installed at
  `~/Library/LaunchAgents/com.loomsci.daily-triage.plist`;
- [x] service loaded in `gui/501` with calendar trigger Hour=0 Minute=30;
- [x] wrapper has lock protection, `TRIAGE_DRY_RUN=1`, state JSON and logs;
- [x] dry-run wrapper run exits 0 and writes `var/logs/last_run.json` with
  `status: ok`, `dry_run: true`;
- [x] operations runbook documented in
  `docs/ops/DAILY_TRIAGE_OPERATIONS_v0.1.0.md`;
- [x] no reproduction/claim/evidence changes; no hardware detail in public C1;
- [x] `scripts/verify.sh` passes and site audit has 0 broken links;
- [x] release v0.50.0 published and live checked;
- [x] TAA backup recorded (`LoomSci_Formal_Backup_20261215T121322Z.zip`, SHA-256 `808a36cd73edf124f8dac79c1f53bdbbb4920fc62eb492eaaecea9a439bd0d93`).

## Pause rule

After D3 acceptance, pause unless a new scope decision is given. Future
translation automation or batch-processing extensions require a new explicit
task.
