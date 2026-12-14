# ep006: publishing materials

**Status:** v1 produced 2026-12-14 at **$0** (owner approved production at $0; outline `docs/research/longform-enoch-elijah-outline-2026-12-14.md`, title research `docs/research/never-died-titles-2026-12-14.md`). **Not uploaded, not scheduled.** The owner reviews the video first.

## Files
| Item | File | Notes |
|---|---|---|
| Master (upload this) | `build/v1/ep006_longform_master.mp4` | 1920×1080, 30 fps, H.264 CRF 18 + AAC 192k; git-ignored (too big) |
| Review copy | `deliverables/review/videos/ep006_longform.mp4` | 1280×720, under 100 MB, same edit |
| English subtitles | `publish/ep006_longform.en.srt` | upload as closed captions |
| QC summary | `qc.json`, contact sheet `qc_contact.jpg` | see QC below |
| Script | `script.json` (written by `ai/make_script.py`) | scripture gate: `python3 tools/scripture.py episodes/ep006/script.json` |
| Spin-off Shorts (drafts) | `short1.json`, `short2.json` | scripts only; not narrated or built |

Build: `ai/narrate.sh` (Kokoro bm_george, speed 1.0, TTS-only name fixes) → `tools/align_words.py` → `ai/pad_end.py` (8 s end-card tail) → `tools/music.py` → `tools/sfx_mix.py --events ep006` → `ai/build_track.py` (shots in `ai/shots.py`) → `ai/subtitles.py` → `ai/finish.py` (overlay `ai/overlay.js` rendered in 30 s chunks, composited, captions burned).

## Long-form
**Title (owner-approved):** 3 Men in the Bible Who NEVER Died? The Third Doesn't Hold Up

**Description**
> Hebrews 9:27 says "it is appointed for men to die once." Yet the Bible tells of two men whose stories end without a death. Popular lists add a third: usually Melchizedek, sometimes Moses or the apostle John. We check every one of them, verse by verse: what the text actually says, what it doesn't, and the honest questions that are still debated.
>
> 0:00 Who never died?
> 0:43 Genesis 5: "then he died"
> 1:50 Enoch walked with God
> 2:50 Elijah
> 3:10 Gilgal to the Jordan
> 4:03 The chariot of fire and the whirlwind
> 4:34 Fifty men search for three days
> 5:02 The third man?
> 5:17 Melchizedek
> 6:40 Moses
> 7:21 John
> 8:02 The scorecard
> 8:25 Honest questions: Elijah comes back
> 9:25 "No one has ascended into heaven"
> 9:51 A letter from Elijah
> 10:19 Walking with God
>
> Scripture quotations are from the World English Bible (public domain).
> Main passages: Genesis 5 (esp. 5:21–27), Hebrews 11:5, Jude 14, 2 Kings 2:1–18, Genesis 14:18–20, Hebrews 7:1–3, Psalm 110:4, Deuteronomy 34:5–7, Jude 9, John 21:20–23, Matthew 17:1–3, Malachi 4:5, Matthew 11:14, John 1:21, Luke 1:17, Revelation 11:3, John 3:13, 2 Kings 3:11, 2 Chronicles 21:12, 1 Corinthians 15:51–52, 1 Thessalonians 4:16–17.
>
> Notes on debated points (we present the main views and take no side):
> • Elijah's return: Jesus says of John the Baptist, "this is Elijah, who is to come" (Matthew 11:14), while John says "I am not" (John 1:21). Many read Luke 1:17 ("in the spirit and power of Elijah") as John fulfilling Elijah's role; others also expect Elijah himself to return. Revelation 11 does not name its two witnesses.
> • John 3:13 and Elijah's ascent: readings differ (no one has gone up and come back to reveal God as the Son has; Elijah was taken rather than ascending by his own power; and others).
> • 2 Chronicles 21:12, the letter from Elijah: some hold Elijah wrote it before he was taken; others that the reigns and events overlap more than a quick reading suggests.
> • Melchizedek: many read Hebrews 7:3 as describing what the Genesis record leaves out; some Christians hold he was an appearance of Christ. No verse says he was taken without dying.
> • "Double portion" (2 Kings 2:9): a common reading connects it with the firstborn's share (Deuteronomy 21:17).
> • The route map (Gilgal, Bethel, Jericho, the Jordan) is schematic, not to scale.
>
> Narration: synthetic voice. Pictures and animation: AI-generated clips and portraits from our own earlier videos, plus code-drawn graphics. Music: original.

**Tags:** men who never died, 3 men who never died bible, enoch, elijah, melchizedek, did moses die, enoch walked with god, elijah chariot of fire, taken to heaven without dying, hebrews 11 5, 2 kings 2, genesis 5, bible explained, bible study

**Settings:** category Education (27), not made for kids, **altered or synthetic content: Yes** (synthetic narration voice; AI-generated imagery). TikTok AI-generated label on if it is posted there.

**Pinned comment:**
> Which verse surprised you most? Ours was 2 Kings 2:11: the chariot of fire separates Elijah and Elisha, and it's the whirlwind that takes him up. If you hold a different view on Melchizedek, John 3:13 or Elijah's return, tell us which verses you'd point to. We read every comment.

**Thumbnail concept** (custom thumbnails need the channel's phone verification; until then pick a Studio frame):
- **Custom:** split frame on a dark sky with gold accents (the pillar look). Left: Enoch portrait with a gold "365". Right: Elijah with a fire whirlwind. Big text **"ONLY 2?"**; small text "never died". A faint, greyed Melchizedek crown icon with a **"?"** behind them. Nothing states "three" as fact.
- **Until then (auto/Studio frame):** about **4:11** (the separation graphic: Elijah and Elisha with the fire between them) or **8:20** (the scorecard with "TWO MEN, NOT THREE"). Avoid frames with a scripture card.
- End screen: the last 8 s (from about 10:56) is the end card; its lower half is left empty for YouTube end-screen elements (subscribe + one video).

## Scheduled (owner approved 2026-12-14: "Approved. Schedule whenever you think is best")
- **YouTube long-form:** Wed Dec 30 2026, 4:00 PM CT. Buffer `6b1ff65c689c97c3d54eaa26`. Regular video, Education, public, not made for kids, AI label Yes, notify subscribers on.
  - File: the 1080p master `ep006_longform_ad65ff66.mp4` on R2, sha256 `ad65ff66…` (the same as qc.json).
- **TikTok:** not posted. At 11:05 it is over TikTok's usual 10-minute upload limit; the spin-off Shorts cover TikTok.
- **Owner, in Studio once it's live:**
  - upload `publish/ep006_longform.en.srt`;
  - pin the pinned comment;
  - choose the thumbnail frame at about 4:11 or 8:20 (custom thumbnails need phone verification);
  - add the end screen.

## Spin-off Shorts (drafts, not built)
1. `short1.json`: **"Every Name in Genesis 5 Ends With 'Then He Died.' Except One"** (about 35 s; Enoch, from section 2).
2. `short2.json`: **"Moses Never Died? The Bible Says He Did"** (about 40 s; the third-man check, from section 4).
Both pass `tools/scripture.py`. Optional third from the outline (not drafted): "50 Men Searched 3 Days for Elijah" (2 Kings 2:16–18). Each would be a $0 re-cut (Kokoro narration, the same clips, pillars and code-drawn graphics) with at most 2 chimes.

## QC (v1, 2026-12-14)
Full numbers are in `qc.json`.
- **Master:** 11:05.2 (665.2 s), 1920×1080, 30 fps, 0 decode errors, 0 freezes over 1 s (freezedetect −60 dB), **−14.0 LUFS**, true peak **−1.4 dBTP**, LRA 1.5. SHA256 `ad65ff66194b…`.
- **Review copy:** 720p, 90.5 MB, 0 decode errors, 0 freezes, −14.1 LUFS, −1.2 dBTP. SHA256 `43316daa889e…`.
- **Motion:** the first 10 s are all clips. After that the longest near-still span is 4.7 s (6:18). Stills are Ken Burns by construction, and code-drawn panels drift slowly.
- **Scripture gate:** passes (68 quotations; Shorts 8 and 6).
- **Narration:** ASR 98.0% (1586/1618; the misses are mostly numerals; "Abram" is heard as "Abraham"). Word alignment 96.0% exact.
- **Sound:** 2 chimes in total (Hebrews 11:5 and 2 Kings 2:11).
- **Captions:** burned captions plus the .srt.
- **Contact sheet:** `qc_contact.jpg` (viewed).
- **Fixed in QC:**
  - empty panels at 0:43 (Genesis list) and 5:03 (third man);
  - 9 sub-3-second freezes on graphic panels;
  - an 8 s still on the Genesis 5:23–24 card.
- **Known minor issues:**
  - the 2 Chronicles 21:12 card briefly covers the timeline labels (10:01–10:04);
  - the 2 Kings 2:2 card covers Elisha's eyes in one close-up.
- **Spend:** $0. No ledger line was added, because `docs/spend-ledger.md` lists paid spend only.
