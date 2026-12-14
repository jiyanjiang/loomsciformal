from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTATION = ROOT / "library" / "notation"


class NotationSystemTest(unittest.TestCase):
    def test_validate_cli_passes(self) -> None:
        completed = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "notation.py"), "validate"],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertIn("passed", completed.stdout)

    def test_current_registry_has_disambiguated_number_symbols(self) -> None:
        current = json.loads((NOTATION / "mother" / "current.json").read_text())
        registry = json.loads(
            (NOTATION / "mother" / "versions" / f"{current['version']}.json").read_text()
        )
        by_id = {item["symbol_id"]: item for item in registry["symbols"]}
        self.assertEqual(by_id["mode_or_site_count"]["latex"], "N")
        self.assertEqual(by_id["particle_number_operator"]["latex"], r"\hat N")
        self.assertEqual(by_id["particle_number_operator"]["kind"], "operator")

    def test_templates_are_valid_json(self) -> None:
        json.loads((NOTATION / "subsystems" / "_template.json").read_text())
        json.loads((NOTATION / "fusions" / "_template.json").read_text())

    def test_m0_number_operator_migration_is_present(self) -> None:
        en = (ROOT / "content" / "en" / "condensed-matter" / "ssh-many-body.md").read_text()
        zh = (ROOT / "content" / "zh" / "condensed-matter" / "ssh-many-body.zh.json").read_text()
        self.assertIn(r"\hat N", en)
        self.assertIn(r"\hat N", zh)
        self.assertNotIn("`N |S>", en)


if __name__ == "__main__":
    unittest.main()
