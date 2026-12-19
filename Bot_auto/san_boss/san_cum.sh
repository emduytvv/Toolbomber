#!/bin/bash
# Săn boss theo CỤM 10 trận, hết cụm đọc vàng rồi đánh cụm kế.   ./san_cum.sh SO_CUM [NÃO]
# Chạy RỜI (phiên riêng, agent / terminal tắt thì vẫn đánh):   MOI=1 ./san_cum.sh roi SO_CUM [NÃO]       MOI=1: không xét cụm trước dừng vì sao
# Dừng: tạo file DUNG (dừng sau trận đang đánh), hoặc tự dừng khi cụm trước không kết thúc bằng "đủ ... trận" (gục 2 lần, 3 trận liền không hạ, lỗi, người dùng bấm phím / thoát tay...)
cd "$(dirname "$0")" || exit 1; PY=~/SacNuocAutoClick/.venv/bin/python; CHU=${CHU:-26282}; KHACH=${KHACH:-54943}; OLAI=${OLAI:-5-10}      # như cay_vang.sh
if [ "$1" = roi ]; then shift; exec "$PY" -c 'import subprocess as s, sys; p = s.Popen(["./san_cum.sh"] + sys.argv[1:], start_new_session=True, stdin=s.DEVNULL, stdout=open("ban_ghi/san_cum.log", "a"), stderr=s.STDOUT); print("chạy rời, PID", p.pid)' "$@"; fi
NAO=${2:+--nao $2}
while pgrep -f "tim_boss.py --chu" >/dev/null; do sleep 5; done                     # chờ lô đang chạy dở
L=$(ls -t ban_ghi/lo[0-9]*.log | head -1)
for k in $(seq "${1:-3}"); do
  [ -n "$MOI" ] && [ "$k" = 1 ] || grep "DỪNG" "$L" | tail -1 | grep -q "DỪNG: đủ" || { echo "$(date +%H:%M:%S) cụm trước dừng bất thường: $(grep DỪNG "$L" | tail -1)"; exit 1; }
  [ -e DUNG ] && { echo "$(date +%H:%M:%S) có file DUNG: nghỉ"; exit 0; }
  sleep 20; V=$($PY doc_vang.py $CHU $KHACH 2>/dev/null | tr '\n' ' '); L=ban_ghi/lo8_$(date +%H%M).log; echo "$(date +%H:%M:%S) cụm $k -> $L, vàng: $V"
  echo "$(date +%H:%M:%S) ===== CỤM 10 TRẬN $2 | vàng đầu: $V" >> "$L"; [ -e DUNG ] && { echo "có file DUNG: nghỉ"; exit 0; }
  $PY tim_boss.py --chu $CHU --khach $KHACH --o-lai $OLAI --so 1500 --boss 10 --dung-truot 3 --dung-guc 2 $NAO >> "$L" 2>&1
done
sleep 20; echo "$(date +%H:%M:%S) xong, vàng: $($PY doc_vang.py $CHU $KHACH 2>/dev/null | tr '\n' ' ')"
