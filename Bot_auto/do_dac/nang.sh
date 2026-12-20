#!/bin/bash
# Chạy VIỆC NẶNG (phân tích, phát lại, bộ kiểm) mà không tranh CPU với bot đang đánh: mức utility + nice 19.
# Đo 19/12: utility chậm ~1,4 lần; mức nền (taskpolicy -b) chậm ~16 lần nên KHÔNG dùng.
#   do_dac/nang.sh python mon/kiem_vong.py ...        KHÔNG dùng cho tiến trình điều khiển game (tim_boss, nick, vong_pro)
# Cả máy tối đa 3 việc nặng một lúc: đủ 3 thì đợi tới lượt.
# Thêm 20/12/2026 (soát quy trình + soi Codex), mặc định giữ hành vi cũ khi không có trận thật:
#   NANG_SO=4 do_dac/nang.sh ...   cho phép tới 4 chỗ (người dùng chốt: diễn tập tối đa 4 việc nặng; 2 khi người dùng đang mở game khác).
#                                  Mỗi tiến trình tự xét theo NANG_SO của nó: chỗ 4 chỉ ai đặt NANG_SO=4 mới lấy.
#   Khoá "ĐANG ĐÁNH" /tmp/sacnuoc_dang_danh (flock): SAU khi lấy chỗ, việc nặng giữ khoá CHIA SẺ qua do_dac/khoa_chung.py tới khi xong.
#   Lô / trận thật giữ khoá ĐỘC QUYỀN -> việc nặng đợi lô xong; đang có việc nặng thì lô báo bận. Không có cờ bỏ qua.
D=/tmp/sacnuoc_nang; mkdir -p "$D"; SO=${NANG_SO:-3}; KC="$(cd "$(dirname "$0")" && pwd)/khoa_chung.py"
while :; do
  for i in $(seq 1 "$SO"); do
    if mkdir "$D/$i" 2>/dev/null; then echo $$ > "$D/$i/pid"; trap 'rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null' EXIT; taskpolicy -c utility nice -n 19 /usr/bin/python3 "$KC" "$@"; exit $?; fi
    [ -d "$D/$i" ] && [ ! -e "$D/$i/pid" ] && [ $(( $(date +%s) - $(stat -f %m "$D/$i" 2>/dev/null || date +%s) )) -gt 10 ] && rmdir "$D/$i" 2>/dev/null      # khoá mồ côi (chết giữa mkdir và ghi pid): 19/12 kẹt 2/3 chỗ suốt 7 giờ
    p=$(cat "$D/$i/pid" 2>/dev/null); if [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; then rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; fi
  done
  sleep 1
done
