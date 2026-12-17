# pillars_p007_adam_abraham: sources

"Adam to Abraham: who was alive at the same time?" A $0 3D timeline Short (Blender, code-drawn), ~2 min: the **length test** from `docs/research/virality-deep-dive-2026-12-16.md` §5 rank 3, topic T1 (Genesis 5 is a proven cluster: Quiet With God 5.7M, BELIEFCLIPS). Restructured on 2026-12-16 to `docs/research/why-they-went-viral-2026-12-16.md` §4: the hook "Adam was still alive when Noah's father was born. How is that possible?" at 0 s; Adam's death year is held back; Methuselah is the second open loop; the 56-year reveal and the four-lives chain come in the last third; a line turned to the viewer.

**Hook rework (2026-12-17, owner: opening and 12–18 s too dark and slow):** brighter world (data.json "sky"/"floor"/"exposure", read by `tools/pillars/timeline.py`), Adam's and Lamech's bars 3/4 grown on frame 1, and 11.9–17.9 s is a tracking shot down the whole line (rows Shem → Terah and Abram on the Terah-130 reading grow in at 12.3–14.8 s; all reset at 17.2 s); see `make_data.py`. The first word moves to 0.05 s and a2's second sentence becomes "Genesis' Hebrew numbers say so." (accuracy hedge; `rehook_audio.py`); frame 1 adds "BY GENESIS' HEBREW NUMBERS". The whole Short was re-rendered (`--step 2 --scale 0.6 --samples 6`).

## Scripture (explicit text)
Checked against the WEB (`data/bible/engwebp_vpl.txt`) with `tools/scripture.py` on 2026-12-16 (`OK: 6 scripture quotations verified verbatim`, both scripts). Cards checked by hand: Genesis 9:28, 11:26 and 5:5 are quoted whole.

Ages used (WEB, Hebrew/Masoretic numbers): Genesis 5:3–32 (father's age at the son's birth and the total), 7:6 (Noah 600 at the flood), 9:28–29, 11:10–26, 11:32 (Terah 205), 12:4 (Abram 75 leaving Haran), 25:7 (Abraham 175); Acts 7:4 ("From there, when his father was dead, God moved him into this land").

## Our arithmetic (computed and asserted in `make_data.py`; year 0 = Adam's creation; the list read as continuous)

| Man | Born (year) | Died (year) | Check |
|---|---|---|---|
| Adam | 0 | 930 | Gen 5:5 |
| Seth | 130 | 1042 | 130 (5:3) |
| Enosh | 235 | 1140 | +105 |
| Kenan | 325 | 1235 | +90 |
| Mahalalel | 395 | 1290 | +70 |
| Jared | 460 | 1422 | +65 |
| Enoch | 622 | 987 (taken, 5:24) | +162 |
| Methuselah | 687 | 1656 | +65; 687 + 969 = 1656 |
| Lamech | 874 | 1651 | +187 |
| Noah | 1056 | 2006 | +182; flood at 1056 + 600 = 1656; + 350 = 2006 |
| Shem | 1558 | 2158 | 100 years old "two years after the flood" (11:10) → born 1656 + 2 − 100 = 1558; + 600 (100 + 500, 11:11) |
| Arpachshad … Nahor | 1658 … 1849 | | 11:12–25 |
| Terah | 1878 | 2083 | Nahor 29 at Terah's birth; 205 years (11:32) |
| Abram, reading 1 (Terah 70, 11:26) | 1948 | 2123 | |
| Abram, reading 2 (Terah 130: 205 − 75, from 11:32 + 12:4 + Acts 7:4) | 2008 | 2183 | |

Claims in the narration, each checked twice (by hand and by `assert` in `make_data.py`):
- Lamech born 874; Adam died 930 → **56 years** at the same time (930 − 874).
- Every man from Seth to Lamech was born before 930; Noah (1056) is the first in the line born after Adam died (not said; visible in the bars).
- Methuselah 969 years; his years end in 1656, **the flood year** (187 + 182 + 600 = 969 from his birth). "The Bible doesn't say how he died" is said.
- Adam and Methuselah overlap 930 − 687 = **243 years** (on screen at 107–111 s).
- Shem born **98 years before the flood** (1656 − 1558); overlapped Methuselah 98 years; lived **600 years**.
- Reading 1: Abram 1948 → Noah (d. 2006) alive for Abram's first **58 years**; Shem (d. 2158) outlives Abraham (d. 2123).
- Reading 2: Abram 2008 → **Noah died 2 years before** Abram's birth.
- Either way Shem was alive for **at least the first 150 years** of Abraham's life (2158 − 2008).
- "Four lives reach from Adam to Abraham: Adam, Methuselah, Shem, and Abraham": Adam–Methuselah 243 years, Methuselah–Shem 98, Shem–Abraham ≥150. The text gives overlapping years, not meetings; we never say they met.

## Interpretation, said out loud
- "We'll use the Hebrew ages most Bibles follow, and count the years from Adam's creation."
- "That assumes no gaps in the lists, which scholars debate. And the Greek Septuagint numbers differ." (The Septuagint gives larger ages at fatherhood, e.g. Adam 230 at Seth's birth, and adds a second Cainan between Arpachshad and Shelah, as Luke 3:36 does; on its numbers these overlaps shrink or vanish. The Samaritan Pentateuch differs again.)
- The two readings of Abram's birth year are both given; the chip names Acts 7:4.

## Build ($0, all local)
1. `python3 tools/scripture.py episodes/pillars/p007_adam_to_abraham/script.json` (and `script_tt.json`)
2. `python3 tools/narrate.py episodes/pillars/p007_adam_to_abraham --out short_narration --speed 1.12 --tight` (Kokoro bm_george, as p004); TikTok `--script script_tt.json --out short_narration_tt` (last line "Follow for the next timeline.")
3. `python3 tools/align_words.py …` in `build/` (both)
4. `python3 episodes/pillars/p007_adam_to_abraham/make_data.py` → `data.json` (years, bar timings, markers, overlaps, camera)
5. SFX timings copies (chimes at 40.4 s the flood, 101.8 s "fifty-six years", 110.5 s the chain), `tools/music.py`, `tools/sfx_mix.py --events ark` (as p006)
6. `blender -b -P tools/pillars/timeline.py -- episodes/pillars/p007_adam_to_abraham/data.json FRAMES --step 2 --scale 0.6 --samples 6`
7. `python3 tools/pillars/long_finish.py episodes/pillars/p007_adam_to_abraham FRAMES deliverables/review/videos/pillars_p007_adam_abraham.mp4 --variant yt` (and `tt`)
8. QC: `tools/pillars/qc.py`, `tools/pillars/asr_check_long.py` → `qc.json`
