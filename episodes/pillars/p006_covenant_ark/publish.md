# pillars_p006_covenant: publish pack (scheduled 2026-12-17)

Files: `deliverables/review/videos/pillars_p006_covenant.mp4` (YouTube: spoken + end card "Subscribe for the next one") and `deliverables/review/videos/pillars_p006_covenant_tt.mp4` (TikTok: "Follow for the next one"; otherwise identical, claim on screen and spoken from 0 s in both). 1080x1920, 30 fps, H.264 + AAC, **126.3 s** (long-Short length test, 90–140 s band). Cost $0 (code-drawn 3D, local TTS, original music).

**YouTube title (62 chars):** The Ark of the Covenant Held 3 Things. Where Did 2 Go? #shorts

(First cut's title, replaced 2026-12-17 with the hook rework: "3 Things Were Kept With the Ark of the Covenant. What Happened to 2? #shorts".)

Alternatives: "3 Things Were in the Ark of the Covenant. 2 Vanished. #shorts" (avoid: "vanished" claims more than 1 Kings 8:9) · "What Was Inside the Ark of the Covenant? #shorts" (48) · "The Ark of the Covenant, to Scale #shorts" (41)

**Hook (reworked 2026-12-17; owner: the first hook was weak and would get a bad swipe rate).** Hook = title = frame 1 = first sentence: on screen "THE ARK HELD 3 THINGS. / WHERE DID 2 GO?" over the moving 3D ark; spoken from 0.05 s "The Ark of the Covenant held three things. By King Solomon's day, two of them were gone. So which two? And where did they go?" (first cut opened "Hebrews lists three things kept with…", a weak first noun). Accuracy: "held" rests on Hebrews 9:4 ("in which was"); "gone" means gone from the ark, per 1 Kings 8:9 ("nothing in the ark except the two stone tablets"); what became of the jar and rod is still left open, and the Exodus/Numbers "before the Testimony" detail is still said at 63 s.

**YouTube description:**
> The Ark of the Covenant held three things, and by King Solomon's day two of them were gone. Hebrews 9:4 says the ark held "a golden pot holding the manna, Aaron's rod that budded, and the tablets of the covenant." But at Solomon's temple, 1 Kings 8:9: "There was nothing in the ark except the two stone tablets which Moses put there at Horeb." What happened to the jar and the rod? The Bible never says.
>
> To scale: Exodus 25:10 gives 2½ × 1½ × 1½ cubits. At a common cubit of about 18 inches that is about 3¾ ft long and 2¼ ft wide and high (about 114 × 69 × 69 cm), shown next to a 6-ft man. The cubit varied; a longer royal cubit (~20.6 in) makes it about 4.3 ft long.
>
> One detail: Exodus 16:33–34 and Numbers 17:10 say the jar of manna and Aaron's rod were laid up "before the Testimony"; Hebrews 9:4 says "in which was". Readers explain this in different ways; we show both and don't settle it. What became of the ark itself is not recorded in the Bible: hidden, taken to Babylon, or taken to Ethiopia are traditions, none confirmed. The last time the Bible mentions it is John's vision (Revelation 11:19).
>
> The 3D scene is an illustration: the cherubim, gold, veil and temple are drawn from the text, not from a known original.
>
> References: Exodus 25:10–22; 16:33–35; Numbers 17:8–10; Deuteronomy 10:1–5; Hebrews 9:4; 1 Kings 8:9; 2 Chronicles 5:10; Revelation 11:19; Exodus 20.
>
> 3D animation drawn in code by us (no AI pictures). Narration: synthetic voice. Music: original.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #ArkOfTheCovenant #BibleFacts #Shorts

**Tags:** bible, ark of the covenant, what was in the ark, hebrews 9, 1 kings 8, aaron's rod, manna, ten commandments, bible facts, to scale, christian

**TikTok caption:** The Ark of the Covenant held 3 things. Where did 2 go? Hebrews 9:4 names the jar of manna, Aaron's rod and the tablets. By Solomon's day only the tablets were inside (1 Kings 8:9). What happened to the other 2? The Bible never says. Shown to scale: about 3¾ ft long at an 18-inch cubit. #Bible #BibleTok #ArkOfTheCovenant #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice), as on p003/p004. TikTok: AI-generated label **on** (synthetic voice). No AI images.

YouTube category Education (27), not made for kids.

## QC (2026-12-17, after the hook rework; `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p006_covenant_contact.jpg`; first-3-s hook sheets `deliverables/review/pillars_p006_covenant_hook3s.jpg` and `_tt_hook3s.jpg`)
- YT master sha256 `c0fdb1a29f7dc5ce478328559302be03dde22c5c10e501b89cc7d6d2f8660525`; TikTok `_tt` sha256 `276edc06b646836ec17524230bcf2eea4c30da81c05537431055cca8b74208ce`. 76.9 MB each (under the 95 MB cap).
- 126.3 s, 0 decode errors, no freezes > 1 s, −14.0 LUFS, true peak −2.1 dBTP (both files; the first encode measured −1.4 dBTP, so the audio was re-muxed through a limiter, video copied).
- Chimes: 3 (21.0 s "about three and three-quarter feet", 80.65 s "There was nothing in the ark", 109.3 s "God's temple that is in heaven"). Other cues: whoosh + thud as the ark lands (0–0.4 s), soft whooshes on cuts.
- Motion: 3D camera moves throughout; first 10 s all animation; longest near-still 0.63 s (TT 0.77 s). Rule: pass. Frame-1 average luma ~66 (bright gold ark).
- ASR of the final audio: 97.5% (349/358); misses are homophones ("ark" → "arc" ×5, "manna" → "manor" ×3) and one "a" → "the". The hook is heard word for word. TT ending heard as "Follow for the next one."
- Scripture gate: `tools/scripture.py` OK (8 quotations, both scripts); 4 cards (Exod 25:10, Heb 9:4 excerpt, 1 Kgs 8:9, Rev 11:19) unchanged, exact WEB substrings.
- Hook rework build: only 0–11.9 s re-rendered (frames 1–358); the rest is copied from the first-cut master (one more encode generation). The join (frame 358/359) is checked frame by frame: no caption or picture pop.
- Digits: every on-screen digit is Nunito (hook "3" and "2" included); cards contain no digits.
- Checklist (why-they-went-viral §4): question/broken assumption at 0.05 s with "Ark of the Covenant" and a number in the first 7 words; title, frame 1 and first sentence make the same promise (3 things, 2 gone); stakes by 5 s; second open loop at the midpoint; reveal in the last third (1 Kgs 8:9 at 80 s, Rev 11:19 at 109 s); no card in the first 10 s; ends on a viewer line before the Subscribe/Follow line (owner kept the endings, 2026-12-17).

## Weak spots (known, not fixed)
- The "laid up before the Testimony" visual (jar and rod set out in front of the ark, then back) is brief (~1 s).
- "BUDDED" label shows over the bare rod for ~3 s (50–52.8 s) before the blossoms regrow.
- Interior shots into the open ark are bright and a bit washed out (top light).
- The "6 FT" pill on the man sits close to the top edge in one shot.
- Spoken "Subscribe/Follow for the next one." is the last line (after the viewer-facing payoff line); the owner chose to keep it (2026-12-17).
- Rendered at 0.6 scale and 5 samples (shared CPU); upscaled, slightly soft on fine gold detail. Encoded at CRF 21 to stay under GitHub's 100 MB limit; after the hook rework, 11.9 s onward is a second-generation encode of the first cut.
- Hook frame text: "THE ARK HELD 3 THINGS." is auto-shrunk to fit the width, so it reads a little smaller than "WHERE DID 2 GO?".
- "Held" and "two were gone" are the punchy wording: Hebrews 9:4 says "in which was", Exodus/Numbers say "before the Testimony" (said at 63 s), and "gone" means gone from the ark (1 Kings 8:9). If the owner wants zero tension, "kept with" was the first cut's wording.

## Scheduled (owner: "You can schedule all except Abraham", 2026-12-17)
- YouTube Thu Dec 31 4 PM CT: Buffer `6b23e9be9e0b1ec716d5ca41` (R2 `pillars_p006_covenant_c0fdb1a2.mp4`).
- TikTok Thu Dec 31 5 PM CT: Buffer `6b23e9c19e0b1ec716d5ca4a` (R2 `pillars_p006_covenant_tt_276edc06.mp4`).
- p006 runs 126 s: before Dec 31, check YouTube Studio for a Content ID claim (a claimed Short over 60 s does not count toward YPP).
