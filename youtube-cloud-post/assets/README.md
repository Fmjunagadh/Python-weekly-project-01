# Asset Specs & Art Continuity

## Files in this folder

```
brand/logo.png                    Channel logo (postbox + pom-pom hat + cloud)
brand/channel_banner.png          Channel art — "NEW DELIVERY EVERY FRIDAY"
characters/character_sheet.png    Tara + Tashi turnarounds — THE model reference
keyart/cloud_valley_keyart.png    The world, for the pitch deck and banner backgrounds
thumbnails/EP00..EP10_*.jpg       11 publish-ready thumbnails, 1280x720, all under 400 KB
shots/*.jpg                       Text-free story stills used to build the trailer animatic
```

## Export sizes before uploading

| Asset | Size | Notes |
|---|---|---|
| Thumbnail | 1280 × 720, < 2 MB, JPG or PNG | Already exported as JPG — the original PNGs were 2.2–2.8 MB, over YouTube's 2 MB limit. Check legibility at **120 × 68** before uploading. |
| Channel banner | 2560 × 1440, safe area 1546 × 423 centred | All text must sit inside the safe area |
| Profile picture | 800 × 800, circular crop | Crop the logo to just the postbox + hat — the wordmark won't read at 48 px |
| Video master | 1920 × 1080, 24 fps, H.264, −14 LUFS | 24 fps suits limited animation and hides pose-to-pose |
| Shorts | 1080 × 1920 vertical, ≤ 60 s | Re-frame, don't letterbox. Keep the scale gag in frame. |

## Model sheet rules (the things that must never drift)

**Tara** — marigold coat, coral-red pom-pom hat, two side braids, red-and-white striped mittens,
blue boots (one always untied), tan satchel. Head is roughly 1/3 of her total height.

**Tashi** — cream fur with pale-blue extremities, **small sleepy amber eyes, thick brows, tiny
round nose, and no visible mouth**, teal shoulder cape with envelope badge, small teal cap, brown
leather satchel. Exactly **4× Tara's height** in every shot — the scale gag is the brand.

**Pippi** — round blue snow-finch, rides the cap, permanently offended.

### Known continuity note
The EP10 thumbnail currently shows Tashi with an open, toothy smile. That breaks the
"no visible mouth" rule from the series bible. Two valid fixes — pick one and apply it everywhere:

1. **Repaint it** so his joy is carried by the eyes and cheek fur (recommended — keeps him
   distinctive and keeps the slow blink as his only expressive tool), or
2. **Amend the bible** to allow a mouth in exactly one "big feeling" moment per season, and make
   EP10 that moment.

Whichever you choose, write it into `docs/03_series_bible.md` so it never drifts again.

## Thumbnail rules (from `docs/02_channel_strategy.md`)

1. Tiny Tara + giant Tashi in the same frame — the scale gag every time
2. One oversized hero object in a colour absent from the background
3. Warm smiles or gentle surprise only — never fear, tears, anger or shock
4. Max 3 words, 200 pt+, white with a heavy dark outline, bottom-left
5. Coral-red 24 px border on every thumbnail
6. It must honestly depict something that happens in the video

## Shorts framing

`tools/build_animatic.py` builds the vertical cut by placing the full 16:9 frame over a blurred,
darkened copy of itself, so no composition is ever cropped away. The trade-off is that the picture
occupies about a third of the tall frame.

For future episodes, generate **dedicated 9:16 artwork** for the two or three shots you intend to
cut as Shorts — a portrait framing of the wow shot will always beat a letterboxed landscape one on
retention. Keep the tiny-Tara/giant-Tashi scale gag inside the middle 60% of the tall frame, clear
of the title and the action bar.
