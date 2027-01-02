# ep003: publishing materials

## Release (owner: "Approved", 2026-12-07; dates moved 2026-12-07, owner: "Yes for all", to keep posting every other day)
| Post | When (America/Chicago) | Buffer post ID | File |
|---|---|---|---|
| YouTube long-form "What the Bible Says About Unanswered Prayer" (regularVideo, Education, not for kids, AI-generated) | **Fri 2026-12-18 4:00 PM** | `6b16d106d4e0b52ed9974833` | `build/v1/longform_poll.mp4` |
| TikTok long-form (AI label on; added 2026-12-07) | **Fri 2026-12-18 7:00 PM** | `6b1711d7ba6b7cd97f678692` | same |
| YouTube Short 1 "Even Jesus Asked God to Take It Away #shorts" | **Sun 2026-12-20 12:00 PM** | `6b16d11347b9bc0d1dd322ed` | `build/v1/short1_poll.mp4` |
| TikTok Short 1 (AI label on) | **Sun 2026-12-20 7:00 PM** | `6b16d145d4e0b52ed9977f30` | same |
| YouTube Short 2 "A Prayer for When God Feels Silent #shorts" | **Tue 2026-12-22 12:00 PM** | `6b16d13b61e966098b09f8b8` | `build/v1/short2_poll.mp4` |
| TikTok Short 2 (AI label on) | **Tue 2026-12-22 7:00 PM** | `6b16d14b35ee36147d1af448` | same |
| YouTube Short 3 "3 Things to Do When God Seems Silent #shorts" | **Thu 2026-12-24 12:00 PM** | `6b16d13fd4e0b52ed9977b98` | `build/v1/short3_poll.mp4` |
| TikTok Short 3 (AI label on) | **Thu 2026-12-24 7:00 PM** | `6b16d14f1aabade460dad89c` | same |

- **Buffer:** all seven posts are `scheduled`. Buffer reads the lengths as 348.867 s, 37.2 s, 31.033 s and 30.733 s, which match the files.
- **Hosting:** the files are in R2 at `bible-lived-publish/<prefix>/ep003_*`. Each hosted file's SHA256 matches its master (`717c7ddf…`, `10384338…`, `b6cddac7…`, `2706cb8b…`).
- **Dec 20 check-in, 4:23 PM CT:** verifies the long-form went live and reminds the owner of the Studio steps.
- **Dec 28 check-in, 9:13 AM CT:** verifies all 7 posts, records free analytics, and deletes the ep003 files from R2.

## Proposed schedule (America/Chicago)
The Shorts end with "the full video is on our channel", so the long-form goes first.

| Post | When |
|---|---|
| YouTube long-form | Sun Dec 20, 4:00 PM |
| YouTube Short 1 (Gethsemane) | Mon Dec 21, 12:00 PM; TikTok 7:00 PM |
| YouTube Short 2 (Psalm 13) | Wed Dec 23, 12:00 PM; TikTok 7:00 PM |
| YouTube Short 3 (3 things) | Sat Dec 26, 12:00 PM; TikTok 7:00 PM |

Alternative: start the Shorts on Fri Dec 18 to fill the gap after ep002's last Short (Dec 16). The CTA would then point at a video that isn't up yet for 2 days.

## Files
| Item | File | Length | Loudness |
|---|---|---|---|
| Long-form (burned-in captions + poll end card) | `build/v1/longform_poll.mp4` | 5:48.9 | −14.1 LUFS |
| Short 1 (Gethsemane) | `build/v1/short1_poll.mp4` | 37.2 s | −14.2 LUFS |
| Short 2 (Psalm 13) | `build/v1/short2_poll.mp4` | 31.0 s | −14.2 LUFS |
| Short 3 (3 things) | `build/v1/short3_poll.mp4` | 30.7 s | −14.2 LUFS |
| English subtitles (long-form) | `publish/ep003_longform.en.srt` | | |

Review copies: `deliverables/review/videos/ep003_*_v1_review.mp4` (the long-form copy is 720p, to stay under GitHub's file limit).

## QC (v1, 2026-12-07)
- `ai/audit_motion.py` passes on all four videos. The first 10 s are animated clips only, and no still stays on screen over 5 s after that. Animation share: long-form 69%; Shorts 100%.
- Every clip was checked frame by frame. 3 were trimmed before a flaw appeared: d6 (breath vapour on the glass), m1 (a smoke-like puff) and w3 (the widow walks out of frame). There were no paid retakes after the clips were made.
- Final videos: 0 decode errors. The only frozen frames are the last 3 s of the end card.
- Full contact sheets were reviewed: cards, captions, step titles, the crisis line and the end card all show correctly. Jesus is only seen from behind or at a distance.
- Narration matches the script (ASR 98.9% on the long-form, 100% on the Shorts). `tools/scripture.py` verifies 33 scripture quotation instances verbatim against the WEB (engwebp). The long-form has 26: 16 spoken plus 10 on-screen cards. The Shorts have 2, 4 and 1. Together they cover 12 unique verse references.
- Overlay text: the `line()` bug fix is in, and multi-line text sits on a darker backing so it reads over bright scenes (re-rendered 2026-12-07). ep002 was corrected the same way.

## Long-form
**Title:** What the Bible Says About Unanswered Prayer
A/B alternatives: "When God Is Silent: What the Bible Says About Unanswered Prayer"; "Is God Even Listening? Unanswered Prayer in the Bible"

**Description**
> Every night for six months, Elena has prayed the same prayer, and heard nothing back. If you've prayed a prayer like hers, the Bible has more to say about unanswered prayer than you might expect. We look at Psalm 13, Jesus in Gethsemane, Paul's thorn in the flesh, what Jesus said about asking, and three things to try while you wait.
>
> 0:00 Every night, the same prayer
> 0:29 You're in good company
> 0:38 Psalm 13: "How long, LORD?"
> 1:13 Jesus in Gethsemane
> 1:59 Paul's thorn in the flesh
> 2:21 What these stories tell us
> 2:37 What unanswered prayer doesn't have to mean
> 2:56 "Ask, and it will be given you"
> 3:32 The widow who kept coming back
> 3:48 When you don't have words
> 4:03 3 things to try while you wait
> 5:03 Elena's story
> 5:27 One more time
>
> Scripture quotations are from the World English Bible (public domain).
> Elena and Daniel are illustrative, not real people. If you're estranged from family for your own safety, nothing here asks you to put yourself at risk.
> This channel is not a church or a pastor. If the silence has turned into hopelessness, please talk to a doctor or licensed counselor, alongside a pastor or priest. If you are in crisis, call or text 988 (US) or contact local emergency services. Other helplines: Canada 9-8-8 · UK & Ireland Samaritans 116 123 · Australia Lifeline 13 11 14 · elsewhere: findahelpline.com
>
> Scriptures referenced: Psalm 13:1–5, Mark 14:33–36, 2 Corinthians 12:7–9, Matthew 7:7–11, Luke 18:1–8, Romans 8:26.
>
> Narration: synthetic voice. Illustrations and animation: AI-generated from our own prompts and edited by us. Music: original.

**Tags:** unanswered prayer, why doesn't god answer prayer, god is silent, psalm 13, how long lord, gethsemane, thorn in the flesh, persistent widow, christian encouragement, bible study

**Pinned poll comment:**
> Which story should we tell next? Reply with a number: 1 Same habit again?, 2 Completely alone, 3 Is doubt a sin? Or tell us what you're praying about, and it might become a future story.

## Short 1
**Title:** Even Jesus Asked God to Take It Away #shorts
**Description:** The night before the cross, Jesus prayed, "Please remove this cup from me" (Mark 14:36). Full video on unanswered prayer on the channel. If you're in crisis: call or text 988 (US) or contact local emergency services; please also talk to a doctor or licensed counselor, alongside a pastor or priest. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** Even Jesus asked God to take it away. #bible #jesus #prayer #unansweredprayer #faith #christiantiktok

## Short 2
**Title:** A Prayer for When God Feels Silent #shorts
**Description:** "How long, LORD? Will you forget me forever?" (Psalm 13:1). Telling God he feels far away isn't a lack of faith. If you're in crisis: call or text 988 (US) or contact local emergency services; please also talk to a doctor or licensed counselor, alongside a pastor or priest. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** A prayer from the Bible for when God feels silent. #bible #psalms #prayer #faith #christiantiktok

## Short 3
**Title:** 3 Things to Do When God Seems Silent #shorts
**Description:** Pray honestly (Psalm 13), keep a record, and don't wait alone. If the silence has turned into hopelessness, talk to a doctor or licensed counselor too, alongside a pastor or priest. If you're in crisis: call or text 988 (US) or contact local emergency services. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** 3 things to do when God seems silent. #bible #prayer #faith #unansweredprayer #christiantiktok
**Pinned comment (Shorts 1–3):** If you're in crisis, please call or text 988 (US) or contact your local emergency services. You don't have to carry this alone.

All posts: YouTube category Education (27), not made for kids, AI-generated/altered content: Yes. TikTok AI-generated label on.

**Owner steps in YouTube Studio once the long-form is live:** pick the best auto thumbnail frame (custom thumbnails are still blocked), pin the poll comment, upload the SRT, add tags, and set each Short's related video to the long-form.

## 2026-12-07: end-card voice line corrected (owner rule: fix cheap flaws, even in scheduled videos)
- **Flaw:** the end card shows 3 next-story choices, but the voice line (carried over from ep001/ep002, which had 4) said "Pick one of these **four**" (long-form) and "Comment 1, 2, 3 **or 4**" (Shorts).
- **Fix:** a new voice line from `tools/end_audio.py` (local Kokoro, $0): "…Pick one of these three…" and "Comment 1, 2 or 3." All 4 videos were rebuilt with `ai/finish.sh`. Durations and loudness are unchanged: 348.867 s at −14.1 LUFS; Shorts 37.2, 31.033 and 30.733 s at −14.2 to −14.3 LUFS. 0 decode errors. Speech recognition on the last 8 s of each video confirms "three" / "one, two, or three".
- **Hosting:** `<prefix>/ep003_{longform,short1,short2,short3}_poll_v2.mp4`. SHA256 matches each master: `9586a925c3e9…`, `7a73af0e6919…`, `76f2b065fdc4…`, `6217c31deb9b…`.
- **Buffer:** all 7 posts were switched to the v2 files. They are still `scheduled` at the same times with the same text, and Buffer reads the same durations.
- **Corrected ID:** the long-form Buffer post ID in the table above had a typo (`…9977833`); the real ID is `6b16d106d4e0b52ed9974833`. Both scheduled check-ins (Dec 20, Dec 28) were updated to the right ID. The Dec 28 cleanup removes both the original and the v2 files.
- The old files stay hosted until the Dec 28 cleanup. Nothing points to them any more.

## 2026-12-07: release moved earlier (owner cadence rule)
Owner: never two days in a row without a post ("either every day or every other day"); approved the new calendar with "Yes for all". All 7 posts were moved 2 days earlier (Shorts every other day from Dec 20), and the long-form was also added to TikTok (Dec 18, 7 PM). Times are unchanged. The Dec 18 live check (4:23 PM) and the cleanup check (now Dec 27, 9:13 AM) were updated to the new dates and the 8th post.

## Extra Shorts (approved and scheduled)
**Owner: "Approved" (2026-12-08)**, for these masters (after the true-peak fix) and dates. Scheduled in Buffer 2026-12-08 (America/Chicago). Hosted on R2 as `<prefix>/ep003_shortN_poll.mp4`; each hosted SHA256 matches its master and Buffer reads the matching duration. Pin the current poll comment (ep005's) on each when it goes live.

| Post | Platform | When | Master SHA256 | Buffer post ID |
|---|---|---|---|---|
| Short 4 (Elena) | YouTube | Wed 2026-12-23 5:30 PM (C) | `ac9d8fabba7d…` | `6b1813a679d666e69a6cf1cc` |
| Short 4 | TikTok | Wed 2026-12-23 4:00 PM (C) | same | `6b1813e5b560f0d30db82feb` |

Made 2026-12-08 at $0: no new pictures, clips or voice. Re-cut from narration sentences and approved clips that already exist (`tools/recut_narration.py`, spec in `short4.json`, shots in `ai/shots_short.py`), with the same captions, cards, music/mix as Shorts 1–3 (end card: see below). Not scheduled; the owner decides whether it posts.

### Short 4 (extra)
**Title:** She Prayed the Same Prayer Every Night for 6 Months #shorts
(Alternative: "When Your Prayer Feels Unanswered, Try This Psalm")
**Description:** Every night, Elena (an illustrative character) prays for her son, and checks her phone one more time. One night she prays the psalm instead: "How long, LORD?" and "I trust in your loving kindness" (Psalm 13:1, 13:5). Her phone is still quiet, but she isn't praying alone anymore. Full video on unanswered prayer on the channel. If you're in crisis: call or text 988 (US) or contact local emergency services; please also talk to a doctor or licensed counselor, alongside a pastor or priest. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** The same prayer, every night, for six months. Then she prayed the psalm. #bible #prayer #psalms #unansweredprayer #faith #christiantiktok
**Pinned comment:** the same as Shorts 1–3.

### Extra Shorts QC (2026-12-08)
- Re-cut only: every spoken sentence is an existing narration sentence (stretched to the Shorts' 1.06 pace where it came from the long-form), and every shot is an existing clip or picture re-framed for 9:16.
- **End card:** this episode's own poll offers stories that have since been made, so the extras end on the current poll ("Completely alone?" / "Still waiting on God?", comment 1 or 2; the same poll as ep005), drawn over this episode's own end-card background. Pin the ep005 poll comment, not this episode's.
- Checked for each: contact sheet every 2 s viewed (`deliverables/review/ep003_shortN_v1_contact.png`), 0 decode errors, freezedetect (−60 dB, 2 s) only in the end card, faster-whisper ASR against the script, `ai/audit_motion.py` (animated clips only in the first 10 s, no still over 5 s after: 0 violations), all on-screen scripture verified by `tools/scripture.py` against the WEB. Jesus is only seen from behind or at a distance. Help lines are in each description.
- **Short 4:** 54.80 s (49.0 s story + end card), −14.1 LUFS, 1080×1920; master `build/v1/short4_poll.mp4` SHA256 `ac9d8fabba7d…`; review copy `deliverables/review/videos/ep003_short4_v1_review.mp4` (re-encoded at 2 Mbps) SHA256 `0788b0161479…`; animated 78% of the story; ASR 124/126 words (98.4%; "Elena" heard as "Alina" twice, the voice says it correctly). Shot r3 (Elena's face, Psalm 13:5 card) starts at 1.8 s to skip an indoor breath puff. Uses x8 and r5, which Short 3 also re-framed (different crops and lines). Over the 50 s target by about 5 s with the end card.

**Extra Shorts true-peak fix (2026-12-08, $0, audio only):** the extra Short masters measured −0.8/−0.9 dBTP. Their audio was run through a gentle limiter (oversampled, ceiling about −1.9 dBTP) and re-encoded; the video stream is copied unchanged. Result: −14.1 to −14.2 LUFS, −1.9 dBTP, 0 decode errors. The SHAs above are the new masters and review copies. Approved and scheduled (see the table above).

## Publish check (2026-12-18, scheduled routine)

- **YouTube long-form PUBLISHED:** Buffer 6b16d106d4e0b52ed9974833 sent 2026-12-18 22:03:56 UTC → https://www.youtube.com/watch?v=iAZN4azCpwk ("3 Things to Do When God Doesn't Answer Your Prayer"). No error.
- **Flag:** this post went out with `isAiGenerated: false` (and notifySubscribers false). The description discloses AI illustrations, but the owner should set Studio → Content → video → "Altered or synthetic content" = Yes (same fix as ep002).
- Still scheduled (verified): TikTok long-form 6b1711d7ba6b7cd97f678692 (Dec 19 01:00 UTC = Dec 18 7 PM CT); YT Shorts 6b16d11347b9bc0d1dd322ed (Dec 20), 6b16d13b61e966098b09f8b8 (Dec 22), 6b16d13fd4e0b52ed9977b98 (Dec 24); TikTok 6b16d145d4e0b52ed9977f30 (Dec 20 7 PM CT), 6b16d14b35ee36147d1af448 (Dec 22), 6b16d14f1aabade460dad89c (Dec 24).
- Owner Studio steps pending: AI label → Yes; pick best auto thumbnail; pin the poll comment; upload publish/ep003_longform.en.srt; add tags; later set each ep003 Short's Related video to iAZN4azCpwk.

### 2026-12-27 15:13Z post check (scheduled task)
**6 sent, 4 still scheduled** (moved later, to Jan 7–10), so **no R2 files were deleted**. The scheduled posts still need their files, and every R2 deletion also needs fresh owner approval.

| Post | Platform | Status | Time (UTC) | Views | Reactions | Avg watch |
|---|---|---|---|---|---|---|
| `…974833` long-form | YouTube | sent | Dec 18 22:03 | 4 | 1 | |
| `…678692` long-form | TikTok | sent | Dec 19 01:05 | 66 | 2 | 7.3 s |
| `…977b98` Short (God Seems Silent) | YouTube | sent | Dec 24 16:06 | 486 | 46 | |
| `…dad89c` Short | TikTok | sent | Dec 25 01:04 | 27 | 0 | 2.5 s |
| `…6cf1cc` Short 4 (Elena) | YouTube | sent | Dec 24 01:04 | 225 | 16 | |
| `…b82feb` Short 4 | TikTok | sent | Dec 23 22:04 | 70 | 3 | 3.7 s |
| `…d322ed` Short | YouTube | scheduled | Jan 10 00:30 | | | |
| `…09f8b8` Short | YouTube | scheduled | Jan 8 00:30 | | | |
| `…977f30` Short | TikTok | scheduled | Jan 9 18:00 | | | |
| `…1af448` Short | TikTok | scheduled | Jan 7 22:00 | | | |

There are 9 `ep003_*` objects on R2 (590 MB). Once every post has gone out, they can be deleted on the owner's approval.
