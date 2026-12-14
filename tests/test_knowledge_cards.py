from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class KnowledgeCardTest(unittest.TestCase):
    def test_cards_are_valid_and_sorted_by_entry_time(self) -> None:
        cards_dir = ROOT / "library" / "knowledge_cards"
        paths = sorted(cards_dir.glob("*.json"))
        self.assertGreaterEqual(len(paths), 3)
        references = json.loads(
            (ROOT / "content" / "en" / "references.json").read_text(encoding="utf-8")
        )["references"]
        current = json.loads(
            (ROOT / "library" / "notation" / "mother" / "current.json").read_text(encoding="utf-8")
        )
        registry = json.loads(
            (
                ROOT
                / "library"
                / "notation"
                / "mother"
                / "versions"
                / f"{current['version']}.json"
            ).read_text(encoding="utf-8")
        )
        symbol_ids = {item["symbol_id"] for item in registry["symbols"]}
        chapter_ids = {
            f"cm-{path.stem}"
            for path in (ROOT / "content" / "en" / "condensed-matter").glob("*.md")
        }
        timestamps = []
        for path in paths:
            card = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(path.stem, card["card_id"])
            self.assertIn(
                card["kind"],
                {"definition", "model", "method", "theorem", "convention"},
            )
            self.assertIn(card["status"], {"active", "draft", "deprecated"})
            self.assertTrue(card["title"].strip())
            self.assertTrue(card["summary_markdown"].strip())
            self.assertTrue(card["entered_at"].endswith("Z"))
            self.assertIn(card.get("textbook_anchor"), chapter_ids)
            for source_id in card.get("source_refs", []):
                self.assertIn(source_id, references)
            for notation_id in card.get("notation_refs", []):
                self.assertIn(notation_id, symbol_ids)
            zh_path = ROOT / "content" / "zh" / "knowledge_cards" / f"{card['card_id']}.zh.json"
            self.assertTrue(zh_path.exists(), zh_path)
            zh = json.loads(zh_path.read_text(encoding="utf-8"))
            self.assertTrue(zh.get("title", "").strip())
            self.assertTrue(zh.get("summary_markdown", "").strip())
            timestamps.append(card["entered_at"])
        self.assertEqual(len(timestamps), len(set(timestamps)))


if __name__ == "__main__":
    unittest.main()
