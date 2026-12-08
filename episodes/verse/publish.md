# Verse in Context: publish pack (v001–v003)

Scripts approved by the owner on 2026-12-07. Built 2026-12-07. **Owner: "Approved for all" (2026-12-08)**: post all three, and replace v002's reused hook (~$0.29).

## Release (America/Chicago; posting-time test slots)
| Post | When | Buffer post ID |
|---|---|---|
| YouTube v001 Jeremiah 29:11 (short, Education, not for kids, AI-generated) | Tue 2026-12-15 5:30 PM (C) | `6b174b5fb97aa26dc90a358f` |
| TikTok v001 (AI label on) | Tue 2026-12-15 12:00 PM (B) | `6b174b62966eb50a7a218f34` |
| YouTube v003 Philippians 4:13 | Thu 2026-12-17 7:30 AM (A) | `6b174b6400ca2cb88c3bf5c7` |
| TikTok v003 | Thu 2026-12-17 7:00 PM (D) | `6b174b6800ca2cb88c3bf775` |
| YouTube v002 "Judge not" (new hook) | Sat 2026-12-19 12:00 PM (B) | `6b174fb7966eb50a7a23a38a` |
| TikTok v002 | Sat 2026-12-19 9:30 PM (E) | `6b174fba966eb50a7a23a693` |

- **Hosting:** `<prefix>/verse_v001.mp4` and `verse_v003.mp4` on R2. The SHA256 of each hosted file matches its master (`c318becff735…`, `7b518f98fef0…`). Buffer reads 40.94 s and 39.278 s, matching the files. v002 (new hook) `verse_v002.mp4` hosted SHA256 `c8e1667bf0ce…` matches its master, and Buffer reads 38.867 s.

Files (not in git; `episodes/*/build/` is ignored):
- `episodes/verse/build/v001.mp4`, `v002.mp4`, `v003.mp4` (1080x1920, 30 fps, H.264 + AAC)
- Review copies: `deliverables/review/videos/verse_v001_v1_review.mp4` (and v002, v003)
- Contact sheets (every 2 s): `deliverables/review/verse_v001_contact.png` (and v002, v003)

---

## v001: Jeremiah 29:11

**YouTube title:** Jeremiah 29:11 Was First Written to Exiles #shorts

**YouTube description:**
> "For I know the thoughts that I think toward you…" Jeremiah 29:11 was first a letter to exiles in Babylon, told to plant gardens and wait seventy years. Here's the setting, and why it still matters.
>
> Read the context: Jeremiah 29:1–14 and 2 Kings 24:10–16. In Hebrew, the "you" in 29:11 is plural: a whole people.
>
> Verse in Context explains one well-known Bible verse at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Jeremiah2911 #VerseInContext #BibleStudy #Christian

**TikTok caption:** Jeremiah 29:11 was first written to exiles in Babylon. Here's the setting, and why it still matters. #Bible #Jeremiah2911 #VerseInContext #BibleTok #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

---

## v002: "Judge not" (Matthew 7:1)

**YouTube title:** ‘Judge Not’: What Jesus Said Next #shorts
(Alternative from the review: "'Don't Judge': Read the Next Few Verses #shorts".)

**YouTube description:**
> "Don’t judge, so that you won’t be judged." Jesus kept going: the beam and the speck, and later, "By their fruits you will know them." Here's the whole passage in a few seconds.
>
> Read the context: Matthew 7:1–6, Matthew 7:15–20 and Luke 6:37–42.
>
> Verse in Context explains one well-known Bible verse at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #JudgeNot #Matthew7 #VerseInContext #Jesus

**TikTok caption:** "Don't judge" … but keep reading. What Jesus said next in Matthew 7. #Bible #JudgeNot #Matthew7 #VerseInContext #BibleTok (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

---

## v003: Philippians 4:13

**YouTube title:** Philippians 4:13 Was Written From Prison #shorts
(Alternative from the review: "What Paul Meant by 'I Can Do All Things' #shorts".)

**YouTube description:**
> "I can do all things through Christ who strengthens me." Paul wrote it as a prisoner, thanking a church for a gift, and in context the "all things" is about contentment, in plenty and in need.
>
> Read the context: Philippians 4:10–19, with 1:7 and 1:13 on Paul's bonds (where he was held is debated). The WEB's "through Christ" follows the Majority Text; many modern translations read "through him who strengthens me".
>
> Verse in Context explains one well-known Bible verse at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Philippians413 #VerseInContext #Faith #Christian

**TikTok caption:** "I can do all things through Christ" was first written from prison, about contentment. #Bible #Philippians413 #VerseInContext #BibleTok #Faith (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

---

## QC

Checked on 2026-12-07 before sending to the owner.

| | v001 Jeremiah 29:11 | v002 Matthew 7:1 | v003 Philippians 4:13 |
|---|---|---|---|
| Length | 40.9 s | 38.9 s | 39.3 s |
| Loudness (integrated / true peak) | −14.1 LUFS / −1.5 dBTP | −14.4 LUFS / −1.5 dBTP | −14.3 LUFS / −1.5 dBTP |
| Decode errors / frozen video > 2 s | 0 / 0 | 0 / 0 | 0 / 0 |
| Motion audit (`ai/audit_motion.py`) | stills in first 10 s: none; runs > 5 s: 0 | none; 0 | none; 0 |
| ASR on the final mix (faster-whisper small.en) | 102/107 exact; misses are formatting or homophones only ("29, 11", "most quoted", "70", "hear as" for "here is") | 100/101 ("most quoted") | 106/107 ("Jim" for "gym") |
| Scripture (`tools/scripture.py`) | 8 quotations OK | 8 OK | 8 OK |

**On-screen structure (owner's labeling question).** Every Short carries the same frame: a gold "VERSE IN CONTEXT" kicker over a pill with the reference (top safe area, y ≈ 226–334 of 1920) from frame 0 to the end card, hidden only while a scripture card is up; the hook title (the famous words in large type over the first clip, with a scrim) for the first ~3 s, which then shrinks into the tag; a scripture card for each quoted verse with its reference, the episode's verse marked with a gold "THE VERSE" label; word captions in the lower third; and an end card "Follow for more verses in context" with the series tag (no poll), spoken by the script's last beat. Contact sheets every 2 s: `deliverables/review/verse_v00N_contact.png`.

**Text checks.** Card texts are the narration's WEB quotes word for word. Where the narration skips words, the card shows "…": Jeremiah 29:10 ends "I will visit you …" (the verse continues), and Jeremiah 29:11 joins its two quoted parts with "…" (the narration skips "says the LORD"). Hook titles: “For I know the thoughts that I think toward you…”, “Don’t judge”, “I can do all things through Christ” (curly apostrophes as in the WEB). Cards are narrowed to the width that keeps the same number of lines, so no line ends with a single orphan word.

**Pictures and clips (each checked frame by frame; fixes were crops, not retakes, except one picture):**
- b2 (carpenter): the first picture came back as an inset painting with blurred bands top and bottom. One $0.08 re-frame filled the frame, but left a hard cut line across his tunic at about 78% height; cropped above the line (1.3x) before the clip.
- c1 (athlete on the field): painted white border; cropped off (`ai/deborder.py`). c4 (locker room): blank cream band above the lockers and a paper wash at the bottom; cropped, and the clip's camera starts further in (1.07x) to hide the last 2.6% of wash.
- a1 (exiles at Babylon's gate): they take small steps, so it plays forward only (never reversed) and ends at 4.6 s; a2 starts there, so the first 10 s stay all clips.
- v003 athlete: plain dark-blue jersey, no team, brand, league logo, number or lettering; cleats and lockers carry no logos or signs.
- Jesus appears only in v002's hook clip `b1` (new 2026-12-08, replacing the reused ep002 `q4`; owner-approved swap): a cool-morning, high over-the-shoulder view, Jesus in the lower left seen completely from behind (only the back of his head; checked in every frame of the clip, he never turns), a seated crowd on terraced hillside above the Sea of Galilee. It is visibly different from ep002's golden-hour `q4` (Jesus standing mid-frame, crowd standing in the foreground, village and olive hills). The crowd's edge figures are cut by the frame, as in any crowd shot.
- No extra or duplicated main characters, no garbled text (Paul's scroll shows only small illegible script marks), no smoke or vapour artifacts. The stadium floodlights have a painted glow, not drifting smoke.

**Library.** New assets recorded as `vs_a1`…`vs_c4` in `library/assets.json` (story moments marked `story`). The new v002 hook is `vs_b1` (figure class). No library clip is reused: v1 of v002 reused ep002's `q4`, and that use was undone when `b1` replaced it on 2026-12-08, so no cooldown question remains.

**Spend:** $3.27 of the $3.50 cap (12 pictures × $0.08 = $0.96, including one re-frame; 11 Kling 2.5 Turbo Standard clips × $0.21 = $2.31). The first build cost $2.98; the v002 hook swap on 2026-12-08 added $0.29 (1 picture + 1 clip). Ledger: `ai/ledger.json`.

**v002 re-render (2026-12-08, new hook):** 38.9 s, −14.4 LUFS, 0 decode errors, no freezes, motion audit 0 violations (all three Shorts), scripture 8 OK, final-mix ASR 100/101 ("most quoted" only). SHA256 prefix c8e1667bf0ce.
