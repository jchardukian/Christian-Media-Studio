# QC report: Paintings Explained pilots a001 and a002 (2026-12-12)

**Status:** v1 built, independently reviewed, review fixes applied, rebuilt and re-QC'd; for the owner's review.
- Nothing is uploaded, scheduled or published, and Buffer was not touched.
- **Spend: $0.** No fal.py, no paid API, no api.openai.com.
- **Format:** the new $0 style 1 from docs/research/monetization-sprint-2026-12-12.md §3. It uses topics 14 and 3 from §10.

## Deliverables
| | a001: Rembrandt, The Return of the Prodigal Son (Luke 15:20) | a002: Blake, The Great Red Dragon and the Woman Clothed with the Sun (Revelation 12) |
|---|---|---|
| Review copy | deliverables/review/videos/art_a001_v1_review.mp4 | deliverables/review/videos/art_a002_v1_review.mp4 |
| Contact sheet | deliverables/review/art_a001_contact.png | deliverables/review/art_a002_contact.png |
| Script, shot list, sources and rights, publish pack | episodes/art/a001/ (script.json, shotlist.md, shots.json, sources.md, publish.md) | episodes/art/a002/ (same) |
| QC and audit records | episodes/art/a001/qc_v1.json, audit_motion_v1.txt | episodes/art/a002/qc_v1.json, audit_motion_v1.txt |
| Hook (spoken / label) | "Why does this painting hide the son's face?" / "Why is his face hidden?" | "Many Christians see a Christmas scene in Revelation, and it has a dragon in it." / "Revelation 12: a birth and a dragon" |

## QC numbers (measured on the review copies, after the review fixes)
| Check | a001 | a002 |
|---|---|---|
| Format | 1080×1920, 30 fps, H.264 + AAC 48 kHz | same |
| Length | 46.03 s | 47.77 s |
| File size (< 50 MB) | 37.6 MB | 39.4 MB |
| Loudness (`ebur128=peak=true`) | −14.0 LUFS, true peak −1.5 dBTP, LRA 1.4 LU | −14.1 LUFS, true peak −1.5 dBTP, LRA 1.1 LU |
| Decode check (`ffmpeg -v error -f null`) | 0 errors | 0 errors |
| Freezedetect (1 s, n=0.003) | none | none |
| ASR on the final file (16 kHz mono wav via soundfile) | **130/130** words | **142/143**. The one difference is "twelve" written as "12" (number formatting) |
| Motion audit (tools/art/audit_motion.py) | **0 violations**. 18 shots, all ≤ 3.6 s. Camera speed min 0.38 px/frame, median 2.64. 0 still frames; 0 in the first 10 s. Built track: 0 frozen runs | **0 violations**. 20 shots, all ≤ 3.9 s. Camera speed min 0.21 px/frame, median 3.44. 3 slow frames (longest run 0.10 s, none in the first 10 s). Built track: 0 frozen runs |
| WEB scripture (tools/scripture.py + qc.py card check) | 2 verified: the spoken Luke 15:20 excerpt and the card. Display text = WEB text + leading "…" only | 8 verified: Rev 12:1 (excerpt), 12:4, 12:5a, Ps 2:9a, spoken and on cards |
| Chimes (sfx_mix chime cap) | 2 (the open at 0.30 s, the THE VERSE card at 28.19 s) | 2 (the open at 0.30 s, the THE VERSE card at 16.39 s). The events made 5; the cap kept 2 |
| Voice and captions | Kokoro bm_george, verse Shorts settings (`--tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`). Verse Shorts' Nunito word captions and cards (verse_common.js) | same, plus `--say 1805=eighteen-oh-five` (see fixes) |

**Motion audit method.** The audit measures the painting's own on-screen movement, frame by frame. It uses the renderer's camera plan: 9 sample points, in output pixels per frame. A frame is "still" below 0.25 px/frame (7.5 px/s).
- Light rays, dust and grain are **not** counted, though they move on every frame.
- The built track is also checked for frozen runs ≥ 0.3 s.
- The verse audit's AI-clip checks (forward-only, loops) do not apply to this format.

## Fixes made during the build ($0)
- **a002 ASR, "You shall break them" heard as "We shall…".**
  - **Cause:** the scripture followed "Psalm 2:" in the same TTS sentence.
  - **Fix:** the lead-in now ends "…echoes Psalm 2." and the quote is its own sentence. ASR then hears "You shall".
- **a002, "1805" spoken as "one thousand eight hundred and five".**
  - **Fix:** a TTS-only respelling, "eighteen-oh-five", through the new `episodes/art/a002/narrate.args`. The captions keep "1805".
- **a002 moon callout.** First framed too tight to read as a moon. It is now a crescent-shaped arc (a half ellipse) traced on Blake's crescent, in a wider view.
- **a002 wing sweep.** At first it showed the top edge of the sheet; it is reframed.
- **a002 timing.** The INTERPRETATION tag now appears on "Why read this child as Jesus?", after the 12:5 card fades. Before, the two overlapped.
- **a002 shot 10.** It was 4.5 s; it is split in two, since detail crops must be ≤ 4 s.
- **a001 "torn clothes" / "shaved head".** Two 0.8 s shots became one 1.7 s tilt, so the rings are readable. The hand rings are up for 1.9 s.
- **Motion audit catch.** The renderer's easing had 20 % linear speed, so slow shot starts dipped under the still threshold (frames in the hook at 4.7 s and 8.2 s). It now uses 35 %.
- **a001 script accuracy.** In the painting, a shadowed profile of the son is visible. The line now says his face is "pressed against his father, half in shadow" (the reviewer flagged "chest"), and the hook still asks why it is hidden.

## Frame QC (contact sheets, hook strips at 1.2 fps, and full-size stills)
**Checked:**
- Every callout sits on its target: his face, shaved head, torn clothes, the sandal, both hands, the moon crescent, the wings, the hair glow, and the arrow from the dragon to the woman.
- No text overlaps: the cards hide the captions, and the labels never collide with the series tag.
- Credit plates are legible.
- Full-view shots show the painting with a thin gold edge on a dark, blurred backdrop.
- The end card ("Follow for more / paintings explained") is over the live, blurred, slowly pushing end of the track.

**Known limits:**
1. **The parallax is subtle.** The masks are hand-drawn polygons with a soft feather. Parallax shows mostly on wider shots; on tight crops the move is mainly the camera.
   - No free local depth model was used, because torch is not installed and the disk is near full.
   - No tearing or doubled edges were seen on the contact frames.
2. **a001 "full painting" shot, 4.5–8.0 s.** It is a 3.5 s push on the whole canvas with the credit plate. It passes the audit (camera speed ≥ 0.38 px/frame), but it is the calmest part of the hook. If the owner wants a busier open, split it into two 1.7 s shots.
3. **The Rembrandt image source.** The file is a Google Arts & Culture capture from the Internet Archive, because Wikimedia rate-limited this session. Same image as the Commons PD-Art file; see a001 sources.md.
4. The THE VERSE cards stay up for 6–7.6 s. The painting keeps moving under the dim, so the motion rule holds; it matches the verse Shorts.

## Reusable tooling (tools/art/)
- **`render_art.py`:** the picture. It does:
  - eased push/pan/rotate shots;
  - hand-mask 2.5D parallax over a hole-filled background plate;
  - callouts: ring/arc, glow, arrow, label, tag, credit plate (each fades out before its shot's cut);
  - drifting light rays and two depths of dust;
  - vignette and grain.

  Times can be word anchors (`"^dragon#2-0.3"`, case-sensitive). It renders 4 workers in about 6–7 min per Short.
- **`overlay_data.py` + `overlay.js`:** the verse Shorts' text frame (verse_common.js), with the kicker PAINTINGS EXPLAINED.
- **`endcard.js`:** the end card.
- **`finish.sh`:** one command, from the script to the review copy.
- **`audit_motion.py`:** the motion rule.
- **`qc.py`:** loudness, decode, freezedetect, ASR, scripture, chimes.
- **`contact.py`:** contact sheets.

A new painting Short needs these steps:
1. `img/painting.jpg`.
2. `script.json`.
3. `shots.json`: about 18 shots with coordinates, 1–2 polygon masks, callouts.
4. `tools/art/finish.sh episodes/art/aNNN`.

**Disk note:** the volume had about 1 GB free. `finish.sh` deletes intermediates unless `KEEP=1` is set.

## Rebuild commands (as run)
```
tools/art/finish.sh episodes/art/a002            # audio, picture, overlay, end card, review copy, motion audit
SKIP_AUDIO=1 SKIP_TRACK=1 tools/art/finish.sh episodes/art/a001
python3 tools/art/qc.py episodes/art/a00N deliverables/review/videos/art_a00N_v1_review.mp4
python3 tools/art/contact.py deliverables/review/videos/art_a00N_v1_review.mp4 deliverables/review/art_a00N_contact.png a00N
```

## Independent review
See docs/research/review-art-pilots.md. A separate reviewer session wrote it. "Applied fixes" below lists what was changed after it.

**Verdicts (summary):**
- a001: FIX, then ship. Accurate and well sourced; four visual fixes and one word.
- a002: MUST-FIX before posting. The spoken hook and the label "A dragon at the birth" stated the interpretation as fact and implied the sheet shows the birth. Scripture and art claims were clean.
- Motion: passes the letter of the rule, but honestly reads as a documentary-style "Ken Burns" move; the parallax is barely perceptible on tight crops, and the weakest stretches are under the verse cards. This is the owner's open question below.

### Applied fixes (all $0; both Shorts rebuilt and re-QC'd, numbers above)
**a002**
- Spoken hook: "Many Christians see a Christmas scene in Revelation, and it has a dragon in it." (interpretation attributed, not asserted).
- Hook label: "Revelation 12: a birth and a dragon" (points to the text, not the painting), size 44.
- Interpretation line: "Why read this child as Jesus? It's an interpretation, but rod of iron echoes Psalm 2." Then Ps 2:9a as its own sentence. INTERPRETATION tag from "Why", up 22.5–30.6 s.
- Shots: moon views widened; the 12:5 card and the "who" shot re-aimed at her hand and face; the full-sheet card shot moves faster; "rod of iron" is now the kneeling woman wide; the Ps 2:9 shot is the red wings.
- publish.md: title "Revelation 12 Has a Birth and a Dragon | William Blake #shorts"; the Blake wings line now says "likely come from that verse"; the TikTok caption is hedged. sources.md updated to match.

**a001**
- Line 3: "His face is pressed against his father, half in shadow." publish.md, sources.md and the shot notes updated.
- Hook now opens mid-shot on the embrace and pushes in to the hidden face (was a tight crop of the head).
- Sandal shot raised, so the frame edge no longer shows.
- Under-card shots move faster (the slowest stretch of v1).
- The two soft "glow" callouts were removed (they read as a lens smudge); a "BLINDED BY TEARS" ring on the father's eyes replaces one. HIS FACE and SHAVED HEAD rings re-timed.

**Both (renderer and overlay)**
- A callout now belongs to the shot that holds its start time, and fades out over the 0.25 s before that shot's cut, so no ring lingers over the next shot.
- Verse cards leave a 0.35 s gap before the next card.

**Not changed (owner decisions):** whether parallax motion counts as "fully animated"; the Rembrandt image source (GAC capture vs the Commons PD-Art file).
