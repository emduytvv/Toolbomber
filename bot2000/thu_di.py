"""Thử riêng phần đi đầu trận (không đặt bóng): thu_di.py PID "t:phím:ms ..."
Chờ phòng chờ, F5, phát các phím theo giờ (giây từ F5), ghi vị trí nhân vật mỗi khung từ 2,8 s tới 6 s.
Phím: W A S D (chữ) hoặc LEN XUONG TRAI PHAI (mũi tên)."""
import sys, os, time, subprocess
sys.path.insert(0, os.path.expanduser("~/SacNuocAutoClick")); import macro as M
import b2k

KEYS = {"W": 13, "A": 0, "S": 1, "D": 2, "LEN": 126, "XUONG": 125, "TRAI": 123, "PHAI": 124, "F5": 96}
pid = int(sys.argv[1]); wid = M.find_wid(pid)
ev = []
for tok in sys.argv[2].split():
    t, k, ms = tok.split(":"); ev += [(float(t), KEYS[k], 1), (float(t) + float(ms) / 1000, KEYS[k], 0)]
ev.sort()
end = time.time() + 120
while time.time() < end and not M.in_room(M.grab(wid)): time.sleep(0.2)
ks = subprocess.Popen([os.path.expanduser("~/SacNuocAutoClick/key"), "stream"], stdin=subprocess.PIPE, text=True)
t0 = time.perf_counter(); ks.stdin.write(f"{pid} 96 1\n"); ks.stdin.flush(); time.sleep(0.08)
ks.stdin.write(f"{pid} 96 0\n"); ks.stdin.flush()
i = 0; last = None
try:
    while time.perf_counter() - t0 < 6.0:
        t = time.perf_counter() - t0
        while i < len(ev) and ev[i][0] <= t:
            ks.stdin.write(f"{pid} {ev[i][1]} {ev[i][2]}\n"); ks.stdin.flush()
            print(f"{t:5.2f} phím {ev[i][1]} {'nhấn' if ev[i][2] else 'nhả'}"); i += 1
        if t > 2.8:
            a = M.grab_raw(wid); p = a is not None and b2k.me(a, src=True)
            s = f"{b2k.cell_of(p[0], p[1])} {p[2]} ({p[0]:.0f},{p[1]:.0f})" if p else "-"
            if s != last: print(f"{t:5.2f} vị trí {s}"); last = s
        time.sleep(0.01)
finally:
    for _, c, _ in ev: ks.stdin.write(f"{pid} {c} 0\n")
    ks.stdin.close(); ks.wait()
