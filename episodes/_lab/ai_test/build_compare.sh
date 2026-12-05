#!/usr/bin/env bash
# Builds the side-by-side storyboard: current v5 (top) vs AI-illustrated test (bottom), same narration.
set -euo pipefail
cd "$(dirname "$0")"; V5=../../ep001/build/v5/longform.mp4; T=tmp; mkdir -p $T
# shot(name clip slow lead tail): still lead-in with slow push, clip slowed, last-frame hold with push
shot () { n=$1; c=$2; s=$3; lead=$4; tail=$5
  ffmpeg -v error -y -i $c -vf "select=eq(n\,0)" -frames:v 1 $T/${n}_first.png
  ffmpeg -v error -y -sseof -0.1 -i $c -frames:v 1 -update 1 $T/${n}_last.png
  ffmpeg -v error -y -loop 1 -t $lead -i $T/${n}_first.png -vf "scale=1920:1080,fps=30,scale=w='1920*(1+0.02*t/$lead)':h=-2:eval=frame,crop=1920:1080,setsar=1" -c:v libx264 -crf 16 -pix_fmt yuv420p $T/${n}_a.mp4
  ffmpeg -v error -y -i $c -vf "setpts=$s*PTS,scale=1958:1090,crop=1920:1080,fps=30,setsar=1" -an -c:v libx264 -crf 16 -pix_fmt yuv420p $T/${n}_b.mp4
  ffmpeg -v error -y -loop 1 -t $tail -i $T/${n}_last.png -vf "scale=1920:1080,fps=30,scale=w='1958*(1+0.02*t/$tail)':h=-2:eval=frame,crop=1920:1080,setsar=1" -c:v libx264 -crf 16 -pix_fmt yuv420p $T/${n}_c.mp4
  printf "file '${n}_a.mp4'\nfile '${n}_b.mp4'\nfile '${n}_c.mp4'\n" > $T/${n}.txt
  ffmpeg -v error -y -f concat -safe 0 -i $T/${n}.txt -c copy $T/${n}.mp4; }
shot anna anna_clip.mp4 1.2 0.8 1.0      # 7.85 s  (v5 27.65-35.5)
shot king king_clip.mp4 1.45 1.4 3.2     # ~11.9 s (v5 200.5-212.4)
printf "file 'anna.mp4'\nfile 'king.mp4'\n" > $T/new.txt
ffmpeg -v error -y -f concat -safe 0 -i $T/new.txt -c copy $T/new_v.mp4
ffmpeg -v error -y -ss 27.65 -to 35.5 -i $V5 -ss 200.5 -to 212.4 -i $V5 -filter_complex "[0:v]setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[0:a]asetpts=PTS-STARTPTS[x];[1:a]asetpts=PTS-STARTPTS[y];[a][b]concat=n=2:v=1:a=0[v];[x][y]concat=n=2:v=0:a=1[au]" -map "[v]" -map "[au]" -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k $T/cur.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/cur.mp4)
# new version alone, with the same narration audio
ffmpeg -v error -y -i $T/new_v.mp4 -i $T/cur.mp4 -map 0:v -map 1:a -t $D -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart new_storyboard.mp4
# stacked comparison for phone viewing: top = current v5, bottom = new
ffmpeg -v error -y -i $T/cur.mp4 -i new_storyboard.mp4 -filter_complex "[0:v]drawtext=fontfile=tmp/nunito.ttf:text='CURRENT (v5)':x=30:y=24:fontsize=46:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=12[t];[1:v]drawtext=fontfile=tmp/nunito.ttf:text='NEW (AI-illustrated test)':x=30:y=24:fontsize=46:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=12[b];[t][b]vstack[v]" -map "[v]" -map 0:a -t $D -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart compare_stacked.mp4
echo done $D
