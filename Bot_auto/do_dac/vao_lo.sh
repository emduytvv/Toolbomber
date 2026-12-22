#!/bin/bash
# VAO LO, co uu tien: giu dan 3 cho cua nang.sh (viec nang dang chay cu xong, viec moi phai doi), du 3 cho + khoa trong thi tha cho va goi danh_lo.py ngay (no tu giu khoa dang danh).
# danh_lo bao ban (10) / may chua sach (1) thi thu lai. Toi da ~60 phut. Ma khac thi dung, tra ma do.
#   python3 do_dac/chay_roi.py do_dac/ban_ghi/loN.log bash do_dac/vao_lo.sh --cu C --moi M --so 8 --ten loN
cd "$(dirname "$0")/.." || exit 2; PY=${PY:-$HOME/SacNuocAutoClick/.venv/bin/python}; D=/tmp/sacnuoc_nang; mkdir -p "$D"; GIU=""
tha() { for i in $GIU; do [ "$(cat "$D/$i/pid" 2>/dev/null)" = "$$" ] && { rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; }; done; GIU=""; }
trap 'tha; exit 143' TERM INT; trap tha EXIT
giu() { for i in 1 2 3; do case " $GIU " in *" $i "*) continue;; esac
    p=$(cat "$D/$i/pid" 2>/dev/null); if [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; then rm -f "$D/$i/pid"; rmdir "$D/$i" 2>/dev/null; fi
    if mkdir "$D/$i" 2>/dev/null; then echo $$ > "$D/$i/pid"; GIU="$GIU $i"; fi; done; [ "$(echo $GIU | wc -w | tr -d ' ')" = 3 ]; }
trong() { /usr/bin/python3 -c 'import fcntl,os,sys
fd=os.open("/tmp/sacnuoc_dang_danh",os.O_RDWR|os.O_CREAT,0o644)
try: fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
except OSError: sys.exit(1)'; }
for i in $(seq 1 1200); do
  if giu && trong; then
    tha; "$PY" -u nao_pro/danh_lo.py "$@"; m=$?
    if [ $m -ne 10 ] && [ $m -ne 1 ]; then echo "XONG_LO ma $m"; exit $m; fi
    echo "$(date +%H:%M:%S) vao_lo: ma $m, thu lai"; sleep 10
    # game treo lau o sanh bi vang ve man dang nhap (23/12/2026 ~03:57): dang nhap lai dung nick, toi da 2 lan
    if [ ${DN:-0} -lt 2 ] && P=$("$PY" nao_pro/truoc_tran.py 2>/dev/null | grep "đang ở màn đăng nhập" | grep -o "PID [0-9]*" | grep -o "[0-9]*"); then DN=$(( ${DN:-0} + 1 )); (cd san_boss && "$PY" mo_nick.py dang_nhap "$P" HLM36 2>&1 | tail -2); fi
  fi
  sleep 3
done
echo "XONG_LO ma 10 (cho qua lau)"; exit 10
