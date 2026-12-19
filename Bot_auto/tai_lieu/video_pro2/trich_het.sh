#!/bin/bash
# Trích sẵn dữ liệu mọi trận chưa có (không cần AI), lần lượt, qua nang.sh. Log: scratchpad/lam_tran.log
D=$(cd "$(dirname "$0")" && pwd); B=$(cd "$D/../.." && pwd); P=~/SacNuocAutoClick/.venv/bin/python; S=/private/tmp/claude-501/s/756992140192/scratchpad
for t in "$@"; do
  [ -e "$D/DUNG_VIDEO" ] && exit 0
  [ -s "$D/tran_$t/anh/tong_quan_0.jpg" ] && [ -s "$D/tran_$t/mon.csv" ] && [ -s "$D/tran_$t/tran.mp4" ] && continue
  echo "$(date +%H:%M:%S) trich san tran_$t" >> $S/codex_video.log
  "$B/do_dac/nang.sh" $P "$D/lam_tran.py" tran_$t quet giay clip mon anh nhot >> $S/lam_tran.log 2>&1 || echo "$(date +%H:%M:%S) LOI trich tran_$t" >> $S/codex_video.log
done
echo "$(date +%H:%M:%S) trich san: het" >> $S/codex_video.log
