# pillars_p006_covenant: sources

"What was inside the Ark of the Covenant?" A $0 3D Short (Blender, code-drawn, no AI pictures), ~2 min: the **length test** from `docs/research/virality-deep-dive-2026-12-16.md` §5 rank 3 (500K+ small-channel Bible Shorts cluster at ≤25 s or 90–180 s; ours had all been 36–59 s). Angle T8 in that doc. Restructured on 2026-12-16 to the checklist in `docs/research/why-they-went-viral-2026-12-16.md` §4 (question at 0 s, answer held to the last third, second open loop at the midpoint, a line turned to the viewer). Pairs with v020 (Aaron's rod, Jan 14).

**Accuracy fix (lead, 2026-12-16):** the hook no longer says three things were "inside" and two "went missing". It now keeps what is documented apart from what is not: "Hebrews lists three things kept with the Ark of the Covenant. By Solomon's day, only the tablets were inside. What happened to the other two?" The payoff says the Bible never says ("The manna and the rod weren't in it. What happened to them? The Bible never says. Every answer you've heard is a guess."), and the close is "Whatever became of the jar and the rod, the words on those tablets survived." The four changed lines were re-voiced and placed at the same start times as before, so the picture is unchanged.

**Hook rework (2026-12-17, owner: weak hook):** c1 is now "The Ark of the Covenant held three things. By King Solomon's day, two of them were gone. So which two? And where did they go?" from 0.05 s; frame 1 "THE ARK HELD 3 THINGS. / WHERE DID 2 GO?". "Held" rests on Hebrews 9:4 ("in which was"); "gone" is gone from the ark, per 1 Kings 8:9; where they went is still left open (c14), and the "before the Testimony" detail (Exodus 16:33–34, Numbers 17:10) is still said in c11. ("Which two?" alone was heard by ASR as "Which toe", so it is "So which two?".) Build: `build/c1_script.json` narrated alone (`tools/narrate.py --script build/c1_script.json --out c1_raw --speed 1.12 --tight --pause_sentence 0.25 --tail 0.3`), placed by `rehook_audio.py` (c1 at 0.05 s, c2 moved 9.14 → 8.70 s; c3 on untouched); words re-aligned for 0–11.8 s only; `sfx_mix.py` re-run; frames 1–361 re-rendered (`--from 1 --to 361 --step 2 --scale 0.6 --samples 5`) and `long_finish.py --crf 21 --base <first-cut master> --upto 358` draws frames 1–358 fresh and copies the rest from the first cut (one more generation of encode for those frames).

## Scripture (explicit text)
Every quote was checked against the World English Bible (`data/bible/engwebp_vpl.txt`) with `tools/scripture.py` on 2026-12-16 (`OK: 8 scripture quotations verified verbatim`, both `script.json` and `script_tt.json`). Each card was also checked by hand as an exact substring of the verse (the Hebrews 9:4 card starts with "…" and quotes from "in which was").

| Ref | WEB text (used part) | Where used |
|---|---|---|
| Exodus 25:10 | "Its length shall be two and a half cubits, its width a cubit and a half, and a cubit and a half its height." | Narration + card |
| Exodus 25:11–13, 17–20 | gold inside and out, gold molding, four rings in its four feet, poles of acacia overlaid with gold, mercy seat, two cherubim of hammered gold, wings spread upward, faces toward one another | Commentary ("Acacia wood covered with gold … two golden cherubim, wings spread upward"); the model |
| Hebrews 9:4 | "…in which was a golden pot holding the manna, Aaron’s rod that budded, and the tablets of the covenant" | Narration + card |
| Exodus 16:4, 16:33–35 | "I will rain bread from the sky"; a pot of manna "to be kept throughout your generations"; "laid it up before the Testimony"; "ate the manna forty years" | Commentary on the manna; chip "EXODUS 16:34 · NUMBERS 17:10: “BEFORE”" |
| Numbers 17:2, 6, 8, 10 | twelve rods, Aaron's among them; "sprouted, budded, produced blossoms, and bore ripe almonds" "on the next day"; "Put back the rod of Aaron before the covenant" | Commentary on the rod ("the one rod of twelve … overnight") |
| Exodus 34:1, 28; Deuteronomy 10:1–5 | the second set of tablets after Moses broke the first; "the ten commandments"; "put the tablets in the ark" | "the second set, with the Ten Commandments" |
| 1 Kings 6:1, 6:38, 8:2, 8:6 | temple begun in the 480th year after the exodus, built 7 years; ark brought into the inner sanctuary | "about five hundred years later" (480 + 7 + the dedication; the items were laid up in the wilderness years, so ~490–500) |
| 1 Kings 8:9 (and 2 Chronicles 5:10) | "There was nothing in the ark except the two stone tablets which Moses put there at Horeb" | Narration + card (the reveal) |
| 1 Samuel 4:11 | the ark was captured | Background only (cut from the narration in the trim) |
| Jeremiah 3:16 | "they will no longer say, ‘the ark of the LORD’s covenant!’ … nor will another be made" | Description only |
| Revelation 11:19 | "God’s temple that is in heaven was opened, and the ark of the Lord’s covenant was seen in his temple." | Narration + card ("In John's vision") |
| Exodus 20:1–17 (Deuteronomy 5) | the Ten Commandments | Closing line "You can still read them today, in Exodus twenty"; chip |

**"Before" vs "in":** Exodus 16:34 and Numbers 17:10 say the jar and the rod were laid up *before* the Testimony/covenant; Hebrews 9:4 says the ark "in which was" the pot, the rod and the tablets. The narration states both and says "Readers explain that in different ways" (proposals include: they were placed inside at some point; Hebrews describes the ark together with what belonged to it). The scene shows them being set down in front of the ark, then back inside, as an illustration of the two wordings, not a claim about history.

**"Last time the Bible mentions the ark":** Revelation 11:19 is the last mention in canonical book order (Hebrews 9:4 is earlier). Said as "In John's vision".

**What happened to the pot and the rod, and to the ark:** not recorded. Narration: "The Bible never says. Every answer you've heard is a guess." and "Its fate isn't recorded. Traditions say it was hidden, or taken to Babylon, or to Ethiopia. None can be confirmed." (Hidden: 2 Maccabees 2:4–8, in Catholic and Orthodox Bibles, not Protestant ones; Babylon: inferred by some from 2 Kings 25 / 2 Chronicles 36:18; Ethiopia: the Kebra Nagast tradition of Aksum.) The last Old Testament historical mention is 2 Chronicles 35:3 (Josiah).

## The cubit (stated on screen)
- 2½ × 1½ × 1½ cubits at a common cubit of **18 in (45.7 cm)** = 45 × 27 × 27 in = **3.75 × 2.25 × 2.25 ft** (1.143 × 0.686 × 0.686 m). Said as "about three and three quarter feet long, and two and a quarter feet wide and high", chip "1 CUBIT ≈ 18 IN (45.7 CM)", labels "≈3¾ FT" / "≈2¼ FT".
- Checked twice: 2.5 × 18 = 45 in = 3.75 ft; 1.5 × 18 = 27 in = 2.25 ft; 45 × 2.54 = 114.3 cm; 27 × 2.54 = 68.6 cm.
- "Below a six-foot man's waist": 27 in against a 6-ft man's waist height of roughly 40–43 in (about 0.55–0.6 of stature); the box alone, without the lid and cherubim, which the text does not give a height for.
- Sources: ISBE "Cubit"; Wikipedia "Cubit" (accessed 2026-12-15 for p003).

## What is illustration (not claimed)
- The cherubim's bodies and wing shape (the text gives hammered gold, two, at the ends, wings spread upward, facing each other); the molding, feet and rings' exact form; the pole length.
- The jar, the rod (its leaves, blossoms and almonds are drawn from Numbers 17:8) and the tablets' size and grooves (no letters are shown).
- The rooms: a blue/purple/scarlet veil (Exodus 26:31), a gold-panelled cedar temple wall (1 Kings 6:15–22), a bright "heaven" for Revelation 11:19.
- Lid opening, items moving out and back, the two items fading: visual devices.

## Build ($0, all local)
1. `python3 tools/scripture.py episodes/pillars/p006_covenant_ark/script.json` (and `script_tt.json`)
2. `python3 tools/narrate.py episodes/pillars/p006_covenant_ark --out short_narration --speed 1.12 --tight` (Kokoro bm_george, as p004); TikTok: `--script script_tt.json --out short_narration_tt` (only the last line differs: "Follow for the next one.")
3. `python3 tools/align_words.py short_narration.wav short_narration_timings.json short_words.json` in `build/` (and the `_tt` pair)
4. Timings copies with the SFX cues (`build/short_timings_sfx[_tt].json`, "ark_sfx": whoosh + thud at 0, a whoosh on each cut, the lid and the heaven change; chimes at 21.0 s "three and three quarter feet", 80.65 s 1 Kings 8:9, 109.3 s Revelation 11:19); narration padded to 126.3 s
5. `python3 tools/music.py episodes/pillars/p006_covenant_ark --timings short_timings_sfx.json` (original, FluidSynth: claim-free, required for Shorts over 60 s)
6. `python3 tools/sfx_mix.py episodes/pillars/p006_covenant_ark --timings short_timings_sfx.json --narration short_narration_pad.wav --events ark` (and `_tt` → `mix_tt.wav`)
7. `blender -b -P tools/pillars/covenant.py -- episodes/pillars/p006_covenant_ark/data.json FRAMES --step 2 --scale 0.6 --samples 5` (every other frame, 648×1152, two halves in parallel)
8. `python3 tools/pillars/long_finish.py episodes/pillars/p006_covenant_ark FRAMES deliverables/review/videos/pillars_p006_covenant.mp4 --variant yt` (and `--variant tt`); the missing in-between frames are 50/50 blends of their neighbours (held across camera cuts)
9. QC: `tools/pillars/qc.py`, `tools/pillars/asr_check_long.py` → `qc.json`

The frames are deleted after the encode to save disk; the build is deterministic.
