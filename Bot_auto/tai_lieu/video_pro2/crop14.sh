#!/bin/bash
S=/private/tmp/claude-501/s/756992140192/scratchpad/pro5
cd ~/Desktop
for t in 11.49.27 11.58.25 12.03.34 12.12.01; do
  ffmpeg -v error -y -hwaccel videotoolbox -i "Screen Recording 2026-12-19 at $t.mov" -vf "crop=2234:1675:17:204,scale=960:720" -fps_mode passthrough -c:v h264_videotoolbox -b:v 9M -pix_fmt yuv420p $S/crop/$t.mp4
  echo done $t
done
