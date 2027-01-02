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

---

# Proven-topic Shorts: v007–v010 (approved and scheduled)

**Owner: "Yes" (2026-12-09)** to the four dates below. Scheduled in Buffer 2026-12-09 (America/Chicago). Titles, descriptions and captions are the `publish` fields in `v007.json`–`v010.json`. YouTube: Short, Education, not for kids, AI-generated label on. TikTok: AI label on.

| Post | When | Master SHA256 | Buffer post ID |
|---|---|---|---|
| YouTube v007 David's brother | Sun 2026-12-27 12:00 PM (B) | `5abf60307fccbe4ae223692528a55ae1dfb71291b2e9070da42c2662c02ec9af` | `6b19a22619c1022beba8724b` |
| TikTok v007 | Sun 2026-12-27 9:30 PM (E) | same | `6b19a23819c1022beba87c00` |
| YouTube v008 Jesus touches the leper | Tue 2026-12-29 8:30 PM (D) | `88d34dcc57b2de7c49f5fd62b3f43265b9af471a488419e7dd158e8582213673` | `6b19a23b5a3ac088e65b8067` |
| TikTok v008 | Tue 2026-12-29 6:30 AM (A) | same | `6b19a23ed36a8aa387804f19` |
| YouTube v009 The twelve scouts | Thu 2026-12-31 7:30 AM (A) | `9f6467615027e587b0d8c4bd6951ba3fe90701e1c4b895f250307d2c8e60ecd7` | `6b19a24a56bc144a83dfbfa7` |
| TikTok v009 | Thu 2026-12-31 12:00 PM (B) | same | `6b19a24d5a3ac088e65b85c9` |
| YouTube v010 Moses' five excuses | Mon 2027-01-04 5:30 PM (C) | `bfaa660dc9ae901c7497779fa3be0cad226729a1a23bb251e8aebfcb7e07bb79` | `6b19a2503c728527582ac4a1` |
| TikTok v010 | Mon 2027-01-04 4:00 PM (C) | same | `6b19a25a5a3ac088e65b8886` |

- **Hosting:** `<prefix>/verse_v0{07,08,09,10}.mp4` on R2; each hosted SHA256 matches its master. Buffer reads 44.938 s, 41.300 s, 44.933 s and 44.736 s, matching the files.
- **Dates:** the open days in the calendar before the Jan 9 review limit (no other Bible post that day, America/Chicago).
- **Title test (owner: "yes", 2026-12-10):** two YouTube titles changed in Buffer to the question + reference form from the channel playbook. v008 is now "Why Did Jesus Touch Him Before Healing Him? | Mark 1 #shorts", and v010 is now "Why Did Moses' Fifth Excuse Make God Angry? | Exodus 4 #shorts". v007 and v009 keep their statement titles. Compare at 48 h in the weekly review. Small sample, and topic is confounded.
- **Known minor flaw (owner informed):** v010 runs at 0.85–0.88x on most shots and ends on one long shot; a fix needs about $0.21, not authorized.
- QC: `docs/research/qc-v007-v008-final.md`, `docs/research/qc-v009-v010.md`. Review: `docs/research/review-v007-v010.md`.

# Batch 2: v004–v006 (approved and scheduled)

**Owner: "Approved" (2026-12-08)**, for the masters and dates below. Scheduled in Buffer 2026-12-08 (America/Chicago).

| Post | When | Master SHA256 | Buffer post ID |
|---|---|---|---|
| YouTube v006 Psalm 46:10 (short, Education, not for kids, AI-generated) | Thu 2026-12-10 5:30 PM (C) | `6202767b77b5…` | `6b18076dc8594894df804b65` |
| TikTok v006 (AI label on) | Thu 2026-12-10 4:00 PM (C) | same | `6b1812e89dfa47e966ceb8ed` |
| YouTube v005 Romans 8:28 | Sat 2026-12-12 12:00 PM (B) | `8df8f3283e9d…` | `6b18132eb560f0d30db7c84e` |
| TikTok v005 | Sat 2026-12-12 7:00 PM (D) | same | `6b18137c30275da9fe65524b` |
| YouTube v004 Matthew 18:20 | Mon 2026-12-21 7:30 AM (A) | `02ec6b078614…` | `6b18138c9dfa47e966cf243f` |
| TikTok v004 | Mon 2026-12-21 9:30 PM (E) | same | `6b181399b560f0d30db80925` |

- **Hosting:** `<prefix>/verse_v00{4,5,6}.mp4` on R2; each hosted SHA256 matches its master. Buffer reads 39.633 s, 41.767 s and 36.133 s, matching the files.
- **Owner step:** pin the v004 safety comment on YouTube and TikTok once it is live (Dec 21).

Built 2026-12-08 (v1) after the independent review (`docs/editorial-review-verse-004-006-independent.md`, "Applied" note at its end). **Release order (the review's):** v006, then v005, then v004.

Files (builds not in git): `episodes/verse/build/v004.mp4`, `v005.mp4`, `v006.mp4` (1080x1920, 30 fps, H.264 + AAC). Review copies: `deliverables/review/videos/verse_v00N_v1_review.mp4`. Contact sheets (every 2 s): `deliverables/review/verse_v00N_contact.png`.

## v006: Psalm 46:10 (post first)

**YouTube title:** 'Be Still' Comes in a Psalm About War #shorts
(Alternative: "'Be Still, and Know That I Am God': The Psalm Around It #shorts".)

**YouTube description:**
> "Be still, and know that I am God." It's often read as a call to quiet prayer, but Psalm 46 is loud: nations rage, kingdoms totter, and God "makes wars cease to the end of the earth". Here's the psalm around the verse.
>
> Read the context: all of Psalm 46 (a song "by the sons of Korah", 46:1). The Hebrew behind "Be still" can mean "let go" or "stop"; some translations render it "Cease striving" or "Stop fighting". Readers hear it both as a command to the warring nations and as comfort for God's frightened people. The psalm doesn't say what occasion it was written for.
>
> Verse in Context explains one well-known Bible verse at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Psalm46 #BeStill #VerseInContext #Christian

**TikTok caption:** "Be still, and know that I am God" comes in a psalm about war. Here's the psalm around it. #Bible #Psalm46 #BeStill #VerseInContext #BibleTok (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

## v005: Romans 8:28 (post second)

**YouTube title:** Romans 8:28 Was Written Next to Suffering #shorts
(Alternative: "What Paul Meant by 'All Things Work Together for Good' #shorts".)

**YouTube description:**
> "All things work together for good" is on mugs and sympathy cards. Paul wrote it in a passage about suffering: we groan, the Spirit helps our weakness, and the "good" in the next verse is being made like Christ.
>
> Read the context: Romans 8:18–39. Traditions read the wider wording of 8:29–30 ("foreknew", "predestined") differently; this Short quotes only "to be conformed to the image of his Son". Manuscript note: some ancient manuscripts, and many modern translations, make God the subject ("God works all things together for good" / "in all things God works for the good").
>
> If you're grieving: this verse is not a reason to hurry your grief or to call your loss good. Talk with someone you trust, or with a pastor, priest or counselor.
>
> Verse in Context explains one well-known Bible verse at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Romans828 #VerseInContext #Faith #Christian

**TikTok caption:** "All things work together for good" was written next to suffering, not as "it's all fine". #Bible #Romans828 #VerseInContext #BibleTok #Faith (If you're grieving, talk with someone you trust. Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

## v004: Matthew 18:20 (post third)

**YouTube title:** 'Where Two or Three Are Gathered': What Comes Right Before #shorts
(Alternative: "Matthew 18:20 Begins With a Hard Conversation #shorts".)

**YouTube description:**
> "For where two or three are gathered together in my name, there I am in the middle of them." Right before it, Jesus talks about a brother who wrongs you, the "two or three witnesses", and two who agree in prayer. Here's how it fits together.
>
> If someone has harmed you, this isn't a rule to face them alone. Get safe, and get help: talk with a pastor, priest or counselor, and where there is danger, contact the authorities.
>
> Read the context: Matthew 18:12–22 (the lost sheep, the steps of 18:15–17, two who agree in prayer in 18:19, and Peter's question about forgiving "seventy times seven" in 18:21–22) and Deuteronomy 19:15 (the "two or three witnesses" rule Jesus echoes). Many Christians apply 18:20 to gathered prayer, and many link it to the witnesses; the passage holds both. Some ancient manuscripts lack "against you" in 18:15.
>
> Verse in Context explains one well-known Bible verse at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Matthew18 #VerseInContext #Prayer #Christian

**Pinned comment (YouTube and TikTok):** If someone has harmed you, this isn't a rule to face them alone. Get safe, and get help.

**TikTok caption:** "Where two or three are gathered" … look at what comes right before it. #Bible #Matthew18 #VerseInContext #BibleTok #Prayer (If someone has harmed you, this isn't a rule to face them alone. Get safe, and get help. Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

## QC (batch 2)

Checked on 2026-12-08 before sending to the owner.

| | v004 Matthew 18:20 | v005 Romans 8:28 | v006 Psalm 46:10 |
|---|---|---|---|
| Length | 39.6 s | 41.8 s | 36.1 s |
| Loudness (integrated / true peak) | −14.3 LUFS / −1.5 dBTP | −14.4 LUFS / −1.5 dBTP | −14.3 LUFS / −1.5 dBTP |
| Decode errors / frozen video > 2 s | 0 / 0 | 0 / 0 | 0 / 0 |
| Motion audit (`ai/audit_motion.py`) | stills in first 10 s: none; runs > 5 s: 0; 100% moving clips | none; 0; 100% | none; 0; 100% |
| Speech recognition on the final video | 116/116 | 110/110 with word timestamps (one plain decode heard "But" for r5's opening "Not"; every segment check, at two recognizer sizes, hears "Not") | 100/101 ("here" for "hear"); "LORD" is spoken "Lord" |
| Scripture (`tools/scripture.py`) | 6 quotations OK | 10 OK | 10 OK |
| SHA256 prefix | `02ec6b078614` (rebuilt 2026-12-08 with the d3 retake) | `8df8f3283e9d` | `6202767b77b5` |

**Format:** the same frame as v001–v003 (`ai/verse_common.js`): "VERSE IN CONTEXT" kicker and reference pill; the hook title shrinking into the pill; context cards with their references; the episode's verse with the gold "THE VERSE" label; Nunito Black word captions with no box; the end card "Follow for more verses in context". New in v004 only: the code-drawn safety note (navy box with a gold edge, between the card and the captions), from 8.9 s to 20.6 s, including under the 18:16 card. The v004 and v005 hook titles start with "…" because the quote starts mid-verse; the v006 46:10 card ends with "…" because the verse continues.

**Pictures and clips (each viewed before animating; each clip checked frame by frame):**
- Picture retakes before animating ($0.40): d1, e1 and d3 came back as insets with blank paper bands or a white wash at the edges, re-framed full-bleed; e4 had a washed-out band across the lower third; f2's first army was tiny, with a dust plume behind the chariot, so it was redrawn closer with no dust.
- Clip retakes ($0.63 in v1, plus the d3 retake below): d1 (the hook) had hands merging on the table and a third hand, so it was retaken with hands staying folded; e1 grew a cloud of steam from the cup at 3 s (house rule: no vapour); f2 panned, brought in a banner, and cut faces at the frame edge, so it was retaken with a fixed camera (a plain red banner pole still enters at the right edge after 3.3 s; there is no emblem, and the Short uses only the first 4.3 s).
- d3 (the verse, v004): take 1 grew a third arm on the white-bearded elder from about 2.7 s (a hand moving to a shoulder), so v1 first used only its first 2.3 s, ping-ponged. Retaken the same day ($0.21) from the same picture, with every man's hands folded and still in his lap: take 2 was checked every 0.25 s and is clean for all 5 s (four men, two arms each, hands still, Jesus small and back to camera throughout), so the full clip now plays forward and then partly back (one gentle reversal) under the 18:20 card. v004 was rebuilt and every QC check rerun (table above).
- Jesus appears only in d3, small, far away through a doorway, kneeling with his back to the camera (sandal soles toward us); his face is never visible in any frame.
- No smoke, mist, steam or breath vapour; no readable text (the sympathy card is blank, Paul's scribe's papyrus shows only illegible marks); exactly the people named in each shot, with no extra or merging people in the frames used.
- v006: the lake-to-army change is a one-frame hard cut at 7.3 s, on "loud".
- v005: the shared mix put a whoosh over r5's opening "Not"; v005 is re-mixed with the whoosh ending before each beat (`tools/sfx_mix.py --events versen`).

**Library:** new assets `vs_d1`…`vs_f4` in `library/assets.json` (story moments marked `story`). Nothing is reused from v001–v003 or from the episodes.

**Spend:** $4.72 of the $5.00 approved (17 pictures × $0.08 = $1.36, including 5 QC retakes; 16 clips × $0.21 = $3.36, including 4 QC retakes, the last the d3 retake). Ledger: `ai/ledger.json`, $7.99 of the $8.27 cap; $0.28 left.

**Honest comparison with v001–v003:** v006 is at least as strong as v001–v003 (the clearest surprise and the best hook contrast). v005 matches them; its weak spot is a long 14 s on the bread-kneading shot at the end (ping-ponged twice). v004 matches them in script and format. Its verse shot (d3) was first a 2.3 s loop ping-ponged under the 18:20 card (the rest of that clip had a third arm); after the $0.21 retake it plays a clean 5 s clip with one gentle reversal, so it is no longer the least lively shot of the batch.

# v011–v014 (Christmas + Elijah & Elisha series): scheduling pre-approved
**Owner, 2026-12-10:** "I approve for you to schedule them once they're done." This covers v011–v014 once each has passed full QC.
- Nothing is scheduled past Jan 9 (the weekly-review rule).
- v011 posts Dec 18–24, not Dec 21.
- v012 ("asked to die") does not post Dec 24–25.
- The series runs in text order: v012 Elijah, then v014 Naaman, then v013 the ax head.

## v011–v014: built, QC'd, uploaded and SCHEDULED (2026-12-10)

All four passed QC. The reports are in docs/research/qc-v011-v012.md and qc-v013-v014.md.

R2 copies were re-downloaded and their SHA256 checked; each matches its master:

| Short | Topic | Part | R2 file | SHA256 | Length |
|---|---|---|---|---|---|
| v011 | wise men, Matthew 2 | — | verse_v011.mp4 | d962c313d003623c14d509da257b1dee72e508c420f5a702a51399748ad7abe2 | 44.25 s |
| v012 | Elijah, 1 Kings 19 | 1 of 3 | verse_v012.mp4 | dd59633e6462f5a6475063af512104b10a39d1b57dbe0c9f10415463e6e62d01 | 44.81 s |
| v014 | Naaman, 2 Kings 5 | 2 of 3 | verse_v014.mp4 | b3abdce7b04e882d89ace70ef429c78b66ac05b6ca2561394b9305c8603a1540 | 43.90 s |
| v013 | ax head, 2 Kings 6 | 3 of 3 | verse_v013.mp4 | baf58eed9856897470573559c0379f377fe2903edead90fef92d1af57369177f | 35.77 s |

**Planned slots** (Central time). These are chosen from the live queue, which was read on 2026-12-10, and keep every existing post:

| Short | Date | YouTube | TikTok |
|---|---|---|---|
| v011 | Wed Dec 23 (inside Dec 18–24, not Dec 21) | 7:30 AM | 9:30 PM |
| v012 | Sat Dec 26 (not Dec 24–25) | 12 PM | 6:30 AM |
| v014 | Mon Dec 28 | 5:30 PM | 12 PM |
| v013 | Wed Dec 30 | 8:30 PM | 7 PM |

- Dec 25 stays empty; Dec 24 and Dec 26 both have posts, so the cadence rule holds. (Update 2026-12-11: v015, the Luke 2 Christmas Short, now fills Dec 25.)
- The series is spaced every other day, in the order v012 → v014 → v013, and finishes before Jan 9.

**Status: scheduled 2026-12-10 after the owner's "Go. Approved".** The queue was re-checked immediately before creating: no posts for v011–v014 existed, so there are no duplicates. Each create returned status `scheduled`, the right R2 source, and the right time, title and AI label.

| Short | YouTube (CT) | YouTube post ID | TikTok (CT) | TikTok post ID |
|---|---|---|---|---|
| v011 | Dec 23, 7:30 AM | 6b1aada659c3064330a58d81 | Dec 23, 9:30 PM | 6b1aada9c25757311ffd322d |
| v012 | Dec 26, 12 PM | 6b1aadad10743a008f03e1cc | Dec 26, 6:30 AM | 6b1aadafc25757311ffd3246 |
| v014 | Dec 28, 5:30 PM | 6b1aadb3619aa8b764fe1c0e | Dec 28, 12 PM | 6b1aadb6c25757311ffd3665 |
| v013 | Dec 30, 8:30 PM | 6b1aadb959c3064330a597f6 | Dec 30, 7 PM | 6b1aadbd619aa8b764fe2426 |

A one-time check-in (Dec 31, 10:17 AM CT) confirms all 8 posts were sent. Only if all 8 were sent does it delete the 4 R2 files verse_v011–v014.mp4, and nothing else.

**Owner steps once the posts are live:**
- Pin the v012 crisis-line comment (the text is `publish.pinned_comment` in v012.json) on YouTube and TikTok.

## Date swap: proven-topic Shorts moved earlier (2026-12-10, owner: "Yes do that")

Two of the proven-topic Shorts traded slots with two older Verse in Context Shorts. Nothing was added or removed, and the cadence is unchanged. Every edit came back `scheduled` with the new time. All times are Central.

| Short | Was | Now: YouTube | Now: TikTok |
|---|---|---|---|
| v007, David's brother | Dec 27 | Sat Dec 12, 12 PM | 7 PM |
| v008, the leper | Dec 29 | Tue Dec 15, 5:30 PM | 12 PM |
| v005, Romans 8:28 | Dec 12 | Sun Dec 27, 12 PM | 9:30 PM |
| v001, Jeremiah 29:11 | Dec 15 | Tue Dec 29, 8:30 PM | 6:30 AM |

The R2 cleanup check-ins were updated to match:
- **Dec 20 check-in:** now covers only v002, v003 and v006.
- **Jan 5 check-in:** now also checks v001 and v005 before deleting their files.


# v015: Christmas Day Short, Luke 2:8–16 (the shepherds), DRAFT publish pack

**Status: SCHEDULED 2026-12-11 (owner approved after review: "Sure").** Dec 25: YouTube 9 AM CT (Buffer `6b1c7ba5a005c256b618ddfb`), TikTok 11 AM CT (Buffer `6b1c7ba88f298016c6680315`). File: `verse_v015_c3.mp4` (chime-capped mix, SHA256 prefix 6da1ac58a0933cbe), public URL https://pub-cbc0fc51ac104c4597ce921a2b72dcde.r2.dev/d4d1eeb9be316e6d/verse_v015_c3.mp4. Approved for production at up to $3.00 (spent $2.90). Pin the pinned comment once live.

**Files:**
- Review copy: `deliverables/review/videos/verse_v015_v1_review.mp4`, 44.14 s.
- Contact sheet: `deliverables/review/verse_v015_contact.png`.
- Script: `episodes/verse/v015.json`.
- Review: `docs/research/review-v015.md`.
- QC: `docs/research/qc-v015.md`.

**YouTube title:** Jesus' Birth Was Announced First to Shepherds | Luke 2 #shorts

Alternatives:
- The First Christmas Announcement Went to the Night Shift | Luke 2 #shorts
- Good News of Great Joy Came to the Night Shift | Luke 2 #shorts

**YouTube description:**
> On a night shift in the fields near Bethlehem, shepherds were "keeping watch by night over their flock". In Luke's account they are the first people told that Jesus has been born: "good news of great joy which will be to all the people." The sign they were given: "a baby wrapped in strips of cloth, lying in a feeding trough."
>
> Read the context: Luke 2:1–20 (the census and the birth, 2:1–7; the shepherds and the angel, 2:8–12; the heavenly army, 2:13–14; the shepherds go "with haste" and find Mary, Joseph and the baby, 2:15–16; they spread the news and return praising God, 2:17–20). Luke doesn't say how many shepherds there were, or that the angels sang (2:13 says "praising God and saying"). The "inn" of 2:7 translates a Greek word (kataluma) that can also mean a guest room; many readers picture the baby laid in the lower room of a house where animals were kept, or in a cave, as early tradition says. The video shows one such reading. The star belongs to Matthew's account of the wise men (Matthew 2), not to Luke's shepherds.
>
> Verse in Context explains one well-known Bible passage at a time. Follow for more. Merry Christmas.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Christmas #Luke2 #Shepherds #VerseInContext

**Pinned comment (YouTube and TikTok):** Read the whole scene in Luke 2:1–20. Luke says the shepherds came "with haste", found Mary, Joseph and the baby, then returned "glorifying and praising God" (2:16, 2:20). Merry Christmas from Verse in Context.

**TikTok caption:** In Luke's account, the first people told Jesus was born? Shepherds on the night shift. "…good news of great joy which will be to all the people." Luke 2 in context. Merry Christmas. #Bible #Christmas #Luke2 #BibleTok #VerseInContext (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

# v016–v018: re-cut Shorts from owned footage (2026-12-13), DRAFT publish pack

**Status: built and QC'd at $0; NOT scheduled; awaiting the owner's review.** Batch summary and suggested dates: `docs/research/batch-2026-12-13-shorts.md`. QC: `episodes/verse/qc_v016.json`, `qc_v017.json`, `qc_v018.json`.

## v016: Numbers 13–14 · Joshua 14

**Files:** `deliverables/review/videos/verse_v016_v1.mp4` · contact sheet `deliverables/review/verse_v016_contact.png` · script `episodes/verse/v016.json`

**YouTube title:** 40 Days of Fear Cost Israel 40 Years #shorts

Alternatives:
- At 85, Caleb Asked for the Giants' Mountain #shorts
- Why Israel Wandered 40 Years | Numbers 14 #shorts

**YouTube description:**
> Twelve scouts spent forty days in the promised land (Numbers 13:25). Ten came back afraid of the giants, the people wanted to go back to Egypt (14:4), and God turned the forty days into forty years: "for every day a year" (14:34). Every man twenty and older would die in the wilderness, except Caleb and Joshua (14:29-30). Forty-five years later, at eighty-five, Caleb asked for the very hill country where the Anakim (the giants) lived (Joshua 14:10-12).
>
> Read the context: Numbers 13-14; Numbers 26:63-65; Joshua 14:6-15.
>
> Verse in Context explains one well-known Bible passage at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Caleb #Numbers14 #VerseInContext #Christian

**TikTok caption:** 40 days of fear cost Israel 40 years. Then Caleb, at 85, asked for the giants' mountain. Numbers 14 & Joshua 14 in context. #Bible #Caleb #BibleTok #VerseInContext #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok): synthetic narration voice and AI-generated illustrations (clips re-used from earlier Verse in Context Shorts).

## v017: 1 Kings 19

**Files:** `deliverables/review/videos/verse_v017_v1.mp4` · contact sheet `deliverables/review/verse_v017_contact.png` · script `episodes/verse/v017.json`

**YouTube title:** Elijah Thought He Was Alone. God Said 7,000 #shorts

Alternatives:
- "I Alone Am Left" vs. God's 7,000 | 1 Kings 19 #shorts

**YouTube description:**
> After the fire on Mount Carmel, Jezebel swore to kill Elijah. He ran, asked to die, was fed by an angel, and walked forty days to Horeb (1 Kings 19:1-8). There he told God twice, "I, even I only, am left" (19:10, 19:14), though Obadiah had told him about one hundred of the LORD's prophets hidden in caves (18:4, 18:13). God's answer: "Yet I reserved seven thousand in Israel, all the knees of which have not bowed to Baal" (19:18), and Elisha to carry on his work (19:16, 19:19-21).
>
> Read the context: 1 Kings 18:1-19:21. Paul quotes this answer in Romans 11:2-5.
>
> Verse in Context explains one well-known Bible passage at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; if you feel alone or hopeless, please talk with a pastor, priest, counselor or someone you trust, and in a crisis call or text your local emergency or crisis line.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Elijah #1Kings19 #VerseInContext #Christian

**TikTok caption:** Elijah said "I, even I only, am left." God said 7,000. 1 Kings 19 in context. #Bible #Elijah #BibleTok #VerseInContext #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok): synthetic narration voice and AI-generated illustrations (clips re-used from earlier Verse in Context Shorts).

## v018: Matthew 2:1–16

**Revised 2026-12-13** (coordinator review): softer hook, timing spoken as inference, no trough clip under the later-visit line.

**Files:** `deliverables/review/videos/verse_v018_v1.mp4` · contact sheet `deliverables/review/verse_v018_contact.png` · script `episodes/verse/v018.json`

**YouTube title:** The Bible Never Puts the Wise Men at the Manger #shorts

Alternatives:
- The Wise Men Weren't at the Manger | Matthew 2 #shorts
- The Bible Never Says There Were 3 Wise Men #shorts

**YouTube description:**
> Nativity scenes put the wise men at the manger, but the Bible never does. The manger ("feeding trough" in the WEB) is in Luke 2, where the shepherds come that same night (Luke 2:8-16). The wise men are in Matthew 2: Herod asks them when the star appeared (2:7), and they find Jesus in "the house", a "young child" with Mary (2:11). Herod's order later covers boys "from two years old and under, according to the exact time which he had learned from the wise men" (2:16). Matthew gives no date, so the timing is an inference many readers draw; he also counts three gifts (gold, frankincense and myrrh) but never says how many wise men came.
>
> Read the context: Luke 2:1-20; Matthew 2:1-23.
>
> Verse in Context explains one well-known Bible passage at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #WiseMen #Epiphany #Matthew2 #VerseInContext

**TikTok caption:** The Bible never puts the wise men at the manger. Matthew 2:11: "the house", a "young child". #Bible #WiseMen #Epiphany #BibleTok #VerseInContext (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok): synthetic narration voice and AI-generated illustrations (clips re-used from earlier Verse in Context Shorts).


# v019: Jonah 1:17–2:10 (Jonah's prayer inside the fish), DRAFT publish pack (2026-12-14)

**Status: SCHEDULED 2026-12-15 (owner: "Yes"):** YouTube Tue Jan 12 2027 12 PM CT, post 6b20b42b48a3319c551547da; TikTok Jan 12 1 PM CT, post 6b20b42ede170f7913c8305e; file verse_v019_v1_462e1e59.mp4 on R2. (Was: built and QC'd; awaiting the owner's review.) Proposed slot: **Tue Jan 12, 12 PM CT** (YouTube + TikTok; weekly review 2026-12-14 §6 item 2). Proven topic: viral scan 2026-12-14 #A (Jonah in the great fish, 1M+ Shorts on 2+ channels this month); our angle is the prayer, not the swallowing. Packaging per weekly review §6: question title + verse reference, the claim on screen from frame 0, no scripture card in the first 2 s (first card at 8.7 s).

**Files:** `deliverables/review/videos/verse_v019_v1.mp4` (47.7 s, SHA256 `462e1e59cfce1de0feeb9a0c9f27351f0dec3a058829ae8a88736e78dd2e7159`) · contact sheet `deliverables/review/verse_v019_contact.png` · script `episodes/verse/v019.json` · QC `episodes/verse/qc_v019.json`

**Hook (0–4.2 s):** spoken "Jonah prayed from inside the fish like he'd already been rescued." with the big title "Inside the fish, Jonah prayed / like he was already rescued" from frame 0, over Jonah praying inside the fish (moving clip).

**Script in brief:** Jonah ran from God and was thrown into a raging sea; "The LORD prepared a huge fish to swallow up Jonah" (1:17). "Then Jonah prayed … out of the fish's belly" (2:1). It starts "I called because of my affliction to the LORD. He answered me." (2:2, THE VERSE): answered, past tense, while he's still inside the fish. "you have brought my life up from the pit" (2:6); "Salvation belongs to the LORD." (2:9). Only then "the LORD spoke to the fish, and it vomited out Jonah on the dry land." (2:10). Interpretation, hedged: "Many readers see the fish as God's rescue, not a punishment: Jonah was sinking, and God caught him." Close: "Follow for more verses in context." (the v016–v018 convention, blurred live end card).

**YouTube title:** Why Did Jonah Pray Like He Was Already Rescued? | Jonah 2 #shorts

Alternatives:
- Jonah Said 'He Answered Me' From Inside the Fish | Jonah 2:2 #shorts
- Jonah's Prayer Inside the Fish Ends in Thanks | Jonah 2 #shorts

**YouTube description:**
> Jonah 2 opens with Jonah praying "out of the fish's belly" (2:1). But his prayer talks about the rescue as if it has already happened: "I called because of my affliction to the LORD. He answered me" (2:2), "yet you have brought my life up from the pit, LORD my God" (2:6). It ends "with the voice of thanksgiving" and "Salvation belongs to the LORD" (2:9). Only after that does the LORD speak to the fish, which puts Jonah on dry land (2:10).
>
> Why past tense? Many readers take the fish itself as God's rescue: Jonah was sinking into the deep (2:3-6), and the fish caught him (1:17), so he gives thanks before he reaches the shore. Others read the fish as a place of discipline, and some scholars think the psalm was written down after the event; the text itself places the prayer inside the fish (2:1). The Hebrew says "great fish", not "whale". Jesus later called this "the sign of Jonah" (Matthew 12:39-40).
>
> Read the context: Jonah 1-2 (and the rest of the book, chapters 3-4).
>
> Verse in Context explains one well-known Bible passage at a time. Follow for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Jonah #Jonah2 #VerseInContext #Christian

**TikTok caption:** Inside the fish, Jonah prayed like he was already rescued: "He answered me." (Jonah 2:2) #Bible #Jonah #BibleTok #VerseInContext #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok): synthetic narration voice and AI-generated illustrations.

**QC (2026-12-14, on the final file):** decode errors 0 · freezedetect (1 s) none · −14.2 LUFS integrated, true peak −1.5 dBTP, LRA 0.9 LU · chimes 2 (0.30 s open, 16.67 s THE VERSE beat; cap 7 → 2) · audit_motion.py 0 violations (7 clips, 10 shots, forward only, no stills in the first 10 s; end-card hold 2.96 s under the blurred live card with drift) · ASR 132/132 on the final mp4 · scripture.py OK, 12 (6 spoken, 6 cards, verbatim WEB). Fixes: y2/y5 band crops ($0), y4 retake (a seaweed ring read as a crown on a stock Jesus figure, $0.08), y2 used only to 4.40 s (an extra sailor slides in later), hook title moved below Jonah's face ($0). Weak spots: brief spray over faces in the storm shot (~7–8 s); y2/y5 are upscaled crops (softer); the fish looks like a whale shark (no species named); Jonah's long-haired look follows the race005 portrait. Details: `qc_v019.json`.

**Spend (ledger `episodes/verse/ai/ledger.json`):** $37.50 → **$39.82**, **$2.32** of the ~$2.40 approved (run under FAL_CAP=39.90): 8 pictures $0.64 (7 + the y4 retake), six 5 s clips $1.26, one 10 s clip $0.42. No errors, no `.part` leftovers, no clip retakes.

**Voice and sound:** Kokoro bm_george (`tools/narrate.py --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`), `tools/music.py` (night → warm), `tools/sfx_mix.py --events versen2`. Rebuild: `cd episodes/verse/ai && python3 build_track.py 19 && python3 audit_motion.py 19 && bash finish.sh 19 && python3 contact.py 19 ../../../deliverables/review/verse_v019_contact.png` ($0; intermediates were deleted for disk space).



## v020–v022: three story Shorts (2026-12-16), DRAFT publish packs

**Approval:** owner, 2026-12-16 ("If you think they'll perform well and would be smart you can make them"), hard cap **$9.00** for all three, retries included (fal.py CAP 49.14 = 40.14 + 9.00). Built exactly as v019 (photoreal clips, forward-only edit, big hook title from frame 0, Kokoro bm_george narration, word captions, blurred live end card). **Scheduled 2026-12-16 (see table below).** Each Short has two masters: YouTube (spoken close and end card "Subscribe for more verses in context", owner rule 2026-12-14 on YouTube closes) and TikTok (`_tt`, "Follow for more verses in context"). Proposed slots (America/Chicago): **v020 Thu Jan 14, v022 Fri Jan 15, v021 Sat Jan 16**, YouTube 12 PM / TikTok 1 PM.

**Batch spend (ledger `episodes/verse/ai/ledger.json`):** $40.14 → **$47.97**, **$7.83** of the $9.00 cap. CAP lowered to the spend total afterwards (new paid calls need a new approval).

### Scheduled (owner: "Approved to schedule all", 2026-12-16)

Scheduled in Buffer 2026-12-16 (America/Chicago). Text exactly as the packs below. YouTube: Short, Education, not for kids, AI label on. TikTok: AI label on. All R2 files verified at full size before posting.

| Post | When | R2 file | Buffer post ID |
|---|---|---|---|
| v020 YouTube | Thu Jan 14, 12 PM | `verse_v020_v1_5da18bee.mp4` | `6b22aeb6c0caded622e2c364` |
| v020 TikTok | Thu Jan 14, 1 PM | `verse_v020_v1_tt_cb9c7ea8.mp4` | `6b22aec381c285a9a1b332d3` |
| v022 YouTube | Fri Jan 15, 12 PM | `verse_v022_v1_1c0fdc59.mp4` | `6b22aed280b9cf0bac0ea371` |
| v022 TikTok | Fri Jan 15, 1 PM | `verse_v022_v1_tt_00e659d1.mp4` | `6b22aed460070559a15b5c58` |
| v021 YouTube | Sat Jan 16, 12 PM | `verse_v021_v1_9798c031.mp4` | `6b22aeed60070559a15b5e4e` |
| v021 TikTok | Sat Jan 16, 1 PM | `verse_v021_v1_tt_6cb239f0.mp4` | `6b22aef580b9cf0bac0eb267` |

Buffer reads 43.2–44.5 s (v020/v022) and 40.5–40.8 s (v021), matching the files. The optional $0.21 v021 crowd-timing fix was not approved and was not made.

### v020: Exodus 7:8–13 (Aaron's rod swallows the magicians' rods)

**Files:** YouTube `deliverables/review/videos/verse_v020_v1.mp4` (43.6 s, SHA256 `5da18beee67b73222af37c788afb3371e0a75538da56ba5f3b977df6ac0899f8`) · TikTok `deliverables/review/videos/verse_v020_v1_tt.mp4` (43.2 s, SHA256 `cb9c7ea83400b60419d74913159cc567dc373ac2d740c441b18412d3d5bfb1ec`) · contact sheet `deliverables/review/verse_v020_contact.png` · script `episodes/verse/v020.json` · QC `episodes/verse/qc_v020.json`

**Hook (0–5.4 s):** spoken "Pharaoh's magicians copied Aaron's miracle. Then Aaron's rod swallowed theirs." with the big title from frame 0 over the snakes on Pharaoh's floor (moving clip).

**Script in brief:** God told Moses and Aaron that Pharaoh would say "Perform a miracle!" (7:9). "Aaron cast down his rod before Pharaoh and before his servants, and it became a serpent." (7:10). Pharaoh called his sorcerers: "They also, the magicians of Egypt, did the same thing with their enchantments." (7:11). THE VERSE: "they each cast down their rods, and they became serpents; but Aaron’s rod swallowed up their rods." (7:12). "Even so, Pharaoh’s heart was hardened, and he didn’t listen to them" (7:13). Payoff: by the third plague the magicians couldn't copy it; they told Pharaoh, "This is God’s finger" (8:18–19).

**YouTube title:** Pharaoh's Magicians Copied Aaron's Miracle… Then His Staff Swallowed Theirs #shorts

Alternatives:
- Aaron's Staff Swallowed the Magicians' Staffs | Exodus 7 #shorts
- Why Couldn't Pharaoh's Magicians Copy the Third Plague? | Exodus 8 #shorts

**YouTube description:**
> In Exodus 7, God tells Moses and Aaron that when Pharaoh says "Perform a miracle!", Aaron is to cast down his rod (7:8-9). "Aaron cast down his rod before Pharaoh and before his servants, and it became a serpent" (7:10). Pharaoh called for his wise men and sorcerers, and "the magicians of Egypt, did the same thing with their enchantments" (7:11). "But Aaron’s rod swallowed up their rods" (7:12). Even so, Pharaoh's heart was hardened (7:13).
>
> The magicians matched the first two plagues as well (blood, 7:22; frogs, 8:7). At the third, the lice, "they couldn't" (8:18), and they told Pharaoh, "This is God’s finger" (8:19).
>
> The text doesn't explain how the magicians did it: "with their enchantments" is all it says, and readers have long differed on whether that was trickery or real occult power. The WEB says "rod" (many translations say "staff"). The "serpent" of Exodus 7:9-12 is a different Hebrew word (tannin) from the snake of Exodus 4:3 (nachash).
>
> Read the context: Exodus 7:1-13, then 7:14-8:19.
>
> Verse in Context explains one well-known Bible passage at a time. Subscribe for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Exodus #Moses #VerseInContext #Christian

**TikTok caption:** Pharaoh's magicians copied Aaron's miracle. Then his rod swallowed theirs (Exodus 7:12). #Bible #Exodus #BibleTok #VerseInContext #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok): synthetic narration voice and AI-generated illustrations.

**QC (2026-12-16, on the final files):** decode errors 0 (both) · freezedetect (1 s) none · −14.2 LUFS, true peak −1.5 dBTP, LRA 1.3 LU (both) · chimes 2 (0.30 s open, 23.30 s THE VERSE) · audit_motion.py 0 violations (7 clips, 8 shots, forward only, no stills in the first 10 s, no end-card hold) · ASR 112/112 on both final mp4s · scripture.py OK, 12 (6 spoken, 6 cards, verbatim WEB; card display text checked by hand). Fixes: Aaron's rod removed from q1/q3 (it had become the serpent, 7:10) by two picture edits ($0.16); q5 picture pasted-panel glitch → fresh picture ($0.16 for two takes); q6 band → $0 crop; q1 clip grew a second Aaron and extra magicians → retake ($0.21), used to 3.60 s; q5 clip had a modern man in shorts walk in → retake ($0.21); q4/q7 floor bands framed out ($0). Weak spots: the THE VERSE snake shot reads as "attacking/swallowing" rather than a clean swallow; q7 shows four magicians where q4 shows three (the Bible gives no number). Details: `qc_v020.json`.

**Spend:** $2.98 (11 pictures incl. 4 retakes $0.88; six 5 s clips + one 10 s clip $1.68; 2 clip retakes $0.42).

### v021: Luke 4:16–30 (Nazareth tries to throw Jesus off a cliff)

**Files:** YouTube `deliverables/review/videos/verse_v021_v1.mp4` (40.8 s, SHA256 `9798c031c15587c1251fc09bc090b5a24cfda21e28a95b4b19f4c88f3000cfeb`) · TikTok `deliverables/review/videos/verse_v021_v1_tt.mp4` (40.5 s, SHA256 `6cb239f0fb3036c32112a82ccf0b962d4f6e4a72e0e68d765622b8e6414daaae`) · contact sheet `deliverables/review/verse_v021_contact.png` · script `episodes/verse/v021.json` · QC `episodes/verse/qc_v021.json`

**Hook (0–3.5 s):** spoken "His own hometown tried to throw Jesus off a cliff." with the big title from frame 0 over the angry crowd pushing Jesus up the hill (moving clip; nobody falls, and no fall is shown anywhere).

**Script in brief:** In Nazareth, where he grew up, Jesus read from Isaiah in the synagogue: "The Spirit of the Lord is on me" (4:18). Then: "Today, this Scripture has been fulfilled in your hearing." (4:21). At first they were amazed; they asked, "Isn’t this Joseph’s son?" (4:22). He told them "no prophet is acceptable in his hometown" (4:24). "They were all filled with wrath" (4:28). They led him to the brow of the hill, "that they might throw him off the cliff." (4:29). THE VERSE: "But he, passing through the middle of them, went his way." (4:30). Luke doesn't say how; the next verse finds him in Capernaum, teaching again (4:31).

**YouTube title:** His Own Hometown Tried to Throw Jesus Off a Cliff | Luke 4 #shorts

Alternatives:
- Jesus Walked Right Through the Crowd That Wanted Him Dead | Luke 4:30 #shorts
- Why Did Nazareth Turn on Jesus? | Luke 4 #shorts

**YouTube description:**
> In Luke 4, Jesus comes to Nazareth, "where he had been brought up" (4:16), and reads from the book of Isaiah in the synagogue: "The Spirit of the Lord is on me, because he has anointed me to preach good news to the poor" (4:18-19; Isaiah 61:1-2). Then he says, "Today, this Scripture has been fulfilled in your hearing" (4:21). At first they all "wondered at the gracious words" and asked, "Isn’t this Joseph’s son?" (4:22).
>
> Jesus answers that "no prophet is acceptable in his hometown" (4:24), and reminds them that Elijah was sent to a widow in Zarephath of Sidon, and that of the many lepers in Elisha's time only Naaman the Syrian was cleansed (4:25-27): God's prophets sent to outsiders. "They were all filled with wrath" (4:28). They threw him out of the city and led him to the brow of the hill their city was built on, "that they might throw him off the cliff" (4:29). "But he, passing through the middle of them, went his way" (4:30). Luke doesn't say how. The next verse has him in Capernaum, teaching on the Sabbath (4:31).
>
> Matthew 13:53-58 and Mark 6:1-6 also tell of Nazareth rejecting Jesus. The exact spot of the cliff isn't known.
>
> Read the context: Luke 4:14-31.
>
> Verse in Context explains one well-known Bible passage at a time. Subscribe for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Jesus #Luke4 #VerseInContext #Christian

**TikTok caption:** His own hometown tried to throw Jesus off a cliff. "But he, passing through the middle of them, went his way." (Luke 4:30) #Bible #Jesus #BibleTok #VerseInContext #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok): synthetic narration voice and AI-generated illustrations.

**QC (2026-12-16, on the final files):** decode errors 0 (both) · freezedetect (1 s) none · −14.1 LUFS, true peak −1.5 dBTP, LRA 1.3/1.2 LU (YT/TT) · chimes 2 (0.30 s open, 29.17 s THE VERSE) · audit_motion.py 0 violations (7 clips, 8 shots, forward only, no stills in the first 10 s, 0 frozen/repeated frames) · ASR 118/118 on both final mp4s · scripture.py OK, 12 (verbatim WEB; card display text checked by hand). No fall is shown. Fixes: u2 picture stitched bands → re-framed edit ($0.08); first render lost its captions and the 4:30 card (word alignment came before the beat start) → overlay anchors fixed and re-rendered ($0); hook title moved clear of the captions ($0). Weak spots: the crowd in u4 already looks angry while the narration says "At first they were amazed" (~15.7–16.5 s); the closing shot shows a generic hill town, not lakeside Capernaum. (No $0 fix for the crowd: the only calm-crowd clip, u3, already plays in full at the minimum speed right before it.) Details: `qc_v021.json`.

**Spend:** $2.32 (8 pictures incl. the u2 retake $0.64; six 5 s clips + one 10 s clip $1.68; no clip retakes).

### v022: Mark 15:33–36 and Psalm 22 (the cry from the cross)

**Files:** YouTube `deliverables/review/videos/verse_v022_v1.mp4` (44.5 s, SHA256 `1c0fdc5937adceb3bc9aab35355f7e63f1dd189719009c4dd5a49e3973a33ca6`) · TikTok `deliverables/review/videos/verse_v022_v1_tt.mp4` (44.2 s, SHA256 `00e659d1860f1d6fd85fca7a93c6cc6c7736cbf4b5a641525663337842cd4d0e`) · contact sheet `deliverables/review/verse_v022_contact.png` · script `episodes/verse/v022.json` · QC `episodes/verse/qc_v022.json`

**Hook (0–3.6 s):** spoken "Jesus' cry from the cross is the first line of a psalm." with the big title from frame 0 over the three crosses under the dark sky, Jesus crying out (moving clip). Reverent: no blood, no wounds shown.

**Script in brief:** "When the sixth hour had come, there was darkness over the whole land until the ninth hour." (15:33). THE VERSE (15:34, whole verse): "At the ninth hour Jesus cried with a loud voice, saying, 'Eloi, Eloi, lama sabachthani?' which is, being interpreted, 'My God, my God, why have you forsaken me?'" Some who stood by said, "Behold, he is calling Elijah." (15:35); one gave him vinegar on a sponge (15:36). Those are the opening words of Psalm 22, a psalm of David (label: Psalm 22:1). Later that psalm says "when he cried to him, he heard" (22:24), and it ends in praise. Interpretation, labelled: "Many readers believe Jesus was pointing to the whole psalm, not just its cry."

**YouTube title:** Jesus' Cry From the Cross Is the First Line of a Psalm | Mark 15 #shorts

Alternatives:
- Why Did Jesus Say "My God, Why Have You Forsaken Me?" | Psalm 22 #shorts
- The Psalm Behind Jesus' Words on the Cross | Mark 15:34 #shorts

**YouTube description:**
> In Mark 15, darkness covers the land from the sixth hour to the ninth (about noon to 3 PM). Then Jesus cries with a loud voice, "Eloi, Eloi, lama sabachthani?", which Mark translates, "My God, my God, why have you forsaken me?" (15:33-34; Matthew 27:46 has the same cry). Some bystanders think he is "calling Elijah", and one gives him vinegar on a sponge on a reed (15:35-36).
>
> Those words are the opening line of Psalm 22, "A Psalm by David" (22:1). The psalm moves from anguish and mockery ("All those who see me mock me", 22:7; "They divide my garments among them. They cast lots for my clothing", 22:18, compare Mark 15:24) to rescue ("when he cried to him, he heard", 22:24) and praise (22:22-31).
>
> Many readers believe that by quoting its first line, Jesus was pointing to the whole psalm. That is an interpretation, not something Mark says. Others stress the real anguish of the cry, and many Christians hold both together: the cry is not softened by the psalm's ending.
>
> Read the context: Mark 15:22-39 and all of Psalm 22.
>
> Verse in Context explains one well-known Bible passage at a time. Subscribe for more.
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Jesus #Psalm22 #VerseInContext #Christian

**TikTok caption:** Jesus' cry from the cross is the first line of a psalm: "My God, my God, why have you forsaken me?" (Mark 15:34; Psalm 22:1) #Bible #Jesus #BibleTok #VerseInContext #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok): synthetic narration voice and AI-generated illustrations.

**QC (2026-12-16, on the final files):** decode errors 0 (both) · freezedetect (1 s) none · −14.2 / −14.1 LUFS (YT/TT), true peak −1.4 dBTP, LRA 1.3 / 1.2 LU · chimes 2 (0.30 s open, 8.94 s THE VERSE, placed in the pause before "At" and faded under it) · audit_motion.py 0 violations (8 clips, 10 shots, forward only, no stills in the first 10 s, 0 frozen/repeated frames) · ASR 123/124 on both final mp4s (chunked at silent gaps; every word heard incl. "At" and the Aramaic; only "verses" → "versus") · scripture.py OK, 9 (verbatim WEB, Mark 15:34 in full as the main card). The Psalm 22 point is spoken and written as a reading ("Many readers believe…"), not as fact. Reverent: no blood or wounds. Fixes: o3 picture read as a man behind a mound → edit ($0.08); THE VERSE beat longer than one clip → o3b extension clip ($0.21) after an o1 cutaway; o5 used only to 2.0 s (smoke after that); overlay anchors and hook position fixed ($0); the narrator's "At" ("At the ninth hour") was lost: the TTS says it almost silently and the music covered it, so the word got +12 dB (`sfx_mix.py --voice_lift 9.33:9.445:12`) and the main chime moved into the pause before it; audio remixed, video unchanged ($0). Weak spots: o5 on screen only ~2 s; Jesus looks gaunt (ribs) though not bloody. Details: `qc_v022.json`.

**Spend:** $2.53 (8 pictures incl. the o3 retake $0.64; seven 5 s clips incl. the o3b extension + one 10 s clip $1.89; no retakes of failed clips).

**Voice and sound (v020–v022):** Kokoro bm_george (`tools/narrate.py --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`; v022 adds TTS-only phoneme fixes `--phon "Eloi=eɪlˈəʊiː" --phon "lama=lˈɑːmɑː" --phon "sabachthani=sɑːbɑːktˈɑːniː"`, heard by speech recognition as "Eloi, Eloi, lama sabachthani"), `tools/music.py` (night → warm), `tools/sfx_mix.py --events versen2` (v022 adds `--voice_lift 9.33:9.445:12`; its main card has `chime_shift`/`chime_duck`). TikTok masters: the same script with the close beat's `tiktok_text` and no `endcard` block (default "Follow for more verses in context" card), finished on the same overlay (`KEEP_OVERLAY=1 ENDCARD_SPEC=...`). Rebuild per Short: `cd episodes/verse/ai && python3 build_track.py N && python3 audit_motion.py N && bash finish.sh N && python3 contact.py N ../../../deliverables/review/verse_v0NN_contact.png` ($0; intermediates deleted for disk space).

# v023: Leper Part 2, Mark 1:43–45. APPROVAL PACK (DRAFT, 2026-12-18)

**Status (2026-12-18): APPROVED and BUILT.** Owner approved the script, the spend (hard cap $3.11) and the silent YouTube close (option a). Masters made and QC'd; **$3.03 spent**. NOT uploaded, NOT scheduled: the owner reviews the video first. Build details: "v023 build" at the end of this section. (The draft text below is kept as approved.) Script and shot plan: `episodes/verse/v023.json`. Sequel to v008 ("Why Did Jesus Touch Him Before Healing Him?", our best subscriber converter: 21 subs, ~51% stayed to watch, 22% likes).

**Owner decisions needed:**
1. Script below: yes / changes.
2. Spend: **$2.53 planned, hard cap $3.11 incl. retakes** (lean option $2.24 / cap $2.82, not recommended).
3. YouTube close: **(a) silent end card "Subscribe for more verses in context"** so the viewer line is the last thing said (recommended, research §4 rule 7), or (b) also say it out loud (+~1.8 s, $0), as v020–v022 did under the 2026-12-14 rule.

## Title, hook, frame 1

- **YouTube title:** After One Healing, Jesus Couldn't Openly Enter a Town | Part 2 #shorts
  - Alt: Why Couldn't Jesus Openly Enter a Town After This Healing? | Part 2 #shorts
  - Alt: The Man Jesus Healed Told Everyone. Then Jesus Was the One Outside | Part 2 #shorts
- **Hook (first words, 0.0 s):** "After one healing, Jesus couldn't openly enter a town."
- **Frame 1:** big hook title "After one healing, Jesus / couldn't openly enter a town" over a moving clip of Jesus on the road outside a village while villagers point at him. Top kicker for the whole video: **VERSE IN CONTEXT · PART 2**; pill "Mark 1:43–45". All digits in Nunito.
- Title, frame-1 text and first sentence make the same promise in the same words. "Openly" stays: Mark 1:45 says "could no more openly enter into a city", and 2:1 has him back in Capernaum "after some days".

## Full narration (108 words, ~36 s + ~2.5 s silent end card ≈ 38.5 s)

> After one healing, Jesus couldn't openly enter a town.
> This is the man Jesus touched before he healed him.
> Jesus strictly warned him: "See that you say nothing to anybody."
> "But he went out, and began to proclaim it much."
> So "Jesus could no more openly enter into a city, but was outside in desert places."
> Remember the law? "His dwelling shall be outside of the camp."
> Now Jesus is the one outside.
> Mark doesn't say it, but it's as if they traded places.
> Yet out there, Mark says, "People came to him from everywhere."
> If you feel like you're on the outside, that's where people found him.

Voice: Kokoro bm_george, same settings as v019–v022 (`tools/narrate.py --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`). Chimes: 2 (open, THE VERSE). Quotes in WEB, checked: `python3 tools/scripture.py episodes/verse/v023.json` → OK, 9 verbatim.

**Interpretation is labelled:** "Mark doesn't say it, but it's as if they traded places." The part the text states ("Now Jesus is the one outside", 1:45) is said plainly. Not claimed: that the man moved back into town (Mark doesn't say where he went), that Jesus was banned or became unclean, or that he went outside on purpose for the man.

## Scripture cards (on screen)

| ~Time | Card | Text (WEB) |
|---|---|---|
| 6.4 s | label, MAR 1:44 | "See that you say nothing to anybody, but go show yourself to the priest and offer for your cleansing the things which Moses commanded, for a testimony to them." |
| 13.3 s | **THE VERSE**, MAR 1:45 | "…so that Jesus could no more openly enter into a city, but was outside in desert places." |
| 28.4 s | label, MAR 1:45 | "People came to him from everywhere." |

MAR 1:45 "But he went out…" and LEV 13:46 (the Part 1 callback) are spoken only and shown in the word captions, so there is one card in the first 10 s and never two cards in a row before the payoff.

## Shot list (8 photoreal clips, forward only; exact prompts in v023.json)

| Shot | ~Time | Picture | Motion | Reference stills (v008) |
|---|---|---|---|---|
| n1 (5 s) | 0–3.1 and 13.3–15.3 | Jesus on the road outside an unwalled village, late sun; 4 villagers by the houses notice and point | He looks at the village as they come; then turns away toward the hills (second half used for "could no more openly enter") | m1, m5 |
| n2 (5 s) | 3.1–6.4 | The healed man stares at his clean forearms; Jesus beside him, quiet joy | Man turns his arms over, looks up at Jesus, tearful smile | m8, m7, m1 |
| n3 (5 s) | 6.4–9.9 | Close: Jesus, serious, speaks firmly over the man's shoulder | Slight serious head shake; man nods; slow push-in | m1, m5, m3 |
| n4 (5 s) | 9.9–13.3 | The man hurries down a village street calling out; 3 villagers in doorways turn | Camera backs away in front of him | m7, m3 |
| n5 (5 s) | 15.3–19.0 | Jesus walks alone into rocky wilderness, golden light | Camera follows; dust and scrub move | m1, m5 |
| n6 (5 s) | 19.0–22.8 | The man among 4 amazed villagers, hand on chest, telling them (under "outside of the camp") | Villagers lean in; slow drift around the group | m7, m3 |
| n7 (5 s) | 22.8–28.4 | **Payoff.** Jesus sits alone on a dusk hillside looking at the lamp-lit village, a mirror of Part 1's shot of the man alone (m4) | He lifts his head; the camera pulls back, leaving him small (as in Part 1) | m1 + m4 (composition only) |
| n8 (10 s) | 28.4–end | Morning wilderness: 6 villagers (father with child, old woman and young woman, two fishermen) walk to Jesus from three paths | They keep coming; he steps forward to meet them; slow push-in; end card over the blurred live clip | m1, m5 |

First 10 s: three moving clips, no stills; no still anywhere; longest hold ~5.6 s (n7, the payoff). Cuts are set on the real narration timings at build. No v008 clip or picture is shown on screen (library rule); v008 stills are used only as references.

**Face consistency:** every picture is an edit call with v008's own stills as references (Jesus m1/m5, the man m7/m3, both m8) and the exact v008 character text. **All 8 pictures are made and checked first** ($0.64), side by side with m1 and m7. No clip money is spent until every face passes. Clips start from the approved picture, and most slots use only the first 3.5–4 s of each take.

## Cost and cap (fal prices as in `episodes/verse/ai/fal.py`)

| Item | Count | Price | Total |
|---|---|---|---|
| Picture (edit with references) | 8 | $0.08 | $0.64 |
| 5 s clip | 7 | $0.21 | $1.47 |
| 10 s clip | 1 | $0.42 | $0.42 |
| **Planned** | | | **$2.53** |
| Retake reserve: 2 pictures + 2 × 5 s clips | | | $0.58 |
| **Hard cap (incl. retakes)** | | | **$3.11** |

Narration, music, mix and build: $0. On approval, fal.py CAP 52.58 → 55.69, then lowered to the spend total afterwards.

**Why $2.53, not $2.30:** it buys one more 5 s clip and picture than v021 ($2.32), the same as v012 and v022. The spare footage lets each slot use the clean start of a take instead of stretching a clip into its weaker tail. Lean option: drop n6 → $2.24 (cap $2.82). The Lev 13:46 callback would then sit on two ~1.6 s leftover tails, which would look repetitive right before the payoff.

## Risks and weak spots

- **Hook:** "openly" is a soft word in a hook, but we need it for accuracy. If it tests weak, the question alt title is the swap.
- **Length:** ~38.5 s is inside the 25–45 s brief and close to Part 1 (41 s). Research §4 rule 6 prefers ≤25 s or 75–120 s, so this is untested either way. Pace ~2.9 words/s, above §4's 2.3–2.7 (house TTS settings).
- **Hook "why" answered at ~10–13 s** (the man told everyone). The bigger payoff, the reversal, is held to ~23–28 s.
- **AI shots:** hands in n2 (arms held out), n4 (raised arm) and n6 (hand on chest). Groups in n1, n4, n6 and n8, the riskiest; every group is counted, with no crowds. No text in pictures. No sores: the man is healed in every shot. Fix plan: trim first, then a $0.08 picture retake before any $0.21 clip retake.
- **Illustration vs text:** n4 and n6 show him in a village street. Mark doesn't say where he went, and the narration makes no claim about it. The description says so.
- **Context:** Jesus had already sought a deserted place by choice (1:35), and he re-entered Capernaum later (2:1). The description covers both, so "Jesus is the one outside" isn't oversold.
- **Close:** dropping the spoken "Subscribe" departs from the 2026-12-14 YouTube rule (decision 3 above).

## Publish text (draft)

**YouTube description:** as `v023.json` → `publish.youtube_description` (quotes Mark 1:43–45, Lev 13:46 and 14:8; labels the "traded places" contrast as our observation; notes 1:35 and 2:1; same AI and WEB disclosures as v008). **Related video:** v008. **Pinned comment:** "Part 1: why Jesus touched him before healing him (Mark 1:40-42) - linked above." **TikTok caption:** "Part 2: after one healing, Jesus couldn't openly enter a town (Mark 1:43-45). #Bible #Jesus #BibleTok #VerseInContext #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)" **AI label:** on (YouTube and TikTok).

## v023 build (2026-12-18)

**Files:** YouTube `deliverables/review/videos/verse_v023_v1.mp4` (41.6 s, SHA256 `daa0ba65c5afb41583ac4c492fbc1ff9a6993fdf122279a3b99247da1786b88a`) · TikTok `deliverables/review/videos/verse_v023_v1_tt.mp4` (41.6 s, SHA256 `1731e18f080ef60841e1ebce7c68ac301d3c86ba740fef1bb20928b2ebe21aba`) · contact sheet `deliverables/review/verse_v023_contact.png` · script `episodes/verse/v023.json` · QC `episodes/verse/qc_v023.json`

**What was made:** 8 photoreal shots built exactly as v021/v022 (big hook title from frame 0, kicker "VERSE IN CONTEXT · PART 2", word captions, 3 cards, Kokoro bm_george with the pack settings, forward-only edit). Shot ids are **k1–k8** (the plan's n1–n8 belong to v015's files). Every picture is an edit with v008's own stills as references (Jesus m1/m5, the man m7/m3/m8, m4 for k7's composition only); all 8 were checked side by side with m1 and m7 before any clip was made. The close is a **silent** card after the last spoken line ("If you feel like you're on the outside, that's where people found him."): YouTube "Subscribe for more / verses in context", TikTok "Follow for more / verses in context", both over the blurred live closing clip, ~2.5 s.

**Edit (s):** k1 hook 0–3.9 · k2 3.9–7.4 · k3 7.4–11.5 (1:44 label) · k4 11.5–14.6 · k1b 14.6–16.3 (THE VERSE card from 14.3) · k5 16.3–22.0 · k6 22.0–24.8 · k7 payoff 24.8–30.7 · k8 30.7–41.6 (1:45 label ~32.7, end card from 39.1).

**QC (on the final files):** decode errors 0 (both) · freezedetect (1 s) none · −14.2 LUFS, peak −1.8 dBFS, LRA 1.3 LU (both) · chimes 2 (0.30 s open, 14.24 s THE VERSE, moved into the pause before "So") · audit_motion.py 0 violations (forward only, 0.85–0.95x, no stills anywhere) · ASR 108/108 on the final mp4 · scripture.py OK, 9 verbatim WEB · every digit on screen in Nunito · frames checked at 2 fps (84 per master): faces match v008, hands and group counts clean, text inside the safe areas, captions in time with the voice. The first word's caption is on frame 1; the voice starts at 0.25 s (the house --tight lead-in, as v019–v022).

**Fixes:** k8 picture read as people walking away from Jesus → picture retake ($0.08). k1 clip take 1 had Jesus walk INTO the village (the opposite of the hook) and extra villagers → retake; take 2 still stepped toward the village first → take 3 ($0.21 each). Take 3 is the hook (he turns his back and leaves); take 2's tail (him stepping off the road while the villagers come) is k1b. k4 used only to 2.70 s and k6 to 2.61 s (new people walk in after that). Label cards showed doubled quotation marks → fixed, re-rendered ($0). Main-verse chime moved off "So" ($0). Music turns warm on "People came to him" ($0).

**Weak spots:** in the hook the villagers walk back into the village rather than crowding toward him; k3 has a soft foreground band at the bottom (mostly under the 1:44 label); the 1:44 label (whole verse) is up only ~2.4 s; Jesus' face is small in the wide closing shot k8; a second small head shows behind the father in k8 only under the blurred end card.

**Spend:** **$3.03** of the $3.11 cap (planned $2.53): 9 pictures $0.72 (incl. the k8 retake), seven 5 s clips $1.47, one 10 s clip $0.42, two k1 clip retakes $0.42. fal.py CAP 52.58 → 55.69 for the build, then lowered to the spend total **55.61**. No ElevenLabs, vidIQ or other paid service used.

**Rebuild ($0):** `python3 tools/narrate.py episodes/verse --script v023.json --out v023_narration --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`, then pad +2.1 s of silence for the card (narration wav and timings `duration`, see `end_card_silence`), `align_words.py`, `episodes/verse/ai/words.py 23`, `tools/music.py`, `tools/sfx_mix.py … --events versen2`; `cd episodes/verse/ai && python3 build_track.py 23 && python3 audit_motion.py 23 && ENDCARD_NUM_NUNITO=1 bash finish.sh 23` (YouTube) and `KEEP_OVERLAY=1 ENDCARD_NUM_NUNITO=1 ENDCARD_SPEC=$PWD/../build/v023_tt.json bash finish.sh 23` (TikTok; `build/v023_tt.json` is v023.json with the Follow card).

## v026 build (2026-12-18)

**Files ($0, 1080x1920, 30 fps, H.264 + AAC):** YouTube `deliverables/review/videos/verse_v026_v1.mp4` (36.7 s, SHA256 `12d044f4623a439d0b944d5e0eea2f4c0b5af458c56667ca5c7b898e31ec83bd`) · TikTok `deliverables/review/videos/verse_v026_v1_tt.mp4` (36.7 s, SHA256 `719821910284cb9ecab90cbb5a462ef4368ff11077195ec7064837addc78c71a`) · free short cut (TikTok card) `deliverables/review/videos/verse_v026_v1_short_tt.mp4` (28.8 s, SHA256 `9f111230712f10cf9532738ac03a8737a412252666df5404259e6b787cf3216d`) · build folder `episodes/pillars/p009_adam_to_80/` (scripts, `sources.md`, `qc.json`, `qc_contact.jpg`) · script `episodes/verse/v026.json`

**What was made:** the p000_v2 lifespans look (our best-reach Short), with towers in Bible order instead of by size (new `keep_order` flag in `tools/pillars/pillars.py`, plus opt-in timeline camera, flood water band, compact pillar, Gen 6:3 level line and anchors; the default p000 render is pixel-identical). Order: Adam 930, Noah 950, a band of water for the Flood, Shem 600, Abraham 175, Moses 120, then a short glowing pillar for Psalm 90:10 (80) with a code-drawn "OUR DAYS · PSALM 90:10" plaque. Hook spoken from 0.05 s; frame 1 carries "ADAM LIVED / 930 YEARS. / WHY DO WE ONLY / LIVE TO 80?" over a wide shot of all the towers. Kokoro bm_george with the house settings. "Readers still debate…" kept. Silent end card: YouTube "Subscribe for more / Bible numbers", TikTok "Follow for more / Bible numbers".

**Shem:** the plan said Shem gets a plain plaque (no portrait). There is already a Shem portrait (`episodes/pillars/portraits/Shem.png`, used on p000_v2), so it was reused ($0, nothing new made or bought).

**Short cut (28.8 s, not ~23 s):** drops the Genesis 6:3 beat and the debate line (14.07–22.03 s) with one whoosh at the join. The plan's ~23 s would also need the Noah/Shem/Abraham run or the Moses close cut; both carry the payoff, so they stay. Chimes on the cut: 0.25 s and 19.72 s.

**QC (on the final files):** decode errors 0 (all three) · no freezes over 1 s; longest near-still 1.6 s · −14.3 LUFS, true peak −1.5 dBTP · ASR 97.8% (YouTube and TikTok) and 98.6% (short cut); the only differences are "one hundred twenty → a hundred twenty" (the voice; captions follow the voice) and "its → it's" · 2 chimes (0.25 s hook, 27.69 s "eighty") · numbers checked against the WEB in `make_data.py` and `qc_v026.py`: Adam 930, Noah 950, Shem 600 (100 + 500), Abraham 175, Moses 120, Gen 6:3 120, Ps 90:10 70–80 · every on-screen digit is Nunito (3D numbers NunitoBlack; card body text holds no digits) · `scripture.py` OK, 4 WEB quotations · frames checked at 2 fps (74 YouTube, 58 short cut).

**Fixes after the first 2 fps review ($0, re-rendered 734 frames):** Noah's and Shem's plate text sat under the captions → camera lowered on those shots. The Gen 6:3 gold line crossed Abraham's 175 → it now runs through the towers, and its "GENESIS 6:3 / 120 YEARS" pill floats above Abraham instead of on him. The "70–80 YEARS" pill covered the plaque → now a chip "PSALM 90:10 · 70–80 YEARS" between the verse card and the plaque. Moses' plate sat under the captions in the close → camera lowered. The "US? 80" pills moved left/up, away from the Shorts/TikTok button column, and "BY MOSES" moved below the header tag.

**Weak spots:** rendered at 0.6 scale and upscaled (soft next to the AI Shorts; the owner has called the pillar format lower quality). Two brief transitional close-ups on bare tower shafts (~6.0–6.5 s, ~9.5 s). The flood water band ends abruptly at the dunes. The hook's "US? 80" pill sits near the right-hand button column for about a second while the camera moves. The caption "ITS HEADING" passes over the plaque's 80 for ~0.5 s (28.3–28.9 s). The short cut is 28.8 s, not the planned ~23 s.

**Not scheduled, not uploaded** (no R2, no Buffer). Publish text: `v026.json` → `publish`.

**Rebuild ($0):** steps 1–9 in `episodes/pillars/p009_adam_to_80/sources.md` (Blender 4.0 Eevee, `--scale 0.6 --samples 16`, ~10 s a frame).

# v028: Elijah Part 2, 1 Kings 19:11–13. APPROVAL PACK (2026-12-19; approved and built)

**Status: APPROVED 2026-12-19 (hard cap $3.11) and BUILT; see "v028 build (2026-12-19)" at the end of this section. Spent $3.11. NOT uploaded, NOT scheduled.** Script and shot plan: `episodes/verse/v028.json`. Sequel to v017 ("Elijah Thought He Was Alone. God Said 7,000"), which had **1.1K views in its first 10.8 h and 92.6% average viewed** (2026-12-19), our best first-day start.

**Owner decisions needed:**
1. Script below: yes / changes.
2. Spend: **$2.53 planned, hard cap $3.11 incl. retakes**.
3. After v028 is live: add a "Part 2" line to v017's description (v017 is already live).

**Why this beat:** the wind, earthquake, fire and "still small voice" (19:11–13) is the very next scene after Part 1's "I, even I only, am left". It happens in the same cave, has the same one character, and does not restate Part 1's 7,000 payoff. The other beats were weaker here:
- 19:5–8 was v012 and a line of v017.
- Elisha's call was v017's last line.
- The chariot of fire (2 Kings 2:11) is held for a possible Part 3, with the hook "The Bible never says Elijah rode the chariot of fire". 2:11 says the chariot "separated them; and Elijah went up by a whirlwind".

## Title, hook, frame 1

- **YouTube title:** A Wind Tore the Mountains. God Wasn't in It | Elijah Part 2 #shorts
  - Alt: God Wasn't in the Wind, the Earthquake or the Fire | Elijah Part 2 #shorts
  - Alt: After the Fire, a Still Small Voice | Elijah Part 2 #shorts
- **Hook (spoken from ~0.25 s, the house lead-in):** "A wind tore the mountains apart. God wasn't in it."
- **Frame 1:** a big two-line title, "A wind tore the mountains. / God wasn't in it.", over a moving clip. Seen from inside a cave mouth, a violent wind breaks rocks off the slope while Elijah turns from the blast. The top kicker reads **VERSE IN CONTEXT · PART 2** and the pill reads "1 Kings 19:11–13". All digits are in Nunito.
- **Hook critique:**
  - The first sentence has no name. Part 1 opened on "Elijah"; here the title carries "Elijah Part 2".
  - "God wasn't in it" can sound like a hot take until it turns out to be the verse.
  - Viewers who know "still small voice" can guess the end. So the real payoff is the Hebrew note and "the quiet did", not the verse itself.
  - Backup hook: "Elijah waited for God in a wind that broke rocks. God wasn't in it." It is 13 words, one over the 12-word rule.

## Full narration (107 words, ~39 s + ~2.3 s silent end card ≈ 41 s; Part 1 was 40.9 s)

> A wind tore the mountains apart. God wasn't in it.
> Then an earthquake. Then a fire. He wasn't in those either.
> Weeks earlier, on Mount Carmel, God had answered him by fire.
> God said, "Go out and stand on the mountain before the LORD." *(1KI 19:11, spoken only)*
> "After the fire, there was a still small voice." *(1KI 19:12, THE VERSE card)*
> The Hebrew can mean a thin whisper, or even a thin silence. *(translation note, labelled "can mean")*
> The wind didn't bring Elijah out. The quiet did. "When Elijah heard it, he wrapped his face in his mantle, went out." *(1KI 19:13, label card)*
> Kings never explains the quiet. *(interpretation label)*
> But if God feels quiet right now, the quiet is where he spoke to Elijah.

**Voice and sound:**
- The only voice is the narrator, Kokoro bm_george, with the house settings (`--tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`). There are no character voices.
- There are **2 chimes**: the open at 0.30 s, and THE VERSE at ~15.6 s, kept soft.
- The music drops to near-silence under "still small voice" and the Hebrew line ($0).
- The YouTube close is a **silent** card reading "Subscribe for more / verses in context". It is shown but not spoken. The TikTok card reads "Follow for more / verses in context". Neither line is spoken.

**Timing is not yet measured:** Kokoro is not installed in this session, so the timings are planned at v023's measured pace and need to be measured at build.

**Scripture:** `python3 tools/scripture.py episodes/verse/v028.json` gives "OK: 5 scripture quotations verified verbatim" (WEB).

**Second, independent check of every claim:**
- **Order and wording:** the order is wind → earthquake → fire → voice, and "the LORD was not in" each of the first three (19:11–12, re-read in the local WEB).
- **Who said "Go out":** the LORD (19:9 "the LORD's word came to him", 19:11 "He said").
- **Carmel:** "answers by fire" is 18:24, and "Then the LORD's fire fell" is 18:38, after Elijah's "Hear me, LORD" in 18:37.
- **"Weeks earlier":** he went a day's journey (19:4), then "forty days and forty nights to Horeb" (19:8), so at least six weeks.
- **The payoff reading:** 19:9–12 never says "went out". 19:13 is the first time, and it ties going out to hearing the voice: "When Elijah heard it".
- **The Hebrew:** *demamah* (H1827, 3 uses) means silence, calm or whisper (WEB Job 4:16 "Silence", Ps 107:29 "a calm"; BDB "silence… whisper"). *Daqqah* (H1851) means thin or fine (WEB Gen 41:6 "thin"). Both were checked on the biblehub interlinear and lexicon pages on 2026-12-19.
- **Translations named in the description:** KJV/WEB, HCSB ("a soft whisper") and NASB ("a gentle blowing") were confirmed on the same interlinear page.

**What is labelled:**
- The translation note ("can mean").
- "Kings never explains the quiet". The text gives no reason the LORD was not in the wind, earthquake or fire.
- The last line, which is application.
- The description adds that the text never says where Elijah stood during the wind, earthquake and fire. "The quiet did" is our reading of 19:13. The pictures are a dramatization.
- **Not said:** that God was "in" the voice, a number of days, or anything about the chariot.

## Scripture cards (on screen)

| ~Time | Card | Text (WEB) |
|---|---|---|
| 15.6 s | **THE VERSE**, 1KI 19:12 | "…After the fire, there was a still small voice." |
| ~28 s | label, 1KI 19:13 | "When Elijah heard it, he wrapped his face in his mantle, went out, and stood in the entrance of the cave." |

The first 10 s have no card, and only one card comes before the payoff. 19:11 is spoken only and shown in the word captions.

## Shot list (8 photoreal clips, forward only; exact prompts in v028.json)

| Shot | ~Time | Picture | Motion | Refs (v017's own stills) |
|---|---|---|---|---|
| el1 (5 s) | 0–3.4 | Hook: from inside the cave mouth, wind tears the slope, rocks break; Elijah in the foreground, face visible | Rocks tumble, dust streams, he turns from the blast; slow push-in | r1, r2 |
| el2 (5 s) | 3.4–5.4 | Earthquake: Elijah crouched against the cave wall, dust falling | Cave shakes, stones fall | r1, r2 |
| el3 (5 s) | 5.4–7.5 | Fire sweeps the scrub on the mountainside at dusk; no people, no shapes in the flame | Flames race across, smoke rolls; lateral drift | none (text-to-picture) |
| el4 (5 s) | 7.5–11.5 | Close: Elijah's face lit by firelight in the dark cave (the Carmel line) | Light flickers, he blinks; slow push-in | r1, r2 |
| el5 (5 s) | 11.5–15.5 | Elijah sits deep in the cave, facing the smoky bright mouth; he does not go out | Smoke drifts, he looks to the light, lowers his eyes | r1, r2 |
| el6 (5 s) | 15.5–21.2 | **THE VERSE:** the burnt slope in dead-still dusk air, smoke threads rising straight up | Embers fade; steady push-in toward the cave | none (text-to-picture) |
| el7 (5 s) | 21.2–27.0 | Close: Elijah lifts his head, listening | He draws his mantle over his face | r1, r2 |
| el8 (10 s) | 27.0–end | **Payoff:** from behind, Elijah, mantle over his head, walks to the cave entrance and stands against the quiet sky | Camera pulls back into the cave; end card over the blurred live clip | r8, r2 |

**Motion:**
- The first 10 s are 4 moving clips, and there are no stills anywhere.
- The longest hold is ~5.8 s (el6 or el7, at 0.85–0.9x), apart from the 10 s closing clip.
- el8 has to fill ~14 s. Only the tail under the blurred card runs slower, as v012 and v013 allowed.
- v017's clips are **not** reused on screen, because Part 1 went out days ago.

**Faces:**
- Every Elijah picture is an edit call that uses the stills v017 showed as references: r1 (the face; identical to `R_elijah.png`), r2 (full figure) and r8 (from behind). Each call also repeats the exact v012 character text.
- All 8 pictures are made and checked side by side with r1 and r2 before any clip money is spent.
- God is never depicted: no figure or shape in the wind or fire, and no light for the voice.

## Cost and cap (fal prices as in `episodes/verse/ai/fal.py`)

| Item | Count | Price | Total |
|---|---|---|---|
| Picture (6 edits with refs + 2 text-to-picture) | 8 | $0.08 | $0.64 |
| 5 s clip | 7 | $0.21 | $1.47 |
| 10 s clip | 1 | $0.42 | $0.42 |
| **Planned** | | | **$2.53** |
| Retake reserve: 2 pictures + 2 × 5 s clips (or one 10 s el8 retake) | | | $0.58 |
| **Hard cap (incl. retakes)** | | | **$3.11** |

Narration, music, mix and build cost $0. On approval, the fal.py CAP goes from 55.61 to **58.72** (or `FAL_CAP=58.72`), then is lowered to the spend total afterwards. The CAP has **not** been changed by this pack.

**Lean option, not recommended:** drop el2 and ask el1 to show both the wind and a tremor, for $2.24 (cap $2.82). One clip asked to show two events usually does neither well.

## Risks and weak spots

- **Hook:** it has no name in sentence 1; see the critique above.
- **Payoff:** "The wind didn't bring Elijah out. The quiet did." is a close reading of 19:13, not a quoted statement. It is supported (19:13 is the first "went out", and it is tied to "When Elijah heard it"), and the description labels it. A careful commenter may still push back.
- **Length:** at ~41 s it is in the 31–60 s band that §4 rule 6 warns about. It is kept to match Part 1, which held 92.6% at 40.9 s. The narration is not measured yet. If it runs over ~42 s, fold w8 into w9 ("Kings never explains it. But…") or trim the 19:13 quote.
- **Hebrew line:** "a thin silence" is a gloss that is fair to the lexicons but less familiar. Some viewers will hear it as a new teaching. "Can mean" and the description's range of translations cover this.
- **AI shots:**
  - el1 (wind, breaking rocks and a person in frame 1) is the hardest.
  - el2 and el7 have hands.
  - In el8 his face must stay under the mantle.
  - el6 is nearly still, so it needs a visible push-in to pass audit_motion and freezedetect.
  - Fix plan: trim first, then a $0.08 picture retake before any $0.21 clip retake.
- **Sameness:** cave interiors in el2, el4, el5 and el7 could feel samey. Each prompt changes the light (daylight, fire-orange, smoke-grey, cool dusk).
- **Release:** check the posting slot against the schedule before booking. Nothing has been scheduled.

## Publish text, pinned comment and related video (draft)

- **YouTube description:** as in `v028.json` → `publish.youtube_description`. It quotes 1 Kings 19:11–13 in full, gives the Carmel references, the translation note, "what the text does not say", and the same AI, dramatization and WEB disclosures as v023.
- **Related video:** **v017**, set in the YouTube "related video" field. Every Shorts viewer gets a tap-through to Part 1.
- **Pinned comment (YouTube):** "Part 1: Elijah thought he was the only one left. God said 7,000 (1 Kings 19:10-18) - linked above."
- **v017 backlink (after v028 is live, needs the owner's OK):** add to v017's description: "Part 2: the wind, the earthquake, the fire, and the still small voice (1 Kings 19:11-13)."
- **TikTok caption:** "Part 2: a wind tore the mountains. God wasn't in it. (1 Kings 19:11-13) Part 1 is on our profile. #Bible #Elijah #BibleTok #VerseInContext #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)" TikTok has no related-video field, so the caption points to the profile. Optionally pin Part 1 on the TikTok profile.
- **AI label:** on (YouTube and TikTok).

## v028 build (2026-12-19)

**Files (1080x1920, 30 fps, H.264 + AAC):** YouTube `deliverables/review/videos/verse_v028_v1.mp4` (41.3 s, SHA256 `3685e12dd75f1509f8b9671035c3d7f8f562ae69253dc1fdfd5271b248c3cdfa`) · TikTok `deliverables/review/videos/verse_v028_v1_tt.mp4` (41.3 s, SHA256 `a90ba638f3e3facdf3068ae78e1c454fe501fab27df476d4f65bb873b0311311`) · contact sheet `deliverables/review/verse_v028_contact.png` · script `episodes/verse/v028.json` · QC `episodes/verse/qc_v028.json`

**What was made:** 8 photoreal shots built as v023 (big two-line hook title from frame 0, kicker "VERSE IN CONTEXT · PART 2", pill "1 Kings 19:11–13", word captions, THE VERSE card for 19:12, the 19:13 label, Kokoro bm_george with the house settings, forward-only edit, silent end card). Shot ids **el1–el8** (no collisions). Every Elijah picture is an edit with v017's own stills as references (r1 = `R_elijah.png`, r2, r8 for el8); all were checked side by side with r1/r2 before any clip money. God is never shown; in the closing shot Elijah is seen only from behind, the mantle over his head. Narration 107 words, speech 0.26–38.55 s (measured before any paid call), then the silent card: YouTube "Subscribe for more / verses in context", TikTok "Follow for more / verses in context".

**Edit (s):** el1 wind (hook) 0–3.4 · el2 earthquake 3.4–5.75 · el3 fire 5.75–9.1 · el4 firelit face (Carmel) 9.1–13.1 · el5 "Go out" 13.1–17.15 · el6 THE VERSE 17.15–23.1 (card from ~16.9, visible push-in 1.25→1.32x) · el7 listening 23.1–26.75 · el8 walks to the cave entrance and stands 26.75–38.55 (19:13 label ~27.5–31.7), held under the blurred silent end card 38.55–41.35.

**QC (on the final files):** decode errors 0 (both) · freezedetect (1 s) none · −14.2 LUFS, peak −1.5 dBFS, LRA 1.4 LU (both) · chimes 2 (0.30 s open, 16.96 s THE VERSE, in the pause before "After") · music ducked ~20 dB under "still small voice" and the Hebrew line · audit_motion.py 0 violations (first 10 s = 4 moving clips, no stills, speeds 0.85–0.90) · ASR 107/107 on the final mp4; captions within 0.4 s of the voice (median 0.00 s) · scripture.py OK, 5 verbatim WEB · interpretation labels as scripted · every digit on screen in Nunito · frames checked at 2 fps (83): one consistent Elijah, clean hands, no extra people or warped bodies, no text overlaps, text inside the safe areas. Frame 1 has the hook title and the first caption; the voice starts at 0.26 s.

**Fixes:** el4 picture take 1 letterboxed (black bars) → retake. el7 picture take 1 in afternoon daylight right after el6's dusk → retake in blue dusk. el1 clip take 1 had Elijah walk **out** of the cave into the wind, contradicting the payoff → retake; take 2 holds him at the mouth shielding his face to ~2.3 s, then he walks out too, so only its first 2.89 s are used. el6 clip take 1 grew a thin glowing streak rising through THE VERSE shot (could read as a light standing for the voice) → retake; take 2 has a shooting star across the top of the sky, framed out by framing el6 low ($0, checked at 4 fps). el7 used only to 3.12 s (after that he covers his face with his hands, not the mantle).

**Weak spots:** in the hook Elijah takes a half step forward while shielding his face (~2.5–3.4 s); it reads as bracing against the wind. A small natural flame with rising sparks flares in el6 at ~20.4–21.6 s, under "The Hebrew can mean…", where the plan wanted total stillness. el6 is slightly soft (framed in). el8 is long: he reaches the entrance by ~30 s and then stands still for the closing lines (only the smoke and a slow push move). Daylight (el5) to dusk (el6) jump. The 19:13 label is up ~4.2 s for a 21-word clause.

**Spend:** **$3.11** of the $3.11 cap (planned $2.53): 10 pictures $0.80 (incl. the el4 and el7 retakes), seven 5 s clips $1.47, one 10 s clip $0.42, two 5 s clip retakes (el1, el6) $0.42. fal.py CAP 55.61 → 58.72 for the build; the spend total is now exactly 58.72, so CAP stays at 58.72 (= the spend total; new paid calls need a new owner approval). No ElevenLabs, vidIQ or other paid service used.

**Not uploaded, not scheduled** (no R2, no Buffer). Publish text: `v028.json` → `publish`. The v017 backlink still needs the owner's OK after v028 is live.

**Rebuild ($0):** `python3 tools/narrate.py episodes/verse --script v028.json --out v028_narration --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`, pad +2.1 s of silence (wav and timings `duration`), `python3 tools/align_words.py episodes/verse/build/v028_narration.wav episodes/verse/build/v028_narration_timings.json episodes/verse/build/v028_words.json`, `python3 episodes/verse/ai/words.py 28`, `python3 tools/music.py episodes/verse --timings v028_narration_timings.json --out v028_music.wav`, duck the music (`volume='1-0.9*(clip((t-16.6)/0.8,0,1))*(1-clip((t-23.75)/1.0,0,1))'`), `python3 tools/sfx_mix.py episodes/verse --timings v028_narration_timings.json --narration v028_narration.wav --music v028_music.wav --out v028_mix.wav --events versen2 --max_chimes 2`; `cd episodes/verse/ai && python3 build_track.py 28 && python3 audit_motion.py 28 && ENDCARD_NUM_NUNITO=1 bash finish.sh 28` (YouTube) and `KEEP_OVERLAY=1 ENDCARD_NUM_NUNITO=1 ENDCARD_SPEC=$PWD/../build/v028_tt.json bash finish.sh 28` (TikTok).

# Scheduled 2026-12-19 (owner: "Schedule all three Shorts")

All R2 uploads were sha256-verified. Titles drop "#shorts" and use 3 hashtags, per the metadata audit. AI label is on for all.

| Short | YouTube (CT) | Buffer YT | TikTok (CT) | Buffer TT | R2 keys |
|---|---|---|---|---|---|
| v028 Elijah Part 2 | Sun Dec 20 6:30 PM | 6b26d468c7a6e541bde248e1 | Sun Dec 20 7:30 PM | 6b26d475c7a6e541bde24ad6 | verse_v028_v1_3685e12d.mp4, verse_v028_v1_tt_a90ba638.mp4 |
| v026 Adam 930 vs 80 | Mon Dec 21 12:00 PM | 6b26d47e8853afb10bdee7d4 | Mon Dec 21 1:00 PM | 6b26d49bc7a6e541bde25f77 | verse_v026_v1_12d044f4.mp4, verse_v026_v1_tt_71982191.mp4 |
| v023 Leper Part 2 | Tue Dec 22 6:30 PM | 6b26d4a6c7a6e541bde26192 | Tue Dec 22 7:30 PM | 6b26d4b0425e7504c452999b | verse_v023_v1_daa0ba65.mp4, verse_v023_v1_tt_1731e18f.mp4 |

Owner steps once each one is live:
- Set Related video: v028 → Elijah Part 1 (v017), v023 → leper Part 1 (v008).
- Pin the comment for each from its publish block.

## 2026-12-19: queue rebalanced to 2 YouTube posts a day through Jan 12 (owner: "Yes")

New production is paused until the style decision on Jan 9–10. Five already-scheduled posts were moved from days with 3 YouTube posts into days with 1. Their TikTok copies moved with them. No new content; nothing else changed. All 10 were checked in Buffer after the edit (times CT).

| Video | Was (YT) | Now YT | Buffer YT | Now TT | Buffer TT |
|---|---|---|---|---|---|
| v011 wise men | Wed Dec 23 7:30 AM | Fri Dec 25 6:30 PM | 6b1aada659c3064330a58d81 | Fri Dec 25 7:30 PM | 6b1aada9c25757311ffd322d |
| ep004 Short 2 (Romans 7) | Wed Dec 30 5:30 PM | Sat Jan 2 6:30 PM | 6b1711f19a556b6460c2d2f1 | Sat Jan 2 7:30 PM | 6b1711f69b6489a2147d1973 |
| v004 Matthew 18:20 | Mon Dec 21 7:30 AM | Tue Jan 5 12 PM | 6b18138c9dfa47e966cf243f | Tue Jan 5 6 PM | 6b181399b560f0d30db80925 |
| ep003 Short 2 (Psalm 13) | Tue Dec 22 12 PM | Thu Jan 7 6:30 PM | 6b16d13b61e966098b09f8b8 | Thu Jan 7 4 PM | 6b16d14b35ee36147d1af448 |
| ep003 Short 1 (Mark 14:36) | Sun Dec 20 12 PM | Sat Jan 9 6:30 PM | 6b16d11347b9bc0d1dd322ed | Sat Jan 9 12 PM | 6b16d145d4e0b52ed9977f30 |

Result: from Dec 20 to Jan 9, YouTube has 2 or more posts every day, except Jan 10–12, which keep 1 each. Nothing finished and approved is left to fill them. The two unreviewed ep002 worry Shorts were left out: they're advice-style and their end card points to a Dec 8 poll.

## 2026-12-20 check-in: batch 1, batch 2 and races published
- v003, v002, v006, v007 and v008 published on YouTube and TikTok, and so did race001 and race002. Metrics are in `docs/analytics.md`.
- v004 isn't posting Dec 21 any more: it moved to Jan 5 on Dec 19 (owner approved). Pin its safety comment then.
- R2 cleanup done 2026-12-20 after the owner approved it; see docs/analytics.md.

## 2026-12-20: posting-gap rule
- **Owner rule:** "never go more than 18 hours without a posted video". Later: "As long as there's not 22 hours without a post I'm fine."
- **What moved:** 22 YouTube posts (Dec 21–31) moved to 10 AM and 7 PM CT. A wider retime of 78 posts was stopped by the owner, and nothing else moved.
- **YouTube now:** no gap of 22 hours or more through Jan 10. Jan 10–17 has 1 post a day (24-hour gaps), and only new Shorts can fill them.
- **TikTok now:** gaps of 24–31 hours on Dec 21, 23, 26, 29 and Jan 6, plus Jan 10–17. Left as they are, pending the owner.

## 2026-12-20: queue now ends Jan 14 (owner: "We can move some forward so the last scheduled post ends around Jan 13")
No new videos. Five posts from Jan 14–17 moved into the Jan 10–13 evenings, and each TikTok copy moved 1 h after its YouTube post (times CT):

| Video | YT | TT |
|---|---|---|
| v020 | Sun Jan 10 9 PM | 10 PM |
| p004 Og | Mon Jan 11 9 PM | 10 PM |
| v022 | Tue Jan 12 9 PM | 10 PM |
| v021 | Wed Jan 13 9 PM | 10 PM |
| race009 (last post) | Thu Jan 14 12 PM | 1 PM |

- **Gaps:** Jan 9–14 now has 2 posts a day with no gap over about 18 h.
- **Race day:** race009 moves off its Sunday slot, so it's a one-off Thursday race.
- **Earlier TikTok gaps:** the Dec 21–Jan 6 gaps are unchanged.

## 2026-12-21: queued YouTube titles cleaned up (owner: "Sure")
- Removed "#shorts" from all 44 queued YouTube titles. Each was read back from Buffer to confirm.
- race004 (Wed Dec 23) is now "Which Continent Has the Most Christians?" It was "Europe Isn't the Most Christian Continent Anymore".
- race005 (Sun Jan 10) is now "After Jesus, Who's Named Most in the New Testament?" It was "Paul Wrote 13 Letters, but Peter Is Named More". The new title matches the Short's own opening line.
- Owner direction, same day: stop producing formats that aren't working (races, plain quote explainers, advice). Put the effort into story scenes, "what the verse really says" twists, and watch hours. Already-scheduled races still post. The Mon/Thu review task was updated to match.

## 2026-12-22: hook re-edits v001/v004/v005

**Why:** quote-card openings lose ~65% of viewers in the first second; a moving shot + short twist line keeps 50–56% (v019–v023 pattern). Owner: "Yes, re-edit those three". **$0**: local rendering only, the Shorts' own pictures and clips, no fal/vidIQ/paid API. Not uploaded, not scheduled; Buffer and R2 untouched (the published masters `verse_v00N_c3.mp4` etc. are unchanged).

**What changed:** new first beat with no scripture card, a big hook title from frame 0 over the Short's own first clip (moving from frame 0; it already matched the spoken hook), cut times re-timed to the new narration, every beat after the hook unchanged, curly quotes in captions, every digit in Nunito, two masters each (YouTube: close + card "Subscribe for more verses in context"; TikTok: "Follow for more verses in context"), end card over the blurred live track with the slow push-in.

| | First spoken line | Hook title | YouTube / TikTok |
|---|---|---|---|
| v001 Jer 29:11 | "Everyone quotes Jeremiah 29:11. But it was first written to exiles in Babylon." | First written / to exiles | 38.2 s / 37.9 s |
| v004 Matt 18:20 | "'where two or three are gathered' is usually quoted about small prayer meetings. But look at what comes right before." (no card; 18:20 stays in full in g3) | Look at what comes / right before | 36.5 s / 36.2 s |
| v005 Rom 8:28 | "The verse on sympathy cards was written in a chapter about suffering." then "all things work together for good." (label card), then r2 onward | Written in a chapter / about suffering | 39.0 s / 38.7 s |

**Files:** `deliverables/review/videos/verse_v00N_h_yt.mp4` and `verse_v00N_h_tt.mp4` (N = 1, 4, 5), contact sheets `deliverables/review/verse_v00N_h_contact.png`, scripts `episodes/verse/v00N_h.json` (originals untouched), overlays `ai/v00N_h_overlay.js`, QC `episodes/verse/qc_v00N_h.json`.

**QC (all six files):** decode errors 0 · freezedetect (1 s) none · −14.2 LUFS, true peak −1.5/−1.6 dBTP, LRA 1.2–1.3 LU · chimes 2 (0.30 s open + THE VERSE) · audit_motion.py 0 violations (first 10 s all clips, no still run > 5 s; a1 forward only as before; a2/a3/d2–d4/e1–e4 ping-pong as in the approved originals) · ASR (faster-whisper small.en, chunked at beat gaps) v001 100/105 YT, 101/105 TT (same format/homophone misses as the original QC: "29 11", "70", "hear as", "versus"), v004 110/111 ("versus"), v005 105/107 ("grown" for "groan", "versus") · captions within 0.4 s of the voice for every visible word (median 0.00 s) · scripture.py OK (8 / 5 / 10 verbatim WEB; Rom 8:17–18 checked for "suffering") · hook title on frame 1, voice at 0.25 s.

**Rebuild ($0):** narration used the house settings (the originals' settings weren't recorded):
`python3 tools/narrate.py episodes/verse --script v00N_h.json --out v00N_h_narration --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7` (and `--script build/v00N_h_tt.json --out v00N_h_tt_narration`: the same script with the close beat's `tiktok_text` and no `endcard`), `python3 tools/align_words.py episodes/verse/build/v00N_h[_tt]_narration.wav …_narration_timings.json …_words.json` (then straight quotes → curly in the words files), `VSUF=_h[_tt] python3 episodes/verse/ai/words.py N`, `python3 tools/music.py episodes/verse --timings v00N_h_narration_timings.json --out v00N_h_music.wav`, `python3 tools/sfx_mix.py episodes/verse --timings v00N_h[_tt]_narration_timings.json --narration v00N_h[_tt]_narration.wav --music v00N_h_music.wav --out v00N_h[_tt]_mix.wav --events versen2 --max_chimes 2`; then `cd episodes/verse/ai && VSUF=_h python3 build_track.py N && VSUF=_h python3 audit_motion.py N && VSUF=_h LIVE_END="1 4 5" END_DRIFT="1 4 5" ENDCARD_NUM_NUNITO=1 ENDCARD_SPEC=$PWD/../v00N_h.json bash finish.sh N` (YouTube) and `VSUF=_h LIVE_END="1 4 5" END_DRIFT="1 4 5" ENDCARD_NUM_NUNITO=1 KEEP_OVERLAY=1 ENDCARD_SPEC=$PWD/../build/v00N_h_tt.json MIX=build/v00N_h_tt_mix.wav OUTV=build/v00N_h_tt.mp4 bash finish.sh N` (TikTok); `VSUF=_h python3 contact.py N …`. The re-timed shot lists are `shots.VARIANT[(N, '_h')]`; `VSUF` is opt-in in build_track.py, audit_motion.py, finish.sh, words.py and contact.py, so every other Short builds exactly as before. Intermediates deleted for disk space.

**Weak spots:** still the 2D storybook look with ping-pong (only 3–4 clips per Short; a forward-only edit would need new clips); v001's a1 ends at 4.6 s, mid-hook ("…exiles in Babylon" lands on the garden shot); v004's hook caption starts with a lowercase "‘where" (the quote starts mid-verse, as in the original); v005's ROM 8:28 label shows at ~4.9 s, after the hook. "Everyone quotes" (v001) and "a chapter about suffering" (v005) are the owner's wording; v005 rests on Rom 8:17–18, 23, 35–36.

### 2026-12-22: re-edits swapped into Buffer (owner: "Sure")
The six `_h` masters are on R2: `<prefix>/verse_v00{1,4,5}_h_{yt,tt}.mp4`, each public SHA256 matching its local file. Each Buffer post's asset was swapped through `editPost` (assets only); times, titles and metadata were read back unchanged.

| Short | YouTube post (CT) | TikTok post (CT) |
|---|---|---|
| v005 | `6b18132eb560f0d30db7c84e`, Sun Dec 27 10:00 AM → verse_v005_h_yt.mp4 | `6b18137c30275da9fe65524b`, Sun Dec 27 9:30 PM → verse_v005_h_tt.mp4 |
| v001 | `6b174b5fb97aa26dc90a358f`, Tue Dec 29 7:00 PM → verse_v001_h_yt.mp4 | `6b174b62966eb50a7a218f34`, Tue Dec 29 6:30 AM → verse_v001_h_tt.mp4 |
| v004 | `6b18138c9dfa47e966cf243f`, Tue Jan 5 12:00 PM → verse_v004_h_yt.mp4 | `6b181399b560f0d30db80925`, Tue Jan 5 6:00 PM → verse_v004_h_tt.mp4 |

The old `verse_v00{1,4,5}_c3.mp4` files stay on R2 until the owner approves deleting them.

### Hook-test measurement plan (2026-12-22, following the ChatGPT review on PR #1)
- **Exact dates (CT):**
  - Romans 8:28: YouTube Sun Dec 27 10 AM; TikTok Dec 27 9:30 PM
  - Jeremiah 29:11: YouTube **Tue Dec 29 7 PM**; TikTok Dec 29 6:30 AM
  - Matthew 18:20: YouTube Tue Jan 5 12 PM; TikTok Jan 5 6 PM
- **What to record:** at 24 h, 72 h and 7 d, per platform:
  - stayed-to-watch %
  - engaged views
  - average % viewed
  - subscribers per 1K views
  - traffic sources
- **What to compare against:** other verse-twist posts at the same age, such as Judge Not (35.2% stayed, 119% viewed).
- **Caveats:**
  - This is not a randomized A/B test, so topic effects remain.
  - Swipe-away % doesn't show *when* viewers left, so it doesn't prove a first-second drop.
  - Matthew 18:20 will be under 7 days old on Jan 9–10, so its result is provisional.
- **Other rules:** no further re-edits unless a factual or playback defect turns up. The old `_c3` masters are kept on R2.

### 2026-12-23: "Then…" title test (owner: "You have the autonomy to do whatever… titles, etc")
These are YouTube titles only; the TikTok posts are unchanged. Each title and time was read back.

| Short | Post | Date (UTC) | New title |
|---|---|---|---|
| v014 Naaman | `6b1aadb3619aa8b764fe1c0e` | Dec 29 01:00 | A Great General Was Too Proud to Wash. Then His Servants Spoke Up \| 2 Kings 5 |
| v013 ax head | `6b1aadb959c3064330a597f6` | Dec 31 01:00 | A Borrowed Axe Sank in the Jordan. Then the Iron Floated \| 2 Kings 6 |
| v010 Moses | `6b19a2503c728527582ac4a1` | Jan 4 23:30 | Moses Gave God 5 Excuses. The Fifth Made God Angry \| Exodus 4 |

Sources: 2 Kings 5:11–14 (rage, the servants persuade him), 2 Kings 6:6 (the iron floats), Exodus 4:13–14 (the LORD's anger). Compare these with the old-style verse titles at matched ages in the Jan 9 pack.

## 2026-12-23: 20 s cuts v012/v013

**Why:** a **$0** test of whether shorter, single-moment Shorts hold more viewers than our usual ~40 s cuts. It used local rendering only and the Shorts' own pictures and clips (r1–r8, t1–t7). No fal, vidIQ or paid API was used. Nothing was uploaded or scheduled; Buffer and R2 are untouched. The scheduled `verse_v012`/`verse_v013` masters and `v012.json`/`v013.json` are unchanged.

**What:** four beats and a close, about 20 s, built with the same method as the `_h` re-edits:
- Hook title from frame 0 over the strongest moving clip.
- The series kicker stays (`ELIJAH & ELISHA · N OF 3`).
- One THE VERSE card (low) and one undimmed label on the payoff.
- Curly apostrophes; every digit in Nunito.
- Two masters each: YouTube "Subscribe…" close and card, TikTok "Follow…".

The edits are forward-only `EDIT` lists in `shots.VARIANT[('12'|'13', '_s')]`.

| | Hook (spoken / title) | Payoff footage | YouTube / TikTok |
|---|---|---|---|
| v012_s | "Elijah asked God to let him die." / Elijah asked / to die (over r1, his face) | r4: the angel's hand lands on "touched"; r5: the angel speaks under the "…Arise and eat!" label (1KI 19:5) | 22.3 s / 22.0 s |
| v013_s | "A borrowed ax head sank in the Jordan." / A borrowed / ax head (over t4, the swing) | t6: the iron breaks the surface; t7, framed wide: the iron floats as he reaches for it, under the "…made the iron float." label (2KI 6:6) | 20.2 s / 19.8 s |

**Files:**
- Masters: `deliverables/review/videos/verse_v01N_s_yt.mp4` and `verse_v01N_s_tt.mp4`
- Contact sheets: `deliverables/review/verse_v01N_s_contact.png`
- Scripts: `episodes/verse/v01N_s.json`; TikTok scripts: `build/v01N_s_tt.json`
- Overlays: `ai/v01N_s_overlay.js`
- QC with SHA256: `episodes/verse/qc_v01N_s.json`

**QC (all four files):**
- Decode errors: 0. freezedetect (1 s): none.
- Loudness: −14.2/−14.3 LUFS; true peak −1.5 dBTP (v012) and −2.0 dBTP (v013).
- Chimes: 2 (open + THE VERSE).
- audit_motion.py: 0 violations. Every entry is a moving clip; nothing past a QC trim (t6 2.45 s; t4 cut before the whole-ax flaw); r7 is kept before 5.20 s; t7's later shot uses MOVE['t7']. Track frames: 0 frozen runs and 0 repeated frames. v013's only hold is 1.82 s under the blurred live end card with END_DRIFT.
- ASR (faster-whisper small.en, chunked at beat gaps, final audio): v012 50/51 ("Naarman"); v013 51/52 ("axe").
- Captions: median 0.01 s from the voice, max 0.38 s.
- scripture.py: OK.

**Pronunciation fix ($0):** in v013_s, the default "Elisha" (ih-LEE-shuh) was heard as "Alicia" in the chunked ASR (small.en and medium.en). It is narrated with `--phon "Elisha=ɪlˈaɪʃə"` (ih-LY-shuh), so it differs from the v013/v014 originals.

**Rebuild ($0)**, from the repo root:
1. Narrate: `python3 tools/narrate.py episodes/verse --script v01N_s.json --out v01N_s_narration --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`. For v013, add `--phon "Elisha=ɪlˈaɪʃə"`. For TikTok, use `--script build/v01N_s_tt.json --out v01N_s_tt_narration`.
2. Align words: `python3 tools/align_words.py episodes/verse/build/v01N_s[_tt]_narration.wav …_narration_timings.json …_words.json`. Then change straight apostrophes to curly in the words files.
3. Captions: `VSUF=_s[_tt] python3 episodes/verse/ai/words.py N`.
4. Music: `python3 tools/music.py episodes/verse --timings v01N_s_narration_timings.json --out v01N_s_music.wav`.
5. Mix: `python3 tools/sfx_mix.py episodes/verse --timings v01N_s[_tt]_narration_timings.json --narration v01N_s[_tt]_narration.wav --music v01N_s_music.wav --out v01N_s[_tt]_mix.wav --events versen2 --max_chimes 2`.
6. Track and audit: `cd episodes/verse/ai && VSUF=_s python3 build_track.py N && VSUF=_s python3 audit_motion.py N`.
7. YouTube master: `VSUF=_s ENDCARD_NUM_NUNITO=1 ENDCARD_SPEC=$PWD/../v01N_s.json bash finish.sh N`.
8. TikTok master: `VSUF=_s ENDCARD_NUM_NUNITO=1 KEEP_OVERLAY=1 ENDCARD_SPEC=$PWD/../build/v01N_s_tt.json MIX=build/v01N_s_tt_mix.wav OUTV=build/v01N_s_tt.mp4 bash finish.sh N`.
9. Contact sheet: `VSUF=_s python3 contact.py N …`.

The default LIVE_END/END_DRIFT already cover 12 and 13.

**Builder changes (opt-in):** with `VSUF`, an EDIT Short that has a `VARIANT[(N, VSUF)]` entry builds and audits that edit list. Its intermediates carry the suffix. `MOVE_EP` also takes an opt-in key `(N+VSUF, clip, clip start)`, used only for v013_s's first t7 shot. Without VSUF, every Short builds exactly as before. Intermediates were deleted for disk space; the timing and word JSONs are kept.

**Weak spots:**
- v012_s: the r4→r5 cut comes just as the angel's hand reaches Elijah, so the touch itself is seen in r5's close-up. The 19:5 label sits over the top of Elijah's head in r5, at the place v012's QC chose.
- v013_s: t5 (0.8 s) is a quick cutaway before the splash. The 6:6 label sits low, in the captions' place, so Elisha's face stays clear.
- The angel still reads somewhat like a stock Jesus image (v012 QC flag 1).
- The card chime comes ~0.5 s before the card appears (house rule: chime on the quote's sentence).


## 2026-12-23: new-format batch v029–v032

**Why:** the owner approved four new-format Shorts (single moment, opens on the conflict, 15–25 s) with a hard cap of **$10.00 incl. retakes**. `fal.py` CAP went 58.72 → 68.72 for the build, then down to the spend total **64.95**. Only fal.ai was paid for (nano-banana-2 pictures $0.08, Kling 2.5 Turbo Std 5 s clips $0.21); no vidIQ or OpenAI. Nothing was uploaded or scheduled; Buffer and R2 are untouched. Nothing is committed.

| | Moment, hook title | YouTube = TikTok length | Spend | SHA256 YouTube / TikTok |
|---|---|---|---|---|
| v029 | Mark 5:39–42, "They laughed at Jesus" | 16.3 s | $1.40 | `ef63464c8eff…` / `d159a1c4e859…` |
| v030 | Matthew 5:38–39, "'An eye for an eye' / What Jesus said next" | 24.9 s | $1.53 | `edd1cfbb530d…` / `d2962097f1b7…` |
| v031 | 1 Timothy 6:6–10, "Not in the Bible" | 19.0 s | $1.77 | `54d41c9dbdeb…` / `8015addb6e8c…` |
| v032 | 1 Kings 18:22–38, "Elijah mocked 450 prophets" | 18.7 s | $1.53 | `90dae8b2e36f…` / `f9196524655b…` |

**Spend: $6.23 of $10.00** = 28 pictures $2.24 (19 planned + 9 retakes/re-frames) + 19 clips $3.99 (no clip retakes). Per Short: v029 $1.40, v030 $1.53, v031 $1.77, v032 $1.53.

**Files:**
- Masters: `deliverables/review/videos/verse_v0NN_v1.mp4` (YouTube, "Subscribe / for more.") and `verse_v0NN_v1_tt.mp4` (TikTok, "Follow / for more."). Silent end card over the blurred live closing clip; every digit in Nunito (`ENDCARD_NUM_NUNITO=1`; v032's hook title in Nunito 900 via the new opt-in `H.font`).
- Contact sheets: `deliverables/review/verse_v0NN_contact.png`
- Scripts with publish blocks (YouTube title, description, hashtags, TikTok caption) and a `build` block: `episodes/verse/v0NN.json`; TikTok card specs: `build/v0NN_tt.json`
- Overlays: `ai/v0NN_overlay.js`; shots/edits: appended to `ai/shots.py` (`_nf`, `EDIT['29'..'32']`)
- QC with SHA256: `episodes/verse/qc_v0NN.json`
- fal logs: `ai/images_v029_v032.log`, `ai/clips_v029_v032.log`

**QC (all eight files):**
- Hook title on frame 1 over a moving clip; the conflict line is spoken in the first 2–3.6 s.
- Decode errors: 0. freezedetect (1 s): none.
- Loudness: −14.1 to −14.3 LUFS; true peak −1.4 to −1.7 dBTP.
- Chimes: 2 (open + THE VERSE card).
- audit_motion.py: 0 violations; 0 frozen runs ≥ 0.3 s, 0 repeated frames. Every clip is cut before its QC flaw (ey1 2.55 s, ey4 3.32 s, mo4 2.50 s, ca1 4.40 s in `USABLE`).
- ASR (faster-whisper small.en, chunked at beat gaps, final mp4s): v029 36/37 ("twelve" → "12"), v030 70/70, v031 46/46, v032 40/43 ("four hundred fifty" → "450"): number formatting only.
- Captions: median 0.01–0.02 s from the voice, max 0.25–0.55 s (beat-initial words snapped to the voice onset).
- scripture.py: OK (5/3/4/3 quotations, WEB verbatim). Numbers checked: Mark 5:42 twelve years; 1 Kings 18:22 450, 18:26 morning until noon, 18:33–35 water (four jars, three times).
- Frames checked at 2 fps; God the Father never shown (v032's fire is plain fire); v029 has no corpse imagery (the girl lies as asleep).

**Script changes:** v030 was tightened to fit 25 s ("But hear what Jesus said next.", "Scholars note the old law limited punishment in court.", labelled as scholars' reading per Exodus 21:24 / Deuteronomy 19:18–21). v032's planned 18:38 label was dropped (spoken and captioned only) so the fire stays clear. v032 is narrated with `--say "LORD’s=Lord's"`. **Accuracy fix ($0):** v032's line "Then he soaked his own altar with water and prayed once." became "Then he had his altar soaked with water and prayed once." (1 Kings 18:33–35: others poured the water); re-voiced with the same settings and both masters rebuilt (18.7 s; QC re-run: scripture OK, audit 0 violations, ASR 40/43 with only "450" as digits, −14.2 LUFS, −1.7 dBTP, 2 chimes, captions median 0.01 s / max 0.40 s).

**Picture fixes:** nano-banana returned several pictures as an inset band between blurred bands. ja1, mo1, mo5 and ca5 were retaken full-frame (mo1 twice, then re-framed from its take 2); ja4, ey3 and mo3 were re-framed from take 1. ja4's re-frame had a seam across the legs and was retaken fresh (refs m5 + ja3). ey3 and mo3 seams were fixed at $0 by cropping above the seam and upscaling (softer; mostly under the dimmed card).

**Rebuild ($0)**, from the repo root, NN = 29..32:
1. Narrate: `python3 tools/narrate.py episodes/verse --script v0NN.json --out v0NN_narration --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7` (v032: add `--say "LORD’s=Lord's"`).
2. Pad the narration wav with silence for the end card (+2.1 s; v030 +1.75 s) and set `duration` and `end_card_silence` in the timings JSON.
3. Align: `python3 tools/align_words.py episodes/verse/build/v0NN_narration.wav …_narration_timings.json …_words.json`; straight → curly quotes; snap each beat's first word to the beat start (+0.03 s) and the first word to 0.0.
4. Captions: `python3 episodes/verse/ai/words.py NN`.
5. Music: `python3 tools/music.py episodes/verse --timings v0NN_narration_timings.json --out v0NN_music.wav`.
6. Mix: `python3 tools/sfx_mix.py episodes/verse --timings v0NN_narration_timings.json --narration v0NN_narration.wav --music v0NN_music.wav --out v0NN_mix.wav --events versen2 --max_chimes 2`.
7. Track and audit: `cd episodes/verse/ai && python3 build_track.py NN && python3 audit_motion.py NN`.
8. YouTube: `ENDCARD_NUM_NUNITO=1 bash finish.sh NN` (LIVE_END/END_DRIFT/SILENT_END defaults now include 29–32).
9. TikTok: `KEEP_OVERLAY=1 ENDCARD_NUM_NUNITO=1 ENDCARD_SPEC=$PWD/../build/v0NN_tt.json OUTV=build/v0NN_tt.mp4 bash finish.sh NN` (same mix; the end card is silent).
10. Contact sheet: `python3 contact.py NN /abs/path/deliverables/review/verse_v0NN_contact.png`.

Intermediates (overlays, tracks, renders) were deleted for disk space; narration, timings, words, music, mix, pictures and clips are kept.

**Weak spots:**
- v029: the mourners' laughter softens into smiles by ~2 s; in ja4 the girl is already standing at the cut and hugs Jesus rather than walking to her mother.
- v030: 24.9 s, at the top of the window; the last shot (ey5) runs at 0.66x for ~1.8 s before the card.
- v031: Paul's face is close to, not identical with, the race001 portrait; the papyrus shows illegible marks.
- v032: the fire is a column rising from the altar (it is not seen falling); ca5 runs at 0.79x.

### 2026-12-24: test design fixes (following the ChatGPT review on PR #1)
- **Ax head title reverted.** v013 (`6b1aadb959c3064330a597f6`, Dec 31) is back to "Why Does the Bible Record a Miracle for a Borrowed Axe? | 2 Kings 6". The test now has one variable per Short:
  - v012 and v013: duration only (if the owner approves the 20 s swap)
  - v014 and v010: title only
  - v001, v004 and v005: hook only
  - v029–v032: new format
- **What to compare** (matched age): engaged views, stayed-to-watch %, absolute average view duration, and subscribers per 1K engaged views. Average % viewed rises mechanically on shorter Shorts, so don't use it alone.
- **v032 payoff:** checked on the contact sheet. It cuts from Elijah praying, with arms raised over the soaked altar, straight to the altar in flames on "fire fell", so the reversal reads. No change.
- **Remaining batch budget:** the unused $3.77 of the v029–v032 cap is not carried over.

### 2026-12-24: scheduled v029–v032 and swapped the 20 s cuts (owner: "Let's get them posted sooner than later but you can schedule whenever you think is best")
The R2 masters are uploaded, and each public SHA256 matches its local file (v032: 90dae8b2e36f / f9196524655b). Each post was read back.

| Short | YouTube (CT) | TikTok (CT) |
|---|---|---|
| v029 They Laughed at Jesus | `6b2c918ef4651c6202d06559` Thu Dec 24 2 PM | `6b2c918efbf01ead73e94ead` 3 PM |
| v030 An Eye for an Eye | `6b2c918fa67e7d5caa6a7a07` Fri Dec 25 2 PM | `6b2c918ffbf01ead73e94eae` 3 PM |
| v032 Elijah Mocked 450 | `6b2c9190f3f624c49fb5a02b` Sat Dec 26 2 PM | `6b2c91912880381f192fe579` 3 PM |
| v031 Money Root of All Evil | `6b2c9191cf4001168b4ff8bc` Sun Dec 27 2 PM | `6b2c9192f3f624c49fb5a02d` 4 PM (after race006) |

- **YouTube metadata:** short, public, category 27, AI disclosure on, notify subscribers on, the same as v022. v032's description now says "had his altar drenched".
- **20 s swaps:**
  - v012 → `verse_v012_s_yt.mp4` (YouTube `6b1aadad10743a008f03e1cc`, Dec 26 10 AM) and `verse_v012_s_tt.mp4` (TikTok `6b1aadafc25757311ffd3246`, Dec 26 6:30 AM)
  - v013 → `verse_v013_s_yt.mp4` (`6b1aadb959c3064330a597f6`) and `verse_v013_s_tt.mp4` (`6b1aadbd619aa8b764fe2426`), both Dec 30 7 PM
- **Old masters:** the old `_c4` files stay on R2.

## 2026-12-25: first-frame re-edits v030–v032

**Why:** in the owner's Studio data, v029 kept only 31.6% of feed viewers. Its first frame was a wide group shot with three text layers. Of the viewers who stayed, ~14.5% subscribed. Shorts that opened on a close-up face kept 50–56%. On Dec 25 the owner asked for a close-up of the main character's face on frame 0 where possible. Cost: **$0**. Everything was rendered locally from the same pictures, clips, narration and mix: no fal, produce.py, vidIQ or paid API, and `fal.py` CAP is unchanged. Not uploaded by this step, and nothing is committed.

| | First 2.5 s (all three: tag hidden 0–2.5 s, fades in by 2.8 s; hook title from frame 0, clear of the face) | Length | SHA256 YouTube / TikTok |
|---|---|---|---|
| v030_f | ey1 (raised fist) punched in from the wide group to 1.60–1.68x on the angry man's face and fist; same cut times | 24.9 s | `68bee69f2ce8…` / `f89dcda3af4f…` |
| v032_f | opens on ca2 as a face close-up (~1.9x): Elijah shouting, hand cupped to his mouth. Cut on "cried" (1.95 s) to the frantic prophets (ca1 1.50–4.22 s), then ca2's rest (1.80–4.95 s) at 5.15 s on "Elijah mocked them", as before | 18.7 s | `f54fe5ee8f58…` / `b47f55dae64c…` |
| v031_f | mo1 (coin spill) kept, framed 1.45–1.50x on the man's face and hands; same cut times | 19.0 s | `7f55b90056d9…` / `1d1061174283…` |

**Files:** masters `deliverables/review/videos/verse_v0NN_f.mp4` (YouTube) and `verse_v0NN_f_tt.mp4` (TikTok), with the same end cards as `_v1`. Contact sheets (0–3 s in 0.5 s steps, then every 2 s): `deliverables/review/verse_v0NN_f_contact.png`. QC: `episodes/verse/qc_v0NN_f.json`.

**Code (opt-in, other Shorts render as before):**
- `verse_common.js`: `cfg.tagIn` hides the tag until that time.
- `ai/v0NN_f_overlay.js`: `tagIn: 2.5`.
- `shots.py`: `VARIANT[(N, '_f')]`.
- `build_track.py`: `MOVE_EP` punch-ins `('30_f','ey1',0.0)`, `('32_f','ca2',0.0)`, `('31_f','mo1',0.0)`.
- `build/v0NN_f_{narration_timings,extra,words}.json`: copies of the v0NN files.

**QC (all six files):**
- audit_motion: 0 violations (forward only, 0 frozen runs, 0 repeated frames, no stills in the first 10 s).
- Decode errors: 0. freezedetect: none.
- Loudness: −14.2/−14.2/−14.3 LUFS; true peak −1.5/−1.7/−1.4 dBTP.
- Chimes: 2. The decoded audio is bit-identical to each `_v1` master.
- ASR (chunked faster-whisper): 70/70, 40/43 (only "four hundred fifty" → "450") and 46/46.
- Captions: median 0.01 s; max 0.36/0.40/0.25 s.
- scripture.py: OK.

**Rebuild ($0)**, from `episodes/verse/ai`:
1. `VSUF=_f python3 build_track.py NN && VSUF=_f python3 audit_motion.py NN`
2. `VSUF=_f MIX=build/v0NN_mix.wav ENDCARD_NUM_NUNITO=1 bash finish.sh NN`
3. TikTok: add `KEEP_OVERLAY=1 ENDCARD_SPEC=$PWD/../build/v0NN_tt.json OUTV=build/v0NN_f_tt.mp4`.
4. Move the files to `deliverables/review/videos/verse_v0NN_f*.mp4`.

Intermediates were deleted.

**Weak spots:**
- No clip has a true close-up, so each punch-in is an upscale (~2.2–3x of the 716 px clips) and is softer than the other shots.
- v032_f shows Elijah shouting for ~1.9 s while the voice says the prophets cried out; the hook title names his mocking.
- v031_f's hook title sits over his hands and the coins. A lower title (y 1420) collided with the captions.
- Captions are on screen from frame 0, so the opening has two text layers (hook + caption).

### 2026-12-25: first-frame re-edits swapped into Buffer (owner: "Yeah swap them in")
The R2 masters' public SHA256 values match the local files. Each post was read back.

| Short | YouTube post | TikTok post | New file |
|---|---|---|---|
| v030 | `6b2c918fa67e7d5caa6a7a07` | `6b2c918ffbf01ead73e94eae` | `verse_v030_f` |
| v032 | `6b2c9190f3f624c49fb5a02b` | `6b2c91912880381f192fe579` | `verse_v032_f` |
| v031 | `6b2c9191cf4001168b4ff8bc` | `6b2c9192f3f624c49fb5a02d` | `verse_v031_f` |

Times are unchanged. The `_v1` masters stay on R2. **Test:** v029's stayed % (31.6%, old first frame) against v030–v032 (face close-up first frame, no tag for 2.5 s), all at matched age.

## 2026-12-26: Jesus batch v033–v036

**Why:** the owner approved four Jesus Shorts with a hard cap of **$10.00 incl. retakes**. The data rules from v029 apply: 68% of feed viewers swiped away from its wide opener, while viral Jesus Shorts open on the doubter's face with the danger behind them. So each Short opens on a **dedicated TRUE close-up picture and clip** of the doubter or person in trouble (not a punch-in of a wide shot), the series tag is hidden for the first 2.5 s (`tagIn: 2.5`), and the 2-line hook title sits clear of the face. `fal.py` CAP went 64.95 → 74.95 for the build, then down to the spend total **70.99**. Only fal.ai was paid for (nano-banana-2 pictures $0.08, Kling 2.5 Turbo Std 5 s clips $0.21); no vidIQ or OpenAI. Nothing was uploaded or scheduled; Buffer and R2 are untouched. Nothing is committed.

| | Moment, hook title | YouTube = TikTok length | Spend | SHA256 YouTube / TikTok |
|---|---|---|---|---|
| v033 | Mark 2:5–12, the man let down through the roof, "They thought / he blasphemed" | 21.6 s | $1.45 | `f6212aae4b36…` / `5ed7464f7053…` |
| v034 | Mark 4:37–41, the storm, "“Don’t you care / that we are dying?”" | 20.3 s | $1.45 | `94847910f67a…` / `4516d1c52958…` |
| v035 | Luke 19:5–10, Zacchaeus, "They all / grumbled" | 20.0 s | $1.61 | `83cc478d275d…` / `83e88f6c66aa…` |
| v036 | Mark 2:15–17 (“God helps those who help themselves” is not in the Bible), "Not in / the Bible" | 23.4 s | $1.53 | `d474efc112da…` / `a996f01c7a4b…` |

**Spend: $6.04 of $10.00** = 23 pictures $1.84 (20 planned + 3 retakes/re-frames) + 20 clips $4.20 (no clip retakes). Per Short: v033 $1.45, v034 $1.45, v035 $1.61, v036 $1.53. The unused $3.96 is not carried over.

**First frames:**
- v033: rf1, a close-up of a scribe (greying beard, plain cream head-covering), silent and suspicious with his mouth shut, the packed house and a shaft of light from the broken roof behind him. Mark 2:6–8 says they reasoned "in their hearts", so no scribe ever speaks on screen.
- v034: sk1 from 3.70 s, a soaked, terrified young disciple gripping a rope and screaming as a huge wave breaks over the boat behind him.
- v035: zc1, a close-up of an old Jericho man in a head-cloth, scowling and muttering, with the crowd and palms behind him.
- v036: gh1, a close-up of a scowling Pharisee (head mantle, phylactery), with Jesus laughing at a lamp-lit meal with tax collectors behind him (Mark 2:15–16).

**Files:**
- Masters: `deliverables/review/videos/verse_v0NN_v1.mp4` (YouTube, "Subscribe / for more.") and `verse_v0NN_v1_tt.mp4` (TikTok, "Follow / for more."). Silent end card over the blurred live closing clip; every digit in Nunito (`ENDCARD_NUM_NUNITO=1`).
- Contact sheets (0–3 s in 0.5 s steps, then every 2 s): `deliverables/review/verse_v0NN_contact.png`
- Scripts with publish blocks (YouTube title, description, hashtags, TikTok caption) and a `build` block: `episodes/verse/v0NN.json`; TikTok card specs: `build/v0NN_tt.json`
- Overlays: `ai/v0NN_overlay.js` (`tagIn: 2.5`); shots/edits: appended to `ai/shots.py` (`_jb`, `EDIT['33'..'36']`, USABLE); `build_track.py` MOVE_EP framing for rf1 and zc1; `finish.sh` LIVE_END/END_DRIFT/SILENT_END and REFS for 33–36; `words.py` highlights; `contact.py` opt-in `CONTACT_HOOK` / `CONTACT_VIDEO`.
- QC with SHA256: `episodes/verse/qc_v0NN.json`
- fal logs: `ai/images_v033_v036.log`, `ai/clips_v033_v036.log`

**QC (all eight files):**
- audit_motion.py: 0 violations. The first 10 s are all moving clips, there are no stills, the edit is forward only, with 0 frozen runs ≥ 0.3 s and 0 repeated frames. The only held frames are the opt-in end-card holds under the drifting blurred card (v033 2.4 s, v036 2.5 s).
- Decode errors: 0. freezedetect (1 s): none.
- Loudness: −14.1 to −14.2 LUFS; true peak −1.2 to −1.5 dBTP.
- Chimes: 2 (open + THE VERSE card).
- ASR (faster-whisper small.en, chunked at the beats, final mp4s): v033 56/56, v034 54/54, v035 56/58 ("in to" → "into", a word boundary only), v036 59/59.
- Captions: median 0.00–0.01 s from the voice, max 0.28–0.40 s.
- scripture.py: OK (5/5/4/2 quotations as reported, WEB verbatim). The v036 phrase search over the whole WEB for "help themselves", "helps those", "help yourselves" and "god helps" found 0 hits.
- Frames: every clip was checked at 2 fps and the masters on the contact sheets. No extra limbs, warped faces or stray text. God the Father is never shown, and there is no gore. Clip flaws are cut by USABLE: sk3 3.30 s (a wave washes through Jesus), gh1 4.10 s (a puff of vapour), rf2 2.60 s (a stream of clay dust).

**Accuracy checks and script changes:**
- v033: "their friend" became "a paralyzed man". Mark 2:3 says "a paralytic" and never says friend. The roof is from 2:4, and the scribes "reasoned in their hearts" (2:6–8).
- v035: the WEB reads "they all **murmured**" (19:7), so the quotation says murmured. The title and hook keep "grumbled", the wording of many modern translations. Also checked: 19:2 chief tax collector, rich; 19:3 short; 19:5 "today I must stay at your house"; 19:8 "Zacchaeus stood".
- v034: 4:37 "the boat was already filled"; 4:38 asleep "on the cushion" in the stern (both shown). The title's "Then Jesus Stood Up" follows KJV "he arose"; the WEB reads "He awoke".
- v036, the Franklin line was checked and kept as "an old proverb, made famous by Benjamin Franklin". Franklin printed "God helps them that help themselves" in Poor Richard's Almanack (1736). The exact modern wording is Algernon Sidney's (*Discourses Concerning Government*, written in the 1680s, printed 1698), and the idea goes back to ancient Greek sources (Aesop, Sophocles, Euripides). The close is contextual ("The Bible values hard work, but…"), not a rejection of effort.
- All four Shorts were voiced as written otherwise, each 20.0–23.4 s, so no line needed tightening.
- Mark is cited as `MAR` (the repo's book code), not `MRK`.

**Picture fixes:** zc2 and gh2 take 1 came back as inset bands between blurred bands, even though `_EL_FULL` was in every prompt from take 1. Both were re-framed with `_REFRAME`: gh2 take 2 is clean, but zc2 take 2 copied the bands, so zc2 take 3 is a fresh text-to-picture with the tree drawn tall from the ground to the crown. The takes are in `img/raw/`.

**Rebuild ($0)**, from the repo root, NN = 33..36:
1. Narrate: `python3 tools/narrate.py episodes/verse --script v0NN.json --out v0NN_narration --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7`.
2. Pad the narration wav with 2.1 s of silence and set `duration` (+2.1) and `end_card_silence` 2.1 in the timings JSON.
3. Align: `python3 tools/align_words.py episodes/verse/build/v0NN_narration.wav …_narration_timings.json …_words.json`. Then convert straight quotes to curly, snap each beat's first word to the beat start +0.03 s and capitalise it, and set the first word to 0.0.
4. Captions: `python3 episodes/verse/ai/words.py NN`.
5. Music: `python3 tools/music.py episodes/verse --timings v0NN_narration_timings.json --out v0NN_music.wav`.
6. Mix: `python3 tools/sfx_mix.py episodes/verse --timings v0NN_narration_timings.json --narration v0NN_narration.wav --music v0NN_music.wav --out v0NN_mix.wav --events versen2 --max_chimes 2`.
7. Track and audit: `cd episodes/verse/ai && python3 build_track.py NN && python3 audit_motion.py NN`.
8. YouTube: `ENDCARD_NUM_NUNITO=1 bash finish.sh NN`.
9. TikTok: `KEEP_OVERLAY=1 ENDCARD_NUM_NUNITO=1 ENDCARD_SPEC=$PWD/../build/v0NN_tt.json OUTV=build/v0NN_tt.mp4 bash finish.sh NN`.
10. Move the files to `deliverables/review/videos/verse_v0NN_v1{,_tt}.mp4`. Contact sheet: `CONTACT_HOOK=1 CONTACT_VIDEO=deliverables/review/videos/verse_v0NN_v1.mp4 python3 episodes/verse/ai/contact.py NN $PWD/deliverables/review/verse_v0NN_contact.png`.

Intermediates (overlays, tracks, renders) were deleted for disk space. Narration, timings, words, music, mix, pictures and clips are kept.

**Weak spots:**
- v033: The opener rf1 is a head-and-shoulders close-up (framed 1.12-1.15x so the face sits above the hook title); the scribe barely moves (a blink and a slight glance). rf5 (he walks out) runs at 0.62x under the last line, then a 2.4 s hold under the blurred end card.
- v034: sk1 turns his back to the camera ~1.2-3.6 s of its clip, so its footage is split (3.70-5.02 s as the hook, 0-1.19 s later); the hook is handheld and motion-blurred around 0.5 s. Hook title set lower (y 1330, size 76) than the batch's 1250 so it stays below his chin. sk5 runs at 0.70x. The title's 'Then Jesus Stood Up' follows KJV 'he arose' (WEB: 'He awoke').
- v035: The quotation says 'murmured' (WEB 19:7) while the title and hook say 'grumbled' (a modern-translation word). zc1 is punched in 1.25x (softer). Zacchaeus' grin in the tree is broad, almost comic. The 19:10 card dims Jesus' smile for the last line; zc5's tail runs at 0.39x under the end card.
- v036: gh2 is an AI likeness of Benjamin Franklin (an 18th-century shot inside a first-century Short); the almanac sheet shows only illegible marks. gh5 runs at 0.75x and holds 2.5 s under the end card. gh1's out-of-focus meal reads a little like a separate layer below the Pharisee.

- **Title fix (main session):** v034 YouTube title changed from "Then Jesus Stood Up" to "Then Jesus Woke Up". The WEB of Mark 4:39 reads "He awoke".

### 2026-12-27: scheduled v033–v036 (owner: "Sure")
The R2 masters' public SHA256 values match the local files, and each post was read back. YouTube posts go out at 2 PM CT (20:00Z) and TikTok at 3 PM CT (21:00Z).

| Day | Short | YouTube post | TikTok post |
|---|---|---|---|
| Dec 28 | v034, storm | `6b305ba33c62c36970dc604b` | `6b305ba4e8ca6160c707821a` |
| Dec 29 | v033, roof | `6b305ba5eecc05c0d3bd2e58` | `6b305ba53b7750b7ea3ad0dd` |
| Dec 30 | v035, Zacchaeus | `6b305ba66a8dfd2bf7756eb6` | `6b305ba7e8ca6160c7078297` |
| Dec 31 | v036, "God helps…" | `6b305ba708ffecf39eb2b0f4` | `6b305ba8e8ca6160c707829b` |

The v034 TikTok caption was also changed to "woke up".

### Authorization record for v033–v036 (in reply to the Dec 27 ChatGPT review)
- **Gate result:** the gated plan (2 of v029–v032 at ~2K views by 48 h) was **not met**. v029 had 1,003 views at 48 h, and v030 had 901 at 24 h.
- **Waiver:** on 2026-12-26 I told the owner the gate would not be met, and proposed judging the format by subscribers instead (133 → 248 subscribers in 4 days). I then asked: "Want me to start the next 4 Jesus Shorts now, capped at $10?" The owner answered **"Ok"**. That is an explicit owner waiver of the views gate, approving a new $10 cap.
- **Billing:** fal ledger spend for the batch is $6.04, and CAP was lowered to 70.99, the spend total.
- **Scheduling:** approved separately with "Sure" on Dec 27.
- **ep004 long-form:** approved by the owner on 2026-12-07 ("Yes for all"), before the Dec 22 pause on new long-forms. It went out public as planned (https://www.youtube.com/watch?v=olL3zdcfkkk). The 48 h and 7 d long-form metrics in Studio need the owner's screenshots.

### 2026-12-27: long-forms kept; second Short added on Jan 3 (owner: "don't delete the long forms just make sure that 2 other shorts are posted that day")
- **Dec 30** (ep006 long-form at 10 AM CT) already has 2 Shorts: 2 PM v035 and 7 PM v013.
- **Jan 3** (ep005 long-form at 4 PM CT) had only 1 Short, at 12 PM.
  - Moved "Twelve Men Saw the Same Giants" (`6b19a24a56bc144a83dfbfa7`) from Dec 31 10 AM CT to **Jan 3 7 PM CT** (2027-01-04T01:00Z). Dec 31 had 3 Shorts and now has 2.
  - A Buffer `dueAt` edit needs `mode: customScheduled` and `schedulingType: automatic`. Without them the call reports success but the time doesn't change.
- **Read back:** the post shows the new time. The largest YouTube gap is now 19.5 h, under 22 h.

## 2026-12-31: v011–v014 check-in
- All 8 Buffer posts (YouTube and TikTok, v011–v014) are status "sent" with no error.
- The scheduled check-in asked to delete 11 old R2 files (verse_v011–v014 base, _c3 and _c4; 473 MB). Not deleted: R2 deletions need fresh owner approval, and a scheduled task does not count. Asked the owner.
- Reminder sent to the owner to pin the v012 crisis-line comment if not done.

## 2026-12-31: queue swap for views (owner: "Whatever is best for views")
No built Short is 22 s or shorter, so a length swap wasn't possible. Instead the three long ep004 Shorts traded time slots with three stronger-lane Shorts. The slot times are unchanged, so the gaps are unchanged (largest is still 19.5 h). TikTok was not touched.

| Slot (UTC) | Now posts | Moved to |
|---|---|---|
| Jan 2 02:30 | v021 Hometown cliff, Luke 4 (6b22aeed60070559a15b5e4e) | ep004 short3 → Jan 14 03:00 (6b1712059a556b6460c2e31d) |
| Jan 2 18:00 | v020 Pharaoh's magicians (6b22aeb6c0caded622e2c364) | ep004 short4 → Jan 11 03:00 (6b1813f879d666e69a6d16ed) |
| Jan 3 00:30 | v022 Cry from the cross, Mark 15 (6b22aed280b9cf0bac0ea371) | ep004 short2 → Jan 13 03:00 (6b1711f19a556b6460c2d2f1) |

All six were read back from Buffer.

## 2027-01-01: quote for ~20 s Jesus question-title batch (v037–v040), approved ("Ok build them, $7 cap")
Owner said "Sure" to pricing it. Nothing is spent yet. The verses were checked in the local WEB text.

| # | Working title | Text |
|---|---|---|
| v037 | Why Did Soldiers Fall Down When They Came to Arrest Jesus? \| John 18 | John 18:3–6 ("I am he" … they went backward and fell to the ground). The payoff is his voluntary surrender in 18:8–11, with no claim of force. |
| v038 | Why Did Jesus Ask "Who Touched Me?" in a Crowd? \| Mark 5 | Mark 5:30–34 ("Daughter, your faith has made you well") |
| v039 | Why Did They Pick Up Stones After Jesus Said This? \| John 8 | John 8:58–59 ("before Abraham came into existence, I AM") |
| v040 | Why Was Jesus Angry at His Own Disciples? \| Mark 10 | Mark 10:13–14 ("moved with indignation … Allow the little children to come to me") |

- **Format:** 18–22 s, one moment per Short. The hook lands in 1–2 s and the first 10 s are all animated. Narration is Kokoro bm_george. YouTube ends with "Subscribe…" and TikTok with "Follow…".
- **Cost estimate** (from the v033–v036 ledger rates): 4 images at $0.08 plus 4 clips at $0.21 come to about $1.16 per Short, or about $1.50 with retakes. That's about $5–6 for 4. Proposed cap: **$7**.
- **Slots:** new Jesus-lane posts at 2 PM CT from about Jan 5. Existing posts stay where they are.

2027-01-01 owner: 305 subscribers.

## 2027-01-01: Jesus question-title batch v037–v040
The owner approved with **"Ok build them, $7 cap"**: a hard cap of $7.00 on new fal spend, retakes included. `fal.py` CAP went 70.99 → 77.99 for the build, then down to the spend total **76.37**. Only fal.ai was paid (nano-banana-2 pictures at $0.08, Kling 2.5 Turbo Std 5 s clips at $0.21). No vidIQ, no OpenAI.

**Spend: $5.38 of $7.00.** That's 20 pictures ($1.60: 18 planned + 2 re-takes, wt2 and ch2, both inset/panel pictures) and 18 clips ($3.78, no clip retakes). Per Short: v037 $1.45, v038 $1.53, v039 $1.16, v040 $1.24. The unused $1.62 is not carried over.

| | Title (YouTube) | Length | SHA256 YouTube / TikTok |
|---|---|---|---|
| v037 | Why Did Soldiers Fall Down When They Came to Arrest Jesus? \| John 18 | 21.5 s | `fd7b70228bde…` / `1669ce845359…` |
| v038 | Why Did Jesus Ask "Who Touched Me?" in a Crowd? \| Mark 5 | 22.7 s | `b4b6567c5b8a…` / `942ee67947f8…` |
| v039 | Why Did They Pick Up Stones After Jesus Said This? \| John 8 | 20.4 s | `a43c0e636d59…` / `3b6ecc0bcd81…` |
| v040 | Why Was Jesus Angry at His Own Disciples? \| Mark 10 | 21.5 s | `d19c4f749c5d…` / `a0790a14590f…` |

**Scripts (WEB, word for word; `tools/scripture.py` OK on all four):**
- v037: John 18:3–8. "I am he" / "they went backward and fell to the ground" / payoff 18:8 "If therefore you seek me, let these go their way" (THE VERSE). Interpretation labelled: "John doesn’t say why. Many see a glimpse of who he is." No force is shown or claimed (ar3: nobody touches the men).
- v038: Mark 5:25–34. 5:30 "Who touched my clothes?", 5:31 "You see the multitude pressing against you", payoff 5:34 "Daughter, your faith has made you well." (THE VERSE). Interpretation labelled "Perhaps he asked so she’d hear this"; no claim about what Jesus knew. The title/hook "Who touched me?" is the disciples' wording of his question (5:31).
- v039: John 8:57–59. 8:58 "before Abraham came into existence, I AM." (THE VERSE), 8:59 stones. The Exodus 3:14 link is labelled: "Many scholars hear God’s name, given to Moses: I AM WHO I AM."
- v040: Mark 10:13–16. 10:13 rebuke, 10:14 "moved with indignation" and "Allow the little children…" (THE VERSE), 10:16 "He took them in his arms and blessed them".

**First frames (danger/tension, moving from frame 0):** v037 ar1, a torch-lit Roman soldier marching in with the armed crowd (punched in 1.45x); v038 wt1, the desperate woman squeezed in the pressing crowd; v039 st1, an enraged man raising a stone in the temple court; v040 ch1, a stern disciple pushing a mother and her little child away. The question hook title ('Why did they / fall down?', 'Who touched / me?', 'Why the / stones?', 'Why was Jesus / angry?') is on from frame 0; the series tag waits 2.5 s.

**QC (all eight files; `episodes/verse/qc_v037.json`–`qc_v040.json`):**
- audit_motion.py: 0 violations. The first 10 s are all moving clips, no stills anywhere, forward-only edit. The only held frame is v039's 1.0 s end-card hold under the drifting blurred card.
- Decode errors 0; freezedetect (1 s) none. Loudness −14.1 to −14.3 LUFS, true peak −1.5 dBTP. Chimes: 2 per Short (the open + THE VERSE card).
- ASR (faster-whisper small.en on the final mp4s): v037 56/56, v038 54/55 ("twelve" as "12"), v039 45/46 ("fifty" as "50"), v040 55/55. Captions: median 0.01 s from the voice, max 0.23–0.33 s.
- End cards checked on the last frame: YouTube "Subscribe / for more.", TikTok "Follow / for more.". All digits in Nunito.
- Frames: every clip at 2 fps, masters on the contact sheets. Cut by USABLE: ar3 at 2.60 s (the falling soldier smears, dust rises), st1 at 3.15 s (he throws the stone, camera whips).
- Cheap fixes ($0): ar1 re-framed so the hook title no longer covers the soldier's chin; wt5 framed high so a stray dark-haired head at the bottom is out; the v038 and v040 verse cards moved down (y 1290) so they don't cover Jesus' face.

**Files:** masters `deliverables/review/videos/verse_v037_v1.mp4` … `verse_v040_v1.mp4` (+ `_tt`); contact sheets `deliverables/review/verse_v0NN_contact.png`; scripts `v037.json`–`v040.json`; overlays `ai/v0NN_overlay.js`; `ai/shots.py` (V37–V40, picture fixes, USABLE, EDIT['37'..'40']); `build_track.py` MOVE_EP for ar1 and wt5; `finish.sh` lists and REFS; `words.py` highlights; fal logs `ai/images_v037_v040.log`, `ai/clips_v037_v040.log`. Rebuild exactly as the v033–v036 steps (NN = 37..40).

**Weak spots:** v037 ar1 is a medium shot punched in (softer); ar3's falls are a bit chaotic. v038 runs 22.7 s (the payoff needs it); wt5 is punched in 1.33x. v039 has only four clips, so st2 is split around st1's tail. v040's ch2 reads more pained than indignant.

### 2027-01-01: scheduled v037–v040 (as quoted: one a day from Jan 5, Jesus lane)
All four R2 masters (YouTube and TikTok) were uploaded; each public file's SHA256 matches the local file. Every post was read back (time, video URL, title, metadata, text). YouTube: 21:00Z (3 PM CT), because each day already had a YouTube post at 18:00Z, so 20:00Z would have been only 2 h away; 21:00Z is the nearest time ≥3 h from both neighbours. TikTok: one hour later, 22:00Z. No existing post was moved.

| Day | Short | YouTube post (21:00Z) | TikTok post (22:00Z) |
|---|---|---|---|
| Jan 5 | v037, soldiers fall | `6b37d93657624d7ef7d7622b` | `6b37d93785d68a419c4c3099` |
| Jan 6 | v038, "Who touched me?" | `6b37dc1e392b2fb2d3cc1d01` | `6b37dc2457624d7ef7d8cd0f` |
| Jan 7 | v039, stones | `6b37d938bb0f54f22d874fb7` | `6b37d9394ded4d9c910ad4d8` |
| Jan 8 | v040, children | `6b37da2e4ded4d9c910b4fe3` | `6b37da2f4ded4d9c910b4fee` |

- YouTube metadata: Short, category 27, public, YouTube licence, not made for kids, notify subscribers, embeddable, AI-generated on. Text: description, the AI/WEB disclosure line, hashtags (v035 format). TikTok: caption with the disclosure, AI-generated on, not branded.
- The largest YouTube gap through Jan 14 is 18.5 h (Jan 4 23:30 → Jan 5 18:00Z), under 22 h.
- Note: on Jan 7 TikTok now has two posts at 22:00Z (the existing "prayer for when God feels silent" and v039).
- 2027-01-01: v039 TikTok (6b37d9394ded4d9c910ad4d8) moved to Jan 7 23:30Z to avoid two TikTok posts at 22:00Z (read back).
