#!/bin/bash
# VAO LO khi may ranh: thu lai danh_lo.py khi no bao ban (ma 10) / may chua sach vi viec nang (ma 1), toi da ~40 phut. Ma khac thi dung va tra ma do.
#   python3 do_dac/chay_roi.py do_dac/ban_ghi/loN.log bash do_dac/vao_lo.sh --cu C --moi M --so 8 --ten loN
cd "$(dirname "$0")/.." || exit 2; PY=${PY:-$HOME/SacNuocAutoClick/.venv/bin/python}
for i in $(seq 1 160); do
  if /usr/bin/python3 -c 'import fcntl,os,sys
fd=os.open("/tmp/sacnuoc_dang_danh",os.O_RDWR|os.O_CREAT,0o644)
try: fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
except OSError: sys.exit(1)' && ! { for f in /tmp/sacnuoc_nang/*/pid; do [ -e "$f" ] && kill -0 "$(cat "$f")" 2>/dev/null && echo ban; done | grep -q ban; }; then
    "$PY" -u nao_pro/danh_lo.py "$@"; m=$?
    if [ $m -ne 10 ] && [ $m -ne 1 ]; then echo "XONG_LO ma $m"; exit $m; fi
    echo "$(date +%H:%M:%S) vao_lo: ma $m, thu lai lan $i"; sleep 12
  fi
  sleep 3
done
echo "XONG_LO ma 10 (cho qua lau)"; exit 10
