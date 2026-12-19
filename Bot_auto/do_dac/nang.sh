#!/bin/bash
# Chạy VIỆC NẶNG (phân tích, phát lại, bộ kiểm) mà không tranh CPU với bot đang đánh: mức utility + nice 19.
# Đo 19/12: utility chậm ~1,4 lần; mức nền (taskpolicy -b) chậm ~16 lần nên KHÔNG dùng.
#   do_dac/nang.sh python mon/kiem_vong.py ...        KHÔNG dùng cho tiến trình điều khiển game (tim_boss, nick, vong_pro)
# Cả máy tối đa 3 việc nặng một lúc: đủ 3 thì đợi tới lượt.
D=/tmp/sacnuoc_nang; mkdir -p "$D"
while :; do
  for i in 1 2 3; do
    if mkdir "$D/$i" 2>/dev/null; then echo $$ > "$D/$i/pid"; trap 'rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null' EXIT; taskpolicy -c utility nice -n 19 "$@"; exit $?; fi
    [ -d "$D/$i" ] && [ ! -e "$D/$i/pid" ] && [ $(( $(date +%s) - $(stat -f %m "$D/$i" 2>/dev/null || date +%s) )) -gt 10 ] && rmdir "$D/$i" 2>/dev/null      # khoá mồ côi (chết giữa mkdir và ghi pid): 19/12 kẹt 2/3 chỗ suốt 7 giờ
    p=$(cat "$D/$i/pid" 2>/dev/null); if [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; then rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; fi
  done
  sleep 1
done
