#!/bin/bash
# Psalms-for-sleep teaser Short (9:16, 30 fps, $0, offline): narration -> words (+ gold key words) -> music -> mix at
# -14 LUFS -> vertical night scene (night_short.py) -> caption/tag/end-card overlay (engine, verse Shorts' frame) -> mp4.
# Run from the repo root:  tools/sleep/build_short.sh episodes/sleep/s001_short deliverables/review/videos/sleep_s001_short_v1.mp4
#   SKIP_AUDIO=1 reuse narration/words/mix;  SKIP_NIGHT=1 reuse build/night.mp4;  JOBS=n parallel picture chunks (default 4)
# Gold words: HL env (regex on lower-case words), default below. No sound effects (no chimes).
set -e; EP=${1:?episode dir}; OUT=${2:?output mp4}; B=$EP/build; mkdir -p $B $(dirname $OUT); JOBS=${JOBS:-4}
HL=${HL:-'^(shepherd|still|restores|comfort|goodness|forever|hour)$'}
if [ -z "$SKIP_AUDIO" ]; then
  python3 tools/scripture.py $EP/script.json
  python3 tools/sleep/narrate_short.py $EP --speed 0.95 --verse 0.6 --sentence 0.38 --cta 0.9 --tail 1.4
  (cd $B && python3 $OLDPWD/tools/align_words.py narration.wav narration_timings.json words.json)
  FADE_IN=0.4 FADE_OUT=3 python3 tools/sleep/music_sleep.py $EP
  # voice: 48 kHz, the long video's soft high shelf, to -16 LUFS; music about 11 dB under it (a Short is heard on phone
  # speakers, so the bed sits a little higher than the sleep video's -14 dB); then one gain to -14 LUFS and a limiter
  L=$(python3 -c "import json;print(json.load(open('$B/narration_timings.json'))['duration'])")
  I=$(ffmpeg -nostats -i $B/narration.wav -af ebur128 -f null - 2>&1 | grep -A3 Summary | grep -oP "I:\s+\K-?[\d.]+")
  ffmpeg -v error -y -i $B/narration.wav -af "aresample=48000,highshelf=f=6000:g=-2,volume=$(python3 -c "print(round(-16-($I),2))")dB" -ac 1 -c:a pcm_f32le $B/voice48.wav
  ffmpeg -v error -y -i $B/voice48.wav -i $B/music.wav -filter_complex \
    "[1:a]volume=3dB[mu];[0:a]pan=stereo|c0=c0|c1=c0[v];[v][mu]amix=inputs=2:duration=longest:normalize=0,atrim=0:$L,afade=t=out:st=$(python3 -c "print($L-1.6)"):d=1.6[m]" \
    -map "[m]" -ar 48000 -c:a pcm_f32le $B/premix.wav
  I=$(ffmpeg -nostats -i $B/premix.wav -af ebur128 -f null - 2>&1 | grep -A3 Summary | grep -oP "I:\s+\K-?[\d.]+")
  ffmpeg -v error -y -i $B/premix.wav -af "volume=$(python3 -c "print(round(-14-($I),2))")dB,alimiter=limit=0.80:attack=3:release=60:level=false" -ar 48000 -c:a pcm_s16le $B/mix.wav
  rm -f $B/premix.wav $B/voice48.wav
fi
python3 - "$B" "$HL" <<'PY'
import json, re, sys
B, hl = sys.argv[1], sys.argv[2]; W = json.load(open(f"{B}/words.json"))
for w in W: w["hl"] = bool(re.search(hl, w["w"].lower().strip(".,!?:;'\"“”’‘")))
# no caption blink: when a phrase ends on punctuation and the next starts within 0.6 s, the engine would leave the screen
# empty for a frame or a few (a group shows from its first word - 0.05 s to its last word + 0.25 s); hold it until the next
for w, n in zip(W, W[1:]):
    if re.search(r"[.!?,;:]$", w["w"]) and 0 < n["s"] - w["e"] - 0.3 < 0.6: w["e"] = round(n["s"] - 0.3, 3)
json.dump({"words": W}, open(f"{B}/extra.json", "w")); print("gold:", " ".join(w["w"] for w in W if w["hl"]))
PY
L=$(python3 -c "import json;print(json.load(open('$B/narration_timings.json'))['duration'])")
# overlay (alpha): the verse Shorts' frame + this Short's config and end card
cat episodes/verse/ai/verse_common.js $EP/overlay.js > $B/_scenes.js
node engine/render.js --scenes ../$B/_scenes.js --timings $B/narration_timings.json --extra $B/extra.json --w 1080 --h 1920 --alpha 1 \
  --workers $JOBS --out $B/overlay.mov > $B/overlay.log 2>&1
if [ -n "$SKIP_NIGHT" ] && [ -f $B/night.mp4 ]; then echo "reusing $B/night.mp4"; else
# picture: JOBS chunks in parallel, raw frames piped straight into x264 (no frame dumps on disk)
N=$(python3 -c "print(int(round($L*30)))"); rm -f $B/chunks.txt
for i in $(seq 0 $((JOBS-1))); do
  F0=$((N*i/JOBS)); F1=$((N*(i+1)/JOBS))
  ( nice python3 tools/sleep/night_short.py $EP --raw --range $(python3 -c "print($F0/30, $F1/30)") | \
    ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset medium -crf 14 -pix_fmt yuv420p $B/night_$i.mp4 ) &
  echo "file 'night_$i.mp4'" >> $B/chunks.txt
done
wait
ffmpeg -v error -y -f concat -safe 0 -i $B/chunks.txt -c copy $B/night.mp4 && rm -f $B/night_*.mp4 $B/chunks.txt
fi
ffmpeg -v error -y -i $B/night.mp4 -i $B/overlay.mov -i $B/mix.wav -filter_complex "[0:v][1:v]overlay=format=auto,format=yuv420p[v]" \
  -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 17 -profile:v high -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -t $L -movflags +faststart $OUT
ls -la $OUT
