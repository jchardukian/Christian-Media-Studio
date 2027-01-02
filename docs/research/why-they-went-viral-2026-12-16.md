# Why they went viral: openings and structure of small-channel Bible Shorts (2026-12-16)

**Question:** what exactly do the 500K–5.8M-view Bible Shorts from small channels do in their first seconds and in their structure, and what do we do differently?

**Builds on:** `virality-deep-dive-2026-12-16.md` (outlier table §1, patterns §2). That doc inferred openings from titles and covers only. This one tries to close that gap.

**Cost:** $0. No vidIQ credits. No video or audio downloaded.

---

## 0. What we could and could not get (read this first)

**Captions: blocked for every video.** Nothing was worked around.
- `yt-dlp --skip-download --write-auto-subs --write-subs --sub-langs en` on row 1 (Quiet With God): "Sign in to confirm you're not a bot" (player API HTTP 403). Stopped there.
- `youtube-transcript-api` (pip, public library), one attempt per video on 14 videos: the first 6 returned HTTP 403 (`YouTubeRequestFailed`), the next 8 `IpBlocked` ("your IP has been blocked by YouTube"). Stopped; no retries, cookies, proxies or other clients.
- Videos attempted: `uS4sGmSg_Ew`, `EbR2CGBvKtk`, `_MRw-1v3PrU`, `sO1cSuf6_T8`, `OH0v_dKrafs`, `x6sy6wTd-MM`, `CY--om4nph8`, `Y0P73TTuAvI`, `v2mb385fN4A`, `wJBNU3jgOSc`, `Rl4tJ3sqYKs`, `OJpoFEe-ago`, `fBOpWekNrFM`, `5lc0JYHnNrU`.

**So these fields are NOT available for any video:** exact spoken first sentence, first 5 s of words, words per second, time to the core claim in seconds, cuts/beats from caption timing. They are marked "blocked" below, not guessed.

**What we did get (new, not in earlier scans):** the public Shorts page (`youtube.com/shorts/<id>`, no login) still serves its **description panel** even though the player is `LOGIN_REQUIRED`. For 21 videos it gave the **exact upload date, exact views, likes, comment count and the full creator description**. Saved (descriptions cut to 600 chars): `data/research/shorts-page-metadata-2026-12-16.json`.
- **Why descriptions help:** on 9 of the 14 core videos the description is a prose summary of the narration (same order, same hook line). One (ON365) has **creator chapters with timestamps**, the only real timing data we have.
- **How to read the evidence column:** **[C]** = creator chapters (timed), **[D]** = description (a strong proxy for the narration's order and first line, but not the spoken words), **[T]** = title/cover only (as in the 12-16 doc), **[M]** = page metadata.
- Duration is not on the blocked page; lengths are from the 12-16 search JSON, the 12-09 scan, or the creator's own words.

**What neither captions nor descriptions show:** visuals, edit pace, music, voice, on-screen text, and the hits' stayed-to-watch % (that is private to each channel). Every structural claim below is about the script shape, not the edit.

**Sample:** 14 core English videos (rows 1–8, 14, 15 of the 12-16 table, 2 BELIEFCLIPS, 2 Lumiverb) plus 7 supplementary (metadata only). This is a survivorship sample: we see the hits, not the many Shorts built the same way that flopped.

---

## 1. Per-video breakdown

Likes % = likes / views. Comments/1K = comments per 1,000 views. Both read 2026-12-16 ~17:00 UTC [M]. Quotes are short and only for analysis; nothing here is for reuse.

| # | Channel (subs) · ID | Title (theirs) | Length · published · views | Likes % · comments/1K | Opening (best evidence) | Structure (from description) | Answer held to | "You" | Ending | Title vs first line | Captions |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | Quiet With God (32.8K) · `uS4sGmSg_Ew` | Adam and Eve's Other Children (the part everybody skims) | 180 s · Nov 26 · 5,843,019 (~290K/day) | 0.48 · 0.05 | [D] "If Adam and Eve were the first two people, where did everybody else come from?" then Cain's fear, "Is it a plot hole?" | Question → apparent contradiction (Cain fears others, marries, builds a city) → Gen 5:4 answer → Lev 18 objection handled → Acts 17:26 → seed promise → Jesus | Back half (answer list starts with Gen 5:4; ends on Luke 3:38/Jesus) | Ending only: "came looking for **you**. Not to kill you. To save you." | Gospel turn to the viewer; no CTA | Same promise | Blocked |
| B | Animated Bible Stories (19.4K) · `EbR2CGBvKtk` | Moses and the Burning Bush: The Staff Becomes a Serpent \| Exodus 4:2-4 | 16 s · Nov 29 · 4,547,708 | 1.12 · 0.03 | [D] "What is in your hand?" (God's question, Ex 4:2) | One moment: question → staff thrown → serpent → caught by the tail → staff again | n/a (one moment) | Yes, in the question | Lesson line in description ("ordinary things"); loopable length | Scene label vs question | Blocked |
| C | Rest by Grace (4.49K) · `_MRw-1v3PrU` | They Tried to Throw Jesus Off a Cliff… But He Walked Through Them | n/k · Nov 1 · 2,112,023 | 0.85 · 0.08 | [D] "His own hometown turned against Him." | Rejection → mob drives Him to the cliff edge → "one unforgettable moment" → walks through | Last beat (the escape) | No | Escape moment; no CTA | Title tells the whole arc ("…But") | Blocked |
| D | HILA Stories (4.27K) · `sO1cSuf6_T8` | Worst day ever? Or the day He kept you | 25 s · Dec 6 · 2,156,295 | 0.88 · 0.04 | [D] rapid list of mishaps: dropped keys, coffee, a car that won't start | List of 4 frustrations → question → reframe (Ps 121:3) | Last line | Yes (title "kept **you**") | Reframe + "send this to someone" | Description line = title | Blocked |
| E | ThinkBitz (10.9K) · `OH0v_dKrafs` | The number 3 is written all over Jesus' story | 91 s · Dec 2 · 1,550,620 | 7.22 · 1.42 | [D] "33 years old. 3 in the afternoon. 3 crosses." Cover: "WHY IS THE NUMBER 3 EVERYWHERE?" | Rapid list of threes (rhythm) → Trinity → affirmation | List builds to the end; no single answer [interp. pattern] | Ending: "Say it with me" | Spoken affirmation + share CTA | Description line = title promise | Blocked |
| F | 1260 Days (~6.2K) · `x6sy6wTd-MM` | If You Were God, Would You Let Him Say No? | ~87 s (creator: "the whole gospel in 87 seconds") · Dec 7 · 1,327,993 | 6.33 · 2.18 | [T] Second-person dilemma | [D] only "Love needs a choice" | n/k | Yes (title) | n/k | n/k | Blocked |
| G | Pocket Bible Stories (7.69K) · `CY--om4nph8` | Only Two Men in Scripture Never Died | 79 s · Nov 29 · 953,169 | 1.99 · 0.34 | [D] "In Genesis 5, every name ends the same way: 'and he died.' Until one man breaks the pattern." | Refrain (pattern) → pattern break (Enoch) → Heb 11:5 → (Elijah, 2 Ki 2:11) | Enoch reveal after the refrain; Elijah later | No | Verse; "Read it yourself" refs | Line 1 sets up the title claim | Blocked |
| H | ON365 in Christ (6.55K) · `Y0P73TTuAvI` | Why Do Christians Eat Pork? \| Leviticus 11 & Acts 10 | 123 s · Nov 26 · 942,960 | 2.86 · 1.48 | **[C] 0:00 "The Bible forbids pork, so why do Christians eat it?"**; [D] "The answer has two parts, and the second one came down from heaven." | **[C] 10 chapters:** question 0:00 → Law 0:09 → "Be holy" 0:19 → Mark 7 0:27 → Peter's rooftop 0:42 → "Rise, kill and eat" 0:52 → "What God has cleansed" **0:59** → Cornelius 1:10 → Acts 11:18 1:26 → 1 Tim 4:4 1:36 | Main answer at **0:59 of 2:03 (48%)**; final word at 1:36 (78%) | No | "It is not food… It is the heart." | Chapter 0:00 = title | Blocked |
| I | Sir Aigbo Biblical TV (950) · `v2mb385fN4A` | DAVID vs GOLIATH — Why David Picked Up Five Stones (Not Just One) | 180 s · Dec 9 · 511,301 | hidden · 0.04 | [D] "What happens when a young shepherd faces a terrifying giant…?" | 40 days of taunts → David arrives → sling and five stones → victory → "The battle belongs to the LORD" | The five-stones answer is not in the description (held, or never given) | Description ending | Like/share/subscribe (description) | Question in both | Blocked |
| J | NASmedia (4.36K) · `wJBNU3jgOSc` | Daniel Chapter 3: THEY REFUSED TO BOW … Fiery Furnace | 179 s · Dec 4 · 490,835 | 2.04 · 0.98 | [D] the king's command and the threat of the furnace | Command + threat → refusal → "even if He did not" → furnace 7× hotter → **"FOUR men"** reveal → unharmed | Fourth man near the end | Ending question | "Would **you** maintain your faith…?" + subscribe (description) | Same story | Blocked |
| K | BELIEFCLIPS (90.6K) · `Rl4tJ3sqYKs` | If Jesus is God… why did He cry "My God, why have You forsaken Me?" | 178 s · Nov 17 · 1,317,303 | 6.07 · 1.44 | [T] "If X… why Y?" apparent contradiction | No description | n/k (title implies late) | No | n/k | n/k | Blocked |
| L | BELIEFCLIPS · `OJpoFEe-ago` | If Jonah was swallowed by a whale… how did he survive 3 days? | 173 s · Nov 15 · 1,026,225 | 7.21 · 1.36 | [T] "If X… how Y?" | No description | n/k | No | n/k | n/k | Blocked |
| M | Lumiverb (84K+) · `fBOpWekNrFM` | Why Did God Wipe Out the Giants? | 115 s (12-09 scan) · Nov 7 · 4,939,469 | 5.39 · **8.10** | [D] "The man beside you might not have been a man." | Hidden threat → archangels sent → giants' war → Michael vs the giant → "By the command of God, it ends." | Climax line at the end | **Yes, opening line** and ending | "Whatever has made war on **your** life… it ends. If you believe that, type Amen." | **Different**: the line is a creepier hook than the title | Blocked |
| N | Lumiverb · `5lc0JYHnNrU` | Why Was a Dragon Waiting at Jesus' Birth? | n/k · Nov 13 · 2,852,635 | 4.31 · **7.71** | [D] "A seven-headed dragon waited for a baby to be born so it could eat Him." | Threat → jaws snap on nothing → war in heaven → Michael's "Who is like God?" → dragon thrown down → "Its name is Satan." | **Name reveal is the last line** | Ending | "If you believe it in your heart, type Amen." | Same promise | Blocked |

**Supplementary (page metadata only, not counted in §2):**

| Channel · ID | Title | Views · published | Likes % · comments/1K | Opening/ending from description |
|---|---|---|---|---|
| Lumiverb · `up4H3tU_jRI` | Where Did Jesus Go After the Cross? | 1,741,933 · Oct 19 | 6.43 · **13.78** | Opens on a reversal ("did not go up… He went down"); ends "type Amen" |
| BELIEFCLIPS · `g_bCodCfARI` | If 666 is the mark of the beast… whose name is it? | 731,171 · Nov 19 | 4.38 · 0.93 | No description |
| BELIEFCLIPS · `ohJtX4pbibo` | If Noah's Flood Covered Everest… Where Did all the Water Go? | 495,445 · Dec 7 | 3.43 · 1.61 | No description |
| Why Would God · `Ao0cnQDK820` | Is It a Sin to Say "Jesus Christ!" When You're Mad? | 601,856 · Nov 16 | 1.66 · 0.30 | "You said it this week" (2nd person in line 2); labels where Christians read it differently; ends "Send this to…" + "Follow for a new question about God every day" (series cue) |
| Ten Second Truth · `dTmDCQyfwcY` | Why You WON'T Stay in Heaven Forever | 407,089 · Dec 12 (21 s) | 2.04 · 3.44 | "Most Christians picture heaven as the final stop." (common belief → correction, Rev 21:1–3) |
| Off The Kirb · `5nTrKe8dKTc` | The most *MIND-BLOWING* Christmas Nativity fact I've ever learned | 756,475 · Nov 29 | 3.44 · 1.01 | First-person authority: "heard it hundreds of times, but I've never seen this…" |
| Curious Origins · `M1L7jX9YNkI` | Satan Was BLUE?! | 562,425 · Nov 14 | 2.13 · 0.82 | No description |

**Two kinds of hit in the numbers [M]:**
- **Reach-led:** A, B, C, D have 4–5.8M views with likes under 1.2% and almost no comments (≤0.08/1K). Their reach can't come from engagement, so it most likely comes from people watching to the end or looping (16 s, 25 s; A is 180 s of classical paintings). This is an inference: we can't see their retention.
- **Engagement-led:** Lumiverb, BELIEFCLIPS, ThinkBitz, 1260 Days have 4–7% likes. Lumiverb's "type Amen" ending gives **7.7–13.8 comments per 1K views**, about 100× the reach-led group. That is 3 videos from **one channel**.
- **Ours for scale:** leper 20% likes, Debt 7%, lifespans 5% (analytics.md). **Our engagement already matches or beats the hits. Our gap is earlier: the swipe.**

---

## 2. The common formula, ranked by how many of the 14 use it

Counts use only what the evidence column supports. "Checkable" = videos where a description, chapters or title let us judge.

### Proven (3+ videos)

| Rank | Element | Count | Videos | Evidence strength |
|---|---|---|---|---|
| 1 | **Opens on a question or a broken assumption about a famous text** (a "why/how", "most people think…", "every name ends… until one") | **12 / 14** | A, B, D, E, F, G, H, I, K, L, M, N (not C, J, which open on danger) | T + D; H timed [C] at 0:00 |
| 2 | **Length outside 31–60 s**: ≤25 s for one moment, otherwise 79–180 s | **12 / 12** with known length | B 16, D 25; G 79, F ~87, E 91, M 115, H 123, L 173, K 178, J 179, A 180, I 180 | Search/scan metadata. Matches P5 in the 12-16 doc |
| 3 | **Real stakes early: a threat, a death, a rule or a contradiction** (mob, giant, furnace, dragon, "and he died", "the Bible forbids", "Cain fears he'll be killed") | **11 / 14** | A, B, C, G, H, I, J, K, L, M, N (not D, E, F) | D + T |
| 4 | **The answer or reveal is held to the back half** | **9 / 14**: 4 directly shown, 5 inferred from a why/how title on a 115–180 s Short | Shown: H (main answer at 48%, final at 78% [C]), A, G, N (name reveal is the last line). Inferred: E, I, K, L, M | Only H is timed |
| 5 | **The first line makes the same promise as the title** (often the same words) | **9 / 10 checkable** | A, C, D, E, G, H, I, J, N. Exception: M, whose spoken-style line is creepier than the title | D, C |
| 6 | **The ending turns the story to the viewer or to God** ("came looking for you… to save you"; "whatever has made war on your life"; "the day He kept you") | **8 / 14** in descriptions (+3 supplementary) | A, B, D, E, I, J, M, N | D (the spoken ending may differ) |
| 7 | **An in-video action at the end** (type Amen, say it with me, send this, a question to answer) | **6 / 14** | D, E, J, M, N, I (I and J only in the description) | D. The comment effect is real but comes from one channel (Lumiverb) |
| 8 | **A short ending line, no "go watch something else"** | **0 / 14** send the viewer to another video in the ending | All | D. Contrast: ours end "the full story is in our long video" |
| 9 | **Rhythm or refrain in the opening** (list of threes, list of mishaps, "and he died… and he died") | **3 / 14** | D, E, G | D |
| 10 | **A second open loop said out loud** ("the answer has two parts, and the second one came down from heaven"; "Is it a plot hole? Not if you read Genesis 5") | **3 / 14** | A, H, G ("until one man breaks the pattern") | D, C |

**"You" is less common than expected.** Only **4 / 14** have "you" in the title or first line (B, D, F, M). Most open in the third person on the story and save "you" for the ending (rank 6). So the order matters: story question first, viewer last. Our weakest Short opens "If you lose two hours a night…" (§3).

### One-offs (1–2 videos; don't build on these yet)
- A timestamped chapter list in the description (H). Free, and it may help search, but n = 1.
- A creator's spoken length promise: "the whole gospel in 87 seconds" (F).
- First-person authority: "I've heard it hundreds of times, but…" (Off The Kirb, supplementary). We are faceless; not for us.
- A series cue at the end: "a new question about God every day" (Why Would God, supplementary).
- Labelled dramatization or "where Christians read it differently" in the description (Lumiverb ×3, Why Would God). Two channels; it matches our rule anyway.
- Title that tells the whole arc with "…But" (C).

### What captions would have added (still unknown)
Exact first words and when the core question lands in seconds (except H: 0:00–0:09), speaking speed, cut rate, whether the CTA is spoken, and whether endings loop back to frame 1.

---

## 3. Our openings vs the formula

Our scripts: `episodes/ep001/short.json` (Debt), `episodes/verse/v008.json` (leper), `episodes/race001/short.json`, `episodes/verse/v007.json` (David), `episodes/pillars/p000_v2/publish.md` (lifespans, no narration), `episodes/ep002/short1.json` (worry), `episodes/ep001/short2.json` (forgiveness), plus `episodes/pillars/p004_og/script.json` (Og, not yet posted). Stayed to watch: Studio, 28 days, 2026-12-16 (channel 43.2%). Pace = script words / video length (our scripts only; theirs is blocked).

| Short (stayed %) | Length · words/s | First sentence (ours) | 1 Question / broken assumption | 3 Stakes in first 5 s | 4 Answer held to back half | 6 Viewer turn at end | Last line |
|---|---|---|---|---|---|---|---|
| **Debt (53.4%)** | 59 s · 2.4 | "Jesus told a story about a debt that would take a hundred and sixty-four thousand years to repay." | Implied ("how is that possible?") | Yes: an unpayable debt | **Partly**: the maths resolves by ~0:12; the throat-grab twist comes at mid | Yes ("forgiveness starts with remembering…") | Exit CTA: "The full story is in our long video." |
| **Leper (50.6%)** | 41.3 s · 2.6 | "Jesus could have healed this man with a word. He touched him first." | Yes: a contrast that begs "why?" | Yes: the law's "Unclean!" in beat 2 | **Yes**: the touch verse (Mark 1:41) lands in the last third | Weak ("He didn't keep his distance.") | "Follow for more verses in context." |
| **race001 (48.9%)** | 55 s · 2.0 | "Who's named most in the Bible?" | **Yes, a direct question** | No | **Yes**: the answer is held to 0:34, then a second twist (count "Christ" and Jesus leads) | No | "Follow for more." |
| **David (41.8%)** | 45 s · 2.8 | "David's first giant wasn't Goliath. It was his oldest brother." | Yes, then **answered in sentence 2** | Mild (a brother's insult) | **No: the hook is resolved at ~3 s**; then 3 Scripture cards in a row | Yes ("What has God already carried you through?") | "Follow for more verses in context." |
| **Lifespans (40.8%)** | 25 s · no voice | (none: "969 YEARS" text over a still-looking 3D scene) | No: the number is the answer, with no question | No | The order (to Methuselah) builds, but nothing is asked | No | Visual end |
| **Worry (37.8%)** | 37 s · 2.3 | "If you lose two hours a night to worry, that's more than seven hundred hours a year." | No: a hypothetical about the viewer that many won't share | No Bible stakes in the first 5 s | No: the number is the payoff and comes first | Yes | "What Jesus said next is in our full video." |
| **Forgiveness (35.3%)** | 44 s · 2.3 | "Unforgiveness doesn't usually feel like hatred." | No: an abstract claim | No | No: a list | Yes | "The full story… in our long video." |
| Og (not posted) | 35.8 s · 2.5 | "King Og's bed was about thirteen and a half feet long." | No: the number is given at once | Mild | No: the comparisons stack after the answer | No | "The Bible doesn't give his height. Only his bed." |

**What exactly we do differently**

**In the first 3 seconds:**
1. **We state the answer instead of asking the question** (David, Og, lifespans, worry). The hits open on the question or the broken assumption, and the title says the same thing. Our three best (Debt, leper, race) are the three that leave a "how/why/who" open. **This is the clearest split in our own data**: 49–53% with an open question vs 38–42% without.
2. **No stakes in our data and advice Shorts.** 11 of 14 hits name a threat, death, rule or contradiction at the start. Race, lifespans, Og and worry have none.
3. **Our worst opening is a "you" hypothetical.** The hits mostly keep "you" for the ending.
4. **Our lifespans opening has no spoken words at all.** Every hit with known content opens on a sentence or a question (B's is God's own question).

**In the structure:**
5. **We close the loop too early.** David resolves its hook at ~3 s, Og at once. The hits hold the reveal to the back half (H: main answer at 48%, final word at 78%; N: the name is the last line).
6. **Six of our seven sit in the 36–59 s band**, which none of the 12 hits with known length use. The seventh (lifespans) is 25 s and still held only 40.8%, so **length alone does not fix a weak opening**: the hits' 16–25 s Shorts open on a question or a list (B, D), ours on a silent number.
7. **We end by sending people away** ("in our long video", "Follow for more"). None of the 14 hits end that way. Their last line is a turn to the viewer, and some add an in-video action (a question, "say it with me").
8. **We stack Scripture cards right after the hook** (David: three cards in its first ~25 s; leper: two in beat 2). The hits' descriptions quote Scripture as the proof or the payoff, after the question is set. Inference from descriptions; we can't see their cards.

**Where we already match:** a famous text with a twist (leper, David, Debt), stakes (Debt, leper), viewer turn at the end (Debt, David), a labelled interpretation, and engagement (likes/comments) at or above the hits' rates.

---

## 4. Hook and structure checklist for every new Short

**Target:** 70%+ stayed to watch. **Honest caveats:**
- Nobody outside these channels knows their stayed %. 70% is our goal, not a published threshold.
- Our best so far is 53.4%. These rules come from 14 hits (survivorship), descriptions rather than captions, and 7 of our own Shorts. Treat them as the next test, not a guarantee.
- Rules 1–8 have 3+ supporting videos. Rules 9–14 are our own craft rules or one-offs (marked).

1. **The first spoken words at 0.0 s are the hook.** No kicker, logo, reference card or silent title before them. (Rank 1; our silent lifespans opening was 40.8%.)
2. **The hook is a question or a broken assumption about a famous text**, in at most 12 words, with a concrete noun (a name, number or object) in the first 5 words. Statement hooks are fine only if they open a "how/why" ("Adam was alive when Noah's father was born." → how?). (Rank 1; 12/14.)
3. **The title, the frame-1 text and the first sentence make the same promise**, in the same words where possible. (Rank 5; 9/10.)
4. **Name the stakes in the first 5 s:** a death, a threat, a rule, a contradiction or an impossible number. (Rank 3; 11/14.)
5. **Don't answer the hook in the first 10 s.** The main payoff goes in the last third, and the final reveal (a name, a number, the verse) is the last spoken claim before the ending. (Rank 4; H at 48% and 78%; our David resolved at 3 s and held 41.8%.)
6. **Pick a length band on purpose:** ≤25 s for one moment that can loop, or 75–120 s for question → story → payoff. Don't drift into 31–60 s by default. (Rank 2; suggestive, not proven. Test both ends, as the 12-16 doc §5 rank 3 says.)
7. **No exit CTA as the last line on Shorts.** Not "the full story is in our long video", not "Follow for more" as the final words. Use the related-video link and the pinned comment for routing. (Rank 8; 0/14 hits do it.)
8. **End by turning the story to the viewer in one plain line**, after the reveal ("What has God already carried you through?"). Keep "you" out of the first sentence unless the hook is about something every viewer does. (Rank 6; 8/14. "You" opens only 4/14.)
9. **Quote Scripture as the proof, after the question is set.** At most one card in the first 10 s; never two cards in a row before the payoff. (Inference from descriptions; our David showed three in its first ~25 s.)
10. **Say a second open loop out loud at about the midpoint**, if it is honest: "But that's not the strangest part" only when there is a stranger part. (3 videos: A, G, H; race001's "count Christ" twist was our second loop.)
11. **A new visual beat every 3–5 s, and the first 10 s all motion.** (Our own motion rule; captions can't show their edit pace.)
12. **Pace: 2.3–2.7 words per second, no pause over ~0.7 s in the first 10 s.** (Our own range; theirs is blocked.)
13. **Label interpretation in the narration** whenever we go past the text ("The Bible doesn't say how he died"). Lumiverb and Why Would God do the same in their descriptions.
14. **An in-video ending action must be a real content question** ("Did you know it was over a year?"), not "type Amen if you believe". (Lumiverb's "type Amen" earns 8–14 comments per 1K views, but it's one channel, and our 2026-12-12 rule says no engagement-bait formats.)
15. **Before scheduling, read the first sentence alone to someone who doesn't care about the Bible.** If it is advice, abstract, or already answers itself, rewrite it.

### Example openings in our words for the four test topics

These are suggestions for the agents building p005–p008. Those files were **not touched**. Scripture is checked against the WEB (`data/bible/engwebp_vpl.txt`). Arithmetic is ours.

**1. Noah over a year in the ark** (p005's current first line, "Noah was in the ark for over a year. Not forty days.", gives the answer at once)
- **Open:** "Noah wasn't in the ark for forty days. The rain was the short part. So how long was he inside?"
- **Stakes beat:** GEN 7:24, "The waters flooded the earth one hundred fifty days."
- **Hold, then pay off last:** GEN 7:11 (600th year, second month, seventeenth day) to GEN 8:14 ("In the second month, on the twenty-seventh day of the month, the earth was dry."). Reveal: "**A year and ten days.**" Then GEN 8:16, "Go out of the ship."
- **Label:** "By Genesis' own dates" (how the ancient calendar counted days is debated, so say "about a year and ten days" if asked).
- **Viewer turn:** "Over a year of waiting, inside, for one word from God."

**2. Methuselah died the year of the Flood**
- **Open:** "The oldest man in the Bible died in the year of the Flood. Genesis never says so. It's hiding in the numbers."
- **Stakes:** the world's oldest man and the end of that world in the same year.
- **Hold:** GEN 5:25 (187, Lamech) → GEN 5:28 (182, Noah) → GEN 7:6 (Noah 600 at the Flood). "Add them up…"
- **Reveal last:** "969." Then GEN 5:27, "All the days of Methuselah were nine hundred sixty-nine years, then he died."
- **Label, said out loud:** "The Bible doesn't say how he died, or whether it was before the waters came. Only that the years match."

**3. What was inside the Ark of the Covenant**
- **Open:** "Three things were kept inside the Ark of the Covenant. By King Solomon's day, two of them were gone."
- **Stakes and loop:** "Which two? And where did they go?"
- **Proof mid-way:** HEB 9:4, "a golden pot holding the manna, Aaron's rod that budded, and the tablets of the covenant".
- **Reveal near the end:** 1KI 8:9, "There was nothing in the ark except the two stone tablets…"
- **Label:** "The Bible never says where they went. Every answer you've heard is a guess." (EXO 16:33 and NUM 17:10 say the pot and rod were laid up "before" the LORD/covenant. Mention the in/before question only if time allows; p006 already handles it.)

**4. Adam was alive when Noah's father was born**
- **Open:** "Adam was still alive when Noah's father was born. How is that possible?"
- **Stakes:** "The first man, and the father of the man who saw the end of that world."
- **Hold:** GEN 5:3 (Adam 130 at Seth), then the line counted on screen: Seth → Enosh → Kenan → Mahalalel → Jared → Enoch → Methuselah → Lamech, born in year 874 (our sum of Genesis 5).
- **Reveal last:** GEN 5:5, "All the days that Adam lived were nine hundred thirty years, then he died." "**Fifty-six years** at the same time."
- **Label:** "On the Hebrew numbers, counting from Adam's creation, with no gaps in the list. Scholars debate gaps, and the Greek Septuagint gives different numbers." Don't say they met: the text gives overlapping years, not a meeting.

---

## 5. Sources and files
- Caption attempts and errors: §0 (no files kept; every attempt failed).
- Page metadata for 21 videos (views, date, likes, comments, description ≤600 chars): `data/research/shorts-page-metadata-2026-12-16.json`.
- Video IDs and lengths: `data/research/yt-search-this-month-2026-12-16.json`; `data/research/channel_snapshots.jsonl` (Rest by Grace, 1260 Days, Lumiverb IDs); Lumiverb giants length from `viral-shorts-scan-2026-12-09.md`.
- Our numbers: `docs/analytics.md` (2026-12-16 viewed vs swiped; likes and comments).
- **Next step to close the remaining gap ($0):** the owner can open 3–4 of these Shorts on a phone and note the first 5 s (words, first frame, when the question lands, how it ends). That gives the spoken lines, which no free tool could reach from this environment.
