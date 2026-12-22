"""Cắt lại mẫu shop cho game bản mới (Windows, 3.1.1, cửa sổ 800x600) từ 4 ảnh trang Vật phẩm đã chụp (800x632, đã đổi màu).

    python treo/cat_mau_shop.py TRANG1.png TRANG2.png TRANG3.png TRANG4.png

Ghi đè mẫu trong treo/mau/shop/ (bản cũ chép sang treo/mau/shop_mac296/ lần đầu chạy): kho_do, vat_pham, <món>__anh,
<món>__ten, so.npz (chữ số "có N" học từ số đếm thật ghi trong SO_THAT). Toạ độ cắt giống bản Mac (SHOP.md).
"""
import sys, os, shutil
import cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
MD = f"{D}/mau/shop"
sys.path.insert(0, D)

# (trang, hàng 1-5, cột 0/1) của từng món ở bản 3.1.1 (16/12/2026, nick bluee)
VI_TRI_MOI = {"kim": (2, 1, 0), "lo_xo": (2, 1, 1), "kim_plus": (2, 4, 0), "khien_plus": (2, 4, 1), "khien": (2, 5, 0),
              "khien_tu_dong_doi": (3, 1, 0), "nhan_sam": (3, 1, 1), "dinh": (3, 4, 0), "khien_tu_dong": (3, 5, 0),
              "khien_doi": (3, 5, 1), "khoan": (4, 1, 1), "radar": (4, 2, 0), "bong_dieu_khien": (4, 2, 1)}
# số "có N" thật đọc bằng mắt trên ảnh (trang, hàng, cột) -> N: để học phông chữ số
SO_THAT = {(1, 2, 0): 302, (1, 4, 1): 82, (1, 5, 0): 232, (1, 5, 1): 5472,
           (2, 1, 0): 739, (2, 1, 1): 11344, (2, 2, 0): 15, (2, 2, 1): 1552, (2, 3, 0): 172, (2, 3, 1): 439,
           (2, 4, 0): 1349, (2, 4, 1): 9706, (2, 5, 0): 9486, (2, 5, 1): 2524,
           (3, 1, 0): 9057, (3, 1, 1): 8249, (3, 2, 0): 1782, (3, 2, 1): 2187, (3, 3, 0): 2158, (3, 3, 1): 1278,
           (3, 4, 0): 9437, (3, 4, 1): 1055, (3, 5, 0): 8012, (3, 5, 1): 688,
           (4, 1, 0): 1284, (4, 1, 1): 9237, (4, 2, 0): 141, (4, 2, 1): 5244, (4, 3, 0): 759, (4, 3, 1): 1214,
           (4, 4, 0): 2038, (4, 4, 1): 2294, (4, 5, 0): 4}
XS, YS = (225, 453), (220, 300, 380, 460, 540)


def main(files):
    anh = {i + 1: cv2.imread(f) for i, f in enumerate(files)}
    assert all(a is not None and a.shape[:2] == (632, 800) for a in anh.values()), "cần 4 ảnh 800x632"
    cu = f"{D}/mau/shop_mac296"
    if not os.path.exists(cu): shutil.copytree(MD, cu); print("đã giữ mẫu cũ ở", cu)
    sz = lambda k: cv2.imread(f"{cu}/{k}.png").shape[:2]
    # nhãn shop: KHO ĐỒ CỦA TÔI (655, 340), nút Vật phẩm (66, 112), cắt cùng cỡ mẫu cũ
    for k, (x, y) in {"kho_do": (655, 340), "vat_pham": (66, 112)}.items():
        h, w = sz(k); cv2.imwrite(f"{MD}/{k}.png", anh[1][y:y + h, x:x + w]); print("cắt", k)
    # biểu tượng + tên món
    for m, (t, r, c) in VI_TRI_MOI.items():
        X, Y = XS[c], YS[r - 1]
        for loai, (dx, dy) in (("anh", (-173, -45)), ("ten", (-117, -54))):
            k = f"{m}__{loai}"
            h, w = sz(k) if os.path.exists(f"{cu}/{k}.png") else ((30, 30) if loai == "anh" else (16, 90))
            cv2.imwrite(f"{MD}/{k}.png", anh[t][Y + dy:Y + dy + h, X + dx:X + dx + w])
        print("cắt", m)
    # chữ số: tách chữ bằng mua_do._chu, gán nhãn theo "có" + số thật
    import mua_do
    hoc = {}
    for (t, r, c), n in SO_THAT.items():
        g = mua_do._chu(anh[t], XS[c], YS[r - 1])
        nhan = ["c", "o"] + list(str(n))
        if len(g) < len(nhan):
            print(f"  ({t},{r},{c}) {n}: tách được {len(g)} chữ, cần {len(nhan)} -> bỏ"); continue
        g = g[-len(nhan):]   # phần cuối dải là "có N"
        for ch, (_, mk) in zip(nhan, g): hoc.setdefault(ch, []).append(mk)
    so = {}
    for ch, ds in sorted(hoc.items()):
        w = max(set(m.shape[1] for m in ds), key=[m.shape[1] for m in ds].count)   # độ rộng hay gặp nhất
        cung = [m for m in ds if m.shape[1] == w]
        so[ch] = (np.mean(cung, axis=0) > 0.5).astype(np.uint8)
        lech = [int((m != so[ch].astype(bool)).sum()) for m in cung]
        print(f"  chữ {ch!r}: {len(ds)} mẫu, rộng {w}, lệch tối đa {max(lech)}")
    np.savez(f"{MD}/so.npz", **so)
    print("đã học", "".join(sorted(so)))


if __name__ == "__main__":
    if len(sys.argv) != 5: print(__doc__); sys.exit(2)
    main(sys.argv[1:])
