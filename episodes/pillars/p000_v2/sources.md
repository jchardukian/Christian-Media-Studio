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
No faces or AI images: labels, numbers and small emblems made from 3D primitives (tablets, globe, star, light beam, tent, scroll, tree, ark, hourglass).

## Build (all $0, code only)

- `blender -b -P tools/pillars/pillars.py -- episodes/pillars/p000_v2/data.json FRAMES_DIR --samples 8` (Blender 4.0 Eevee, CPU/software GL, 1080x1920, 30 fps; 2 parallel processes, frames 1-325 and 326-650)
- `python3 tools/pillars/finish.py episodes/pillars/p000_v2/data.json FRAMES_DIR deliverables/review/videos/pillars_p000_v2.mp4` (hook header "969 YEARS", end caption, original music bed, 2 chimes, -14 LUFS)
- `python3 tools/pillars/qc.py VIDEO CONTACT.png` → `qc.json`, `qc_contact.jpg`

## Changes from the look test
- Glide slowed: 1.6 s per pillar (was 1.0 s), and the camera eases at each label (dwell 0.5), so each name and number holds still in frame for over a second.
- Frame 1 leads with the number: the header now opens with "969 YEARS" in large type, then "Who Lived the Longest?" (over the moving scene, no text card).
- Finale: the long plain-shaft tilt is shorter (base shot dropped), and the hero pillar carries a ruler (100 YRS … 800 YRS) to read while the camera climbs it.
- Dust specks are smooth spheres kept at least ~1.5 m from the camera (the near specks read as hexagons before).
- "Ruler" ticks are a scale guide only: tick heights are proportional, same scale as the pillars.
