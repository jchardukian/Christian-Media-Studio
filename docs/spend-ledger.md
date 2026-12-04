# Spend ledger: Christian channel (The Bible, Lived)

This channel shares one fal.ai account with Son of a Story, by owner choice. Only this channel's spend is logged here. Prices are from fal's pages at the time of use.

| Date | Purpose | Model | Count | Unit price | Cost | Running total | Authorization |
|---|---|---|---|---|---|---|---|
| 2026-12-04 | $4 test: anna_ref.png | nano-banana-2 | 1 | $0.08 | $0.08 | $0.08 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: anna_a_reading.png | nano-banana-2/edit | 1 | $0.08 | $0.08 | $0.16 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: (HTTP 502, no output) (counted conservatively: unknown whether fal charged) | kling-video/v2.5-turbo/pro/image-to-video | 1 | $0.35 | $0.35 | $0.51 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: (HTTP 502 after 300 s, no output) (counted conservatively: the sync endpoint hit the proxy's 5-min limit; fal likely ran and charged it) | kling-video/v2.5-turbo/pro/image-to-video | 1 | $0.35 | $0.35 | $0.86 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: anna_clip.mp4 | kling-video/v2.5-turbo/pro/image-to-video | 1 | $0.35 | $0.35 | $1.21 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: cast_ref.png | nano-banana-2 | 1 | $0.08 | $0.08 | $1.29 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: king_a.png | nano-banana-2/edit | 1 | $0.08 | $0.08 | $1.37 | owner: "Approve $4 test" |
| 2026-12-04 | $4 test: king_clip.mp4 | kling-video/v2.5-turbo/pro/image-to-video | 1 | $0.35 | $0.35 | $1.72 | owner: "Approve $4 test" |

**Total for the $4 test: $1.72 of the $4.00 cap.** The two 502 rows are counted conservatively: the direct endpoint hit the proxy's 5-minute limit before the video finished, and fal may have charged for them. Video now goes through fal's queue. The machine-readable log is `episodes/_lab/ai_test/ledger.json`.
