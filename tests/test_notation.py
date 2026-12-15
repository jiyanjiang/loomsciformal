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

    def test_r2a_fusion_disambiguates_symbols_additively(self) -> None:
        registry = json.loads(
            (NOTATION / "mother" / "versions" / "v0.1.2.json").read_text()
        )
        by_id = {item["symbol_id"]: item for item in registry["symbols"]}
        self.assertEqual(by_id["anisotropy"]["latex"], "K")
        self.assertEqual(by_id["chiral_operator"]["latex"], r"\Gamma")
        self.assertEqual(by_id["particle_hole_map"]["latex"], "C")
        self.assertEqual(by_id["particle_sector"]["latex"], "k")
        self.assertEqual(by_id["kitaev_exchange"]["latex"], r"K_{\mathrm{K}}")
        self.assertEqual(by_id["offdiag_exchange_gamma"]["latex"], r"\Gamma_{\mathrm{od}}")
        self.assertEqual(by_id["chern_number"]["latex"], r"\mathcal{C}_n")
        self.assertEqual(by_id["crystal_momentum"]["latex"], r"\mathbf{k}")
        self.assertEqual(by_id["temperature"]["status"], "provisional")

    def test_r3a_fusion_preserves_old_symbols(self) -> None:
        current = json.loads((NOTATION / "mother" / "current.json").read_text())
        self.assertEqual(current["version"], "v0.1.3")
        registry = json.loads(
            (NOTATION / "mother" / "versions" / "v0.1.3.json").read_text()
        )
        by_id = {item["symbol_id"]: item for item in registry["symbols"]}
        self.assertEqual(by_id["fock_chiral_involution"]["latex"], "U")
        self.assertEqual(by_id["particle_hole_map"]["latex"], "C")
        self.assertEqual(by_id["mode_or_site_count"]["latex"], "N")
        self.assertEqual(by_id["temperature"]["latex"], "T")
        self.assertEqual(by_id["floquet_unitary"]["latex"], "U_F")
        self.assertEqual(by_id["drive_period"]["latex"], r"T_{\mathrm{drive}}")
        self.assertEqual(by_id["sector_dimension"]["latex"], "D")
        self.assertEqual(by_id["chiral_imbalance"]["latex"], r"\nu_0, \nu_\pi")
        self.assertEqual(by_id["half_period_unitary"]["status"], "provisional")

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
