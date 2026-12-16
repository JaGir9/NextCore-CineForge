#!/usr/bin/env python3
"""Tests for NextCore CineForge scripts using synthetic media."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
HAS_FFMPEG = bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))


def run_script(name: str, *args: object, stdin: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / name), *[str(arg) for arg in args]],
        input=stdin,
        capture_output=True,
        text=True,
        check=False,
    )


def run_ffmpeg(*args: object) -> None:
    result = subprocess.run(
        ["ffmpeg", "-v", "error", "-y", *[str(arg) for arg in args]],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise AssertionError(f"ffmpeg fixture failed: {result.stderr}")


class ScriptTests(unittest.TestCase):
    def test_help_for_all_scripts(self) -> None:
        for name in [
            "init_project.py",
            "validate_project.py",
            "probe_media.py",
            "extract_qc_frames.py",
            "qc_media.py",
            "normalize_clip.py",
            "assemble_timeline.py",
            "score_qc.py",
        ]:
            with self.subTest(script=name):
                result = run_script(name, "--help")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("usage:", result.stdout)

    def test_init_validate_and_invalid_reference(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project_dir = Path(temp) / "film-uji"
            result = run_script(
                "init_project.py",
                project_dir,
                "--title",
                "Film Uji",
                "--aspect-ratio",
                "9:16",
                "--fps",
                "24",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertTrue(payload["ok"])
            self.assertTrue((project_dir / "project.json").is_file())
            self.assertTrue((project_dir / "qc" / "frames").is_dir())

            project_file = project_dir / "project.json"
            data = json.loads(project_file.read_text(encoding="utf-8"))
            self.assertEqual(data["schema_version"], "1.0.0")
            self.assertEqual(data["project"]["id"], "PRJ-001")
            self.assertEqual(data["format"]["width"], 1080)
            self.assertEqual(data["format"]["height"], 1920)
            self.assertEqual(
                data["assets"], {"characters": [], "locations": [], "props": []}
            )

            # A newly initialized canonical project is valid; empty scenes and
            # shots are warnings until production planning begins.
            initialized = run_script("validate_project.py", project_dir)
            self.assertEqual(
                initialized.returncode, 0, initialized.stdout + initialized.stderr
            )
            initialized_report = json.loads(initialized.stdout)
            self.assertTrue(initialized_report["valid"])
            self.assertEqual(
                initialized_report["counts"],
                {"assets": 0, "scenes": 0, "shots": 0, "takes": 0},
            )

            for relative_path in [
                "assets/characters/CHR-001-anchor.png",
                "assets/locations/LOC-001-plate.png",
                "assets/props/PRP-001-sheet.png",
                "keyframes/KF-001.png",
                "keyframes/KF-002.png",
                "media/takes/SH-001-T01.mp4",
                "delivery/master.mp4",
                "subtitles/film-uji_id.srt",
            ]:
                media_path = project_dir / relative_path
                media_path.parent.mkdir(parents=True, exist_ok=True)
                media_path.write_bytes(b"test")

            data["assets"] = {
                "characters": [
                    {
                        "id": "CHR-001",
                        "name": "Hero",
                        "anchor_files": ["assets/characters/CHR-001-anchor.png"],
                        "continuity_locks": ["rambut hitam"],
                        "state_variants": ["kering"],
                    }
                ],
                "locations": [
                    {
                        "id": "LOC-001",
                        "name": "Room",
                        "anchor_files": ["assets/locations/LOC-001-plate.png"],
                        "continuity_locks": ["pintu kayu"],
                        "state_variants": ["siang"],
                    }
                ],
                "props": [
                    {
                        "id": "PRP-001",
                        "name": "Lantern",
                        "anchor_files": ["assets/props/PRP-001-sheet.png"],
                        "continuity_locks": ["rangka kuningan"],
                        "state_variants": ["menyala"],
                    }
                ],
            }
            data["scenes"] = [
                {
                    "id": "SC-001",
                    "title": "Masuk Ruangan",
                    "location_id": "LOC-001",
                    "entry_state": "Hero berada di sisi kiri ruangan.",
                    "change": "Hero berjalan ke sisi kanan ruangan.",
                    "exit_state": "Hero berada di sisi kanan ruangan.",
                    "shot_ids": ["SH-001"],
                    "transition_to_next": "none",
                    "audio": {
                        "dialogue": "",
                        "ambience": "ruangan sunyi",
                        "music": "",
                        "sfx": "langkah kaki",
                    },
                }
            ]
            data["shots"] = [
                {
                    "id": "SH-001",
                    "scene_id": "SC-001",
                    "duration_seconds": 4,
                    "shot_size": "medium",
                    "camera": "statis",
                    "action": "Hero berjalan dari kiri ke kanan.",
                    "entry_state": "Hero berada di sisi kiri ruangan.",
                    "exit_state": "Hero berada di sisi kanan ruangan.",
                    "asset_ids": ["CHR-001", "LOC-001", "PRP-001"],
                    "keyframes": {
                        "first": "keyframes/KF-001.png",
                        "last": "keyframes/KF-002.png",
                    },
                    "dialogue": "",
                    "qc_status": "pass",
                }
            ]
            data["takes"] = [
                {
                    "id": "SH-001-T01",
                    "shot_id": "SH-001",
                    "version": 1,
                    "file": "media/takes/SH-001-T01.mp4",
                    "backend": "test-backend",
                    "status": "selected",
                    "score": 90,
                    "blockers": [],
                }
            ]
            data["qc"]["scene_scores"] = [
                {
                    "scene_id": "SC-001",
                    "identity_wardrobe": 23,
                    "action_exit": 18,
                    "motion_anatomy": 13,
                    "splice_continuity": 19,
                    "light_background": 9,
                    "audio_dialogue": 8,
                    "total": 90,
                    "status": "pass",
                }
            ]
            data["delivery"]["platforms"] = ["youtube"]
            data["delivery"]["subtitles"] = [
                {
                    "language": "id",
                    "file": "subtitles/film-uji_id.srt",
                    "burned_in": False,
                }
            ]
            project_file.write_text(json.dumps(data), encoding="utf-8")
            valid = run_script("validate_project.py", project_dir)
            self.assertEqual(valid.returncode, 0, valid.stdout + valid.stderr)
            valid_report = json.loads(valid.stdout)
            self.assertTrue(valid_report["valid"])
            self.assertEqual(valid_report["errors"], [])
            self.assertEqual(valid_report["warnings"], [])
            self.assertEqual(
                valid_report["counts"],
                {"assets": 3, "scenes": 1, "shots": 1, "takes": 1},
            )

            data["shots"][0]["asset_ids"].append("PRP-999")
            project_file.write_text(json.dumps(data), encoding="utf-8")
            invalid = run_script("validate_project.py", project_dir)
            self.assertEqual(invalid.returncode, 2)
            self.assertFalse(json.loads(invalid.stdout)["valid"])
            self.assertIn("PRP-999", invalid.stdout)

    def test_validate_pilot_project_example(self) -> None:
        pilot_project = ROOT / "examples" / "pilot-project.json"
        result = run_script("validate_project.py", pilot_project)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["valid"])
        self.assertEqual(report["errors"], [])
        self.assertEqual(
            report["counts"],
            {"assets": 4, "scenes": 2, "shots": 4, "takes": 5},
        )
        # The example intentionally references media that is not bundled;
        # missing planned files are warnings, not validation errors.
        self.assertTrue(report["warnings"])
        self.assertTrue(
            all("file does not exist yet" in warning for warning in report["warnings"])
        )

        strict = run_script("validate_project.py", pilot_project, "--strict")
        self.assertEqual(strict.returncode, 2, strict.stdout + strict.stderr)
        self.assertFalse(json.loads(strict.stdout)["valid"])

    def test_score_blocker_override(self) -> None:
        payload = {
            "scores": {
                "identity": 5,
                "action": 5,
                "motion": 5,
                "continuity": 5,
                "look": 5,
                "audio": 5,
            },
            "blockers": ["visible sixth finger"],
        }
        result = run_script("score_qc.py", "-", stdin=json.dumps(payload))
        self.assertEqual(result.returncode, 0, result.stderr)
        scored = json.loads(result.stdout)
        self.assertEqual(scored["score"], 100.0)
        self.assertEqual(scored["verdict"], "regenerate")


@unittest.skipUnless(HAS_FFMPEG, "ffmpeg/ffprobe not available")
class MediaScriptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        cls.with_audio = cls.root / "with-audio.mp4"
        cls.without_audio = cls.root / "without-audio.mp4"
        run_ffmpeg(
            "-f", "lavfi", "-i", "testsrc2=size=320x180:rate=24:duration=2",
            "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=2",
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-shortest", cls.with_audio,
        )
        run_ffmpeg(
            "-f", "lavfi", "-i", "color=c=blue:size=180x320:rate=30:duration=2",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", cls.without_audio,
        )

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temp.cleanup()

    def test_probe_extract_and_qc(self) -> None:
        probe = run_script("probe_media.py", self.with_audio)
        self.assertEqual(probe.returncode, 0, probe.stderr)
        summary = json.loads(probe.stdout)
        self.assertEqual(summary["video_streams"][0]["width"], 320)
        self.assertEqual(summary["audio_streams"][0]["sample_rate"], 48000)
        self.assertAlmostEqual(summary["duration_seconds"], 2.0, delta=0.15)

        frames_dir = self.root / "frames"
        extract = run_script(
            "extract_qc_frames.py",
            self.with_audio,
            "--output-dir",
            frames_dir,
            "--percents",
            "0,50,100",
            "--boundary-at",
            "1.0",
            "--boundary-window",
            "0.25",
        )
        self.assertEqual(extract.returncode, 0, extract.stderr)
        extracted = json.loads(extract.stdout)
        self.assertEqual(len(extracted["frames"]), 6)
        self.assertTrue(Path(extracted["contact_sheet"]).is_file())

        json_report = self.root / "qc.json"
        markdown_report = self.root / "qc.md"
        qc = run_script(
            "qc_media.py",
            self.with_audio,
            "--json-output",
            json_report,
            "--markdown-output",
            markdown_report,
            "--no-fail-exit",
        )
        self.assertEqual(qc.returncode, 0, qc.stderr)
        report = json.loads(qc.stdout)
        self.assertIn(report["overall"], {"pass", "warn", "fail"})
        self.assertTrue(any(item["name"] == "decode" for item in report["checks"]))
        self.assertTrue(json_report.is_file())
        self.assertIn("Media QC", markdown_report.read_text(encoding="utf-8"))

    def test_normalize_adds_silent_audio(self) -> None:
        output = self.root / "normalized.mp4"
        result = run_script(
            "normalize_clip.py",
            self.without_audio,
            output,
            "--width",
            "320",
            "--height",
            "180",
            "--fps",
            "24",
            "--preset",
            "ultrafast",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["added_silent_audio"])
        probe = run_script("probe_media.py", output)
        summary = json.loads(probe.stdout)
        self.assertEqual(summary["video_streams"][0]["width"], 320)
        self.assertEqual(summary["video_streams"][0]["height"], 180)
        self.assertAlmostEqual(summary["video_streams"][0]["fps"], 24.0, delta=0.1)
        self.assertEqual(summary["audio_streams"][0]["sample_rate"], 48000)

    def assemble(self, name: str, transition: dict) -> dict:
        edl = {
            "width": 320,
            "height": 180,
            "fps": 24,
            "sample_rate": 48000,
            "clips": [
                {
                    "path": self.with_audio.name,
                    "in": 0,
                    "out": 1.5,
                    "transition_to_next": transition,
                },
                {"path": self.without_audio.name, "in": 0, "out": 1.5},
            ],
        }
        edl_path = self.root / f"{name}.json"
        output = self.root / f"{name}.mp4"
        edl_path.write_text(json.dumps(edl), encoding="utf-8")
        result = run_script(
            "assemble_timeline.py", edl_path, output, "--preset", "ultrafast"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_assemble_hardcut(self) -> None:
        assembled = self.assemble("hardcut", {"type": "hardcut"})
        self.assertEqual(assembled["silent_audio_clips"], 1)
        self.assertAlmostEqual(float(assembled["duration_seconds"]), 3.0, delta=0.2)

    def test_assemble_template_edl_shape(self) -> None:
        edl = {
            "schema_version": "1.0.0",
            "timeline": {
                "width": 320,
                "height": 180,
                "fps": 24,
                "audio_sample_rate": 48000,
            },
            "clips": [
                {
                    "order": 2,
                    "source_file": self.without_audio.name,
                    "source_in_seconds": 0,
                    "source_out_seconds": 1.0,
                    "transition_out": {"type": "hard_cut", "duration_seconds": 0},
                },
                {
                    "order": 1,
                    "source_file": self.with_audio.name,
                    "source_in_seconds": 0,
                    "source_out_seconds": 1.0,
                    "transition_out": {"type": "match_cut", "duration_seconds": 0},
                },
            ],
        }
        edl_path = self.root / "template-edl.json"
        output = self.root / "template-edl.mp4"
        edl_path.write_text(json.dumps(edl), encoding="utf-8")
        result = run_script(
            "assemble_timeline.py", edl_path, output, "--preset", "ultrafast"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        assembled = json.loads(result.stdout)
        self.assertEqual(assembled["width"], 320)
        self.assertAlmostEqual(float(assembled["duration_seconds"]), 2.0, delta=0.2)

    def test_assemble_crossfade(self) -> None:
        assembled = self.assemble(
            "crossfade", {"type": "crossfade", "duration": 0.5}
        )
        self.assertEqual(assembled["silent_audio_clips"], 1)
        self.assertAlmostEqual(float(assembled["duration_seconds"]), 2.5, delta=0.2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
