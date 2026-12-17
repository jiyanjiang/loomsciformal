# LoomSci Formal — TAA backup SOP v1.0

Date: 2026-12-14
Destination: `/Users/jiyanjiang/Loom_Projects/loomsciformal_backups` (migrated 2026-12-17; previously `reading/reports/taa_backup`)

## 1. What is backed up

Each TAA backup is a self-contained zip containing:

- `loomsciformal.bundle` — full git history, branches, tags;
- latest SQL fact-layer snapshot;
- latest binary SQLite backup;
- `README.md`, `CITATION.cff`, `LICENSE`, `llms.txt`;
- `docs/`;
- `db/migrations/`, `db/README.md`;
- `schemas/`;
- `scripts/fact_db.py`, `scripts/fact_layer_io.py`, `scripts/backup_to_taa.py`;
- `backup-manifest.json` — commit, tags, schema, file hashes.

The live SQLite database is not served publicly and is not committed to git.

## 2. Preconditions

- `var/fact_layer.sqlite` exists;
- migrations are applied;
- `fact_db.py validate` passes;
- a recent SQL snapshot exists;
- a recent binary backup exists.

## 3. Procedure

```bash
cd /Users/jiyanjiang/Loom_Projects/loomsciformal

python3 scripts/fact_db.py validate
python3 scripts/fact_db.py snapshot
python3 scripts/fact_db.py backup
python3 scripts/backup_to_taa.py
```

The script writes:

```text
/Users/jiyanjiang/Loom_Projects/loomsciformal_backups/LoomSci_Formal_Backup_<UTC timestamp>.zip
/Users/jiyanjiang/Loom_Projects/loomsciformal_backups/LoomSci_Formal_Backup_<UTC timestamp>.zip.sha256
```

## 4. Verification

1. Check the sidecar SHA-256.
2. Open the zip and inspect `backup-manifest.json`.
3. Confirm the manifest commit equals `git rev-parse HEAD`.
4. Restore the SQLite backup into `/tmp` and run:

```bash
python3 scripts/fact_db.py --db /tmp/fact-restore.sqlite validate
```

5. Confirm the schema version and table counts.

## 5. Retention

- Keep at least the last 10 TAA backups.
- Keep at least one backup from before each database migration.
- Keep at least one off-machine copy.
- Do not delete the only pre-migration backup until the migration has passed a
  restore drill and a release.

## 6. When to run

- before a database migration;
- before a release that changes data;
- after a source-review status change;
- weekly during active development;
- before a large schema or route change.

## 7. Failure handling

If the backup or restore test fails:

1. stop the release;
2. keep the failed artifact for inspection;
3. do not delete the last known good backup;
4. record an incident note;
5. fix the backup path or database first.
