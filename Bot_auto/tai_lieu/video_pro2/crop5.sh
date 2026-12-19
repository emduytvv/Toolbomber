#!/bin/bash
S=/private/tmp/claude-501/s/756992140192/scratchpad/pro5
cd ~/Desktop
t=12.22.10
ffmpeg -v error -y -hwaccel videotoolbox -i "Screen Recording 2026-12-19 at $t.mov" -vf "crop=1819:1394:459:314,pad=1859:1394:0:0,scale=960:720" -fps_mode passthrough -c:v h264_videotoolbox -b:v 7M -pix_fmt yuv420p $S/crop/$t.mp4
echo done $t
