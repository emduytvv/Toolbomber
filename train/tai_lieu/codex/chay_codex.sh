#!/bin/bash
# Phân tích 1 lô bằng Codex: MỖI MỤC 1 lệnh chạy song song, rồi 1 lệnh gộp + thêm MUC_LUC.
# Dùng:  bash train/tai_lieu/codex/chay_codex.sh <tên tóm tắt không .md> <bản> ["ghi chú lô"] [mục ...]
#   vd:  bash train/tai_lieu/codex/chay_codex.sh 20261216_130324_20261216_131553 tu10 "6 trận, 27,5 điểm"
#   mục mặc định: di_chuyen ne farm nhat_do nhan_dien bat_thuong  (tên file muc_<mục>.md cùng thư mục)
# Ra: train/tai_lieu/phan_tich/<tóm tắt rút gọn>_<bản>_<mục>.md + <…>_<bản>_gop.md ; log Codex ở $BC.
# Chạy bằng bash (không zsh). Thêm mục mới = thêm file muc_<tên>.md, không cần sửa script.
set -u
cd ~/BomberTool
D=train/tai_lieu/codex
LO=$1; BAN=$2; GHI=${3:-}; shift 2; [ $# -gt 0 ] && shift
MUC=("$@"); [ ${#MUC[@]} -eq 0 ] && MUC=(di_chuyen ne farm nhat_do nhan_dien bat_thuong)
TT=train/tai_lieu/tom_tat/$LO.md
[ -f "$TT" ] || { echo "không thấy $TT"; exit 1; }
TEN=$(echo "$LO" | cut -d_ -f1-2)
BC=${BC:-/tmp/codex_bc}; mkdir -p "$BC"
CHUNG=$(cat $D/CHUNG.md)
CODEX=(codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C ~/BomberTool --skip-git-repo-check)
for m in "${MUC[@]}"; do
  [ -f "$D/muc_$m.md" ] || { echo "thiếu $D/muc_$m.md"; continue; }
  OUT=train/tai_lieu/phan_tich/${TEN}_${BAN}_${m}.md
  "${CODEX[@]}" -o "$BC/${TEN}_${m}.txt" "$CHUNG

$(cat $D/muc_$m.md)

LÔ: bản $BAN. $GHI. Tóm tắt: $TT. Ghi DUY NHẤT file $OUT." > "$BC/log_${TEN}_${m}.txt" 2>&1 &
done
wait
echo "$(date +%H:%M) xong ${#MUC[@]} mục, gộp"
"${CODEX[@]}" -o "$BC/${TEN}_gop.txt" "$CHUNG

Đề: GỘP các file train/tai_lieu/phan_tich/${TEN}_${BAN}_*.md (mỗi file 1 mục của lô bản $BAN, tóm tắt $TT) thành
train/tai_lieu/phan_tich/${TEN}_${BAN}_gop.md: (1) 5 dòng tóm cả lô (điểm, so bản trước theo train/DANG_LAM.md mục 2);
(2) mỗi mục 2–3 ý chính kèm link file mục; (3) 5 việc nên sửa tiếp xếp theo tác dụng (gộp trùng giữa các mục, ghi mục
nguồn); (4) điểm các mục mâu thuẫn nhau nếu có. Được đọc thêm dữ liệu để phân xử. Sau đó thêm vào
train/tai_lieu/phan_tich/MUC_LUC.md các dòng trỏ tới file gộp + từng file mục (theo kiểu dòng sẵn có). Chỉ ghi 2 file đó." > "$BC/log_${TEN}_gop.txt" 2>&1
echo "$(date +%H:%M) XONG: train/tai_lieu/phan_tich/${TEN}_${BAN}_gop.md"
