#!/usr/bin/env python3
"""Print a compact JSON summary of a media file using ffprobe."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


def parse_rate(value: object) -> float | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        rate = Fraction(value)
    except (ValueError, ZeroDivisionError):
        return None
    return float(rate) if rate else None


def as_float(value: object) -> float | None:
    try:
        return float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None


def as_int(value: object) -> int | None:
    try:
        return int(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None


def probe(path: Path) -> dict:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise RuntimeError("ffprobe not found in PATH")
    command = [
        ffprobe,
        "-v",
        "error",
        "-show_format",
        "-show_streams",
        "-of",
        "json",
        str(path),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        detail = result.stderr.strip() or "unknown ffprobe error"
        raise RuntimeError(f"ffprobe failed for {path}: {detail}")
    try:
        raw = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"ffprobe returned invalid JSON for {path}: {exc}") from exc

    fmt = raw.get("format", {})
    video_streams = []
    audio_streams = []
    other_streams = []
    for stream in raw.get("streams", []):
        common = {
            "index": stream.get("index"),
            "codec": stream.get("codec_name"),
            "duration_seconds": as_float(stream.get("duration")),
            "bit_rate": as_int(stream.get("bit_rate")),
        }
        if stream.get("codec_type") == "video":
            video_streams.append(
                {
                    **common,
                    "width": stream.get("width"),
                    "height": stream.get("height"),
                    "fps": parse_rate(stream.get("avg_frame_rate"))
                    or parse_rate(stream.get("r_frame_rate")),
                    "pixel_format": stream.get("pix_fmt"),
                    "color_space": stream.get("color_space"),
                    "color_transfer": stream.get("color_transfer"),
                    "color_primaries": stream.get("color_primaries"),
                    "color_range": stream.get("color_range"),
                    "frames": as_int(stream.get("nb_frames")),
                }
            )
        elif stream.get("codec_type") == "audio":
            audio_streams.append(
                {
                    **common,
                    "sample_rate": as_int(stream.get("sample_rate")),
                    "channels": stream.get("channels"),
                    "channel_layout": stream.get("channel_layout"),
                }
            )
        else:
            other_streams.append({**common, "type": stream.get("codec_type")})

    return {
        "path": str(path),
        "size_bytes": path.stat().st_size,
        "format": fmt.get("format_name"),
        "duration_seconds": as_float(fmt.get("duration")),
        "bit_rate": as_int(fmt.get("bit_rate")),
        "video_streams": video_streams,
        "audio_streams": audio_streams,
        "other_streams": other_streams,
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Summarize media streams as JSON with ffprobe.")
    parser.add_argument("path", help="Media file to probe")
    parser.add_argument("--compact", action="store_true", help="Print compact JSON")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    path = Path(args.path).expanduser().resolve()
    if not path.is_file():
        print(f"error: media file not found: {path}", file=sys.stderr)
        return 2
    try:
        summary = probe(path)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(summary, indent=None if args.compact else 2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
