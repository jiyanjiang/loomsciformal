from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "data" / "en" / "library"


class NumericalLibraryTest(unittest.TestCase):
    def test_library_index_and_records(self) -> None:
        index = json.loads((LIBRARY / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(index["schema"], "loomsci.numerical.index.v1")
        self.assertGreaterEqual(index["model_count"], 1)
        self.assertGreaterEqual(index["claim_count"], 1)

        claims = json.loads((LIBRARY / "claims.json").read_text(encoding="utf-8"))["claims"]
        self.assertEqual(len(claims), index["claim_count"])
        claim = claims[0]
        self.assertIn("status_axes", claim)
        self.assertIn(claim["status_axes"]["numerical_status"], {"not_run", "passed", "failed"})

    def test_run_hashes_exist_when_runs_are_present(self) -> None:
        index = json.loads((LIBRARY / "index.json").read_text(encoding="utf-8"))
        if index["run_count"] == 0:
            self.skipTest("no numerical run has been generated yet")
        runs = json.loads((LIBRARY / "runs.json").read_text(encoding="utf-8"))["runs"]
        for run in runs:
            for output in run["outputs"]:
                path = ROOT / output["path"]
                self.assertTrue(path.exists(), path)
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                self.assertEqual(digest, output["sha256"])

    def test_schemas_exist(self) -> None:
        for name in (
            "model.schema.json",
            "claim.schema.json",
            "numerical-run.schema.json",
            "reproduction.schema.json",
        ):
            self.assertTrue((ROOT / "schemas" / name).exists(), name)


if __name__ == "__main__":
    unittest.main()


class FactLayerTest(unittest.TestCase):
    def test_fact_layer_and_feedback_index(self) -> None:
        facts = json.loads((ROOT / "data" / "facts" / "index.json").read_text(encoding="utf-8"))
        library = json.loads((ROOT / "data" / "en" / "library" / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(facts["claim_count"], library["claim_count"])
        self.assertEqual(facts["run_count"], library["run_count"])
        claims = json.loads((ROOT / "data" / "facts" / "library" / "claims.json").read_text(encoding="utf-8"))["claims"]
        for claim in claims:
            self.assertEqual(claim["feedback_id"], claim["claim_id"])
            self.assertNotIn("statement", claim)
            self.assertIn("views", claim)
        feedback = json.loads((ROOT / "data" / "en" / "feedback" / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(set(feedback["pages"]), {claim["claim_id"] for claim in claims})


class SourceLayerTest(unittest.TestCase):
    def test_source_card_and_reference_values(self) -> None:
        sources = json.loads((ROOT / "data" / "en" / "library" / "sources.json").read_text(encoding="utf-8"))["sources"]
        self.assertGreaterEqual(len(sources), 1)
        source = next(item for item in sources if item["source_id"] == "wojtkiewicz-skolasinski-2014")
        self.assertEqual(source["identifiers"]["arxiv_id"], "1410.5322")
        self.assertEqual(source["review_status"], "reviewed")
        self.assertEqual(source["reviewer_type"], "agent")
        self.assertEqual(source["reviewer_id"], "Alice")
        reproduction = json.loads(
            (ROOT / "data" / "en" / "library" / "reproductions" / "rep-heisenberg-dmrg.json").read_text(encoding="utf-8")
        )
        self.assertEqual(reproduction["comparison"]["kind"], "paper_table")
        self.assertEqual(len(reproduction["reference_values"]), 3)
