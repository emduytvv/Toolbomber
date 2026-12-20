#!/bin/bash
# cat.sh TEN TRAN DOLECH GIAY... -> tấm 3 cột để soi
V=$1; n=$2; t=$3; d=$4; shift 4; i=0; mkdir -p f
for s in "$@"; do i=$((i+1)); ss=$(python3 -c "print($s+$d)"); ffmpeg -v error -y -ss $ss -i $V/tran_$t/tran.mp4 -frames:v 1 -q:v 2 f/${n}_$(printf %02d $i)_$s.jpg; done
ffmpeg -v error -y -pattern_type glob -i "f/${n}_*.jpg" -vf "scale=480:-1,tile=4x2:padding=4" -frames:v 1 ${n}_tam.jpg
