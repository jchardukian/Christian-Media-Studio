# Independent review: "Paintings Explained" pilots a001 and a002 (2026-12-12)

Reviewer: independent; I did not make these videos. Method:
- frames at 1 fps over each whole video, at 4 fps over 0–10 s, and spot crops at 11.5–14.5 s (a001) and 14.8–22 s (a002);
- the working images (`img/painting.jpg`), `script.json`, `sources.md`, `publish.md`, `qc_v1.json` and `audit_motion_v1.txt`;
- WEB checked against `data/bible/engwebp_vpl.txt` (LUK 15:20, REV 12:1/4/5/9/14, PSA 2:9);
- an extra `freezedetect` pass (n=0.003, d=1.5 s) on both videos: no freezes.

## Verdicts
- **a001 (Rembrandt, Prodigal Son): FIX, then ship.** Accurate and well sourced. Four cheap visual fixes and one word change.
- **a002 (Blake, Red Dragon, Rev 12): MUST-FIX before posting.** The scripture and art claims are clean. But the hook (spoken "Christmas scene" plus the "A dragon at the birth" label over the painting) states the interpretation as fact. It also implies the sheet shows the birth, 18 s before the "INTERPRETATION" tag appears. This is a cheap text-only fix.

## Point-by-point
| # | a001 | a002 |
|---|---|---|
| 1 Accuracy | **FIX** (one word: "chest") | **MUST-FIX** (hook framing); otherwise PASS |
| 2 Hook | **FIX** (the opening picture is unreadable) | PASS on the picture; the label needs rewording (see 1) |
| 3 Look | **FIX** (frame edge, glow blobs, a late callout) | **FIX** (moon callout, card ghosting) |
| 4 Motion rule | PASS on the letter; see the honest note below | PASS on the letter; see the honest note below |
| 5 publish.md | PASS | **FIX** (one alt title, one causal line) |

## Findings
| Sev | Video | Time (s) | Issue | Suggested fix |
|---|---|---|---|---|
| MUST-FIX | a002 | 0–3 | Spoken hook: "There's a Christmas scene in Revelation". Reading the child as Jesus is asserted as fact; the label only comes at 21.4 s, and most Shorts viewers are gone by then. | Say: "Many Christians see Christmas in Revelation 12, and it has a dragon in it." Or: "Revelation has a birth scene, and it has a dragon in it." Re-run TTS and captions for h1 only. |
| MUST-FIX | a002 | 0–3 | The white hook label "A dragon at the birth" sits over the Blake woman. It reads as a claim that this sheet shows the birth, but per sources.md it shows Rev 12:12–14 (the winged woman, after the birth). | Use "Revelation 12: a birth and a dragon" or "Why is there a dragon?", which point to the text, not the painting. |
| FIX | a002 | 6.8–8.6, 35.4–36.8 | The "THE MOON" pill and ring sit on her skirt; no crescent is legible at that zoom. Viewers will not see "the moon under her feet". | Pull wider, so the hem and base are in frame, and anchor the ring on the lower arc under the skirt (where the NGA's "crescent moon" is). Otherwise drop the ring at 6.8 s and keep only the spoken line. |
| FIX | a002 | 15.3–15.7 | The 12:4 label fades out while an empty, translucent "THE VERSE" card box ghosts in over the dragon's head. Two overlays are briefly visible. This is the same overlap class as the v015 2:14/2:16 fix. | End the 12:4 label at its beat's end, and start the 12:5 card 0.15 s later. |
| FIX | a002 | 18.0–21.4 | `audit_motion_v1.txt` says "raised hand to her face", but the frames under the 12:5 card show the dimmed dragon's tail coils. The shot list and the render disagree, and nothing ties the picture to "she gave birth to a son". | Either re-aim the crop at her face and hand as listed, or fix the shotlist. Keep the dim. |
| FIX | a001 | 0–2.8 | The hook shot is an extreme close-up of the back of the son's head: a brown blur with no readable face, figure or context. "Why is his face hidden?" works only if you can see that a face should be there. | Open at mid-shot on the embrace (father's face plus the son's head), then push in to the "HIS FACE" ring by 2 s. The question then reads instantly. Swapping in the existing 2.8–4.5 s father-face shot first is also fine. |
| FIX | a001 | 13.4 (narr.) | "His face is pressed into his father's chest". The son kneels, and his head is against the father's body at waist/lap height, not the chest. | Say "pressed against his father" (same length), and update the description line to match. |
| FIX | a001 | 16.5–17.0, 19.5–20.5 | A drifting white light bloom lands on the son's face exactly at "HALF IN SHADOW" (which contradicts the line), and on the father's eye at "BLINDED BY TEARS". It looks like a lens smudge. | Keep the light/dust layer off faces, or cap its opacity at about 30% there. |
| FIX | a001 | 12.0–13.4 | The sandal shot runs past the bottom of the canvas: a dark band and a thin blue line (the frame edge) show at the bottom. | Raise the crop, or scale it up about 5% so the canvas fills the frame. |
| NIT | a001 | 10.3–12.0 | The "SHAVED HEAD" ring appears as the camera has already tilted down to the torn clothes, so it lands on the shoulders. | Start the ring 0.4 s earlier, or anchor it to the head and let it exit with the tilt. |
| NIT | a001 | 13.4 | The "ONE SANDAL OFF" ring is still fading over the cut into the face shot. | End the callout 0.2 s before the cut. |
| NIT | a002 | 27.9–30.9 | The Ps 2:9 label sits over a very dark, hard-to-read crop of the dragon's foot. | Lift exposure, or use the wing sweep for this beat. |
| FIX | a002 publish.md | — | Alt title "Revelation 12: The Birth, the Woman and the Dragon \| William Blake" implies Blake painted the birth. | Drop it, or use "…the Woman and the Dragon \| William Blake". |
| FIX | a002 publish.md | — | Description: "which is why Blake gives her wings" states Blake's intent as fact. No source says it. | "…the wings Blake gives her likely come from 12:14." |
| NIT | a002 publish.md | — | The YouTube title repeats the "Christmas scene" assertion. | Acceptable as a title only if the spoken hook is hedged. Otherwise: "Revelation 12 Has a Birth and a Dragon \| Blake #shorts". |

## Checked and fine
- **Scripture (both):** every quote is verbatim WEB. Ellipses are correct (Luke 15:20 starts mid-verse; Rev 12:1 and 12:4 are excerpts). Rev 12:5b and 12:9 are clearly paraphrase, not cards. Scripture cards and interpretation are kept apart. The ASR matches the script; the only difference in a002 is "twelve"/"12", which is harmless.
- **a001 art claims:**
  - "one of the last paintings" is supported (Durham via Wikipedia). The "1660s" plate covers both the Hermitage dating (1663–65) and the common one (c. 1668–69).
  - The Hermitage quote is correctly attributed.
  - The hands reading is attributed to "some writers".
  - "It could be anyone's" is spoken and tagged "ONE READING".
  - Shaved head, torn clothes and one sandal off all match the painting (checked on the frames: bare sole, with the sandal off behind it).
- **a002 art claims:**
  - Sun-like hair, the crescent moon and the wings are in the NGA description and visible on the sheet, except that the moon is not legible at the zoom used (see the fix above).
  - The narration never says the sheet shows the birth.
  - "INTERPRETATION" is both spoken and tagged.
  - There is no date-setting, and the description lists readings of the woman neutrally.
- **Credits:** both plates are correct: "Rembrandt · 1660s · The State Hermitage Museum" and "William Blake · c. 1805 · National Gallery of Art". The NGA accession number and CC0 status are documented. The a001 image route (Internet Archive copy of the GA&C zoom) carries the terms caveat already flagged in sources.md. I agree: swap to the Commons PD-Art file before posting if possible.
- **Look:** the format is consistent with the verse Shorts: the same kicker and reference pill, Nunito word captions with highlighted words, the cream "THE VERSE" card with a WEB footer, and a blurred end card. The cut-to-full-painting credit card on navy (a001 4.5–8 s, a002 31–34 s) looks premium. No text collisions with captions were seen. I saw no parallax tearing or doubled edges in the sampled frames. The parallax is also barely perceptible.
- **Loudness:** both −14 LUFS, −1.5 dBTP. There are no decode errors.

## Motion rule, honestly
- **Letter of the rule:**
  - Both pass. The audit finds 0 still frames in the first 10 s, and the longest still run is 0.10 s.
  - `freezedetect` finds nothing ≥ 1.5 s.
  - There are 5–6 cuts in the first 10 s, each with a push, pan or rotate plus a callout ring.
- **Weakest stretches:**
  - The longest perceptually low-motion stretches are under the dimmed verse cards: a001 28–39 s (about 9 s across 3 shots) and a002 15.5–21.4 s.
  - The background drifts and changes shot, so neither reads as a held still.
  - They are still the weakest moments. A slightly faster push (about 1.5×) under the card would help at no cost.
- **Would a viewer call the opening "animated"?**
  - No: they would call it a well-paced Ken Burns documentary, i.e. moving camera over a painting, not animation.
  - The 2.5D parallax is too subtle to change that impression.
  - That is the honest read, but it is also the genre that works: Memento's comparable Shorts are the same treatment. It is clearly more than a slideshow, because of the callouts, light and fast cuts.
  - If the owner reads the rule as "visibly animated", the brief's own $0.58 AI opening, or a stronger parallax on the hook shot only, is the escape hatch. I would not spend it until the pilots' retention data says the opening loses viewers.

## Recommendation
Ship both after fixes. All of them are $0 and change only text or overlays; nothing needs re-sourcing.
- **a002:** reword the spoken hook and the label (MUST-FIX), fix the moon callout and the card overlap, and edit two lines in publish.md. It is the stronger Short (vivid hook picture, a timely Christmas-week angle) once the hook stops asserting the interpretation.
- **a001:** reframe the 0–3 s hook shot (the biggest lever on retention), change "chest" to "against his father", keep the glow off faces, and hide the canvas edge at 12–13 s.
- **Then:** re-run qc.py and audit_motion.py, and spot-check the frames at the times listed above.
