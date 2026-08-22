# Tara & the Cloud Post 📦
### A complete, ready-to-produce YouTube kids-animation package

> *A tiny girl. A giant gentle yeti postman. One impossible parcel per episode.*

This folder contains everything needed to launch an original preschool animation channel: the
competitive analysis it's built on, the series bible, ten full 5-minute shooting scripts, character
and thumbnail art, the production pipeline, the publishing calendar, the compliance rules, and a
Python tool that turns the scripts into paste-ready YouTube upload assets.

It was created by **reverse-engineering the mechanics** of the most-watched animated series on
YouTube — not by copying its characters, art or stories. See `docs/06_compliance_checklist.md §E`
for exactly where the line is and how this stays on the right side of it.

---

## Read in this order

| # | File | What it gives you |
|---|---|---|
| 1 | [`docs/01_why_masha_works.md`](docs/01_why_masha_works.md) | The teardown: the 9 mechanics behind 4.6 B views, and which ones to steal |
| 2 | [`docs/03_series_bible.md`](docs/03_series_bible.md) | Characters, world, dialogue law, the 7-beat episode sheet, colour system |
| 3 | [`episodes/`](episodes/) | Trailer + 10 shooting scripts, shot-by-shot with timecodes |
| 4 | [`docs/02_channel_strategy.md`](docs/02_channel_strategy.md) | Launch plan, pillars, titles, thumbnails, KPIs, revenue |
| 5 | [`docs/04_production_pipeline.md`](docs/04_production_pipeline.md) | How to ship one episode a week solo |
| 6 | [`docs/05_publishing_calendar.md`](docs/05_publishing_calendar.md) | Week-by-week upload schedule and copy bank |
| 7 | [`docs/06_compliance_checklist.md`](docs/06_compliance_checklist.md) | Made-for-Kids / COPPA / safety gate — read before publishing |
| 8 | [`docs/07_music_and_sound.md`](docs/07_music_and_sound.md) | Theme spec, character motifs, scoring rules, 3 song lyrics |
| 9 | [`assets/README.md`](assets/README.md) | Export sizes, model-sheet rules, art continuity notes |

---

## Season 1 at a glance

| EP | Title | Wow shot | Gentle idea |
|---|---|---|---|
| 00 | Channel Trailer (60 s) | — | — |
| 01 | The Parcel That Wouldn't Stay Shut | 100 socks drift through the clouds | Helping badly is still helping |
| 02 | One Hundred Bells | A bridge of 300 bells plays the theme | Listening |
| 03 | The Noodle Avalanche | A 40-metre noodle down nine terraces | Sharing |
| 04 | The Hiccuping Snow Bell | A frozen waterfall becomes ice chimes | Patience |
| 05 | Two Goats, One Hat | A hundred yaks roll like an ocean | Fairness |
| 06 | Honey on the Wind | A river of honey down 60 steps | Saying sorry |
| 07 | The Cloud Fisher's Empty Net | Tara bounces on the cloud sea | Trying again |
| 08 | A Thousand Paper Wings | 1,000 lanterns rise (song episode) | Making things together |
| 09 | The Smallest Parcel | A market of buttons cascades | Small things matter |
| 10 | The Parcel for Everybody | The whole valley in one shot | Belonging |

---

## The five rules the whole thing rests on

1. **Under 25 spoken words per episode.** One render works in every country on earth.
2. **A duo of opposites.** The kid laughs at the kid; the adult laughs at the adult.
3. **Chaos with no victim.** Only objects get wrecked, and everything gets repaired.
4. **The mishap becomes the gift.** Our resolution logic — and our idea generator.
5. **One wow shot per episode.** It's the thumbnail, the Short and the reason to press play.

---

## Assets included

```
assets/brand/logo.png                       Channel logo (postbox + pom-pom hat + cloud)
assets/brand/channel_banner.png             Channel art, "NEW DELIVERY EVERY FRIDAY"
assets/characters/character_sheet.png       Tara + Tashi turnarounds — the model reference
assets/keyart/cloud_valley_keyart.png       The world, for the pitch deck and banner
assets/thumbnails/EP00..EP10_thumbnail.jpg  11 publish-ready thumbnails (1280x720 JPG)
assets/shots/*.jpg                          9 text-free story stills for the trailer
video/EP00_channel_trailer_animatic.mp4     The 43-second trailer, assembled and watchable
audio/trailer_narration_full.mp3            Recorded 60-second trailer voiceover
audio/short_hook_01..05.mp3                 Recorded hook lines for the Shorts cuts
```

Export sizes and the model-sheet rules are in [`assets/README.md`](assets/README.md).

---

## Watch it / upload it

Three finished, downloadable MP4s live in `video/` — real renders with voiceover, Ken Burns
moves, cross-fades and audio mastered to −14 LUFS:

| File | Format | Length | Use |
|---|---|---|---|
| `EP00_channel_trailer_animatic.mp4` | 1920×1080 | 0:43 | The pinned channel trailer |
| `EP01_animatic_1080p.mp4` | 1920×1080 | 0:42 | EP01 animatic — cold open → wow shot → the turn |
| `EP01_short_vertical.mp4` | 1080×1920 | 0:42 | The same cut as a YouTube Short |

Upload settings for all three: **Made for Kids = YES**, thumbnail from `assets/thumbnails/`,
title and description from `publishing/`.

```bash
python youtube-cloud-post/tools/build_trailer.py                  # rebuild the trailer
python youtube-cloud-post/tools/build_animatic.py --episode 1     # rebuild both EP01 cuts
python youtube-cloud-post/tools/build_animatic.py --episode 1 --only vertical
```

To animatic another episode, add an `Episode(...)` entry to the `EPISODES` dict in
`tools/build_animatic.py`: a list of `Shot`s (image, seconds, camera move) and a list of
`Line`s (voiceover file, absolute start time). Everything else is automatic.

**A note on what these are.** They are *animatics* — moving stills with a narrator, made to be
watchable now. The finished episodes are near-wordless with music and sound design and no
narrator at all (see `docs/03_series_bible.md §4`). The narration exists so the animatic can
carry itself before the score is written.

## The publishing tool

```bash
python youtube-cloud-post/tools/build_publishing_kit.py --start-date 2026-09-04
```

Parses every episode script and writes to `publishing/`:

- `upload_schedule.csv` — title, date, thumbnail, guest, hero object, made-for-kids flag
- `descriptions/EP01.txt … EP10.txt` — paste-ready descriptions with chapter timestamps
- `shorts_plan.csv` — a Shorts cut plan derived from each episode's wow shot
- `season_manifest.json` — machine-readable season data

Pure standard library, no dependencies. The first 5 episodes are dated as a same-day "launch
wall"; the rest are scheduled weekly on Fridays.

---

## Still to make

- **The music.** Lyrics and full specs are written (`docs/07_music_and_sound.md`); the theme,
  the three songs and the SFX library still need recording.
- **Storyboard panels** for each wow shot (the thumbnails double as a first pass).
- **One art fix:** the EP10 thumbnail shows Tashi with a visible mouth, which breaks his model
  rule — see the continuity note in `assets/README.md`.
- **The animation itself** — `docs/04_production_pipeline.md` recommends starting at tier T1
  (animatic-plus, ~18 h per episode) and remastering your best performers later.
