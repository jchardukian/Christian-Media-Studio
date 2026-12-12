# Spend ledger: Christian channel (The Bible, Lived)

This channel shares one fal.ai account with Son of a Story, by owner choice. Only this channel's spend is logged here. Prices are from fal's pages at the time of use.

| Date | Purpose | Model | Count | Unit price | Cost | Running total | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-04 | $4 test: anna_ref.png | nano-banana-2 | 1 | $0.08 | $0.08 | $0.08 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: anna_a_reading.png | nano-banana-2/edit | 1 | $0.08 | $0.08 | $0.16 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: (HTTP 502, no output) (counted conservatively: unknown whether fal charged) | kling-video/v2.5-turbo/pro/image-to-video | 1 | $0.35 | $0.35 | $0.51 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: (HTTP 502 after 300 s, no output) (counted conservatively: the sync endpoint hit the proxy's 5-min limit; fal likely ran and charged it) | kling-video/v2.5-turbo/pro/image-to-video | 1 | $0.35 | $0.35 | $0.86 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: anna_clip.mp4 | kling-video/v2.5-turbo/pro/image-to-video | 1 | $0.35 | $0.35 | $1.21 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: cast_ref.png | nano-banana-2 | 1 | $0.08 | $0.08 | $1.29 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: king_a.png | nano-banana-2/edit | 1 | $0.08 | $0.08 | $1.37 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: king_clip.mp4 | kling-video/v2.5-turbo/pro/image-to-video | 1 | $0.35 | $0.35 | $1.72 | owner: "Approve $4 test" |

**Total for the $4 test: $1.72 of the $4.00 cap.** The two 502 rows are counted conservatively: the direct endpoint hit the proxy's 5-minute limit before the video finished, and fal may have charged for them. Video now goes through fal's queue. The machine-readable log is `episodes/_lab/ai_test/ledger.json`.

## Ep001 v6 conversion (Balanced tier, $26 hard cap)
Owner approval: "No I want the balanced…" (2026-12-04), for re-making ep001 in the AI-illustrated style with smooth movement. The cap is enforced in code: `episodes/ep001/ai/fal.py` reserves each call against $26 before sending it. Every call is listed with its fal request ID in `episodes/ep001/ai/ledger.json`.

| Date | Purpose | Model | Count | Unit price | Cost | Running total | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-04 | ep001 v6: reference sheets, long-form images, Short images and retakes (cr7, s3, v_free, v_grab) | nano-banana-2 and nano-banana-2/edit | 78 | $0.08 | $6.24 | $6.24 | owner: Balanced, $26 cap |
| 2026-12-04 | ep001 v6: 5-second motion clips (30 long-form, 3 Short) | kling-video/v2.5-turbo/standard/image-to-video | 33 | $0.21 | $6.93 | $13.17 | owner: Balanced, $26 cap |

| 2026-12-04 | ep001 v6: painted thumbnails (ep001 plus the 4 options for the end-card poll) | nano-banana-2 (+/edit for Anna) | 5 | $0.08 | $0.40 | $13.57 | owner: "add 4 thumbnails" for the poll; within the ep001 $26 cap |

| 2026-12-05 | ep001 Short fix: painted debt-math shots (v_owe, v_treasury) and motion for the stills | nano-banana-2/edit, kling std | 2 images, 6 clips | $0.08, $0.21 | $1.42 | $14.99 | owner: "Yes fix short" |
| 2026-12-05 | Cheaper video model test: LTX (×2), MiniMax H3 Max Turbo (×1); see `episodes/_lab/model_test/README.md` | ltxv-13b-098-distilled, h3-max-turbo | 3 | $0.10 / $0.20 | $0.40 | $15.39 | owner: "open to seeing the cheaper option" |

| 2026-12-05 | ep001 long-form targeted motion pass: 12 clips plus 2 continuations, breaking up the longest still stretches | kling std | 14 | $0.21 | $2.94 | $18.33 | owner: "use your judgement … meet in the middle around $3" |
| 2026-12-05 | ep001 long-form 5-second rule: 14 extra pictures, 3 retakes (2 borders, 1 duplicated Anna), 1 continuation clip for the ending | nano-banana-2 edit + kling std | 17 + 1 | $0.08 / $0.21 | $1.57 | $19.90 | owner: "never go more than like 5 seconds without some form of motion"; "either have more pictures … or animate" |

| 2026-12-05 | ep001 Shorts 2 and 3: 14 vertical pictures (+2 retakes, r_send and r_crosses, +1 r_scroll retake that failed QC and was replaced by a free crop) and 12 motion clips | nano-banana-2 (+/edit), kling std | 17 images, 12 clips | $0.08 / $0.21 | $3.96 | $23.86 | owner: "Yes, make both shorts for $4" |

**Total for ep001 v6: $23.86 of the $26.00 cap** (Shorts 2 and 3: $3.96 of the $4 approved). The $4 test is separate: $1.72. So far this channel has spent **$25.58** on fal.

## Ep002 "What Jesus Said About Worrying About Tomorrow" ($26 cap authorized; self-imposed $8–10 target, $12 hard cap in code)
Owner: "try a 5-6 min video … and also cut costs a little" (2026-12-06), within the same $26 cap. `episodes/ep002/ai/fal.py` enforces $12; every call is in `episodes/ep002/ai/ledger.json`.

| Date | Purpose | Model | Count | Unit price | Cost | Running total | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-06 | ep002 long-form + 2 Shorts: reference sheets, pictures and retakes (3 rejected for showing Jesus' face or extra figures; 1 failed call counted conservatively) | nano-banana-2 (+/edit) | 86 | $0.08 | $6.88 | $6.88 | owner: ep002 at the same $26 cap |
| 2026-12-06 | ep002 motion clips (10 long-form, 6 Shorts) | kling std image-to-video | 16 | $0.21 | $3.36 | $10.24 | same |

| 2026-12-06 | ep002 hook rule: 37 motion clips from existing pictures (31 long-form, 3 per Short); no new pictures | kling std image-to-video | 37 | $0.21 | $7.77 | $18.01 | owner: "Yes approved" (up to $9.30; code cap raised to $19.60) |

**Total for ep002: $18.01** (vs $23.86 for ep001). Before the hook-rule pass it was $10.24; savings came from reusing ep001 shots (mirrored), free crops and a reversed clip. The hook-rule pass used one more ep001 clip (p2) instead of paying for c3, played clips forward then backward to cover longer shots, and trimmed flawed clip endings instead of paying for retakes; $1.29 of the approved $9.30 was not needed. Channel total on fal: **$43.59**.

## Ep003 "What the Bible Says About Unanswered Prayer" ($20 cap)
Owner: "Go $20 cap" (2026-12-07). `episodes/ep003/ai/fal.py` enforces $20.00; every call is in `episodes/ep003/ai/ledger.json`.

| Date | Purpose | Model | Count | Unit price | Cost | Running total | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-07 | ep003 long-form + 3 Shorts: 2 reference sheets, pictures, vertical re-frames and QC retakes (borders, stray figures, Elena's age in flashbacks, letterboxed Shorts frames) | nano-banana-2 (+/edit) | 94 | $0.08 | $7.52 | $7.52 | owner: "Go $20 cap" |
| 2026-12-07 | ep003 motion clips (38 long-form, 13 Shorts) | kling std image-to-video | 51 | $0.21 | $10.71 | $18.23 | same |

**Total for ep003: $18.23 of the $20 cap.** 3 shots reuse ep001 clips. 4 Shorts clips were dropped to stay under the cap. 3 flawed clips (d6, m1, w3) were trimmed rather than retaken. Channel total on fal: **$61.82**.

## Ep004 "What the Bible Says When You Keep Failing at the Same Thing" ($20 cap)
Owner: "Approved" (2026-12-07, in chat, replying directly to "Can I go ahead with a $20 cap?"; a separate message from the script's "Approved"). The earlier "not yet authorized" line was written before that reply. `episodes/ep004/ai/fal.py` enforces $20.00; every call is in `episodes/ep004/ai/ledger.json`.

| Date | What | Model | Calls | Unit | Cost | Running | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-07 | ep004 long-form + 3 Shorts: 3 reference sheets, pictures, vertical re-frames and 4 QC retakes (garbled magnets, a face at the frame edge, a stray figure, a third child) | nano-banana-2 (+/edit) | 88 | $0.08 | $7.04 | $7.04 | owner: "Approved" ($20 cap) |
| 2026-12-07 | ep004 motion clips (42 long-form, 14 Shorts) | kling std image-to-video | 56 | $0.21 | $11.76 | $18.80 | same |

**Total for ep004: $18.80 of the $20 cap.** 4 shots reuse ep003 pictures/clips. 3 flawed clips (n1, j2, q1) were trimmed rather than retaken. 4 charges that the ledger first counted for a local file error (nothing sent, nothing billed) were removed. Channel total on fal: **$80.62**.

## Ep005 "Is Doubt a Sin?" ($20 cap)
Owner: "Approved, yes to $20, and approve the verse Shorts" (2026-12-07, in chat, replying to the request for "Approved" on draft 2 and a yes to a $20 cap). `episodes/ep005/ai/fal.py` will enforce $20.00; every call goes in `episodes/ep005/ai/ledger.json`.

| Date | What | Model | Calls | Unit | Cost | Running | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-07/08 | ep005 long-form + 3 Shorts: 2 reference sheets, pictures, 14 vertical re-frames, a poll thumbnail and 9 QC retakes | nano-banana-2 (+/edit) | 75 | $0.08 | $6.00 | $6.00 | owner: "Approved, yes to $20" |
| 2026-12-07/08 | ep005 motion clips (39 long-form, 14 Shorts) | kling std image-to-video | 53 | $0.21 | $11.13 | $17.13 | same |
| 2026-12-08 | ep005 QC fix: mom redrawn as mid-forties (new sheet, w4, w5, r3, r4, g4, one r4 redo) | nano-banana-2/edit | 7 | $0.08 | $0.56 | $17.69 | same |
| 2026-12-08 | ep005 QC fix: re-animated w4, w5, r4, g4 | kling std image-to-video | 4 | $0.21 | $0.84 | $18.53 | same |

**ep005 v1: $18.53 of the $20 cap**, including the $1.40 QC fix for Sophie's mom (she looked too young).

## Verse in Context Shorts v001–v003 (about $3–3.50 total)
Owner: "approve the verse Shorts" (same message, 2026-12-07), against the plan of about $0.87–0.95 per Short, ~$3.50 with one retake each. `episodes/verse/ai/fal.py` enforces a $3.50 cap; every call is in `episodes/verse/ai/ledger.json`.

| Date | What | Model | Calls | Unit | Cost | Running | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-07 | v001–v003 pictures (9 planned, 1 re-frame of the carpenter shot, 1 second athlete shot) | nano-banana-2 | 11 | $0.08 | $0.88 | $0.88 | owner: "approve the verse Shorts" |
| 2026-12-07 | v001–v003 motion clips (no retakes; 1 ep002 clip reused) | kling std image-to-video | 10 | $0.21 | $2.10 | $2.98 | same |
| 2026-12-08 | v002 new hook (replaces the reused ep002 clip): 1 picture + 1 clip | nano-banana-2 + kling std | 2 | $0.08 / $0.21 | $0.29 | $3.27 | owner: "Approved for all" (the ~$0.29 swap) |

**Total for verse Shorts v001–v003: $3.27 of the $3.50 cap.**

### Verse Shorts batch 2 (up to $5.00)
Owner, 2026-12-08: "I approve of up to $5 worth of more verse shorts as well". `episodes/verse/ai/fal.py` cap raised to $8.27 ($3.27 spent + $5.00). Batch 2 starts with v004–v006 after an independent editorial review; nothing is spent on a script that fails review.

| Date | What | Kind | Calls | Unit | Cost | Running | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | v004–v006 pictures: 12 planned (4 per Short, no stills) | picture | 12 | $0.08 | $0.96 | $0.96 | owner: "I approve of up to $5 worth of more verse shorts" |
| 2026-12-08 | QC picture retakes before animating: d1, e1, d3 (paper-edge insets re-framed), e4 (washed band), f2 (stronger army shot, less dust) | picture | 5 | $0.08 | $0.40 | $1.36 | same |
| 2026-12-08 | v004–v006 motion clips | image-to-video clip | 12 | $0.21 | $2.52 | $3.88 | same |
| 2026-12-08 | QC clip retakes: d1 (hands merged in the hook), e1 (steam rose from the cup), f2 (camera pan, banner, edge faces) | image-to-video clip | 3 | $0.21 | $0.63 | $4.51 | same |
| 2026-12-08 | QC clip retake: d3, the v004 verse shot (take 1 grew a third arm from ~2.7 s and was trimmed to 2.3 s; take 2, hands folded and still, is clean for all 5 s and is used) | image-to-video clip | 1 | $0.21 | $0.21 | $4.72 | same |

**Total for verse Shorts batch 2 (v004–v006): $4.72 of the $5.00 approved** ($7.99 of the $8.27 cap in `episodes/verse/ai/ledger.json`; $0.28 left). The d3 flaw (a third arm from ~2.7 s) was first trimmed for free, then retaken for $0.21 so the verse shot no longer loops a 2.3 s span.

### Proven-topic Shorts (up to $6.00, raised to about $9.60 / cap $10.00)
Update 2026-12-09: the owner asked that these Shorts mirror the proven Shorts' look, with no picture or slideshow sections. The plan moved to about 8 clips per Short, about $9.60 for four. Owner: "We can allow his face and keep our sounds the same. Yes budget is okay go ahead I refilled credits". `fal.py` CAP is now $17.99 ($7.99 + $10.00). Then, after $2.94 of clips were lost to a full disk, the owner approved about $2.50 more ("Yes the extra $2.50 is okay"): CAP $20.49.
Owner, 2026-12-09, choosing "approve now" over waiting for the Dec 14 review: "Approved now". The offer was about $3 for two (David's rejection before Goliath; Jesus touching the leper) or about $6 for four (plus the 12 scouts and Moses' five excuses). The cap is set for the four: `episodes/verse/ai/fal.py` CAP raised from $8.27 to $13.99 ($7.99 spent + $6.00). The topics come from the $0 scan `docs/research/viral-shorts-scan-2026-12-09.md`. Scripts are our own, written from the WEB text, and each gets an independent review before anything is spent.

| Date | What | Kind | Calls | Unit | Cost | Running | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-09 | v007/v008 first pictures | fal | 4 refused | $0.08 | $0.00 | $7.99 | fal account locked: "Exhausted balance". Nothing charged; production paused until the owner tops up fal.ai |
| 2026-12-09 | v007/v008 run 2: 17 pictures, 16 clips (14 of them lost: the disk filled mid-download; m2 refused, balance exhausted) | fal | 33 | $0.08 / $0.21 | $4.72 | $12.71 | owner approval of about $9.60 (cap $17.99). $2.94 of clips lost to our disk error; downloads now go to .part files and log result URLs |
| 2026-12-09 | v007/v008 run 3: the 14 missing clips (13 × 5 s, 1 × 10 s) | fal | 14 | $0.21 / $0.42 | $3.15 | $15.86 | same approval; cap $20.49 after the owner OK'd an extra $2.50 |
| 2026-12-09 | v009/v010: 14 pictures, 12 clips of 5 s, 2 clips of 10 s | fal | 28 | $0.08 / $0.21 / $0.42 | $4.48 | $20.34 | same approval (cap $20.49); no retakes |

### Christmas Short + Elijah/Elisha Shorts (up to $10.10)
Owner, 2026-12-10, answering "Do you want the Christmas Short (about $2.40) or the Elijah/Elisha set?": "yes and yes". Read as both: one Christmas Short (Matthew 2, the Magi) and 3 Elijah/Elisha Shorts at about $2.40 each. The long-form that would be built from them is not included; it gets its own ask. `fal.py` CAP is $30.59 ($20.49 + $10.10).

| Date | What | Kind | Calls | Unit | Cost | Running | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-10 | v011 (wise men) + v012 (Elijah, 1 of 3): 20 pictures (16 + 4 retakes), 14 × 5 s clips, 2 × 10 s clips | fal.ai | 36 | $0.08 / $0.21 / $0.42 | $5.38 | $25.72 | "Yes both, go ahead" (2026-12-10); run under FAL_CAP=25.74 |
| 2026-12-10 | v014 (Naaman, 2 of 3) + v013 (ax head, 3 of 3): 17 pictures (incl. 2 retakes), 13 × 5 s clips, 1 × 10 s clip | fal.ai | 31 | $0.08 / $0.21 / $0.42 | $4.64 | $30.36 | same approval; run under FAL_CAP=30.44 (= $20.34 + the $10.10 approved for the four) |
| 2026-12-11 | race001 (bar-chart race) portraits: 32 photoreal head-and-shoulders pictures (29 missing names + adult King David + Peter + Paul), no retakes | fal.ai | 32 | $0.08 | $2.56 | $32.92 | owner: "I'm fine with the $3.50 spend" (2026-12-11) |
| 2026-12-11 | race002 (women named most) portraits: 12 photoreal pictures (Esther, Adah, Mary, Zeruiah, Tamar, Jezebel, Naomi, Milcah, Hagar, Zillah, Naamah, Iscah), no retakes | fal.ai | 12 | $0.08 | $0.96 | $33.88 | owner: "Approved for all faces if it's under a dollar" (2026-12-11) |
| 2026-12-11 | v015 (Christmas Day Short, Luke 2 shepherds): 10 pictures (8 + 2 re-frames of panel/inset results), 7 × 5 s clips, 1 × 10 s clip, 1 × 5 s clip retake (n3 grew wings and smoke) | fal.ai | 19 | $0.08 / $0.21 / $0.42 | $2.90 | $36.78 | owner offered "up to $3.00 to make a Luke 2 shepherds-and-angels Christmas Short for Dec 25": "Whichever you recommend I'm fine with and approve" (2026-12-11); run under FAL_CAP=36.88, fal.py CAP 36.88 |

Total for the four Shorts: **$10.02** of the $10.10 approved. Owner approvals, both 2026-12-10: the spend ("yes and yes", then "Yes both, go ahead" for about $9.60–$10.10) and scheduling after QC ("I approve for you to schedule them once they're done").

## Monthly record (fal.ai pay-as-you-go only; subscriptions are billed to the owner directly and are not tracked here)
| Month | Spent | What | Owner's monthly target |
|---|---|---|---|
| Dec 2026 (to Dec 11) | **$135.93** | $4 test (Dec 4), ep001 v6 conversion, ep002 ($18.01), ep003 ($18.23), ep004 ($18.80), verse v001–v003 ($3.27), ep005 v1 ($18.53, incl. $1.40 mom fix), verse batch 2 v004–v006 ($4.72), proven-topic v007–v010 ($12.35, $2.94 of it lost to a full disk), Christmas + Elijah/Elisha v011–v014 ($10.02), race001 portraits ($2.56), race002 portraits ($0.96), verse v015 Christmas Day Short ($2.90) | about $100. Owner, 2026-12-08: "Yes I'm fine with going slightly over." |

ep004 was approved at a $20 cap and used $18.80; December stands at $80.62, under the target.

## Budget rule, 2026-12-12 (owner)
The owner turned down a proposed ~$200 sprint through Jan 31: "No I don't approve $200 for one month of videos. That's absurd unless they're getting real traction. I agree to raise weekly budget to $50/week if a short gets 100k views at all and $100/week if it gets 100k views in the first 48 hours. Until then stick with the budget as we figure out what style of videos performs best."

| Condition | Weekly budget |
|---|---|
| Now (no trigger met) | Unchanged; each paid batch still needs the owner's yes |
| Any Short reaches 100K views | $50 per week |
| A Short reaches 100K views within 48 hours of posting | $100 per week |

The weekly review checks the triggers. Before the higher budget is used, record here which Short met a trigger, on which platform, and when.
