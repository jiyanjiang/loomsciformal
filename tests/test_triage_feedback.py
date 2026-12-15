from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "triage_feedback.py"


class TriageFeedbackTest(unittest.TestCase):
    def test_feedback_and_single_slot_queue(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "feedback.json"
            def run(*args: str) -> subprocess.CompletedProcess:
                return subprocess.run(
                    [sys.executable, str(SCRIPT), "--file", str(path), *args],
                    text=True,
                    capture_output=True,
                )
            self.assertEqual(run("set", "2501.14017", "keep", "--note", "looks relevant").returncode, 0)
            self.assertEqual(run("set", "2501.14017", "promote_to_reproduction").returncode, 0)
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data["feedback"]["2501.14017"]["action"], "promote_to_reproduction")
            seeded = json.loads((ROOT / "library" / "triage" / "feedback.json").read_text(encoding="utf-8"))
            self.assertEqual(set(data.keys()), set(seeded.keys()))
            self.assertEqual(len([x for x in data["reproduction_queue"] if x["status"] in {"queued", "active"}]), 1)
            blocked = run("set", "2611.13166", "promote_to_reproduction")
            self.assertNotEqual(blocked.returncode, 0)
            self.assertIn("WIP=1", blocked.stderr)
            self.assertEqual(run("queue-complete", "2501.14017", "--outcome", "completed").returncode, 0)
            self.assertEqual(run("set", "2611.13166", "promote_to_reproduction").returncode, 0)
            data = json.loads(path.read_text(encoding="utf-8"))
            active = [x for x in data["reproduction_queue"] if x["status"] in {"queued", "active"}]
            self.assertEqual([x["arxiv_id"] for x in active], ["2611.13166"])
            self.assertGreaterEqual(len(data["events"]), 4)


if __name__ == "__main__":
    unittest.main()
