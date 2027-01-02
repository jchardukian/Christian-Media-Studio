# Number titles on Bible long-forms: what worked, and 10 ideas (2026-12-14)

**Owner's ask (2026-12-14):** research Bible/Christian long-forms (4–20 min) with numbers in their titles that did well, to learn which titles work and to find long-form ideas. Owner rule: every long-form title must contain a number.

**Builds on:** `signs-longform-2026-12-13.md` §3. That test (1,587 pastoral long-forms) found a number *alone* adds about nothing, while "Signs" titles do well. This study instead looks at **Bible explainer, story and history channels**, which are closer to our format. It asks **which kind of number** goes with the outliers.

**Cost:** $0. No vidIQ (0 credits used), no paid API, nothing downloaded, no login, no bot check met or bypassed.

---

## 1. Summary

1. **A number on its own is still only a small plus.** We compared 6,125 recent long-forms from 103 Bible channels, each video against its own channel. Titles with a number did better than titles without one in 61 of 103 channels. The typical gap is 1.14×, and that difference may be chance (p ≈ 0.08). About 19% of number titles reach 3× the channel median, against 17% without. Outside studies say the same: about 1.04× in 6,878 million-view titles (OverseerOS), and about 1.5× for "X days/hours/years" titles (vidIQ). **Keep the number rule. Choose the number for what it promises, not just to have one.**
2. **The best pattern: a fixed set the Bible itself counts**, such as "the 12 apostles", "the 7 trumpets", "the 3 heavens", "the 3 men who never died". The typical one gets **2.1×** its channel's median views, 39% reach 3× and 20% reach 10× (n = 56). Viewers already know the set exists and want the full list.
3. **Second best: "Every / All X … Explained in N Minutes"** (n = 141; typical 1.3×, 28% reach 3×, 13.5% reach 10×). This pattern made the biggest hits on small channels:
   - The Theologist: 1.04M views, when its videos usually get 467.
   - Good News Studios: 476K views with 6.4K subscribers.
   - Divine Insights Unfolded: 93K views with 1.3K subscribers.

   The number is the time cost ("in 12 minutes"), so the title promises a full overview that won't waste your time.
4. **A big number works when the number is the puzzle.**
   - Wins: "Why did God shorten life from 969 years to 70?" got **409×** (214K on a 683-subscriber channel). "900 years to 80" got 57×. "The 153 code" got 914×.
   - Flops: a big number used only as decoration does nothing (typical 1.0×), and copies flop. 17 of the 18 "969 years" Methuselah videos in our searches have under 1K views.
   - Number-mysticism bait (444, 777, "666 discovery") does get views, but it breaks our editorial rules.
5. **Generic listicles do poorly:** "Top N …", "N Facts", "N Mysteries" and "Ranked" usually get only 0.7–0.9×. "N Things / N Signs" can break out (33% and 31% reach 3×), but the big ones are pastoral "what God does / warning / guilt" topics, the same group flagged on 12-13.
6. **Which numbers:** among titles that start with a number, **4–5 is still best** (typical 1.17×, 27% reach 3×). After that come 6–7, then 8–10 and 11+. For fixed-set titles, use the Bible's own count (2, 3, 7, 12), even when it is a "bad" number.
7. **Title length:** the 377 videos at 10× or more have a typical title of **60 characters** (57 for all videos). Most of the clear winners are 40–60 characters, with the number in the first 20.
8. **Words that keep coming back in the winners:** *Every, All, Explained, in N Minutes, Bible, Actually, Really, Never (Died), Names, Hidden, Missing, Died, Why*. **Topics:** how the apostles died, people who never died, angels and creatures, "banned" or extra books, every prophet, king or judge, the whole Bible or a timeline in N minutes, why lifespans got shorter, the 400 silent years, the names of God.

---

## 2. Method

- **Finding videos:** 80 YouTube searches on number-led Bible topics (for example "12 disciples how they died", "the 400 silent years explained", "every prophet in the bible explained"). We read the result lists only (`yt-dlp --flat-playlist`, top 40 each), which gave 3,000+ videos. We kept 4–21-minute videos whose title has a number and a Bible word: 695 videos from 517 channels.
- **Baseline for each channel:** for 117 Bible, faith or history channels we read the latest 80 uploads from the public Videos tab. The "typical views" is the **median of long-forms (4 min or more) older than 14 days**. A video's **outlier ratio** is its views divided by that median.
- **Subscribers:** from the channel's public page header (rounded by YouTube). "n/a" means the page did not show it in a form we could read.
- **Figures:** views from search results are exact as of 2026-12-14. Views marked "~" come from the Videos tab, which YouTube rounds. **Ages are approximate**: YouTube shows "1 year ago" and so on, which yt-dlp turns into a date. Durations are exact.
- **Limits:**
  - The searches looked for number topics, so these channels were *found through* number titles. That probably flatters number titles in §1.1.
  - A channel's median comes from its *latest* 80 uploads, so an old hit on a channel that has since faded (e.g. Bible Light, Thy Kingdom Come) shows a very large ratio.
  - Views are lifetime totals, not click-through rate. Only a channel's owner can see CTR.
- **Raw data:** `data/research/number-title-longforms-2026-12-14.csv` has all 6,125 channel-tab long-forms with their outlier ratio and a has-number flag.

---

## 3. Evidence: number-title long-forms that beat their channel

Small and mid-size channels (under about 250K subscribers) first; larger or older ones after them. The "Typical" column is the channel's usual long-form views (median), and "×" is this video's views divided by that.

| # | Channel (subs) | Title (link) | Views | Age | Length | Typical | × |
|---|---|---|---|---|---|---|---|
| 1 | The Theologist (85.2K) | [Every BANNED Book Of The Bible Explained in 12 Minutes!!!](https://www.youtube.com/watch?v=cDfLo_Zg6VA) | 1,044,488 | ~1 yr | 12:53 | 467 | **2,237×** |
| 2 | The Theologist (85.2K) | [Every Disciple of Jesus Explained in 13 Minutes](https://www.youtube.com/watch?v=OUvhuqevNeE) | 547,014 | ~1 yr | 13:25 | 467 | **1,171×** |
| 3 | Bible Oasis official (n/a) | [The 3 Men From The Bible Who NEVER DIED](https://www.youtube.com/watch?v=ai4LGfiAa-Q) | 1,058,789 | ~1 yr | 15:47 | 578 | **1,830×** |
| 4 | Untold Bible Stories (31.3K) | [The 3 Men in the Bible that NEVER DIED](https://www.youtube.com/watch?v=Wzi3MFaOMDE) | ~2,300,000 | ~3 yr | 14:01 | 2,800 | **821×** |
| 5 | God’s Living Voice (46.6K) | [Why Did Jesus Live ONLY 33 Years? The Shocking Truth Hidden in the Bible!](https://www.youtube.com/watch?v=O3nFtIelSH4) | 875,310 | ~1 yr | 16:03 | 326 | **2,681×** |
| 6 | Bible Today (21.3K) | [5 Psalms to Pray Every Morning Before Anything Else](https://www.youtube.com/watch?v=gEDfKTs4c6s) | 920,028 | ~7 mo | 8:45 | 574 | **1,601×** |
| 7 | Thy Kingdom Come (70.6K) | [10 Physical Proofs of Bible Stories That Still Exist Today](https://www.youtube.com/watch?v=bKvcEp57EEk) | 1,074,222 | ~2 yr | 5:17 | 324 | **3,316×** |
| 8 | Schowlar (3.76K) | [HOW THE 12 APOSTLES DIED// UNKNOWN TRUTH](https://www.youtube.com/watch?v=uAd0Xr0uM9g) | ~398,000 | ~6 yr | 10:43 | 269 | **1,480×** |
| 9 | Meaning Unmasked (0.7K) | [The 153 Code: Why is this Random Number in the Bible? 🧐🐟#BibleMysteries #AncientCodes #HiddenMeaning](https://www.youtube.com/watch?v=NQ1qAOCKqcY) | 49,370 | ~10 mo | 9:24 | 54 | **914×** |
| 10 | Divine Insights Unfolded (1.3K) | [All Bible Prophets Explained in 18 Minutes](https://www.youtube.com/watch?v=ll4BvTZLgiU) | 92,601 | ~1 yr | 18:13 | 184 | **505×** |
| 11 | Beneath The Gospel (683) | [Why Did God Shorten Human Life From 969 Years to 70? / Well Explained /](https://www.youtube.com/watch?v=Kpg8eR8D-5o) | 214,740 | ~1 mo | 17:25 | 525 | **409×** |
| 12 | Heroes Of Faith (17.3K) | [⛅ The 3 Heavens of the Bible 🌌 / Why doesn't anyone tell you about its true meaning? 🤫](https://www.youtube.com/watch?v=T0Nl3QXMS2s) | 32,821 | ~1 yr | 20:12 | 84 | **388×** |
| 13 | Schowlar (3.76K) | [LIFE OF JESUS CHRIST - In 10 Minutes  [Full Story Explained]](https://www.youtube.com/watch?v=91XMm0HAQxQ) | 78,553 | ~4 yr | 9:33 | 269 | **292×** |
| 14 | Believer’s Voice Ministries (18.7K) | [Every BANNED Book Of The Bible Explained in 10 Minutes!!!](https://www.youtube.com/watch?v=qTJSLTTEIh8) | 1,289,750 | ~2 yr | 9:47 | 6,700 | **192×** |
| 15 | Bible & More (n/a) | [The Tragic End of the 12 Apostles of Jesus Explained in Detail](https://www.youtube.com/watch?v=nEfrNyv_7kE) | 180,187 | ~1 yr | 15:40 | 961 | **187×** |
| 16 | wayfarers chase (10.5K) | [the biblical timeline EXPLAINED in 10 minutes // epic biblical lore](https://www.youtube.com/watch?v=2epDl_42B1s) | 34,530 | ~1 yr | 9:42 | 210 | **164×** |
| 17 | GIDEON FILMS (221K) | [9 Types of Angels / Seraphim, Cherubim, Thrones, Dominions, Virtues Powers Principalities Archangels](https://www.youtube.com/watch?v=U6VSIRWc2C8) | 1,494,279 | ~3 yr | 6:54 | 9,400 | **159×** |
| 18 | Learn The Lingo: Hebrew (20.5K) | [What do the Names of the 12 Tribes of Israel Mean in Hebrew?](https://www.youtube.com/watch?v=uL8u9WzeNjA) | 122,766 | ~2 yr | 12:59 | 793 | **155×** |
| 19 | Good News Studios (6.4K) | [Every Bible Prophet Explained in 13 Minutes](https://www.youtube.com/watch?v=GVqoqv7RJ-4) | 475,938 | ~6 mo | 13:17 | 3,200 | **149×** |
| 20 | That You May Know Him (8.42K) | [The Intertestamental Period: 4 Ways God PREPARED THE WORLD for JESUS!](https://www.youtube.com/watch?v=xf4j9wr4lLI) | 59,360 | ~3 yr | 17:10 | 446 | **133×** |
| 21 | Bible Undefeated (n/a) | [5 Powerful Psalms You Need to Read Before the Start of A New Day](https://www.youtube.com/watch?v=WJCh3bjNtmU) | 1,301,339 | ~1 yr | 5:15 | 9,650 | **135×** |
| 22 | Roar of Grace (140K) | [10 RARE Photos That Prove the Bible Is True!](https://www.youtube.com/watch?v=3sVJK_S04JQ) | 1,056,659 | ~4 mo | 18:03 | 8,900 | **119×** |
| 23 | Untold Bible Stories (31.3K) | [Top 10 Obscure Characters In the Bible You Should Know](https://www.youtube.com/watch?v=x7cKlxh_UM8) | ~322,000 | ~3 yr | 18:58 | 2,800 | **115×** |
| 24 | Faith Forge (n/a) | [6 Things the Bible Says Happen the Moment You Die](https://www.youtube.com/watch?v=1ySJpDrkmeo) | ~1,000,000 | ~1 mo | 10:19 | 12,000 | **83×** |
| 25 | The Faithful Sketches (31.9K) | [10 Top Christians Denominations Explained  - How Did The Split Starts? #christiandenominations](https://www.youtube.com/watch?v=T0yXBv0jW8U) | ~543,000 | ~1 yr | 20:50 | 6,650 | **82×** |
| 26 | Lineage Journey (82.4K) | [The 7 Churches of Revelation](https://www.youtube.com/watch?v=26YqRAPvk5w) | 70,621 | ~5 yr | 5:10 | 1,000 | **71×** |
| 27 | Bible Stories (158K) | [Who are the Seven Archangels of God? /  Bible Stories](https://www.youtube.com/watch?v=CVwc36rZ408) | 155,760 | ~2 yr | 14:39 | 2,250 | **69×** |
| 28 | Deep Scripture Simple (24.0K) | [Why God Shortened Human Life from 900 Years to 80 (It Wasn’t Only Punishment)](https://www.youtube.com/watch?v=Y-ehYd8NOpM) | ~204,000 | ~1 mo | 20:03 | 3,600 | **57×** |
| 29 | Hope Through Prophecy (n/a) | [6 Things We Will Do in HEAVEN!](https://www.youtube.com/watch?v=0Qh6P-xbqJ4) | ~1,500,000 | ~4 yr | 11:26 | 41,000 | **37×** |
| 30 | By Every Word (10.4K) | [THIS HIDDEN MEANING OF THE 7 FEASTS OF ISRAEL (MOST CHRISTIANS MISS THIS)](https://www.youtube.com/watch?v=dwbuwH6v3P4) | 45,196 | ~5 mo | 20:34 | 1,200 | **38×** |
| 31 | Prophetic truth (4.5K) | [The prophecy of the 70 weeks of Daniel 9 explained with animation](https://www.youtube.com/watch?v=Tqw7YK_dQc4) | ~96,000 | ~4 yr | 9:43 | 2,900 | **33×** |
| 32 | The Truth Library (17.0K) | [The Missing Years of Jesus' Life: From Age 12 to 30](https://www.youtube.com/watch?v=LJMns7KPfaQ) | 31,299 | ~1 yr | 7:06 | 949 | **33×** |
| 33 | Chonky Cheeze (14.9K) | [The Life & Death of Every Apostle Explained in 6 Minutes](https://www.youtube.com/watch?v=6Jad89sGhfs) | 279,300 | ~2 yr | 6:23 | 10,350 | **27×** |
| 34 | Illustrated Theology (142.0K) | [Every JUDGE of Israel Explained in 13 Minutes](https://www.youtube.com/watch?v=ZrWmnYbrKVw) | 213,793 | ~1 yr | 13:18 | 10,000 | **21×** |
| 35 | Illustrated Theology (142.0K) | [The 400 Years of Silence: What Happened Between the Old and New Testaments?](https://www.youtube.com/watch?v=6HS-ozm0FFw) | 150,558 | ~4 mo | 10:43 | 10,000 | **15×** |
| 36 | Mr. Discovery (8.8K) | [How Every Biblical Hero Died Explained In 10 minutes](https://www.youtube.com/watch?v=S2017dNbogE) | 553,117 | ~1 mo | 10:37 | 27,000 | **20×** |
| 37 | Faith Forge (n/a) | [6 Things Christians Say That Aren't in the Bible](https://www.youtube.com/watch?v=KCLeJc9GsVw) | 168,347 | ~2 mo | 10:41 | 12,000 | **14×** |
| 38 | Christian Nerd (50.9K) | [Every TERRIFYING Creature from the Bible in 11 minutes](https://www.youtube.com/watch?v=4IiXRJ1SI58) | 1,529,929 | ~1 yr | 11:02 | 68,500 | **22×** |
| | **Larger channels or older hits** | | | | | | |
| 39 | Origins Explained (3.90M) | [Here's How The 12 Apostles Actually Died!](https://www.youtube.com/watch?v=HKAExWc97UQ) | 5,794,039 | ~4 yr | 17:06 | 90,000 | **64×** |
| 40 | The Bible in a Year & More: Fr. Mike & Jeff Cavins (334K) | [The Bible in 10 Minutes (feat. Fr. Mike Schmitz)](https://www.youtube.com/watch?v=Jm3b4Q98Vx8) | 2,149,623 | ~2 yr | 10:27 | 23,500 | **91×** |
| 41 | REVELATION ONE THREE PUBLISHING (n/a) | [The Seven Trumpets of Revelation 8-11](https://www.youtube.com/watch?v=3ZqKRulyrsw) | 1,853,068 | ~7 yr | 6:51 | 24,000 | **77×** |
| 42 | The Legends of History (992K) | [The Four Horsemen of the Apocalypse (Biblical Stories Explained)](https://www.youtube.com/watch?v=MH35yzmM2oU) | 1,462,898 | ~7 yr | 17:16 | 14,000 | **104×** |
| 43 | The Analyst (608.0K) | [Every Angelic Rank in 14 Minutes](https://www.youtube.com/watch?v=rD6HuPyCBNo) | 1,809,810 | ~2 yr | 13:57 | 72,500 | **25×** |
| 44 | TrueTube (181.0K) | [Church History in Ten Minutes](https://www.youtube.com/watch?v=RQjS6NGvlQ0) | 605,769 | ~7 yr | 10:26 | 7,800 | **78×** |
| 45 | See The Bible (74.4K) | [HOW DID THE APOSTLES DIE: SEE HOW THE 12 DISCIPLES OF JESUS DIED](https://www.youtube.com/watch?v=rJZeYlbsFfw) | 1,605,999 | ~3 yr | 11:01 | 14,000 | **115×** |
| 46 | Redeemed Zoomer (729K) | [All Bible translations explained in 7 minutes](https://www.youtube.com/watch?v=ne40DYcPlnk) | 1,304,176 | ~3 yr | 6:39 | 98,000 | **13×** |

**Counter-examples, also checked:**
- **Bible Animations** (822K subscribers): its number titles do *worse* than its other titles (typical 0.68× vs 1.19×). "7 Stories You Didn't Know Were in the Bible" got 191K when the channel usually gets 359K. Its hits are "Every Angel in the Bible Drawn and Explained" (6.4M), which has no number.
- **BibleProject:** number titles typically 0.57× vs 1.78× for others.
- **Bible Decoded Daily:** "Every Name of God in the Old Testament, In Order" got **719×** (113K when it usually gets 157, about 2 months old) with **no number**. The "Every…" promise carries it.
- **Ink of Sinai's** 707K "Why…?" hits (12-13 doc) also have no number.

So the number helps when it **defines a complete set or a time cost**, not as decoration.

### Title patterns and the topics they go with

"Typical" is the median video's views divided by its channel's median. Patterns overlap, so one title can count in more than one row.

| Pattern | n | Typical | Reach 3× | Reach 10× | Topics it goes with | Examples above |
|---|---|---|---|---|---|---|
| **"The N [set the Bible counts]"** (12 apostles, 7 trumpets, 3 heavens, 4 horsemen, 7 feasts, 12 tribes) | 56 | **2.08×** | **39%** | **19.6%** | Apostles' deaths, Revelation sets, tribes, feasts, archangels | #8, 15, 17, 26, 27, 30, 39, 41, 42, 45 |
| **"Every/All X Explained in N Minutes"** | 141 | 1.30× | 28% | 13.5% | Prophets, disciples, banned books, judges, creatures, angel ranks, denominations | #1, 2, 10, 14, 19, 33, 34, 36, 38, 43 |
| "[Whole thing] in N Minutes" (Bible, timeline, life of Jesus, church history) | 30 (timeline/history) | 1.53× | 20% | 3% | The whole Bible, a timeline, the life of Jesus, church history | #13, 16, 40, 44 |
| Big number as the puzzle ("969 to 70", "900 to 80", "153", "33 years", "400 years") | 174 (all big numbers, years removed) | 1.03× | 17% | 6% | Lifespans, the age of Jesus, the silent centuries, numbers in a text | #5, 9, 11, 28, 35 |
| "N Things …" | 66 | 1.06× | 33% | 22.7% | Heaven, death, "things not in the Bible", pastoral "what God does" | #24, 29, 37 |
| "N Signs …" | 99 | 1.31× | 31% | 13.1% | Pastoral self-checks (see 12-13 doc) | — |
| "N Psalms/Verses/Prayers to …" | 17 | 0.82× | 24% | 11.8% | Morning prayer, anxiety | #6, 21 |
| "N Ways/Steps/Habits" | 95 | 1.21× | 17% | 4.2% | Spiritual growth | — |
| "Top N / N Most …", "N Facts/Mysteries", "Ranked" | 43 | 0.7–1.1× | 10–14% | 0–12% | Facts, characters, angels | #7, 22, 23 (the exceptions) |
| Any number (all) | 2,473 | 1.01× | 19% | 7.4% | — | — |
| No number (all) | 3,652 | 1.00× | 17% | 5.2% | — | — |

**Same hook, many flops:** among the search results, 17 of 18 "969 years" Methuselah long-forms have under 1K views. So do 15 of 57 "Explained in N Minutes" titles and 4 of 15 apostle-death titles. The pattern gets a video into the race; the topic angle and the thumbnail decide whether it wins. Where a channel's hit came from a fresh angle on a crowded topic ("From 969 to 70?" rather than "Methuselah lived 969 years"), it broke out.

---

## 4. Ten long-form ideas for The Bible, Lived

All titles are original. They follow the winning patterns above and never copy a title. Each one contains a number, is at most 60 characters, and is true as worded. Scripture is in the WEB, checked with `tools/scripture.py` at the script stage. Our usual rules apply: animated clips in the first 10 s, Kokoro narration, captions, the chime cap, and no fear-bait.

The **format** column says whether it fits our $0 formats (data race, 3D pillars, Kokoro narration over existing art, i.e. the library, the race001 portrait set or public-domain paintings) or needs paid pictures.

| # | Proposed title (chars) | Angle (one line) | Why it should work (evidence) | Format / cost |
|---|---|---|---|---|
| 1 | **The Bible Names Only 2 Men Who Never Died** (41) | Enoch (Gen 5:24; Heb 11:5) and Elijah (2 Kgs 2:11). Then why the popular "third man" claims (Moses, Melchizedek, John) don't hold up (Deut 34:5; Heb 7:3 read in context; John 21:23). It ends on 1 Thess 4:17 | "The 3 Men … Who Never Died": **1,830×** (1.06M, Bible Oasis) and **821×** (~2.3M, Untold Bible Stories). A fixed-set title with a correction twist | **$0.** Kokoro over the race001 portraits (Enoch, Elijah, Moses) plus library sky and whirlwind shots, and code-drawn scripture cards |
| 2 | **969 Years to 70: Why Human Lifespans Fell in the Bible** (54) | Chart the stated ages from Adam to David (Gen 5, 11; Ps 90:10). Look at the drop after the Flood, and give the main readings of Gen 6:3 fairly | "969 Years to 70?" got **409×** (214K on a 683-sub channel). "900 to 80" got **57×** (204K). Our own Short "164,000 years" kept 53% of viewers, our best stay rate | **$0.** 3D pillars or race (the p000 lifespan data already exists), with race001 portraits for every patriarch |
| 3 | **12 Names of God in Hebrew and What Each One Means** (49) | Elohim, YHWH, El Shaddai, Adonai, YHWH Yireh, YHWH Shalom and others. Each one shown at the verse where it first appears | "Every Name of God in the OT, In Order": **719×** (113K, 2 months old, tiny channel). "Names of the 12 Tribes in Hebrew": **155×**. A fixed set paired with a promise to decode them | **$0.** Code-drawn Hebrew lettering (the kinetic scripture cards) plus library art and Kokoro |
| 4 | **Every King of Israel and Judah in 15 Minutes** (44) | Every king (about 41, depending on how rival kings are counted) plus Queen Athaliah, in order. Reign length as pillar height, plus the Bible's one-line verdict on each ("did evil / did right") | "Every JUDGE of Israel … in 13 Minutes": **21×**. "All Bible Kings Explained in 11 Minutes": **47×**. "Every Prophet … in 13 Minutes": **149×** | **$0** with name plates (portraits exist for Saul, David, Solomon, Hezekiah). Optional: about 36 new portraits for ~$3 (needs the owner's OK) |
| 5 | **The 12 Tribes of Israel Ranked by Size (Numbers 1 & 26)** (55) | Two censuses 38 years apart, shown as a race: Simeon drops from 59,300 to 22,200, Manasseh rises. What happened in between (Num 25), and where Levi and Joseph fit | "12 Tribes … Names in Hebrew": **155×**. "What Each of the 12 Tribes Is Known For": **17×**. Data races are the owner's chosen format (race idea B3) | **$0.** A long-form data race with tribe emblems and a map, all code-drawn |
| 6 | **How the 12 Apostles Died: What the Bible Actually Says** (54) | Scripture records only 2 deaths: James (Acts 12:2) and Judas. Peter is foretold in John 21:18–19. Everything else is labelled as tradition, with its source and how reliable it is | One of the strongest proven topics: Origins Explained **64×** (5.8M), See The Bible **115×** (1.6M), Schowlar **1,480×**, Bible & More **187×**. The "what the Bible actually says" twist sets it apart from the copies | **Mostly $0** (portrait of Peter; public-domain paintings of the apostles). Or about $1 for 10 new portraits in our style |
| 7 | **Every Kind of Angel in the Bible in 12 Minutes** (46) | Cherubim, seraphim, the living creatures, archangel, "the angel of the LORD", and the only two of God's angels named in the 66 books (Michael, Gabriel; Raphael appears in Tobit). What the Bible describes, against what art invented | "Every Angel … Drawn and Explained": 6.4M. "9 Types of Angels": **159×** (1.5M). "Every Angelic Rank in 14 Minutes": **25×** (1.8M). "Seven Archangels": **69×** | **$0** using public-domain engravings (e.g. Doré) and code-drawn diagrams (wings and faces from Isa 6 and Ezek 1). Better with about 8 paid pictures (~$0.65) |
| 8 | **The Whole Bible in 20 Minutes: 66 Books, 1 Story** (48) | The owner's beginner "start here" special (`docs/special-the-bible-in-20-minutes.md`). Retitled to the proven "in N Minutes" pattern with a second number | "The Bible in 10 Minutes": **91×** (2.1M). "Biblical timeline EXPLAINED in 10 minutes": **164×**. "Life of Jesus in 10 Minutes": **292×**. "Overview of the Entire Bible in 17 Minutes": 1.2M | **Mostly $0:** library clips and race001 portraits plus a code-drawn timeline. The plan doc lists optional paid shots |
| 9 | **400 Years of Silence: What Happened Before Jesus** (48) | From Malachi to John the Baptist: Persia, Alexander, the Maccabees (Hanukkah), Rome. How it sets the scene in the Gospels (Gal 4:4). A timely Hanukkah/Christmas tie-in | "The 400 Years of Silence…": **15×** (151K, 4 months old). "Intertestamental Period: 4 Ways…": **133×**. Low competition in explainer form | **$0.** Code-drawn map and timeline with empire colors, plus public-domain coins and paintings |
| 10 | **5 Things the Bible Actually Says About Heaven** (45) | A new heaven and earth (Rev 21:1), God living with his people (21:3), no more tears (21:4), raised bodies (1 Cor 15:42–44), serving and reigning (Rev 22:3–5). Plus 2 popular ideas the text doesn't teach | "6 Things We Will Do in HEAVEN!": **37×** (1.5M). "5 Things We WON'T Do in Heaven": 24× (1M). "6 Things the Bible Says Happen the Moment You Die": **83×** (1M, 1 month old) | **$0.** Kokoro over library light, sunrise and lake shots, plus scripture cards. Comforting, not fear-based |

**Top 5 to try first** (strongest evidence × lowest cost × fits what we already make): **#1 (2 men who never died), #2 (969 to 70), #6 (12 apostles), #3 (names of God), #5 (12 tribes race)**. Each can feed at least 2 Shorts (our rule): for example "Enoch simply wasn't there anymore", "Simeon lost 37,100 men", "Only 2 apostle deaths are in the Bible".

**Thumbnail note:** every winner above relies on its thumbnail, and custom thumbnails are still blocked by phone verification (12-13 doc). Fix that before investing in any of these.

---

## 5. Sources

- YouTube search results and channel Videos tabs, read with `yt-dlp --flat-playlist` (metadata only, nothing downloaded), 2026-12-14. Video links are in §3.
- Public channel pages on youtube.com (subscriber counts in the header), 2026-12-14.
- Previous studies in this repo: `docs/research/signs-longform-2026-12-13.md` §3, `channel-playbook-2026-12-10.md`, `viewed-vs-swiped-2026-12-13.md`, `data-race-ideas.md`.
- OverseerOS, "Numbers in YouTube titles" study (6,878 million-view titles; median within-channel ratio 1.037×): https://www.overseeros.com/blog/numbers-in-youtube-titles-study
- vidIQ Research, "YouTube title formulas" (July 2026; "X days/hours/years" ≈1.5×, question-ending titles 0.82×): https://vidiq.com/research/youtube-title-formulas-study/
- TunePocket, analysis of 50K trending titles (about 28% contain numbers): https://www.tunepocket.com/best-youtube-video-title-recipe/
- Scripture references: World English Bible (public domain). Census figures: Numbers 1:20–46 and 26:5–51.
