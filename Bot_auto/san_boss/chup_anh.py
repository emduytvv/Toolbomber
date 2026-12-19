"""Chụp 2 cửa sổ game 1 hình / giây ở tiến trình riêng (không làm chậm vòng chơi).   python chup_anh.py THU_MUC PID:TEN ...   dừng: SIGTERM
Có file THU_MUC/NHANH (boss gục, map thưởng) thì chụp 5 hình / giây.
Tên ảnh = <TEN>_<giờ máy time.time()>.jpg; đối chiếu bản ghi qua sự kiện "gio_may"."""
import os, sys, time, signal
import cv2
G = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path[:0] = [os.path.join(G, "dylib"), os.path.expanduser("~/SacNuocAutoClick")]
import cua_so, macro as M
signal.signal(signal.SIGTERM, lambda *_: sys.exit(0)); tm = sys.argv[1]; os.makedirs(tm, exist_ok=True); ds = [(x.split(":")[1], M.find_wid(int(x.split(":")[0]))) for x in sys.argv[2:]]
while os.getppid() != 1:
    t0 = time.time()
    for ten, w in ds:
        a, _ = cua_so.chup(w)
        if a is not None: cv2.imwrite(f"{tm}/{ten}_{time.time():.2f}.jpg", a, [cv2.IMWRITE_JPEG_QUALITY, 80])
    time.sleep(max(0, (0.2 if os.path.exists(tm + "/NHANH") else 1.0) - time.time() + t0))
