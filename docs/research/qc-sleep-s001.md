# QC report: Psalms for Sleep s001 (v1), 2026-12-13

**Status: built (v1) and QC'd, for the owner's review only.** Nothing uploaded, scheduled or published. Spend: $0. The voice is Kokoro bm_george, the music is FluidSynth, and the picture is drawn in code. No paid API was used.

## Deliverables
| | |
|---|---|
| Full video (not in git, gitignored) | deliverables/review/videos/sleep_s001_v1_full.mp4 (437.7 MB, 58:56) |
| Review excerpt (in git) | deliverables/review/videos/sleep_s001_v1_excerpt.mp4 (19.5 MB, 2:58: the first 90 s, then 29:50–31:20, joined with a 1.5 s crossfade) |
| Contact sheet | deliverables/review/sleep/sleep_s001_v1_contact.jpg (one frame per minute) |
| Thumbnail | deliverables/thumbnails/sleep/thumb_sleep_s001.jpg (1280x720) |
| Subtitles, chapters, description | episodes/sleep/s001/publish/sleep_s001.en.srt, episodes/sleep/s001/publish.md |
| Machine-readable QC | episodes/sleep/s001/qc.json (includes motion_audit) |
| Tools | tools/sleep/ (make_script, narrate_sleep, music_sleep, night, captions, build.sh, qc, audit_motion, contact, thumb) |

## QC table (final file)
| Check | Result | Pass |
|---|---|---|
| Format | 1920x1080, 24 fps, H.264 yuv420p + AAC 48 kHz; 3536.04 s (58:56); 437.7 MB, 1038 kb/s | yes |
| Loudness (ebur128, peak=true) | −16.0 LUFS integrated, true peak −4.5 dBTP, LRA 2.9 LU | yes (target −16, TP ≤ −1.5) |
| Speech level across sections | spread 0.38 dB (no jumps between psalms) | yes |
| Chimes / bells / percussion | none (pad, slow strings, soft piano only) | yes |
| Full decode (`ffmpeg -v error -f null`) | 0 errors | yes |
| Black detection | only 3533.9–3536.0 s (the planned fade-out) | yes |
| Motion audit (audit_motion.py, the owner's rule) | 0 motionless seconds, longest still run 0 s, the first 10 s move every second, 0 one-frame glitches; the 1 s change share is at least 0.14% of pixels (median 1.06%) | yes |
| freezedetect (−60 dB, 2 s; info) | 288 spans of 2–4.25 s, 0 over 5 s | info (see notes) |
| Scripture (tools/scripture.py verify) | 392 quotations verbatim WEB, 0 problems | yes |
| ASR (faster-whisper small.en on the final mp4, 16 kHz wav via soundfile) | 6784 / 6836 words (99.2%) | yes (misses are spellings, see notes) |
| Captions | 1101 phrases, 0 overlaps, shortest 1.02 s, ≤2 lines of ≤46 chars; 37 chapters | yes |
| Contact sheet | dusk → night → deep night → pre-dawn, checked by eye | yes |

## Notes on the checks
- **"Selah":** Kokoro reads it SEL-uh, which is a standard pronunciation. Without a prompt, Whisper writes it as "zellow", which accounts for about 17 of the 52 ASR misses. The rest are spellings (forevermore, O/oh, Herman, miser, liar) or noise. "lead" (shown as "light") was checked by ear and is spoken correctly.
- **freezedetect:** this is information only. The motion here is slow and local (stars turning, ripples, clouds, fireflies, a sub-pixel camera drift), so ffmpeg's whole-frame noise test at −60 dB counts short spans as frozen. The owner's rule (nothing motionless for more than 5 s, the first 10 s animated) is checked by audit_motion.py. It looks at the share of pixels that changed over each 1 s window, and every second of the video moves.
- **Black:** only the planned fade-out in the last ~2 s.

## Independent review (one reviewer, separate session, given the files rather than my conclusions)
**Verdict: "ship after fixes".** It compared the video side by side with ep002 and the verse Shorts.

| Finding | Action ($0) |
|---|---|
| All 391 verses match the WEB. The intro and outro are accurate. The titles don't overpromise ("1 Hour" for 58:56 is fine). | None needed |
| Sound: the music sits ~19 dB under the voice, with no chimes or percussion | None needed |
| publish.md links to qc.json and this report, which didn't exist yet | Both now exist |
| The far-lake strip with hanging treetops reads like an error | Far hills made darker, with mist between them and the back range |
| The motion is too subtle and reads as a still image on a phone | Clouds faster and more visible, more fireflies in deep night and pre-dawn, a slow sub-pixel camera drift, paper grain |
| The opening fade means the first 10 s aren't fully animated | Fade-in cut from 2.5 s to 0.6 s. The audit shows every second of the first 10 s moving |
| Captions break mid-phrase, and the dimmest ones nearly vanish | Captions now break only at clauses or balanced points and run ≥1.0 s (short pieces merged; long ones on two lines). They are brighter (~65% opacity, was dimmer) |
| The title-card subtitle and psalm labels are too small and dim | About 1.5× larger and brighter |
| The thumbnail background is flat | Regenerated with the paper texture and a brighter moonlit frame |
| The picture is a flat code-drawn illustration, unlike the channel's hand-painted art | **Not fixed:** the $0 brief rules out AI images. It's the main gap in channel consistency (see open choices) |

After the fixes the video was re-rendered twice. The second of these re-renders gave captions a minimum length after the motion audit flagged two blinks (0.6 s captions). All QC above was re-run on the final file.

## Open choices for the owner
1. **Title:** three options in publish.md. Recommended: "Psalms for Sleep | 1 Hour of Calm Scripture to Fall Asleep".
2. **Dim captions** (Nunito Black, no box, ~65% opacity). They can be turned off entirely, since sleep viewers often prefer none; the .srt covers accessibility.
3. **Loudness −16 LUFS** (as briefed). Many sleep channels sit quieter, around −20 to −23.
4. **The look:** keep the code-drawn night scene, or approve a few painted plates in the channel's style (a small fal spend) for v2.
5. **Psalm selection:** 35 psalms. 139, 63 and 3 were left out for length.
