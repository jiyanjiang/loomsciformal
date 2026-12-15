from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


class KnowledgeFeedRenderingTest(unittest.TestCase):
    def test_index_paginates_30_per_page(self) -> None:
        import build_public

        cards = [
            {
                "card_id": f"card-{index:02d}",
                "title": f"Card {index}",
                "kind": "definition",
                "domain": "test",
                "summary_markdown": "summary",
                "entered_at": f"2026-12-15T00:{index:02d}:00Z",
            }
            for index in range(31)
        ]
        page1 = build_public.render_knowledge_cards_index_zh(cards, 1, 2)
        page2 = build_public.render_knowledge_cards_index_zh(cards, 2, 2)
        self.assertIn('/formal/zh/knowledge-cards/page-2/', page1)
        self.assertNotIn('/formal/zh/knowledge-cards/page-3/', page1)
        self.assertIn("第 2/2 页", page2)
        self.assertIn("card-30", page2)
        self.assertNotIn("card-00", page2)
        self.assertIn('class="formal-feed-grid"', page1)
        self.assertIn('class="formal-feed-list"', build_public.render_knowledge_feed_zh(cards))

    def test_home_feed_is_single_column_and_limited(self) -> None:
        import build_public

        cards = [
            {
                "card_id": f"card-{index:02d}",
                "title": f"Card {index}",
                "kind": "definition",
                "domain": "test",
                "summary_markdown": "summary",
                "entered_at": f"2026-12-15T00:{index:02d}:00Z",
            }
            for index in range(11)
        ]
        rendered = build_public.render_knowledge_feed_zh(cards)
        self.assertEqual(rendered.count('class="formal-feed-item"'), 5)
        self.assertIn('/formal/zh/knowledge-cards/', rendered)


if __name__ == "__main__":
    unittest.main()
