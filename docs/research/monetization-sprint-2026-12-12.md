# Monetization sprint plan: Dec 13, 2026 – Jan 31, 2027 (written 2026-12-12)

**Goal (owner):** YouTube Partner Program (YPP) by Jan 31, 2027. That means **1,000 subscribers** plus either **4,000 public long-form watch hours (12 months)** or **10M Shorts-feed views (90 days)**. From Feb 1, 2027 the bar for new applicants doubles.

**Budget rule (owner, 2026-12-12, after declining a ~$200 sprint budget):**
- Baseline: today's level, close to $0. Each paid batch is approved on its own.
- **Trigger A:** any Short reaches 100K views → $50/week.
- **Trigger B:** any Short reaches 100K views within its first 48 h → $100/week.

So this plan is built on **$0 formats**. The paid levers appear only in the scale-up sections (§9).

**Cost of this research:** $0. Sources: web search, public pages, YouTube RSS, `yt-dlp --flat-playlist` metadata, YouTube oEmbed, public vidIQ channel-stats pages, and public thumbnail images (viewed, not stored). No video was downloaded, nothing was published, Buffer was not touched, and no vidIQ credits were used.

**Where we stand (owner's Studio screenshot, 2026-12-12):**
- 17 subscribers; 1.5K views and 6.2 watch hours in the last 28 days.
- The tracker read 18 subscribers at 21:54 UTC.
- Best early Short: v007 "David's First Giant Was His Own Brother", 156 views and 17 likes at 2.5 h.

---

## 0. Summary

1. **The honest odds of full YPP by Jan 31 are about 3–5%.** 1,000 subscribers alone is about 20% (range 10–30%). 4,000 watch hours is about 3% or less. 10M Shorts views in 90 days is about 2–4%. Details are in §6.
2. **What decides it is one or two breakout Shorts.** In this niche, small channels gain about **0.3–2.7 subscribers per 1,000 Shorts views** (§1). So 1,000 subscribers needs roughly **0.4–3M Shorts views in 7 weeks**. We are at about 1.5K views per 28 days. Only a breakout closes that gap, and breakouts on tiny channels are common in this niche (§1).
3. **Best new $0 style: narrated explainers over public-domain classical paintings ("Why is X in this painting?").** The evidence is Memento: **+11.1K subscribers and +4.09M views in Oct 2026**, then about +4.3K subscribers in Dec 1–12 from painting Shorts (§3). Ranked next: re-cuts of our existing AI clip library, code-drawn races, maps and scale diagrams, and "A or B" quizzes.
4. **Long-form watch hours cannot realistically reach 4,000 by Jan 31.** Our long-forms get close to 0 views (ep001: 0). Still, $0 long-forms are worth making (§8): they keep the channel looking like more than reposted Shorts, and they start the watch-hour clock for the post-Feb-1 bar.
5. **Apply the moment we qualify, and no later than Jan 31, 23:59 UTC** (5:59 PM CT). YouTube says the counts do not need to hold while a review is pending. It has not said in writing how applications still pending on Feb 1 are treated (§5).

---

## 1. Faith Shorts channels that went from about 0 to 1K–10K+ subscribers in about 2 months (2026)

**Method:**
1. Read 20 hashtag Shorts pages on 2026-12-12 (#biblestory, #bibleshorts, #biblestories, #jesusstory, #christianshorts, #bible, #aibible, #biblefacts, #jesus, #faith, #biblequiz, #bibletrivia, #bibleverse, #biblemap, #biblicalarchaeology, #bibleart, #gustavedore, #christianart, #biblehistory).
2. Resolved 600+ Short IDs to their channels with oEmbed.
3. Profiled about 75 channels with RSS (latest 15 Shorts and 15 long-forms, exact views and publish times) and `yt-dlp --flat-playlist` (subscribers, Shorts count).
4. Took growth histories from vidIQ's **public** channel-stats pages. These are third-party data: rounded, and sometimes a few days stale. The read date is given for each.

**Limits:**
- YouTube's search API returned HTTP 403 to yt-dlp, so search was not used and no bot check was bypassed.
- Short lengths are unknown, because flat listings no longer return them and watch pages are not opened.
- Survivorship bias is strong: we only see the channels that broke out.

### 1.1 Case table

| Channel | Start (first upload / vidIQ "joined") | Subscribers now | Growth evidence | Breakout Short(s) (topic · hook · style · AI?) | Posting rate | Driven by |
|---|---|---|---|---|---|---|
| **Grace vision** (@Gracevision-d9p) | First Short **Nov 14, 2026** (RSS; 7 Shorts in total) | **5,260** (yt-dlp, 12-12) | 3.23K on Nov 16 → 4.29K (Nov 17, +1.06K) → 5.18K (Nov 20); then flat. 3.87M views in total ([vidIQ, read 12-12](https://vidiq.com/youtube-stats/channel/UCykbRReqXXS5UEt3CIQ7l8Q/)) | "GOD IS LISTENING TO YOUR PRAYERS!" **1,804,016**; "DO YOU REALLY LOVE JESUS?" **1,546,420** (RSS 12-12). Devotional "type Amen" engagement prompts over **AI images of Jesus**. No story, no scripture | 7 Shorts in 3.5 weeks; **stopped growing when posting stopped** | Shorts only (0 long-forms) |
| **CHRISTORA** (@CHRISTORA-x5e4w) | Joined Nov 20, 2025; current run of Shorts from **Nov 10, 2026** | 1.58K (vidIQ, 12-06) | 596 subscribers (Nov 12) → 1.06K (Nov 17) → 1.58K (Dec 6). Views 72.8K → 805K ([vidIQ](https://vidiq.com/youtube-stats/channel/UCm9OygrkaO9jjYM2nY_jggg/)) | "IF YOU BELIEVE IN GOD, DON'T SKIP THIS!" **298,903**. Same devotional/AI pattern | ~5/wk, Nov 10–28; then silent | Shorts only |
| **Chronicles of Fire** (@ChroniclesofFireTV) | Joined Jun 29, 2026; first Short Sep 1, 2026 | 2.2K (yt-dlp 12-12) / 2.0K (vidIQ 12-06) | **11 → 791 subscribers between Oct 12 and Oct 20**; 1.83K by Nov 30 ([vidIQ](https://vidiq.com/youtube-stats/channel/UCj6x1rWpU5sCzIRlxbsljOw/)) | "David vs Goliath: One Stone, One Giant \| Bible Short" **3,135,642** (Oct 12). A cinematic battle moment; AI visuals (inferred from its "cinematic epics" description). Its **follow-up David series (Nov–Dec, 10 Shorts) gets 0.5–12K each** | ~1–2/wk | Shorts (2 long-forms: 218 and 108 views) |
| **BREAD & PROMISE** (@Breadandpromisetv) | First Short **Dec 3, 2026** (RSS; 10 Shorts in total) | **935** (tracker, 12-12) | 501 subscribers on 12-10 (tracker) → 935 on 12-12 | "Daniel in the lions' den" **252,221**; "MOSES PARTS THE RED SEA" 79,710 (RSS 12-12). Famous miracle moments, **photoreal AI**, plain story titles | ~1/day | Shorts. Its 4 Christmas choir long-forms have 59–243 views |
| **HILA Stories** (@hilastories_official) | 27 Shorts; earliest in RSS Nov 23, 2026 | 3,290 (yt-dlp 12-12) | (no history read) | "Just luck?" **1,536,456**; "Worst day ever? Or the day He kept you" **1,476,918** (Dec 4 and 6). Short devotional providence scenes. Its Bible-story and kids episodes get 400–1,400 | ~1/day | Shorts. Its 4 compiled "Full Story" long-forms (Dec 11) have 1–10 views |
| **Living Scroll Studios** (@LivingScrollStudios) | Joined **Jul 13, 2026** | 30.2K | Sep 2026: **+8K subscribers, +5.46M views**; Oct–Nov: +0 ([vidIQ, read 12-12](https://vidiq.com/youtube-stats/channel/UCrLkee22LMVcIX5c7zfn2Yg/)) | "The Jordan Saw Him… and Turned Back 😳 But Why \| Psalm 114:3" **844,280**; "Why Did Jacob Wrestle With God…? \| Genesis 32" 62K (Sep 1–6). **Question + verse reference**, cinematic AI | Burst in early Sep, then stopped | Shorts |
| **Memento** (@memento4), an older art channel that pivoted | Joined 2015; the Christian-art run grew from Oct 2026 | 19.9K | Oct 2026: **+11.12K subscribers, +4.09M views**; Nov: +2.1K / +2.35M; Dec 1–12: about +4.3K ([vidIQ, read 12-12](https://vidiq.com/youtube-stats/channel/UCR8kQIhWs8ywtumygL3h5Mg/)) | **Public-domain paintings of Christ**, each a "Why…?" question: "Why did soldiers give Jesus a crown?" **31,603 in 3 days**; "Why does Jesus still wear the thorns?" 15,665 (RSS 12-12). **Not AI**: the thumbnails are old-master paintings (checked visually) | ~5/day | Shorts. Its long-forms (art essays) get 0.4–1K |
| **MytHistory \| Bible Stories** (@MytHistory_TY), an older history channel that pivoted | Joined 2023; flat at ~3.0K subscribers Feb–Oct 2026; Bible pivot about Nov 7, 2026 | 4,930 (yt-dlp 12-12) | Nov 2026: **+1.11K** (after ~0/month for 9 months); about +45/day in Dec ([vidIQ](https://vidiq.com/youtube-stats/channel/UCm3lALLQumeRm1Bout9yhzg/)) | Strange-detail question Shorts: "Why Did David Tell These Men to Wait for Their Beards?" 139,998; "The Two Men Who Came Back for Rahab" 75,711. Photoreal AI | **~5/day** | Shorts |

**Excluded (not a model for us):**
- **Jesus & You** (@JesusYou97): joined Jul 28, 2025; **0 → 13.6K subscribers in Sep 2026, then +156K in Oct and +202K in Nov** ([vidIQ](https://vidiq.com/youtube-stats/channel/UChvXnSr0BZEAnp58LcsqIBQ/)). This is the fastest-growing faith channel found. Its Shorts are **non-biblical AI "Jesus" fiction** ("Jesus can see the future" 7,984,490; "Robot Jesus has been misunderstood"), posted 2/day. It conflicts with our editorial framework and is exactly the kind of content the inauthentic-content policy targets.
- **TreasuredFaith:** a 2.1M Short that is a Bible-cover sales ad.
- **Black Veil Cinema:** mixed Islam, football and "Jesus protects you" content.
- **Blessings In Christ:** 73K subscribers; "God will make a way" 8.1M; an older devotional animation channel, so not a 0→1K case.

### 1.2 What the cases say

- **Subscribers per 1,000 Shorts views** (total subscribers over total views, same vidIQ read):

  | Channel | Views | Subscribers | Subs per 1K views |
  |---|---|---|---|
  | Chronicles of Fire | 2.73M | 2.0K | **0.7** |
  | Grace vision | 3.87M | 5.26K | **1.4** |
  | CHRISTORA | 805K | 1.58K | **2.0** |
  | Memento, Oct 2026 only | 4.09M | 11.1K | **2.7** |
  | BREAD & PROMISE | about 340K across its 10 Shorts (RSS sum) | 935 | **about 2.7** |

  Our own early ratio is about 11 per 1K (17 subscribers on 1.5K views), but that is a tiny base. Plan with **1–2 per 1K**.
- **One Short does almost all the work.** In each case, one or two Shorts at 250K–3M made most of the subscribers. Each channel's other Shorts sit at 0.5–15K. Chronicles of Fire shows that a **follow-up series on the same topic does not repeat the hit**.
- **The hits come early and unpredictably.** BREAD & PROMISE broke out on Short 4–5. Grace vision broke out on Short 1. Chronicles of Fire broke out on Short 4.
- **Growth stops when posting stops** (Grace vision, CHRISTORA, Living Scroll Studios), so steady posting matters.
- **Shorts, not long-form, drove every case.** No case had a long-form above 1.5K views in the window.
- **Two winning content families:**
  1. Famous story moments or strange-detail questions with a verse reference (Chronicles of Fire, BREAD & PROMISE, Living Scroll Studios, MytHistory, Memento).
  2. Devotional engagement-bait over AI Jesus images (Grace vision, CHRISTORA, HILA Stories).

  The second family conflicts with our quality and credibility bar, and is the more exposed to the inauthentic-content policy. We stay with the first.
- **High volume can work for a $0 format.** Memento and MytHistory post about 5/day and grow steadily. This adds nuance to the 12-10 playbook's "don't add volume" rule. That rule came from channels whose formats cost money or were low quality. For a $0, varied, sourced format, a **second daily slot** is worth testing (§7).

---

## 2. Current demand signals: faith Shorts with 1M+ views uploaded in about the last 90 days (since ~Sep 13, 2026)

Views were read on **2026-12-12** from RSS (exact) unless noted. Topics we have already covered are excluded: v001–v015, ep001–ep005 and races 001–005. Examples of excluded items: Naaman 4.20M, David vs Goliath 3.14M, and Moses' staff (Ex 4) 3.31M, which sits next to our v010.

| Short (theirs, for analysis only) | Channel | Uploaded | Views | Topic / passage | Status for us |
|---|---|---|---|---|---|
| "Why Did God Wipe Out the Giants?" | Lumiverb | 2026-11-08 | **4,575,988** | Nephilim / Anakim (Gen 6:1–4; Num 13:33). **Disputed** | Use the canonical angle only (topic 4 below) |
| "Why Was a Dragon Waiting at Jesus' Birth?" | Lumiverb | 2026-11-14 | **2,625,457** | Revelation 12:1–5 | Open: Christmas window (topic 3) |
| "They Tried to Throw Jesus Off a Cliff… But He Walked Through Them" | Rest by Grace | 2026-11-01 | **2,111,831** | Luke 4:16–30 | Open (topic 2) |
| "Where Did Jesus Go After the Cross?" | Lumiverb | 2026-10-20 | **1,557,347** | 1 Peter 3:18–20. **Disputed** | Skip (contested doctrine) |
| "GOD IS LISTENING TO YOUR PRAYERS!" / "DO YOU REALLY LOVE JESUS?" | Grace vision | Nov 14–16 | 1,804,016 / 1,546,420 | Devotional, no passage | Not our format |
| "Just luck?" / "Worst day ever? Or the day He kept you" | HILA Stories | Dec 4 / Dec 6 | 1,536,456 / 1,476,918 | Providence devotional | Usable as a theme with a real text (topic 13) |
| "God will make a way" | Blessings In Christ | 2026-11-07 | 8,095,611 | Devotional animation | Not our format |

**Rising, not yet at 1M (also open to us):**
- "A Raven Brought Him Bread" (Animated Bible Stories, **281,047 one day after its Dec 11 upload**; 1 Kings 17).
- Living Scroll Studios' Psalm 114 Short: 844K.
- From BELIEFCLIPS: "If Noah's Flood Covered Everest… Where Did all the Water Go?" 396K in 4 days; "If God hardened Pharaoh's heart… how could He punish him for it?" 350K; "…Ark of the Covenant disappear?" 288K.
- From Lumiverb: "What Stopped God's Answer for 21 Days?" (Daniel 10) 349K; "An Army of Demons Begged Jesus" (Mark 5) 341K; "What Did Michael Say to the Devil Over Moses' Body?" (Jude 9) 315K.
- "How All Jesus Disciples Actually Died" (The Exiled Storyteller, 322,875; a classical painting with graphic overlays).
- From PastInSeconds: "The Priest Who Wrestled to Feed 2,000 Children" 116K.

**Read:** the live demand is (a) strange-detail questions on Old Testament and Revelation texts and (b) famous miracle moments. That matches the 12-09 scan and the 12-10 playbook. The tracker snapshot from this run was appended to `data/research/channel_snapshots.jsonl`.

---

## 3. New $0 or near-$0 video styles, ranked (owner's question, 2026-12-12)

**Quality bar for every style:**
- first 10 s fully animated;
- no still on screen longer than 5 s;
- premium look;
- accurate, sourced claims.

"$0" means no paid API calls. Narration is Kokoro text-to-speech, music is our own `tools/music.py`, and rendering uses Pillow, numpy and ffmpeg (the stack `tools/race/race.py` already uses).

**"Near-$0"** adds **2 new AI clips for the first 10 s** (2 pictures + 2 × 5 s clips = **$0.58**), for styles whose code motion may not satisfy the "fully animated" opening. The alternative is to reuse 2 existing library clips at $0, subject to the library cooldown.

| Rank | Style | Evidence it performs (views, links, read 2026-12-12) | Cost per Short | How we build it | Licensing / policy notes |
|---|---|---|---|---|---|
| **1** | **Classical-painting explainers.** A "Why is X in this painting?" or "Why did…?" question, answered from the text. Public-domain old masters (Rembrandt, Caravaggio, Doré, Tissot, Guido Reni) | **Memento:** Oct 2026 +11.12K subscribers, +4.09M views; Dec 1–12 about +4.3K ([vidIQ](https://vidiq.com/youtube-stats/channel/UCR8kQIhWs8ywtumygL3h5Mg/)). Recent Shorts 4–31.6K in 1–3 days ([e.g.](https://www.youtube.com/shorts/a6J-L4F08K4)). **The Exiled Storyteller**, "How All Jesus Disciples Actually Died": 322,875 ([link](https://www.youtube.com/shorts/ArYCS71kdSo)), a painting plus a targeting-reticle overlay. **Counter-evidence:** Doré-only Portuguese verse Shorts (Estrela da Manhã) ~1.1K; Indonesian painting stories (KisahKanvas) 3–14K | **$0**, or $0.58 with an AI opening | New `tools/art/` renderer: (1) a high-resolution open-access image; (2) a shot list of 6–12 detail crops, each **≤4 s**, with eased push, pan and rotate; (3) **2.5D parallax** from hand-drawn masks or a free local depth model, so the frame never sits still; (4) animated callouts (reticle, glow, arrows, verse card) and drifting light and dust like the races; (5) Kokoro narration with word captions. First 10 s: fast cuts between parallaxed details plus the callout animation. If the owner rules that this is not "fully animated", use the $0.58 AI opening | **Public domain:** the artists died before 1925. **Image sources:** open-access CC0 programs — the Met ([Open Access](https://www.metmuseum.org/policies/image-resources)), the National Gallery of Art (NGA Images, CC0), the Rijksmuseum and the Art Institute of Chicago. Wikimedia "PD-Art" files are acceptable in the US (*Bridgeman v. Corel*). Avoid photos of **3D works** (photographer copyright). Doré's Bible engravings are on [Project Gutenberg](https://gutenberg.org/ebooks/8710) (public domain). Cite painting, artist, year and holding museum in the description. **Keep art-history claims to the museum's own text, and keep scripture separate.** **Policy:** narration plus analysis plus motion is not a "slideshow with minimal narrative" (YouTube's inauthentic examples). Vary the structure |
| **2** | **Re-cuts of our existing AI clip library.** New scripts over clips we already paid for | Uses the photoreal look that drove BREAD & PROMISE (252K), Chronicles of Fire (3.1M) and Rest by Grace (2.1M) | **$0** (+$0.21 per missing shot) | `tools/recut_narration.py` plus `library/assets.json`. New Kokoro narration; existing captions and music | Our own assets. Respect the library's reuse cooldown so the channel doesn't look repetitive (the inauthentic-content risk) |
| **3** | **Code-drawn data races and charts** (already running, Sun/Wed) | Owner-supplied example only; our race001 posts Dec 13, so there is no result yet. The 12-10 playbook's "X vs Y" stick-figure reels were claimed at 1.2–4.6M (unverified) | **$0–1** (portraits $0.08 each, reused) | `tools/race/race.py` | Data from WEB counts or cited sources; method on screen |
| **4** | **Code-animated maps, timelines and to-scale diagrams** (Noah's ark next to a stadium; Og's bed next to a man; flight to Egypt; Paul's journeys) | **Long-form strong:** Ear to Hear "The Complete Story of the Bible on a Map" **1,676,988** ([link](https://www.youtube.com/watch?v=SuDi2VMxMV4)). UsefulCharts' Genesis timeline is about 1.65M (third-party count, [worldhistory.org listing](https://www.worldhistory.org/video/2149/which-bible-characters-are-historical/) / [vidIQ](https://vidiq.com/youtube-stats/channel/UC7o-UFkoAPCoKxpKOfrs4zQ)). **Shorts weak:** Epic Bible History map Shorts 577–1,722; Terra Verbi 3D Holy Land map 111 median ([e.g.](https://www.youtube.com/shorts/EKL2LIKijVQ)) | **$0** | Pillow/numpy renderer like the race: an animated camera over a styled terrain map, routes drawn on, distance counters, a parallax backdrop. Scale diagrams are vector shapes plus counters | Coastlines from **Natural Earth** (public domain). Biblical place coordinates from **OpenBible.info geocoding (CC BY, attribution)** or **Pleiades (CC BY)**. Say "traditional site" where locations are disputed. Cubit = about 44–46 cm; state the assumption |
| **5** | **"A or B" Bible quiz and countdown Shorts** | Spanish "Reto bíblico A o B" (La Palabra del Padre Lucas, 45K subscribers): **median 34,193**, top **130,739** ([link](https://www.youtube.com/shorts/gBFuNoC1_Xw)), AI images. English small quiz channels (Bible Kicks) about 1–2K. Unbox the Bible (formerly Bible Facts and Quizzes): 71K subscribers (third-party, via [search result](https://vidiq.com/youtube-stats/channel/@bibletruthsanimated/videos/)) | **$0** with existing portraits and clips | A quiz template in code: question card, 3-2-1 countdown ring, two animated answer tiles over a moving clip or painting, reveal plus verse card. Drives comments ("comment your answer") | Answers must be exactly true in WEB; give the reference on screen. Avoid the trivial or misleading "only 1% know" framing |
| **6** | **Archaeology explainers** from public-domain photos with Ken Burns motion | Imperium Populorum "Things from the Bible in Real Life" 1.1–5.7M per part (older, 12-09 scan; the channel has since left Bible content). **Recent small-channel evidence is weak:** Walk the Bible (26.9K subscribers) median 540; ByFaith Media 531; Scepter & Sand 192 | **$0** | Same as style 1, plus map insets | Photos: the Library of Congress **Matson (American Colony) collection**, 1898–1946 Holy Land; its rights page could not be fetched (403), so check each item's rights statement. Wikimedia CC BY-SA needs attribution. Many "site of X" claims are **traditional identifications**: say so |
| **7** | **Line-art or whiteboard animation drawn in code** | Bible Animations (822K subscribers, simple drawn style): long-forms 2.67M, 755K, 572K ([e.g.](https://www.youtube.com/watch?v=L87ooPlt2cg)); Shorts median 6.9K this week. FaithDigital manga-style Shorts: 80,404 top, mostly 100–2.7K | **$0** | Stroke-reveal animation of SVG drawings. **Drawing the figures is the bottleneck.** Without an artist the look falls below "premium" | Own drawings only |
| **8** | **Kinetic-typography verse Shorts** | Weak: Estrela da Manhã ~1.1K each; Verse Instead ~1K; Papercut Prayers verse Shorts 2–4K. The devotional 1M+ hits (Grace vision) are **AI images plus engagement bait**, not typography. The 12-10 playbook found no famous-verse explainer among 1M+ Shorts | **$0** | Easy (captions engine) | Low demand. Use only as a filler or a TikTok test |

**Recommendation:**
1. Build style 1 (paintings) and style 4 (scale/map) templates this week.
2. Make 2 painting Shorts and 1 scale-diagram Short as pilots for owner review. Topics 3, 6 and 4 below suit them.
3. Keep races (style 3) Sun/Wed.
4. Use re-cuts (style 2) for the post-Jan-9 gaps.
5. Test one quiz (style 5) in week 3.

**Scorecard:** judge each style at 48 h and 7 days against our rolling median (the playbook's read rule). Kill a style after 6 Shorts below median. Double a style that produces a 3× median Short.

---

## 4. Long-form watch hours: what earns fastest, and policy

### 4.1 Watch-hour arithmetic
- **Only long-form hours count.** YouTube Help: watch hours from Shorts in the Shorts Feed don't count toward the 4,000; private, unlisted and deleted videos, ad campaigns and Shorts are excluded ([YouTube Help 72851](https://support.google.com/youtube/answer/72851?hl=en), read 2026-12-12).
- **What 4,000 h in 50 days needs:** 80 h/day. A 10-min video with 4 min average viewing needs **60,000 views**. A 3-hour "sleep" video with 45 min average viewing needs 5,300 views.
- **Our record:** ep001 long-form 0 views at 20 h, still 0 on Dec 8. The channel had 6.2 h in total over 28 days.

### 4.2 Candidate long-form types

| Type | Evidence | Fit with our bar | Verdict |
|---|---|---|---|
| Sleep / 2–8 h Bible-reading videos | Vendor guides claim 4,000 h in 30–60 days ([FluxNote](https://fluxnote.io/guides/bedtime-story-youtube-channel-guide); unverified, sells software); a forum notes 2–8 h Bible-reading sleep videos ([BlackHatWorld](https://www.blackhatworld.com/posts/20712535/), anecdotal) | **Policy risk:** YouTube lists "content that exclusively features readings of other materials you did not originally create" as reused content ([YouTube Help 1311392](https://support.google.com/youtube/answer/1311392?hl=en)). A plain WEB reading is exactly that. It also breaks the "no still over 5 s" rule unless fully animated, which is expensive over hours | **Not recommended** for the review window |
| AI "full biblical movie" (25–60 min) | Unraveling the Scriptures: "ELIJAH – The Movie (2026)" 14.2M; "CALEB" 4.8M; The Power of the Word "Book of REVELATION (2027)" 578.8K in 6 days (tracker 12-12) | At $0.21 per 5 s, 30 min of motion is about $75+ | Only under Trigger B, on a proven topic |
| Story compilations / "full story" built from our Shorts | HILA Stories' four compiled "Full Story" long-forms: 1–10 views (Dec 11). Rest by Grace's one story long-form hit 30K (12-10 playbook). Bible Animations "The Entire Ancient World Drawn and Explained… FULL MOVIE" 319,607 | $0; must add real new narration and structure | **Yes, as a $0 lever**, but expect hundreds of views, not thousands |
| Map/timeline overviews (searchable, evergreen) | Ear to Hear map 1.68M; UsefulCharts timeline about 1.65M | $0 code-drawn | **Yes**: the best $0 evergreen bet, and it ties to the owner's "Bible in 20 minutes" idea |
| Christmas seasonal | Superbook "The Birth of Moses" full episode 316K in 5 days (tracker); Christmas is the second-largest church-search season after Easter ([Pew, Google Trends 2004–13](https://www.pewresearch.org/short-reads/2014/04/18/when-easter-and-christmas-near-more-americans-search-online-for-church/)). No free daily Google Trends series for "Christmas story Bible" could be read, so **the Dec 20–Jan 1 peak is an assumption** | $0 compilation | **Yes, publish by Sat Dec 19** |

### 4.3 The $0 own-Shorts compilation option
**Inventory** (masters on disk, ffprobe 2026-12-12):
- verse Shorts v001–v015: 36–46 s each, about **10.6 min** in total;
- race Shorts: race001–race004, 47–58 s each;
- episode Shorts: about 20, about 30–45 s each;
- race001 long-form: about 4.6 min, built and **not scheduled**.

**Policy read:**
- **Inauthentic content** (renamed from "repetitious content" on July 15, 2025) targets "AI-generated content made with generic or unoriginal templates giving the impression of mass production", "similar or repetitive content with low educational value, commentary, narratives, or minimal variation across videos", and "image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value" ([YouTube Help 1311392](https://support.google.com/youtube/answer/1311392?hl=en), read 2026-12-12).
- YouTube said the July update **did not change** the reused-content policy on compilations, and framed it as a clarification ([TechCrunch, 2025-07-09](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows); [Search Engine Journal](https://www.searchenginejournal.com/youtube-clarifies-monetization-update-targeting-spam-not-reaction-channels/550123/)).
- **No rule names AI narration as such.** The risk is templated sameness.
- **No official text addresses compiling your own Shorts.** Third-party guidance says it is fine if the long-form adds narrative and structure ([vidIQ reused-content guide](https://vidiq.com/blog/post/youtube-reused-content-policy-guide/)).

**Compilation rules for us:**
- **new** bridging narration of at least 30% of runtime, plus chapters;
- reorder the Shorts into one story arc, re-framed to 16:9 with new backgrounds;
- add at least 1 map or timeline segment;
- one long-form per story arc, not "Shorts vol. 1, 2, 3".

Keep the "Altered or synthetic content" label on.

**Monetization review:** the reviewer looks at "your channel as a whole" ([YouTube Help 72851](https://support.google.com/youtube/answer/72851?hl=en)). Our protection is visible variety: stories, races, paintings and maps; original scripts; sources in every description; no near-duplicate uploads. One reported case: a Bible-stories channel with about 588K subscribers was demonetized in early 2026 for uniform templated AI narration across hundreds of videos (search-result summary; primary source not read). Treat it as a caution, not a fact.

---

## 5. The Feb 1, 2027 cutoff: does the application date or the review date count?

**What YouTube says (official, read 2026-12-12):**
- "Starting Feb. 1, 2027, YPP entry thresholds for **new creators** are changing to 8,000 qualified watch hours in the last 365 days" or 20M qualified Shorts views in 90 days; 1,000 subscribers is unchanged ([YouTube Help 12843009](https://support.google.com/youtube/answer/12843009?hl=en); [YouTube blog, Aug 10, 2026](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/)).
- On review timing ([YouTube Help 72851](https://support.google.com/youtube/answer/72851?hl=en)):
  - a decision usually comes about 1 month after the channel is reviewed, and can take longer;
  - "**it doesn't matter if your subscriber or watch hour counts drop below the threshold while waiting for review**".

  That means eligibility is fixed when the application is submitted.
- **Neither YouTube page says how an application still pending on Feb 1 is judged.**

**What third parties say:**
- [AIR Media-Tech guide (updated Dec 10, 2026)](https://air.io/en/monetization/youtube-partner-program-requirements-2026-the-complete-guide): "The date that counts is when your application reaches YouTube, not when a reviewer decides". Its cutoff: 23:59 UTC Jan 31.
- [Switcher Studio (Dec 1, 2026)](https://www.switcherstudio.com/whats-new/youtube-partner-program-changes-2027): "YouTube hasn't explicitly clarified how applications still awaiting review on February 1 will be assessed."

**Conclusion:**
- The application date very probably counts. The "counts may drop while waiting" rule plus the "new creators applying" wording both point that way.
- It is **not guaranteed in writing**. Set up AdSense now, and apply the same day the thresholds are met.
- After a first rejection the wait to reapply is 30 days. After a second it is 90 days. An appeal must be filed within 21 days (YouTube Help 72851). A rejection in late January therefore means the new bar applies.

**Lower tier:** YouTube says the lower YPP tier (fan funding, Shopping) is **not** changing (blog, Aug 10, 2026). As published in 2023 it needs 500 subscribers, 3 public uploads in 90 days, and 3,000 h or 3M Shorts views. Check the exact numbers in Studio → Earn. It is a realistic Q1 2027 milestone.

---

## 6. Honest probability assessment (as of 2026-12-12)

**Assumptions:**
- 1–2 subscribers per 1K Shorts views (§1.2).
- Our median Short is a few hundred to about 1K views.
- About 60–80 more Shorts go out by Jan 31.
- A breakout (≥250K) happens to roughly 1 in 30–60 Shorts for small story channels in this sample. This is a guess: the sample is survivor-biased.

| Outcome by Jan 31 | Estimate | Why |
|---|---|---|
| 500 subscribers | ~35% | One 250K Short, or several 30–50K Shorts |
| **1,000 subscribers** | **~20% (10–30%)** | Needs about 0.5–1M Shorts views, i.e. one 500K+ breakout or two 250K ones |
| 4,000 long-form watch hours | **≤3%** | 80 h/day needed from a channel with about 0 long-form views; possible only if a long-form itself breaks out |
| 10M Shorts views in 90 days (Nov 2 – Jan 31) | **~2–4%** | Needs several multi-million hits. Grace vision's whole 3.87M would not be enough |
| **Full YPP (1,000 + one of the above) by Jan 31** | **~3–5%** | The two conditions are correlated (a 10M run brings subscribers), so roughly the smaller probability |

**Implication:**
- Treat Jan 31 as a stretch goal.
- The same work builds toward the **lower tier** in Q1 and toward the post-Feb bar of **1,000 subscribers + 20M/90 d or 8,000 h**.
- 20M Shorts views in 90 days is more reachable for a Shorts-led channel than 8,000 long-form hours.
- Nothing in this plan should spend money on long-form watch hours before a Short proves the topic.

---

## 7. Levers ranked by expected subscribers and watch hours per dollar

Per-$ figures are order-of-magnitude estimates from the cases above plus our own numbers. The "Expected per unit" column is per Short or per video.

| Rank | Lever | Cost | Expected per unit (median → upside) | Subs per $ | Hours per $ |
|---|---|---|---|---|---|
| 1 | **Packaging of already-built Shorts**: question + reference titles, face-first frame, 1-word hook. Already approved for v008/v010; extend to the rest at owner OK | $0 | +10–30% swipe-through (directional) | ∞ | — |
| 2 | **Painting-explainer Shorts** (style 1) | $0 (+$0.58 optional) | 300–1K views → 1–2 subs; upside 30K+ (Memento) → 50–80 subs | ∞ | — |
| 3 | **Library re-cut Shorts** on open demand topics (style 2) | $0 | same as our proven-topic Shorts | ∞ | — |
| 4 | **Races** (Sun/Wed) and **scale/map Shorts** | $0–1 | unknown (first result Dec 13–14) | ∞ / high | — |
| 5 | **$0 long-forms**: Christmas story, Elijah–Elisha, map overview, race001 long-form | $0 | 50–500 views × 3–5 min ≈ 3–40 h each; channel-quality signal for review | ∞ | ∞ (small) |
| 6 | **Comment and series loop**: pinned question, "part 1 of 3", related-video link from each Short to its long-form | $0 | raises subs per view; drives long-form views | ∞ | ∞ |
| 7 | Proven-topic AI Short (only with a per-batch OK, or under Trigger A) | $2.35 | 300–3K views → 1–6 subs; upside 250K+ → 300–700 | ~0.5–3 | — |
| 8 | Sequel Shorts to a 100K hit | $2.35 | higher odds than cold topics but not guaranteed (Chronicles of Fire's sequels failed) | ~1–5 | — |
| 9 | Episode long-form (topical self-help) | ~$18 | ep001: 0 views | ~0 | ~0 |
| 10 | AI "full movie" long-form | $75+ | upside large, base unknown for us | — | Trigger B only |

**Cross-posting to TikTok continues** (already in Buffer). It does not count for YPP. No new paid Buffer channels (owner rule).

---

## 8. Long-form candidates (2–3), with cost estimates

| # | Working title (ours) | Length | Build | Cost | When |
|---|---|---|---|---|---|
| **LF-A** | **The Christmas Story in the Bible, Start to Finish**. Order: Luke 1 → Matthew 1 → Luke 2 → Matthew 2, with a short Revelation 12 coda labelled as an interpretation | 10–12 min | Reuse v011 (wise men) and v015 (shepherds) clips. Public-domain nativity paintings (style-1 renderer) for the passages we have no clips for. A code map: Nazareth → Bethlehem → Egypt → Nazareth (Luke 2:4; Matt 2:14, 2:23). New Kokoro narration with all scripture from WEB via `tools/scripture.py`. Chapters | **$0** (option: +$2–4 for 10–20 new clips with an owner OK) | Build Dec 13–17, owner review Dec 17–18, **publish Sat Dec 19, 11 AM CT** (the Saturday long-form test; ep003 is Dec 20) |
| **LF-B** | **Elijah and Elisha: The Full Story** (fire on Carmel, the broom tree, the chariot, the double portion, Naaman, the ax head) | 12–15 min | Reuse v012–v014 clips; public-domain paintings (Doré engravings, Gutenberg; old-master Elijah scenes); a code map of their journeys; new narration | **$0** (option: +$3–6 to fill the story gaps) | Publish **Sat Jan 9** (after v013 posts Dec 30). Demand: ELIJAH movie 14.2M, ELISHA 6.2M (tracker 12-12) |
| **LF-C** | **The Whole Bible on One Map** (or "The Bible's Story in 20 Minutes"), the owner's 20-minute special idea | 15–20 min | A code-drawn animated map and timeline plus public-domain paintings per era; race-style counters | **$0** (2–3 days of build time) | Publish **Sat Jan 23**. Evergreen, searchable; evidence Ear to Hear 1.68M, UsefulCharts about 1.65M |
| (bonus) | race001 long-form "Who's Named Most in the Bible?" (built, not scheduled) | ~4.6 min | already built | **$0** | Any Saturday the owner approves, e.g. Jan 16 |

**Comparison:** an episode-style long-form costs about $18, and our five have produced close to zero views. Make no new episode long-forms in the baseline.

---

## 9. Week-by-week plan (Dec 13 – Jan 31)

**Already scheduled through Jan 9** (`episodes/verse/publish.md` and the ep and race packs):
- about 1 Short a day;
- races on Sun/Wed;
- ep002–ep005 long-forms on Dec 13, Dec 20, about Dec 26/27 and about Jan 3.

The sprint **adds** the $0 formats on top, and fills Jan 10–31 (nothing is scheduled past Jan 9, per the owner's weekly-review rule).

**Cadence after Jan 9:**
- **2 Shorts/day**: 1 story or re-cut + 1 free-format;
- races on Sun/Wed inside that;
- 1 $0 long-form per week, Saturday.

This keeps the owner's "never two days in a row with no post" rule.

### Baseline (≈$0)

| Week | Dates | Shorts (YouTube + TikTok) | Long-form | Build / research | Spend |
|---|---|---|---|---|---|
| 1 | Dec 13–19 | As scheduled (~7 + race001 Dec 13 + race002 Dec 16). **New:** build the painting and scale/map templates; make **2 painting pilots** (topics 3 and 6) + **1 scale pilot** (topic 4) for owner review | ep002 (Dec 13, scheduled); **LF-A Christmas, Sat Dec 19** | Weekly review Dec 14 with Studio "viewed vs swiped" for v007; tracker run | $0 |
| 2 | Dec 20–26 | Scheduled (~7 + races Dec 20/23). **New:** if approved, post the Revelation 12 painting Short **Dec 21–22** (Christmas window) and 1 more painting Short | ep003 (Dec 20, scheduled) | Re-cut queue for Jan 10–31 drafted (scripts only) | $0 |
| 3 | Dec 27 – Jan 2 | Scheduled (~7 + races). **New:** 2–3 free-format Shorts (the winning pilot style) + 1 quiz test | ep004 (scheduled) | Prepare AdSense; check Studio → Earn eligibility page | $0 |
| 4 | Jan 3–9 | Scheduled through Jan 9. **New:** 3–4 free-format Shorts | ep005 (scheduled); **LF-B Elijah & Elisha, Sat Jan 9** | Review: pick the 2 best $0 formats by 48 h and 7 d views | $0 |
| 5 | Jan 10–16 | **14 Shorts**: 7 free-format + 5 re-cut/story + 2 races | race001 long-form, Sat Jan 16 | — | $0 |
| 6 | Jan 17–23 | 14 Shorts (same mix, shifted toward the winner) | **LF-C Bible on One Map, Sat Jan 23** | — | $0 |
| 7 | Jan 24–31 | 14–16 Shorts | 1 $0 compilation of the best-performing arc | **Apply the same day the thresholds are met; hard stop Jan 31, 5:59 PM CT** | $0 |

**Owner approvals needed (each separately):**
- the new styles (pilots);
- second daily slot from Jan 10;
- every schedule;
- any $0.58 AI opening.

QC applies to every video before it reaches the owner.

### Trigger A: a Short passes 100K views (budget $50/week)

Read Studio first: subscribers gained from that Short and traffic source. Then:
1. **Same-day:** pin a comment pointing to the related long-form; set the Short's related-video link to the matching long-form; reply to the top comments. $0.
2. **Two follow-ups** on the **same passage family** with a **new angle** each. Not "part 2" of the same beat: Chronicles of Fire's sequels failed. 2 × $2.35 = **$4.70**.
3. **Three proven-topic AI Shorts per week** from the top-15 list, in the hit's format: **~$7**.
4. **One story long-form on the hit's topic** within 7 days (episode style, but a narrative "full story", 8–12 min). It turns the Short's audience into watch hours: **~$18**.
5. A $0.58 AI opening on each free-format Short that week (7 × $0.58 ≈ **$4**).

**Total ≈ $34–40/week.** Keep about $10 as a buffer for retakes. Expected effect: a 100K Short gives about 100–270 subscribers (§1.2). The aim is to turn it into 2–3 more 20K+ Shorts.

### Trigger B: 100K views within 48 h (budget $100/week)

A fast start means YouTube is still widening distribution, so speed matters.
1. Everything in Trigger A.
2. **Daily proven-topic Shorts** in the hit's family for 7 days: 7 × $2.35 ≈ **$16.50**.
3. **Two narrative long-forms** (hit topic + adjacent topic) at about $18 each ≈ **$36**.
4. **The rest (~$20–25):**
   - more motion clips in the free formats;
   - one reference sheet per recurring figure for consistency (playbook recommendation 11);
   - a reserve for retakes.
5. Re-run this probability table. If subscribers are on pace for 1,000 by Jan 25, prioritise the application paperwork.

**In both triggers:** no "AI Jesus fiction", no engagement-bait formats, and no Buffer channel additions.

---

## 10. Top 15 next Short topics (our own angles)

**Rules:**
- Ideas only; nothing is copied from anyone's script, title or thumbnail.
- **Text** is the WEB wording, read from `data/bible/engwebp_vpl.txt` on 2026-12-12, and must be re-verified with `tools/scripture.py` before scripting.
- **Our angle** is interpretation and is labelled as such.
- None of these repeats v001–v015, ep001–ep005 or races 001–005.

| # | Topic / demand signal | Scripture (text) | Our angle (interpretation) | Hook (ours) | Format · cost |
|---|---|---|---|---|---|
| 1 | Ravens feed Elijah. Demand: 281K in 1 day (Dec 11) | 1 Kings 17:4 "I have commanded the ravens to feed you there." 17:6 "The ravens brought him bread and meat in the morning, and bread and meat in the evening". Lev 11:15 lists "any kind of raven" among birds not to be eaten | God's provision came through a creature the Law counted unclean to eat. Don't over-claim: the text doesn't comment on it | "God fed his prophet by a bird his own Law said not to eat." | Re-cut or painting (old-master "Elijah fed by the ravens") · $0 |
| 2 | Nazareth cliff. Demand: 2.11M (Nov 1) | Luke 4:18–19 ends "to proclaim the acceptable year of the Lord." Isa 61:2 continues "and the day of vengeance of our God". Luke 4:20 "He closed the book… sat down." 4:29–30 | Jesus stops mid-sentence of Isaiah; then his examples of outsiders blessed (4:25–27) turn the room. Comparing the two texts is observable; the motive is interpretation | "Jesus stopped reading in the middle of a sentence. Minutes later they tried to throw him off a cliff." | Proven-topic AI ($2.35) or painting · $0 |
| 3 | Revelation's dragon at the birth. Demand: 2.63M (Nov 14); Christmas window | Rev 12:1 "a woman clothed with the sun"; 12:4 "The dragon stood before the woman who was about to give birth"; 12:5 "She gave birth to a son" | Revelation retells the birth of Christ as a cosmic conflict; many readers see the child as Jesus (12:5 echoes Ps 2:9). Label it as interpretation. No date-setting | "There's a Christmas scene in Revelation, and it has a dragon in it." | **Painting** (Blake's "Great Red Dragon" watercolours, public domain; check the open-access source) · $0. Post Dec 21–22 |
| 4 | Giants, canonical angle. Demand: 4.58M giants (Nov 8) | Deut 3:11 "his bedstead was a bedstead of iron… Nine cubits was its length, and four cubits its width" | One giant in the Bible gets a measured object. Draw it to scale next to a man (cubit ≈ 45 cm → about 4 × 1.8 m; state the assumption). No Nephilim speculation | "The Bible gives the size of one giant's bed." | **Scale diagram** · $0 |
| 5 | Pharaoh's hardened heart. Demand: 350K (Dec 4) | Ex 7:13 "Pharaoh's heart was hardened"; 8:15 "he hardened his heart"; 8:32 "Pharaoh hardened his heart this time also"; 9:12 "The LORD hardened the heart of Pharaoh". (Foretold in 4:21, 7:3) | In the plague narrative, Pharaoh hardens his own heart before the text first says "the LORD hardened" (9:12). A verse-by-verse tally; the count must pass a recount script. Theology stays humble | "Who hardened Pharaoh's heart? Count the verses." | **Race/tally chart** · $0 |
| 6 | How the apostles died. Demand: 322K (Oct 11), 1.3M (older) | Acts 12:2 "He killed James, the brother of John, with the sword." John 21:18–19 (Peter's death foretold). Judas: Matt 27:5; Acts 1:18 | Scripture records the deaths of only two of the Twelve (James and Judas); the rest is **church tradition**, flagged on screen with sources | "The Bible tells you how only two of the twelve died." | **Painting** (Caravaggio, "Crucifixion of St Peter") · $0 |
| 7 | The Ark of the Covenant's disappearance. Demand: 288K (Dec 7) | 2 Chron 35:3 "Put the holy ark in the house which Solomon… built." Jer 3:16 "they will no longer say, 'the ark of the LORD's covenant!'… nor will another be made." | The Bible's last historical mention puts it back in the Temple; Jeremiah says a day will come when no one misses it. No "hidden location" claims | "The last time the Bible mentions the Ark, a king orders it put back." | Timeline + painting · $0 |
| 8 | Noah's ark to scale. Demand: 396K flood Short (Dec 8) | Gen 6:15 "three hundred cubits, its width fifty cubits, and its height thirty cubits." | Show it next to a football field and a modern ship; say the cubit length is an assumption. No flood-geology claims | "Here's Noah's ark at the size Genesis gives." | **Scale diagram** · $0 |
| 9 | Daniel's 21-day answer. Demand: 349K (Nov 25) | Dan 10:2 "mourning three whole weeks"; 10:12 "from the first day… your words were heard"; 10:13 "withstood me twenty-one days" | The answer was heard on day one and arrived on day twenty-one. Distinct from ep003's unanswered-prayer topic: this is a narrative detail, not advice | "Daniel's prayer was heard on day one. The answer arrived on day twenty-one." | Re-cut / painting · $0 |
| 10 | Michael and the devil over Moses' body. Demand: 315K (Dec 3) | Deut 34:6 "no man knows where his tomb is to this day." Jude 9 "contending with the devil and arguing about the body of Moses" | The Bible says nobody knows where Moses is buried, and one verse in Jude says even his body was disputed. Flag that Jude draws on a tradition outside the Old Testament | "Nobody knows where Moses is buried. One verse says angels argued over it." | Painting · $0 |
| 11 | Legion's ending. Demand: 341K (Nov 2); 12M (older) | Mark 5:18 "begged him that he might be with him." 5:19 "He didn't allow him, but said… 'Go to your house…'" | He's sent home as the first messenger to the Decapolis (5:20). Sensitivity: no self-harm visuals | "He begged to follow Jesus. Jesus said no, and a whole region heard why." | Proven-topic AI $2.35 or painting $0 |
| 12 | Daniel's open windows. Demand: lions' den 252K (Dec 4) | Dan 6:10 "his windows were open in his room toward Jerusalem… three times a day… as he did before." | He changed nothing after the decree. The "as he did before" detail is in the text | "Daniel read the new law. Then he opened his windows, like always." | Re-cut / proven AI · $0–2.35 |
| 13 | Providence over "luck". Demand: devotional 1.5M (Dec 4–6) | Ruth 2:3 "she happened to come to the portion of the field belonging to Boaz" | A real-text version of the "just luck?" theme: Ruth "happened" into the right field, and the book is built on that word | "The Bible calls it chance. Then it shows you who was behind it." | Painting · $0 |
| 14 | The father runs (Luke 15). Evergreen; painting-format fit | Luke 15:20 "while he was still far off, his father saw him… and ran, fell on his neck, and kissed him." | Explain the painting's details (hands, posture) from museum notes; the text detail is that the father runs | "Why does this painting hide the son's face?" | **Painting** (Rembrandt, "Return of the Prodigal Son", Hermitage, public domain) · $0 |
| 15 | Elijah soaks the altar. Elijah cluster: 14.2M movie | 1 Kings 18:33–34 "Fill four jars with water… Do it a second time… Do it a third time" | Twelve jars of water on the altar in a drought year (the drought is 1 Kings 17–18). Count and context are textual | "In the middle of a three-year drought, Elijah poured twelve jars of water on his altar." | Proven AI $2.35 or painting $0 |

**Reserves:**
- Rahab's scarlet line (Josh 2:18), as a map plus painting.
- Matthew's own call in one verse (Matt 9:9), with Caravaggio's "Calling of St Matthew".
- Methuselah 969 (Gen 5:27), as race B1.
- The flight to Egypt (Matt 2:14–15), as a map.

---

## 11. Gaps and caveats
- **Survivorship bias.** We found channels via hashtags and saw the winners; the many that stalled are invisible.
- **Third-party histories.** Growth histories are vidIQ public pages: rounded, read 12-06 or 12-12. Grace vision's figures are internally consistent with its RSS view counts.
- **AI use is inferred.** Whether a channel uses AI was inferred from descriptions and thumbnails. Only Memento's paintings and MytHistory's photoreal style were checked visually.
- **Not measured:** no Short lengths, no retention data and no TikTok per-video data.
- **The Christmas search peak is assumed.** Google Trends daily data was not readable for free.
- **Not fetched:** the Library of Congress Matson collection rights page (403), and the primary source for the "588K channel demonetized" report.
- **Probabilities are judgement calls** grounded in §1. Review them weekly with Studio data: viewed-vs-swiped, subscribers per Short.

## Addendum 2026-12-13: owner-shared example, God's Perspective (@GodsPerspective29)

Owner screenshot (`docs/analytics-screens/competitor-godsperspective-2026-12-13.jpg`): 1.73K subscribers, 25 videos. Latest uploads are all ~19–21 min long-forms with "N Signs…" reassurance titles ("5 Signs You're Already on the Narrow Road — And Why You Can Rest": **127K views in 2 days**; neighbours 2.5K–4.5K). Thumbnails: bright cartoon, a simple white figure with a worried face and Jesus, 2–4 bold red/black words.
Takeaways: (1) one long-form hit can clear the 4,000-hour bar alone (127K views × even ~2 min average ≈ 4,200 h); (2) the topic is pastoral reassurance ("you're OK, here's why"), not story retelling; (3) the format is 20-min long-form, which is where watch hours come from. Owner: "We need this to happen to us."
