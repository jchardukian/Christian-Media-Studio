# pillars_p004_og: sources

"King Og's bed to scale." A $0 3D Short in the pillars' look (Blender, code-drawn, no AI pictures), with narration. Og's bed is drawn at 9 × 4 cubits beside real things at their real sizes. Approved as p004 by the owner on 2026-12-16 (it replaced the Devil's Bible idea; see `docs/analytics.md`). Giants are among the top Bible Short topics in our scans.

## Scripture (explicit text)
Every quote was checked against the World English Bible (`data/bible/engwebp_vpl.txt`) with `tools/scripture.py` on 2026-12-16 (`OK: 3 scripture quotations verified verbatim`). Each card was also checked by hand as an exact substring of the verse.

| Ref | WEB text | Where used |
|---|---|---|
| Deuteronomy 3:11 | "(For only Og king of Bashan remained of the remnant of the Rephaim. Behold, his bedstead was a bedstead of iron. Isn’t it in Rabbah of the children of Ammon? Nine cubits was its length, and four cubits its width, after the cubit of a man.)" | Narration: "Behold, his bedstead was a bedstead of iron." and "Nine cubits was its length, and four cubits its width." Card 1: "Behold, his bedstead was a bedstead of iron." Card 2: "Nine cubits was its length, and four cubits its width, after the cubit of a man." Commentary: "Og was the last of the Rephaim" (= "only Og ... remained of the remnant of the Rephaim"). |
| Deuteronomy 2:10–11, 2:20–21 | Rephaim/Emim/Zamzummim: "a great people, many, and tall, as the Anakim" (2:21) | Background only (why the Rephaim are linked with giants). Not quoted on screen. |
| Joshua 12:4; 13:12 | Og "of the remnant of the Rephaim" | Second witness for "last of the Rephaim". |

**Og's height is not in the Bible.** Every WEB verse naming Og was read (Num 21:33; 32:33; Deut 1:4; 3:1–13; 4:47; 29:7; 31:4; Josh 2:10; 9:10; 12:4; 13:12, 30–31; 1 Kgs 4:19; Neh 9:22; Ps 135:11; 136:20): none gives his height. Amos 2:9 says of "the Amorite" in general, poetically, "whose height was like the height of the cedars"; it does not name Og, so it is not used. The video says "The Bible doesn't give his height. Only his bed." and never states or implies a height for Og; the comparison figures are labelled as modern men.

**"Bedstead of iron"**: the WEB's reading, used as is. Some scholars and translation notes read the Hebrew *ʿeres* as a funerary couch or sarcophagus and "iron" as dark (iron-coloured) basalt. That reading is mentioned only in the description, labelled as an alternative. The bed in the scene is an illustration: the text gives its size and "iron"; the posts, bars, mattress, blanket, pillow and room are ours.

## The cubit (interpretation, stated on screen)
- A cubit is a forearm's length (elbow to fingertip) and varied. The verse itself says "after the cubit of a man", i.e. an ordinary forearm cubit, so we use the **common cubit of 18 in (45.7 cm)**: 9 × 4 cubits = **162 × 72 in = 13.5 × 6 ft** (4.11 × 1.83 m), shown as "≈13½ FT" / "≈6 FT". Header: "at an ~18-inch cubit"; chip: "1 CUBIT ≈ 18 IN (45.7 CM)".
- Checked twice: 9 × 18 = 162 in; 162 / 12 = 13.5 ft; 4 × 18 = 72 in = 6 ft; 162 × 2.54 = 411.5 cm; 72 × 2.54 = 182.9 cm.
- The longer (Egyptian royal) cubit, about 20.6 in, would give about 15.5 × 6.9 ft; not shown, because the verse names the cubit "of a man". Mentioned in the description.
- Sources: ISBE, "Cubit" (https://www.biblestudytools.com/encyclopedias/isbe/cubit.html); Wikipedia, "Cubit" (https://en.wikipedia.org/wiki/Cubit). Accessed 2026-12-15 (p003).

## Comparisons (real sizes in the 3D scene, 1 Blender unit = 1 m)

| Object | Size used | Source (accessed 2026-12-16) | Claim on screen / in narration, checked |
|---|---|---|---|
| US king-size bed | 76 × 80 in (1.93 × 2.03 m) | Sleep Foundation, "King Size Bed Dimensions" (https://www.sleepfoundation.org/mattress-sizes/king-size-bed-dimensions): standard king 76 in wide by 80 in long | "Twice as long as a king-size bed": 162 / 80 = 2.03. Labels "162 IN" / "80 IN". (Og's bed is 72 in wide, 4 in narrower than a king; not claimed otherwise.) |
| Two men, head to toe | 6 ft (72 in) each = 12 ft | — | "Two six-foot men could lie on it, head to toe": 144 in < 162 in (18 in left over). |
| Tallest man on record | Robert Wadlow, 2.72 m (8 ft 11.1 in), last measured 27 June 1940 | Guinness World Records, "Tallest man ever" (https://www.guinnessworldrecords.com/world-records/tallest-man-ever) | "Eight foot eleven ... over four feet to spare": 162 − 107.1 = 54.9 in = 4 ft 6.9 in. Label "OVER 4 FT". Drawn as a faceless figure at his height (not a likeness). |
| Standing figure (opening shot) | 6 ft | — | Label "MAN 6 FT" for scale. |

The figures are plain mannequins. In the scene they lie with their heads against the inside of the headboard posts (8.5 cm in from the bed's end), so the gap drawn after Wadlow's heels is about 4 ft 4 in on screen, against 4 ft 7 in on the bed's full 162 in; the label and narration say "over 4 ft", which holds for both. The king bed stands beside Og's bed with the headboards in line.

## What is interpretation (kept out of the narration's "facts")
- The cubit length (stated on screen).
- The bed's form and the room (a lamp-lit stone bedchamber at night, moon in the window, lampstands, clay jars): illustration only.
- "Iron" vs basalt, "bedstead" vs sarcophagus: we follow the WEB; the alternative is in the description.

## Build ($0, all local)
1. `python3 tools/scripture.py episodes/pillars/p004_og/script.json`
2. Narration opens "King Og's bed was about thirteen and a half feet long." (coordinator 2026-12-16: approximate, as the cubit varies). `python3 tools/narrate.py episodes/pillars/p004_og --out short_narration --speed 1.12 --tight --phon "Rephaim=ɹˈɛfeɪˌɪm"` (Kokoro bm_george; the phoneme fix makes "Rephaim" REF-ay-im; plain text was heard as "refame")
3. `python3 tools/align_words.py short_narration.wav short_narration_timings.json short_words.json` (run in `build/`)
4. Timings copy with the SFX cues (`build/short_timings_sfx.json`, "ark_sfx": whoosh + thud as the bed lands (0–0.4 s), a whoosh on each cut and the king bed's slide, chimes at 13.62 s "thirteen" and 24.05 s "eight foot eleven"); narration padded to 35.8 s (`short_narration_35.wav`)
5. `python3 tools/music.py episodes/pillars/p004_og --timings short_timings_sfx.json` (original, FluidSynth)
6. `python3 tools/sfx_mix.py episodes/pillars/p004_og --timings short_timings_sfx.json --narration short_narration_35.wav --events ark` (the p003 `ark_events`, unchanged)
7. `blender -b -P tools/pillars/og.py -- episodes/pillars/p004_og/data.json FRAMES --scale 0.75` (1074 frames, Eevee 8 samples at 810x1440, two halves in parallel, ~2.5 h on 4 shared cores; `ark_finish.py` Lanczos-upscales to 1080x1920 and draws all text at full res)
8. `python3 tools/pillars/ark_finish.py episodes/pillars/p004_og FRAMES deliverables/review/videos/pillars_p004_og.mp4 --variant yt` (and `--variant tt`); text layout in `overlay.json`
9. QC: `python3 tools/pillars/qc.py VIDEO episodes/pillars/p004_og/qc_contact.jpg` + `python3 episodes/pillars/p004_og/asr_check.py VIDEO` → `qc.json`

The frames are deleted after the encode to save disk; the build is deterministic.
