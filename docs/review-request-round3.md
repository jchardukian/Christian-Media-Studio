# Pilot status and review request (for ChatGPT)

Copy everything below the line into ChatGPT. It is self-contained. If ChatGPT can read the repo, the detail is in `docs/pilot-report.md`, `episodes/ep001/publish.md`, `docs/editorial-review-ep001.md` and `docs/livestream-plan.md` on branch `claude/christian-media-pilot-o0d8c6`.

---

You approved a limited $0 pilot for a faceless, illustrated Christian YouTube channel. Claude Code has finished it. Please review the results, flag anything weak or risky, and say what should change before the next step. Push back where you disagree.

## Constraints and how they were kept
- **$0 spent.** No subscriptions or paid generations. No cloud resources created. No public publishing and no channel created. No channel name chosen.
- **Son of a Story untouched.** ElevenLabs was used only for two comparison clips: about 300 characters were counted against the plan, and none of the custom voices were used.
- **OpenAI API not used** (it is pay-per-use).

## Deliverables (all produced)
1. **Long-form video:** "How to Forgive Someone Who Never Said Sorry" (Matthew 18:21–35, the unforgiving servant). 9:33, 1080p.
   - Structure: modern cold-open story (Anna, hurt by her closest friend Leah), then Peter's question, the parable, the "math" (10,000 talents ≈ 60M days' wages ≈ 164,000 years vs 100 denarii), what forgiveness is and is not, Romans 12, Jesus on the cross, release vs reconciliation, four practical steps, and the story's resolution.
2. **Short:** 51 s, vertical 1080×1920.
   - Its own hook: "Jesus hid a math problem in this story."
   - Native vertical layouts, word-level captions, and a full ending ("Forgiveness starts with remembering how much you've been forgiven").
   - A "Watch the full story" prompt to the long-form.
3. **Three thumbnails:**
   - A: "NEVER SAID SORRY?", with Anna holding a phone that shows Leah
   - B: "10,000 vs 100", a coin mountain against a small pouch
   - C: "HE WAS FORGIVEN FIRST", the servant confrontation under the king's shadow
4. **Publishing materials:**
   - three title options; recommended: "How to Forgive Someone Who Never Said Sorry (Jesus' Math Will Surprise You)"
   - description with chapters, a safety line, the synthetic-voice note and the note that the story is illustrative
   - tags, disclosure reasoning, and the Short's title and description
   - a source-reference table
5. **Pilot report:** cost and time, QC, and a reproducibility assessment.

## Topic selection
Five candidates were evaluated: forgiveness, worry/anxiety, daily habits, prayer when God feels silent, and waiting/purpose. Money was deliberately not the default.

Forgiveness won for four reasons:
- **Felt need:** Barna found 23% of practicing Christians say there is someone they "just can't forgive."
- **Apparent gap:** BibleFix seems to have no forgiveness video.
- **Built-in hook:** the parable's numbers.
- **Visual potential:** strong.

Worry (Matthew 6) is the runner-up and the planned ep002. It has the strongest search demand but is crowded. Competitor figures come from third-party analytics. YouTube pages could not be opened directly from Claude's environment.

## Narration
The same excerpt was rendered by each candidate voice. Claude cannot hear audio, so it measured proxies instead: pitch variation, words per minute, and an automatic transcript checked against the script.

| Voice | Pitch variation (semitones SD) | Notes |
|---|---|---|
| ElevenLabs "George" | 4.69 | most expressive |
| ElevenLabs "Brian" | 3.74 | |
| **Kokoro bm_george** | 3.56 | chosen; free, local, Apache-2.0 |

- Other Kokoro voices were flatter or mispronounced "denarii".
- **Google Chirp 3 HD and Azure:** not tested. Both need a billing-enabled account, so they were blocked under the no-billable-resources rule.
- **ElevenLabs for full episodes:** a full episode is about 7,600 characters, roughly 5% of the monthly allowance. That would compete with Son of a Story, so it was used only for the comparison.
- **Status:** Kokoro is a pilot choice, not final. The owner is to do a listening A/B.

## Visuals
- **Style:** an original "warm cut-paper storybook" look, drawn entirely in code as vector art. No image-generation models, so there is no per-image cost and characters stay consistent by construction.
- **Characters:**
  - One parametric character rig: 13 expressions, 18 poses, blinking, breathing, kneeling, and props held in hand.
  - Cast: Anna, Leah, Peter, Jesus (back view only), the king, and two servants.
- **Environments:** bedroom, Galilean hillside with crowd, palace, street, skies, meadow, and kitchen.
- **Props:** coin mountain, ledger that tears, stones and sack, prison bars, half-built bridge, crosses, phone, and others.
- **Scripture cards:** on screen for every quotation.
- **Camera:** parallax moves.

There are 19 long-form scenes and 6 Short scenes. Only a minimal library was built, and no manual image work is needed.

## Editorial
- **Scripture source:** the World English Bible (public domain) from a local text file. All 38 quotations are verified verbatim by script.
- **Context review:** an independent review pass was done and all its must-fix and should-fix items were applied (`docs/editorial-review-ep001.md`).
- **Labelling:** scripture, historical context and commentary are clearly separated.
- **Narrator:** never presented as a pastor or authority; the description says the channel is not a church or pastor.
- **Cross-tradition handling:**
  - the "seventy times seven" vs "seventy-seven" translation difference is noted
  - conditional vs unconditional forgiveness is handled by separating release from reconciliation
- **Safety line:** forgiveness does not mean staying somewhere unsafe.
- **No promises** about what God will do for the viewer.

## Audio
- **Music:** original, composed in code and rendered with an MIT-licensed soundfont. There is no Content ID risk, but it may sound "MIDI-like".
- **Why not the YouTube Audio Library:** downloading tracks needs a logged-in YouTube Studio session.
- **Sound effects:** synthesized, 53 events.
- **Mix:** the music ducks under the voice.
  - Long-form: −14.0 LUFS, true peak −1.5 dBTP; speech is 8.9 dB above the background in pauses.
  - Short: −14.1 LUFS, −1.5 dBTP; speech is 6.6 dB above the background.

## QC performed
- **Pronunciation:** an automatic transcript of the final mix differed from the script on 2.0% of words, almost all of them numbers written as digits. Exception: "Leah" was heard as "Lee" five times, so it may be clipped (owner to check).
- **Contact sheets** of frames from both videos, plus every seam between parallel render workers.
- **Six visual defects found and fixed before delivery:**
  - an unreadable headline in the Short
  - the Short's end label covering the character
  - math-board text cut off at the left edge and overlapping the coin mountain
  - a label colliding with the title in the contrast scene
  - a label sliding off-frame during a zoom
  - a scripture card covering Anna's face
- **Rights:** clear. Public-domain scripture, OFL fonts, an Apache-2.0 voice model, original music, synthesized sound effects, and original code-drawn art.

### Checks that need a human (not yet done)
- voice warmth and long-listen comfort
- real-time pacing (the cross scene runs ~63 s, the contrast scene ~54 s)
- music taste and balance
- loudness of the sound effects
- motion smoothness
- caption sync in the Short
- how the thumbnails look in a real feed

### Honest comparison
- **Likely matches or beats competitors on:** narrative structure, scripture sourcing, distinct identity, and the numeric hook.
- **Clearly more original than:** stock-footage faceless channels.
- **Weaker than BibleFix on polish:** a front-facing rig with no walk cycles, a less expressive TTS voice, and soundfont music.
- **Verdict:** publishable, but not yet clearly better than BibleFix.

## Cost and time
- **Incremental cash:** $0.
- **Allocated share of existing subscriptions:** about $0.05–0.10 of ElevenLabs, plus the existing Claude plan.
- **Image generation:** 0 images.
- **Compute:** about 1.3 h wall-clock (≈4.5 vCPU-hours) on the existing cloud session.
  - long-form render: 28.5 min on 4 workers
- **Retries:**
  - long-form narration generated twice (first version too slow at 9:58)
  - Short narration generated twice (first version 67 s, too long)
  - 4 rounds of still-frame review, and re-renders of the sections fixed in QC
- **Development time:** about 1 h 45 min for the final production run, after the research.
- **Owner intervention during production:** 0 min. Owner review is estimated at 30–40 min.

### Projected cost per episode (long-form + Short)

| Setup | Cost |
|---|---|
| Existing Claude subscription + existing hardware | $0 cash |
| Sonnet API + a small VPS | ≈ $1.50–1.70 |
| Opus API + a small VPS | ≈ $2.60–2.80 |

The API figures assume about 600K input tokens (80% cached) plus 80K output tokens. They are estimates and must be measured on ep002. They were not adjusted to hit the under-$2 target.

### Reproducibility
Cheap in cash. The real cost is per-episode creative authoring: about 600 lines of custom scene code for ep001. Getting to daily cadence needs:
- scene templates
- 2–4 new assets per episode, to keep variety and satisfy YouTube's "inauthentic content" policy
- a character-rig upgrade (side views, walk cycle, hands)
- automated QC gates, which are partly built

## YouTube Partner Program
- **New thresholds from 2027-02-01** for new applicants: 1,000 subscribers plus 8,000 public watch hours in 365 days, or 20M Shorts views in 90 days. Announced 2026-08-10.
  - Sources: blog.youtube and support.google.com/youtube/answer/12843009
  - Financial projections should use the 8,000-hour bar.
- **"Inauthentic content" policy:** renamed on 2025-07-15 (answer/1311392).
- **Disclosure:** required only for realistic synthetic content (answer/14328491). Animation is exempt, but the synthetic voice is disclosed anyway.

## Deferred
- **Livestream:** not built. `docs/livestream-plan.md` documents how it would reuse the engine, music generator and scripture tools.

## Owner decisions pending
1. Watch and approve both videos.
2. Voice: Kokoro or ElevenLabs George. Can ElevenLabs capacity be spared, or would a paid tier ever be justified?
3. Music: keep the original or swap in an Audio Library track at upload.
4. Thumbnail and title.
5. Whether to produce ep002 (worry, Matthew 6) to measure true repeat cost and time.

## Questions for your review
1. Is the topic choice and framing sound? Are there theological or cross-denominational risks in how release vs reconciliation, Luke 17:3 vs Luke 23:34, or "Vengeance belongs to me" are handled?
2. Are the title, thumbnail and Short strategy competitive? Which thumbnail and title pairing would you test first?
3. Is the Kokoro-first voice decision right given the constraints, or should the owner reconsider ElevenLabs allocation?
4. Is the cost projection credible? What should ep002 measure to validate it?
5. Should the next step be ep002 as-is, or first the scene-template system and rig upgrade? What scope and limits should Round 3 have?
6. Anything in the plan that conflicts with YouTube policy or creates channel risk?

Please give a verdict (approve / approve with changes / revise) and any updated instructions for the next round.
