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
