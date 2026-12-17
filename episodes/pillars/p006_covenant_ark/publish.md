# pillars_p006_covenant: publish pack (NOT scheduled; for the owner's review)

Files: `deliverables/review/videos/pillars_p006_covenant.mp4` (YouTube: spoken + end card "Subscribe for the next one") and `deliverables/review/videos/pillars_p006_covenant_tt.mp4` (TikTok: "Follow for the next one"; otherwise identical, claim on screen and spoken from 0 s in both). 1080x1920, 30 fps, H.264 + AAC, **126.3 s** (long-Short length test, 90–140 s band). Cost $0 (code-drawn 3D, local TTS, original music).

**YouTube title (76 chars; under 100):** 3 Things Were Kept With the Ark of the Covenant. What Happened to 2? #shorts

Alternatives: "What Was Inside the Ark of the Covenant? #shorts" (48) · "The Ark of the Covenant, to Scale #shorts" (41)

Hook = title = frame 1 = first sentence: on screen "3 THINGS WITH THE ARK. / WHAT HAPPENED TO 2?" over the moving 3D ark; spoken "Hebrews lists three things kept with the Ark of the Covenant. By Solomon's day, only the tablets were inside. What happened to the other two?"

**YouTube description:**
> Hebrews 9:4 says the ark held "a golden pot holding the manna, Aaron's rod that budded, and the tablets of the covenant." But at Solomon's temple, 1 Kings 8:9: "There was nothing in the ark except the two stone tablets which Moses put there at Horeb." What happened to the jar and the rod? The Bible never says.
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

**TikTok caption:** The Ark of the Covenant: Hebrews names 3 things kept with it, the jar of manna, Aaron's rod and the tablets. By Solomon's day only the tablets were inside (1 Kings 8:9). What happened to the other 2? The Bible never says. Shown to scale: about 3¾ ft long at an 18-inch cubit. #Bible #BibleTok #ArkOfTheCovenant #Christian #BibleFacts (Synthetic voice; Scripture: World English Bible, public domain.)

**AI label:** YouTube "altered or synthetic content": **Yes** (synthetic narration voice), as on p003/p004. TikTok: AI-generated label **on** (synthetic voice). No AI images.

YouTube category Education (27), not made for kids.

## QC (2026-12-17, `qc.json`, `qc_contact.jpg`, copy at `deliverables/review/pillars_p006_covenant_contact.jpg`)
- YT master sha256 `5b778ba7fa7b8f200da3b48eef778e38e685ffe80d46f4a5c59d39c51aeeaeed`; TikTok `_tt` sha256 `3e091877db06355245d69b3dec836c018621e7bcbeb5e7c6451dfc57e18cf836`.
- 126.3 s, 0 decode errors, no freezes > 1 s, −14.0 LUFS, true peak −1.5 dBTP (both files).
- Chimes: 3 (21.0 s "about three and three-quarter feet", 80.65 s "There was nothing in the ark", 109.3 s "God's temple that is in heaven"). Other cues: whoosh + thud as the ark lands (0–0.4 s), soft whooshes on cuts.
- Motion: 3D camera moves throughout; first 10 s all animation; longest near-still 2.33 s (end card over the blurred live frame). Rule: pass.
- ASR of the final audio: 99.7% (357/358); one miss "a -> the". TT ending heard as "Follow for the next one."
- Scripture gate: `tools/scripture.py` OK (8 quotations, both scripts); 4 cards (Exod 25:10, Heb 9:4 excerpt, 1 Kgs 8:9, Rev 11:19) exact WEB substrings.
- Accuracy fix (coordinator, 2026-12-17): the Short no longer says three objects were "inside" and two "went missing"; it says Hebrews names three kept with the Ark, by Solomon's day only the tablets were inside, and the Bible doesn't say what happened to the other two. "Before" vs "in" is shown as a known detail, not a contradiction. The ark's fate traditions are labelled traditions.
- Digits: every on-screen digit is Nunito (Fraunces flat-top 3 reads as 5); cards contain no digits.
- Checklist (why-they-went-viral §4): question at 0 s, noun ("Hebrews", "Ark") in first 5 words; title/frame 1/first sentence same promise; stakes by 5 s; second open loop at the midpoint ("the strangest part comes about 500 years later"); reveal in last third (1 Kgs 8:9 at 80 s, Rev 11:19 at 109 s); ≤1 card in first 10 s (0); ends on a line to the viewer ("You can read them today, in Exodus twenty.") before the Subscribe/Follow line.

## Weak spots (known, not fixed)
- The "laid up before the Testimony" visual (jar and rod set out in front of the ark, then back) is brief (~1 s).
- "BUDDED" label shows over the bare rod for ~3 s (50–52.8 s) before the blossoms regrow.
- Interior shots into the open ark are bright and a bit washed out (top light).
- The "6 FT" pill on the man sits close to the top edge in one shot.
- Spoken "Subscribe/Follow for the next one." is the last line (after the viewer-facing payoff line); checklist rule 7 prefers ending on the viewer line, so it can be trimmed if the owner wants.
- Rendered at 0.6 scale and 5 samples (shared CPU); upscaled, slightly soft on fine gold detail. Final file re-encoded CRF 19 -> 21 (82 MB) to stay under GitHub's 100 MB limit (one generation of re-encode).
