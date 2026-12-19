#!/bin/bash
# CANH CÀY VÀNG QUA ĐÊM (người dùng 20/12: "cứ chạy tiếp đừng ngưng"): không có tool cày nào chạy quá 4 phút thì bật lại.
#   python3 ../do_dac/chay_roi.py ban_ghi/canh_cay.log bash ./canh_cay.sh        Tắt canh: touch TAT_CANH. Đang sửa tool lâu: touch DANG_SUA (quá 20 phút thì coi như quên, vẫn bật lại)
cd "$(dirname "$0")" || exit 1; CHU=${CHU:-26282}; PHU=${PHU:-"43297 43484"}; nghi=0; rm -f TAT_CANH
ghi() { echo "$(date +%H:%M:%S) $*"; }
song() { ps -o command= -p "$1" 2>/dev/null | grep -q SacNuocOnline; }
ghi "bắt đầu canh: chính $CHU, phụ $PHU"
while [ ! -e TAT_CANH ]; do
  sleep 30
  if pgrep -f "tim_boss.py --chu" > /dev/null; then nghi=0; continue; fi
  if [ -e DANG_SUA ] && [ $(( $(date +%s) - $(stat -f %m DANG_SUA) )) -lt 1200 ]; then continue; fi
  nghi=$((nghi+1)); [ $nghi -lt 8 ] && continue
  if ! song "$CHU"; then ghi "CẦN NGƯỜI: game nick chính $CHU đã tắt"; nghi=0; sleep 240; continue; fi
  K=""; for p in $PHU; do song "$p" && K="$K $p" || ghi "game nick phụ $p đã tắt"; done
  [ -z "$K" ] && { ghi "CẦN NGƯỜI: không còn nick phụ nào"; nghi=0; sleep 240; continue; }
  tail -1 ban_ghi/cay_vang.log | cut -c1-200; pkill -f "bash ./cay_vang.sh"; rm -f DUNG
  ghi "BẬT LẠI cày với phụ:$K"; CHU=$CHU KHACH="${K# }" python3 ../do_dac/chay_roi.py ban_ghi/cay_vang.log bash ./cay_vang.sh; nghi=0
done
ghi "tắt canh"
