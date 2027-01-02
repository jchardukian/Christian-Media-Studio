# christian-media-studio

Pilot production system for an (unnamed) illustrated Christian teaching channel.
**Status:** $0 pilot — one long-form episode + one Short. Nothing is published; no channel exists.

Start with **[docs/pilot-report.md](docs/pilot-report.md)**: deliverables, QC, cost/time report, and whether this quality can be reproduced economically.

## What's here
| Path | What |
|---|---|
| `engine/` | SVG + headless-Chromium renderer. `lib/core.js` (timeline, camera/parallax, grain), `lib/characters.js` (layered character rig: interchangeable poses + expressions, blink/breath), `lib/env.js` (environments + props), `lib/cards.js` (scripture cards, titles, captions), `render.js` (parallel frame renderer → ffmpeg) |
| `episodes/ep001/` | `script.json` (scripture as verified tokens), `scenes.js` (long-form scene plan), `short.json` + `short_scenes.js` (vertical Short), `thumbs.js`, `publish.md` |
| `tools/` | `scripture.py` (verbatim WEB lookup/verification), `narrate.py` (Kokoro TTS + timings), `music.py` (original underscore via FluidSynth), `sfx_mix.py` (procedural SFX + sidechain mix to −14 LUFS), `align_words.py` (Whisper word timings for captions + ASR check), `voice_compare.py` / `voice_metrics.py`, `build_episode.sh` |
| `data/bible/` | World English Bible (engwebp), public domain |
| `assets/fonts/` | Fraunces, EB Garamond, Nunito — SIL Open Font License |
| `docs/` | pilot report, editorial framework, ep001 review record, livestream plan |
| `deliverables/` | thumbnails (videos are delivered outside git: >100 MB) |

## Build
Requirements: Python 3.11+, Node 18+, Playwright Chromium, ffmpeg, fluidsynth + `fluid-soundfont-gm`.
```bash
pip install kokoro-onnx soundfile mido librosa faster-whisper scipy
# 3D pillar Shorts (tools/pillars/*.py) render in Blender 4.0.2 (Eevee, headless, no GPU). On Ubuntu 24.04:
#   apt-get install -y blender libegl1 libegl-mesa0 libgl1-mesa-dri libglx-mesa0 libgles2
#   (without the EGL/Mesa libs Blender exits with "Couldn't open libEGL.so.1"; "EGL_NOT_INITIALIZED" lines are harmless,
#   it falls back to surfaceless EGL). Check: blender --version -> 4.0.2. A 120 s Short at --scale 0.6 --samples 6 takes
#   ~2.5 h on 4 cores (two processes, each on half the frames). episodes/*/*/build/ is not in git: keep or rebuild it.
#   tools/align_words.py wants a mono 16 kHz wav (a 48 kHz stereo input blows up memory in librosa).
# Kokoro model files (Apache-2.0) into .cache/:
#   kokoro-v1.0.onnx, voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0)
tools/build_episode.sh episodes/ep001
```
