"""nd_than_may.py: chấm nhận MÁY (4 máy Siêu khó: Zom Kang, Go Ril, Kong Kong, Ghost) trên bộ ảnh nhãn tay `nd_than/anh/*.png` + `nd_than/may.json` (14 khung, 45 máy, ô chân ±1).
Gọi từ `nd_than.py may`. Chấm: ke_dich (chữ tên đỏ trên đầu: Đấu trường KHÔNG hiện tên máy nên gần như là nhiễu) và nhận máy theo nền (nhan_dien/may_nen.py) nếu có.
  recall = nhãn có phát hiện cách <= 1 ô (Chebyshev); đúng = phát hiện có nhãn cách <= 1 ô; thừa = phát hiện không khớp nhãn nào."""
import os, sys, json
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
import cv2, numpy as np
from chung import hang_so  # noqa
from nhan_dien.nhin_ban import toi_o, ke_dich, cac_mu
from nhan_dien import ban_hoc
THU = os.path.join(K, "nd_than")


def nen_cua(f):
    """BanHoc đã chạy tới giây của ảnh nhãn f (thư mục trận suy từ tên: hhmmss_nick_giây.png) -> (bh, bong, nuoc) hoặc None"""
    import nd_ban
    from nhan_dien.nhin_ban import bong_va_nuoc
    hh, nick, t = f[:-4].split("_"); t = float(t)
    ds = [d for d in os.listdir(hang_so.GHI) if d.startswith(f"20261216_{hh}_{nick}")]
    if not ds: return None
    d = ds[0]; qd = nd_ban.doc_qd(d); bh = ban_hoc.BanHoc()
    lib = nd_ban.hoc_luot(d, 90.0)           # mẫu sàn như đã NHỚ từ các trận trước (bản học cả lượt này: gần đúng; mẫu chỉ là cách sàn trông)
    bh.mau = [[m[0].copy(), m[1]] for m in lib.mau]
    for tt, ff in nd_ban.ds_anh(d, t):
        im = cv2.imread(ff)
        if im is None or im.shape[:2] != (632, 800): continue
        j = qd.get(round(tt, 2)) or {}; p = tuple(j["toi"]) if j.get("toi") else None
        bh.cap_nhat(im, tt, ([p] if p else []) + list(cac_mu(im)), False, (), p, ())
    return bh


def chay(cac, ten_may=None):
    """cac = {tên: hàm(a, p, bh, bong, nuoc, mu) -> [(cột, hàng)]}; trả {tên: [khớp, nhãn, đúng, phát hiện]} + chi tiết từng ảnh"""
    from nhan_dien.nhin_ban import bong_va_nuoc
    nhan = json.load(open(os.path.join(THU, "may.json")))
    tong = {t: [0, 0, 0, 0] for t in cac}; chi = []
    for f, x in nhan.items():
        if f.startswith("_"): continue
        a = cv2.imread(os.path.join(THU, "anh", f))
        if a is None: continue
        p = toi_o(a)
        bh = nen_cua(f) if any(t != "ke_dich" for t in cac) else None
        bong, nuoc = bong_va_nuoc(a, None, False, p)
        gt = [tuple(q) for q in x["may"]]
        dong = [f]
        for t, ham in cac.items():
            dt = [tuple(q) for q in ham(a, p, bh, bong, nuoc, cac_mu(a))]
            kh = sum(1 for g in gt if any(max(abs(g[0] - d[0]), abs(g[1] - d[1])) <= 1 for d in dt))
            dung = sum(1 for d in dt if any(max(abs(g[0] - d[0]), abs(g[1] - d[1])) <= 1 for g in gt))
            tong[t][0] += kh; tong[t][1] += len(gt); tong[t][2] += dung; tong[t][3] += len(dt)
            dong.append(f"{t}: {kh}/{len(gt)} đúng {dung}/{len(dt)}")
        chi.append("  ".join(dong))
    return tong, chi


def main(a):
    cac = {"ke_dich": lambda im, p, bh, bong, nuoc, mu: ke_dich(im, p)}
    try:
        from nhan_dien.may_nen import ke_may
        cac["may_nen"] = lambda im, p, bh, bong, nuoc, mu: ke_may(im, p, bh, bong, nuoc, mu)
    except ImportError: pass
    tong, chi = chay(cac)
    if "-v" in a: print("\n".join(chi))
    for t, (kh, n, d, m) in tong.items():
        print(f"  {t:8}: bắt được {kh}/{n} máy ({100 * kh / max(1, n):.0f} %), phát hiện {m} cái, đúng {d} ({100 * d / max(1, m):.0f} %), thừa {m - d}")
