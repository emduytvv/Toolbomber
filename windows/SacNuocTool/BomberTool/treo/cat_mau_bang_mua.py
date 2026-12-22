"""Cắt lại mẫu BẢNG MUA của shop (game 3.1.1, Windows 800x600). Bảng mua phải đang mở (bấm MUA một món trả bằng vàng).
Chỉ gõ số vào ô rồi bấm HỦY: KHÔNG mua.

    python treo/cat_mau_bang_mua.py PID
Ghi: mau/shop/bang_mua, tieu_de, o_so_999, o_so_99, tong_vang (bản cũ ở mau/shop_mac296/)."""
import sys, os, time
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import cv2, numpy as np
import mua_do as MD
import macro as M

pid = int(sys.argv[1]); s = MD.Shop(pid, True)
cu = f"{D}/mau/shop_mac296"
sz = lambda k: cv2.imread(f"{cu}/{k}.png").shape[:2]
luu = lambda k, a, x, y: (cv2.imwrite(f"{MD.MD}/{k}.png", a[y:y + sz(k)[0], x:x + sz(k)[1]]), print("cắt", k))

a = s.anh()
luu("bang_mua", a, 288, 333); luu("tieu_de", a, 260, 228)
print("tên món trong bảng:", MD.ten_bang(a))
for so in ("999", "99"):
    s.bam(*MD.O_SO); time.sleep(0.25)
    for _ in range(4): s.phim(51)                       # Backspace
    for ch in so: s.phim(25); time.sleep(0.15)          # phím 9
    s.bam(*MD.NUT_VANG); time.sleep(0.5)
    a = s.anh(); cv2.imwrite(f"{MD.ANH_LOI}_bang_{so}.png", a)
    luu(f"o_so_{so}", a, 359, 336)
    if so == "999":
        # chữ "vàng" cuối dòng Tổng: tìm cột chữ sáng cuối cùng trong dải dòng Tổng rồi cắt 40 px trước nó
        r = a[366:384, 330:475].min(2) > 200
        cols = np.where(r.any(0))[0]
        x1 = 330 + int(cols.max()) + 2 if len(cols) else 455
        y0 = 365; h, w = 20, 40
        cv2.imwrite(f"{MD.MD}/tong_vang.png", a[y0:y0 + h, x1 - w:x1]); print("cắt tong_vang ở", (x1 - w, y0))
s.bam(*MD.HUY); time.sleep(0.8)
print("đã HỦY, còn bảng:", s.co_bang(s.anh()))
s.dong()
