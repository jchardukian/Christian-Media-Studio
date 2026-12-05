# Cheaper video model test (2026-12-05)

**Owner:** "open to seeing the cheaper option video model if quality is still high and consistent".

**Prices:** checked on fal's model pages on 2026-12-05.

## Setup
- **Same start image and prompt** as the ep001 Kling Standard clips:
  - `c4`: two men, a grab. The hard case for faces and hands.
  - `st1`: Anna journaling. The calm case.
- **Compare:** `model_compare.mp4` (side by side) and `compare_frames.jpg`.

| Model | Endpoint | Price, 5 s | Result |
|---|---|---|---|
| Kling 2.5 Turbo Standard (current) | `fal-ai/kling-video/v2.5-turbo/standard/image-to-video` | $0.21 | The action plays out; faces stay stable; the painted look is kept. |
| LTX 13B 0.9.8 distilled, 720p | `fal-ai/ltxv-13b-098-distilled/image-to-video` | $0.10 (2¢/s, 121 frames) | **Not adopted.** Weaker prompt following: he lets go of the grab early. The style drifts: darker, harder lines than the painting. |
| MiniMax H3 Max Turbo, 768p | `minimax/h3-max-turbo/image-to-video` | $0.20 (4¢/s) | Close to Kling: the action holds, it's crisp, and the style is kept. **Not cheaper**, so it's a backup if Kling ever fails or gets pricier. |

**Not tested:**
- PixVerse v5 at 720p ($0.20) and Hailuo-02 at 768p (about $0.225): no saving.
- Wan 2.2/2.5 (≥ $0.40): more expensive.

## Decision
- Stay on Kling Standard.
- The only real saving is LTX at half price, and it loses the consistency the owner asked for.
- **Test spend:** $0.40, in `episodes/ep001/ai/ledger.json` as kind `test`.
