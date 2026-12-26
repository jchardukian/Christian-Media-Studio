# Editorial framework

Applies to every episode. The owner is not expected to supply theological expertise; these rules are enforced by tooling and a separate review pass.

## Scripture
- Translation: **World English Bible, engwebp edition** (eBible.org; public domain; uses "the LORD"). Local text: `data/bible/engwebp_vpl.txt`. If the text is quoted verbatim it may be called "World English Bible" (eBible.org's only request).
- Scripts never contain hand-typed scripture. Quotes are tokens — `[[MAT 18:22]]` or `[[ROM 12:18|exact excerpt]]` — resolved from the local file. `python3 tools/scripture.py <script.json>` fails the build if any excerpt or on-screen card is not a verbatim substring of the cited verse(s).
- Every quotation shown on screen is set on a paper "scripture card" in serif italic with book/chapter/verse and "WORLD ENGLISH BIBLE". Commentary is never set in that style.

## Separating scripture, context and commentary
- Each beat carries `kind`: `scripture`, `context` (historical background) or `commentary` (application/interpretation).
- Spoken quotes get a spoken lead-in ("Jesus answers…", "As Colossians puts it…") so listeners can tell them apart without the picture.
- Historical numbers are hedged ("roughly", "about") and sourced in `publish.md`.

## Contextual review (separate pass)
- After scripting, an independent reviewer (a fresh model instance given only the script and the scripture tool, not the writer's reasoning) reads every cited passage in its surrounding context and flags overreach, proof-texting, disputed claims, pastoral-safety risks and attribution issues, with must-fix / should-fix / optional severities.
- All must-fix and should-fix items are applied before narration. The ep001 record is `docs/editorial-review-ep001.md`.

## Tone and scope
- Broadly accessible across Catholic, Orthodox, mainline and evangelical audiences. Avoid disputed topics (eschatology, sacramental theology, gifts, women in ministry, politics) in early episodes.
- When traditions differ, say so briefly ("Christians have thought carefully about how these fit together. A common way to understand it…").
- No promises about what God will do for an individual viewer. Invitations ("maybe take one minute today") instead of guarantees.
- The narrator is never presented as a pastor, theologian or authority. Description states the voice is synthetic and points viewers to a pastor/priest/counselor.
- Illustrative characters (e.g. Anna) are flagged as illustrative in narration ("a woman we'll call Anna") and in the description.
- Pastoral safety: topics involving harm must state that forgiveness/obedience does not mean remaining unsafe, and must not discourage truth-telling or seeking protection.
- Depictions of Jesus: shown from behind or at a distance, no detailed face (respects traditions uneasy with depictions; also avoids "uncanny" close-ups).
