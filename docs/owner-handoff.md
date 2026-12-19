# Owner handoff: ep001 launch checklist (updated 2026-12-05)

Nothing is uploaded, published or bought. Publishing waits for the owner's explicit **"Approved to publish"**. Spending needs its own separate yes.

## Decisions already made
- **Channel:** The Bible, Lived (@TheBibleLived), with its avatar and banner. TikTok is @thebiblelived.
- **Voice:** B2 (UK male). "Leah" is pronounced "Lee-uh" (fixed in v5).
- **Music:** the original score. At upload, answer **Yes** to YouTube's "altered or synthetic content" question.
- **Visuals:** Balanced AI-illustrated tier, $26 cap.
  - Movement is smooth and at normal speed.
  - Jesus is shown only from behind or at a distance.
  - The **5-second rule** applies: no still picture stays on screen for more than about 5 s.
- **Subtitles** (owner, 2026-12-05):
  - The long-form has burned-in captions in the same style as the Short (owner preferred it to a dark box): bold capitals, words light up as spoken, key words in gold. They are left out while a Scripture card shows the same words.
  - The Short keeps its word-by-word captions.
  - The full transcript is also in `episodes/ep001/publish/ep001_longform.en.srt`, for YouTube's closed captions.
- **Poll end card:** "You pick the next story", with 4 painted thumbnails. Claude picks the next episode in the default order (worry, unanswered prayer, loneliness, doubt) unless a clear vote comes in. See `docs/poll-pipeline.md`.
- **Spend:**
  - ep001 v6 production: $23.86 of the $26 cap (includes Shorts 2 and 3, $3.96 of the $4 approved).
  - Model test (separate): $1.72.
  - Channel total: **$25.58**.
  - The remaining cap is **not** permission to spend.

## The exact files (latest versions)
| Purpose | File | SHA256 (first 12) |
|---|---|---|
| Long-form, watch this | `deliverables/review/videos/ep001_longform_v6_review.mp4` (10:06, 93 MB review copy, 1.1 Mbps) | `4692d91dfc98` |
| Long-form **upload master** | `episodes/ep001/build/v6/longform_poll.mp4` (344 MB, CRF 18, not in git: over GitHub's 100 MB limit) | `b6cc26220c19` |
| Short (review copy = upload master) | `deliverables/review/videos/ep001_short_v6_review.mp4` (59.4 s, 1080×1920) | `1f9f1f0c84e6` |
| Short 2, "What Forgiveness Is NOT" (review copy = master) | `deliverables/review/videos/ep001_short2_v6_review.mp4` (44.0 s) | `a658709ee8a1` |
| Short 3, "What If They Never Apologize?" (review copy = master) | `deliverables/review/videos/ep001_short3_v6_review.mp4` (51.2 s) | `da0b572125de` |
| Long-form thumbnail | `deliverables/thumbnails/v6/thumb_ep001.jpg` | |
| Titles, descriptions, tags, poll comment | `episodes/ep001/publish.md` | |
| Closed-caption file (long-form) | `episodes/ep001/publish/ep001_longform.en.srt` | |

Full SHAs are in `deliverables/review/videos/README.md`. YouTube gets the full-quality master, never the review copy.

## 1. Watch at normal speed (about 12 min)
- [ ] There's no visual or audio glitch, and no strange artifacts (extra people, warped hands, borders).
- [ ] Something changes or moves about every 5 s, smoothly, without jarring cuts or zooms.
- [ ] Characters look consistent, and Jesus is only shown from behind or at a distance.
- [ ] Subtitles, captions and Scripture on screen are legible, correct and in sync with the voice.
- [ ] The first 30 s hook you.
- [ ] The Short's opening reads at a glance, and it has its debt math.

## 2. Reply to Claude
1. **Playback:** OK, or the issues you found (with times).
2. **Publish:** "Approved to publish", with the day and time for each. Suggested: long-form on a Wednesday or Sunday, and the Short a day before or after.

## 3. What happens after approval (the Buffer route)
Claude schedules both posts in Buffer (organization "My organization", America/Chicago time):
- **YouTube** (channel "The Bible Lived"):
  - The long-form as a regular video, with the `publish.md` metadata.
  - The Short as a YouTube Short.
- **TikTok** (@thebiblelived): the Short, with TikTok's **AI-generated content** label on.
- **Hosting:** Buffer needs a link to each video file. Claude hosts them temporarily and deletes them once Buffer has processed them.
- **Records:** the post IDs and times go in `episodes/ep001/publish.md`.

**Owner steps in the YouTube Studio app, once the long-form is live** (Buffer can't do these):
- [ ] Set the custom thumbnail `thumb_ep001.jpg`.
- [ ] Pin the poll comment from `publish.md`.
- [ ] Subtitles → Add language English → Upload file → "With timing" → `ep001_longform.en.srt`. This replaces YouTube's auto-captions, which can mishear names. Claude can send the file in chat.
- [ ] Set the Short's related video to the long-form.
- [ ] Check that "altered or synthetic content" is set to Yes. If Buffer didn't set it, change it in Studio.

## 4. After launch
- Measure first-week retention (average view duration and the 30 s drop-off), subscribers gained, and Short views versus swipe-away rate. Then decide the cadence.
- At ep001's pilot cost, about 5 packages a month fit in about $100. Six or seven need measured savings, from the asset library and cheaper picture-first motion.
- **Ep002 (worry)** starts only when the owner authorizes it.

## Status 2026-12-06: ep003 on hold
The owner said: "I don't have any more credits available so hold off on episode 3."

Posts already scheduled:
- ep001 long-form: Dec 6.
- ep001 Shorts: Dec 7, 9 and 11.
- ep002 long-form: Dec 13.
- ep002 Shorts: Dec 14 and 16.

Nothing is scheduled after Dec 16. No ep003 work or spending will happen until the owner says to resume. The leading topic is unanswered prayer (`docs/vidiq-research.md`).

These automated check-ins keep running:
- **Dec 6, 4:20 PM CT:** set the ep001 thumbnail.
- **Dec 12:** confirm the ep001 Shorts published, then delete the ep001 hosted files.
- **Dec 13, 4:20 PM:** set the ep002 thumbnail.
- **Dec 17:** confirm the ep002 posts published, then clean up the ep002 hosted files.
