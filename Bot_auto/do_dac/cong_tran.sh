#!/bin/bash
# MO KHOANG TRONG CHO TRAN THAT khi nhieu agent dang chay viec nang (23/12/2026, Claude chinh).
# Vi sao: tran that / lo giu khoa DOC QUYEN /tmp/sacnuoc_dang_danh; con viec nang (do_dac/nang.sh) nao dang chay la tran bao BAN (ma 10).
# Nhieu agent chay song song thi gan nhu khong luc nao trong. Script nay:
#   1. chiem het cho viec nang (1..6) -> viec nang MOI xep hang im lang trong nang.sh; viec dang chay thi doi no xong;
#   2. doi khoa "dang danh" het nguoi giu;
#   3. chay lenh (tran that tu lay khoa doc quyen); xong thi tra cho.
# Dung:  bash do_dac/cong_tran.sh lenh tham_so...        (lenh KHONG di qua nang.sh)
#        CONG_THU=1 bash do_dac/cong_tran.sh true         thu: chi chiem cho + doi khoa roi tra ngay
# Dung giua chung: kill -TERM <PID script nay> -> chuyen TERM cho tien trinh tran that, DOI no don phong xong, roi tra cho.
D=/tmp/sacnuoc_nang; mkdir -p "$D"; giu=""
log() { echo "$(date +%H:%M:%S) [cong] $*"; }
tra() { for i in $giu; do rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; done; giu=""; }
trap 'tra' EXIT
# TERM: gui TERM cho CHAU truoc (lenh "bash -c 'a; b'" khong chuyen tin hieu cho con cua no: 23/12 17:16 tool tran that thanh mo coi, danh tiep 1 tran), doi chung don xong roi moi tra cho.
dung() { log "nhan TERM"; local ds=""; [ -n "$con" ] && ds=$(pgrep -P "$con" 2>/dev/null); for p in $ds; do kill -TERM "$p" 2>/dev/null; done; [ -z "$ds" ] && [ -n "$con" ] && kill -TERM "$con" 2>/dev/null
  for p in $ds; do while kill -0 "$p" 2>/dev/null; do sleep 2; done; done; [ -n "$con" ] && kill -TERM "$con" 2>/dev/null; wait "$con" 2>/dev/null; log "lenh con da dung"; exit 143; }
trap dung TERM INT
t0=$(date +%s)
while :; do
  du=1
  for i in 1 2 3 4 5 6; do
    case " $giu " in *" $i "*) continue;; esac
    if mkdir "$D/$i" 2>/dev/null; then echo $$ > "$D/$i/pid"; giu="$giu $i"; log "giu cho $i"
    else
      p=$(cat "$D/$i/pid" 2>/dev/null)
      if [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; then rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; fi
      du=0
    fi
  done
  [ $du = 1 ] && break
  [ $(( $(date +%s) - t0 )) -gt ${CONG_CHO:-900} ] && { log "qua ${CONG_CHO:-900} s van chua chiem du cho: thoi"; exit 10; }
  sleep 0.2      # nhanh hon vong 1 s cua nang.sh de gianh duoc cho vua trong (23/12 19:19: 900 s khong gianh noi cho thu 6)
done
log "da giu du cho; doi khoa dang danh trong"
while :; do
  /usr/bin/python3 -c '
import fcntl, os, sys
fd = os.open("/tmp/sacnuoc_dang_danh", os.O_RDWR | os.O_CREAT, 0o644)
try: fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
except OSError: sys.exit(1)
' && break
  [ $(( $(date +%s) - t0 )) -gt ${CONG_CHO:-900} ] && { log "qua han ma khoa van ban: thoi"; exit 10; }
  sleep 1
done
log "khoa trong sau $(( $(date +%s) - t0 )) s; chay: $*"
"$@" &
con=$!; wait "$con"; ma=$?
log "lenh xong ma $ma; tra cho"
exit $ma
