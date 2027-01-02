# ep005: publishing materials

**Status:** v1 produced 2026-12-07 from the approved script ("Approved, yes to $20", 2026-12-07). Owner approved posting 2026-12-08 ("Yes approved"). Scheduled in Buffer.

## Release (owner: "Yes approved", 2026-12-08; America/Chicago, posting-time test slots)
| Post | When | Buffer post ID |
|---|---|---|
| YouTube long-form (regularVideo, Education, not for kids, AI-generated) | Sun 2027-01-03 4:00 PM | `6b1773888f7a00e624ea6f03` |
| TikTok long-form (AI label on) | Sun 2027-01-03 4:00 PM (C) | `6b17738b2b7208a7613d341c` |
| YouTube Short 1 (Thomas) | Tue 2027-01-05 8:30 PM (D) | `6b17738db0e92e6cb1b888ed` |
| TikTok Short 1 | Tue 2027-01-05 12:00 PM (B) | `6b177390ca111b1e872404b7` |
| YouTube Short 2 (Help my unbelief) | Thu 2027-01-07 12:00 PM (B) | `6b177394ca111b1e872405bd` |
| TikTok Short 2 | Thu 2027-01-07 7:00 PM (D) | `6b1773978f7a00e624ea7fbc` |
| YouTube Short 3 (3 things) | Sat 2027-01-09 7:30 AM (A) | `6b17739a8f7a00e624ea816e` |
| TikTok Short 3 | Sat 2027-01-09 9:30 PM (E) | `6b17739d2b7208a7613d420b` |

- **Hosting:** `<prefix>/ep005_{longform,short1,short2,short3}_poll.mp4` on R2. The SHA256 of each hosted file matches its master (`243f1dad3252…`, `01e473113a9b…`, `a84697b73687…`, `c87cf4196d57…`). Buffer reads 371.543 s, 41.433 s, 43.5 s and 44.533 s, matching the files.
- **Check-ins:** Jan 3 4:23 PM (long-form live, Studio steps); Jan 11 9:13 AM (all 8 published, metrics, delete ep005 files, cadence check).
- Long-form slot alternates with ep004 (6:30 PM) to 4 PM. Shorts slots rotate so each YouTube and TikTok slot meets new weekdays and Short positions.
- This is the last approved post through Jan 9 (owner: nothing scheduled past Jan 9; the weekly review decides what comes next).

## Files
| Item | File | Length | Loudness |
|---|---|---|---|
| Long-form (burned-in captions + poll end card) | `build/v1/longform_poll.mp4` | 6:11.5 | −14.0 LUFS |
| Short 1 (Doubting Thomas) | `build/v1/short1_poll.mp4` | 41.4 s | −14.1 LUFS |
| Short 2 (Help my unbelief) | `build/v1/short2_poll.mp4` | 43.5 s | −14.2 LUFS |
| Short 3 (3 things) | `build/v1/short3_poll.mp4` | 44.5 s | −14.3 LUFS |
| English subtitles (long-form) | `publish/ep005_longform.en.srt` | | |
| Poll thumbnail (choice 2) | `deliverables/thumbnails/v6/thumb_waiting.jpg` | | |

Review copies: `deliverables/review/videos/ep005_*_v1_review.mp4` (the long-form copy is 720p).

**Spend:** $18.53 (82 pictures $6.56, 57 five-second clips $11.97; 2 picture requests that failed locally before sending cost $0; includes the $1.40 mom fix below) of the $20.00 cap (`ai/ledger.json`).

## QC (v1, 2026-12-07)
- `ai/audit_motion.py` passes on all four videos: the first 10 s are animated clips only, and no still stays on screen over 5 s after that. Animation share: long-form 81%; Shorts 100%, 100% and 97% (a 1 s hold in g4).
- Every picture and clip was checked frame by frame. Pictures retaken before animation: p2 (a face at the frame edge), th2 (a Jesus-like figure in the background), u2 (a menorah), u3 (two figures of Jesus, then a face in profile; retaken twice), f1 (Jesus's face with a halo), r1 (a rainbow poster), r4 (a Sophie look-alike and "NOTICE" text), q3 (two Thomases); u4 was dropped (a second Thomas and a child). Free crops instead of retakes: u1 and y1 (white borders), w2 (a "CAFF" sign), w3 (menu text), x4 (a face at the right edge), and in the Shorts g3 (a text-like rug fringe) and g5 (a white blur). Clips trimmed before a flaw appeared: n7 and e6 (vapour), x1 (reused ep003 clip, a page smear), q3 (hands merging), g1 (string lights growing); k2 (walking) is never played backward. No paid clip retakes.
- Jesus is only seen from behind or at a distance. In u2, f2 and j3 (long-form) his head is turned away with only the edge of the beard and nose showing (lost profile, no eyes or features). In Short 2 the f2 callback enlarged that, so it is cropped to keep his head out of frame.
- Sophie (about 16) appears only in her bedroom alone, or in public/family settings with her mom or a group nearby (café with other customers, clinic waiting room with her mom, home with her mom, church youth group). No one-to-one private scene with an adult. Same look throughout (mustard hoodie, long black hair, from `thumb_doubt`). Her face is kept clear of on-screen text (Short 2 headline and send card moved/cropped for this).
- Final videos: 0 decode errors; the only frozen frames (freezedetect, -60 dB, 2 s) are the last ~3–4 s of the end card. Contact sheets reviewed (long-form every 4 s, Shorts every 2 s): title, search-bar typing, scripture cards, the doubt/unbelief panel, step headers, the doctor/988/helpline lines, captions and the end card all show correctly. Captions are hidden while a scripture card shows the same words (237 of 237 card words).
- Master SHA256 prefixes (after the mom fix): long-form `243f1dad3252`, Short 1 `01e473113a9b`, Short 2 `a84697b73687`, Short 3 `c87cf4196d57`.
- Narration matches the script (speech recognition 899/903 words; the 4 differences are recogniser spellings: "we'll"/"will", "receive"/"received", "two"/"2", "psalm-writer" split). Shorts 99–100%. `tools/scripture.py` verifies every on-screen quotation verbatim against the WEB.
- End card: 2 choices ("Completely alone?", "Still waiting on God?"); the voice line says "Pick one of these two and comment the number below" (long-form) and "Comment 1 or 2" (Shorts), confirmed by speech recognition (`tools/end_audio.py`).
- Mom fix (2026-12-08, owner rule: fix cheap flaws): in v1 Sophie's mom read as a teen or a sister. A new reference sheet (`ai/img/R_mom.png`: mid-forties, grey at the temples, smile lines, camel cardigan) and edits of the existing frames changed only her in w4, w5, r3, r4 and Short 3's g4; Sophie and everyone else are unchanged (the v1 pictures and clips are in git history; local copies in `ai/img/raw/*_oldmom.png`). r4's first edit changed the youth leader instead, so it was redone ($0.08). w4, w5, r4 and g4 were re-animated (r3 is a still). Every new frame checked: no extra people, no faces at the frame edge, no text. Cost $1.40 (7 pictures, 4 clips). Long-form and Short 3 rebuilt; Shorts 1 and 2 do not show her. Re-run after the rebuild: motion audit unchanged (long-form 81%, Shorts 100/100/97%, 0 violations), 0 decode errors, frozen frames only in the end card, long-form −14.0 LUFS (6:11.5), Short 3 −14.3 LUFS (44.5 s), scripture check and speech recognition (narration 99.6%, end-card lines 100%) pass; contact sheets re-checked.
- Helplines checked 2026-12-08: 988 (call/text, 988lifeline.org); Crisis Text Line HOME to 741741 (US) and CONNECT to 686868 (Canada) per crisistextline.org/international; Shout 85258 (UK); Childline UK 0800 1111; Samaritans 116 123; Kids Help Phone 1-800-668-6868; Childline Ireland 1800 66 66 66; Kids Helpline AU 1800 55 1800; Lifeline AU 13 11 14. Fixed: Canada was wrongly listed under 741741.

## Long-form
**Title:** Is Doubt a Sin? What the Bible Actually Says
A/B alternatives: "Is It a Sin to Doubt God?"; "\"Help My Unbelief\": What the Bible Says About Doubt"

**Description**
> It's two in the morning, and a sixteen-year-old types a question she would never ask out loud at church: what if none of it is true? And is it a sin to even ask? We look at Thomas, a desperate father who prayed "I believe. Help my unbelief!", John the Baptist's question from prison, a psalm for nights when God feels far away, what the Bible says doubt is and isn't, and three things to try when doubt shows up.
>
> 0:00 A question at 2 a.m.
> 0:23 Is doubt a sin?
> 0:36 Thomas: "Unless I see…"
> 0:52 Eight days later
> 1:30 "I believe. Help my unbelief!"
> 2:03 John the Baptist's question
> 2:39 "How long, LORD?"
> 2:57 Doubt and unbelief
> 3:45 3 things to try
> 3:51 1. Bring your doubts to God, honestly
> 4:05 2. Don't doubt alone
> 4:49 3. Keep looking, and keep showing up
> 5:10 What happened to Sophie
> 5:34 A dimly burning wick
>
> Scripture quotations are from the World English Bible (public domain). Mark 9:23: many modern translations read "'If you can'! All things are possible…", with Jesus echoing the father's words. Matthew 11:2–11: whether John asked for himself or for his disciples is debated (many early writers, e.g. John Chrysostom, held the disciples' view; many modern commentators read it as John's own question). The doubt/unbelief distinction: see e.g. the Catechism of the Catholic Church §2088; similar pastoral distinctions are common in Orthodox and Protestant teaching.
> Sophie is an illustrative character, not a real person.
>
> This channel is not a church or a pastor. If your doubts come with depression, hopelessness or thoughts of harming yourself, please talk to a doctor or counselor as well as a pastor or priest. If you're young, tell a parent or another adult you trust. If you're in crisis, call or text 988 (US) or contact your local emergency services.
> Helplines: US 988 Suicide & Crisis Lifeline: call or text 988, chat at 988lifeline.org · Crisis Text Line: text HOME to 741741 (US), CONNECT to 686868 (Canada); UK Shout: text SHOUT to 85258 · UK Childline 0800 1111 (under 19) · UK and Ireland Samaritans 116 123 · Canada Kids Help Phone 1-800-668-6868 or text 686868 · Ireland Childline 1800 66 66 66 · Australia Kids Helpline 1800 55 1800, Lifeline 13 11 14 · Elsewhere: your local emergency services.
>
> Scriptures referenced: John 20:19–31, Mark 9:14–27, Matthew 11:2–11 (Luke 7:18–28), Psalm 13, James 1:5–8, Galatians 6:1–2, Isaiah 42:1–4 (Matthew 12:17–21).
>
> Narration: synthetic voice. Illustrations and animation: AI-generated from our own prompts and edited by us. Music: original.

**Tags:** is doubt a sin, doubting god, doubting thomas, help my unbelief, mark 9 24, christian doubt, faith and doubt, psalm 13, john the baptist, bible study

**Pinned poll comment:**
> Which story should we tell next? Reply 1 or 2: 1 Completely alone?, 2 Still waiting on God? Or suggest a Bible topic you'd like us to cover next.

(Per the poll honesty rule, nothing in the video or comments says "you voted for this".)

## Short 1
**Title:** They Called Him "Doubting Thomas." Here's What Jesus Did #shorts
**Description:** "Unless I see…" (John 20:25). Eight days later Jesus came to Thomas: "Reach here your finger, and see my hands… Don't be unbelieving, but believing" (John 20:27). Thomas answered, "My Lord and my God!" (John 20:28). Is doubt a sin? Full video on the channel. If your doubts come with depression, hopelessness or thoughts of harming yourself, please talk to a doctor or counselor as well as a pastor or priest. If you're young, tell a parent or another adult you trust. If you're in crisis, call or text 988 (US) or contact your local emergency services. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** They called him "Doubting Thomas." Here's what Jesus did. #bible #jesus #thomas #faith #christiantiktok

## Short 2
**Title:** "I Believe. Help My Unbelief!" The Most Honest Prayer in the Bible? #shorts
(Alternative without a superlative: "'I Believe. Help My Unbelief!': A Prayer for Doubters")
**Description:** Mark 9:22–24. A desperate father's faith was mixed, and he said so out loud, and Jesus didn't send him away. Is doubt a sin? Full video on the channel. If your doubts come with depression, hopelessness or thoughts of harming yourself, please talk to a doctor or counselor as well as a pastor or priest. If you're young, tell a parent or another adult you trust. If you're in crisis, call or text 988 (US) or contact your local emergency services. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** "I believe. Help my unbelief!" Maybe the most honest prayer in the Bible. #bible #faith #doubt #prayer #christiantiktok

## Short 3
**Title:** 3 Things to Do When You Doubt Your Faith #shorts
**Description:** Bring it to God honestly (Mark 9:24), don't doubt alone, and keep looking: read a Gospel slowly, with your questions. Sophie is an illustrative character. If your doubts come with depression, hopelessness or thoughts of harming yourself, please talk to a doctor or counselor as well as a pastor or priest. If you're young, tell a parent or another adult you trust. If you're in crisis, call or text 988 (US) or contact your local emergency services. More helplines: Crisis Text Line (text HOME to 741741 US, CONNECT to 686868 Canada; Shout: text SHOUT to 85258 UK) · UK Childline 0800 1111 · Samaritans 116 123 · Kids Help Phone 1-800-668-6868 · Kids Helpline (AU) 1800 55 1800. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** 3 things to do when you doubt your faith. #bible #faith #doubt #christiantiktok

**Pinned comment (Shorts 1–3):** If your doubts come with depression, hopelessness or thoughts of harming yourself, please talk to a doctor or counselor as well as a pastor or priest. If you're young, tell a parent or another adult you trust. In a crisis, call or text 988 (US) or your local emergency number. You don't have to carry it alone.

All posts: YouTube category Education (27), not made for kids, AI-generated/altered content: Yes. TikTok AI-generated label on.

**Owner steps in YouTube Studio once the long-form is live:** pick the uploaded thumbnail `deliverables/thumbnails/v6/thumb_doubt.jpg` (Sophie, "Is doubt a sin?"; or an auto frame showing Sophie with her phone or Thomas kneeling, not a scripture card), pin the poll comment, upload the SRT, add tags, add the help paragraph and helplines after checking each number, and set each Short's related video to the long-form.

## Extra Shorts (approved and scheduled)
**Owner: "Approved" (2026-12-08)**, for these masters (after the true-peak fix) and dates. Scheduled in Buffer 2026-12-08 (America/Chicago). Hosted on R2 as `<prefix>/ep005_shortN_poll.mp4`; each hosted SHA256 matches its master and Buffer reads the matching duration. Pin the current poll comment (ep005's) on each when it goes live.

| Post | Platform | When | Master SHA256 | Buffer post ID |
|---|---|---|---|---|
| Short 4 (John the Baptist) | YouTube | Wed 2027-01-06 8:30 PM (D) | `132053ab3049…` | `6b1817a5c17a3df5f6a3ed69` |
| Short 4 | TikTok | Wed 2027-01-06 12:00 PM (B) | same | `6b1817b3fc0e75b73f14d2a3` |
| Short 5 (Sophie) | YouTube | Fri 2027-01-08 7:30 AM (A) | `a5ff378808b3…` | `6b1817bee5a89d35f5543576` |
| Short 5 | TikTok | Fri 2027-01-08 7:00 PM (D) | same | `6b1817c6b32ddca86f4c98a8` |

Made 2026-12-08 at $0: no new pictures, clips or voice. Each is re-cut from narration sentences and approved clips that already exist (`tools/recut_narration.py`, spec in `shortN.json`, shots in `ai/shots_short.py`), with the same captions, cards, music/mix and end card as Shorts 1–3. Not scheduled (owner: nothing past Jan 9 until the weekly review); the owner decides whether they post. The minor safeguards above hold in Short 5 (Sophie chest-up in her bedroom; the youth leader only with the group present; her mom at home).

### Short 4 (extra)
**Title:** Even John the Baptist Had a Question for Jesus #shorts
(Alternative: "John the Baptist's Question From Prison")
**Description:** From prison, John the Baptist sent his disciples to ask, "Are you he who comes, or should we look for another?" (Matthew 11:3). Whether he asked for himself or for his disciples is debated. Either way, Jesus didn't scold him: "the blind receive their sight, the lame walk" (11:5), and "among those who are born of women there has not arisen anyone greater than John the Baptizer" (11:11). Is doubt a sin? Full video on the channel. If your doubts come with depression, hopelessness or thoughts of harming yourself, please talk to a doctor or counselor as well as a pastor or priest. If you're young, tell a parent or another adult you trust. If you're in crisis, call or text 988 (US) or contact your local emergency services. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** Even John the Baptist had a question for Jesus. #bible #jesus #johnthebaptist #faith #doubt #christiantiktok

### Short 5 (extra)
**Title:** At 2 a.m. She Typed: "What If None of It Is True?" #shorts
(Alternative: "Is It a Sin to Even Ask?")
**Description:** Sophie (an illustrative character, 16) types the question she'd never ask out loud at church, then wonders if it's a sin to even ask. She told her youth leader, who'd had questions too, and later her mom. Now a few of them read John together, and most nights she prays, "I believe. Help my unbelief!" (Mark 9:24). Is doubt a sin? Full video on the channel. If your doubts come with depression, hopelessness or thoughts of harming yourself, please talk to a doctor or counselor as well as a pastor or priest. If you're young, tell a parent or another adult you trust. If you're in crisis, call or text 988 (US) or contact your local emergency services. More helplines: Crisis Text Line (text HOME to 741741 US, CONNECT to 686868 Canada; Shout: text SHOUT to 85258 UK) · UK Childline 0800 1111 · Samaritans 116 123 · Kids Help Phone 1-800-668-6868 · Kids Helpline (AU) 1800 55 1800. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** At 2 a.m. she typed: what if none of it is true? #bible #faith #doubt #christiantiktok

**Pinned comment (Shorts 4–5):** the same as Shorts 1–3.

### Extra Shorts QC (2026-12-08)
- Re-cut only: every spoken sentence is an existing narration sentence (stretched to the Shorts' 1.06 pace where it came from the long-form), and every shot is an existing clip or picture re-framed for 9:16.
- **End card:** the episode's own poll, the same as Shorts 1–3.
- Checked for each: contact sheet every 2 s viewed (`deliverables/review/ep005_shortN_v1_contact.png`), 0 decode errors, freezedetect (−60 dB, 2 s) only in the end card, faster-whisper ASR against the script, `ai/audit_motion.py` (animated clips only in the first 10 s, no still over 5 s after: 0 violations), all on-screen scripture verified by `tools/scripture.py` against the WEB. Jesus is only seen from behind or at a distance. Help lines are in each description.
- **Short 4:** 45.20 s, −14.2 LUFS, 1080×1920; master `build/v1/short4_poll.mp4` SHA256 `132053ab3049…`; review copy `deliverables/review/videos/ep005_short4_v1_review.mp4` (re-encoded at 2 Mbps) SHA256 `731034c0c951…`; animated 89% of the story; ASR 106/108 words (98.1%; "receive"/"received", "our"/"a"). Jesus is seen only from behind. The two disciples walking away are ep002's h1, mirrored (ep002 Short 1 also used h1, unmirrored).
- **Short 5:** 46.20 s, −14.1 LUFS (true peak −0.8 dBTP; Shorts 1 and 4 measure −0.8 and −0.9), 1080×1920; master `build/v1/short5_poll.mp4` SHA256 `a5ff378808b3…`; review copy `deliverables/review/videos/ep005_short5_v1_review.mp4` (re-encoded at 2 Mbps) SHA256 `97ee33cf61ab…`; animated 93% of the story; ASR 107/111 words (96.4%; "sixteen-year-old" written as digits, "we'll"/"will", "prays"/"praised", "our"/"a"; the audio is bit-identical to the earlier build). QC fix (2026-12-08): the hands-and-phone close-up (5.0–8.4 s) showed hands darker than Sophie's, a continuity slip; it is now a wider 9:16 framing of her own typing clip (p1, from 1.0 s): her face, her hands on the phone and the night window. The Mark 9:24 card sits on her hoodie so her face stays clear. Minor safeguards: Sophie is alone only in her own room; the youth leader appears with the group in the room; her mom hugs her at home.

**Extra Shorts true-peak fix (2026-12-08, $0, audio only):** the extra Short masters measured −0.8/−0.9 dBTP. Their audio was run through a gentle limiter (oversampled, ceiling about −1.9 dBTP) and re-encoded; the video stream is copied unchanged. Result: −14.1 to −14.2 LUFS, −1.9 dBTP, 0 decode errors. The SHAs above are the new masters and review copies. Approved and scheduled (see the table above).
