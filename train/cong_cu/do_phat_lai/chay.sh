#!/bin/bash
# Phát lại vòng hở cả loạt trận (mặc định 11 trận TC15 13:03–13:37 ngày 16/12), 4 tiến trình song song, nice.
# usage: bash chay.sh <tên cấu hình> "<env>" [thư mục trận ...]   -> ra/<tên>.jsonl ; gộp: python3 gop.py ra/A.jsonl ra/B.jsonl
D=$(cd "$(dirname "$0")" && pwd); G=$D/../../du_lieu/ghi
ten=$1; shift; export ENVS="$1"; shift; export D
mkdir -p $D/ra; : > $D/ra/$ten.jsonl; export RA=$D/ra/$ten.jsonl
if [ $# -gt 0 ]; then L="$*"; else
  L=$(ls -d $G/20261216_13{0324,0638,0913,1110,1340,1553}_*_tap_boss $G/20261216_13{2720,3000,3201,3517,3709}_*_tap_boss 2>/dev/null); fi
cd ~/SacNuocAutoClick
echo $L | tr ' ' '\n' | xargs -P 4 -n 1 bash -c 'env $ENVS nice .venv/bin/python $D/do.py "$1" 2>/dev/null | grep "^{" >> $RA' _
