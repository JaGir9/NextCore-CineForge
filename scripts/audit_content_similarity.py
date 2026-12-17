#!/usr/bin/env python3
"""Audit kemiripan sidik jari konten untuk ContentGuard Universal.

Input JSON berbentuk {"videos": [ {...}, {...} ]}. Setiap video dapat memuat
id, title, hook, problem, mechanism, beats, dialogue, script, visual, audio,
outcome, dan thumbnail_text. Script ini hanya memberi alarm kemiripan; status
akhir tetap memerlukan penilaian manusia atas nilai tambah dan hak.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import itertools
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

FIELD_WEIGHTS = {
    "title": 0.08,
    "thumbnail_text": 0.04,
    "hook": 0.12,
    "problem": 0.16,
    "mechanism": 0.18,
    "beats": 0.18,
    "dialogue": 0.06,
    "script": 0.06,
    "visual": 0.05,
    "audio": 0.02,
    "outcome": 0.05,
}
CORE_FIELDS = ("problem", "mechanism", "beats", "outcome")
STOPWORDS = {
    "a", "ada", "adalah", "akan", "an", "and", "atau", "dari", "dan", "dengan",
    "di", "ini", "is", "itu", "ke", "of", "pada", "the", "to", "untuk", "yang",
}


def flatten(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return " ".join(flatten(item) for item in value)
    if isinstance(value, dict):
        return " ".join(flatten(item) for item in value.values())
    return str(value)


def normalize(value: Any) -> str:
    text = unicodedata.normalize("NFKD", flatten(value)).lower()
    text = "".join(char for char in text if not unicodedata.combining(char))
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return " ".join(text.split())


def tokens(value: Any) -> set[str]:
    return {token for token in normalize(value).split() if token not in STOPWORDS}


def text_similarity(left: Any, right: Any) -> float:
    left_text = normalize(left)
    right_text = normalize(right)
    if not left_text and not right_text:
        return 1.0
    if not left_text or not right_text:
        return 0.0
    if left_text == right_text:
        return 1.0
    left_tokens = tokens(left)
    right_tokens = tokens(right)
    union = left_tokens | right_tokens
    jaccard = len(left_tokens & right_tokens) / len(union) if union else 0.0
    sequence = difflib.SequenceMatcher(None, left_text, right_text).ratio()
    return round((jaccard * 0.65) + (sequence * 0.35), 4)


def compare_videos(left: dict[str, Any], right: dict[str, Any]) -> dict[str, Any]:
    field_scores: dict[str, float] = {}
    weighted_total = 0.0
    weight_sum = 0.0
    for field, weight in FIELD_WEIGHTS.items():
        if field not in left and field not in right:
            continue
        score = text_similarity(left.get(field), right.get(field))
        field_scores[field] = score
        weighted_total += score * weight
        weight_sum += weight

    similarity = round(weighted_total / weight_sum, 4) if weight_sum else 0.0
    core_scores = [field_scores[field] for field in CORE_FIELDS if field in field_scores]
    core_similarity = round(sum(core_scores) / len(core_scores), 4) if core_scores else 0.0

    exact_script = bool(normalize(left.get("script"))) and normalize(
        left.get("script")
    ) == normalize(right.get("script"))
    exact_title = bool(normalize(left.get("title"))) and normalize(
        left.get("title")
    ) == normalize(right.get("title"))

    cosmetic_only = core_similarity >= 0.85 and similarity < 0.92
    if similarity >= 0.82 or core_similarity >= 0.88 or exact_script:
        status = "FAIL"
    elif similarity >= 0.65 or core_similarity >= 0.72 or exact_title:
        status = "WARN"
    else:
        status = "PASS"

    reasons: list[str] = []
    if exact_script:
        reasons.append("naskah ternormalisasi identik")
    if exact_title:
        reasons.append("judul identik")
    if core_similarity >= 0.72:
        reasons.append("masalah/mekanisme/beat/hasil sangat mirip")
    if cosmetic_only:
        reasons.append("perbedaan tampak kosmetik dibanding inti konten")
    if not reasons:
        reasons.append("tidak ada alarm kemiripan tinggi dari sidik jari teks")

    return {
        "left_id": str(left.get("id") or left.get("title") or "video-1"),
        "right_id": str(right.get("id") or right.get("title") or "video-2"),
        "similarity": similarity,
        "core_similarity": core_similarity,
        "status": status,
        "cosmetic_only_variation": cosmetic_only,
        "field_scores": field_scores,
        "reasons": reasons,
    }


def hash_files(paths: list[str]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    by_hash: dict[str, list[str]] = {}
    for raw_path in paths:
        path = Path(raw_path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        results.append({"path": str(path), "sha256": digest})
        by_hash.setdefault(digest, []).append(str(path))
    duplicates = [group for group in by_hash.values() if len(group) > 1]
    return [{"files": results, "duplicate_groups": duplicates}]


def load_videos(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    videos = data.get("videos") if isinstance(data, dict) else data
    if not isinstance(videos, list) or len(videos) < 2:
        raise ValueError("input harus berisi daftar 'videos' dengan minimal dua video")
    if not all(isinstance(video, dict) for video in videos):
        raise ValueError("setiap item videos harus berupa objek JSON")
    return videos


def markdown_report(report: dict[str, Any]) -> str:
    lines = [
        "# Audit Kemiripan ContentGuard",
        "",
        f"Status keseluruhan: **{report['status']}**",
        "",
        "| Video A | Video B | Kemiripan | Inti | Status | Alasan |",
        "|---|---|---:|---:|---|---|",
    ]
    for pair in report["pairs"]:
        lines.append(
            "| {left} | {right} | {sim:.2f} | {core:.2f} | {status} | {reasons} |".format(
                left=pair["left_id"],
                right=pair["right_id"],
                sim=pair["similarity"],
                core=pair["core_similarity"],
                status=pair["status"],
                reasons="; ".join(pair["reasons"]),
            )
        )
    if report.get("hashes"):
        duplicates = report["hashes"][0]["duplicate_groups"]
        lines.extend(["", f"Grup file duplikat persis: {len(duplicates)}"])
        for group in duplicates:
            lines.append("- " + ", ".join(group))
    lines.extend(
        [
            "",
            "Catatan: skor adalah alarm produksi, bukan keputusan hukum atau",
            "kebijakan platform. Nilai tambah, hak, dan konteks channel tetap",
            "harus dinilai manusia.",
            "",
        ]
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="file JSON sidik jari konten")
    parser.add_argument("--json-output", help="tulis laporan JSON ke file ini")
    parser.add_argument("--markdown-output", help="tulis laporan Markdown ke file ini")
    parser.add_argument(
        "--hash-file",
        action="append",
        default=[],
        help="file media/teks untuk dicek duplikat persis; dapat diulang",
    )
    parser.add_argument(
        "--fail-on-fail",
        action="store_true",
        help="keluar dengan kode 2 bila status keseluruhan FAIL",
    )
    args = parser.parse_args(argv)

    try:
        videos = load_videos(Path(args.input))
        pairs = [compare_videos(a, b) for a, b in itertools.combinations(videos, 2)]
        hashes = hash_files(args.hash_file) if args.hash_file else []
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    duplicate_files = bool(hashes and hashes[0]["duplicate_groups"])
    if duplicate_files or any(pair["status"] == "FAIL" for pair in pairs):
        status = "FAIL"
    elif any(pair["status"] == "WARN" for pair in pairs):
        status = "WARN"
    else:
        status = "PASS"

    report = {"status": status, "pairs": pairs, "hashes": hashes}
    rendered_json = json.dumps(report, ensure_ascii=False, indent=2)
    print(rendered_json)
    if args.json_output:
        Path(args.json_output).write_text(rendered_json + "\n", encoding="utf-8")
    if args.markdown_output:
        Path(args.markdown_output).write_text(markdown_report(report), encoding="utf-8")
    return 2 if args.fail_on_fail and status == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
