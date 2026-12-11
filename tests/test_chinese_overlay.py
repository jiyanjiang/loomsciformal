import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "en" / "condensed-matter"
ZH = ROOT / "content" / "zh" / "condensed-matter"


class ChineseOverlayTest(unittest.TestCase):
    def test_every_english_block_has_chinese_translation(self):
        for data_path in sorted(DATA.glob("*.json")):
            chapter = json.loads(data_path.read_text(encoding="utf-8"))
            overlay_path = ZH / f"{chapter['slug']}.zh.json"
            self.assertTrue(overlay_path.exists(), f"missing {overlay_path}")
            overlay = json.loads(overlay_path.read_text(encoding="utf-8"))
            self.assertEqual(overlay["chapter_id"], chapter["chapter_id"])

            for section in chapter["sections"]:
                self.assertIn(section["id"], overlay["section_titles"])
                if section.get("body_markdown"):
                    self.assertIn(section["id"], overlay["sections"])
            for definition in chapter["definitions"]:
                self.assertIn(definition["id"], overlay["definitions"])
            for theorem in chapter["theorems"]:
                self.assertIn(theorem["id"], overlay["theorems"])
                self.assertIn(theorem["id"], overlay["theorem_assumptions"])
            for exercise in chapter["exercises"]:
                self.assertIn(exercise["id"], overlay["exercises"])
            for answer in chapter["answers"]:
                self.assertIn(answer["for"], overlay["answers"])

            for value in (
                list(overlay["sections"].values())
                + list(overlay["definitions"].values())
                + list(overlay["theorems"].values())
                + list(overlay["exercises"].values())
                + list(overlay["answers"].values())
            ):
                self.assertTrue(value.strip())


if __name__ == "__main__":
    unittest.main()
