# ep001: publishing materials

## Release (owner: "Approved", 2026-12-05; slots chosen: long-form Sun, Short Mon)
| Post | When (America/Chicago) | Buffer post ID | File |
|---|---|---|---|
| YouTube long-form, "How to Forgive Someone Who Never Said Sorry" (regularVideo, Education, not for kids, AI-generated Yes) | Sun 2026-12-06 4:00 PM | `6b1482e81c202fc1dc273481` | `build/v6/longform_upload.mp4` |
| YouTube Short, "A Debt That Would Take 164,000 Years to Repay #shorts" | Mon 2026-12-07 12:00 PM | `6b147fa9b4760ec00e18e0e6` | `build/v6/short_poll.mp4` |
| TikTok Short (AI-generated label on) | Mon 2026-12-07 7:00 PM | `6b147fab8f3fff7d728d6c0e` | same Short |

**Long-form file:** the master (344 MB) was over the hosting API's upload limit, so it was re-encoded at CRF 19 to 312 MB. SSIM against the master is 0.993, which is visually identical. SHA256 `d06a5cda15ed…`.

**Verified 2026-12-05 22:25 UTC (Buffer API, in response to the ChatGPT review):** all three posts have status `scheduled`, with these due times: long-form 2026-12-06 22:00 UTC (4:00 PM CST), YouTube Short 2026-12-07 18:00 UTC (12:00 PM), TikTok 2026-12-08 01:00 UTC (7:00 PM Dec 7). The metadata matches: regularVideo or short, category 27, not for kids, AI-generated true. Buffer reads the long-form as 606.467 s, matching the local file (h264 + AAC, burned-in captions). The hosted files' SHA256 match the local upload copies (`d06a5cda15ed`, `1f9f1f0c84e6`). The source files and the R2 bucket stay until each post shows as published.

**Hosting:** the files are in a dedicated Cloudflare R2 bucket, `bible-lived-publish`, under an unguessable prefix. Delete the bucket once all three posts show as published.

**Description change at release:** the credit line now reads "Illustrations and animation: AI-generated from our own prompts and edited by us. Music: original." (v6 uses AI illustrations.) Chapters were checked against the final timings, and "9:59 You pick the next story" was added.

**Owner steps in YouTube Studio once the long-form is live:**
- Set the thumbnail `deliverables/thumbnails/v6/thumb_ep001.jpg`.
- Pin the poll comment (below).
- Upload `publish/ep001_longform.en.srt` as English subtitles.
- Add the tags (Buffer can't set them).
- Set the Short's related video to the long-form.

## Long-form

**Recommended title (A/B candidates)**

1. How to Forgive Someone Who Never Said Sorry — *recommended (per round-3 review)*
1b. How to Forgive Someone Who Never Said Sorry (Jesus' Math Will Surprise You) — earlier recommendation, kept as an A/B alternative
2. What Jesus Said About Forgiving People Who Never Apologize
3. The Debt No One Could Pay: Jesus on Forgiveness (Matthew 18 Explained)

Rationale: pairs a high-felt-need "how to" (a category BibleFix performs well in) with a curiosity element (the parable's numbers). Avoids promise language ("God will heal you", "life-changing results").

**Thumbnail for v6 (painted, matches the video):** `deliverables/thumbnails/v6/thumb_ep001.jpg` ("STILL HURTING?"). The 2D options below were for v5 and are superseded.

**Viewer poll (v6 end card, "You pick the next story"):** 1 = worry, 2 = unanswered prayer, 3 = loneliness, 4 = doubt. Pin this comment:
> Which story should we tell next? Reply with a number: 1 Can't stop worrying, 2 God, are you there?, 3 Completely alone, 4 Is doubt a sin? Or tell us what you're facing, and it might become a future story.

**Thumbnail options, v5 2D (superseded)** (`deliverables/thumbnails/`)

| File | Concept | Pairs best with title |
|---|---|---|
| `thumb_A2_still_hurting.jpg` | Same composition as A, text "STILL HURTING?" so it doesn't repeat the title (**provisional pick per review**) | 1 |
| `thumb_A_never_said_sorry.jpg` | Emotional close-up: Anna, phone showing Leah's name, "NEVER SAID SORRY?" | 1 or 2 |
| `thumb_B_10000_vs_100.jpg` | Coin mountain vs small pouch, "10,000 vs 100" | 1 or 3 |
| `thumb_C_forgiven_first.jpg` | The unforgiving servant grabbing his fellow servant under the king's shadow, "HE WAS FORGIVEN FIRST" | 3 |

Suggested launch test: A vs B (YouTube "Test & Compare" once the channel exists).

**Description**

> Someone hurt you, and they never apologized. As a Christian, you've been told to forgive — but how do you forgive someone who never said sorry?
>
> In Matthew 18, Peter asks Jesus how many times he has to forgive. Jesus answers with a story about a servant who owed a king ten thousand talents — a debt so large it would take more than 160,000 years of wages to repay. In this video we walk through the parable, the history behind the numbers, what forgiveness is (and isn't), and four practical steps for releasing a debt that may never be repaid.
>
> 0:00 Someone who never said sorry
> 1:07 What unforgiveness feels like
> 1:35 The question Peter asked
> 2:15 The unpayable debt (the math)
> 3:12 Forgiven… then demanding
> 4:09 The point of the story
> 5:10 What forgiveness is not
> 5:46 "Vengeance belongs to me"
> 6:24 When they never apologize
> 7:46 Four handles to hold onto
> 9:07 Anna's story
>
> Scripture quotations are from the World English Bible (public domain).
> Anna and Leah are an illustrative story, not real people.
> This channel is not a church or a pastor. For guidance on your own situation, talk with a trusted pastor, priest, or counselor. If you are in an unsafe situation, forgiveness does not require you to stay there — please contact local emergency services or a domestic-abuse helpline.
>
> Scriptures referenced: Matthew 18:21–35, Matthew 20:2, Ephesians 4:32, Romans 12:17–19, Luke 23:34, Mark 11:25, Luke 17:3, 1 Peter 2:23, Matthew 5:44, Colossians 3:13.
>
> Narration: synthetic voice. Illustrations, animation and music: original.

*(Chapter timestamps must be regenerated from the final timings before upload — see `build/narration_timings.json`; the values above match the current 9:59 cut.)*

**Tags**: forgiveness, how to forgive, forgive someone who hurt you, bible forgiveness, matthew 18, parable of the unforgiving servant, seventy times seven, christian living, bible study, forgive without apology

**Disclosure settings** (per YouTube Help 14328491, "altered or synthetic content"): the video is animated and clearly unrealistic, so the *altered/synthetic* checkbox is **not** required by the published examples. We still disclose the synthetic narration in the description (above) as a trust measure. **Music:** the help page lists "AI generated music" as requiring disclosure. Our score is rule-based code, not a generative model, but to be safe either tick the box or swap in a library track (owner decision; see pilot report §9). Re-check the policy page at upload time.

**Category**: Education (or Nonprofits & Activism). **Audience**: not made for kids.

## Short

**Title**: A Debt That Would Take 164,000 Years to Repay #shorts
Alt (earlier): Jesus Hid a Math Problem in This Story #shorts
Alt: 10,000 Talents vs 100 Denarii — Jesus' Forgiveness Math

**Description**:
> A servant owed a king 10,000 talents — about 60 million days of wages. The king forgave all of it. Then that servant choked a man over 100 denarii. (Matthew 18:21–35, World English Bible.)
> Full video: How to Forgive Someone Who Never Said Sorry → [link to long-form once published]

**Related video link**: set the Short's "Related video" to the long-form.

## Source references (for the description / pinned comment)

| Claim in video | Source |
|---|---|
| All Scripture text | World English Bible, engwebp edition (eBible.org), public domain; local copy `data/bible/engwebp_vpl.txt` |
| Talent ≈ 6,000 denarii; talent is a unit of weight | Standard reference value (e.g. the ESV Study Bible / NIV Study Bible notes on Matt 18:24; any Bible dictionary entry "talent"). Stated in video as "roughly". |
| Denarius ≈ a day's wage for a laborer | Matthew 20:2 (cited on screen) |
| 10,000 talents ≈ 60,000,000 days ≈ 164,000 years | Arithmetic: 10,000 × 6,000 = 60,000,000; ÷ 365 = 164,384 |
| "Many modern translations read seventy-seven times" | NIV, NRSV, ESV read "seventy-seven"; KJV/WEB read "seventy times seven" |

## Shorts 2 and 3 (owner: "Approved", 2026-12-05; scheduled in Buffer)
| Post | When (America/Chicago) | Buffer post ID |
|---|---|---|
| YouTube Short 2, "What Forgiveness Is NOT #shorts" | Wed 2026-12-09 12:00 PM | `6b14bc958f3fff7d72aa690c` |
| TikTok Short 2 (AI label on) | Wed 2026-12-09 7:00 PM | `6b14bc986f7991d6c5fffb53` |
| YouTube Short 3, "What If They Never Apologize? #shorts" | Fri 2026-12-11 12:00 PM | `6b14bc9b6f7991d6c5fffbd8` |
| TikTok Short 3 (AI label on) | Fri 2026-12-11 7:00 PM | `6b14bc9e8f3fff7d72aa6a54` |

The files are hosted in the same R2 bucket as `ep001_short2.mp4` and `ep001_short3.mp4`, and their SHA256 matches the masters (`a658709ee8a1`, `da0b572125de`). Buffer reads them as 43.967 s and 51.233 s. Cleanup: the Dec 8 check-in now deletes only the long-form and Short 1 objects. A Dec 12 check-in deletes the bucket once all four posts show as published.

**Short 2:** `build/v6/short2_poll.mp4` (= `deliverables/review/videos/ep001_short2_v6_review.mp4`), 44.0 s
- Title: What Forgiveness Is NOT #shorts
- Alt: Forgiving Them Doesn't Mean Trusting Them Again #shorts
- Description:
  > Forgiveness isn't pretending it didn't hurt, saying it was okay, trusting them again, or forgetting. It's a decision about the debt. (Matthew 18:21–35, World English Bible.)
  > Full video: How to Forgive Someone Who Never Said Sorry → [link to the long-form]
  > If you are in an unsafe situation, forgiveness does not require you to stay there.

**Short 3:** `build/v6/short3_poll.mp4` (= `deliverables/review/videos/ep001_short3_v6_review.mp4`), 51.2 s
- Title: What If They Never Apologize? #shorts
- Alt: Jesus Forgave People Who Never Asked #shorts
- Description:
  > Jesus prayed "Father, forgive them" over people who never asked (Luke 23:34; some early manuscripts omit this verse). And in Mark 11:25 he says to forgive "if you have anything against anyone." Releasing the debt isn't the same as trusting them again. (World English Bible.)
  > Full video: How to Forgive Someone Who Never Said Sorry → [link to the long-form]

Both: YouTube Short, Education, not made for kids, AI-generated Yes; TikTok AI-generated label on. Set each Short's related video to the long-form.

## Live check 2026-12-06, 4:20 PM CT
- **Status:** the long-form published at 4:01 PM CT: https://www.youtube.com/watch?v=KuD5yJNbcB8 (Buffer status `sent`).
- **Thumbnail through vidIQ:** YouTube refused it (`youtube_custom_thumbnail_permission_denied`). The channel doesn't have custom thumbnails enabled yet. No vidIQ credits were charged; 40 remain. To fix it, the owner enables custom thumbnails under YouTube Studio > Settings > Channel > Feature eligibility (a phone verification). After that, the owner either uploads `thumb_ep001.jpg` in Studio or asks for a retry. The image is hosted at `<R2 prefix>/thumb_ep001.jpg`.
- **To check:** Buffer's post record now shows `isAiGenerated: false` and `notifySubscribers: false`, but the post was created with AI-generated set to Yes. The owner should check "Altered or synthetic content" under the video's Details in YouTube Studio and set it to Yes if it isn't.

## Check-in 2026-12-08 (scheduled)
- All three posts published: YouTube long-form `KuD5yJNbcB8` (Dec 6, 4:01 PM CT), YouTube Short `HByZ5RB3ZBQ` (Dec 7, 12:04 PM CT), TikTok Short `7716732093757279518` (Dec 7, 7:03 PM CT).
- Deleted from R2: `ep001_longform.mp4` and `ep001_short.mp4` (both now 404). Kept: `ep001_short2.mp4` and `ep001_short3.mp4` (Shorts 2–3 post Dec 9 and Dec 11), all ep002+ and verse files, and the bucket. The Dec 12 check-in removes the remaining ep001 files only; the bucket stays for later episodes.
- Buffer still shows the AI label off on both YouTube ep001 posts (long-form and Short); the TikTok post has it on. Owner step: set "Altered or synthetic content" to Yes in YouTube Studio for both.
- Owner Studio steps still open: thumbnail, pinned poll comment, `.srt` upload, tags, and the Short's related video set to the long-form.

## Check-in 2026-12-12 (scheduled)

All four Shorts 2–3 posts were sent. Metrics are from Buffer at about 01:00–05:00 UTC on Dec 12, so these are early numbers, especially for the TikTok copy of Short 3.

| Short | Platform | Posted (CT) | Link | Views | Likes | Comments | Avg watch | Eng. rate |
|---|---|---|---|---|---|---|---|---|
| 2 "What Forgiveness Is NOT" | YouTube | Dec 9, 12:07 PM | `RIdS4UV7-60` | 253 | 10 | 0 | — | 3.95% |
| 2 "What Forgiveness Is NOT" | TikTok | Dec 9, 7:04 PM | `7717474475947822349` | 74 | 5 | 0 | 6.0 s | 8.11% (1 share) |
| 3 "What If They Never Apologize?" | YouTube | Dec 11, 12:06 PM | `RaYiNqdVAC0` | 232 | 20 | 2 | — | 9.48% |
| 3 "What If They Never Apologize?" | TikTok | Dec 11, 7:05 PM | `7718216861082504461` | 52 | 1 | 0 | 6.0 s | 1.92% |

**Hosting.** Deleted from R2: `ep001_short2.mp4` and `ep001_short3.mp4`. Both deletes returned success, and no ep001 objects remain. The ep002 files, all other objects and the bucket are untouched.

**AI label.** Buffer shows the AI label off on both YouTube Shorts. Owner step: in YouTube Studio, set "Altered or synthetic content" to Yes for these Shorts and for the ep001 long-form.

**Related video.** Owner step: set each Short's related video to the long-form `KuD5yJNbcB8`.
