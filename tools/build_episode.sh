#!/usr/bin/env bash
# End-to-end build for one episode. Everything runs locally at $0 marginal cost.
# usage: tools/build_episode.sh episodes/ep001
set -euo pipefail
EP=${1:?episode dir}; cd "$(dirname "$0")/.."
B=$EP/build; mkdir -p $B deliverables
python3 tools/scripture.py $EP/script.json                       # verbatim scripture gate
python3 tools/narrate.py $EP --speed 0.98                         # long-form narration + timings
python3 tools/music.py $EP                                        # original underscore
python3 tools/sfx_mix.py $EP                                      # sound design + mix (-14 LUFS)
node engine/render.js --scenes ../$EP/scenes.js --timings $B/narration_timings.json --out $B/video_noaudio.mp4 --workers 4
ffmpeg -y -loglevel error -i $B/video_noaudio.mp4 -i $B/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart -shortest deliverables/longform.mp4
# Short (vertical)
python3 tools/scripture.py $EP/short.json
python3 tools/narrate.py $EP --script short.json --out short_narration --speed 1.06 --tight
python3 tools/align_words.py $B/short_narration.wav $B/short_narration_timings.json $B/short_words.json
python3 -c "import json;json.dump({'words':json.load(open('$B/short_words.json'))},open('$B/short_extra.json','w'))"
python3 tools/music.py $EP --timings short_narration_timings.json --out short_music.wav
python3 tools/sfx_mix.py $EP --timings short_narration_timings.json --narration short_narration.wav --music short_music.wav --out short_mix.wav --events short --music_db -15
node engine/render.js --scenes ../$EP/short_scenes.js --timings $B/short_narration_timings.json --extra $B/short_extra.json --w 1080 --h 1920 --out $B/short_noaudio.mp4 --workers 4
ffmpeg -y -loglevel error -i $B/short_noaudio.mp4 -i $B/short_mix.wav -map 0:v -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest deliverables/short.mp4
