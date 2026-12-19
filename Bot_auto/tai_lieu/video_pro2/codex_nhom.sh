#!/bin/bash
# Codex phân tích video pro theo NHÓM 3 trận, 1 luồng (người dùng 19/12 17:05; 5 trận nhanh hết usage). Mỗi tham số = 1 nhóm, chạy lần lượt; nhiều luồng = chạy nhiều lần với nhóm khác nhau.
#   python3 ../../do_dac/chay_roi.py /tmp/codex_roi.log bash ./codex_nhom.sh "36 08 20 34 38" "31 06 26 41 23"      Dừng êm: tạo file DUNG_VIDEO.
# ĐỨT GIỮA CHỪNG: chạy lại cùng lệnh là LÀM TIẾP. Codex ghi báo cáo sau từng trận, phiên mới giữ các trận đã ghi, dùng lại ảnh đã cắt + lời nhận xét rút từ phiên cũ (rut_phien.py).
# Không dùng `codex exec resume` cho video: phiên toàn ảnh (27 MB) bị server cắt kết nối (19/12 15:31–15:42). Báo cáo đủ = có dòng <!-- DU -->.
D=$(cd "$(dirname "$0")" && pwd); B=$(cd "$D/../.." && pwd); P=~/SacNuocAutoClick/.venv/bin/python; S=/private/tmp/claude-501/s/756992140192/scratchpad; L=$S/codex_video.log; mkdir -p "$D/phien"
ghi() { echo "$(date +%H:%M:%S) $*" >> "$L"; }
for nhom in "$@"; do
  [ -e "$D/DUNG_VIDEO" ] && { ghi "dung: co file DUNG_VIDEO"; exit 0; }
  N="nhom_${nhom// /_}"; R="$B/tai_lieu/phan_tich/video/$N.md"; I="$D/phien/$N.id"; n=0; ds=""; cho=0
  while pgrep -f "exec.*${N}_out.md" > /dev/null; do cho=1; sleep 5; done                  # đang có luồng làm nhóm này
  [ $cho = 1 ] && [ -s "$R" ] && ! grep -q "<!-- DU -->" "$R" && [ -s "$S/${N}_out.md" ] && echo "<!-- DU -->" >> "$R"      # phiên chạy bằng đề cũ, đã xong
  grep -q "<!-- DU -->" "$R" 2>/dev/null && { ghi "xong $N ($(wc -l < "$R") dong)"; continue; }
  for t in $nhom; do n=$((n+1)); ds="$ds${ds:+, }tran_$t"
    [ -s "$D/tran_$t/anh/tong_quan_0.jpg" ] && [ -s "$D/tran_$t/mon.csv" ] && [ -s "$D/tran_$t/tran.mp4" ] || { ghi "trich tran_$t"; "$B/do_dac/nang.sh" $P "$D/lam_tran.py" tran_$t quet giay clip mon anh nhot >> "$S/lam_tran.log" 2>&1 || ghi "LOI trich tran_$t"; }
  done
  [ -s "$I" ] && python3 "$D/rut_phien.py" $(cat "$I") > "$S/ghi_chu_$N.md" 2>/dev/null
  mkdir -p "$S/pro5/$N"; sed -e "s/@N@/$n/g" -e "s/@DS@/$ds/g" -e "s/@R@/$N/g" "$D/de_bai_nhom.txt" > "$S/de_$N.txt"; G="$S/${N}_$(date +%H%M%S).log"; rm -f "$S/${N}_out.md"
  ghi "codex $N ($n tran$([ -s "$I" ] && echo ", lam tiep"))"
  nice codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C "$B/.." --skip-git-repo-check -o "$S/${N}_out.md" - < "$S/de_$N.txt" > "$G" 2>&1 & c=$!
  for i in $(seq 60); do id=$(sed -n 's/^session id: //p' "$G" | head -1); [ -n "$id" ] && { echo "$id" >> "$I"; break; }; sleep 1; done; wait $c; k=$?
  if ! grep -q "<!-- DU -->" "$R" 2>/dev/null; then ghi "DUNG: $N codex ma $k, chua du bao cao ($(grep -c . "$R" 2>/dev/null) dong da ghi). $(tail -c 300 "$G" | tr '\n' ' ')"; exit 1; fi
  ghi "xong $N ($(wc -l < "$R") dong)"
done
ghi "HET danh sach"
