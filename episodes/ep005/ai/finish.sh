#!/bin/bash
# ep005: composite track + overlay + burned captions + mix, append poll end card; Shorts the same without ASS (END_CARD / END_AUDIO override the Shorts' end card, e.g. the current poll for an extra Short). usage: finish.sh [long] [1] [2] [3]
set -e; cd "$(dirname "$0")/.."
source <(sed -n '/^fin(){/,/-movflags +faststart \$out; }/p' ../ep001/ai/finish_v6.sh)
for w in ${@:-long 1 2 3}; do
 if [ $w = long ]; then
  L=$(python3 -c "import json;print(json.load(open('build/narration_timings.json'))['duration'])")
  nice ffmpeg -v error -y -i ai/out/track.mp4 -i ai/out/overlay.mov -i build/mix.wav -filter_complex "[0:v][1:v]overlay=format=auto,ass=ai/out/subs.ass:fontsdir=../../assets/fonts,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -t $L -movflags +faststart build/v1/longform.mp4
  fin build/v1/longform.mp4 ai/out/endcard_long.mp4 ai/out/end_audio_long.wav build/v1/longform_poll.mp4; o=build/v1/longform_poll.mp4
 else
  L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 build/short${w}_mix.wav)
  nice ffmpeg -v error -y -i ai/out/short${w}_track.mp4 -i ai/out/short${w}_overlay.mov -i build/short${w}_mix.wav -filter_complex "[0:v][1:v]overlay=format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -t $L -movflags +faststart build/v1/short${w}.mp4
  fin build/v1/short${w}.mp4 ${END_CARD:-ai/out/endcard_short.mp4} ${END_AUDIO:-ai/out/end_audio_short.wav} build/v1/short${w}_poll.mp4; o=build/v1/short${w}_poll.mp4
 fi
 echo "$w $(ffprobe -v error -show_entries format=duration -of csv=p=0 $o) $(ffmpeg -i $o -af ebur128 -f null - 2>&1 | grep -A1 Integrated | tail -1)"
done
