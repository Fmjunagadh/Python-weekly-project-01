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
assets/characters/character_sheet.png     Tara + Tashi turnarounds (production reference)
assets/keyart/cloud_valley_keyart.png     The world, for the channel banner and pitch deck
assets/thumbnails/EP01..EP08_thumbnail.png  Publish-ready 16:9 thumbnails
```

---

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

- Thumbnails for EP09 and EP10, plus the channel banner and logo
- The theme (15 s) and the song *"Up, Up, Little Light"* (lyrics in EP08)
- Storyboard panels for each wow shot
- The animation itself — see `docs/04_production_pipeline.md` for the tier to start at
