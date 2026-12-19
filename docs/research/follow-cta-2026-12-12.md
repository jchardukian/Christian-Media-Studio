# Follow call-to-action on series and race Shorts, 2026-12-12 ($0)

**Owner approval (2026-12-12):** "Yeah I'm fine adding those to the end of the shorts". The goal is to turn viewers into subscribers. Scope: the Shorts scheduled after Dec 14, which are the Elijah & Elisha series (v012, v014, v013) and race002–race004.

Cost: $0. Narration is local Kokoro (bm_george, the same settings each Short already uses). Nothing was generated or paid for. The only outside step was the R2 upload.

## The new closing lines

| Short | Old last line | New last line (spoken, and shown on the end card) |
|---|---|---|
| v012, Elijah & Elisha 1 of 3 (Dec 26) | "Part 2: a general, a river, and seven dips. Follow for more." | "Part 2 is next: Naaman. Follow so you don't miss it." |
| v014, 2 of 3 (Dec 28) | "Part 3: Elisha and a borrowed ax." | "Part 3 is next: a borrowed ax. Follow so you don't miss it." |
| v013, 3 of 3 (Dec 30) | "Follow for more." | "Follow for the next story in context." |
| race002 (Dec 16), race003 (Dec 20) | "Follow for more." | "A new Bible race every Sunday and Wednesday. Follow so you don't miss the next one." |
| race004 (Dec 23) | "Follow for more." | "A new race every Sunday and Wednesday. Follow so you don't miss the next one." |

- **Spelling:** the series narration and cards use the WEB's "ax", so the v014 card reads "a borrowed ax". It is spoken the same as "axe".
- **Verse end cards** (endcard.js `endcard` block): the series tag and design are unchanged.
  - v012: "Part 2 is next: / Naaman / Follow so you don't miss it"
  - v014: "Part 3 is next: / a borrowed ax / Follow so you don't miss it"
  - v013: "Follow for / the next story / in context"
- **Race end cards:** "A new (Bible) race / every Sunday / & Wednesday / Follow so you don't miss the next one", with the brand line below.
- **Captions:** word captions are hidden under the end card in both formats (as before), so the card text carries the line. The caption word files were re-aligned for the new line.

## How it was built
- **Narration:** re-run with the same settings.
  - Verse: `--tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`.
  - Race: `--tight --speed 1.06`.
- **Everything before the last line is unchanged:**
  - Narration samples are identical up to the last beat. Every earlier beat timing is identical.
  - Caption words: the old aligned words are kept for every earlier word, and only the last beat's words are new. A fresh full alignment would have moved earlier words by up to 0.36 s.
  - Music (tools/music.py) and the mix are identical before the end card (SNR above 95 dB against the previous build files).
- **Mix:** tools/sfx_mix.py with the chime cap on, and the same settings as the `_c3` files:
  - verse `--events versen2`;
  - race002 and race004 `--events race`;
  - race003 `--events race --music_db -15`.
- **Verse:**
  - Rebuilt with build_track.py → audit_motion.py → finish.sh.
  - The picture before the end card matches the published `_c3` files (PSNR 44–48 dB, re-encode only).
  - v014: z8's tail under the blurred end card is slowed from 0.78x to 0.55x so it covers the longer line with real footage (no hold).
  - New opt-in `END_DRIFT` in finish.sh (v012–v014): the blurred live background under the end card pushes in slowly (1.0 → 1.07x). This means v012's 1.9 s hold and v013's 3.4 s held last frame keep moving.
  - audit_motion.py allows a hold of up to 5 s (the owner's still limit) only when the drift is on. Otherwise the limit is still 3 s.
- **Races:**
  - The published video is kept frame for frame up to the end-card start: race002 frame 1479, race003 frame 1319, race004 frame 1533.
  - Only the end card is re-rendered (`race.py --from`), then the two parts are joined and encoded once (crf 17).
  - The longer card (about 7 s) uses a new opt-in `endcard.zoom` in tools/race/race.py: a 14% push-in, close to the old 6%-in-2.7 s pace, plus the drifting particles. It is never a still. The longest run of identical frames in any race file is 0.10 s.
  - race002 and race003 were rendered before the text-alpha renderer fix. Their new end cards now fade their text in as designed. Nothing before the card changed.
- **race004 sound fix (cheap flaw):** the published race004 audio had no lead-change cue when the NEW LEADER ribbon lands on Africa (21.9 s). Its mix predated the v2 snapshot timings. The new mix, built from the current timings, adds the usual whoosh and impact there. This is still 1 chime.

## QC (all six)
- **Decode:** 0 errors.
- **Loudness:** −14.0 to −14.2 LUFS integrated.
- **True peak:** −1.5 to −1.7 dBTP.
- **Chimes:** ≤ 3.
- **ASR:** faster-whisper small.en on the last 9 s (16 kHz wav read with soundfile) confirms each new line.
- **Verse motion audit** (audit_motion.py 12 13 14): 0 violations. The first 10 s are all clips, with no frozen runs and no repeated frames.
- **Frames:** I viewed the frames of every new ending, both the end cards and the splice point.

| Old file (published) | New file | Duration before → after (s) | LUFS | True peak | Chimes | ASR of the last line | SHA256 (16) | Public URL |
|---|---|---|---|---|---|---|---|---|
| verse_v012_c3.mp4 | verse_v012_c4.mp4 | 44.811 → 44.280 | −14.1 | −1.5 dBTP | 2 | "Part 2 is next, Naaman, follow so you don't miss it." | `39741dedd3a82014` | https://pub-cbc0fc51ac104c4597ce921a2b72dcde.r2.dev/d4d1eeb9be316e6d/verse_v012_c4.mp4 |
| verse_v014_c3.mp4 | verse_v014_c4.mp4 | 43.900 → 45.333 | −14.0 | −1.5 dBTP | 2 | "Part 3 is next, a borrowed axe. Follow so you don't miss it." | `8a3669f26bb44a07` | https://pub-cbc0fc51ac104c4597ce921a2b72dcde.r2.dev/d4d1eeb9be316e6d/verse_v014_c4.mp4 |
| verse_v013_c3.mp4 | verse_v013_c4.mp4 | 35.767 → 36.973 | −14.1 | −1.5 dBTP | 2 | "Follow for the next story in context." | `bca6536c78532594` | https://pub-cbc0fc51ac104c4597ce921a2b72dcde.r2.dev/d4d1eeb9be316e6d/verse_v013_c4.mp4 |
| race002_short_v2_c3.mp4 | race002_short_v2_c4.mp4 | 52.003 → 56.200 | −14.2 | −1.7 dBTP | 3 | "A new Bible race every Sunday and Wednesday. Follow so you don't miss the next one." | `c7b3d1ed9f27a1c4` | https://pub-cbc0fc51ac104c4597ce921a2b72dcde.r2.dev/d4d1eeb9be316e6d/race002_short_v2_c4.mp4 |
| race003_short_v1_c3.mp4 | race003_short_v1_c4.mp4 | 46.664 → 50.867 | −14.2 | −1.5 dBTP | 2 | "A new Bible race every Sunday and Wednesday. Follow so you don't miss the next one." | `6a525fcdf63164c3` | https://pub-cbc0fc51ac104c4597ce921a2b72dcde.r2.dev/d4d1eeb9be316e6d/race003_short_v1_c4.mp4 |
| race004_short_v2.mp4 | race004_short_v2_c4.mp4 | 53.800 → 57.600 | −14.1 | −1.5 dBTP | 1 | "A new race every Sunday and Wednesday. Follow so you don't miss the next one." | `768465c60f64b7db` | https://pub-cbc0fc51ac104c4597ce921a2b72dcde.r2.dev/d4d1eeb9be316e6d/race004_short_v2_c4.mp4 |

**Notes on the results:**
- **v014** is now 45.3 s, just over the old 45 s fit target. The end extends by +1.43 s, inside the allowed 1.5 s.
- **Race durations:** each race grows by about 4 s (still under 58 s).
- **Upload:** every file went to R2 under a new `_c4` name. Before upload, each name was checked to be absent (404). No existing object was overwritten or deleted. Each public URL was downloaded again and its SHA256 matched in full.
- **Review copies:** `deliverables/review/videos/<name>_review.mp4`.
  - Five are byte copies.
  - verse_v013 is re-encoded at crf 20 to stay under 50 MB, because the master is 51.2 MB.
- **Buffer:** the CTA build did not touch Buffer; the swap is recorded below.

## Buffer swap (2026-12-12)

All 12 scheduled posts now point at the `_c4` files. Each `edit_post` changed only the video asset. Every read-back showed status `scheduled`, the `_c4` source, the new duration and the original `dueAt` (CT):

| Video | YouTube post | TikTok post | When (unchanged) |
|---|---|---|---|
| race002 | 6b1b698d8c76380bdda88291 | 6b1b69988c76380bdda88b13 | Dec 16, YT 12 PM / TT 4 PM |
| race003 | 6b1bfb5d36ed94699250e9eb | 6b1bfb67eadb57b0699af487 | Dec 20, YT 3 PM / TT 4 PM |
| race004 | 6b1bfb6b36ed94699250f1ac | 6b1bfb6ebe08e139d32e0e3a | Dec 23, YT 12 PM / TT 1 PM |
| v012 | 6b1aadad10743a008f03e1cc | 6b1aadafc25757311ffd3246 | Dec 26 |
| v014 | 6b1aadb3619aa8b764fe1c0e | 6b1aadb6c25757311ffd3665 | Dec 28 |
| v013 | 6b1aadb959c3064330a597f6 | 6b1aadbd619aa8b764fe2426 | Dec 30 |

**Hosting cleanup.** The old and `_c3` files stay in R2. The post check-ins were updated to delete the `_c4` files after posting, along with the older files:

| Check-in | Files |
|---|---|
| Dec 20 | race002 |
| Dec 31 | v011–v014; v011 has `_c3` only |
| Jan 5 | race003, race004 |
