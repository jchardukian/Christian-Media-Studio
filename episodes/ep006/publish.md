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
| Spin-off Shorts | `deliverables/review/videos/ep006_short1_v1.mp4`, `ep006_short2_v1.mp4` | built 2026-12-14 at $0, not scheduled; see Spin-off Shorts below |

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

## Spin-off Shorts (built 2026-12-14 at $0; owner approved and SCHEDULED 2026-12-14)

| Short | YouTube | TikTok |
|---|---|---|
| 1 Enoch (`ep006_short1_v1_5bfc7ebb.mp4`) | Fri Jan 1 2027 12 PM CT `6b1fff9f19a737144a6415d3` | Fri Jan 1 12 PM CT `6b1fffa219a737144a6415f4` |
| 2 Moses (`ep006_short2_v1_9427f290.mp4`) | Mon Jan 4 2027 12 PM CT `6b1fffa419a737144a641768` | Mon Jan 4 12 PM CT `6b1fffb44cf49780cd1223c2` |

Owner, in Studio once each Short is live: set its Related video to the ep006 long-form (public from Dec 30) and pin its pinned comment.

Both are $0 re-cuts:
- Kokoro **bm_george** narration at 1.13 (the verse Shorts' pace);
- owned clips (`episodes/verse/ai/clip/`) and the p000 pillars footage;
- ep006's Genesis 5 list and claim → verse → verdict card, redrawn for 9:16;
- verse Short look (series tag, hook title from frame 0, scripture cards, burned word captions) and the verse LIVE_END/END_DRIFT end card.

Build: `ai/shorts.py N words|track|finish`, overlay `ai/short_panels.js` + `ai/shortN_overlay.js`. QC: `ai/short_qc.py N` → `qc_shortN.json`. Narration/music/mix commands are in the `ai/shorts.py` docstring (`tools/sfx_mix.py --events ep006s --max_chimes 2`).

**Related video (both Shorts):** set it to the ep006 long-form "3 Men in the Bible Who NEVER Died? The Third Doesn't Hold Up". It is scheduled for Wed Dec 30 2026, 4:00 PM CT. YouTube only offers a public video as a Related video, so post these Shorts **on or after Dec 30**, or add the link once the long-form is live. Both Shorts end with "Follow for the full story", so they should not go out long before it.

### Short 1: Enoch (Genesis 5)
**Files:**
- `deliverables/review/videos/ep006_short1_v1.mp4` (33.6 s, 1080×1920, 30 fps)
- contact sheet `short1_contact.jpg`; QC `qc_short1.json`; script `short1.json`

**YouTube title:** 8 Lives in Genesis 5 End With "Then He Died." Enoch's Doesn't #shorts

Alternatives:
- Genesis 5 Repeats "Then He Died" 8 Times. Then Enoch #shorts
- The Man in Genesis 5 Who Didn't Die #shorts

**YouTube description:**
> Genesis 5 records nine whole lives, from Adam to Lamech, and eight of them end with the same words: "then he died" (Genesis 5:5, 5:8, 5:20, 5:27 and the rest). Enoch's doesn't: "Enoch walked with God, and he was not found, for God took him" (Genesis 5:24). Hebrews says he "was taken away, so that he wouldn't see death" (Hebrews 11:5). Even his son Methuselah, the longest life in the Bible, ends the same way: "nine hundred sixty-nine years, then he died" (Genesis 5:27). Noah's story goes on past chapter 5 (Genesis 9:29).
>
> Read the context: Genesis 5:1-32; Hebrews 11:5-6; Jude 14.
> Full video: 3 Men in the Bible Who NEVER Died? (linked above).
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Enoch #Genesis5 #Methuselah #Christian

**TikTok caption:** 8 lives in Genesis 5 end with "then he died." Enoch's doesn't: "God took him" (Gen 5:24). #Bible #Enoch #Genesis #BibleTok #Christian (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**Pinned comment (YouTube and TikTok):** Read Genesis 5 out loud and you hear it: "then he died", again and again. Then 5:24 breaks the pattern. Hebrews 11:5 says Enoch "had been well pleasing to God." Who's the other man the Bible says was taken? The full video checks every name people suggest.

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok). The narration voice is synthetic and the illustrations are AI-generated (clips and portraits reused from earlier videos; the pillars are a code-rendered 3D scene).

### Short 2: Moses (Deuteronomy 34)
**Files:**
- `deliverables/review/videos/ep006_short2_v1.mp4` (36.8 s, 1080×1920, 30 fps)
- contact sheet `short2_contact.jpg`; QC `qc_short2.json`; script `short2.json`

**YouTube title:** Moses Never Died? The Bible Says He Did #shorts

Alternatives:
- Did Moses Really Die? Deuteronomy 34 Answers #shorts
- Moses Lived 120 Years. Then This Verse #shorts

**YouTube description:**
> Some say Moses never died, for two reasons. First, his grave: "no man knows where his tomb is to this day" (Deuteronomy 34:6). Second, centuries later, "Moses and Elijah appeared to them talking with him" on the mountain with Jesus (Matthew 17:3). But the same chapter of Deuteronomy says it plainly: "So Moses the servant of the LORD died there in the land of Moab" (34:5), and "Moses was one hundred twenty years old when he died" (34:7). The mystery is his grave, not his death.
>
> Read the context: Deuteronomy 34:1-12; Matthew 17:1-9; Jude 9.
> Full video: 3 Men in the Bible Who NEVER Died? (linked above).
>
> The narration is a synthetic (AI) voice, and the illustrations are AI-generated. This video is for learning, not a substitute for your church; for personal questions, talk with a pastor, priest or counselor you trust.
> Scripture quotations are from the World English Bible (WEB), which is in the public domain.
>
> #Bible #Moses #Deuteronomy34 #Transfiguration #Christian

**TikTok caption:** Moses never died? Deuteronomy 34:5: "So Moses the servant of the LORD died there in the land of Moab." The mystery is his grave, not his death. #Bible #Moses #BibleTok #Christian #Deuteronomy (Synthetic voice; AI-generated illustrations; Scripture: WEB, public domain.)

**Pinned comment (YouTube and TikTok):** Deuteronomy 34:5-7 states Moses' death outright, at 120. Verse 6 adds that God buried him and no one knows where. Jude 9 even mentions a dispute over his body. So who does Scripture say was taken without dying? The full video checks Enoch, Elijah and the "third man" lists.

**AI label:** mark "altered or synthetic content: yes" (YouTube) and the AI-generated label (TikTok). The narration voice is synthetic and the illustrations are AI-generated.

### QC (both Shorts, v1)
- **File checks:** 0 decode errors; 0 freezes over 1 s (freezedetect −60 dB, d=1).
- **Loudness:** −14.2 LUFS, true peak −1.5 dBTP.
- **Chimes:** 2 each (the open, plus the main verse card: GEN 5:24 / DEU 34:5). The thuds on the stamps are not chimes.
- **Scripture gate:** passes (8 and 7 quotations).
- **Narration:** ASR of the final mixed audio 100% (87/87 and 98/98 words, numerals normalised). Whisper word alignment 93.0% / 96.9% exact (the misses are numerals).
- **Hook:**
  - the hook title is up from frame 0 over a moving clip;
  - Short 1: "Eight lives…" is spoken from 0.25 s, and the claim is complete at 3.9 s;
  - Short 2: "Moses never died?" is spoken from 0.25 s and complete at 1.8 s.
- **Motion:**
  - every shot is a forward clip at 0.85–1×, the pillars footage, or an animated code panel;
  - no ping-pong, loops or holds;
  - frame checks on the final video: 0 frozen runs ≥ 0.3 s, 0 repeated frames;
  - longest low-motion run: 0.5 s / 0.43 s.
- **Fixed in QC:**
  - ghosting on the slowed pillar shots (frame blending): they now repeat frames instead;
  - the series tag sitting on Methuselah's and Moses' portraits;
  - the "longest life" label covering the 969 plate;
  - the Methuselah stamp covering "GENESIS 5:27";
  - the hook wording "Eight lives in Genesis five…": ASR heard "Genesis, five end…", so it now says "Genesis chapter five".
- **Known minor issues:**
  - Short 2's Moses pillar shot is only 1.85 s of footage, slowed to 0.87×; by its end the camera is already moving off the "120".
  - Clip r8 (a man walking into the sunrise) closes both Shorts.
  - Short 1's dissolving portrait sits under the GEN 5:24 card's dimming.
- **Spend:** $0.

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
