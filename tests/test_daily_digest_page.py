from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


class DailyDigestPageTest(unittest.TestCase):
    def test_digest_page_marks_triage_not_reproduction(self) -> None:
        import build_public

        batch = {
            "batch_id": "triage-2026-12-15-01",
            "top_pick": "2501.14017",
            "promotion_rule": "at most 1 top pick may be promoted; no automatic reproduction is launched",
            "corpus_snapshot": {"max_datestamp": "2026-12-11"},
            "items": [
                {
                    "arxiv_id": "2501.14017",
                    "title": "Test Analytic Paper",
                    "title_zh": "测试解析论文",
                    "one_sentence_problem_zh": "这是一个测试问题。",
                    "main_claim_zh": "这是一个测试结论。",
                    "translation_status": "agent-draft",
                    "authors": ["A. Author"],
                    "categories": "cond-mat.str-el",
                    "submission_date": "2026-10-22",
                    "one_sentence_problem": "A test problem.",
                    "main_claim": "A test claim.",
                    "recommended_lane": "analytic",
                    "compute_feasibility_32gb": "high",
                    "gate_recommendation": "footnote",
                    "score": 42,
                    "deep_read_status": "pending",
                    "pdf_status": "not_fetched",
                }
            ],
        }
        rendered = build_public.render_zh_digest([batch])
        self.assertIn("每日文献初筛", rendered)
        self.assertIn("TOP PICK", rendered)
        self.assertIn("https://arxiv.org/abs/2501.14017", rendered)
        self.assertIn("不是完整复现", rendered)
        self.assertIn("不产生 claim", rendered)
        self.assertIn("测试解析论文", rendered)
        self.assertIn("这是一个测试问题。", rendered)
        self.assertIn("这是一个测试结论。", rendered)
        self.assertIn("原标题：Test Analytic Paper", rendered)
        self.assertIn("agent-draft", rendered)
        self.assertNotIn("32GB", rendered)
        feedback = {
            "feedback": {"2501.14017": {"action": "promote_to_reproduction", "note": "next"}},
            "reproduction_queue": [{"arxiv_id": "2501.14017", "status": "queued"}],
        }
        rendered_feedback = build_public.render_zh_digest([batch], feedback)
        self.assertIn("用户反馈：", rendered_feedback)
        self.assertIn("promote_to_reproduction", rendered_feedback)
        self.assertIn("复现队列（WIP=1）", rendered_feedback)
        self.assertIn("2501.14017 (queued)", rendered_feedback)
        empty = build_public.render_zh_digest([])
        self.assertIn("尚无每日文献初筛批次", empty)


if __name__ == "__main__":
    unittest.main()
