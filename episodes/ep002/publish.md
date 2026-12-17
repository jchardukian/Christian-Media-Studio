# ep002: publishing materials

## Release (owner: "Approved all", 2026-12-06)
| Post | When (America/Chicago) | Buffer post ID | File |
|---|---|---|---|
| YouTube long-form "What Jesus Said About Worrying About Tomorrow" (regularVideo, Education, not for kids, AI-generated) | Sun 2026-12-13 4:00 PM | `6b159d3453f3e69d92d51d22` | `build/v1/longform_poll.mp4` |
| YouTube Short 1 "You Lose a Month a Year to Worry #shorts" | Mon 2026-12-14 12:00 PM | `6b159d42d2f760b7338c42e6` | `build/v1/short1_poll.mp4` |
| TikTok Short 1 (AI label on) | Mon 2026-12-14 7:00 PM | `6b159d471c3199c0f2b780c1` | same |
| YouTube Short 2 "3 Things to Do When Worry Wakes You at 3 a.m. #shorts" | Wed 2026-12-16 5:30 PM (moved from 12:00 PM on 2026-12-11 to avoid clashing with the race002 Short; owner: "Whatever you think is best") | `6b159d490b3f568c37c48894` | `build/v1/short2_poll.mp4` |
| TikTok Short 2 (AI label on) | Wed 2026-12-16 7:00 PM | `6b159d4d53f3e69d92d52fe1` | same |

All five posts are `scheduled` in Buffer. Buffer reads the lengths as 361.833 s, 36.9 s and 45.2 s, which match the files. The files are hosted in R2 at `bible-lived-publish/<prefix>/ep002_*`. Each hosted file's SHA256 matches its master (`75b32ab5…`, `161b1c3b…`, `32732011…`).

The Dec 12 check-in now deletes only the ep001 files. A new check-in on Dec 17 at 9:07 AM CT will verify the ep002 posts and then remove the ep002 files.

**Owner steps in YouTube Studio once the long-form is live (Dec 13):**
- Thumbnail: custom thumbnails are blocked (the channel can't be phone-verified), so in the Studio app pick the best of YouTube's 3 auto frames (ideally Maya's close-up).
- Pin the poll comment below.
- Upload `publish/ep002_longform.en.srt` as English subtitles.
- Add the tags.
- Set each Short's related video to the long-form.

Buffer can't set a custom thumbnail or tags. vidIQ is connected, but YouTube refused its thumbnail upload (`youtube_custom_thumbnail_permission_denied`) because custom thumbnails aren't enabled on the channel.

2026-12-07: Buffer's thumbnail frame on the long-form post `6b159d3453f3e69d92d51d22` is set to 7.5 s (`thumbnailOffset: 7500`): Maya's worried close-up at 3 a.m., with no caption on screen. The schedule is unchanged (Dec 13, 4 PM CT). Buffer documents this frame setting for Instagram, TikTok and Pinterest only, so YouTube will probably still pick its own frames. Check after Dec 13.


## Files
| Item | File | Length | Loudness |
|---|---|---|---|
| Long-form (burned-in captions + poll end card) | `build/v1/longform_poll.mp4` | 6:01.8 | −14.2 LUFS |
| Short 1 | `build/v1/short1_poll.mp4` | 36.9 s | −14.1 LUFS |
| Short 2 | `build/v1/short2_poll.mp4` | 45.2 s | −14.6 LUFS |
| English subtitles (long-form) | `publish/ep002_longform.en.srt` | | |
| Thumbnail | `deliverables/thumbnails/v6/thumb_worry.jpg` ("CAN'T STOP WORRYING?") | | |

QC (v2, after the owner's 2026-12-06 hook rule): `ai/audit_motion.py` passes on all three: the first 10 s are real animation, there is no still stretch over 5 s after that, and 69–75% of each video is real animation. Every clip was checked frame by frame and 9 were trimmed before a flaw appeared (see `docs/hook-rule-audit-ep002.md`). Each video opens with a sound cue at 0:00. There are 0 decode errors, and the only frozen frames are the last 3–4 s of the end card; Jesus is only ever seen from behind or at a distance; 21 scripture quotations verified against the WEB.

## Proposed schedule (America/Chicago)
| Post | When |
|---|---|
| YouTube long-form | Sun Dec 13, 4:00 PM |
| YouTube Short 1 | Mon Dec 14, 12:00 PM; TikTok 7:00 PM |
| YouTube Short 2 | Wed Dec 16, 12:00 PM; TikTok 7:00 PM |

## Long-form
**Title:** What Jesus Said About Worrying About Tomorrow
A/B alternatives: "Can't Stop Worrying? What Jesus Actually Said (Matthew 6)"; "3 a.m. Worry: What Jesus Said About Tomorrow"

**Description**
> It's 3 a.m. and your mind won't stop running through tomorrow. In Matthew 6, Jesus speaks directly to worry: the birds, the lilies, and a question about adding a single moment to your life. In this video we walk through what Jesus is saying (and what he is not saying), what Paul wrote from prison, and three simple handles for the next time worry wakes you up.
>
> 0:00 3 a.m. and wide awake
> 0:30 Jesus spoke about this directly
> 0:37 Why worry feels like responsibility
> 0:51 The Sermon on the Mount
> 1:19 Look at the birds
> 1:48 Consider the lilies
> 2:03 Can worry add a single hour?
> 2:28 What Jesus is NOT saying
> 3:07 Your Father knows what you need
> 3:34 Don't worry about tomorrow
> 3:58 Paul, writing from prison
> 4:32 3 handles for 3 a.m.
> 5:16 Maya's story
> 5:41 One day at a time
> 5:54 You pick the next story
>
> Scripture quotations are from the World English Bible (public domain).
> Maya is an illustrative story, not a real person.
> This channel is not a church or a pastor. Worry that won't let up can be anxiety, which is real and treatable: please talk to a doctor or licensed counselor, and a pastor or priest. If you are in crisis, call or text 988 (US) or contact local emergency services.
>
> Scriptures referenced: Matthew 6:25–34, Philippians 4:6–7, 1 Peter 5:7.
>
> Narration: synthetic voice. Illustrations and animation: AI-generated from our own prompts and edited by us. Music: original.

**Tags:** worry, anxiety bible, what jesus said about worry, do not worry about tomorrow, matthew 6, sermon on the mount, consider the lilies, christian anxiety, bible study, can't sleep worry

**Pinned poll comment:**
> Which story should we tell next? Reply with a number: 1 Same habit again?, 2 God, are you there?, 3 Completely alone, 4 Is doubt a sin? Or tell us what you're facing, and it might become a future story.

## Short 1
**Title:** You Lose a Month a Year to Worry #shorts
**Description:** 2 hours a night of worry adds up to about a month a year. Jesus asked a question about that (Matthew 6:27). Full story on the channel. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** You lose about a month a year to worry. Jesus asked a question about that. #bible #jesus #worry #anxiety #faith #christiantiktok

## Short 2
**Title:** 3 Things to Do When Worry Wakes You at 3 a.m. #shorts
**Description:** Three handles for 3 a.m.: split the list, turn each worry into a request (1 Peter 5:7), do today's next thing. If worry is constant, talk to a doctor or counselor too. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** 3 things to try when worry wakes you at 3 a.m. #bible #jesus #anxiety #faith #prayer #christiantiktok

All posts: YouTube category Education (27), not made for kids, AI-generated/altered content: Yes. TikTok AI-generated label on.

## 2026-12-07: long-form corrected (owner: "Yes fix ep 2")
A bug in the overlay's `line()` helper hid every timed text line once it had been hidden before its start time. So the worry-hours math (2:03), the "Jesus is NOT saying…" list (2:28) and the two closing lines (5:41) never appeared, although narration and captions were fine. The helper is fixed, the text has a darker backing so it reads over bright scenes, and the overlay was re-rendered and composited onto the same track, captions, mix and end card. No paid generation.

- New master `build/v1/longform_poll.mp4`: 361.833 s (unchanged), −14.2 LUFS, 0 decode errors, the only freeze is the end card. The audio stream is bit-identical to the approved version (MD5 `fdb061d7…`). All restored lines checked frame by frame.
- Hosted as `<prefix>/ep002_longform_poll_v2.mp4`; SHA256 `c42050b2f6b0…` matches the master.
- Buffer post `6b159d3453f3e69d92d51d22` now points at the v2 file: still `scheduled` for Sun Dec 13 4:00 PM CT, thumbnail frame 7.5 s, and Buffer reads 361.833 s. Title, description and metadata are unchanged.
- The old `ep002_longform_poll.mp4` stays in R2 until the Dec 17 cleanup, which deletes all `ep002_*` objects.
- Review copy: `deliverables/review/videos/ep002_longform_v3_review.mp4` (720p).
- The ep002 Shorts were checked and don't use `line()`; all their text appears.

## Extra Shorts (draft, not approved)
Made 2026-12-08 at $0: no new pictures, clips or voice. Each is re-cut from narration sentences and approved clips that already exist (`tools/recut_narration.py`, spec in `shortN.json`, shots in `ai/shots_short.py`), with the same captions, cards, music/mix as Shorts 1–2 (end card: see below). Not scheduled; the owner decides whether they post.

### Short 3 (extra)
**Title:** Jesus' Most Practical Line About Worry #shorts
(Alternative: "Worry Asks You to Live Every Day at Once")
**Description:** "Don't be anxious for tomorrow, for tomorrow will be anxious for itself. Each day's own evil is sufficient" (Matthew 6:34). Worry makes you carry tomorrow's trouble today, on top of today's. Jesus asks you to carry one day at a time. Maya is an illustrative character. Full story on the channel. If worry has become constant, talk to a doctor or counselor too. If you are in crisis, call or text 988 (US) or contact local emergency services. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** Worry asks you to live every day at once. Jesus invites you to live one. #bible #jesus #worry #anxiety #faith #christiantiktok

### Short 4 (extra)
**Title:** Worry Assumes No One Is Paying Attention #shorts
(Alternative: "Jesus Pointed at the Birds. Here's Why")
**Description:** "See the birds of the sky… Your heavenly Father feeds them. Aren't you of much more value than they?" (Matthew 6:26). Jesus doesn't say nothing hard will ever happen; birds still have to search for food. His point is about value. Full story on the channel. If worry has become constant, talk to a doctor or counselor too. If you are in crisis, call or text 988 (US) or contact local emergency services. Scripture: WEB (public domain). Synthetic narration; AI-generated illustrations.
**TikTok caption:** Worry assumes no one is paying attention. Jesus says someone is. #bible #jesus #worry #anxiety #faith #christiantiktok

### Extra Shorts QC (2026-12-08)
- Re-cut only: every spoken sentence is an existing narration sentence (stretched to the Shorts' 1.06 pace where it came from the long-form), and every shot is an existing clip or picture re-framed for 9:16.
- **End card:** this episode's own poll offers stories that have since been made, so the extras end on the current poll ("Completely alone?" / "Still waiting on God?", comment 1 or 2; the same poll as ep005), drawn over this episode's own end-card background. Pin the ep005 poll comment, not this episode's.
- Checked for each: contact sheet every 2 s viewed (`deliverables/review/ep002_shortN_v1_contact.png`), 0 decode errors, freezedetect (−60 dB, 2 s) only in the end card, faster-whisper ASR against the script, `ai/audit_motion.py` (animated clips only in the first 10 s, no still over 5 s after: 0 violations), all on-screen scripture verified by `tools/scripture.py` against the WEB. Jesus is only seen from behind or at a distance. Help lines are in each description.
- **Short 3:** 38.97 s, −14.3 LUFS, 1080×1920; master `build/v1/short3_poll.mp4` SHA256 `47e894a788e8…`; review copy `deliverables/review/videos/ep002_short3_v1_review.mp4` (re-encoded at 2 Mbps) SHA256 `a8c82424f209…`; animated 90% of the story; ASR 90/90 words (100%). Shot r3 (Maya praying) is trimmed to its first 2.9 s: an indoor breath puff starts at about 3.2 s.
- **Short 4:** 38.77 s, −14.3 LUFS, 1080×1920; master `build/v1/short4_poll.mp4` SHA256 `675784886e1f…`; review copy `deliverables/review/videos/ep002_short4_v1_review.mp4` (re-encoded at 2 Mbps) SHA256 `a105705f1f78…`; animated 80% of the story; ASR 85/85 words (100%). The empty bread-and-fish table was replaced with the crowd shot; the shot that showed only Jesus' arm was re-framed.

## Published (checked 2026-12-13 22:20 UTC)
- YouTube long-form "What Jesus Said About Worrying About Tomorrow" published 2026-12-13 4:02 PM CT: https://www.youtube.com/watch?v=6QDrfswg0eY (Buffer `6b159d3453f3e69d92d51d22`, status sent).
- **Custom thumbnail not set:** the channel is not phone-verified yet (custom thumbnails refused on Dec 6), so no vidIQ credits were used. Once verified, set `deliverables/thumbnails/v6/thumb_worry.jpg` (5 credits).
- **Owner to check in Studio:** Buffer sent "Altered or synthetic content" as **No**; set it to Yes. Also pin the poll comment, upload the .srt, and add tags.

## 2026-12-16: "3" read as "5" (owner)
The owner saw that the live Short 2's frame text "3 things to try at 3 a.m." looks like "5 things… at 5 a.m." at thumbnail size: the Fraunces serif "3" has a flat top. The text is correct, but it's hard to read. Fix ($0): a custom thumbnail `deliverables/thumbnails/ep002_short2_3am.jpg` (first frame, "3 THINGS TO TRY / AT 3 A.M." in Nunito Black) for the owner to upload in YouTube Studio. Rule from now on: any on-screen digit uses Nunito, not Fraunces.

## Publish check (2026-12-17, scheduled task)
All six ep002 Buffer posts show status `sent`:

| Post | Platform | Posted | Buffer ID | Link |
|---|---|---|---|---|
| Long-form | YouTube | Dec 13 | 6b159d3453f3e69d92d51d22 | youtu.be/6QDrfswg0eY |
| Long-form | TikTok | Dec 13 | 6b1711cf9b6489a2147d008f | |
| Short 1 | YouTube | Dec 14 | 6b159d42d2f760b7338c42e6 | shorts/sP_ZjVaLNxA |
| Short 1 | TikTok | Dec 14 | 6b159d471c3199c0f2b780c1 | |
| Short 2 | YouTube | Dec 16 | 6b159d490b3f568c37c48894 | shorts/2RNvn7r4DDE |
| Short 2 | TikTok | Dec 16 | 6b159d4d53f3e69d92d52fe1 | |

R2 cleanup of the 4 `ep002_*` objects (about 534 MB) is pending owner confirmation, because the deletion was held for approval. ep003+ objects are not touched.

Owner Studio steps not yet confirmed:
- AI label to Yes (Buffer sent No).
- Pin the poll comment.
- Upload the .srt.
- Add tags.
- Upload the Short 2 thumbnail.
