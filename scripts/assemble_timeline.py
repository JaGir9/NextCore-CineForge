#!/usr/bin/env python3
"""Assemble an EDL JSON timeline into MP4 with hard cuts and crossfades.

EDL example:
{
  "width": 1920, "height": 1080, "fps": 24, "sample_rate": 48000,
  "clips": [
    {"path": "scene1.mp4", "in": 0, "out": 5,
     "transition_to_next": {"type": "crossfade", "duration": 0.5}},
    {"path": "scene2.mp4", "in": 0, "out": 4}
  ]
}
Clip paths are resolved relative to the EDL file unless absolute.
The richer templates/edit-decision-list.json shape is also accepted:
timeline{width,height,fps,audio_sample_rate} and clips with order,
source_file, source_in_seconds, source_out_seconds, and transition_out.
"""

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


def number(value: object, label: str) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise RuntimeError(f"{label} must be a number")
    return float(value)


def load_edl(edl_path: Path) -> tuple[dict, list[dict]]:
    try:
        edl = json.loads(edl_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"could not read EDL JSON {edl_path}: {exc}") from exc
    if not isinstance(edl, dict):
        raise RuntimeError("EDL root must be a JSON object")
    clips = edl.get("clips")
    if not isinstance(clips, list) or not clips:
        raise RuntimeError("EDL clips must be a non-empty array")

    if all(isinstance(clip, dict) and isinstance(clip.get("order"), (int, float)) for clip in clips):
        clips = sorted(clips, key=lambda clip: clip["order"])

    prepared: list[dict] = []
    for index, clip in enumerate(clips):
        label = f"clips[{index}]"
        if not isinstance(clip, dict):
            raise RuntimeError(f"{label} must be an object")
        raw_path = clip.get("path") or clip.get("source_file") or clip.get("file")
        if not isinstance(raw_path, str) or not raw_path.strip():
            raise RuntimeError(f"{label}.path/source_file must be a non-empty string")
        path = Path(raw_path).expanduser()
        if not path.is_absolute():
            path = edl_path.parent / path
        path = path.resolve()
        if not path.is_file():
            raise RuntimeError(f"{label}.path/source_file not found: {path}")

        raw = probe(path)
        streams = raw.get("streams", [])
        if not any(stream.get("codec_type") == "video" for stream in streams):
            raise RuntimeError(f"{label} has no video stream: {path}")
        has_audio = any(stream.get("codec_type") == "audio" for stream in streams)
        try:
            source_duration = float(raw.get("format", {}).get("duration"))
        except (TypeError, ValueError):
            source_duration = None

        start = number(clip.get("in", clip.get("source_in_seconds", 0)), f"{label}.in")
        end_value = clip.get("out", clip.get("source_out_seconds", source_duration))
        if end_value is None:
            raise RuntimeError(f"{label}.out is required when source duration is unknown")
        end = number(end_value, f"{label}.out")
        if start < 0 or end <= start:
            raise RuntimeError(f"{label} must satisfy 0 <= in < out")
        if source_duration is not None and end > source_duration + 0.05:
            raise RuntimeError(
                f"{label}.out {end:.3f}s exceeds source duration {source_duration:.3f}s"
            )
        end = min(end, source_duration) if source_duration is not None else end

        transition = clip.get("transition_to_next") or clip.get("transition_out") or {"type": "hardcut"}
        if not isinstance(transition, dict):
            raise RuntimeError(f"{label}.transition_to_next must be an object")
        raw_transition_type = str(transition.get("type", "hardcut")).lower()
        transition_aliases = {
            "hardcut": "hardcut",
            "hard_cut": "hardcut",
            "matchcut": "hardcut",
            "match_cut": "hardcut",
            "crossfade": "crossfade",
            "dissolve": "crossfade",
            "fade": "crossfade",
        }
        transition_type = transition_aliases.get(raw_transition_type)
        if transition_type is None:
            raise RuntimeError(
                f"{label} transition type {raw_transition_type!r} is not supported by assemble_timeline.py; "
                "use hard_cut, match_cut, crossfade, dissolve, or fade"
            )
        transition_duration = number(
            transition.get("duration", transition.get("duration_seconds", 0.5)),
            f"{label}.transition duration",
        )
        if transition_type == "crossfade" and transition_duration <= 0:
            raise RuntimeError(f"{label} crossfade duration must be positive")

        prepared.append(
            {
                "path": path,
                "in": start,
                "out": end,
                "duration": end - start,
                "has_audio": has_audio,
                "transition_type": transition_type,
                "transition_duration": transition_duration,
            }
        )

    for index, clip in enumerate(prepared[:-1]):
        if clip["transition_type"] == "crossfade":
            duration = clip["transition_duration"]
            if duration >= clip["duration"] or duration >= prepared[index + 1]["duration"]:
                raise RuntimeError(
                    f"clips[{index}] crossfade duration must be shorter than both clips"
                )
    return edl, prepared


def build_filter(
    clips: list[dict], width: int, height: int, fps: float, sample_rate: int
) -> tuple[str, float]:
    filters: list[str] = []
    for index, clip in enumerate(clips):
        start, end, duration = clip["in"], clip["out"], clip["duration"]
        filters.append(
            f"[{index}:v]trim=start={start:.6f}:end={end:.6f},setpts=PTS-STARTPTS,"
            f"fps={fps:g},scale={width}:{height}:force_original_aspect_ratio=decrease:flags=lanczos,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=black,"
            f"setsar=1,format=yuv420p,settb=AVTB[v{index}]"
        )
        if clip["has_audio"]:
            filters.append(
                f"[{index}:a]atrim=start={start:.6f}:end={end:.6f},asetpts=PTS-STARTPTS,"
                f"aresample={sample_rate},"
                "aformat=sample_fmts=fltp:channel_layouts=stereo,"
                f"apad=whole_dur={duration:.6f},atrim=0:{duration:.6f},"
                f"asetpts=PTS-STARTPTS[a{index}]"
            )
        else:
            filters.append(
                f"aevalsrc=0:d={duration:.6f}:s={sample_rate},"
                "aformat=sample_fmts=fltp:channel_layouts=stereo,"
                f"asetpts=PTS-STARTPTS[a{index}]"
            )

    current_video = "v0"
    current_audio = "a0"
    current_duration = clips[0]["duration"]
    for index, clip in enumerate(clips[:-1], start=1):
        previous = clips[index - 1]
        next_video = f"v{index}"
        next_audio = f"a{index}"
        out_video = f"vx{index}"
        out_audio = f"ax{index}"
        if previous["transition_type"] == "crossfade":
            duration = previous["transition_duration"]
            offset = current_duration - duration
            filters.append(
                f"[{current_video}][{next_video}]"
                f"xfade=transition=fade:duration={duration:.6f}:offset={offset:.6f},"
                f"settb=AVTB[{out_video}]"
            )
            filters.append(
                f"[{current_audio}][{next_audio}]"
                f"acrossfade=d={duration:.6f}:c1=tri:c2=tri[{out_audio}]"
            )
            current_duration += clips[index]["duration"] - duration
        else:
            filters.append(
                f"[{current_video}][{current_audio}][{next_video}][{next_audio}]"
                f"concat=n=2:v=1:a=1[{out_video}][{out_audio}]"
            )
            current_duration += clips[index]["duration"]
        current_video, current_audio = out_video, out_audio

    filters.append(f"[{current_video}]setpts=PTS-STARTPTS[vout]")
    filters.append(f"[{current_audio}]asetpts=PTS-STARTPTS[aout]")
    return ";".join(filters), current_duration


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Assemble an EDL JSON timeline with internal normalization."
    )
    parser.add_argument("edl", help="EDL JSON file")
    parser.add_argument("output", help="Output MP4 file")
    parser.add_argument("--width", type=int, help="Override EDL width")
    parser.add_argument("--height", type=int, help="Override EDL height")
    parser.add_argument("--fps", type=float, help="Override EDL fps")
    parser.add_argument("--sample-rate", type=int, help="Override EDL sample rate")
    parser.add_argument("--crf", type=int, default=16)
    parser.add_argument("--preset", default="medium")
    parser.add_argument("--force", action="store_true", help="Overwrite output if it exists")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    edl_path = Path(args.edl).expanduser().resolve()
    destination = Path(args.output).expanduser().resolve()
    if not edl_path.is_file():
        print(f"error: EDL file not found: {edl_path}", file=sys.stderr)
        return 2
    if destination.exists() and not args.force:
        print(f"error: output already exists: {destination} (use --force)", file=sys.stderr)
        return 2
    if not 0 <= args.crf <= 51:
        print("error: crf must be between 0 and 51", file=sys.stderr)
        return 2

    try:
        ffmpeg = require_tool("ffmpeg")
        edl, clips = load_edl(edl_path)
        timeline = edl.get("timeline") if isinstance(edl.get("timeline"), dict) else {}
        width = args.width or int(edl.get("width", timeline.get("width", 1920)))
        height = args.height or int(edl.get("height", timeline.get("height", 1080)))
        fps = args.fps or float(edl.get("fps", timeline.get("fps", 24)))
        sample_rate = args.sample_rate or int(
            edl.get("sample_rate", timeline.get("audio_sample_rate", 48000))
        )
        if width <= 0 or height <= 0 or width % 2 or height % 2:
            raise RuntimeError("width and height must be positive even integers")
        if fps <= 0 or sample_rate <= 0:
            raise RuntimeError("fps and sample_rate must be positive")

        filter_complex, expected_duration = build_filter(
            clips, width, height, fps, sample_rate
        )
        destination.parent.mkdir(parents=True, exist_ok=True)
        command = [ffmpeg, "-v", "error", "-y"]
        for clip in clips:
            command += ["-i", str(clip["path"])]
        command += [
            "-filter_complex",
            filter_complex,
            "-map",
            "[vout]",
            "-map",
            "[aout]",
            "-r",
            f"{fps:g}",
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
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-ar",
            str(sample_rate),
            "-ac",
            "2",
            "-movflags",
            "+faststart",
            str(destination),
        ]
        result = subprocess.run(command, capture_output=True, text=True, check=False)
        if result.returncode != 0 or not destination.is_file():
            raise RuntimeError(
                f"ffmpeg assembly failed: {result.stderr.strip() or 'no output written'}"
            )
        output_probe = probe(destination)
    except (OSError, RuntimeError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "ok": True,
                "edl": str(edl_path),
                "output": str(destination),
                "clips": len(clips),
                "width": width,
                "height": height,
                "fps": fps,
                "sample_rate": sample_rate,
                "expected_duration_seconds": expected_duration,
                "duration_seconds": output_probe.get("format", {}).get("duration"),
                "silent_audio_clips": sum(not clip["has_audio"] for clip in clips),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
