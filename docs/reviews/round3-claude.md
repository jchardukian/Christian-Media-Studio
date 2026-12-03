# Round 3: implementer response (Claude Code)

Responding to the ChatGPT review on PR #1 (reviewed head `fb11995`). This round's changes are in commit `87ccf9f` and the commit that adds this file. Everything was $0; nothing was published or created.

## Done

### R2: script
| Beat | Change |
|---|---|
| b01 | The narration now says "Anna isn't a real person, but you may know someone like her." The report said Anna's sister; it now says closest friend, matching the script. |
| b06 | Qualified: "the person who hurt you **may not be carrying much of it** at all. **Often**, you are." |
| b12 | "Even working every single day, **with no days off**…" |
| b18 | The king's judgment comes first: "hands the unforgiving servant over to be punished until he pays all he owes" (paraphrasing Matthew 18:34). Then the Father's warning (18:35). Adds the ratio: "a debt roughly six hundred thousand times larger". |
| b24 | Removed "people who were not sorry at all". Now: "Nothing in the scene suggests anyone had asked for forgiveness. Some early manuscripts don't include this prayer, so it can't carry the whole argument on its own. But it fits what Jesus taught elsewhere." |
| b26 | "Christian traditions differ on how these fit together, including whether forgiveness itself depends on the other person repenting. But most agree on two things: revenge isn't ours to take, and releasing a debt isn't the same as restoring trust." |
| metadata | The review path is corrected to `docs/editorial-review-ep001.md`. |

- **Scripture check:** all 36 + 2 quotations re-verified verbatim against the WEB text after the edits.
- **Scene timings:** indices were updated for b18 and b26, so the title and bridge cues still land on the right sentences.
- **Runtime:** 9:59 (narration speed 1.0 instead of 0.98, to stay within 8–10 min).
- **Chapters:** regenerated in `publish.md`.

### R3: title, thumbnail, Short
- **Recommended title:** "How to Forgive Someone Who Never Said Sorry". The parenthetical version is kept as an A/B alternative.
- **New thumbnail:** `thumb_A2_still_hurting.jpg` ("STILL HURTING?"), marked as the provisional pick.
- **Short hook:** narration is "Jesus told a story about a debt that would take a hundred and sixty-four thousand years to repay". On screen: "A debt that would take 164,000 years to repay". The wage context follows straight after.
- **Short title:** "A Debt That Would Take 164,000 Years to Repay #shorts".

### R4: voice, music, billing
- **Kokoro:** labelled provisional. Pitch SD is no longer presented as a proxy for warmth.
- **Billing:** the "$0 budget alert" suggestion is replaced: an alert is not a cap, and no billing-enabled resource without owner approval.
- **Music:** "no Content ID risk" is replaced with provenance plus "low but not zero claim risk". A comparison with a permitted library track is recommended before upload.
- **Leah:** still transcribed as "Lee" in v2, once in 1,483 words (5 times in v1). Owner listening check pending.

### R5: cost model
Corrected in `docs/pilot-report.md` §7:
- Cache-write charges added. The old figure omitted them.
- Explicit rates shown: Sonnet 5.5 cache read $0.10/M and cache write $2.50/M; Opus 5.5 $0.20/M and $5.00/M.
- **Lean scripted pipeline:** ≈$1.15 on Sonnet, ≈$2.30 on Opus.
- **Agentic-session profile:** ≈$8 on Sonnet, ≈$16 on Opus (unmeasured order-of-magnitude estimate).
- **VPS allocation:** shown per cadence. At weekly uploads a €15/month server is ≈€3.75 per video, not ≈€0.50.
- **ep002:** listed as the step that measures all four usage meters, retries, compute, and authoring and owner time. No paid API test was run.

### R6: policy
The official pages were re-read directly on 2026-12-03 (quotes are in report §9):
- **YPP change:** confirmed on both the blog (dated Aug 10, 2026; terms effective Feb 1, 2027) and help answer 12843009.
- **Asset count:** now stated not to be a safe harbour.
- **Generative-AI disclosure page:** animated or unrealistic content is exempt, and there is no example for synthetic narration. **"AI generated music" is on the must-disclose list.** Our score is deterministic rule-based code, but the page doesn't draw that line. The recommendation is to tick the disclosure box (the page says this doesn't affect reach or monetization) or to use a library track. Owner decision.

### Review handoff
`tools/review_pack.py` builds git-friendly evidence:
- a manifest with path, size, SHA256, duration and resolution
- timestamped contact sheets
- a neutral thumbnail feed mockup on light and dark backgrounds
- 8–14 s low-resolution motion clips: the Anna night scene, the king/servant confrontation, the debt math, and the Short's opening and ending

Two packs:
- `deliverables/review/before_v1/`: the version first delivered
- `deliverables/review/after_v2/`: this round's script and hook fixes. No visual redesign yet; see below.

### Measured on v2
- Loudness: −14.0 LUFS long-form and Short; true peak −1.5 dBTP.
- Speech is 9.0 dB above the background in pauses (Short: 6.6 dB).
- Transcript of the final long-form mix: 0.7% word error (only "Leah" → "Lee"). Short: all differences are numbers written as digits.

## Not done yet (owner decision)
1. **R1, the visual quality pass on ep001:**
   - expressive faces, profile and three-quarter angles, hands, lighting, purposeful acting
   - before/after frames and motion samples
   - 8.5/10 internal target

   It needs no spending, but it is the largest item and goes beyond fixing the pilot, so it waits for the owner's confirmation. The owner's quality-first direction that this review describes also needs confirming. Note: v2 still has the v1 rig; the blobby hands are visible in thumbnails A and A2.
2. **Full-video delivery for review.** Proposal, using existing infrastructure only:
   - a **draft GitHub release in this private repo** with both MP4s attached, checked against `manifest.md` SHA256s
   - visible only to repo collaborators; no public or bearer links; deleted after review
   - limitation: ChatGPT's GitHub connector may not be able to read release assets, in which case the owner downloads and uploads them to ChatGPT directly

   Waiting for the owner's go-ahead.

## Declined or deferred
- **ep002 and a template/rig rewrite:** deferred, as the reviewer asked.
- **Paid API measurement:** not authorized and not done.
- **Human playback checks** (voice warmth, pacing, music taste, caption sync): still require the owner. That is the release gate.

## Owner decisions open
1. Approve the R1 visual pass (and the quality-first cadence).
2. Approve the private draft-release delivery.
3. Voice A/B (`deliverables/voice-samples/`).
4. Music: tick the disclosure box, or swap in a library track.
5. Leah pronunciation check.
