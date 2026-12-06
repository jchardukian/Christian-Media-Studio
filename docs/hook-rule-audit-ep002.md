# Hook rule audit: ep002 (2026-12-06)

**Owner rule (2026-12-06):** "The first 5-10 seconds of the videos are crucial and should always be animation … If you're going to have any pictures at all they shouldn't be on screen longer than 5 seconds before the next animation and they shouldn't come for the first 10 seconds of every video." The hook must be strong in both audio and animation.

In this rule, "animation" means a real moving clip. A slow camera drift over a still picture counts as a picture.

The checker is `episodes/ep002/ai/audit_motion.py`. It reads the shot plan and reports any still pictures in the first 10 s, plus every stretch of stills longer than 5 s after that.

## ep002 as built (v1)
| Video | Real animation | Stills in first 10 s | Picture stretches over 5 s |
|---|---|---|---|
| Long-form (6:02) | 64 s (18%) | m1 last frame 5.0–6.0 s, m2 6.0–10.0 s | 9 stretches, 254 s in total; the longest is 73 s (1:54–3:07) |
| Short 1 (31 s) | 15 s (49%) | q2, q3 (5.1–10.0 s) | 1 (6.2 s) |
| Short 2 (39 s) | 15 s (38%) | k2, k3 (5.0–8.3 s) | 2 (11.2 s and 9.9 s) |

## Fewest new clips that pass
These clips would be made from pictures ep002 already has, so no new pictures are needed. For shots longer than 5 s, the clip plays forward, then in reverse, to cover up to 10 s. Where reverse motion looks wrong (walking, pouring), a 10 s clip is used instead.

| Video | New clips | Shots |
|---|---|---|
| Long-form | 32 | m2 (hook), h1, b4, p5, s6, w2, n4, h5, m5, n7, a7, h3, a3, r2, n2, p3, c3, w4, b3, f3, n5, s5, l2, m3, r3, s1, s9, n8, m6, p4, w3, c6 |
| Short 1 | 3 | q2, q3 (hook), q5 |
| Short 2 | 3 | k2 (hook), k5, k9 |

**Cost:** 38 × $0.21 = $7.98, plus about $1–2 for 10 s clips where reverse playback doesn't work, so about $9–10. That brings ep002 from $10.24 to about $19–20: inside the $26 cap authorized for ep002, but above the $12 target I set myself.

**Hook-only fix:** 4 clips (m2, q2, q3, k2) at $0.84. This makes the first 10 s of all three videos fully animated. The rest of the rule would then apply from ep003 onward.

**Audio for the hook (no cost):** a sound cue at 0:00 for each video, with the music starting under the first line:
- Long-form: a clock ticking and a phone buzzing.
- Short 1: a clock ticking.
- Short 2: a phone buzzing at 3 a.m.

**Going forward:** a 6-minute long-form that fully meets the rule needs about 35–40 clips (about $8), plus its new pictures (about $4–5). That is roughly $12–14 per episode before reuse. Reusing clips from the library should bring this down month by month.

## Reuse check before any spending (ChatGPT review, c413198)
I looked through the library for existing animated clips that could stand in for any of the 38 new ones. Only one fits. Ep001's clip `p2`, Peter by the Sea of Galilee (mirrored), can replace ep002's c3 (a fisherman mending nets) without changing the story.

Two other clips were also close: p1 (Jesus and Peter from behind) and s2 (hands holding stones). I can't use them for these reasons:
- **The reuse cap:** the library rules allow at most 6 reused shots per episode, and ep002 already has 5.
- **s2 doesn't fit:** it's about carrying a grudge, which isn't what the worry-to-prayer beat needs.

Ep002's own 10 clips are already on screen once. Showing them a second time would be noticeable.

**Revised plan:** 37 new clips (31 long-form, 3 per Short) plus the 1 reuse. That's 37 × $0.21 = $7.77, plus up to about $1.50 for a few 10-second clips where playing a clip backward looks wrong. The most it can cost is **$9.30**, which brings ep002 to **$19.54** at most, within the $26 cap. I'll set the cap in code to $19.60.

**Acceptance check:**
- The first 10 s are real animation in all three videos.
- No still stretch is longer than 5 s afterward (zooms and pans over a still don't count).
- Each video opens with a strong spoken line and a sound cue at 0:00.
- I watch each video at normal speed for continuity and for reused shots being noticeable.
- The audit is re-run and the ledger is updated with the all-in cost.
