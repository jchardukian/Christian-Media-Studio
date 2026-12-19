# QC report: verse v007 and v008 (2026-12-09, run 3): DONE, ready for owner review

## Deliverables (not committed, pushed or published)
| | v007 (1 Samuel 17:28–37) | v008 (Mark 1:40–42) |
|---|---|---|
| Master | episodes/verse/build/v007.mp4 | episodes/verse/build/v008.mp4 |
| Review copy | deliverables/review/videos/verse_v007_v1_review.mp4 | deliverables/review/videos/verse_v008_v1_review.mp4 |
| Contact sheet | deliverables/review/verse_v007_contact.png | deliverables/review/verse_v008_contact.png |
| Format | 1080x1920, 30 fps, H.264 + AAC 48 kHz stereo | same |
| Length | 44.94 s | 41.30 s |
| Loudness (final AAC) | −14.2 LUFS, true peak −1.3 dBTP, LRA 1.2 LU | −14.4 LUFS, true peak −1.4 dBTP, LRA 2.4 LU |
| ASR (faster-whisper, final file) | 124/124 words (100%) | 108/108 words (100%) |
| scripture.py | 6 quotations verbatim WEB | 10 quotations verbatim WEB |
| audit_motion.py, plan checks | 0 violations | 0 violations |
| audit_motion.py, frame checks on built track | 1348 frames: 0 frozen runs, 0 repeated or reversed frames | 1239 frames: 0 frozen runs, 0 repeated or reversed frames |

v001–v006: the audit_motion output is identical to before (diffed).

## Ledger (episodes/verse/ai/ledger.json): $12.71 → **$15.86** (this run: $3.15; hard cap $17.99, batch cap FAL_CAP=15.90)
| Paid call (run 3) | Result | Cost |
|---|---|---|
| Clip m2 (5 s), made alone first to test the balance | OK | $0.21 |
| Clips g1 g2 g4 g6 g7 m1 m3 m4 m5 m6 m7 m8 (5 s each) | All OK, all downloads complete (121 frames, 0 decode errors) | $2.52 |
| Clip g8 (10 s) | OK (241 frames) | $0.42 |

- There were no 403 refusals and no retakes. Free disk space stayed at 15–17 GB the whole time (watched every 10 s, stop threshold 5 GB).
- Over all runs, $2.94 of the total paid for clips lost to the full disk in run 2. Run 3 re-made them.
- Earlier runs are in the run-2 report (commit f00e142): pictures $1.36; clips g3, g5 and the cut-off g4 $0.63; lost clips $2.73.

## Clip QC (all 16 clips viewed as 6-frame strips, key frames at full size)
- **Motion:** every clip has real forward motion, with no morphing, extra limbs or text.
- **David** has the same face and look in g1–g8, and Eliab in g2–g4. Saul is the same in g6 and g7.
- **Jesus** has the same face, hair, beard, cream robe and terracotta mantle in m1, m2, m5, m6 and m8. He looks warm and reverent.
- **The man** has the same face and grey cloak in m2–m8. His pale patches are faint (m3), with no sores. In m7 his hands are clean and his face shows joy.
- **Restraint:** the touch (m2, m6) and the embrace (m8) are gentle. God is not depicted, there is no Goliath and no blood, and there is no sword or armour at the brook.

**One real flaw, fixed for $0:** about 2.7 s into the g4 clip, David's bare legs turn into trousers and boots (out of period, and inconsistent with his look elsewhere). A retake would have gone past the $15.90 cap. Instead:
- g4 is used only up to 3.40 s (`shots.USABLE`, which the audit enforces).
- A slight push-in (1.25–1.28x, framed high; `build_track.MOVE['g4']`) keeps his legs out of frame. I checked frames 0–102.
- g5 (the keeper and his flock) now runs on under "He answers in one line". The cut to David's turn lands on "then turns away" at 20.00 s, with g4 at 0.96x.
- v007.json `shot_timing_note`, and the `covers` fields for g4 and g5, are updated to match.

**Second fix, $0 (v008):** the Mark 1:40, 1:41 and 1:42 cards sat at the default height (y 900). They covered the begging hands (m5), Jesus' touch (m6, the key image) and the healed hands (m7). I moved those three cards to y 1330, under the action. Captions hide while a card is up, so nothing clashes. Re-rendered and checked: the plea, the touch and the clean, raised hands are now visible above the cards.

**Build fixes (no visual change):**
- g8's tail under the end card went from 0.715x to 0.705x.
- v008's m1 and m2 second segments now run at 0.98x, and m8's tail at 0.60x.
- Why: the builder correctly refused segments that, after the seek, came up one source frame short at the clip's very end.

Final cut lists are in `shots.EDIT`:
- **v007:** g1 0–2.96 | g2 –8.40 | g3 –13.86 | g4 –15.58 | g5 –20.00 | g4 –21.74 | g6 –26.48 | g7 –31.30 | g8 –35.96 | g1 –38.42 | g8 –44.94 (end card from 40.94)
- **v008:** m1 0–3.18 | m2 –5.94 | m3 –10.24 | m4 –14.68 | m5 –19.94 | m1 –21.80 | m6 –26.84 | m7 –32.42 | m2 –34.70 | m8 –41.30 (end card from 37.29)

**Frame QC of the final masters:** every shot appears in the contact sheets. Also checked at full size: 0.5–3.3 s (hook label), 14–22 s (v007's g4 fix), and v008 1, 4, 19, 23, 25, 29 and 36 s.
- **Hook label** (white box, black text) shows for the first ~3 s.
- **Series tag** shows except while cards are up. Captions are readable.
- **Scripture cards** fade in and out cleanly.
- **End card:** "Follow for more verses in context" sits over the live, blurred end of the last clip, with no frozen background. In v007 that is David walking by the brook; in v008 it is the embrace.

## Remaining flaws (minor; none blocks review)
1. **v007 at 28–37 s:** the 1 Samuel 17:37 card (the main verse, at y 900) covers the middle of the brook shot. Above and below it you can still see David picking stones and then walking to the front. I left it where it is because a lower card would cover the stones. Moving it is $0 if the owner prefers.
2. **v007, end of the g4 shot (≈20–21.7 s):** it is a tighter, slightly softer push-in (1.28x of a 716 px-wide clip). It reads fine on a phone.
3. **g3 (v007, 8.4–13.9 s):** there is a small smoke wisp in the background. It sits under the dimmed 17:28 card.
4. **Cards over Leviticus (v008, 8–14 s):** these cards cover the man's torso, but his face stays visible above them. That matches v001–v006 and was left as it is.
5. **Clip resolution:** the Kling clips are 716x1284 and are upscaled to 1080x1920. They are slightly softer than the stills, as in v001–v006.

## Code and file changes this run (uncommitted, on top of f00e142)
- **shots.py:** the `USABLE` dict; EDIT['7'] (g5/g4 re-cut, g8 tail 0.705x); EDIT['8'] (m1 and m2 second segments 0.98x, m8 tail 0.60x).
- **build_track.py:** `MOVE['g4']` push-in.
- **audit_motion.py:** applies `shots.USABLE` as the clip's usable end.
- **v008_overlay.js:** Mark cards at y 1330.
- **v007.json:** g4/g5 `covers` and `shot_timing_note`.
- **ledger.json:** the run-3 calls.
- **New, untracked files:** clips g1 g2 g4 g6 g7 g8 m1–m8, the review copies and the contact sheets. `clip/raw/g4_partial_89of121frames.mp4` (from run 2) is no longer needed and can be deleted.
