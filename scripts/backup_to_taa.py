#!/usr/bin/env python3
"""Create a self-contained LoomSci Formal backup in the TAA backup directory.

The backup contains:
  - a git bundle with all refs and tags;
  - the latest SQL fact-layer snapshot;
  - the latest binary SQLite backup;
  - selected source/docs/scripts needed for a quick restore;
  - a manifest with commit, tag, schema, and checksums.

The database itself is not committed to git. This script is the off-repo
recovery path.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TAA = Path(
    "/Users/jiyanjiang/Downloads/share/web_backend/reading/reports/taa_backup"
)
SNAPSHOTS = ROOT / "db" / "snapshots"
BACKUPS = ROOT / "var" / "backups"
DB = ROOT / "var" / "fact_layer.sqlite"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run(command: list[str], cwd: Path | None = None) -> str:
    completed = subprocess.run(
        command, cwd=cwd, check=True, text=True, capture_output=True
    )
    return completed.stdout.strip()


def latest(pattern: str, directory: Path) -> Path | None:
    files = sorted(directory.glob(pattern), key=lambda path: path.stat().st_mtime)
    return files[-1] if files else None


def copy_tree(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        shutil.copytree(source, destination)
    else:
        shutil.copy2(source, destination)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=DEFAULT_TAA)
    parser.add_argument("--db", type=Path, default=DB)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if not args.db.exists():
        raise SystemExit(f"database not found: {args.db}")
    args.dest.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    archive_name = f"LoomSci_Formal_Backup_{stamp}.zip"
    archive_path = args.dest / archive_name

    with tempfile.TemporaryDirectory(prefix="loomsci-taa-") as temporary:
        stage = Path(temporary) / "LoomSci_Formal_Backup"
        stage.mkdir(parents=True)

        # Full git history, branches, and tags.
        run(
            ["git", "bundle", "create", str(stage / "loomsciformal.bundle"), "--all"],
            cwd=ROOT,
        )

        # Fact layer recovery artifacts.
        snapshot = latest("*.sql", SNAPSHOTS)
        backup = latest("*.sqlite", BACKUPS)
        if snapshot:
            shutil.copy2(snapshot, stage / snapshot.name)
        if backup:
            shutil.copy2(backup, stage / backup.name)

        # Source/documentation needed for quick restore and review.
        for relative in (
            "README.md",
            "CITATION.cff",
            "LICENSE",
            "llms.txt",
            "docs",
            "db/migrations",
            "db/README.md",
            "schemas",
            "scripts/fact_db.py",
            "scripts/fact_layer_io.py",
            "scripts/backup_to_taa.py",
        ):
            source = ROOT / relative
            if source.exists():
                copy_tree(source, stage / relative)

        commit = run(["git", "rev-parse", "HEAD"], cwd=ROOT)
        tags = run(["git", "tag", "--points-at", "HEAD"], cwd=ROOT)
        manifest = {
            "schema": "loomsci.backup.taa.v1",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "repo": "loomsciformal",
            "commit": commit,
            "tags": tags.splitlines(),
            "database": str(args.db),
            "snapshot": snapshot.name if snapshot else None,
            "snapshot_sha256": sha256_file(snapshot) if snapshot else None,
            "binary_backup": backup.name if backup else None,
            "binary_backup_sha256": sha256_file(backup) if backup else None,
            "files": [],
        }
        for path in sorted(stage.rglob("*")):
            if path.is_file():
                manifest["files"].append(
                    {
                        "path": str(path.relative_to(stage)),
                        "sha256": sha256_file(path),
                        "size": path.stat().st_size,
                    }
                )
        (stage / "backup-manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

        if args.dry_run:
            print(f"dry run: would write {archive_path}")
            print(f"files: {len(manifest['files']) + 1}")
            return 0

        with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(stage))

    digest = sha256_file(archive_path)
    sidecar = archive_path.with_suffix(archive_path.suffix + ".sha256")
    sidecar.write_text(f"{digest}  {archive_path.name}\n", encoding="utf-8")
    print(f"backup: {archive_path}")
    print(f"sha256: {digest}")
    print(f"sidecar: {sidecar}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
