# Independent review: v011–v014 (DRAFT 1 scripts), 2026-12-10

This is a read-only review. I edited, committed and paid for nothing.

**How I checked**
- `tools/scripture.py` passes on all four files: v011 8 OK, v012 8 OK, v013 10 OK, v014 10 OK.
- I read the surrounding WEB text myself: Matt 2:1–23; Mic 5:2, 5:4; 2 Sam 5:2; 1 Kgs 18:36–46 and 19:1–12; 2 Kgs 1:8, 2:9–15, 2:23, 4:29, 5:1–27 and 6:1–9; Exod 22:14.
- I compared the scripts with v007–v010, review-v007-v010.md, the playbook, the writer's notes and the competitor titles in `data/research/channel_snapshots.jsonl`.

**Word counts** use the same method as the notes: 2.9 words/s plus 0.15 s per sentence.

| Short | Words now | Est. now | Words with my fixes | Est. with fixes |
|---|---|---|---|---|
| v011 | 122 | 43.9 s | 124 | 44.6 s |
| v012 | 119 | 43.4 s | 120 | 43.8 s |
| v013 | 108 | 39.2 s | 109 | 39.5 s |
| v014 | 122 | 44.2 s | 121 | 43.8 s |

All four are inside 36–45 s, both before and after the fixes.

## Summary
| Short | Verdict | In one line |
|---|---|---|
| v011 Wise men | **Ship with fixes (largest list)** | Accurate quotes, but the angle "Jerusalem's scholars knew and didn't go" is an old Epiphany sermon trope with an anti-Jewish history. Three small wording changes keep the hook and put the contrast on Herod's court and on us. Restore "and have come to worship him". The Micah note needs a wording change. |
| v012 Elijah | **Ship with fixes (smallest)** | Strong and accurate. The title's "God Sent Sleep" overstates the text (Elijah fell asleep himself). "Only then" skips 40 days. Move the crisis line up and add a pinned comment. Remove the staff that Elijah suddenly gains. |
| v013 Ax head | **Ship with fixes** | Must-fix: "He cried out" grammatically points to Elisha. Labels may sit on top of the splash and the floating iron. t7 plays at about 0.82x. The TikTok caption's "first words" is wrong. |
| v014 Naaman | **Ship with fixes** | The hook and title say he was "healed because he listened to" the unnamed people; 5:14 says the healing was "according to the saying of the man of God". "Elisha" arrives unintroduced. Cutting the girl's quote short drops the claim that makes "All of them right" true. |

None needs rework.

**Producer decisions: do they work?**
- **8 clips where planned: yes.** For v012 r8 and v013 t7, which would play at 0.70x and 0.82x, a $0 builder fix is enough (see the series-level points below). v013 stays at 7 clips. A one-clip top-up ($0.29) would bring the total to $10.12, which is $0.02 over the approved $10.10, so it would need the owner's OK.
- **Keep the 988 line on v012: yes.** The wording is good, but it sits too low (see v012 #3).
- **Christmas Short posts Dec 18–24, before the series: this works, but check the calendar first.** As far as the publish files show, every day from Dec 13 to Jan 8 already has at least one post. Dec 25 is the exception.
  - That means v011 doubles up on a day. Avoid Dec 21: v004 (Matthew 18) posts that day.
  - The series would also double up or slip past Jan 9. The owner's memory note says not to schedule past Jan 9.
  - Don't put v012 ("asked to die") on Dec 24 or 25.
- **The "quoting Micah 5:2" ref_note: yes, with a wording change** (v011 #4).

**Series-level points**
1. **Speed under the end card ($0, builder).** Play each last clip at 1.0x until the end card starts, then let only the blurred tail run slow, or hold its last frame. This fixes:
   - v012 r8: 7.1 s from a 5 s clip, 0.70x;
   - v013 t7: 12.2 s from a 10 s clip, 0.82x;
   - v014 z8: 0.88x.

   A blurred hold of 2–3 s under the end card is within the 5 s still rule.
2. **Cards must not hide the key action.** v014 already sets `y_hint` high for its verse card. Do the same in three places:
   - v011 MAT 2:10 over w7, the joy faces;
   - v013 2KI 6:5 label over t4, the splash;
   - v013 2KI 6:6 labels over t6, the iron rising.

   The details are under each Short.
3. **Series navigation ($0, owner step).** Create a YouTube playlist "Elijah & Elisha". When each next part is live, set the previous part's Shorts "related video" link to it, and add the link to its description.
4. **Canonical order (optional, low).** 2 Kings 5 comes before 2 Kings 6. Posting Naaman as Part 2 and the ax head as Part 3 has two advantages:
   - it follows the text, which some "in context" viewers will notice;
   - v013's "No king. No army." then lands as a direct contrast with the general from the part before.

   If you swap:
   - v012 send line: "Part 2: a general, a river, and seven dips. Follow for more."
   - v014 send line: "Part 3: Elisha and a borrowed ax. Follow for more."
   - v013 send line: "Follow for more."
   - Renumber the series markers, descriptions and captions.

   The current order is also fine.

---

## v011: "The Scholars Knew the Town. The Strangers Made the Trip" (Matthew 2:1–12)
**Verdict: ship with fixes.**

**What's right:**
- All quotes are verbatim.
- The narration avoids "asked Herod" (2:2–4, 2:7–8 checked).
- No "three kings", no crowns, a house rather than a stable (2:11), and only Mary with the child.
- The star is plain, and the massacre is not shown.

**"Matthew never says they went"** is literally true; Matthew records no one from Jerusalem going. But it is an argument from silence. The Herod-and-scribes contrast ("they pointed the way but did not walk it") is a long-standing Epiphany sermon image, and it has often been turned against Jews. Augustine's Epiphany sermons are the usual citation.

Read together, three lines make the Jewish leaders the foil, whatever the sensitivity note intends:
- "The city's scholars knew the answer. Matthew never says they went."
- "Bethlehem was about two hours' walk away."
- "Jerusalem had the right answer."

The fixes keep the hook and the knowing-vs-going point, but put the contrast where the text puts it: Herod's court (2:4–8) and us.

1. **(Should-fix, fairness and clarity) p1.** "They" is also ambiguous: a newcomer can't tell whether it means the scholars or the wise men.
   - **p1 replacement:** "Wise men from the east came to Jerusalem asking for directions. The city's scholars knew the answer. Matthew never says anyone went with them."
2. **(Should-fix, fairness) p5.** Matthew sets the answer inside Herod's assembly (2:4), and Herod is the one who schemes. "Jerusalem" reads as the Jewish people as a whole.
   - **p5 replacement:** "Herod's court had the right answer. The strangers had the joy. Most of us already know where to find him."
3. **(Should-fix, misleading cut) p2 drops the half of 2:2 that carries the story: "and have come to worship him".** It sets up the joy and the bowing in w8, and it is the Christmas point. To pay for it:
   - cut the two-hours line, which is accurate but does the accusing work the description disclaims;
   - tighten the Herod lead-in.

   Replacements:
   - **p2:** "Their question: [[MAT 2:2]]" (full verse). Card `text`: "Where is he who is born King of the Jews? For we saw his star in the east, and have come to worship him." `display_text`: the same, with no "…". Keep `style: label`, or make it a full card, because it is now long.
   - **p3 lead-in:** "Herod asks the chief priests and scribes. They answer from the prophet: [[MAT 2:5|In Bethlehem of Judea]], [[MAT 2:6|for out of you shall come a governor who shall shepherd my people, Israel.]]"
   - **p4:** "The wise men went their way, and [[MAT 2:10|When they saw the star, they rejoiced with exceedingly great joy.]]" Its source_note: "'went their way' follows 2:9."
   - **"Two hours' walk":** it is factually fine (about 9 km, about 2 hours on foot). Keep it in the description only.
4. **(Should-fix, accuracy of the Micah note) Make the producer's ref_note on the MAT 2:6 card "see Micah 5:2", not "quoting Micah 5:2".**
   - The card's words are Matthew's form: WEB Mic 5:2 reads "out of you one will come out to me who is to be ruler in Israel".
   - "shepherd my people Israel" comes from 2 Sam 5:2 ("You will be shepherd of my people Israel").
   - A viewer who looks up Micah 5:2 and finds different words will say we misquoted.
   - **Description replacement for "(… the answer from the prophet, 2:4–6, quoting Micah 5:2 …)":** "the answer from the prophet, 2:4–6, which draws on Micah 5:2 (the words 'shepherd my people Israel' echo 2 Samuel 5:2)".
5. **(Should-fix, description accuracy)** "Herod's chief priests and scribes know the answer" is wrong. They are "the chief priests and scribes of the people" (2:4), whom Herod gathered; they are not his.
   - **Replacement:** "The chief priests and scribes Herod gathers know the answer from the prophet: Bethlehem." Then cut the description's "two hours'" angle; keep the 9 km fact.
6. **(Should-fix, title).** "The Scholars Knew Where Jesus Would Be Born. Who Actually Went?" has two problems: the answer is obvious, and "Actually" makes it a gotcha aimed at the scribes.
   - **youtube_title:** "The Wise Men Asked for Directions. Who Went With Them? | Matthew 2 #shorts". The honest answer, "Matthew mentions no one", is the video's point.
   - **alt_titles[0] (question):** "Why Did the Wise Men Stop in Jerusalem? | Matthew 2 #shorts". 2:2 answers it.
   - **alt_titles[1]:** "The Wise Men Had to Ask for Directions | Matthew 2 #shorts" (statement).
   - Drop "The Experts Knew the Town. The Strangers Made the Trip"; it has the same tilt.
   - **tiktok_caption:** "Wise men from the east had to ask for directions. Herod's court found the answer in Scripture: Bethlehem. Who went with them? Matthew 2 in context. #Bible #WiseMen #Christmas #Matthew2 #BibleTok (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)"
7. **(Should-fix, visual) The MAT 2:10 full card sits over w7.** w7 is the payoff shot, where the faces break into joy.
   - Add to the card: `"y_hint": "high (about y 560), so the faces stay visible"`.
   - Add to the w7 picture_prompt: "the travellers' faces in the lower-middle of the frame, the night sky with the star above them".
8. **(Minor, depiction) The scribes' "plain blue-and-white prayer shawl" reads as a modern striped tallit.** That is anachronistic, and it is the most stereotyped marker in the frame. In w2, w5 and the characters block, replace it with: "a plain cream wool mantle with fringed corners (tzitzit)".
9. **(Minor, hook label) The label "They had to ask / for directions" differs from the spoken first words.** The v009 review rule says label and speech should match.
   - **Replacement lines:** ["Wise men asking", "for directions"].
10. **(Minor, comment risk) A countable four in w8.** Traditions differ (three in the West, twelve in some Syriac lists). A clearly countable four in the climax invites "there were three" replies and looks like a correction.
    - **w8 picture_prompt clause:** "the wise men, three kneeling in front and others behind them partly out of frame, …". Drop "Exactly two people seated, four kneeling" and use "Mary and the child seated; the kneeling travellers fully inside the frame where visible".
11. **(Minor, timing)** w7 is planned at 0.88x (5.7 s from 5 s). The shorter p4 in #3 brings it to about 1.0x.

**Originality: fine.**
- The angle is the playbook's own example.
- Competitor Christmas titles are about Magi origins, the dragon, the star and Herod's protection; none is ours.
- "Asking for directions" is a common joke, not one creator's.

**Checked and fine:**
- First 10 s are w1, w2 and w3, all moving, opening on a face.
- Every clip plays forward only.
- Herod is shown with dignity.
- The child's face is allowed.
- The quote splice MAT 2:5 + 2:6 is acceptable; the cards' "…" marks the cut.

---

## v012: "Elijah Asked to Die. God Sent Sleep and Bread First" (1 Kings 19:1–8)
**Verdict: ship with fixes.**

**What's right:**
- All quotes are verbatim.
- "God's first answer wasn't a lecture" is fair commentary. The first response to 19:4 is the angel, the touch and the food (19:5–7); God's word and question come at 19:9. I would not use the notes' trim "No lecture first", because it implies a lecture comes later.
- "Only then does God ask him anything" is correct about what happens (19:9 is the first question). It is misleading about time, because 19:8's forty days sit in between (#2).

1. **(Should-fix, title overstatement) "God Sent Sleep."** 19:5 reads: "He lay down and slept … and behold, an angel touched him". Elijah's sleep comes before the angel; the text has God provide food and the touch.
   - **youtube_title:** "Elijah Asked to Die. God Sent Bread First | 1 Kings 19 #shorts". Keep it a statement for the 2+2 balance.
   - **tiktok_caption opening:** "Elijah asked to die. Before any question, an angel brought him bread and water, twice."
2. **(Should-fix, compression) q5.**
   - **Replacement:** "Sleep. Food. A touch. Twice. Only forty days later does God ask him anything."
   - "Gentle" is dropped because the text says only "touched". This is +2 words.
   - r8 (Elijah walking toward the mountains) already shows the journey.
3. **(Should-fix, safety placement) The 988 line is the fourth paragraph, below the Part 2 tease.** On Shorts it is rarely seen there.
   - **Description:** move it, unchanged, to directly after "Elijah & Elisha, Part 1 of 3.": "If you are thinking about ending your life, please reach out now: in the US, call or text 988 (Suicide & Crisis Lifeline); elsewhere, contact your local emergency number or a local crisis line."
   - **TikTok caption:** put it right after the first sentence, worded: "If you're having thoughts of suicide, call or text 988 (US) or your local crisis line."
   - **Owner step:** post the same line as a pinned comment on YouTube and TikTok once the video is live. This follows the v004 safety-comment precedent.
4. **(Should-fix, series consistency) Elijah gains a staff in r7 ("takes his staff") and r8 ("his staff in hand").** The Elijah character and series blocks give him none, and the staff is Elisha's marker (2 Kgs 4:29). Remove it so the two prophets stay distinct.
   - **r7 clip_prompt:** "…then slowly stands and straightens, strengthened, looking toward the distant mountains; the angel stays kneeling, calm…"
   - **r8 picture_prompt:** "…walks steadily away along a long trail toward far, rugged mountains (Horeb, 1 Kings 19:8), his mantle over his shoulders, long shadow beside him…"
5. **(Should-fix, depiction) The angel has a "softly glowing off-white robe".** The house rule is plain angels, and "glowing" plus "has just appeared" invites a radiant figure.
   - **Replacement in characters, r4, r5 and r7:** "a tall, calm man of indeterminate age in a plain off-white linen robe, kind and serious face, no wings, no halo, no glow, lit only by the natural light of the scene".
6. **(Minor, timing)** r8 is planned at 0.70x. Apply the series-level end-card fix ($0).
7. **(Minor, description)** "the gentle voice at Horeb" should use the WEB's own words: "the still small voice at Horeb".
8. **(Minor, originality check, $0)** BibleProject's "The Lesson Elijah Teaches You" (1.02M, probably 1 Kings 19) likely uses the same rest-and-food reading. That reading is a common sermon point, not one creator's storyline, and our wording and structure are our own. A 60-second free view before narration would confirm the beat order differs.

**Hook and payoff:** "asked to die … soon after God's fire fell" is the strongest hook of the four. The payoff delivers what it promises.

**Checked and fine:**
- First 10 s are r1, r2 and r3, moving.
- The Carmel fire has no figure and no smoke.
- Elijah is never shown near a method.
- The tree is unnamed in the narration and explained in the description.
- "LORD" is spoken as "Lord".

---

## v013: "The Miracle Was for a Borrowed Ax" (2 Kings 6:1–7)
**Verdict: ship with fixes.**

1. **(Must-fix, clarity) "Elisha … was with his company of prophets … Then the ax head fell into the water. He cried out, Alas, my master!"** The only man named before "He" is Elisha, so a newcomer hears Elisha lose the ax and cry "my master". The WEB is explicit: "But as one was cutting down a tree, the ax head fell into the water" (6:5).
   - **s2 replacement:** "Elisha, who took over from Elijah, was with his company of prophets, cutting beams to build a bigger place to live. Then one man's [[2KI 6:5|ax head fell into the water.]] He cried out, [[2KI 6:5|Alas, my master! For it was borrowed.]]" This is +1 word, and the excerpt is a verbatim substring.
   - **Card:** `text` "ax head fell into the water.", `display_text` "…ax head fell into the water. …".
   - **source_note:** "'one man's' follows 6:5 ('as one was cutting down a tree')."
2. **(Should-fix, cards over key action) The 2KI 6:5 label lies over t4's splash, and the two 2KI 6:6 labels over t6's rising iron.** Both events happen at water level, where the lower-third labels and word captions sit.
   - **t4 picture_prompt clause:** "…seen from slightly above, the river surface and the leaning trunk filling the middle of the frame, the bank in the top third…"
   - **t6 picture_prompt clause:** "…the stick landing on the water in the centre of the frame, a few steps from the bank…"
   - **Both labels:** `"y_hint": "high"`.
   - **QC:** confirm the splash and the iron are uncovered.
3. **(Should-fix, TikTok accuracy)** "The man's first words: 'it was borrowed.'" His first words are "Alas, my master!"
   - **Replacement:** "An iron ax head sank in the Jordan. The man cried, \"Alas, my master! For it was borrowed.\" Then it floated. Elijah & Elisha, part 2 of 3. 2 Kings 6 in context. #Bible #Elisha #2Kings6 #ElijahAndElisha #BibleTok (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)"
4. **(Should-fix, originality and title)** Animated Bible Stories posted "Elisha and the Floating Axe Head | 2 Kings 6:5–7" on Dec 4 (63K). That is the same keywords in the same "| reference" format we borrowed from them. Our main title "Why Did Elisha Make an Axe Head Float? | 2 Kings 6" sits close to it, and the video doesn't answer "why" beyond the man's cry.
   - **youtube_title:** "Why Does the Bible Record a Miracle for a Borrowed Axe? | 2 Kings 6 #shorts". The payoff "God cared about that too" answers it, and "borrowed" is our angle.
   - **alt_titles[0]:** "The Miracle Was for a Borrowed Axe | 2 Kings 6 #shorts".
   - **Drop** "Iron Floated Because an Axe Was Borrowed". It makes a causal claim the text doesn't make.
5. **(Should-fix, timing)** t7 is planned at 0.82x, slower than v010's flagged 0.85x. Use the series-level end-card fix ($0). Otherwise, an 8th clip ($0.29, owner OK needed, as noted above) could be:
   - **t8 picture:** "Close on the young man's two hands holding the wet iron ax head, water dripping from it, the green-brown river behind";
   - **t8 clip:** "he turns the iron over slowly in his hands; drops of water fall; the river flows; camera holds";
   - placed over "No king. No army. Just a borrowed tool…".
6. **(Minor, theology bridge, optional)** "God cared about that too" is a mainstream inference, and I would keep it. The hook says "a prophet", though, and the narration never links Elisha's act to God. 6:6 calls him "the man of God".
   - **Optional s3 change (+3 words):** "Elisha, the man of God, asked, [[2KI 6:6|Where did it fall?]]"
7. **(Minor, visual)** In t2's later part, Elisha points to the water. In 6:6, "He showed him the place": the man shows Elisha.
   - **t2 clip_prompt:** "…then he steps forward, asks a short question, and looks where someone off-camera is pointing…"
8. **(Minor, description)** Exod 22:14 is about something borrowed that "is injured, or dies".
   - **Replacement:** "Background: under the law, a borrower had to make good what was damaged or lost in his care (Exodus 22:14)."
9. **(Minor, consistency)** The series block says Elisha has a "short dark-grey beard"; his character block says "short dark beard touched with grey". Pick one and use it in both, e.g. "short dark beard touched with grey". The reference picture t2 governs in practice.

**Hook and payoff:** the hook gives the miracle away. That is acceptable for a strange-detail Short, because the real payoff, "borrowed" and God caring about small things, is still to come.

---

## v014: "Healed Because He Listened to People With No Names" (2 Kings 5:1–14)
**Verdict: ship with fixes.**

1. **(Must-fix, overstatement) "A great general was healed because he listened to people this story never names."**
   - The hook, the title ("Healed Because He Listened…") and the hook label ("A general healed by listening") all make the unnamed people the cause of the healing.
   - 5:14 says he dipped "according to the saying of the man of God". The writer's own note says "the narration doesn't credit the servants with the healing", but the first line does exactly that. Christian viewers in every tradition would fairly push back.
   - **u1:** "A great general found his way to healing through people this story never names."
   - **Hook label lines:** ["People with", "no names"].
   - **youtube_title:** "Naaman's Healing Came Through People With No Names | 2 Kings 5 #shorts". It stays a statement; the question alternative stays as is.
   - **TikTok caption opening:** "A great general found his way to healing through people the story never names."
2. **(Should-fix, payoff support) "All of them right" depends on the girl's claim, and the quote stops before it.** 5:3 goes on: "Then he would heal him of his leprosy." As written, the viewer only hears a wish. The change below also saves 3 words, and "the prophet" now leads into #3.
   - **u2 second sentence:** "A captive Israelite girl told his wife the prophet in Samaria [[2KI 5:3|would heal him of his leprosy.]]"
   - **Card:** `text` "would heal him of his leprosy.", `display_text` "…would heal him of his leprosy.", style label.
   - **source_note:** "'the prophet in Samaria' paraphrases the start of 5:3."
   - "Leprosy" appears only inside the WEB quote, which matches the sensitivity rule.
3. **(Should-fix, clarity for one-off viewers) "Elisha didn't even come out" names a man the viewer hasn't met.** Most Shorts viewers will see this part alone.
   - **u3 replacement:** "The prophet Elisha didn't even come out. He sent a messenger: [[2KI 5:10|Go and wash in the Jordan seven times]]."
4. **(Minor, optional originality upgrade) A closing echo that is in the text.** The WEB has "a little girl" in 5:2 and "like the flesh of a little child" in 5:14. It's a known literary echo and a payoff no Naaman Short I can see uses.
   - **Optional u6:** "A little girl started it. A messenger and servants kept it going. None named. And his skin came back like a little child's." This is +4 words, so use it only with the u2 saving.
   - The current u6 is accurate. One caveat: the kings in 5:5–7 are unnamed too, so "None named" is true but doesn't set these people apart. Some commenters will notice; it's harmless.
5. **(Minor, wording)** "His servants pleaded" slightly heightens "came near and spoke to him … 'My father'".
   - **Optional:** "His servants reasoned with him," which matches the description.
6. **(Minor, visual)** z2's later part is described as Naaman "listening", but in 5:4 someone tells him later. Treat it as a cross-cut reaction and change the covers note to "he looks up, thoughtful". The clip itself is fine.

**Originality: fine after #1.**
- Verse And Vibes has "Elisha heals Naaman" (4.15M, shouting first frame) and "He Was Healed, His Servant Was Cursed — Full Story of Naaman".
- Ours differs in hook, angle, first frame (quiet worry) and title.
- The new title no longer starts with "Healed…", like their second one does.
- "The nameless helpers" is a common sermon angle, not one creator's storyline.

**Checked and fine:**
- The leprosy is faint patches only, clear after 5:14.
- The girl is unharmed and dignified.
- The linen undertunic is modest.
- Elisha is not shown, which is right for 5:10–11.
- God is not shown.
- The verse card is set high so the arm stays visible.
- First 10 s are z1, z2 and z3, moving.
- The description's leprosy note is accurate.

---

## Not flagged (checked and fine)
- Every quote is verbatim WEB with a spoken lead-in. Paraphrases have source_notes and are not on cards.
- All four open on a moving, emotional face close-up. Every clip in the first 10 s moves, and all plans are forward-only.
- The series marker and description wording ("Elijah & Elisha, Part N of 3") are consistent. The kicker and end-card overrides are correctly listed as $0 builder work.
- Endings vary, and none is a question to the viewer.
- Title types are 2 questions (v011, v013) and 2 statements (v012, v014), which keeps the playbook test balanced.
- Every description keeps the AI-voice, AI-illustration, pastor/priest/counselor and WEB lines.
