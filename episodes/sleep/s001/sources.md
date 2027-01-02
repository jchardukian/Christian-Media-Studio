# Sources (s001)

- Scripture: World English Bible, eBible.org `engwebp` edition (public domain), local copy `data/bible/engwebp_vpl.txt`. Every verse is inserted from it by `tools/scripture.py` and checked verbatim (`python3 tools/scripture.py episodes/sleep/s001/script.json`).
- Psalm headings (superscriptions printed inside verse 1 in this edition, e.g. "For the Chief Musician; on stringed instruments. A Psalm by David.") are not read: verse 1 starts at the first spoken words (excerpt tokens, still checked verbatim). Psalms with no heading start at verse 1 unchanged: 33, 43, 91, 113, 116, 146, 147.
- Original lines (not Scripture): the welcome ("Welcome. Settle in, and let your breathing slow. For the next hour, we'll rest in the Psalms, read slowly from the World English Bible. There's nothing you need to do now. Just rest.") and the closing line ("Rest now, and sleep in peace.").
- Voice: Kokoro TTS (Apache-2.0), voice bm_george, the channel's narrator. Music: original, composed in code (`tools/sleep/music_sleep.py`) and rendered with FluidSynth + FluidR3_GM (MIT soundfont). Picture: drawn in code (`tools/sleep/night.py`). Fonts: Nunito, Fraunces (OFL, `assets/fonts`).
