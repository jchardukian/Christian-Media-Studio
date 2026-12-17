# pillars_p005_noahyear: publish pack (scheduled 2026-12-17)

Files: `deliverables/review/videos/pillars_p005_noahyear.mp4` (YouTube: end card "Subscribe to see the next one") and `deliverables/review/videos/pillars_p005_noahyear_tt.mp4` (TikTok: end card "Follow to see the next one"; otherwise identical). 1080x1920, 30 fps, H.264 + AAC, 24.5 s. Cost $0 (code-drawn 3D, local TTS, original music).

**Length test:** 24.5 s, the short end of the length barbell (docs/research/virality-deep-dive-2026-12-16.md §2 P5); our earlier Shorts are 36–59 s. Hook and structure follow docs/research/why-they-went-viral-2026-12-16.md §4: the question is the first spoken words (0.05 s), the title, the frame-1 text and the first sentence make the same promise, one card in the first 10 s, the answer ("a year and ten days") is the last claim, and the last spoken line turns to the viewer.

**Spoken close:** per the lead's 2026-12-16 update (checklist rule 7: no exit CTA as the last line), neither master *says* "Subscribe"/"Follow"; the last line is "Over a year of waiting, inside, for one word from God." The YouTube end card still reads "Subscribe to see the next one" (owner rule 2026-12-14), TikTok's "Follow to see the next one". **This departs from the owner's "spoken + end card" Subscribe rule; owner to confirm.** If the owner wants it spoken, a re-mix with "Subscribe to see the next one." after the last line adds ~1.8 s ($0).

**YouTube title (55 chars):** It Rained 40 Days. How Long Was Noah in the Ark? #shorts

Alternatives: "How Long Was Noah Really in the Ark? #shorts" (44) · "Noah Wasn't in the Ark for 40 Days #shorts" (42)

Frame-1 text: "IT RAINED 40 DAYS / But how long was Noah in the ark?" First words: "It rained forty days. But how long was Noah in the ark?" On screen the rain and the time in the ark are separate: "DAY 40 · IT RAINED", then "IN THE ARK: ? · RAIN: 40 DAYS (GENESIS 7:12)", and at the reveal "1 YEAR + 10 DAYS · IN THE ARK · BY GENESIS' OWN DATES". Narration reveal: "In the ark, by Genesis' own dates, a year and ten days." (Lead, 2026-12-16: make clear it RAINED 40 days but Noah was IN the ark over a year.)

**YouTube description:**
> It rained forty days (Genesis 7:12). But how long was Noah in the ark? The rain was the short part: "the waters flooded the earth one hundred fifty days" (Genesis 7:24). The flood began "in the six hundredth year of Noah's life, in the second month, on the seventeenth day of the month" (7:11), and "in the second month, on the twenty-seventh day of the month, the earth was dry" (8:14) in Noah's 601st year (8:13). Only then did God say, "Go out of the ship" (8:16).
>
> By Genesis' own dates that is one year and ten days. In days it depends on the calendar: about 370 days if every month had 30 days (an assumption; the 150 days of 7:24 match five 30-day months). God warned Noah seven days before the rain (7:4, 7:10); Genesis 7:13 says the family entered the ark "in the same day" the flood began, so we count from 7:11.
>
> References: Genesis 7:4, 7:10–13, 7:24; 8:3–5, 8:13–18.
>
> 3D animation drawn in code by us (no AI pictures). Narration: synthetic voice. Music: original.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #NoahsArk #Genesis #BibleFacts #Shorts

**Tags:** bible, noah's ark, noah, how long was noah in the ark, the flood, genesis 7, genesis 8, bible facts, 40 days and 40 nights, christian

**TikTok caption:** It rained 40 days (Gen 7:12). But how long was Noah in the ark? The waters flooded the earth 150 days (7:24). The flood began year 600, month 2, day 17 (7:11); the earth was dry month 2, day 27 the next year (8:13–14). In the ark, by Genesis' own dates: a year and ten days. #Bible #BibleTok #NoahsArk #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice), as on p003/p004. TikTok: AI-generated label **on** (synthetic voice). No AI images.

YouTube category Education (27), not made for kids.

## QC (2026-12-17, `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p005_noahyear_contact.jpg`)
- YT master sha256 `918ecbb7ed9c3c168e2dc0f169e81ce04d4e0c919981badd7d361be99fd4b718`; TikTok `_tt` sha256 `6a9b37738c73278c57a6a3df6f3063be4f51952b9dc899faab4b8b9c03502950`.
- 24.5 s, 735 frames, 0 decode errors, no freezes > 1 s, −14.3 LUFS, true peak −1.6 dBTP (both files).
- Chimes: 2 (6.9 s DAY 150, 17.7 s the reveal). Other cues: thunder at the two lightning flashes (0.15 s, 2.5 s), a low rain wash 0–4.7 s, a whoosh on each of the 5 cuts, a thud as the door ramp lands.
- Motion: the 3D camera, sea and rain move throughout; first 10 s all animation; longest near-still 0.1 s; lowest per-second motion 0.26 (end card push-in). Rule: pass.
- ASR of the final audio (faster-whisper small.en): 100% (65/65 script words).
- First spoken word at 0.05 s; one card in the first 10 s (Gen 7:24); the answer is the last claim (17.5 s); last line turns to the viewer.
- Scripture gate: `tools/scripture.py` OK; cards Gen 7:24, 8:14, 8:16 checked by hand as exact WEB substrings (8:16's opening quote mark dropped).
- Digits: all on-screen digits are Nunito (counter, chips, month strip, end-card reference); card text has no digits (asserted in `noahyear_finish.py`); Fraunces only for words.
- Fixed before the final: "GENESIS 7:11 → 8:14" chip overlapped the month strip and the arrow was a missing glyph (now "GENESIS 7:11 TO 8:14", moved below); strip labels given an outline (low contrast on the dawn sky); door glow toned down (read as a white window); ribs/rail no longer cross the door opening; hook reworded per the lead (rain 40 days vs time in the ark) with beats placed at the rendered times.

## Known weak spots (not fixed)
- The hook frames are dark and the ark reads as a long, low silhouette at first; the rain is a 2D overlay.
- The ark rests on a broad, flat green saddle that looks more like a plain than a mountain from most angles; the far peaks are soft in the haze.
- The eight figures are small, faceless cones and only clear in the last 2 s before the end card.
- Frames rendered at 0.6 scale (648×1152) and Lanczos-upscaled; text is drawn at full 1080×1920. The 3D is softer than p004 (0.75).
- The spoken close has no "Subscribe" (see above): owner to confirm.


## Scheduled (owner: "You can schedule all except Abraham", 2026-12-17)
- YouTube Tue Dec 22 4 PM CT: Buffer `6b23e9a7cd1a9ed4d8b7a9e8` (R2 `pillars_p005_noahyear_918ecbb7.mp4`).
- TikTok Tue Dec 22 5 PM CT: Buffer `6b23e9af23d0df237af408cd` (R2 `pillars_p005_noahyear_tt_6a9b3773.mp4`).
