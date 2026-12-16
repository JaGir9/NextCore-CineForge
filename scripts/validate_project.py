#!/usr/bin/env python3
"""Validate a canonical NextCore CineForge ``project.json`` file.

The checks mirror ``schemas/project.schema.json`` and add cross-reference and
production rules that JSON Schema cannot express by itself: asset, scene,
shot, and take references; scene ownership/order; shared keyframes; selected
takes; QC blockers; and scene-score totals.

Referenced files that do not exist yet are warnings because a project plan is
normally written before its media is generated. A referenced path that resolves
outside the project directory is always an error.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Iterable


SCHEMA_VERSION_RE = re.compile(r"^1\.[0-9]+\.[0-9]+$")
PROJECT_ID_RE = re.compile(r"^PRJ-[0-9]{3,}$")
ASSET_ID_RES = {
    "characters": re.compile(r"^CHR-[0-9]{3,}$"),
    "locations": re.compile(r"^LOC-[0-9]{3,}$"),
    "props": re.compile(r"^PRP-[0-9]{3,}$"),
}
ASSET_ID_RE = re.compile(r"^(?:CHR|LOC|PRP)-[0-9]{3,}$")
SCENE_ID_RE = re.compile(r"^SC-[0-9]{3,}$")
SHOT_ID_RE = re.compile(r"^SH-[0-9]{3,}$")
TAKE_ID_RE = re.compile(r"^(SH-[0-9]{3,})-T([0-9]{2,})$")
BLOCKER_RE = re.compile(r"^CF-[A-Z]{3}-[0-9]{2}$")

PROJECT_STATUSES = {
    "brief",
    "preproduction",
    "pilot",
    "production",
    "editing",
    "qc",
    "delivery",
    "archived",
}
ASPECT_RATIOS = {"16:9", "9:16", "1:1", "4:5", "2.39:1"}
TRANSITIONS = {
    "hard_cut",
    "match_cut",
    "dissolve",
    "fade",
    "wipe",
    "j_cut",
    "l_cut",
    "none",
}
SHOT_SIZES = {
    "extreme_wide",
    "wide",
    "medium_wide",
    "medium",
    "medium_close_up",
    "close_up",
    "extreme_close_up",
    "insert",
}
QC_STATUSES = {"pending", "pass", "warn", "fail"}
TAKE_STATUSES = {"candidate", "selected", "rejected"}
QC_GATES = ("pre_generation", "keyframe", "clip", "sequence", "final")
SCENE_SCORE_MAXIMA = {
    "identity_wardrobe": 25,
    "action_exit": 20,
    "motion_anatomy": 15,
    "splice_continuity": 20,
    "light_background": 10,
    "audio_dialogue": 10,
}


class Report:
    """Collect validation errors and warnings in deterministic order."""

    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def is_number(value: Any) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(float(value))
    )


def is_integer(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def check_exact_keys(
    report: Report, value: dict[str, Any], required: Iterable[str], label: str
) -> None:
    required_set = set(required)
    for field in sorted(required_set - set(value)):
        report.error(f"{label}.{field}: required field is missing")
    for field in sorted(set(value) - required_set):
        report.error(f"{label}.{field}: unknown field")


def as_object(report: Report, value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        report.error(f"{label}: must be an object")
        return {}
    return value


def as_array(report: Report, value: Any, label: str) -> list[Any]:
    if not isinstance(value, list):
        report.error(f"{label}: must be an array")
        return []
    return value


def check_string(
    report: Report,
    value: Any,
    label: str,
    *,
    min_length: int = 1,
    allow_empty: bool = False,
) -> str | None:
    if not isinstance(value, str):
        report.error(f"{label}: must be a string")
        return None
    if not allow_empty and len(value.strip()) < min_length:
        report.error(f"{label}: must contain at least {min_length} non-space character(s)")
        return None
    if allow_empty and min_length > 1 and len(value) < min_length:
        report.error(f"{label}: must contain at least {min_length} character(s)")
        return None
    return value


def check_enum(
    report: Report, value: Any, allowed: set[str], label: str
) -> str | None:
    if not isinstance(value, str) or value not in allowed:
        report.error(f"{label}: must be one of {sorted(allowed)}, got {value!r}")
        return None
    return value


def check_pattern(
    report: Report, value: Any, pattern: re.Pattern[str], label: str
) -> str | None:
    if not isinstance(value, str) or not pattern.fullmatch(value):
        report.error(f"{label}: must match {pattern.pattern!r}, got {value!r}")
        return None
    return value


def check_integer(
    report: Report,
    value: Any,
    label: str,
    *,
    minimum: int | None = None,
    maximum: int | None = None,
) -> int | None:
    if not is_integer(value):
        report.error(f"{label}: must be an integer")
        return None
    if minimum is not None and value < minimum:
        report.error(f"{label}: must be at least {minimum}")
        return None
    if maximum is not None and value > maximum:
        report.error(f"{label}: must be at most {maximum}")
        return None
    return value


def check_number(
    report: Report,
    value: Any,
    label: str,
    *,
    minimum: float | None = None,
    maximum: float | None = None,
    exclusive_minimum: bool = False,
) -> float | None:
    if not is_number(value):
        report.error(f"{label}: must be a finite number")
        return None
    number = float(value)
    if minimum is not None:
        if exclusive_minimum and number <= minimum:
            report.error(f"{label}: must be greater than {minimum:g}")
            return None
        if not exclusive_minimum and number < minimum:
            report.error(f"{label}: must be at least {minimum:g}")
            return None
    if maximum is not None and number > maximum:
        report.error(f"{label}: must be at most {maximum:g}")
        return None
    return number


def check_nullable_score(report: Report, value: Any, label: str) -> None:
    if value is not None:
        check_number(report, value, label, minimum=0, maximum=100)


def check_string_array(
    report: Report,
    value: Any,
    label: str,
    *,
    pattern: re.Pattern[str] | None = None,
    reject_duplicates: bool = False,
) -> list[str]:
    items = as_array(report, value, label)
    result: list[str] = []
    for index, item in enumerate(items):
        item_label = f"{label}[{index}]"
        checked = (
            check_pattern(report, item, pattern, item_label)
            if pattern is not None
            else check_string(report, item, item_label)
        )
        if checked is not None:
            result.append(checked)
    if reject_duplicates and len(result) != len(set(result)):
        report.error(f"{label}: duplicate values are not allowed")
    return result


def check_project_path(
    report: Report, value: Any, label: str, project_root: Path
) -> str | None:
    path_text = check_string(report, value, label)
    if path_text is None:
        return None

    candidate = Path(path_text).expanduser()
    if not candidate.is_absolute():
        candidate = project_root / candidate
    candidate = candidate.resolve()
    root = project_root.resolve()
    try:
        candidate.relative_to(root)
    except ValueError:
        report.error(f"{label}: path escapes the project directory: {path_text!r}")
        return path_text

    if not candidate.exists():
        report.warn(f"{label}: file does not exist yet: {path_text}")
    elif not candidate.is_file():
        report.error(f"{label}: path is not a file: {path_text!r}")
    return path_text


def validate_project_section(report: Report, data: dict[str, Any]) -> None:
    project = as_object(report, data.get("project"), "project")
    check_exact_keys(
        report,
        project,
        ("id", "title", "language", "genre", "logline", "status"),
        "project",
    )
    check_pattern(report, project.get("id"), PROJECT_ID_RE, "project.id")
    check_string(report, project.get("title"), "project.title")
    check_string(report, project.get("language"), "project.language", min_length=2)
    check_string(report, project.get("genre"), "project.genre")
    check_string(report, project.get("logline"), "project.logline")
    check_enum(report, project.get("status"), PROJECT_STATUSES, "project.status")


def validate_format_section(report: Report, data: dict[str, Any]) -> None:
    fmt = as_object(report, data.get("format"), "format")
    check_exact_keys(
        report,
        fmt,
        (
            "aspect_ratio",
            "width",
            "height",
            "fps",
            "duration_target_seconds",
            "color_space",
            "audio",
        ),
        "format",
    )
    check_enum(report, fmt.get("aspect_ratio"), ASPECT_RATIOS, "format.aspect_ratio")
    check_integer(report, fmt.get("width"), "format.width", minimum=16)
    check_integer(report, fmt.get("height"), "format.height", minimum=16)
    check_number(report, fmt.get("fps"), "format.fps", minimum=0, exclusive_minimum=True)
    check_number(
        report,
        fmt.get("duration_target_seconds"),
        "format.duration_target_seconds",
        minimum=0,
        exclusive_minimum=True,
    )
    check_string(report, fmt.get("color_space"), "format.color_space")

    audio = as_object(report, fmt.get("audio"), "format.audio")
    check_exact_keys(report, audio, ("sample_rate", "channels"), "format.audio")
    check_integer(
        report, audio.get("sample_rate"), "format.audio.sample_rate", minimum=8000
    )
    check_integer(
        report, audio.get("channels"), "format.audio.channels", minimum=1, maximum=8
    )


def validate_assets(
    report: Report, data: dict[str, Any], project_root: Path
) -> dict[str, str]:
    """Return asset ID -> asset group for every syntactically valid asset ID."""

    assets = as_object(report, data.get("assets"), "assets")
    check_exact_keys(report, assets, ASSET_ID_RES.keys(), "assets")

    asset_groups: dict[str, str] = {}
    for group, id_pattern in ASSET_ID_RES.items():
        group_assets = as_array(report, assets.get(group), f"assets.{group}")
        for index, raw_asset in enumerate(group_assets):
            label = f"assets.{group}[{index}]"
            asset = as_object(report, raw_asset, label)
            check_exact_keys(
                report,
                asset,
                ("id", "name", "anchor_files", "continuity_locks", "state_variants"),
                label,
            )
            asset_id = check_pattern(report, asset.get("id"), id_pattern, f"{label}.id")
            if asset_id is not None:
                if asset_id in asset_groups:
                    report.error(f"{label}.id: duplicate asset id {asset_id!r}")
                else:
                    asset_groups[asset_id] = group
            check_string(report, asset.get("name"), f"{label}.name")
            anchor_files = check_string_array(
                report, asset.get("anchor_files"), f"{label}.anchor_files"
            )
            for anchor_index, anchor_file in enumerate(anchor_files):
                check_project_path(
                    report,
                    anchor_file,
                    f"{label}.anchor_files[{anchor_index}]",
                    project_root,
                )
            check_string_array(
                report, asset.get("continuity_locks"), f"{label}.continuity_locks"
            )
            check_string_array(
                report, asset.get("state_variants"), f"{label}.state_variants"
            )
    return asset_groups


def validate_scenes(
    report: Report, data: dict[str, Any], asset_groups: dict[str, str]
) -> dict[str, dict[str, Any]]:
    scenes = as_array(report, data.get("scenes"), "scenes")
    scene_by_id: dict[str, dict[str, Any]] = {}

    for index, raw_scene in enumerate(scenes):
        label = f"scenes[{index}]"
        scene = as_object(report, raw_scene, label)
        check_exact_keys(
            report,
            scene,
            (
                "id",
                "title",
                "location_id",
                "entry_state",
                "change",
                "exit_state",
                "shot_ids",
                "transition_to_next",
                "audio",
            ),
            label,
        )
        scene_id = check_pattern(report, scene.get("id"), SCENE_ID_RE, f"{label}.id")
        if scene_id is not None:
            if scene_id in scene_by_id:
                report.error(f"{label}.id: duplicate scene id {scene_id!r}")
            else:
                scene_by_id[scene_id] = scene

        check_string(report, scene.get("title"), f"{label}.title")
        location_id = check_pattern(
            report, scene.get("location_id"), ASSET_ID_RES["locations"], f"{label}.location_id"
        )
        if location_id is not None:
            if location_id not in asset_groups:
                report.error(f"{label}.location_id: unknown asset {location_id!r}")
            elif asset_groups[location_id] != "locations":
                report.error(f"{label}.location_id: {location_id!r} is not a location asset")

        for field in ("entry_state", "change", "exit_state"):
            check_string(report, scene.get(field), f"{label}.{field}")

        shot_ids = check_string_array(
            report,
            scene.get("shot_ids"),
            f"{label}.shot_ids",
            pattern=SHOT_ID_RE,
            reject_duplicates=True,
        )
        if isinstance(scene.get("shot_ids"), list) and not scene["shot_ids"]:
            report.error(f"{label}.shot_ids: must contain at least one shot id")
        # Preserve only syntactically valid IDs for cross-reference checks.
        scene["_valid_shot_ids"] = shot_ids

        check_enum(
            report, scene.get("transition_to_next"), TRANSITIONS, f"{label}.transition_to_next"
        )
        audio = as_object(report, scene.get("audio"), f"{label}.audio")
        check_exact_keys(
            report, audio, ("dialogue", "ambience", "music", "sfx"), f"{label}.audio"
        )
        for field in ("dialogue", "ambience", "music", "sfx"):
            check_string(
                report, audio.get(field), f"{label}.audio.{field}", allow_empty=True
            )

    if not scenes:
        report.warn("scenes: project has no scenes yet")
    return scene_by_id


def validate_shots(
    report: Report,
    data: dict[str, Any],
    project_root: Path,
    asset_groups: dict[str, str],
    scene_by_id: dict[str, dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    shots = as_array(report, data.get("shots"), "shots")
    shot_by_id: dict[str, dict[str, Any]] = {}

    for index, raw_shot in enumerate(shots):
        label = f"shots[{index}]"
        shot = as_object(report, raw_shot, label)
        check_exact_keys(
            report,
            shot,
            (
                "id",
                "scene_id",
                "duration_seconds",
                "shot_size",
                "camera",
                "action",
                "entry_state",
                "exit_state",
                "asset_ids",
                "keyframes",
                "dialogue",
                "qc_status",
            ),
            label,
        )
        shot_id = check_pattern(report, shot.get("id"), SHOT_ID_RE, f"{label}.id")
        if shot_id is not None:
            if shot_id in shot_by_id:
                report.error(f"{label}.id: duplicate shot id {shot_id!r}")
            else:
                shot_by_id[shot_id] = shot

        scene_id = check_pattern(
            report, shot.get("scene_id"), SCENE_ID_RE, f"{label}.scene_id"
        )
        if scene_id is not None and scene_id not in scene_by_id:
            report.error(f"{label}.scene_id: unknown scene {scene_id!r}")

        check_number(
            report,
            shot.get("duration_seconds"),
            f"{label}.duration_seconds",
            minimum=0,
            exclusive_minimum=True,
        )
        check_enum(report, shot.get("shot_size"), SHOT_SIZES, f"{label}.shot_size")
        for field in ("camera", "action", "entry_state", "exit_state"):
            check_string(report, shot.get(field), f"{label}.{field}")

        asset_ids = check_string_array(
            report,
            shot.get("asset_ids"),
            f"{label}.asset_ids",
            pattern=ASSET_ID_RE,
            reject_duplicates=True,
        )
        for asset_id in asset_ids:
            if asset_id not in asset_groups:
                report.error(f"{label}.asset_ids: unknown asset {asset_id!r}")

        keyframes = as_object(report, shot.get("keyframes"), f"{label}.keyframes")
        check_exact_keys(report, keyframes, ("first", "last"), f"{label}.keyframes")
        for field in ("first", "last"):
            check_project_path(
                report, keyframes.get(field), f"{label}.keyframes.{field}", project_root
            )

        check_string(report, shot.get("dialogue"), f"{label}.dialogue", allow_empty=True)
        check_enum(report, shot.get("qc_status"), QC_STATUSES, f"{label}.qc_status")

    if not shots:
        report.warn("shots: project has no shots yet")
    return shot_by_id


def validate_scene_shot_ownership(
    report: Report,
    scene_by_id: dict[str, dict[str, Any]],
    shot_by_id: dict[str, dict[str, Any]],
) -> list[str]:
    """Validate ownership/order and return shot IDs in production order."""

    listed_by: dict[str, str] = {}
    ordered_shot_ids: list[str] = []

    for scene_id, scene in scene_by_id.items():
        for shot_id in scene.get("_valid_shot_ids", []):
            shot = shot_by_id.get(shot_id)
            if shot is None:
                report.error(f"scene {scene_id!r}: unknown shot {shot_id!r}")
                continue
            if shot_id in listed_by:
                report.error(
                    f"shot {shot_id!r}: listed by both scene {listed_by[shot_id]!r} "
                    f"and scene {scene_id!r}"
                )
                continue
            listed_by[shot_id] = scene_id
            if shot.get("scene_id") != scene_id:
                report.error(
                    f"scene {scene_id!r}: shot {shot_id!r} declares scene_id "
                    f"{shot.get('scene_id')!r}"
                )
            ordered_shot_ids.append(shot_id)

    for shot_id, shot in shot_by_id.items():
        if shot_id not in listed_by:
            scene_id = shot.get("scene_id")
            report.error(
                f"shot {shot_id!r}: not listed in scene {scene_id!r}.shot_ids"
                if isinstance(scene_id, str)
                else f"shot {shot_id!r}: not listed in any scene.shot_ids"
            )

    return ordered_shot_ids


def validate_shared_keyframes(
    report: Report,
    ordered_shot_ids: list[str],
    shot_by_id: dict[str, dict[str, Any]],
) -> None:
    for previous_id, current_id in zip(ordered_shot_ids, ordered_shot_ids[1:]):
        previous_keyframes = shot_by_id[previous_id].get("keyframes")
        current_keyframes = shot_by_id[current_id].get("keyframes")
        if not isinstance(previous_keyframes, dict) or not isinstance(
            current_keyframes, dict
        ):
            continue
        previous_last = previous_keyframes.get("last")
        current_first = current_keyframes.get("first")
        if (
            isinstance(previous_last, str)
            and isinstance(current_first, str)
            and previous_last != current_first
        ):
            report.warn(
                f"keyframe chain: {previous_id}.keyframes.last {previous_last!r} != "
                f"{current_id}.keyframes.first {current_first!r}; adjacent shots do "
                "not share a keyframe"
            )


def validate_takes(
    report: Report,
    data: dict[str, Any],
    project_root: Path,
    shot_by_id: dict[str, dict[str, Any]],
) -> None:
    takes = as_array(report, data.get("takes"), "takes")
    take_ids: set[str] = set()
    selected_by_shot: dict[str, list[str]] = {}

    for index, raw_take in enumerate(takes):
        label = f"takes[{index}]"
        take = as_object(report, raw_take, label)
        check_exact_keys(
            report,
            take,
            ("id", "shot_id", "version", "file", "backend", "status", "score", "blockers"),
            label,
        )

        take_id = check_pattern(report, take.get("id"), TAKE_ID_RE, f"{label}.id")
        take_shot_id: str | None = None
        take_version_from_id: int | None = None
        if take_id is not None:
            match = TAKE_ID_RE.fullmatch(take_id)
            assert match is not None  # Guaranteed by check_pattern.
            take_shot_id = match.group(1)
            take_version_from_id = int(match.group(2))
            if take_id in take_ids:
                report.error(f"{label}.id: duplicate take id {take_id!r}")
            take_ids.add(take_id)

        shot_id = check_pattern(report, take.get("shot_id"), SHOT_ID_RE, f"{label}.shot_id")
        if shot_id is not None and shot_id not in shot_by_id:
            report.error(f"{label}.shot_id: unknown shot {shot_id!r}")
        if take_shot_id is not None and shot_id is not None and take_shot_id != shot_id:
            report.error(
                f"{label}.id: take id belongs to shot {take_shot_id!r}, "
                f"but shot_id is {shot_id!r}"
            )

        version = check_integer(report, take.get("version"), f"{label}.version", minimum=1)
        if (
            version is not None
            and take_version_from_id is not None
            and version != take_version_from_id
        ):
            report.error(
                f"{label}.version: version {version} does not match take id "
                f"{take_id!r}"
            )

        check_project_path(report, take.get("file"), f"{label}.file", project_root)
        check_string(report, take.get("backend"), f"{label}.backend")
        status = check_enum(report, take.get("status"), TAKE_STATUSES, f"{label}.status")
        check_nullable_score(report, take.get("score"), f"{label}.score")
        blockers = check_string_array(
            report,
            take.get("blockers"),
            f"{label}.blockers",
            pattern=BLOCKER_RE,
            reject_duplicates=True,
        )

        if status == "selected":
            if blockers:
                report.error(
                    f"{label}: selected take {take_id!r} has blocker(s): "
                    + ", ".join(blockers)
                )
            if shot_id is not None:
                selected_by_shot.setdefault(shot_id, []).append(take_id or label)

    for shot_id, selected_take_ids in selected_by_shot.items():
        if len(selected_take_ids) > 1:
            report.error(
                f"shot {shot_id!r}: multiple selected takes: "
                + ", ".join(selected_take_ids)
            )


def validate_qc(
    report: Report,
    data: dict[str, Any],
    scene_by_id: dict[str, dict[str, Any]],
) -> None:
    qc = as_object(report, data.get("qc"), "qc")
    check_exact_keys(report, qc, ("gates", "scene_scores"), "qc")

    gates = as_object(report, qc.get("gates"), "qc.gates")
    check_exact_keys(report, gates, QC_GATES, "qc.gates")
    for gate_name in QC_GATES:
        label = f"qc.gates.{gate_name}"
        gate = as_object(report, gates.get(gate_name), label)
        check_exact_keys(report, gate, ("status", "score", "blockers"), label)
        status = check_enum(report, gate.get("status"), QC_STATUSES, f"{label}.status")
        check_nullable_score(report, gate.get("score"), f"{label}.score")
        blockers = check_string_array(
            report,
            gate.get("blockers"),
            f"{label}.blockers",
            pattern=BLOCKER_RE,
            reject_duplicates=True,
        )
        if status == "pass" and blockers:
            report.error(
                f"{label}: QC gate cannot pass with blocker(s): " + ", ".join(blockers)
            )

    scene_scores = as_array(report, qc.get("scene_scores"), "qc.scene_scores")
    scored_scene_ids: set[str] = set()
    score_fields = ("scene_id", *SCENE_SCORE_MAXIMA.keys(), "total", "status")
    for index, raw_score in enumerate(scene_scores):
        label = f"qc.scene_scores[{index}]"
        score = as_object(report, raw_score, label)
        check_exact_keys(report, score, score_fields, label)

        scene_id = check_pattern(
            report, score.get("scene_id"), SCENE_ID_RE, f"{label}.scene_id"
        )
        if scene_id is not None:
            if scene_id not in scene_by_id:
                report.error(f"{label}.scene_id: unknown scene {scene_id!r}")
            if scene_id in scored_scene_ids:
                report.error(f"{label}.scene_id: duplicate scene score for {scene_id!r}")
            scored_scene_ids.add(scene_id)

        component_total = 0.0
        components_valid = True
        for field, maximum in SCENE_SCORE_MAXIMA.items():
            component = check_number(
                report, score.get(field), f"{label}.{field}", minimum=0, maximum=maximum
            )
            if component is None:
                components_valid = False
            else:
                component_total += component

        total = check_number(
            report, score.get("total"), f"{label}.total", minimum=0, maximum=100
        )
        if components_valid and total is not None and not math.isclose(
            total, component_total, rel_tol=0, abs_tol=0.01
        ):
            report.error(
                f"{label}.total: total {total:g} does not equal component sum "
                f"{component_total:g}"
            )
        check_enum(report, score.get("status"), QC_STATUSES, f"{label}.status")


def validate_delivery(
    report: Report, data: dict[str, Any], project_root: Path
) -> None:
    delivery = as_object(report, data.get("delivery"), "delivery")
    check_exact_keys(
        report,
        delivery,
        (
            "master_file",
            "platforms",
            "subtitles",
            "loudness_target_lufs",
            "true_peak_dbtp",
        ),
        "delivery",
    )
    check_project_path(
        report, delivery.get("master_file"), "delivery.master_file", project_root
    )
    check_string_array(report, delivery.get("platforms"), "delivery.platforms")

    subtitles = as_array(report, delivery.get("subtitles"), "delivery.subtitles")
    for index, raw_subtitle in enumerate(subtitles):
        label = f"delivery.subtitles[{index}]"
        subtitle = as_object(report, raw_subtitle, label)
        check_exact_keys(report, subtitle, ("language", "file", "burned_in"), label)
        check_string(report, subtitle.get("language"), f"{label}.language", min_length=2)
        check_project_path(report, subtitle.get("file"), f"{label}.file", project_root)
        if not isinstance(subtitle.get("burned_in"), bool):
            report.error(f"{label}.burned_in: must be a boolean")

    check_number(
        report,
        delivery.get("loudness_target_lufs"),
        "delivery.loudness_target_lufs",
        minimum=-70,
        maximum=-5,
    )
    check_number(
        report,
        delivery.get("true_peak_dbtp"),
        "delivery.true_peak_dbtp",
        minimum=-9,
        maximum=0,
    )


def validate(data: Any, project_root: Path) -> Report:
    report = Report()
    if not isinstance(data, dict):
        report.error("root: project.json must contain a JSON object")
        return report

    check_exact_keys(
        report,
        data,
        (
            "schema_version",
            "project",
            "format",
            "assets",
            "scenes",
            "shots",
            "takes",
            "qc",
            "delivery",
        ),
        "root",
    )
    check_pattern(
        report, data.get("schema_version"), SCHEMA_VERSION_RE, "schema_version"
    )
    validate_project_section(report, data)
    validate_format_section(report, data)
    asset_groups = validate_assets(report, data, project_root)
    scene_by_id = validate_scenes(report, data, asset_groups)
    shot_by_id = validate_shots(
        report, data, project_root, asset_groups, scene_by_id
    )
    ordered_shot_ids = validate_scene_shot_ownership(
        report, scene_by_id, shot_by_id
    )
    validate_shared_keyframes(report, ordered_shot_ids, shot_by_id)
    validate_takes(report, data, project_root, shot_by_id)
    validate_qc(report, data, scene_by_id)
    validate_delivery(report, data, project_root)

    # Internal bookkeeping must not leak into callers that reuse ``data``.
    for scene in scene_by_id.values():
        scene.pop("_valid_shot_ids", None)
    return report


def project_counts(data: Any) -> dict[str, int]:
    if not isinstance(data, dict):
        return {"assets": 0, "scenes": 0, "shots": 0, "takes": 0}

    assets = data.get("assets")
    asset_count = 0
    if isinstance(assets, dict):
        for group in ASSET_ID_RES:
            group_assets = assets.get(group)
            if isinstance(group_assets, list):
                asset_count += len(group_assets)

    def array_count(field: str) -> int:
        value = data.get(field)
        return len(value) if isinstance(value, list) else 0

    return {
        "assets": asset_count,
        "scenes": array_count("scenes"),
        "shots": array_count("shots"),
        "takes": array_count("takes"),
    }


def resolve_project_file(path: Path) -> Path:
    path = path.expanduser().resolve()
    return path / "project.json" if path.is_dir() else path


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a NextCore CineForge project.")
    parser.add_argument("path", help="Project directory or project.json file")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    project_file = resolve_project_file(Path(args.path))
    if not project_file.is_file():
        print(f"error: project file not found: {project_file}", file=sys.stderr)
        return 1
    try:
        data = json.loads(project_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: could not read valid JSON from {project_file}: {exc}", file=sys.stderr)
        return 1

    report = validate(data, project_file.parent)
    valid = not report.errors and not (args.strict and report.warnings)
    print(
        json.dumps(
            {
                "valid": valid,
                "project_file": str(project_file),
                "errors": report.errors,
                "warnings": report.warnings,
                "counts": project_counts(data),
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0 if valid else 2


if __name__ == "__main__":
    raise SystemExit(main())
