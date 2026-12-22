#!/bin/bash
# ĐỒNG BỘ DỮ LIỆU NẶNG KHÔNG VÀO GIT qua iCloud Drive (2 máy Mac dùng chung iCloud; người dùng chốt 22/12/2026).
#   bash dong_bo_icloud.sh day    chép máy này -> iCloud (chỉ thêm / cập nhật, không xoá bên iCloud)
#   bash dong_bo_icloud.sh keo    chép iCloud -> máy này (sau khi clone git ở máy mới)
#   bash dong_bo_icloud.sh xem    so 2 bên, không chép
# Thư mục iCloud: ~/Library/Mobile Documents/com~apple~CloudDocs/BomberTool_du_lieu/ (giữ nguyên đường dẫn như trong dự án).
# Máy bật "Tối ưu dung lượng Mac": trước khi keo, mở thư mục trên Finder, bấm chuột phải -> Tải về.
# Thêm dữ liệu mới cần giữ: thêm đường dẫn vào DS dưới đây (đường dẫn tính từ gốc BomberTool, thư mục có dấu / cuối).
set -u
GOC=$(cd "$(dirname "$0")" && pwd)
IC="$HOME/Library/Mobile Documents/com~apple~CloudDocs/BomberTool_du_lieu"
DS=(
  "Bot_auto/tai_lieu/video_pro2/"
  "Bot_auto/tai_lieu/slide_nguon/"
  "Bot_auto/bo_nho/do/vi_tri_mau.npz"
  "bot2000/"
  "BOT800.md"
  "TOI_UU.md"
  "toi_uu/"
)
che=${1:-xem}
case "$che" in day|keo|xem) ;; *) echo "dùng: bash dong_bo_icloud.sh day|keo|xem"; exit 2;; esac
[ -d "$HOME/Library/Mobile Documents/com~apple~CloudDocs" ] || { echo "không thấy iCloud Drive trên máy này"; exit 2; }
mkdir -p "$IC"; loi=0
for p in "${DS[@]}"; do
  if [ "$che" = keo ]; then nguon="$IC/$p"; dich="$GOC/$p"; else nguon="$GOC/$p"; dich="$IC/$p"; fi
  [ -e "${nguon%/}" ] || { echo "bỏ qua (không có): ${nguon%/}"; continue; }
  mkdir -p "$(dirname "${dich%/}")"
  if [ "$che" = xem ]; then rsync -a --dry-run --itemize-changes --exclude .DS_Store "$nguon" "$dich" | sed "s#^#$p: #" | head -5
  else rsync -a --exclude .DS_Store "$nguon" "$dich" && echo "xong $che: $p" || { echo "LỖI $che: $p"; loi=1; }; fi
done
exit $loi
