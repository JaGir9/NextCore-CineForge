#!/usr/bin/env python3
"""Plan an audio-first dialogue timeline for NextCore CineForge.

Input JSON may be a list of dialogue lines or an object with ``lines``.
Each line can provide an exact ``duration_seconds`` from the selected TTS or
recording. When it is absent, duration is estimated from word count and
speech rate. The report keeps voice identity, pauses, handles, segment
grouping, and lip-sync risks visible before video generation.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


def number(value: Any, default: float = 0.0) -> float:
    try:
        result = float(value)
    except (TypeError, ValueError):
        return default
    return result if math.isfinite(result) else default


def word_count(text: str) -> int:
    return len(re.findall(r"[^\W_]+(?:[-'][^\W_]+)?", text, flags=re.UNICODE))


def estimate_duration(line: dict[str, Any]) -> tuple[float, bool]:
    exact = number(line.get("duration_seconds"), 0.0)
    if exact > 0:
        return exact, False
    words = int(number(line.get("words"), 0)) or word_count(str(line.get("text", "")))
    rate = number(line.get("speech_rate_wpm"), 135.0)
    if rate <= 0:
        rate = 135.0
    # Short reactions still need time for breath and facial reaction.
    return max(0.8, words / rate * 60.0), True


def load_input(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return {"lines": data}
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object or a list of dialogue lines")
    if not isinstance(data.get("lines"), list):
        raise ValueError("input object must contain a lines list")
    return data


def plan(data: dict[str, Any]) -> dict[str, Any]:
    handle = max(0.0, number(data.get("handle_seconds"), 0.75))
    target = number(data.get("target_seconds"), 0.0)
    lines_out: list[dict[str, Any]] = []
    warnings: list[str] = []
    failures: list[str] = []
    cursor = 0.0
    speaker_voices: dict[str, set[str]] = defaultdict(set)
    segment_lines: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for index, raw in enumerate(data["lines"], start=1):
        if not isinstance(raw, dict):
            failures.append(f"line {index} is not an object")
            continue
        line_id = str(raw.get("id") or f"D-{index:03d}")
        speaker = str(raw.get("speaker") or "").strip()
        voice_id = str(raw.get("voice_id") or "").strip()
        emotion = str(raw.get("emotion") or "").strip()
        text = str(raw.get("text") or "").strip()
        segment_id = str(raw.get("segment_id") or "SEG-UNASSIGNED")
        duration, estimated = estimate_duration(raw)
        pause_before = max(0.0, number(raw.get("pause_before_seconds"), 0.0))
        pause_after = max(0.0, number(raw.get("pause_after_seconds"), 0.25))
        overlap = max(0.0, number(raw.get("overlap_seconds"), 0.0))
        explicit_start = raw.get("start_seconds")
        if explicit_start is None:
            start = max(0.0, cursor + pause_before - overlap)
        else:
            start = max(0.0, number(explicit_start, cursor))
            if start + 0.001 < cursor and overlap <= 0:
                warnings.append(
                    f"{line_id} starts before the previous line ends without overlap_seconds"
                )
        end = start + duration
        cursor = max(cursor, end + pause_after)

        if not speaker:
            failures.append(f"{line_id} has no speaker")
        if not voice_id:
            warnings.append(f"{line_id} has no locked voice_id")
        elif speaker:
            speaker_voices[speaker].add(voice_id)
        if not emotion:
            warnings.append(f"{line_id} has no emotion direction")
        if not text:
            warnings.append(f"{line_id} has no dialogue text")
        if estimated:
            warnings.append(f"{line_id} duration is estimated; replace it with selected audio timing")
        words = word_count(text)
        lip_visible = bool(raw.get("lip_visible", False))
        if lip_visible and duration > 8:
            warnings.append(f"{line_id} is a long visible-lip line; split it or add reaction/insert shots")
        if words > 35:
            warnings.append(f"{line_id} has {words} words; consider splitting for natural breath")
        intensity = number(raw.get("intensity"), 0.0)
        if intensity and not 1 <= intensity <= 5:
            warnings.append(f"{line_id} intensity should be between 1 and 5")

        item = {
            "id": line_id,
            "scene_id": raw.get("scene_id"),
            "segment_id": segment_id,
            "shot_id": raw.get("shot_id"),
            "speaker": speaker,
            "voice_id": voice_id,
            "emotion": emotion,
            "intensity": intensity or None,
            "text": text,
            "words": words,
            "start_seconds": round(start, 3),
            "end_seconds": round(end, 3),
            "duration_seconds": round(duration, 3),
            "duration_estimated": estimated,
            "pause_before_seconds": round(pause_before, 3),
            "pause_after_seconds": round(pause_after, 3),
            "lip_visible": lip_visible,
        }
        lines_out.append(item)
        segment_lines[segment_id].append(item)

    for speaker, voices in speaker_voices.items():
        if len(voices) > 1:
            failures.append(
                f"speaker {speaker} uses multiple voice_id values: {', '.join(sorted(voices))}"
            )

    segments: list[dict[str, Any]] = []
    for segment_id, items in segment_lines.items():
        start = min(item["start_seconds"] for item in items)
        end = max(item["end_seconds"] + item["pause_after_seconds"] for item in items)
        speech_seconds = round(end - start, 3)
        generate_seconds = round(speech_seconds + (handle * 2), 3)
        speakers = sorted({item["speaker"] for item in items if item["speaker"]})
        lip_lines = [item["id"] for item in items if item["lip_visible"]]
        if speech_seconds > 15:
            warnings.append(
                f"{segment_id} speech timeline is {speech_seconds:.2f}s; split the segment"
            )
        if len(lip_lines) > 2:
            warnings.append(
                f"{segment_id} has {len(lip_lines)} visible-lip lines; verify shot-reverse-shot cuts"
            )
        segments.append(
            {
                "segment_id": segment_id,
                "line_ids": [item["id"] for item in items],
                "speakers": speakers,
                "timeline_start_seconds": round(start, 3),
                "timeline_end_seconds": round(end, 3),
                "speech_timeline_seconds": speech_seconds,
                "handle_each_side_seconds": handle,
                "recommended_generate_seconds": generate_seconds,
                "visible_lip_line_ids": lip_lines,
            }
        )

    total = round(cursor, 3)
    if target > 0 and abs(total - target) > 0.5:
        warnings.append(
            f"dialogue timeline is {total:.2f}s versus target {target:.2f}s; "
            "adjust pauses, shots, or script before generation"
        )
    if not lines_out:
        failures.append("no dialogue lines were provided")

    status = "FAIL" if failures else "WARN" if warnings else "PASS"
    return {
        "title": data.get("title"),
        "status": status,
        "target_seconds": target or None,
        "dialogue_timeline_seconds": total,
        "handle_seconds": handle,
        "speaker_voices": {speaker: sorted(voices) for speaker, voices in speaker_voices.items()},
        "lines": lines_out,
        "segments": segments,
        "warnings": warnings,
        "failures": failures,
        "next_steps": [
            "Lock the Voice Bible and selected audio for every speaker.",
            "Build storyboard and segment durations from this timeline.",
            "Pilot the hardest visible-lip dialogue segment before full production.",
            "Cut handles on pauses, movement, blinks, or expression changes, never mid-word.",
        ],
    }


def markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Rencana Timing Voice-Over — Audio-First Natural Sync",
        "",
        f"- Status: **{report['status']}**",
        f"- Timeline dialog: **{report['dialogue_timeline_seconds']:.2f} detik**",
        f"- Target: **{report['target_seconds'] or '-'} detik**",
        f"- Handle tiap sisi: **{report['handle_seconds']:.2f} detik**",
        "",
        "## Timeline",
        "",
        "| ID | Segment | Shot | Pembicara | Voice ID | Emosi | Mulai | Selesai | Durasi | Bibir |",
        "|---|---|---|---|---|---|---:|---:|---:|---|",
    ]
    for item in report["lines"]:
        lines.append(
            "| {id} | {segment} | {shot} | {speaker} | {voice} | {emotion} | "
            "{start:.2f} | {end:.2f} | {duration:.2f} | {lip} |".format(
                id=item["id"],
                segment=item["segment_id"],
                shot=item["shot_id"] or "-",
                speaker=item["speaker"] or "-",
                voice=item["voice_id"] or "-",
                emotion=item["emotion"] or "-",
                start=item["start_seconds"],
                end=item["end_seconds"],
                duration=item["duration_seconds"],
                lip="ya" if item["lip_visible"] else "tidak",
            )
        )
    lines.extend(["", "## Segment", ""])
    for segment in report["segments"]:
        lines.append(
            f"- **{segment['segment_id']}**: {segment['speech_timeline_seconds']:.2f} detik timeline suara, "
            f"rekomendasi generate {segment['recommended_generate_seconds']:.2f} detik termasuk handle; "
            f"baris {', '.join(segment['line_ids'])}."
        )
    if report["warnings"]:
        lines.extend(["", "## Peringatan", ""])
        lines.extend(f"- {warning}" for warning in report["warnings"])
    if report["failures"]:
        lines.extend(["", "## Kegagalan", ""])
        lines.extend(f"- {failure}" for failure in report["failures"])
    lines.extend(["", "## Langkah berikutnya", ""])
    lines.extend(f"- {step}" for step in report["next_steps"])
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="dialogue timing JSON")
    parser.add_argument("--json-output", type=Path)
    parser.add_argument("--markdown-output", type=Path)
    args = parser.parse_args(argv)
    try:
        report = plan(load_input(args.input))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2
    if args.json_output:
        args.json_output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.markdown_output:
        args.markdown_output.write_text(markdown(report), encoding="utf-8")
    if not args.json_output and not args.markdown_output:
        print(markdown(report), end="")
    else:
        print(f"{report['status']}: {report['dialogue_timeline_seconds']:.2f}s dialogue timeline")
    return 1 if report["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
