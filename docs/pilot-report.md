# Pilot report — ep001 "How to Forgive Someone Who Never Said Sorry"

Date: 2026-12-03 · Authorization: $0 pilot · Status: **content complete, awaiting human playback review**. Nothing published; no channel created; Son of a Story untouched (no use of its voices, account settings or files).

## 1. Deliverables

| Item | Location | Spec |
|---|---|---|
| Long-form video | `deliverables/longform.mp4` (sent to owner; not in git, >100 MB) | 1920×1080, 30 fps, H.264 (CRF 21) + AAC 192k, 9:59 (598.8 s), 195 MB (v2, after round-3 script fixes; v1 was 9:33) |
| Short | `deliverables/short.mp4` | 1080×1920, 30 fps, H.264 + AAC 192k, 53.6 s, 23 MB (v2, new hook) |
| Thumbnails ×3 | `deliverables/thumbnails/*.jpg` | 1280×720 JPG |
| Titles, descriptions, tags, chapters, sources, disclosure | `episodes/ep001/publish.md` | |
| Script (verified) | `episodes/ep001/script.json`, `short.json` | 36 + 2 quotations verified verbatim |
| Editorial review record | `docs/editorial-review-ep001.md` | |
| Reusable engine, tools, docs | `engine/`, `tools/`, `docs/` | |

## 2. Topic selection

Evidence gathered (third-party analytics figures from OutlierKit are approximate; YouTube pages could not be fetched from this environment to confirm):

| Topic | Demand evidence | Hook strength | Controversy | Visual potential | Verdict |
|---|---|---|---|---|---|
| **Forgiveness (someone who never apologized)** | Barna: 23% of practicing Christians say there's someone they "just can't forgive"; American Bible Society: 48% of Bible-disengaged adults struggle to forgive. No forgiveness video in BibleFix's top list → likely gap | Very high (personal, specific) | Low–moderate (conditional vs unconditional forgiveness — handled by stating both) | Excellent: Matthew 18's 10,000 talents vs 100 denarii is a ready-made visual and numeric hook | **Selected** |
| Worry / anxiety (Matthew 6) | Strongest search signal: Philippians 4:6 was YouVersion's 2024 Verse of the Year; "anxiety" a top 2025 search | High | Low, but mental-health sensitivity | Excellent (birds, lilies) | Strong #2 — but crowded, and BibleFix's own anxiety video reportedly underperformed (~25K, unverified) |
| Daily habits / putting God first | BibleFix's best category (7 of top 10, up to ~1.3M views) | Medium-high | Low | Medium (less narrative) | Good later episode; head-on competition with BibleFix's strongest format |
| Prayer when God seems silent | BibleFix "Solitude and Silence" ~333K | High | Moderate (easy to over-promise) | Medium | Later, with care |
| Waiting / purpose | Newer faceless channels: 130–250K on "season"/"waiting" titles | High | Risk of promise-style framing | Medium | Later |

Money/contentment was deliberately not defaulted to (single data point ~178K).

Why forgiveness first: it combines demonstrated felt need, an apparent competitor gap, a story with built-in curiosity (the math), and a strong visual metaphor — the best fit for an *illustrated storytelling* channel's first impression. Worry is queued as ep002.

## 3. Narration evaluation

Same 346-character excerpt (numbers, "denarii", a quoted plea) rendered by each candidate. **I cannot listen to audio in this environment**, so I measured objective proxies and flagged the subjective judgement for the owner:

| Voice | Cost | Duration | WPM | Pitch variation (semitones SD; higher = less monotone) | ASR word error* | Notes |
|---|---|---|---|---|---|---|
| ElevenLabs "George – Warm, Captivating Storyteller" (premade) | existing plan | 22.2 s | 168 | **4.69** | 0.08 | Most prosodic variation |
| ElevenLabs "Brian" (premade) | existing plan | 21.1 s | 176 | 3.74 | 0.08 | |
| **Kokoro bm_george (selected for pilot)** | $0, local, Apache-2.0 | 22.6 s | 165 | 3.56 | 0.08 | Best Kokoro balance |
| Kokoro bm_lewis | $0 | 23.0 s | 162 | 3.98 | 0.08 | Close alternative |
| Kokoro am_michael | $0 | 24.3 s | 153 | 3.87 | 0.13 | Mis-said "denarii" |
| Kokoro bm_fable | $0 | 18.6 s | 200 | 5.12 | 0.11 | Rushed, mis-said "denarii" |
| Kokoro af_heart / bf_emma / am_onyx | $0 | — | 166–201 | 2.3–2.8 | 0.08–0.10 | Flatter |

\*Whisper small.en transcript vs script. The 0.08 floor is formatting only (Whisper writes "6,000"), so all leaders are effectively error-free.

- **Google Chirp 3 HD — blocked.** No Google Cloud credentials in this environment, and Cloud TTS requires a billing-enabled project even for free-tier usage. Not attempted, per the "no billable resources without approval" rule. Owner action if wanted: this would need a billing-enabled project, and a budget alert is a notification, not a spending cap. Do not create one without owner approval.
- **Azure Neural free tier — blocked** for the same reason (no account/credentials; requires an Azure subscription).
- **ElevenLabs** used only for the two comparison clips (692 characters sent; account counter rose 94,495 → 94,799 of 147,826). Not used for the full video: a 9.5-minute script is ~7,600 characters (~5% of the monthly allowance per video, ~150% per month at daily cadence), which would compete with Son of a Story.
- Decision: **Kokoro bm_george for the pilot, not a permanent selection.** On the measured proxies ElevenLabs George is more expressive. Owner listening test requested: compare `deliverables/voice-samples/` (A = ElevenLabs George, B = Kokoro bm_george, C = Kokoro bm_lewis) and the finished video.

Full ep001 narration: Kokoro, 7,617 characters, ~150 s of CPU, speed 0.98 → 9:33 runtime, ~148 wpm.

## 4. Visual production

Approach: an original **"warm cut-paper storybook"** identity. Layered flat shapes with soft paper drop shadows, film grain and vignette, a limited palette (indigo night, terracotta, ochre gold, sage, cream), serif scripture cards (EB Garamond) and a display serif (Fraunces). Everything is vector, generated by code. **No image-generation model was used**, so there are no per-image costs, no licence ambiguity, and perfect character consistency between shots.

Minimum reusable library built for this episode:
- **Character rig** (`characters.js`): one parametric figure. 7 cast designs: Anna, Leah, Peter, Jesus (back view only), king, two servants, plus a guard. 13 interchangeable expressions (neutral, smile, joy, sad, worried, hurt, angry, stern, surprised, relieved, pray, thinking, compassion) and 18 poses, all interpolable. Procedural blink, breathing, idle sway and talking mouth. Kneeling variant. Props can be attached to the hands.
- **Environments** (`env.js`): night bedroom, Galilean hillside with crowd and sea, palace hall, street, dusk/dawn skies, meadow, kitchen, abstract paper boards.
- **Props and metaphors**: coin mountain, pouch, ledger scroll (tears into confetti), stones and sack, notebook with self-writing lines, phone with notification, thought bubbles, light rays, motes, birds, prison bars, half-built bridge (release vs reconciliation), three crosses.
- **Typography**: scripture cards with progressive reveal, titles, pill labels, word-level karaoke captions (Short).
- **Camera**: per-scene keyframed push/pan with 3–4 parallax layers.

19 long-form scenes plus 6 Short scenes. No arbitrary scene-change quotas. Every quotation has an on-screen card.

## 5. Audio

- **Music: original**, composed by `tools/music.py` (cue-mapped to scene moods: night, story, warm, tense, reflect) and rendered with FluidSynth and the FluidR3_GM soundfont (MIT licence). Provenance: every note is generated by `tools/music.py` and the soundfont is MIT-licensed, so there is no licence problem. Claim risk is low but not zero (Content ID false positives happen). Keep the MIDI and build log as provenance, and compare against a permitted library track before upload. YouTube Audio Library tracks could not be used: downloading them requires a logged-in YouTube Studio session.
- **SFX**: 53 procedurally synthesized events (whooshes on scene changes, chimes on scripture cards, coin clinks, stone thuds, paper tear, a soft prison clang, birdsong).
- **Mix**: the music is sidechain-ducked under the voice and the voice is lightly compressed. Loudness: long-form −14.0 LUFS integrated, LRA 1.6 LU, true peak −1.5 dBTP; Short −14.1 LUFS, LRA 1.3, −1.5 dBTP (YouTube's playback reference is −14 LUFS).

## 6. Quality control

### Automated / visual checks I could actually perform
| Check | Method | Result |
|---|---|---|
| Scripture wording | `tools/scripture.py` verifies every `[[REF]]` quote against the local WEB text | 36 long-form + 2 Short quotations, all verbatim |
| Contextual accuracy | independent review agent, then fixes (`docs/editorial-review-ep001.md`) | all must-fix / should-fix items applied |
| Pronunciation / intelligibility | Whisper small.en on the **final mix** (music + SFX included) vs script | v2 long-form 0.7% word error over 1,483 words (v1: 2.0% over 1,403); Short 7.4% over 136. Almost all are numerals written as digits. **Exception: "Leah" transcribed as "Lee" five times; the name may be clipped. Listen and check.** |
| Speech vs background | RMS of mix during speech vs pauses | long-form speech 8.9 dB above the background in pauses; Short 6.6 dB |
| Loudness / peaks | ffmpeg ebur128 | see §5; within YouTube targets |
| Duration / pacing (numeric) | timings | 9:33 long-form at ~147 wpm; Short 51.3 s |
| Render defects | contact sheets of 48 evenly spaced long-form frames + 16 Short frames, frames at every parallel-render seam, full-size stills of suspect frames | **6 defects found and fixed** before delivery: Short headline unreadable on a light arch; Short end-label over the character; math board text clipped at left edge and overlapping the coin mountain; contrast-scene label colliding with the title; "100 denarii" label sliding off-frame during zoom; Romans 12:19 card covering Anna's face. Fixed sections were re-rendered and spliced. No seams visible at worker boundaries |
| Character consistency | visual check across sheets | same rig, palette and costume for each character in every scene (consistency is guaranteed by construction) |
| Originality | all art, music and SFX generated by this repo's code | no third-party or AI-generated imagery |
| Rights | see table below | clear for commercial use |

### Checks that REQUIRE human playback (not performed — cannot hear or watch in real time here)
1. Voice naturalness, warmth and long-form listening comfort (Kokoro vs ElevenLabs George).
1b. Pronunciation of "Leah" (Whisper heard "Lee"); if it's clipped, respell it phonetically in the narration text (e.g. "Lea-uh") and regenerate (~3 min).
2. Real-time pacing: does any scene feel static too long (cross scene ~63 s, contrast ~54 s)?
3. Music: GM-soundfont piano/strings may sound "MIDI-like". Is it tasteful or distracting? Swapping in a free YouTube Audio Library track at upload time is a 5-minute manual option.
4. Music/voice balance and SFX loudness (especially the title coin cascade and prison clang).
5. Motion smoothness of camera moves and the "walking" bob in the stones scene.
6. Caption sync in the Short (computed from Whisper word timestamps; spot-check).
7. Thumbnail competitiveness in a real feed mock-up next to competitors.

### Comparison with BibleFix and newer competitors (honest)
I could not view competitor videos from this environment; this comparison uses their published formats and metrics.
- **Where ep001 should match or exceed:** narrative structure (cold-open story → scripture → historical context → practical steps → story resolution), scripture accuracy and on-screen sourcing, a distinct visual identity, a concrete numeric hook, and pastoral care in sensitive areas. Versus stock-footage faceless channels (God's Perspective, The LowKey Christian), it is clearly more original, which matters for the July 2025 "inauthentic content" policy.
- **Where it is likely weaker:** character animation is limited (front-facing rig, no walk cycles or hand articulation, simple lip movement); the Kokoro voice is probably less expressive than top ElevenLabs narration; the GM-soundfont music is likely less polished than a library track.
- **Net judgement: publishable**, and likely competitive on story and clarity. It is not yet clearly superior to BibleFix on production polish. The owner's playback review is the deciding check.

### Commercial rights
| Element | Status |
|---|---|
| Scripture | WEB, public domain |
| Fonts | SIL OFL 1.1 (commercial use allowed) |
| Narration | Kokoro-82M, Apache-2.0 model + voices (commercial use allowed) |
| Music | Original composition; FluidR3_GM soundfont MIT |
| SFX | Synthesized in code |
| Artwork and characters | Original code-generated vector art; no third-party assets, no AI image models |
| Thumbnails | Same engine; original |

## 7. Cost and time report

### Actual incremental cash: **$0.00**
No subscriptions, no paid generations, no cloud resources were created. OpenAI API access exists in the environment but was **not** used, because it is pay-per-use.

| Category | Pilot usage | Cash | Allocated existing-subscription share |
|---|---|---|---|
| Narration (Kokoro, local) | 7,617 + 719 chars final (+ ~8,500 in regenerations) | $0 | — |
| Narration comparison (ElevenLabs Creator plan) | 692 chars sent; counter +304 | $0 | ≈$0.05–0.10 of the $22/month plan |
| Image generation | 0 images (all vector code) | $0 | — |
| Music and SFX | local FluidSynth/numpy, ~1 CPU-min | $0 | — |
| Compute / rendering | 4-vCPU container: long-form render 28.5 min (4 workers), Short 2 × ~4 min, fix re-renders ~5 min, encodes/splices ~25 min, TTS ~6 min, music/SFX/mix ~3 min, Whisper QC ~8 min. ≈ 1.3 h wall-clock, ≈ 4.5 vCPU-h | $0 | Claude Code cloud session (existing Claude plan) |
| LLM work (research, script, review, scene authoring, QC) | this Claude Code session + 2 sub-agents | $0 | Existing Claude subscription |

### Failed generations and retries
- Narration: long-form generated twice (speed 0.92 ran 9:58, too slow; regenerated at 0.98 → 9:33). Short generated twice (67 s → tightened to 51 s).
- Visual iteration: 4 rounds of still-frame review. Fixed: sack covering the face, notebook covering the face, thought bubble over the head, title/coin overlap, missing kneeling legs, legs visible through grass, wrong vertical framing on 2 Short scenes, thumbnail A layout.
- No failed paid generations (none were attempted).

### Time
| | Time |
|---|---|
| Development (agent wall-clock, research → final render) | ≈ 1 h 45 min in this session's final production run (03:23–05:10 UTC), after the earlier topic research. A repeat episode without engine development is estimated at 1.5–2.5 h of mostly unattended agent time |
| Of which rendering | ≈ 1 h 15 min (including re-renders after QC fixes) |
| Owner intervention during production | **0 min** |
| Owner time still required | ~30–40 min: watch both videos, the voice A/B, pick a thumbnail, approve |

### Projected repeat-production cost (corrected 2026-12-03 after review; not forced to fit the target)
The engine, tools and much of the asset library now exist. Per new episode:

| Component | Projection | Basis |
|---|---|---|
| Narration | $0 (Kokoro) · or ~5% of the ElevenLabs Creator monthly allowance per video if George is preferred (≈$1.10 allocated from the $22/month plan) | measured characters |
| Music, SFX, Bible, fonts | $0 | local |
| Rendering | $0 on existing hardware. A dedicated VPS's cost per video depends on cadence: a ~€15/month server is ≈€0.50/video at daily output but ≈€3.75/video at one upload a week. An hourly-billed server used only for ~2 h of rendering would be well under $0.10/video. None of these is created or authorized | ~100 vCPU-min per long video + ~10 for the Short |
| LLM authoring + review + QC | $0 cash inside an existing Claude subscription (subject to usage limits). API cost, if used, is **not yet measured**; see the two profiles below | estimate only; no paid API test authorized |

**API cost profiles** (Anthropic list prices, per million tokens):

| Model | Input | Output | Cache read | Cache write (5-min, 1.25× input) |
|---|---|---|---|---|
| Sonnet 5.5 | $2 | $10 | $0.10 | $2.50 |
| Opus 5.5 | $4 | $20 | $0.20 | $5.00 |

| Profile | Token assumptions | Sonnet 5.5 | Opus 5.5 |
|---|---|---|---|
| A. Lean scripted pipeline: fixed prompts per stage, no open-ended agent loop | 480K cache reads, 120K cache writes, 80K output | 0.048 + 0.30 + 0.80 = **≈$1.15** | 0.096 + 0.60 + 1.60 = **≈$2.30** |
| B. Agentic session like this pilot's: context re-read on every tool call | ~15M cache reads, ~1.5M cache writes, ~300K output (order-of-magnitude guess, unmeasured) | 1.50 + 3.75 + 3.00 = **≈$8.25** | 3.00 + 7.50 + 6.00 = **≈$16.50** |

The earlier single figure ($1.10 Sonnet / $2.20 Opus) matched profile A but left out cache-write charges, and gave no basis for profile A being realistic. Output tokens dominate profile A: 80K output alone is $0.80 on Sonnet. Retries and failed calls add on top of both profiles.

**Conclusions**
- **Subscription + existing hardware:** under $1.50 per episode in cash terms.
- **Pay-per-use API:** under $2 is plausible only with a scripted, profile-A pipeline on a Sonnet-class model.
- **The current agentic workflow on the API:** likely $5–20 per episode.
- **To measure on ep002 (when authorized):**
  - every model call's four usage meters (uncached input, cache writes, cache reads, output)
  - retries
  - render and QC compute
  - authoring time and owner time

## 8. Can this quality be reproduced economically?

**Yes on cost; conditionally on effort.** Cash cost is near zero. The real constraint is **per-episode creative authoring**: ep001's scene plan is ~600 lines of bespoke code. Reaching daily cadence with weekly batch approval needs, in order:
1. **Scene templates** (e.g. "story-at-night", "parable-court", "math board", "scripture moment", "step-n") so a new episode is mostly a script plus a short scene spec, not new code.
2. **Library growth of 2–4 assets per episode** (new environments and props tied to each topic). This keeps visual variety up without building a 500-image library up front. Asset count is not a monetization safe harbour: YouTube judges whether each video is substantively distinct and adds value, so what matters is a distinct script, story and visuals per episode.
3. **A rig upgrade**: side/three-quarter body views, walk cycle and hand shapes. This is the biggest visible-quality gap.
4. **Automated QC gates** (already partly in place): scripture verification, ASR pronunciation check, loudness, a contact sheet of stills for one-glance approval.

Estimated compute for a 7-episode weekly batch: ~3.5–4 h of rendering on 4 vCPUs, unattended.

## 9. YouTube policy notes (official pages re-read 2026-12-03 after review)
- **YPP thresholds for new applicants change on 2027-02-01.**
  - The YouTube blog (dated Aug 10, 2026) says: "New creators applying for YPP will need 8,000 qualified watch hours in the last 365 days, or 20 million qualified Shorts views in the last 90 days". New terms "take effect on February 1, 2027".
  - The help page [answer/12843009](https://support.google.com/youtube/answer/12843009) repeats this "in addition to still needing 1k subscribers", and adds a 10M-views/90-day requirement to earn from the Shorts Creator Pool.
  - Fan-funding/Shopping tier is unchanged (500 subscribers plus 3,000 hours or 3M Shorts views).
  - Sources: the [blog post](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) and the help page.
  - **Financial projections must use the 8,000-hour bar.**
- **Inauthentic content.**
  - Changelog of [answer/1311392](https://support.google.com/youtube/answer/1311392), dated July 15, 2025: "repetitious content" was renamed "inauthentic content".
  - Current text under "Generic or Repetitive Content" covers videos that look "made with a template" or "feel repetitive to viewers after watching several videos in a row". Its not-allowed examples include "AI-generated content made with generic or unoriginal templates … without adding the creator's original, authentic insights or perspective".
  - A shared intro/outro is fine if "the bulk of your content is different".
  - **Asset count is not a safe harbour**: each episode needs a substantively distinct script, story and visuals.
- **Altered/synthetic disclosure** ([answer/14328491](https://support.google.com/youtube/answer/14328491)):
  - *Animation:* non-realistic content needs no disclosure. The page's own examples include "a fully animated video".
  - *Narration:* the page lists no disclosure example for synthetic narration. We still disclose it in the description as a trust measure.
  - *Music:* **"AI generated music" is on the must-disclose list.** Our score is produced by deterministic, rule-based code (`tools/music.py`), not a generative AI model, but that distinction is not spelled out on the page. **Recommendation:** either tick the disclosure box at upload (the page says disclosure alone "won't limit a video's audience or impact its eligibility to earn money"), or use a human-composed library track. This is an owner decision at upload; re-read the page then, since its example lists are "not exhaustive".
- **Rights risk is low but not zero**: no third-party assets were used, but automated claim systems can produce false positives.

## 10. Livestream
Deferred. Reuse plan: `docs/livestream-plan.md`.

## 11. Owner decisions requested
1. Watch both videos. Approve, or list changes.
2. Voice: Kokoro bm_george vs ElevenLabs George (samples attached). Decide whether ElevenLabs capacity can be spared, or whether a voice is worth a future paid tier.
3. Music: keep the original score, or swap in a YouTube Audio Library track at upload.
4. Thumbnail and title pick (A/B suggestion in `publish.md`).
5. Whether to proceed to ep002 (worry, Matthew 6) to measure true repeat cost and time.
