# Ep001 conversion quote: the AI-illustrated style

> **REOPENED AND APPROVED (2026-12-04): Balanced tier, $26 hard cap.** The owner first kept the 2D style, then chose "the balanced" tier. Ep001 was re-made as v6, using Kling 2.5 Turbo **Standard** clips ($0.21 each) with smooth, gentle camera drift and no fast cuts. The actual spend was **$13.17**; see `docs/spend-ledger.md`. The shot list below is the original planning text; the production list is `episodes/ep001/ai/shots.py`.

- **Written:** 2026-12-04. This is planning at $0. **Nothing is generated until the owner approves this quote.**
- **Prices:** checked on fal's model pages on 2026-12-04:
  - nano-banana-2 and nano-banana-2/edit: $0.08 per 1K image
  - Kling 2.5 Turbo Pro image-to-video: $0.35 per 5 s
- **Narration:** the v5 narration (B2, with the Leah fix) is kept as is, so the timing doesn't change.

## What carries over from the current build and the $4 test
| Reused | Where it's used |
|---|---|
| Reference sheets `anna_ref.png` and `cast_ref.png` (the king and the servant) | every shot with those characters |
| `anna_a_reading.png`, `anna_clip.mp4` | night |
| `king_a.png`, `king_clip.mp4` | king, release |
| Engine overlays: scripture cards, the "10,000 talents" scroll and debt math, the not-list, step titles, captions, title card | composited on top of the illustrations, unchanged |
| v5 audio mix: narration, music and SFX | unchanged |

## Shot list
The illustrations cover about 560 s of narration. Full-screen scripture cards stay as engine graphics over a blurred illustrated plate.

| Scene (s) | Shots | New images | New clips | Notes |
|---|---|---|---|---|
| night (49.5) | 6 | 6 | 0 | reuses the test frame and clip; office and Leah flashback |
| title (13.3) | 1 | 1 | 0 | painted plate under the engine title |
| stones (25.4) | 3 | 3 | 0 | Anna carrying the weight; the other person carefree |
| peter (37.9) | 4 | 5 | 1 | +1 reference sheet: Jesus and Peter |
| king (15.2) | 2 | 1 | 0 | reuses `king_a`; the engine adds the 10,000 talents |
| math (37.8) | 3 | 3 | 1 | coin mountain and labourer; the engine adds the counter |
| release (22.1) | 2 | 1 | 0 | reuses `king_clip` |
| choke (31.0) | 4 | 5 | 1 | +1 reference sheet: the fellow servant (and Leah); dusk street |
| contrast (58.3) | 5 | 5 | 1 | the king's anger; prison |
| notlist (34.6) | 2 | 2 | 0 | plates under the engine list |
| handover (35.6) | 3 | 3 | 1 | Paul writing; "hand it over" visual |
| cross (79.0) | 6 | 6 | 1 | reverent; see the sensitivity note |
| steps 1–4 (74.8) | 6 | 6 | 0 | Anna on an ordinary Tuesday |
| resolution (29.6) | 3 | 4 | 1 | Leah's name on the screen |
| ending (17.9) | 2 | 2 | 1 | sunrise |
| **Long-form total** | **52** | **53 + 2 reference sheets = 55** | **9** | each shot gets at least one visible change; holds stay short |

**Short (native 9:16):**
- 6 vertical re-frames, made as edits from the long-form's accepted frames
- 2 vertical clips (the opening hook, the ending)
- **Total:** 6 images and 2 clips

## Cost
| Item | Count | Retake factor | Generations | Unit | Cost |
|---|---|---|---|---|---|
| Long-form images | 55 | 2.0 | 110 | $0.08 | $8.80 |
| Long-form clips | 9 | 1.5 | 14 | $0.35 | $4.90 |
| Short images | 6 | 2.0 | 12 | $0.08 | $0.96 |
| Short clips | 2 | 1.5 | 3 | $0.35 | $1.05 |
| **Subtotal** | | | | | **$15.71** |
| Reserve (~20%: failed jobs, a hard shot) | | | | | $3.29 |
| **Requested hard cap** | | | | | **$19.00** |

**Rules for the run:**
- **Ledger:** every call goes through `tools/fal_gen.py`, which refuses any call that would pass the cap. Each call is logged in `docs/spend-ledger.md`.
- **Queue:** video uses fal's queue, which avoids the earlier timeout charges.
- **Retake limit:** a shot that fails QC twice is simplified, not retried a third time.

**Against the plan's estimates:** about $16 for a 10-minute package, in line with the 8–13 minute rows of the plan.

## Quality controls
- **Continuity:** every character shot is an edit from its reference sheet. Each location gets one plate and a fixed lighting description, reused across its shots.
- **Readability:** scripture, the 10,000 vs 100 amounts, and the step titles are engine text over the art, never generated text.
- **Variety:** wide, medium and close shots are mixed in every scene. A hold is never longer than about 3 s without a visible change, and there are no plain slow zooms on their own.
- **Reject list:** as in `docs/visual-upgrade-plan.md`, plus any image containing generated text.

## Sensitivity note: depicting Jesus
The peter and cross scenes show Jesus. Some viewers and traditions are uneasy with faces of Jesus. The default here is reverent and restrained:
- warm light
- often seen from behind or at a distance
- the crucifixion handled through hands, silhouette and the cross against the sky, with no graphic detail

The owner can choose fuller depiction instead.

## Time
- **Claude:** about 6–8 h of session time, covering generation, QC, layering, compositing overlays, render and the review pack. This is the first full run, so it's slower than steady state.
- **Owner:** about 1 h for one review pass at normal speed.

The result is v6, shown side by side with v5. **No publishing** until the owner approves v6.

## Decision for the owner
Reply **"Approve ep001 conversion, $19 cap"** to start, or adjust the cap or scope.

## Revision after owner feedback (2026-12-04): pacing
**Owner:** "the sample video seems super slow like almost a paused or slow motion animation... have movement to keep viewers attention."

**Cause:** my edit, not the model. The test clips were slowed ×1.2–1.45 to fill the narration, then padded with slow-push holds.

**Re-cut at $0:** `episodes/_lab/ai_test/new_storyboard_fast.mp4` and `compare_stacked_fast.mp4`, built by `recut_fast.py`.
- clips at 1× speed
- a cut every 1.5–2.6 s (10 cuts in 20 s, previously 4)
- punch-in close-ups, such as the tear and the king's and servant's faces
- faster camera moves on the stills

It uses the same two clips, so no new spend.

**What normal-speed, lively pacing costs:** more video and more cuts. Kling 2.5 Turbo **Standard** is now the workhorse at $0.21 per 5 s (fal page, 2026-12-04), with Pro ($0.35) kept for hero moments. Each 5 s clip gives about 2 cuts (wide and punch-in). Each still gives 1–2 cuts with motion layered on top: fast pushes and pans, parallax, particles, light.

| Ep001 (10 min) tier | Video share of screen time | Clips (Std + Pro) | Images | Estimate | With reserve (cap) |
|---|---|---|---|---|---|
| **Lively** (like the re-cut) | ~50% | 56 + 6 | ~92 | ~$33.50 | **$39** |
| Balanced | ~30% | 32 + 6 | ~75 | ~$22.50 | **$26** |
| Original quote (too slow) | ~8% | 9 Pro | 55 | $15.71 | $19, superseded |

All tiers include the Short. The retake factors are 1.4–1.5× for clips and 1.6× for images; the test measured 1.0× on images.

**Monthly at 8 packages:**

| 8 packages a month | Lively | Balanced |
|---|---|---|
| Mixed 4–12 min (about 8 min on average) | ~$250 | ~$170 |
| About 4 min each | ~$125 | ~$85 |

At about $100 a month, the Lively tier covers about 3 eight-minute or 6 four-minute packages. **The ~$100 target and 8 packages a month at lively pacing are not compatible.** One of the three has to give: budget, count or length. The owner's 10k-views condition for raising the budget is the natural trigger.
