"""ĐIỀU KIỆN ĐẠT CỐ ĐỊNH của 1 lô trận thật (sau review lô 5, 20/12/2026: be1344bc hết dính nhưng nối lùi 42 -> 25 % mà không ai biết tới lúc Codex soi).
Chỉ đọc bản ghi. Mã thoát 1 nếu một số dưới ngưỡng (thong_so_pro.json["dat"]).

    python nao_pro/dat_lo.py 060434 060749        (tên trận = giờ trong tên bản ghi do_dac/ban_ghi/<ngày>_<giờ>_pro.jsonl.gz)

In thêm từng trận: thắng, máy chết, dính, hết đường, Phi tiêu ăn / ném, số lần rút; quả cuối phủ máy mới (dem_phu.py).
Số đo: gốc múa được nối (do/loai_goc.py, có bóng mình hiện trong 0,9 s cuối), quả nối CUỐI hiện lúc gốc còn <= 0,35 s (dem_sat.py), dính (mo_tran / sự kiện dinh)."""
import glob, gzip, json, os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.join(D, ".."); sys.path[:0] = [D, os.path.join(GOC, "nao")]; BG = os.path.join(GOC, "do_dac", "ban_ghi"); PY = sys.executable


def file_(t): return sorted(glob.glob(os.path.join(BG, f"2026*_{t}_pro.jsonl.gz")))[0]


def bang(f):
    """số 1 trận từ bản ghi: thắng, máy chết, dính, hết đường, Phi tiêu ăn / ném (máy tự do nằm trong vùng hoặc kề vùng bị nhốt trong 1,2 s sau lúc ném), số lần rút"""
    from doc import NguonPhatLai
    from duong import o_cua, BEN
    ev = [json.loads(l) for l in gzip.open(f, "rt") if '"sk"' in l[:60]]; chet = {e["ai"] for e in ev if e["sk"] == "pro_cham" and e.get("chet")}
    het = next((e for e in ev if e["sk"] == "het_tran"), {}); nem = [e for e in ev if e["sk"] == "pro_mon" and e.get("kieu") == "nem"]
    rut = sum(e["sk"] == "pro_vong" and e.get("vi") == "rut" for e in ev); huy = sum(e["sk"] == "pro_rut_chac" and bool(e.get("huy")) for e in ev)
    ng = NguonPhatLai(f, 0); nhot = []; cu = {}; gio = 0.0
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        s = ng.s
        if s.get("man") != 4: continue
        gio = s["gio"]
        for n in s["nguoi"]:
            if n["minh"]: continue
            if n["nhot"] and not cu.get(n["id"]): nhot.append((s["gio"], o_cua(n["x2"], n["y2"])))
            cu[n["id"]] = n["nhot"]
    an = 0
    for e in nem:
        v = set(e.get("vung") or ()); v |= {j for i in v for _, j in BEN[i]}
        an += any(0 <= g - e["gio"] <= 1.2 and o in v for g, o in nhot)
    return {"thang": len(chet) >= 4, "gio": round(gio, 1), "may_chet": len(chet), "dinh": sum(e["sk"] == "dinh" for e in ev), "het_duong": sum(e["sk"] == "pro_het_duong" for e in ev), "tieu": (an, len(nem)), "rut": rut, "rut_huy": huy}


def main(ten):
    c = json.load(open(os.path.join(D, "thong_so_pro.json"), encoding="utf-8"))["dat"]; fs = [file_(t) for t in ten]; gon = os.path.join(BG, "gon_hlm36"); os.makedirs(gon, exist_ok=True)
    subprocess.run([PY, "gon.py", gon, *fs], cwd=os.path.join(D, "do"), capture_output=True)
    lg = subprocess.run([PY, "loai_goc.py", *ten], cwd=os.path.join(D, "do"), capture_output=True, text=True).stdout
    m = re.search(r"ĐƯỢC NỐI.*?\s(\d+)\s+(\d+)%", lg); tong = re.search(r"goc mua (\d+)", lg); noi = int(m.group(1)) if m else 0; n = int(tong.group(1)) if tong else 0
    ds = subprocess.run([PY, os.path.join(D, "dem_sat.py"), *fs], capture_output=True, text=True).stdout
    q = re.findall(r"quả CUỐI: (\d+) vòng, trung vị ([\d.]+) s, <= 0,35 s: (\d+) %", ds); sv, tv, sp = (int(q[-1][0]), float(q[-1][1]), int(q[-1][2])) if q else (0, 0.0, 0)
    dinh = sum(sum(1 for l in gzip.open(f, "rt") if '"sk": "dinh"' in l[:80] or '"sk":"dinh"' in l[:80]) for f in fs)
    kq = [("gốc múa được nối", noi / max(n, 1), c["goc_noi"], f"{noi}/{n}"), ("quả cuối <= 0,35 s", sp / 100, c["sat"], f"{sp} % của {sv} vòng, trung vị {tv:.2f} s"), ("dính", -dinh, 0, str(dinh))]
    for t, f in zip(ten, fs):
        z = bang(f); print(f"{t}: {'THẮNG' if z['thang'] else 'không thắng'} (giây {z['gio']}), máy chết {z['may_chet']}, dính {z['dinh']}, hết đường {z['het_duong']}, Phi tiêu ăn / ném {z['tieu'][0]}/{z['tieu'][1]}, rút (bỏ vòng) {z['rut']}, rút huỷ vòng vì máy khoá {z['rut_huy']}")
    dp = subprocess.run([PY, os.path.join(D, "dem_phu.py"), *fs], capture_output=True, text=True).stdout; ph = re.findall(r"qua cuoi (\d+) / (\d+)", dp)
    print(f"quả cuối phủ máy mới: {sum(int(a) for a, _ in ph)}/{sum(int(b) for _, b in ph)}")
    hong = False
    for ten_, x, nguong, chu in kq:
        ok = x >= nguong; hong |= not ok; print(("ĐẠT " if ok else "SAI ") + f"{ten_}: {chu} (ngưỡng {nguong if ten_ != 'dính' else 0})")
    return 1 if hong else 0


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
