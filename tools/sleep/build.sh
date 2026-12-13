#!/bin/bash
# Psalms for sleep: script -> narration -> words -> music -> mix -> captions -> picture -> final video. All $0, offline.
# Run from the repo root:  tools/sleep/build.sh episodes/sleep/s001 deliverables/review/videos/sleep_s001_v1_full.mp4
#   SKIP_AUDIO=1  reuse narration/words/music/mix;  JOBS=n parallel render chunks (default 4)
# Disk is tight: the picture is never written as frames; chunks are deleted after the final mux.
set -e; EP=${1:?episode dir}; OUT=${2:?output mp4}; B=$EP/build; mkdir -p $B $(dirname $OUT); JOBS=${JOBS:-4}
FONTS=$(pwd)/assets/fonts
if [ -z "$SKIP_AUDIO" ]; then
  python3 tools/sleep/make_script.py $EP
  python3 tools/scripture.py $EP/script.json
  python3 tools/sleep/narrate_sleep.py $EP
  (cd $B && python3 ../../../../tools/align_words.py narration.wav narration_timings.json words.json)
  python3 tools/sleep/music_sleep.py $EP
  # voice: 48 kHz, a soft high shelf (-2 dB above 6 kHz) for a calmer top end, linear gain to -17 LUFS (measured);
  # the music bed sits about 14 dB under it; a limiter catches Kokoro's peaks
  I=$(ffmpeg -nostats -i $B/narration.wav -af ebur128 -f null - 2>&1 | grep -A3 Summary | grep -oP "I:\s+\K-?[\d.]+")
  ffmpeg -v error -y -i $B/narration.wav -af "aresample=48000,highshelf=f=6000:g=-2,volume=$(python3 -c "print(round(-17-($I),2))")dB" -ac 1 -c:a pcm_s16le $B/voice48.wav
  ffmpeg -v error -y -i $B/voice48.wav -i $B/music.wav -filter_complex \
    "[0:a]pan=stereo|c0=c0|c1=c0[v];[v][1:a]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.70:attack=4:release=80:level=false[m]" \
    -map "[m]" -ar 48000 -c:a pcm_f32le $B/premix.wav
  # final level: one linear gain to -16 LUFS integrated (measured), then a limiter keeps true peak under -1.5 dBTP
  I=$(ffmpeg -nostats -i $B/premix.wav -af ebur128 -f null - 2>&1 | grep -A3 Summary | grep -oP "I:\s+\K-?[\d.]+")
  ffmpeg -v error -y -i $B/premix.wav -af "volume=$(python3 -c "print(round(-16-($I),2))")dB,alimiter=limit=0.78:attack=3:release=60:level=false" -ar 48000 -c:a pcm_s16le $B/mix.wav
  rm -f $B/premix.wav $B/voice48.wav $B/music.wav   # disk is tight (music is rebuilt deterministically)
fi
python3 tools/sleep/captions.py $EP
L=$(python3 -c "import json;print(json.load(open('$B/narration_timings.json'))['duration'])")
N=$(python3 -c "print(int(round($L*24)))")
# picture in 120 s chunks, JOBS at a time; a finished chunk is kept (resumable), so an interrupted render picks up again
mkdir -p $B/chunks; NC=$(( (N + 2879) / 2880 )); rm -f $B/chunks.txt
render_chunk() {  # i
  set -o pipefail; i=$1; F0=$((i*2880)); F1=$(( (i+1)*2880 < N ? (i+1)*2880 : N )); C=$B/chunks/c$(printf %03d $i).mp4
  [ -f $C.done ] && return 0
  T0=$(python3 -c "print($F0/24)"); T1=$(python3 -c "print($F1/24)")
  nice python3 tools/sleep/night.py $EP --range $T0 $T1 --raw --w 1304 --pan 12 | nice ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 24 -i - \
    -vf "scale=1920:1080:flags=lanczos,setpts=PTS+$T0/TB,ass=$B/subs.ass:fontsdir=$FONTS,setpts=PTS-STARTPTS" \
    -c:v libx264 -preset faster -crf 18 -x264-params aq-mode=3 -pix_fmt yuv420p -threads 1 -g 240 $C && touch $C.done
}
export -f render_chunk; export B EP N FONTS
seq 0 $((NC-1)) | xargs -P $JOBS -I{} bash -c 'render_chunk {}'
for i in $(seq 0 $((NC-1))); do C=$B/chunks/c$(printf %03d $i).mp4; [ -f $C.done ] || { echo "missing $C"; exit 1; }; echo "file 'chunks/c$(printf %03d $i).mp4'" >> $B/chunks.txt; done
ffmpeg -v error -y -f concat -safe 0 -i $B/chunks.txt -i $B/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart $OUT
rm -rf $B/chunks $B/chunks.txt
ls -la $OUT
