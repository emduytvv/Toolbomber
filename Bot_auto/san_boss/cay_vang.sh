#!/bin/bash
# CÀY VÀNG: nick đánh (CHU) + 1-3 nick phụ (KHACH) săn boss liên tục bằng não ổn định mặc định của tim_boss.py (1ceffab7). Không train, không đổi não. (người dùng 19/12/2026 17:15)
#   chạy rời:  CHU=26282 KHACH="54943 34889" python3 ../do_dac/chay_roi.py ban_ghi/cay_vang.log bash ./cay_vang.sh [SỐ CỤM, mặc định 100]
#   KHACH = PID các nick phụ, cách nhau dấu cách (tên đọc từ bộ nhớ game; PID:TÊN cũng được). OLAI = giây đứng lại ở bàn thường trước khi thoát (mặc định 0 = thoát ngay, người dùng 20/12 ~06:55; khoảng thì ghi 4.5-5.5). Bớt / thêm nick: THEM_NICK.md       Dừng êm (hết trận đang đánh): touch DUNG
# Mỗi cụm 10 trận boss. Cụm dừng vì gục / hụt / lỗi lặt vặt thì nghỉ 30 s rồi chạy tiếp; cứ 3 cụm liền hỏng thì nghỉ thêm 2 phút rồi chạy tiếp (người dùng 20/12: treo đêm, đừng ngưng). Người dùng chạm vào game hoặc thoát tay thì thôi ngay.
cd "$(dirname "$0")" || exit 1; PY=~/SacNuocAutoClick/.venv/bin/python; CHU=${CHU:-26282}; KHACH=${KHACH:-54943}; OLAI=${OLAI:-0}; hong=0
ghi() { echo "$(date +%H:%M:%S) $*"; }
vang() { $PY doc_vang.py $CHU $KHACH 2>/dev/null | tr '\n' ' '; }
pgrep -f "tim_boss.py --chu" > /dev/null && { ghi "đang có tim_boss.py khác chạy: thôi"; exit 1; }
rm -f DUNG
for k in $(seq "${1:-100}"); do
  L=ban_ghi/vang_$(date +%m%d_%H%M).log; ghi "cụm $k -> $L, vàng: $(vang)"
  [ -e DUNG ] && { ghi "có file DUNG: nghỉ"; exit 0; }
  $PY tim_boss.py --chu $CHU --khach $KHACH --o-lai "$OLAI" --so 1500 --boss 10 --dung-truot 4 >> "$L" 2>&1
  ly=$(grep "DỪNG:" "$L" | tail -1); ghi "${ly:-không có dòng DỪNG: $(tail -1 "$L" | cut -c1-200)}"
  case "$ly" in
    *"có file DUNG"*|*"người dùng"*) sleep 20; ghi "nghỉ, vàng: $(vang)"; exit 0;;
    *"DỪNG: đủ"*) hong=0;;
    *) hong=$((hong+1)); [ $((hong % 3)) -eq 0 ] && { ghi "$hong cụm liền hỏng: nghỉ 2 phút rồi chạy tiếp"; sleep 90; }; sleep 30;;
  esac
  sleep 20
done
ghi "hết số cụm, vàng: $(vang)"
