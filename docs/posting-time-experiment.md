# Posting-time experiment (Dec 2026 – Feb 2027)

Owner, 2026-12-07: "let's explore different times on different platforms to see what performs best over the next month or two."

## Question
For each platform, which time slot (and, for the long-form, which day) gets the most early views and watch time for this channel?

## Baseline (already scheduled, default slots)
| Episode | YouTube long-form | YouTube Shorts | TikTok |
|---|---|---|---|
| ep001 | Sun 4 PM | 12 PM | 7 PM |
| ep002 | Sun 4 PM | 12 PM | 7 PM |
| ep003 | Sun 4 PM | 12 PM | 7 PM |

## Slots to test (America/Chicago)
Each platform rotates through its slots on its own, so the same Short posts at different times on YouTube and on TikTok.

| Platform | Slots | Notes |
|---|---|---|
| YouTube Shorts | **A** 7:30 AM · **B** 12 PM (baseline) · **C** 5:30 PM · **D** 8:30 PM | morning commute, lunch, after work, evening wind-down |
| TikTok | **A** 6:30 AM · **B** 12 PM · **C** 4 PM · **D** 7 PM (baseline) · **E** 9:30 PM | TikTok audiences skew later; the 9:30 PM slot tests late-night scrolling, which fits this channel's "3 a.m." themes |
| YouTube long-form | **Sat 10 AM** · **Sun 9 AM** · **Sun 4 PM** (baseline) · **Sun 7 PM** | one long-form per episode, so there will be few data points (see Limits) |

Minutes are kept off the hour (:30) on purpose: posts on the hour queue up with everyone else's.

### Rotation
- **Shorts:** each new Short takes the next slot in order (ep004 S1 = A, S2 = B, S3 = C; ep005 S1 = D, and so on). Over ~4 episodes (~12 Shorts) each YouTube slot gets about 3 posts and each TikTok slot 2–3.
- **Days:** Shorts days are kept spread out (for example Mon / Wed / Sat) so that each Short gets a clean 48 h window.
- **Long-form:** each episode takes the next day/time in the list.

If an episode's Shorts are noticeably stronger or weaker as content (hook, topic), that is noted in the log, so the slot doesn't get credit for the content.

## What is measured (free only: Buffer `get_post` with `includeMetrics`; no vidIQ credits)
- **Primary:** views at **48 h** after posting (Shorts) and at **7 days** (long-form).
- **Secondary:** likes, comments and shares per 100 views, plus average watch time where Buffer reports it.
- **Fixed age:** comparisons are made at the same age, because a post seen at 5 days isn't comparable to one seen at 2.
- **Normalization:** each post's number is divided by the channel's median for that platform at the time, since the channel is growing and later posts would otherwise win just by being later.

## Log
| Post | Platform | Episode / Short | Slot | Day | Posted (CT) | 48 h / 7 d views | ÷ median | Eng./100 | Notes |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

## Read-outs
- **~4 weeks (mid-Jan):** a directional read per platform. Any slot clearly behind (under 0.5× median twice) is dropped and its turns go to the leaders.
- **~8 weeks (mid-Feb):** a recommendation of 1–2 default slots per platform plus the long-form day/time, which the owner decides.

## Limits (stated honestly)
- **Small samples:** a few posts per slot, and a new channel's numbers are noisy. Treat results as directional, not proof.
- **Long-form data:** with ~1 long-form per episode, each long-form slot gets only 1–2 tries. That read will be weak unless the test runs longer.
- **Holidays:** late December is atypical (Christmas week). Those posts are flagged in the log and weighted lower.
- **Confounds:** topic and hook strength vary by episode. The rotation spreads them out, but it can't remove them.
