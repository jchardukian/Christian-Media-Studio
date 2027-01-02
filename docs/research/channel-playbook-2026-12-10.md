# Channel playbook: what successful Bible channels do, and what we test next (2026-12-10)

**Owner's ask (2026-12-10):** keep researching successful channels in this niche and turn what works (videos, titles, animation, posting frequency, trends) into changes for The Bible, Lived. We learn **patterns**. We never copy a creator's script, title, thumbnail, footage or branding. Titles below are quoted only to analyse their structure.

**Cost:** $0. No vidIQ, no paid APIs.
**Data read:** 2026-12-10 02:28 UTC (the evening of Wed Dec 9 in US Central), plus a pass about an hour earlier.
**Builds on:** `viral-shorts-scan-2026-12-09.md` (the 1M+ topic bank) and `proven-shorts-look-and-sound.md`.
**Raw data and tracker:**
- `data/research/channels.json`: the 25 tracked channels.
- `data/research/channel_snapshots.jsonl`: the first snapshot, 520 video rows.
- `tools/channel_tracker.py`: run it weekly.
- Thumbnail contact sheet: `img/channel-playbook-thumbs-2026-12-10.jpg`, the top 24 recent Shorts from 12 Bible channels.

---

## 1. Method and labels

| Source | What it gave | Exact or rounded |
|---|---|---|
| YouTube RSS: channel feed, plus the Shorts-only (`UUSH…`) and long-form-only (`UULF…`) upload playlists | The latest 15 Shorts and 15 long-forms per channel, with publish time to the second and view count | **Exact** (views as of the read time) |
| `yt-dlp --skip-download --flat-playlist` on the channel tabs | Subscribers; long-form durations (latest 40) | Subscribers **rounded** by YouTube (84.1K); durations **exact** |
| YouTube oEmbed (`/oembed?url=`) | Channel name and handle for the Short IDs from the 12-09 scan and from hashtag pages | Exact |
| Hashtag Shorts pages (#biblestory, #bibleshorts, #biblestories, #bible, #jesusstory, #aibible) | Discovery of small and new AI-Bible channels | n/a |
| YouTube search, sorted by views, "this month" | Discovery of the long-form trend | Exact views |
| TikTok public profile pages | Follower, video and like counts | Exact as displayed. **Only 3 accounts resolved** (ours, BELIEFCLIPS, BibleProject). Other handles didn't exist or weren't the same creator |
| Web search (articles) | Context on AI Bible content and Shorts length | Secondary; vendor studies, so treated as directional |

**How the numbers below are calculated:**
- **"Median Short views"** is the median of the channel's latest ≤15 Shorts that are at least 7 days old, so new uploads don't drag it down.
- **"Views/subs"** is that median divided by subscribers.
- **"Shorts/wk"** is the number of Shorts in the last 30 days × 7/30. When all 15 feed items fall inside 30 days, the rate comes from the feed's own time span instead (marked \*).
- **Times** are converted to US Central (CT = UTC−6).

---

## 2. Summary table per channel

Groups:
- **Core:** the scan's channels.
- **Breakout:** small or new AI-Bible channels found this time.
- **Long-form AI:** the "biblical movie" trend.
- **Adjacent:** not Bible channels, kept for pattern reference.

| Channel (group) | Subs (rounded) | Shorts/wk · Long/wk (30 d) | Median Short views · best recent | Views/subs per Short | Usual post time (CT) | Visual style (from thumbnails) | Title formula (examples quoted for analysis only) | Series / branding |
|---|---|---|---|---|---|---|---|---|
| **Lumiverb** (core) | 84.2K | 1.4 · 0.5 | **237K** · 4.39M "Why Did God Wipe Out the Giants?" (Nov 7) | **2.8** | **Sat/Fri/Tue/Wed 8:00 PM, fixed** | 2D illustrated, painterly-comic, dark red and gold palettes; big yellow one-word captions | **"Why did/was…?" strange-detail question**: "Why Was a Dragon Waiting at Jesus' Birth?" (2.26M), "Where Did Jesus Go After the Cross?" (1.50M) | Long-form spin-off: "Book of Enoch, ep 2 / ep 3" (7.5 min median) |
| **BELIEFCLIPS** (core) | 84.1K YT; **251K TikTok** | 4.8\* · 0 | **238K** · 1.13M (Nov 18) | **2.8** | Varies, mostly 5–11 PM | 3D cartoon with a **recurring round-headed mascot**; one highlighted word per caption pill | **"If X… why/how Y?"** skeptic's question: "If 666 is the mark of the beast… whose name is it?" (634K), "If Noah's Flood Covered Everest..Where Did all the Water Go?" (287K in 2 days) | Same character and set in every Short; 11 of 15 Shorts ≥100K |
| **Rest by Grace** (core) | 4.4K | 2.3 · 1.4 | 2.1K · **2.11M** "They Tried to Throw Jesus Off a Cliff… But He Walked Through Them" (Nov 1) | 0.5 (one 985× outlier) | **Sun/Tue/Thu 5:45 AM, fixed** | Photoreal cinematic; no text on the frame | Set-up, then "…But" twist; plain story statement ("They Lowered Him Through the Roof to Jesus", 101K in 4 days) | Long-forms are mostly music and sleep content, with almost no views |
| **Animated Bible Stories** (core) | 15.9K | 5.5\* · 0.5 | 2.9K · **2.69M** "Moses and the Burning Bush: The Staff Becomes a Serpent \| Exodus 4:2-4" (Nov 29) | 0.2 | Varies | Painterly-realistic; **gold top band with the verse reference** plus a bottom title band | **Story label + "\| Book ch:v"**; all of its top 5 carry a reference (160K, 78K, 63K, 54K) | Template frame and a "#bibleshorts" tag on every Short |
| **Verse And Vibes** (core) | 24.8K | 0.5 · 0.5 | 3.5K · **4.15M** "Elisha heals Naaman" (Oct 23) | 0.14 | Varies | Photoreal; **emotional face close-ups**; logo watermark | Plain story label; CAPS shock ("THE MIRACLE THAT PAID HER DEBTS!") | Book of Enoch "Part 1/2" |
| **Bible Animations** (core) | 822K | 1.6 · 0.7 | 43K · 149K | 0.05 | Shorts ~10 AM; long-forms **Sat ~11 AM** | Simple line-drawn cartoon ("Drawn and Explained") | Shock reframe with "?!" or "...": "God got it WRONG?!", "WILD Deeper Meaning about LEPERS…" | Long-forms run 36 min median; top one 2.66M "The Humans BEFORE Adam and Eve were SCARY..." |
| **BibleProject** (core) | 5.52M; 418K TikTok | 0.5 · 0.7 | 27K · 59K | 0.005 | Mon–Fri ~10 AM | Illustrated motion graphics | Plain theme names | Themed seasons ("Spirit of God", "Advent Visual Podcast") |
| **Superbook** (core) | 4.26M | 12.4\* · 5.7\* | 5.0K · 7K | 0.001 | **8, 9 and 10 AM, fixed grid** | 3D CGI kids' cartoon | Parent-targeted encouragement lines | Clips cut from full episodes; volume without views |
| **Jacob Coyne** (core) | 1.61M | **0 (last Short Oct 6)** | 4.4K · 551K (Mar) | 0.003 | — | 2D animation | "How X really/actually…" (his 76M and 17M hits are older) | Now promotes a book |
| **Imperium Populorum** (core) | 1.18M | 3.3 · 0 | 8.6K · 36K | 0.007 | ~10 AM | Paintings and historical photos | Curiosity bait ("How is this possible?") | **Pivoted away from Bible** to general history |
| **WHEN JESUS CAME** (core) | 9.96K | 0 since Oct 6 | 0.8K · 5.8K | 0.08 | Bulk-posted 15 in one day | Photoreal | "X happened—Then Jesus …" | Dormant. The formula alone didn't carry it |
| **God's Way Foundation** (core) | 17.6K | 0 | — · 2.56M (Jun 2025) | — | — | AI photoreal | "666… Explained" | Dormant for Shorts |
| **BREAD & PROMISE** (breakout) | **501** | ~1.9 (began Dec 3) | 0.6K · **100K** "Daniel in the lions' den" and 72K "MOSES PARTS THE RED SEA" in its **first week** | 175× outlier | Varies | **Photoreal emotional face close-ups** | Plain famous-story label in caps | Brand-new channel |
| **Holy Cinema** (breakout) | 6.5K | 5.2\* · 1.2 | 1.5K · 3.5K | 0.24 | Varies | Photoreal | Devotional lines ("Stop worrying about tomorrow") | Flat: devotional, not story |
| **Bible History** (breakout) | 85 | 7.3\* | 89 · 2.9K | 1.0 | **11:00 PM, fixed** | AI | "X… Then Y 😳🔥 (Book ch:v 📖)" | Formula plus reference on every Short |
| **Chronicles Of The Bible** (breakout) | 5.9K | 0 (stopped Nov 7) | 2.3K · 12K | 0.4 | Varies | AI | "Exodus 14 in 50 Seconds" | — |
| **3D Bible StoryVerse** (breakout) | 4.9K | 0 (stopped Aug) | 55K · 688K | 11 | Varies | 3D AI | "Jesus Carried the Cross for Us ❤️✝️ \| Emotional Bible Story" | Grew on emotional Jesus Shorts, then went quiet |
| **Jesus Story Films** (breakout) | 780 | 12\* | 1.1K · 12K | 1.5 | Varies | AI photoreal | "Jesus Saves a Tiny Injured Bird ❤️" | Non-biblical "AI Jesus" content: **avoid** |
| **Unraveling the Scriptures** (long-form AI) | 893K | 0 · 0.7 | Long-form median **339K** · **14.0M** "ELIJAH – The Movie (2026)" | 0.38 | **Every upload Sat 12–1 PM** | AI photoreal "4K movie" | "NAME – The Movie (2026) \| subtitle \| Full Biblical Movie in 4K" | 38 min median length |
| **The Power of the Word** (long-form AI) | 1.04M | 0 · 1.4 | Long-form median 441K · 3.73M | 0.42 | Mostly Fri/Sat afternoon | AI photoreal and film | "Full Movie 4K", "Book of Enoch was BANNED…" | 44 min median |
| **Ear to Hear** (long-form AI) | 1.09M | 0 · 0.5 | Long-form median **1.68M** · 2.99M | 1.5 | **Sat 8 AM** | 3D and photoreal visualization | **"I tested / I recreated / What X looks like in 2026"** | 25 min median |
| **Biblical Facts** (long-form AI) | 85.6K | 0.5 · 1.2 | Long-form median 10K · 323K "The Chronicles of King David (2026)" | 0.12 | Evenings | AI photoreal | "…(2026) \| Full Biblical Movie in 4K" | 63 min median |
| PastInSeconds (adjacent) | 88.9K | **16.5\*** | 32K · 679K | 0.36 | Several a day | Archive and AI | "She Became a Star at 12—Then Walked Away" | General "wild true story" |
| Sunday's Coming (adjacent) | 289K | 0.5 · 3.0 | 1K · 317K | 0.003 | ~3:30 AM | AI | "DAY 260 \| … \| Bible in Chronological Order" | Numbered daily series |
| **The Bible, Lived (ours)** | **8** YT; **2** TikTok (48 likes) | ~3.5 planned · ~0.7 | 804 ("A Debt That Would Take 164,000 Years…", Dec 7) and 207 ("What Forgiveness Is NOT", Dec 9, day 1) | ~100 (tiny base) | Test slots | Photoreal (from v007) | Context-reveal statements; v007–v010 use narrative + number | "VERSE IN CONTEXT" kicker and reference pill |

**Also seen, off-niche but large:** Bible Flix (14.6K subs, ~15 Shorts a week). Its Shorts are "She Creates Jesus Christ … Using Natural Brown Clay" craft videos, with a 140K median. It is a craft-ASMR format, not Bible teaching, and is not a model for us.

---

## 3. Patterns across channels

### 3.1 Two different ways to win
1. **Consistent machine: one recurring question format.**
   - **Who:** Lumiverb and BELIEFCLIPS, both ~84K subs.
   - **Results:** median ~237K views per Short (2.8× their subscribers). 9 of 15 (Lumiverb) and 11 of 15 (BELIEFCLIPS) recent Shorts passed 100K.
   - **What they share:**
     - one title grammar every time ("Why did God…?" / "If X… why Y?");
     - a puzzling detail **inside the text**, often Old Testament or Revelation;
     - one fixed look (illustrated or a mascot);
     - large single-word captions.
   - **No other format in the sample combines this consistency with these medians.**
2. **Lottery breakout: one famous miracle moment, filmed cinematically.**
   - **Who:** Rest by Grace (4.4K subs), Verse And Vibes (24.8K), Animated Bible Stories (15.9K) and BREAD & PROMISE (501).
   - **Results:** each had a Short go 100K–4M, at 175× to 1,176× the channel's own median. Their other Shorts stay at 0.5–3.5K.
   - **What the hits show:** a single visual miracle or danger moment (staff becomes a serpent, Nazareth cliff, Naaman, Daniel and the lions, Red Sea). They are photoreal or painterly, with no explainer.
   - **Can't be predicted per video.** It is driven by topic plus quality, repeated over many attempts.

### 3.2 Topic types
- **Most views per subscriber:**
  - strange-detail questions (giants, dragons, demons, Ark of the Covenant, Pharaoh's heart, Noah's flood);
  - famous OT miracle scenes (Moses, Elisha, Daniel, Red Sea);
  - the cross and resurrection, told as a story.
- **Lowest:**
  - devotional encouragement (Holy Cinema median 1.5K; Superbook "Parents, remember…" 3–7K);
  - non-biblical "AI Jesus" scenes (Jesus Story Films ~1K).
- **Verse-explainer Shorts like our v001–v006:** none of the 1M+ Shorts in either scan is a famous-verse explainer.

### 3.3 Title structure (honest read)
- **Test:** across 288 recent Shorts from Bible channels, each Short's views were compared with its channel's median, grouped by title feature.
- **Result:** no single surface feature reliably lifts views. The medians are all ~0.9–1.1×:
  - question: 1.05×;
  - caps word: 1.07×;
  - emoji: 1.0×;
  - verse reference: 0.88× (median) but 29% of such Shorts reached ≥3× their channel median, the highest share of any feature;
  - set-up/twist: 0.98×.
- **What drives views:** topic and story beat, not title wording. The title still has to:
  - name a concrete, famous subject (Moses, giants, the cross);
  - promise either a puzzle (question) or a dramatic moment (action, then twist).

  The two channels with the highest median Short views use the question grammar consistently.
- The "X happened—Then Jesus …" formula alone (WHEN JESUS CAME, median 844, now dormant) did not work.

### 3.4 Cadence and growth
- **No link in this sample between upload frequency and views per Short:**
  - Superbook (12/wk): median 5K on 4.3M subs.
  - Jesus Story Films (12/wk): 1.1K.
  - Bible History (7/wk): 89.
  - Lumiverb (1.4/wk): 237K.
  - BELIEFCLIPS (~5/wk): 238K.
- **Fixed slots are common among serious channels:**
  - Lumiverb: always 8:00 PM CT.
  - Rest by Grace: Sun/Tue/Thu 5:45 AM CT.
  - Superbook: 8/9/10 AM CT.
  - Unraveling the Scriptures: every upload on Saturday at 12–1 PM CT.
  - Ear to Hear: Saturday 8 AM CT.

  The consistent slot probably trains returning viewers. That is not proven here.
- **Several channels stopped after a burst:** Jacob Coyne, WHEN JESUS CAME, 3D Bible StoryVerse, Chronicles Of The Bible. Bursty, low-effort volume did not sustain.
- **Our pace fits:** every 1–2 days (~3.5–5 Shorts/wk) sits in the same band as BELIEFCLIPS and Animated Bible Stories. Raising volume beyond that has no support in this data.

### 3.5 Posting time of day
- **Shorts** (Bible channels, last 60 days, n=177), by CT hour:
  - clusters at **10 AM** (32);
  - **5–8 AM** (46);
  - **8 PM** (11);
  - **11 PM** (19).

  Uploads skew to **Fri–Sun** (89 of 177).
- This is when *creators* post, not when viewers are most responsive, and the hit Shorts were spread across all times:
  - Naaman: Fri 4:27 PM;
  - Nazareth cliff: Sun 5:45 AM;
  - Moses: Sun 12:32 PM;
  - Giants: Sat 8 PM.

  **There's no evidence that time of day makes a hit.** Keep running our posting-time experiment for our own audience.
- **Long-form:** the big AI long-form channels release **on Saturday** (late morning or around noon CT) almost without exception. Bible Animations also posts on Saturdays around 11 AM.

### 3.6 Length
- **Shorts** (lengths known only from the 12-09 scan's search results):
  - Story-moment hits: 14–60 s (David 21 s, Joseph's pit 26 s, 666 14 s, Superbook 58 s).
  - Longer hits, mostly questions and explainers: 115–175 s (Lumiverb giants 115 s, BELIEFCLIPS Adam 175 s, Jonah detail 175 s; also the Naaman story at 171 s).
- Our 36–45 s sits correctly for story Shorts. The question format we don't make yet runs longer.
- Third-party studies conflict: 11–30 s gets the best retention; 50–60 s+ gets more total views when it holds (vendor data, directional only).
- **Long-form winners run 25–63 min** (median per channel), not 6–10. The exceptions are Lumiverb's Enoch series (7.5 min, 16–42K views) and BibleProject (5.4 min).

### 3.7 Visual style and first frame (from the contact sheet)
- **Photoreal cinematic is now the majority style among the breakouts**: Rest by Grace, Verse And Vibes, BREAD & PROMISE, Animated Bible Stories (painterly-real). We already moved there with v007.
- **Recurring look:** BREAD & PROMISE and Verse And Vibes open on a **tight, emotional face close-up** (a shouting Naaman, a weeping woman, a terrified Moses).
- **Captions:** Lumiverb and BELIEFCLIPS show **one large highlighted word** in mid-frame ("Giants", "the REST", "BROKEN").
- **Verse references:** Animated Bible Stories frames every Short with a **gold reference band**, very close to our "VERSE IN CONTEXT" pill.
- **Faces:** Jesus' face is shown in the photoreal hits. The owner already allows this.

### 3.8 Series
These recurring series formats were seen:
- "Book of Enoch, ep N" (Lumiverb, Verse And Vibes);
- "DAY N | Bible in Chronological Order" (Sunday's Coming);
- "(Drawn and Explained)" (Bible Animations);
- "NAME – The Movie (2026)" (Unraveling, Biblical Facts);
- "part N" (Imperium).

Series help with packaging and binge-watching. They don't fix weak topics: Sunday's Coming's daily long-forms get ~70 views.

### 3.9 What the small breakouts did differently
They:
- picked **the most famous visual miracle scenes**;
- **showed** them cinematically, with a face, motion and danger, rather than explaining them;
- used a plain, concrete title naming the scene;
- added nothing that needed prior context.

Three of the four had tiny subscriber counts, so the Shorts feed doesn't gate on subscribers. All four breakouts happened between **Oct 23 and Dec 4, 2026**, so the scan's 1M+ list reflects **current** demand, not old hits. This answers an open question from the 12-09 review.

### 3.10 TikTok
- BELIEFCLIPS has **3× more followers on TikTok** (251K) than on YouTube (84K), and BibleProject has 418K.
- Cross-posting the same Short to TikTok clearly pays for question-style content.
- Most small YouTube breakouts don't appear to have a TikTok under the same handle, so we could not compare them (data limit).

---

## 4. Trends rising now (last ~30–60 days)

1. **Elijah and Elisha.** This is the clearest cluster that fits us.
   - "ELIJAH – The Movie (2026)": 14.0M (Oct 3).
   - "ELISHA – The Movie": 6.1M (Oct 31).
   - Naaman Short: 4.15M (Oct 23).
   - Elisha's floating axe head: 63K (Dec 4).
   - Widow's oil: 31K (Nov 21).
   - Biblical Facts' Elijah movie: 41K.
   - Bible History's chariot of fire Short.
2. **Giants, Nephilim, fallen angels and the Book of Enoch.** Big demand:
   - Lumiverb giants 4.39M, plus an Enoch long-form series;
   - "Book of Enoch Was BANNED…" 2.61M;
   - Bible Animations "Humans BEFORE Adam" 2.66M;
   - BELIEFCLIPS "Where did Goliath come from" 291K.

   **Conflicts with our editorial framework** (extra-biblical and disputed). Only a canonical angle is usable (see recommendation 12).
3. **Revelation and end times:** 666 (634K), the dragon at Jesus' birth (2.26M), "Revelation (2027) FULL MOVIE" (441K in 3 days), seven seals trailers. Our framework says to avoid eschatology early; Revelation 12 told as a *nativity* story is the one safe crossover.
4. **Christmas, approached from an unexpected angle:**
   - "Why Was a Dragon Waiting at Jesus' Birth?";
   - "Stars don't stop. So why does the Bible say one did?" (BELIEFCLIPS, Dec 9);
   - "Christmas started with SATAN?!";
   - "The CRAZY Origins of The Magi".

   This is seasonal, so the window is about Dec 12–25.
5. **AI "full biblical movies" (40–90 min, "(2026)", "4K", Saturday release).** The fastest-growing long-form format in the niche (14M, 9M, 8M, 6M on one channel in about 10 weeks). It is costly for us at our clip prices, but the *story-compilation* idea scales down (recommendation 9).
6. **"Bible in real life / in 2026" visualizations** (Ear to Hear: "What Every Place Jesus Visited Looks Like in 2026" 2.99M; "I Tested the Deadliest Weapons in the Bible" 2.47M).
7. **Falling:** Jacob Coyne's "how X really happened" format (channel inactive); Imperium's Bible compilations (the channel pivoted away); devotional-encouragement Shorts.

---

## 5. Gap analysis: us vs. what works

| Area | Us now | What works in the niche | Gap |
|---|---|---|---|
| **Short topics** | v001–v006: famous verses in context (Jer 29:11, Phil 4:13, Ps 46:10). v007–v010: proven story topics (David, the leper, the scouts, Moses) | Miracle and danger moments; strange-detail questions | v007–v010 move the right way. **Verse explainers have no proof of demand at Short scale**, and they're 6 of our first 10 |
| **Titles** | Context reveals ("Philippians 4:13 Was Written From Prison") and narrative + number ("Twelve Men Saw the Same Giants. Only Two Were Ready") | Question grammar (top medians); concrete scene name; verse reference suffix (Animated Bible Stories) | We never use a question title. v007–v010 drop the reference |
| **First frame and captions** | Large hook title over the first clip, then shrinks; word captions in the lower third | Emotional face close-up; one huge highlighted word mid-frame | Our first frame is text-led; theirs is face-led |
| **Visual style** | Photoreal cinematic (v007+), all motion | Same | **Matched** |
| **Short length** | 36–45 s, one format | Story 20–60 s; question/explainer 115–175 s | We have no longer question format to test |
| **Series** | "VERSE IN CONTEXT" kicker | Numbered parts, a recurring host/mascot, a fixed template | Our series name describes a format the data doesn't favour. Story Shorts have no series label |
| **Long-form** | 6–10 min topical self-help ("How to Forgive…", "What the Bible Says About Unanswered Prayer"); ep001 had 0 views | Story and mystery long-forms of 25–60 min, released on Saturday; full-story titles | **Biggest gap.** Topic type, length and release day all differ |
| **Cadence** | Short every 1–2 days; long-form about every 8 days | Top Short channels post 1.5–5/wk | **Fine.** Don't increase |
| **Posting time** | Rotating test slots | No time-of-day proof; serious channels fix slots; long-form on Saturdays | Long-form day isn't tested (only clock time) |
| **TikTok** | Same Shorts cross-posted; 2 followers | BELIEFCLIPS earns 3× more followers on TikTok | Keep; too early to judge |
| **Seasonal** | Nothing Christmas-specific scheduled | Christmas-angle Shorts are trending now | Window closes about Dec 25 |

---

## 6. Recommendations (ranked)

Each item gives the evidence, the expected effect, the cost and how the weekly review measures it.
- **Primary metric:** 48 h views on YouTube and TikTok, from free Buffer metrics.
- **Secondary metrics:** viewed-vs-swiped, average % viewed and subscribers gained, from Studio screenshots supplied by the owner.
- **Read rule:** judge each test against the rolling median of our own Shorts, not against other channels. Expect noise: 1 hit in 10–20 Shorts is normal in this niche (§3.1).

### Quick wins: $0, packaging only

**1. Question titles on half of the next Shorts.**
- **Change:** turn the story's puzzle into a "Why did…?" / "If…, why…?" question. Our own wording, about a detail that is explicit in the text, e.g. "Why Did Jesus Touch the Man Before Healing Him?"
- **Evidence:** Lumiverb and BELIEFCLIPS have the best medians in the niche (~237K, 2.8× subs) and use this grammar every time.
- **Expected effect:** a higher swipe-through rate; modest view lift.
- **How to test:** alternate question and statement titles on otherwise similar Shorts (4 + 4).
- **Measure:** 48 h views and viewed-vs-swiped ratio by title type.
- **Note:** v007–v010 are already scheduled; retitling them needs the owner's OK.

**2. Add a verse reference to every story-Short title** (e.g. "… | 1 Samuel 17").
- **Evidence:** all 5 of Animated Bible Stories' top Shorts carry a reference (2.69M, 160K, 78K, 63K, 54K). Of all features tested, the verse reference had the highest share of Shorts at ≥3× their channel median (29%).
- **Also:** it is credible, and it fits our scripture-first brand.
- **Measure:** compare views of titles with and without a reference. This can be stacked with item 1.

**3. Open on a face.**
- **Change:** the first frame and first 2 s show a tight, emotional face close-up (moving). The on-screen hook is 1–3 huge words mid-frame, not a full quote.
- **Evidence:** the contact sheet. BREAD & PROMISE, Verse And Vibes and Rest by Grace hits open on faces; Lumiverb and BELIEFCLIPS show one big word.
- **Hook rule:** this keeps the owner's hook rule (all animated in the first 10 s).
- **Cost:** $0 if the close-up is chosen from clips we already generate; otherwise one $0.21 clip.
- **Measure:** viewed-vs-swiped and % viewed at 3 s (Studio).

**4. Test Saturday ~11 AM CT for one long-form, alongside the clock-time test.**
- **Evidence:** every Unraveling the Scriptures upload is on a Saturday at 12–1 PM CT, Ear to Hear posts Sat 8 AM, and Bible Animations long-forms post Sat ~11 AM.
- **Measure:** 7-day views against our rolling long-form median, logged in `docs/posting-time-experiment.md`.
- **Keep the Shorts slot test unchanged.** No competitor evidence shows time of day makes a Short hit.

**5. Run `tools/channel_tracker.py` at the start of every weekly review.**
- **Why:** it shows which topics are accelerating right now (views per day since the last snapshot), so topic picks follow live demand.
- **Cost:** $0, about 2 minutes.
- **Measure:** review notes say which tracker signal drove a topic choice, and how that Short did.

### Bigger changes

**6. Shift the Shorts mix.**
- **Change:** in each batch of 3, at least 2 Shorts are **miracle or danger story moments** or **strange-detail questions**, and at most 1 is a Verse-in-Context devotional verse.
- **Evidence:**
  - Every 1M+ Short in both scans is a story moment or a puzzle.
  - Devotional channels sit at 1–7K medians.
  - Our v007–v010 already follow the winning pattern.
- **Cost:** same as now (~$2.40 per Short).
- **Measure:** compare the median 48 h views of story/question Shorts with verse Shorts after about 6 of each.

**7. An Elijah and Elisha mini-series: 3 Shorts, then a long-form built from them.**
- **Evidence:** the strongest live cluster (14M and 6M movies, 4.15M Naaman, 63K axe head, 31K widow's oil, all Oct–Dec 2026).
- **Example angles (ours):**
  - Elijah on Carmel, with water poured on the altar (1 Kings 18);
  - Elijah wanting to die under the broom tree (1 Kings 19:4);
  - the servant who sees the hidden army (2 Kings 6:15–17).

  This avoids Naaman, which is saturated.
- **Cost:** about $7–8 for 3 Shorts. The long-form mostly reuses their clips plus a few new ones, about $3–6 more (estimate).
- **Measure:** series Shorts against our median; whether Short viewers click through to the long-form (Studio "related video" traffic).

**8. One Christmas-angle Short, live between Dec 18 and 24.**
- **Example:** why the Magi were in Herod's palace asking directions (Matthew 2:1–12), or Herod's fear.
- **Evidence:** "Why Was a Dragon Waiting at Jesus' Birth?" 2.26M, a BELIEFCLIPS star Short on Dec 9, Magi origins, and BibleProject's Advent series. The season lifts this kind of content now.
- **Cost:** ~$2.40.
- **Schedule check:** fits the cadence rule if it fills an existing gap or doubles up on a light day.
- **Measure:** 48 h views against our median.
- **Needs:** owner approval for the spend and the slot.

**9. Change the long-form approach: from topical self-help to "the full story."**
- **Change:**
  - Make narrative long-forms (8–15 min first, longer later) titled like "The Full Story of Elijah", in a numbered series.
  - Build them mainly from the Shorts' clips plus bridging narration. This is a small-scale version of the "biblical movie" trend.
  - Put the owner's "Bible in 20 minutes" special on the same track.
- **Evidence:**
  - Our topical long-form ep001 got 0 views.
  - In the niche, long-form winners are story or mystery and run 25–60 min.
  - Rest by Grace's only long-form hit (30K) was "The Crucifixion of Jesus Christ | His Final Hours", against ~100 for its other long-forms.
- **Cost:** about $3–6 per compilation long-form (estimate), less than a fresh episode (~$13–20).
- **Measure:** 7-day long-form views and average view duration against ep001–ep005.

**10. A longer question Short, 75–90 s, made once as a test.**
- **Example:** "Why did God harden Pharaoh's heart, if…?". This is a different text, Exodus 4–14, and the question needs a careful theological review first.
- **Evidence:** the question-format hits run 115–175 s; our story Shorts stay at 36–45 s.
- **Cost:** about $3.50–5 (15–20 moving clips, all motion per the house rule).
- **Measure:** % viewed, average watch seconds and 48 h views against our 40 s Shorts. Keep the format only if total watch time per view clearly rises.

**11. A recurring visual identity for recurring figures.**
- **Change:** one reference sheet each for Jesus, Moses, David and Elijah, used for every image-to-video generation. Name the series on screen (e.g. a small "THE BIBLE, LIVED" mark) for story Shorts too, not only "VERSE IN CONTEXT".
- **Evidence:**
  - BELIEFCLIPS' recurring mascot and fixed set;
  - Animated Bible Stories' fixed frame;
  - viewers recognise the channel in the feed.
- **Cost:** about $0.30–0.60 for reference images.
- **Measure:** returning-viewer share and subscribers per 1K views in Studio, over 4 weeks.

**12. Giants and Nephilim, from the canonical angle only: owner decision.**
- **Evidence:** the hottest topic (4.39M, 2.66M, 2.61M, 291K).
- **Our safe version:**
  - text-only stories with explicit scripture: Goliath's brothers (2 Samuel 21:15–22), Og's bed (Deut 3:11), the Anakim and Caleb (Joshua 14:12; 15:14);
  - no Enoch content, no "hidden book" framing, no "giant skeleton" claims.
- **Cost:** ~$2.40 per Short.
- **Measure:** as item 6.
- **Needs:** owner approval, because `docs/editorial-framework.md` says to avoid disputed topics early.

**13. Keep the cadence as it is; don't add volume.**
- **Evidence:** §3.4. Frequency doesn't predict views per Short. High-volume channels (Superbook, Jesus Story Films, Bible History) have the lowest medians, and several burst-posting channels went dormant.
- **Our rule:** post every 1–2 days, never two empty days. It already matches the best performers.
- **Measure:** nothing new; the weekly review checks for gaps.

---

## 7. Limits of the data
- **Only the latest 15 Shorts and 15 long-forms per channel** (RSS limit). For channels posting more than 15 a month, the "30-day" cadence is derived from the feed's span (marked \*). Older hits (Jacob Coyne's 76M) are outside the window.
- **Short lengths were not measured this time.** Search and flat listings no longer return Shorts durations, and we don't open watch pages (bot wall). Length findings rely on the 12-09 scan's 11 known lengths.
- **Subscriber counts are YouTube's rounded display** (84.1K). Views from RSS are exact at the read time but keep rising, so recent uploads are undercounted. The median uses only Shorts ≥7 days old to limit this.
- **Posting time is when creators publish, not when viewers respond.** Breakout Shorts may get their views days later, so time-of-day findings are descriptive only.
- **Title-feature analysis is small** (288 Shorts, 22 channels) and confounded by topic. Read it as "no strong surface-feature effect", not as proof of anything.
- **TikTok:** profile counts only, and only 3 matched accounts. No per-video TikTok data and no TikTok trend data.
- **Channel selection is biased** toward what the scan and hashtag pages surfaced. Survivorship bias is likely: we see breakouts, not the many identical channels that never broke out.
- **No retention, swipe or click-through data for other channels.** Hook and first-frame findings come from public thumbnails only, and spoken first lines were not observed.
- **Web articles on Shorts length and on AI Bible content** are vendor blogs or 2025 reporting, so they are context only:
  - Adobe Express Shorts length study (2026);
  - Quso.ai's 108K-Shorts length analysis;
  - NPR, "Fantasy or faith? One company's AI-generated Bible content stirs controversy" (Sep 2025);
  - 404 Media, "Why do Christians love AI slop".
- **Policy note:** YouTube's mid-2025 "inauthentic content" monetization update targets mass-produced, repetitive AI uploads (reported in secondary sources; not re-read from YouTube's policy page here). Our original scripts, reviews and QC are the safeguard. Several "AI Jesus" volume channels in this sample are exactly what that policy targets. We should not imitate them.

## 8. Repeating this
- **Weekly:** `python3 tools/channel_tracker.py`, which appends a snapshot and prints the summary. Use `--no-subs` to skip the yt-dlp subscriber lookups.
- **Adding a channel:** edit `data/research/channels.json`. Get the channel ID with `yt-dlp --flat-playlist --playlist-items 1 -J https://www.youtube.com/@handle/shorts` (field `channel_id`), or from a Short's oEmbed `author_url`.
- **Monthly:** re-run the hashtag discovery (see §1) to find new small channels, and refresh this playbook.


## Owner-shared example (2026-12-10): stick-figure "X vs Y" explainer format
Screenshot: `img/owner-example-gym-stickfigure-2026-12-10.png`. It is an X post about a fitness-app account. The post's claims are unverified: an average of 1.2M views per video, and reels at 4.6M, 3.7M, 2.5M and 1.3M.

**What the format does:**
- **Comparison titles:** one short "X vs Y" line on screen ("Full vs half squat", "Failure vs 2 in the tank", "No days off vs 6 weeks off").
- **Visuals:** clean minimal 3D figures on a dark background, one idea per video, with simple animated bars and diagrams.
- **Series counter:** a visible "Week 7 of 8" style marker.

**Lessons we can test (our own content, nothing copied):**
1. **"X vs Y" Bible comparisons:** two figures side by side, each facing the same moment. Examples: Peter vs Judas (both failed Jesus the same night), Saul vs David (both sinned and were confronted), Cain's offering vs Abel's, the ten scouts vs the two. These use the Bible's own pairings, so the comparison is in the text.
2. **Simple on-screen diagrams for numbers:** for example, Noah's ark to scale, or a "164,000 years" debt bar. They are cheap: drawn in code at $0.
3. **Visible series counters** ("Elijah, part 1 of 3") to drive follow-through.

**Status:** idea logged; to test after the Elijah/Elisha set.

---

## Status update: weekly review 2026-12-14
Tracker run: 2026-12-14 19:25 UTC, 29 channels, 623 rows appended to `data/research/channel_snapshots.jsonl`. The previous snapshot was 46 h earlier.

### Recommendation status
| # | Recommendation | Status | Evidence so far (ours) |
|---|---|---|---|
| 1 | Question titles on half of Shorts | **Testing** | race001 "Who's Named Most in the Bible?" (question) is our best start: 1,351 views at 25 h. "What If They Never Apologize?" (question) did worse than the statement-twist "David's First Giant Was His Own Brother". Mixed; n is too small. |
| 2 | Verse reference in story-Short titles | **Not adopted yet** | References are in descriptions only. New evidence for it: "…The Staff Becomes a Serpent \| Exodus 4:2-4" reached 4.0M in 15 days. Proposed for the next unscheduled drafts (see the weekly review). |
| 3 | Open on a face, 1–3 huge words | **Partly adopted** (v007+) | v007 stayed 44.8% vs Be Still 19.2% (text-card open). Consistent with the rule. |
| 4 | Saturday long-form | **Testing** | ep004 goes out Sat Dec 26 at 6:30 PM, not 11 AM. Long-forms get ~0 views on any day so far, so the day can't be read yet. |
| 5 | Tracker at every review | **Adopted** | Run today. It drove the race ideas in the angels/Elijah cluster. |
| 6 | Shorts mix: ≥2 of 3 story/puzzle | **Adopted** | The queue to Jan 10 is mostly story, race and pillar Shorts. Older Verse-in-Context Shorts v001–v005 are still queued (Dec 17–29). Be Still (verse) is our weakest Short. |
| 7 | Elijah/Elisha mini-series | **Adopted, scheduled** | v017 Dec 18, v012–v014 Dec 26–30 (parts 1–3). The cluster is still hot (below). |
| 8 | Christmas-angle Short | **Adopted, scheduled** | a002 Rev 12 Dec 21, v011 wise men Dec 23, v015 shepherds Dec 25, v018 Jan 6. |
| 9 | "Full story" long-forms | **Testing (variant)** | ep006 "3 Men in the Bible Who NEVER Died?" is a mystery long-form with a number title (Dec 30). ep001 and ep002 long-forms: 2 and 1 views. |
| 10 | 75–90 s question Short | **Not tested** | |
| 11 | Recurring visual identity | **Not tested** | Race and pillar Shorts already have a consistent look. |
| 12 | Giants (canonical only) | **Owner decision pending** | Still the top live topic: Lumiverb "Why Did God Wipe Out the Giants?" is at 4.74M after 36 days and still gaining 88K a day. ep006 is already in "mystery" territory without non-canonical claims. |
| 13 | Keep cadence, no added volume | **Adopted** | Every day Dec 14–Jan 10 has a post on both platforms. Jan 11–13 are empty so far. |
| new | Data-race Shorts, 2 a week | **Adopted; early result positive** | race001 is the best start on the channel. Like rate is lower than story Shorts and comments are higher. |
| new | Numbers in long-form titles | **Adopted** (owner rule 2026-12-14) | ep003–ep006 retitled. No results yet. |

### New patterns this week (tracker; RSS view counts are exact at read time)
- **Elijah and Elisha keeps compounding.** "A Raven Brought Him Bread" (Animated Bible Stories) reached 372K in 2 days. "Then the Fire of the Lord Fell | 1 Kings 18:37-38" reached 96K in under 2 days. The ELIJAH and ELISHA "movies" are still gaining 85–88K views a day at 14.4M and 6.4M. Our scheduled Elijah Shorts (v017, v012) are well placed.
- **Scene name + verse reference titles** from a small channel: Animated Bible Stories' "Moses and the Burning Bush: The Staff Becomes a Serpent | Exodus 4:2-4" is at 4.0M in 15 days and is the fastest riser in the set (+369K a day). It is only 16 s long. This strengthens recommendation 2. It also shows that a very short, single-moment Short can break out.
- **"If X, then why Y?" questions** still lead BELIEFCLIPS's new uploads:
  - Noah's flood and Everest: 465K in 6 days.
  - The Ark of the Covenant disappearing: 316K in 7 days.
  - Pharaoh's hardened heart: 365K in 10 days.
  - "If only 8 survived the flood, where did Goliath come from?": 304K in 16 days.
- **Lumiverb "Why did…?" on side-details from the text:**
  - Michael and the devil arguing over Moses' body (Jude 9): 333K in 11 days.
  - "What stopped God's answer for 21 days?" (Daniel 10:13): 361K in 19 days.
  - "Why Was a Dragon Waiting at Jesus' Birth?": 2.79M, still +85K a day in Advent.
  - Angels and spiritual-realm details in canonical texts are a strong lane.
- **Church-history human stories** (PastInSeconds, a general channel) rose fast this week:
  - "The Priest Who Wrestled to Feed 2,000 Children": 227K in 6 days.
  - "She didn't Marry Him—So He Became a Priest": 180K in 4 days.

  Twist-on-a-real-person stories work outside Scripture too. This is a possible later lane for us; each one needs a solid source.
- **Long-form: "(2026) The Movie" full biblical movies.** "THE THREE WISE MEN – The Movie (2026)" got 352K in 2 days (Unraveling the Scriptures, Saturday release again). This is seasonal and costly for us at clip prices; no change.
- **Small new long-form channel:** God's Perspective (small, created 2026-11; 2,320 subscribers) posts about 7 devotional long-forms a week at ~3 AM CT. "5 Signs You're Already on the Narrow Road — And Why You Can Rest" got 193K in 4 days. This is evidence that **number-list devotional long-form titles** can win even from a tiny channel, which supports the owner's number-title rule.
- **Cadence:** the highest-median Short channels stay at 1.4–5.6 Shorts a week (Lumiverb 1.4, BELIEFCLIPS 5.3, Animated Bible Stories 5.6). High-volume channels (Superbook 14.5 a week, Jesus Story Films 11.5 a week with a median of 7 views, Bible History 7.7 a week with a median of 51) again have the lowest medians. Volume doesn't buy views.
- **Posting times** (CT) are scattered: Lumiverb 8 PM, BELIEFCLIPS 4–6 PM, Animated Bible Stories 4 PM / 9 PM. No time-of-day signal.
- **Length:** breakouts this week run from 16 s (burning bush) to ~3 min (BELIEFCLIPS questions). Length isn't the lever; a single clear question or moment is.

### Patterns to try (ours; ideas only, no copying)
1. Put a verse reference in the title of the next unscheduled story Shorts (e.g. "… | 1 Kings 17:6").
2. One 15–25 s "single moment" Short, built from clips we already own ($0 re-cut): one miracle beat, no setup.
3. Canonical angel/spirit-realm details as Verse-in-Context-style questions, kept to the text: Jude 9 and Daniel 10:12–13 are explicit; the interpretation stays separate.
4. Keep Elijah/Elisha in the mix into January; widow's oil and the raven/Cherith brook are canonical moments we haven't covered.

## Status update: weekly review 2026-12-21
No tracker run in this review: it reuses today's scan (`scan-2026-12-21.md`, snapshot 2026-12-21 16:45 UTC). Production is paused until the Jan 9–10 style decision, so "adopted" means "in the already-built queue" and nothing new is being built. Numbers: `docs/analytics.md` ("Weekly review read, 2026-12-21"). Samples are 1–3 posts per line.

### Recommendation status
| # | Recommendation | Status | Evidence so far (ours, YouTube 48 h unless stated) |
|---|---|---|---|
| 1 | Question titles on half of Shorts | **Testing; not a rule on its own** | A question helps a strong topic (Lifespans 2,130, race001 1,450, Leper ~1,130) but doesn't rescue a weak one (race003 "Faith, Hope or Love: Which…?" 100 at 20 h; Never Apologize 375). A named character or a specific number plus a twist predicts better (Elijah ~1,190, Judge Not ~1,000, David 870). |
| 2 | Verse reference in story-Short titles | **Testing (in the queue)** | Leper ("\| Mark 1") ~1,130 is the only clean case. v011–v019 scheduled titles carry a reference (from Dec 25). Read them in the Jan 9–10 review. |
| 3 | Open on a face, 1–3 huge words | **Adopted** | Elijah (face open) stayed 56.2%, our best; plain text-card opens are the worst (Be Still 19%). |
| 4 | Saturday long-form | **Moot** | Long-forms get ~0 on any day (ep001 ~1, ep002 3 at 7 d; ep003 3 at 2.8 d). The day isn't the problem; nothing sends viewers to them. |
| 5 | Tracker at every review | **Adopted** | Run in the Dec 21 scan. |
| 6 | Shorts mix: ≥2 of 3 story/puzzle | **Adopted** | Now the Dec 19 strategy rule (story + twist core). |
| 7 | Elijah/Elisha mini-series | **Adopted; working** | Elijah v017 ~1,190, 56% stayed; Part 2 v028 1,019 at 16 h (Part 1 had 1,177 at 23 h). Parts 1–3 (v012–v014) post Dec 26–30. |
| 8 | Christmas-angle Short | **Adopted, scheduled** | Blake Rev 12 posts on YouTube tonight (TikTok 1 view at 1 h); v015 shepherds and v011 wise men Dec 25, v018 Jan 6. No read yet. |
| 9 | "Full story" long-forms | **Testing; failing** | 19 views across 3 long-forms. See the 2026-12-21 weekly review for the watch-hours problem. |
| 10 | 75–90 s question Short | **Not tested** (paused) | |
| 11 | Recurring visual identity | **Partly adopted** | Races and 3D pillars have a fixed look; no result tied to it. |
| 12 | Giants (canonical only) | **Adopted, scheduled** | p004 Og's bed Jan 11. No read yet. |
| 13 | Keep cadence, no added volume | **Adopted** | Queue runs to Jan 14 (race009 last). Owner gap rule: no 22 h without a post. |
| new | Data-race Shorts, 2 a week | **Testing; failing. Recommend dropping new builds** | race001 ~1,450, then race002 ~240 and race003 100 at 20 h. 2.6–4 subs per 1K, the lowest of any format. Built stock runs to Jan 14 (race004–race009); nothing new is built during the pause. |
| new | Numbers in long-form titles | **Adopted; no visible effect** | ep003 "3 Things…" has 3 views. Titles can't fix zero impressions. |
| new (12-19) | Story + twist as the core format | **Adopted** | Story scenes: David 870, Leper ~1,130, Elijah ~1,190; 9–21 subs per 1K. |
| new (12-20) | "What the text really says" / misquoted-verse twist | **Testing; best converter** | Judge Not ~1,000 at 47 h, 28 subs (~32 per 1K), 3% search traffic on day 1. One post. Competitors' version of this lane is rising (scan 12-21 TL;DR 3). Plain quote explainers without a twist stay dropped (Be Still ~140, Phil 4:13 ~173). |
| new (12-17) | Sequels to hits | **Adopted; first result positive** | Elijah Part 2 is level with Part 1 at the same age. Leper Part 2 posts Dec 22. |
| new (12-15) | 3D numbers as the $0 reach slot | **Adopted; second result weaker** | Lifespans ~2,130 and 20 subs; Sizes ~745 at 41 h, 2.3% likes. p005, p008, p006 post Dec 22–31. |
| new | Advice / episode Shorts | **Dropped for new builds** | Worry ~982 was the outlier; the rest 107–375, 0–6 subs. Already-scheduled ones stay. |

## Status update: weekly review 2026-12-24
Tracker re-run (RSS snapshot 2026-12-24 19:24 UTC); the competitor scan was not redone (`scan-2026-12-23.md`, ~26 h old). Owner direction Dec 22–23: no regular long-forms, near-term goal is subscribers and viral Shorts, autonomy to produce and retitle within a spending cap. Numbers: `docs/analytics.md` ("Weekly review read, 2026-12-24"). Samples are 1–4 posts per line; posts from Dec 21 are holiday week.

### Recommendation status
| # | Recommendation | Status | Evidence so far (ours, YouTube 48 h unless stated) |
|---|---|---|---|
| 1 | Question titles on half of Shorts | **Testing; topic-dependent** | Big-number questions reach furthest (Adam "930…80?" 1,247, Noah "How Long…?" 1,022). Open questions without a number or character don't (race003 122; race004 "Which Continent…?" 540 at 27 h even after the retitle). |
| 2 | Verse reference in story-Short titles | **Testing (in the queue)** | Leper Pt 2 ("\| Mark 1") ~990 est., Elijah Pt 2 1,096. The v011–v019 reads come from Dec 25. |
| 3 | Open on a face, 1–3 huge words | **Adopted; extended** | The hook re-edits (v001, v004, v005) and the new format (v029–v032) all open on a moving clip with a big title. First reads come Dec 26–Jan 7. |
| 4 | Saturday long-form | **Moot** | Long-forms paused by the owner (Dec 22–23); 22 lifetime views across three. |
| 5 | Tracker at every review | **Adopted** | Run Dec 24. |
| 6 | Shorts mix: ≥2 of 3 story/puzzle | **Adopted** | |
| 7 | Elijah/Elisha mini-series | **Adopted; steady, no breakout** | Pt 2 1,096 at 48 h (92% of Pt 1). Parts 1–3 of the Elisha set (v012–v014) post Dec 26–30; v012 posts as a 20 s cut. |
| 8 | Christmas-angle Short | **Live; weak first read** | The Blake Rev 12 painting got ~610–650 (0.62× median). v015 shepherds and v011 wise men post Dec 25. |
| 9 | "Full story" long-forms | **Stopped (owner, Dec 22–23)** | 22 views across three, under 1 watch hour. ep004–ep006 stay scheduled (Dec 26, Dec 30, Jan 3). |
| 10 | 75–90 s question Short | **Dropped** | The direction is now shorter (16–25 s), not longer. |
| 11 | Recurring visual identity | **Partly adopted** | No result tied to it. |
| 12 | Giants (canonical only) | **Adopted, scheduled** | p004 Og's bed Jan 11. |
| 13 | Keep cadence, no added volume | **Changed** | The owner allows 3 a day on some days. YouTube runs 3 a day Dec 24–27, then 2. No YouTube gap of 22 h or more through Jan 14; TikTok has 4 (known, left as is). |
| new | Data-race Shorts | **Failing; no new builds** | race003 122, race004 540 at 27 h. 3 of 4 races are under ~600. Input for Jan 9–10: swap the queued race005–race009 (Jan 10–14) if the new format wins. |
| new | Numbers in long-form titles | **Moot** | Long-forms stopped. |
| new (12-19) | Story + twist as the core format | **Adopted; ~1K floor** | Six story/sequel posts at 850–1,190. None broke through. |
| new (12-20) | Misquoted-verse twist | **Best converter; testing more** | Judge Not 29 subs at 1,020 views (Studio Dec 22), but only 35.2% stayed. v030 ("An eye for an eye", Dec 25) and v031 (money, Dec 27) are this lane in the new format. Competitor signal: 1260 Days' "If God Is Love, Why Does He Judge?" reached 1.8M in ~1.1 days. |
| new (12-17) | Sequels to hits | **Adopted; ~90% of Part 1** | Elijah Pt 2 92%, Leper Pt 2 ~90% at the same age. A safe floor, but no breakout: one sequel per hit. |
| new (12-15) | 3D numbers as the $0 reach slot | **Adopted; recovered** | Noah's ark 1,022 (TikTok 207, best since Debt), after Sizes 738. p008 Methuselah posts Dec 24 7 PM; p006 Dec 31. |
| new (12-21) | Painting explainers | **Stopped** | Blake Rev 12 ~610–650 YouTube and 104 TikTok in 48 h, under the owner's 5K bar for more paintings. |
| new (12-23) | 16–25 s single-moment Shorts (v029–v032) | **Testing; live from Dec 24** | 48 h reads Dec 26–29. Rule for Jan 9–10: if 2 of 4 beat ~2,000 at 48 h, or stay 50%+ with Judge-Not-level subscribers, it becomes the default. |
| new (12-22/23) | Hook re-edits, 20 s cuts, "Then…" titles | **Testing; scheduled** | One variable per Short. See `episodes/verse/publish.md` (Dec 22–24). |
| new | Advice / episode Shorts | **Dropped for new builds** | Elena (ep003) 198 at 18 h. Already-scheduled ones stay. |
