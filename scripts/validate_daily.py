#!/usr/bin/env python3
"""Validate one daily English lesson page and its data links.

This project is a static site, so the validator uses only Python stdlib and
checks files as committed on disk. It intentionally avoids browser-only checks.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

from generate_matrix_audio import combinations
from oxford import Oxford, START as OXFORD_START_DATE


REQUIRED_CARD_TITLES = [
    "Ability Focus",
    "Article",
    "New Words",
    "Key Phrases",
    "Quiz",
    "Active Recall Quiz",
    "Speaking Bridge",
    "Context Recall",
    "Learning Tips",
    "Daily Feedback",
    "Review Words",
]

REQUIRED_SCRIPT_SUFFIXES = [
    "assets/srs.js",
    "assets/sentence-srs.js",
    "assets/feedback.js",
]

MISSION_MODE_START_DATE = "2026-07-15"
THREE_MINUTE_AUDIO_START_DATE = "2026-08-04"
TWO_MINUTE_AUDIO_START_DATE = "2026-08-05"
THREE_VOICE_START_DATE = "2026-08-25"
NATURAL_SPEECH_START_DATE = "2026-09-11"
MIN_DIALOGUE_RATIO = 0.60
MIN_CONTRACTION_RATIO = 0.15
MAX_NARRATOR_RUN = 3
THREE_MINUTE_AUDIO_MIN_SECONDS = 165
THREE_MINUTE_AUDIO_MAX_SECONDS = 195
TWO_MINUTE_AUDIO_MIN_SECONDS = 105
TWO_MINUTE_AUDIO_MAX_SECONDS = 150

MPEG1_LAYER3_BITRATES_KBPS = [
    0,
    32,
    40,
    48,
    56,
    64,
    80,
    96,
    112,
    128,
    160,
    192,
    224,
    256,
    320,
    0,
]
MPEG2_LAYER3_BITRATES_KBPS = [
    0,
    8,
    16,
    24,
    32,
    40,
    48,
    56,
    64,
    80,
    96,
    112,
    128,
    144,
    160,
    0,
]
MPEG_SAMPLE_RATES = {
    3: [44100, 48000, 32000],
    2: [22050, 24000, 16000],
    0: [11025, 12000, 8000],
}

ALLOWED_ABILITIES = {
    "travelSpeaking",
    "publicEnglish",
    "onlineReading",
    "dailyResponse",
}


@dataclass
class ParsedDailyPage:
    analyses: dict[str, dict[str, list[str]]] = field(default_factory=dict)
    pattern_ids: list[str] = field(default_factory=list)
    matrix_css: bool = False
    matrix_mounts: int = 0
    title_text: str = ""
    card_titles: list[str] = field(default_factory=list)
    sentence_indices: list[int] = field(default_factory=list)
    sentence_speakers: list[str] = field(default_factory=list)
    sentence_texts: list[str] = field(default_factory=list)
    vocab_words: list[str] = field(default_factory=list)
    bridge_words: list[str] = field(default_factory=list)
    context_ids: list[str] = field(default_factory=list)
    context_rate_ratings: list[str] = field(default_factory=list)
    rq_items: int = 0
    roleplay_turns: int = 0
    script_srcs: list[str] = field(default_factory=list)
    voice_map: str = ""
    audio_provider: str = "edge"
    core_ids: list[str] = field(default_factory=list)


class DailyHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.page = ParsedDailyPage()
        self.note_id = ""
        self._stack: list[dict[str, Any]] = []

    @staticmethod
    def _classes(attrs: dict[str, str]) -> set[str]:
        return set(attrs.get("class", "").split())

    def handle_starttag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        attrs = {key: value or "" for key, value in attrs_list}
        classes = self._classes(attrs)
        capture = None

        if tag == "script" and attrs.get("src"):
            self.page.script_srcs.append(attrs["src"])

        if tag == "meta" and attrs.get("name") == "voice-map":
            self.page.voice_map = attrs.get("content", "").strip()
        if tag == "meta" and attrs.get("name") == "audio-provider":
            self.page.audio_provider = attrs.get("content", "").strip()

        if attrs.get("id") == "core-drill" and attrs.get("data-core-ids"):
            self.page.core_ids = [
                part.strip() for part in attrs["data-core-ids"].split(",") if part.strip()
            ]

        if "sent" in classes and attrs.get("data-idx"):
            try:
                self.page.sentence_indices.append(int(attrs["data-idx"]))
            except ValueError:
                self.page.sentence_indices.append(-1)
            self.page.sentence_speakers.append(attrs.get("data-speaker", "").strip())

        if "vocab-word" in classes and attrs.get("data-word"):
            self.page.vocab_words.append(attrs["data-word"].strip().lower())

        if "context-item" in classes and attrs.get("data-sentence-id"):
            self.page.context_ids.append(attrs["data-sentence-id"].strip())

        if "context-rate-btn" in classes and attrs.get("data-rating"):
            self.page.context_rate_ratings.append(attrs["data-rating"].strip())

        if "rq-item" in classes:
            self.page.rq_items += 1

        if "roleplay-turn" in classes:
            self.page.roleplay_turns += 1

        if attrs.get("id") == "matrix":
            self.page.pattern_ids.extend(attrs.get("data-patterns", "").split(","))
        if attrs.get("id") == "mx-practice":
            self.page.matrix_mounts += 1
        if tag == "link" and attrs.get("href") == "../../assets/matrix.css":
            self.page.matrix_css = True
        if "sentence-note" in classes:
            self.note_id = attrs.get("id", "")
        if "mx-analysis" in classes:
            self.page.analyses[self.note_id] = {}
        if "mx-part" in classes:
            capture = "mx-part"
        elif self._stack and self._stack[-1]["capture"] == "mx-part" and tag in ("b", "small"):
            capture = "parts" if tag == "b" else "labels"
        elif classes & {"mx-rule", "mx-example"}:
            capture = next(iter(classes & {"mx-rule", "mx-example"}))
        elif "card-title" in classes:
            capture = "card-title"
        elif "bridge-word" in classes:
            capture = "bridge-word"
        elif "sent" in classes:
            capture = "sentence"
        elif tag == "h1":
            capture = "h1"

        self._stack.append({"tag": tag, "capture": capture, "text": []})

    def handle_endtag(self, tag: str) -> None:
        if not self._stack:
            return

        node = self._stack.pop()
        text = " ".join("".join(node["text"]).split())
        if node["capture"] in ("parts", "labels", "mx-rule", "mx-example") and text:
            self.page.analyses.get(self.note_id, {}).setdefault(node["capture"], []).append(text)
        elif node["capture"] == "card-title" and text:
            self.page.card_titles.append(text)
        elif node["capture"] == "bridge-word" and text:
            self.page.bridge_words.append(text.strip().lower())
        elif node["capture"] == "sentence" and text:
            self.page.sentence_texts.append(text)
        elif node["capture"] == "h1" and text:
            self.page.title_text = text

        if self._stack and text:
            self._stack[-1]["text"].append(text)

    def handle_data(self, data: str) -> None:
        if self._stack:
            self._stack[-1]["text"].append(data)


class Validation:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.passed: list[str] = []

    def check(self, condition: bool, ok: str, fail: str) -> None:
        if condition:
            self.passed.append(ok)
        else:
            self.errors.append(fail)

    def warn(self, condition: bool, message: str) -> None:
        if not condition:
            self.warnings.append(message)


def load_json(path: Path, validation: Validation) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        validation.errors.append(f"missing JSON file: {path}")
    except json.JSONDecodeError as exc:
        validation.errors.append(f"invalid JSON in {path}: {exc}")
    return None


def parse_daily_page(path: Path) -> ParsedDailyPage:
    parser = DailyHTMLParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.page


def ymd_plus_one(ymd: str) -> str:
    return (datetime.strptime(ymd, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")


def normalize_title(title: str) -> str:
    return re.sub(r"\s+", " ", title).strip()


def parse_layer3_frame_header(header: int) -> tuple[int, int, int] | None:
    """Return frame length, samples per frame, and sample rate."""
    if header & 0xFFE00000 != 0xFFE00000:
        return None

    version_id = (header >> 19) & 0b11
    layer_id = (header >> 17) & 0b11
    bitrate_index = (header >> 12) & 0b1111
    sample_rate_index = (header >> 10) & 0b11
    padding = (header >> 9) & 0b1

    if version_id == 1 or layer_id != 1 or sample_rate_index == 3:
        return None

    bitrates = MPEG1_LAYER3_BITRATES_KBPS if version_id == 3 else MPEG2_LAYER3_BITRATES_KBPS
    bitrate_kbps = bitrates[bitrate_index]
    if bitrate_kbps == 0:
        return None

    sample_rate = MPEG_SAMPLE_RATES[version_id][sample_rate_index]
    samples_per_frame = 1152 if version_id == 3 else 576
    coefficient = 144 if version_id == 3 else 72
    frame_length = (coefficient * bitrate_kbps * 1000) // sample_rate + padding
    return frame_length, samples_per_frame, sample_rate


def mp3_duration_seconds(path: Path) -> float | None:
    """Read MPEG Layer III frames and return their total playback duration."""
    data = path.read_bytes()
    if len(data) < 4:
        return None

    start = 0
    if data.startswith(b"ID3") and len(data) >= 10:
        tag_size = 0
        for byte in data[6:10]:
            tag_size = (tag_size << 7) | (byte & 0x7F)
        footer_size = 10 if data[5] & 0x10 else 0
        start = 10 + tag_size + footer_size

    first_frame = None
    scan_end = min(len(data) - 3, start + 65536)
    for offset in range(start, scan_end):
        header = int.from_bytes(data[offset : offset + 4], "big")
        if parse_layer3_frame_header(header):
            first_frame = offset
            break
    if first_frame is None:
        return None

    total_seconds = 0.0
    frame_count = 0
    offset = first_frame
    while offset + 4 <= len(data):
        header = int.from_bytes(data[offset : offset + 4], "big")
        frame = parse_layer3_frame_header(header)
        if frame is None:
            break
        frame_length, samples_per_frame, sample_rate = frame
        if offset + frame_length > len(data):
            break
        total_seconds += samples_per_frame / sample_rate
        frame_count += 1
        offset += frame_length

    return total_seconds if frame_count else None


def validate_required_sections(page: ParsedDailyPage, date: str, validation: Validation) -> None:
    joined_titles = "\n".join(page.card_titles)
    required_titles = list(REQUIRED_CARD_TITLES)
    if date >= MISSION_MODE_START_DATE:
        required_titles.extend(["Mission", "Role-play"])
    if date >= NATURAL_SPEECH_START_DATE:
        required_titles.append("Survival Lines")

    for required in required_titles:
        validation.check(
            required in joined_titles,
            f"section present: {required}",
            f"missing required section/card title: {required}",
        )


def validate_matrix(root: Path, date: str, page: ParsedDailyPage, validation: Validation) -> None:
    if date < "2026-12-28":
        return
    ids = page.pattern_ids
    validation.check(len(ids) == len(set(ids)) == 2 and all(ids),
                     "two different focus patterns", "expected two different data-patterns")
    validation.check(page.matrix_mounts == 1 and page.matrix_css and
                     any(src.split("?", 1)[0] == "../../assets/matrix.js" for src in page.script_srcs) and
                     all((root / "assets" / f"matrix.{ext}").is_file() for ext in ("js", "css")),
                     "matrix resources linked", "missing matrix resources or mount")
    errors = []
    for i, text in enumerate(page.sentence_texts, 1):
        note = page.analyses.get(f"sentence-note-{i}", {})
        if (" ".join(note.get("parts", [])) != text.removeprefix("🔊").strip()
                or not note.get("mx-rule") or not note.get("mx-example")
                or len(note.get("parts", [])) != len(note.get("labels", []))):
            errors.append(i)
    validation.check(not errors and len(page.analyses) == len(page.sentence_texts),
                     "all breakdowns match Article", f"invalid sentence breakdowns: {errors}")
    data = load_json(root / "vocabulary/patterns.json", validation)
    if not data:
        validation.errors.append("empty pattern store")
        return
    seen = set()
    try:
        for item in data["items"]:
            pid = item["id"]
            cols = item["columns"]
            if (not pid or pid in seen or not item["title"] or item["end"] not in ("?", ".", "!")
                    or not isinstance(item["reviewCount"], int) or item["reviewCount"] < 0
                    or item["lastRating"] not in (None, "remembered", "hinted", "forgot")
                    or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", item["nextReview"])
                    or not item["firstSeen"] or "lastReviewedDate" not in item):
                raise ValueError(f"invalid or duplicate pattern: {pid}")
            seen.add(pid)
            if (len(cols) != 4 or sum(len(c) == 5 for c in cols) < 2
                    or any(len(c) not in (2, 5) or not c[0] or len({v[0] for v in c[1:]}) != len(c)-1
                           or any(len(v) != 2 or not all(v) for v in c[1:]) for c in cols)
                    or any(len(c)>2 and f"{{{i}}}" not in item["zh"] for i,c in enumerate(cols))
                    or re.search(r"[{}]", re.sub(r"\{[0-3]\}", "", item["zh"]))):
                raise ValueError(f"invalid matrix or translation: {pid}")
            if pid in ids:
                folder = root / "assets/matrix" / pid
                manifest = load_json(folder / "manifest.json", validation) or {}
                expected = dict(combinations(item))
                validation.check(manifest.get("files") == expected and
                                 all((folder / f).is_file() and (folder / f).stat().st_size > 0
                                     for f in expected),
                                 f"matrix recordings match {pid}", f"missing or stale matrix audio: {pid}")
        validation.check(set(ids) <= seen, "patterns registered", f"unknown patterns: {set(ids)-seen}")
    except (KeyError, IndexError, TypeError, ValueError) as exc:
        validation.errors.append(f"invalid patterns.json: {exc}")


def validate_scripts(root: Path, page: ParsedDailyPage, validation: Validation) -> None:
    for suffix in REQUIRED_SCRIPT_SUFFIXES:
        matched = [src for src in page.script_srcs if src.replace("../", "").endswith(suffix)]
        validation.check(
            bool(matched),
            f"script referenced: {suffix}",
            f"missing script reference ending with {suffix}",
        )
        validation.check(
            (root / suffix).exists(),
            f"script file exists: {suffix}",
            f"missing script file: {suffix}",
        )


def load_voice_roles(root: Path, validation: Validation) -> set[str] | None:
    """assets/voices.json 是角色/聲線的唯一事實來源。"""
    path = root / "assets" / "voices.json"
    if not path.exists():
        validation.errors.append("missing assets/voices.json (role/voice source of truth)")
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        validation.errors.append(f"assets/voices.json is not valid JSON: {exc}")
        return None
    roles = data.get("roles", {})
    if not roles:
        validation.errors.append("assets/voices.json declares no roles")
        return None
    voices = [cfg.get("voice") for cfg in roles.values()]
    validation.check(
        len(set(voices)) == len(voices) and all(voices),
        f"voice map declares {len(roles)} roles with distinct voices",
        f"assets/voices.json roles must each have a distinct voice; got {voices}",
    )
    return set(roles)


def validate_audio(day_dir: Path, date: str, page: ParsedDailyPage, validation: Validation) -> None:
    article = day_dir / "article.mp3"
    article_ready = article.exists() and article.stat().st_size > 0
    validation.check(
        article_ready,
        "article.mp3 exists and is non-empty",
        "missing or empty article.mp3",
    )
    if article_ready and date >= THREE_MINUTE_AUDIO_START_DATE:
        duration = mp3_duration_seconds(article)
        if duration is None:
            validation.errors.append("could not read article.mp3 duration from MPEG Layer III frames")
        else:
            if date >= TWO_MINUTE_AUDIO_START_DATE:
                minimum_seconds = TWO_MINUTE_AUDIO_MIN_SECONDS
                maximum_seconds = TWO_MINUTE_AUDIO_MAX_SECONDS
            else:
                minimum_seconds = THREE_MINUTE_AUDIO_MIN_SECONDS
                maximum_seconds = THREE_MINUTE_AUDIO_MAX_SECONDS
            validation.check(
                minimum_seconds <= duration <= maximum_seconds,
                f"article.mp3 duration is {duration:.1f} seconds",
                (
                    f"article.mp3 duration is {duration:.1f} seconds; expected "
                    f"{minimum_seconds}–{maximum_seconds} seconds"
                ),
            )

    indices = page.sentence_indices
    validation.check(bool(indices), "sentence spans exist", "no .sent data-idx sentence spans found")
    if not indices:
        return

    expected = list(range(1, max(indices) + 1))
    validation.check(
        indices == expected,
        f"sentence indices are continuous 1..{max(indices)}",
        f"sentence indices are not continuous: {indices[:10]}...",
    )
    if date >= TWO_MINUTE_AUDIO_START_DATE:
        root = day_dir.parents[1]
        allowed_speakers = {"narrator", "traveler", "staff"}
        if date >= NATURAL_SPEECH_START_DATE:
            # 角色以 assets/voices.json 為唯一事實來源，避免各 session 自行發明角色或聲線。
            allowed_speakers = load_voice_roles(root, validation) or allowed_speakers
        required_speakers = {"traveler", "staff"}
        if date >= THREE_VOICE_START_DATE:
            required_speakers.add("narrator")
        speakers = page.sentence_speakers
        validation.check(
            len(speakers) == len(indices) and all(speakers),
            "all sentence spans include speaker metadata",
            "one or more sentence spans are missing data-speaker metadata",
        )
        validation.check(
            set(speakers).issubset(allowed_speakers),
            "sentence speaker metadata values are valid",
            f"invalid sentence speakers: {sorted(set(speakers) - allowed_speakers)}",
        )
        validation.check(
            required_speakers.issubset(set(speakers)),
            "article uses all required speaker roles",
            f"article must use {sorted(required_speakers)} speaker roles; found {sorted(set(speakers))}",
        )
        role_prefixes = [
            text
            for text in page.sentence_texts
            if re.search(r"\b(?:Staff|Me):", text, flags=re.IGNORECASE)
        ]
        validation.check(
            not role_prefixes,
            "article dialogue does not display Staff:/Me: prefixes",
            f"article dialogue displays forbidden role prefixes: {role_prefixes[:3]}",
        )

    missing_audio = []
    empty_audio = []
    for idx in expected:
        path = day_dir / f"s{idx:02d}.mp3"
        if not path.exists():
            missing_audio.append(path.name)
        elif path.stat().st_size <= 0:
            empty_audio.append(path.name)
    validation.check(not missing_audio, "all sentence mp3 files exist", f"missing sentence audio files: {missing_audio}")
    validation.check(not empty_audio, "all sentence mp3 files are non-empty", f"empty sentence audio files: {empty_audio}")

    extra_audio = sorted(path.name for path in day_dir.glob("s*.mp3") if re.fullmatch(r"s\d+\.mp3", path.name))
    expected_names = [f"s{idx:02d}.mp3" for idx in expected]
    validation.check(
        extra_audio == expected_names,
        "sentence mp3 file set matches sentence indices",
        f"sentence mp3 set mismatch: expected {expected_names}, found {extra_audio}",
    )


# 縮寫只認不會與所有格混淆的形式，避免把 friend's 誤判為 friend is。
CONTRACTION_PATTERN = re.compile(
    r"(?:n't\b|'re\b|'ll\b|'ve\b|'m\b|'d\b"
    r"|\b(?:it|that|there|here|what|let|he|she|who|how)'s\b)",
    flags=re.IGNORECASE,
)


def validate_natural_speech(date: str, page: ParsedDailyPage, validation: Validation) -> None:
    """Article 必須像真人講話：對話比例、口語縮寫、旁白流水帳長度。"""
    if date < NATURAL_SPEECH_START_DATE:
        return

    speakers = page.sentence_speakers
    texts = page.sentence_texts
    if not speakers or not texts:
        return

    # 除了旁白，其餘角色（traveler / staff / companion…）都算說出口的對話。
    dialogue = sum(1 for speaker in speakers if speaker and speaker != "narrator")
    ratio = dialogue / len(speakers)
    validation.check(
        ratio >= MIN_DIALOGUE_RATIO,
        f"dialogue ratio is {ratio:.0%} ({dialogue}/{len(speakers)} sentences)",
        (
            f"dialogue ratio is {ratio:.0%} ({dialogue}/{len(speakers)}); "
            f"expected at least {MIN_DIALOGUE_RATIO:.0%} spoken lines"
        ),
    )

    with_contractions = [text for text in texts if CONTRACTION_PATTERN.search(text)]
    c_ratio = len(with_contractions) / len(texts)
    validation.check(
        c_ratio >= MIN_CONTRACTION_RATIO,
        f"contractions appear in {c_ratio:.0%} of sentences ({len(with_contractions)}/{len(texts)})",
        (
            f"only {c_ratio:.0%} of sentences use contractions ({len(with_contractions)}/{len(texts)}); "
            f"expected at least {MIN_CONTRACTION_RATIO:.0%} — write it's / can't / don't / there's"
        ),
    )

    longest_run = 0
    run = 0
    for speaker in speakers:
        run = run + 1 if speaker == "narrator" else 0
        longest_run = max(longest_run, run)
    validation.warn(
        longest_run <= MAX_NARRATOR_RUN,
        f"article has {longest_run} narrator sentences in a row; "
        f"keep runs to {MAX_NARRATOR_RUN} or fewer and let dialogue carry the information",
    )


def validate_voice_map(root: Path, date: str, page: ParsedDailyPage, validation: Validation) -> None:
    """頁面宣告的角色/聲線必須與 assets/voices.json 完全一致。"""
    if date < NATURAL_SPEECH_START_DATE:
        return

    path = root / "assets" / "voices.json"
    if not path.exists():
        return
    config = json.loads(path.read_text(encoding="utf-8"))
    declared = config.get("roles", {})
    providers = config.get("providers", {"edge": {"voiceField": "voice"}})
    if page.audio_provider not in providers:
        validation.errors.append(f"unknown audio-provider: {page.audio_provider}")
        return
    voice_field = providers[page.audio_provider]["voiceField"]
    provider_voices = [cfg.get(voice_field) for cfg in declared.values()]
    validation.check(
        all(provider_voices) and len(set(provider_voices)) == len(provider_voices),
        f"{page.audio_provider} has distinct configured role voices",
        f"{page.audio_provider} has missing or duplicate role voices",
    )

    validation.check(
        bool(page.voice_map),
        "page declares a voice-map meta tag",
        'missing <meta name="voice-map" content="role=voice;..."> in the page head',
    )
    if not page.voice_map:
        return

    used = {speaker for speaker in page.sentence_speakers if speaker}
    pairs: dict[str, str] = {}
    for chunk in page.voice_map.split(";"):
        chunk = chunk.strip()
        if not chunk:
            continue
        role, _, voice = chunk.partition("=")
        pairs[role.strip()] = voice.strip()

    missing = sorted(used - set(pairs))
    validation.check(
        not missing,
        f"voice-map covers every speaker used ({len(used)} roles)",
        f"voice-map does not declare the roles used in the article: {missing}",
    )

    mismatched = [
        f"{role}={voice} (expected {declared[role].get(voice_field)})"
        for role, voice in pairs.items()
        if role in declared and voice != declared[role].get(voice_field)
    ]
    validation.check(
        not mismatched,
        "voice-map matches assets/voices.json",
        f"voice-map disagrees with assets/voices.json: {mismatched}",
    )

    unknown = sorted(set(pairs) - set(declared))
    validation.check(
        not unknown,
        "voice-map declares no unknown roles",
        f"voice-map declares roles missing from assets/voices.json: {unknown}",
    )


def validate_core_phrases(root: Path, date: str, page: ParsedDailyPage, validation: Validation) -> None:
    """Survival Lines 的句子必須存在於 vocabulary/core-phrases.json，且當天已標記使用。"""
    if date < NATURAL_SPEECH_START_DATE:
        return

    validation.check(
        bool(page.core_ids),
        f"Survival Lines declares {len(page.core_ids)} core phrases",
        'Survival Lines block is missing data-core-ids on #core-drill',
    )
    if not page.core_ids:
        return

    validation.check(
        len(page.core_ids) == len(set(page.core_ids)),
        "Survival Lines phrases are unique",
        f"Survival Lines repeats a phrase: {page.core_ids}",
    )

    store = load_json(root / "vocabulary" / "core-phrases.json", validation)
    if not store:
        return
    by_id = {item.get("id"): item for item in store.get("items", [])}

    missing = [core_id for core_id in page.core_ids if core_id not in by_id]
    validation.check(
        not missing,
        "all Survival Lines phrases exist in core-phrases.json",
        f"core phrases missing from core-phrases.json: {missing}",
    )

    not_active = [
        core_id
        for core_id in page.core_ids
        if core_id in by_id and (by_id[core_id].get("activateOn") or "9999-12-31") > date
    ]
    validation.check(
        not not_active,
        "all Survival Lines phrases are already active",
        f"core phrases used before their activateOn date: {not_active}",
    )

    stale = [
        core_id
        for core_id in page.core_ids
        if core_id in by_id and by_id[core_id].get("lastUsedOn") != date
    ]
    validation.check(
        not stale,
        "core-phrases.json lastUsedOn is up to date",
        f"core phrases not marked as used on {date}: {stale}",
    )


def validate_context_sentences(root: Path, date: str, page: ParsedDailyPage, validation: Validation) -> None:
    context_ids = page.context_ids
    minimum_context_items = 8 if date >= MISSION_MODE_START_DATE else 6
    validation.check(
        len(context_ids) >= minimum_context_items,
        f"Context Recall has {len(context_ids)} items",
        f"Context Recall has fewer than {minimum_context_items} items",
    )
    validation.check(len(context_ids) == len(set(context_ids)), "Context Recall ids are unique", "Context Recall ids contain duplicates")

    allowed_ratings = {"remembered", "hinted", "forgot"}
    expected_rating_count = len(context_ids) * len(allowed_ratings)
    validation.check(
        len(page.context_rate_ratings) == expected_rating_count,
        "Context Recall has 3 rating buttons per item",
        f"Context Recall rating button count mismatch: expected {expected_rating_count}, found {len(page.context_rate_ratings)}",
    )
    validation.check(
        set(page.context_rate_ratings).issubset(allowed_ratings),
        "Context Recall ratings are valid",
        f"invalid Context Recall ratings: {sorted(set(page.context_rate_ratings) - allowed_ratings)}",
    )
    if date >= MISSION_MODE_START_DATE:
        validation.check(
            page.roleplay_turns >= 4,
            f"Role-play has {page.roleplay_turns} turns",
            "Role-play has fewer than 4 turns",
        )

    store = load_json(root / "vocabulary" / "sentences.json", validation)
    if not store:
        return

    items = store.get("items", [])
    by_id = {item.get("id"): item for item in items if isinstance(item, dict)}
    missing = [item_id for item_id in context_ids if item_id not in by_id]
    validation.check(not missing, "all Context Recall ids exist in sentences.json", f"missing sentences.json items: {missing}")

    for item_id in context_ids:
        item = by_id.get(item_id)
        if not item:
            continue
        validation.check(
            item.get("sourceDate") == date,
            f"sentence sourceDate ok: {item_id}",
            f"sentence {item_id} has sourceDate {item.get('sourceDate')}, expected {date}",
        )
        validation.check(
            bool(item.get("zhPrompt")) and bool(item.get("answer")),
            f"sentence prompt/answer ok: {item_id}",
            f"sentence {item_id} missing zhPrompt or answer",
        )
        validation.check(
            item.get("nextReview") == ymd_plus_one(date),
            f"sentence nextReview ok: {item_id}",
            f"sentence {item_id} nextReview should start at {ymd_plus_one(date)}, found {item.get('nextReview')}",
        )


def validate_ability_map(root: Path, date: str, page: ParsedDailyPage, validation: Validation) -> None:
    data = load_json(root / "ability_map.json", validation)
    if not data:
        return

    sessions = data.get("sessions", [])
    matches = [session for session in sessions if session.get("date") == date]
    validation.check(bool(matches), "ability_map session exists for date", f"ability_map.json missing session for {date}")
    validation.check(len(matches) <= 1, "ability_map session is not duplicated", f"ability_map.json has duplicate sessions for {date}")
    if not matches:
        return

    session = matches[0]
    abilities = set(session.get("primary", [])) | set(session.get("secondary", []))
    validation.check(
        abilities.issubset(ALLOWED_ABILITIES),
        "ability ids are valid",
        f"invalid ability ids: {sorted(abilities - ALLOWED_ABILITIES)}",
    )
    validation.check(bool(session.get("primary")), "ability primary list is non-empty", "ability session primary list is empty")
    validation.check(bool(session.get("evidence")), "ability evidence is non-empty", "ability session evidence is empty")
    validation.check(
        session.get("url") == f"daily/{date}/",
        "ability session URL matches daily path",
        f"ability session URL mismatch: {session.get('url')}",
    )
    validation.warn(
        normalize_title(session.get("title", "")) in normalize_title(page.title_text),
        f"ability session title does not match page h1: {session.get('title')} vs {page.title_text}",
    )


def validate_vocabulary(root: Path, date: str, page: ParsedDailyPage, validation: Validation) -> None:
    vocab_words = sorted(set(word for word in page.vocab_words if word))
    validation.check(len(vocab_words) == 3, "page uses exactly 3 unique new vocab words", f"expected 3 unique vocab words, found {vocab_words}")

    data = load_json(root / "vocabulary" / "learning.json", validation)
    if not data:
        return

    words = data.get("words", [])
    by_word = {item.get("word", "").lower(): item for item in words if isinstance(item, dict)}
    missing = [word for word in vocab_words if word not in by_word]
    validation.check(not missing, "all page vocab words exist in learning.json", f"vocab words missing from learning.json: {missing}")

    for word in vocab_words:
        item = by_word.get(word)
        if not item:
            continue
        validation.check(
            item.get("dateAdded") == date,
            f"vocab dateAdded ok: {word}",
            f"vocab {word} dateAdded {item.get('dateAdded')}, expected {date}",
        )
        validation.check(
            item.get("nextReview") == ymd_plus_one(date),
            f"vocab nextReview ok: {word}",
            f"vocab {word} nextReview {item.get('nextReview')}, expected {ymd_plus_one(date)}",
        )

    if date >= OXFORD_START_DATE:
        known = load_json(root / "vocabulary" / "known.json", validation)
        try:
            if not isinstance(known, dict) or not isinstance(known.get("words"), list) or not all(
                isinstance(w, str) for w in known["words"]
            ):
                raise ValueError("known.json requires a words array of strings")
            ox = Oxford(root)
            errors = ox.check(vocab_words, words, known["words"], date)
        except (OSError, ValueError, TypeError, KeyError) as exc:
            validation.errors.append(f"Oxford selection check failed: {exc}")
        else:
            validation.check(not errors, "Oxford selection and prior headwords checked", " / ".join(errors))
            today = sorted(w["word"].lower() for w in words if w["dateAdded"] == date)
            validation.check(today == vocab_words, "SRS matches today's three words", f"SRS mismatch: {today}")

    bridge_words = sorted(set(word for word in page.bridge_words if word))
    overlap = sorted(set(vocab_words) & set(bridge_words))
    validation.check(not overlap, "Speaking Bridge does not use today's new vocab", f"Speaking Bridge uses today's new vocab: {overlap}")


def validate_homepage(root: Path, date: str, validation: Validation) -> None:
    index_path = root / "index.html"
    try:
        html = index_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        validation.errors.append("missing index.html")
        return

    href = f'href="daily/{date}/"'
    validation.check(href in html, "homepage links to daily page", f"homepage missing {href}")


def print_report(date: str, validation: Validation) -> None:
    status = "PASS" if not validation.errors else "FAIL"
    print(f"Daily validation {status}: {date}")
    print(f"passed: {len(validation.passed)}")
    print(f"warnings: {len(validation.warnings)}")
    print(f"errors: {len(validation.errors)}")

    if validation.errors:
        print("\nErrors:")
        for error in validation.errors:
            print(f"- {error}")

    if validation.warnings:
        print("\nWarnings:")
        for warning in validation.warnings:
            print(f"- {warning}")

    if not validation.errors:
        print("\nKey checks:")
        for item in validation.passed[:18]:
            print(f"- {item}")
        if len(validation.passed) > 18:
            print(f"- ... {len(validation.passed) - 18} more checks")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a daily English lesson.")
    parser.add_argument("date", help="Daily lesson date in YYYY-MM-DD format, e.g. 2026-07-07")
    parser.add_argument("--root", default=".", help="Project root, defaults to current directory")
    args = parser.parse_args()

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
        print("date must be YYYY-MM-DD", file=sys.stderr)
        return 2

    root = Path(args.root).resolve()
    day_dir = root / "daily" / args.date
    html_path = day_dir / "index.html"
    validation = Validation()

    validation.check(day_dir.exists(), f"daily directory exists: {day_dir}", f"missing daily directory: {day_dir}")
    validation.check(html_path.exists(), f"daily index exists: {html_path}", f"missing daily index: {html_path}")
    if not html_path.exists():
        print_report(args.date, validation)
        return 1

    page = parse_daily_page(html_path)
    validate_required_sections(page, args.date, validation)
    validate_scripts(root, page, validation)
    validate_matrix(root, args.date, page, validation)
    validate_audio(day_dir, args.date, page, validation)
    validate_natural_speech(args.date, page, validation)
    validate_voice_map(root, args.date, page, validation)
    validate_core_phrases(root, args.date, page, validation)
    validate_context_sentences(root, args.date, page, validation)
    validate_ability_map(root, args.date, page, validation)
    validate_vocabulary(root, args.date, page, validation)
    validate_homepage(root, args.date, validation)

    print_report(args.date, validation)
    return 0 if not validation.errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
