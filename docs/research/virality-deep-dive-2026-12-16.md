# Virality deep dive: what takes small Bible Shorts to 500K+ right now, and what we change (2026-12-16)

**Question:** what specifically makes small or new Bible-niche Shorts break out to 500K–1M+ views now (Nov–Dec 2026), and what should The Bible, Lived change?

**Why it matters:**
- **Shorts route to the Partner Program (YPP):** 1,000 subscribers plus 10M qualified Shorts views in 90 days. That is about **111,000 qualified views a day**. We get about 1K per YouTube Short.
- **New applicants from Feb 1, 2027** need **20M** qualified Shorts views in 90 days, or 8,000 watch hours ([YouTube blog](https://blog.youtube/news-and-events/new-opportunities-to-earn-and-changes-to-the-youtube-partner-program/)).
- **Honest read:** meeting 10M before Feb 1 would take several 1M+ breakouts in the next 6 weeks. That isn't impossible in this niche (§1 shows channels with 950–8K subscribers doing it), but it can't be planned. The plan below raises the odds of a breakout per Short; it doesn't promise one.
- **Subscriber pace:** 61 subscribers today. Reaching 1,000 by Jan 31 needs about 20 a day (46 days); the recent pace is about 8–10 a day (the subscriber pace is from the owner's monetization note, 2026-12-16).

**Builds on, does not repeat:** `viral-shorts-scan-2026-12-09.md`, `viral-shorts-scan-2026-12-14.md`, `channel-playbook-2026-12-10.md`, `viewed-vs-swiped-2026-12-13.md`, `docs/analytics.md`.

**Cost:** $0. No vidIQ credits used.

**Copying rule:** ideas and patterns only. Other channels' titles are quoted only to study their structure. Every topic in §5 is our own angle, checked against the WEB text.

---

## 0. Method and limits

**Sources (all free, metadata only; no video was downloaded or opened):**
1. **`tools/channel_tracker.py`** (public RSS), run 2026-12-16 15:54 UTC. It covers 35 channels and appended 740 rows to `data/research/channel_snapshots.jsonl`. Views and publish times are **exact [R]**.
2. **YouTube search** via `yt-dlp --flat-playlist`, with YouTube's own filter "this month + under 4 min, sorted by views". Read about 16:00 UTC; views are **exact [S]**.
   - Two queries returned results ("bible story shorts", "christmas bible shorts"), 87 unique videos. Raw data: `data/research/yt-search-this-month-2026-12-16.json`.
   - About 10 other queries were throttled and came back empty, so coverage is partial and biased toward what those two queries surface.
3. **Publish dates:** from each channel's public RSS where the Short is in its latest 15. Otherwise "≤ ~1 month" from the search filter.
4. **Subscriber counts:** from public channel pages, read 2026-12-16 (YouTube's rounded display).
5. **Cover frames:** 16 public cover images (`i.ytimg.com`) in a contact sheet: `img/virality-thumbs-2026-12-16.jpg`. Visual style is read from these only.
6. **Web:** official YouTube and TikTok pages where they exist, otherwise secondary and vendor sources. Each is labelled.

**Limits:**
- No spoken first lines, transcripts, retention or swipe data for other channels; watch pages sit behind a bot wall.
- "Hook" is inferred from the title and cover frame only.
- Lengths come from search metadata, so they are known only for searched Shorts.
- No TikTok per-video data for other accounts (no free source without login).
- Survivorship bias: we see the winners, not the many similar Shorts that flopped.

---

## 1. Outlier table: Bible/Christian Shorts at 500K+ from the last ~45 days

**Part A:** channels under 50K subscribers. Ordered by views. Three rows just under 500K are marked "near".

| # | Channel (subs, 12-16) | Title (theirs; pattern study only) | Views [src], read 12-16 | Published (age) | Length | Topic / reference | Hook and format (inferred from title and cover) |
|---|---|---|---|---|---|---|---|
| 1 | Quiet With God (32.8K) | Adam and Eve's Other Children (the part everybody skims) | 5,693,940 [S] | ≤ ~1 month (not in RSS window) | 180 s | Adam's "other sons and daughters", Gen 5:4 | "Skipped detail" in a famous text. Cover: classical painting with "THE FAMILY TREE · GENESIS 5" |
| 2 | Animated Bible Stories (19.4K) | Moses and the Burning Bush: The Staff Becomes a Serpent \| Exodus 4:2-4 | 4,490,977 [R] | Nov 29 (17 d); **+258K/day** | 16 s | Ex 4:2–4 | One miracle moment, scene name plus reference. Painterly-real with a gold reference band |
| 3 | Rest by Grace (4.49K) | They Tried to Throw Jesus Off a Cliff… But He Walked Through Them | 2,111,912 [R, 12-14] | Nov 1 (45 d) | n/k | Luke 4:28–30 | Danger, then "but" twist. Photoreal |
| 4 | HILA Stories (4.27K) | Worst day ever? Or the day He kept you | 2,110,128 [S] | Dec 6 (10 d) | **25 s** | Devotional, no Bible event | Reframe question. Photoreal street scene with a small text question. **A devotional exception** (§2) |
| 5 | ThinkBitz (10.9K) | The number 3 is written all over Jesus' story | 1,536,045 [R] | Dec 3 (13 d) | 91 s | Recurring "three"s (e.g. Matt 16:21; 26:34). The pattern claim is interpretive | Number pattern. Flat minimal illustration with a big "WHY IS THE NUMBER 3 EVERYWHERE?" |
| 6 | 1260 Days (~6.2K at the 12-14 scan; not re-read) | If You Were God, Would You Let Him Say No? | 1,316,041 [R] | Dec 7 (9 d) | n/k | Unclear. The cover shows Jesus touching a man's eyes (free will? inferred) | Second-person "if you were God" question. 3D animation, huge white text |
| 7 | Pocket Bible Stories (7.69K) | Only Two Men in Scripture Never Died | 945,178 [S] | Nov 30 (16 d) | 79 s | Enoch and Elijah (Gen 5:24; 2 Kings 2:11). **Same topic as our ep006** | Surprising-claim statement. Letterboxed painting with a small serif caption: cheap, calm |
| 8 | ON365 in Christ (6.55K) | Why Do Christians Eat Pork? \| Leviticus 11 & Acts 10 | 941,946 [S] | ≤ ~1 month | 123 s | Lev 11; Acts 10 | Everyday-practice question plus references. Watercolour illustration |
| 9 | Kutty Bible Stories Tamil (28.4K) | (Tamil) "How did the sunken iron axe head float?" \| Elisha Floating Axehead | 810,787 [S] | Nov 21 (25 d) | 89 s | 2 Kings 6:1–7 (our v013 topic) | Miracle question. Photoreal AI. **Tamil-language** |
| 10 | Bible Chronicles Telugu (4.03K) | (Telugu) "Ebed-Melech, the brave man who saved Jeremiah's life!" | 615,257 [S] | ≤ ~1 month | 121 s | Jer 38:7–13 | Obscure hero rescue. Photoreal AI. **Telugu** |
| 11 | Curious Origins (3.87K) | Satan Was BLUE?! | 560,375 [S] | Nov 15 (31 d) | 60 s | Art history: the 6th-century Ravenna mosaic (from the cover) | Shock fact plus "?!". Real artwork photo with bold labels |
| 12 | Saga Routes (4.72K) | Story Of The 12 Apostles | 525,249 [S] | Dec 5 (11 d) | 132 s | Apostles; mostly church tradition | List or story. Cover not checked |
| 13 | Yeshu Ki Rah (5.36K) | The Birth of Jesus Christ … Christmas Special | 511,652 [S] | Dec 2 (14 d) | 180 s | Nativity (seasonal) | Plain story label. Hindi/English channel |
| 14 | **Sir Aigbo Biblical TV (950)** | DAVID vs GOLIATH — Why David Picked Up Five Stones (Not Just One) | 504,393 [S] | Dec 9 (7 d) | 180 s | 1 Sam 17:40; the "four relatives" link (2 Sam 21:22) is a popular **interpretation** | Detail question on the most famous story. Photoreal AI with a huge yellow question |
| 15 | NASmedia (4.36K), near | Daniel Chapter 3: THEY REFUSED TO BOW … Fiery Furnace | 487,157 [S] | Dec 4 (12 d) | 179 s | Dan 3 | Defiance moment in CAPS. Photoreal |
| 16 | Gods Clips (3.62K), near | Jesus Is Crowned With Thorns \| The Soldiers Mock the King of Kings | 479,822 [S] | Dec 7 (9 d) | 61 s | Matt 27:27–31 | Passion scene label. Photoreal, film-like |
| 17 | Dust n Divine (7.78K), near | The Parable of the Ten Virgins … \| Matthew 25:1-13 | 464,289 [S] | ≤ ~1 month | 109 s | Matt 25:1–13 | Parable plus reference. Photoreal close-up of Jesus' face |

**Part B:** larger channels, for comparison (same window).

| Channel (subs) | Short | Views [src] | Published | Length |
|---|---|---|---|---|
| Lumiverb (84K+ at the 12-10 read) | Why Did God Wipe Out the Giants? | 4,910,698 [R] (+90K/day) | Nov 8 | 115 s (12-09 scan) |
| Lumiverb | Why Was a Dragon Waiting at Jesus' Birth? | 2,844,306 [R] | Nov 14 | n/k |
| Chris and Jasmin (family creator, 1.59M) | Jonah was inside the biggest fish for 3 days | 1,819,305 [S] | Dec 10 | 69 s |
| BELIEFCLIPS (90.6K) | If Jesus is God… why did He cry "My God, why have You forsaken Me?" | 1,310,451 [S] | Nov 18 | 178 s |
| BELIEFCLIPS | If Jonah was swallowed by a whale… how did he survive 3 days? | 1,023,010 [S] | ≤ ~1 month | 173 s |
| Off The Kirb Ministries (2.82M) | The most *MIND-BLOWING* Christmas Nativity fact I've ever learned | 756,156 [S] | Nov 29 | 146 s |
| BELIEFCLIPS | If 666 is the mark of the beast… whose name is it? | 728,908 [S] | Nov 19 | 177 s |
| Why Would God (56K) | Is It a Sin to Say "Jesus Christ!" When You're Mad? | 601,822 [S] | ≤ ~1 month | 93 s |

**Rising now (below 500K, very young):**
- "A Raven Brought Him Bread" (Animated Bible Stories): 392,468 [R] in 4.8 d.
- "Why You WON'T Stay in Heaven Forever" (Ten Second Truth, 8.48K): 402,637 [S] in 4 d, **21 s**, stick-figure cartoon.
- "Why Does the Number 7 Keep Showing Up Everywhere?" (ThinkBitz): 160,561 [R] in 5.7 d.
- **Bible quiz:** "Can You Name 6 Bible Books Starting With the Letter E?" (Praise the Lord Ministry, 15.1K): 308,779 [S]. A Tamil Christmas Bible-quiz series, "Part 11", has 316K.

**Excluded:** kids' songs and family vlogs, dance videos, official film clips (JESUS Film, Church of Jesus Christ), and channels with a 3-minute horizontal "story" that isn't Shorts-native.

---

## 2. Patterns: proven (2+ channels) vs one-offs

| # | Pattern | Evidence | Status |
|---|---|---|---|
| P1 | **Subscriber count is not a gate.** Shorts from channels with 950–8K subscribers reach 500K–2M within 1–3 weeks | 14 Shorts ≥500K from channels under 50K subs in ~45 days (Part A rows 1–14). 10 of them come from channels under 8K subs, and one from a channel with 950 | **Proven, many channels.** Matches TikTok's statement that follower count is not a direct ranking factor ([TikTok newsroom](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)) and YouTube's "seed audience" model ([TechCrunch on YouTube's Shorts explainer, 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)) |
| P2 | **A curiosity question or "skipped detail" about a famous text**, in the title and on the cover | Rows 1, 5, 6, 8, 9, 14, plus Lumiverb, BELIEFCLIPS and Why Would God. That is about 8 of 14 small-channel hits (rows 1, 4, 5, 6, 8, 9, 11, 14) and every big-channel hit in Part B | **Proven, 8+ channels.** Same finding as the 12-10 playbook, now confirmed on small channels |
| P3 | **Scene name plus verse reference** for one dramatic moment | Rows 2, 16, 17, plus "Then the Fire of the Lord Fell \| 1 Kings 18:37-38" (121K in ~3.5 d) | Proven on 3 channels, but only row 2 is huge |
| P4 | **2–6 huge words on the cover/first frame, over a character image** (not a text card) | Rows 5, 6, 8, 11, 14 and the quiz in the contact sheet. Small serif captions also work (row 7) | Proven, 5+ channels. Compare our "Be Still", which opened on a text card and kept only 19% of viewers |
| P5 | **Length is a barbell:** either ≤25 s (one moment) or 90–180 s (question → story → payoff). The 31–60 s middle is rare among hits | In the 87 searched Shorts: of the **25 at ≥500K, only 1 is 31–60 s (4%)**, 3 are ≤30 s and 18 are ≥90 s (11 at 151–180 s). Of the **60 under 500K, 12 are 31–60 s (20%)**. Median length 132 s vs 105 s | **Suggestive, not proven.** One search, small n, and the sample includes some off-niche kids' content. The long end is replicated on many channels (BELIEFCLIPS, Quiet With God, Sir Aigbo, NASmedia); the short end on 3 (Animated Bible Stories, HILA, Ten Second Truth). **Our Shorts are all 36–59 s, the exact band that is rarest among hits** |
| P6 | **Topic clusters with 2+ channels this month** | **Jonah:** Chris and Jasmin, BELIEFCLIPS (Lakepointe's Jonah hit was in the 12-09 scan). **Noah:** BELIEFCLIPS, Lumiverb, Mystery_nearyou (1.14M). **Elijah/Elisha:** Kutty (axe head), Animated Bible Stories (raven, fire), the Elisha/Elijah "movies". **Adam/Genesis 5:** Quiet With God, BELIEFCLIPS. **Jesus' passion:** BELIEFCLIPS, Gods Clips. **Daniel:** NASmedia (Dan 3), BREAD & PROMISE (lions' den, 352K). **Numbers in Scripture:** ThinkBitz ×2 (one channel). **Christmas facts:** Off The Kirb, Curious Origins, Lumiverb | Clusters are proven; single topics within them vary |
| P7 | **Visual style doesn't decide it.** Photoreal AI is most common, but painting/classical art (rows 1, 7, 11), flat minimal (5), stick-figure cartoon (Ten Second Truth) and 3D (6) all broke out | Contact sheet | Proven. Our $0 3D pillars and painting formats are not handicapped by style |
| P8 | **Non-English Bible Shorts** (Tamil, Telugu, Hindi) reach 500K–800K from 4–28K-subscriber channels | Rows 9, 10, 13 | Proven, 3 channels. Not for us now (one language, one voice) |
| P9 | **Devotional "reframe" Shorts can break out when very short and visual** | HILA, 25 s, 2.1M from 4.27K subs (also 1.86M at the 12-14 scan) | **One-off.** It contradicts "devotional doesn't work" only at 25 s; our 36 s Be Still did badly |
| P10 | **Volume doesn't buy views** | Tracker, 12-16: Why Would God posts 25 Shorts a week, median 3.3K; Superbook 14.8 a week, median 2.4K; Jesus Story Films 10 a week, median 4. BELIEFCLIPS posts 4.8 a week and has many hits | Proven (3 scans in a row) |

**Where our own numbers fit:**

| Format | Our Shorts (YouTube views) |
|---|---|
| Number, scale or twist hooks: our best | 3D lifespans 1,593 (22 h); race 1,474; worry-month 982; David's brother 938; debt 811 |
| Advice/concept | Forgiveness 253; Be Still 151 |

- Our order matches P2/P4: number, scale and twist hooks beat advice and text-card opens.
- What separates us from the 500K group is probably not the topic choice (several of our topics are the same clusters). It is more likely:
  - the **hold rate** (ours averages 43%; the 12-13 Studio screen shows 53% at best);
  - the **length band** (P5);
  - plain **number of attempts**: 1 hit in 10–20 Shorts is normal (playbook §3.1), and we have posted only about 10 Shorts.
- **Sample-size warning:** each of our formats has 1–3 Shorts, all at very different ages (16 h to 9 days). None of our rankings are statistically solid.

---

## 3. Documented tactics for getting Shorts into the feed faster

Strength labels:
- **Official:** a YouTube or TikTok page, or a YouTube spokesperson quoted by press.
- **Data:** a third-party dataset.
- **Weak:** vendor blog, anecdote or a single creator.

| Tactic | What the source says | Strength | Use for us |
|---|---|---|---|
| Quality over quantity; posting time doesn't matter | YouTube's Todd Sherman: the number of Shorts posted doesn't help traction; time of posting isn't a factor except for news; there is no ideal length; YouTube finds each Short a "seed audience" and widens it if they respond ([TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)) | Official, but from 2023 | Keep 1 a day; don't add volume |
| **Don't delete and re-upload** flops | Same source: re-uploading is treated as spam | Official (2023) | Never re-upload a weak Short; make a new cut with a new hook instead |
| Replays count as public views, but **YPP uses engaged/qualified views** | Since Mar 31, 2025, every start or replay counts as a public Shorts view. YPP eligibility and payouts use "engaged views" (no loops) ([TechCrunch](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted), [SEJ](https://www.searchenginejournal.com/youtube-changes-shorts-view-counts-no-change-to-monetization/543005/)) | Official (reported) | **Loops inflate the public count, not the YPP count.** Track Studio's engaged views for the goal |
| Seamless loop ending | Replays push average % viewed above 100% (eMarketer/Dash Social Q2 2026: wellness Shorts averaged 116%, attributed to loops); vidIQ cites a 2021 animator case ([vidIQ](https://vidiq.com/blog/post/double-youtube-watch-time-looping-shorts)) | Weak / anecdotal | A cheap test on $0 races and pillars only; don't expect YPP views from it |
| 3-minute Shorts, and the **Content ID trap** | Vertical videos up to 3 min are Shorts. **Shorts over 1 min with an active Content ID claim are blocked worldwide** and can't be recommended ([YouTube Help](https://support.google.com/youtube/answer/15424877?hl=en)) | Official | Any Short over 60 s must use claim-free music (our own or the YouTube Audio Library) |
| Related-video link on each Short | An official feature for linking a Short to a long-form, another Short or a live; YouTube suggests chaining a series of Shorts ([YouTube Help](https://support.google.com/youtube/answer/14075157)). Its effect is not measured publicly | Official feature; effect unproven | Link Part 1 → Part 2 and story Short → its long-form. $0 |
| Test batch of ~200–500 viewers; a gate around a 60% hold | Creator and vendor guides ([vidIQ](https://vidiq.com/blog/post/youtube-shorts-algorithm/), dev.to posts). The thresholds aren't published | Weak | Directional only. Our 43% average hold is the main lever either way |
| **"Inauthentic content" policy** (renamed July 15, 2025) | Not monetizable: content "that looks like it's made with a template", "templated storylines", and "AI-generated content made with generic or unoriginal templates". Allowed: the same intro/outro when the bulk differs ([YouTube Help, YPP policies](https://support.google.com/youtube/answer/1311392?hl=en)) | **Official** | Our races and pillars are templated by design. Each needs its own narration and teaching value, with varied openings, so the channel passes the YPP review. **This is a monetization risk, not a reach tactic** |
| Fan-funding tier | YouTube says the entry thresholds for fan funding and shopping stay unchanged in the 2027 update (same blog post) | Official | An earlier milestone; check the exact numbers in Studio when we get near them |

---

## 4. TikTok: why our posts stall at ~60 views, and fixes

**Our data** (Buffer, `analytics.md`):
- Most posts reach 57–74 views. Average watch is **3.9–9.1 s** on 36–55 s videos, so 11–18% is watched.
- The one exception, the Debt Short, reached 429 views with a **19.3 s** average watch (32%).
- TikTok profile (12-16): 3 followers, 10 videos, 64 likes.

**What the credible sources say:**
1. **Completion is the strong signal, followers are not.** TikTok lists "whether a user finishes watching a longer video from beginning to end" as a strong signal. It says neither follower count nor past hits are direct factors ([TikTok newsroom](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)). Official.
   - So the most likely cause is the first seconds. Viewers leave at 4–9 s, and TikTok stops after the first test batch.
   - The Debt Short held twice as long and got about 6× the views. That is consistent with this, at n = 1.
2. **Low views are not a ban.** TikTok: "If a video isn't getting many views, it also doesn't necessarily mean it broke a rule" ([For You feed standards](https://www.tiktok.com/community-guidelines/en/fyf-standards)). Official.
3. **Content that can't go on the For You feed:**
   - unoriginal or reproduced content "that does not have any new or creative changes";
   - QR codes.

   Repeated ineligible posts can make the whole account ineligible ([TikTok Integrity & Authenticity](https://www.tiktok.com/community-guidelines/en/integrity-authenticity/)). Official.
   - Our videos are original, so this should not apply. But a **visible YouTube element** (a "Subscribe" end card, a YouTube watermark) would look reposted. Our TikTok cuts already say "Follow", so keep checking this in QC.
4. **The AI label doesn't reduce distribution.** TikTok's help page says turning on the AI-generated setting "won't affect the distribution" ([TikTok Support](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content)). Official. Keep labelling.
5. **Scheduler/API posting:** no independent evidence of a reach penalty.
   - The largest dataset (vendor Zernio, 55.9M posts) found the same share of zero-view posts: 4.4% native vs 4.1% API ([Zernio](https://zernio.com/blog/do-scheduled-posts-get-less-reach.md)). Vendor data, weak.
   - A real difference: API posts can't attach TikTok library sounds.
6. **Search keywords:** captions, spoken words and on-screen text are reportedly indexed for TikTok search ([Hootsuite](https://blog.hootsuite.com/tiktok-seo/), [Buffer](https://buffer.com/resources/tiktok-seo/)). Practitioner advice, weak. But it costs nothing.

**Fixes** ($0, no fake engagement):
- **(a) TikTok-first opening.**
  - The spoken claim starts at 0.0 s, with the number or twist in huge words over motion.
  - No kicker, logo or reference card in the first 2 s.
  - Test: the next 4 TikTok posts. Measure average watch time against the 4–9 s baseline.
- **(b) Keyword-first captions.**
  - The first 5 words name the subject plainly ("Noah's ark timeline: …"), then 3–4 specific hashtags.
  - Drop generic ones like #Faith.
- **(c) Check Account Status** in the TikTok app (Creator tools) once for any warnings. **Owner action.**
- **(d) One native-upload A/B.** The owner posts one TikTok directly in the app with a TikTok library sound at low volume under our narration, against the usual Buffer post. n = 1, but it rules a cause in or out.
- **(e) Never delete low performers** on either platform.
- **(f) Put the formats that held best on TikTok first:** number hook 19 s, race 9 s.
- **(g)** Accept that TikTok follows YouTube. BELIEFCLIPS has 251.6K TikTok followers vs 90.6K on YouTube, so the same question format works there once it holds viewers.

---

## 5. Ranked changes for our channel

Ranked by evidence × expected effect × cost. Each is testable against our own rolling median, judged on 48 h views and the Studio "stayed to watch" %.

| Rank | Change | Evidence | Cost | Test and measure |
|---|---|---|---|---|
| **1** | **Frame 1 = a question or a hard number in 2–6 huge words over a moving image, spoken in the first sentence.** Title = the same question or claim. No text-card or kicker opening | P2 and P4 (8+ channels). Ours: number/twist Shorts stayed 45–53%, text-card open 19%; our two best starts are a number (969 years) and a question (who's named most) | **$0** (packaging) | Every new Short. Target: stayed % above 50 (our average is 43%) |
| **2** | **More $0 number/scale Shorts (3D pillars, races, timelines) on the hottest clusters:** Genesis 5, Noah, giants (canonical), Elijah | Our top 2 Shorts are both $0 formats. ThinkBitz numbers reached 1.54M from 10.9K subs; BELIEFCLIPS/Quiet With God Genesis 5 Shorts 3.3M and 5.7M | **$0** | Ideas T1, T2, T7, T8 below. Compare with the race/pillar median (about 1.5K at ~1 day) |
| **3** | **Length test, both ends of the barbell:** (a) 2 long Shorts of 90–150 s (question → story → payoff); (b) 2 single-moment Shorts of 15–25 s re-cut from owned clips (e.g. the fire falling, the staff and serpent from v020) | P5 (suggestive). 31–60 s is the band rarest among hits. 16 s and 25 s Shorts reached 4.5M and 2.1M. Note: over 60 s needs claim-free music | (a) **$0** for a pillar/race; a story version is **paid** (~$3.50–5). (b) **$0** | Average seconds watched, stayed %, 48 h views against our 36–59 s Shorts. Keep whichever end wins |
| **4** | **Story Shorts only from 2+-channel clusters**, with a detail the viewer skipped: Elijah/Elisha, Daniel 3, Noah, Jesus' passion, canonical giants | P6 | **Paid**, ~$2.30 per AI story Short (v020–v022 actual) | T3–T6, T9–T11. Compare with the story-Short median (about 600–940 views) |
| **5** | **TikTok package:** TikTok-first opening, keyword-first caption, one Account Status check, one native-upload A/B, no deletions | §4 (official on completion and followers; weak on SEO) | **$0** | Average watch on TikTok > 10 s and views > 150 on 3 of the next 6 posts |
| **6** | **Chain Shorts:** a related-video link from every Short to its pair or long-form, plus "Part 1/2" on screen for paired topics (e.g. T1 → T2) | Official feature; effect unmeasured (weak) | **$0** | Studio traffic source "Shorts → related video" |
| **7** | **Seamless loop endings** on races and pillars: the last line runs into the opening frame | Weak (anecdotal). Only public views rise, not YPP engaged views | **$0** | Average % viewed > 100% on loop vs non-loop races |
| **8** | **Inauthentic-content guard:** every race/pillar gets its own spoken framing, a varied first frame and a teaching payoff; never two identical-template Shorts on the same day | Official YPP policy (July 2025) | **$0** | Checklist item in QC before scheduling |
| **9** | **Keep 1 Short a day; no extra volume; no re-uploads** | Official (2023) plus tracker P10 | **$0** | Already the rule |
| **10** | **One Bible-quiz Short** (3 questions, a 3-second answer timer, the answer on screen with its reference) | 2 channels, different languages (weak) | **$0** | Comments per 1K views and stayed %. One test only |

---

## 6. New Short topics with our own angle (scripture checked against WEB, `data/bible/engwebp_vpl.txt`)

None of these copies another creator's title, script or cover. Arithmetic is ours and labelled. Interpretation is marked **[interp.]**. None covers our existing v001–v022, races or pillars p000–p004.

| # | Working title (ours) | Scripture (WEB, checked 12-16) | Angle and accuracy notes | Format and cost |
|---|---|---|---|---|
| T1 | **Adam Was Still Alive When Noah's Father Was Born** | Gen 5:3–32 (ages); Gen 5:5 "nine hundred thirty years" | Our arithmetic from the WEB (Masoretic) ages: Lamech is born in year 874 after Adam's creation; Adam dies in year 930, so 56 years of overlap. **[interp.]** This assumes the genealogy has no gaps, which scholars debate. The Greek (Septuagint) ages differ. Say both on screen in one line | **$0** 3D timeline pillar (p000 style). Proven cluster: Genesis 5 |
| T2 | **Noah Was in the Ark for More Than a Year, Not 40 Days** | Gen 7:11, 7:13 (entered on the 600th year, 2nd month, 17th day); 7:12 (40 days of rain); 7:24 (waters "one hundred fifty days"); 8:13–16 (dry on the 601st year, 2nd month, 27th day; "Go out of the ship") | Our arithmetic: 1 year and 10 days by the text's month and day dates. The exact day count depends on the calendar, so say "a little over a year". Follow-on: the Methuselah line from T1 ("his recorded age runs out in the flood year", computed, Masoretic; the text never says how he died) | **$0** calendar/timeline. Part 2 of T1 (chain with change 6) |
| T3 | **Elijah Soaked His Own Altar. Four Jars, Three Times** | 1 Kgs 18:22 (450 prophets of Baal); 18:33–35; 18:38 ("licked up the water that was in the trench") | The text says four jars, three times, then a filled trench. "12 jars" is our arithmetic and should be shown as 4 × 3. No claim about jar size | Paid AI story (~$2.30), or re-use Elijah assets. Proven cluster: Elijah |
| T4 | **They Walked Out of the Fire Without Even Smelling of Smoke** | Dan 3:23–27 (3:27: "The smell of fire wasn't even on them"); 3:28 ("who has sent his angel") | The twist is the king's count: three men thrown in, four seen walking (3:24–25). **[interp.]** Who the fourth figure is: in the text the king says "like a son of the gods" and later "sent his angel"; some Christians read it as Christ. Present both, decide neither | Paid AI story. Cluster: Daniel (NASmedia, BREAD & PROMISE) |
| T5 | **The Prophet Was Pulled Out of the Mud With Old Rags** | Jer 38:6–13 (cistern, 30 men, "rags and worn-out garments"); 39:15–18 ("because you have put your trust in me") | Ebedmelech the Ethiopian, a palace official, risks the king's anger, and God later sends him a personal promise. Hook on the rags detail | Paid AI story. Evidence: one channel (Telugu, 615K), so weaker |
| T6 | **Two Men Climbed a Cliff to Face a Garrison** | 1 Sam 14:6 ("no restraint on the LORD to save by many or by few"); 14:13–14 ("climbed up on his hands and on his feet"; "about twenty men") | Jonathan and his armor bearer. Keep it bloodless: the climb and the line in 14:6 are the payoff | Paid AI story. Evidence: one channel at 385K (weak) |
| T7 | **One Giant Had 24 Fingers and Toes** | 2 Sam 21:20–22 ("six fingers on every hand and six toes on every foot, twenty-four in number"); 1 Chr 20:6 (same detail) | Canonical giants only. He is killed by Jonathan, son of David's brother Shimei (21:21), so David's nephew. No Nephilim claims, no height claim (the text gives none). The giants topic is still the hottest (4.9M); p004 Og's bed was already approved | **$0** 3D hand-to-scale pillar, or paid story. **Owner check:** giants topic (playbook #12) |
| T8 | **By Solomon's Day, Two Things Were Missing From the Ark** | Heb 9:4 (manna pot, Aaron's rod, tablets); 1 Kgs 8:9 ("nothing in the ark except the two stone tablets") | Both texts are explicit. **[interp.]** What happened to the pot and the rod is not recorded; say so plainly. Related demand: BELIEFCLIPS "Ark disappear" (330K) | **$0** 3D ark model; items fade |
| T9 | **They Travelled a Whole Day Before Noticing Jesus Wasn't With Them** | Luke 2:41–49 (2:44 "supposing him to be in the company, they went a day's journey"; 2:46 "After three days"; 2:49) | Use the WEB's "didn't know it" (2:43); don't blame. **[interp.]** That they travelled with a large group of relatives is implied by 2:44. Related demand: BELIEFCLIPS "18 years" (296K) | Paid AI story, or re-use Christmas Holy Family assets (cheaper) |
| T10 | **John Counted the Fish: 153** | John 21:11 ("one hundred fifty-three great fish … the net wasn't torn") | A number hook, ThinkBitz-style, but text-only: John records the count and the unbroken net. **[interp.]** Theories about what 153 means exist; either leave them out or label them "suggestions, none certain" | Paid AI story, or $0 with existing Galilee assets if any |
| T11 | **God Hid Elijah in Jezebel's Home Country** | 1 Kgs 16:31 (Jezebel, "daughter of Ethbaal king of the Sidonians"); 17:9 ("Zarephath, which belongs to Sidon"); 17:14–16; Luke 4:25–26 | Both facts are explicit. **[interp.]** The irony is our observation; say "the Bible doesn't explain why". It links to v021 Nazareth: Jesus cites this widow in that very sermon (Luke 4:25–26), so pair them with the related-video link | Paid AI story. Cluster: Elijah |
| T12 | **3 Noah Questions: Can You Get All Three?** | Gen 7:12 (40 days of rain); 7:24 (150 days); 7:2 ("seven pairs of every clean animal" in the WEB) | Quiz format (change 10). **Accuracy flag:** translations differ on 7:2 ("seven" vs "seven pairs"), so the answer card says "in the WEB". No "most people get this wrong" claims; we can't verify them | **$0** quiz |

**Checked and dropped:**
- **Anna "84 years":** Luke 2:37 in the WEB reads "a widow for about eighty-four years". Other translations read it as her age, so a number hook would mislead.
- **"Why five stones":** the "for Goliath's four relatives" reading is an interpretation, and the angle is another creator's.
- **"Satan was blue" art history:** church history; one channel only; image licences unclear.

---

## 7. What would change this read
- A Studio export of **engaged views** and **stayed %** for every Short. The YPP count uses engaged views.
- Two weeks of the length and opening tests (changes 1 and 3), n ≥ 4 each.
- If YouTube search stops throttling: repeat the "this month, under 4 min" search for 6–8 niche queries to firm up P5. Re-run by the every-2-days scan.

## Sources (web)
- YouTube blog, YPP changes 2027: https://blog.youtube/news-and-events/new-opportunities-to-earn-and-changes-to-the-youtube-partner-program/
- YouTube Help, three-minute Shorts: https://support.google.com/youtube/answer/15424877?hl=en
- YouTube Help, related video on Shorts: https://support.google.com/youtube/answer/14075157
- YouTube Help, YPP policies (inauthentic/reused content): https://support.google.com/youtube/answer/1311392?hl=en
- TechCrunch, YouTube on the Shorts algorithm (2023): https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/
- TechCrunch, Shorts view counting change (2025): https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted
- Search Engine Journal, no change to monetization: https://www.searchenginejournal.com/youtube-changes-shorts-view-counts-no-change-to-monetization/543005/
- vidIQ, looping Shorts (anecdotal): https://vidiq.com/blog/post/double-youtube-watch-time-looping-shorts
- vidIQ, Shorts algorithm 2026 (secondary): https://vidiq.com/blog/post/youtube-shorts-algorithm/
- TikTok newsroom, how For You recommends: https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you
- TikTok For You feed standards: https://www.tiktok.com/community-guidelines/en/fyf-standards
- TikTok Integrity & Authenticity: https://www.tiktok.com/community-guidelines/en/integrity-authenticity/
- TikTok Support, AI-generated content: https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content
- Zernio, API vs native posting (vendor): https://zernio.com/blog/do-scheduled-posts-get-less-reach.md
- Hootsuite / Buffer, TikTok SEO (practitioner): https://blog.hootsuite.com/tiktok-seo/ , https://buffer.com/resources/tiktok-seo/
