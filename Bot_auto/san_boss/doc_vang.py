"""Đọc vàng thật của nick đang ở sảnh / phòng chờ (mở SIÊU THỊ, đọc số, thoát; không mua).   python doc_vang.py PID ...
Vàng thưởng cộng trễ 10-30 s sau trận."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "do_dac"))
from mua_radar import md


def vang(pid):
    s = md.Shop(pid, True)
    try:
        a = s.anh()
        if not s.trong_shop(a): s.bam(*md.SIEU_THI)
        if s.cho(s.trong_shop, 8) is None: return None
        v = None
        for _ in range(60):
            x = md.doc_vang(s.anh())
            if x is not None and x == v: break
            v = x; md.time.sleep(0.1)
        s.bam(*md.VE); s.cho(lambda a: not s.trong_shop(a), 6); return v
    finally: s.dong()


if __name__ == "__main__":
    for p in sys.argv[1:]: p = p.split(":")[0]; print(p, vang(int(p)))      # nhận cả PID:TÊN
