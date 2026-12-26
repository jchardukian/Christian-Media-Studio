# 24/7 music + scripture livestream — deferred design note (not implemented)

Status: **deferred** per pilot authorization. Nothing purchased, no streaming infrastructure built, no music generated for it.

## How it would reuse the pilot foundations
| Need | Reuse |
|---|---|
| Visuals | The same SVG engine (`engine/`) renders slow "ambient" environments already built for ep001: night window + stars, Galilee hillside at golden hour, field with flowers/birds, sunrise. Loop-able because every frame is a pure function of time (stars twinkle, motes drift, clouds/birds move). Long seamless loops (e.g. 20–60 min) can be pre-rendered once, so streaming needs no live rendering. |
| Scripture | `tools/scripture.py` + the public-domain WEB text. A scheduler picks passages (Psalms, Gospels, Proverbs), verifies them verbatim, and the existing scripture-card component overlays them on the loop. |
| Music | `tools/music.py` already composes original underscore and renders it through FluidSynth + an MIT-licensed soundfont: zero licence/Content ID risk. A catalog grows by varying keys, progressions, tempo and instrumentation. A better (still free/open) sample library would materially improve quality — see the pilot report. Livestream music should be **original only**; YouTube Audio Library tracks are not cleared for every livestream context and should not be relied on. |
| Narration | Optional short read scripture segments with the same local TTS (Kokoro, Apache-2.0). |

## Likely runtime architecture (when approved)
- Pre-render N loop files (1080p30, ~1–3 GB/hour at moderate bitrate) on existing hardware.
- Stream with `ffmpeg -re -stream_loop -1 … -f flv rtmp://a.rtmp.youtube.com/live2/<key>` from an always-on machine. The owner already has a Hetzner account; the smallest shared-vCPU instance handles copy-mode streaming (no re-encode) — a few EUR/month, to be priced and approved at the time. 
- Playlist/rotation script swaps loops + overlays the verse of the hour; health check restarts ffmpeg.
- Estimated incremental cost: one small VPS (~€4–8/month) + egress within the plan's included traffic (~6–8 Mbps × 730 h ≈ 2–2.6 TB/month — check plan allowance). Must be re-verified against current Hetzner pricing before approval.

## Open questions for later
- Whether 24/7 streams of mostly static loops count as "inauthentic content" for monetization — likely ineligible for ads if repetitive; treat the stream as audience-building, not revenue, until verified.
