# Verse Shorts v007–v010: draft 1 scripts (2026-12-09)

Scripts only. Nothing was spent and no paid APIs were called. Nothing is committed. The four files are untracked in `episodes/verse/`.

## Files
| File | Topic | Hook line (first sentence) | Words | Est. length |
|---|---|---|---|---|
| `/home/user/Christian-Media-Studio/episodes/verse/v007.json` | David: his brother and the king before Goliath (1 Sam 17:28–37) | "David's first giant wasn't Goliath. It was his oldest brother." | 121 | ~41.7 s |
| `/home/user/Christian-Media-Studio/episodes/verse/v008.json` | Jesus touches the leper (Mark 1:40–42; Lev 13:45–46) | "Jesus could have healed this man with a word. He touched him first." | 109 | ~37.6 s |
| `/home/user/Christian-Media-Studio/episodes/verse/v009.json` | The twelve scouts (Num 13–14) | "Twelve men saw the same giants. Ten came back terrified. Two came back ready." | 116 | ~40.0 s |
| `/home/user/Christian-Media-Studio/episodes/verse/v010.json` | Moses' five excuses (Ex 3:11–4:14) | "Moses gave God five excuses. Only the last one made God angry." | 120 | ~41.4 s |

- **How length was estimated:** at about 2.9 spoken words per second, the real pace of the built v004–v006 (116, 110 and 101 words gave 38.4, 40.6 and 34.9 s). At the README's 2.6 words/s the estimates are 41.9 to 46.5 s.
- **If a narration runs long:** the first cuts are v007 h3 ("But David had left the sheep with a keeper.") and v010's "No question this time, just: not me."
- **Endings:** each Short ends with a reflective question, then "Follow for more verses in context."

## Schema
- **Same as v004–v006:** `episode`, `working_title`, and `beats` (each with `id`, `scene`, `text` with `[[REF|excerpt]]` tokens, `kind` and `cards`). `tools/scripture.py` reads only these fields.
- **Added top-level fields:** `status`, `format`, `reference_pill`, `hook_title`, `characters`, `period`, `shots` (with `picture_prompt`, `clip_prompt`, `t_est` and `covers`), `shot_timing_note`, `publish` (YouTube title, alternative titles, description, hashtags, TikTok caption) and `sensitivity_note`.
- **Why the extra fields:** in v004–v006 the shots, titles and notes live in `ai/shots.py`, `publish.md` and the README. Here they are drafted inside the JSON so the parent can move them into those files. Picture prompts leave out shots.py's STYLE prefix, which is added in code.
- **Beat-level extras:** some beats have a `source_note` for spoken paraphrase. The episode's main verse card has `"main": true`, which mirrors the overlay's `main` flag. scripture.py ignores both.

## Scripture checks (tools/scripture.py, WEB engwebp): all PASS
- **v007 (6 checks OK):**
  - 1SA 17:28 "With whom have you left those few sheep in the wilderness? I know your pride and the evil of your heart"
  - 1SA 17:33 "You are not able to go against this Philistine"
  - 1SA 17:37 (whole verse, main card) "The LORD, who delivered me … out of the hand of this Philistine."
- **v008 (10 checks OK):**
  - LEV 13:45 "Unclean! Unclean!"
  - LEV 13:46 "He shall dwell alone. His dwelling shall be outside of the camp."
  - MAR 1:40 "If you want to, you can make me clean."
  - MAR 1:41 (whole verse, main card) "Being moved with compassion, he stretched out his hand, and touched him, and said to him, "I want to. Be made clean.""
  - MAR 1:42 "immediately the leprosy departed from him"
- **v009 (10 checks OK):**
  - NUM 13:27 "Surely it flows with milk and honey"
  - NUM 13:33 "We were in our own sight as grasshoppers"
  - NUM 13:30 "we are well able to overcome it!"
  - NUM 14:9 "the LORD is with us. Don't fear them."
  - NUM 14:24 (main card) "But my servant Caleb, because he had another spirit with him, and has followed me fully, him I will bring into the land into which he went."
- **v010 (16 checks OK):**
  - EXO 3:11 "Who am I"
  - EXO 3:12 "Certainly I will be with you."
  - EXO 3:14 "I AM WHO I AM"
  - EXO 4:1 "they will not believe me"
  - EXO 4:10 "I am slow of speech"
  - EXO 4:12 "I will be with your mouth"
  - EXO 4:13 (main card) "Oh, Lord, please send someone else."
  - EXO 4:14 "The LORD's anger burned against Moses"
- **Counts:** scripture.py counts each quotation twice, once for the narration token and once for the card, so the totals are 6, 10, 10 and 16.
- **Lead-ins:** every quote has a spoken lead-in, as the editorial framework requires.

**Spoken paraphrase (no token, no card, flagged in `source_note`):**
- v007 "But David had left the sheep with a keeper" (from 17:20).
- v010 "What if they ask your name?" (from 3:13).
- v010 "God gives him signs" (summary of 4:2–9).
- v010 "Yet God still sent him, with his brother Aaron beside him" (summary of 4:14–16 and 4:27–30).
- v009 "Joshua too" (from 14:30 and 14:38).

## Shots
- **Count and motion:** v007–v009 have 4 image-to-video clips each, and every shot is a moving clip with no stills, so the first 10 s are all clip.
- **v010 has 5 clips** (about $0.29 more). The five quick excuses would otherwise hold the bush for about 16 s. If spend should stay flat, this is the one to cut.
- **Long holds:** v007 h1 covers 0–14 s (a 5 s clip played forward, back and forward), and its notes give an optional 5th clip. v009 m4 holds about 19 s, but about 11 s of that is under the verse card.
- **Jesus (v008):** seen only from behind, over his shoulder, using ep004's reference sheet, never his face (as in v002 and v004).
- **God:** never depicted. v010's bush has clean flame only, with no face or figure and no smoke (house rule).
- **Leprosy:** shown as faint pale patches on one forearm, with no sores and no disfigurement. The Leviticus 13:45 details (torn cloak, loose hair, covered upper lip) are shown with dignity.
- **David:** shown as a youth. There is no Goliath, no battle and no blood.
- **Scouts:** the "giants" are small, distant human silhouettes on the city walls, with no Nephilim imagery.

## Judgment calls and open questions
1. **Series frame.** These are story Shorts, but they reuse the "VERSE IN CONTEXT" tag, a "THE VERSE" main card and the "Follow for more verses in context" end line, because endcard.js and verse_common.js are fixed. Should they get their own kicker and end line instead (for example "STORY IN CONTEXT")? The descriptions already say "one well-known Bible passage" instead of "verse".
2. **Hook titles are not quotes.** In v001–v006 the hook title is the famous verse. Here it is the spoken hook ("David's first giant / wasn't Goliath"; v009's "Same land. / Same giants. / Different eyes."). The `reference_pill` is a range (for example "Numbers 13–14").
3. **v007:** the narration never gives Eliab a motive. Jealousy after 16:6–7 is only pointed to in the description. To save words, the 17:33 quote stops at "this Philistine", so the "youth" clause is left out. "First giant" is a figure of speech.
4. **v008:**
   - "Could have healed him with a word" rests on Matthew 8:5–13, which the description cites.
   - The script does NOT claim the man was untouched for years, or that touching made Jesus unclean (Lev 5:3 makes that an inference).
   - The 1:41 variant ("moved with anger") is named in the description, along with a note that biblical leprosy is not Hansen's disease.
   - The 1:41 card contains nested curly quotes ("…said to him, "I want to. Be made clean.""). The overlay wraps cards in its own quote marks, so check how that renders.
5. **v009:**
   - "Ten" comes from 13:2 (one man per tribe) together with 14:6 and 14:38.
   - "the ten said" is how the narration attributes 13:33, which follows 13:31–32.
   - 14:24 names only Caleb, so the narration adds "Joshua too".
   - The outcome (forty years, and the plague in 14:34–37) is left out of the narration and pointed to in the description.
6. **v010:** "excuses" is our word; some readers say "objections" or see humility in 3:11. "No question this time, just: not me" is a reading of 4:13. The descriptions note both points.
7. **TTS check:** confirm that "LORD" is spoken "Lord" (as in v006), that "I AM WHO I AM" is not read as "A.M.", and how "Eliab" is pronounced. Use the ASR check after narration.
8. **Book names:** `tools/scripture.py`'s BOOK_NAMES has no 1SA, LEV, NUM or EXO entries, so `pretty_ref` would print the raw code. This does not matter in practice because the overlay files hard-code their display refs, but add them if anything uses `pretty_ref`. I did not edit the tool.
9. **Shot timing:** `t_est` cut times are estimates. Recompute them from the narration timings after the Kokoro pass.
10. **Originality:** the hooks for v007 and v009 are close to the "our angle" hooks drafted in the 12-09 scan (our own wording, not another creator's). None of the titles copy the scanned titles ("How X really/actually…" is avoided).
