# Verse in Context: verse-explainer Shorts (draft series)

**Status:** APPROVED by the owner on 2026-12-07 ("approve the verse Shorts"), with spend of about $3–3.50 for all three. This is draft 2, with the review applied. The independent contextual review (`docs/editorial-review-verse-001-003.md`) found no must-fix items; all 7 should-fix items are applied (see the "Applied" note at the end of that review). Scripts only: nothing narrated, generated or spent.

**Produced 2026-12-07 (v1, awaiting the owner's review):** v001–v003 built at $3.27 of the $3.50 cap (including the 2026-12-08 v002 hook swap). Pipeline in `ai/` (shot list `ai/shots.py`, overlay `ai/verse_common.js`), publish pack and QC in `publish.md`, review copies in `deliverables/review/videos/verse_v00N_v1_review.mp4`, contact sheets in `deliverables/review/verse_v00N_contact.png`.

## Concept
The owner's idea (2026-12-07): a Shorts series that explains one well-known Bible verse or phrase per video, to build subscribers before long-forms have an audience. Each Short takes a verse people already search for and quote, and shows what it meant in its setting, fairly and briefly.

- **Length:** 25–40 s spoken (about 100 words at the narrator's pace).
- **Shape:** hook (the famous line, or a surprise about it) → the context in 1–2 verses → the verse itself → what it means in context, with debated points hedged ("many Christians read it…", "most readers take it…") → "Follow for more verses in context."
- **Fairness rules:** the same as the main channel (`docs/editorial-framework.md`): scripture only as verified WEB tokens, spoken lead-ins, no promises about what God will do for a viewer, and traditions' differences named briefly. The point is never "you've been reading it wrong, so it's useless"; it's "here's the setting, and here's why it still matters". Titles must not claim that "most people" misread a verse unless the script shows it.
- **Series name (proposal):** "Verse in Context", posted on the same channel as The Bible, Lived.

## Scripts
| File | Verse | Working title | Words | Est. spoken | Scripture checks |
|---|---|---|---|---|---|
| `v001.json` | Jeremiah 29:11 | Jeremiah 29:11 Was First Written to Exiles. Here's Why That Matters | 106 | ~41 s | 8 OK |
| `v002.json` | Matthew 7:1 "Judge not" | 'Judge Not': What Jesus Said Next | 101 | ~39 s | 8 OK |
| `v003.json` | Philippians 4:13 | Philippians 4:13 Was Written From Prison | 107 | ~41 s | 8 OK |
| `v004.json` (DRAFT 1) | Matthew 18:20 "where two or three are gathered" | 'Where Two or Three Are Gathered': What Comes Right Before | 105 | ~40 s | 6 OK |
| `v005.json` (DRAFT 1) | Romans 8:28 "all things work together for good" | Romans 8:28 Was Written Next to Suffering | 105 | ~40 s | 8 OK |
| `v006.json` (DRAFT 1) | Psalm 46:10 "Be still" | 'Be Still, and Know That I Am God': The Psalm Around It | 105 | ~40 s | 8 OK |

Durations are estimated at ep004's pace (about 2.6 spoken words per second). If a narration test runs over 40 s, the first cut is the commentary line before "Follow for more".

Verify with `python3 tools/scripture.py episodes/verse/v00N.json`.

Alternative titles for v004–v006: v004 "Matthew 18:20 Begins With a Hard Conversation"; v005 "What Paul Meant by 'All Things Work Together for Good'"; v006 "'Be Still' Comes in a Psalm About War".

Alternative titles from the review: v002 "'Don't Judge': Read the Next Few Verses"; v003 "What Paul Meant by 'I Can Do All Things'".

## Full spoken text (DRAFT 2)
Scripture in quotation marks is the exact WEB text shown on the cards.

### v001: "Jeremiah 29:11 Was First Written to Exiles. Here's Why That Matters" (107 words, about 41 s)

Jeremiah 29:11 is one of the most-quoted verses. But it was first written to exiles. Through Jeremiah, God wrote to exiles from Jerusalem in Babylon, "Plant gardens and eat their fruit." The wait would be long. God says, "After seventy years are accomplished for Babylon, I will visit you". And then, "For I know the thoughts that I think toward you" "thoughts of peace, and not of evil, to give you hope and a future." And 'you' here is plural: a whole people. Many Christians see in it God's heart for his people, not a promise that every plan works out. Follow for more verses in context.

### v002: "'Judge Not': What Jesus Said Next" (101 words, about 39 s)

"Don’t judge". One of the most-quoted things Jesus ever said. But keep reading. The full line is, "Don’t judge, so that you won’t be judged." Then he says, "You hypocrite! First remove the beam out of your own eye, and then you can see clearly to remove the speck out of your brother’s eye." Later, about false prophets, he says, "By their fruits you will know them." So most readers take it this way: a real warning against harsh, hypocritical judging, though not a ban on telling right from wrong. Beam first. Then help, humbly. Follow for more verses in context.

### v003: "Philippians 4:13 Was Written From Prison" (107 words, about 41 s)

"I can do all things through Christ". It's on gym shirts and game-day eye black. But Paul first wrote it about something harder. He wrote as a prisoner, thanking a church for a gift. "I have learned in whatever state I am, to be content in it." "I know how to be humbled, and I also know how to abound." Then, "I can do all things through Christ who strengthens me." Here, 'all things' means contentment, in plenty and in need. Plenty of believers still pray it before a big game. But first, it's strength to be content, whatever you face. Follow for more verses in context.

Description notes: v001, Jeremiah 29:1–14 and 2 Kings 24:10–16 (the "you" in 29:11 is plural in Hebrew); cite a source if the "most-quoted" claim is repeated in the description. v002, Matthew 7:1–6, 7:15–20 and Luke 6:37–42. v003, Philippians 4:10–19 and 1:7, 1:13 (place of writing debated); the WEB's "through Christ" follows the Majority Text, and many modern translations read "through him who strengthens me". Every description says the voice is synthetic and points viewers to a pastor, priest or counselor.

## Batch 2: v004–v006 (DRAFT 1, held. Owner, 2026-12-08: nothing is to be scheduled past Jan 9 until the data shows what performs; the weekly review decides whether, and how, these are made)
**Status:** DRAFT 1, awaiting owner approval. Scripts only: nothing narrated, generated or spent. The contextual review (`docs/editorial-review-verse-004-006.md`) found 1 must-fix and 8 should-fix items; all are applied below (see the "Applied" note at the end of that review).

**Verses and why:** each is widely quoted, has a surprising but uncontroversial setting, and avoids culture-war passages. Two are New Testament; Psalm 46:10 is the only Old Testament verse (a psalm, not a wisdom saying).

**Suggested release order (strongest hook first):** v004 Matthew 18:20 (the surprise, church conflict, is visible in the verses right before it), then v005 Romans 8:28, then v006 Psalm 46:10.

### v004: "'Where Two or Three Are Gathered': What Comes Right Before" (105 words, about 40 s)
Alternative title: "Matthew 18:20 Begins With a Hard Conversation". Hook title on screen: "where two or three are gathered together in my name".

"where two or three are gathered together in my name". Often said at prayer meetings. But look before it. Jesus is talking about a brother who wrongs you. First, he says, go to him alone. If he won't listen, bring others, "that at the mouth of two or three witnesses every word may be established." Then he says, "For where two or three are gathered together in my name, there I am in the middle of them." Many link that 'two or three' to those witnesses. It still fits prayer groups. But first, it's about winning a brother back. Follow for more verses in context.

### v005: "Romans 8:28 Was Written Next to Suffering" (105 words, about 40 s)
Alternative title: "What Paul Meant by 'All Things Work Together for Good'". Hook title on screen: "all things work together for good".

"all things work together for good". It's on mugs and sympathy cards. But Paul wrote it in a passage about suffering. Earlier, he says, "the whole creation groans and travails in pain together until now." Then Paul writes, "We know that all things work together for good for those who love God, for those who are called according to his purpose." Many find the 'good' in verse 29: "to be conformed to the image of his Son". Christians often read it not as 'everything turns out fine', but as God at work in suffering, making his people like Christ. Follow for more verses in context.

### v006: "'Be Still, and Know That I Am God': The Psalm Around It" (105 words, about 40 s)
Alternative title: "'Be Still' Comes in a Psalm About War". Hook title on screen: "Be still, and know that I am God."

"Be still, and know that I am God." It's often read as a call to quiet prayer. But the psalm around it is loud. It sings of war: "The nations raged. The kingdoms were moved." Then it says of God, "He makes wars cease to the end of the earth." And God speaks: "Be still, and know that I am God. I will be exalted among the nations." Many readers hear 'Be still' as 'Stop!', spoken to warring nations, and as calm for God's frightened people. Quiet prayer still fits. But first, it's a call to stop and trust. Follow for more verses in context.

### Shot ideas (cheap: 3–4 pictures + 3 clips each; first 10 s clips only; Jesus only from behind or at a distance; no logos, brands or readable modern text)
- **v004 Matthew 18:20:** clip 1 (hook), a few people praying around a kitchen table at night, hands folded, faces soft; clip 2, two first-century men in a tense, quiet talk at a village doorway; picture, the same man walking up the lane with two elders; picture, Jesus seated among the disciples, seen from behind at a distance; clip 3 (the verse), a small circle of people in lamplight, the camera slowly pushing in; picture, two men embracing at the doorway (the brother "won back").
- **v005 Romans 8:28:** clip 1 (hook), a plain mug and a sympathy card beside lilies on a table (no printed text other than the code-drawn verse); clip 2, a storm moving across a dry, cracked field (creation "groans"); picture, Paul writing a letter by lamplight; clip 3 (the verse), rain falling on that field and green shoots rising; picture, a potter's hands shaping clay ("conformed to the image"); picture, a quiet hospital-window sunrise (gentle, no patient shown).
- **v006 Psalm 46:10:** clip 1 (hook), a still lake at dawn, the familiar "be still" image; clip 2, a hard cut to an ancient army on the march, chariots and dust; picture, waves breaking on rocks; clip 3 (the verse), a broken bow and spear on a quiet battlefield as smoke clears; picture, a city on a hill beside a river (46:4–5); picture, the still lake again at the end card.

### Description notes (v004–v006)
- **v004:** read Matthew 18:12–22 (the lost sheep, the steps of 18:15–17, then Peter's question about forgiving "seventy times seven") and Deuteronomy 19:15 (the "two or three witnesses" rule Jesus echoes). Verse 19 is about agreeing in prayer, which is why many Christians also apply 18:20 to gathered prayer. Some ancient manuscripts lack "against you" in 18:15. Pastoral line: this passage is not a rule that you must confront someone who has harmed you or stay somewhere unsafe; talk with a pastor, priest, counselor or, where there is danger, the authorities.
- **v005:** read Romans 8:18–39. Traditions read the wider wording of 8:29–30 ("foreknew", "predestined") differently; the Short quotes only "to be conformed to the image of his Son". Some ancient manuscripts and many modern translations make God the subject ("God works all things together for good" / "in all things God works for the good"). Pastoral line: if you're grieving, this verse is not a reason to hurry your grief; talk with someone you trust.
- **v006:** read all of Psalm 46 (a song "by the sons of Korah", 46:1). The Hebrew behind "Be still" can mean "let go, stop"; some translations render it "Cease striving" or "Stop fighting". The occasion is unknown (some link it to Jerusalem's deliverance in 2 Kings 19); don't state one.
- Every description says the voice is synthetic and the illustrations AI-generated, points viewers to a pastor, priest or counselor, and credits the World English Bible (public domain).

## Cheap production plan (per Short)
Each Short reuses the channel's painted style and code-drawn scripture cards ($0).

| Item | Count | Rate (ep004) | Cost |
|---|---|---|---|
| Pictures (nano-banana-2, vertical) | 3–4 | $0.08 | $0.24–0.32 |
| Animated clips (Kling 2.5 Turbo Standard, 5 s, image-to-video) | 3 | $0.21 | $0.63 |
| Scripture cards, captions, narration (Kokoro), music, end card | — | $0 | $0 |
| **Total** | | | **about $0.87–0.95 per Short** (about $2.60–2.85 for all three; allow ~$3.50 with one QC retake each) |

A 2-clip version (about $0.66–0.74) is possible only where a scripture card with gentle motion can fill the 10–15 s mark without breaking the rule below.

**Shot pattern for a ~38 s Short:** clip (0–5 s) → clip (5–10 s) → picture with drift ≤5 s → animated scripture card → picture ≤5 s → clip (the verse) → scripture card → end card. Generic shots (Babylon, a hillside crowd, a prison cell) go into `library/assets.json` for reuse across the series.

## Hook rule (owner, 2026-12-06)
- The **first 10 seconds are animation only**: real animated clips, no still pictures.
- After that, **no still picture stays on screen longer than 5 seconds** before the next animated clip or animated card.
- The first spoken line is the hook: the famous line, or a surprise about it, with no intro or channel name.

## Shot ideas
- **v001 Jeremiah 29:11:** clips of exiles walking toward Babylon's walls, then a family planting a garden there; a scroll being sealed; the verse on a card; a calendar-like sweep of seventy years.
- **v002 Judge not:** a hillside crowd listening (Jesus from behind or at a distance only); a carpenter's beam and a splinter as a visual gag kept gentle; a fruit tree for "by their fruits".
- **v003 Philippians 4:13:** a modern sports shirt with the verse, then a cut to Paul writing by lamplight in chains; bread on a table, then an empty bowl ("hungry or full").

## Judgment calls to confirm
- v001 says the promise was first to exiles from Jerusalem, that God is the speaker ("God says"), that the "you" is plural, and that "many Christians" see in it God's heart for his people. It does not tell viewers it doesn't apply to them, since traditions differ on how far it applies. To keep it near 40 s, j2 quotes only "Plant gardens and eat their fruit" (not "Build houses…").
- v002's MAT 7:16 is from a warning about false prophets, and the narration says so. The warning against harsh, hypocritical judging now comes first, and the "You hypocrite!" clause of 7:5 is quoted.
- v003 says Paul wrote "as a prisoner" (Philippians 1:13 mentions his bonds); it does not name the city, which is debated.

## On-screen structure (so a viewer knows what they are watching)
The owner asked (2026-12-07) how the verse is labeled so the opening animation doesn't feel random. Every verse Short uses the same frame:
- **Series tag (top, the whole video):** a small gold "VERSE IN CONTEXT" kicker above a pill holding the reference ("Jeremiah 29:11"). It is on screen from the first frame to the end card, in the top safe area below the platform's top bar. It is hidden only while a full scripture card is up, because the card shows its own reference.
- **Hook title (0 to ~3 s):** the famous words in large type over the first animated clip ("For I know the thoughts that I think toward you…" / "Don't judge" / "I can do all things through Christ"), so the first frame already says which verse this is. It then shrinks into the series tag.
- **Context cards:** each quoted context verse (for example Jeremiah 29:5 and 29:10) appears as a scripture card with its own reference, so the viewer sees the verses around the famous one.
- **The verse itself:** a full card with the reference in gold, marked as the verse of the episode.
- **Captions:** word captions in the lower third, as on the main channel's Shorts.
- **End card:** "Follow for more verses in context" with the series tag.
