#!/bin/bash
# Lần lượt từng cặp trận: trích dữ liệu (lam_tran.py) rồi Codex phân tích 2 trận / lượt. Chạy rời, không cần Claude.   codex_cap.sh "02 09" "15 14" ...
# Dừng êm: tạo file DUNG_VIDEO cạnh script. Codex lỗi / hết usage thì dừng và ghi lý do vào log.
D=$(cd "$(dirname "$0")" && pwd); B=$(cd "$D/../.." && pwd); P=~/SacNuocAutoClick/.venv/bin/python; S=/private/tmp/claude-501/s/756992140192/scratchpad; L=$S/codex_video.log
ghi() { echo "$(date +%H:%M:%S) $*" >> "$L"; }
for cap in "$@"; do
  [ -e "$D/DUNG_VIDEO" ] && { ghi "dung: co file DUNG_VIDEO"; exit 0; }
  set -- $cap; a=$1; b=$2; R="$B/tai_lieu/phan_tich/video/tran_${a}_${b}.md"
  [ -s "$R" ] && { ghi "bo qua $a $b: da co bao cao"; continue; }
  for t in $a $b; do
    [ -s "$D/tran_$t/anh/tong_quan_0.jpg" ] && [ -s "$D/tran_$t/mon.csv" ] && [ -s "$D/tran_$t/tran.mp4" ] || { ghi "trich tran_$t"; "$B/do_dac/nang.sh" $P "$D/lam_tran.py" tran_$t quet giay clip mon anh nhot >> "$S/lam_tran.log" 2>&1 || ghi "LOI trich tran_$t (xem lam_tran.log)"; }
  done
  sed -e "s/@A@/$a/g" -e "s/@B@/$b/g" "$D/de_bai_cap.txt" > "$S/de_$a$b.txt"; ghi "codex tran_$a + tran_$b"
  nice codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C "$B/.." --skip-git-repo-check -o "$S/video_${a}_${b}_out.md" - < "$S/de_$a$b.txt" > "$S/video_${a}_${b}.log" 2>&1; k=$?
  if [ ! -s "$R" ]; then ghi "DUNG: codex ma $k, khong ra bao cao. $(tail -c 400 "$S/video_${a}_${b}.log" | tr '\n' ' ')"; exit 1; fi
  ghi "xong $a $b ($(wc -l < "$R") dong)"
done
ghi "HET danh sach"
