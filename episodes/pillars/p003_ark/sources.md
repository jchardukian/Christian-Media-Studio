# pillars_p003_ark: sources

"Noah's ark to scale." A $0 3D Short in the pillars' look (Blender, code-drawn, no AI pictures), with narration. The ark is drawn at 300 × 50 × 30 cubits beside real objects at their real sizes. Angle from `docs/research/viral-shorts-scan-2026-12-14.md` §5B (Noah's ark is new in the niche top 10; BELIEFCLIPS' ark Short had 1.72M views).

## Scripture (explicit text)
Every quote was checked against the World English Bible (`data/bible/engwebp_vpl.txt`) with `tools/scripture.py` on 2026-12-15 (`OK: 3 scripture quotations verified verbatim`).

| Ref | WEB text | Where used |
|---|---|---|
| Genesis 6:15 | "This is how you shall make it. The length of the ship shall be three hundred cubits, its width fifty cubits, and its height thirty cubits." | Narration and on-screen card (second sentence, exact) |
| Genesis 6:16 | "You shall make a roof in the ship, and you shall finish it to a cubit upward. You shall set the door of the ship in its side. You shall make it with lower, second, and third levels." | Card: the last sentence, exact. Narration: "lower, second, and third levels". The door is drawn in the side; the roof is drawn low, inside the 30-cubit height. |
| Genesis 6:14 | "Make a ship of gopher wood. You shall make rooms in the ship, and shall seal it inside and outside with pitch." | Background: wood, dark pitch-coloured planks |

The WEB renders the Hebrew *tevah* (traditionally "ark") as "ship" in Genesis 6. The narration says "ark" in commentary and quotes "ship" exactly. *Tevah* is also the word for the basket of Moses (Exodus 2:3), which is why we draw a box-like vessel with flat sides and ends, not a pointed-hull boat. The exact shape is not given in the text; the proportions are (300 : 50 : 30, i.e. 6 : 1 length to width, 10 : 1 length to height), and the model keeps them exactly.

Not used, on purpose: Genesis 7:2–3 (animals) and 7:20 (fifteen cubits). No capacity or animal-count claims anywhere (they are disputed).

## The cubit (interpretation, stated on screen)
- A cubit is a forearm's length and varied between times and places. We use a **common cubit of 18 in (45.7 cm)**: 300 × 50 × 30 cubits = **450 × 75 × 45 ft** (137.2 × 22.9 × 13.7 m). The header says "at an 18-inch cubit"; a chip says "1 CUBIT ≈ 18 IN (45.7 CM)".
- The **longer (Egyptian royal) cubit, about 20.6 in (52.4 cm)**, gives 515 × 86 × 52 ft. Shown as a gold see-through outline from the same stern ("ROYAL CUBIT ≈ 515 FT"); the narration says "over five hundred feet".
- The Bible itself knows two lengths: "cubits after the first measure" (2 Chronicles 3:3) and "a cubit and a hand width" (Ezekiel 40:5).
- Sources for the lengths: ISBE, "Cubit" (https://www.biblestudytools.com/encyclopedias/isbe/cubit.html); Wikipedia, "Cubit" (https://en.wikipedia.org/wiki/Cubit; royal cubit 523–529 mm). Accessed 2026-12-15.

## Comparisons (real sizes in the 3D scene, 1 Blender unit = 1 m)

| Object | Size used | Source (accessed 2026-12-15) | Claim on screen / in narration |
|---|---|---|---|
| NFL field | 360 × 160 ft incl. end zones (109.7 × 48.8 m); end zones 30 ft; yard lines every 5 yd; inbound lines 70 ft 9 in from the sidelines | NFL Rulebook, Rule 1 Section 1 ("a rectangle having a length of 360 feet and a width of 160 feet"), e.g. https://operations.nfl.com/media/2224/2016-nfl-rulebook.pdf | "longer than a football field": 450 ft > 360 ft (by 90 ft, 45 ft past each end line). With the royal cubit still true. |
| Boeing 747-400 (×2, nose to tail) | 231 ft 10 in long (70.66 m), 211 ft 5 in span (64.44 m), 63 ft 8 in tail height (19.41 m); fuselage ~21 ft 4 in (6.5 m) | Boeing, *747-400 Airplane Characteristics for Airport Planning* (D6-58326-1), https://www.boeing.com/commercial/airports/plan-manuals ; SKYbrary, B744 (https://skybrary.aero/aircraft/b744) | "Nearly two jumbo jets, nose to tail": 450 / 231.8 = 1.94 (two jets = 463.7 ft). Label "232 FT". (A 747-8 is 250 ft 2 in: 1.8 of them; still "nearly two".) |
| 4-story building | 44 ft (4 × 11 ft floor-to-floor), 60 × 40 ft footprint | Typical floor-to-floor heights ~10–14 ft (CTBUH height calculator uses 3.1 m residential / 3.9 m office: 4 stories ≈ 41–51 ft) | "As tall as a four-story building" (45 ft). Label "44 FT". |
| People | 6 ft (1.83 m) ± 3% | — | Label "6 FT" for scale. |

The plane is drawn from primitives at those dimensions (no airline livery). The ark sits centred on the field; the jets stand 52 m to its side; the building stands 4 m past the bow, flush with the ark's side, and is filmed side-on with a long lens (50 mm, 150 m away) so the two heights compare without perspective distortion.

## What is interpretation (kept out of the narration's "facts")
- The cubit length (stated on screen both ways).
- The ark's exact form (box-like, low-pitched roof, rib frames, rub rails at the deck levels, door position along the side, interior posts and lanterns). The text gives dimensions, a roof, a door in the side, three levels, rooms, gopher wood and pitch.
- The dusk desert setting and the field/jet/building props are a visual scale aid.

## Build ($0, all local)
1. `python3 tools/scripture.py episodes/pillars/p003_ark/script.json`
2. `python3 tools/narrate.py episodes/pillars/p003_ark --out short_narration --speed 1.1 --tight` (Kokoro bm_george)
3. `python3 tools/align_words.py build/short_narration.wav build/short_narration_timings.json build/short_words.json` (run in `build/`)
4. Timings copy with the SFX cues (`build/short_timings_sfx.json`, "ark_sfx": whoosh+thud at the landing, whooshes on the 4 cuts, chimes at 14.0 s "450 FT" and 28.3 s royal cubit); narration padded to 35.0 s (`short_narration_35.wav`)
5. `python3 tools/music.py episodes/pillars/p003_ark --timings short_timings_sfx.json` (original, FluidSynth)
6. `python3 tools/sfx_mix.py episodes/pillars/p003_ark --timings short_timings_sfx.json --narration short_narration_35.wav --events ark` (new `ark_events`, used by no other video; −14 LUFS, −1.5 dBTP)
7. `python3 tools/pillars/ark_tex.py TEXDIR` (field and facade textures)
8. `blender -b -P tools/pillars/ark.py -- episodes/pillars/p003_ark/data.json FRAMES TEXDIR` (1050 frames, Eevee 8 samples, ~20 s/frame on 4 cores; two halves in parallel)
9. `python3 tools/pillars/ark_finish.py episodes/pillars/p003_ark FRAMES deliverables/review/videos/pillars_p003_ark.mp4 --variant yt` (and `--variant tt` for the TikTok end card)
   (text layout in `episodes/pillars/p003_ark/overlay.json`; light grade +12% contrast/saturation and a vignette)
10. QC: `python3 tools/pillars/qc.py VIDEO episodes/pillars/p003_ark/qc_contact.jpg` + `python3 episodes/pillars/p003_ark/asr_check.py VIDEO` (ASR of the final audio) → `qc.json`

Re-rendering the frames takes ~3 h on this machine (Eevee, 1080x1920). The 1050 frames were deleted after the encode to save disk; the build is deterministic (anchors re-computed identically).
