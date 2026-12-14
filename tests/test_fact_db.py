from __future__ import annotations

import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "fact_db.py"


class FactDatabaseTest(unittest.TestCase):
    def test_init_validate_and_schema(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            db_path = Path(directory) / "fact.sqlite"
            subprocess.run(
                [sys.executable, str(SCRIPT), "--db", str(db_path), "init"],
                check=True,
                capture_output=True,
                text=True,
            )
            subprocess.run(
                [sys.executable, str(SCRIPT), "--db", str(db_path), "validate"],
                check=True,
                capture_output=True,
                text=True,
            )
            connection = sqlite3.connect(db_path)
            try:
                version = connection.execute(
                    "SELECT version FROM schema_migrations"
                ).fetchone()[0]
                self.assertEqual(version, "0001_init")
                tables = {
                    row[0]
                    for row in connection.execute(
                        "SELECT name FROM sqlite_master WHERE type = 'table'"
                    )
                }
                for table in (
                    "chapters",
                    "theorems",
                    "mechanisms",
                    "numerical_claims",
                    "numerical_runs",
                    "reproductions",
                    "routes",
                    "editorial_pages",
                ):
                    self.assertIn(table, tables)
            finally:
                connection.close()


if __name__ == "__main__":
    unittest.main()
