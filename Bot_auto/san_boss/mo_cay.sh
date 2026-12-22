#!/bin/bash
# MOT LENH SAU KHI MAY KHOI DONG LAI: mo cac game, dang nhap, vao Kenh 6, bat cay vang + canh. (nguoi dung 20/12/2026 15:50)
#   python3 ../do_dac/chay_roi.py ban_ghi/mo_cay.log bash ./mo_cay.sh          Xem: tail -f ban_ghi/mo_cay.log
# NICK = "BAN:TEN" cach nhau dau cach (BAN = so ban cua dylib/mo_game.sh, TEN = "ten" trong treo/tai_khoan.json); nick DAU la nick danh chinh. Nick nao da mo san (cung ban, dang o sanh / phong) thi dung luon.
cd "$(dirname "$0")" || exit 1; PY=~/SacNuocAutoClick/.venv/bin/python; NICK=${NICK:-"6:hgxhq 1:HLM39 4:MaiNgx"}; ghi() { echo "$(date +%H:%M:%S) $*"; }
pgrep -f "bash ./cay_vang.sh$" > /dev/null && { ghi "cay vang dang chay: thoi"; exit 1; }
pid_ban() { local f="command$1.txt"; [ "$1" = 1 ] && f=command.txt; for p in $(pgrep -f "SacNuocOnline.app/Contents/MacOS"); do ps eww -o command= -p "$p" | grep -q "AUTOCLICK_FILE=[^ ]*/$f " && { echo "$p"; return; }; done; }
vao_kenh() { $PY - "$1" <<'K' 2>/dev/null
import sys, time; sys.path[:0] = ["../../treo", "../../cap", "../do_dac"]
import xep_do as xd
from doc_game import DocGame
p = int(sys.argv[1]); m = None; cs = xd.cua_so.CuaSo(xd.M.find_wid(p), xd.M.cmd_file(p), xd.M.click, p)
for i in range(5):
    try: g = DocGame(p); s = g.doc(); m = s and s["man"]; g.dong()
    except (OSError, RuntimeError): m = None
    if m in (2, 3): break
    if m == 1: cs.bam(676, 455)                 # man chon kenh: Kenh 6
    time.sleep(3)
print(m)
K
}
for i in $(seq 40); do t=$(sysctl -n vm.loadavg | awk '{print int($2)}'); [ "$t" -lt 25 ] && break; [ "$i" = 1 ] && ghi "may con nang (tai $t): doi"; sleep 5; done
DS=""
for x in $NICK; do b=${x%%:*}; n=${x#*:}; P=""
  for lan in 1 2; do
    P=$(pid_ban "$b"); m=""
    if [ -z "$P" ]; then $PY mo_nick.py "$b" "$n" > "ban_ghi/mo_$n.log" 2>&1; ma=$?; P=$(pid_ban "$b"); [ $ma = 2 ] && { ghi "$n: sai mat khau / phai xac minh: KHONG thu lai"; break; }; fi
    [ -n "$P" ] && m=$(vao_kenh "$P"); case "$m" in 2|3) break;; esac
    ghi "$n lan $lan: PID ${P:-?}, man ${m:-?}: chua vao duoc"; [ $lan = 1 ] && [ -n "$P" ] && { kill "$P"; sleep 5; }
  done
  case "$m" in 2|3) ghi "$n: PID $P, o sanh"; DS="$DS $P";; *) ghi "CAN NGUOI: $n khong vao duoc, dung"; exit 1;; esac
done
set -- $DS; CHU=$1; shift; PHU="$*"
CHU=$CHU KHACH="$PHU" python3 ../do_dac/chay_roi.py ban_ghi/cay_vang.log bash ./cay_vang.sh; CHU=$CHU PHU="$PHU" python3 ../do_dac/chay_roi.py ban_ghi/canh_cay.log bash ./canh_cay.sh
ghi "XONG: da bat cay, CHU=$CHU PHU=\"$PHU\""
