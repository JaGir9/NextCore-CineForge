#!/usr/bin/env python3
"""Tests for the directed maximum-quality duration planner."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "plan_duration.py"


class DurationPlannerTest(unittest.TestCase):
    def run_plan(self, payload=None, *extra_args):
        with tempfile.TemporaryDirectory() as tmp:
            command = [sys.executable, str(SCRIPT)]
            if payload is not None:
                input_path = Path(tmp) / "plan.json"
                input_path.write_text(
                    json.dumps(payload, ensure_ascii=False), encoding="utf-8"
                )
                command.append(str(input_path))
            command.extend(extra_args)
            result = subprocess.run(
                command, text=True, capture_output=True, check=False
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

    def test_sample_allocates_exact_target_without_randomness(self):
        payload = json.loads(
            (ROOT / "examples" / "sample-duration-plan.json").read_text(
                encoding="utf-8"
            )
        )
        plan = self.run_plan(payload)
        self.assertEqual(plan["status"], "PASS")
        self.assertEqual(plan["planned_total_seconds"], 60)
        self.assertEqual(plan["average_segment_seconds"], 10)
        self.assertEqual(
            [item["planned_seconds"] for item in plan["segments"]],
            [15, 10, 8, 5, 7, 15],
        )
        self.assertLessEqual(plan["batches"][0]["segment_count"], 6)

    def test_thirty_minute_quality_estimate(self):
        plan = self.run_plan(None, "--target-minutes", "30", "--mode", "quality")
        self.assertEqual(plan["planned_total_seconds"], 1800)
        self.assertGreaterEqual(plan["segment_count"], 150)
        self.assertLessEqual(plan["segment_count"], 180)
        self.assertGreaterEqual(plan["average_segment_seconds"], 10)
        self.assertLessEqual(plan["average_segment_seconds"], 12)
        self.assertEqual(plan["reserve_ratio"], 0.25)
        self.assertGreater(plan["generation_segment_estimate_with_reserve"], plan["segment_count"])

    def test_complex_segment_stays_short_and_batches_are_capped(self):
        segments = [
            {
                "id": f"SEG-{index:03d}",
                "scene_id": "SC-001",
                "kind": "combat" if index == 1 else "normal",
                "complexity": "high" if index == 1 else "normal",
                "desired_seconds": 12 if index == 1 else 10,
            }
            for index in range(1, 14)
        ]
        plan = self.run_plan(
            {
                "mode": "quality",
                "backend": "muse-video-2",
                "target_seconds": 127,
                "segments": segments,
            }
        )
        self.assertEqual(plan["planned_total_seconds"], 127)
        self.assertLessEqual(plan["segments"][0]["planned_seconds"], 7)
        self.assertTrue(all(batch["segment_count"] <= 6 for batch in plan["batches"]))

    def test_long_dialogue_warns_to_split(self):
        plan = self.run_plan(
            {
                "mode": "quality",
                "backend": "muse-video-2",
                "target_seconds": 24,
                "segments": [
                    {
                        "id": "SEG-001",
                        "scene_id": "SC-001",
                        "kind": "dialogue_closeup",
                        "dialogue_words": 40,
                        "dialogue_turns": 2,
                    },
                    {
                        "id": "SEG-002",
                        "scene_id": "SC-001",
                        "kind": "reaction",
                        "desired_seconds": 5,
                    },
                ],
            }
        )
        self.assertEqual(plan["status"], "WARN")
        self.assertTrue(
            any(
                "pecah dialog" in warning
                for warning in plan["segments"][0]["warnings"]
            )
        )

    def test_infeasible_target_fails_honestly(self):
        plan = self.run_plan(
            {
                "mode": "quality",
                "backend": "muse-video-2",
                "target_seconds": 30,
                "segments": [
                    {"id": "SEG-001", "kind": "reaction", "desired_seconds": 5}
                ],
            }
        )
        self.assertEqual(plan["status"], "FAIL")
        self.assertLess(plan["planned_total_seconds"], 30)
        self.assertTrue(
            any("target tidak dapat dicapai" in warning for warning in plan["warnings"])
        )


if __name__ == "__main__":
    unittest.main()
