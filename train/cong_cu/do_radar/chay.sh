#!/bin/bash
# chay.sh <tên> "<env>" [trận...]: phát lại (mặc định 16 trận 17/12: 8 xk6 + 8 tc15) -> ra/<tên>/<trận>.pkl, 9 tiến trình, nice; rồi: python do.py <tên>
# Mỗi trận BAN_HOC_DIR tạm riêng (nạp bản hạt du_lieu/ban_hoc, không ghi đè file nhớ bàn thật). Env: "CODE=<gốc train khác> RADAR_VAN=0 ..."
S=$(cd "$(dirname "$0")" && pwd); G=$S/../../du_lieu/ghi
ten=$1; shift; export ENVS="$1"; shift; export S ten
mkdir -p $S/ra/$ten
if [ $# -gt 0 ]; then L="$*"; else
L=$(ls -d $G/20261217_1{00700,00824,03627,03805,11005,11123,32650,32743}_bluee_xk6_tap_boss $G/20261217_1{00701,01017,03626,03845,11007,11214,32649,32951}_hlm36_tc15_tap_boss); fi
echo $L | tr ' ' '\n' | xargs -P 9 -n 1 bash -c 'b=$(basename $1); d=$(mktemp -d ${TMPDIR:-/tmp}/bh.XXXX); env $ENVS BAN_HOC_DIR=$d nice ~/SacNuocAutoClick/.venv/bin/python $S/ghi.py $1 $S/ra/$ten/$b.pkl > /dev/null 2>$S/ra/$ten/$b.err; rm -rf $d' _
ls $S/ra/$ten/*.pkl | wc -l
