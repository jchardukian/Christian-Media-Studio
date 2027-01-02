# pillars_p005_noahyear: sources

"It rained 40 days. But how long was Noah in the ark?" A $0 3D Short (Blender, code-drawn, no AI pictures), ~25 s length test (docs/research/virality-deep-dive-2026-12-16.md §2 P5). Hook and structure follow docs/research/why-they-went-viral-2026-12-16.md §4 (question at 0 s, answer held to the end, one card in the first 10 s, ends on a line to the viewer).

## Scripture (WEB, `data/bible/engwebp_vpl.txt`; `tools/scripture.py` OK on 2026-12-16; every card checked by hand as an exact substring)

| Ref | WEB text | Used |
|---|---|---|
| Genesis 7:11 | "In the six hundredth year of Noah’s life, in the second month, on the seventeenth day of the month, on that day all the fountains of the great deep burst open, and the sky’s windows opened." | Narration "It began in the second month, the seventeenth day."; chip "600TH YEAR · MONTH 2 · DAY 17" |
| Genesis 7:12 (and 7:4) | "It rained on the earth forty days and forty nights." | Hook, first words: "It rained forty days." Counter DAY 1 → 40 "IT RAINED", then "IN THE ARK: ?" with "RAIN: 40 DAYS (GENESIS 7:12)" (lead 2026-12-16: keep rain and time-in-ark distinct) |
| Genesis 7:24 | "The waters flooded the earth one hundred fifty days." | Narration verbatim + card 1; counter 40 → 150 |
| Genesis 8:3–5 | waters recede after 150 days; the ship rests in the 7th month, 17th day, on Ararat's mountains; mountain tops seen in the 10th month | Picture only (the water goes down, the ark settles on a mountain). Not narrated (no time) |
| Genesis 8:13 | "In the six hundred first year, in the first month, the first day of the month, the waters were dried up from the earth…" | Gives the year (601) for 8:14; strip label "601" |
| Genesis 8:14 | "In the second month, on the twenty-seventh day of the month, the earth was dry." | Narration paraphrase "The earth was dry the next year, second month, twenty-seventh day."; card 2 verbatim |
| Genesis 8:16 | "“Go out of the ship, you, your wife, your sons, and your sons’ wives with you." | Card 3 (verbatim, opening quote mark dropped) under the viewer line "Over a year of waiting, inside, for one word from God." |
| Genesis 8:18 | "Noah went out, with his sons, his wife, and his sons’ wives with him." | Picture: eight figures walk out of the door (8 people: also 1 Pet 3:20). Faceless, illustration |

The WEB calls the ark "the ship"; cards keep the WEB word, narration says "ark" in its own words.

## The count (checked twice, independently)
- Start: year 600, month 2, day 17 (7:11). End: year 601, month 2, day 27 (8:13–14). Same month number one year later, 27 − 17 = 10 days later: **one year and ten days on the Bible's own calendar**. Narration: "In the ark, by Genesis' own dates, a year and ten days." On screen: "1 YEAR + 10 DAYS · IN THE ARK · BY GENESIS' OWN DATES".
- 150 days (7:24; 8:3) fits 2/17 → 7/17 (8:4) = 5 months, i.e. 30-day months. The counter "DAY 150" counts from the start of the flood, as 7:24 / 8:3–4 read.
- **No total of days is claimed in the video.** In days it depends on the calendar: about 370 days if every month had 30 days (12 × 30 + 10), about 375 on a 365-day year, nearer 364 on a lunar year. Description says "about 370 days if the months were 30 days (an assumption)".
- **When Noah went in:** God gave seven days' warning (7:4, 7:10), and 7:7 has Noah going in "because of the floodwaters"; 7:13 says they entered "in the same day" the flood began. So the video counts from 7:11 (the flood's start) and does not claim the family were inside 7 extra days.
- "Over a year of waiting, inside, for one word from God": 8:15–16 is God's word to go out; Noah had already opened the covering and seen dry ground (8:13). The line is our application, not a claim that Noah heard nothing for a year.

## Picture (illustration, not a reconstruction)
The p003 ark model (300 × 50 × 30 cubits at 18 in; `tools/pillars/ark.py`), afloat on a code-drawn sea: storm and rain → calm, grey sea → the water goes down and the ark settles on a mountain ridge → dawn, the ground dries → the door opens and eight faceless figures walk out. Weather, light, terrain, the ramp door and the figures are ours.

## Build ($0, all local)
1. `python3 tools/scripture.py episodes/pillars/p005_noah_year/script.json`
2. `python3 tools/narrate.py episodes/pillars/p005_noah_year --out short_narration_raw --speed 1.12 --tight --pause_sentence 0.15 --tail 0.8` (Kokoro bm_george, speed 1.12 as p004), then `python3 episodes/pillars/p005_noah_year/place_beats.py` places each beat at a fixed time (first word at 0.05 s; the 3D was rendered to these times) → `short_narration.wav` (24.5 s)
3. `python3 tools/align_words.py short_narration.wav short_narration_timings.json short_words.json` (in `build/`)
4. `build/short_timings_sfx.json` (duration 24.5, "ark_sfx" cues: thunder at the two lightning flashes, a whoosh on each cut and a low rain wash, chimes at 6.9 s (DAY 150) and 17.7 s (the reveal), a thud as the door lands); `short_narration_pad.wav` = the placed narration
5. `python3 tools/music.py episodes/pillars/p005_noah_year --timings short_timings_sfx.json` (original, FluidSynth)
6. `python3 tools/sfx_mix.py episodes/pillars/p005_noah_year --timings short_timings_sfx.json --narration short_narration_pad.wav --events ark`
7. `blender -b -P tools/pillars/noahyear.py -- episodes/pillars/p005_noah_year/data.json FRAMES --scale 0.6`
8. `python3 tools/pillars/noahyear_finish.py episodes/pillars/p005_noah_year FRAMES deliverables/review/videos/pillars_p005_noahyear.mp4 --variant yt` (and `--variant tt` → `_tt.mp4`)
9. QC: `tools/pillars/qc.py` + `asr_check.py` → `qc.json`. Frames deleted after the encode.
