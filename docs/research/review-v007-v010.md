# Independent review: Verse in Context v007–v010 (DRAFT 1 scripts), 2026-12-09

Read-only review. Nothing was edited, committed or paid for.

**How I checked:** `tools/scripture.py` passes on all four files (v007 6 OK, v008 10 OK, v009 10 OK, v010 16 OK). I also read the surrounding WEB text myself: 1 Sam 16:6–12 and 17:17–40; Lev 5:3 and 13:45–46; Mark 1:38–45; Num 13:20–14:38; Josh 14:7–10; Exod 3:10–15, 4:1–16 and 4:27. I compared against v004–v006, the README, publish.md, the 004–006 independent review and the viral-shorts scan.

**Word counts** (spoken text with the quotes expanded). The built v004–v006 ran at about 2.7–3.0 words/s, so these are estimated ranges:

| Short | Words | Est. spoken length |
|---|---|---|
| v007 | 121 | 40–45 s |
| v008 | 109 | 37–41 s |
| v009 | 116 | 39–43 s |
| v010 | 120 | 41–46 s, plus pauses after "One." "Two." and so on, so probably the longest |

## Summary
| Short | Verdict | In one line |
|---|---|---|
| v007 David / Eliab | **Ship with fixes** | Accurate, but the hook shot contradicts the text (David is holding the loaves he had already left behind, 17:22), the 14 s ping-pong hook clip will look reversed, and the brother thread is dropped halfway through. |
| v008 Mark 1 touch | **Ship with fixes (smallest)** | The strongest of the four. Make the payoff line say what the touch means, add Mark 1:44 to the description so "the law" isn't cast as the villain, and fix the "Leper" alternative title. |
| v009 Caleb & Joshua | **Ship with fixes** | Has a visual error (the crowd tears its clothes, but in 14:6 it is Joshua and Caleb who do). The close turns faith into "mindset" when the text contrasts self-sight with "the LORD is with us". 19 s final hold. |
| v010 Moses' five excuses | **Ship with fixes** | The hook "Only the last one made God angry" overstates the text, and "No question this time" is wrong (objections 3 and 4 are statements, not questions). Probably runs over 45 s. |

None needs rework. Every quote is verbatim WEB with a spoken lead-in, and every paraphrase is labelled in a source_note.

**Series-level should-fix.** All four closes use the same template: a reflective question to the viewer ("What has God already carried you through?", "Who around you…", "what do you see first?", "Which of the five…"). The 004–006 review already flagged a repeated payoff formula. Watched back to back, this one will be heard as a formula too. The v009 fix below removes one of the four questions. Keep the other three, but consider spacing them out across the release order.

**Series-level should-fix (ping-pong holds).** Several long holds reuse one 5 s clip played forward, back, forward, and their clip prompts ask for one-way actions: speaking, a head shake, eyes lowering, a smile or tears forming, turning a stone. Played backward, those actions look obviously reversed; a smile "un-forms", eyes rise. For any shot planned to hold more than about 6 s, either:
- write the clip prompt as ambient or symmetric motion (breeze, cloth, light, a slow camera push, steady breathing), or
- add a clip.

This applies to v007 h1, v008 k3, v009 m4 and v010 n2.

**Build note (no script change).** Follow the publish.md "…" convention on cards where the quote starts or ends mid-verse:

| Card | Where the "…" goes |
|---|---|
| 1SA 17:28 | Starts and ends mid-verse |
| 1SA 17:33 | Ends mid-verse |
| MAR 1:42 | Starts mid-verse |
| NUM 13:27, 13:30, 14:9 | Mid-verse |
| NUM 14:24 | Continues "His offspring shall possess it", so ends "…" |
| EXO 3:11 | "Who am I …" |
| EXO 3:12, 4:1, 4:10, 4:12 | Mid-verse |
| EXO 4:14 | Continues |

---

## v007: "David's First Giant Was His Own Brother" (1 Sam 17:28–37)
**Verdict: ship with fixes.**

The scripture is accurate. The angle is the scan's own and is not a copy: Jacob Coyne's Short is about the sling and the kill, and "the fights before the fight" is a common sermon idea, not one creator's storyline. Saul's doubt (17:33) and David's lion-and-bear answer (17:37) are quoted correctly.

1. **(Must-fix, visual accuracy) The h1 picture has David holding the loaves during Eliab's rebuke.** 17:22 says: "David left his baggage in the hand of the keeper of the baggage and ran to the army, and came and greeted his brothers". Eliab speaks after that (17:23–28). Viewers who know the chapter well do notice details like this. The same applies to the optional 5th clip ("David arriving at the camp with the loaves"): it is accurate for 17:20, but it sits under narration about Eliab overhearing, so it is the wrong beat.
   - **Replacement h1 picture_prompt** (change only these clauses): "…stands over his younger brother David (…plain wool tunic, shepherd's bag, empty-handed), glaring down at him with folded arms; David looks up at him, surprised and hurt; soldiers drawn up in battle lines on the slope behind, banners and tents further back, green hills. …"
2. **(Should-fix, visual) h1 holds 0–14.3 s as forward/back/forward.** The clip prompt is one-way action ("Eliab speaks sharply and shakes his head once… David… lowers his eyes"). Reversed, Eliab's mouth and David's eyes will look rewound, and this happens inside the first 10 s, where the owner's hook rule matters most. Adopt the 5th clip (+$0.29), with a different subject that fits the narration:
   - **New clip h1b, about 3.4 to 8.5 s** (under "Eliab hears David asking about…"). Picture: "David (same description, empty-handed) stands among three Israelite soldiers at the battle line, pointing down toward the valley as he asks them a question; behind him, a few paces away, his tall oldest brother Eliab (same description) turns his head toward them, frowning. Exactly four people in the foreground, all fully inside the frame." Clip: "David gestures toward the valley as he talks; the soldiers listen; Eliab slowly turns his head and frowns; banners stir in the wind."
   - **h1 clip_prompt:** "Eliab stands over David with folded arms and a stern face, breathing heavily; David looks up at him, hurt, standing still; banners and tent cloth stir in a light breeze. Nobody touches anyone." (Ambient, so it survives a reverse.) Use it 0–3.4 s and about 8.5–14 s.
3. **(Should-fix, hook/payoff) The hook promises the brother, but after one quote the brother disappears.** The payoff verse (17:37) is David's answer to Saul. The text has a short, striking answer to Eliab that the script leaves out: "What have I now done? Is there not a cause?" (17:29), and "He turned away from him toward another" (17:30). One line closes the brother thread and models a non-retaliating response, which also supports the family-conflict sensitivity aim.
   - **h3 replacement:** "But David had left the sheep with a keeper. He answers in one line, then turns away." (A paraphrase of 17:29–30; add a source_note. It is not a card.)
   - **Offset the length.** h2 lead-in: "Eliab hears David asking about Goliath, and his anger burns:" ("Goliath" is clearer than "the Philistine" for a newcomer). h6: "Only then did he face the giant. What has God already carried you through?" The net change is about +4 words, roughly 125 words or 42–45 s. If the TTS runs over 45 s, drop "in one line,".
   - **Visual for the new line.** It lands right after the keeper shot. Either let the h2 keeper clip run on, or (better, $0) design the h1b clip so its last 1.5 s shows David turning away from Eliab toward the soldiers, and cut back to that tail.
4. **(Should-fix, description accuracy)** "the text doesn't say why he was angry" is not quite right. Eliab states his own reason in 17:28: "for you have come down that you might see the battle". **Replacement:** "For background on Eliab, see 1 Samuel 16:6–7. Eliab gives his own reason in 17:28; the text doesn't say whether more lay behind it."
5. **(Minor, comment risk)** Some viewers will reply "his first giants were the lion and the bear", since 17:37 itself says so. This is acceptable as figurative framing and may even help comments. Keep the main title. The alternative "Before Goliath, David Had to Get Past His Brother #shorts" is the safer, literal option if the owner prefers.
6. **(Minor, visual)** h4 (David at the brook, 17:40) sits under 17:37 and the close. That is fine, but keep his staff beside him as the prompt says, and make sure no sword or armour appears (17:39, he takes Saul's off).

Titles, description, hashtags and TikTok caption otherwise fit the prior style and are not clickbait.

---

## v008: "Jesus Touched Him Before He Healed Him" (Mark 1:40–42; Lev 13:45–46)
**Verdict: ship with fixes (smallest list).**

The quotes are exact, and the order of events is right: in 1:41 he stretches out his hand, touches him, and speaks; in 1:42 the cure comes "when he had said this". The description's handling of the "anger" textual variant and of biblical leprosy is fair and accurate. "Could have healed him with a word" is supported by Matt 8:8–13, which is cited. The leprosy depiction is dignified and non-gory. Jesus is shown from behind only.

1. **(Should-fix, payoff clarity) "The touch came before the cure." states the order but not why it matters.** A newcomer may not connect it to the Leviticus cards. In this sequence Mark has Jesus touch the man while he is still unclean, and that is the point of the hook. **k5 replacement:** "Then, Mark says, [[MAR 1:42|immediately the leprosy departed from him]]. Jesus touched him while he was still unclean." (+3 words, about 112 in total; still within 41 s.) Do not add that Jesus "became unclean" (Lev 5:3 is debated in application, and the sensitivity note is right to leave it out).
2. **(Should-fix, fairness to "the law" / Jewish readers)** The structure "The law said… / Jesus touched him" can read as Jesus against the Law of Moses. But in 1:44 Jesus sends the man to the priest to "offer for your cleansing the things which Moses commanded". Christian commenters from several traditions (and Jewish viewers) would fairly point this out. A description fix is enough. **Add after the Leviticus sentence:** "Afterward Jesus sends him to the priest to offer what Moses commanded (Mark 1:44): the story ends by honoring the law, not dismissing it."
3. **(Should-fix, visual) k3 holds about 14 s (ping-pong) with "eyes fill with tears and a slow, amazed smile begins".** Reversed, the smile will visibly un-form. It is also the verse beat ("he stretched out his hand"), and the shot starts with the hand already resting. Split it (+$0.29):
   - **k3a** (under k3, the plea): "the kneeling man, close, lifts his open hands toward Jesus, whose back and shoulder fill the left edge of the frame; ambient breeze." Ambient clip.
   - **k3b** (under k4, the verse): picture "Jesus's right hand (seen from behind his shoulder, face not visible) reaching toward the man's shoulder, not yet touching". Clip: "Jesus's hand moves slowly forward and comes to rest gently on the man's shoulder; the man's face softens in wonder." Play it forward once and let the 1:41 card cover the remainder (no reverse).
   - If no budget: change the k3 clip_prompt to "The man looks up in still, wide-eyed wonder, breathing slowly; Jesus's hand rests on his shoulder; cloaks stir in the breeze. No hands move." That way the reverse is invisible.
4. **(Should-fix, wording consistency)** The sensitivity note says "leper" is avoided outside WEB quotes, but alternative title 2 is "Why Jesus Touched the Leper First". **Replacement:** "Why Jesus Touched Him First #shorts".
5. **(Optional, stronger close, text-based)** Mark 1:45 ends with the healed man spreading the news "so that Jesus could no more openly enter into a city, but was outside in desert places". That makes a striking, accurate bookend to "outside of the camp". Possible k6: "By the end of the chapter, Jesus is the one staying 'outside in desert places'. Who around you is living outside the camp?" (about +13 words, so about 45 s; only if you trim elsewhere). It is not required. Present it as what Mark says, not as a theology of "exchange".
6. **(Minor, QC)** k3 and k1 are close over-the-shoulder shots of Jesus. Check every frame for a head turn (Kling tends to turn heads in close shots), as with v002 b1.
7. **(Minor, originality)** Jacob Coyne's "How Jesus REALLY Healed The Leper" (4.5M) has unknown content, and "the touch" is the most common sermon point on this passage, so the two could converge. Our title, hook wording and Leviticus framing are our own, which is acceptable. If the owner can view that Short for free, a 30-second check that it isn't the same beat order (Lev 13 → plea → touch) would settle it.

---

## v009: "Twelve Men Saw the Same Giants. Only Two Were Ready" (Num 13–14)
**Verdict: ship with fixes.**

The quotes are exact and the attributions careful:
- 13:27 is said by "they";
- 13:33 is said by the ten (13:31–32);
- 14:9 is joint;
- "Joshua too" is backed by 14:30 and 14:38.

The Nephilim are avoided, which is good. Caleb's age (40, Josh 14:7) is right.

1. **(Must-fix, visual accuracy) The m3 picture puts "the necklines of their tunics torn (Numbers 14:6)" on the crowd.** 14:6 says Joshua and Caleb "tore their clothes"; the congregation was weeping and murmuring (14:1–2). **Replacement clause:** "Caleb (…ochre-yellow mantle, the neckline of his tunic torn) and Joshua (…dark blue mantle, the neckline of his tunic torn) stand on a low rock in front of a crowd of worried, weeping Israelite men and women…". Keep "no stones in anyone's hands" (14:10).
2. **(Should-fix, theology) The close "Different eyes. When you look at what's ahead, what do you see first?"** turns the story into a perception or mindset lesson. That is the motivational-speaker reading, and some Christian viewers criticise it, because the text's contrast is explicit: the ten measure the giants against themselves ("We were in our own sight as grasshoppers", 13:33), while Caleb and Joshua measure them against God ("the LORD is with us", 14:9; "followed me fully", 14:24). The replacement also removes one of the four "question to the viewer" closes.
   - **m5 replacement:** "Same land. Same giants. Ten looked at their own size. Two looked at who was with them." (18 words, about the same length.)
   - The hook title "Same land. Same giants. Different eyes." can stay: the close now explains the "different eyes".
3. **(Should-fix, misleading compression) "him I will bring into the land"** may sound immediate to a newcomer. In fact the whole generation turned back for forty years (14:33–34), and Caleb entered at 85 (Josh 14:10). The "ready" pair still had to wait decades, and leaving that out also hides the story's sharpest edge. **m4 tail replacement:** "…into which he went.]] Joshua too. Decades later, both did." (+4 words; Josh 14:6–14 is already in the description.)
4. **(Should-fix, visual) m4 holds about 19 s (the verse card, the close and the send) on one clip whose prompt is "a quiet, confident smile appears".** The smile reverses visibly. Two options:
   - (a) Make it ambient: "Caleb stands steady, breathing slowly as he looks over the land; his mantle stirs; morning light spreads across the valleys; the camera pushes in very slowly."
   - (b) Better, if the "Decades later" line is used (+$0.29): add m5, "Caleb at eighty-five (white beard, same ochre-yellow mantle, walking staff) standing in the hill country near Hebron's walls (Josh 14:10–13), calm and strong; breeze in the olive trees", from "Decades later" to the end.
5. **(Should-fix, hook clarity)** The on-screen hook title ("Same land. / Same giants. / Different eyes.") differs from the spoken first line ("Twelve men saw the same giants…"). Reading one line while hearing another splits attention in the first 3 s, which v001–v008 avoid. **Replacement hook title lines:** ["Twelve men saw", "the same giants"]. Move "Same land. Same giants." to the spoken close only.
6. **(Minor, visual)** m2 (the joyful grape cluster) runs under "But the ten said, 'grasshoppers'". The 13:33 card covers most of it. If the card leaves the frame visible, end the m2 segment at "But the ten said" and cut back to m1 (the scouts on the ridge, one stepping back) for the remainder ($0).
7. **(Minor, QC)** m1 asks for "a line of twelve scouts". Image models often miscount, and the narration says "twelve". QC the count. If it is wrong, crop so a few figures sit behind the rock line and the count can't be checked, rather than paying for a retake.
8. Title, description, hashtags and caption are accurate. "Only Two Were Ready" is supported by 13:30 and 14:6–9.

---

## v010: "Moses Gave God Five Excuses" (Exod 3–4)
**Verdict: ship with fixes.**

All 8 cards are verbatim WEB. The five objections (3:11, 3:13, 4:1, 4:10, 4:13) are the standard count. God is never depicted: the bush is clean flame, no smoke. Aaron's meeting at "God's mountain" (4:27) is shown correctly.

1. **(Must-fix, overstatement) The hook "Only the last one made God angry."** The text first mentions anger at 4:14. It does not say the first four did not provoke him, and many readers take 4:14 as cumulative. The narrator's "only" claims more than the text. The same applies to the YouTube title and the TikTok caption.
   - **n1 replacement:** "Moses gave God five excuses. God answered four. The fifth made him angry." (This still has the surprise, and it is exactly what the text shows.)
   - **Hook title lines:** ["Moses gave God", "five excuses"] (unchanged).
   - **YouTube title:** "Moses Gave God Five Excuses. The Fifth Made Him Angry #shorts".
   - **TikTok caption opening:** "Moses gave God five excuses. God answered four. The fifth made him angry. Exodus 3–4 in context. …"
2. **(Must-fix, inaccuracy) "No question this time, just: not me."** Only objections 1 and 2 are questions (3:11, 3:13). Objections 3 and 4 are statements with reasons ("they will not believe me…", "I am slow of speech"). What is actually different about 4:13 is that it gives no reason. **Replacement:** "No reason this time, just: not me." Also update the sensitivity note ("a request, not an objection with a reason", which is already the right idea).
3. **(Should-fix, length) 120 words plus five numbered pauses probably comes to 45–47 s**, over the target. Trims (with fix 1, the total is about 116 words):
   - **n4:** "Five. Moses says, [[EXO 4:13|Oh, Lord, please send someone else.]] No reason this time, just: not me. And [[EXO 4:14|The LORD’s anger burned against Moses]]." (Drops "Then" and "the text says"; the card marks the quote.)
   - **n5:** "God still sent him, with his brother Aaron beside him. Which of the five sounds most like you?"
   - If the TTS is still over 45 s, change "with his brother Aaron beside him" to "with Aaron beside him".
4. **(Should-fix, card density)** 8 cards in about 30 s, several on screen for under 2 s. "Who am I" and "I am slow of speech" are already spoken clearly, so they don't need a full-screen card that hides the clip and the series tag for a second each. Consider showing the four objections as small code-drawn lower-third quote chips (with the reference), and keep full cards for 3:14, 4:13 (THE VERSE) and 4:14. This costs $0. It makes the five-part structure easier to follow and keeps the clips on screen.
5. **(Should-fix, visual) n3 (the snake):** the prompt says the snake lies "where a shepherd's staff was thrown". The model may draw both a staff and a snake, and in 4:3 the staff became the snake. **Replacement clause:** "…a long brown desert snake lies on the sand in front of Moses (no staff anywhere in the frame); Moses (…) steps back startled…". Optional: make his motion "turns and hurries back a few steps" to match "Moses ran away from it" (4:3).
6. **(Minor, fairness)** "Excuses" is the common sermon word. Some Jewish and Christian readers see 3:11 as humility (compare Num 12:3). The description already says "objections" once. **Add:** "Some readers hear real humility in Moses' first question; we call them excuses for short." This is optional, but it heads off a predictable comment.
7. **(Minor, QC)** Three bush clips (n1, n1b, n2) share one setting. That is fine since the angles vary, but in QC make sure no face or figure forms in the flames in any frame. Keep the n2 flame steady under "anger burned" (no flare-up effect), which avoids depicting God's anger as a visual effect.

The original angle (the reluctant leader) is ours and differs from both Moses Shorts in the scan (the Red Sea mechanism; the staff sign label).

---

## Not flagged (checked and fine)
- Every quote has a spoken lead-in; paraphrases (1 Sam 17:20, Exod 3:13, "God gives him signs") are not on cards and are noted in source_notes.
- The first 10 s are all clips in all four; no stills anywhere.
- Jesus is never face-on (v008); God is not depicted (v007, v009, v010).
- No Goliath kill or beheading, no Nephilim speculation, and no sores in the leprosy shots.
- Periods: "Late Bronze Age" for Num 13 and Exod 3 covers both the early and late Exodus dates without taking sides.
- Character descriptions are consistent within each Short (David, Eliab, Saul; the man; Caleb ochre, Joshua blue; Moses, Aaron).
- Descriptions keep the synthetic-voice, AI-illustration, pastor/priest/counselor and WEB lines. Hashtags follow the prior pattern.
