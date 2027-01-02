# pillars_p009_adam_to_80 (verse v026): sources

"If Adam lived 930 years, why do we only live to 80?" A $0 3D Short in the p000 lifespans look (our best-reach Short), with narration from 0.05 s. Script and plan: `episodes/verse/v026.json` (viral slate, `docs/viral-slate-2026-12-18.md` §3). Same question as BELIEFCLIPS' 3.8M Short; our own script, picture and answer.

## Scripture (WEB, `data/bible/engwebp_vpl.txt`; `tools/scripture.py` OK, 4 quotations; every number read from the text and asserted in `make_data.py`)

| Ref | WEB text (the part used) | On screen |
|---|---|---|
| Genesis 5:5 | "All the days that Adam lived were nine hundred thirty years, then he died." | ADAM tower, 930; hook text |
| Genesis 9:29 | "All the days of Noah were nine hundred fifty years, and then he died." | NOAH tower, 950 |
| Genesis 11:10–11 | "Shem was one hundred years old when he became the father of Arpachshad two years after the flood." / "Shem lived five hundred years after…" | SHEM tower, 600 (100 + 500) |
| Genesis 25:7 | "…one hundred seventy-five years." | ABRAHAM tower, 175 |
| Deuteronomy 34:7 | "Moses was one hundred twenty years old when he died." | MOSES tower, 120 |
| Genesis 6:3 | "…so his days will be one hundred twenty years." | card (label), the gold line at height 120 |
| Psalm 90:10 | "The days of our years are seventy, or even by reason of strength eighty years…" | THE VERSE card; the glowing 80 pillar; "70–80 YEARS" |
| Psalm 90:1 (heading) | "A Prayer by Moses, the man of God." | narration "Its heading names who wrote it. Moses."; pill "PSALM 90'S HEADING · BY MOSES" |

## Accuracy notes
- Shem 600 = 100 + 500 (Gen 11:10–11). Shem was born before the Flood (100 years old "two years after the flood"), so the narration says "His son Shem", never "after the Flood, Shem".
- Gen 6:3 is labelled as debated, in the narration ("Readers still debate whether that meant a lifespan.") and on screen ("A LIFESPAN LIMIT? / OR 120 YEARS UNTIL THE FLOOD?"). We don't pick a reading. Gen 6:3 says "The LORD said"; the narration's "God had said" names the same speaker.
- Psalm 90's author comes from its heading ("A Prayer by Moses"), and the narration says exactly that ("Its heading names who wrote it").
- The numbers are the Hebrew (Masoretic) text, as in the WEB; the Greek Septuagint differs for some patriarchs (in the description).
- Tower heights are to scale: height proportional to years (1 year = 2.05 cm; Noah 950 = 19.5 m). The Psalm 90:10 pillar is 80.
- The 80 pillar is the Psalm's upper figure ("or even by reason of strength eighty"); the hook's "only live to 80" is the video's question, answered with the Psalm's own words (70–80).

## Picture
The p000 pillars scene (dusk desert, tinted stone/metal pillars with navy name plates, Nunito numbers, framed pictures on the caps), in Bible order instead of by size (`keep_order`): Adam, Noah, a band of water for the Flood, Shem, Abraham, Moses, then a short glowing white pillar for Psalm 90:10 with a code-drawn plaque ("OUR DAYS · PSALM 90:10", `plaque_ps90.png`, made by `make_data.py`). Portraits: the existing AI illustrations (race001 Adam, Noah, Abraham, Moses; `episodes/pillars/portraits/Shem.png`, already used on p000_v2). No new picture was made or bought. A thin gold line at the height of 120 runs from Moses back to Adam under Genesis 6:3.

## Build ($0, all local)
1. `python3 tools/scripture.py episodes/pillars/p009_adam_to_80/script.json` (OK, 4)
2. `python3 tools/narrate.py episodes/pillars/p009_adam_to_80 --out short_narration_raw --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7` (Kokoro bm_george, the verse house settings), then `place_beats.py` (lead-in 0.25 → 0.05 s)
3. `python3 tools/align_words.py short_narration.wav short_narration_timings.json short_words.json` (in `build/`)
4. `python3 make_data.py` (numbers, plaque, camera keys from the word times) and `python3 make_overlay.py` (2D text + sound cues)
5. `short_narration_pad.wav` = the narration padded to 36.73 s; `python3 tools/music.py episodes/pillars/p009_adam_to_80 --timings short_timings_sfx.json`; `python3 tools/sfx_mix.py episodes/pillars/p009_adam_to_80 --timings short_timings_sfx.json --narration short_narration_pad.wav --events ark`
6. `blender -b -P tools/pillars/pillars.py -- episodes/pillars/p009_adam_to_80/data.json FRAMES --scale 0.6 --samples 16` (two processes, frames 1–551 and 552–1102)
7. `python3 tools/pillars/noahyear_finish.py episodes/pillars/p009_adam_to_80 FRAMES OUT.mp4 --variant yt|tt`
8. Short cut: `python3 make_bcut.py deliverables/review/videos/verse_v026_v1_tt.mp4 deliverables/review/videos/verse_v026_v1_short_tt.mp4`
9. QC: `python3 qc_v026.py` → `qc.json`, `qc_contact.jpg`. Frames deleted after the encode.
