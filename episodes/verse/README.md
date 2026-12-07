# Verse in Context: verse-explainer Shorts (draft series)

**Status:** DRAFT 1, scripts only, awaiting owner approval. Nothing narrated, generated or spent. The independent contextual review has not been run yet.

## Concept
The owner's idea (2026-12-07): a Shorts series that explains one well-known Bible verse or phrase per video, to build subscribers before long-forms have an audience. Each Short takes a verse people already search for and quote, and shows what it meant in its setting, fairly and briefly.

- **Length:** 25–40 s spoken (about 100 words at the narrator's pace).
- **Shape:** hook (the famous line, or a surprise about it) → the context in 1–2 verses → the verse itself → what it means in context, with debated points hedged ("many Christians read it…", "most readers take it…") → "Follow for more verses in context."
- **Fairness rules:** the same as the main channel (`docs/editorial-framework.md`): scripture only as verified WEB tokens, spoken lead-ins, no promises about what God will do for a viewer, and traditions' differences named briefly. The point is never "you've been reading it wrong, so it's useless"; it's "here's the setting, and here's why it still matters".
- **Series name (proposal):** "Verse in Context", posted on the same channel as The Bible, Lived.

## Scripts
| File | Verse | Working title | Words | Est. spoken | Scripture checks |
|---|---|---|---|---|---|
| `v001.json` | Jeremiah 29:11 | Jeremiah 29:11 Was First Written to Exiles. Here's Why That Matters | 102 | ~39 s | 8 OK |
| `v002.json` | Matthew 7:1 "Judge not" | 'Judge Not' Doesn't Mean What Most People Think | 107 | ~40 s | 8 OK |
| `v003.json` | Philippians 4:13 | Philippians 4:13 Isn't About Winning the Game | 106 | ~40 s | 8 OK |

Durations are estimated at ep004's pace (about 2.6 spoken words per second). If a narration test runs over 40 s, the first cut is the commentary line before "Follow for more".

Verify with `python3 tools/scripture.py episodes/verse/v00N.json`.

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
- v001 says the promise was first to exiles and that "many Christians" read it as a window into God's heart. It does not tell viewers it doesn't apply to them, since traditions differ on how far it applies.
- v002's MAT 7:16 is from a warning about false prophets, and the narration says so.
- v003 says Paul wrote "as a prisoner" (Philippians 1:13 mentions his bonds); it does not name the city, which is debated.
