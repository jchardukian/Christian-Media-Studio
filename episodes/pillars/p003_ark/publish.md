# pillars_p003_ark: publish pack (SCHEDULED Mon Jan 11 2027; owner approved as is 2026-12-15)

Files: `deliverables/review/videos/pillars_p003_ark.mp4` (YouTube: end card "Subscribe to see the next one") and `deliverables/review/videos/pillars_p003_ark_tt.mp4` (TikTok: "Follow to see the next one"; otherwise identical). 1080x1920, 30 fps, H.264 + AAC, 35.0 s. Cost $0 (code-drawn 3D, local TTS, original music).

**Proposed slot:** **Mon Jan 11**, YT 12 PM / TT 1 PM (the pillar/race slot). Jan 11 is the one empty day between race007 (Jan 10) and v019 Jonah (Jan 12) / race008 (Jan 13), so it closes the gap the 2026-12-14 weekly review flagged ("Jan 11 Noah's-ark-to-scale pillar"). Thu Jan 14 is also empty, but it sits in a 3-day gap (Jan 14–16) that needs more than one Short anyway; filling Jan 11 keeps Jan 10–13 unbroken now. Not scheduled.

**YouTube title (52 chars):** Noah's Ark Was Longer Than a Football Field #shorts

Alternatives: "Noah's Ark to Scale: 450 Feet Long #shorts" (42) · "How Big Was Noah's Ark Really? #shorts" (38)

**YouTube description:**
> How big was Noah's ark? Genesis 6:15 gives it: "The length of the ship shall be three hundred cubits, its width fifty cubits, and its height thirty cubits." At a common cubit of about 18 inches, that is 450 × 75 × 45 feet: longer than an NFL field (360 ft with both end zones), nearly two Boeing 747s nose to tail (231 ft 10 in each), and about as tall as a 4-story building. Inside: "lower, second, and third levels" (Genesis 6:16).
>
> How we measured: a cubit was a forearm's length and varied. We use 18 in (45.7 cm); the longer Egyptian royal cubit (~20.6 in, 52.4 cm) gives about 515 ft, shown as the gold outline. Everything in the 3D scene is at true size: NFL field 360 × 160 ft (NFL Rule 1), Boeing 747-400 231 ft 10 in long / 211 ft 5 in span / 63 ft 8 in tail (Boeing airport planning data), building 44 ft (4 × 11 ft), people 6 ft. The text gives the ark's size, a roof, a door in its side and three levels, not its exact shape; we draw a box-like vessel (the Hebrew word, tevah, is also used for baby Moses' basket). The World English Bible calls it "the ship".
>
> References: Genesis 6:14–16.
>
> 3D animation drawn in code by us (no AI pictures). Narration: synthetic voice. Music: original.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #NoahsArk #Genesis #BibleFacts #Shorts

**Tags:** bible, noah's ark, noah's ark size, how big was noah's ark, ark to scale, cubits to feet, genesis 6, bible facts, christian, noah

**TikTok caption:** Noah's ark was longer than a football field. Genesis 6:15: 300 × 50 × 30 cubits = 450 × 75 × 45 ft at an 18-inch cubit (~515 ft with the royal cubit). True-size 3D: NFL field, two 747s, a 4-story building. #Bible #NoahsArk #BibleTok #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice), as on the ep006 Shorts. TikTok: AI-generated label **on** (synthetic voice). No AI images in this one.

YouTube category Education (27), not made for kids.

## QC (2026-12-15, `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p003_ark_contact.jpg`)
- YT master sha256 `70a7cd3bb318105f349ff630be23be07ed7ca5c96dc40bca81ac9e278127cfd1`; TikTok `_tt` sha256 `0502ded85ab1308c2ae2dcef69521651f0a359f534cd1f2924c8bdbd8205f5bf`.
- 35.0 s, 1050 frames, 0 decode errors, no freezes > 1 s, −14.2 LUFS, true peak −1.5 dBTP (both files).
- Chimes: 2 (14.0 s "450 FT", 28.3 s royal cubit). Other cues: whoosh + thud as the ark lands (0.6–0.85 s), a whoosh on each of the 4 cuts.
- Motion: the 3D camera moves throughout; the ark drops onto the field in the first 0.85 s; longest near-still 2.7 s (end card over the blurred live frame, slow push-in). Rule (no still > 5 s; first 10 s animated): pass.
- ASR of the final audio: 100% (81/81 words, numerals normalised).
- Scripture gate: `tools/scripture.py` OK (Gen 6:15, 6:16 verbatim WEB). Cards show the exact WEB text ("ship", as the WEB has it).
- Looked at: the contact sheet and full-res frames at 2.5, 20, 23.3, 26.9 and 33 s. Fixed before the final: the width and length labels overlapped (11–18 s), the deck labels sat at the frame edge, the "common/royal" labels overlapped, the "people" pin pointed at the ark wall, the end card was nearly still (push-in added), and a light contrast/saturation grade (the raw render read brown-on-brown).
- Captions: Short style (Nunito Black capitals, navy outline, word-by-word, key words gold, no box); hidden while a Scripture card shows the same words.

## Scheduled (2026-12-15, owner: "I think it's fine")
- YouTube Mon Jan 11 2027 12:00 PM CT, Buffer 6b2148e46c5820fefbec4d85, R2 `p003_ark_yt_70a7cd3b.mp4`.
- TikTok Mon Jan 11 2027 1:00 PM CT, Buffer 6b2148e8210ecdf60d135a21, R2 `p003_ark_tt_0502ded8.mp4`.
- Paid cinematic upgrades deferred: revisit at 100+ subscribers or mid-January 2027, whichever comes first.
