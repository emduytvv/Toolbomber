"""kiem_phu_bong_hit.py: phân loại từng LẦN TRÚNG CHẮC (cong_cu/cham_diem.py) theo "não có thấy bóng gây tia không" (16/12/2026). Không chụp, không bấm.
Dùng cache của kiem_phu_bong.py (CACHE_PB=... chọn cache). Mỗi lần trúng: giờ tia chạm chân (khung đầu có nước trên ô thân / ô kề), các đoạn nước thẳng qua ô thân, rồi
xét các ô thuộc đoạn trong 3,7 s trước: bóng thô (bong_va_nuoc) / Ban nhận (thay) / khối xanh / bị che (ô quanh người). Lớp:
  thay_dung_gio  Ban nhận bóng trên đoạn, t0 cách giờ tia 2,4–3,9 s      thay_muon  Ban nhận nhưng t0 muộn (< 2,4 s: nhận sau lúc đặt thật hoặc dây chuyền)
  tho_bo         thô thấy nhưng Ban không nhận (khung liền < BONG_KHUNG, chập chờn)     khoi   chỉ thấy khối xanh (skin bóng khác)
  che            không thấy gì, ô quanh người >= 50 % khung      khong_ro   không thấy gì, không che     khong_nuoc   không có nước ở ô thân (tia không nhận ra / khiên do việc khác)
Chạy: `.venv/bin/python train/kiem_tra/kiem_phu_bong_hit.py [--lo tu3,tu4,tu5] [-v]`. Chỉ để so trước / sau một bản sửa (nhãn suy ngược, không phải đáp án thật)."""
import sys, os, pickle
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K)); sys.path.insert(0, K)
import kiem_phu_bong as P
from cong_cu import cham_diem as C


def doan_qua(w, o, dc, dr):
    s = [o]; k = 1
    while (o[0] - dc * k, o[1] - dr * k) in w: s.append((o[0] - dc * k, o[1] - dr * k)); k += 1
    k = 1
    while (o[0] + dc * k, o[1] + dr * k) in w: s.append((o[0] + dc * k, o[1] + dr * k)); k += 1
    return s


def phan_loai(thu):
    ten = os.path.basename(thu.rstrip("/"))
    kh = P.lay(thu)
    kq = C.cham(os.path.join(thu, "quyet_dinh.txt"))
    if not kq or "_dot" not in kq or kq.get("nham"): return []
    rec = kq["_rec"]; out = []
    for idx, d in enumerate([x for x in kq["_dot"] if not x["nghi"]]):
        th = d["t"]
        cells = set()
        for r in rec:
            if th - 0.6 <= r["t"] <= th + 0.2:
                for o in r.get("than", []): cells.add(tuple(o))
        fr = [f for f in kh if not f.get("skip") and th - 1.8 <= f["t"] <= th + 0.3]
        tw = None
        for f in fr:
            if cells & f["nuoc0"]: tw = f["t"]; break
        if tw is None:
            ext = {(c + a, r + b) for c, r in cells for a in (-1, 0, 1) for b in (-1, 0, 1)}
            for f in fr:
                if ext & f["nuoc0"]: tw = f["t"]; cells = {q for q in ext if q in f["nuoc0"]}; break
        if tw is None: out.append((ten, idx, th, d["loai"], "khong_nuoc")); continue
        allw = set()
        for f in fr:
            if tw - 0.05 <= f["t"] <= tw + 0.6: allw |= f["nuoc0"] | set(f["bong"])
        for r in range(3, 7):
            if (5, r) in allw and (9, r) in allw: allw |= {(c, r) for c in (6, 7, 8)}
        for c in (6, 7, 8):
            if (c, 2) in allw and (c, 7) in allw: allw |= {(c, r) for r in (3, 4, 5, 6)}
        hit_w = set().union(*[f["nuoc0"] for f in fr if tw - 0.05 <= f["t"] <= tw + 0.6])
        ds = set()
        for o in cells & hit_w:
            for dc, dr in ((1, 0), (0, 1)):
                s = doan_qua(allw, o, dc, dr)
                if len(s) >= 2: ds |= set(s)
        win = [f for f in kh if not f.get("skip") and tw - 3.7 <= f["t"] <= tw - 0.15]
        n = max(1, len(win)); dung = muon = False; tho = khoi = False; che = 0.0
        for q in ds:
            fr_thay = sum(q in f["thay"] for f in win) / n
            if fr_thay >= 0.3:
                for f in win:
                    if q in f["thay"]:
                        g = tw - f["thay"][q]
                        if 2.4 <= g <= 3.9: dung = True
                        elif g < 2.4: muon = True
            tho = tho or any(q in f["bong"] for f in win)
            khoi = khoi or sum(q in f["khoi"] for f in win) / n >= 0.3
            che = max(che, sum(q in f["che"] for f in win) / n)
        if dung: lop = "thay_dung_gio"
        elif muon: lop = "thay_muon"
        elif khoi: lop = "khoi"
        elif tho: lop = "tho_bo"
        elif che >= 0.5: lop = "che"
        else: lop = "khong_ro"
        out.append((ten, idx, th, d["loai"], lop))
    return out


if __name__ == "__main__":
    a = sys.argv[1:]; ds = []
    if "--lo" in a:
        for k in a[a.index("--lo") + 1].split(","): ds += P.thu_muc(P.LO[k])
    ds += [x for x in a if os.path.isdir(x)]
    if not ds: print(__doc__); sys.exit(2)
    tat, dau = {}, {}
    for thu in ds:
        for ten, idx, th, loai, lop in phan_loai(thu):
            tat[lop] = tat.get(lop, 0) + 1
            if idx == 0: dau[lop] = dau.get(lop, 0) + 1
            if "-v" in a and not lop.startswith("thay_dung"): print(f"  {ten} #{idx} {th:.1f}s {loai}: {lop}")
    n = sum(tat.values()); n1 = sum(dau.values())
    print(f"lần trúng chắc {n} (trúng đầu {n1}), nick = mọi trận chọn")
    for k in ("thay_dung_gio", "thay_muon", "tho_bo", "khoi", "che", "khong_ro", "khong_nuoc"):
        print(f"  {k:14s} tất cả {tat.get(k, 0):3d}   trúng đầu {dau.get(k, 0):3d}")
    khong = sum(tat.get(k, 0) for k in ("tho_bo", "khoi", "che", "khong_ro", "khong_nuoc"))
    print(f"  KHÔNG THẤY (tho_bo + khoi + che + khong_ro + khong_nuoc): {khong}/{n} = {100 * khong / max(1, n):.0f} %")
