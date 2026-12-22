#!/bin/bash
# chuyen_t5.sh: CHUYEN du lieu lon cua train/du_lieu sang o Samsung T5 (16/12/2026, nguoi dung chot), tung thu muc:
#   rsync -a -> kiem so file + tong byte khop -> doi ten ban may thanh .xoa_<ten> -> symlink cung ten tro sang T5 -> xoa ban may.
# Thu muc dang duoc ghi (co file sua trong 15 phut gan nhat) thi de sau (vong lap lai toi het).
#
#   nice bash train/cong_cu/chuyen_t5.sh ghi            # chuyen tung luot trong du_lieu/ghi/ (cu truoc)
#   nice bash train/cong_cu/chuyen_t5.sh khac           # chuyen cache_* / nd_bong (> 100 MB) trong du_lieu/
#   nice bash train/cong_cu/chuyen_t5.sh doi_ghi        # khi ghi/ chi con symlink: doi CA thu muc ghi thanh 1 symlink -> T5
# Log: du_lieu/log/chuyen_t5.log (HH:MM:SS noi dung). Khong xoa gi truoc khi kiem khop.
T5=/Volumes/Samsung_T5/BomberTool/du_lieu
DL="$(cd "$(dirname "$0")/.." && pwd)/du_lieu"
LOG="$DL/log/chuyen_t5.log"
log() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
[ -d /Volumes/Samsung_T5 ] || { echo "cam o Samsung T5"; exit 1; }

dem() {  # <thu_muc>: "so_file tong_byte"
  find "$1" -type f -print0 | xargs -0 stat -f %z 2>/dev/null | awk '{n++; s+=$1} END {printf "%d %d", n, s}'
}

chuyen_mot() {  # <thu_muc_may> <thu_muc_T5>   (0 = xong / da la symlink, 2 = dang ghi: de sau, 1 = loi)
  local src="$1" dst="$2" ten
  ten="$(basename "$src")"
  [ -L "$src" ] && return 0
  if [ -n "$(find "$src" -mmin -15 -print -quit)" ]; then log "BOQUA $ten (sua trong 15 phut)"; return 2; fi
  mkdir -p "$dst" || return 1
  rsync -a "$src/" "$dst/" || { log "LOI rsync $ten"; return 1; }
  local a b; a="$(dem "$src")"; b="$(dem "$dst")"
  if [ "$a" != "$b" ]; then log "LOI khong khop $ten may=[$a] T5=[$b] (giu nguyen ban may)"; return 1; fi
  # file moi xuat hien sau rsync (hiem): neu co thi khong doi
  if [ -n "$(find "$src" -mmin -1 -print -quit)" ]; then log "BOQUA $ten (vua bi sua sau rsync)"; return 2; fi
  mv "$src" "$(dirname "$src")/.xoa_$ten" && ln -s "$dst" "$src" && rm -rf "$(dirname "$src")/.xoa_$ten" || { log "LOI doi symlink $ten"; return 1; }
  log "XONG $ten ($a)"
  return 0
}

case "$1" in
  ghi)
    mkdir -p "$T5/ghi"
    while :; do
      con=0
      for d in $(ls "$DL/ghi"); do
        [ -d "$DL/ghi/$d" ] || continue
        [ -L "$DL/ghi/$d" ] && continue
        chuyen_mot "$DL/ghi/$d" "$T5/ghi/$d"; r=$?
        [ $r -ne 0 ] && con=1
      done
      [ $con -eq 0 ] && break
      log "con thu muc chua chuyen: cho 120 s roi lap lai"; sleep 120
      [ -n "$LAP_TOI_DA" ] && { LAP_TOI_DA=$((LAP_TOI_DA-1)); [ $LAP_TOI_DA -le 0 ] && break; }
    done
    log "ghi: het vong chuyen; df: $(df -h / | tail -1 | awk '{print $4}') con trong"
    ;;
  khac)
    for d in "$DL"/*; do
      n="$(basename "$d")"
      case "$n" in ghi|log) continue;; esac
      [ -d "$d" ] && [ ! -L "$d" ] || continue
      kb=$(du -sk "$d" | awk '{print $1}')
      [ "$kb" -gt 102400 ] || continue
      chuyen_mot "$d" "$T5/$n"
    done
    ;;
  doi_ghi)
    for d in "$DL"/ghi/*; do [ -L "$d" ] || { [ -e "$d" ] && { echo "con thu muc that: $d"; exit 1; }; }; done
    mv "$DL/ghi" "$DL/.ghi_cu" && ln -s "$T5/ghi" "$DL/ghi" || exit 1
    find "$DL/.ghi_cu" -mindepth 1 -maxdepth 1 \( -type l -o -name .DS_Store \) -delete
    rmdir "$DL/.ghi_cu" && log "DOI du_lieu/ghi -> symlink $T5/ghi"
    ;;
esac
