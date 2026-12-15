from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


class DailyTriageTest(unittest.TestCase):
    def test_scoring_prefers_analytic_target(self) -> None:
        import daily_triage

        analytic = daily_triage.score_record(
            "Exact zero modes in a finite SSH chain",
            "We derive an exact closed-form solution and transfer matrix for the finite-size scaling of zero modes.",
        )
        self.assertEqual(analytic["recommended_lane"], "analytic")
        self.assertEqual(analytic["compute_feasibility_32gb"], "high")
        heavy = daily_triage.score_record(
            "Machine learning for a 2D material experiment",
            "We use neural network variational Monte Carlo and density functional theory for a monolayer device.",
        )
        self.assertLess(heavy["score"], analytic["score"])

    def test_seen_includes_exclusions_and_cards(self) -> None:
        import daily_triage

        seen = daily_triage.load_seen()
        self.assertIn("2608.11021", seen)
        if (ROOT / "library" / "triage" / "cards").exists():
            for path in (ROOT / "library" / "triage" / "cards").glob("*.json"):
                card_id = __import__("json").loads(path.read_text(encoding="utf-8"))["arxiv_id"]
                self.assertIn(card_id, seen)


if __name__ == "__main__":
    unittest.main()
