"""Chỉ ĐỌC ảnh đã chụp: tính điểm khớp mẫu tên bản đồ trong phòng (vùng 372:402, 640:780) với các mẫu của dung_phong, như Dung800.ten_dung. Không đụng game."""
import glob
import os
import sys


def main():
    goc = os.path.expanduser("~/BomberTool")
    for p in ("Bot_auto/do_dac", "Bot_auto/san_boss", "Bot_auto/nao_pro", "cap", "treo", "dylib", "train"):
        sys.path.insert(0, os.path.join(goc, p))
    sys.path.insert(0, os.path.expanduser("~/SacNuocAutoClick"))
    import cv2
    import phong_do
    dp = phong_do.dung_phong
    print("dung_phong ở:", dp.__file__)
    mau = {k: getattr(dp, k) for k in ("TEN_PHONG", "TEN_PHONG_L9", "TEN_TC15", "TEN_TC15_L9") if hasattr(dp, k)}
    for k, m in mau.items():
        print("mẫu", k, None if m is None else m.shape)
    for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.png")))[int(sys.argv[2]):int(sys.argv[3])]:
        a = cv2.imread(f)
        v = a[372:402, 640:780]
        ds = []
        for k in ("TEN_PHONG", "TEN_PHONG_L9"):
            m = mau.get(k)
            if m is None or m.shape[0] > v.shape[0] or m.shape[1] > v.shape[1]:
                ds.append(f"{k} (không khớp cỡ)"); continue
            ds.append(f"{k} {phong_do._khop(v, m)[0]:.2f}")
        print(os.path.basename(f), " | ".join(ds))


if __name__ == "__main__":
    main()
