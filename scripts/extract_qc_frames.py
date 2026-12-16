#!/usr/bin/env python3
"""Extract QC frames at percentages and optional cut boundaries."""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path


def require_tool(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise RuntimeError(f"{name} not found in PATH")
    return path


def media_duration(path: Path) -> float:
    ffprobe = require_tool("ffprobe")
    result = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe failed for {path}: {result.stderr.strip()}")
    try:
        duration = float(result.stdout.strip())
    except ValueError as exc:
        raise RuntimeError(f"could not determine duration for {path}") from exc
    if duration <= 0:
        raise RuntimeError(f"media duration must be positive: {path}")
    return duration


def parse_percents(value: str) -> list[float]:
    try:
        percents = [float(item.strip()) for item in value.split(",") if item.strip()]
    except ValueError as exc:
        raise argparse.ArgumentTypeError("percents must be comma-separated numbers") from exc
    if not percents or any(item < 0 or item > 100 for item in percents):
        raise argparse.ArgumentTypeError("each percent must be between 0 and 100")
    return percents


def extract_frame(ffmpeg: str, source: Path, timestamp: float, destination: Path) -> None:
    # A timestamp just before the container duration can still fall after the
    # final frame's PTS. Retry slightly earlier so 100% samples are reliable.
    last_error = "no frame was written"
    for offset in (0.0, -0.04, -0.08, -0.16):
        seek = max(0.0, timestamp + offset)
        command = [
            ffmpeg,
            "-v",
            "error",
            "-y",
            "-i",
            str(source),
            "-ss",
            f"{seek:.6f}",
            "-frames:v",
            "1",
            "-q:v",
            "2",
            str(destination),
        ]
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        if result.returncode == 0 and destination.is_file():
            return
        last_error = result.stderr.strip() or last_error
    raise RuntimeError(f"failed to extract frame at {timestamp:.3f}s: {last_error}")


def make_contact_sheet(ffmpeg: str, output_dir: Path, count: int, columns: int) -> Path:
    rows = math.ceil(count / columns)
    destination = output_dir / "contact_sheet.png"
    command = [
        ffmpeg,
        "-v",
        "error",
        "-y",
        "-framerate",
        "1",
        "-i",
        str(output_dir / "frame_%03d.png"),
        "-vf",
        f"scale=320:-1,tile={columns}x{rows}:margin=4:padding=4",
        "-frames:v",
        "1",
        str(destination),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0 or not destination.is_file():
        raise RuntimeError(f"failed to create contact sheet: {result.stderr.strip()}")
    return destination


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract QC frames at timeline percentages and optional boundaries."
    )
    parser.add_argument("path", help="Input video file")
    parser.add_argument("--output-dir", required=True, help="Directory for frames and contact sheet")
    parser.add_argument(
        "--percents",
        type=parse_percents,
        default=parse_percents("0,10,25,50,75,90,100"),
        help="Comma-separated percentages (default: 0,10,25,50,75,90,100)",
    )
    parser.add_argument(
        "--boundary-at",
        type=float,
        action="append",
        default=[],
        metavar="SECONDS",
        help="Cut boundary to inspect; repeat for multiple boundaries",
    )
    parser.add_argument(
        "--boundary-window",
        type=float,
        default=0.5,
        help="Seconds before/after each boundary to sample (default: 0.5)",
    )
    parser.add_argument("--columns", type=int, default=4, help="Contact-sheet columns")
    parser.add_argument("--force", action="store_true", help="Overwrite existing QC frames")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    source = Path(args.path).expanduser().resolve()
    output_dir = Path(args.output_dir).expanduser().resolve()
    if not source.is_file():
        print(f"error: media file not found: {source}", file=sys.stderr)
        return 2
    if args.columns <= 0:
        print("error: --columns must be positive", file=sys.stderr)
        return 2
    if args.boundary_window < 0:
        print("error: --boundary-window must not be negative", file=sys.stderr)
        return 2

    try:
        ffmpeg = require_tool("ffmpeg")
        duration = media_duration(source)
        samples: list[dict] = []
        last_timestamp = max(0.0, duration - 0.04)
        for percent in args.percents:
            samples.append(
                {
                    "kind": "percent",
                    "percent": percent,
                    "timestamp_seconds": min(last_timestamp, duration * percent / 100.0),
                }
            )
        for boundary in args.boundary_at:
            if boundary < 0 or boundary > duration:
                raise RuntimeError(
                    f"boundary {boundary}s is outside media duration {duration:.3f}s"
                )
            for offset in (-args.boundary_window, 0.0, args.boundary_window):
                samples.append(
                    {
                        "kind": "boundary",
                        "boundary_seconds": boundary,
                        "offset_seconds": offset,
                        "timestamp_seconds": min(
                            last_timestamp, max(0.0, boundary + offset)
                        ),
                    }
                )

        output_dir.mkdir(parents=True, exist_ok=True)
        existing = sorted(output_dir.glob("frame_*.png"))
        contact = output_dir / "contact_sheet.png"
        if (existing or contact.exists()) and not args.force:
            print(
                f"error: QC frames already exist in {output_dir} (use --force)",
                file=sys.stderr,
            )
            return 2
        if args.force:
            for old in existing:
                old.unlink()
            if contact.exists():
                contact.unlink()

        frames = []
        for index, sample in enumerate(samples, start=1):
            destination = output_dir / f"frame_{index:03d}.png"
            extract_frame(ffmpeg, source, sample["timestamp_seconds"], destination)
            frames.append({**sample, "path": str(destination)})
        contact_sheet = make_contact_sheet(ffmpeg, output_dir, len(frames), args.columns)
    except (OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "ok": True,
                "source": str(source),
                "duration_seconds": duration,
                "output_dir": str(output_dir),
                "frames": frames,
                "contact_sheet": str(contact_sheet),
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
