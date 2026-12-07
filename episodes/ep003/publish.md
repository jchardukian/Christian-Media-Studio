# ep003: publishing materials (DRAFT, awaiting the owner's "Approved")

Nothing is scheduled or uploaded yet. After the owner approves, the files go to R2 and the posts go into Buffer, as for ep002.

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
- Fixed in this episode: an overlay bug that kept lines such as the "doesn't have to mean" list hidden. The same bug affects ep002's scheduled long-form: the owner will be asked about it.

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
