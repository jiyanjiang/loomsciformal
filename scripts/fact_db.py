#!/usr/bin/env python3
"""SQLite fact-layer operations for LoomSci Formal.

This is the production-facing database foundation. It deliberately uses only
the Python standard library so it can run on a clean machine and in CI.

Commands:
    init            create a new database and apply migrations
    migrate         apply pending migrations
    validate        integrity, foreign-key, and route checks
    status          table counts and schema version
    backup          binary SQLite backup under var/backups/
    snapshot        SQL text snapshot under db/snapshots/
    restore-test    verify a binary backup can be opened and is intact

Import/export/render cutover is intentionally a later phase. The current JSON
files remain the import seed until the parity gate passes.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / "var" / "fact_layer.sqlite"
MIGRATIONS = ROOT / "db" / "migrations"
BACKUPS = ROOT / "var" / "backups"
SNAPSHOTS = ROOT / "db" / "snapshots"


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(str(path))
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA busy_timeout = 5000")
    return connection


def ensure_meta(connection: sqlite3.Connection) -> None:
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version TEXT PRIMARY KEY,
            applied_at TEXT NOT NULL,
            checksum TEXT NOT NULL
        )
        """
    )
    connection.commit()


def migration_files() -> list[Path]:
    return sorted(MIGRATIONS.glob("*.sql"))


def applied_versions(connection: sqlite3.Connection) -> set[str]:
    ensure_meta(connection)
    rows = connection.execute("SELECT version FROM schema_migrations").fetchall()
    return {row["version"] for row in rows}


def migrate(db_path: Path) -> int:
    files = migration_files()
    if not files:
        raise SystemExit(f"no migrations found in {MIGRATIONS}")
    connection = connect(db_path)
    try:
        applied = applied_versions(connection)
        count = 0
        for path in files:
            version = path.stem
            checksum = sha256_file(path)
            if version in applied:
                continue
            sql = path.read_text(encoding="utf-8")
            version_literal = version.replace("'", "''")
            checksum_literal = checksum.replace("'", "''")
            script = (
                "BEGIN IMMEDIATE;\n"
                + sql
                + "\nINSERT INTO schema_migrations(version, applied_at, checksum) "
                + f"VALUES ('{version_literal}', datetime('now'), '{checksum_literal}');\n"
                + "COMMIT;\n"
            )
            try:
                connection.executescript(script)
            except Exception:
                try:
                    connection.execute("ROLLBACK")
                except sqlite3.Error:
                    pass
                raise
            count += 1
            print(f"applied: {version}")
        print(f"migrations applied: {count}")
        return 0
    finally:
        connection.close()


def init(db_path: Path, force: bool) -> int:
    if db_path.exists():
        if not force:
            raise SystemExit(f"database already exists: {db_path} (use --force to replace)")
        db_path.unlink()
        for suffix in ("-wal", "-shm"):
            sidecar = Path(str(db_path) + suffix)
            if sidecar.exists():
                sidecar.unlink()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    return migrate(db_path)


def table_counts(connection: sqlite3.Connection) -> dict[str, int]:
    tables = [
        "sources",
        "chapters",
        "chapter_sections",
        "definitions",
        "theorems",
        "exercises",
        "exercise_answers",
        "lean_declarations",
        "mechanisms",
        "mechanism_objects",
        "mechanism_laws",
        "composition_edges",
        "source_refs",
        "translations",
        "numerical_models",
        "numerical_claims",
        "numerical_runs",
        "run_outputs",
        "run_claims",
        "reproductions",
        "reproduction_claims",
        "reproduction_runs",
        "reproduction_values",
        "routes",
        "editorial_pages",
        "feedback_targets",
        "source_reviews",
        "knowledge_cards",
        "builds",
        "artifacts",
        "change_log",
    ]
    counts: dict[str, int] = {}
    for table in tables:
        row = connection.execute(f"SELECT COUNT(*) AS n FROM {table}").fetchone()
        counts[table] = int(row["n"])
    return counts


def validate(db_path: Path) -> int:
    if not db_path.exists():
        raise SystemExit(f"database not found: {db_path}")
    connection = connect(db_path)
    errors: list[str] = []
    warnings: list[str] = []
    try:
        integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
        if integrity != "ok":
            errors.append(f"integrity_check: {integrity}")
        fk_rows = connection.execute("PRAGMA foreign_key_check").fetchall()
        if fk_rows:
            errors.append(f"foreign_key_check: {len(fk_rows)} row(s)")
        applied = applied_versions(connection)
        files = migration_files()
        if {path.stem for path in files} != applied:
            errors.append("schema_migrations does not match migration files")
        if not files:
            errors.append("no migration files")
        for route in connection.execute("SELECT route, lang FROM routes"):
            if not str(route["route"]).startswith("/formal/"):
                errors.append(f"route outside /formal/: {route['route']}")
            if route["lang"] not in {"en", "zh-CN"}:
                errors.append(f"invalid route language: {route['route']}")
        malformed = connection.execute(
            "SELECT route FROM routes WHERE route NOT LIKE '/formal/%'"
        ).fetchall()
        if malformed:
            errors.append(f"malformed routes: {len(malformed)}")
        for table, id_column in (
            ("sources", "source_id"),
            ("chapters", "chapter_id"),
            ("theorems", "theorem_id"),
            ("mechanisms", "mechanism_id"),
            ("knowledge_cards", "card_id"),
        ):
            bad = connection.execute(
                f"SELECT COUNT(*) AS n FROM {table} "
                f"WHERE {id_column} IS NULL OR TRIM({id_column}) = ''"
            ).fetchone()
            if bad and int(bad["n"]) > 0:
                errors.append(f"empty id in {table}")
        if errors:
            for item in errors:
                print(f"ERROR: {item}", file=sys.stderr)
            return 1
        for item in warnings:
            print(f"WARN: {item}")
        print("database validation: passed")
        print(f"schema version: {max(applied) if applied else 'none'}")
        return 0
    finally:
        connection.close()


def status(db_path: Path) -> int:
    if not db_path.exists():
        raise SystemExit(f"database not found: {db_path}")
    connection = connect(db_path)
    try:
        applied = sorted(applied_versions(connection))
        print(f"database: {db_path}")
        print(f"schema version: {applied[-1] if applied else 'none'}")
        for table, count in table_counts(connection).items():
            print(f"{table:24s} {count}")
        return 0
    finally:
        connection.close()


def backup(db_path: Path, out: Path | None) -> int:
    if not db_path.exists():
        raise SystemExit(f"database not found: {db_path}")
    BACKUPS.mkdir(parents=True, exist_ok=True)
    destination = out or (BACKUPS / f"fact_layer-{utc_stamp()}.sqlite")
    destination.parent.mkdir(parents=True, exist_ok=True)
    source = connect(db_path)
    target = sqlite3.connect(str(destination))
    try:
        source.backup(target)
        target.commit()
    finally:
        target.close()
        source.close()
    digest = sha256_file(destination)
    print(f"backup: {destination}")
    print(f"sha256: {digest}")
    return 0


def snapshot(db_path: Path, out: Path | None) -> int:
    if not db_path.exists():
        raise SystemExit(f"database not found: {db_path}")
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    destination = out or (SNAPSHOTS / f"fact_layer-{utc_stamp()}.sql")
    destination.parent.mkdir(parents=True, exist_ok=True)
    connection = connect(db_path)
    try:
        lines = list(connection.iterdump())
        applied = sorted(applied_versions(connection))
        schema_version = applied[-1] if applied else "none"
    finally:
        connection.close()
    header = (
        "-- LoomSci Formal fact-layer SQL snapshot\n"
        f"-- generated_at: {datetime.now(timezone.utc).isoformat()}\n"
        f"-- schema: {schema_version}\n\n"
    )
    destination.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")
    digest = sha256_file(destination)
    print(f"snapshot: {destination}")
    print(f"sha256: {digest}")
    return 0


def restore_test(path: Path) -> int:
    if not path.exists():
        raise SystemExit(f"backup not found: {path}")
    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
        if integrity != "ok":
            print(f"restore test: failed ({integrity})", file=sys.stderr)
            return 1
        print(f"restore test: passed ({path})")
        return 0
    finally:
        connection.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="SQLite database path")
    sub = parser.add_subparsers(dest="command", required=True)

    init_parser = sub.add_parser("init", help="create a new database")
    init_parser.add_argument("--force", action="store_true", help="replace an existing database")

    sub.add_parser("migrate", help="apply pending migrations")
    sub.add_parser("validate", help="run integrity and route checks")
    sub.add_parser("status", help="print table counts")

    import_parser = sub.add_parser("import", help="import the legacy JSON seed")
    import_parser.add_argument("--replace", action="store_true", help="replace existing fact data")

    export_parser = sub.add_parser("export", help="export a deterministic fact-layer view")
    export_parser.add_argument("--out", type=Path, default=ROOT / "dist" / "fact_layer")

    parity_parser = sub.add_parser("parity", help="compare database with the legacy fact contract")
    parity_parser.add_argument("--report", type=Path, default=ROOT / "dist" / "db_parity.json")

    backup_parser = sub.add_parser("backup", help="write a binary SQLite backup")
    backup_parser.add_argument("--out", type=Path, default=None)

    snapshot_parser = sub.add_parser("snapshot", help="write a SQL text snapshot")
    snapshot_parser.add_argument("--out", type=Path, default=None)

    restore_parser = sub.add_parser("restore-test", help="verify a binary backup")
    restore_parser.add_argument("path", type=Path)

    args = parser.parse_args()
    if args.command == "init":
        return init(args.db, args.force)
    if args.command == "migrate":
        return migrate(args.db)
    if args.command == "validate":
        return validate(args.db)
    if args.command == "status":
        return status(args.db)
    if args.command == "import":
        from fact_layer_io import import_legacy

        migrate(args.db)
        counts = import_legacy(args.db, replace=args.replace)
        print("imported:")
        for table, count in counts.items():
            print(f"  {table:24s} {count}")
        return 0
    if args.command == "export":
        from fact_layer_io import export_db

        manifest = export_db(args.db, args.out)
        print(f"export: {args.out}")
        print(f"schema: {manifest['schema']} {manifest['schema_version']}")
        for table, count in manifest["counts"].items():
            print(f"  {table:24s} {count}")
        return 0
    if args.command == "parity":
        from fact_layer_io import parity_report

        report = parity_report(args.db, args.report)
        for check in report["checks"]:
            print(
                f"{'PASS' if check['passed'] else 'FAIL'} "
                f"{check['name']}"
            )
        print(f"parity: {'passed' if report['passed'] else 'failed'}")
        print(f"report: {args.report}")
        return 0 if report["passed"] else 1
    if args.command == "backup":
        return backup(args.db, args.out)
    if args.command == "snapshot":
        return snapshot(args.db, args.out)
    if args.command == "restore-test":
        return restore_test(args.path)
    raise SystemExit(f"unknown command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
