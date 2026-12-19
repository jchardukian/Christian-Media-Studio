# How YouTube Shorts and TikTok decide which short videos to push (research as of Dec 18, 2026)

Context: 2-week-old faceless Christian/Bible Shorts channel, 76 subs, ~8.4K views / 28 days, "stayed to watch" ~43%.
Labels used: **[OFFICIAL]** = YouTube/TikTok's own pages or staff on the record; **[3RD-PARTY]** = analysts/vendors/press; **[ESTIMATE]** = numbers without a disclosed method or official backing.

## 1. What YouTube itself says about the signals for Shorts distribution

### Takeaway
YouTube's on-record model (mostly from the 2023 Todd Sherman / Rene Ritchie Creator Insider Q&A, plus Help pages) is: each Short is shown in the swipe feed to a small "seed" audience, and how that audience reacts (chose to view vs swiped away, how much they watch, satisfaction) decides whether it expands or tapers off. YouTube has never published weights or thresholds. Subscriber count, posting volume and time of day are not, per YouTube, direct levers.

### Cited Findings
- **Seed audience [OFFICIAL, Aug 2023]:** Todd Sherman (then Shorts product lead): "sometimes those algorithms will go and effectively find like a seed audience." A Short can then get much more traffic or taper off, which explains view counts that rise and then stop. — [TechCrunch, Aug 25 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/); original Creator Insider video: [YouTube, Aug 23 2023](https://www.youtube.com/watch?v=n3jsYK_-aRU&t=388s) (quoted via [OutlierKit](https://outlierkit.com/resources/youtube-shorts-algorithm/))
- Sherman: "The audience is the algorithm." He described early views for new creators as "exploratory." Rene Ritchie said these early views are "more like impression than traditional views." — [OutlierKit transcript summary of Creator Insider](https://outlierkit.com/resources/youtube-shorts-algorithm/) (auto-transcript; wording may differ slightly)
- **Why Shorts differ from long-form [OFFICIAL, 2023]:** On long-form, a tap to watch is a deliberate choice that drives recommendations. In Shorts, "people are swiping through content not knowing what comes next," so the feed needs more variety. — [TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- **Viewed vs swiped away [OFFICIAL metric, weight not disclosed]:** YouTube Help defines it as "the percentage of times that viewers viewed your Shorts versus swiped away" ("How many chose to view"). — [YouTube Help, Shorts analytics](https://support.google.com/youtube/answer/12942217?hl=en&co=YOUTUBE._YTVideoType%3Dshorts). Buffer reports that a higher rate raises the chance a Short is served more [3RD-PARTY interpretation]. — [Buffer](https://buffer.com/resources/youtube-shorts-algorithm/). Fliki notes that YouTube has not confirmed this number is itself the ranking signal. — [Fliki](https://fliki.ai/blog/youtube-shorts-algorithm)
- **Satisfaction, likes, shares, dislikes, surveys [OFFICIAL, Sept 2021, all-YouTube, not Shorts-specific]:** YouTube's VP of Engineering Cristos Goodrow: clicks alone were dropped as a goal in 2012 in favor of watch time. Survey ratings define "valued watch time" ("Only videos that you rate highly with four or five stars are counted"), and a model predicts survey answers for people who were not surveyed. Shares and likes are positive signals ("people are more likely to be satisfied by videos that they share or like"), with weights adjusted per user. Dislikes are negative. There is no fixed formula. — [YouTube Blog, "On YouTube's recommendation system," Sept 15 2021](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/)
- **Competition and recency [OFFICIAL, undated Help page, ©2026]:**
  - "The Shorts feed, with its snackable and trendy nature, may tune up on the recency of content."
  - "If other videos perform even better, your content may not reach as many viewers."
  - "An individual video's underperformance does not penalize a channel overall," but "Long-term channel performance can be affected" if viewers keep skipping your recommended videos.
  - For new channels, "a key factor here is developing a critical mass of content."
  - Monetization status does not affect ranking. Mixing formats "will not inherently confuse the algorithm."

  — [YouTube Help 16559651, "Good to know about recommendations"](https://support.google.com/youtube/answer/16559651?hl=en)
- **Subscribers [OFFICIAL]:** YouTube's Help page says subscriber counts include inactive viewers, that "viewers skip a majority of videos in their subscription feeds," and points creators to Unique Viewers instead. — [YouTube Help 16559651](https://support.google.com/youtube/answer/16559651?hl=en). I found no official YouTube statement that subscriber count is a Shorts ranking input. (TikTok explicitly says follower count is *not* a direct factor; see section 4.)
- **Originality update [OFFICIAL, Oct 1–2 2026]:** In a YouTube Help Community post, YouTube said "we're updating our recommendation systems to further prioritize original content." It will "reduce the reach of content re-uploaded from other creators without adding anything of your own." The change is to recommendations, not monetization. YouTube did not define the line between original and unoriginal precisely, and press could not confirm a rollout date. — [9to5Google, Oct 2 2026](https://9to5google.com/2026/10/02/youtube-wont-recommend-unoriginal-shorts/); [YouTube Help Community post](https://support.google.com/youtube/blog/470890423/prioritizing-original-content-on-shorts?hl=en) (could not load its body); [Digital Music News](https://www.digitalmusicnews.com/2026/10/02/youtube-shorts-prioritize-original-content/)
- **Thumbnails [OFFICIAL, 2023]:** Sherman: "Most thumbnails are never seen because people are in the feed." — [OutlierKit / Creator Insider](https://outlierkit.com/resources/youtube-shorts-algorithm/)
- **Hashtags [OFFICIAL, 2023]:** Sherman called hashtags useful but said there is no general rule. — [TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- **Delete and re-upload [OFFICIAL, 2023]:** Sherman: "There is a risk there that that gets seen as spam in our systems." — [OutlierKit / Creator Insider](https://outlierkit.com/resources/youtube-shorts-algorithm/)
- **Loops and rewatches:** Since March 2025, a replay counts as a public view (see section 2). I found no official YouTube statement that loops are a ranking signal. They plausibly feed watch-time and average % viewed, which can exceed 100%. This is an inference, not a documented fact.
- **Benchmarks [3RD-PARTY / ESTIMATE]:** YouTube publishes no official targets for viewed-vs-swiped or retention. — [Bytecap evidence synthesis, Jul 2026](https://www.bytecap.io/research/youtube-shorts-retention-benchmarks)
  - The most-cited bands come from an April 2023 creator study of about 5,400 Shorts across 33 channels. Top performers usually had 70–90% viewed-vs-swiped, and Shorts under 60% rarely did well. This predates the March 2025 view-count change. — [search summary citing the study; see ContentStudio guide](https://contentstudio.io/blog/youtube-shorts-analytics-guide)
  - Third-party tiers put 70–79% as decent and 80%+ as strong. — [Shortimize](https://www.shortimize.com/blog/youtube-shorts-retention-rate)
  - Average percentage viewed figures conflict: vidIQ reports its own Shorts average 73.6% APV, while another analysis puts the median Short at about 45%. — [vidIQ](https://vidiq.com/blog/post/youtube-shorts-algorithm/); [Quso](https://quso.ai/research/video-retention-benchmarks)

### Inferences
- If the channel's "stayed to watch" of about 43% is the Shorts feed "viewed vs swiped away" metric (newer Studio labels appear to use "stayed to watch"), then 57% of feed impressions are swiped away within the first moments. Against the third-party bands (60–70% or more for Shorts that expand), this is the most likely single reason for stalled distribution. The fix sits in the first 1–2 seconds: the opening frame, the first spoken line and the on-screen text. Production polish later in the video does not help here.
- If 43% is instead average % viewed, it sits near the third-party median (about 45%) and is not the main problem.
- **Recommended check:** In Studio, open Advanced Mode for each Short and confirm which metric 43% is, because the two readings need different fixes.
- Satisfaction signals (likes, shares, surveys) matter but are secondary for a 2-week channel. A seed audience that swipes away never reaches the like or share stage.

### Gaps
- No official weights or thresholds exist for any Shorts signal. YouTube says it deliberately withholds them to prevent gaming. — [TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- I found no Shorts-specific official statement on satisfaction surveys, comments or loops as ranking inputs. The 2021 statement covers YouTube recommendations generally.
- I found no 2025–2026 Shorts-team interview with signal detail newer than the 2023 Sherman Q&A. I also could not load the body of the Oct 2026 originality post directly.

## 2. YouTube's 2025 view-count change and "engaged views"

### Takeaway
Since March 31 2025, a public Shorts view counts every time a Short starts or replays, with no minimum watch time. The old intent-based count lives on as "engaged views," which drive monetization and most analytics. YouTube says recommendations did not change. In August 2026 the same first-frame counting was extended to long-form and Live.

### Cited Findings
- **The change [OFFICIAL, via press]:** Announced around March 26 2025 and effective March 31 2025. A Shorts view now counts when it starts to play or replay, with no minimum watch time. The old metric became "engaged views," shown in Analytics Advanced Mode. — [TechCrunch, Mar 26 2025](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted); [Tubefilter](https://www.tubefilter.com/2025/03/26/youtube-shorts-views-counting-stats/); [Entrepreneur](https://www.entrepreneur.com/business-news/youtube-shorts-will-see-more-view-counts-earnings/489190)
- **Monetization [OFFICIAL, via press]:** YPP earnings still use engaged views and engaged watch hours. YPP eligibility still uses "qualified views." — [Search Engine Journal](https://www.searchenginejournal.com/youtube-changes-shorts-view-counts-no-change-to-monetization/543005/)
- **2026 extension [OFFICIAL, Aug 19 2026 blog]:** "Starting August 24, 2026, views across YouTube are counted from the first frame going forward." An engaged view is "clicking to watch or watching past the initial seconds." "The vast majority of analytics remain anchored on engaged views," and "there's no change to recommendations — the algorithm." There is also "no change to the YouTube Partner Program." — [YouTube Blog, "Engaged views explained"](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/)
- **Earlier view intent [OFFICIAL, 2023]:** Sherman: a view should "encode for your intent of watching." YouTube does not publish the engaged-view threshold and changes it over time. — [TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)

### Inferences
- The channel's 8.4K public views overstate real reach. Engaged views (Advanced Mode) are the number to track for both distribution health and the monetization goal.
- **YPP path:** The Shorts route is 10M valid public Shorts views in 90 days. Whether "valid" now equals the new public count or engaged/qualified views should be verified on the YPP page; YouTube's statements say eligibility uses "qualified views." This sits in another researcher's scope, so verify there.
- **Replays:** Because replays now count publicly, a looping Short inflates public views. The ranking effect of loops is unknown (see section 1).

### Gaps
- YouTube has not published the exact seconds threshold for an engaged Shorts view.
- I did not fetch the YPP eligibility page in this pass.

## 3. Posting cadence, posting time, series/playlists and the "related video" link

### Takeaway
On the record, YouTube says neither volume nor time of day is a ranking lever. Posting many low-quality Shorts can hurt, and deleting and re-uploading risks a spam flag. There is a credible but unconfirmed third-party observation that since about September 2025 the Shorts feed favors recent uploads (under about 30 days), and YouTube's Help page now says the Shorts feed "may tune up on the recency of content." The related-video link is a traffic bridge, not a documented reach booster. I found no evidence that series or playlists change Shorts feed distribution.

### Cited Findings
- **Volume [OFFICIAL, 2023]:** Sherman: "There is nothing in our systems that's like when you hit the five video or 10 short threshold per day." Quality matters over quantity, and lots of lower-quality clips can have negative effects. — [OutlierKit / Creator Insider](https://outlierkit.com/resources/youtube-shorts-algorithm/); [TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- **Time of day [OFFICIAL, 2023]:** "It's not something that we think about optimizing for," except for news, where freshness matters. — [OutlierKit / Creator Insider](https://outlierkit.com/resources/youtube-shorts-algorithm/); [TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- **Timing studies [3RD-PARTY]:**
  - Buffer, about 1M videos (Apr 2025): best Shorts slot Wednesday 4pm, then Thursday and Monday 4pm.
  - Buffer, 1.8M videos (2026): Friday best, with 4, 6 and 7pm the top slots.
  - Metricool (about 800K videos) found no one-size-fits-all answer.

  These are correlational and audience-dependent. — [Buffer 1M](https://buffer.com/library/best-time-to-post-on-youtube/); [Buffer 1.8M](https://buffer.com/resources/best-time-to-post-on-youtube/); [Metricool](https://metricool.com/best-time-to-post-on-youtube/)
- **Recency shift [3RD-PARTY, unconfirmed]:** Mario Joos (CEO of Stokes Twins) shared data showing "dozens of channels" saw Shorts older than 30 days drop sharply in September 2025 ("the flattening"), while newer uploads were unaffected. Tim Chesney: "in September all of the evergreen videos simply tanked." YouTube did not respond. — [Tubefilter, Dec 5 2025](https://www.tubefilter.com/2025/12/05/youtube-shorts-algorithm-change-new-uploads/); [Search Engine Journal](https://www.searchenginejournal.com/youtube-shorts-algorithm-may-now-favor-fresh-over-evergreen/562661/). YouTube's own Help page now says "The Shorts feed… may tune up on the recency of content" [OFFICIAL, undated]. — [YouTube Help 16559651](https://support.google.com/youtube/answer/16559651?hl=en)
- **Unlisted then public [OFFICIAL]:** "Should not significantly impact its overall performance." — [YouTube Help 16559651](https://support.google.com/youtube/answer/16559651?hl=en)
- **Related video link [OFFICIAL feature, no reach claim]:** The link "allows you to showcase your Videos, Shorts, and Live in the Shorts player" as a clickable link under the handle. — [YouTube Help 14075157](https://support.google.com/youtube/answer/14075157). One 3rd-party report says a large entertainment channel saw +20% long-form views after linking [3RD-PARTY, unverified]. — [Spotter/The Spot](https://spottercommunity.beehiiv.com/p/increase-views-from-related-shorts). I found no official claim that the link raises or lowers the Short's own feed distribution.
- **Series and playlists:** OutlierKit's changelog mentions a Sept 23 2026 "series" change but cites no official source. — [OutlierKit](https://outlierkit.com/resources/youtube-shorts-algorithm/). I found no official evidence that series or playlists affect Shorts feed reach.
- **Back catalog [OFFICIAL]:** A substantial back catalog "signals to the algorithm that your content is valuable and engaging." — [YouTube Help 16559651](https://support.google.com/youtube/answer/16559651?hl=en)

### Inferences
- The owner's rule of posting every day or every other day is fine. It gives more seed tests, and each Short is judged on its own. More posts do not raise reach per post, and weaker posts gain nothing from volume. This matches the owner's "only high quality" direction and YouTube's own advice.
- Posting-time tests will mostly measure noise at this channel size (hundreds of views per post). It is a low priority.
- If the recency shift is real, older Shorts that still get views are the exception, and new Shorts carry the channel. That makes each new Short's first-second hook more important.

### Gaps
- No controlled or official data shows that cadence, posting time or playlists change Shorts reach.
- YouTube has not confirmed the September 2025 recency change.

## 4. What TikTok says about For You ranking, 2025–2026 changes and cold start

### Takeaway
TikTok officially says For You ranking predicts each viewer's likely interactions (finish, skip, watch time, like, share, comment, follow, "Not Interested") and combines those predictions into one score. Finishing a video is named a "strong indicator," and follower count is explicitly not a direct factor. TikTok gives no official cold-start curve; the "stuck at 0–200 views" lore comes from vendors. The main 2025–2026 changes are the US joint venture retraining the algorithm on US data (Jan 2026) and the Content Check Lite pre-check tool (July 2025).

### Cited Findings
- **Signals [OFFICIAL, Jun 18 2020]:** Ranking signals listed:
  - user interactions: likes, shares, follows, comments, content created;
  - video information: captions, sounds, hashtags;
  - device and account settings, which carry lower weight.

  A strong indicator, such as "whether a user finishes watching a longer video from beginning to end," gets greater weight than a weak one, such as being in the same country. "Neither follower count nor whether the account has had previous high-performing videos are direct factors." Videos "that have just been uploaded or are under review" may be ineligible. Duplicated content and spam are not recommended. — [TikTok Newsroom, "How TikTok recommends videos #ForYou"](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)
- **Prediction-score model [OFFICIAL, transparency center, ©2025]:** The system predicts liking, sharing, commenting, "Not Interested," following the author or visiting the profile, finishing, skipping, favoriting, "spending a certain amount of time viewing," and tapping the sound. "By combining prediction scores for each of these interactions, we can arrive at an overall score for each video."
  - **Video-side inputs:** posting time, region, language, soundtrack, length and hashtags.
  - **Similarity check after ranking:** consecutive videos that are too similar, such as ones using the same sound, are swapped out.
  - **Eligibility:** candidates must pass "initial content moderation"; content from accounts under 16, and content "not suitable for a broad audience," is ineligible; feeds must include creators from the viewer's region.

  — [TikTok Transparency, Recommendation system](https://www.tiktok.com/transparency/en/recommendation-system/)
- **Rewatches [3RD-PARTY]:** Many blogs call completion and rewatch the top signals. Claims such as "a 2.0x rewatch rate beats high likes" are not official figures. — [Hootsuite](https://blog.hootsuite.com/tiktok-algorithm/); [Fanpage Karma](https://www.fanpagekarma.com/insights/the-2025-tiktok-algorithm-what-you-need-to-know/). TikTok officially lists finishing, watch time and skips, but does not mention rewatch by name.
- **2025–2026 changes:**
  - **Content Check Lite [OFFICIAL feature, Jul 30 2025]:** a TikTok Studio pre-check that tells creators whether a video is likely to be eligible for For You. — [search summary of TikTok announcement via Hootsuite/SocialPilot](https://blog.hootsuite.com/tiktok-algorithm/)
  - **US joint venture [OFFICIAL, Jan 23 2026]:** the new TikTok USDS JV will "retrain, test and update" the recommendation algorithm on US user data, hosted in Oracle's cloud. US creators stay discoverable globally. — [TikTok Newsroom JV announcement](https://newsroom.tiktok.com/announcement-from-the-new-tiktok-usds-joint-venture-llc?lang=en); [TechCrunch Dec 30 2025](https://techcrunch.com/2025/12/30/heres-whats-you-should-know-about-the-us-tiktok-deal); [Times of Israel](https://www.timesofisrael.com/tiktok-finalizes-deal-to-create-us-entity-and-retrain-algorithm-avoiding-ban/). I found no credible reporting on specific ranking-signal changes from the retraining.
- **Cold start [3RD-PARTY only]:** No official TikTok documentation describes a 0–200-view phase or a mandatory warm-up. Explanations from creators and vendors (small test batch, then expand or stop) often come from sellers of warm-up or automation tools, so treat them with skepticism. — [Sotrender, Oct 2025](https://www.sotrender.com/blog/2025/10/why-does-my-tiktok-have-0-views/); [GeeLark](https://www.geelark.com/blog/tiktok-views-stuck/)

### Inferences
- For the TikTok account, posts at 7–90 views mean the first test batch is responding weakly, the post is being held as ineligible or under review, or the post is classed as duplicate or spam.
- The duplicate risk matters here. Cross-posting identical files with YouTube watermarks or captions, or near-identical template videos, could trigger TikTok's duplicate-content exclusion and its similarity dispersal. This is inferred from the official rules, not confirmed for this account.
- **Recommended check:** Run Content Check Lite on each TikTok upload, and check whether any post shows "ineligible for For You."
- Because follower count is not a direct factor, a small account is not structurally capped. Each video gets judged on its predicted interactions.

### Gaps
- TikTok publishes no numeric weights, no initial batch size and no expansion thresholds.
- I could not retrieve the current TikTok Help Center For You article (redirect to an empty page) or Creator Academy pages directly.
- No reliable data exists on how the 2026 US retrain changed distribution.

## 5. Why new posts stall at 100–300 views while older posts keep getting views

### Takeaway
Official explanation: each new Short gets an exploratory seed test (the first few hundred "impression-like" views). It expands only if that seed audience chooses to view and keeps watching more than competing Shorts do, so a stall at 100–300 is the normal "test failed or plateaued" outcome. Older Shorts that keep getting views have found a pocket of viewers who respond well: the algorithm "never gives up" on a video and can resurface it. Since late 2025 that long tail may be weaker on Shorts.

### Cited Findings
- **Seed test [OFFICIAL]:** Sherman: a Short can gain "a few hundred or a few thousand views and then stop" as the system looks for an audience. — [TechCrunch 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/); [Search Engine Journal 2023](https://searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953)
- **Resurfacing [OFFICIAL]:** Rene Ritchie (April 2024 Q&A): a Short that underperforms won't go much beyond the initial impression-like views, "though it may blow up another day." In June 2024 he said the algorithm never gives up on a video. — [summary of Rene's Top Five posts, YouTube Blog](https://blog.youtube/creator-and-artist-stories/renes-top-five-june-28-2024/); [onlinemarketing.de write-up](https://onlinemarketing.de/social-media-marketing/warum-so-viele-shorts-nach-1-000-views-stagnieren) (search-summary level; exact quotes not verified on the page)
- **Relative competition [OFFICIAL]:** "If other videos perform even better, your content may not reach as many viewers." — [YouTube Help 16559651](https://support.google.com/youtube/answer/16559651?hl=en)
- **Long-term effect of skips [OFFICIAL]:** Long-term channel performance can be affected if viewers repeatedly skip a channel's recommended videos. — [YouTube Help 16559651](https://support.google.com/youtube/answer/16559651?hl=en)
- **Recency [3RD-PARTY + OFFICIAL hint]:** evergreen Shorts views fell from Sept 2025 per Joos and Chesney. — [Tubefilter](https://www.tubefilter.com/2025/12/05/youtube-shorts-algorithm-change-new-uploads/). YouTube Help says the Shorts feed may weight recency. — [YouTube Help 16559651](https://support.google.com/youtube/answer/16559651?hl=en)
- **Originality [OFFICIAL, Oct 2026]:** reduced reach for re-uploaded or unoriginal content. — [9to5Google](https://9to5google.com/2026/10/02/youtube-wont-recommend-unoriginal-shorts/)

### Inferences (diagnostic for this channel)
1. **Most likely cause:** weak first-second hold (43% stayed versus third-party bands of 60–70% or more). New Shorts fail the seed test and stop at 100–300. Older Shorts that keep getting views probably had better hooks or topics, or matched a durable search or browse interest.
   - **Recommended comparison:** compare "stayed to watch" and average % viewed of the older winners against the stalled new posts. The difference shows what to copy.
2. **Topic and seed-audience mismatch:** if new posts drift in format or topic from the winners, the system has to find a new seed audience each time. Staying close to proven winners reduces this.
3. **Templated or near-duplicate look:** if many Shorts share the same template, voice and structure, satisfaction may fall as repeat viewers see sameness. On TikTok, similarity dispersal applies officially. The October 2026 YouTube originality update targets re-uploads of other creators' content, not your own templates. The impact on own templates is my inference, not documented.
4. **Not likely the cause:**
   - subscriber count, which is not an official factor;
   - posting time;
   - a channel "penalty" from one weak video, which YouTube says does not happen;
   - posting volume itself.
5. **Avoid:** deleting and re-uploading stalled Shorts, which YouTube flags as a spam risk.
6. **Older Shorts still getting views** may come from Shorts search, the channel page, related-video links or resurfacing. Check traffic sources per Short to see which.

### Gaps
- There is no official numeric threshold for passing the seed test.
- The per-Short traffic-source breakdown for this channel was not available to me. It is needed to confirm whether older Shorts' views come from the feed or from search or the channel page.
- "Stayed to watch" versus "viewed vs swiped away" naming in current Studio could not be verified against an official Help page in this pass.
