# pillars_p011_sea: sources

"Solomon's bronze sea held 2,000 baths. Why?" A $0 3D object-mystery Short (Blender, code-drawn, no AI pictures, local Kokoro voice), modelled on p006 (the Ark of the Covenant, 77.5% stayed to watch) and p008: the question is the title, frame 1 and the first spoken line (0.05 s); the size is shown to scale; the purpose is held to the end and answered from Scripture (2 Chronicles 4:6). Owner approval 2027-01-01 (zero spend).

**Long cut (2027-01-01):** 90–130 s per the coordinator's Ark retention data, answer held to the last third. This cut is 120.0 s; the answer ("but the sea was for the priests to wash in") lands at 87.7 s (73%). Ending "Subscribe / Follow for the next Bible mystery."

## Scripture (WEB; `tools/scripture.py` OK 2027-01-01)

| Ref | WEB text | Used |
|---|---|---|
| 1 Kings 7:23 | "He made the molten sea ten cubits from brim to brim, round in shape. Its height was five cubits; and a line of thirty cubits encircled it." | read aloud + card (up to "five cubits", verbatim; the 30-cubit clause is not read); narration "Ten cubits across." / "Five cubits high"; gold dimension lines |
| 1 Kings 7:24 | buds under its brim, "ten for a cubit", "in two rows" | two rows of small buds under the brim (illustration) |
| 1 Kings 7:25 | "It stood on twelve oxen, three looking toward the north, and three looking toward the west, and three looking toward the south, and three looking toward the east; … and all their hindquarters were inward." | read aloud + card (to "toward the east"); 12 oxen, hindquarters inward |
| 1 Kings 7:26 | "It was a hand width thick. … It held two thousand baths." | "It was a hand width thick. Its brim was worked like the brim of a cup, like the flower of a lily." read aloud + card; narration "it held two thousand baths" |
| 1 Kings 7:39 | "…He set the sea on the right side of the house eastward and toward the south." | read aloud + card |
| 1 Kings 7:46 | "The king cast them in the plain of the Jordan, in the clay ground between Succoth and Zarethan." | read aloud + card; "Molten means cast" |
| Ezekiel 45:11 | "The ephah and the bath shall be of one measure…" | narration "the same size as an ephah of grain" (not on screen) |
| 2 Chronicles 4:6 | "He also made ten basins, and put five on the right hand and five on the left, to wash in them. The things that belonged to the burnt offering were washed in them, but the sea was for the priests to wash in." | the reveal: read aloud + main card (whole verse) |
| Exodus 30:19 | "Aaron and his sons shall wash their hands and their feet in it." | read aloud + card (the tabernacle basin: background for priestly washing) |
| 2 Kings 25:13 | "The Chaldeans broke up … the bronze sea … and carried the bronze pieces to Babylon." | read aloud + card (whole verse) |

## Numbers (checked twice)
- Cubit ≈ 18 in (45.7 cm), a common cubit; estimates vary (a royal cubit ~20.6 in is also proposed). Tag on screen "1 CUBIT ≈ 18 IN".
- 10 cubits × 18 in = 180 in = 15.0 ft (4.57 m) → "about fifteen feet", "≈ 15 FT", "≈ 4.5 M ACROSS" (the renderer asserts 15 ft).
- 5 cubits = 90 in = 7.5 ft (2.29 m) → "≈ 7.5 FT", "≈ 2.3 M HIGH"; "taller than a man" (a 6-ft man is shown).
- Bath ≈ 22 L (common estimate; estimates vary, ~21–23 L). 2,000 × 22 L = 44,000 L = 11,624 US gal → on screen "≈ 11,600 GAL", "≈ 44,000 LITERS", "1 BATH ≈ 22 L · ESTIMATES VARY"; spoken "over eleven thousand gallons" (true for a bath of 21 L or more).
- Hand width ≈ 7.5 cm (3 in); modelled, not said.
- Not raised: the 30-cubit line vs 10 cubits across (the pi discussion); 2 Chronicles 4:5's 3,000 baths is noted in the description only, neutrally.

## Interpretation, labelled
- Conversions approximate ("about", "≈", "estimates vary").
- "Centuries later, the Babylonians broke it up": 2 Kings 25:13 (586 BC) names the Chaldeans (Babylonians).
- "Priests washed before they served": Exodus 30:19–21 (the tabernacle basin), given as background, not as a description of how the sea was used.
- The bowl's curve, the oxen's look and height, the temple behind it, the figures and the water are illustration. The text does not say how the priests washed from it; the Short only quotes 2 Chronicles 4:6.

## Build ($0, all local)
As p010: `tools/narrate.py` (bm_george 1.12, yt + tt scripts) → `tools/pillars/objm_place.py EP 120.0` → `tools/align_words.py` → `build/short_timings_sfx(_tt).json` (chimes 87.75 s at the answer, 98.2 s) → `tools/music.py` → `tools/sfx_mix.py --events ark` → `blender -b -P tools/pillars/objmystery.py -- episodes/pillars/p011_bronze_sea/data.json FRAMES --scale 0.6 --samples 6` → `tools/pillars/noahyear_finish.py` (yt; tt with `--mix build/mix_tt.wav --words build/short_words_tt.json`) → `tools/pillars/qc.py` + `tools/pillars/asr_short.py`.


Oxen rework 2027-01-02: `data.json` `"ox_model": "cast"` → `tools/pillars/ox_model.py` (modelled cast-bronze ox). Render as above; finish with `noahyear_finish.py`, then copy the audio stream from the previous master (`ffmpeg -i new.mp4 -i old.mp4 -map 0:v -map 1:a -c copy`). Caption word timings in `build/short_words(_tt).json` were recovered from the previous masters' frames (see publish.md).
