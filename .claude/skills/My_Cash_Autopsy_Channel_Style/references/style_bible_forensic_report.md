# Cash Autopsy Channel Style: Forensic Video Analysis and Reverse-Engineering Report

Reference set (4 videos, the "Cash Autopsy" target style):

| ID | Title (from file name) | YouTube ID | Duration | Frames |
|---|---|---|---|---|
| V1 | Once You Understand Economics You Can't Be Fooled Again | 3xXlGYwuqpo | 26:53.46 | 48,402 |
| V2 | Warren Buffett: The Full Life Story of the World's Most Frugal Billionaire | FBtgFXzMW7U | 12:27.06 | 22,410 |
| V3 | Why the Stock Market Just Crashed | zEUKLSrbRZk | 14:59.82 | 26,993 |
| V4 | Why Nvidia Would Fail Without Jensen Huang | Vy1m4ZXNzpo | 14:20.32 | 25,808 |

Evidence labels: **[MEASURED]** comes from pixel or stream data. **[OBSERVED]** is clearly visible. **[ESTIMATED]** is approximated from visual evidence. **[INFERRED]** is a probable explanation. **[UNVERIFIABLE]** cannot be established.

---

## 0. Processing record and limitations (read first)

| Item | Value |
|---|---|
| Total original frames | 123,613 (all four videos) |
| Frames examined computationally (every frame) | 123,613 / 123,613 (100 %) **[MEASURED]**: per-frame luma min/avg/max, U/V averages, saturation, hue, frame difference (YDIF), scene-change score, title-card flag, duplicate flag, shot ID. Files: `data/V*_frames.csv` |
| Frames visually inspected by eye (vision) | ≈ 500: four 30-tile contact sheets at 1 frame / 20 s; 60 consecutive full-rate frames (2 sequences of 30); 30 title-card frames; 13 full-resolution 1920×1080 stills; 5 dialogue stills |
| Pixel-measured characters | Character_01 (young boy, V2 @ 60 s) and Character_05/06 (granny and worker, V1 @ 420 s), measured by run-length scans of outline pixels at 1080p |
| Audio | Full-length loudness (EBU R128) and silence detection on all 4 tracks; full transcript of V2 |
| Frames that were not accessible | None. Every frame was decoded. |
| Outstanding limitation | Vision review of every one of the 123,613 frames one by one was **not** performed and is not claimed. The per-frame CSVs give machine measurements for every frame. Pose and joint data per frame (head and limb angles) were **not** tracked automatically: no pose model was available and stick figures defeat standard human-pose models. Joint coordinates are given for measured reference poses only, and are `null` elsewhere in the JSON. |
| 99.999 % similarity | **Not claimed.** It can only be verified by rendering a reconstruction and scoring it against the reference with the metrics in Deliverable 14. |

---

## Deliverable 1: Executive summary

The channel style is a **flat 2D vector "bean-body stick-limb" cartoon explainer** on finance, economics and business biography. It is built from four repeating ingredients:

1. **Characters:** large perfect-circle heads (about 44 % of total height) on a rounded egg-shaped torso that carries the clothing. The torso sits on **two dead-straight, hair-thin black stick legs** ending in small black oval shoes. **Arms are single thin black strokes** (the same weight as the legs) that come out of the torso sides, and hands are tiny stick-finger fans. Faces are minimal: two vertical black oval eyes with a white catch-light, thin arched brows, a single curved mouth line, **no nose and no ears** (glasses, beards and hair are add-on shapes). **[MEASURED/OBSERVED]**
2. **Scenes:** detailed but flat-shaded vector sets (offices, banks, trading floors, maps, charts) with a dark-brown or near-black outline of about 0.5 % of frame height. Soft radial lighting and vignette are baked into backgrounds. Every character has a soft elliptical contact shadow. **[OBSERVED]**
3. **Black "typewriter" narration cards:** about 8–13 % of runtime is pure #000000 frames on which a white handwritten-brush font types out the narrator's words in sync with the voiceover. Bold chapter titles ("The Paperboy", "The Top", "The One-Day Party") use the same font. **[MEASURED]**
4. **Editing rhythm:** a hard cut every 3.3–3.8 s on average (median 2.0–3.1 s; 15.8–18.3 cuts per minute). There is a continuous slow 2D camera push or drift (about 0.15 %/s Ken-Burns zoom) inside nearly every shot, plus occasional eased camera moves. On-screen hand-lettered yellow or white labels ("AGE 6", "5¢ A PACK", "$63 BILLION", dates on slanted tags) do the data storytelling. **[MEASURED/OBSERVED]**

Audio is a single narrator plus short **voiced character dialogue exchanges** (quick question-and-answer banter between cartoon characters), over a quiet music bed. It is mastered loud and flat: **−14.2 to −14.6 LUFS integrated, loudness range 1.9–2.3 LU**, with essentially no silence. **[MEASURED]**

---

## Deliverable 2: Technical video report

| Property | V1 | V2 | V3 | V4 | Label |
|---|---|---|---|---|---|
| Resolution | 1920×1080 | 1920×1080 | 1920×1080 | 1920×1080 | MEASURED |
| Aspect ratio (display, pixel) | 16:9, 1:1 | same | same | same | MEASURED |
| Frame rate | 30/1 constant (r = avg = 30) | same | same | same | MEASURED |
| Codec | H.264 High, yuv420p 8-bit | same | same | same | MEASURED |
| Colour | BT.709 primaries, transfer and matrix | same | same | same | MEASURED |
| Video bitrate | 1.15 Mb/s | 1.23 Mb/s | 1.51 Mb/s | 1.39 Mb/s | MEASURED |
| Audio | AAC-LC 44.1 kHz stereo, 128 kb/s | same | same | same | MEASURED |
| Integrated loudness | −14.4 LUFS | −14.2 | −14.6 | −14.4 | MEASURED |
| Loudness range | 1.9 LU | 2.1 | 2.3 | 2.3 | MEASURED |
| Silences > 0.3 s below −40 dB | 3 | 0 | 0 | 0 | MEASURED |
| Shots (scene cuts, scdet threshold 8) | 448 | 197 | 244 | 262 | MEASURED |
| Mean / median shot length | 3.60 / 2.65 s | 3.79 / 2.00 s | 3.69 / 3.13 s | 3.28 / 2.45 s | MEASURED |
| 10th / 90th percentile shot | 1.10 / 7.37 s | 0.93 / 9.40 s | 1.47 / 6.27 s | 0.80 / 6.00 s | MEASURED |
| Cuts per minute | 16.7 | 15.8 | 16.3 | 18.3 | MEASURED |
| Title-card frames (black + white text) | 13.4 % | 7.7 % | 13.2 % | 9.0 % | MEASURED |
| Title-card segments, median length | 85, 2.27 s | 21, 2.70 s | 46, 2.30 s | 39, 2.00 s | MEASURED |
| First title card | 6.7 s | 10.87 s | 7.73 s | 1.43 s | MEASURED |
| Exact duplicate frames (YDIF < 0.05) | 13.0 % | 9.5 % | 10.1 % | 10.4 % | MEASURED |
| Median per-frame luma difference (non-card) | 0.89 | 1.04 | 1.59 | 1.12 | MEASURED |
| Mean luma (0–255) of picture frames | 125 | 137 | 110 | 107 | MEASURED |
| Mean saturation (signalstats) | 19.4 | 17.3 | 15.5 | 14.2 | MEASURED |

**Interpretation**

- Median frame difference near 1 and only about 10 % exact duplicates mean that **almost every frame differs from the last**. Motion is tweened **on ones at 30 fps** (continuous camera drift and eased puppet motion), not on twos. Duplicate runs are mostly 2–3 frames long (V1: 861 runs of 2 and 204 runs of 3), which matches static holds at the end of moves and frozen title-card text. **[MEASURED → INFERRED]**
- No frame interpolation artifacts (ghosting or morph frames) were seen in 60 consecutive frames inspected. **[OBSERVED]**
- Compression: about 1.2–1.5 Mb/s gives mild banding in radial gradients and slight ringing on black outlines. These are **artifacts, not design**. **[OBSERVED]**
- Anti-aliasing: outline edges carry 1–2 px of AA ramp (for example, text pixel values 206 → 239 → 248). **[MEASURED]**
- Production technique: **vector puppet / cut-out animation** (After Effects with shape layers, Moho, or Adobe Animate-style symbol rigs). Evidence: perfectly constant stroke widths, rigid body parts that rotate around pivots, mathematically smooth eased camera moves, and identical character symbols reused across scenes. No AI-generation signatures (no texture boil, no identity drift, readable text). **[INFERRED]**
- One sponsored segment (V4, a trading-app UI with QR code) uses real UI screen captures in place of illustration. That is an ad insertion and **not part of the style**. **[OBSERVED]**

---

## Deliverable 3: Character design bible

### 3.1 Universal construction (applies to every character)

| Component | Construction | Label |
|---|---|---|
| Head | **Perfect circle** (283 × 285 px on a hero-size character, a 0.99 aspect ratio). Dark outline. Skin fill with a **cel-shade crescent**: a darker skin tone on the lower-right third, as if lit from the upper left. | MEASURED / OBSERVED |
| Hair | A separate cap shape over the top of the circle (bowl cut, bun, side part, bald with a few wisps, grey for elders). It shares the outline weight. | OBSERVED |
| Eyes | Two small **vertical black ovals** (9 × 19 px at a 283 px head = 0.032 × 0.067 W), each with a **white catch-light dot at upper right**. They sit at about 52 % of head height. Centre-to-centre spacing is 0.28 W. | MEASURED |
| Eyebrows | Thin arcs, 3–4 px, about 0.17 W above the eyes. They tilt for emotion. | MEASURED |
| Nose | **None** (elders get faint wrinkle lines). | OBSERVED |
| Mouth | A single thin curved stroke (smile, flat or frown). For dialogue it swaps to an "o" or open D-shape filled dark. | OBSERVED |
| Ears | None. Glasses are perfect circles joined by a bridge line and reach the head edge. | OBSERVED |
| Neck | None. The head overlaps the torso top, and a collar line shows where they meet. | OBSERVED |
| Torso | A rounded **egg or bean**: slightly wider at the bottom, flat-ish base. Width 0.80 W, height 0.79 W. It *is* the clothing (shirt, suit, overalls). A darker band of the cloth colour shades the bottom 15 %. | MEASURED |
| Arms | **Single thin black strokes**, 0.030–0.036 W thick (8–9 px at 283 px; 6 px at 166 px). They attach at the torso side about 20 % down. There is no upper-arm vs forearm thickness change. They bend softly at an implied elbow and are often drawn as one smooth curve. | MEASURED |
| Hands | Simplified **stick-finger fan**: 3–5 short strokes of the arm's weight. A resting arm often ends with no hand, or a tiny curl. Hands pick up props by overlap. | OBSERVED |
| Legs | **Two dead-straight parallel vertical black lines**, the same thickness as the arms (9 px / 283 W; 6 px / 166 W). Hip centres sit 0.25–0.34 W apart. Visible leg length is short, about 0.31 W. | MEASURED |
| Feet | Small black (or dark) **half-ellipse shoes**, about 0.21 W long, pointing slightly outward. | ESTIMATED |
| Ground shadow | A soft dark ellipse under the feet, about 1.1 W wide, at low opacity (#23272F on #2D353F floor). | MEASURED |
| Outline | Dark brown-black (#240F00 measured on a warm scene, near #111 elsewhere). Weight about 0.016 W (4–5 px at 283 W; 3 px at 166 W) = **half the limb thickness**. | MEASURED |
| Total height | 634 px for a 283 px head = **2.24 heads tall**. | MEASURED |

### 3.2 Catalogue of recurring archetypes (identifiers)

| ID | Archetype | Key differentiators | Seen in |
|---|---|---|---|
| Character_01 | Young boy (young Buffett) | Brown bowl hair #61361A, skin #D69C6A, red pinstripe shirt #AC2A16 with cream stripes, navy shorts #31343F | V2 |
| Character_02 | Bald old shopkeeper (grandfather) | Pale skin #EFC98F, round wire glasses, closed eyes, wrinkle lines, brown suit #482E19 with white collar | V2 |
| Character_03 | Adult Buffett | Grey side-part hair, large round glasses, dark suit, red tie | V2, V3, V4 |
| Character_04 | Teal-jacket narrator or "everyman" | Teal/green zip jacket with a yellow badge, brown hair; often the asker in dialogues | V1, V2 |
| Character_05 | Granny | Grey bun hair #B3AEA7, wrinkle ticks, purple dress #504457, white collar | V1 |
| Character_06 | Worker | Yellow hard hat #CEA729, stubble beard #9F7652, light-blue shirt #6E90A6, navy overalls #273E69 | V1, V3 |
| Character_07 | Leather-jacket CEO (Jensen Huang analogue) | Grey hair, glasses, black leather jacket | V4 |
| Character_08 | Crowds | The same template scaled down to 0.25–0.4 of hero size, in many skin tones, packed in rows | V1, V3 |

Diversity rule: crowds mix skin tones evenly. Archetypes are told apart **only** by hair, headwear, glasses, beard and clothing colour, never by changing the body plan. **[OBSERVED]**

---

## Deliverable 4: Stick-man limb construction guide (critical)

Rules, all **[MEASURED]** on two characters in two different videos unless marked:

1. **Stroke weight:** limb stroke = 0.032–0.036 × head width (arm ≈ leg, within 1 px). Outline stroke = 0.5 × limb stroke. At 1080p, a hero character with a 280 px head gets **9 px limbs and 4–5 px outlines**. A mid-shot character with a 165 px head gets **6 px limbs and 3 px outlines**.
2. **Colour:** limbs use the same near-black as the outline (#111110 – #240F00), not a skin colour. Characters never show bare skin on limbs.
3. **Caps and joins:** round caps and round joins **[OBSERVED]**. There is no taper and no variable width. Strokes are constant thickness end to end (pressure-free vector strokes).
4. **Legs:** two straight segments, parallel and vertical when standing, coming from the bottom of the torso. Gap between them = 0.25–0.34 W. **No visible knees** when standing. Walking cycles bend them into simple straight-line "scissor" angles **[INFERRED from cut-out rig]**. Leg length (torso base to shoe top) ≈ 0.31 W, so the characters read as short and stubby.
5. **Arms:** one continuous stroke from the torso side. At rest they hang as a gentle "(" curve hugging the torso. When gesturing they become a two-segment line with a soft elbow. Arm length ≈ 0.55–0.65 W **[ESTIMATED]**. Arms are layered **in front of** the torso when gesturing and **behind** it at the far side **[OBSERVED]**.
6. **Hands:** 3–5 stick fingers of limb weight, about 0.12 W long, fanned for waving or pointing. There are no palms, no gloves and no thumbs drawn separately.
7. **Feet:** a black half-ellipse (rounded top, flat sole), about 0.21 W long and about 0.08 W tall. Toes point slightly outward. Each foot gets its own contact under a shared ground shadow.
8. **Perspective:** limb thickness scales **only** with character scale (constant ratio to head width). There is no foreshortening thickness change and no depth taper. Crowds at 0.3 scale still keep the ratio. That gives 2–3 px limbs and 1 px outlines, so tiny crowd legs read as hairlines.
9. **Never:** muscle, joints, thickness variation, skin-coloured limbs, five-fingered gloved cartoon hands, or knees on a standing pose.

---

## Deliverable 5: Frame-by-frame analysis

**Machine data for every frame** is in four CSVs: `data/V1_economics_frames.csv` (48,402 rows), `data/V2_buffett_frames.csv` (22,410), `data/V3_crash_frames.csv` (26,993) and `data/V4_nvidia_frames.csv` (25,808).

Columns: `frame, t, shot_id, YAVG, YMIN, YMAX, UAVG, VAVG, SATAVG, HUEMED, YDIF, score, mafd, is_title_card, is_black, duplicate_of_prev`.

Head, torso, limb and object columns could **not** be filled automatically for every frame (see Section 0) and are not invented. Below is a fully hand-inspected 30-frame sample (V2, 58.000–58.967 s, Character_01 at the grocery counter):

| Frame (rel.) | Timestamp | Head | Torso | Arms and hands | Legs and feet | Objects | Camera | Change vs previous |
|---|---|---|---|---|---|---|---|---|
| 0 | 00:00:58.000 | Front-facing, smile, eyes open | Static | R arm raised, 5-stick hand resting on the counter edge; L arm "(" curve | Static, parallel | Coke 6-pack on the counter, static | Eased push and pan in progress | Shot start |
| 1–5 | 58.033–58.167 | Same | Same | Same | Same | Same | Frame moves +3.9, +7.0 … +14.0 px (L region); +13.9 → +51.9 px (R region) | Only camera motion |
| 6–10 | 58.200–58.333 | Same | Same | Same | Same | Same | Decelerating: +51.9 → +73.9 px cumulative (R region) | Ease-out |
| 11–20 | 58.367–58.667 | Same, no blink | Same | Same | Same | Same | +73.9 → +84.9 px, settling | Ease-out tail |
| 21–29 | 58.700–58.967 | Same | Same | Same | Same | Same | +84.9 → +83.8 px (settled, ≤ 1 px residual) | Hold with sub-pixel drift |

Second sample (V1, 420.000–420.967 s, Character_06 worker): pose held for all 30 frames. The camera performs a slow zoom-in: region separation of 1400 px grew 2.2 px in 30 frames ≈ **0.16 % scale per second**, plus about 3 px vertical drift. **[MEASURED]**

---

## Deliverable 6: Animation and motion blueprint

| Principle | Status | Evidence |
|---|---|---|
| Animation on ones (30 fps) | **Present** for camera and tweened moves | Median YDIF about 1, about 10 % duplicates **[MEASURED]** |
| Holds | **Present.** Characters hold poses for whole shots while the camera drifts | 30-frame samples **[OBSERVED]** |
| Pose-to-pose swaps | **Present.** Expressions and mouth shapes swap instantly (no in-betweens) | Dialogue stills **[OBSERVED]** |
| Ease-in / ease-out | **Present** on camera and prop moves (cubic-like ease-out) | V2 cumulative displacement 14 → 52 → 74 → 85 → 85 px over 0.17 / 0.33 / 0.67 / 1.0 s **[MEASURED]** |
| Squash and stretch | Minimal or absent on characters | **[OBSERVED]** |
| Anticipation and overshoot | Light, on props, labels and pop-ins | **[ESTIMATED]** |
| Smear or motion blur | Not seen | **[OBSERVED]** |
| Secondary action | Small: arm gestures while talking, head bob | **[ESTIMATED]** |
| Lip sync | **Simplified.** Mouth swaps between closed line, "o" and open shapes during voiced dialogue lines; the narrator has no on-screen mouth | **[OBSERVED]** |
| Blinks | Occasional; eyes swap to "^ ^" closed arcs for happy expressions | **[OBSERVED]** |
| Walks | Body translates horizontally with stick legs scissoring; the body is rigid (no bob or a small one) | **[INFERRED]** |
| Physics | Simplified cartoon. Objects pop in and out or slide with ease; stacks grow; graphs draw on | **[OBSERVED]** |

**Reproducible camera ease (fit to V2 data):** displacement d(t) = D·(1 − (1 − t/T)³), with D ≈ 85 px at 1080p and T ≈ 0.7 s (ease-out cubic). **[ESTIMATED fit]**

**Ambient drift:** scale(t) = 1 + 0.0016·t (t in seconds) over the shot, with the anchor near frame centre-top. **[MEASURED V1]**

---

## Deliverable 7: Camera and cinematography blueprint

- **Virtual 2D camera** over a flat stage. All "moves" are 2D scale and translate of the whole comp. There is no parallax between layers in the measured samples (both regions moved consistently with a single similarity transform). **[MEASURED/INFERRED]**
- **Framing types:** (a) wide stage with 2–3 characters full-body, eye-level, ground line at about 88–90 % of frame height; (b) medium close-up of one character, head plus torso, head width about 25–30 % of frame width; (c) close-up "reaction" shots; (d) top-down maps and graphs; (e) prop inserts (documents, phones, charts on paper); (f) black narration cards. **[OBSERVED]**
- **Dialogue grammar:** shot / reverse-shot and two-shots, cut on each line. **[OBSERVED]**
- **Cut timing:** hard cuts only (no dissolves seen). Mean shot 3.3–3.8 s. Rapid montage bursts of 0.13–0.4 s (V4 at 7.07–8.47 s: 8 cuts in 1.4 s). **[MEASURED]**
- **Title-card cadence:** a black card about every 15–40 s (V1 first cards at 6.7, 21.7, 37.6, 63.8 s). Each lasts about 2–4 s. **[MEASURED]**
- **Camera height:** eye level with the characters; the horizon line sits behind the torsos. **[OBSERVED]**
- **Shake:** none measurable in the samples. Stabilisation is not applicable (synthetic camera). **[MEASURED]**

---

## Deliverable 8: Colour, lighting and rendering guide

**Measured specific colours (1080p samples, 3×3 averages)**

| Element | HEX | Source |
|---|---|---|
| Outline (warm scene) | #240F00 | V2 |
| Eye / shoe black | #111110 / #0F0A0C | V2 |
| Skin, light warm | #D69C6A | Character_01 |
| Skin, pale elder | #EFC98F | Character_02 |
| Skin, worker | #CEA47D | Character_06 |
| Skin, granny (cool lit) | #BDAA95 | Character_05 |
| Hair, brown | #61361A | Character_01 |
| Hair, grey | #B3AEA7 | Character_05 |
| Red shirt | #AC2A16 (pinstripe #D87E62) | Character_01 |
| Navy shorts or overalls | #31343F / #273E69 | Characters 01 / 06 |
| Light-blue shirt | #6E90A6 | Character_06 |
| Hard-hat yellow / gold accent | #CEA729 / #C59B27 | V1 |
| Brown suit | #482E19 | Character_02 |
| Purple dress | #504457 | Character_05 |
| Warm wall / sign paper | #A87F50 / #CEA979 | V2 grocery |
| Counter wood | #6E3615 / top #B5652F | V2 |
| Cool vault wall / grout / floor | #667788 / #4E5A69 / #2D353F | V1 vault |
| Money-bag tan | #C6A56D | V1 |
| Title-card background / text | #000000 / #FFFFFF (anti-aliased) | all |

**Dominant palettes (16-colour median-cut over picture frames every 15 s, share %)**

- V1: #ECEEE6 10.4, #101C36 8.4, #C9C9B8 8.0, #A08766 7.8, #521C17 7.0, #E2BA70 6.6, #9B5B37 6.1, #C2AC85 6.0, #86C5C2 6.0, #4D6062 5.6 …
- V2: #F5F3E5 10.2, #E9E1C5 8.4, #D0B88E 8.2, #B59568 8.1, #D3D0B8 7.8, #4D3429 6.9, #665441 6.3, #131118 5.9 …
- V3: #090A11 8.5, #E9EBE3 8.2, #C3C3B3 7.5, #4C5A58 7.4, #1F2F3B 7.0, #B09983 6.6 …
- V4: #EEEDDD 8.7, #AD9F88 7.9, #CBC9BA 7.4, #4C5A57 7.3, #2F3A44 7.0, #15252D 6.9 …

**Rules**

- **Muted, desaturated vintage palette** (mean saturation 14–19 on signalstats' scale). Warm creams and off-whites (#F5F3E5 / #ECEEE6), tans and browns, slate teal-greys, and navy-blacks for night scenes. Accents are **one saturated colour per scene**: red labels and charts, money green, gold. **[MEASURED]**
- **Mood grading per topic:** biography and history leans warm sepia (V2, luma 137); crash and tech stories lean dark navy-teal with red alarm lighting (V3/V4, luma 107–110). Crash scenes use a red-tinted grade with red glows. **[MEASURED/OBSERVED]**
- **Lighting:** stylised and baked in. Background radial glows (lamp hotspots, window light), a **soft dark vignette** on every scene, a one-tone cel shade on heads and torsos (lower-right side darker, fixed regardless of scene light), and soft-edged elliptical contact shadows. No rim lights, no cast shadows on walls, no reflections, no 3D shading. **[OBSERVED]**
- **Textures:** none, apart from a very subtle paper or grain texture on some backgrounds **[ESTIMATED]**. Gradients appear only in background light pools and the vignette.

**Typography**

- **Narration cards:** a handwritten brush-script sans (looks like *Caveat Brush* / *Kalam*-type; exact font **[UNVERIFIABLE]**). White on pure black. Cap-plus-descender height about 65 px at 1080p (6 % of H). Baseline band centred at about 47 % of H. Each line is laid out horizontally centred (as the full line) and **revealed left to right, character by character**, in time with the voiceover (about 20–25 characters per second; about 2–4 new characters every 4 frames). The card clears and starts a new line at sentence or phrase breaks. **[MEASURED/OBSERVED]**
- **Chapter titles:** the same font, larger, centred, typed or popped onto black. **[OBSERVED]**
- **In-scene labels:** a hand-lettered all-caps comic font (*Bangers*/*Komika*-like) on white tags with a dark outline, slightly rotated (±3–6°). Dates ("1958", "AGE 6") are on small skewed cards with drop shadows. Money figures are in red or yellow italic caps ("$63 BILLION", "5¢ A PACK"). **[OBSERVED]**

---

## Deliverable 9: Environment and object blueprint

- **Stage layout:** side-on theatre-style sets. The floor plane occupies the bottom 8–12 % (a dark band) and the back wall fills the rest. Characters stand on the floor line. **[OBSERVED]**
- **Set types (recurring):** wood-panel interiors with wall clock and window; bank vaults with safety-deposit grids; trading floors with ticker boards; suburban houses with picket fences; offices with charts on easels; brick factories; government chambers; top-down city maps with radial roads; "graph paper" chart scenes; and space-dark backgrounds for tech or abstract ideas. **[OBSERVED]**
- **Props:** money bags with a "$" glyph, cash stacks and towers (bill bricks), Coke crates, IOUs, ballots, newspapers, phones, laptops, scales and see-saws (used for balance metaphors), calendars, price tags, red and green line charts that draw on. **[OBSERVED]**
- **Visual metaphors** are the core storytelling device: see-saws for leverage, pyramids of bricks for debt totals, towers of cash for wealth, shelves of identical loaves for supply. **[OBSERVED]**
- **Repetition:** crowds and grids are built from duplicated symbols (identical bread loaves, deposit boxes, crowd members with a colour swap). **[OBSERVED]**
- **Object styling:** the same outline weight as characters, flat fill plus one shade, and small highlight strokes on glossy items. **[OBSERVED]**

---

## Deliverable 10: Rigging and layering blueprint (proposed; INFERRED)

```
Character_XX
└── Root (ground contact, scale anchor at feet centre)
    ├── Shadow (ellipse, multiply, ~35 % opacity)
    ├── Left_Leg   (stroke, pivot at hip; FK 2 bones optional: Thigh / Lower_Leg)
    │   └── Left_Foot (half-ellipse)
    ├── Right_Leg  (same)
    │   └── Right_Foot
    ├── Back_Arm   (stroke path, pivot at shoulder; Upper_Arm / Forearm / Hand_fan)
    ├── Torso      (egg shape: fill + bottom shade band + outline + clothing details)
    │   └── Collar
    ├── Head       (pivot at bottom-centre over the collar)
    │   ├── Head_Fill + Shade_Crescent (masked to the circle)
    │   ├── Hair / Hat
    │   ├── Left_Eye, Right_Eye (oval + catch-light; blink swap)
    │   ├── Brows (rotate ±15° for emotion)
    │   ├── Glasses / Beard (optional)
    │   └── Mouth (switch layer: line_smile, line_flat, line_frown, o, open_D)
    └── Front_Arm  (stroke path, pivot at shoulder; Hand_fan)
```

- Arms and legs are **stroke paths with 2–3 vertices** (puppet pins or path animation), not shapes.
- Expressions use **switch layers** (swap) rather than morphing.
- Layer order back to front: background → shadow → legs → back arm → torso → head → front arm → props held.

---

## Deliverable 11: Machine-readable reconstruction data

See `reconstruction_data.json`. Fields that could not be measured are `null`.

---

## Deliverable 12: Master recreation prompt

> **Style: "Cash Autopsy" flat-vector finance explainer.** A 2D cartoon animation, 1920×1080, 30 fps, 16:9. Flat vector illustration with clean constant-width dark-brown/black outlines and flat colour fills with a single cel-shade tone. Muted, desaturated vintage palette of cream (#F5F3E5), tan (#D0B88E), warm brown (#4D3429), slate teal-grey (#4C5A58) and navy-black (#101C36), with one saturated accent per scene (alarm red, money green (exact value not sampled; use a muted mid green), or gold #CEA729). Soft baked radial light pools and a gentle dark vignette. No textures, no 3D, no realistic lighting.
>
> **Characters:** cute minimalist "bean" people. A large perfect-circle head (44 % of total height, 2.24 heads tall overall) with a lower-right darker skin crescent. Two small vertical black oval eyes with a white catch-light, thin arched eyebrows, a single thin curved mouth line, **no nose, no ears, no neck**. Hair is a simple cap shape. The torso is a rounded egg shape the same colour as the clothing, about 0.8 head-widths wide, with a darker bottom band. **Arms and legs are extremely thin, straight, constant-width black stick lines** (stroke width = 3.3 % of head width, exactly twice the outline width). Two parallel vertical stick legs with no knees end in small black half-oval shoes. Stick arms come from the torso sides and end in tiny 3–5-line stick-finger hands. A soft elliptical contact shadow sits under the feet. Characters differ only by hair, hats, glasses, beards and clothing colour.
>
> **Scenes:** side-on stage sets (wood-panel offices, bank vaults, trading floors, suburban streets, maps, chalk-style charts). The floor band is in the bottom 10 %. Hand-lettered comic all-caps labels sit on slightly rotated white tags for dates, ages and dollar amounts (red or yellow for money).
>
> **Motion:** puppet cut-out animation. Characters hold poses with instant expression and mouth swaps for dialogue. There is a continuous slow 2D camera push-in (about 0.15 % per second), occasional ease-out cubic camera moves of 0.5–1 s, hard cuts every 2–4 s, and props popping in with slight overshoot. Charts draw on.
>
> **Narration cards:** interleave pure black (#000000) full-screen cards where white handwritten brush-script text types on letter by letter in sync with the narrator, centred at 47 % of frame height, about 6 % of H tall.
>
> **Audio:** one calm, wry male narrator plus short voiced back-and-forth character lines, over a low music bed. Master at −14 LUFS.

**Short AI-video prompt (per shot):**
`flat 2D vector cartoon, minimalist bean-shaped character with large round head, tiny black oval eyes, no nose, egg-shaped body in [clothing], extremely thin straight black stick arms and legs, tiny black oval shoes, soft ground shadow, muted vintage cream-and-brown palette, clean thin dark outlines, flat cel shading, side-on stage set of [location], slow push-in camera, 16:9, 30fps, explainer-animation style`

---

## Deliverable 13: Negative prompt

`thick arms, thick legs, muscular limbs, skin-coloured limbs, tapered limbs, visible knees, elbows drawn as joints, realistic anatomy, realistic proportions, long neck, nose, ears, detailed eyes with iris, eyelashes, big anime eyes, five-finger gloved hands, oversized hands, mitten hands, detailed fingers, variable stroke thickness, sketchy lines, brush texture on characters, painterly, watercolor, 3D render, CGI, clay, plastic shading, specular highlights, rim light, realistic cast shadows, ambient occlusion, gradients on characters, photorealism, high saturation neon palette, rainbow colors, lens flare, depth of field blur, motion blur, smear frames, character identity drift, inconsistent head size, oval head, square head, limb duplication, missing limbs, extra arms, morphing, flickering, boiling lines, camera shake, handheld camera, fast whip pans, dutch angle, background inconsistencies, cluttered textures, watermark, subtitles burned into scenes, real photographs of people`

---

## Deliverable 14: Reconstruction and validation checklist

| # | Criterion | Target | Method |
|---|---|---|---|
| 1 | Head is a circle | aspect 0.97–1.03 | Fit an ellipse to the head contour |
| 2 | Limb / head-width ratio | 0.030–0.037 | Run-length scan perpendicular to the limb |
| 3 | Limb / outline ratio | 1.8–2.2 | Same scans |
| 4 | Total height / head width | 2.1–2.4 | Bounding box |
| 5 | Eye spacing / head width | 0.26–0.30 | Blob centroids |
| 6 | No nose or ears present | 0 extra facial features | Visual |
| 7 | Palette match | mean ΔE2000 < 6 against the Deliverable 8 palette | 16-colour median cut, then nearest-match ΔE |
| 8 | Saturation | signalstats SATAVG 13–20 | ffmpeg signalstats |
| 9 | Shot rhythm | mean shot 3.2–3.9 s; 15–19 cuts per minute | ffmpeg scdet (threshold 8) |
| 10 | Title-card share | 7–14 % of runtime, 2–3 s median | YMAX > 150 & YAVG < 25 & SAT < 4 |
| 11 | Motion on ones | duplicate frames 8–14 %, median YDIF 0.8–1.6 | signalstats YDIF |
| 12 | Camera drift | 0.1–0.2 %/s zoom in holds | Phase correlation between frames n and n + 30 |
| 13 | Loudness | −14 ± 0.5 LUFS, LRA ≤ 2.5 LU | ebur128 |
| 14 | Structure similarity | SSIM ≥ 0.85, LPIPS ≤ 0.15 on matched stills | skimage / lpips |
| 15 | Silhouette | IoU ≥ 0.9 against a reference character mask | Threshold plus IoU |
| 16 | Identity consistency | Same head diameter ± 2 % within a shot | Per-frame contour fit |

Limits: SSIM and PSNR only make sense for frame-matched recreations. For new videos in the style, use criteria 1–13 (style metrics), not pixel metrics. LPIPS captures style better than PSNR. Colour ΔE should be computed on flat-fill regions to avoid anti-aliasing and compression contamination.

---

## Narrative and script style (from the V2 transcript, about 2,225 words in 12:13, about 182 wpm)

- **Cold open on a striking paradox or contrast** (death, wealth vs frugal habit, "$150 billion … two sausage patties"). Then "Here's the strange part." Then the **central question** ("So how does a shy paperboy … turn $100 into $150 billion?").
- **Chronological story beats** with exact numbers, dates and prices spoken in full ("thirty-one thousand five hundred dollars").
- **Constant micro-dialogues:** after each fact, 2–6 lines of quick voiced banter between cartoon characters that restate the fact as a joke ("You deducted your bicycle?" / "It's a business expense." / "And your watch?" / "I deliver on time.").
- **Lessons compressed to two words** ("Sit still.", "Focus.", "Free puff.").
- **Explainer device:** "Here's the trick. Step one … Step two … Step three …".
- **Callbacks** (the paperboy later buys the newspaper; the janitor's building is later bought).
- **Ending:** a quantified payoff ("$1,000 in 1965 → $55 million") plus a callback to the cold open ("He kept the house, the car, and the cup of change for breakfast.").
- Short sentences, simple words, dry humour, no hype words, no direct "smash that like button" in the body.
