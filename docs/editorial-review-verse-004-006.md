# Editorial review: "Verse in Context" Shorts v004–v006

**Reviewer:** a skeptical self-review, run 2026-12-08. No separate reviewer instance was available to the drafting session, so the writer reviewed draft 1 against the editorial framework, the lessons of `docs/editorial-review-verse-001-003.md` and the local World English Bible, reading each passage in its surrounding context before judging any line. The owner may still want a fresh independent pass before narration.

**Scope:** `episodes/verse/v004.json` (Matthew 18:20), `v005.json` (Romans 8:28), `v006.json` (Psalm 46:10) and their README entries.

**Passages read in context:** Matthew 18:1–22, Deuteronomy 19:15, 2 Corinthians 13:1; Romans 8:17–39; Psalm 46:1–11.

**Verdict:** three good choices for the series. Each verse is widely quoted, the setting is a genuine surprise, and the reading offered is the mainstream one across Catholic, Orthodox and Protestant commentary. None touches a culture-war topic. Draft 1 already hedged its readings ("Many readers…", "It still fits prayer groups", "Quiet prayer still fits") and told no viewer the verse "isn't for them". One must-fix: in v005 the narrator, not Paul, appears to say "We know that all things work together for good", which is the channel making a promise. Eight should-fix items: thin lead-ins, a skipped step in Matthew 18, two overstatements of setting, a line that could be heard as "God caused your loss", an ending that doesn't follow from its own gloss, and two titles. `tools/scripture.py` reports 6 + 8 + 8 quotations verified verbatim, before and after the fixes.

## Draft 1 as reviewed (spoken text, 104 / 106 / 102 words)
- **v004:** "where two or three are gathered together in my name". It's often said at prayer meetings. But look just before it. Jesus is talking about a brother who wrongs you. If he won't listen, Jesus says, "take one or two more with you, that at the mouth of two or three witnesses every word may be established." Then, "For where two or three are gathered together in my name, there I am in the middle of them." Many readers link that 'two or three' to those witnesses. It still fits prayer groups. But first, it's about making peace. Follow for more verses in context.
- **v005:** "all things work together for good". It's on mugs and sympathy cards. But Paul wrote it in a chapter about suffering. Just before, he says, "the whole creation groans and travails in pain together until now." Then, "We know that all things work together for good for those who love God, for those who are called according to his purpose." Many see the 'good' in the next verse: "to be conformed to the image of his Son". Many Christians read it, then, not as 'everything turns out fine', but as God working through suffering to make his people like Christ. Follow for more verses in context.
- **v006:** "Be still, and know that I am God." It's often read as a call to quiet prayer. But the psalm around it is loud. It sings of war: "The nations raged. The kingdoms were moved." Then it says of God, "He makes wars cease to the end of the earth." And God speaks: "Be still, and know that I am God. I will be exalted among the nations." Many readers hear 'Be still' as 'Stop!', spoken to warring nations, and as calm for God's frightened people. Quiet prayer still fits. But first, it's trust amid chaos. Follow for more verses in context.

## Must-fix
| Short / beat | Exact line | Issue | Proposed wording |
|---|---|---|---|
| v005 r3 | "Then, [[ROM 8:28\|We know that all things work together for good…]]" | "Then," is not a lead-in. Heard without the card, the narrator says "We know that all things work together for good", in the first person, to a viewer who may be holding a sympathy card. That is the channel making the promise the framework forbids, and the same speaker problem the v001–v003 review flagged in Jeremiah 29:11. | "Then Paul writes, [[ROM 8:28\|We know that all things work together for good for those who love God, for those who are called according to his purpose.]]" |

## Should-fix
| Short / beat | Exact line | Issue | Proposed wording |
|---|---|---|---|
| v004 title | "'Where Two or Three Are Gathered': What Jesus Said First" | "Said First" reads as a claim about chronology (what Jesus said before anything else). The point is what comes right before the verse. | "'Where Two or Three Are Gathered': What Comes Right Before" |
| v004 g2 | "Jesus is talking about a brother who wrongs you. If he won't listen, Jesus says…" | It skips 18:15, the private conversation, so "If he won't listen" has nothing to follow, and the passage sounds as though Jesus starts with a delegation. The private, gentle first step is the heart of the passage. | Add the step, attributed so it isn't an instruction from the narrator: "First, he says, go to him alone. If he won't listen, bring others, [[MAT 18:16\|that at the mouth of two or three witnesses every word may be established.]]" (Dropping "take one or two more with you" from the token keeps the length.) |
| v004 g3 | "Then, [[MAT 18:20\|For where two or three…]]" | Same lead-in problem as v005: "there I am in the middle of them" heard in the narrator's voice. | "Then he says, [[MAT 18:20\|…]]" |
| v004 g4 | "But first, it's about making peace." | 18:15–17 is about restoring a brother ("you have gained back your brother") and can end in separation (18:17). "Making peace" is softer than the text and slightly misleading. | "But first, it's about winning a brother back." |
| v005 r1 | "But Paul wrote it in a chapter about suffering." | Romans 8 is about life in the Spirit, adoption and hope; suffering runs through 8:17–39, but "a chapter about suffering" overstates it. | "…in a passage about suffering." |
| v005 r2 | "Just before, he says, [[ROM 8:22\|…]]" | 8:22 is six verses before 8:28, not "just before". | "Earlier, he says, …" |
| v005 r5 | "…but as God working through suffering to make his people like Christ." | "Through suffering" can be heard by a grieving viewer as "God sent your loss to shape you". Whether God causes or permits suffering is a point where traditions differ; the verse itself doesn't settle it. | "…but as God at work in suffering, making his people like Christ." |
| v006 s4 | "Quiet prayer still fits. But first, it's trust amid chaos." | The line just glossed "Be still" as "Stop!"; "trust amid chaos" doesn't follow from that gloss, and blurs the command into a mood. | "Quiet prayer still fits. But first, it's a call to stop and trust." |
| v006 alt title | "Psalm 46:10 Was Written Over the Noise of War" | Implies a known wartime occasion of composition. The occasion is unknown (some link it to 2 Kings 19, but that is conjecture). | "'Be Still' Comes in a Psalm About War" |

## Optional
- **v004:** "Many readers link that 'two or three' to those witnesses" is fair (it is common in commentaries, and the wording echoes Deuteronomy 19:15), but some readers take 18:19–20 as a broader promise about prayer. The script covers both with "It still fits prayer groups". Name Deuteronomy 19:15 in the description.
- **v004 pastoral safety:** Matthew 18:15 can be heard as "you must confront whoever hurt you". The framework's harm rule calls for a line saying this doesn't mean staying unsafe. There is no room in 40 s; put it in the description.
- **v005:** the WEB's "all things work together" follows one manuscript tradition; others make God the subject ("God works all things together"). Note it in the description, as v003 did for "through Christ".
- **v005:** 8:29–30 continue with "foreknew" and "predestined", read very differently across traditions. The Short rightly quotes only "to be conformed to the image of his Son". Keep it that way; note the difference in the description.
- **v005:** add a gentle pastoral line to the description for grieving viewers.
- **v006:** the Hebrew behind "Be still" can mean "let go, stop"; some translations say "Cease striving". Put it in the description (not on screen, since only WEB text is quoted).
- **All three:** the hook cards for v004 and v005 begin in lower case because the WEB excerpt does ("where two…", "all things…"). That is correct for a verbatim excerpt; keep the card text as is.

## Checked and fine
- **v004:** "a brother who wrongs you" fairly renders "If your brother sins against you" (18:15). The 18:16 quote is exact and shows the "two or three" link on screen, so the surprise is demonstrated, not asserted. No claim that "most people" misread it.
- **v005:** the verse is quoted whole, so its scope ("for those who love God…") is heard. "It's on mugs and sympathy cards" describes use without mocking it. "Christians often read it not as 'everything turns out fine'" reports a reading; it does not promise the viewer anything, and it does not say the verse isn't for them.
- **v006:** God is the speaker of 46:10 (the WEB marks it as direct speech), and the lead-in says so. "He makes wars cease" is God's action (46:8–9), correctly attributed. Both audiences of "Be still" (the nations, God's people) are named, which is where commentators differ.
- **Mix:** two New Testament verses and one Old Testament psalm (not a wisdom saying). No culture-war passages. Every quote has a spoken lead-in after the fixes, and no line promises what God will do for a viewer.
- **Production:** shot ideas keep Jesus at a distance or from behind, use no logos or readable modern text, and keep the first 10 s to clips.

## Applied (2026-12-08, draft 1 final)
The must-fix and all eight should-fix items are applied to `episodes/verse/v004.json`, `v005.json`, `v006.json` and `README.md`. `tools/scripture.py` reports 6 + 8 + 8 quotations verified verbatim.

- **v005 r3 (must-fix):** "Then Paul writes," applied as proposed.
- **v004 title, g2, g3, g4:** applied as proposed. In g2 the 18:16 token now starts at "that at the mouth…", with "bring others," as the spoken lead-in.
- **v005 r1, r2, r5:** applied as proposed.
- **v006 s4 and alternative title:** applied as proposed.
- **Length trims to stay at 95–105 words after the fixes:** v004 g1 "It's often said" → "Often said", "But look just before it" → "But look before it", g4 "Many readers link" → "Many link". v005 r4 "Many see the 'good' in the next verse" → "Many find the 'good' in verse 29", r5 "Many Christians read it, then," → "Christians often read it". None changes the meaning.
- **Optional items:** all description items (Deuteronomy 19:15, pastoral-safety line for v004, the manuscript note and the 8:29–30 note for v005, the grief line for v005, the Hebrew of "Be still" for v006) are added to the README's description notes. No on-screen changes, for length.
- **Word counts:** v004 105, v005 105, v006 105 (about 40 s each at 2.6 words/s). Re-time after narration against the 40 s ceiling. If a Short runs over, cut a hook sentence ("Often said at prayer meetings.", "It's on mugs and sympathy cards.", "It's often read as a call to quiet prayer.") rather than a hedge line.
