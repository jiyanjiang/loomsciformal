import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "en"
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")


class AgentDataTest(unittest.TestCase):
    def test_agent_data_has_no_cjk(self):
        for path in DATA.rglob("*"):
            if path.suffix in {".json", ".md"}:
                text = path.read_text(encoding="utf-8")
                self.assertIsNone(CJK_RE.search(text), f"CJK text in {path}")

    def test_index_and_theorems(self):
        index = json.loads((DATA / "index.json").read_text(encoding="utf-8"))
        theorems = json.loads((DATA / "theorems.json").read_text(encoding="utf-8"))
        self.assertEqual(index["language"], "en")
        self.assertEqual(theorems["language"], "en")
        self.assertEqual(len(index["chapters"]), 1)
        self.assertEqual(len(theorems["theorems"]), 6)

    def test_ids_are_unique_and_chapter_matches(self):
        chapter = json.loads(
            (DATA / "condensed-matter" / "spin.json").read_text(encoding="utf-8")
        )
        ids = [d["id"] for d in chapter["definitions"]]
        ids += [t["id"] for t in chapter["theorems"]]
        ids += [e["id"] for e in chapter["exercises"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(
            {t["id"] for t in chapter["theorems"]},
            {t["id"] for t in json.loads(
                (DATA / "theorems.json").read_text(encoding="utf-8")
            )["theorems"]},
        )

    def test_no_false_proof_claims(self):
        theorems = json.loads((DATA / "theorems.json").read_text(encoding="utf-8"))
        for theorem in theorems["theorems"]:
            self.assertIn(
                theorem["formal_status"],
                {"unstated", "statement_review", "proof_open", "proved"},
            )
            self.assertIn(theorem["statement_audit"], {"pending", "passed", "flagged"})
            if theorem["formal_status"] == "proved":
                self.assertTrue(theorem["lean_file"])

    def test_llms_is_english_only(self):
        text = (ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIsNone(CJK_RE.search(text))
        self.assertIn("/formal/data/en/index.json", text)
        self.assertIn("/formal/data/en/theorems.json", text)
        self.assertIn("/formal/data/en/mechanisms.json", text)

    def test_mechanism_laws_match_theorems(self):
        registry = json.loads((DATA / "mechanisms.json").read_text(encoding="utf-8"))
        chapter = json.loads(
            (DATA / "condensed-matter" / "spin.json").read_text(encoding="utf-8")
        )
        self.assertEqual(registry["schema"], "loomsci.formal.mechanisms.v1")
        self.assertEqual(len(registry["mechanisms"]), 1)
        mechanism = registry["mechanisms"][0]
        self.assertEqual(mechanism["mechanism_id"], chapter["chapter_id"])
        self.assertEqual(
            {law["id"] for law in mechanism["laws"]},
            {theorem["id"] for theorem in chapter["theorems"]},
        )
        object_ids = {obj["id"] for obj in mechanism["objects"]}
        for law in mechanism["laws"]:
            self.assertIn(law["src"], object_ids)
            self.assertIn(law["dst"], object_ids)
            self.assertTrue(law["assumptions"])
            self.assertTrue(law["source_refs"])
            self.assertIn(law["formal_status"], {"unstated", "statement_review", "proof_open", "proved"})
            self.assertIn(law["statement_audit"], {"pending", "passed", "flagged"})

    def test_mechanism_hashes_match_sources(self):
        chapter = json.loads(
            (DATA / "condensed-matter" / "spin.json").read_text(encoding="utf-8")
        )
        hashes = chapter["mechanism"]["hashes"]
        for key, rel in (
            ("chapter_markdown_sha256", "content/en/condensed-matter/spin.md"),
            ("mechanism_card_sha256", "content/en/mechanisms/cm-spin.json"),
            ("references_sha256", "content/en/references.json"),
        ):
            digest = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
            self.assertEqual(hashes[key], digest)
            self.assertRegex(hashes[key], r"^[a-f0-9]{64}$")

    def test_mechanism_statuses_are_separate(self):
        mechanism = json.loads(
            (DATA / "mechanisms" / "cm-spin.json").read_text(encoding="utf-8")
        )
        self.assertIn(mechanism["source_review_status"], {"pending", "reviewed", "flagged"})
        self.assertIn(mechanism["numerical_status"], {"not_run", "passed", "failed", "not_applicable"})
        self.assertIn(mechanism["evidence_status"], {"open", "partial", "supported", "confirmed"})
        self.assertIn(mechanism["composition_status"], {"none", "candidate", "typed", "verified"})
        self.assertEqual(mechanism["composition_edges"], [])


if __name__ == "__main__":
    unittest.main()
