# Verse Shorts v011–v014: scripts (DRAFT 1, 2026-12-10)

Nothing was committed, pushed, narrated, generated or paid for. The four new files are untracked.

## Files
- /home/user/Christian-Media-Studio/episodes/verse/v011.json: Christmas, the wise men (Matthew 2:1–12)
- /home/user/Christian-Media-Studio/episodes/verse/v012.json: Elijah under the broom tree (1 Kings 19:1–8), Elijah & Elisha 1 of 3
- /home/user/Christian-Media-Studio/episodes/verse/v013.json: the floating ax head (2 Kings 6:1–7), 2 of 3
- /home/user/Christian-Media-Studio/episodes/verse/v014.json: Naaman (2 Kings 5:1–14), 3 of 3

The files use the same schema as v010. They also add three things:
- a `series` block on v012–v014;
- `hook_title.series_line`;
- `post_window` on v011.

Each `status` field says DRAFT 1, not yet independently reviewed.

## Summary
Seconds are estimated at 2.9 words/s. With sentence pauses and a 0.7 s tail, the totals come out about 2–3 s longer.

| Short | Hook label (0–3 s) | Opening face close-up | Words | Est. spoken | With pauses |
|---|---|---|---|---|---|
| v011 | They had to ask for directions (6 words) | The eldest wise man, lamp-lit, searching the street | 122 | 42 s | ~44.9 s |
| v012 | Elijah asked to die (4) + "Elijah & Elisha · 1 of 3" | Elijah, exhausted, under the broom bush | 119 | 41 s | ~44.4 s |
| v013 | A borrowed ax head (4) + "· 2 of 3" | The man staring at the river, holding the empty handle | 108 | 37 s | ~40.0 s |
| v014 | A general healed by listening (5) + "· 3 of 3" | Naaman's quiet worry, looking at a faint patch (not shouting) | 122 | 42 s | ~45.0 s |

**v012 and v014 sit at the 45 s edge.** If the TTS runs over, v010's fixes apply: speed 1.13, 0.14 s pauses, 0.7 s tail. Trims are listed under open questions.

## Titles
Two of the four main titles are questions (v011 and v013). Every title and alternative ends "| Book ch #shorts".

**v011**
- Main (question): The Scholars Knew Where Jesus Would Be Born. Who Actually Went? | Matthew 2 #shorts
- Alternatives:
  - The Wise Men Had to Ask for Directions | Matthew 2 #shorts
  - The Experts Knew the Town. The Strangers Made the Trip | Matthew 2 #shorts

**v012**
- Main (statement): Elijah Asked to Die. God Sent Sleep and Bread First | 1 Kings 19 #shorts
- Alternatives:
  - What Did God Do When Elijah Asked to Die? | 1 Kings 19 #shorts
  - After the Fire on Carmel, Elijah Wanted to Quit | 1 Kings 19 #shorts

**v013**
- Main (question): Why Did Elisha Make an Axe Head Float? | 2 Kings 6 #shorts
- Alternatives:
  - The Miracle Was for a Borrowed Axe | 2 Kings 6 #shorts
  - Iron Floated Because an Axe Was Borrowed | 2 Kings 6 #shorts

**v014**
- Main (statement): Healed Because He Listened to People With No Names | 2 Kings 5 #shorts
- Alternatives:
  - Why Did Naaman Almost Walk Away From His Healing? | 2 Kings 5 #shorts
  - A Captive Girl, a Messenger and a Few Servants | 2 Kings 5 #shorts

Each Short's first alternative is the opposite type (question or statement), so the owner can swap types for the playbook's question-vs-statement test.

The series wording:
- Every v012–v014 description opens with "Elijah & Elisha, Part N of 3" and names the other two parts.
- The TikTok captions say "part N of 3".
- The send lines tease the next part.

Every description has the AI-voice, AI-illustration, pastor/priest/counselor and WEB lines.

## Spoken text
Text in quotation marks is the WEB quote.

**v011:** Wise men from the east came to Jerusalem asking for directions. The city's scholars knew the answer. Matthew never says they went. Their question: "Where is he who is born King of the Jews? For we saw his star in the east". King Herod asks the chief priests and scribes, and they answer from the prophet: "In Bethlehem of Judea", "for out of you shall come a governor who shall shepherd my people, Israel." Bethlehem was about two hours' walk away. The wise men went, and "When they saw the star, they rejoiced with exceedingly great joy." Jerusalem had the right answer. The strangers had the joy. Most of us already know where to find him. Follow for more verses in context.

**v012:** Elijah asked God to let him die, soon after God's fire fell on Mount Carmel. Queen Jezebel vowed to kill him. He fled into the wilderness, sat under a tree, and prayed, "It is enough. Now, O LORD, take away my life". God's first answer wasn't a lecture. Elijah "lay down and slept", and "an angel touched him, and said to him, 'Arise and eat!'" Bread baked on the coals, and water. He ate, and lay down again. Then the angel came a second time: "Arise and eat, because the journey is too great for you." Sleep. Food. A gentle touch. Twice. Only then does God ask him anything. Part 2: Elisha and a borrowed ax. Follow for more.

**v013:** A borrowed ax head sank in the Jordan River, and a prophet made the iron float. Elisha, who took over from Elijah, was with his company of prophets, cutting beams to build a bigger place to live. Then "the ax head fell into the water." He cried out, "Alas, my master! For it was borrowed." Elisha asked, "Where did it fall?" He cut a stick, threw it in, and "made the iron float." "He said, 'Take it.'" No king. No army. Just a borrowed tool that couldn't be given back, and God cared about that too. Part 3: a general, a river, and seven dips. Follow for more.

**v014:** A great general was healed because he listened to people this story never names. Naaman led Syria's army, "but he was a leper." A captive Israelite girl told his wife, "I wish that my lord were with the prophet who is in Samaria!" Elisha didn't even come out. He sent a messenger: "Go and wash in the Jordan seven times". Naaman left in a rage. His servants pleaded, "if the prophet had asked you to do some great thing, wouldn't you have done it?" So he dipped seven times, and "his flesh was restored like the flesh of a little child, and he was clean." A captive girl. A messenger. A few servants. None named. All of them right. Follow for more.

## Quotes and scripture.py results
`python3 tools/scripture.py` passes on each file:
- v011: OK, 8
- v012: OK, 8
- v013: OK, 10
- v014: OK, 10

Each count is the narration tokens plus the cards. Every card's `display_text` follows the publish.md "…" convention. I checked this against where each excerpt starts and ends in its verse.

| Short | Ref | Quote (WEB, verbatim) | Card |
|---|---|---|---|
| v011 | MAT 2:2 | Where is he who is born King of the Jews? For we saw his star in the east | label |
| v011 | MAT 2:5 | In Bethlehem of Judea | label |
| v011 | MAT 2:6 | for out of you shall come a governor who shall shepherd my people, Israel. | full card; Micah 5:2 named in the description |
| v011 | MAT 2:10 | When they saw the star, they rejoiced with exceedingly great joy. | THE VERSE |
| v012 | 1KI 19:4 | It is enough. Now, O LORD, take away my life | full |
| v012 | 1KI 19:5 | lay down and slept | label |
| v012 | 1KI 19:5 | an angel touched him, and said to him, "Arise and eat!" | label |
| v012 | 1KI 19:7 | Arise and eat, because the journey is too great for you. | THE VERSE |
| v013 | 2KI 6:5 | the ax head fell into the water. | label |
| v013 | 2KI 6:5 | Alas, my master! For it was borrowed. | THE VERSE |
| v013 | 2KI 6:6 | Where did it fall? | label |
| v013 | 2KI 6:6 | made the iron float. | label |
| v013 | 2KI 6:7 | He said, "Take it." | label |
| v014 | 2KI 5:1 | but he was a leper. | label |
| v014 | 2KI 5:3 | I wish that my lord were with the prophet who is in Samaria! | label |
| v014 | 2KI 5:10 | Go and wash in the Jordan seven times | label |
| v014 | 2KI 5:13 | if the prophet had asked you to do some great thing, wouldn't you have done it? | full |
| v014 | 2KI 5:14 | his flesh was restored like the flesh of a little child, and he was clean. | THE VERSE, placed high (about y 560) so the healed arm stays visible |

Paraphrases are marked in `source_note`s and are not on cards. They are:
- v011: "they answer from the prophet", "about two hours' walk", "The wise men went".
- v012: Jezebel's vow; "sat under a tree"; "Bread baked on the coals, and water…"
- v013: "who took over from Elijah", "cutting beams…", "He cut a stick, threw it in".
- v014: "led Syria's army", "told his wife", "left in a rage", "pleaded", "dipped seven times".

## Clips
All clips play forward only and are planned around estimated cuts. Real cuts come from the word timings after narration.

| Short | Clips | Footage | Est. cost |
|---|---|---|---|
| v011 | 8: w1–w7 at 5 s, w8 at 10 s | 45 s | 8 pictures + clips = $2.53 |
| v012 | 8: r1–r6 and r8 at 5 s, r7 at 10 s | 45 s | $2.53 |
| v013 | 7: t1–t6 at 5 s, t7 at 10 s | 40 s, enough for its ~40 s | $2.24 |
| v014 | 8: z1–z7 at 5 s, z8 at 10 s | 45 s | $2.53 |

- **Cost:** the total is **$9.83**, inside the approved $10.10 (`fal.py` cap $30.59; the ledger is at $20.34). That leaves about $0.42 for one or two retakes.
- **Why 8 clips on three Shorts:** the QC report flagged v010's 0.85–0.88x slow motion, and the extra 5 s clip lets shots play at about 0.9–1.0x. The owner's rule on cheap flaws supports this.
- **Fallback:** 7 clips each (8 units) costs $2.24 per Short.

Shot rules:
- The first 10 s are moving clips only, and each Short opens on a moving, emotional face close-up.
- Reference pictures are made first:
  - v011: w1, the eldest wise man.
  - v012: r1, Elijah.
  - v013: t2, Elisha, and t1, the man.
  - v014: z1, Naaman, and z3, the girl.
- A shared series look is written into every prompt:
  - Elijah: long wild grey-dark hair, a dark-brown hair-cloth mantle and a leather belt (2 Kgs 1:8).
  - Elisha: bald on top (2:23), wearing the same mantle (2:13), with a staff.

## Judgment calls
1. **v011, "asked Herod for directions" corrected.** The wise men asked in Jerusalem (2:2). Herod heard of it, asked the scribes, and only then met them secretly and sent them to Bethlehem (2:7–8). The narration therefore says "came to Jerusalem asking for directions". The scholars inference stays soft: "Matthew never says they went" and "Jerusalem had the right answer". The text never says they refused.
2. **v011, framing.** The close is aimed at us ("Most of us already know where to find him"), not at Jewish people. Scribes are shown with dignity.
   - No "three kings": four wise men are shown, with no crowns, and three gifts because the text names three.
   - The star is a plain single star, with no tail and no beam.
   - The visit is in a house (2:11), not a stable.
   - The child's face is allowed.
   - Camels are period-plausible, not textual.
   - "Two hours' walk" (about 9 km) is outside geography; it is noted in the source_note and the description.
3. **v012, the tree.** The WEB says "juniper tree", not broom. The narration says only "a tree". The description explains the WEB and modern wording, and the picture is a desert broom bush (retama).
   - "Bread" paraphrases "cake".
   - "Soon after" avoids a timeline claim.
4. **v012, angel and crisis line.** "Before any word" is phrased as "God's first answer wasn't a lecture… Only then does God ask him anything", because the angel does speak ("Arise and eat"). The angel is a man in plain light robes, with no wings, no halo, and never God.
   - I added a 988 / local-crisis line to the description and the TikTok caption, because the hook is "asked to die". Please confirm the owner wants it.
5. **v013, spelling.** The WEB spells "ax", so the narration and cards use "ax"; the titles use "Axe" for search.
   - "God cared about that too" is a stated inference from a miracle by "the man of God". The source_note says so.
   - Exodus 22:14 (a borrower makes restitution) appears in the description only.
   - The man is never called poor.
6. **v014, angle.** Our angle is the unnamed people (the girl, the messenger, the servants).
   - The opening shows quiet worry, deliberately not the shouting-Naaman opening of the 4.15M Short.
   - The title avoids its "Elisha heals Naaman" wording.
   - The healing is credited to "the saying of the man of God" (5:14); the servants are only "right".
   - Leprosy is shown as faint pale patches only, and "leper" appears only inside the WEB quote.
   - Elisha is not shown, because the point is that he doesn't come out.
7. **Endings vary**, and none is a question to the viewer:
   - v011 applies the point to us;
   - v012 is a rhythm recap (sleep, food, touch, twice);
   - v013 is a "No king. No army." contrast;
   - v014 is a list-statement.

   The series send lines tease the next part.
8. **Builder work needed ($0).** Neither change has been made:
   - `verse_common.js` hard-codes the "VERSE IN CONTEXT" kicker. The series marker needs an opt-in kicker override.
   - `endcard.js` hard-codes "Follow for more / verses in context". v012–v014 need an end-card text override so it matches their last spoken beat.

## Open questions for the owner or reviewer
1. **Naaman.** The playbook calls it saturated and suggested "the servant who sees the hidden army" (2 Kgs 6:15–17) instead. I followed the brief.
2. **Release order.** v012 → v013 → v014 on consecutive slots. v011 posts Dec 18–24; should the series run around it or pause for it?
3. **Clips.** 8 clips ($9.83 total) or 7 ($8.96 total)?
4. **Crisis line.** Keep the 988 line on v012?
5. **Length trims, if TTS runs over 45 s:**
   - v014: drop "Follow for more." (the end card already says it); then "A few servants" → "Servants".
   - v012: "God's first answer wasn't a lecture" → "No lecture first".
6. **v011 Micah card.** Should the builder add a small "quoting Micah 5:2" line? It is optional (`ref_note` in v011).
7. **Independent review.** Each script still needs the usual review before any spend.
