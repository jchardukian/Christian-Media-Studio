# Owner handoff: ep001 launch decisions

ChatGPT approved the production approach for launch preparation, pending your playback (PR #1 comment 7391946562). Three decisions remain, all yours. Nothing is published, registered, bought or merged until you say so.

## 1. Name and handle
**Recommendation: The Bible, Lived**, tagline *"Biblical wisdom for real-life struggles."* "Field Lily Tales" is withdrawn because it didn't signal a Christian channel. The screen of 18 names is in `docs/launch-package.md` §2.

What was checked at about 00:30 UTC on 2026-12-04 (Dec 3, US time):
- thebiblelived.com and biblelived.com are unregistered
- @thebiblelived and @biblelived have no channel
- no exact-name channel was found
- no "bible lived" trademark was found

That was a screen, not legal clearance.

**To confirm** (about 5 minutes, yours to do):
1. In YouTube Studio, check that **@thebiblelived** is available when you create the channel.
2. Optionally check the .com at a registrar and the Instagram and TikTok handles.
3. Reply with "Name: The Bible, Lived", or the fallback "Scripture Lived", or ask for more options.

## 2. v4 playback (voice and music decided here too)
Watch `episodes/ep001/build/v4/longform.mp4` and `short.mp4` at normal speed: the full-quality files I sent you, or the repo review copies in `deliverables/review/videos/`.

**Acceptance criteria:**
- no material visual or audio defect
- a clear hook in the first 30 s
- a thumbnail that works at phone size
- accurate captions and scripture
- a final voice decision

Use the 10-point checklist in `docs/launch-package.md` §6. While you watch, also decide:

| Choice | Options |
|---|---|
| **Voice** | Keep **Kokoro** (free), or switch to **ElevenLabs** (~$22/month on a plan kept separate from Son of a Story). Samples: `deliverables/voice-samples/`. |
| **"Leah"** | If it sounds like "Lee", say so. I re-narrate with the ready fix (~1 h, $0). Captions are unaffected. |
| **Music** | Keep the original score and tick the synthetic-music disclosure, or swap in a permitted YouTube Audio Library track if one is clearly better. |
| **Thumbnail and title** | A2 "STILL HURTING?" + "How to Forgive Someone Who Never Said Sorry" (provisionally approved), or say otherwise. |

**Not needed:** another full render just to add the premium hero close-up. If v4 is compelling as is, launch it as is. The hero close-up approach starts with ep002.

## 3. Publish authorization
When 1 and 2 are settled, the launch steps below need your explicit go-ahead. They are yours to do; this session never publishes:
1. Create the channel under the chosen name and handle.
2. Add the avatar, banner and description (`docs/launch-package.md` §3–4; I'll render the avatar and banner at $0 once the name is final).
3. Upload ep001 and the Short with the metadata in `episodes/ep001/publish.md`. Set the Short's related video to the long-form.
4. Schedule for a Wednesday or Sunday slot.

**Any spending** (the voice or a music library) needs its own yes. Nothing is bought otherwise.

## Doing this from a phone
No laptop or API key is needed. Every step above works from a phone: production runs in Claude's cloud session, and the Claude app on your phone reaches it.

The upload files are in the repo, so you can open them in the GitHub app or mobile browser and use **Download raw file**:
- **Long-form:** `deliverables/review/videos/ep001_longform_v4_review.mp4`, 93 MB, 1080p. It is a re-encode of the master, and frame comparison against the master scores SSIM 0.991, close to visually identical. YouTube re-encodes every upload anyway.
- **Short:** `deliverables/review/videos/ep001_short_v4.mp4`. It is byte-identical to the master.
- **Thumbnail:** `deliverables/thumbnails/thumb_A2_still_hurting.jpg`.

The full-bitrate long-form master (301 MB) is too big for GitHub's 100 MB file limit and lives only in the cloud session, which may be reclaimed while it is idle. It can be re-rendered for $0 if it's ever wanted.

These steps can be done in the YouTube and YouTube Studio phone apps:
- create the channel and handle
- set the avatar, banner and description
- upload with a custom thumbnail
- schedule
- set the Short's related video

The custom thumbnail needs a phone-verified account (youtube.com/verify works in a mobile browser). If a setting such as the altered-content checkbox isn't shown in the app, open studio.youtube.com in the phone browser in desktop mode.

## After launch
Ep002 (worry) starts only after your authorization. It is the first episode with the hero close-up approach, and it measures real production effort (model usage, compute, retries, your time) before the two-a-week cadence is committed.
