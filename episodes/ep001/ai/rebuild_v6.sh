#!/bin/bash
# Rebuild the long-form after the targeted motion pass: affected scenes, join, overlay, end card, review copy.
set -e; cd "$(dirname "$0")"
python3 build_track.py --only night title choke contrast handover step2 cross --final > track.log 2>&1
cd ..
nice ffmpeg -v error -y -i ai/out/track.mp4 -i ai/out/overlay.mov -i build/mix.wav -filter_complex "[0:v][1:v]overlay=format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -t 599.444 -movflags +faststart build/v6/longform.mp4
source <(sed -n '/^fin(){/,/-movflags +faststart \$out; }/p' ai/finish_v6.sh)
fin build/v6/longform.mp4 ai/out/endcard_long.mp4 ai/out/end_audio_long.wav build/v6/longform_poll.mp4
echo "final $(ffprobe -v error -show_entries format=duration -of csv=p=0 build/v6/longform_poll.mp4) $(ffmpeg -i build/v6/longform_poll.mp4 -af ebur128 -f null - 2>&1 | grep -A1 Integrated | tail -1)"
cd /tmp/claude-0 && nice ffmpeg -v error -y -i /home/user/Christian-Media-Studio/episodes/ep001/build/v6/longform_poll.mp4 -c:v libx264 -b:v 1100k -preset slow -pass 1 -an -f null /dev/null && nice ffmpeg -v error -y -i /home/user/Christian-Media-Studio/episodes/ep001/build/v6/longform_poll.mp4 -c:v libx264 -b:v 1100k -preset slow -pass 2 -c:a aac -b:a 128k -movflags +faststart /home/user/Christian-Media-Studio/deliverables/review/videos/ep001_longform_v6_review.mp4
echo REVIEW_DONE
