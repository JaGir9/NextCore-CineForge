#!/usr/bin/env python3
"""Tests for ContentGuard similarity audit."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "audit_content_similarity.py"


class ContentGuardSimilarityTest(unittest.TestCase):
    def run_audit(self, videos, extra_files=None):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            input_path = tmp_path / "fingerprints.json"
            input_path.write_text(
                json.dumps({"videos": videos}, ensure_ascii=False), encoding="utf-8"
            )
            command = [sys.executable, str(SCRIPT), str(input_path)]
            for index, content in enumerate(extra_files or []):
                file_path = tmp_path / f"file-{index}.txt"
                file_path.write_text(content, encoding="utf-8")
                command.extend(["--hash-file", str(file_path)])
            result = subprocess.run(
                command, text=True, capture_output=True, check=False
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

    def test_cosmetic_color_swap_fails(self):
        base = {
            "hook": "tebak warna telur kejutan bersama hamster",
            "problem": "hamster harus menebak warna sebelum telur dibuka",
            "mechanism": "tiga telur dibuka satu per satu berisi mainan sewarna",
            "beats": ["sapa", "tebak merah", "tebak kuning", "tebak biru", "penutup"],
            "dialogue": "warna apa ini merah kuning biru hebat",
            "visual": "hamster kartun tiga telur mainan set terkunci",
            "audio": "musik ceria narasi anak",
            "outcome": "anak mengenal tiga warna",
        }
        videos = [
            {"id": "VID-001", "title": "Telur Merah Kuning Biru", **base},
            {
                "id": "VID-002",
                "title": "Telur Hijau Ungu Oranye",
                **{
                    **base,
                    "dialogue": "warna apa ini hijau ungu oranye hebat",
                    "outcome": "anak mengenal tiga warna lain",
                },
            },
        ]
        report = self.run_audit(videos)
        self.assertEqual(report["status"], "FAIL")
        self.assertGreaterEqual(report["pairs"][0]["core_similarity"], 0.88)

    def test_substantial_variation_passes(self):
        videos = [
            {
                "id": "VID-001",
                "title": "Telur Kejutan Warna",
                "hook": "tebak warna telur",
                "problem": "menebak warna sebelum telur dibuka",
                "mechanism": "telur dibuka berisi mainan sewarna",
                "beats": ["tebak", "buka", "sebut warna"],
                "outcome": "mengenal merah kuning biru",
            },
            {
                "id": "VID-002",
                "title": "Perbaiki Jembatan Balok",
                "hook": "jembatan mainan roboh",
                "problem": "memilih balok yang tepat untuk menyeberangkan mobil",
                "mechanism": "memilah bentuk dan warna lalu menguji kekuatan jembatan",
                "beats": ["jembatan roboh", "pilih balok", "uji mobil", "berhasil"],
                "outcome": "belajar sebab akibat dan pemecahan masalah",
            },
        ]
        report = self.run_audit(videos)
        self.assertEqual(report["status"], "PASS")

    def test_exact_duplicate_files_fail(self):
        videos = [
            {"id": "A", "title": "Satu", "problem": "masalah pertama"},
            {"id": "B", "title": "Dua", "problem": "tantangan berbeda"},
        ]
        report = self.run_audit(videos, extra_files=["sama", "sama"])
        self.assertEqual(report["status"], "FAIL")
        self.assertEqual(len(report["hashes"][0]["duplicate_groups"]), 1)


if __name__ == "__main__":
    unittest.main()
