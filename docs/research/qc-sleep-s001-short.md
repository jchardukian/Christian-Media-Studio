# QC: Psalms for Sleep teaser Short (s001_short, v1), 2026-12-13

File: `deliverables/review/videos/sleep_s001_short_v1.mp4`. Full numbers: `episodes/sleep/s001_short/qc.json` (written by `tools/sleep/qc_short.py`). Contact sheet: `deliverables/review/sleep/sleep_s001_short_v1_contact.jpg`. Cost: $0 (Kokoro, FluidSynth, code-drawn picture, local Whisper).

## Result: PASS

| Check | Result |
|---|---|
| Format | 1080x1920, 30 fps, H.264 yuv420p + AAC 48 kHz stereo, 50.54 s, 21 MB |
| Decode errors | 0 |
| Loudness | -14.0 LUFS integrated, true peak -1.9 dBTP, LRA 1.3 LU (target -14 / <= -1 dBTP) |
| Black frames | none (no fade from black: the picture and the hook title are up from frame 0) |
| ASR (faster-whisper small.en) vs script | 124/126 words (98.4%); the only difference is "loving kindness" heard as "lovingkindness" (same sound) |
| Scripture | 6/6 tokens verbatim WEB (Psalm 23:1-6; 23:1 starts after the heading "A Psalm by David.", as in s001); narrated sentences equal the resolved WEB text |
| Captions | 126/126 words, verse Shorts' word captions (Nunito Black capitals, navy outline, no box), gold: shepherd, still, restores, comfort, goodness, forever, hour |
| Chimes / sound effects | 0 |
| Motion (finished Short) | no motionless run at all (longest 0 s), every second of the first 10 s moving |
| Motion (night scene alone, no overlay) | no motionless run, first 10 s moving, no one-frame glitches |

The motion audit's one-frame-glitch heuristic fires on the finished Short at caption phrase changes (the captions' scale pop-in) and during the hook title's shrink into the tag; it does the same on the approved verse Shorts (211 flags on v006). Checked by eye (frames 21.88-22.05 s): normal pop-ins, no blink. On the night scene alone it reports none.

## Fixed during QC (cheap flaws)
1. **Too dark for a phone feed** (v1 draft): the long video's palette is made for a dark room. Added an exposure lift (tanh curve, shadows and mid-tones up, highlights rolled off) in `night_short.py`; same look and colours, now readable.
2. **Moon collided with the series tag and the shrinking hook title**: moved lower and left (below the tag, over the mountain, with its glitter path on the lake).
3. **Hook scrim muddied the night**: the verse Shorts' navy scrim is meant for bright paintings; opt-in `hook.scrim: 0.4` here (verse Shorts unchanged).
4. **Caption blinks**: where a phrase ended on punctuation and the next began 0.02-0.2 s later, the captions left the screen empty for a frame or a few (at 1.9, 20.2, 21.9, 23.3, 25.1, 26.4 s). The phrase is now held until the next one.

## Weak spots (honest)
- **Length 50.5 s**, over the 30-45 s aim: Psalm 23 in full at an unhurried pace is ~44 s, plus the spoken pointer. The voice is at speed 0.95 (s001: 0.82), so the Short is a little brisker than the sleep video itself.
- **"Tap the video below"** depends on the Related video being set in Studio; on TikTok there is no such link (see publish.md).
- The end card text holds ~5.5 s over the moving scene (scene moves; text static after its 1.3 s rise; the chevron bobs).
- Looks like s001 but is not frame-identical: recomposed 9:16 window, larger moon, more fireflies, dusk-to-night light shift over the Short, exposure lift.
