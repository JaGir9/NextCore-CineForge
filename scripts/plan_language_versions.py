#!/usr/bin/env python3
"""Plan multi-language voice versions for NextCore CineForge.

Input JSON describes the cast mode, speaking characters, and requested
language versions. Each language is validated against the Muse
voice-over registry recorded on 2026-12-17 (25 languages). Supported
versions receive a dialect default, writing direction, subtitle rule,
version folder, and one Voice Bible entry per language x character.
Unsupported languages are never silently replaced: they return WARN
with explicit alternative routes. Structurally invalid plans return
FAIL.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REGISTRY_DATE = "2026-12-17"

# code -> (Indonesian name, English name, default locale/dialect,
#          direction, subtitle characters per line)
REGISTRY: dict[str, dict[str, Any]] = {
    "ar": {"name_id": "Arab", "name_en": "Arabic", "locale": "ar-MSA (Arab standar/modern)", "direction": "rtl", "subtitle_chars": 38},
    "bn": {"name_id": "Bengali", "name_en": "Bengali", "locale": "bn (standar)", "direction": "ltr", "subtitle_chars": 42},
    "zh": {"name_id": "Chinese/Mandarin", "name_en": "Chinese (Mandarin)", "locale": "zh (Mandarin)", "direction": "ltr", "subtitle_chars": 18},
    "nl": {"name_id": "Belanda", "name_en": "Dutch", "locale": "nl (standar)", "direction": "ltr", "subtitle_chars": 42},
    "en": {"name_id": "Inggris", "name_en": "English", "locale": "en-US (Amerika)", "direction": "ltr", "subtitle_chars": 42},
    "fr": {"name_id": "Prancis", "name_en": "French", "locale": "fr (standar)", "direction": "ltr", "subtitle_chars": 42},
    "de": {"name_id": "Jerman", "name_en": "German", "locale": "de (standar)", "direction": "ltr", "subtitle_chars": 42},
    "he": {"name_id": "Ibrani", "name_en": "Hebrew", "locale": "he (standar)", "direction": "rtl", "subtitle_chars": 38},
    "hi": {"name_id": "Hindi", "name_en": "Hindi", "locale": "hi (standar)", "direction": "ltr", "subtitle_chars": 42},
    "id": {"name_id": "Indonesia", "name_en": "Indonesian", "locale": "id (Indonesia baku hangat)", "direction": "ltr", "subtitle_chars": 42},
    "it": {"name_id": "Italia", "name_en": "Italian", "locale": "it (standar)", "direction": "ltr", "subtitle_chars": 42},
    "ja": {"name_id": "Jepang", "name_en": "Japanese", "locale": "ja (standar sopan-natural)", "direction": "ltr", "subtitle_chars": 18},
    "kn": {"name_id": "Kannada", "name_en": "Kannada", "locale": "kn (standar)", "direction": "ltr", "subtitle_chars": 42},
    "ko": {"name_id": "Korea", "name_en": "Korean", "locale": "ko (standar sopan-natural)", "direction": "ltr", "subtitle_chars": 18},
    "ms": {"name_id": "Melayu", "name_en": "Malay", "locale": "ms (standar)", "direction": "ltr", "subtitle_chars": 42},
    "mr": {"name_id": "Marathi", "name_en": "Marathi", "locale": "mr (standar)", "direction": "ltr", "subtitle_chars": 42},
    "pl": {"name_id": "Polandia", "name_en": "Polish", "locale": "pl (standar)", "direction": "ltr", "subtitle_chars": 42},
    "pt": {"name_id": "Portugis", "name_en": "Portuguese", "locale": "pt-BR (Brasil)", "direction": "ltr", "subtitle_chars": 42},
    "es": {"name_id": "Spanyol", "name_en": "Spanish", "locale": "es (Amerika Latin netral)", "direction": "ltr", "subtitle_chars": 42},
    "tl": {"name_id": "Tagalog", "name_en": "Tagalog", "locale": "tl (standar)", "direction": "ltr", "subtitle_chars": 42},
    "ta": {"name_id": "Tamil", "name_en": "Tamil", "locale": "ta (standar)", "direction": "ltr", "subtitle_chars": 42},
    "te": {"name_id": "Telugu", "name_en": "Telugu", "locale": "te (standar)", "direction": "ltr", "subtitle_chars": 42},
    "th": {"name_id": "Thai", "name_en": "Thai", "locale": "th (standar)", "direction": "ltr", "subtitle_chars": 35},
    "tr": {"name_id": "Turki", "name_en": "Turkish", "locale": "tr (standar)", "direction": "ltr", "subtitle_chars": 42},
    "vi": {"name_id": "Vietnam", "name_en": "Vietnamese", "locale": "vi (standar)", "direction": "ltr", "subtitle_chars": 42},
}

ALIASES: dict[str, str] = {
    "arab": "ar", "arabic": "ar", "ar": "ar",
    "bengali": "bn", "bn": "bn", "bangla": "bn",
    "china": "zh", "chinese": "zh", "mandarin": "zh", "tiongkok": "zh", "zh": "zh",
    "belanda": "nl", "dutch": "nl", "nl": "nl",
    "inggris": "en", "english": "en", "en": "en",
    "prancis": "fr", "perancis": "fr", "french": "fr", "fr": "fr",
    "jerman": "de", "german": "de", "de": "de",
    "ibrani": "he", "hebrew": "he", "he": "he",
    "hindi": "hi", "hi": "hi",
    "indonesia": "id", "indonesian": "id", "id": "id",
    "italia": "it", "italian": "it", "it": "it",
    "jepang": "ja", "japanese": "ja", "ja": "ja",
    "kannada": "kn", "kn": "kn",
    "korea": "ko", "korean": "ko", "ko": "ko",
    "melayu": "ms", "malay": "ms", "ms": "ms",
    "marathi": "mr", "mr": "mr",
    "polandia": "pl", "polish": "pl", "pl": "pl",
    "portugis": "pt", "portuguese": "pt", "pt": "pt",
    "spanyol": "es", "spanish": "es", "es": "es",
    "tagalog": "tl", "tl": "tl",
    "tamil": "ta", "ta": "ta",
    "telugu": "te", "te": "te",
    "thai": "th", "th": "th",
    "turki": "tr", "turkish": "tr", "tr": "tr",
    "vietnam": "vi", "vietnamese": "vi", "vi": "vi",
}

# Known languages without Muse voice-over support at the registry date.
# They must be reported, never silently replaced by another language.
UNSUPPORTED_KNOWN: dict[str, str] = {
    "rusia": "Rusia", "russian": "Rusia", "ru": "Rusia",
    "urdu": "Urdu", "ur": "Urdu",
    "persia": "Persia/Farsi", "persian": "Persia/Farsi",
    "farsi": "Persia/Farsi", "fa": "Persia/Farsi",
    "ukraina": "Ukraina", "ukrainian": "Ukraina", "uk": "Ukraina",
    "punjabi": "Punjabi", "pa": "Punjabi",
    "rumania": "Rumania", "romanian": "Rumania", "ro": "Rumania",
    "swahili": "Swahili", "sw": "Swahili",
    "kantor": "Kanton", "kanton": "Kanton", "cantonese": "Kanton",
    "yue": "Kanton",
}

CAST_MODES = {
    "solo": "solo satu karakter",
    "narrator_only": "narator saja",
    "narrator_plus_character": "narator + karakter",
    "ensemble": "ensemble banyak karakter",
}

PERFORMANCE_MODES = {"dialogue", "singing", "mixed"}

UNSUPPORTED_ALTERNATIVES = [
    "subtitle bahasa target dengan voice-over bahasa lain pilihan pengguna",
    "rekaman suara manusia",
    "layanan TTS eksternal yang mendukung bahasa itu (izin, lisensi, dan biaya dinyatakan dulu)",
    "menunggu dukungan backend suara",
]


def normalize(value: Any) -> str:
    text = str(value or "").strip().lower()
    text = re.sub(r"[^a-z0-9]+", " ", text).strip()
    return text


def slug(value: str) -> str:
    text = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    return text or "speaker"


def load_input(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    return data


def resolve_language(raw: Any) -> tuple[str | None, str, bool]:
    """Return (registry code or None, display name, known-unsupported)."""
    key = normalize(raw)
    # Accept locale forms such as en-US, pt-BR, ar-EG.
    base = key.split(" ")[0] if key else ""
    if key in ALIASES:
        code = ALIASES[key]
        return code, REGISTRY[code]["name_id"], False
    if base in ALIASES and len(base) == 2:
        code = ALIASES[base]
        return code, REGISTRY[code]["name_id"], False
    if key in UNSUPPORTED_KNOWN:
        return None, UNSUPPORTED_KNOWN[key], True
    if base in UNSUPPORTED_KNOWN:
        return None, UNSUPPORTED_KNOWN[base], True
    return None, str(raw or "").strip(), False


def subtitle_rule(code: str, entry: dict[str, Any]) -> str:
    if entry["direction"] == "rtl":
        return (
            "kanan-ke-kiri (RTL), font mendukung aksara, "
            f"maksimal sekitar {entry['subtitle_chars']} karakter per baris"
        )
    if code in {"ja", "zh", "ko"}:
        return (
            "potong per frasa makna (CJK), "
            f"maksimal sekitar {entry['subtitle_chars']} karakter per baris"
        )
    return f"kiri-ke-kanan, maksimal sekitar {entry['subtitle_chars']} karakter per baris"


def plan(data: dict[str, Any]) -> dict[str, Any]:
    warnings: list[str] = []
    failures: list[str] = []

    cast_mode = normalize(data.get("cast_mode") or "narrator_plus_character").replace(" ", "_")
    if cast_mode not in CAST_MODES:
        failures.append(
            f"cast_mode tidak dikenal: {data.get('cast_mode')!r}; "
            f"pilih salah satu dari {', '.join(sorted(CAST_MODES))}"
        )
    performance_mode = normalize(data.get("performance_mode") or "dialogue").replace(" ", "_")
    if performance_mode not in PERFORMANCE_MODES:
        failures.append(
            f"performance_mode tidak dikenal: {data.get('performance_mode')!r}; "
            "pilih dialogue, singing, atau mixed"
        )

    characters_raw = data.get("characters")
    characters: list[dict[str, Any]] = []
    if not isinstance(characters_raw, list) or not characters_raw:
        failures.append("characters wajib berisi minimal satu pembicara")
    else:
        seen_ids: set[str] = set()
        for index, raw in enumerate(characters_raw, start=1):
            if not isinstance(raw, dict):
                failures.append(f"characters[{index}] bukan objek")
                continue
            char_id = str(raw.get("id") or "").strip()
            if not char_id:
                failures.append(f"characters[{index}] tidak mempunyai id")
                continue
            if char_id in seen_ids:
                failures.append(f"id karakter duplikat: {char_id}")
                continue
            seen_ids.add(char_id)
            characters.append(
                {
                    "id": char_id,
                    "role": str(raw.get("role") or "").strip(),
                    "voice_identity": str(raw.get("voice_identity") or "").strip(),
                    "character_type": str(raw.get("character_type") or "adult").strip(),
                }
            )
            if not characters[-1]["voice_identity"]:
                warnings.append(
                    f"{char_id} belum mempunyai voice_identity; kunci kesan usia, "
                    "warna suara, tempo, dan kebiasaan bicara di Voice Bible"
                )
    if cast_mode == "solo" and len(characters) > 1:
        warnings.append("cast_mode solo tetapi characters lebih dari satu; periksa mode pemeran")
    if cast_mode == "ensemble" and len(characters) < 2:
        warnings.append("cast_mode ensemble tetapi characters kurang dari dua")

    versions_raw = data.get("versions")
    if versions_raw is None and isinstance(data.get("languages"), list):
        versions_raw = [{"language": item} for item in data["languages"]]
    if not isinstance(versions_raw, list) or not versions_raw:
        failures.append("versions wajib berisi minimal satu bahasa target")
        versions_raw = []

    versions: list[dict[str, Any]] = []
    seen_codes: set[str] = set()
    for index, raw in enumerate(versions_raw, start=1):
        if isinstance(raw, str):
            raw = {"language": raw}
        if not isinstance(raw, dict):
            failures.append(f"versions[{index}] bukan objek")
            continue
        requested = raw.get("language") or raw.get("code") or ""
        if not str(requested).strip():
            failures.append(f"versions[{index}] tidak mempunyai language")
            continue
        code, display_name, known_unsupported = resolve_language(requested)
        audience = str(raw.get("audience") or "").strip()
        dialect_override = str(raw.get("dialect") or "").strip()

        if code is None:
            label = display_name or str(requested)
            if known_unsupported:
                reason = (
                    f"{label} belum didukung voice-over Muse per registry "
                    f"{REGISTRY_DATE}; jangan diganti diam-diam"
                )
            else:
                reason = (
                    f"{label} tidak ada di registry voice-over Muse per "
                    f"{REGISTRY_DATE}; cek ulang dukungan backend saat produksi"
                )
            warnings.append(reason)
            versions.append(
                {
                    "requested_language": str(requested),
                    "language": label,
                    "code": None,
                    "supported": False,
                    "status": "WARN",
                    "audience": audience or None,
                    "reason": reason,
                    "alternatives": list(UNSUPPORTED_ALTERNATIVES),
                    "voice_bible": [],
                }
            )
            continue

        if code in seen_codes:
            failures.append(f"versi bahasa duplikat: {REGISTRY[code]['name_id']} ({code})")
            continue
        seen_codes.add(code)
        entry = REGISTRY[code]
        voice_bible = [
            {
                "character_id": char["id"],
                "role": char["role"] or None,
                "character_type": char["character_type"],
                "voice_identity": char["voice_identity"] or None,
                "voice_id": f"{slug(char['id'])}-{code}-v1",
            }
            for char in characters
        ]
        steps = [
            "lokalisasi naskah seperti penutur asli, bukan kata per kata",
            "kunci Voice Bible per bahasa x karakter dan kamus pengucapan",
            "pilot baris tersulit lulus QC native-like",
            "voice-over per karakter per baris sebelum video (Audio-First)",
            "timing, subtitle, teks layar, dan metadata dihitung untuk versi ini",
            "ContentGuard versi bahasa dan sidik jari tercatat",
        ]
        if performance_mode in {"singing", "mixed"}:
            steps.insert(1, "kunci musik dan lirik yang dapat dinyanyikan sebelum visual")
        versions.append(
            {
                "requested_language": str(requested),
                "language": entry["name_id"],
                "language_en": entry["name_en"],
                "code": code,
                "supported": True,
                "status": "PASS",
                "audience": audience or None,
                "locale": dialect_override or entry["locale"],
                "direction": entry["direction"],
                "subtitle_rule": subtitle_rule(code, entry),
                "folder": f"{code}/",
                "voice_bible": voice_bible,
                "steps": steps,
            }
        )

    if versions and not any(item["supported"] for item in versions):
        warnings.append(
            "tidak ada versi bahasa yang didukung voice-over Muse; "
            "pilih jalur alternatif sebelum produksi"
        )

    status = "FAIL" if failures else "WARN" if warnings else "PASS"
    return {
        "title": data.get("title"),
        "status": status,
        "registry_date": REGISTRY_DATE,
        "registry_language_count": len(REGISTRY),
        "source_language": data.get("source_language"),
        "cast_mode": cast_mode,
        "cast_mode_label": CAST_MODES.get(cast_mode),
        "performance_mode": performance_mode,
        "characters": characters,
        "versions": versions,
        "supported_versions": [item["code"] for item in versions if item["supported"]],
        "unsupported_versions": [
            item["language"] for item in versions if not item["supported"]
        ],
        "warnings": warnings,
        "failures": failures,
        "next_steps": [
            "Cek ulang registry dukungan suara backend saat produksi.",
            "Isi brief versi bahasa dan kamus pengucapan untuk setiap versi didukung.",
            "Pilot baris tersulit setiap bahasa sebelum produksi penuh.",
            "Suara datar/robotik pada emosi penting adalah blocker; buat ulang per baris.",
        ],
    }


def markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Rencana Versi Bahasa — Multi-Bahasa Natural Otomatis",
        "",
        f"- Judul: **{report.get('title') or '-'}**",
        f"- Status: **{report['status']}**",
        f"- Registry: **{report['registry_language_count']} bahasa voice-over Muse "
        f"per {report['registry_date']}** (cek ulang saat produksi)",
        f"- Mode pemeran: **{report.get('cast_mode_label') or report['cast_mode']}**",
        f"- Mode performa: **{report['performance_mode']}**",
        "",
        "## Versi bahasa",
        "",
        "| Bahasa | Kode | Status | Dialek/aksen | Arah | Folder |",
        "|---|---|---|---|---|---|",
    ]
    for item in report["versions"]:
        lines.append(
            "| {language} | {code} | {status} | {locale} | {direction} | {folder} |".format(
                language=item["language"],
                code=item["code"] or "-",
                status=item["status"],
                locale=item.get("locale") or "-",
                direction=item.get("direction") or "-",
                folder=item.get("folder") or "-",
            )
        )
    for item in report["versions"]:
        lines.extend(["", f"### {item['language']} — {item['status']}"])
        if item["supported"]:
            lines.append(f"- Subtitle: {item['subtitle_rule']}")
            lines.append("- Voice Bible per bahasa x karakter:")
            for voice in item["voice_bible"]:
                lines.append(
                    f"  - {voice['character_id']}: `{voice['voice_id']}`"
                    + (f" — {voice['voice_identity']}" if voice["voice_identity"] else "")
                )
            lines.append("- Langkah:")
            for step in item["steps"]:
                lines.append(f"  - {step}")
        else:
            lines.append(f"- Alasan: {item['reason']}")
            lines.append("- Jalur alternatif (pilih bersama pengguna, jangan ganti diam-diam):")
            for alternative in item["alternatives"]:
                lines.append(f"  - {alternative}")
    if report["warnings"]:
        lines.extend(["", "## Peringatan"])
        lines.extend(f"- {item}" for item in report["warnings"])
    if report["failures"]:
        lines.extend(["", "## Kegagalan"])
        lines.extend(f"- {item}" for item in report["failures"])
    lines.extend(["", "## Langkah berikutnya"])
    lines.extend(f"- {item}" for item in report["next_steps"])
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Plan NextCore CineForge multi-language voice versions."
    )
    parser.add_argument("input", type=Path, help="input JSON plan")
    parser.add_argument(
        "--format", choices=("json", "markdown"), default="json",
        help="output format (default: json)",
    )
    parser.add_argument("--output", type=Path, help="write report to this file")
    args = parser.parse_args(argv)

    try:
        report = plan(load_input(args.input))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read plan input: {exc}", file=sys.stderr)
        return 2

    text = (
        markdown(report)
        if args.format == "markdown"
        else json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    )
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 1 if report["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
