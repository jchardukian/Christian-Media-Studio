# Cost-effective, realistic AI production for narrative Bible Shorts (checked 2026-12-18)

Scope: voices, lip-sync and talking characters, character consistency, avoiding the "AI look", and a pre-publish QC checklist, for a faceless Bible channel with a budget of about $2–6 per Short. All prices are from pages or search snippets read on **2026-12-18**. "Unverified" means only a third-party or snippet source was found, not a live vendor price page. I made no paid API calls.

Context, from the repo's memory notes (not web research): the skit pilot s001 was rejected because the premade ElevenLabs voice "Adam" sounded like AI. House rules: the owner approves free voice samples before any paid render, every shot in a Short is a moving clip, and every video gets full QC.

## Natural character voices (ElevenLabs options, alternatives, overused premades, arena rankings)

### Takeaway
The stack is one model generation behind. **Eleven v4** came out on 2026-09-28, is on every plan including Creator, and sits near the top of the blind arena rankings. eleven_v3 does not. Fish Audio S3 Pro is roughly tied with v4 at about one fifth of the API price and has a free test tier. Pick voices from the community Voice Library or Voice Design, never the famous premades, and audition every voice free before any lip-sync spend.

### Cited Findings
- **Artificial Analysis Speech Arena (Provider Voice board, blind votes, Elo; page undated, models released up to Dec 2026):**

  | Rank | Model | Elo | API price per 1M characters |
  |---|---|---|---|
  | 1 | Qwen-Audio-3.1-TTS-Plus | 1357 | $19.31 |
  | 2 | Eleven v4 Turbo | 1344 | $40 |
  | 3 | Fish Audio S3 Pro (Dec 2026) | 1343 | $15 |
  | 4 | Eleven v4 | 1340 | $80 |
  | 5 | StepAudio 3 TTS | 1311 | $14 |
  | 6 | MOSS-TTS-2.0-Pro-Preview | 1308 | $2.99 |
  | 7 | Speechify Simba 3.5 | 1297 | $6.58 |
  | 8 | Cartesia Sonic 3.6 | 1296 | $49 |
  | 9 | Gemini 3.8 Flash TTS | 1286 | $16.49 |
  | 11 | Fish Audio Drama 3 | 1279 | $15 |
  | 12 | Inworld Realtime TTS-2 | 1276 | $20.83 |

  Eleven v3 is not in the top 15 any more. — [Artificial Analysis TTS leaderboard](https://artificialanalysis.ai/text-to-speech/leaderboard)
- The top of this board changes often. Fun-Realtime-TTS led in June 2026, with only 24 Elo points across the top five. — [Artificial Analysis article, Jun 2026](https://artificialanalysis.ai/articles/fun-realtime-tts-new-text-to-speech-model-topping-artificial-analysis-leaderboard)
- The Hugging Face TTS Arena is a separate, community-run blind A/B board. — [HF blog: TTS Arena](https://huggingface.co/blog/arena-tts)
- **Eleven v4 (released 2026-09-28):**
  - "Entirely new architecture", broader emotional range, and it reads context, pacing and character from the text.
  - In multi-speaker output, "speakers respond to the context of the conversation, producing more natural dialogue."
  - Follows audio tags and direction prompts "more accurately than prior models".
  - Instant Voice Clones need about 10 seconds of audio; Professional Voice Clones are supported again.
  - Source: [ElevenLabs blog: Eleven v4](https://elevenlabs.io/blog/eleven-v4)
- Both v4 and v4 Turbo are included on every plan. Existing instant and professional clones must be retrained for v4. — [ElevenLabs changelog 2026-09-28](https://elevenlabs.io/docs/changelog/2026/9/28); [TechCrunch](https://techcrunch.com/2026/09/28/elevenlabs-new-v4-speech-model-supports-more-expression-control-and-90-languages/)
- **Current ElevenLabs prompting guide (now written for v4):**
  - "The voice still matters": deliveries already in a voice's training data reproduce more reliably.
  - Ellipses add pauses and weight; capital letters add emphasis.
  - Tags such as [whispers], [sighs] and [sarcastic] direct delivery. Write tags that clearly describe the voice, or the model may read them as sound effects.
  - In dialogue, give each speaker a distinct Voice Library voice ("Speaker 1:" / "Speaker 2:"), and mark overlapping speech with em dashes.
  - Source: [ElevenLabs v3/v4 prompting guide](https://elevenlabs.io/docs/best-practices/prompting/eleven-v3)
- **Stability (v3-era guidance):**
  - Stability is the most important setting. "Creative" is more expressive but more prone to hallucination; "Natural" is the balanced default.
  - Library voices varied more under v3 than under v2.5, so ElevenLabs advised Instant Voice Clones or designed voices for v3.
  - Sources: [ElevenLabs prompting (v3 alpha)](https://cdntest.elevenlabs.io/docs/best-practices/prompting); [ElevenLabs controls](https://elevenlabs.io/docs/best-practices/prompting/controls)
- ElevenLabs's TTS best-practice docs say v3 has no SSML break tags; use punctuation and prompting for pauses. — [ElevenLabs TTS best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices)
- **Overused premades:**
  - ElevenLabs's own help page names Brian, Liam and Adam among the popular voices on TikTok and YouTube. — [ElevenLabs help: popular voices](https://elevenlabs.io/docs/help-center/product/voices/voice-library/what-voices-are-popular-on-tik-tok-you-tube-and-social-media)
  - The Adam page markets it as one of the most recognizable voices on the internet. — [ElevenLabs Adam](https://elevenlabs.io/voice-library/adam)
  - The Voice Library is a collection of community Professional Voice Clones. — [ElevenLabs default voices docs](https://elevenlabs.io/docs/voices/default-voices)
  - One reviewer found community voices "much more natural and unique" (a single opinion). — [NerdyNav review](https://nerdynav.com/elevenlabs-review)
- **Creator plan:** $22/month. Sources give either 121k credits or 100k characters. v3 and Multilingual v2 cost about 1 credit per character. Overage is about $0.22–0.30 per 1k characters. All secondary sources; unverified. — [Zemith](https://www.zemith.com/learn/elevenlabs-pricing); [DEV Community](https://dev.to/techsifted/elevenlabs-pricing-2026-plans-credits-and-api-costs-explained-1549)
- **Fish Audio:**
  - Pay-as-you-go API. `s3-pro-free` is the same S3 Pro model at $0 under fair-use limits, for testing.
  - Voice Design (voice-design-1) costs $0.01 per successful request, and one request can return several candidates.
  - Source: [Fish Audio pricing docs](https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits)
- **Hume Octave:** plans run from $3 to $500 per month, and Octave 1 and 2 are on a $14 tier. These figures come only from Fish Audio's competitor page; unverified. — [Fish vs Hume](https://fish.audio/vs/hume-versus-fish-audio/)

### Inferences
- **Highest-value fix:** switch character dialogue from eleven_v3 to **Eleven v4**. It costs nothing extra on the existing plan, and v4 is about 160+ Elo above v3's former range. That is the cheapest lever on "sounds like AI".
- **Voice selection:**
  - Choose community Voice Library voices with natural, conversational demos and some age or grit (filter for "conversational" or "characters", and listen to several), or generate candidates with Voice Design.
  - Avoid Adam, Brian, Liam and the other famous defaults: viewers have heard them on thousands of TikToks.
  - Generate 2–3 free takes per line at Natural stability and pick the best.
  - Use [sighs], ellipses and short broken sentences. Biblical dialogue written as formal prose sounds read, not spoken.
- **Second opinion for the owner's blind sample test:** Fish Audio S3 Pro, free tier. It is near v4 on the arena and cheaper.
- Kokoro (narrator) is open-weight and not on the provider top board. It is fine for neutral narration, but character lines should come from v4 or Fish.
- Ask a "which sounds human?" question of the owner with free samples first. This matches the memory rule.

### Gaps
- I found no official credit rate for v4 on the Creator plan. The v4 blog does not state one; check in the app.
- The Hugging Face TTS Arena's current standings could not be retrieved.
- I found no Sesame or OpenAI gpt-4o-voice entries in the top 15 of the Artificial Analysis board, and did not research them further. OpenAI is excluded anyway.
- I did not find recent (2025–26) r/ElevenLabs threads about overused voices; the only Reddit thread found is from 2024.

## Lip-sync and talking characters (prices and realism)

### Takeaway
On price, the current Kling AI Avatar v2 Standard ($0.056/s) is already the cheapest image-to-talking-video option on fal. sync.so lipsync-2 ($0.05/s) is the best value for lip-syncing an existing cinematic clip. No independent uncanny-valley head-to-head exists, so the best realism lever is shooting fewer and shorter talking close-ups, not a more expensive model.

### Cited Findings
- **Prices on fal.ai, checked 2026-12-18:**

  | Model | Price | Notes |
  |---|---|---|
  | Kling AI Avatar v2 Standard | $0.0562/s | |
  | Kling AI Avatar v2 Pro | $0.115/s | |
  | OmniHuman / OmniHuman 1.5 | $0.14/s | A third-party blog says $0.16/s for v1.5 (conflict) |
  | Kling LipSync audio-to-video | $0.014 per 5 s increment | Lip-syncs existing video |
  | H3 Max Lip Sync | from $0.05/s | |

  Sources: [fal Kling Avatar v2 Std](https://fal.ai/models/fal-ai/kling-video/ai-avatar/v2/standard); [fal Kling Avatar v2 Pro](https://fal.ai/models/fal-ai/kling-video/ai-avatar/v2/pro); [fal OmniHuman](https://fal.ai/models/fal-ai/bytedance/omnihuman); [picassoia blog](https://blog.picassoia.com/omnihuman-1-5-api-pricing-lip-sync-and-avatar-videos); [fal Kling LipSync](https://fal.ai/models/fal-ai/kling-video/lipsync/audio-to-video); [fal H3 Max Lip Sync](https://fal.ai/h3-max-lip-sync)
- **sync.so:**
  - On fal, lipsync-2 costs $3/min ($0.05/s) and lipsync-2-pro $5/min (about $0.083/s).
  - Direct from sync.so: about $0.04–0.05/s and $0.067–0.083/s, billed per output frame at 25 fps.
  - Sources: [fal sync lipsync v2](https://fal.ai/models/fal-ai/sync-lipsync/v2); [fal lipsync-2-pro](https://fal.ai/models/fal-ai/sync-lipsync/v2/pro); [sync.so pricing](https://sync.so/pricing)
- **Native-audio video on fal:**
  - Veo 3.1 Fast: $0.15/s with audio ($0.10 without), 720p/1080p.
  - Veo 3.1 standard: $0.40/s with audio.
  - Seedance 2.0 at 720p with audio: about $0.30/s (standard), $0.24/s (fast).
  - Sources: [fal Veo 3.1 Fast](https://fal.ai/models/fal-ai/veo3.1/fast); [fal Seedance 2.0 vs Veo 3.1](https://fal.ai/learn/tools/seedance-2-0-vs-veo-3-1)
- **Wan 2.2 Speech-to-Video 14B on fal:** $0.20/s at 720p, $0.15/s at 580p, $0.10/s at 480p (billed at 16 fps). — [fal Wan 2.2 S2V](https://fal.ai/models/fal-ai/wan/v2.2-14b/speech-to-video)
- **Hedra Character-3:**
  - Image plus audio, up to 10 minutes; API from about $0.025/s (snippet-level source, unverified).
  - One Tom's Guide test judged Hedra and Runway better than Kling at lip-sync: "none of them were perfect".
  - Source: [Tom's Guide lip-sync battle](https://www.tomsguide.com/ai/ai-image-video/lip-sync-battle-i-put-3-leading-ai-video-tools-to-the-test)
- Most 2026 lip-sync "comparisons" are vendor content (VEED, Dreamina/CapCut, PixVerse, Kling) that rank their own product first. — [VEED](https://www.veed.io/learn/best-lipsync-api); [Kling blog](https://kling.ai/blog/best-lip-sync-video-ai)
- The Artificial Analysis Video Arena has text-to-video and image-to-video boards with a with/without-audio toggle, but the rankings did not load in my fetch. — [AA Video Arena](https://artificialanalysis.ai/text-to-video/arena?tab=leaderboard)

### Inferences
- **Example cost of one Short** (about 35 s; my arithmetic from the prices above):
  - 3 talking shots × 3 s = 9 s on Kling Avatar v2 Std ≈ $0.51.
  - Same 9 s on OmniHuman ≈ $1.26.
  - Same 9 s on sync lipsync-2 over existing cinematic clips ≈ $0.45, plus the clip cost.
  - B-roll (~26 s on Kling/MiniMax image-to-video) is likely the larger share; check current per-clip prices.
  - $2–6 per Short is realistic if talking time stays under about 10 s.
- **Two-step pipeline for realism:**
  1. Generate the character shot as a normal cinematic image-to-video clip (natural motion, camera, environment).
  2. Run sync lipsync-2 on just the speaking part.
  This tends to look less "avatar-like" than a static portrait animated by an avatar model, which often has a locked camera and a bobbing head. Avatar models are best for a single frontal medium close-up. Inference from model design; not tested.
- Veo 3.1 Fast with native audio ($1.20 per 8 s clip) can produce dialogue and voice in one step, but you lose control of the chosen voice. That conflicts with the rule that the owner approves the voice first, so use it for crowd or ambient lines only.
- Before standardizing on one model, A/B test on the same 3 s line: Kling Avatar Std vs OmniHuman 1.5 vs lipsync-2 over a Kling clip. Total cost is about $0.70. This needs owner approval as a spend.

### Gaps
- No independent, recent blind ranking of lip-sync realism was found.
- No price was found for Hedra's direct API, Seedance audio-driven or reference-audio mode, or InfiniteTalk on fal.
- The Artificial Analysis video arena rankings could not be retrieved.

## Character consistency and period-accurate costume

### Takeaway
Lock each character as a reference sheet first: face, three-quarter and full-body in costume, made with a multi-reference image model such as Nano Banana Pro or Kling's element-based image model. Make every shot's start frame from those references, then animate image-to-video. Use Flux Kontext-style editing only for targeted fixes such as costume or prop changes.

### Cited Findings
- **img.ly consistency benchmark** (one character across three scenes): Nano Banana Pro 3.89/5, FLUX.2 [pro] 3.75/5. — [img.ly consistency findings](https://img.ly/ai-benchmarks/findings/consistency.md)
- Kling's o3 image model keeps up to 3 defined elements (characters or objects) identical across separate generations. — [Coverr: Kling o3 element consistency](https://coverr.co/blog/kling-o3-image-ai-model-element-consistency-2026)
- Flux Kontext edits only the region you target, so face, hair and pose stay locked. That makes it useful for outfit swaps on an established character. — [Martini: consistent AI character](https://martini.art/en/blog/how-to-build-consistent-ai-character)
- Vendor-leaning comparison: Nano Banana Pro is strongest for single-character work; Kling leans toward multi-element narrative. — [Coverr](https://coverr.co/blog/kling-o3-image-ai-model-element-consistency-2026); [Higgsfield](https://higgsfield.ai/blog/tools-for-consistent-ai-characters)

### Inferences
- **Per-character pack:** for each recurring character (Pharisee, Peter, and so on), keep in the asset library:
  - a reference sheet;
  - a fixed text descriptor, used word-for-word in every prompt;
  - an approved voice ID.
  This matches the owner's asset-library-reuse goal.
- **Period costume prompts:** name concrete items, such as undyed or earth-tone wool tunic, mantle or cloak, simple leather sandals, head covering, and phylactery or tassels for a Pharisee. Add negatives: no modern fabrics or zippers, no Renaissance or European dress, no shiny satin. Check one reference image against a scholarly source on 1st-century Judean dress before locking it.

### Gaps
- No source found on LoRA training cost on fal for this use, or on Kling video "elements" pricing.
- No authoritative source was gathered on 1st-century Judean costume; this needs a separate fact-check under the house rule of double-checking accuracy.

## Avoiding the "AI look" (what makes footage read as filmed)

### Takeaway
Raw AI clips look too clean, too sharp, over-saturated and plastic. Finish every clip the same way:
- light grade (LUT at 50–70%);
- subtle 35 mm grain (8–15% opacity), added after any upscale;
- a slight softening pass;
- dense real-sounding ambience and foley;
- few, short talking close-ups.

### Cited Findings
- Raw AI output is "too clean and over-sharp" with "overcooked saturation and clinical neutrals". — [invideo: post-production](https://invideo.io/blog/ai-video-post-production/)
- Grain at 8–15% opacity reads as film, but visible grain reads as an effect. Apply LUTs at 50–70%, never full strength. — [invideo: LUTs and film grain](https://invideo.io/blog/luts-film-grain-ai-video/)
- Grain added before an upscale turns into smeared blotches, so add grain last, after upscaling. — [invideo: post-production pipeline](https://invideo.io/blog/ai-video-post-production-pipeline/)
- The order is disputed (grade, grain, soften vs upscale, correct, grade, blur and grain). — [invideo FAQ](https://invideo.io/faq/what-is-the-correct-post-production-order-for-ai/)
- **Common giveaways:**
  - unmotivated light;
  - excessive camera motion;
  - object geometry that changes;
  - unstable faces;
  - every material sharing the same texture.
  Source: [Dreamina: make AI video look filmed](https://dreamina.capcut.com/ai-video/make-ai-video-look-filmed)
- Continuous ambient sound signals a physically present environment, so add sound that explains the space. Don't sharpen faces until they look synthetic. — [invideo FAQ: sound design](https://invideo.io/faq/does-sound-design-make-ai-generated-footage-feel-more/)
- Build one base look for the whole project and test the grade on a few frames before spending credits. — [invideo: AI color grading](https://invideo.io/blogs/ai-color-grading/)
- Caveat: nearly all of this guidance comes from vendors (invideo, CapCut/Dreamina).

### Inferences
- **Practical recipe for this channel (ffmpeg, free):**
  - one shared LUT or curves for the series;
  - `noise=alls=6:allf=t` or a grain overlay at low opacity;
  - slight `unsharp` with negative amount, or `gblur sigma≈0.4`.
- **Shots:**
  - 1.5–3 s shots in Shorts;
  - motivated light in prompts (oil lamp, low sun, window light), plus "natural skin texture, pores" and negatives such as "plastic skin, glossy, airbrushed";
  - handheld or slow push-in instead of drone sweeps;
  - talking faces at most about 30% of the runtime, with reaction shots, hands and environment carrying the rest.
- **Sound:** layer wind, distant crowd, sandals on stone and cloth rustle under the dialogue. Dry TTS over silence is a major "AI" tell. Keep music low under speech, and keep the existing 2–3 chime limit.

### Gaps
- No independent study links these techniques to retention. Evidence is practitioner and vendor guidance only.
- No specific breakdowns of top faith-niche AI channels' workflows were found in this pass.

## QC checklist for AI artifacts before publishing

### Takeaway
Add an AI-artifact pass to the existing QC (scripture, text, loudness, motion audit). It should be frame-level for visuals and blind-listen for voices.

### Cited Findings
- The artifact categories to check come from the sources above: unstable faces, changing geometry, unmotivated light, same-texture materials, over-sharp or plastic skin. — [Dreamina](https://dreamina.capcut.com/ai-video/make-ai-video-look-filmed); [invideo](https://invideo.io/faq/why-does-ai-generated-video-look-plasticky-or-fake-and/)
- In v3, the "Creative" stability mode is prone to hallucinations (mispronunciations, extra sounds), so takes need checking. — [ElevenLabs prompting (v3)](https://cdntest.elevenlabs.io/docs/best-practices/prompting)

### Inferences (proposed checklist)
1. **Hands:** finger count, merging fingers, hands passing through objects or robes. Scrub at half speed.
2. **Faces and teeth:**
   - teeth count and shape that change between frames;
   - tongue or teeth smearing on open vowels;
   - identity drift against the reference sheet;
   - blinking that is missing or too frequent;
   - eyes that don't track.
3. **Mouth shapes:**
   - lips closed on B/M/P sounds;
   - no mouth movement in silences;
   - lip-sync within about 2 frames;
   - no "mumbling" after the line ends.
4. **Text in the image:** any generated signage, scrolls or Hebrew or Greek letters. Blur or replace them, since gibberish script reads as AI and hurts credibility.
5. **Physics and continuity:**
   - extra or duplicated people;
   - objects popping in or out;
   - costume or prop changes between shots;
   - modern items;
   - lighting direction consistent across cuts.
6. **Skin and light:** no waxy or plastic skin or glow; the grain and grade preset is applied.
7. **Voice prosody (blind listen without picture, at 1x):**
   - stress lands on the right word;
   - natural pauses, with no machine-even rhythm;
   - no metallic sibilance or breath artifacts;
   - names (Nicodemus, Gethsemane) pronounced right; use IPA or phoneme tags in v4 if needed;
   - emotional tone fits the line;
   - each character sounds distinct and is not a famous premade.
8. **Audio bed:** ambience is continuous across cuts, foley matches on-screen actions, and there are no dead silences under dialogue.
9. **Final "AI tell" pass:** watch once on a phone at full speed and note anything that feels off in the first 3 s. That is when swipe decisions happen.

### Gaps
- No published industry-standard AI-artifact QC checklist was found. The checklist above is synthesized from the artifact categories in the sources and the channel's existing QC rule.
