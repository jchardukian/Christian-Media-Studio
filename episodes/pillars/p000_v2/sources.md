# pillars_p000_v2: sources

v2 of the p000 pillars Short (same content as the look test, slowed so every name can be read). Pillar height is proportional to the number. On screen the topic is called "biblical lifespans" (Moses is in Deuteronomy, not Genesis).
Every biblical number was checked verbatim against the World English Bible (`data/bible/engwebp_vpl.txt`) with `tools/scripture.py` on 2026-12-13 (re-checked for v2).

| Pillar | Years | Reference | WEB text | Note |
|---|---|---|---|---|
| Jeanne Calment | 122 | (not biblical) | 21 Feb 1875 to 4 Aug 1997, 122 years 164 days | Modern record: the oldest person whose age is fully documented (Guinness World Records). Shown only for scale and labelled MODERN RECORD on the pillar. |
| Moses | 120 | Deuteronomy 34:7 | Moses was one hundred twenty years old when he died. His eye was not dim, nor his strength gone. |  |
| Abraham | 175 | Genesis 25:7 | These are the days of the years of Abraham’s life which he lived: one hundred seventy-five years. |  |
| Enoch | 365 | Genesis 5:23–24 | All the days of Enoch were three hundred sixty-five years. Enoch walked with God, and he was not found, for God took him. | Enoch did not die in the usual way: "God took him" (5:24), so 365 is his years on earth. |
| Shem | 600 | Genesis 11:10–11 | This is the history of the generations of Shem: Shem was one hundred years old when he became the father of Arpachshad two years after the flood. Shem lived five hundred years after he became the father of Arpachshad, and became the father of more sons and daughters. | 100 years old two years after the flood + 500 more years = 600. |
| Lamech | 777 | Genesis 5:31 | All the days of Lamech were seven hundred seventy-seven years, then he died. | Lamech, the father of Noah (Seth's line), not Lamech of Gen 4. |
| Adam | 930 | Genesis 5:5 | All the days that Adam lived were nine hundred thirty years, then he died. |  |
| Noah | 950 | Genesis 9:29 | All the days of Noah were nine hundred fifty years, and then he died. |  |
| Methuselah | 969 | Genesis 5:27 | All the days of Methuselah were nine hundred sixty-nine years, then he died. | The longest life recorded in the Bible. |

Order on screen (ascending): Moses 120, Calment 122, Abraham 175, Enoch 365, Shem 600, Lamech 777, Adam 930, Noah 950, Methuselah 969.
Before the 2026-12-13 re-render: no faces or AI images, only labels, numbers and small emblems made from 3D primitives (tablets, globe, star, light beam, tent, scroll, tree, ark, hourglass).

## Build (code; $0 apart from the pictures below)

- `blender -b -P tools/pillars/pillars.py -- episodes/pillars/p000_v2/data.json FRAMES_DIR --samples 8` (Blender 4.0 Eevee, CPU/software GL, 1080x1920, 30 fps; 2 parallel processes, frames 1-325 and 326-650)
- `python3 tools/pillars/finish.py episodes/pillars/p000_v2/data.json FRAMES_DIR deliverables/review/videos/pillars_p000_v2.mp4` (hook header "969 YEARS", end caption, original music bed, 2 chimes, -14 LUFS)
- `python3 tools/pillars/qc.py VIDEO CONTACT.png` → `qc.json`, `qc_contact.jpg`

## Changes from the look test
- Glide slowed: 1.6 s per pillar (was 1.0 s), and the camera eases at each label (dwell 0.5), so each name and number holds still in frame for over a second.
- Frame 1 leads with the number: the header now opens with "969 YEARS" in large type, then "Who Lived the Longest?" (over the moving scene, no text card).
- Finale: the long plain-shaft tilt is shorter (base shot dropped), and the hero pillar carries a ruler (100 YRS … 800 YRS) to read while the camera climbs it.
- Dust specks are smooth spheres kept at least ~1.5 m from the camera (the near specks read as hexagons before).
- "Ruler" ticks are a scale guide only: tick heights are proportional, same scale as the pillars.

## Pictures on the pillars (2026-12-13 re-render)

Owner feedback: the pillars "all look the same, just a gold race". Each pillar now carries a framed picture standing on its cap, flush with the front face, and its own stone/metal tint (left to right: marble, iron, lapis, silver, verdigris, porphyry, jade, bronze, gold (hero)). Pictures are emissive in the render so they read on a phone; no halo over the evil king or the idol (p001/p002); the emblems are gone where a picture stands.

New images: 3 × $0.08 = **$0.24**, generated once each, no retries (fal.ai, the same image model as the race portraits, via `tools/fal_gen.py image OUT "prompt" --ar 1:1`; ledger `episodes/_lab/ai_test/ledger.json`). Raw 1024x1024 files are in `episodes/pillars/portraits/raw/`; `episodes/pillars/portraits/make_pictures.py` cuts the 640x640 squares ($0 to re-run). Each was checked by eye: no text, no extra limbs, era-appropriate dress and setting.

| Pillar | Picture file | Source | Cost |
|---|---|---|---|
| Moses | `episodes/race001/portraits/Moses.png` | reused race001 portrait (already paid) | $0 |
| Jeanne Calment | `episodes/pillars/portraits/ModernRecord.png` | plain navy plaque drawn in code (globe line icon, "MODERN RECORD 1875–1997"): a real modern person, so no face and no generated likeness | $0 |
| Abraham | `episodes/race001/portraits/Abraham.png` | reused race001 portrait (already paid) | $0 |
| Enoch | `episodes/race001/portraits/Enoch.png` | reused race001 portrait (already paid) | $0 |
| Shem | `episodes/pillars/portraits/Shem.png` (raw `raw/Shem.png`) | generated, prompt below | $0.08 |
| Lamech | `episodes/pillars/portraits/Lamech.png` (raw `raw/Lamech.png`) | generated, prompt below | $0.08 |
| Adam | `episodes/race001/portraits/Adam.png` | reused race001 portrait (already paid) | $0 |
| Noah | `episodes/race001/portraits/Noah.png` | reused race001 portrait (already paid) | $0 |
| Methuselah | `episodes/pillars/portraits/Methuselah.png` (raw `raw/Methuselah.png`) | generated, prompt below | $0.08 |

Prompts (verbatim):

- **Shem**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. Noah's son Shem as a strong patriarch in his prime, dark beard with first streaks of grey, steady earnest eyes, layered brown wool mantle, mountains of Ararat and weathered timber softly blurred behind (Genesis 11:10).
- **Lamech**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. Lamech, Noah's father, an old farmer-patriarch, grey beard, weathered sun-darkened face, weary but hopeful eyes, plain coarse brown robe, ploughed fields at dusk softly blurred behind (Genesis 5:29).
- **Methuselah**: Photoreal cinematic portrait, head and shoulders, ancient Near-Eastern dress, warm late-afternoon light, shallow depth of field, softly blurred background, natural skin texture, no text, no letters, square 1:1, face centred. An extremely old patriarch from before the flood, very long flowing white beard and white hair, deeply lined gentle face, patient wise eyes, plain undyed wool robe and mantle, rolling hills at dusk softly blurred behind (Genesis 5:27).

Numbers: every label shows its real final number from the moment it is visible (no count-up, so no intermediate values such as "7" for Goliath). The hero shows "???" until the camera finds its top (the second chime), then its real number.
