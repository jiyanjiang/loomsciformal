from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEWS = ROOT / "library" / "source_reviews"


class SourceReviewTest(unittest.TestCase):
    def test_agent_reviews_have_reports_and_hashes(self) -> None:
        files = sorted(REVIEWS.glob("*.json"))
        self.assertGreaterEqual(len(files), 2)
        for path in files:
            review = json.loads(path.read_text(encoding="utf-8"))
            self.assertIn(review["reviewer_type"], {"agent", "human"})
            self.assertTrue(review["reviewer_id"])
            self.assertIn(review["decision"], {"passed", "flagged", "pending"})
            report = ROOT / review["report_path"]
            self.assertTrue(report.exists(), report)
            digest = hashlib.sha256(report.read_bytes()).hexdigest()
            self.assertEqual(digest, review["report_sha256"])

    def test_target_claims_are_reviewed(self) -> None:
        claims = ROOT / "library" / "claims"
        for name in ("co-domain-wall.json", "heisenberg-chain-ground-energy.json"):
            claim = json.loads((claims / name).read_text(encoding="utf-8"))
            self.assertEqual(claim["source_review_status"], "reviewed")


if __name__ == "__main__":
    unittest.main()
