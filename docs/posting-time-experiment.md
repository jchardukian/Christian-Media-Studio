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
| | | | | | | | | | | | | | |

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
