#!/bin/bash
# Verse Shorts: overlay render (--alpha) -> track + overlay + mix -> dissolve into the end card at the last beat ("Follow for
# more verses in context"), which the narration speaks over the card. usage: finish.sh [1] … [10]   (run from anywhere)
set -e; cd "$(dirname "$0")/.."; R=../..
LIVE_END=${LIVE_END-"7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 28 29 30 31 32 33 34 35 36 37 38 39 40"}   # Shorts whose end card runs over the live track (no frozen background)
END_DRIFT=${END_DRIFT-"12 13 14 16 17 18 19 20 21 22 23 28 29 30 31 32 33 34 35 36 37 38 39 40"}   # follow CTA (2026-12-12): opt-in slow push-in (1.0 -> 1.07x) on the blurred live end card background,
                                # so a held last frame under the card keeps moving (owner rule: no still > 5 s)
SILENT_END=${SILENT_END-"23 28 29 30 31 32 33 34 35 36 37 38 39 40"}   # v023 (2026-12-18): silent end card AFTER the last spoken line (last beat end + 0.25 s), not over it
# VSUF=_h (opt-in, hook re-edits 2026-12-22): file stem v00N_h (ai/v00N_h_overlay.js, build/v00N_h_* timings/extra/mix,
# out/vN_h_track.mp4, build/v00N_h.mp4); MIX / OUTV (paths from episodes/verse) override the mix and the output (TikTok
# master on the same overlay and track). Without them every Short finishes exactly as before.
REFS=("" "Jeremiah 29:11" "Matthew 7:1" "Philippians 4:13" "Matthew 18:20" "Romans 8:28" "Psalm 46:10" "1 Samuel 17:28–37" "Mark 1:40–42" "Numbers 13–14" "Exodus 3–4" "Matthew 2:1–12" "1 Kings 19:1–8" "2 Kings 6:1–7" "2 Kings 5:1–14" "Luke 2:8–16" "Numbers 13–14 · Joshua 14" "1 Kings 19" "Matthew 2:1–16" "Jonah 1:17–2:10" "Exodus 7:8–13" "Luke 4:16–30" "Mark 15:33–36 · Psalm 22" "Mark 1:43–45" "" "" "" "" "1 Kings 19:11–13")
REFS[29]="Mark 5:39–42"; REFS[30]="Matthew 5:38–39"; REFS[31]="1 Timothy 6:6–10"; REFS[32]="1 Kings 18:22–38"   # v029-v032 new-format batch (2026-12-23)
REFS[33]="Mark 2:5–12"; REFS[34]="Mark 4:37–41"; REFS[35]="Luke 19:5–10"; REFS[36]="Mark 2:15–17"   # v033-v036 Jesus batch (2026-12-26)
REFS[37]="John 18:3–8"; REFS[38]="Mark 5:25–34"; REFS[39]="John 8:57–59"; REFS[40]="Mark 10:13–16"   # v037-v040 Jesus question-title batch (2027-01-01)
for n in ${@:-1 2 3}; do
 v=v$(printf %03d $n)$VSUF; MX=${MIX:-build/${v}_mix.wav}; OV=${OUTV:-build/${v}.mp4}; TRK=ai/out/v${n}${VSUF}_track.mp4
 cat ai/verse_common.js ai/${v}_overlay.js > ai/out/_${v}_scenes.js
 [ -n "$KEEP_OVERLAY" ] && [ -f ai/out/${v}_overlay.mov ] || (cd $R && node engine/render.js --scenes ../episodes/verse/ai/out/_${v}_scenes.js --timings episodes/verse/build/${v}_narration_timings.json \
   --extra episodes/verse/build/${v}_extra.json --w 1080 --h 1920 --alpha 1 --workers 4 --out episodes/verse/ai/out/${v}_overlay.mov) > ai/${v}_overlay.log 2>&1
 L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $MX)
 OFF=$(python3 -c "import json;print(round(json.load(open('build/${v}_narration_timings.json'))['beats'][-1]['start']-0.35,3))")
 [[ " $SILENT_END " == *" $n "* ]] && OFF=$(python3 -c "import json;print(round(json.load(open('build/${v}_narration_timings.json'))['beats'][-1]['end']+0.25,3))")
 ED=$(python3 -c "print(round($L-$OFF+0.3,3))")
 nice ffmpeg -v error -y -i $TRK -i ai/out/${v}_overlay.mov -filter_complex "[0:v][1:v]overlay=format=auto,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 15 -preset medium -t $L ai/out/${v}_main.mp4
 if [[ " $LIVE_END " == *" $n "* ]]; then   # opt-in (v007/v008): end card text over the live end of the track, blurred and dimmed as the
   # card's own background (blur 18 px, brightness 0.42, slightly enlarged), so the picture keeps moving under it
   [ -n "$VSUF" ] && export ENDCARD_OUT=$PWD/ai/out/endcard_${v}_alpha.mov
   ENDCARD_ALPHA=1 node ai/endcard.js $n "${REFS[$n]}" $ED > /dev/null
   DZ=""; [[ " $END_DRIFT " == *" $n "* ]] && DZ=",scale=2160:3840,zoompan=z='1+0.07*on/$(python3 -c "print(round($ED*30))")':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30"
   nice ffmpeg -v error -y -ss $OFF -i $TRK -i ai/out/endcard_${v}_alpha.mov -filter_complex \
     "[0:v]scale=1210:2152,crop=1080:1920,gblur=sigma=18,colorchannelmixer=rr=.42:gg=.42:bb=.42$DZ[b];[b][1:v]overlay=format=auto,format=yuv420p[v]" \
     -map "[v]" -c:v libx264 -crf 16 -pix_fmt yuv420p -t $ED ai/out/endcard_${v}.mp4
 else
 ffmpeg -v error -y -ss $OFF -i $TRK -frames:v 1 -update 1 ai/out/end_bg_${v}.png
 node ai/endcard.js $n "${REFS[$n]}" $ED > /dev/null
 fi
 nice ffmpeg -v error -y -i ai/out/${v}_main.mp4 -i ai/out/endcard_${v}.mp4 -i $MX -filter_complex \
   "[0:v]settb=AVTB,fps=30[a];[1:v]settb=AVTB,fps=30[b];[a][b]xfade=transition=fade:duration=0.5:offset=$OFF,format=yuv420p[v]" \
   -map "[v]" -map 2:a -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -t $L -movflags +faststart $OV
 echo "$v $(ffprobe -v error -show_entries format=duration -of csv=p=0 $OV) $(ffmpeg -i $OV -af ebur128 -f null - 2>&1 | grep -A1 Integrated | tail -1)"
done
