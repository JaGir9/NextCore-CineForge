#!/usr/bin/env python3
"""Perencana durasi Mode Kualitas Maksimal Terarah untuk NextCore CineForge.

Script ini tidak memilih cerita dan tidak mengacak durasi. Agen/sutradara
memberi daftar segment beserta jenis adegan, kompleksitas, dialog, dan durasi
yang diinginkan; script menghitung rekomendasi, menyesuaikannya secara
deterministik ke target total, lalu membaginya menjadi batch dan babak
produksi. Tanpa daftar segment, script hanya memberi estimasi jumlah segment.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any


PROFILES: dict[str, dict[str, Any]] = {
    "muse-video-2": {
        "min_seconds": 4.0,
        "max_seconds": 30.0,
        "default_seconds": 10.0,
        "unit_seconds": 1.0,
        "max_clips_per_request": 6,
    },
    "generic": {
        "min_seconds": 5.0,
        "max_seconds": 15.0,
        "default_seconds": 10.0,
        "unit_seconds": 0.5,
        "max_clips_per_request": 6,
    },
}

MODES: dict[str, dict[str, Any]] = {
    "quality": {
        "label": "Mode Kualitas Maksimal Terarah",
        "average_min": 10.0,
        "average_max": 12.0,
        "default_average": 11.0,
        "reserve_ratio": 0.25,
        "soft_max_seconds": 15.0,
        "exceptional_max_seconds": 20.0,
    },
    "balanced": {
        "label": "Mode Seimbang",
        "average_min": 12.0,
        "average_max": 15.0,
        "default_average": 13.0,
        "reserve_ratio": 0.20,
        "soft_max_seconds": 18.0,
        "exceptional_max_seconds": 24.0,
    },
    "economy": {
        "label": "Mode Hemat Kuota",
        "average_min": 15.0,
        "average_max": 20.0,
        "default_average": 16.0,
        "reserve_ratio": 0.15,
        "soft_max_seconds": 22.0,
        "exceptional_max_seconds": 30.0,
    },
}

# kind: (minimum, target, maksimum, fleksibilitas penyesuaian)
KIND_RULES: dict[str, tuple[float, float, float, float]] = {
    "reaction": (4.0, 5.0, 6.0, 0.35),
    "insert": (4.0, 5.0, 6.0, 0.35),
    "transition": (4.0, 5.0, 6.0, 0.45),
    "action": (5.0, 6.5, 8.0, 0.35),
    "combat": (5.0, 6.5, 8.0, 0.30),
    "hand_prop": (5.0, 7.0, 8.0, 0.30),
    "dialogue_closeup": (6.0, 8.0, 10.0, 0.45),
    "emotion": (6.0, 8.0, 10.0, 0.50),
    "normal": (8.0, 10.0, 12.0, 0.80),
    "conversation": (10.0, 12.0, 15.0, 0.85),
    "ambience": (12.0, 15.0, 20.0, 1.00),
    "travel": (12.0, 15.0, 20.0, 0.95),
    "establishing": (12.0, 16.0, 20.0, 1.00),
    "establishing_simple": (15.0, 20.0, 30.0, 1.00),
}

ALIASES = {
    "reaksi": "reaction",
    "benda": "insert",
    "detail": "insert",
    "transisi": "transition",
    "aksi": "action",
    "pertarungan": "combat",
    "tangan_properti": "hand_prop",
    "dialog_closeup": "dialogue_closeup",
    "dialog_dekat": "dialogue_closeup",
    "emosi": "emotion",
    "biasa": "normal",
    "percakapan": "conversation",
    "suasana": "ambience",
    "perjalanan": "travel",
    "pembuka_lokasi": "establishing",
    "establishing_sederhana": "establishing_simple",
}


def normalize_kind(value: Any) -> str:
    kind = re.sub(r"[^a-z0-9]+", "_", str(value or "normal").strip().lower()).strip("_")
    return ALIASES.get(kind, kind if kind in KIND_RULES else "normal")


def dialogue_minimum(segment: dict[str, Any], words_per_minute: float) -> float:
    explicit = segment.get("dialogue_seconds")
    if explicit is not None:
        return max(0.0, float(explicit))
    words = segment.get("dialogue_words")
    text = str(segment.get("dialogue") or segment.get("dialog") or "")
    if words is None and text:
        words = len(re.findall(r"\b[\w'-]+\b", text, flags=re.UNICODE))
    if not words:
        return 0.0
    turns = max(1, int(segment.get("dialogue_turns") or 1))
    speech = float(words) / max(60.0, words_per_minute) * 60.0
    # Jeda antarucapan dan ruang reaksi; bukan pengganti membaca dialog keras.
    return speech + (0.35 * turns) + 0.5


def round_to_unit(value: float, unit: float) -> float:
    return round(round(value / unit) * unit, 3)


def ceil_to_unit(value: float, unit: float) -> float:
    return round(math.ceil((value - 1e-9) / unit) * unit, 3)


def floor_to_unit(value: float, unit: float) -> float:
    return round(math.floor((value + 1e-9) / unit) * unit, 3)


def prepare_segment(
    raw: dict[str, Any],
    index: int,
    profile: dict[str, Any],
    mode: dict[str, Any],
    words_per_minute: float,
    allow_long_establishing: bool,
) -> dict[str, Any]:
    kind = normalize_kind(raw.get("kind") or raw.get("type") or raw.get("scene_type"))
    rule_min, rule_target, rule_max, flexibility = KIND_RULES[kind]
    complexity = str(raw.get("complexity") or "normal").strip().lower()
    if complexity in {"high", "tinggi", "rumit", "complex"}:
        rule_target = max(rule_min, rule_target - 1.0)
        rule_max = max(rule_min, rule_max - 1.0)
        flexibility *= 0.65
    elif complexity in {"low", "rendah", "sederhana", "simple"}:
        rule_target = min(rule_max, rule_target + 1.0)
        flexibility *= 1.15

    backend_min = float(profile["min_seconds"])
    backend_max = float(profile["max_seconds"])
    quality_cap = float(mode["exceptional_max_seconds"])
    if kind == "establishing_simple" and allow_long_establishing:
        quality_cap = backend_max
    elif kind in {"ambience", "travel", "establishing", "establishing_simple"}:
        quality_cap = max(float(mode["soft_max_seconds"]), quality_cap)
    else:
        quality_cap = float(mode["soft_max_seconds"])

    minimum = max(backend_min, rule_min, float(raw.get("min_seconds") or 0))
    maximum = min(backend_max, rule_max, quality_cap)
    if raw.get("max_seconds") is not None:
        maximum = min(maximum, float(raw["max_seconds"]))

    dialogue_floor = dialogue_minimum(raw, words_per_minute)
    warnings: list[str] = []
    if dialogue_floor > maximum:
        warnings.append(
            "dialog tidak muat dalam batas kualitas segment; pecah dialog/shot-reverse-shot"
        )
        maximum = min(backend_max, max(maximum, ceil_to_unit(dialogue_floor, profile["unit_seconds"])))
    minimum = max(minimum, min(dialogue_floor, backend_max))

    if maximum < minimum:
        warnings.append("batas minimum melebihi maksimum; maksimum dinaikkan ke minimum")
        maximum = minimum

    desired = raw.get("desired_seconds", raw.get("duration_seconds", rule_target))
    recommended = min(max(float(desired), minimum), maximum)
    unit = float(profile["unit_seconds"])
    minimum = ceil_to_unit(minimum, unit)
    maximum = max(minimum, floor_to_unit(maximum, unit))
    recommended = min(max(round_to_unit(recommended, unit), minimum), maximum)

    return {
        "id": str(raw.get("id") or f"SEG-{index:03d}"),
        "scene_id": str(raw.get("scene_id") or raw.get("scene") or ""),
        "kind": kind,
        "complexity": complexity,
        "recommended_seconds": recommended,
        "planned_seconds": recommended,
        "min_seconds": minimum,
        "max_seconds": maximum,
        "dialogue_min_seconds": round(dialogue_floor, 2),
        "flexibility": round(flexibility, 3),
        "warnings": warnings,
    }


def allocate_exact(
    segments: list[dict[str, Any]], target_seconds: float, unit: float
) -> tuple[float, list[str]]:
    """Sesuaikan durasi secara deterministik; segment fleksibel berubah lebih dulu."""
    warnings: list[str] = []
    target_units = int(round(target_seconds / unit))
    current_units = [int(round(item["planned_seconds"] / unit)) for item in segments]
    min_units = [int(round(item["min_seconds"] / unit)) for item in segments]
    max_units = [int(round(item["max_seconds"] / unit)) for item in segments]
    difference = target_units - sum(current_units)
    initial_units = list(current_units)

    while difference != 0:
        candidates: list[int] = []
        for index in range(len(segments)):
            if difference > 0 and current_units[index] < max_units[index]:
                candidates.append(index)
            elif difference < 0 and current_units[index] > min_units[index]:
                candidates.append(index)
        if not candidates:
            break
        # Prioritas: fleksibilitas tinggi, lalu ruang gerak terbesar, lalu urutan awal.
        def priority(index: int) -> tuple[float, int, int]:
            room = (
                max_units[index] - current_units[index]
                if difference > 0
                else current_units[index] - min_units[index]
            )
            already_adjusted = abs(current_units[index] - initial_units[index])
            effective_flexibility = float(segments[index]["flexibility"]) - (
                0.22 * already_adjusted
            )
            return (effective_flexibility, room, -index)

        chosen = max(candidates, key=priority)
        step = 1 if difference > 0 else -1
        current_units[chosen] += step
        difference -= step

    for item, units in zip(segments, current_units):
        item["planned_seconds"] = round(units * unit, 3)
    planned_total = round(sum(current_units) * unit, 3)
    if abs(planned_total - target_seconds) > 0.001:
        warnings.append(
            "target tidak dapat dicapai dalam batas kualitas segment; "
            "tambah/kurangi segment atau ubah batas secara eksplisit"
        )
    return planned_total, warnings


def group_batches_and_chapters(
    segments: list[dict[str, Any]],
    max_clips_per_request: int,
    chapter_target_seconds: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    chapters: list[dict[str, Any]] = []
    current: list[dict[str, Any]] = []
    current_seconds = 0.0

    def close_chapter() -> None:
        nonlocal current, current_seconds
        if not current:
            return
        chapters.append(
            {
                "id": f"BAB-{len(chapters) + 1:02d}",
                "segment_ids": [item["id"] for item in current],
                "segment_count": len(current),
                "planned_seconds": round(current_seconds, 3),
            }
        )
        current = []
        current_seconds = 0.0

    for item in segments:
        duration = float(item["planned_seconds"])
        scene_changes = bool(
            current
            and item.get("scene_id")
            and current[-1].get("scene_id")
            and item["scene_id"] != current[-1]["scene_id"]
        )
        should_close = bool(
            current
            and current_seconds >= 60
            and (
                current_seconds + duration > 180
                or current_seconds >= chapter_target_seconds
                or (scene_changes and current_seconds >= chapter_target_seconds * 0.75)
            )
        )
        if should_close:
            close_chapter()
        item["chapter_id"] = f"BAB-{len(chapters) + 1:02d}"
        current.append(item)
        current_seconds += duration
    close_chapter()

    batches: list[dict[str, Any]] = []
    for chapter in chapters:
        ids = chapter["segment_ids"]
        for offset in range(0, len(ids), max_clips_per_request):
            batch_ids = ids[offset : offset + max_clips_per_request]
            batches.append(
                {
                    "id": f"BATCH-{len(batches) + 1:03d}",
                    "chapter_id": chapter["id"],
                    "segment_ids": batch_ids,
                    "segment_count": len(batch_ids),
                }
            )
    batch_by_segment = {
        segment_id: batch["id"]
        for batch in batches
        for segment_id in batch["segment_ids"]
    }
    start = 0.0
    for item in segments:
        item["batch_id"] = batch_by_segment[item["id"]]
        item["start_seconds"] = round(start, 3)
        start += float(item["planned_seconds"])
        item["end_seconds"] = round(start, 3)
    return batches, chapters


def build_plan(data: dict[str, Any], args: argparse.Namespace) -> dict[str, Any]:
    mode_name = args.mode or str(data.get("mode") or "quality")
    if mode_name not in MODES:
        raise ValueError(f"mode tidak dikenal: {mode_name}")
    profile_name = args.backend or str(data.get("backend") or "muse-video-2")
    if profile_name not in PROFILES:
        raise ValueError(f"backend tidak dikenal: {profile_name}")
    mode = MODES[mode_name]
    profile = dict(PROFILES[profile_name])
    if args.max_clips_per_request:
        profile["max_clips_per_request"] = args.max_clips_per_request

    target = args.target_seconds or data.get("target_seconds")
    if target is None and data.get("target_minutes") is not None:
        target = float(data["target_minutes"]) * 60
    raw_segments = data.get("segments") or []
    if not isinstance(raw_segments, list):
        raise ValueError("segments harus berupa daftar")
    if target is None and not raw_segments:
        raise ValueError("isi target_seconds/target_minutes atau daftar segments")

    reserve_ratio = (
        args.reserve_ratio
        if args.reserve_ratio is not None
        else float(data.get("reserve_ratio", mode["reserve_ratio"]))
    )
    chapter_target = float(
        args.chapter_target_seconds
        or data.get("chapter_target_seconds")
        or 120
    )
    chapter_target = min(180.0, max(60.0, chapter_target))
    words_per_minute = float(data.get("dialogue_words_per_minute") or 135)
    allow_long = bool(args.allow_long_establishing or data.get("allow_long_establishing"))

    warnings: list[str] = []
    if raw_segments:
        segments = [
            prepare_segment(raw, index + 1, profile, mode, words_per_minute, allow_long)
            for index, raw in enumerate(raw_segments)
            if isinstance(raw, dict)
        ]
        if len(segments) != len(raw_segments):
            raise ValueError("setiap segment harus berupa objek JSON")
        recommended_total = round(sum(item["recommended_seconds"] for item in segments), 3)
        target_seconds = float(target) if target is not None else recommended_total
        planned_total, allocation_warnings = allocate_exact(
            segments, target_seconds, float(profile["unit_seconds"])
        )
        warnings.extend(allocation_warnings)
        batches, chapters = group_batches_and_chapters(
            segments, int(profile["max_clips_per_request"]), chapter_target
        )
        segment_count = len(segments)
        request_count = len(batches)
    else:
        target_seconds = float(target)
        average = float(
            args.average_seconds
            or data.get("average_seconds")
            or mode["default_average"]
        )
        segment_count = max(1, math.ceil(target_seconds / average))
        planned_total = target_seconds
        recommended_total = target_seconds
        segments = []
        batches = []
        chapters = []
        request_count = math.ceil(segment_count / int(profile["max_clips_per_request"]))
        warnings.append(
            "estimasi tanpa storyboard; jumlah akhir ditentukan setelah scene dan dialog dibagi"
        )

    average_seconds = planned_total / segment_count if segment_count else 0.0
    if segments:
        long_segments = [item["id"] for item in segments if item["planned_seconds"] > 15]
        very_long = [item["id"] for item in segments if item["planned_seconds"] > 20]
        if long_segments:
            warnings.append(f"segment di atas 15 detik perlu alasan sederhana/stabil: {', '.join(long_segments)}")
        if very_long:
            warnings.append(f"segment di atas 20 detik adalah pengecualian kualitas: {', '.join(very_long)}")
        duration_counts: dict[float, int] = {}
        for item in segments:
            duration_counts[item["planned_seconds"]] = duration_counts.get(item["planned_seconds"], 0) + 1
        if segment_count >= 8 and max(duration_counts.values()) / segment_count > 0.8:
            warnings.append("lebih dari 80% segment sama panjang; periksa ritme agar tidak datar/random")
    if not (float(mode["average_min"]) <= average_seconds <= float(mode["average_max"])):
        warnings.append(
            f"rata-rata {average_seconds:.2f} detik di luar target mode "
            f"{mode['average_min']:.0f}–{mode['average_max']:.0f} detik"
        )

    reserve_segments = math.ceil(segment_count * reserve_ratio)
    reserve_seconds = round(planned_total * reserve_ratio, 3)
    status = "PASS"
    if any("target tidak dapat dicapai" in warning for warning in warnings):
        status = "FAIL"
    elif warnings or any(item["warnings"] for item in segments):
        status = "WARN"

    return {
        "status": status,
        "mode": mode_name,
        "mode_label": mode["label"],
        "backend": profile_name,
        "backend_profile": profile,
        "target_seconds": round(target_seconds, 3),
        "recommended_total_seconds": round(recommended_total, 3),
        "planned_total_seconds": round(planned_total, 3),
        "difference_seconds": round(planned_total - target_seconds, 3),
        "segment_count": segment_count,
        "average_segment_seconds": round(average_seconds, 3),
        "request_count_minimum": request_count,
        "chapter_count": len(chapters) if chapters else math.ceil(planned_total / chapter_target),
        "reserve_ratio": reserve_ratio,
        "reserve_segment_estimate": reserve_segments,
        "reserve_seconds_estimate": reserve_seconds,
        "generation_segment_estimate_with_reserve": segment_count + reserve_segments,
        "segments": segments,
        "batches": batches,
        "chapters": chapters,
        "warnings": warnings,
        "notes": [
            "Durasi dipilih berdasarkan jenis adegan, kompleksitas, dan dialog; bukan random.",
            "Cadangan adalah estimasi generate ulang, bukan jaminan kuota cukup.",
            "Periksa capability dan kuota backend aktif sebelum batch berbayar.",
        ],
    }


def markdown_report(plan: dict[str, Any]) -> str:
    lines = [
        "# Rencana Durasi — Mode Kualitas Maksimal Terarah",
        "",
        f"- Status: **{plan['status']}**",
        f"- Mode: {plan['mode_label']}",
        f"- Backend: {plan['backend']}",
        f"- Target: {plan['target_seconds']:.1f} detik",
        f"- Terencana: {plan['planned_total_seconds']:.1f} detik",
        f"- Segment: {plan['segment_count']} (rata-rata {plan['average_segment_seconds']:.2f} detik)",
        f"- Permintaan minimum: {plan['request_count_minimum']}",
        f"- Babak produksi: {plan['chapter_count']}",
        f"- Cadangan generate ulang: ±{plan['reserve_segment_estimate']} segment / "
        f"{plan['reserve_seconds_estimate']:.1f} detik",
        "",
    ]
    if plan["segments"]:
        lines.extend(
            [
                "| Segment | Scene | Jenis | Mulai | Durasi | Batch | Babak | Catatan |",
                "|---|---|---|---:|---:|---|---|---|",
            ]
        )
        for item in plan["segments"]:
            lines.append(
                "| {id} | {scene} | {kind} | {start:.1f} | {duration:.1f} | {batch} | {chapter} | {notes} |".format(
                    id=item["id"],
                    scene=item["scene_id"] or "-",
                    kind=item["kind"],
                    start=item["start_seconds"],
                    duration=item["planned_seconds"],
                    batch=item["batch_id"],
                    chapter=item["chapter_id"],
                    notes="; ".join(item["warnings"]) or "-",
                )
            )
        lines.append("")
    if plan["warnings"]:
        lines.append("## Peringatan")
        lines.append("")
        lines.extend(f"- {warning}" for warning in plan["warnings"])
        lines.append("")
    lines.append("Durasi bersifat terarah berdasarkan adegan dan dialog, bukan random.")
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="file JSON rencana; boleh kosong untuk estimasi target")
    parser.add_argument("--target-seconds", type=float)
    parser.add_argument("--target-minutes", type=float)
    parser.add_argument("--mode", choices=sorted(MODES), default=None)
    parser.add_argument("--backend", choices=sorted(PROFILES), default=None)
    parser.add_argument("--average-seconds", type=float)
    parser.add_argument("--max-clips-per-request", type=int)
    parser.add_argument("--chapter-target-seconds", type=float)
    parser.add_argument("--reserve-ratio", type=float)
    parser.add_argument("--allow-long-establishing", action="store_true")
    parser.add_argument("--json-output")
    parser.add_argument("--markdown-output")
    parser.add_argument("--fail-on-fail", action="store_true")
    args = parser.parse_args(argv)
    if args.target_minutes is not None:
        args.target_seconds = args.target_minutes * 60

    try:
        data: dict[str, Any] = {}
        if args.input:
            loaded = json.loads(Path(args.input).read_text(encoding="utf-8"))
            if not isinstance(loaded, dict):
                raise ValueError("input JSON harus berupa objek")
            data = loaded
        plan = build_plan(data, args)
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    rendered_json = json.dumps(plan, ensure_ascii=False, indent=2)
    if args.json_output:
        Path(args.json_output).write_text(rendered_json + "\n", encoding="utf-8")
    if args.markdown_output:
        Path(args.markdown_output).write_text(markdown_report(plan), encoding="utf-8")
    print(rendered_json)
    return 2 if args.fail_on_fail and plan["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
