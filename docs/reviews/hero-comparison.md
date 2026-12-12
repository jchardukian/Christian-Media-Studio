# Bounded hero-scene comparison (R5)

ChatGPT asked for this in PR #1 comment 7390148772, and the owner approved it on 2026-12-03: one scene only, $0, nothing bought, V3 preserved.

**Scene:** Anna's night close-up (ep001, about 40–52 s): she reads Leah's message, her face falls, a tear forms and rolls, and she closes her eyes.

Evidence is in `deliverables/review/hero_comparison/`:
- `hero_v3_vs_premium.mp4`: 12 s, left = V3, right = premium
- `hero_v3_vs_premium_still.png`
- `premium_frame_8_5s.png`
- `openweights_bg_plate_sd15.png`

## Routes tried

| Route | What it is | Cost | Result |
|---|---|---|---|
| **V3** (baseline) | The shared code-drawn character rig, in the episode's wide-to-medium shot | $0 | Readable acting, but small and simple. The face is a few shapes. |
| **A. Premium hand-authored illustration + hybrid motion** | A dedicated close-up "hero plate" of Anna, hand-authored as layered vector art (`episodes/_lab/hero_premium.js`, ~260 lines). Details below. | $0. Wholly original, owned outright. About 2 h to author, mostly reusable for other Anna close-ups. | **Materially better.** The face carries the emotion at full-screen size, the lighting tells the story, and the room has depth. |
| **B. Open-weights painted background** (Stable Diffusion 1.5, run locally on CPU) | A model-painted "storybook bedroom at night" plate, intended for behind rig characters | $0 cash, but 8 min per 768×512 image on this machine | **Rejected for now.** Reasons below. |

**What route A adds:**
- **Eyes:** shaped lids, lashes, irises with catchlights from the phone.
- **Face:** brows drawn with individual hairs, nose and lip modelling, warm skin-tone form shading, a welling and rolling tear.
- **Hair:** strands and a rim light.
- **Room:** layered with a moonlit window and city, curtain folds, a soft-focus shelf, a headboard and drifting motes.
- **Motion:** breath, saccades, blinks, lip tremble and parallax camera drift.

**Why route B was rejected:**
- It ignored "night": it painted a lilac daytime room with two inconsistent windows and a muddled bed.
- Its painterly texture clashes with the flat vector characters.
- It isn't consistent from shot to shot, and would need upscaling and several retries per plate.
- The license (CreativeML OpenRAIL-M) permits commercial use with use restrictions. Model-generated art also makes "original, human-directed" harder to argue for the channel's identity.
- A GPU and a stronger model might change this, but that means paid compute.

## Assessment

**What's better in the premium plate:**
- The face is about 6× larger on screen, with real eye and lid acting and a visible tear.
- The lighting motivates the mood: a cool phone glow from below and moonlight behind.
- The parallax and soft focus give it cinematic depth.

**What's still not premium:**
- The face is a little flat and geometric; it has no planes or turn.
- The hair is a block with strokes rather than shapes with flow.
- The hands are basic.
- A professional illustrator would design a more distinctive, appealing face.

**Self-estimate:** the plate is roughly a point above the V3 close-up on the owner's 10-point scale. It's still not studio-grade character design. Playback scoring stays human-gated.

## Recommendation: best route
1. **Adopt route A as the house approach for hero moments, at $0.**
   - Each recurring character gets a reusable close-up "hero rig" (Anna first; the king and the servants as needed).
   - It's used for the one to three emotional peaks per episode.
   - The shared V3 rig stays for wide and medium shots and crowds.

   This gets most of the visible gain without paying, and the hero rig is reused across shots and episodes. The authoring cost is about 2 h per character up front, then small per use.
2. **Paid art is not necessary to launch.** Consider it only if, after launch, analytics show retention problems tied to visuals, or the owner wants a more distinctive, ownable character look.
   - **Not an exact cost:** an exact cost needs quotes against a brief. I can write that brief for free.
   - **Published price ranges** for a freelance 2D character design sheet are about **$240–$2,000 per character**, and some artists charge about 2× for commercial use. That's from third-party pricing guides, unverified.
   - **For a core cast of 3–4 characters**, that's a one-off of roughly **$1,000–$8,000**. It's outside the monthly ceiling and needs its own owner decision.
3. **Drop the open-weights background route**, unless the owner later approves GPU compute for a different test.

## Not done
- No illustrator was contacted or hired.
- No assets were bought, and no paid generations were made.
- V3 is untouched.
- The premium plate is a lab file and is not cut into the episode.
