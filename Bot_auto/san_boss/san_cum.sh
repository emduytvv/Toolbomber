#!/bin/bash
# Săn boss theo CỤM 10 trận, hết cụm đọc vàng rồi đánh cụm kế. Chạy nền: nohup ./san_cum.sh SO_CUM [NÃO] >> ban_ghi/san_cum.log 2>&1 &
# Dừng: tạo file DUNG (dừng sau trận đang đánh), hoặc tự dừng khi cụm trước không kết thúc bằng "đủ ... trận" (gục 2 lần, 3 trận liền không hạ, lỗi, người dùng bấm phím / thoát tay...)
cd "$(dirname "$0")" || exit 1; PY=~/SacNuocAutoClick/.venv/bin/python; NAO=${2:+--nao $2}
while pgrep -f "tim_boss.py --chu" >/dev/null; do sleep 5; done                     # chờ lô đang chạy dở
L=$(ls -t ban_ghi/lo[0-9]*.log | head -1)
for k in $(seq "${1:-3}"); do
  grep "DỪNG" "$L" | tail -1 | grep -q "DỪNG: đủ" || { echo "$(date +%H:%M:%S) cụm trước dừng bất thường: $(grep DỪNG "$L" | tail -1)"; exit 1; }
  [ -e DUNG ] && { echo "$(date +%H:%M:%S) có file DUNG: nghỉ"; exit 0; }
  sleep 20; V=$($PY doc_vang.py 26282 54943 2>/dev/null | tr '\n' ' '); L=ban_ghi/lo8_$(date +%H%M).log; echo "$(date +%H:%M:%S) cụm $k -> $L, vàng: $V"
  echo "$(date +%H:%M:%S) ===== CỤM 10 TRẬN $2 | vàng đầu: $V" >> "$L"; [ -e DUNG ] && { echo "có file DUNG: nghỉ"; exit 0; }
  $PY tim_boss.py --chu 26282 --khach 54943 --so 1500 --boss 10 --dung-truot 3 --dung-guc 2 $NAO >> "$L" 2>&1
done
sleep 20; echo "$(date +%H:%M:%S) xong, vàng: $($PY doc_vang.py 26282 54943 2>/dev/null | tr '\n' ' ')"
