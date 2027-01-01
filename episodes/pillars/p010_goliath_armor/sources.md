# pillars_p010_goliath: sources

"Goliath's coat: 5,000 shekels. How heavy is that?" A $0 3D object-mystery Short (Blender, code-drawn, no AI pictures, local Kokoro voice), modelled on p006 (the Ark of the Covenant, 77.5% stayed to watch, the channel's best) and p008 (25.8 s): a question title that is also frame 1 and the first spoken line (0.05 s), the answer held back and then shown, a reveal (David's answer) last. Owner approval 2027-01-01: "keep putting out videos that are going to have swipe rate over 70%… they're free". Zero spend.

**Long cut (2027-01-01):** the coordinator's Ark retention data (1:44 watched of 2:06, 82.7%) → 90–130 s with the answer held to the last third. This cut is 112.8 s; the ≈ 125 LB reveal lands at 78.8 s (70%). Ending "Subscribe / Follow for the next Bible mystery." Frame 1 and first spoken line (0.05 s): "Goliath's coat: 5,000 shekels. How heavy is that?"

Numbering: `p009` is already used (`p009_adam_to_80`, verse v026), so this is p010 and the bronze Sea is p011.

## Scripture (WEB, `data/bible/engwebp_vpl.txt`; `tools/scripture.py` OK 2027-01-01)

| Ref | WEB text | Used |
|---|---|---|
| Leviticus 11:9 | "…whatever has fins and scales in the waters…" (*qasqeset*, scales) | background for "a coat of scales" (1 Sam 17:5 *shiryon qasqassim*); not quoted on screen |
| 1 Samuel 17:16 | "The Philistine came near morning and evening, and presented himself forty days." | read aloud + card |
| 1 Samuel 17:39 | "“I can’t go with these, for I have not tested them.” Then David took them off." | read aloud + card |
| 1 Samuel 17:5 | "He had a helmet of bronze on his head, and he wore a coat of mail; and the weight of the coat was five thousand shekels of bronze." | read aloud + card (whole verse); pill 5,000 SHEKELS |
| 1 Samuel 17:6 | "He had bronze shin armor on his legs and a bronze javelin between his shoulders." | read aloud + card; helmet and shin armor shown on a block off the scale, pill "HELMET · SHIN ARMOR / NO WEIGHT GIVEN" |
| 1 Samuel 17:7 | "…and his spear's head weighed six hundred shekels of iron." | read aloud + card ("The staff of his spear was like a weaver’s beam; and his spear’s head weighed six hundred shekels of iron.") |
| 1 Samuel 17:38–39 | Saul dressed David in a helmet and coat of mail; "Then David took them off." | narration "He took off Saul's armor" |
| 1 Samuel 17:40 | "…chose for himself five smooth stones … His sling was in his hand" | five stones and a sling; pill "5 SMOOTH STONES / 1 SAMUEL 17:40"; narration "and picked up a sling" |
| 1 Samuel 17:45 | "You come to me with a sword, with a spear, and with a javelin; but I come to you in the name of the LORD of Armies" | read aloud + main card (verbatim excerpt) |

## Numbers (checked twice)
- Shekel: inscribed Judean stone shekel weights (8th–7th c. BC, later than Goliath) average about 11.3–11.5 g; reference works use 11.4 g. Spoken "around eleven and a half grams … Estimates vary"; chip "1 SHEKEL ≈ 11.5 g · ESTIMATES VARY". At 11.5 g: coat 57.5 kg = 126.8 lb, spear head 6.9 kg = 15.2 lb; at 11.4 g: 57.0 kg = 125.7 lb, 6.84 kg = 15.1 lb. Both round to "about 125 lb" / "about 15 lb"; labels "≈ 57 KG", "≈ 6.9 KG".
- "Not a coin yet": coinage begins in the 7th–6th c. BC; in Goliath's day a shekel was a weight. Said "about" in narration, "≈" and "ESTIMATES VARY" on screen, and in the description.
- Coat: 5,000 × 11.4 g = 57,000 g = 57.0 kg = 125.7 lb → "about a hundred twenty-five pounds", "≈ 125 LB", "≈ 57 KG".
- Spear head: 600 × 11.4 g = 6,840 g = 6.84 kg = 15.1 lb → "about fifteen pounds", "≈ 15 LB", "≈ 6.8 KG".
- Bowling ball comparison: heavy bowling balls are 15–16 lb (the legal maximum is 16 lb); the Short uses 15 lb. 8 × 15 = 120 lb < 125.7 lb < 135 lb = 9 × 15, so "more than eight bowling balls" holds; the renderer asserts this and the beam stays slightly down on the coat side with 8 balls.
- Helmet and shin armor: no weights in the text; they are shown off the scale and labelled "NO WEIGHT GIVEN".
- Goliath's height is not stated or shown (the manuscripts differ: six cubits and a span in the Masoretic text, four in some Greek and Qumran manuscripts).

## Interpretation, labelled
- All conversions are approximate ("about", "≈", "estimates vary").
- The bowling balls are a modern comparison, not in the text.
- "Hundreds of small bronze plates, overlapping like a fish's skin": scale armor, the usual reading of *shiryon qasqassim*; the number of plates is not in the text. On screen "SCALE ARMOR · ILLUSTRATION".
- "He didn't wear it just once" is drawn from 17:16 (forty days, morning and evening); the text does not say he wore the full armor each time.
- The stone weights on the block are an illustration of dome-shaped Judean shekel weights.
- The 3D coat, helmet, shin armor, spear head and the scale are illustration, not a reconstruction.

## Build ($0, all local)
1. `python3 tools/scripture.py episodes/pillars/p010_goliath_armor/script.json` (and `script_tt.json`)
2. `python3 tools/narrate.py episodes/pillars/p010_goliath_armor --out short_narration_raw --speed 1.12 --tight --pause_sentence 0.2 --tail 0.8` (Kokoro bm_george) and the same with `--script script_tt.json --out short_narration_tt_raw`; `python3 tools/pillars/objm_place.py episodes/pillars/p010_goliath_armor 112.8` (first word at 0.05 s)
3. `tools/align_words.py` on both takes → `build/short_words.json`, `build/short_words_tt.json`
4. `build/short_timings_sfx(_tt).json` ("ark_sfx": whooshes on cuts, a thud per ball, chimes at 78.85 s (the reveal) and 97.1 s (17:45)); `tools/music.py … --timings short_narration_timings.json`; `tools/sfx_mix.py … --events ark` → `mix.wav` / `mix_tt.wav`
5. `blender -b -P tools/pillars/objmystery.py -- episodes/pillars/p010_goliath_armor/data.json FRAMES --scale 0.6 --samples 6`
6. `python3 tools/pillars/noahyear_finish.py episodes/pillars/p010_goliath_armor FRAMES OUT.mp4 --variant yt` and `--variant tt --mix build/mix_tt.wav --words build/short_words_tt.json`
7. QC: `tools/pillars/qc.py`, `tools/pillars/asr_short.py` → `qc.json`
