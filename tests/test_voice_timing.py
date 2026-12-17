#!/usr/bin/env python3
"""Tests for the Audio-First Natural Sync dialogue timing planner."""

from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "plan_voice_timing", ROOT / "scripts" / "plan_voice_timing.py"
)
assert SPEC and SPEC.loader
planner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(planner)


class VoiceTimingTests(unittest.TestCase):
    def test_sample_timeline_and_handles(self) -> None:
        data = json.loads((ROOT / "examples" / "sample-voice-timing.json").read_text(encoding="utf-8"))
        report = planner.plan(data)
        self.assertEqual(report["status"], "PASS")
        self.assertAlmostEqual(report["dialogue_timeline_seconds"], 13.6)
        self.assertEqual(len(report["segments"]), 2)
        self.assertAlmostEqual(report["segments"][0]["recommended_generate_seconds"], 7.8)
        self.assertEqual(report["speaker_voices"]["HAMSTER"], ["hamster-curious-id-v1"])

    def test_voice_change_is_failure(self) -> None:
        report = planner.plan(
            {
                "lines": [
                    {
                        "id": "D-1",
                        "speaker": "HAMSTER",
                        "voice_id": "voice-a",
                        "emotion": "senang",
                        "text": "Halo!",
                        "duration_seconds": 1,
                    },
                    {
                        "id": "D-2",
                        "speaker": "HAMSTER",
                        "voice_id": "voice-b",
                        "emotion": "senang",
                        "text": "Ayo mulai!",
                        "duration_seconds": 1,
                    },
                ]
            }
        )
        self.assertEqual(report["status"], "FAIL")
        self.assertTrue(any("multiple voice_id" in item for item in report["failures"]))

    def test_estimated_long_lip_line_warns(self) -> None:
        report = planner.plan(
            {
                "lines": [
                    {
                        "speaker": "NADIA",
                        "voice_id": "nadia-v1",
                        "emotion": "tegas",
                        "text": " ".join(["kata"] * 40),
                        "lip_visible": True,
                    }
                ]
            }
        )
        self.assertEqual(report["status"], "WARN")
        self.assertTrue(report["lines"][0]["duration_estimated"])
        self.assertTrue(any("long visible-lip" in item for item in report["warnings"]))


if __name__ == "__main__":
    unittest.main()
