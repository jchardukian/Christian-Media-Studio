#!/bin/bash
# Paintings Explained: from narration to the finished Short, at $0. Run from the repo root: tools/art/finish.sh episodes/art/a001
#  1. scripture gate (WEB, verbatim), Kokoro narration (the verse Shorts' voice and settings), word alignment, music, mix
#     with the Shorts chime cap (sfx_mix --events versen2: the open + THE VERSE card = 2 chimes)   [skip with SKIP_AUDIO=1]
#  2. picture: tools/art/render_art.py (camera, parallax, callouts, light, dust)                    [skip with SKIP_TRACK=1]
#  3. text frame: tools/art/overlay.js over the verse Shorts' verse_common.js (engine/render.js --alpha)
#  4. end card (tools/art/endcard.js) over the live end of the track, blurred, dimmed and slowly pushing in; dissolve at
#     the last beat (0.35 s before "Follow for more paintings explained"), as the verse Shorts do
# Output: deliverables/review/videos/art_<ep>_v1_review.mp4 (1080x1920, H.264 + AAC, < 50 MB), the motion audit
# (EP/build/audit_motion.txt) and the ebur128 summary. KEEP=1 keeps the intermediates (else deleted: disk is tight).
set -e; EP=${1:?episode dir}; B=$EP/build; mkdir -p $B
if [ -z "$SKIP_AUDIO" ]; then
  python3 tools/scripture.py $EP/script.json
  python3 tools/narrate.py $EP --script script.json --out narration --tight --speed 1.13 --pause_sentence 0.14 --tail 0.7 $(cat $EP/narrate.args 2>/dev/null)   # e.g. --say "1805=eighteen-oh-five"
  (cd $B && python3 ../../../../tools/align_words.py narration.wav narration_timings.json words.json)
  python3 tools/music.py $EP --timings narration_timings.json --out music.wav
  python3 tools/sfx_mix.py $EP --timings narration_timings.json --narration narration.wav --music music.wav --out mix.wav --events versen2
fi
python3 tools/art/overlay_data.py $EP
[ -n "$SKIP_TRACK" ] || nice python3 tools/art/render_art.py $EP
cat episodes/verse/ai/verse_common.js tools/art/overlay.js > $B/_scenes.js
node engine/render.js --scenes ../$B/_scenes.js --timings $B/narration_timings.json --extra $B/extra.json --w 1080 --h 1920 --alpha 1 --workers 4 --out $B/overlay.mov > $B/overlay.log 2>&1
L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $B/mix.wav)
OFF=$(python3 -c "import json;print(round(json.load(open('$B/narration_timings.json'))['beats'][-1]['start']-0.35,3))")
ED=$(python3 -c "print(round($L-$OFF+0.3,3))")
read KICK PILL < <(python3 -c "import json;d=json.load(open('$B/extra.json'))['art'];print(d['kicker'].replace(' ','_'),d['ref'])")
nice ffmpeg -v error -y -i $B/track.mp4 -i $B/overlay.mov -filter_complex "[0:v][1:v]overlay=format=auto,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 15 -preset medium -t $L $B/main.mp4
node tools/art/endcard.js $(pwd)/$B/endcard_alpha.mov "$PILL" $ED "${KICK//_/ }" "Follow for more" "paintings explained" > /dev/null
nice ffmpeg -v error -y -ss $OFF -i $B/track.mp4 -i $B/endcard_alpha.mov -filter_complex \
  "[0:v]scale=1210:2152,crop=1080:1920,gblur=sigma=18,colorchannelmixer=rr=.42:gg=.42:bb=.42,scale=2160:3840,zoompan=z='1+0.07*on/$(python3 -c "print(round($ED*30))")':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30[b];[b][1:v]overlay=format=auto,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -crf 16 -pix_fmt yuv420p -t $ED $B/endcard.mp4
nice ffmpeg -v error -y -i $B/main.mp4 -i $B/endcard.mp4 -i $B/mix.wav -filter_complex \
  "[0:v]settb=AVTB,fps=30[a];[1:v]settb=AVTB,fps=30[b];[a][b]xfade=transition=fade:duration=0.5:offset=$OFF,format=yuv420p[v]" \
  -map "[v]" -map 2:a -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -ar 48000 -t $L -movflags +faststart $B/final.mp4
python3 tools/art/audit_motion.py $EP > $B/audit_motion.txt; tail -1 $B/audit_motion.txt
[ -n "$KEEP" ] || rm -f $B/overlay.mov $B/main.mp4 $B/endcard_alpha.mov $B/endcard.mp4 $B/track.mp4 $B/sfx.wav $B/music_raw.wav   # disk is tight
# review/upload copy under 50 MB (painting texture + grain is bitrate-heavy): CRF 21 capped at 6.5 Mb/s, audio copied
N=$(basename $EP); mkdir -p deliverables/review/videos
nice ffmpeg -v error -y -i $B/final.mp4 -c:v libx264 -preset slow -crf 21 -maxrate 6500k -bufsize 13000k -pix_fmt yuv420p -c:a copy -movflags +faststart deliverables/review/videos/art_${N}_v1_review.mp4
[ -n "$KEEP" ] || rm -f $B/final.mp4; F=deliverables/review/videos/art_${N}_v1_review.mp4
echo "$EP $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F) $(ffmpeg -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:' | tail -2 | tr -s ' ' | tr '\n' ' ')"
