"""kiem_thoi_gian.py: kiểm BÓNG không cần đáp án, trên các trận đã ghi (du_lieu/ghi/*/*.jpg): bóng thật sống <= ~3 s rồi nổ
(ô đó thành nước). Đếm: vệt bóng (ô có bóng ở các khung liền nhau), % vệt sống > 3,5 s (nghi đồ vật / nhầm),
% vệt kết thúc bằng nước tại ô (nổ thật). Dùng: .venv/bin/python train/kiem_tra/kiem_thoi_gian.py [thư mục ghi ...]"""
import sys, os, glob
import cv2
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))   # gốc train/
from chung import hang_so  # noqa: thêm ../cap vào sys.path
from chung.hang_so import GHI
from nhan_dien.nhin_ban import bong_va_nuoc, toi_o


def mot_tran(thu, buoc=1):
    anh = sorted(glob.glob(os.path.join(thu, "*.jpg")))[::buoc]
    dang = {}; xong = []   # ô -> [t đầu, t cuối, số lần mất]
    for p in anh:
        try: t = float(os.path.basename(p)[:-4])
        except ValueError: continue
        a = cv2.imread(p)
        if a is None: continue
        pp = toi_o(a); toi = (int(pp[0]), int(pp[1])) if pp else None
        bong, nuoc = bong_va_nuoc(a, toi, p=pp)
        for o in bong:
            if o in dang: dang[o][1] = t
            else: dang[o] = [t, t]
        for o in list(dang):
            if o in bong: continue
            if t - dang[o][1] > 0.45:   # mất > 0,45 s: vệt kết thúc
                t0, t1 = dang.pop(o); xong.append((o, t0, t1, any(abs(o[0] - q[0]) + abs(o[1] - q[1]) <= 0 for q in nuoc)))
            elif o in nuoc:   # thành nước: nổ
                t0, t1 = dang.pop(o); xong.append((o, t0, t1, True))
    return xong


if __name__ == "__main__":
    ds = sys.argv[1:] or sorted(glob.glob(os.path.join(GHI, "*")))
    tong = lau = no = 0; vi_du = []
    for thu in ds:
        x = [v for v in mot_tran(thu) if v[2] - v[1] >= 0.25]   # bỏ vệt 1 khung
        if not x: continue
        l = [v for v in x if v[2] - v[1] > 3.5]; n = [v for v in x if v[3]]
        tong += len(x); lau += len(l); no += len(n)
        vi_du += [(os.path.basename(thu), v[0], round(v[1], 1), round(v[2] - v[1], 1)) for v in l[:3]]
        print(f"{os.path.basename(thu)}: {len(x)} vệt bóng, sống > 3,5 s: {len(l)}, thành nước: {len(n)}")
    print(f"TỔNG {tong} vệt: sống > 3,5 s {lau} ({lau / max(1, tong):.0%}), thành nước {no} ({no / max(1, tong):.0%})")
    for v in vi_du[:15]: print("  lâu:", v)
