# s001 "The Pharisee Arrives at Heaven's Gate": DRAFT publish pack (not uploaded, not scheduled)

**Approval:** owner, 2026-12-17: "Test the $6 skit idea on something that could go viral… with a STRONG hook. I don't want to just create skits of anything." Hard cap $6.00 incl. retries (fal.py CAP 53.97 = 47.97 + 6.00).

**Masters**
- YouTube: `deliverables/review/videos/skit_s001_pharisee_taxcollector.mp4` (57.9 s, 49.1 MB, SHA256 `d6d4379539470706fb96be5ce6eda550010f7a5cf538623f5a05c286fb78ddba`), ends "Subscribe for more Bible stories".
- TikTok: `deliverables/review/videos/skit_s001_pharisee_taxcollector_tt.mp4` (57.6 s, 49.0 MB, SHA256 `975f0f9c73a9920239e1385190ef41929a33ac4b3c5b31c7236f4fb6e79bce17`), ends "Follow for more Bible stories".
- Cover: `cover.jpg` ("I FAST TWICE A WEEK. OPEN THE GATE." over the Pharisee). Contact sheet `contact.jpg`, lip-sync check `lipsync_check.jpg`, QC `qc.json`, sources `sources.md`.

**Hook / title / cover (one promise):** frame 0 is the Pharisee slapping the gatekeeper's ledger; his first words (0.5 s) are "I fast twice a week. I give tithes of all that I get. Open the gate." The same line is the on-screen hook title and the cover. The title promises a Pharisee at heaven's gate; the payoff is the gate opening for the tax collector instead.

## Titles (pick one)
1. **The Pharisee Arrives at Heaven's Gate #shorts** (recommended: same story-beat shape as the 1.8M skit)
2. The Proud Pharisee Tries to Enter Heaven #shorts
3. "I Fast Twice a Week. Open the Gate." #shorts
4. The Pharisee and the Tax Collector at Heaven's Gate #shorts

## YouTube description
An imagined dramatization of Jesus' parable in Luke 18:9–14. In the Bible, the story takes place in the temple: two men go up to pray, and Jesus says the tax collector "went down to his house justified rather than the other." The heaven's gate, the gatekeeper and his words are not in Scripture; they are our picture of that verdict.

The Pharisee's and the tax collector's words are quoted from the World English Bible (Luke 18:11–13), and the ending is Jesus' own conclusion (Luke 18:14).

Would your answer start with "because I…" or "God, be merciful to me"?

Read it: Luke 18:9–14.
Made with AI images, AI video and AI voices. Narration voice is synthetic.

#shorts #bible #jesus #parable #biblestory #christian #faith #grace

**AI label:** YouTube "Altered or synthetic content" = **Yes**.

## Tags
bible story, parable of the pharisee and the tax collector, luke 18, pharisee and tax collector, heaven's gate, jesus parables, grace not works, humility, bible shorts, christian shorts, ai bible, bible dramatization

## TikTok caption
He listed everything he'd done. The other man only asked for mercy. An imagined dramatization of Jesus' parable, Luke 18:9–14 (in the Bible it happens in the temple). Would your answer start with "because I…"? #bible #jesus #parable #christian #faith #fyp
**TikTok "AI-generated content" label: ON.**

## Cost (ledger `episodes/verse/ai/ledger.json`, tags `s001_*`)
| Item | Count | $ |
|---|---|---|
| Character and scene stills ($0.08) | 8 (3 characters, 2 close-up re-shots, hook, wide, gate) | 0.64 |
| Talking shots, lip-synced (per output second) | 8 lines, 39.5 s of output | 2.50 (booked conservatively at whole seconds; list price for 39.5 s is about $2.22) |
| B-roll, 5 s image-to-video ($0.21) | 5 | 1.05 |
| B-roll, 10 s image-to-video ($0.42) | 1 (gate opening) | 0.42 |
| Voices (ElevenLabs, plan allowance, ~2 × 500 chars) | 16 takes | 0.00 |
| **Total** | 22 paid calls, no failures | **4.61 of the $6.00 cap** |

Ledger total now $52.58 (cap 53.97; $1.39 of the approval unused). New paid calls need a new owner approval.

## Weak spots
- The hook clip shows the Pharisee's face only at the frame edge (the slap is the point); pages fly in the clip, which is a bit busy.
- The Pharisee looks down while praying 18:11 (reads as praying, less as sneering). His prayer shawl is over his head in close-ups but not in the hook and wide shots.
- Character voices are American while the narrator is British (the channel voice); intended contrast, but worth hearing.
- Talking shots are 720p upscaled to 1080p; slightly softer than the B-roll.
- The second half of the gate clip (under the scripture card) has a slightly odd, flat gate; it is dimmed under the card.
- The last 0.6 s under the end card holds the last frame (blurred and drifting).
- Nobody has listened to it yet: the voice takes were chosen by speech recognition and levels, not by ear. The owner should listen to the performances, especially the tax collector's line.
- Format risk: TTT just ran several heaven's-gate skits; ours uses a different parable and gatekeeper, but the setting is the same.

## Rebuild ($0)
`cd episodes/skits/s001_pharisee_taxcollector/ai && python3 voices.py prep && python3 voices.py narrator && python3 build.py all` (paid assets in `ai/img` and `ai/clip`; `shots.py` would skip them). Contact sheets: `python3 contact.py VIDEO OUT.png [STEP] [times]`.

## Owner feedback (2026-12-18)
"The guy with the blue shirt sounds like AI. The audio for the others sounds good." The Pharisee's voice was the ElevenLabs premade "Adam". Owner on a paid re-voice: "Let's stop throwing money down the drain." **No further spend on s001.** It is not scheduled. From now on, every character voice is approved by ear (free samples) before any paid render.
