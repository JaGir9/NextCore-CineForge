#!/usr/bin/env python3
"""Normalize a clip to a CineForge mezzanine format with ffmpeg."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def require_tool(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise RuntimeError(f"{name} not found in PATH")
    return path


def probe(path: Path) -> dict:
    ffprobe = require_tool("ffprobe")
    result = subprocess.run(
        [ffprobe, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe failed for {path}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def video_filter(width: int, height: int, fps: float, fit: str) -> str:
    if fit == "stretch":
        scale = f"scale={width}:{height}:flags=lanczos"
    elif fit == "crop":
        scale = (
            f"scale={width}:{height}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={width}:{height}"
        )
    else:  # pad
        scale = (
            f"scale={width}:{height}:force_original_aspect_ratio=decrease:flags=lanczos,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=black"
        )
    return f"{scale},fps={fps:g},setsar=1,format=yuv420p,setpts=PTS-STARTPTS"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Normalize video to CFR mezzanine MP4 with 48 kHz audio."
    )
    parser.add_argument("input", help="Input media file")
    parser.add_argument("output", help="Output MP4 file")
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--fps", type=float, default=24.0)
    parser.add_argument("--fit", choices=["pad", "crop", "stretch"], default="pad")
    parser.add_argument("--sample-rate", type=int, default=48000)
    parser.add_argument("--crf", type=int, default=12, help="x264 CRF; lower is higher quality")
    parser.add_argument("--preset", default="medium", help="x264 preset")
    parser.add_argument(
        "--no-audio",
        action="store_true",
        help="Do not add silent audio when the input has no audio stream",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite output if it exists")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    source = Path(args.input).expanduser().resolve()
    destination = Path(args.output).expanduser().resolve()
    if not source.is_file():
        print(f"error: input file not found: {source}", file=sys.stderr)
        return 2
    if source == destination:
        print("error: input and output must be different files", file=sys.stderr)
        return 2
    if destination.exists() and not args.force:
        print(f"error: output already exists: {destination} (use --force)", file=sys.stderr)
        return 2
    if args.width <= 0 or args.height <= 0 or args.width % 2 or args.height % 2:
        print("error: width and height must be positive even integers", file=sys.stderr)
        return 2
    if args.fps <= 0 or args.sample_rate <= 0:
        print("error: fps and sample-rate must be positive", file=sys.stderr)
        return 2
    if not 0 <= args.crf <= 51:
        print("error: crf must be between 0 and 51", file=sys.stderr)
        return 2

    try:
        ffmpeg = require_tool("ffmpeg")
        raw = probe(source)
        streams = raw.get("streams", [])
        if not any(stream.get("codec_type") == "video" for stream in streams):
            raise RuntimeError(f"no video stream found in {source}")
        has_audio = any(stream.get("codec_type") == "audio" for stream in streams)
        try:
            duration = float(raw.get("format", {}).get("duration"))
        except (TypeError, ValueError):
            duration = None

        destination.parent.mkdir(parents=True, exist_ok=True)
        command = [ffmpeg, "-v", "error", "-y", "-i", str(source)]
        if not has_audio and not args.no_audio:
            command += [
                "-f",
                "lavfi",
                "-i",
                f"anullsrc=channel_layout=stereo:sample_rate={args.sample_rate}",
            ]
        command += [
            "-map",
            "0:v:0",
            "-vf",
            video_filter(args.width, args.height, args.fps, args.fit),
            "-r",
            f"{args.fps:g}",
            "-fps_mode",
            "cfr",
            "-c:v",
            "libx264",
            "-profile:v",
            "high",
            "-preset",
            args.preset,
            "-crf",
            str(args.crf),
            "-pix_fmt",
            "yuv420p",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-colorspace",
            "bt709",
            "-color_range",
            "tv",
        ]
        if has_audio:
            command += [
                "-map",
                "0:a:0",
                "-af",
                (
                    f"aresample={args.sample_rate},"
                    "aformat=sample_fmts=fltp:channel_layouts=stereo,"
                    "apad,asetpts=PTS-STARTPTS"
                ),
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                str(args.sample_rate),
                "-ac",
                "2",
            ]
        elif not args.no_audio:
            command += [
                "-map",
                "1:a:0",
                "-af",
                "asetpts=PTS-STARTPTS",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                str(args.sample_rate),
                "-ac",
                "2",
            ]
        if duration:
            command += ["-t", f"{duration:.6f}"]
        command += ["-movflags", "+faststart", str(destination)]

        result = subprocess.run(command, capture_output=True, text=True, check=False)
        if result.returncode != 0 or not destination.is_file():
            raise RuntimeError(
                f"ffmpeg normalization failed: {result.stderr.strip() or 'no output written'}"
            )
        output_probe = probe(destination)
    except (OSError, RuntimeError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "ok": True,
                "input": str(source),
                "output": str(destination),
                "width": args.width,
                "height": args.height,
                "fps": args.fps,
                "sample_rate": args.sample_rate,
                "added_silent_audio": not has_audio and not args.no_audio,
                "duration_seconds": output_probe.get("format", {}).get("duration"),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
