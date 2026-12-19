# race005 Short: publish notes

Scheduled 2026-12-14 (owner: "Yes"): YouTube Sun Jan 10 2027, 12 PM CT, post 6b2012525ba83063840dc003 (race005_short_yt_9e66fdcf.mp4, title "Paul Wrote 13 Letters, but Peter Is Named More #shorts"); TikTok Jan 10, 1 PM CT, post 6b20128d5ba83063840dea4f (race005_short_v3_0a3b9f4c.mp4). Jan 6 was skipped: it already had 2 posts per platform. TikTok master: `deliverables/review/videos/race005_short_v3.mp4` (Follow close: "Follow for more."; 3 chimes; real portraits on every single-person bar). YouTube: `deliverables/review/videos/race005_short_yt.mp4` (Subscribe close). `race005_short_v2.mp4` is superseded by v3 (same audio, but 9 names showed the code-drawn emblem); `race005_short_v1.mp4` is superseded (6 chimes).

The two older sections below describe earlier builds; their sha256 values are for files since replaced (current values: "Portraits + full re-render" at the end).

## YouTube version: Subscribe close (2026-12-14)
- **YouTube file:** `deliverables/review/videos/race005_short_yt.mp4` · sha256 `d8dc476667e5c0fa3392e7cdbfdec312e933443652d6a9eba363571497395e99` · 57.467 s
- Spoken close: "A new Bible race every Sunday and Wednesday. Subscribe to see the next one." End card: "A new Bible race / every Sunday / & Wednesday" + "Subscribe to see the next race".
- **TikTok uses the Follow master** `deliverables/review/videos/race005_short_v2.mp4` (sha256 `7ca571e98264c9b1`); do not post the _yt file to TikTok.
- Method: Frames 0-1525 and all audio before the last line are the base file's (frames 0-1499 stream-copied, bit-identical); the whole last beat was re-voiced (old close: 'Follow for more.') and the end card re-rendered from frame 1526; music re-faded to the new length, final 0.6 s audio fade-out. Chimes: 6 (unchanged).
- QC: decode errors 0, no freeze over 1 s, -14.2 LUFS, -1.5 dBTP, ASR hears "Subscribe to see the next one"; 1500/1500 (frames 0-1499, stream copy); frame 862: PSNR inf vs the old master. End-card contact sheet `deliverables/review/race005_short_yt_endcard_contact.jpg`.
- Note: race005 master predates the chime cap: it has 6 chimes (owner rule: 2-3). Fixed 2026-12-14: see "Chime cap" below.

## Chime cap (2026-12-14)
Owner asked to fix race005's chimes. Both files now have 3 chimes (0.30 s open, 18.75 s mid-race, 35.19 s final overtake), chosen by `tools/sfx_mix.py`'s cap; the whoosh of each dropped overtake chime goes with it, lead-change whoosh/thuds stay.
- Method: the old mixes were rebuilt bit-exact first (YouTube file: decoded audio identical; TikTok: build mix identical), then re-mixed with the cap and muxed onto the unchanged video stream (stream copy).
- `race005_short_yt.mp4`: sha256 `d8dc476667e5c0fa3392e7cdbfdec312e933443652d6a9eba363571497395e99`, 57.467 s, -14.2 LUFS, -1.5 dBTP, 0 decode errors.
- `race005_short_v2.mp4` (TikTok): sha256 `7ca571e98264c9b1abafb71b15d59296b985c142ea4b0debe99729dfbc2a9c2d`, 53.533 s, -14.2 LUFS, -1.5 dBTP, 0 decode errors.

## Portraits + full re-render (2026-12-14)
Owner approved about $0.72 for the 9 single-person names that showed the code-drawn "man" emblem (Pilate, Isaiah, Jonah,
Zebedee, Perez, Hezron, Amminadab, Nahshon, Salmon). Exactly 9 AI images at $0.08 were made (ledger tags `race005_<Name>`,
$0.72, no redos); all 9 passed the visual check, so every one-person bar now has a face. Details: `portraits/MISSING.md`,
`make_portraits.py`; contact sheet `deliverables/review/race005_portraits_sheet.png`. The emblem flag was removed for these 9 in
`entities.json`. Group bars (John, Simon, Herod, James, Joseph, Philip, Jacob, Mary) keep the group emblem. The new faces show on
the bars (the spotlight only shows the leader: David, Herod, John, Peter).

Both files were rendered in full with the current renderer (`episodes/race005/build_race.py short` + `tools/race/race.py`),
audio = the chime-capped mix (`tools/sfx_mix.py ... --events race --music_db -15`: 6 -> 3 chimes at 0.30, 18.75, 35.19 s),
atrim to the video length + 0.6 s fade-out, AAC 192k 48 kHz.

| File | Close | Duration | Loudness | True peak | Chimes | sha256 |
|---|---|---|---|---|---|---|
| `race005_short_v3.mp4` (TikTok) | "Follow for more." / card "Follow for more" | 53.533 s (1606 frames) | -14.2 LUFS | -1.5 dBTP | 3 | `0a3b9f4c47a83049138e44f18066c52fa68d79bd1bd4107a59761064ddf6e767` |
| `race005_short_yt.mp4` (YouTube) | "A new Bible race every Sunday and Wednesday. Subscribe to see the next one." / card "A new Bible race / every Sunday / & Wednesday" + "Subscribe to see the next race" | 57.467 s (1724 frames) | -14.2 LUFS | -1.5 dBTP | 3 | `9e66fdcfcf8ccefb534d9a95e7921a8ad8404f5f4d925ce6575420eb4ca956ad` |

- QC (both): decode errors 0; no freeze over 0.5 s (chart moves throughout, so the first-10 s and no-still-over-5 s rules hold);
  ASR of the close: v3 "... Peter wins by one. Follow for more."; _yt "... Peter wins by one. A new Bible race every Sunday and
  Wednesday. Subscribe to see the next one."
- v3 audio matches v2's capped mix (decoded difference 44 dB below the signal, AAC re-encode only).
- YouTube narration: only the last beat re-voiced (same voice and speed), all earlier samples identical to the TikTok narration.
- Contact sheets: `deliverables/review/race005_short_v3_first10s_contact.jpg`, `race005_short_v3_endcard_contact.jpg`,
  `race005_short_yt_first10s_contact.jpg`, `race005_short_yt_endcard_contact.jpg`.
- Do not post the _yt file to TikTok.
