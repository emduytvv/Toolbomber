"""Thử nghiệm BOT 2000: phát một kế hoạch phím vào game, đồng thời chụp liên tục.

probe.py THU_MUC GIAY "t:phím:ms t:phím:ms ..."
  t   = giây tính từ lúc bắt đầu (F5 thường ở 0)
  phím = tên: F5 S W A D UP DOWN LEFT RIGHT SP 1..6 (số phụ) hoặc mã Mac
  ms  = giữ bao lâu (mặc định 80)
Ảnh lưu THU_MUC/<giây>.jpg (cỡ thật 800x632), ~12 khung/giây.
"""
import sys, os, time, subprocess, threading
import cv2
sys.path.insert(0, os.path.expanduser("~/SacNuocAutoClick"))
import macro as M

KEYS = {"F5": 96, "S": 1, "W": 13, "A": 0, "D": 2, "UP": 126, "DOWN": 125, "LEFT": 123, "RIGHT": 124,
        "SP": 49, "1": 83, "2": 84, "3": 85, "4": 86, "5": 87, "6": 88}


def main():
    out, dur, plan = sys.argv[1], float(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else ""
    os.makedirs(out, exist_ok=True)
    pid = int(subprocess.run(["pgrep", "-f", "SacNuocOnline.app/Contents/MacOS"], capture_output=True, text=True).stdout.split()[0])
    wid = M.find_wid(pid)
    ev = []
    for tok in plan.split():
        p = tok.split(":")
        t, k = float(p[0]), p[1]
        ms = float(p[2]) if len(p) > 2 else 80
        code = KEYS.get(k.upper(), None)
        code = int(k) if code is None else code
        ev += [(t, code, 1), (t + ms / 1000, code, 0)]
    ev.sort()
    ks = subprocess.Popen([os.path.expanduser("~/SacNuocAutoClick/key"), "stream"], stdin=subprocess.PIPE, text=True)
    t0 = time.perf_counter()
    stop = [False]

    def shooter():
        while not stop[0]:
            t = time.perf_counter() - t0
            a = M.grab_raw(wid)
            if a is not None:
                cv2.imwrite(f"{out}/{t:07.3f}.jpg", a, [cv2.IMWRITE_JPEG_QUALITY, 90])
            time.sleep(max(0, 0.08 - (time.perf_counter() - t0 - t)))

    th = threading.Thread(target=shooter, daemon=True); th.start()
    held = set()
    try:
        for t, code, d in ev:
            while time.perf_counter() - t0 < t: time.sleep(0.002)
            ks.stdin.write(f"{pid} {code} {d}\n"); ks.stdin.flush()
            (held.add if d else held.discard)(code)
        while time.perf_counter() - t0 < dur: time.sleep(0.01)
    finally:
        for c in held: ks.stdin.write(f"{pid} {c} 0\n")
        ks.stdin.close(); ks.wait(); stop[0] = True; th.join()
    print("xong", len(os.listdir(out)), "ảnh")


if __name__ == "__main__":
    main()
