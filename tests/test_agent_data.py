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


if __name__ == "__main__":
    unittest.main()
