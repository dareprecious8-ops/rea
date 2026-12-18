---
name: My_Cash_Autopsy_Channel_Style
description: Make or check videos, scripts, scene prompts, thumbnails-in-style or AI-video prompts in the user's "Cash Autopsy" channel style. The style is a flat-vector finance/economics/business-biography explainer: bean-bodied cartoon people with big round heads and ultra-thin stick-line arms and legs, black typewriter narration cards, muted vintage palette, and narrator plus quick character banter. Also use it to run the 23-section forensic video-analysis protocol on a new reference video. Use it when the user mentions Cash Autopsy, "my channel style", stick-man finance animation, or asks to recreate, extend or validate this look.
---

# My Cash Autopsy Channel Style

This skill is built from a forensic analysis of 4 reference videos (123,613 frames, 1080p30):
- Once You Understand Economics (3xXlGYwuqpo)
- Warren Buffett Full Life Story (FBtgFXzMW7U)
- Why the Stock Market Just Crashed (zEUKLSrbRZk)
- Why Nvidia Would Fail Without Jensen Huang (Vy1m4ZXNzpo)

## Files
- `references/style_bible_forensic_report.md`: the full report, all 14 deliverables (technical spec, character bible, limb guide, colour/typography, camera, rigging, master prompt, negative prompt, validation checklist, script style). **Read the section you need before producing anything.**
- `references/reconstruction_data.json`: machine-readable measurements (ratios, HEX colours, pixel boxes, timing constants).
- `references/summary_stats.json` and `references/palettes.json`: per-video rhythm and palette numbers.
- `references/forensic_video_analysis_master_prompt.txt`: the user's original 23-section analysis prompt. Follow it whole when asked to analyse a new video.
- `scripts/analyze_video.sh NAME video.mp4`: metadata, per-frame stats for every frame, scene cuts, loudness, contact sheets.
- `scripts/limb_run_lengths.py`: measures stroke widths on a frame.
- `scripts/parse_perframe.py`: turns ffmpeg per-frame output into a CSV plus summary.

## Non-negotiable style rules (the identity of the channel)
1. **Character body plan.** The head is a perfect circle with a darker skin crescent on the lower right. Eyes are two small vertical black ovals with a white catch-light, set 0.28 head-widths apart. Thin arched brows, one curved mouth line. **No nose, no ears, no neck.** The torso is an egg or bean the colour of the clothes, 0.8 W wide, with a darker bottom band. Total height is about 2.24 head-widths.
2. **Stick limbs (top priority).** Arms and legs are near-black, constant-width straight or gently curved lines with round caps. Stroke = **3.3 % of head width** (9 px for a 280 px head) = **2× the outline stroke**. Legs are two parallel vertical lines with no knees, ending in tiny black half-oval shoes. Hands are 3–5 stick fingers or nothing. Never thick, skin-coloured, tapered or muscular.
3. Archetypes differ only by hair, hats, glasses, beards and clothing colour (see the character table in the report). Crowds are the same template at 0.25–0.4 scale with mixed skin tones.
4. **Look.** Flat vector with a 0.5 % of H dark outline (#240F00 / #111110), flat fills plus one cel tone, baked radial light pools, soft vignette and soft elliptical ground shadows. Muted vintage palette: creams #F5F3E5/#ECEEE6, tans #D0B88E, browns #4D3429, slate teal #4C5A58, navy-black #101C36, with ONE saturated accent per scene. Warm sepia grade for biography; dark navy-teal and red alarm grade for crashes and tech.
5. **Black narration cards** take 8–13 % of runtime: pure #000000 with white handwritten brush-script text (Caveat Brush / Kalam look-alike). The text is about 6 % of H tall, centred at 47 % of H, typed on left to right letter by letter in sync with the VO (about 20–25 characters/s). Each lasts about 2–3 s, one every 15–40 s. Chapter titles use the same font, larger.
6. **In-scene labels** are hand-lettered all-caps comic font on slightly rotated white tags (dates, "AGE 6"). Money figures are in red or yellow caps.
7. **Editing.** Hard cuts only. Mean shot 3.3–3.8 s, 16–18 cuts per minute, with occasional rapid montage bursts (0.15–0.4 s). Inside a shot there is a constant slow push-in (about 0.15 %/s) and occasional ease-out-cubic camera moves (about 85 px over 0.7 s at 1080p). Characters hold poses and swap expressions and mouths instantly. Motion is tweened on ones at 30 fps.
8. **Audio.** A calm, dry narrator at about 180 wpm, plus 2–6-line voiced character banter after key facts. Low music bed, mastered to **−14 LUFS, LRA ≤ 2.5 LU**, no dead air.
9. **Script pattern.** Cold-open paradox → "Here's the strange part." → central question → chronological beats with exact spoken numbers and dates → a micro-dialogue joke after each fact → two-word lessons ("Sit still.") → "Here's the trick. Step one/two/three" explainers → callbacks → a quantified payoff that calls back to the opening line.

## Workflows

**A. Write a video in this style:** produce (1) a script following rule 9, with `[CARD]`, `[SCENE]` and `[DIALOGUE: Character_X]` tags; (2) a shot list at about 16 shots/min, where each shot has a framing type (wide stage / medium / close-up reaction / insert / map / chart / black card), its characters by archetype, props-as-metaphor and an on-screen label; (3) per-shot generation prompts built from the report's Deliverable 12 short prompt plus the Deliverable 13 negative prompt. Keep the same archetype descriptions word for word across shots for consistency.

**B. AI image or video generation:** always prepend the master style block and append the negative prompt. Use 16:9 1920×1080 at 30 fps for long-form and 9:16 for Shorts, keeping the same character ratios. Render black typewriter cards and labels in post (editor or code), not with the AI model. Follow tool cost and approval rules before any paid generation.

**C. Programmatic animation (After Effects, Moho, Remotion, SVG):** use the rig hierarchy in Deliverable 10, the constants in `reconstruction_data.json`, and limb stroke = 0.033 × head diameter.

**D. Validate output:** run `scripts/analyze_video.sh` on the render and compare against Deliverable 14 targets (shot rhythm, card share, duplicate %, SAT 13–20, loudness, limb ratio 0.030–0.037). Report pass or fail per item.

**E. Analyse a new reference video:** follow `references/forensic_video_analysis_master_prompt.txt` in full. Run `analyze_video.sh` for every-frame machine data, contact sheets, then consecutive-frame tiles and full-resolution stills for vision. Use the evidence labels [MEASURED]/[OBSERVED]/[ESTIMATED]/[INFERRED]/[UNVERIFIABLE]. Never claim frames were inspected by eye if they were not, and never invent measurements: use null.

## Do not
- Copy the reference channel's exact characters, real people's likenesses beyond simple archetypes, logos, sponsor segments or scripts. Make original stories in this style.
- Add realism, 3D, textures, thick limbs, noses or detailed hands.
