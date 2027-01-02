#!/bin/bash
# ep001 Shorts 2 and 3: composite track + overlay + mix, then append the poll end card (same fin() as finish_v6.sh).
set -e; cd "$(dirname "$0")/.."
eval "$(sed -n '/^fin(){/,/movflags +faststart \$out; }/p' ai/finish_v6.sh)"
for n in ${@:-2 3}; do
  L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 build/short${n}_mix.wav)
  nice ffmpeg -v error -y -i ai/out/short${n}_track.mp4 -i ai/out/short${n}_overlay.mov -i build/short${n}_mix.wav -filter_complex "[0:v][1:v]overlay=format=auto,format=yuv420p[v]" \
    -map "[v]" -map 2:a -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -t $L -movflags +faststart build/v6/short${n}.mp4
  fin build/v6/short${n}.mp4 ai/out/endcard_short.mp4 ai/out/end_audio_short.wav build/v6/short${n}_poll.mp4
  echo "short$n $(ffprobe -v error -show_entries format=duration -of csv=p=0 build/v6/short${n}_poll.mp4) $(ffmpeg -i build/v6/short${n}_poll.mp4 -af ebur128 -f null - 2>&1 | grep -A1 Integrated | tail -1)"
done
