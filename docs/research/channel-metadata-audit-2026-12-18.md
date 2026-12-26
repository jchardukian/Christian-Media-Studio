# Channel metadata audit: The Bible, Lived (YouTube + TikTok), 2026-12-18

Question from the owner: do descriptions, channel info or other settings need to change so YouTube pushes our videos to the right audience, and could that improve the swipe rate?

## TL;DR
1. **The honest answer:** metadata barely moves Shorts feed reach or swipe rate. The swipe decision is made on the first frame and first second, and YouTube says a Shorts feed test grows or stops based on how viewers react. 1260 Days' whole channel description is the two words "1260 Days", and it still got a 1.38M-view Short this month.
2. **Our channel page is still the old long-form pitch.** The description is only "Wisdom for real-life struggles" (29 characters), there are no channel keywords, no playlists, the TikTok bio says the same thing, and the TikTok display name is the bare handle. None of this matches what is growing the channel (Bible facts, races, Verse in Context). Fixing it is free and helps people who tap through decide to subscribe. That is where metadata pays off.
3. **Settings we send are mostly right.** Every scheduled post checked has Education (27), not made for kids, and the AI label on. Buffer cannot set tags or video language, so Buffer uploads most likely have no video language set. This is low impact, but the owner can check it in about a minute.
4. **One setting could affect the swipe.** Since May 2026, a Short marked "altered or synthetic" that YouTube treats as photorealistic shows the AI label as an overlay on the video itself. YouTube says the label does not change recommendations, but viewers see it before they decide to swipe. The owner should look at one live Short on a phone (step P2). Our races and 3D pillars contain no realistic AI imagery.
5. **Fix scheduled posts:** 13 scheduled YouTube Shorts have no hashtags, and 13 say "Full video on the channel" with no Related video link (Buffer can't set one). The main session can add the hashtags in Buffer; the owner sets Related video in Studio after each one goes live.

Evidence labels: **[OFFICIAL]** = YouTube/TikTok's own pages; **[3RD-PARTY]** = vendors, press, creator studies; **[ESTIMATE]** = my judgment. Who acts: **(a)** the main session, via future publish.md files or Buffer metadata; **(b)** the owner, in YouTube Studio or the TikTok app.

---

## 1. Current state (what I could see, Dec 18 2026)

### YouTube channel (public /about page, fetched once without a bot check)
| Field | Value | Note |
|---|---|---|
| Display name | "The Bible Lived" (no comma) | `og:title`; handle @TheBibleLived |
| Description | "Wisdom for real-life struggles" | 29 characters. The launch-package draft (`docs/launch-package.md` §4) was never pasted in, and it described the long-form story format anyway. |
| Channel keywords | empty (`"keywords":""`) | |
| Country | not shown publicly | Can't tell whether it is set. Owner checks (P4). |
| Tabs | Videos, Shorts, Search | **No Playlists tab, so there are no public playlists.** No channel trailer. |
| Stats | 75 subscribers, 8,485 views, 14 videos | Shown as "Joined Mar 8, 2025", the Google account's creation date |
| Banner text | "Biblical wisdom for real-life struggles" | Also the old pitch (`docs/launch-package.md` §3) |

### TikTok (public profile)
- Display name: `thebiblelived` (the bare handle). Bio: "Biblical Wisdom For Real Life Struggles 🙏". 4 followers, 13 videos.

### Our videos (RSS feed plus Buffer post settings)
- **Titles:** every Short title ends with "#shorts". Pattern: question, number or twist hook, sometimes with a verse reference (e.g. "Why Did Jesus Touch Him Before Healing Him? | Mark 1 #shorts").
- **Descriptions:** the Verse in Context, race and pillar Shorts have strong, keyword-rich first lines, then references, a series line, the AI disclosure and 4–6 hashtags (#Bible + topic + series + #Christian/#Shorts). The ep-derived "adapted" Shorts have a short paragraph with **no hashtags** and say "Full video on the channel".
- **Settings in Buffer:** these are the same on every post checked (YouTube: Elijah v017, Faith/Hope/Love race, Noah 3D, ep003 long-form, two ep Shorts; TikTok: Elijah).
  - YouTube: `categoryId 27` (Education), `madeForKids false`, `isAiGenerated true`, public, notify subscribers on, license youtube.
  - TikTok: `isAiGenerated true`, not branded content. **All correct.**
- **Tags:** Buffer's YouTube fields are type, title, categoryId, privacy, madeForKids, isAiGenerated, license, embeddable and notifySubscribers. There is **no tags field and no language field**. So our videos have **no tags** and **no video language set by us**.
  - YouTube's Upload defaults "apply to all of your web uploads", so they very likely don't apply to Buffer's API uploads. [OFFICIAL wording; the API case is unconfirmed]
  - I could not confirm per-video language or tags from public pages: the watch page returned a Google "unusual traffic" check, so I stopped there. vidIQ's video lookup costs 5 credits and the balance is 0, so I didn't use it.
- **Traffic sources and geography:** not in `docs/analytics.md` or the screenshots. These two screens are what would show whether YouTube is sending us the "wrong audience" (see P1).

---

## 2. What is officially known (2025–2026)

### YouTube
| Question | Answer | Evidence |
|---|---|---|
| Do title, description, hashtags, tags, keywords, category or language decide who sees a Short in the **Shorts feed**? | Mostly no. A Short is shown to a small seed audience and grows or tapers on how they react; "The audience is the algorithm" (Todd Sherman, Shorts lead). Thumbnails are "never seen" in the feed. YouTube publishes no metadata weights for the feed. | [OFFICIAL] Creator Insider 2023, via TechCrunch; see `research_notes/Faith channel success playbook/algorithms.md` §1 |
| **Search and suggested?** | Title and description matter; tags matter little: "Your video's title, thumbnail, and description are more important pieces of metadata for your video's discovery". Tags help mostly with commonly misspelled subjects. | [OFFICIAL] [YouTube Help 146402](https://support.google.com/youtube/answer/146402?hl=en) |
| **Hashtags** | "up to three hashtags that are considered most engaging will appear by your video title"; over 60 means all are ignored; "Over-tagging may result in the removal of your video from your uploads or from search"; "Misleading or unrelated hashtags may result in the removal". No Shorts-specific rule, and no official claim that #shorts helps. Sherman: hashtags are useful, but there is no general rule. | [OFFICIAL] [YouTube Help 6390658](https://support.google.com/youtube/answer/6390658?hl=en); TechCrunch 2023 |
| **Video language** | "used to help YouTube and contributors understand the original language of your video… helps when adding subtitles and captions… It's also used to help viewers find videos in their language." Set it per video under Studio > Content > video > SHOW MORE > Language and captions certification. A wrong default language can also cause bad auto-dubs. | [OFFICIAL] [YouTube Help 6304325](https://support.google.com/youtube/answer/6304325?hl=en); [auto-captions 6373554](https://support.google.com/youtube/answer/6373554?hl=en) |
| Does a wrong or empty language or country **send videos to the wrong audience**? | No official statement says so for the Shorts feed. The audience is learned from who watches. Language mainly affects captions, dubs and "find videos in their language". Country of residence is an account and monetization setting; I found nothing linking it to recommendations. | [OFFICIAL: absence of any such statement] / [ESTIMATE] |
| **AI label** | "Disclosing AI content alone won't limit a video's audience or impact its eligibility to earn money." The May 27 2026 update says a label "does not change how a video is recommended". **On Shorts, the label for photorealistic or meaningfully altered content appears "as an overlay on the video itself"**; animated or unrealistic content gets it only in the expanded description. Realistic content must be disclosed; clearly unrealistic or animated content need not be. | [OFFICIAL] [Help 14328491](https://support.google.com/youtube/answer/14328491?hl=en); [YouTube Blog, May 27 2026](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/) |
| Channel trailer, branding, playlists, series | I found no official statement that they change Shorts feed reach. Official: "Viewers are naturally drawn to channels that have already demonstrated expertise or a clear niche", and new channels need "a critical mass of content". The value is converting channel visitors and keeping them watching, not seed reach. | [OFFICIAL] [Help 16559651](https://support.google.com/youtube/answer/16559651?hl=en); the reach effect is [ESTIMATE] |
| Who sees a new channel's Shorts first? | Sherman calls early views for new creators "exploratory", with a "seed audience". There is no official detail on language or country targeting of the seed. Third-party guides say a brand-new channel is matched by topic and content understanding (what the video shows and says), then by viewer response. | [OFFICIAL] 2023; [3RD-PARTY] fliki.ai |
| Changing metadata later | "Changing a video's title or thumbnail can lead to a shift in its performance… it's advised not to change what is already working well." | [OFFICIAL] Help 16559651 |

### TikTok
| Question | Answer | Evidence |
|---|---|---|
| What feeds For You ranking? | User interactions, then "video information": "captions, sounds, hashtags", then device and account settings (lower weight). Follower count is not a direct factor. | [OFFICIAL] TikTok Newsroom, "How TikTok recommends videos #ForYou"; Transparency Center (in `algorithms.md` §4) |
| Search: on-screen text, spoken words, captions | TikTok is widely reported to transcribe speech and read on-screen text for search. Keyword stuffing in tiny or off-screen text doesn't help and can be flagged. I could not load TikTok's own Search help page (it redirects to an empty page). | [3RD-PARTY] Hootsuite, Buffer, CapCut guides |
| Bio and niche consistency | No official statement that the bio affects ranking. A consistent topic helps the system match viewers who liked earlier posts, but that is inference. | [ESTIMATE] |
| AI label | Labelling is required for realistic AI content. I found no official claim that a correct label reduces For You eligibility. | [OFFICIAL] policy; reach effect unknown |

**Bottom line:** for Shorts and TikTok, the only metadata lever with any official backing is the text and speech the systems use to understand the video's topic, plus search. The feed itself is decided by viewer reaction. Our 43% "stayed to watch" (third-party bands for Shorts that expand: 60–70%+) is the main constraint, and no description fixes it. Still, the channel page and descriptions decide whether a curious viewer subscribes, and subscribing is the monetization bottleneck.

---

## 3. How successful small faith Shorts channels set up metadata (public pages, Dec 18)
| Channel | Subs | Channel description | Keywords | Title pattern | Hashtags |
|---|---|---|---|---|---|
| **1260 Days** | 7.8K | "1260 Days" (that's all) | jesus, "jesus christ", bible, "bible stories", antichrist, … | Provocative question or claim: "If You Were God, Would You Let Him Say No?" (1.38M) | 1–2 topical hashtags in the title (#animation #trinity); #shorts once in 15 |
| **BELIEFCLIPS** | 91.7K | Strong niche promise: "If the Bible is true… then why??? Hard questions about God, the Bible and the mysteries in it, answered straight from scripture… told as a short animated story in under three minutes." Ends with a comment CTA. | none | Long "If X… then why Y?" questions | 2–5 topical hashtags **in the title** (#bible #jesus #noahsark); no #shorts |
| **Thinking Through Theology** | 15.5K | Long mission statement listing the questions it tackles | 24 keyword phrases | Story series with "(Part 2)", "(A What If Story, Part 3)" | Mostly none; occasionally #barabbas |
| **Quiet With God** | 33.8K | Prayer/peace sanctuary text that **no longer matches** its Bible-facts Shorts, which still get 10–45K | none | Curiosity facts, clean title case, no hashtags: "Only 2 Men Never Died. One Is Hidden in Genesis 5." | none |

Read across these channels [ESTIMATE from 4 channels, directional only]:
- The channel description doesn't predict Shorts reach. 1260 Days and Quiet With God prove a weak or mismatched one doesn't block virality.
- **No winner puts "#shorts" in titles** (1 title in 60). Topical hashtags in titles are optional: BELIEFCLIPS uses them, Quiet With God doesn't.
- What they share is the **title and hook type**: a question or hidden-fact claim about a famous Bible topic. That is the same finding as `docs/research/success-playbook-2026-12-18.md`.
- BELIEFCLIPS's description does what ours should: it says exactly what the viewer gets and how long it takes.

---

## 4. Prioritized checklist

### Owner, in YouTube Studio or the TikTok app (b)
| # | Change | Exact path | Impact |
|---|---|---|---|
| **P1** | **Send 2 screenshots** so we can see whether the audience really is "wrong". (1) Traffic sources for Shorts. (2) Top geographies and age. | Studio app: Analytics > Content > Shorts > "How viewers find your Shorts". Then Analytics > Audience > scroll to "Top geographies" and "Age and gender". Choose "Last 28 days". | Diagnostic. If Shorts feed is above ~90% and the US, UK, CA, AU and PH lead, the audience is fine and the fix is the hook. If a non-English country dominates, the language settings below matter more. [ESTIMATE] |
| **P2** | **Check the AI overlay.** Open our newest race or 3D pillar Short on a phone. If an "Altered or synthetic content" label sits **on the video**, tell the main session. | YouTube app > channel > Shorts > play race "Who's Named Most" and "Who Lived 969 Years?" | If the overlay is there, it is seen before the swipe decision, so a viewer could swipe on it. YouTube says the label doesn't change recommendations [OFFICIAL]; the viewer effect is [ESTIMATE]. See (a) A5. |
| **P3** | **Replace the channel description and add keywords** (drafts in §5). | Studio (desktop or a mobile browser in desktop mode) > Customization > Profile > Description: paste. Then Settings > Channel > Basic info > Keywords: paste. Save. | No feed-reach effect [OFFICIAL by absence]. Helps channel search and the conversion of profile visitors into subscribers [ESTIMATE]. Free, 3 minutes. |
| **P4** | **Set country and language for the channel.** | Studio > Settings > Channel > Basic info > Country of residence: United States. Then Settings > Upload defaults > Advanced settings: Video language English, Title and description language English, Category Education, Caption certification "This content has never aired on TV". | Low. Upload defaults apply to web uploads only [OFFICIAL], so they probably won't affect Buffer posts, but they make the channel's language unambiguous. |
| **P5** | **Check the video language on the top 5 Shorts.** If it shows "None" or not English, set English. | Studio > Content > Shorts > click a Short > SHOW MORE > Language and captions certification > Video language: English; Title and description language: English > SAVE. Do Lifespans, Who's Named Most, Leper, Most-Named Woman and Philippians 4:13. | Low but correct: it helps captions and "viewers find videos in their language" [OFFICIAL]. About a minute each. Doing it for every future Buffer post is optional, since YouTube usually auto-detects English speech. |
| **P6** | **Create 4 playlists** and add each existing Short to one. | Studio > Content > Playlists > New playlist (Public). Names: "Bible Data Races", "Verse in Context", "Bible Facts in 3D", "Elijah & Elisha". Then YouTube app > each Short > ⋯ > Save > pick the playlist. | Gives the channel page a Playlists shelf and binge paths [ESTIMATE]. No official reach effect on the feed. About 10 minutes. |
| **P7** | **Set the Related video** on each "Full video on the channel" Short **after its long-form is public** (list in §6). | YouTube app > the Short > Edit (pencil) > Related video > pick the long-form. Or Studio > Content > Short > Details > Related video. | The link bridges a Short to its long-form [OFFICIAL feature, Help 14075157]. Without it, "Full video on the channel" sends viewers nowhere. Long-form watch hours count toward YPP. |
| **P8** | **TikTok profile:** change the display name and bio (§5). | TikTok app > Profile > Edit profile > Name: paste; Bio: paste > Save. | TikTok search matches names and bios [3RD-PARTY]. Profile visitors see what they'll get [ESTIMATE]. 1 minute. |
| P9 | Banner text: replace "Biblical wisdom for real-life struggles". The main session re-renders it at $0 (`brand/render.js`); the owner uploads it. | Studio > Customization > Branding > Banner image > Change. | Conversion only [ESTIMATE]. |
| P10 (optional) | Channel name with the comma, "The Bible, Lived", if the owner wants it to match the brand. | Studio > Customization > Profile > Name. YouTube limits name changes; skip if unsure. | Cosmetic. |

### Main session, via future publish.md files and Buffer metadata (a)
| # | Change | Impact |
|---|---|---|
| **A1** | **First line of every Short description = the viewer's search phrase, then the answer.** Example: "How long did Methuselah live? 969 years (Genesis 5:27)…". Most publish.md files already do this. The ep-adapted Shorts don't. | Search and topic understanding [OFFICIAL: title and description are the main metadata]. Feed effect small. |
| **A2** | **Say the topic keyword aloud in the first sentence and show it in on-screen text** (e.g. "Methuselah", "Noah's ark"). Both platforms transcribe speech. | TikTok search [3RD-PARTY]; YouTube topic understanding [3RD-PARTY]. This doubles as a hook rule. |
| **A3** | **Hashtags: exactly 3 on YouTube** (#Bible + topic + series), placed last. Stop adding #Christian, #Shorts and #Advent-type extras. | YouTube shows only 3 hashtags by the title anyway [OFFICIAL]. Fewer, relevant ones keep us inside the guidelines. Reach effect ≈ 0 [3RD-PARTY]. |
| **A4** | **Drop "#shorts" from YouTube titles** in new publish.md files and spend the characters on the hook or the verse reference. YouTube classifies a vertical video up to 3 min as a Short automatically (Buffer field `type: short`). | Clarity in search results and suggested. No winning peer uses it [3RD-PARTY observation]. Don't retitle Shorts that are already live: "don't change what is already working" [OFFICIAL]. |
| **A5** | **AI label:** keep `isAiGenerated: true` where a Short has AI-generated illustrations of people or places. If the owner's P2 check shows the label **overlays** our races or 3D pillars, which have no AI pictures and only a synthetic narrator, ask the owner whether to set it to false for those formats only. Keep the disclosure line in the description either way. | YouTube requires disclosure only for realistic content, and our animated, code-drawn content is exempt [OFFICIAL]. Honesty is unchanged because the description still discloses it. Swipe effect [ESTIMATE]. **Owner decision; do not change without a yes.** |
| A6 | **Series line in each description** linking to the playlist once P6 exists, e.g. "More Bible Data Races: <playlist link>". | Session depth [ESTIMATE]. |
| A7 | **TikTok captions:** first words = the spoken keyword; 4–5 hashtags: #Bible #BibleTok + topic + format; keep the disclosure. This is already mostly done. | TikTok counts captions and hashtags as video information [OFFICIAL]. |
| A8 | Tags can't be set via Buffer and matter little [OFFICIAL]. **Do nothing.** | none |

---

## 5. Drafts ready to paste

### YouTube channel description (831 characters; limit 1,000)
```
Bible facts, Bible stories and famous verses read in context, in under a minute.

How long did people live in the Bible? Which name appears most? What does "I can do all things through Christ" really mean? We count, measure and read the Bible itself, Genesis to Revelation, and show what the text actually says.

On this channel:
• Bible Data Races: every name, word or number counted, book by book
• Verse in Context: one famous verse and the passage around it
• Bible Facts in 3D: sizes, ages and timelines to scale
• Longer videos on worry, forgiveness, doubt and prayer

New Shorts almost every day. Subscribe to see the next race.

Scripture: World English Bible (public domain). Narration is a synthetic voice and some illustrations are AI-generated. For personal questions, talk with a pastor, priest or counselor you trust.
```

### YouTube channel keywords (Studio > Settings > Channel > Basic info)
```
Bible "Bible facts" "Bible stories" "Bible verses" "Bible verse explained" "verse in context" "Bible study" "Bible trivia" "Bible animation" "Old Testament" "New Testament" Jesus Christian Christianity Scripture "Bible explained" "World English Bible" "The Bible Lived"
```

### TikTok
- **Name** (30 characters max): `The Bible, Lived | Bible Facts`
- **Bio** (80 characters max, 76 used):
```
Bible facts, counted & to scale. Famous verses in context. New video daily 📖
```

### Banner tagline (for the re-render)
`Bible facts · Verses in context · Stories to scale`

### YouTube Short description template
```
<Search phrase as a question>? <One-sentence answer with the key number or twist> (<Book ch:v>).

<1–3 sentences of context or method; for races "How we counted: …">

Read the context: <refs>.

<Series name> on The Bible, Lived: <one-line promise>. Subscribe to see the next one.

<Disclosure: "Narration: synthetic (AI) voice. <Illustrations: AI-generated | Chart/3D drawn in code by us; no AI images>. Music: original.">
Scripture quotations are from the World English Bible (WEB), which is in the public domain.
<Safety line where the topic needs it>

#Bible #<Topic> #<BibleFacts | VerseInContext>
```
- **Title:** hook question or claim + verse reference where it fits, ≤ 60 characters, no "#shorts". Example: "How Long Was Noah Really in the Ark? (Genesis 7–8)".
- **Settings unchanged:** Education (27), not made for kids, AI label per A5.

### TikTok caption template
```
<Spoken first line, same keyword> <answer/number>. <ref> #Bible #BibleTok #<Topic> #<BibleFacts|VerseInContext> (<disclosure>)
```

---

## 6. Scheduled posts with wrong or weak metadata (Buffer, read Dec 18; not edited)
All scheduled posts checked have the correct category, kids and AI settings. The problems:

**YouTube Shorts with no hashtags and a description without a keyword-led first line.** Most also say "Full video on the channel", so each needs the P7 Related video link once its long-form is live.
| Buffer ID | Due (UTC) | Title / topic |
|---|---|---|
| 6b16d11347b9bc0d1dd322ed | Dec 20 18:00 | Even Jesus Asked God to Take It Away (ep003) |
| 6b16d13b61e966098b09f8b8 | Dec 22 18:00 | Psalm 13 "How long, LORD?" (ep003) |
| 6b1813a679d666e69a6cf1cc | Dec 23 23:30 | Elena's prayer (ep003) |
| 6b16d13fd4e0b52ed9977b98 | Dec 24 18:00 | Pray honestly, 3 things (ep003) |
| 6b1711e59a556b6460c2c1ec | Dec 28 13:30 | Peter, Luke 22:32 (ep004) |
| 6b1711f19a556b6460c2d2f1 | Dec 30 23:30 | Romans 7 (ep004) |
| 6b1712059a556b6460c2e31d | Jan 2 02:30 | Confess it honestly, 1 John 1:9 (ep004) |
| 6b1813f879d666e69a6d16ed | Jan 2 18:00 | Marcus, New Year promise (ep004) |
| 6b17738db0e92e6cb1b888ed | Jan 6 02:30 | Thomas, John 20 (ep005) |
| 6b1817a5c17a3df5f6a3ed69 | Jan 7 02:30 | John the Baptist's question (ep005) |
| 6b177394ca111b1e872405bd | Jan 7 18:00 | "Help my unbelief", Mark 9 (ep005) |
| 6b1817bee5a89d35f5543576 | Jan 8 13:30 | At 2 a.m. She Typed… (ep005) |
| 6b17739a8f7a00e624ea816e | Jan 9 13:30 | 3 things when you doubt (ep005) |

- **Suggested fix (a):** append 3 hashtags to each, e.g. `#Bible #Prayer #UnansweredPrayer`, `#Bible #Peter #Faith`, `#Bible #Doubt #Faith`. Where it reads naturally, start the description with the search phrase ("What does the Bible say about unanswered prayer?"). Keep every safety and helpline line.
- This is a cheap fix with small expected impact.

**Long-forms with no hashtags** (6b16d106…, 6b1711de…, 6b1ff65c…, 6b177388…): optional. Their titles and descriptions are fine for search.

**Not wrong, worth knowing:** races and 3D pillars with no AI pictures (e.g. Faith/Hope/Love 6b1bfb5d…, Noah 6b23e9a7…) are sent with `isAiGenerated: true` because of the synthetic voice. See P2 and A5.

Buffer listed 100 scheduled posts for our two channels through Jan 16 and said more pages exist. Posts after Jan 16 were not checked.

---

## Sources
- YouTube Help: [tags 146402](https://support.google.com/youtube/answer/146402?hl=en) · [hashtags 6390658](https://support.google.com/youtube/answer/6390658?hl=en) · [video language 6304325](https://support.google.com/youtube/answer/6304325?hl=en) · [automatic captions 6373554](https://support.google.com/youtube/answer/6373554?hl=en) · [upload defaults 2660027](https://support.google.com/youtube/answer/2660027) · [AI disclosure 14328491](https://support.google.com/youtube/answer/14328491?hl=en) · [recommendations 16559651](https://support.google.com/youtube/answer/16559651?hl=en) · [related video 14075157](https://support.google.com/youtube/answer/14075157)
- [YouTube Blog, "Improving AI labels for viewers and creators", May 27 2026](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/)
- [TechCrunch on Creator Insider Shorts Q&A, Aug 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- [TikTok Newsroom, How TikTok recommends videos](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you) and [TikTok Transparency, recommendation system](https://www.tiktok.com/transparency/en/recommendation-system/)
- Third-party, TikTok search: [Hootsuite](https://blog.hootsuite.com/tiktok-seo/), [Buffer](https://buffer.com/resources/tiktok-seo/); Shorts: [fliki.ai](https://fliki.ai/blog/youtube-shorts-algorithm)
- Our data:
  - the public channel /about page and RSS (Dec 18);
  - the public about pages of 1260 Days, BELIEFCLIPS, Thinking Through Theology and Quiet With God (Dec 18);
  - `research_notes/Faith channel success playbook/raw_channel_about_and_rss_2026-12-18.json`;
  - Buffer `list_posts` and `get_post` (read-only).
- Stopped at: one YouTube watch page returned a Google "unusual traffic" check, so no further watch-page requests were made. vidIQ was not used (0 credits; its lookups cost 5).
