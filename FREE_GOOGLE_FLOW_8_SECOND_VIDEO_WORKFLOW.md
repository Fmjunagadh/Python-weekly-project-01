# Free Google Flow Workflow for 3–4 Minute YouTube Stories
## Built for Flow/Veo short clips, original narration, and zero paid apps

## First: the important correction
You most likely mean **8 seconds**, not 8 minutes. Google Flow/Veo normally produces short clips (often up to about 8 seconds per generation), not a complete 3–4 minute film from one prompt. A 3:20 story therefore needs about **25 clips at 8 seconds each**. This is normal. Generate the clips separately, then assemble them in a free editor.

If Flow is truly giving you an eight-minute result, reply with a screenshot or say exactly what option you selected; the workflow below is for the usual 8-**second** limit.

Do **not** paste a full 3-minute script into one Flow prompt. It will either make one short scene, ignore most of the story, or create inconsistent visuals.

---

# A professional, no-payment workflow

## Free tools
| Job | No-cost tool | How to use it |
|---|---|---|
| AI visual clips | **Google Flow free credits** | Create 4–8 second clips, one shot at a time. Free allowance and access can change by account/region. |
| Main narration | **Your own phone voice + Audacity** | Record in a quiet cupboard/room with soft clothes; clean audio in Audacity. Your real voice makes the channel more original. |
| Free desktop editing | **Kdenlive** | Assemble video, narration, sound, captions, title cards, and 1080p export. Open source; no watermark. |
| Easier editor (if your computer supports it) | **DaVinci Resolve Free** | Stronger color/audio tools; heavier on the computer. |
| Audio cleanup | **Audacity** | Free, open source. Apply noise reduction gently, compressor, and loudness normalization. |
| Music / sound effects | **YouTube Audio Library** | Download tracks/SFX licensed for YouTube use; check the attribution rule shown for each item. |
| Thumbnail | **Canva Free** or **Photopea** | Use only your own / licensed images. Keep the thumbnail simple. |
| Captions | **YouTube Studio** | Upload video, let auto-captions generate, then correct them manually. |

**Important reality:** A truly unlimited, professional cloud AI-video generator for free does not reliably exist. Free plans have credit, queue, or quality limits that can change. The practical zero-cost method is to use Flow’s free quota slowly, make a small number of clips per day, then edit them professionally with the free tools above. Never pay “monetization” sellers or use pirated software.

---

# The exact production method

## Step 1 — Make the episode audio first
1. Copy the episode narration into a document.
2. Record it in **short paragraphs**, not one long take. Leave a half-second of silence between paragraphs.
3. In Audacity: remove obvious mistakes; use gentle Noise Reduction; Compressor; then Loudness Normalization to **-16 LUFS stereo** or around **-19 LUFS mono**.
4. Export as WAV while editing (or 320 kbps MP3 if storage is limited).

**Why this works:** your narration controls the duration. Flow visuals are simply placed underneath it. You do not need Flow to create every spoken word or perfect lip-sync.

## Step 2 — Break every episode into 8-second visual clips
For an episode around 3:20:
- 25 clips × 8 seconds = 200 seconds (3:20).
- Generate 28–32 clips, because some attempts will fail or be unusable.
- Use 1–2 second cross-fades only when needed. Use hard cuts for revelations.
- Use no more than one simple action per prompt: *walks to door*, *looks through peephole*, *sets down package*. Do not request complex dialogue, crowds, fast action, and camera moves all in one prompt.

## Step 3 — Generate consistency assets before video
For each series, first create and save:
1. **Character reference image:** neutral waist-up portrait of each main character.
2. **Location reference image:** apartment, van, diner, bridge, etc.
3. **Prop reference image:** landline phone, red backpack, future package, recorder.

When Flow allows image ingredients/references, attach the same relevant reference image to every related clip. This matters more than adding 100 extra words to a prompt.

## Step 4 — Generate clips without important dialogue
Use Flow for **visual action + ambient sound only**. Add all crucial narration and dialogue in editing. This avoids bad lip-sync, accidental words, and continuity mistakes.

Prompt ending to use often:
> No visible speaking. Ambient rain and natural room tone only. No text, no subtitles, no logos, no watermark.

## Step 5 — Edit like a real short film
1. Create a 1920×1080, 24 fps project in Kdenlive (or 1080×1920 for Shorts).
2. Put narration on Audio Track 1.
3. Put music on Audio Track 2 at low volume—about **-26 to -20 dB beneath narration**.
4. Put each Flow clip on Video Track 1 and trim it to the exact narration sentence.
5. Add 2–5 quiet sound effects: phone ring, rain, footsteps, envelope rustle. Do not overload the mix.
6. Add readable captions. Correct every name, time, and key clue.
7. Export H.264 MP4, 1080p, 24 fps, high-quality preset.

## Step 6 — Upload honestly
- In the description: **“Original fictional story. Visuals created with AI-assisted tools and edited by [Channel Name].”**
- If video is realistic AI-generated, use YouTube Studio’s altered/synthetic-content disclosure when applicable.
- Never say an AI fictional story is “real footage,” “a true missing-person case,” or “caught on camera.”

---

# Reusable 8-second clip prompt formula

**Master visual prompt (paste into every clip):**
> Photorealistic cinematic mystery, contemporary United States, 35mm film look, natural skin texture, realistic hands, subtle film grain, moody blue shadows and warm practical lights, 16:9 landscape, 24 fps. Keep all characters, wardrobe, location, lighting, and props consistent with the supplied reference images. No written text, no subtitles, no logos, no watermark, no visible speaking.

**Then add only one shot instruction:**
> [Character] [does one action] in [specific location]. [One camera movement]. Ambient [sound] only.

**Good:** “Jordan slowly turns an unmarked parcel in both hands inside his parked delivery van. Slow push-in. Ambient rain on windshield only.”

**Bad:** “Jordan opens the box, cries, talks to Nina, runs outside, sees bridge collapse, news reporters arrive, cinematic music and dialogue.”

---

# READY-TO-GENERATE 8-SECOND VERSION
# The Last Delivery Route — Episode 1
**Target finished runtime:** 3:20  
**Clip count:** 25 clips × 8 seconds  
**Use:** Generate each row as an individual Flow clip. Place each clip under the matching narration line. You may reuse a successful rain/window clip for 1–2 seconds as an insert, but do not make the full episode from repeated static footage.

## Continuity references to create first
- Jordan: Black American man, 31, short tight curls, navy unbranded delivery jacket, gray shirt, dark cargo pants.
- Delivery van: small blue unbranded parcel van, worn gray dashboard, rain-spattered windshield.
- Parcel: small plain brown cardboard box, no visible readable text.
- Nina: Indian American woman, 34, wavy dark hair in low bun, burgundy diner apron.
- Diner: small independent American roadside diner, amber booth lights, rainy windows.

## Clip sheet
| Clip | Flow shot prompt addition (after master prompt) | Narration / sound placed over it |
|---|---|---|
| 1 | Close-up of rain sliding down a parked delivery van windshield at night, dashboard clock glowing 11:32, slow push-in, rain ambience. | “The package appeared in my van at 11:32 p.m.” |
| 2 | Jordan sits alone in van driver seat and notices a small brown parcel on passenger seat, slow turn toward it. | “After I had already scanned the last delivery.” |
| 3 | Close-up: Jordan carefully lifts an unmarked brown parcel in both hands, dashboard light, shallow focus. | “It was small. Brown cardboard. No return address.” |
| 4 | Jordan studies the package label, concerned expression; keep label blurred and unreadable. | “The label had my name on it: Jordan Reed.” |
| 5 | Insert: phone lock screen calendar rapidly flips forward through years, abstract and unreadable, blue light. | “And a delivery date ten years from now.” |
| 6 | Exterior blue delivery van pulls into diner parking lot in heavy rain, wide static shot. | “I drove straight to Nina’s diner.” |
| 7 | Jordan places parcel on a diner booth table; Nina sits across from him, both serious, no speaking. | “Because I did not want to open it alone.” |
| 8 | Nina lightly taps the parcel, skeptical; warm diner light and rain behind her. | Nina: “Maybe it’s a joke.” |
| 9 | Jordan looks down at box, jaw tight, close-up. | “Who knows the date my dad died?” |
| 10 | Insert: old framed photo of young Jordan with his father by a river, Jordan’s fingers hold frame. | “Facts nobody should know.” |
| 11 | Jordan opens box carefully on diner table, overhead view. | “Inside was a child’s drawing…” |
| 12 | Close-up of a crayon drawing of man and blue van, deliberately unreadable words, Jordan’s hand trembles. | “…of a man beside a blue delivery van.” |
| 13 | Close-up of tiny silver star barrette beside an old voice recorder on table. | “There was also a tiny silver star barrette. And a recorder.” |
| 14 | Jordan presses play on recorder; Nina watches his reaction, slow push-in. | Sophie: “Hi, Dad. If you got this, it worked.” |
| 15 | Jordan’s hand lets recorder fall gently onto booth seat, shocked, no dialogue. | “I dropped the recorder. I did not have a daughter.” |
| 16 | Recorder on diner table, LED light pulses, soft focus rain outside. | Sophie: “Do not cross Millstone Bridge at 11:47 tonight.” |
| 17 | Close-up diner clock shows 11:41, no readable brand. Nina and Jordan blur in background. | “Nina looked at the diner clock. 11:41.” |
| 18 | Jordan runs through rain toward blue van, handheld camera, no other people. | “Millstone Bridge was on my way home.” |
| 19 | Driver point-of-view: wet road, headlights, rain at night, realistic careful driving. | “I wanted to laugh. I wanted to call the police. Instead, I drove.” |
| 20 | Blue van stops at edge of dark bridge; brake lights glow red in rain, wide rear view. | “At 11:46, I stopped at the edge of the bridge.” |
| 21 | Jordan grips steering wheel, terrified but focused, dashboard reflections over face. | “Rain hammered the windshield.” |
| 22 | Distant bridge road subtly buckles and bends in rain; no cars crash on screen; wide safe cinematic view. | “Then the center of the bridge dropped.” |
| 23 | Jordan stands beside van waving flashlight toward distant oncoming headlights, rain, heroic but realistic. | “I ran out and waved the next cars back.” |
| 24 | Jordan sits shaken in van, presses recorder play button, bridge lights flashing far behind him. | “By the time help arrived, I was shaking.” |
| 25 | Extreme close-up of recorder beside silver star barrette; LED glows in dark van. | Sophie: “You saved him. Grandpa Theo. Now you have to save me.” |

**End card after Clip 25 (4 seconds):** `Episode 2: The Man Who Died Eleven Years Ago`  
Use a plain black background, your own font, and a low suspense sound.

---

# How to adapt BOTH existing story packages

The scripts in **Messages From Apartment 9B** and **The Last Delivery Route** are still usable. The only change is the production format.

For each existing scene that was written as 20–30 seconds:
1. Break it into **three or four 8-second shots**.
2. Write one narration sentence per shot.
3. Make a wide shot, then a close-up, then an object insert, then a reaction/transition shot.
4. Generate the visuals separately, then place them beneath the original narration.

### Example conversion — *Messages From Apartment 9B*, Episode 1 opening
Original moment: the dead landline rings, Maya wakes, she listens.

| 8-second shot | Prompt action | Narration |
|---|---|---|
| 1 | Old beige landline rings alone in dark kitchen; rain on window; slow push-in. | “At 2:13 in the morning, the phone on my kitchen wall rang.” |
| 2 | Maya wakes on sofa and turns toward ringing kitchen; warm lamp and blue rain light. | “It had been dead for six months.” |
| 3 | Maya slowly lifts receiver, close-up of uncertain hand. | “But it kept ringing.” |
| 4 | Close-up of Maya listening, face lit by small phone display. | Eli voice: “Tomorrow night, someone will knock three times.” |
| 5 | Empty green apartment hallway, slow push toward Maya’s front door. | Eli voice: “Don’t open the door.” |

Continue this pattern for every scene in both packages. A 3:20 episode will normally need 24–26 rows.

---

# Free production schedule that will not burn credits
A new 3–4 minute episode usually needs 25 usable clips. On a limited free Flow allowance, do not promise yourself daily long-form uploads.

**Sustainable start:**
- Day 1: Generate character/location references and 2–4 final clips.
- Days 2–8: Generate 3–5 clips daily; record narration; edit as clips arrive.
- Day 9: Finish sound, captions, thumbnail, and upload.
- Meanwhile: create 2 separate 20–35 second Shorts from the strongest completed clips.

**Publish one polished full episode per week** rather than four weak videos per week. Quality, distinctive narration, and retention are more valuable than an AI-content factory.

---

# Official policy reminders
- YouTube can reject a channel from monetization when videos look repetitive, mass-produced, generic, or not clearly original. Make each script, narration, visual plan, and edit genuinely yours.
- If you generate realistic-looking AI scenes, use YouTube’s altered/synthetic content disclosure where required.
- Review the current rules directly before applying, because product quotas and policy details change:
  - YPP and monetization: https://support.google.com/youtube/answer/1311392
  - AI / altered content disclosure: https://support.google.com/youtube/answer/14328491
  - YouTube Audio Library: https://support.google.com/youtube/answer/3376882
