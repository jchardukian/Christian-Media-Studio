# QC report: verse v007 (1 Sam 17) and v008 (Mark 1:40–42), 2026-12-09

## STATUS: BLOCKED. No video was produced, because fal.ai has no balance
- The first paid call (pictures h1, h2, k1) got HTTP 403. I made one more attempt (h1 only), after making fal.py keep the error text. fal answered:
  `{"detail":"User is locked. Reason: Exhausted balance. Top up your balance at fal.ai/dashboard/billing."}`
- No picture or clip exists for v007/v008, so there are no masters, review copies, contact sheets or motion audit results yet.
- I did not switch to another provider: api.openai.com and vidIQ are excluded.
- **Owner step:** top up fal.ai at fal.ai/dashboard/billing. The rest of the run is then a few commands (end of this report).

## Paid calls and ledger
| Call | Result | Cost |
|---|---|---|
| image h1, h2, k1 (13:56Z) | 403, refused before a job was created | $0.00 |
| image h1 (retry with error detail) | 403 "Exhausted balance" | $0.00 |

fal.py first booked these four as $0.08 each ("counted conservatively"). fal refused them before any job existed, so I set them to $0 with a note giving the reason. **Ledger total: $7.99** (unchanged; limit for this batch is $11.49; hard cap $13.99). Retakes: none. Planned spend after the top-up is 10 pictures plus 10 clips = $2.90, which takes the ledger to $10.89 and leaves about $0.60 for retakes.

## Done and checked ($0)
| | v007 1 Samuel 17:28–37 | v008 Mark 1:40–42 |
|---|---|---|
| Scripture (`tools/scripture.py`) | 6 quotations OK | 10 OK |
| Narration (Kokoro bm_george, speed 1.06, --tight, as v004–v006) | 44.94 s (inside 36–45 s, but close to the limit) | 41.28 s |
| Mix loudness (`sfx_mix.py`, loudnorm) | −14.2 LUFS integrated, −1.5 dBTP peak | −14.4 LUFS, −1.5 dBTP |
| ASR, aligned (`tools/align_words.py`, faster-whisper small.en) | 124/124 | 108/108 |
| ASR, plain decode of the final mix | 122/124. "paw" was heard as "poor" twice with small.en; medium.en hears "paw" on both the narration and the mix (it is the British voice's vowel). "LORD" is heard as "Lord". "Eliab" is heard as "Eliab". | 108/108 |
| Overlay render (alpha, checked frame by frame on a test background) | Hook "David’s first giant / wasn’t Goliath" (no quotation marks: it is not scripture). Cards show "…With whom … your heart …" (17:28), "You are not able to go against this Philistine …" (17:33), and 17:37 with THE VERSE label. | Hook "He touched him / before he healed him". Cards "Unclean! Unclean!", "…He shall dwell alone. …camp.", "If you want to…", Mark 1:41 with THE VERSE label, "…immediately the leprosy departed from him …" |

Final-video checks still to run after the build: true peak on the final AAC file (use the publish.md oversampled alimiter if it reads above −1 dBTP), duration and 1080x1920, audit_motion, contact sheets, and frame QC.

### Fixes made along the way
1. **v008 sound effect over a word:** the batch-2 `versen` whoosh (0.8 s, starting 0.9 s before each beat) covers the previous beat's last word, because --tight leaves only 0.45 s between beats. ASR on the mix heard "outside of the cow" for "camp". I added a `versen2` event set to `tools/sfx_mix.py` that keeps each whoosh inside the silent gap, and remixed both Shorts with it. v008 is now 108/108. The same overlap exists in v004–v006 as published (their ASR passed); I did not change them.
2. **Mark 1:41 card:** inside the card's “ ”, the inner quotation is shown as ‘I want to. Be made clean.’ (display only; the JSON keeps the WEB's marks, which scripture.py checks). The card was breaking the line after "‘I". A new opt-in `keepQuote` card option now picks a width where no line ends on a lone opening quote.

## Code changes (uncommitted; no commit, push, R2 or Buffer)
- `episodes/verse/ai/shots.py`: V7/V8 are built from the scripts' `shots` (STYLE prefix plus CALM suffix via `C()`). Playback notes are stripped from the clip prompts. Reference pictures keep characters consistent: h1b, h3 and h4 use h1.png (David and Eliab); k2 and k4 use k1.png; k3a and k3b use k1.png plus ep004's R_peter_jesus.png; k1 uses R_peter_jesus.png. Cut times are retimed on the real word timings. `SEQ['7']` gives v007's order with re-used clips: h1 0 → h1b 4.6 → h1@2 9.2 → h2 15.4 → h1b@tail 18.3 → h3 21.5 → h4 26.1. v008: k1 0 → k2 4.6 → k3a 14.5 → k3b 22.4 (cut on "he stretched") → k4 27.9.
- `build_track.py`: adds `id@use` aliases, `shots.SEQ`, and `SPEED` (k3b at 0.85x, frame-blended, forward only, never reversed). NOPP (never played backward): h1b, h1b@tail, h3, k1, k3b. PPLOOP: h4, k2, k4. `CLIPSTART['h1b@tail']=1.44`, the last 3.6 s; check this against the real clip so it lands on "David turns back". v001–v006 plan identically to HEAD (audit output diffed: identical, 0 violations).
- `verse_common.js`: two opt-in additions. A card can give `src: '<script ref>'` to show that card's `display_text`. The `keepQuote` option is described above. v001–v006 give their own `text`, so they are unaffected. No `"style":"label"` card appears in v007/v008, so I did not add it.
- New `v007_overlay.js` and `v008_overlay.js`. `words.py` has highlight words for 7 and 8. `audit_motion.py` defaults now include 7 and 8. `finish.sh` REFS include "1 Samuel 17:28–37" and "Mark 1:40–42".
- `fal.py`: HTTP errors now carry fal's response body, so the ledger records why a call failed.
- `tools/sfx_mix.py`: the `versen2` event set.
- Built (gitignored): `episodes/verse/build/v00{7,8}_{narration.wav,narration_timings.json,words.json,extra.json,music.wav,mix.wav}` and logs. Test overlays are in `episodes/verse/ai/out/v00{7,8}_overlay.mov`; finish.sh re-renders them.

## Things to watch once pictures and clips exist
- In v008 the 1:41 card (20.5–28.1 s) and the dimming cover the k3b touch, as the script intends ("the 1:41 card covers the rest of the hold"). The hand is only fully visible through the dim. If that looks weak, move the card higher (`y`) for that one card; this costs $0.
- Check every frame of k1, k3a and k3b for a head turn by Jesus. Check k1 for only faint pale patches on the forearm, no sores. Check h1, h1b and h3 for David empty-handed with no loaves, and no Goliath anywhere. Check that the h4 staff stays beside David, with no sword or armour.
- The v007 music uses three moods (night/story/warm), because the scene "king" triggers the "story" cue in music.py. v004–v006 used night/warm. This is the same tool, applied automatically.
- v007 runs 44.9 s, 0.1 s under the 45 s limit. If it needs to be shorter, the review's planned cut is "in one line,".

## To finish after the top-up (about $2.90)
```
cd episodes/verse/ai
python3 produce.py images h1 h2 k1          # look at each picture; redo any that is flawed ($0.08)
python3 produce.py images h1b h3 h4 k2 k3a k3b k4
python3 produce.py clips h1 h1b h2 h3 h4 k1 k2 k3a k3b k4
python3 build_track.py 7 && python3 build_track.py 8 && python3 audit_motion.py 7 8
bash finish.sh 7 8                           # -> episodes/verse/build/v007.mp4, v008.mp4 (the masters, as for v004-v006)
python3 contact.py 7 ../../../deliverables/review/verse_v007_contact.png   # and 8
cp ../build/v00N.mp4 ../../../deliverables/review/videos/verse_v00N_v1_review.mp4   # review copies, as for batch 2
```
Note: the v004–v006 masters are `episodes/verse/build/v00N.mp4`. `ai/out/` holds only intermediates (track, overlay, main).
