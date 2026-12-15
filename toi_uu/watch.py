"""watch.py GIAY -> chỉ chụp (không bấm). Đếm trận thắng / bỏ trận; mỗi lần bỏ trận lưu 8 s khung trước đó vào miss/<t>/"""
import sys, os, time, collections, cv2, numpy as np
sys.path.insert(0, os.path.expanduser("~/SacNuocAutoClick")); import macro as M
D = os.path.dirname(os.path.abspath(__file__))
pid = int(os.popen("pgrep -f SacNuocOnline.app/Contents/MacOS").read().split()[0]); wid = M.find_wid(pid)
M._mau.update(np.load(os.path.expanduser("~/SacNuocAutoClick/tao_phong_mau.npz")))
def m(a, pts, key, th=10): return all(float(np.abs(a[y-12:y+12, x-12:x+12].astype(np.int16) - M._mau[f"{key}_{j}"]).mean()) < th for j, (x, y) in enumerate(pts))
buf = collections.deque(maxlen=130); end = time.time() + float(sys.argv[1])
wins = fails = 0; was_won = was_dy = False; last_dump = 0
while time.time() < end:
    t = time.time(); a = M.grab_raw(wid)
    if a is None or a.shape[:2] != (632, 800): time.sleep(0.1); continue
    buf.append((t, cv2.resize(a, (400, 316))))
    w = M.in_match(a) and M.won(a); dy = m(a, M.CONFIRM_PTS, "dy")
    if w and not was_won: wins += 1
    if dy and not was_dy and t - last_dump > 5:
        fails += 1; last_dump = t; d = f"{D}/{int(t)}"; os.makedirs(d, exist_ok=True)
        for tt, im in list(buf): cv2.imwrite(f"{d}/{tt:.3f}.jpg", im)
        print(time.strftime("%H:%M:%S"), "bỏ trận -> lưu", d, flush=True)
    was_won, was_dy = w, dy
    time.sleep(max(0, 0.06 - (time.time() - t)))
print(f"KQ: thắng {wins}, bỏ trận {fails}", flush=True)
