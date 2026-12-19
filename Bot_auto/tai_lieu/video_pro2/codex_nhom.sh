#!/bin/bash
# Codex phân tích video pro theo NHÓM trận (người dùng 19/12 15:00: 5 trận / lượt). Mỗi tham số = 1 nhóm, chạy lần lượt; mở nhiều luồng = chạy nhiều lần với nhóm khác nhau.
#   python3 ../../do_dac/chay_roi.py /tmp/codex_roi.log bash ./codex_nhom.sh "36 08 20 34 38" "31 06 26 41 23"      Dừng êm: tạo file DUNG_VIDEO.
# ĐỨT GIỮA CHỪNG (hết credits, tắt phiên): chạy lại cùng lệnh là NỐI TIẾP phiên Codex cũ (id lưu ở phien/<nhóm>.id), không làm lại từ đầu. Nối không được thì mới chạy mới. Nhóm có báo cáo rồi thì bỏ qua.
D=$(cd "$(dirname "$0")" && pwd); B=$(cd "$D/../.." && pwd); P=~/SacNuocAutoClick/.venv/bin/python; S=/private/tmp/claude-501/s/756992140192/scratchpad; L=$S/codex_video.log; mkdir -p "$D/phien"
ghi() { echo "$(date +%H:%M:%S) $*" >> "$L"; }
het() { grep -q "out of credits\|usage limit" "$1"; }
for nhom in "$@"; do
  [ -e "$D/DUNG_VIDEO" ] && { ghi "dung: co file DUNG_VIDEO"; exit 0; }
  N="nhom_${nhom// /_}"; R="$B/tai_lieu/phan_tich/video/$N.md"; I="$D/phien/$N.id"; G="$S/$N.log"; n=0; ds=""; cho=0
  while pgrep -f "exec.*${N}_out.md" > /dev/null; do cho=1; sleep 5; done                  # luồng khác đang làm nhóm này
  [ -s "$R" ] && { ghi "xong $N ($(wc -l < "$R") dong)"; continue; }
  [ $cho = 1 ] && het "$G" && { ghi "DUNG: $N het credits"; exit 1; }
  for t in $nhom; do n=$((n+1)); ds="$ds${ds:+, }tran_$t"
    [ -s "$D/tran_$t/anh/tong_quan_0.jpg" ] && [ -s "$D/tran_$t/mon.csv" ] && [ -s "$D/tran_$t/tran.mp4" ] || { ghi "trich tran_$t"; "$B/do_dac/nang.sh" $P "$D/lam_tran.py" tran_$t quet giay clip mon anh nhot >> "$S/lam_tran.log" 2>&1 || ghi "LOI trich tran_$t"; }
  done
  mkdir -p "$S/pro5/$N"; sed -e "s/@N@/$n/g" -e "s/@DS@/$ds/g" -e "s/@R@/$N/g" "$D/de_bai_nhom.txt" > "$S/de_$N.txt"; id=$(cat "$I" 2>/dev/null); G="$S/${N}_$(date +%H%M%S).log"
  if [ -n "$id" ]; then
    ghi "codex NOI TIEP $N phien $id"
    ( cd "$B/.." && echo "Phiên trước bị ngắt vì hết usage. Làm TIẾP đúng đề bài cũ từ chỗ đang dở, không xem lại ảnh đã xem, rồi ghi báo cáo Bot_auto/tai_lieu/phan_tich/video/$N.md đủ $n trận ($ds)." | nice codex exec resume -m gpt-6.3-astra -c model_reasoning_effort="high" -c sandbox_mode="workspace-write" --skip-git-repo-check -o "$S/${N}_out.md" "$id" - ) > "$G" 2>&1; k=$?
    if [ ! -s "$R" ] && ! het "$G"; then ghi "noi tiep $N khong duoc (ma $k): $(tail -c 200 "$G" | tr '\n' ' ')"; id=""; G="$S/${N}_$(date +%H%M%S)b.log"; fi
  fi
  if [ -z "$id" ]; then
    ghi "codex $N ($n tran)"
    nice codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C "$B/.." --skip-git-repo-check -o "$S/${N}_out.md" - < "$S/de_$N.txt" > "$G" 2>&1 & c=$!
    for i in $(seq 60); do id=$(sed -n 's/^session id: //p' "$G" | head -1); [ -n "$id" ] && { echo "$id" > "$I"; break; }; sleep 1; done; wait $c; k=$?
  fi
  if [ ! -s "$R" ]; then ghi "DUNG: $N codex ma $k, khong ra bao cao. $(tail -c 300 "$G" | tr '\n' ' ')"; exit 1; fi
  ghi "xong $N ($(wc -l < "$R") dong)"
done
ghi "HET danh sach"
