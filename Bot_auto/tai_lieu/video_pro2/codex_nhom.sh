#!/bin/bash
# Codex phân tích video pro theo NHÓM trận (người dùng 19/12 15:00: 5 trận / lượt cho nhanh). Mỗi tham số = 1 nhóm, chạy lần lượt; mở nhiều luồng = chạy nhiều lần với nhóm khác nhau.
#   nohup ./codex_nhom.sh "36 08 20 34 38" "31 06 26 41 23" > /dev/null 2>&1 &      Dừng êm: tạo file DUNG_VIDEO. Nhóm đã có báo cáo thì bỏ qua. Codex lỗi / hết usage: dừng, ghi lý do.
D=$(cd "$(dirname "$0")" && pwd); B=$(cd "$D/../.." && pwd); P=~/SacNuocAutoClick/.venv/bin/python; S=/private/tmp/claude-501/s/756992140192/scratchpad; L=$S/codex_video.log
ghi() { echo "$(date +%H:%M:%S) $*" >> "$L"; }
for nhom in "$@"; do
  [ -e "$D/DUNG_VIDEO" ] && { ghi "dung: co file DUNG_VIDEO"; exit 0; }
  N="nhom_${nhom// /_}"; R="$B/tai_lieu/phan_tich/video/$N.md"; n=0; ds=""
  [ -s "$R" ] && { ghi "bo qua $N: da co bao cao"; continue; }
  for t in $nhom; do
    n=$((n+1)); ds="$ds${ds:+, }tran_$t"
    while pgrep -f "lam_tran.py tran_$t " > /dev/null; do sleep 3; done
    [ -s "$D/tran_$t/anh/tong_quan_0.jpg" ] && [ -s "$D/tran_$t/mon.csv" ] && [ -s "$D/tran_$t/tran.mp4" ] || { ghi "trich tran_$t"; "$B/do_dac/nang.sh" $P "$D/lam_tran.py" tran_$t quet giay clip mon anh nhot >> "$S/lam_tran.log" 2>&1 || ghi "LOI trich tran_$t (xem lam_tran.log)"; }
  done
  mkdir -p "$S/pro5/$N"; sed -e "s/@N@/$n/g" -e "s/@DS@/$ds/g" -e "s/@R@/$N/g" "$D/de_bai_nhom.txt" > "$S/de_$N.txt"; ghi "codex $N ($n tran)"
  nice codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C "$B/.." --skip-git-repo-check -o "$S/${N}_out.md" - < "$S/de_$N.txt" > "$S/$N.log" 2>&1; k=$?
  if [ ! -s "$R" ]; then ghi "DUNG: $N codex ma $k, khong ra bao cao. $(tail -c 400 "$S/$N.log" | tr '\n' ' ')"; exit 1; fi
  ghi "xong $N ($(wc -l < "$R") dong)"
done
ghi "HET danh sach"
