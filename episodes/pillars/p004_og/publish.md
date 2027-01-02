# pillars_p004_og: publish pack (NOT scheduled; for the owner's review)

Files: `deliverables/review/videos/pillars_p004_og.mp4` (YouTube: end card "Subscribe to see the next one") and `deliverables/review/videos/pillars_p004_og_tt.mp4` (TikTok: "Follow to see the next one"; otherwise identical). 1080x1920, 30 fps, H.264 + AAC, 35.8 s. Cost $0 (code-drawn 3D, local TTS, original music).

**Proposed slot:** **Thu Jan 14**, YT 12 PM / TT 1 PM CT (the pillar/race slot), alongside v020 Aaron's staff, as proposed 2026-12-16. Not scheduled.

**YouTube title (45 chars):** King Og's Bed Was About 13½ Feet Long #shorts

Alternatives: "King Og's Bed Was Over 13 Feet Long #shorts" (43) · "King Og's Bed vs. a King-Size Bed #shorts" (41)

(Coordinator note 2026-12-16: title, caption and hook say "about 13½ ft", not an exact figure, because the cubit length is uncertain.)

**YouTube description:**
> How big was King Og's bed? Deuteronomy 3:11: "For only Og king of Bashan remained of the remnant of the Rephaim. Behold, his bedstead was a bedstead of iron. Isn't it in Rabbah of the children of Ammon? Nine cubits was its length, and four cubits its width, after the cubit of a man." At a common cubit of about 18 inches, that is about 13½ × 6 ft (162 × 72 in): just over twice the length of a king-size bed (80 in), long enough for two 6-ft men head to toe, and over 4 ft longer than the tallest man on record, Robert Wadlow (8 ft 11.1 in).
>
> The Bible gives the size of Og's bed, not his height. The Rephaim are described as "tall, as the Anakim" (Deuteronomy 2:21).
>
> How we measured: a cubit was a forearm's length and varied. The verse says "the cubit of a man", so we use 18 in (45.7 cm); the longer royal cubit (~20.6 in) would make it about 15½ ft. Real sizes in the 3D scene: king-size bed 76 × 80 in (Sleep Foundation), Robert Wadlow 2.72 m / 8 ft 11.1 in (Guinness World Records), figures 6 ft. "Bedstead of iron" is the World English Bible's reading; some scholars read it as a stone (basalt) sarcophagus. The bed and room are an illustration: the text gives only the size and "iron".
>
> References: Deuteronomy 3:11; 2:20–21; Joshua 12:4.
>
> 3D animation drawn in code by us (no AI pictures). Narration: synthetic voice. Music: original.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #KingOg #Giants #BibleFacts #Shorts

**Tags:** bible, king og, og of bashan, og's bed, giants in the bible, rephaim, deuteronomy 3, bible facts, to scale, christian

**TikTok caption:** King Og's bed was about 13½ feet long. Deuteronomy 3:11: 9 × 4 cubits ≈ 13½ × 6 ft at a cubit of about 18 inches. Twice a king-size bed, two 6-ft men head to toe, and the tallest man on record (8 ft 11) still has 4+ ft to spare. The Bible gives his bed, not his height. #Bible #BibleTok #Giants #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice), as on p003. TikTok: AI-generated label **on** (synthetic voice). No AI images in this one.

YouTube category Education (27), not made for kids.

## QC (2026-12-16, `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p004_og_contact.jpg`)
- YT master sha256 `13b4459eaab756127d2b6bb7b9b6ab80f6848e2a0cb919c85d2203d7b144f452`; TikTok `_tt` sha256 `a88da8a4f1353f27efbe7f273380fd612853709833a9a0758f86ff2b6c148f38`.
- 35.8 s, 1074 frames, 0 decode errors, no freezes > 1 s, −14.1 LUFS, true peak −1.5 dBTP (both files).
- Chimes: 2 (13.6 s "thirteen and a half feet", 24.05 s "eight foot eleven"). Other cues: whoosh + thud as the bed lands (0–0.4 s), a whoosh on each of the 6 cuts and on the king bed's slide.
- Motion: the 3D camera moves throughout; first 10 s all animation; longest near-still 1.0 s (end card over the blurred live frame, slow push-in). Rule: pass.
- ASR of the final audio: 98.9% (92/93); the one miss is "Rephaim" (said REF-ay-im; Whisper spells it "refaeum").
- Scripture gate: `tools/scripture.py` OK (Deut 3:11 verbatim WEB); both cards checked by hand.
- Hook and labels say "≈13½ FT" and the subline "at an ~18-inch cubit"; narration: "King Og's bed was about thirteen and a half feet long."
- Fixed before the final: hook label overlapped the standing figure (moved onto the bed); king-bed shot reframed (first framing put the king bed nearer the camera, so perspective made it look as big as Og's); "to spare" label moved below the Wadlow label; a shadow lift (gamma 0.85) for the night scene.
- Known, not fixed: in the king-bed shot the window reads as a black rectangle (dark hills fill it from that high angle); captions split "THIRTEEN AND A / HALF FEET LONG." across two groups.
- Captions: Short style (Nunito Black capitals, navy outline, word-by-word, key words gold, no box); hidden while a Scripture card shows.

## Scheduled (owner: "Approved to schedule all", 2026-12-16)
- YouTube Thu Jan 14, 4 PM CT: Buffer `6b22aec881c285a9a1b335d2` (R2 `pillars_p004_og_13b4459e.mp4`, Buffer reads 35.8 s).
- TikTok Thu Jan 14, 5 PM CT: Buffer `6b22aecb80b9cf0bac0ea11a` (R2 `pillars_p004_og_tt_a88da8a4.mp4`, 35.8 s).
