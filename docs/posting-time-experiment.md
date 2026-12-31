# Posting-time experiment (Dec 2026 – Feb 2027)

Owner, 2026-12-07: "let's explore different times on different platforms to see what performs best over the next month or two."

## Question
For each platform, which time slot (and, for the long-form, which day) gets the most early views and watch time for this channel?

## Baseline (already scheduled, default slots)
| Episode | YouTube long-form | YouTube Shorts | TikTok |
|---|---|---|---|
| ep001 | Sun 4 PM | 12 PM | 7 PM |
| ep002 | Sun 4 PM | 12 PM | 7 PM |
| ep003 | Fri 4 PM (moved for cadence) | 12 PM | 7 PM |

## Slots to test (America/Chicago)
Each platform rotates through its slots on its own, so the same Short posts at different times on YouTube and on TikTok.

| Platform | Slots | Notes |
|---|---|---|
| YouTube Shorts | **A** 7:30 AM · **B** 12 PM (baseline) · **C** 5:30 PM · **D** 8:30 PM | morning commute, lunch, after work, evening wind-down |
| TikTok | **A** 6:30 AM · **B** 12 PM · **C** 4 PM · **D** 7 PM (baseline) · **E** 9:30 PM | TikTok audiences skew later; the 9:30 PM slot tests late-night scrolling, which fits this channel's "3 a.m." themes |
| YouTube long-form | **4 PM** (baseline) · **6:30 PM** | two clock times; since 2026-12-07 the day follows the every-other-day cadence instead of a fixed Sun/Wed, so the day is logged but not tested |
| TikTok long-form (from ep002, 2026-12-07) | TikTok slots above | long-forms are also posted to TikTok so TikTok keeps the every-other-day cadence |

Minutes are kept off the hour (:30) on purpose: posts on the hour queue up with everyone else's.

### Rotation
- **Shorts:** slots rotate so that each slot meets different weekdays and different positions in the episode (1st, 2nd or 3rd Short), and no slot always gets the strongest Short. Over ~4 episodes (~12 Shorts), each YouTube slot gets about 3 posts and each TikTok slot 2–3.
- **Days:** Shorts days are kept spread out (for example Mon / Wed / Sat) so that each Short gets a clean 48 h window.
- **Long-form:** episodes alternate between the two slots.

If an episode's Shorts are noticeably stronger or weaker as content (hook, topic), that is noted in the log, so the slot doesn't get credit for the content.

## What is measured (free only: Buffer `get_post` with `includeMetrics`; no vidIQ credits)
- **Primary:** raw views at **48 h** after posting (Shorts) and at **7 days** (long-form), always logged as raw numbers.
- **Secondary, wherever a free source reports it:** average watch time, retention, subscribers gained, and likes, comments and shares per 100 views. These matter for monetization as well as views. No paid analytics.
- **Fixed age:** comparisons are made at the same age, because a post seen at 5 days isn't comparable to one seen at 2.
- **Baseline (declared now):** the comparable baseline is the median of the previous 6 posts of the same type on the same platform (Shorts with Shorts, long-form with long-form), measured at the same age. If fewer than 3 such posts exist, or the median is 0, no ratio is computed: only raw numbers are logged, so nothing is divided by zero or by a tiny base.

## Log
| Post | Platform | Episode / Short # | Slot | Day | Posted (CT) | Raw views 48 h / 7 d | Rolling median (n) | Ratio | Avg watch / retention | Subs gained | Eng./100 | Holiday? | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Debt (164,000 years) | YT | ep001 Short 1 | B 12 PM | Mon | Dec 7 12:04 PM | est. 650–800 | — (n<3) | — | stayed 53.3% | 8 | 7.3 | no | number hook; strongest content |
| Forgiveness Is NOT | YT | ep001 Short 2 | B 12 PM | Wed | Dec 9 12:08 PM | ≈250 | — (n<3) | — | stayed 34.8% | 0 | 4.0 | no | list, no hook |
| Be Still (v006) | YT | Verse v006 | C 5:30 PM | Thu | Dec 10 5:31 PM | ≈140 | — (n<3) | — | stayed 19.2% | 2 | 17.9 | no | still-looking opening card; content weak, not a fair slot test |
| Never Apologize | YT | ep001 Short 3 | B 12 PM | Fri | Dec 11 12:08 PM | ≈375 | 250 (3, uses an estimate) | 1.5 | stayed 33.4% | 6 | 6.7 | no | |
| David's brother (v007) | YT | Verse v007 | B 12 PM | Sat | Dec 12 12:04 PM | ≈870 | 312 (4) | 2.8 | stayed 44.8% | 7 | 8.4 | no | proven topic + twist |
| race001 | YT | race | B 12 PM | Sun | Dec 13 12:04 PM | pending (1,351 at 25 h) | 375 (5) | — | n/a | n/a | 4.6 | no | new format; read Dec 15 |
| ep002 Short 1 | YT | ep002 Short 1 | B 12 PM | Mon | Dec 14 12:10 PM | pending (44 at 1.3 h) | | | | | | no | number hook |
| ep001 long-form | YT | ep001 | 4 PM | Sun | Dec 6 4:01 PM | 7 d: ~1 | — | — | n/a | 0 | — | no | no impressions |
| ep002 long-form | YT | ep002 | 4 PM | Sun | Dec 13 4:03 PM | 7 d pending (1 at 21 h) | — | — | | | | no | read Dec 20 |
| Debt | TT | ep001 Short 1 | D 7 PM | Mon | Dec 7 7:03 PM | 429 at 6.3 d | — | — | avg 19.3 s (32%) | — | 11.2 | no | |
| Forgiveness Is NOT | TT | ep001 Short 2 | D 7 PM | Wed | Dec 9 7:04 PM | 74 at 4.1 d | — | — | 5.9 s (13%) | — | 8.1 | no | |
| Be Still | TT | Verse v006 | C 4 PM | Thu | Dec 10 4:03 PM | 57 at 3.2 d | — | — | 3.9 s (11%) | — | 0 | no | |
| Never Apologize | TT | ep001 Short 3 | D 7 PM | Fri | Dec 11 7:05 PM | 61 at 2.1 d | 74 (3) | 0.8 | 5.5 s (11%) | — | 1.6 | no | |
| David (v007) | TT | Verse v007 | D 7 PM | Sat | Dec 12 7:03 PM | 64 at 1.1 d | 68 (4) | — | 8.1 s (18%) | — | 4.7 | no | |
| race001 | TT | race | C 4 PM | Sun | Dec 13 4:04 PM | 67 at 5 h | | | 9.1 s (17%) | — | 0 | no | |
| ep002 long-form | TT | ep002 | D 7 PM | Sun | Dec 13 7:04 PM | 31 at 2 h | — | — | 4.1 s (1%) | — | 0 | no | |
| race001 (48 h update) | YT | race | B 12 PM | Sun | Dec 13 12:04 PM | ≈1,450 | 375 (5) | 3.9 | stayed 48.9% | <5 | 4.2 | no | replaces "pending" above |
| Worry month | YT | ep002 Short 1 | B 12 PM | Mon | Dec 14 12:10 PM | ≈982 (46 h) | 550 (6) | 1.8 | stayed 37.8% | 5 | 2.6 | no | number hook, advice |
| Lifespans (p000) | YT | 3D pillar | B 12 PM | Tue | Dec 15 12:06 PM | ≈2,130 | 623 (6) | 3.4 | stayed 40.8% | 19 | 6.6 | no | 25 s, $0 3D |
| Leper (v008) | YT | Verse v008 | C 5:30 PM | Tue | Dec 15 5:31 PM | est. 1,150–1,200 | 926 (6) | ≈1.3 | stayed 50.6% | 21 | 22.4 | no | best slot-C result; content-driven |
| race002 | YT | race | B 12 PM | Wed | Dec 16 12:09 PM | pending (228 at 23 h) | | | | | 3.1 | no | weak topic vs race001 |
| ep002 Short 2 (3 a.m.) | YT | ep002 Short 2 | C 5:30 PM | Wed | Dec 16 5:31 PM | pending (101 at 17 h) | | | | | 9.4 | no | list/advice |
| Phil 4:13 (v003) | YT | Verse v003 | A 7:30 AM | Thu | Dec 17 7:32 AM | pending (115 at 3 h) | | | | | 9.8 | no | first slot-A post |
| race001 | TT | race | C 4 PM | Sun | Dec 13 4:03 PM | 75 at 3.1 d | — | — | 9.7 s (18%) | — | 2.7 | no | |
| ep002 long-form | TT | ep002 | D 7 PM | Sun | Dec 13 7:04 PM | 56 at 3.0 d | — | — | 7.1 s (2%) | — | 0 | no | |
| Worry month | TT | ep002 Short 1 | D 7 PM | Mon | Dec 14 7:04 PM | 7 at 2.0 d | — | — | 1.9 s (5%) | — | 14 | no | reach reported 0 |
| Leper | TT | Verse v008 | B 12 PM | Tue | Dec 15 12:09 PM | 51 at 1.3 d | — | — | 4.5 s (11%) | — | 2.0 | no | |
| Lifespans | TT | 3D pillar | 2 PM | Tue | Dec 15 2:05 PM | 87 at 1.2 d | — | — | 5.6 s (22%) | — | 3.4 | no | |
| race002 | TT | race | C 4 PM | Wed | Dec 16 4:04 PM | 58 at 2 h | — | — | 9.1 s (16%) | — | 0 | no | |
| race002 (48 h update) | YT | race | B 12 PM | Wed | Dec 16 12:09 PM | est. ~240 | 1,056 (6) | 0.23 | — | 1 | 2.8 | no | weak topic; replaces "pending" above |
| ep002 Short 2 (48 h update) | YT | ep002 Short 2 | C 5:30 PM | Wed | Dec 16 5:31 PM | est. ~107 | 1,056 (6) | 0.10 | — | 2 | 8.3 | no | list/advice; replaces "pending" above |
| Phil 4:13 (48 h update) | YT | Verse v003 | A 7:30 AM | Thu | Dec 17 7:32 AM | ≈173 (51 h) | 1,056 (6) | 0.16 | 85.6% avg viewed at 14 h | 0 | 8.1 | no | plain quote explainer; replaces "pending" above |
| Elijah (v017) | YT | Verse v017 | B 12 PM | Fri | Dec 18 12:08 PM | est. ~1,190 | 611 (6) | 1.9 | stayed 56.2%; 92.6% avg viewed at 11 h | 11 | 8.4 | no | story scene |
| ep003 long-form | YT | ep003 | 4 PM | Fri | Dec 18 4:04 PM | 7 d pending (3 at 2.8 d) | — | — | | 0 | | no | read Dec 25 |
| Judge Not (v002) | YT | Verse v002 | B 12 PM | Sat | Dec 19 12:07 PM | ≈998 (46.6 h) | 685 (6) | 1.5 | pending (Studio) | 28 | 15.0 | no | misquoted-verse twist; 3% search traffic |
| Sizes 3D (p001) | YT | 3D pillar | C 5:30 PM | Sat | Dec 19 5:31 PM | est. ~745 (731 at 41 h) | 619 (6) | 1.2 | | | 2.3 | no | 21 s |
| race003 | YT | race | 3 PM (new) | Sun | Dec 20 3:03 PM | pending (100 at 19.7 h) | | | | | | no | read Dec 22 |
| Elijah Part 2 (v028) | YT | Verse v028 | 6:30 PM (new) | Sun | Dec 20 6:31 PM | pending (1,019 at 16.2 h) | | | | | | no | sequel; read Dec 22 |
| Adam 930 vs 80 (v026) | YT | Verse v026 | 10 AM (new) | Mon | Dec 21 10:05 AM | pending (140 at 0.7 h) | | | | | | no | read Dec 23 |
| ep002 Short 2 | TT | ep002 Short 2 | D 7 PM | Wed | Dec 16 7:05 PM | 60 at 4.8 d | — | — | 4.1 s (9%) | — | 0 | no | |
| race002 | TT | race | C 4 PM | Wed | Dec 16 4:04 PM | 81 at 4.9 d | — | — | 13.4 s (24%) | — | 7.4 | no | |
| Phil 4:13 | TT | Verse v003 | D 7 PM | Thu | Dec 17 7:05 PM | 30 at 3.8 d | — | — | 5.3 s (14%) | — | 0 | no | |
| Elijah | TT | Verse v017 | B 12 PM | Fri | Dec 18 12:08 PM | 60 at 3.1 d | — | — | 6.0 s (15%) | — | 6.7 | no | |
| ep003 long-form | TT | ep003 | D 7 PM | Fri | Dec 18 7:05 PM | 65 at 2.8 d | — | — | 7.4 s (2%) | — | 3.1 | no | |
| Sizes 3D | TT | 3D pillar | 5:30 PM | Sat | Dec 19 5:31 PM | 70 at 1.8 d | — | — | 7.7 s (37%) | — | 0 | no | |
| Judge Not | TT | Verse v002 | E 9:30 PM | Sat | Dec 19 9:32 PM | 26 at 1.7 d | — | — | 4.3 s (11%) | — | 3.8 | no | |
| race003 | TT | race | C 4 PM | Sun | Dec 20 4:04 PM | 90 at 0.9 d | — | — | 5.4 s (11%) | — | 2.2 | no | |
| race003 (48 h update) | YT | race | 3 PM | Sun | Dec 20 3:03 PM | 122 | 489 (6) | 0.25 | — | — | 5.1 | no | replaces "pending" above |
| Elijah Part 2 (48 h update) | YT | Verse v028 | 6:30 PM | Sun | Dec 20 6:31 PM | 1,096 | 454 (6) | 2.42 | | | 5.5 | no | sequel, 92% of Part 1; replaces "pending" above |
| Adam 930 vs 80 (48 h update) | YT | Verse v026 | 10 AM | Mon | Dec 21 10:05 AM | 1,247 | 868 (6) | 1.44 | | | 1.6 | yes | number question; replaces "pending" above |
| Blake Rev 12 (a002) | YT | painting | 7 PM | Mon | Dec 21 7:05 PM | 653 (609 Dec 23 read) | 1,047 (6) | 0.62 | | | 2.7 | yes | painting test stops |
| Noah's ark (p005) | YT | 3D pillar | 10 AM | Tue | Dec 22 10:06 AM | 1,022 | 868 (6) | 1.18 | | | 3.4 | yes | ~25 s, $0 3D |
| Leper Part 2 | YT | Verse sequel | 7 PM | Tue | Dec 22 7:03 PM | est. ~990 (982 at 42 h) | 880 (6) | ~1.1 | | | 11.1 | yes | sequel, ~90% of Part 1 |
| race004 continents | YT | race | 10 AM | Wed | Dec 23 10:07 AM | pending (540 at 27 h) | 1,022 (6) | — | | | 1.9 | yes | read Dec 25 |
| Elena (ep003 Short) | YT | ep003 Short | 7 PM | Wed | Dec 23 7:04 PM | pending (198 at 18 h) | 1,059 (6) | — | | | 8.3 | yes | read Dec 25 |
| God Seems Silent (ep003 Short) | YT | ep003 Short | 10 AM | Thu | Dec 24 10:06 AM | pending (36 at 3 h) | 1,022 (6) | — | | | | yes | read Dec 26 |
| Elijah Part 2 | TT | Verse v028 | 7:30 PM | Sun | Dec 20 7:32 PM | 0 at 3.6 d | — | — | 0 | — | 0 | no | reach 0: check the post is live |
| Blake Rev 12 | TT | painting | 12 PM | Mon | Dec 21 12:09 PM | 104 at 2.9 d | — | — | 6.2 s (13%) | — | 3.8 | yes | |
| Adam 930 vs 80 | TT | Verse v026 | 1 PM | Mon | Dec 21 1:05 PM | 120 at 2.9 d | — | — | 14.0 s (38%) | — | 5.0 | yes | |
| Noah's ark | TT | 3D pillar | 5 PM | Tue | Dec 22 5:04 PM | 207 at 1.7 d | — | — | 9.6 s (~38%) | — | 7.2 | yes | best TikTok since Debt |
| Leper Part 2 | TT | Verse sequel | 7:30 PM | Tue | Dec 22 7:32 PM | 58 at 1.6 d | — | — | 5.2 s | — | 3.4 | yes | |
| race004 | TT | race | 1 PM | Wed | Dec 23 1:07 PM | 98 at 0.9 d | — | — | 7.7 s | — | 2.0 | yes | |
| Elena (ep003 Short) | TT | ep003 Short | 4 PM | Wed | Dec 23 4:04 PM | 63 at 0.8 d | — | — | 3.2 s | — | 3.2 | yes | |

### Interim note (2026-12-17 weekly review)
- YouTube slot C (5:30 PM) now has 3 posts: Be Still ≈140, Leper est. ~1,175, ep002 s2 pending. The spread is content, not clock. Slot A got its first post today (Phil 4:13, 115 at 3 h, a fast start for a Verse in Context Short).
- TikTok still clusters at 50–90 views whatever the slot. No slot conclusions on either platform; next read-out mid-January as planned.

## Read-outs
- **~4 weeks (mid-Jan):** a directional read per platform. No slot is dropped on two weak posts alone. A slot is only cut after at least 3 non-holiday posts that are consistently at the bottom, and the owner agrees.
- **~8 weeks (mid-Feb):** a recommendation of 1–2 default slots per platform plus the long-form day/time, which the owner decides.

## Limits (stated honestly)
- **Small samples:** a few posts per slot, and a new channel's numbers are noisy. Treat results as directional, not proof.
- **Long-form data:** with ~1 long-form per episode, each long-form slot gets only 1–2 tries. That read will be weak unless the test runs longer.
- **Holidays:** late December is atypical (Christmas week). Those posts are flagged in the log and weighted lower.
- **Confounds:** topic and hook strength vary by episode. The rotation spreads them out, but it can't remove them. Timing results are correlations, not proof that a time causes better performance.
- **Cadence:** owner rule 2026-12-07: post every day or every other day, never two empty days in a row, on each platform. Dates follow that rule; the test only changes the clock time.

_Revised 2026-12-07 after review: the long-form test is narrowed to Sun vs Wed, the rolling baseline is declared up front, raw numbers are always logged, retention and subscribers are tracked, and stricter rules apply before any slot is dropped._

### Interim note (2026-12-14 weekly review)
- So far 6 of the 7 YouTube Shorts went out in slot B (12 PM), and Be Still was the only slot C post. Slot and content are fully confounded: Be Still's opening explains its low numbers better than the 5:30 PM slot does.
- The rotation starts properly with the Dec 15–Jan 10 queue, which uses slots A 7:30 AM, B 12 PM, C 5:30 PM and D 8:30 PM, and TikTok slots 6:30 AM, 12 PM, 2 PM, 4 PM, 7 PM and 9:30 PM.
- TikTok views cluster at 55–75 whatever the slot. With 3 followers, that is the first test batch, so TikTok slot reads will say little until a post breaks out.
- Each 48 h value is taken from the nearest reads on either side of 48 h. Buffer keeps no history, so the weekly review should take an RSS snapshot every 1–2 days (run `tools/channel_tracker.py`) to get clean 48 h YouTube reads.

### Interim note (2026-12-21 weekly review)
- Rolling median (previous 6 YouTube Shorts at 48 h) was 611–1,056 this week (it uses estimates for Leper and race002); a ratio is logged where the 48 h value exists.
- **YouTube by slot (all Shorts with a 48 h value, n=15):** B 12 PM n=10, median ~930 (240–2,130); C 5:30 PM n=4, median ~440 (107–1,130); A 7:30 AM n=1 (173). Every strong-topic Short except Leper went out at 12 PM, so the slot gap is still content. No conclusion.
- From Dec 20 the YouTube queue uses 10 AM and 7 PM CT (owner's 22-hour gap rule), so the A/B/C/D rotation is effectively over; future reads compare 10 AM vs 7 PM.
- TikTok: 0–90 views whatever the slot (Judge Not at 9:30 PM got 26). Still no signal. Mid-January read-out stays as planned, flagged as holiday weeks.

### Interim note (2026-12-24 weekly review)
- From Dec 20 the YouTube queue posts at **10 AM and 7 PM CT** (plus 2 PM for v029–v032 from Dec 24). This week's 48 h reads: 10 AM n=2 (Adam 1,247, Noah 1,022); 7 PM n=2 (Blake ~650, Leper Pt 2 ~990 est.); 6:30 PM Elijah Pt 2 1,096; 3 PM race003 122. Again content explains the spread (the two weak ones are a painting and a race), so **no slot conclusion**.
- All posts from Dec 21 are flagged holiday. The mid-January read compares 10 AM, 2 PM and 7 PM, weighting holiday posts lower.
- TikTok: 0–207 whatever the slot. Noah's ark (5 PM) at 207 is the high point, and Elijah Pt 2 at 0 is likely a posting problem, not a slot result.

- 2026-12-26: ep004 long-form TikTok sent at 12:09 PM CT. The YouTube long-form is due at 7 PM CT (see episodes/ep004/publish.md).

### Log rows added 2026-12-28 (weekly review; YouTube views from RSS, TikTok from Buffer)
| Post | Platform | Episode / Short # | Slot | Day | Posted (CT) | Raw views 48 h / 7 d | Rolling median (n) | Ratio | Avg watch / retention | Subs gained | Eng./100 | Holiday? | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| race004 continents | YT | race | 10 AM | Wed | Dec 23 10:07 AM | 564 | 1,022 (6) | 0.55 | | | 2.1 | yes | final for the Dec 24 pending row |
| Elena (ep003 Short) | YT | ep003 Short | 7 PM | Wed | Dec 23 7:04 PM | ~225 | 1,059 (6) | 0.21 | | | 7.0 | yes | |
| God Seems Silent (ep003 Short) | YT | ep003 Short | 10 AM | Thu | Dec 24 10:06 AM | ~430 | 1,022 (6) | 0.42 | | | 9.4 | yes | |
| v029 They Laughed at Jesus | YT | Verse v029 | 2 PM | Thu | Dec 24 2:02 PM | 1,003 | ~1,000 (6) | 1.0 | 31.6% stayed (Studio) | 40 (28 d) | 16.5 | yes | |
| Methuselah | YT | 3D p008 | 7 PM | Thu | Dec 24 7:03 PM | ~1,250 | ~1,000 (6) | 1.25 | | | 1.9 | yes | |
| Shepherds | YT | Verse v015 | 10 AM | Fri | Dec 25 10:06 AM | 525 | ~1,000 (6) | 0.53 | | | 10.5 | yes | Christmas Day |
| An Eye for an Eye | YT | Verse v030 | 2 PM | Fri | Dec 25 2:02 PM | ~1,010 | ~1,000 (6) | 1.0 | | | 6.0 | yes | |
| Wise Men | YT | Verse | 7 PM | Fri | Dec 25 7:04 PM | ~430 | ~1,000 (6) | 0.43 | | | 7.1 | yes | |
| Elijah Asked to Die (20 s) | YT | Verse v012_s | 10 AM | Sat | Dec 26 10:06 AM | ~1,025 | ~1,000 (6) | 1.0 | | | 10.0 | yes | |
| Elijah Mocked 450 | YT | Verse v032 | 2 PM | Sat | Dec 26 2:02 PM | 1,005 | ~1,000 (6) | 1.0 | | | 12.6 | yes | last Short before the stall |
| ep004 long-form | YT | ep004 | 7 PM | Sat | Dec 26 7:04 PM | 1 (42 h) | — | — | | | | yes | |
| Romans 8:28 (hook re-edit) | YT | Verse v005_h | 10 AM | Sun | Dec 27 10:06 AM | pending (111 at 27 h) | 1,008 (6) | — | | | 8.1 | yes | stall |
| Money | YT | Verse v031 | 2 PM | Sun | Dec 27 2:03 PM | pending (154 at 23 h) | 1,008 (6) | — | | | 9.1 | yes | stall |
| race "37,100" | YT | race | 7 PM | Sun | Dec 27 7:04 PM | pending (50 at 18 h) | 1,008 (6) | — | | | 0 | yes | stall |
| Peter Failed Jesus 3 Times | YT | ep004 Short | 10 AM | Mon | Dec 28 10:08 AM | pending (0 at 3.3 h) | ~1,000 (6) | — | | | 0 | yes | stall; Studio check |
| race 37,100 | TT | race | 3 PM | Sun | Dec 27 3:04 PM | 82 at 15.5 h | — | — | 3.5 s | — | 0 | yes | |
| Money | TT | Verse v031 | 4 PM | Sun | Dec 27 4:03 PM | 66 at 14.5 h | — | — | 4.8 s | — | 4.5 | yes | |
| Romans 8:28 | TT | Verse v005_h | 9:30 PM | Sun | Dec 27 9:31 PM | 23 at 9 h | — | — | 2.2 s | — | 8.7 | yes | |
| Keep Failing (ep004 Short) | TT | ep004 Short | 12 PM | Sat | Dec 26 12:09 PM | 100 at 1.8 d | — | — | 11.5 s | — | 3.0 | yes | |
| Elijah Mocked | TT | Verse v032 | 3 PM | Sat | Dec 26 3:03 PM | 72 at 1.6 d | — | — | 3.9 s | — | 6.9 | yes | |

### Interim note (2026-12-28 weekly review)
- All Shorts from Dec 27 stalled in every slot (10 AM, 2 PM, 7 PM), so the drop isn't a slot effect. These rows are flagged and should be excluded from the slot read-out if the stall turns out to be a channel state.
- Before the stall, 2 PM carried the story-twist tests (all ~1,000), 10 AM and 7 PM mixed lanes. Content still explains the spread; no slot conclusion.

### Log rows added 2026-12-31 (weekly review; YouTube views from RSS, TikTok from Buffer)
Rolling median = the previous 6 YouTube Shorts with a 48 h value (it now includes the stall posts and Peter's 0, so ratios above 1 mean "above a depressed baseline", not "above normal").

| Post | Platform | Episode / Short # | Slot | Day | Posted (CT) | Raw views 48 h / 7 d | Rolling median (n) | Ratio | Avg watch / retention | Subs gained | Eng./100 | Holiday? | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Romans 8:28 (hook re-edit) | YT | Verse v005_h | 10 AM | Sun | Dec 27 10:06 AM | ~130 | 1,008 (6) | 0.13 | | | 6.9 | yes | final for the Dec 28 pending row |
| Money | YT | Verse v031 | 2 PM | Sun | Dec 27 2:03 PM | ~204 | 1,008 (6) | 0.20 | | | 8.1 | yes | final |
| race "37,100" | YT | race | 7 PM | Sun | Dec 27 7:04 PM | ~63 | 1,008 (6) | 0.06 | | | 3.1 | yes | final |
| Peter Failed Jesus 3 Times | YT | ep004 Short | 10 AM | Mon | Dec 28 10:08 AM | 0 | ~1,000 (6) | 0 | | | 0 | yes | final; never served (0 at 75 h) |
| v034 storm | YT | Verse v034 | 2 PM | Mon | Dec 28 2:04 PM | ~1,024 | 167 (6) | 6.1 | | | 14.3 | yes | |
| Naaman (Elijah & Elisha 2/3) | YT | Verse v014 | 7 PM | Mon | Dec 28 7:04 PM | ~237 | 167 (6) | 1.4 | | | 3.7 | yes | 45 s |
| Evil king | YT | 3D p002 | 10 AM | Tue | Dec 29 10:09 AM | ~41 | 167 (6) | 0.25 | | | 0 | yes | |
| v033 roof | YT | Verse v033 | 2 PM | Tue | Dec 29 2:04 PM | ~370 | 134 (6) | 2.8 | | | 13.2 | yes | |
| Jeremiah 29:11 (re-edit) | YT | Verse v001_h | 7 PM | Tue | Dec 29 7:05 PM | ~250 (42 h) | 150 (6) | 1.7 | | | 21.1 | yes | |
| ep006 long-form | YT | ep006 | 10 AM | Wed | Dec 30 10:12 AM | 0 at 27 h (7 d due Jan 6) | — | — | | | | yes | |
| v035 Zacchaeus | YT | Verse v035 | 2 PM | Wed | Dec 30 2:05 PM | pending (207 at 23 h) | 242 (6) | — | | | 20.8 | yes | |
| Axe head (question title) | YT | Verse v013_s | 7 PM | Wed | Dec 30 7:05 PM | pending (1,098 at 18 h) | — | — | | | 4.0 | yes | |
| Peter re-upload | YT | ep004 Short | 10 AM | Thu | Dec 31 10:06 AM | pending (1 at 3.3 h) | — | — | | | | yes | |
| Naaman | TT | Verse v014 | 12 PM | Mon | Dec 28 12:10 PM | 33 at 63 h | — | — | 4.4 s | — | 0 | yes | |
| v034 storm | TT | Verse v034 | 3 PM | Mon | Dec 28 3:04 PM | 52 at 61 h | — | — | 2.8 s | — | 5.8 | yes | |
| Peter | TT | ep004 Short | 9:30 PM | Mon | Dec 28 9:31 PM | 60 at 54 h | — | — | 2.6 s | — | 5.0 | yes | normal on TikTok |
| Jeremiah 29:11 | TT | Verse v001_h | 6:30 AM | Tue | Dec 29 6:34 AM | 49 at 45 h | — | — | 5.2 s | — | 8.2 | yes | |
| Evil king | TT | 3D p002 | 12 PM | Tue | Dec 29 12:13 PM | 101 at 40 h | — | — | 6.7 s | — | 4.0 | yes | |
| v033 roof | TT | Verse v033 | 3 PM | Tue | Dec 29 3:06 PM | 60 at 37 h | — | — | 4.5 s | — | 3.3 | yes | |
| v035 Zacchaeus | TT | Verse v035 | 3 PM | Wed | Dec 30 3:06 PM | 44 at 13 h | — | — | 2.7 s | — | 4.5 | yes | |
| Axe head | TT | Verse v013_s | 7 PM | Wed | Dec 30 7:05 PM | 16 at 9 h | — | — | 2.0 s | — | 0 | yes | |

### Interim note (2026-12-31 weekly review)
- YouTube by slot since Dec 27 (48 h or latest): **10 AM** Romans ~130, Peter 0, evil king ~41, ep006 0, Peter re-upload pending; **2 PM** Money ~204, storm ~1,024, roof ~370, Zacchaeus 207 (23 h); **7 PM** race ~63, Naaman ~237, Jer 29:11 ~250, axe 1,098 (18 h). 10 AM looks worst, but it carried the weakest content (plain verse, episode Short, number, long-form), and v012_s reached ~1,025 at 10 AM on Dec 26. Still content, not slot. No conclusion.
- From Dec 31 the queue runs 12 PM and an evening slot (6:30–9 PM CT), so the mid-January read compares those two.
- TikTok: 16–101 whatever the slot. No signal.
