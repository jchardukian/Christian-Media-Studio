# Visual upgrade plan (decision-ready)

- **Written:** 2026-12-04, in response to the owner's direction and PR #1 comment 7398633934.
- **Spend:** the plan itself cost $0. The owner-approved $4 test then spent $1.72 (conservative; see the Test result section and `docs/spend-ledger.md`). Nothing is published.

## Why
The owner finds V4 clearly weaker than Son of a Story and wants a real step up, not another tweak to the rig. Code-drawn characters top out at about 7–7.5/10 by my estimate (`docs/quality-limits-and-options.md`). The gap is the art itself, and more code won't close it.

**Son of a Story's stack**, as the reviewer reports it from the other repository, which I could not open from this session:
- fal.ai image and keyframe generation (nano-banana-2/edit)
- Kling 2.5 Turbo for motion
- Hailuo 02 or Veo 3.1 Fast for difficult acting shots
- ElevenLabs narration

By owner decision, this channel uses the same fal account as Son of a Story, through its own API key ("The Bible, Lived") and its own ledger (`docs/spend-ledger.md`).

## Routes compared
| | A. V4 (current) | B. AI-illustrated layered animation | C. B plus image-to-video clips at peak moments |
|---|---|---|---|
| **Look** | Geometric code-drawn characters | Painted 2D storybook characters and scenes, from one fixed style and reference pack | Same as B |
| **Motion** | Full rig acting | Characters and background are separate layers, so the camera moves with depth. Acting is done by swapping 2–4 expression and pose variants of the same character, plus light, particles, tears, cloth and breathing. | B, plus 1–3 short generated video clips per long-form for the pivotal actions (a tear falling, the king rising, the ledger torn) |
| **Slideshow risk** | None | Medium. Mitigated by the motion rules below | Low |
| **Cash per 8-min package** | $0 | ~$10–14 | ~$13–18 |

**Rejected:** a single AI picture with a slow zoom. Every shot must show at least one visible change: an expression, a pose, light or an event.

**Kept from the current pipeline:** the code for scripture cards, diagrams, captions, timing, effects, mix and editing.

## Keeping characters consistent from shot to shot
1. **Reference pack per recurring character:** front, three-quarter and profile views, plus one locked costume and palette. It's made once, about 6 images per character.
2. **Every shot is generated as an edit from those references** (reference-guided editing), never as a fresh text-only image.
3. **One fixed lighting description for each environment.** Backgrounds are generated empty, and characters separately, then cut out for free with a local background-removal tool.
4. **QC reject list** for every image:
   - the face differs from the reference
   - the costume or colours have drifted
   - extra or wrong fingers
   - text or symbols in the image
   - modern objects in a Bible-era scene
   - anything that doesn't read at phone size

   A rejected image is regenerated at most 2 times. After that, the shot is redrawn as a simpler composition.

## Cost per package (one long-form plus one adapted Short)
**Assumptions:**
- one layered shot about every 8 s
- about 1.6 accepted images per shot
- about 2 generations per accepted image (retakes)
- images at ~$0.08 each (nano-banana-2 edit, 1K, per fal's pages)
- video clips at ~$0.35 per 5 s (Kling 2.5 Turbo Pro on fal); Standard is cheaper
- narration is B2 (Kokoro), so $0

Prices are from fal's public pages as of 2026-12-04 and must be rechecked before buying.

| Long-form length | Accepted images | Route B | Route C (+ clips) |
|---|---|---|---|
| 3 min | ~35 | ~$6 | ~$8 |
| 8 min | ~80 | ~$13 | ~$16 |
| 13 min | ~125 | ~$20 | ~$24 |

The Short reuses the long-form's assets, plus about 5 vertical re-frames (~$1), which is included above. Reference packs are a one-off of about $1–2 per character.

**Against the prospective $100/month target:**
The monthly figures come from the route C per-package estimates above, which already include 2× retakes:
- **What's included:** a ~$2 contingency per package for failed jobs (like the test's two timeouts) and one new reference pack a month (~$2).
- **Infrastructure:** $0, since rendering runs in this session and fal has no monthly fee.

| 8 packages a month | Per package | Month |
|---|---|---|
| all ~4 min | ~$8 + $2 | ~$82 |
| even mix of 4–12 min (about 8 min on average) | ~$16 + $2 | ~$146 |
| all ~12 min | ~$22 + $2 | ~$194 |

**At the owner's 4–12 minute mix, 8 packages come to about $145 a month.** That's over the ~$100 target. Options:
- **Fewer packages:** at about $100, it's about 5–6 mixed-length packages a month. The owner has said quality comes first, so fewer packages is the default if the budget holds.
- **Shorter episodes:** keep the mix nearer 4–8 minutes.
- **Cheaper backgrounds:** use the cheaper image model (~$0.04).
- **More reuse:** cut generations by 30% or more through asset reuse. That's likely, because characters and locations recur, but it isn't yet measured.

The real figure is only known after measuring the first full episode.

## Effort at two long-forms a week
This is an estimate, not demonstrated.
- **Claude:** about 4–6 h of session time per package, for generation, QC, layering and the render.
- **Owner:** about 1–1.5 h per package, for one review pass and the listening check.

Commit to two a week only after 2–3 packages are measured.

## The bounded test (needs owner approval)
**A 20-second side-by-side storyboard against V4:**
1. **Anna, night, phone (~10 s).** A reference pack for Anna, an empty bedroom plate, and 3 expression variants (reading, face falling, tear). Layered parallax with phone glow, plus one 5 s image-to-video clip of the tear and her eyes closing.
2. **Bible era: the king and the kneeling servant (~10 s).** A palace plate, references for the king and the servant, 2 pose variants each, and one 5 s clip of the king rising.

**Hard cap: $4.00 total.**
- at most 30 image generations, about $2.40
- at most 4 video clips, about $1.40

The run stops at the cap whatever the result.

**Pass tests (all must pass):**
1. The owner picks the new version over V4 in side-by-side playback, and would show it to a friend.
2. Anna and the king are clearly the same people in every frame.
3. No visible artefacts at phone size.
4. Each 10 s shot has at least 3 visible acting or light changes.
5. The first 2 s grab attention.

**Stop rule:** if test 1 fails, the AI route is dropped. The options then are launching V4, or the illustrator route (a one-off, needs quotes).

**What the test needed from the owner** (both done on 2026-12-04):
- the explicit approval "Approve $4 test"
- a fal API key. It was added through the session's secure credential form, for the hosts `fal.run` and `queue.fal.run`, and was never pasted into chat.

The plan first proposed a separate fal account. The owner chose one shared account with a dedicated key instead.

**Licensing:** check at signup that the fal terms and each model's terms allow commercial use of the outputs. Claude has not verified this.

Free alternatives were considered:
- CPU-run SD1.5 was already rejected.
- No free hosted model of the needed quality is available in this session.

## Owner decisions (2026-12-04)
- **Test approved:** "Approve $4 test". The hard cap of $4.00 and the stop rule above apply.
- **One fal account, shared with Son of a Story.** The owner doesn't want separate accounts, and accepts reloading credit more often. To keep the channels apart:
  - every generation for this channel is logged in `docs/spend-ledger.md`, with date, model, count, price and running total
  - before each paid batch, the account balance is checked, and the batch is skipped if it would leave Son of a Story without credit it needs
- **Episode length:** mixed between 4 and 12 minutes, to test whether length matters.
- **Cadence and budget:** about 8 packages a month, aiming for about $100 a month. At the estimates above (route C: ~$10 for 4 minutes, ~$20 for 12 minutes, so ~$15 on average), 8 packages come to about $120. The test and the first episodes will measure the real figure.
- **Owner's stated condition for raising the budget:** if videos start getting over 10k views. Any increase still needs the owner's explicit yes.

## Test result (2026-12-04)
**Spend:** $1.72 of the $4.00 cap, logged in `docs/spend-ledger.md`. That figure includes $0.70 for two video attempts that failed and may still have been charged.
- 4 images (reference sheets and scene frames) at $0.08
- 2 clips with output (Kling 2.5 Turbo Pro, 5 s) at $0.35

**Files** (`episodes/_lab/ai_test/`):
- `compare_stacked.mp4`: a 19.8 s side-by-side for phone viewing. Top is the current v5 and bottom is the test, with the same v5 narration audio under both.
- `new_storyboard.mp4`: the test on its own.
- `anna_ref.png`, `cast_ref.png`: the reference sheets.
- `anna_a_reading.png`, `king_a.png`: the key frames.
- `anna_clip.mp4`, `king_clip.mp4`: the raw clips.
- `build_compare.sh`: rebuilds both videos.

**My checks (pass tests 2–5).** The owner's preference (test 1) is still to come.
- **Consistency:** pass. The reference sheets carried through: Anna's face, hair and sweater, and the king's and servant's faces and costumes, all hold across their frames and clips.
- **Artefacts at phone size:** none seen in the sampled frames. The scroll's "writing" is illegible squiggles, which is acceptable. A ref sheet came back with text labels; that's fine for a reference, but would be a reject in a shot.
- **Visible acting:** pass.
  - Anna's face falls, a tear forms and rolls, and her eyes close.
  - The king softens, rises and unrolls the scroll toward the servant, who looks up.
- **Opening seconds:** a judgement for the owner.

**Not in the test yet:** the story overlays that V4 has, such as thought bubbles, the "10,000 talents" scroll and captions. In production, the existing engine would layer these on top. The clips also play slightly slowed (×1.2–1.45) to fit the narration, and the holds use a light push.

**Measured against the cost estimates:**
- **Images:** 4 accepted from 4 generations, so retakes were lower than the 2× assumed.
- **Video:** the 2 clips that produced output were both usable on the first try. The 2 failures were a transport problem, now fixed.
- **Caveat:** one test is too small to change the per-package estimates.

**Billing reconciliation:** this session's key has API access only, not billing access, so it can't read fal's invoices. To confirm the real charge, including whether the two timed-out requests were billed, open fal's dashboard, go to Usage, and filter by the key "The Bible, Lived". The ledger will be corrected to match.

**Next, only with owner approval:**
- **Visual direction:** the owner decides first.
- **If the new style is preferred:** I'll propose a shot-by-shot budget to convert ep001. It will reuse the reference sheets and frames already made, the scripture overlays from the existing engine, and native Short re-frames from the same assets.
- **Until then:** no more paid calls and no full re-render. The remaining $2.28 of the test cap stays unspent.

## Owner decision (2026-12-04): keep the current 2D style
**Owner:** "Nah I'm strapped on budget we may have to just keep it as is. Good stories and good narration can win viewers over and many channels have proven with 2D graphics."

- The AI-illustrated route is **not adopted**. No conversion spend; the ep001 quote is closed.
- **Test spend:** stays at $1.72, logged. The remaining cap is released, and the fal key is unused from here on.
- **Ep001 ships in the current style, v5:** B2 voice with the Leah fix.
- **Lesson kept at $0:** pacing (cut frequency, punch-ins, normal-speed motion) matters to the owner. It can be applied in the code engine without spending.
- **Revisit trigger:** the owner's own condition, videos passing 10k views.
- **Pacing (owner, 2026-12-04):** "Some of the cuts and zooms look weird so might better keeping things simple and smooth movement. Doesn't mean I want zero movements... I just don't want a ton of forced cuts and zooms."
  - The fast re-cut style is **not** a template.
  - **House rule:** motion at normal speed, steady and purposeful (character acting, gentle camera drift, environmental life). Cuts and punch-ins only where the story calls for them.
  - Ep001 v5 already follows this, so no pacing pass is planned. A specific odd moment gets fixed only if the owner flags it.

## Owner decision (2026-12-04, later): Balanced tier for ep001; this supersedes "keep the current 2D style"
**Owner:** "No I want the balanced but I think maybe do 6-7 long form episodes around 5-7 min to cut costs and then should be able to create 12-14 shorts out of it per month?"

- **Ep001 is re-made as v6** in the AI-illustrated style, at a $26 hard cap. Actual spend: **$13.17**.
- **Shots:**
  - 66 painted shots.
  - 30 of them move, using Kling Standard 5-second clips played at 1× speed.
  - The rest are stills with one slow, eased camera drift. There are no punch-ins.
  - Scenes change with 0.5 s dissolves.
- **Kept from v5:**
  - the v5 engine frames for the three infographic scenes (the debt math, the "forgiveness is not" list, the steps overview)
  - every scripture card, label and title as a transparent overlay
  - the v5 audio mix, unchanged
- **Jesus is shown from behind or at a distance only.** This is the house rule for depictions.
- **Monthly plan (owner):**
  - 6–7 long-form episodes at 5–7 min, plus 12–14 Shorts cut from them.
  - A target of about $100/month.
  - At ep001's real cost per minute (about $1.30/min for 10 min, including its Short), a 6-minute episode with 2 Shorts comes to about $9–11. Seven a month is about $65–80.
- **Each new episode still needs the owner's go-ahead.** Nothing is published without "Approved to publish".

## Motion balance house rule (owner, 2026-12-05)
**Owner:** "use your judgement to add motion where needed or if there's extended periods of no movement … use this technique for future videos to have a balance for best quality and also be aware of costs".

- **Shorts:** every shot moves. Shorts have about 6–7 shots, so this costs about $1.50–2.25 per Short.
- **Long-form:**
  - **Clips go to:** action and emotional beats, and any shot of about 8 s or longer.
  - **Gentle drift stays on:** short shots under about 3 s, and quiet beats such as a scripture card on screen, prayer or reflection.
- **No long gaps: the 5-second rule** (owner, 2026-12-05, replacing the earlier 15 s limit): "We should never go more than like 5 seconds without some form of motion or animation. That is likely to have people swiping away." Every still picture is on screen for 5 s at most before a cut to a new picture or a moving clip. The cheapest fix comes first:
  - **Extra pictures** ($0.08) at a sentence break inside any still shot longer than 5 s.
  - **Centred clips** (free): when a clip's shot is longer than the clip, `build_track.py` (`STILLMAX`) splits the still time around it instead of putting it all in front.
  - **Continuation clips** ($0.21) only where a shot is still over 5 s after both.
  - Planning check: about one new element every 5 s of painted footage. Diagram scenes are animated already.
- **QC every clip** at mid-point and end, for stray figures, story contradictions, and Jesus's face (always seen from behind or at a distance). Trim with `CLIPMAX` instead of paying for a retake when the start of the clip works.
- **Model:** Kling 2.5 Turbo Standard ($0.21). LTX was tested at half price and rejected for drifting from the style; MiniMax H3 Max Turbo ($0.20) is the backup. See `episodes/_lab/model_test/`.
- **Ep001 5-second pass:** 14 extra pictures plus 1 continuation clip (e1), and 3 picture retakes: $1.57. The longest still is now about 5.3 s.
- **Ep001 result (first pass):** the 14-clip pass ($2.94) broke the cross section's 60 s without motion and the contrast section's 38 s into runs of about 14 s or less.
