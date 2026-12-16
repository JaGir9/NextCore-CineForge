#!/usr/bin/env python3
"""Compute a weighted CineForge QC score with blocker override."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


DEFAULT_WEIGHTS = {
    "identity": 25.0,
    "action": 20.0,
    "motion": 15.0,
    "continuity": 20.0,
    "look": 10.0,
    "audio": 10.0,
}


def load_input(path_value: str | None) -> dict:
    if path_value and path_value != "-":
        path = Path(path_value).expanduser().resolve()
        if not path.is_file():
            raise RuntimeError(f"score input not found: {path}")
        text = path.read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"invalid JSON input: {exc}") from exc
    if not isinstance(data, dict):
        raise RuntimeError("score input root must be a JSON object")
    return data


def normalize_criteria(data: dict) -> list[dict]:
    scale = data.get("scale", 5)
    if scale not in (5, 100):
        raise RuntimeError("scale must be 5 or 100")
    criteria: list[dict] = []

    raw_criteria = data.get("criteria")
    raw_scores = data.get("scores")
    if raw_criteria is not None:
        if not isinstance(raw_criteria, list) or not raw_criteria:
            raise RuntimeError("criteria must be a non-empty array")
        for index, item in enumerate(raw_criteria):
            if not isinstance(item, dict):
                raise RuntimeError(f"criteria[{index}] must be an object")
            name = item.get("id") or item.get("name")
            if not isinstance(name, str) or not name.strip():
                raise RuntimeError(f"criteria[{index}] needs an id or name")
            criteria.append(
                {
                    "id": name,
                    "score": item.get("score"),
                    "weight": item.get("weight", DEFAULT_WEIGHTS.get(name)),
                }
            )
    elif isinstance(raw_scores, dict) and raw_scores:
        weights = data.get("weights") or {}
        if not isinstance(weights, dict):
            raise RuntimeError("weights must be an object")
        for name, score in raw_scores.items():
            criteria.append(
                {
                    "id": name,
                    "score": score,
                    "weight": weights.get(name, DEFAULT_WEIGHTS.get(name)),
                }
            )
    else:
        raise RuntimeError("input needs either a criteria array or a scores object")

    seen: set[str] = set()
    normalized = []
    for item in criteria:
        name = item["id"]
        if name in seen:
            raise RuntimeError(f"duplicate criterion: {name}")
        seen.add(name)
        score, weight = item["score"], item["weight"]
        if not isinstance(score, (int, float)) or isinstance(score, bool):
            raise RuntimeError(f"criterion {name}: score must be a number")
        if not isinstance(weight, (int, float)) or isinstance(weight, bool) or weight <= 0:
            raise RuntimeError(f"criterion {name}: weight must be positive")
        if score < 0 or score > scale:
            raise RuntimeError(f"criterion {name}: score must be between 0 and {scale}")
        normalized.append(
            {
                "id": name,
                "score": float(score),
                "scale": scale,
                "weight": float(weight),
                "weighted_points": float(score) / scale * float(weight),
            }
        )
    return normalized


def score(data: dict, pass_score: float, repair_score: float) -> dict:
    criteria = normalize_criteria(data)
    total_weight = sum(item["weight"] for item in criteria)
    weighted = sum(item["weighted_points"] for item in criteria) / total_weight * 100.0

    blockers = data.get("blockers") or []
    if not isinstance(blockers, list) or any(
        not isinstance(item, str) or not item.strip() for item in blockers
    ):
        raise RuntimeError("blockers must be an array of non-empty strings")

    if blockers:
        verdict = "regenerate"
        reason = "Blocker present; blocker override requires regeneration"
    elif weighted >= pass_score:
        verdict = "pass"
        reason = f"Score is at least {pass_score:g}"
    elif weighted >= repair_score:
        verdict = "repair"
        reason = f"Score is at least {repair_score:g} but below {pass_score:g}"
    else:
        verdict = "regenerate"
        reason = f"Score is below {repair_score:g}"

    return {
        "score": round(weighted, 2),
        "verdict": verdict,
        "reason": reason,
        "blockers": blockers,
        "criteria": criteria,
        "thresholds": {"pass": pass_score, "repair": repair_score},
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Score QC criteria from JSON. Example scores input: "
            '{"scores":{"identity":5,"action":4},"blockers":[]}'
        )
    )
    parser.add_argument("input", nargs="?", help="JSON file, or '-' / omitted for stdin")
    parser.add_argument("--pass-score", type=float, default=85.0)
    parser.add_argument("--repair-score", type=float, default=70.0)
    parser.add_argument(
        "--fail-exit",
        action="store_true",
        help="Exit 3 when verdict is regenerate",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if not 0 <= args.repair_score <= args.pass_score <= 100:
        print("error: thresholds must satisfy 0 <= repair <= pass <= 100", file=sys.stderr)
        return 2
    try:
        result = score(load_input(args.input), args.pass_score, args.repair_score)
    except (OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 3 if args.fail_exit and result["verdict"] == "regenerate" else 0


if __name__ == "__main__":
    raise SystemExit(main())
