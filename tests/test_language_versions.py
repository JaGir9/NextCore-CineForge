#!/usr/bin/env python3
"""Tests for the Multi-Bahasa Natural language-version planner."""

from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "plan_language_versions", ROOT / "scripts" / "plan_language_versions.py"
)
assert SPEC and SPEC.loader
planner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(planner)


def base_plan(versions):
    return {
        "title": "Contoh",
        "cast_mode": "narrator_plus_character",
        "characters": [
            {"id": "NARRATOR", "role": "narator", "voice_identity": "hangat"},
            {
                "id": "HAMSTER",
                "role": "karakter hewan",
                "voice_identity": "kecil dan penasaran",
                "character_type": "animal",
            },
        ],
        "versions": versions,
    }


class LanguageVersionTests(unittest.TestCase):
    def test_registry_has_25_languages(self) -> None:
        self.assertEqual(len(planner.REGISTRY), 25)
        for code in ("id", "en", "ja", "ar", "ko", "zh", "he"):
            self.assertIn(code, planner.REGISTRY)
        self.assertNotIn("ru", planner.REGISTRY)

    def test_sample_supported_pass_and_russian_warns(self) -> None:
        data = json.loads(
            (ROOT / "examples" / "sample-multi-language-plan.json").read_text(
                encoding="utf-8"
            )
        )
        report = planner.plan(data)
        self.assertEqual(report["status"], "WARN")
        self.assertEqual(report["supported_versions"], ["id", "en", "ja", "ar"])
        self.assertEqual(report["unsupported_versions"], ["Rusia"])
        by_code = {item["code"]: item for item in report["versions"] if item["code"]}
        for code in ("id", "en", "ja", "ar"):
            self.assertEqual(by_code[code]["status"], "PASS")
            self.assertEqual(len(by_code[code]["voice_bible"]), 2)
        self.assertEqual(by_code["ar"]["direction"], "rtl")
        self.assertIn("kanan-ke-kiri", by_code["ar"]["subtitle_rule"])
        self.assertIn("frasa", by_code["ja"]["subtitle_rule"])
        self.assertEqual(
            by_code["ja"]["voice_bible"][1]["voice_id"], "hamster-ja-v1"
        )
        russian = [item for item in report["versions"] if not item["supported"]][0]
        self.assertEqual(russian["status"], "WARN")
        self.assertTrue(russian["alternatives"])
        self.assertTrue(any("Rusia" in item for item in report["warnings"]))

    def test_all_supported_passes_with_defaults(self) -> None:
        report = planner.plan(
            base_plan(
                [
                    {"language": "English"},
                    {"language": "Mandarin"},
                    {"language": "es"},
                    {"language": "Portugis"},
                ]
            )
        )
        self.assertEqual(report["status"], "PASS")
        locales = {item["code"]: item["locale"] for item in report["versions"]}
        self.assertIn("en-US", locales["en"])
        self.assertIn("Mandarin", locales["zh"])
        self.assertIn("Amerika Latin", locales["es"])
        self.assertIn("pt-BR", locales["pt"])

    def test_solo_and_singing_modes(self) -> None:
        report = planner.plan(
            {
                "cast_mode": "solo",
                "performance_mode": "singing",
                "characters": [
                    {"id": "SINGER", "voice_identity": "ceria", "character_type": "child"}
                ],
                "versions": [{"language": "Korea"}],
            }
        )
        self.assertEqual(report["status"], "PASS")
        steps = report["versions"][0]["steps"]
        self.assertTrue(any("lirik" in step for step in steps))

    def test_duplicate_and_invalid_plan_fail(self) -> None:
        duplicate = planner.plan(
            base_plan([{"language": "Jepang"}, {"language": "ja"}])
        )
        self.assertEqual(duplicate["status"], "FAIL")
        invalid = planner.plan(
            {"cast_mode": "tidak-ada", "characters": [], "versions": []}
        )
        self.assertEqual(invalid["status"], "FAIL")
        self.assertTrue(invalid["failures"])

    def test_markdown_report(self) -> None:
        report = planner.plan(base_plan([{"language": "Arab"}, {"language": "Rusia"}]))
        text = planner.markdown(report)
        self.assertIn("Multi-Bahasa Natural Otomatis", text)
        self.assertIn("kanan-ke-kiri", text)
        self.assertIn("Jalur alternatif", text)
        self.assertIn("hamster-ar-v1", text)


if __name__ == "__main__":
    unittest.main()
