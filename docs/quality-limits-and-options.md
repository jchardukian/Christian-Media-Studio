# Quality limits of the $0 pipeline, and the cheapest fixes

Written 2026-12-03, after the R1 visual pass, in response to the owner's direction: "If the free production approach creates a meaningful quality limitation, identify the limitation and recommend the most cost-effective alternative before spending anything."

**Nothing here has been bought or trialled.** Prices are from third-party summaries found on 2026-12-03 that disagree with each other, so check them on the vendor's own page before any decision.

## Summary

| Area | Limit today | Does it stop us reaching 8.5/10? | Cheapest fix | Cash |
|---|---|---|---|---|
| Character art and animation | One code-drawn body template; the rig moves, but the drawing is simple | **Yes. This is the main ceiling.** | A professionally designed character pack (layered SVG) plugged into the existing rig | one-off, owner to quote |
| Narration | Kokoro TTS is clear but flat next to ElevenLabs | **Probably**, pending the owner's listening test | 1. Owner A/B (free). 2. If ElevenLabs wins, a capacity plan *separate from* Son of a Story's | ~$6–22/month |
| Music | Original score played on a General MIDI soundfont, so it can sound "MIDI-like" | Moderately | 1. YouTube Audio Library via an existing Studio login (free; check its terms). 2. A library subscription | $0, or ~$10–15/month |
| Thumbnails | Same art ceiling as the characters | Partly | Comes with the character pack | — |
| Listening QC | Claude cannot hear audio | Yes: a release gate, not a cost item | Owner listening pass, ~20 min per episode | owner time |

## 1. Character art and animation (the main limit)

**What the R1 pass fixed at $0:**
- **Faces:** eyes with iris, lids, tears and squint; tapered brows; a mouth with teeth.
- **Angles and hands:** three-quarter turns with depth, and five hand shapes.
- **Light:** directional light with a rim on face and body.
- **Acting:** smooth expression and pose blending, timed to the narration's sentences.
- **Staging:** richer environments with props, hanging lamps, light shafts, foreground depth and a dusk street.

**What remains:**
- Every character is the same body template with different colours and hair.
- There is no true profile, walk cycle, overlapping cloth or finger-level hand acting.
- The drawing style is geometric. Next to a hand-designed channel like BibleFix, our characters read as "well-animated simple shapes", not as designed characters.

Code can keep improving motion, but it cannot supply strong character *design*. That needs an illustrator.

**My honest score now:** roughly 7–7.5/10 on the four focus scenes, up from ~5.5 in v2. These are my estimates; the reviewer and owner should score from the evidence. More code-only polish should add perhaps half a point. I don't expect 8.5 from code-drawn art.

**Options:**

| Option | What it gives | Cost profile | Risk |
|---|---|---|---|
| **A. Commission a character pack** (recommended) | A designer draws the recurring cast and 2–3 hero environments as layered SVG parts (head, brows, eyes, mouths, hands, arms, torso, robes). We swap these into the existing rig, so all the motion, lighting and timing work is kept. | One-off. Freelance quotes vary widely; get 2–3 quotes for a defined part list. | Needs a clear brief, and possibly an integration week. Gives exclusive original IP, with no per-episode cost. |
| B. Commercial 2D animation software (e.g. Cartoon Animator or Moho) with bought character packs | Proper bone rigs, lip sync, walk cycles | A licence plus packs, and per-episode manual animation time | Stock characters look generic and other channels use them, which weakens a distinct identity. Adds manual hours per video. |
| C. AI image/video generation | Detailed, painterly frames | Per-generation fees, and many retries for consistency | Characters drift between shots, and a third party's policy and pricing apply. A weaker fit for "inauthentic content" scrutiny than original rigged art. |

**Recommendation:** Option A. It is the only one that raises the quality ceiling while keeping the per-episode cost at $0. It also serves both channels if the owner wants a shared house style. Before spending, I would write the brief and part list (free) so quotes can be compared.

## 2. Narration

- **The gap:** ElevenLabs voices measured more expressive (pitch SD 4.69 vs Kokoro 3.56). Claude cannot judge warmth by ear.
- **First step ($0):** the owner listens to `deliverables/voice-samples/` and decides.
- **Volume:** a long-form episode plus its Short is about 8,500 characters.
  - one video per week ≈ 35,000 characters/month
  - three per week ≈ 105,000 characters/month
- **If ElevenLabs wins:** don't draw on Son of a Story's allowance. Reported plan prices:
  - Starter ~$6/month, ~30k characters (~3–4 episodes)
  - Creator ~$22/month, ~100k+ characters (~11–12 episodes)

  Upgrading the existing account instead may be cheaper, depending on its current tier. The owner knows that tier; I don't.
- **Not tested:** Google Chirp 3 HD and Azure, because both need billing-enabled accounts. Neither is recommended over ElevenLabs without a listening test.

## 3. Music

- **The gap:** the score is original and fits the emotional beats, but the General MIDI instruments are thin. That is most noticeable in sustained strings and piano.
- **Cheapest fix ($0):**
  - download a few emotionally fitting tracks from the YouTube Audio Library with the owner's existing Studio login
  - check the library's terms for use on a different channel before relying on it
  - this also removes the open AI-music disclosure question
- **Paid fix:** a music library subscription (e.g. Epidemic Sound, reported at ~$10–15/month for a personal plan that clears linked channels).
  - Licence terms tie clearance to linked channels.
  - A new channel would need linking once it exists.

## 4. What I would do, in order

1. **Free, now:**
   - the owner does the voice A/B and watches v3
   - ChatGPT reviews the before/after evidence
2. **Free, next:** a character-pack brief with the part list, the style references (original, not copying any channel) and the rig integration spec, ready to collect quotes.
3. **Owner decides on spending:**
   - the character pack (one-off)
   - a narration plan, only if ElevenLabs wins
   - a music library, only if the Audio Library is not usable

Episode 002 stays on hold until the revised creative standard is reviewed, as the owner directed.

## Sources (prices reported by third parties; verify before buying)
- ElevenLabs: <https://elevenlabs.io/pricing/api>; summaries at <https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549> and <https://eesel.ai/blog/elevenlabs-pricing>
- Epidemic Sound: <https://www.epidemicsound.com/our-plans/personal-subscription/>; summary at <https://www.creatorstackclub.com/software/epidemic-sound>
