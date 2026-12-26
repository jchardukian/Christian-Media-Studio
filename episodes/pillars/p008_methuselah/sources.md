# pillars_p008_methuselah: sources

"Methuselah died the year of the Flood." A $0 3D Short (Blender, code-drawn, no AI pictures), ~25 s length test (docs/research/virality-deep-dive-2026-12-16.md §2 P5). Structure follows docs/research/why-they-went-viral-2026-12-16.md §4 (the claim and "Do the math" at 0 s, the proof held to the end, ends on a question to the viewer).

**Hook rework (2026-12-17, owner: weak hook):** now "The Bible's oldest man died the year of the Flood. Did he drown?" at 0.05 s, answered last: "Did he drown? The Bible never says how he died." Frame 1 adds "BY GENESIS' HEBREW AGES" (the Flood-year match holds only on the Masoretic numbers; the Septuagint would put his death 14 years after). "Oldest man in the Bible": 969 years (5:27) is the longest age the Bible gives. The longer hook moved everything after it 0.6 s later (`place_beats.py`; data.json, overlay and SFX cues shifted; 25.8 s) and the whole Short was re-rendered.

## Scripture (WEB, `data/bible/engwebp_vpl.txt`; `tools/scripture.py` OK on 2026-12-16; cards checked by hand)

| Ref | WEB text | Used |
|---|---|---|
| Genesis 5:25 | "Methuselah lived one hundred eighty-seven years, then became the father of Lamech." | Card 1 (verbatim); narration "At a hundred eighty-seven, Methuselah had Lamech."; gold block "187" |
| Genesis 5:28–29 | "Lamech lived one hundred eighty-two years, then became the father of a son. He named him Noah, …" | Narration "At a hundred eighty-two, Lamech had Noah."; teal block "+182" |
| Genesis 7:6 | "Noah was six hundred years old when the flood of waters came on the earth." | Narration "Noah was six hundred when the flood came."; blue block "+600" |
| Genesis 5:27 | "All the days of Methuselah were nine hundred sixty-nine years, then he died." | Narration verbatim + card 2 (the reveal); the gold 969 tower |

## The arithmetic (checked twice)
- 187 + 182 = 369 (Methuselah's age when Noah was born); 369 + 600 = 969 (his age in the Flood year) = 969 (5:27). The renderer asserts 187 + 182 + 600 == 969.
- Ages are whole years, so "the same year" is as precise as the text allows (7:11 also says "in the six hundredth year of Noah's life").
- Lamech (777 years, 5:31) died 5 years before the Flood (187 + 777 = 964); not used on screen.

## Interpretation, labelled
- **The Bible never says Methuselah died in the Flood**, or before or after the waters came in that year. Narration: "It never says how he died." Description says it plainly.
- **These are the Hebrew (Masoretic) numbers**, used by the WEB and most English Bibles. On screen: chip "HEBREW (MASORETIC) NUMBERS". The Greek Septuagint gives different ages (in most manuscripts Methuselah 167 at Lamech's birth, Lamech 188 at Noah's), which would put his death 14 years after the Flood; said in the description.

## Picture
Two towers in the pillars' look (dusk desert): left, stacked 187 (gold) + 182 (teal) + 600 (blue); right, Methuselah's 969 (gold); 1 year = 6 cm, so both end at 58.1 m. A gold line marks the Flood year and the water rises exactly to it. The hook is a flash-forward of the finished right tower with the water rising.

## Build ($0, all local)
Same as p005 (narration bm_george 1.12 with 0.20 s lead trimmed; align; timings + "ark_sfx"; music.py; sfx_mix.py --events ark), then `blender -b -P tools/pillars/methuselah.py -- episodes/pillars/p008_methuselah/data.json FRAMES --scale 0.6` and `python3 tools/pillars/noahyear_finish.py episodes/pillars/p008_methuselah FRAMES OUT.mp4 --variant yt|tt`. QC with `tools/pillars/qc.py` + `asr_check.py`.
