# ep004: publishing materials

**Status:** approved ("Yes for all", 2026-12-07) and scheduled in Buffer.

## Release (owner: "Yes for all", 2026-12-07; America/Chicago, posting-time test slots)
| Post | When | Buffer post ID |
|---|---|---|
| YouTube long-form (regularVideo, Education, not for kids, AI-generated) | Sat 2026-12-26 6:30 PM | `6b1711debd1ba5eea6f3b49f` |
| TikTok long-form (AI label on) | Sat 2026-12-26 12:00 PM (slot B) | `6b1711e1fc17b7cf80cbc3b4` |
| YouTube Short 1 (Peter) | Mon 2026-12-28 7:30 AM (A) | `6b1711e59a556b6460c2c1ec` |
| TikTok Short 1 | Mon 2026-12-28 9:30 PM (E) | `6b1711edbd1ba5eea6f3c58e` |
| YouTube Short 2 (Paul) | Wed 2026-12-30 5:30 PM (C) | `6b1711f19a556b6460c2d2f1` |
| TikTok Short 2 | Wed 2026-12-30 6:30 AM (A) | `6b1711f69b6489a2147d1973` |
| YouTube Short 3 (3 things) | Fri 2027-01-01 8:30 PM (D), holiday | `6b1712059a556b6460c2e31d` |
| TikTok Short 3 | Fri 2027-01-01 4:00 PM (C), holiday | `6b17120cfc17b7cf80cbec0d` |

- **Hosting:** `<prefix>/ep004_{longform,short1,short2,short3}_poll.mp4` on R2. SHA256 of each hosted file matches its master (`ea3440e19e3e…`, `6ccb2e9f7284…`, `41f5ba63276a…`, `eba818f6cd9f…`). Buffer reads 340.233 s, 39.968 s, 36.0 s and 42.867 s, matching the files.
- **Check-ins:** Dec 26 6:53 PM (long-form live, Studio steps); Jan 3 9:13 AM (all 8 published, metrics, delete ep004 files, cadence check).
- Dates follow the owner's every-other-day rule (no two empty days in a row); the posting-time slots stay as planned.

## Files
| Item | File | Length | Loudness |
|---|---|---|---|
| Long-form (burned-in captions + poll end card) | `build/v1/longform_poll.mp4` | 5:40.2 | −14.1 LUFS |
| Short 1 (Peter) | `build/v1/short1_poll.mp4` | 40.0 s | −14.2 LUFS |
| Short 2 (Paul) | `build/v1/short2_poll.mp4` | 36.0 s | −14.1 LUFS |
| Short 3 (3 things) | `build/v1/short3_poll.mp4` | 42.9 s | −14.2 LUFS |
| English subtitles (long-form) | `publish/ep004_longform.en.srt` | | |

Review copies: `deliverables/review/videos/ep004_*_v1_review.mp4` (the long-form copy is 720p).

## QC (v1, 2026-12-07)
- `ai/audit_motion.py` passes on all four videos: the first 10 s are animated clips only, and no still stays on screen over 5 s after that. Animation share: long-form 67%; Shorts 100%, 99% and 100%.
- Every image and clip was checked frame by frame. Four images were retaken before animation (m2 garbled fridge magnets, s6 a face at the edge of frame, x1 a stray figure, v6 three children instead of two) and three were cropped for white borders. Three clips were trimmed before a flaw appeared: n1 (a smoke-like breath puff in the car), j2 (breath vapour indoors; played forward and back twice) and q1 (a figure walks into the foreground). No paid clip retakes.
- Final videos: 0 decode errors; the only frozen frames are the last ~3 s of the end card. Full contact sheets reviewed (long-form every 4 s, Shorts every 2 s): title, scripture cards, the "not" list, step headers, helpline/danger lines, captions and the end card all show correctly. Speech recognition on the end-card audio confirms "these two" / "one or two". Master SHA256 prefixes: long-form `ea3440e19e3e`, Short 1 `6ccb2e9f7284`, Short 2 `41f5ba63276a`, Short 3 `eba818f6cd9f`.
- Narration matches the script. `tools/scripture.py` verifies all quotations verbatim against the WEB (engwebp).
- Jesus is only seen from behind or at a distance. Marcus's anger is never shown; the children are seen from behind or softly.
- End card: 2 choices ("Is doubt a sin?", "Completely alone?"), voice line says "these two" / "Comment 1 or 2" (`tools/end_audio.py`).
- Helplines checked 2026-12-07: SAMHSA 1-800-662-4357 (samhsa.gov), Childhelp 1-800-422-4453 (childhelp.org), NSPCC 0808 800 5000 (nspcc.org.uk; weekday hours), 988.

## Long-form
**Title:** What the Bible Says When You Keep Failing at the Same Thing
A/B alternatives: "Failing at the Same Sin Again? What the Bible Says"; "Same Failure, Again? Romans 7, Peter, and New Mercies"

**Description**
> It's the first of January. Marcus writes a promise on the fridge, and by the ninth he has broken it twice. If you keep failing at the same thing, the Bible has more to say than you might expect. We look at Paul's words in Romans 7, Peter's worst night and his breakfast on the shore, what failing again doesn't have to mean, and three things to try this year.
>
> 0:00 Same promise, same failure
> 0:27 What the Bible says
> 0:38 Paul: "What I hate, that I do"
> 1:14 Peter at the Last Supper
> 1:39 The courtyard
> 2:04 Breakfast on the shore
> 2:30 What failing again doesn't mean
> 2:57 Jesus isn't watching from far away
> 3:16 3 things to try this year
> 4:52 Marcus in February
> 5:10 New every morning
>
> Scripture quotations are from the World English Bible (public domain). Romans 8:1: the WEB continues "who don't walk according to the flesh…"; most modern translations, following older manuscripts, end the verse at "in Christ Jesus".
> Marcus is illustrative, not a real person. If anger at home has turned into hitting, threats or fear, please get help now. Forgiveness never means staying unsafe.
> This channel is not a church or a pastor. For an addiction, or anger that's hurting your family, please talk to a doctor or counselor as well as a pastor or priest. If anyone is in danger, contact local emergency services (US 911). US helplines: SAMHSA National Helpline 1-800-662-4357 (addiction, free, 24/7) · Childhelp 1-800-422-4453 (also for parents worried about their own anger) · 988 Suicide & Crisis Lifeline. UK: NSPCC 0808 800 5000. Elsewhere: findahelpline.com
>
> Scriptures referenced: Romans 7:15–25, Romans 8:1, Luke 22:32–34, 22:54–62, John 21:15–17, Hebrews 4:15–16, 1 John 1:9, 1 Corinthians 10:13, James 5:16, Lamentations 3:22–23.
>
> Narration: synthetic voice. Illustrations and animation: AI-generated from our own prompts and edited by us. Music: original.

**Tags:** keep failing, same sin again, romans 7, what i hate that i do, peter denied jesus, new every morning, lamentations 3, christian encouragement, bible study, breaking bad habits

**Pinned poll comment:**
> Which story should we tell next? Reply 1 or 2: 1 Is doubt a sin?, 2 Completely alone. Or suggest a Bible topic you'd like us to cover next.

## Short 1
**Title:** Peter Failed Jesus 3 Times. Here's What Jesus Did Next #shorts
**Description:** "I prayed for you, that your faith wouldn't fail" (Luke 22:32). Peter's worst night wasn't the end of his story (John 21:17). Full video on the channel. If you're struggling with an addiction, or anger that's hurting your family, please talk to a doctor or counselor as well as a pastor or priest. If anyone is in danger, contact local emergency services. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** Peter failed Jesus three times. Here's what Jesus did next. #bible #jesus #peter #faith #christiantiktok

## Short 2
**Title:** Paul Wrote: "What I Hate, That I Do" #shorts
**Description:** Romans 7:15, 7:25 and 8:1. Scholars debate whose experience Paul describes in Romans 7, but millions of Christians see themselves in it. If you're struggling with an addiction, or anger that's hurting your family, please talk to a doctor or counselor as well as a pastor or priest. If anyone is in danger, contact local emergency services. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** Paul wrote: "What I hate, that I do." #bible #romans7 #faith #christiantiktok

## Short 3
**Title:** 3 Things to Do When You Keep Failing at the Same Thing #shorts
**Description:** Confess it honestly (1 John 1:9), plan your way out, and don't fight it alone. For an addiction, get a doctor or counselor involved too. If anyone is in danger, contact local emergency services. US: SAMHSA 1-800-662-4357 · Childhelp 1-800-422-4453 · 988. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** 3 things to do when you keep failing at the same thing. #bible #faith #habits #christiantiktok

**Pinned comment (Shorts 1–3):** If you're struggling with an addiction, or anger that's hurting your family, please talk to a doctor or counselor as well as a pastor or priest. If anyone is in danger, contact your local emergency services. You don't have to fight it alone.

All posts: YouTube category Education (27), not made for kids, AI-generated/altered content: Yes. TikTok AI-generated label on.

**Owner steps in YouTube Studio once the long-form is live:** pick the auto thumbnail frame that shows the emotional problem best (for example Marcus at the fridge note or Peter weeping), not a scripture card, pin the poll comment, upload the SRT, add tags, and set each Short's related video to the long-form.

## Extra Shorts (approved and scheduled)
**Owner: "Approved" (2026-12-08)**, for these masters (after the true-peak fix) and dates. Scheduled in Buffer 2026-12-08 (America/Chicago). Hosted on R2 as `<prefix>/ep004_shortN_poll.mp4`; each hosted SHA256 matches its master and Buffer reads the matching duration. Pin the current poll comment (ep005's) on each when it goes live.

| Post | Platform | When | Master SHA256 | Buffer post ID |
|---|---|---|---|---|
| Short 4 (Marcus) | YouTube | Sat 2027-01-02 12:00 PM (B) | `07b7b27954f6…` | `6b1813f879d666e69a6d16ed` |
| Short 4 | TikTok | Sat 2027-01-02 6:30 AM (A) | same | `6b1814b1b21dd8adab7d2986` |

Made 2026-12-08 at $0: no new pictures, clips or voice. Re-cut from narration sentences and approved clips that already exist (`tools/recut_narration.py`, spec in `short4.json`, shots in `ai/shots_short.py`), with the same captions, cards, music/mix as Shorts 1–3 (end card: see below). Not scheduled; the owner decides whether it posts. Timely in early January (the story starts on January 1).

### Short 4 (extra)
**Title:** He Promised "No More Yelling." By January 9th, He'd Failed #shorts
(Alternative: "Already Broke Your New Year's Resolution? Read This")
**Description:** On January 1, Marcus (an illustrative character) wrote a promise on the fridge. By the ninth he had snapped at his kids twice. The next time, he went back that same night and said sorry, and added a second line to the note: start again tomorrow. "His mercies don't fail. They are new every morning" (Lamentations 3:22–23). Full video on the channel. If you're struggling with an addiction, or anger that's hurting your family, please talk to a doctor or counselor as well as a pastor or priest. If you live with someone whose anger makes you feel unsafe, forgiving them never means staying in harm's way. If anyone is in danger, contact local emergency services. US: Childhelp 1-800-422-4453 · 988. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** Failed your New Year's promise already? His mercies are new every morning. #bible #faith #newyear #lamentations #christiantiktok
**Pinned comment:** the same as Shorts 1–3.

### Extra Shorts QC (2026-12-08)
- Re-cut only: every spoken sentence is an existing narration sentence (stretched to the Shorts' 1.06 pace where it came from the long-form), and every shot is an existing clip or picture re-framed for 9:16.
- **End card:** this episode's own poll offers stories that have since been made, so the extras end on the current poll ("Completely alone?" / "Still waiting on God?", comment 1 or 2; the same poll as ep005), drawn over this episode's own end-card background. Pin the ep005 poll comment, not this episode's.
- Checked for each: contact sheet every 2 s viewed (`deliverables/review/ep004_shortN_v1_contact.png`), 0 decode errors, freezedetect (−60 dB, 2 s) only in the end card, faster-whisper ASR against the script, `ai/audit_motion.py` (animated clips only in the first 10 s, no still over 5 s after: 0 violations), all on-screen scripture verified by `tools/scripture.py` against the WEB. Jesus is only seen from behind or at a distance. Help lines are in each description.
- **Short 4:** 55.33 s (49.5 s story + end card), −14.1 LUFS, 1080×1920; master `build/v1/short4_poll.mp4` SHA256 `07b7b27954f6…`; review copy `deliverables/review/videos/ep004_short4_v1_review.mp4` (re-encoded at 2 Mbps) SHA256 `e7412e76f0df…`; animated 79% of the story; ASR 124/130 words (95.4%): "first"/"ninth" heard as 1st/9th, "ruin" as "ruins"; "start again tomorrow" was skipped by the whole-file pass but is heard clearly when 28–31 s is checked alone. Shot e5 (Marcus steps out into the sunrise) plays only 1.3–3.2 s, framed right, then holds: after that he walks out of the 9:16 frame. The friend line (b19.2) was dropped to keep the story under 50 s. Over the 50 s target by about 5 s with the end card. Marcus apologises to his children together (two children on the bed), as in the long-form.

**Extra Shorts true-peak fix (2026-12-08, $0, audio only):** the extra Short masters measured −0.8/−0.9 dBTP. Their audio was run through a gentle limiter (oversampled, ceiling about −1.9 dBTP) and re-encoded; the video stream is copied unchanged. Result: −14.1 to −14.2 LUFS, −1.9 dBTP, 0 decode errors. The SHAs above are the new masters and review copies. Approved and scheduled (see the table above).

### 2026-12-27 00:53Z check (scheduled task)
- **TikTok long-form copy** `6b1711e1fc17b7cf80cbc3b4`: sent Dec 26 18:09Z (12:09 PM CT), https://tiktok.com/@thebiblelived/video/7723676075984702734. Buffer metrics show 0 so far.
- **YouTube long-form** `6b1711debd1ba5eea6f3b49f`: still scheduled. It was moved earlier and is now due **7 PM CT, Dec 26 (01:00Z)**, not the 6:30 PM in the task. Title: "3 Things to Try When You Keep Failing at the Same Thing". It will be checked again after it posts.
- **Shorts:** all 6 are still scheduled. Some were moved earlier, so these are the current times:

| Platform | Post | Due |
|---|---|---|
| YouTube | `…c1ec` | Dec 28 10 AM CT |
| YouTube | `…d2f1` | Jan 2 6:30 PM CT |
| YouTube | `…e31d` | Jan 1 8:30 PM CT |
| TikTok | `…c58e` | Dec 28 9:30 PM CT |
| TikTok | `…1973` | Jan 2 7:30 PM CT |
| TikTok | `…ec0d` | Jan 1 4 PM CT |
- **YouTube long-form sent** at 01:04Z Dec 27 (7:04 PM CT Dec 26): https://www.youtube.com/watch?v=olL3zdcfkkk. The owner has been sent the Studio steps.

## 2026-12-29: Peter Short re-upload
- Original (https://www.youtube.com/shorts/4ggSfeRu1U8, sent Dec 28 10 AM CT) had 0 views at 8 h; owner found no restrictions and said "re-upload it".
- Re-encoded (libx264 crf 17, audio copied) so the file hash differs: ep004_short1_reup_908c20cb.mp4 (R2 SHA256 verified).
- Buffer YouTube post 6b32fad4f01cea63a0bd68f3, Dec 31 10 AM CT (16:00Z), same title, isAiGenerated now true (the original was false), notifySubscribers true, hashtags added.
- The original video is left up; the owner can set it to private or delete it in Studio once the re-upload is live.
