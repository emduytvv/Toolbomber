"""ĐO TỪNG DÒNG CỦA BƯỚC 3 (ba món kích nổ) từ bản ghi. Chỉ đọc, không gọi não. Claude chính giữ file này (luật đo: CHOT.md mục 3).

    PY cham/do_buoc3.py --cu 134115 134737 135408 --moi 170501 170815 171132

Kết quả từng cú món (ích / gặp khiên / phí) lấy đúng của bang_diem.kich. Phần đo thêm ở đây (phản xạ, hướng, đứng yên, kéo, bồi, đan xen) là phép MỚI, viết 21/12/2026,
CHƯA THẨM ĐỊNH: chỉ để so hai bản trên cùng thước, không làm ngưỡng tự động.
"""
import argparse, hashlib, statistics as tk, sys
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path[:0] = [str(D), str(D.parent / "do_dac")]
import bang_diem as bd

TEN = {"pin": "Đinh", "dart": "Phi tiêu", "remote": "Bóng điều khiển"}
KIEU = {v: k for k, v in bd.MON_DANH.items()}
YEN, BOI, XA = .25, .76, 160      # s đứng yên coi là núp; s bồi sau lúc nổ; px (cộng hai trục) coi là xa = 4 ô


def vet(f):
    """{id máy: [(t, x, y, tự do?)]}, [(t, x, y) của mình]"""
    may, minh, cu = {}, [], None
    for s, d in bd.mau(f, hashlib.sha256()):
        if "sk" in d or "nguoi" not in s or s["t"] == cu: continue
        cu = s["t"]
        for n in s["nguoi"]:
            if n["minh"]: minh.append((cu, n["x2"], n["y2"]))
            elif n["song"] and not n["guc"]: may.setdefault(n["id"], []).append((cu, n["x2"], n["y2"], not (n["nhot"] or n["khien"] or n["bat_tu"])))
    return may, minh


def tai(ds, t):
    """mẫu cuối cùng có giờ <= t"""
    a, b = 0, len(ds)
    while a < b:
        m = (a + b) // 2
        if ds[m][0] <= t: a = m + 1
        else: b = m
    return ds[a - 1] if a else None


def huong(ds, t, dt=.06):
    p, q = tai(ds, t - dt), tai(ds, t)
    if not p or not q: return None
    dx, dy = q[1] - p[1], q[2] - p[2]
    if abs(dx) + abs(dy) < 3: return (0, 0)
    return ((dx > 0) - (dx < 0), 0) if abs(dx) >= abs(dy) else (0, (dy > 0) - (dy < 0))


def yen_bao_lau(ds, t):
    q = tai(ds, t)
    if not q: return 0.
    t0 = q[0]
    for z in reversed(ds[:ds.index(q)]):
        if abs(z[1] - q[1]) + abs(z[2] - q[2]) > 2: break
        t0 = z[0]
    return t - t0


def mot(ten):
    f = bd.file_(ten); r = bd.doc_tho(f); bd.cuu(r); bd.kich(r)
    may, minh = vet(f); san = r["san"]; sk = r["sk"]; ra = []
    lenh = {(bd.MON_DANH[e["kieu"]], e["gio"]): e for e in sk if e["sk"] == "pro_mon" and e.get("kieu") in bd.MON_DANH}
    xet = [e for e in sk if e["sk"] == "pro_xet_mon" and e.get("bam")]
    for u in r["dung"]:
        if u["mon"] not in TEN or "kich" not in u: continue
        e = lenh.get((u["mon"], u["kich"]))
        if e is None: continue
        t = e["t"]; z = dict(mon=u["mon"], t=t, gio=u["kich"], P=e.get("P_tong"), dat=e.get("P_dat"), no=u.get("no"), boi=bool(e.get("boi")))
        z["kq"] = "trung" if u.get("ich") is True else "khien" if u.get("gap_khien") else "hut" if u.get("ich") is False else "chua_ro"
        ids = [i for i in u.get("cum", ()) if i in san.bong]; z["n_no"] = len(ids) if u["mon"] != "pin" else 1 + sum(san.bong[i]["o"] != u["o"] for i in ids)
        if u["mon"] == "dart": z["dich"] = any(san.bong[i]["o"] == u["o"] and not san.bong[i]["minh"] for i in ids)
        if u["mon"] == "remote": z["dat_no"] = e.get("dat_kich")
        nham = [i for i in e.get("nham") or () if i in may]; m = tai(minh, t)
        if nham and m:
            ds = may[nham[0]]; q = tai(ds, t)
            z["xa"] = abs(q[1] - m[1]) + abs(q[2] - m[2]); z["yen"] = yen_bao_lau(ds, t); h = huong(ds, t)
            if h and h != (0, 0):
                z["doi"] = next((k / 50 for k in range(3, 41) if huong(ds, t + k / 50) not in (h, None)), None)      # s từ lúc bấm tới lúc máy đổi hướng / dừng
        x = next((x for x in xet if x["mon"] == u["mon"] and abs(x["gio"] - u["kich"]) < .1), None); nh = x and x.get("nhanh")
        if nh and nh[0] in may:
            qua = {bd.o(q[1], q[2]) for q in may[nh[0]] if t <= q[0] <= t + .45}; z["dung_huong"] = nh[2] in qua
        ra.append(z)
    ra.sort(key=lambda z: z["t"])
    # dịp máy đứng yên >= YEN s, không khiên / không nhốt, cách mình <= 8 ô, sau 20 s đầu; đếm mỗi quãng một lần
    dip = 0
    for ds in may.values():
        t0 = p = None; tinh = False
        for q in ds:
            if p is None or abs(q[1] - p[1]) + abs(q[2] - p[2]) > 2 or not q[3]: p, t0, tinh = q, q[0], False; continue
            if not tinh and q[0] - t0 >= YEN and q[0] - ds[0][0] > 20:
                m = tai(minh, q[0]); tinh = True; dip += bool(m) and abs(m[1] - q[1]) + abs(m[2] - q[2]) <= 320
    bom = sorted(b["t"] for b in san.bong.values() if b["minh"] and b["id"] not in san.kip)
    xen = [any(a["t"] < b < c["t"] for b in bom) for a, c in zip(ra, ra[1:])]
    boi = [any(0 <= c["t"] - a["t"] <= BOI + .3 for c in ra[i + 1:]) for i, a in enumerate(ra) if a["kq"] == "hut"]
    dinh = [z for z in r["ds"] if not z["minh"] and not z.get("gia_han") and z.get("nguon") == "minh"]
    return dict(phut=r["gio"] / 60, cu=ra, dip=dip, xen=xen, boi=boi, cach=[c["t"] - a["t"] for a, c in zip(ra, ra[1:])], do_mon=sum("don" in z for z in dinh), do_bom=sum("don" not in z for z in dinh))


def ti(a, b): return f"{a}/{b}" + (f" ({100 * a / b:.0f} %)" if b else "")
def tv(ds, d=2): return f"{tk.median(ds):.{d}f} s (n={len(ds)})" if ds else "không có mẫu"


def bang(ds):
    c = [z for d in ds for z in d["cu"]]; g = lambda f: [z for z in c if f(z)]; tr = lambda q: ti(sum(z["kq"] == "trung" for z in q), len(q)); ph = sum(d["phut"] for d in ds)
    n_boi = [x for d in ds for x in d["boi"]]; xen = [x for d in ds for x in d["xen"]]; h = [z["dung_huong"] for z in c if "dung_huong" in z]; doi = [z["doi"] for z in c if z.get("doi") is not None]
    P = [(z["P"], z["kq"] == "trung") for z in c if z["P"] is not None and z["kq"] in ("trung", "hut")]; kip = [z["dat_no"] for z in c if z.get("dat_no") is not None]; tieu = g(lambda z: z["mon"] == "dart")
    ra = [("1. Chỉ bấm khi tính ra trúng", "")]
    for m, t in TEN.items():
        q = g(lambda z: z["mon"] == m); ra.append((f"   {t}: P đạt ngưỡng lúc bấm", ti(sum(bool(z["dat"]) for z in q), len(q))))
        ra.append((f"   {t}: trúng / gặp khiên / hụt / chưa rõ", " / ".join(str(sum(z["kq"] == k for z in q)) for k in ("trung", "khien", "hut", "chua_ro"))))
    ra += [("   P trung bình so với trúng thật (bỏ cú gặp khiên)", f"{sum(p for p, _ in P) / len(P):.2f} so với {sum(k for _, k in P) / len(P):.2f} (n={len(P)})" if P else "không có mẫu"),
           ("2. Máy chạy tiếp hướng cũ bao lâu sau lúc bấm", tv(doi)),
           ("3. Đoán đúng ô máy sẽ tới", ti(sum(h), len(h))),
           ("4. Bắn gần (<= 4 ô): trúng", tr(g(lambda z: "xa" in z and z["xa"] <= XA))), ("   Bắn xa (> 4 ô): trúng", tr(g(lambda z: "xa" in z and z["xa"] > XA))),
           ("5. Cú vào máy đang đứng yên >= 0,25 s: trúng", tr(g(lambda z: z.get("yen", 0) >= YEN))), ("   Dịp máy đứng yên trong 8 ô, mỗi phút", f"{sum(d['dip'] for d in ds) / ph:.1f}"),
           ("6. Món nổ cả cụm từ 2 quả trở lên", ti(sum(z["n_no"] >= 2 for z in c), len(c))), ("   từ 3 quả trở lên", ti(sum(z["n_no"] >= 3 for z in c), len(c))), ("   trúng khi nổ >= 2 quả", tr(g(lambda z: z["n_no"] >= 2))),
           ("7. Hụt rồi bồi món khác ngay", ti(sum(n_boi), len(n_boi))),
           ("8. Bóng điều khiển: đặt tới kích, giữa", tv(kip)), ("   lâu nhất", f"{max(kip):.2f} s" if kip else "không có mẫu"),
           ("9. Giữa hai món có thả bom thường", ti(sum(xen), len(xen))), ("   Cách nhau giữa hai món, giữa", tv([x for d in ds for x in d["cach"]], 1)),
           ("   Máy dính do bom thường / do món, mỗi trận", f"{sum(d['do_bom'] for d in ds) / len(ds):.1f} / {sum(d['do_mon'] for d in ds) / len(ds):.1f}"),
           ("10. Phi tiêu ném vào bom địch", ti(sum(bool(z.get("dich")) for z in tieu), len(tieu)))]
    return ra


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--cu", nargs="+", required=True); ap.add_argument("--moi", nargs="+"); ap.add_argument("--tung-cu", action="store_true"); a = ap.parse_args()
    nhom = [[mot(t) for t in ds] for ds in (a.cu, a.moi) if ds]
    if a.tung_cu:
        for ten, ds in zip(("CŨ", "MỚI"), nhom):
            for d in ds:
                for z in d["cu"]: print(ten, {k: round(v, 2) if isinstance(v, float) else v for k, v in z.items()})
    cot = [bang(ds) for ds in nhom]
    print(f"{'':56}" + "".join(f"{t + f' ({len(ds)} trận)':>26}" for t, ds in zip(("CŨ", "MỚI"), nhom)))
    for i, (ten, _) in enumerate(cot[0]): print(f"{ten:56}" + "".join(f"{c[i][1]:>26}" for c in cot))
    print("Dòng 2–10 là phép đo mới, CHƯA THẨM ĐỊNH.")


if __name__ == "__main__":
    main()
