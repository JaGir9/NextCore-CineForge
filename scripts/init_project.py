#!/usr/bin/env python3
"""Initialize a NextCore CineForge project directory and project.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


ASPECT_PRESETS = {
    "16:9": (1920, 1080),
    "9:16": (1080, 1920),
    "1:1": (1080, 1080),
    "4:5": (1080, 1350),
    "2.39:1": (2048, 858),
}

DIRECTORIES = [
    "assets/characters",
    "assets/locations",
    "assets/props",
    "assets/audio",
    "prompts",
    "keyframes",
    "media/takes",
    "media/mezzanine",
    "qc/frames",
    "qc/reports",
    "edit",
    "delivery",
    "subtitles",
]


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "cineforge-project"


def build_project(title: str, aspect_ratio: str, width: int, height: int, fps: float) -> dict:
    """Build the canonical project.json shape described by schemas/project.schema.json."""
    pending_gate = {"status": "pending", "score": None, "blockers": []}
    return {
        "schema_version": "1.0.0",
        "project": {
            "id": "PRJ-001",
            "title": title,
            "language": "id",
            "genre": "belum ditentukan",
            "logline": "Belum ditentukan.",
            "status": "brief",
        },
        "format": {
            "aspect_ratio": aspect_ratio,
            "width": width,
            "height": height,
            "fps": fps,
            "duration_target_seconds": 60,
            "color_space": "bt709",
            "audio": {"sample_rate": 48000, "channels": 2},
        },
        "assets": {"characters": [], "locations": [], "props": []},
        "scenes": [],
        "shots": [],
        "takes": [],
        "qc": {
            "gates": {
                "pre_generation": dict(pending_gate),
                "keyframe": dict(pending_gate),
                "clip": dict(pending_gate),
                "sequence": dict(pending_gate),
                "final": dict(pending_gate),
            },
            "scene_scores": [],
        },
        "delivery": {
            "master_file": "delivery/master.mp4",
            "platforms": [],
            "subtitles": [],
            "loudness_target_lufs": -16,
            "true_peak_dbtp": -1.5,
        },
    }

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a NextCore CineForge project structure and project.json."
    )
    parser.add_argument("path", help="Project directory to create")
    parser.add_argument("--title", help="Project title (default: directory name)")
    parser.add_argument(
        "--aspect-ratio",
        choices=sorted(ASPECT_PRESETS),
        default="16:9",
        help="Locked project aspect ratio (default: 16:9)",
    )
    parser.add_argument("--width", type=int, help="Override preset width")
    parser.add_argument("--height", type=int, help="Override preset height")
    parser.add_argument("--fps", type=float, default=24.0, help="Locked frame rate (default: 24)")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow initialization in a non-empty directory and replace project.json",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = Path(args.path).expanduser().resolve()
    preset_width, preset_height = ASPECT_PRESETS[args.aspect_ratio]
    width = args.width or preset_width
    height = args.height or preset_height

    if width <= 0 or height <= 0:
        print("error: width and height must be positive", file=sys.stderr)
        return 2
    if args.fps <= 0:
        print("error: fps must be positive", file=sys.stderr)
        return 2
    if root.exists() and not root.is_dir():
        print(f"error: path exists and is not a directory: {root}", file=sys.stderr)
        return 2
    if root.exists() and any(root.iterdir()) and not args.force:
        print(
            f"error: directory is not empty: {root} (use --force to initialize anyway)",
            file=sys.stderr,
        )
        return 2

    title = (args.title or root.name or "Untitled CineForge Project").strip()
    if not title:
        print("error: title must not be empty", file=sys.stderr)
        return 2

    try:
        root.mkdir(parents=True, exist_ok=True)
        for relative in DIRECTORIES:
            (root / relative).mkdir(parents=True, exist_ok=True)
        project = build_project(title, args.aspect_ratio, width, height, args.fps)
        project_file = root / "project.json"
        project_file.write_text(
            json.dumps(project, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    except OSError as exc:
        print(f"error: could not initialize project: {exc}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "ok": True,
                "project_dir": str(root),
                "project_file": str(project_file),
                "project": project["project"],
                "format": project["format"],
                "directories": DIRECTORIES,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
