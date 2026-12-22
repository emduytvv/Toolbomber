"""Kiểm / cắt lại mẫu 24x24 trong tao_phong_mau.npz từ ảnh 800x632 chụp ở game Windows (3.1.1).

    python cat_mau_phong.py kiem ANH.png KEY [KEY ...]     # in độ lệch từng mẫu (KEY vd b3_0, b4_1, dy_0)
    python cat_mau_phong.py cat ANH.png KEY [KEY ...]      # cắt lại các mẫu đó từ ảnh (toạ độ theo macro.py)
Lần cắt đầu chép bản cũ sang tao_phong_mau_mac296.npz.
"""
import os, sys, shutil
import cv2, numpy as np
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import macro as M
F = os.path.join(DIR, "tao_phong_mau.npz")


def diem(key):
    """Toạ độ tâm của mẫu key (b<i>_<j> theo REMAKE, dy/qua/dl/b4 theo các hằng trong macro.py)."""
    k, j = key.rsplit("_", 1); j = int(j)
    if k.startswith("b") and k[1:].isdigit(): return M.REMAKE[int(k[1:])][2][j]
    return {"dy": M.CONFIRM_PTS, "qua": M.GIFT_PTS, "dl": M.DL_PTS}[k][j]


if __name__ == "__main__":
    lenh, f, keys = sys.argv[1], sys.argv[2], sys.argv[3:]
    a = cv2.imread(f); mau = dict(np.load(F))
    for key in keys:
        x, y = diem(key); c = a[y - 12:y + 12, x - 12:x + 12]
        d = float(np.abs(c.astype(np.int16) - mau[key]).mean()) if key in mau else None
        print(key, (x, y), "lệch", None if d is None else round(d, 1))
        if lenh == "cat":
            bk = F.replace(".npz", "_mac296.npz")
            if not os.path.exists(bk): shutil.copy(F, bk); print("giữ bản cũ:", bk)
            mau[key] = c.astype(mau[key].dtype if key in mau else np.uint8); print("  -> cắt lại")
    if lenh == "cat": np.savez(F, **mau)
