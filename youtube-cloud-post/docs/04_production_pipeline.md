# 04 — Production Pipeline (how one person actually ships this weekly)

The trap: trying to match Animaccord's 3-months-per-episode CGI. You will burn out at episode two.
This pipeline targets **one 5-minute episode per week** at a quality level that is *good enough
that nobody cares it isn't Pixar* — because in preschool content, **timing and sound beat polish**.

---

## Choose your production tier honestly

| Tier | Tool stack | Time per 5-min ep | Looks like |
|---|---|---|---|
| **T1 — Animatic-plus** *(start here)* | Illustrated stills + camera moves + cutout limb rig | 12–18 h | A moving picture book. Perfectly viable for preschool. |
| **T2 — 2.5D cutout** | Moho / Adobe Animate / Cavalry, rigged puppets | 30–40 h | Proper TV animation |
| **T3 — Real 3D** | Blender, one rigged character set, reused sets | 80–120 h | The Masha look |

**Recommendation:** ship Season 1 at **T1**, learn what the audience actually watches to the end,
then re-render your top 3 episodes at T2/T3 as "remastered" uploads. You'll have data before you
spend the effort.

---

## The weekly assembly line

| Day | Task | Hours |
|---|---|---|
| Mon | Lock the script against the 7-beat sheet. Count spoken words. Board the wow shot first. | 2 |
| Tue | Backgrounds: 1 new location + reused assets from the library | 3 |
| Wed | Character posing/animation pass, key poses only | 5 |
| Thu | **Sound day** — SFX, music, hums, Foley. Non-negotiable. | 4 |
| Fri AM | Assemble, render, thumbnail, metadata, upload, schedule | 3 |
| Fri PM | Cut 3 Shorts from the same render | 1 |

Total ≈ 18 h/week. That's the whole business.

---

## Asset library rule (this is what makes week 6 easier than week 1)

Every episode must add to the library and reuse from it. Build once:

```
/assets
  /characters   tara_rig, tashi_rig, pippi_rig, guest_of_the_week
  /sets         post_hut, ropeway, bridge, terraces, meadow,
                beehive_steps, cloud_edge, lantern_loft, market
  /props        parcel, bells, noodle, snowbell, honey_jar, lantern, button
  /fx           cloud_parallax, snow_particles, petal_burst, sparkle
  /audio        theme_15s, tashi_hum_3note, pippi_chirps, sfx_library
```

By EP05 you should be building **one new set and one new prop per episode** — nothing else.

---

## The five things you must not cheap out on

1. **The first 15 seconds.** Storyboard the cold open three different ways and pick the funniest.
2. **Sound design.** In a wordless show, SFX *is* the dialogue. Budget 25% of total time here.
3. **The wow shot.** One spectacular 5–9 second sequence per episode. It is your Short, your
   thumbnail and your reason to exist.
4. **Character eyes.** Everything emotional in this series happens in Tashi's eyelids. Animate
   blinks by hand, never on a loop.
5. **Loudness normalisation.** Master to −14 LUFS, keep true peak under −1 dBTP, and no sudden
   spikes. Parents block channels that startle a sleeping toddler.

## The five things you SHOULD cheap out on

- Full walk cycles → cut on the step, cheat the travel.
- Crowds → 4 characters + parallax silhouettes.
- Complex simulation (honey, cloth, hair) → scrolling textures and particle sprites.
- Lip sync → there is almost no dialogue. That's the whole point.
- Camera moves → static frames everywhere except the wow shot.

---

## Quality gate — run this checklist before every upload

- [ ] Spoken words ≤ 25, counted
- [ ] All 7 beats present and on their timecodes (±5 s)
- [ ] Cold open starts mid-action, no logo before 0:20
- [ ] One wow shot, 5–9 s, cuttable to vertical without losing the joke
- [ ] Zero fear / crying / peril / villains / junk-food reward
- [ ] Nothing broken is left broken
- [ ] One joke aimed at the adult in the room
- [ ] Baked-in "next delivery" card in the last 7 seconds
- [ ] Silhouette test passed at 120×68 px
- [ ] Audio mastered to −14 LUFS, no spikes
- [ ] Marked "Made for Kids" at upload
