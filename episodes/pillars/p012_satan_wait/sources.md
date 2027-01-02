# pillars_p012_satan_wait: sources

"Why hasn't God destroyed Satan yet?" A $0 code-drawn 3D Short (local Blender, local Kokoro voice, original FluidSynth music, no AI pictures, no paid APIs). Owner approval 2027-01-02 ($0 only). It's our own take on the question in the competitor teardown `docs/research/competitor-unsolved-scriptures-2027-01-02.md`, using the Ark-study rules (`docs/research/ark-study-2027-01-01.md`): the question is the title, frame 1 and the first spoken words (0.05 s), over a close, moving 3D object (the sword). Built on our own script and in our own visual language. No cartoon characters and none of the competitor's demon or "you" figure.

## Scripture (WEB; `python3 tools/scripture.py episodes/pillars/p012_satan_wait/script.json` OK, 11 quotations; same for `script_tt.json`)

| Ref | WEB text (as quoted) | Used |
|---|---|---|
| Matthew 8:29 | "Have you come here to torment us before the time?" | read aloud; pill MATTHEW 8:29 |
| Matthew 13:29 | "No, lest perhaps while you gather up the darnel weeds, you root up the wheat with them." | read aloud, introduced as "Jesus gave a picture"; pill MATTHEW 13:29–30; chip JESUS' PARABLE · MATTHEW 13 |
| Matthew 13:30 | "Let both grow together until the harvest" | read aloud (verse cut after "harvest") |
| Matthew 13:39 | "The enemy who sowed them is the devil. The harvest is the end of the age" | read aloud; pill MATTHEW 13:39 |
| John 12:31 | "Now the prince of this world will be cast out." | read aloud ("Before the cross, Jesus said"); pill JOHN 12:31 |
| Hebrews 2:14 | "that through death he might bring to nothing him who had the power of death, that is, the devil" | read aloud; pill HEBREWS 2:14 |
| Colossians 2:15 | "he made a show of them openly, triumphing over them" | read aloud ("At the cross": v. 14, "nailing it to the cross"); pill COLOSSIANS 2:15 |
| 2 Peter 3:9 | "The Lord is not slow concerning his promise, as some count slowness; but he is patient with us, not wishing that anyone should perish" | read aloud + the main card; pill 2 PETER 3:9; the full verse is in the description |
| Revelation 20:10 | "The devil who deceived them was thrown into the lake of fire and sulfur" | read aloud ("John saw it"); pill REVELATION 20:10 |
| Genesis 3:15 | "He will bruise your head" | read aloud; pill GENESIS 3:15 |
| Romans 16:20 | "the God of peace will quickly crush Satan under your feet." | read aloud + card; pill ROMANS 16:20 |

## Interpretation, labelled
- **2 Peter 3:9** is about the Lord's patience in delaying the Day of the Lord (3:3–10). Applying it to "why Satan isn't destroyed yet" is interpretation.
  - The narration says so: "Peter gives one reason the end has not come yet… Read that way, the wait is mercy."
  - On screen: the chip "ONE READING OF 2 PETER 3:9".
  - The description says it too, in plain words.
- **Matthew 13** is a parable, presented as "Jesus gave a picture" (the chip reads "JESUS' PARABLE"). The field is the world and the harvest the end of the age (13:38–39). It's not presented as a full explanation of the delay.
- "Even the demons knew a day was set" comes from "before the time" (Matthew 8:29).
- "The decisive blow has already landed" summarises John 12:31, Hebrews 2:14 and Colossians 2:15. It's the common Christian "already / not yet" reading. It's mainstream and not tied to any denomination.
- Revelation 20:10 is introduced as John's vision ("John saw it").
- The 3D scenes are symbols, not depictions:
  - the sword
  - the hourglass (the set time)
  - wheat and darnel (the parable)
  - a cross on a hill
  - a marble heel on a serpent (Genesis 3:15, Romans 16:20): a sculpture, with no gore
  - an open door with light inside ("there is still room for you")
  - The lake of fire is only a far orange glow on the horizon.

## Build ($0, all local)
1. `python3 tools/scripture.py episodes/pillars/p012_satan_wait/script.json` (and `script_tt.json`). `tools/scripture.py` gained the book code 2PE.
2. `python3 tools/narrate.py episodes/pillars/p012_satan_wait --out short_narration_raw --speed 1.12 --tight --pause_sentence 0.2 --tail 0.8` (Kokoro bm_george, house settings as p010/p011).
   - Run the same with `--script script_tt.json --out short_narration_tt_raw`.
   - Then `python3 tools/pillars/objm_place.py episodes/pillars/p012_satan_wait 107.0` puts the first word at 0.05 s.
3. Resample to mono 16 kHz, then run `tools/align_words.py` on both takes. This writes `build/short_words.json` and `build/short_words_tt.json`; ASR exact matches were 314/315.
4. `build/short_timings_sfx(_tt).json` (`ark_sfx`):
   - whooshes at the section changes
   - thuds at "He could." (2.74 s), "The decisive blow" (59.2 s) and "crush" (97.0 s)
   - **2 chimes**: 67.4 s (2 Peter 3:9 card) and 95.25 s (Romans 16:20 card)
   - Then run `tools/music.py … --timings short_narration_timings.json` (new cues whook/wtime/wfield/wcross/wmercy/wend) and `tools/sfx_mix.py … --events ark`, which write `mix.wav` and `mix_tt.wav`.
5. `python3 episodes/pillars/p012_satan_wait/make_data.py` writes `data.json` (66 shots, a cut every 0.8–2.4 s) and `overlay.json`.
6. `blender -b -P tools/pillars/whywait.py -- episodes/pillars/p012_satan_wait/data.json FRAMES --step 2 --extra_cuts --scale 0.6 --samples 6`, run as two processes on frames 1–1605 and 1607–3210.
   - `--extra_cuts` also renders the frame before each cut, so the 50/50 in-between frames never blend two shots.
   - The field shots were slow (about 40 s a frame), so after the first pass the grains were lightened to 12-vertex heads and there are fewer stalks per patch; the field frames were re-rendered with the lighter field.
   - The sickle first stood upright and read as a black hoop. It was laid flat (`SICKLE.rotation_euler`), and its two shots were re-rendered with `--frames … --redo` (frames 961–1008, 1207–1269).
7. The render is 107 s. The final cut is **106.2 s** (`make_data.py` DUR): the first cut held a near-still end card for 1.8 s after the last word.
   - `build/mixf(_tt).wav` is `mix(_tt).wav` trimmed to 106.2 s, with a 0.9 s fade from 105.3 s.
   - Then run `python3 tools/pillars/noahyear_finish.py episodes/pillars/p012_satan_wait FRAMES OUT.mp4 --variant yt --mix build/mixf.wav`, and `--variant tt --mix build/mixf_tt.wav --words build/short_words_tt.json`.
8. QC: `tools/pillars/qc.py`, `tools/pillars/asr_short.py`.
