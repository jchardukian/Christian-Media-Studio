#!/bin/bash
# Append the "you pick the next story" end card to the v6 long-form and Short (0.6 s dissolve; end-card audio laid over the tail).
set -e; cd "$(dirname "$0")/.."
fin(){ src=$1 card=$2 aud=$3 out=$4
  L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $src); OFF=$(python3 -c "print(round($L-0.6,3))"); MS=$(python3 -c "print(int(($L-0.6)*1000))")
  nice ffmpeg -v error -y -i $src -i $card -i $aud -filter_complex \
   "[0:v]settb=AVTB,fps=30[a];[1:v]settb=AVTB,fps=30[b];[a][b]xfade=transition=fade:duration=0.6:offset=$OFF,format=yuv420p[v];[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=1.4,adelay=$MS|$MS[e];[0:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[m][e]amix=inputs=2:normalize=0:duration=longest[aout]" \
   -map "[v]" -map "[aout]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart $out; }
fin build/v6/longform.mp4 ai/out/endcard_long.mp4 ai/out/end_audio_long.wav build/v6/longform_poll.mp4
fin build/v6/short.mp4 ai/out/endcard_short.mp4 ai/out/end_audio_short.wav build/v6/short_poll.mp4
for f in build/v6/longform_poll.mp4 build/v6/short_poll.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f) $(ffmpeg -i $f -af ebur128 -f null - 2>&1 | grep -A1 Integrated | tail -1)"; done
