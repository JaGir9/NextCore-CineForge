#!/usr/bin/env python3
"""Validate NextCore CineForge structure, links, JSON, and script syntax."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "SKILL.md",
    "skill.yaml",
    "LICENSE",
    "NOTICE.md",
    "SECURITY.md",
    "CHANGELOG.md",
    ".gitignore",
    "references/intake-and-modes.md",
    "references/production-pipeline.md",
    "references/story-dramaturgy.md",
    "references/character-consistency.md",
    "references/art-continuity-bible.md",
    "references/storyboard-keyframes.md",
    "references/prompt-compiler.md",
    "references/backends-and-cost.md",
    "references/generation-and-takes.md",
    "references/stitching-editing.md",
    "references/qc-five-gates.md",
    "references/naturalness-anti-ambiguity.md",
    "references/contentguard-universal.md",
    "references/clip-source-rights-and-value.md",
    "references/scale-perspective-continuity.md",
    "references/external-landscape-scan.md",
    "references/max-quality-duration-planning.md",
    "references/audio-first-natural-sync.md",
    "references/multi-language-natural.md",
    "references/audio-dialogue-subtitles.md",
    "references/failure-repair.md",
    "references/combat-cultivation.md",
    "references/code-rendered-modes.md",
    "references/delivery-platforms.md",
    "references/sources-and-licenses.md",
    "templates/project-brief.md",
    "templates/character-bible.md",
    "templates/continuity-ledger.md",
    "templates/storyboard.md",
    "templates/shot-card.md",
    "templates/prompt-pack.md",
    "templates/edit-decision-list.json",
    "templates/qc-report.md",
    "templates/take-log.md",
    "templates/delivery-checklist.md",
    "templates/content-fingerprint-ledger.md",
    "templates/source-rights-ledger.md",
    "templates/contentguard-audit.md",
    "templates/permission-request.md",
    "templates/music-cue-sheet.md",
    "templates/external-landscape-scan.md",
    "templates/duration-plan.md",
    "templates/voice-bible.md",
    "templates/dialogue-timing-ledger.md",
    "templates/language-version-brief.md",
    "templates/pronunciation-lexicon.md",
    "examples/README.md",
    "examples/pilot-project.json",
        "examples/sample-duration-plan.json",
    "examples/sample-voice-timing.json",
    "examples/sample-multi-language-plan.json",
    "examples/sample-storyboard.md",
    "examples/sample-qc-report.md",
    "examples/sample-contentguard-audit.md",
    "examples/sample-duration-plan.json",
    "schemas/project.schema.json",
    "scripts/init_project.py",
    "scripts/validate_project.py",
    "scripts/probe_media.py",
    "scripts/extract_qc_frames.py",
    "scripts/qc_media.py",
    "scripts/normalize_clip.py",
    "scripts/assemble_timeline.py",
    "scripts/score_qc.py",
    "scripts/audit_content_similarity.py",
    "scripts/plan_duration.py",
    "scripts/plan_voice_timing.py",
    "scripts/plan_language_versions.py",
    "tests/test_scripts.py",
    "tests/test_contentguard.py",
    "tests/test_duration_planner.py",
    "tests/test_voice_timing.py",
    "tests/test_language_versions.py",
]

REQUIRED_PHRASES = {
    "SKILL.md": [
        "Bahasa Indonesia",
        "keyframe bersama",
        "match-cut",
        "QC lima gerbang",
        "Blocker mengalahkan skor",
        "handle editing",
        "dialog tersulit",
        "Muse Video",
        "Seedance",
        "Kling",
        "Veo",
        "ContentGuard Universal",
        "reused content",
        "nilai tambah",
        "bidang terkunci",
        "peta musik per adegan",
        "riset lanskap platform",
        "Mode Kualitas Maksimal Terarah",
        "10–12 detik",
        "Audio-First Natural Sync",
        "Voice Bible",
        "voice-over per karakter",
        "Multi-Bahasa Natural Otomatis",
        "per bahasa × karakter",
        "solo satu karakter",
    ],
    "references/qc-five-gates.md": [
        "Gerbang 1",
        "Gerbang 2",
        "Gerbang 3",
        "Gerbang 4",
        "Gerbang 5",
        "blocker",
        "2 frame per",
    ],
    "references/naturalness-anti-ambiguity.md": [
        "permanensi benda",
        "set terkunci",
        "contact sheet rapat",
        "morphing",
        "blocker",
    ],
    "references/contentguard-universal.md": [
        "konten berulang",
        "repetitive content",
        "templat",
        "generik",
        "reused content",
        "produksi massal",
        "tes hapus sumber",
        "tes tukar variabel",
        "tes tonton berurutan",
        "pengungkapan AI realistis",
        "made for kids",
        "blocker",
    ],
    "references/max-quality-duration-planning.md": [
        "Mode Kualitas Maksimal Terarah",
        "bukan random",
        "10–12 detik",
        "cadangan generate ulang",
        "plan_duration.py",
    ],
    "references/external-landscape-scan.md": [
        "sebelum konsep dikunci",
        "10–20 hasil",
        "kejenuhan",
        "belum terverifikasi",
        "tidak membuktikan",
    ],
    "references/clip-source-rights-and-value.md": [
        "bukan izin",
        "kredit",
        "izin",
        "lisensi",
        "penggunaan wajar",
        "kompilasi",
    ],
    "references/scale-perspective-continuity.md": [
        "ukuran tubuh asli",
        "bidang terkunci",
        "perspektif bergerak",
        "scale bible",
        "blocker",
    ],
    "references/audio-first-natural-sync.md": [
        "Audio-First Natural Sync",
        "Voice Bible",
        "voice-over per karakter",
        "timeline suara",
        "gerakan bibir",
        "handle",
        "blocker",
    ],
    "references/multi-language-natural.md": [
        "Multi-Bahasa Natural Otomatis",
        "25 bahasa",
        "bukan kata per kata",
        "per bahasa × karakter",
        "solo satu karakter",
        "narator saja",
        "ensemble",
        "kanan-ke-kiri",
        "Rusia",
        "tidak diganti diam-diam",
        "blocker",
    ],
    "references/audio-dialogue-subtitles.md": [
        "peta musik per adegan",
        "16–20%",
        "-14 LUFS",
        "ducking",
    ],
    "references/stitching-editing.md": [
        "mezzanine",
        "hard cut",
        "crossfade",
        "frame duplikat",
    ],
    "references/character-consistency.md": [
        "anchor",
        "character sheet",
        "varian pakaian",
    ],
    "references/sources-and-licenses.md": [
        "MIT",
        "Apache-2.0",
        "CC BY 4.0",
        "atribusi",
    ],
}

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def main() -> int:
    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.is_file():
            fail(f"missing required file: {relative}")
        if path.stat().st_size == 0:
            fail(f"empty required file: {relative}")

    skill_yaml = (ROOT / "skill.yaml").read_text(encoding="utf-8")
    if not re.search(r"^name:\s*nextcore_cineforge\s*$", skill_yaml, re.M):
        fail("skill.yaml name does not match folder")
    if "include_in_prompt: true" not in skill_yaml:
        fail("skill.yaml must include the skill in prompt")
    if not re.search(r"^version:\s*1\.6\.0\s*$", skill_yaml, re.M):
        fail("skill.yaml version must be 1.6.0")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if "## 1.6.0 - 2026-12-18" not in changelog:
        fail("CHANGELOG.md missing 1.6.0 entry")

    for relative, phrases in REQUIRED_PHRASES.items():
        text = (ROOT / relative).read_text(encoding="utf-8").lower()
        for phrase in phrases:
            if phrase.lower() not in text:
                fail(f"{relative} missing phrase: {phrase}")

    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    links = re.findall(
        r"\]\((references/[^)]+|templates/[^)]+|examples/[^)]+|schemas/[^)]+)\)",
        skill_text,
    )
    if len(links) < 25:
        fail("SKILL.md does not link enough references, templates, and examples")
    for link in links:
        if not (ROOT / link).is_file():
            fail(f"broken SKILL.md link: {link}")

    for relative in [
        "templates/edit-decision-list.json",
        "examples/pilot-project.json",
        "examples/sample-duration-plan.json",
        "examples/sample-multi-language-plan.json",
        "schemas/project.schema.json",
    ]:
        try:
            json.loads((ROOT / relative).read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            fail(f"invalid JSON in {relative}: {exc}")

    for path in sorted((ROOT / "scripts").glob("*.py")):
        result = subprocess.run(
            [sys.executable, "-m", "py_compile", str(path)],
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode != 0:
            fail(f"script does not compile: {path.name}\n{result.stderr}")

    for path in ROOT.rglob("*"):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            fail(f"non-UTF-8 file in skill package: {path.relative_to(ROOT)}")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                fail(f"possible secret in {path.relative_to(ROOT)}")

    print(f"PASS: {len(REQUIRED_FILES)} required files present")
    print(f"PASS: {len(links)} SKILL.md links resolve")
    print("PASS: required production and QC phrases present")
    print("PASS: JSON templates, example, and schema parse")
    print("PASS: scripts compile")
    print("PASS: no likely embedded secrets found")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
