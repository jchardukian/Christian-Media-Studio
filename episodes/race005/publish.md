# race005 Short: publish notes

Unscheduled. TikTok master: `deliverables/review/videos/race005_short_v2.mp4` (Follow close: "Follow for more."; 3 chimes). `race005_short_v1.mp4` is superseded (6 chimes).

## YouTube version: Subscribe close (2026-12-14)
- **YouTube file:** `deliverables/review/videos/race005_short_yt.mp4` · sha256 `d8dc476667e5c0fa3392e7cdbfdec312e933443652d6a9eba363571497395e99` · 57.467 s
- Spoken close: "A new Bible race every Sunday and Wednesday. Subscribe to see the next one." End card: "A new Bible race / every Sunday / & Wednesday" + "Subscribe to see the next race".
- **TikTok uses the Follow master** `deliverables/review/videos/race005_short_v2.mp4` (sha256 `7ca571e98264c9b1`); do not post the _yt file to TikTok.
- Method: Frames 0-1525 and all audio before the last line are the base file's (frames 0-1499 stream-copied, bit-identical); the whole last beat was re-voiced (old close: 'Follow for more.') and the end card re-rendered from frame 1526; music re-faded to the new length, final 0.6 s audio fade-out. Chimes: 6 (unchanged).
- QC: decode errors 0, no freeze over 1 s, -14.2 LUFS, -1.5 dBTP, ASR hears "Subscribe to see the next one"; 1500/1500 (frames 0-1499, stream copy); frame 862: PSNR inf vs the old master. End-card contact sheet `deliverables/review/race005_short_yt_endcard_contact.jpg`.
- Note: race005 master predates the chime cap: it has 6 chimes (owner rule: 2-3). Kept unchanged here as asked; fix if race005 is scheduled.

## Chime cap (2026-12-14)
Owner asked to fix race005's chimes. Both files now have 3 chimes (0.30 s open, 18.75 s mid-race, 35.19 s final overtake), chosen by `tools/sfx_mix.py`'s cap; the whoosh of each dropped overtake chime goes with it, lead-change whoosh/thuds stay.
- Method: the old mixes were rebuilt bit-exact first (YouTube file: decoded audio identical; TikTok: build mix identical), then re-mixed with the cap and muxed onto the unchanged video stream (stream copy).
- `race005_short_yt.mp4`: sha256 `d8dc476667e5c0fa3392e7cdbfdec312e933443652d6a9eba363571497395e99`, 57.467 s, -14.2 LUFS, -1.5 dBTP, 0 decode errors.
- `race005_short_v2.mp4` (TikTok): sha256 `7ca571e98264c9b1abafb71b15d59296b985c142ea4b0debe99729dfbc2a9c2d`, 53.533 s, -14.2 LUFS, -1.5 dBTP, 0 decode errors.
