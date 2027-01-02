# Viral Shorts scan #2: recent 1M+ Shorts in our niche (2026-12-14)

**Purpose:** find which real Bible and church-history events have proven Shorts demand right now. We take **ideas only**, never another channel's script, title, thumbnail, footage or branding. Titles below are recorded for pattern study only.

**Cost:** $0. No vidIQ credits.

Follows `viral-shorts-scan-2026-12-09.md` and applies its review notes:
- record upload age;
- look for recent breakouts from small channels;
- lifetime views are a topic bank, not a forecast;
- no opening lines are inferred from titles;
- same exact event vs broad theme is kept apart.

## 1. Method and limits
- **Sources (2026-12-14, all free, metadata only, nothing downloaded):**
  1. YouTube search through `yt-dlp --flat-playlist` (exact view counts). Some searches used YouTube's "upload date: this month" filter, sorted by views. The rest were plain searches (`ytsearch60`) across 12 niche queries: Bible, Jesus story, biblical history, church history, archaeology, Old Testament, Christmas, Elijah, giants, Bible mystery, early church.
  2. Public RSS feeds, which give the exact publish time and exact views for a channel's latest 15 uploads. These come from `tools/channel_tracker.py` (29 channels, 19:25 UTC) and from a one-off RSS read of the 7 breakout channels found by search.
- **Upload age:**
  - Exact where the video is in the RSS window.
  - Otherwise "≤ ~1 month (YouTube 'this month' filter)": the filter says it is recent, and RSS says it is older than the channel's latest 15 uploads.
  - Unknown for plain-search results.
- **Limits:**
  - The search endpoint was throttled. About half of the filtered searches returned nothing, so coverage is partial.
  - Channel Shorts tabs no longer return view counts to `yt-dlp`, so the per-channel crawl of scan #1 could not be repeated.
  - No watch pages were opened (bot wall), so there are no transcripts, descriptions or spoken first lines.
  - TikTok was not scanned (no free source without login).
- **Thresholds:** "1M+" means YouTube itself showed at least 1,000,000 views. Shorts of 3 min or less only.
- **Left out:**
  - kids' songs and family-creator skits;
  - official film clips (the JESUS Film, Church of Jesus Christ Bible videos), which are not Shorts-native;
  - devotional Shorts with no event ("Worst day ever? Or the day He kept you", 1.86M);
  - a Short whose event can't be identified from its title ("If You Were God, Would You Let Him Say No?", 1260 Days, 1.21M in 7 days; a small-channel breakout, topic unknown).

## 2. Recent 1M+ niche Shorts (≤ ~2 months old)
| # | Channel (subs) | Title (pattern study only) | Views (source, read 2026-12-14) | Upload age | Real event | Reference |
|---|---|---|---|---|---|---|
| 1 | Lumiverb | Why Did God Wipe Out the Giants? | 4,743,333 (RSS) | 36 d | Giants in the text | Gen 6:4; Num 13:33; Deut 2:10–11 |
| 2 | Quiet With God (n/k) | Adam and Eve's Other Children (the part everybody skims) | 4,371,599 (search) | ≤ ~1 month | Adam had "other sons and daughters" | Gen 5:4; Gen 4:17 |
| 3 | Verse And Vibes (25.1K) | Elisha heals Naaman | 4,240,865 (RSS) | 51 d | Naaman healed in the Jordan | 2 Kings 5:1–14 |
| 4 | Animated Bible Stories | Moses and the Burning Bush: The Staff Becomes a Serpent \| Exodus 4:2-4 | 4,012,872 (RSS) | **15 d** (+369K/day) | Staff becomes a serpent | Ex 4:2–4 |
| 5 | BELIEFCLIPS (88.9K) | if Adam lived 930 years, then why do we only live to 80? | 3,339,800 (search) | ≤ ~1 month | Lifespans fall after the flood | Gen 5:5; 6:3; Ps 90:10 |
| 6 | Lumiverb | Why Was a Dragon Waiting at Jesus' Birth? | 2,786,731 (RSS) | 30 d | Woman, child and dragon | Rev 12:1–5 |
| 7 | Rest by Grace (4.5K) | They Tried to Throw Jesus Off a Cliff… | 2,111,912 (RSS) | 43 d | Nazareth cliff | Luke 4:28–30 |
| 8 | BELIEFCLIPS | if the Bible is true, then how did all the animals fit on Noah's ark? | 1,720,714 (search) | ≤ ~1 month | Ark size and animals | Gen 6:14–20; 7:2–3 |
| 9 | Lumiverb | Where Did Jesus Go After the Cross? | 1,641,483 (RSS) | 55 d | Proclamation to the spirits | 1 Pet 3:18–20 |
| 10 | ThinkBitz (n/k) | The number 3 is written all over Jesus' story | 1,475,334 (RSS) | **12 d** | Recurring "three"s (third day, three denials, etc.) | e.g. Matt 16:21; 26:34; Mark 15:25 (pattern claim; interpretive) |
| 11 | Chris and Jasmin (1.59M; family creator, adjacent) | Jonah was inside the biggest fish for 3 days | 1,404,593 (RSS) | **4 d** | Jonah and the great fish | Jonah 1:17; Matt 12:40 |
| 12 | Why Would God (n/k) | Can God Erase Your Name From the Book of Life? | 1,368,251 (search) | ≤ ~1 month | Book of Life texts | Ex 32:32–33; Ps 69:28; Rev 3:5 (doctrinal, debated) |
| 13 | Afterhour Theory (n/k; mystery/history) | Codex Gigas: Did the Devil Write This Bible? | 1,333,132 (search) | ≤ ~1 month | Codex Gigas, a real 13th-century manuscript in the National Library of Sweden; the "devil" story is a legend | Church history; verify with the library's own page |
| 14 | BELIEFCLIPS | If Jesus is God... why did He cry "My God, why have You forsaken Me?" | 1,258,862 (search) | ≤ ~1 month | Cry from the cross quoting Ps 22 | Mark 15:34; Ps 22:1 |
| 15 | BELIEFCLIPS | If Jonah was swallowed by a whale... how did he survive 3 days? | 1,004,673 (search) | ≤ ~1 month | Jonah and the great fish | Jonah 1:17; 2:1–10 |

**Rising, below 1M (watch list; RSS, exact):**
- "A Raven Brought Him Bread" (Animated Bible Stories): 372K in **2 d**, 1 Kings 17:4–6.
- BELIEFCLIPS on Noah's flood and Everest: 465K in 6 d, Gen 7:19–20.
- Lumiverb, "What Stopped God's Answer for 21 Days?": 361K in 19 d, Dan 10:12–13.
- Lumiverb, Michael and the devil over Moses' body: 333K in 11 d, Jude 9.
- BELIEFCLIPS, the Ark of the Covenant disappearing: 316K in 7 d. The text is silent on its fate; the history is uncertain.

**Small-channel breakouts:**
- Rest by Grace (4.5K subscribers): 2.1M.
- Verse And Vibes (25.1K): 4.2M.
- 1260 Days (6.2K): 1.21M in 7 days, topic unclear, so excluded from the table.
- Animated Bible Stories (15.7K subscribers at scan #1): 4.0M in 15 days.

Subscriber size is still not a barrier.

### Same exact event on 2+ channels this month vs broad themes
- **Same exact event:**
  - **Jonah in the great fish for three days** (Jonah 1:17). Chris and Jasmin had 1.40M in 4 d and BELIEFCLIPS 1.00M. Scan #1 also had a 1.7M Jonah Short, so that is 3 Shorts on 2+ channels.
  - **Adam's long life vs ours** (Gen 5:5). BELIEFCLIPS had 3.34M; this may be one of scan #1's BELIEFCLIPS Adam Shorts, which can't be confirmed without the IDs.
- **Broad themes only (different passages):**
  - Adam's world (Gen 4:17 / 5:4 vs 5:5).
  - Noah (ark capacity vs flood height).
  - Angels and the spirit realm (Rev 12, Dan 10, Jude 9, 1 Pet 3).

## 3. Running top 10 (scan #1 + scan #2)
Ranking: themes with 1M+ Shorts on the most channels first, then combined views. Lifetime views measure past demand, not a forecast.

| Rank | Topic | Change since 12-09 | Our coverage |
|---|---|---|---|
| 1 | Moses and the Exodus signs | still rising (4.0M at 15 d) | v010 Moses' excuses (Jan 4); the staff/serpent itself not covered |
| 2 | Adam's world (other children, lifespan) | +2 recent 1M+ Shorts | p000 lifespans (Dec 15) covers the lifespan angle |
| 3 | Giants | 4.74M, still +88K/day | owner decision pending (playbook #12) |
| 4 | Crucifixion scenes | +1 (cry from the cross) | none |
| 5 | Angels / spirit realm | + risers (Jude 9, Dan 10) | a002 Rev 12 (Dec 21) |
| 6 | David and Goliath | — | v007 (posted), p001 |
| 7 | Healing lepers | — | v008 (Dec 15), v014 Naaman (Dec 28) |
| 8 | **Jonah** (new to the top 10) | 2 channels this month | **none: top pick** |
| 9 | **Noah's ark** (new to the top 10) | 1.72M + risers | **none** |
| 10 | Nazareth cliff / who Jesus claimed to be | — | none |

Dropped out: Legion (single channel, no new evidence) and Revelation 666 (eschatology, avoided early).

## 4. Already covered: skip
- Everything in scan #1 §4.
- Also now made: David's brother (v007), the leper touched (v008), the twelve scouts (v009, v016), Moses' excuses (v010), the wise men (v011, v018), Elijah (v012, v017), Naaman (v014), the ax head (v013), the shepherds (v015), Rev 12 (a002), lifespans/sizes/reigns (pillars), Enoch/Elijah/Moses "never died" (ep006).
- Races 001–007.

## 5. Our own angles for the new top topics
Explicit text and interpretation are kept apart. These are drafts for the owner's pick, not approved scripts. Check every quote against the WEB before scripting.

### A. Jonah: three days inside the fish (Jonah 1:17–2:10; Matt 12:40)
- **Explicit text:** "The LORD prepared a huge fish to swallow up Jonah, and Jonah was in the belly of the fish three days and three nights" (1:17). Jonah prays from inside (2:1). The fish vomits him onto dry land (2:10). Jesus cites it as "the sign of Jonah" (Matt 12:39–40).
- **Not in the text:** the species (the Hebrew says "great fish", not "whale"), and any survival mechanism.
- **Our angle:** the part people skip. Jonah's prayer from inside the fish is a psalm, written in the past tense, as if he has already been rescued (2:2–9).
- **Hook (ours):** "Jonah prayed a thank-you prayer… from inside the fish."
- **Format:** story Short. Could reuse a sea/storm clip.

### B. Noah's ark by the numbers (Gen 6:14–16; 7:2–3)
- **Explicit text:**
  - The ark is 300 × 50 × 30 cubits, with three decks (6:15–16).
  - Seven pairs of every clean animal, two of every unclean one (7:2–3).
  - The flood rose 15 cubits above the mountains (7:20).
- **Interpretation:** cubit lengths vary, so give a range. Leave capacity claims out, because they are disputed.
- **Our angle:** a $0 pillar-style scale Short, "The ark vs things you know" (a football field, a jumbo jet), drawn in code.
- **Hook (ours):** "Noah's ark was longer than a football field."
- **Check:** 300 cubits ≈ 450 ft at 18 in, longer than a 360 ft field incl. end zones.

### C. Codex Gigas (church history)
- **Documented fact:** a 13th-century Bohemian manuscript, among the largest medieval manuscripts, with a full-page devil illustration. It has been held in Stockholm since the Thirty Years' War. Verify each fact with the National Library of Sweden's page before scripting.
- **Legend, label it as legend:** a monk wrote it in one night with the devil's help.
- **Our angle:** "The 'devil's Bible' is real; the story about it isn't. Here's what's actually inside" (it contains the Vulgate Bible and other texts; verify).
- **Images:** public-domain scans of the manuscript, if the library's licence allows.
- **Note:** this is our first church-history test; the cost could be $0 with public-domain images.

### D. "Three" in the Gospels: a race, not a claim
- **Explicit text:** a countable word, not a symbolic claim. Count "third day" and "three days" across the Gospels (WEB).
- **Our angle:** a $0 race, "How often does 'the third day' appear?", with the method on screen.
- **Note:** this avoids the interpretive "3 is written all over" framing. Added to `data-race-ideas.md` as N13.

### E. The cry from the cross (Mark 15:34; Ps 22:1)
- **Explicit text:** Jesus cries the first line of Psalm 22 in Aramaic. Bystanders think he is calling Elijah (15:35).
- **Interpretation:** that he meant the whole psalm, which ends in vindication (22:24), is a common reading. Label it as a reading.
- **Our angle:** "The bystanders misheard him" (15:35–36), as a Verse-in-Context Short.
- **Hook (ours):** "At the cross, people thought Jesus was calling Elijah."

**Not proposed:** the Book of Life Short (debated doctrine; editorial framework says avoid early) and giants (still waiting on the owner's decision).
