"""ĐO BƯỚC 2 (nửa ô / ĐƯỜNG MOVE NÂNG CAO) từ bản ghi. Chỉ đọc, không gọi não. Claude chính giữ file này (luật đo: CHOT.md mục 3).

    PY cham/do_buoc2.py --cu 170501 170815 171132 --moi 191851 192205 192520 [--tung-tran]

ĐƯỜNG NÂNG CAO (người dùng đặt tên 21/12/2026, CHOT.md mục 4), tính theo ĐIỂM ĐỨNG (x, y) của mình, ô của mình = ô bom sẽ rơi = ((x) // 40, (y + 4) // 40):
  đường CỘT  : |dx| >= 15 px so với giữa cột (thân vắt sang cột bên)      -> tia dọc của riêng cột mình không trúng
  đường HÀNG : 6,2 <= dy < 16 px so với giữa hàng (thân vắt xuống hàng dưới) -> tia ngang của riêng hàng mình không trúng
  GÓC        : cả hai.
"CÓ ĐƯỜNG" = ô bên trái / phải / dưới của ô mình có ít nhất một ô đi được (không tường, thùng, bom): chỗ hẹp không tính vào mẫu số.
Dòng 0 (MỤC NGƯỜI DÙNG > 75 %, 22/12/2026): chỉ pha đánh (<= 14 thùng); "đi nửa ô được" = như trên VÀ ô mình với ô phía đó không cùng đang cháy.
Phép đo viết 21/12/2026, CHƯA THẨM ĐỊNH: chỉ để so hai bản trên cùng thước, không làm ngưỡng tự động.
"""
import argparse, hashlib, json, statistics as tk, sys
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path[:0] = [str(D), str(D.parent / "do_dac")]
import bang_diem as bd

SPACE = 49                      # mã phím Space của macOS trong dòng {"phim": [mã, 1|0]}
LX, LY0, LY1 = 15.0, 6.2, 16.0  # biên đường cột / đường hàng (px)
DT_MAX = .10                    # một mẫu tính tối đa 0,1 s
CON_THUNG = 14                  # còn hơn 14 thùng (10 % của 138) = pha farm; ít hơn = sân thoáng, pha đánh
TEN = {"dinh": "Đinh", "nem": "Phi tiêu", "kip": "Bóng điều khiển"}


def vi_tri(x, y):
    """-> (cột, hàng, dx, dy) theo luật ô bom rơi"""
    c, r = int(x // 40), int((y + 4) // 40)
    return c, r, x - (c * 40 + 20), y - (r * 40 + 20)


def loai(p):
    """p = một mẫu của vết -> '' | 'cot' | 'hang' | 'goc'. Chỉ tính khi đang ĐI THEO đường hoặc đứng yên: chạy ngang CẮT qua đường cột
    (hay chạy dọc cắt qua đường hàng) thì lúc nào cũng mất ~25 % thời gian ở đó, không phải là dùng đường."""
    _, _, dx, dy = vi_tri(p[2], p[3]); mv = p[6]
    a, b = abs(dx) >= LX and mv != "ngang", LY0 <= dy < LY1 and mv != "doc"
    return "goc" if a and b else "cot" if a else "hang" if b else ""


def tai(ds, t):
    a, b = 0, len(ds)
    while a < b:
        m = (a + b) // 2
        if ds[m][0] <= t: a = m + 1
        else: b = m
    return ds[a - 1] if a else None


def doc(f):
    """một lượt đọc -> vết của mình [(t, gio, x, y, sượt px², thùng còn, hướng đi, (trái, phải, dưới đi được))], sự kiện não, giờ bấm Space"""
    vet, sk, space, nt, da_vao, j = [], [], [], {}, False, 0
    for s, d in bd.mau(f, hashlib.sha256()):
        if "sk" in d: sk.append(d); continue
        if "phim" in d:
            if d["phim"] == [SPACE, 1]: space.append(d["t"])
            continue
        for k, raw in d.get("tho_tia", {}).items(): nt[tuple(map(int, k.split(",")))] = bytes.fromhex(raw)[0x31]
        if s.get("man") != 4 or s.get("xong") or not s.get("nguoi") or not s.get("luoi"): continue
        if not da_vao:
            if s["gio"] > 5: continue           # mẫu trước giờ bắt đầu (đồng hồ còn 180)
            da_vao = True
        m = next((n for n in s["nguoi"] if n["minh"]), None)
        if m is None or not m["song"] or m["guc"] or m["nhot"]: continue
        if vet and s["t"] == vet[-1][0]: continue
        luoi = s["luoi"]; bom = {b[2] * 15 + b[1] for b in s.get("bong") or ()}
        c, r, dx, dy = vi_tri(m["x"], m["y"])
        def di(c, r): return 0 <= c < 15 and 0 <= r < 13 and luoi[r * 15 + c] == "0" and r * 15 + c not in bom
        tia = {i for i, _, _ in bd.tia_song(s.get("tia") or (), nt)}; S = bd.dien_tich(m["x"], m["y"], tia); o = r * 15 + c
        def duoc(c2, r2): return di(c2, r2) and not (o in tia and r2 * 15 + c2 in tia)      # làn về phía ô (c2, r2): đi được và KHÔNG phải hai ô cùng cháy (người dùng 22/12 ~14:45: mục > 75 %)
        # hướng đi: so với mẫu cách >= 40 ms (mẫu dày ~8 ms, hình chỉ đổi mỗi khung)
        while j + 1 < len(vet) and vet[j + 1][0] <= s["t"] - .04: j += 1
        mv = "yen"
        if vet and s["t"] - vet[j][0] <= .12:
            ax, ay = abs(m["x"] - vet[j][2]), abs(m["y"] - vet[j][3])
            if max(ax, ay) >= 1.0: mv = "ngang" if ax > ay else "doc"
        vet.append((s["t"], s["gio"], m["x"], m["y"], S, luoi.count("2"), mv, (di(c - 1, r), di(c + 1, r), di(c, r + 1)), (duoc(c - 1, r), duoc(c + 1, r), duoc(c, r + 1))))
    return vet, sk, space


def chay_dai(vet):
    """các quãng chạy DỌC trên đường cột / chạy NGANG trên đường hàng -> [(kiểu, quãng px, độ trôi px)]"""
    ra, cu = [], None
    def dong():
        if cu and cu["dai"] > 0: ra.append((cu["k"], cu["dai"], max(cu["lech"]) - min(cu["lech"])))
    for i in range(1, len(vet)):
        p0, p = vet[i - 1], vet[i]; c, r, dx, dy = vi_tri(p[2], p[3]); kh = None
        if p[0] - p0[0] <= DT_MAX:
            if abs(dx) >= LX and p[6] == "doc": kh = ("cot", c, dx > 0)
            elif LY0 <= dy < LY1 and p[6] == "ngang": kh = ("hang", r)
        if kh is None or cu is None or cu["kh"] != kh:
            dong(); cu = None if kh is None else dict(kh=kh, k=kh[0], dai=0., lech=[])
        if kh is not None:
            cu["dai"] += abs(p[3] - p0[3]) if kh[0] == "cot" else abs(p[2] - p0[2]); cu["lech"].append(abs(dx) if kh[0] == "cot" else dy)
    dong(); return ra


def mot(ten, qt):
    f = bd.file_(ten); vet, sk, space = doc(f); S = bd.mot_tran(f, qt); z = dict(ten=ten)
    # 1. thời gian trên đường, chia theo đang đi dọc / đi ngang / đứng yên và theo còn thùng / hết thùng
    T = {k: 0. for k in ("tong", "tren", "cot", "hang", "goc", "doc_co", "doc_tren", "ngang_co", "ngang_tren", "yen_co", "yen_tren", "farm_co", "farm_tren", "danh_co", "danh_tren", "muc_co", "muc_tren")}
    suot, cu_s = dict(tren=0, giua=0), -9.
    for i, p in enumerate(vet):
        t, gio, x, y, dt_tich, thung, mv, (tr, ph, du), (tr2, ph2, du2) = p
        dt = min(vet[i + 1][0] - t, DT_MAX) if i + 1 < len(vet) else 0.
        k = loai(p); T["tong"] += dt
        if k: T["tren"] += dt; T[k] += dt
        co = (tr or ph) if mv == "doc" else du if mv == "ngang" else (tr or ph or du)      # chỗ này CÓ đường nâng cao cho hướng đang đi không
        if co:
            pha = "farm" if thung > CON_THUNG else "danh"
            T[mv + "_co"] += dt; T[pha + "_co"] += dt
            if k: T[mv + "_tren"] += dt; T[pha + "_tren"] += dt
        if thung <= CON_THUNG and ((tr2 or ph2) if mv == "doc" else du2 if mv == "ngang" else (tr2 or ph2 or du2)):      # MỤC NGƯỜI DÙNG: pha đánh, đi nửa ô ĐƯỢC (bỏ vật cản + hai ô cùng cháy)
            T["muc_co"] += dt
            if k: T["muc_tren"] += dt
        if 0 < dt_tich < 316:
            if t - cu_s > .085: suot["tren" if k else "giua"] += 1
            cu_s = t
    z["T"] = T; z["suot"] = suot
    # 2. chạy dài trên đường (N4)
    z["chay"] = chay_dai(vet)
    # 3. bom của mình: lúc bấm thân ở đâu
    bong = S["_vet"]["bong"]; cuoi = {d["id"] for d in S["_vet"]["vong"] if d.get("cuoi") and "id" in d}; noi = {d["id"] for d in S["_vet"]["vong"] if "id" in d}
    bom = dict(tat=[0, 0], noi=[0, 0], cuoi=[0, 0])
    for b in bong.values():
        if not b.get("minh"): continue
        tb = max((t for t in space if b["t"] - .25 <= t <= b["t"]), default=b["t"] - .07); p = tai(vet, tb)
        if p is None or tb - p[0] > .2: continue
        tren = bool(loai(p))
        for k in ("tat",) + (("noi",) if b["id"] in noi else ()) + (("cuoi",) if b["id"] in cuoi else ()):
            bom[k][0] += tren; bom[k][1] += 1
    z["bom"] = bom
    # 4. ba món: lúc bấm thân ở đâu
    mon = {k: [0, 0] for k in TEN}
    for e in sk:
        if e["sk"] != "pro_mon" or e.get("kieu") not in TEN: continue
        p = tai(vet, e["t"])
        if p is None or e["t"] - p[0] > .2: continue
        mon[e["kieu"]][0] += bool(loai(p)); mon[e["kieu"]][1] += 1
    z["mon"] = mon
    # 5. số chung lấy đúng của bảng điểm
    z["dinh"] = S["dinh"][1]; z["het_duong"] = S["het_duong"][1]; z["qua_cuoi"] = S["qua_cuoi_s"][1]
    i0 = next((i for i, p in enumerate(vet) if p[5] > CON_THUNG), len(vet)); z["het_thung"] = next((p[1] for p in vet[i0:] if p[5] <= CON_THUNG), None)      # bỏ lưới rỗng còn sót trước khi map nạp xong
    return z


def gop(ds):
    def cong(f): return sum(f(z) for z in ds)
    def ti(a, b): return f"{a:.1f} / {b:.1f} s = {100 * a / b:.1f} %" if b else "không có mẫu"
    def dem(a, b): return f"{a} / {b}" + (f" = {100 * a / b:.0f} %" if b else "")
    T = {k: cong(lambda z: z["T"][k]) for k in ds[0]["T"]}
    chay = [c for z in ds for c in z["chay"]]
    def nhom(k, px): return [c for c in chay if c[0] == k and c[1] >= px]
    def troi(ds): return f"{len(ds)} quãng" + (f", trôi giữa {tk.median(c[2] for c in ds):.1f} px, lớn nhất {max(c[2] for c in ds):.1f} px" if ds else "")
    qc = [x for z in ds for x in z["qua_cuoi"]]
    def cap(k): return ti(T[k + "_tren"], T[k + "_co"])
    ra = [("0. MỤC NGƯỜI DÙNG (> 75 %): pha đánh, lúc đi nửa ô ĐƯỢC (bỏ vật cản + hai cột / hàng cùng cháy)", cap("muc")),
          ("1. Thời gian ĐI THEO đường nâng cao / thời gian có đường", ti(sum(T[k + "_tren"] for k in ("doc", "ngang", "yen")), sum(T[k + "_co"] for k in ("doc", "ngang", "yen")))),
          ("   lúc đang đi DỌC (đường cột)", cap("doc")), ("   lúc đang đi NGANG (đường hàng)", cap("ngang")), ("   lúc ĐỨNG YÊN (đường nào cũng tính)", cap("yen")),
          ("   pha farm (còn hơn 14 thùng)", cap("farm")), ("   pha đánh (sân thoáng)", cap("danh")),
          ("2. Chạy DỌC trên đường cột >= 1 ô (40 px)", troi(nhom("cot", 40))),
          ("   chạy dọc >= 2 ô (80 px)", troi(nhom("cot", 80))),
          ("   chạy NGANG trên đường hàng >= 1 ô", troi(nhom("hang", 40))),
          ("   chạy ngang >= 2 ô", troi(nhom("hang", 80))),
          ("3. Bom mình bấm lúc thân TRÊN đường / mọi quả", dem(*[cong(lambda z: z["bom"]["tat"][i]) for i in (0, 1)])),
          ("   quả của vòng nối", dem(*[cong(lambda z: z["bom"]["noi"][i]) for i in (0, 1)])),
          ("   quả CUỐI của vòng nối", dem(*[cong(lambda z: z["bom"]["cuoi"][i]) for i in (0, 1)]))]
    for k, ten in TEN.items(): ra.append((f"4. {ten} bấm lúc thân trên đường", dem(*[cong(lambda z: z["mon"][k][i]) for i in (0, 1)])))
    ra += [("5. Quả cuối hiện lúc gốc còn <= 0,35 s", dem(sum(x <= .35 for x in qc), len(qc))),
           ("   quả cuối hiện lúc gốc còn <= 0,25 s", dem(sum(x <= .25 for x in qc), len(qc))),
           ("   quả cuối: giữa (s)", f"{tk.median(qc):.3f}" if qc else "không có mẫu"),
           ("6. Tia sượt thân không dính (đợt): lúc trên đường / lúc giữa ô", f"{cong(lambda z: z['suot']['tren'])} / {cong(lambda z: z['suot']['giua'])}"),
           ("7. Dính / hết đường (bot tự khai)", f"{cong(lambda z: z['dinh'])} / {cong(lambda z: z['het_duong'])}"),
           ("8. Giây sân còn <= 14 thùng (từng trận)", ", ".join("chưa" if z["het_thung"] is None else f"{z['het_thung']:.0f}" for z in ds))]
    return ra


def main():
    p = argparse.ArgumentParser(); p.add_argument("--cu", nargs="*", default=[]); p.add_argument("--moi", nargs="*", default=[]); p.add_argument("--tung-tran", action="store_true")
    a = p.parse_args(); qt = json.loads((D / "quy_tac.json").read_text())
    cot = [(ten, [mot(t, qt) for t in ds]) for ten, ds in (("Bản trước", a.cu), ("Bản này", a.moi)) if ds]
    if not cot: p.error("cần --cu hoặc --moi")
    bang = [gop(ds) for _, ds in cot]
    print("| Dòng | " + " | ".join(f"{ten} ({len(ds)} trận)" for ten, ds in cot) + " |"); print("|---|" + "---|" * len(cot))
    for i, (nhan, _) in enumerate(bang[0]): print(f"| {nhan} | " + " | ".join(b[i][1] for b in bang) + " |")
    if a.tung_tran:
        for ten, ds in cot:
            for z in ds:
                T = z["T"]; print(f"{ten} {z['ten']}: đi theo đường {T['tren']:.1f} / {T['tong']:.1f} s; bom {z['bom']['tat']}; quả cuối {z['bom']['cuoi']}; dính {z['dinh']}; hết đường {z['het_duong']}")


if __name__ == "__main__":
    main()
