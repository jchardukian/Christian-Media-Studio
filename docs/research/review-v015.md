# Review: v015 (Luke 2:8–16, the shepherds; Christmas Day Short), DRAFT 1 → DRAFT 2, 2026-12-11

**How this review was done (read first).** The plan was an independent reviewer: a separate agent given only `episodes/verse/v015.json` and the WEB text of Luke 2:1–20. The session that produced v015 had no tool for starting a separate agent. So this is a **separate, adversarial second pass by the producer**, done against the script file and the WEB text only, before any money was spent. It is **not independent**. If the owner or the parent session wants a truly independent review, run one on `episodes/verse/v015.json` before posting. The script is cheap to change; the pictures are not.

**What was checked**
- `tools/scripture.py`: 15 quotations OK, before and after the fixes.
- I read Luke 2:1–20 (WEB) in full against every beat and every shot.
- Narration test ($0, Kokoro bm_george, the v011 settings):
  - Draft 1: 42.9 s.
  - Draft 2: 43.4 s.

## Verdict
**Ship with fixes.** The quotes are accurate, and the angle (who heard first) is different from v011's (the wise men). Nothing in it is denominational. Two of the shot prompts had errors that would have cost money: a wrong head count, and a "heavenly army" with nothing to stop the model drawing armour.

## Must-fix
| # | Item | Fix applied |
|---|---|---|
| R1 | n8 picture says "Exactly six people and one baby", but the shot has five people: Mary, Joseph and three shepherds. A wrong count invites an extra person. | "Exactly five people (Mary, Joseph and three shepherds) and one baby". |
| R2 | n7 "heavenly army": image models read "army" literally (armour, swords, helmets). That would be unscriptural in look and cartoonish. | Picture: "no armour, no helmets, no swords or weapons of any kind". Clip: "No armour or weapons appear." |

## Should-fix
| # | Item | Fix applied |
|---|---|---|
| R3 | h2 began mid-verse with a lowercase "an angel of the Lord…", straight after the hook. In the captions and the audio it starts abruptly. | "Then an angel of the Lord stood by them…" (+1 word). |
| R4 | h3 put the angel's words with no speaker. A listener who isn't watching can't tell who says "Don't be afraid". | "He said, …" (+2 words). It stands for "The angel said to them" and is noted in source_note. |
| R5 | h7 said "They [[came with haste]]", but the WEB text of 2:16 itself begins "They came with haste". | The quote is now "[[LUK 2:16\|They came with haste]]", and the label reads "They came with haste …". |
| R6 | The hook says "announced first to shepherds". Within Luke that is accurate: they are the first people told the birth has happened (Zechariah, 1:13, and Mary, 1:31, are told of births still to come). Matthew's wise men come later. Still, "first" should be sourced. | Kept, with a source_note. The description says "In Luke's account". |
| R7 | Titles must not promise an answer the Short doesn't give. For example, "Why were shepherds first?" would invite the popular claim that "shepherds were outcasts", which is debated and drawn from later sources. | No "why" title. Neither the narration nor the description says shepherds were despised or outcasts. Main title: a statement of the fact. |

## Checked and fine
- **Not in the narration:** "no room at the inn" (2:7), a star (Matthew 2), "sang" (Luke says "saying"), and any number of angels or of shepherds.
- **Inn and birthplace:** the description notes that the Greek word behind "inn" (kataluma) can mean a guest room. Shot n8 is the lower room of a stone house built against the hillside. That is a plausible reading, and the description says it is one reading, not the text.
- **Angel:**
  - no wings or halo;
  - clean-shaven, short hair, so it doesn't read as a stock Jesus figure (the v012 flaw);
  - the "glory of the Lord" is a light over the field, not a beam.
- **The baby:** a newborn sleeping in strips of cloth in a stone trough. His face may be shown (owner, 2026-12-09).
- **Shepherds:** three shown (young, old, a boy). This is illustration only; the text gives no number.
- **Hook strength:** the first spoken line is the hook ("Jesus' birth was announced first to shepherds on the night shift"), with a matching white label. The first shot is a moving face close-up.
- **Theology:** every claim about who Jesus is ("a Savior, who is Christ the Lord") is quoted from the WEB, not asserted in commentary. The close ("Good news for all the people, told first to the night shift") echoes 2:10. There are no promises to the viewer.
- **Length:** 43.4 s narrated. That is inside 35–50 s and in line with v011 (44.25 s).

## Independent review (separate reviewer, 2026-12-11)
A separate reviewer, arranged by the coordinating session, read v015 after the v1 build. It found **no must-fix items**. Everything below is applied at $0: no paid calls, and the fal cap stays at $36.78.

**Should-fix**
1. **h6: applied.** The line "Then [[LUK 2:13|a multitude of the heavenly army]]: …" now reads "Suddenly, [[LUK 2:13|a multitude of the heavenly army praising God and saying,]] [[LUK 2:14]]".
   - This is the verbatim WEB 2:13 excerpt, and the captions follow the narration.
   - The beat is 1.9 s longer. The edit absorbs it at $0: n6 runs at 0.85x and n2's unused tail at 0.9x, and n7 and the 2:14 card keep their timing against the words.
2. **n8, the kneeling and the head-cloth gesture: noted, not retaken.** Luke 2:16 says only that they came and found Mary, Joseph and the baby. Taking off a head covering is a Western custom.
   - A retake of the 10 s clip would cost $0.42, which is over the approved cap.
   - `sensitivity_note` now says the kneeling and the gesture are illustration.
3. **TikTok qualifier: applied** in v015.json and publish.md.
   - The caption now opens "In Luke's account, the first people told Jesus was born? Shepherds on the night shift."
   - The quote is lowercased: "…good news of great joy which will be to all the people."

**Nits: handled**
- **n8 head count:** the picture prompt's "Exactly five people" disagreed with what the clip shows. There is now an n8 `qc_note`, and `sensitivity_note` says the built clip shows more men arriving.
- **Spelling:** "Zechariah" is now "Zacharias" (the WEB spelling) in the h1 source_note.
