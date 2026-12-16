#!/usr/bin/env python3
"""Run technical QC checks on a media file and report JSON/Markdown."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def require_tool(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise RuntimeError(f"{name} not found in PATH")
    return path


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, capture_output=True, text=True, check=False)


def probe(path: Path) -> dict:
    ffprobe = require_tool("ffprobe")
    result = run(
        [ffprobe, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)]
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe failed for {path}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def stream_duration(stream: dict, fallback: float | None) -> float | None:
    try:
        return float(stream.get("duration"))
    except (TypeError, ValueError):
        return fallback


def parse_events(stderr: str, patterns: dict[str, re.Pattern[str]]) -> dict[str, list[dict]]:
    events: dict[str, list[dict]] = {name: [] for name in patterns}
    for line in stderr.splitlines():
        for name, pattern in patterns.items():
            match = pattern.search(line)
            if match:
                events[name].append(
                    {key: float(value) for key, value in match.groupdict().items() if value}
                )
    return events


def check(name: str, status: str, detail: str, value: object = None) -> dict:
    return {"name": name, "status": status, "detail": detail, "value": value}


def analyze(path: Path, args: argparse.Namespace) -> dict:
    ffmpeg = require_tool("ffmpeg")
    raw = probe(path)
    fmt = raw.get("format", {})
    try:
        duration = float(fmt.get("duration"))
    except (TypeError, ValueError):
        duration = None
    videos = [s for s in raw.get("streams", []) if s.get("codec_type") == "video"]
    audios = [s for s in raw.get("streams", []) if s.get("codec_type") == "audio"]
    checks: list[dict] = []

    decode = run([ffmpeg, "-v", "error", "-i", str(path), "-map", "0", "-f", "null", "-"])
    if decode.returncode == 0 and not decode.stderr.strip():
        checks.append(check("decode", "pass", "Full decode completed without errors"))
    else:
        checks.append(
            check(
                "decode",
                "fail",
                decode.stderr.strip()[:2000] or f"ffmpeg exited {decode.returncode}",
            )
        )

    black_events: list[dict] = []
    freeze_events: list[dict] = []
    if videos:
        result = run(
            [
                ffmpeg,
                "-v",
                "info",
                "-i",
                str(path),
                "-map",
                "0:v:0",
                "-vf",
                (
                    f"blackdetect=d={args.black_min_duration}:pix_th=0.10,"
                    f"freezedetect=n=-60dB:d={args.freeze_min_duration}"
                ),
                "-an",
                "-f",
                "null",
                "-",
            ]
        )
        events = parse_events(
            result.stderr,
            {
                "black": re.compile(
                    r"black_start:(?P<start>[0-9.]+) black_end:(?P<end>[0-9.]+) "
                    r"black_duration:(?P<duration>[0-9.]+)"
                ),
                "freeze": re.compile(
                    r"freeze_start: (?P<start>[0-9.]+).*freeze_duration: (?P<duration>[0-9.]+)"
                ),
            },
        )
        # freezedetect emits start and duration on separate metadata lines in some builds.
        black_events = events["black"]
        freeze_starts = [
            float(value)
            for value in re.findall(r"freeze_start: ([0-9.]+)", result.stderr)
        ]
        freeze_durations = [
            float(value)
            for value in re.findall(r"freeze_duration: ([0-9.]+)", result.stderr)
        ]
        freeze_events = [
            {"start": start, "duration": freeze_durations[index] if index < len(freeze_durations) else None}
            for index, start in enumerate(freeze_starts)
        ]
        checks.append(
            check(
                "black_frames",
                "warn" if black_events else "pass",
                f"{len(black_events)} black interval(s) detected",
                black_events,
            )
        )
        checks.append(
            check(
                "freeze_frames",
                "warn" if freeze_events else "pass",
                f"{len(freeze_events)} freeze interval(s) detected",
                freeze_events,
            )
        )
    else:
        checks.append(check("video_stream", "fail", "No video stream found"))

    silence_events: list[dict] = []
    loudness: dict | None = None
    if audios:
        silence = run(
            [
                ffmpeg,
                "-v",
                "info",
                "-i",
                str(path),
                "-map",
                "0:a:0",
                "-af",
                f"silencedetect=noise={args.silence_threshold_db}dB:d={args.silence_min_duration}",
                "-vn",
                "-f",
                "null",
                "-",
            ]
        )
        starts = [float(v) for v in re.findall(r"silence_start: ([0-9.]+)", silence.stderr)]
        ends = [
            (float(end), float(length))
            for end, length in re.findall(
                r"silence_end: ([0-9.]+) \| silence_duration: ([0-9.]+)", silence.stderr
            )
        ]
        silence_events = [
            {
                "start": start,
                "end": ends[index][0] if index < len(ends) else None,
                "duration": ends[index][1] if index < len(ends) else None,
            }
            for index, start in enumerate(starts)
        ]
        checks.append(
            check(
                "silence",
                "warn" if silence_events else "pass",
                f"{len(silence_events)} silence interval(s) detected",
                silence_events,
            )
        )

        loud = run(
            [
                ffmpeg,
                "-v",
                "info",
                "-i",
                str(path),
                "-map",
                "0:a:0",
                "-af",
                (
                    f"loudnorm=I={args.target_lufs}:TP={args.max_true_peak}:"
                    "LRA=11:print_format=json"
                ),
                "-vn",
                "-f",
                "null",
                "-",
            ]
        )
        json_blocks = re.findall(r"\{\s*\"input_i\".*?\n\}", loud.stderr, flags=re.S)
        if json_blocks:
            try:
                measured = json.loads(json_blocks[-1])
                loudness = {
                    "integrated_lufs": float(measured["input_i"]),
                    "true_peak_dbtp": float(measured["input_tp"]),
                    "loudness_range_lu": float(measured["input_lra"]),
                    "threshold_lufs": float(measured["input_thresh"]),
                }
            except (KeyError, TypeError, ValueError, json.JSONDecodeError):
                loudness = None
        if loudness:
            deviation = abs(loudness["integrated_lufs"] - args.target_lufs)
            checks.append(
                check(
                    "loudness",
                    "pass" if deviation <= args.loudness_tolerance else "warn",
                    (
                        f"Integrated loudness {loudness['integrated_lufs']:.2f} LUFS; "
                        f"target {args.target_lufs:.2f} LUFS"
                    ),
                    loudness,
                )
            )
            checks.append(
                check(
                    "true_peak",
                    "pass" if loudness["true_peak_dbtp"] <= args.max_true_peak else "fail",
                    (
                        f"True peak {loudness['true_peak_dbtp']:.2f} dBTP; "
                        f"maximum {args.max_true_peak:.2f} dBTP"
                    ),
                    loudness["true_peak_dbtp"],
                )
            )
        else:
            checks.append(check("loudness", "warn", "Could not parse loudnorm measurements"))
    else:
        status = "fail" if args.require_audio else "warn"
        checks.append(check("audio_stream", status, "No audio stream found"))

    video_duration = stream_duration(videos[0], duration) if videos else None
    audio_duration = stream_duration(audios[0], duration) if audios else None
    av_difference = None
    if video_duration is not None and audio_duration is not None:
        av_difference = abs(video_duration - audio_duration)
        if av_difference <= 0.10:
            status = "pass"
        elif av_difference <= 0.25:
            status = "warn"
        else:
            status = "fail"
        checks.append(
            check(
                "audio_video_duration",
                status,
                f"Audio/video duration difference is {av_difference:.3f}s",
                av_difference,
            )
        )

    statuses = {item["status"] for item in checks}
    overall = "fail" if "fail" in statuses else "warn" if "warn" in statuses else "pass"
    return {
        "path": str(path),
        "duration_seconds": duration,
        "video_duration_seconds": video_duration,
        "audio_duration_seconds": audio_duration,
        "audio_video_difference_seconds": av_difference,
        "has_video": bool(videos),
        "has_audio": bool(audios),
        "overall": overall,
        "checks": checks,
        "events": {
            "black": black_events,
            "freeze": freeze_events,
            "silence": silence_events,
        },
        "loudness": loudness,
    }


def markdown_report(report: dict) -> str:
    lines = [
        "# NextCore CineForge Media QC",
        "",
        f"- File: `{report['path']}`",
        f"- Overall: **{report['overall'].upper()}**",
        f"- Duration: {report['duration_seconds']}",
        f"- Video stream: {report['has_video']}",
        f"- Audio stream: {report['has_audio']}",
        "",
        "| Check | Status | Detail |",
        "|---|---|---|",
    ]
    for item in report["checks"]:
        detail = str(item["detail"]).replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {item['name']} | {item['status']} | {detail} |")
    lines.append("")
    return "\n".join(lines)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check decode, black/freeze/silence, loudness, peak, and A/V duration."
    )
    parser.add_argument("path", help="Media file to check")
    parser.add_argument("--json-output", help="Also write the JSON report to this path")
    parser.add_argument("--markdown-output", help="Also write a Markdown report to this path")
    parser.add_argument("--require-audio", action="store_true", help="Fail when audio is missing")
    parser.add_argument("--target-lufs", type=float, default=-16.0)
    parser.add_argument("--loudness-tolerance", type=float, default=3.0)
    parser.add_argument("--max-true-peak", type=float, default=-1.5)
    parser.add_argument("--black-min-duration", type=float, default=0.1)
    parser.add_argument("--freeze-min-duration", type=float, default=0.5)
    parser.add_argument("--silence-min-duration", type=float, default=0.5)
    parser.add_argument("--silence-threshold-db", type=float, default=-50.0)
    parser.add_argument(
        "--no-fail-exit",
        action="store_true",
        help="Exit 0 even when the overall QC status is fail",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    path = Path(args.path).expanduser().resolve()
    if not path.is_file():
        print(f"error: media file not found: {path}", file=sys.stderr)
        return 2
    try:
        report = analyze(path, args)
        if args.json_output:
            destination = Path(args.json_output).expanduser().resolve()
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        if args.markdown_output:
            destination = Path(args.markdown_output).expanduser().resolve()
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(markdown_report(report), encoding="utf-8")
    except (OSError, RuntimeError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 3 if report["overall"] == "fail" and not args.no_fail_exit else 0


if __name__ == "__main__":
    raise SystemExit(main())
