#!/bin/bash
# Chạy VIỆC NẶNG (phân tích, phát lại, bộ kiểm) mà không tranh CPU với bot đang đánh: ép xuống nhân tiết kiệm điện (QoS nền của macOS) + nice 19.
#   do_dac/nang.sh python mon/kiem_vong.py ...        KHÔNG dùng cho tiến trình điều khiển game (tim_boss, nick, vong_pro)
# Cả máy tối đa 4 việc nặng một lúc: đủ 4 thì đợi tới lượt.
D=/tmp/sacnuoc_nang; mkdir -p "$D"
while :; do
  for i in 1 2 3 4; do
    if mkdir "$D/$i" 2>/dev/null; then echo $$ > "$D/$i/pid"; trap 'rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null' EXIT; taskpolicy -b nice -n 19 "$@"; exit $?; fi
    p=$(cat "$D/$i/pid" 2>/dev/null); if [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; then rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; fi
  done
  sleep 1
done
