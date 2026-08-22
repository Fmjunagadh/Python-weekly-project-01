#!/usr/bin/env python3
"""
build_publishing_kit.py
=======================

Turns the episode markdown scripts in `youtube-cloud-post/episodes/` into
ready-to-paste YouTube publishing assets.

Outputs (into `youtube-cloud-post/publishing/`):

  * upload_schedule.csv   - one row per episode: title, publish date, thumbnail, wow-shot, etc.
  * descriptions/EPxx.txt - a full, paste-ready YouTube description with chapters
  * season_manifest.json  - machine-readable summary of the season
  * shorts_plan.csv       - the Shorts cut plan derived from each episode's wow shot

No third-party dependencies. Run it from the repository root:

    python youtube-cloud-post/tools/build_publishing_kit.py
    python youtube-cloud-post/tools/build_publishing_kit.py --start-date 2026-09-04
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from dataclasses import dataclass, asdict, field
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EPISODE_DIR = ROOT / "episodes"
OUT_DIR = ROOT / "publishing"

CHANNEL = "Tara & the Cloud Post"
HASHTAGS = "#cartoonforkids #kidscartoon #TaraAndTheCloudPost"
PLAYLIST_ALL = "<paste: All Episodes playlist link>"
PLAYLIST_SONGS = "<paste: Cloud Post Songs playlist link>"

PARENT_NOTE = (
    "For grown-ups: about 5 minutes, no scary moments, no sudden loud noises and almost no "
    "dialogue - so it works in any language. Made for ages 2-6."
)

BEAT_CHAPTERS = [
    ("0:00", "Cold open"),
    ("0:20", "Theme song"),
    ("0:35", "Today's parcel"),
    ("1:15", "On the route"),
    ("2:30", "Uh oh..."),
    ("4:00", "The delivery"),
    ("4:35", "Next delivery"),
]


@dataclass
class Episode:
    number: int
    slug: str
    title: str
    guest: str
    location: str
    hero_object: str
    spoken_words: str
    wow_shot: str
    idea: str
    yt_title: str = ""
    thumbnail_text: str = ""
    thumbnail_file: str = ""
    shorts_cut: str = ""
    publish_date: str = ""
    tags: list[str] = field(default_factory=list)


DEFAULT_TAGS = [
    "cartoon for kids",
    "kids cartoon",
    "cartoons for toddlers",
    "funny cartoon for children",
    "cartoon without words",
    "preschool cartoon",
    "animation for children",
    "Tara and the Cloud Post",
]


def _table_value(text: str, key: str) -> str:
    """Pull a value out of the markdown key/value table at the top of each script."""
    pattern = rf"^\|\s*{re.escape(key)}\s*\|\s*(.+?)\s*\|\s*$"
    match = re.search(pattern, text, re.MULTILINE | re.IGNORECASE)
    return match.group(1).strip() if match else ""


def _field(text: str, label: str) -> str:
    """Grab a `**Label:** value` block, including any wrapped continuation lines."""
    match = re.search(
        rf"^\*\*{re.escape(label)}[^:*\n]*:\*\*\s*(.+?)(?=\n\s*\n|\n\*\*[^\n*]{{1,40}}:\*\*|\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    if not match:
        return ""
    return " ".join(match.group(1).split()).strip("`")


def parse_episode(path: Path) -> Episode | None:
    text = path.read_text(encoding="utf-8")
    head = re.match(r"#\s*EP(\d+)\s*[—-]\s*\"?(.+?)\"?\s*(?:\*\(|$)", text.strip().splitlines()[0])
    if not head:
        return None

    number = int(head.group(1))
    ep = Episode(
        number=number,
        slug=path.stem,
        title=head.group(2).strip(),
        guest=_table_value(text, "Guest of the week") or _table_value(text, "Guest"),
        location=_table_value(text, "Location of the week") or _table_value(text, "Location"),
        hero_object=_table_value(text, "Hero object"),
        spoken_words=_table_value(text, "Spoken words").replace("**", ""),
        wow_shot=_table_value(text, "Wow shot (Shorts cut)") or _table_value(text, "Wow shot"),
        idea=_table_value(text, "Gentle idea"),
    )
    ep.yt_title = _field(text, "Title") or f"{ep.title} | {CHANNEL} EP{number:02d}"
    ep.shorts_cut = _field(text, "Shorts cut")

    thumb = _field(text, "Thumbnail brief") or _field(text, "Thumbnail")
    quoted = re.search(r'\*\*"?([A-Z][A-Z !\'?]+)"?\*\*', thumb)
    ep.thumbnail_text = quoted.group(1).strip() if quoted else ""
    ep.thumbnail_file = f"assets/thumbnails/EP{number:02d}_thumbnail.jpg"

    ep.tags = DEFAULT_TAGS + [w for w in (ep.guest.split()[:1] or []) if w.isalpha()]
    return ep


def hook_line(ep: Episode) -> str:
    return (
        f"Tara sneaks along on Tashi's delivery again - and today's parcel is "
        f"{ep.hero_object.lower()}! What could possibly go wrong?"
    )


def build_description(ep: Episode) -> str:
    chapters = "\n".join(f"{t} {n}" for t, n in BEAT_CHAPTERS)
    return f"""{hook_line(ep)}

A gentle, funny, almost wordless cartoon for little kids from {CHANNEL}.
Today's delivery goes to {ep.guest} at {ep.location}.

Chapters
{chapters}

Watch every episode: {PLAYLIST_ALL}
Cloud Post Songs: {PLAYLIST_SONGS}

{PARENT_NOTE}

{HASHTAGS}
"""


def next_friday(start: date) -> date:
    return start + timedelta(days=(4 - start.weekday()) % 7)


def assign_dates(episodes: list[Episode], start: date, wall: int) -> None:
    """First `wall` episodes launch together on day 0; the rest go out weekly on Fridays."""
    launch = start.isoformat()
    friday = next_friday(start)
    for ep in episodes:
        if ep.number <= wall:
            ep.publish_date = f"{launch} (launch wall)"
        else:
            friday += timedelta(days=7)
            ep.publish_date = friday.isoformat()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the YouTube publishing kit.")
    parser.add_argument("--start-date", default=date.today().isoformat(),
                        help="Launch date, YYYY-MM-DD (default: today)")
    parser.add_argument("--wall", type=int, default=5,
                        help="How many episodes publish together on launch day (default: 5)")
    args = parser.parse_args()
    start = date.fromisoformat(args.start_date)

    episodes = sorted(
        (ep for ep in (parse_episode(p) for p in EPISODE_DIR.glob("EP*.md")) if ep),
        key=lambda e: e.number,
    )
    if not episodes:
        raise SystemExit(f"No episode scripts found in {EPISODE_DIR}")

    assign_dates(episodes, start, args.wall)

    (OUT_DIR / "descriptions").mkdir(parents=True, exist_ok=True)

    with (OUT_DIR / "upload_schedule.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow([
            "EP", "Publish date", "YouTube title", "Thumbnail file", "Thumbnail text",
            "Guest", "Location", "Hero object", "Spoken words", "Gentle idea", "Made for kids",
        ])
        for ep in episodes:
            writer.writerow([
                f"EP{ep.number:02d}", ep.publish_date, ep.yt_title, ep.thumbnail_file,
                ep.thumbnail_text, ep.guest, ep.location, ep.hero_object,
                ep.spoken_words, ep.idea, "YES",
            ])

    with (OUT_DIR / "shorts_plan.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["EP", "Short title", "Source moment (wow shot)", "Cut plan", "Caption"])
        for ep in episodes:
            writer.writerow([
                f"EP{ep.number:02d}",
                f"{ep.thumbnail_text or ep.title} #shorts",
                ep.wow_shot,
                ep.shorts_cut,
                f"Full episode EP{ep.number:02d} on the channel",
            ])

    for ep in episodes:
        (OUT_DIR / "descriptions" / f"EP{ep.number:02d}.txt").write_text(
            build_description(ep), encoding="utf-8"
        )

    manifest = {
        "channel": CHANNEL,
        "season": 1,
        "episode_count": len(episodes),
        "runtime_each": "5:00",
        "made_for_kids": True,
        "generated_from": str(EPISODE_DIR.relative_to(ROOT.parent)),
        "episodes": [asdict(ep) for ep in episodes],
    }
    (OUT_DIR / "season_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print(f"Built publishing kit for {len(episodes)} episodes -> {OUT_DIR}")
    for ep in episodes:
        print(f"  EP{ep.number:02d}  {ep.publish_date:<22}  {ep.yt_title}")


if __name__ == "__main__":
    main()
