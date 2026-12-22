"""kiem_ne3.py (16/12/2026): kiểm 3 sửa NE3 (NE_CAM_KET, NE_BIEN_BAC, NE_GIU_PHIM; GHI_CHU mục "Công tắc NE3"). KHÔNG dùng game, không gửi phím.

    ~/SacNuocAutoClick/.venv/bin/python train/kiem_tra/kiem_ne3.py                 # kiểm đơn vị (tình huống dựng sẵn + ngẫu nhiên), vài giây
    ~/SacNuocAutoClick/.venv/bin/python train/kiem_tra/kiem_ne3.py --phat-lai      # phát lại VÒNG HỞ 121 ca của phan_tich/20261216_thay_ma_van_trung.md, NE3=0 so NE3=1 (~10 phút, nice)
    ~/SacNuocAutoClick/.venv/bin/python train/kiem_tra/kiem_ne3.py --phat-lai --so-sanh DIR_A DIR_B   # chỉ so 2 thư mục kết quả đã có
    ~/SacNuocAutoClick/.venv/bin/python train/kiem_tra/kiem_ne3.py --do-ms         # đo ms / khung não NE3=0 so NE3=1 trên vài trận

Phát lại vòng hở = chạy NÃO (nao/nao.py) trên ảnh thật đã ghi của 44 trận (ảnh thật, vị trí thân là của trận thật: quyết định mới KHÔNG làm thân đi theo). So từng khung trong cửa sổ
[nhận bóng, tia tới − 0,2 s] của mỗi ca: số khung `ket`, kế hoạch có rời tia không / sau bao lâu, kế hoạch có bước VÀO tia từ ngoài không, số lần đổi đích, khung nhả phím / xung.
Tia = các ô tia của quả gây (ca `ds` + ô bóng) trong ne3_ca.json (xuất từ phan_tich.pkl). Thư mục ảnh: du_lieu/ghi/<tên>."""
import os, sys, json, glob, subprocess, time, random, tempfile, statistics as S
K = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.dirname(K); sys.path.insert(0, GOC)
PY = os.path.expanduser("~/SacNuocAutoClick/.venv/bin/python")
CA = os.path.join(K, "ne3_ca.json")
GHI = os.path.join(GOC, "du_lieu", "ghi")
LOI = []


def kt(ok, mo_ta):
    print(("  ĐẠT  " if ok else "  HỎNG ") + mo_ta, flush=True)
    if not ok: LOI.append(mo_ta)


# ======================================================================== phát lại (worker)
def worker(nen, out, dirs):
    """chạy não trên ảnh từng thư mục (env NE3 đã đặt bởi cha), ghi <out>/<tên>.json = [khung...] + ms"""
    import cv2
    from chung import hang_so  # noqa
    from nao.nao import NaoNe
    os.makedirs(out, exist_ok=True)
    cuoi = {}
    for c in json.load(open(CA)): cuoi[c["ten"]] = max(cuoi.get(c["ten"], 0.0), c["tex"] + 1.0)   # chỉ phát tới sau ca cuối của trận (não có trạng thái nên vẫn chạy từ đầu trận)
    for thu in dirs:
        ten = os.path.basename(thu.rstrip("/")); f = os.path.join(out, ten + ".json")
        if os.path.exists(f): continue
        anh = sorted(glob.glob(os.path.join(thu, "*.jpg")) + glob.glob(os.path.join(thu, "*.png")), key=lambda x: os.path.basename(x)[:-4])
        nao = NaoNe(ten, not thu.rstrip("/").endswith("_boss")); kq = []; tg = []; tne = []
        _tdn = nao._tim_duong_ne
        def _do(*a_, **k_):   # đo riêng phần tìm đường né (phần NE3 sửa)
            t_ = time.perf_counter()
            try: return _tdn(*a_, **k_)
            finally: tne.append(time.perf_counter() - t_)
        nao._tim_duong_ne = _do
        for p in anh:
            try: now = float(os.path.basename(p)[:-4])
            except ValueError: continue
            if now > cuoi.get(ten, 1e9): break
            a = cv2.imread(p)
            if a is None: continue
            t1 = time.perf_counter(); v = nao.buoc(a, now); tg.append(time.perf_counter() - t1)
            for s in v.dong:
                if s.startswith("{") and '"viec"' in s and '"toi"' in s:
                    try: d = json.loads(s)
                    except ValueError: continue
                    if d.get("viec") == "kinh_soi": continue
                    di = d.get("dio") or {}
                    kq.append({"t": d["t"], "p": d["toi"], "viec": d["viec"], "duong": d.get("duong"), "te": d.get("te"), "lan2": d.get("lan2"), "ld": di.get("ld"), "h": di.get("h"), "xung": di.get("xung"), "doan": d.get("doan")})
        json.dump({"khung": kq, "ms": [round(1000 * x, 1) for x in tg], "ms_ne": [round(1000 * x, 2) for x in tne]}, open(f + ".tmp", "w"), separators=(",", ":")); os.rename(f + ".tmp", f)
        print(f"  [{nen}] {ten} {len(kq)} khung, {1000 * sum(tg) / max(1, len(tg)):.0f} ms/khung", flush=True)


def chay_lo(cau_hinh, out, ten_dirs, n_proc=4):
    """chạy worker song song (nice): cau_hinh = env bổ sung"""
    env = dict(os.environ); env.update(cau_hinh)
    dirs = [os.path.join(GHI, t) for t in ten_dirs]
    nhom = [dirs[i::n_proc] for i in range(n_proc)]
    ps = [subprocess.Popen(["nice", "-n", "15", PY, os.path.abspath(__file__), "--worker", out] + g, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for g in nhom if g]
    for p in ps: p.wait()


# ======================================================================== so sánh
def o_than(p, h=0.3):
    return {(int(x), int(y)) for x in (p[0] - h, p[0] + h) for y in (p[1] - h, p[1] + h)}


def doc_dir(d, ten):
    f = os.path.join(d, ten + ".json")
    return json.load(open(f)) if os.path.exists(f) else None


def thong_ke_ca(ca, kh):
    """số đo một ca trên 1 bộ khung (cửa sổ [Trec, tex − 0,2])"""
    R = {tuple(o) for o in ca["ds"]} | {tuple(ca["q"])}
    W = [f for f in kh if ca["Trec"] <= f["t"] <= ca["tex"] - 0.2 and not f.get("doan")]
    r = dict(n=len(W), ket=0, ne=0, doi_dich=0, vao_tia=0, tha=0, xung=0, ra_sau=None, trong_tia=0)
    dich = None; t_ra = None
    for f in W:
        p = f["p"]; trong = bool(o_than(p) & R); r["trong_tia"] += trong
        d = [tuple(o) for o in (f.get("duong") or [])]
        if f["viec"] == "ket": r["ket"] += 1
        if f["viec"] == "ne": r["ne"] += 1
        if d:
            if dich is not None and d[-1] != dich: r["doi_dich"] += 1
            dich = d[-1]
        cell = (int(p[0]), int(p[1]))
        if d and not trong and any(o in R for o in d if o != cell): r["vao_tia"] += 1   # đứng ngoài tia mà kế hoạch có ô trong tia
        # kế hoạch rời tia: đứng trong tia, có ô đầu tiên ngoài tia, đích ngoài tia
        if t_ra is None:
            if not trong: t_ra = f["t"]
            elif d and d[-1] not in R and f["viec"] == "ne": t_ra = f["t"]
        if f["viec"] == "ne" and d and any(o != cell for o in d):
            if f.get("h") is None and not f.get("xung"): r["tha"] += 1
            if f.get("ld") == "xung_tam": r["xung"] += 1
    r["ra_sau"] = None if t_ra is None else round(t_ra - ca["Trec"], 2)
    return r


def ke_hoach_thuc(f, ca, v):
    """phán kế hoạch của 1 khung bằng GIỜ NỔ THẬT của ca (oracle, biết trước tương lai): thân đi theo đường f['duong'] (tốc v ô/s, trễ 0,1 s, ô lặp = chờ 1/v s) hoặc đứng nếu không có;
    tia thật phủ các ô R trong [tex, tex + 0,5]. Trả "tot" (thân không chạm R lúc đó), "xau_vao" (đang đứng ngoài R mà kế hoạch đưa vào R đúng lúc tia), "xau_o" (đang trong R và không ra kịp)"""
    R = {tuple(o) for o in ca["ds"]} | {tuple(ca["q"])}
    p = tuple(f["p"]); d = [tuple(o) for o in (f.get("duong") or [])]
    t0 = f["t"] + 0.1; seg = []; cur = p; t = t0
    for o in d:
        c = (o[0] + 0.5, o[1] + 0.5)
        L = abs(c[0] - cur[0]) + abs(c[1] - cur[1])
        dt = max(L / v, 0.0) if L > 0.05 else 1.0 / v   # ô lặp / đứng tại ô = chờ 1 bước
        seg.append((t, t + dt, cur, c)); cur = c; t += dt
    def pos(tt):
        if tt <= t0: return p
        for a_, b_, c0, c1 in seg:
            if tt <= b_:
                k = 0.0 if b_ <= a_ else (tt - a_) / (b_ - a_)
                return (c0[0] + (c1[0] - c0[0]) * k, c0[1] + (c1[1] - c0[1]) * k)
        return seg[-1][3] if seg else p
    trong0 = bool(o_than(p) & R)
    tt = ca["tex"]; bi_trung = False
    while tt <= ca["tex"] + 0.5:
        if o_than(pos(tt)) & R: bi_trung = True; break
        tt += 0.05
    if not bi_trung: return "tot"
    return "xau_o" if trong0 else "xau_vao"


V_NICK = {"bluee": 5.0, "hlm36": 6.5}


def thong_ke_oracle(ca, kh):
    v = V_NICK["bluee" if "bluee" in ca["ten"] else "hlm36"]
    W = [f for f in kh if ca["Trec"] <= f["t"] <= ca["tex"] - 0.2 and not f.get("doan")]
    ph = [ke_hoach_thuc(f, ca, v) for f in W]
    r = dict(n=len(W), tot=ph.count("tot"), xau_vao=ph.count("xau_vao"), xau_o=ph.count("xau_o"))
    # lúc đầu tiên mà từ đó MỌI khung đều "tot" (quyết định ổn định đúng); và khung cuối (t <= tex − 0,4) có tốt không
    ts = None
    for i in range(len(W)):
        if all(x == "tot" for x in ph[i:]): ts = W[i]["t"] - ca["Trec"]; break
    r["on_dinh"] = None if ts is None else round(ts, 2)
    cuoi = [x for f, x in zip(W, ph) if f["t"] <= ca["tex"] - 0.4]
    r["cuoi_tot"] = bool(cuoi) and cuoi[-1] == "tot"
    r["co_tot"] = ph.count("tot") > 0
    return r


def so_sanh_oracle(da, db, ca_list):
    cs = {}; tong = {"A": dict(tot=0, xau_vao=0, xau_o=0, n=0, on_dinh=0, cuoi_tot=0), "B": dict(tot=0, xau_vao=0, xau_o=0, n=0, on_dinh=0, cuoi_tot=0)}
    better = worse = 0; vao_moi = 0; theo_lop = {}
    cache = {}
    for ca in ca_list:
        if ca["ten"] not in cache: cache[ca["ten"]] = (doc_dir(da, ca["ten"]), doc_dir(db, ca["ten"]))
        A, B = cache[ca["ten"]]
        if A is None or B is None: continue
        ra, rb = thong_ke_oracle(ca, A["khung"]), thong_ke_oracle(ca, B["khung"])
        for nm, r in (("A", ra), ("B", rb)):
            for k in ("tot", "xau_vao", "xau_o", "n"): tong[nm][k] += r[k]
            tong[nm]["on_dinh"] += r["on_dinh"] is not None; tong[nm]["cuoi_tot"] += r["cuoi_tot"]
        l = theo_lop.setdefault(ca["lop"], [0, 0, 0, 0, 0, 0, 0])   # n ca, ổn định A, B, cuối tốt A, B, xau_vao A, B
        l[0] += 1; l[1] += ra["on_dinh"] is not None; l[2] += rb["on_dinh"] is not None; l[3] += ra["cuoi_tot"]; l[4] += rb["cuoi_tot"]; l[5] += ra["xau_vao"]; l[6] += rb["xau_vao"]
        a_ok, b_ok = ra["cuoi_tot"], rb["cuoi_tot"]
        better += (b_ok and not a_ok); worse += (a_ok and not b_ok)
        vao_moi += (rb["xau_vao"] > 0 and ra["xau_vao"] == 0)
    return dict(tong=tong, better=better, worse=worse, vao_moi=vao_moi, lop=theo_lop)


def in_oracle(o):
    print("  ORACLE (giờ tia thật của ca): kế hoạch từng khung có tránh được tia thật không")
    for nm in ("A", "B"):
        t = o["tong"][nm]
        print(f"    {nm}: khung tốt {t['tot']}/{t['n']} · xấu (kế hoạch ĐƯA VÀO tia lúc nổ, đang ngoài) {t['xau_vao']} · xấu (đang trong tia, không ra kịp) {t['xau_o']} · ca có quyết định ổn định đúng {t['on_dinh']} · ca khung cuối (≤ tex−0,4 s) đúng {t['cuoi_tot']}")
    print(f"    khung cuối đúng: B hơn A {o['better']} ca · B kém A {o['worse']} ca · ca MỚI có khung xấu_vào (A không, B có): {o['vao_moi']}")
    print("    theo lớp  (n ca · ổn định A→B · cuối đúng A→B · khung xấu_vào A→B)")
    for l, v in sorted(o["lop"].items()): print(f"      {l:4s} {v[0]:3d} · {v[1]:3d}→{v[2]:<3d} · {v[3]:3d}→{v[4]:<3d} · {v[5]:3d}→{v[6]:<3d}")


def so_sanh(da, db, ca_list, ten_a="NE3=0", ten_b="NE3=1"):
    import collections
    tong = {k: collections.defaultdict(lambda: [0, 0]) for k in ("ket", "ne", "doi_dich", "vao_tia", "tha", "xung")}
    cases = []; khac = 0; ra_som = ra_tre = ra_bang = 0; vao_moi = 0; ket_bot = ket_them = 0; ra_none_a = ra_none_b = 0
    ms = {"a": [], "b": []}
    cache = {}
    for ca in ca_list:
        if ca["ten"] not in cache:
            cache[ca["ten"]] = (doc_dir(da, ca["ten"]), doc_dir(db, ca["ten"]))
        A, B = cache[ca["ten"]]
        if A is None or B is None: continue
        ra, rb = thong_ke_ca(ca, A["khung"]), thong_ke_ca(ca, B["khung"])
        cases.append((ca, ra, rb))
        for k in tong:
            tong[k][ca["lop"]][0] += ra[k]; tong[k][ca["lop"]][1] += rb[k]
        # khung quyết định khác
        fa = {f["t"]: f for f in A["khung"]}; fb = {f["t"]: f for f in B["khung"]}
        dif = sum(1 for t in fa if t in fb and ca["Trec"] <= t <= ca["tex"] - 0.2 and (fa[t]["viec"] != fb[t]["viec"] or (fa[t]["duong"] or [None])[0:1] != (fb[t]["duong"] or [None])[0:1] or fa[t].get("h") != fb[t].get("h")))
        khac += dif > 0
        if ra["ra_sau"] is None: ra_none_a += 1
        if rb["ra_sau"] is None: ra_none_b += 1
        if ra["ra_sau"] is not None and rb["ra_sau"] is not None:
            d = rb["ra_sau"] - ra["ra_sau"]
            if d <= -0.1: ra_som += 1
            elif d >= 0.1: ra_tre += 1
            else: ra_bang += 1
        elif ra["ra_sau"] is None and rb["ra_sau"] is not None: ra_som += 1
        elif ra["ra_sau"] is not None and rb["ra_sau"] is None: ra_tre += 1
        vao_moi += (rb["vao_tia"] > 0 and ra["vao_tia"] == 0)
        ket_bot += rb["ket"] < ra["ket"]; ket_them += rb["ket"] > ra["ket"]
    for ten in cache:
        A, B = cache[ten]
        if A and B: ms["a"] += A["ms"]; ms["b"] += B["ms"]
    return dict(cases=cases, tong=tong, khac=khac, ra_som=ra_som, ra_tre=ra_tre, ra_bang=ra_bang, vao_moi=vao_moi, ket_bot=ket_bot, ket_them=ket_them,
                ra_none=(ra_none_a, ra_none_b), ms=(S.mean(ms["a"]) if ms["a"] else 0, S.mean(ms["b"]) if ms["b"] else 0, max(ms["a"], default=0), max(ms["b"], default=0)))


def in_so_sanh(kq, ten_a="NE3=0", ten_b="NE3=1"):
    cases = kq["cases"]; n = len(cases)
    print(f"phát lại vòng hở {n} ca (cửa sổ [nhận bóng, tia − 0,2 s]); {ten_a} → {ten_b}")
    print(f"  ca có ≥ 1 khung quyết định khác: {kq['khac']} / {n}")
    print(f"  rời tia (kế hoạch ra khỏi tia / đứng ngoài) SỚM hơn ≥ 0,1 s: {kq['ra_som']} ca · muộn hơn: {kq['ra_tre']} · bằng: {kq['ra_bang']} · không bao giờ rời: A {kq['ra_none'][0]}, B {kq['ra_none'][1]}")
    print(f"  ca MỚI có kế hoạch bước vào tia từ ngoài (A không, B có): {kq['vao_moi']}   ·   ca ít khung ket hơn: {kq['ket_bot']} · nhiều hơn: {kq['ket_them']}")
    print("  tổng theo lớp (A → B):  lớp   ket        ne     đổi_đích  vào_tia(kh)  thả_phím(ne đi)  xung_tam")
    lop = sorted({c[0]["lop"] for c in cases})
    for l in lop + ["TẤT CẢ"]:
        def t(k): return (sum(kq["tong"][k][x][0] for x in lop), sum(kq["tong"][k][x][1] for x in lop)) if l == "TẤT CẢ" else tuple(kq["tong"][k][l])
        nl = n if l == "TẤT CẢ" else sum(1 for c in cases if c[0]["lop"] == l)
        print(f"    {l:7s}({nl:3d})  " + "   ".join(f"{t(k)[0]:4d}→{t(k)[1]:<4d}" for k in ("ket", "ne", "doi_dich", "vao_tia", "tha", "xung")))
    print(f"  não ms/khung: A {kq['ms'][0]:.1f} (max {kq['ms'][2]:.0f}) → B {kq['ms'][1]:.1f} (max {kq['ms'][3]:.0f})")


def phat_lai(args):
    ca_list = json.load(open(CA))
    tens = sorted({c["ten"] for c in ca_list})
    if "--so-sanh" in args:
        i = args.index("--so-sanh"); da, db = args[i + 1], args[i + 2]
    else:
        base = os.path.join(os.environ.get("TMPDIR", tempfile.gettempdir()), "kiem_ne3")
        da, db = os.path.join(base, "ne3_0"), os.path.join(base, "ne3_" + (args[args.index("--ten") + 1] if "--ten" in args else "1"))
        print("thư mục kết quả:", base, flush=True)
        extra = {}
        if "--cau-hinh" in args:   # vd. --cau-hinh NE_CAM_KET=1,NE_BIEN_BAC=0,NE_GIU_PHIM=0: cấu hình B (so với NE3=0)
            extra = dict(x.split("=") for x in args[args.index("--cau-hinh") + 1].split(","))
        for nen, d, ex in (("0", da, {}), ("1", db, extra)):
            if os.path.isdir(d) and len(os.listdir(d)) >= len(tens): print(f"  dùng lại {d}", flush=True); continue
            t1 = time.time(); chay_lo({"NE3": nen, **ex}, d, tens); print(f"  NE3={nen} {ex or ''} xong {time.time() - t1:.0f}s", flush=True)
    kq = so_sanh(da, db, ca_list); in_so_sanh(kq)
    in_oracle(so_sanh_oracle(da, db, ca_list))
    return kq


# ======================================================================== kiểm đơn vị
def dung_ban(bom, tam=3, hop=(), tuong=()):
    """Ban trống, bóng bom = [(ô, t0)], không tường / Radar"""
    from nao.nguy_hiem import Ban
    b = Ban(0.2); b.tuong_chan = set(tuong); b.tuong_di = set(tuong); b.hop = set(hop); b.tam = tam; b.tam_dong = False
    for o, t0 in bom: b.thay[o] = t0
    b._cu = {o: (t0, t0, t0 - 1.0) for o, t0 in bom}
    return b


def don_vi():
    import importlib
    from chung import hang_so as hs
    print("== kiểm đơn vị NE3 ==")
    kt(hs.NE3 and hs.NE_CAM_KET and hs.NE_BIEN_BAC and hs.NE_GIU_PHIM, f"công tắc mặc định bật (NE3={hs.NE3})")
    from nao import nguy_hiem as NH
    from nao.nguy_hiem import Ban
    # ---- 1. cam kết đích: 2 ô né đối xứng, giá đổi nhẹ -> không đổi đích
    def thu_cam_ket(bat):
        NH.NE_CAM_KET = bat
        b = dung_ban([((5, 5), 0.0)], tam=3)   # tia hàng 5 / cột 5; thân ở (5,7) trong tia cột 5; ô thoát (4,7) / (6,7) cách 1
        dich = []; t = 0.2
        dh_seq = [[(0, 7)], [(0, 7)], [(12, 7)], [(12, 7)], [(0, 7)], [(12, 7)]]   # máy đổi bên: giá 2 đích đổi chừng 1–2 bước
        dt = None
        for dh in dh_seq:
            d, te = b.tim_cho((5, 7), t, dh, (), dt, {(5, 7)}, 3, False)
            dt = d[-1] if d else None; dich.append(dt); t += 0.12
        return dich
    cu = NH.NE_CAM_KET
    a = thu_cam_ket(False); b_ = thu_cam_ket(True); NH.NE_CAM_KET = cu
    dem = lambda l: sum(1 for x, y in zip(l, l[1:]) if x != y)
    print("   đích khung 1..6  tắt:", a, " bật:", b_)
    kt(dem(b_) <= dem(a) and dem(b_) <= 1, f"cam kết: số lần đổi đích bật {dem(b_)} <= tắt {dem(a)} và <= 1")
    # ---- 1b. cam kết thật sự giữ: đích đã chọn đắt hơn đích khác 2,5 bước (< CK_HON_SOM 3,0) thì GIỮ trong 0,6 s đầu; cũ (tolerance 1) thì đổi
    def thu_giu(bat):
        NH.NE_CAM_KET = bat
        b = dung_ban([((5, 5), 0.0)], tam=3)
        d1, _ = b.tim_cho((5, 7), 0.2, [], (), None, {(5, 7)}, 3, False)
        x = d1[-1]; goc = b.phat_hoc
        b.phat_hoc = lambda o, tu: 2.5 if o == x else goc(o, tu)   # từ giờ đích cũ đắt thêm 2,5
        d2, _ = b.tim_cho((5, 7), 0.32, [], (), x, {(5, 7)}, 3, False)
        giu_som = d2[-1] == x
        d3, _ = b.tim_cho((5, 7), 1.0, [], (), d2[-1], {(5, 7)}, 3, False)   # > 0,6 s sau lần chọn đầu: CK_HON 2,0 < 2,5 -> đổi
        return giu_som, d3[-1] == x
    cu_ck = NH.NE_CAM_KET
    g_tat = thu_giu(False); g_bat = thu_giu(True); NH.NE_CAM_KET = cu_ck
    print(f"   giữ đích đắt hơn 2,5 bước: tắt (trong 0,6 s, sau 0,6 s) = {g_tat}, bật = {g_bat}")
    kt(g_tat[0] is False and g_bat[0] is True and g_bat[1] is False, "cam kết: bật giữ đích cũ trong 0,6 s đầu rồi nhả khi đích khác rẻ hơn rõ; tắt thì đổi ngay")
    # ---- 2. không bước vào tia sắp nổ khi còn đường khác (ngẫu nhiên)
    random.seed(11); n_xuyen_cu = n_xuyen_moi = n_xet = n_moi_hon = 0; n_khac = 0
    for it in range(1500):
        nb = random.randint(2, 5)
        bom = [((random.randint(1, 13), random.randint(2, 11)), random.uniform(-1.8, 0.0)) for _ in range(nb)]
        if len({o for o, _ in bom}) != nb: continue
        hop = {(random.randint(0, 14), random.randint(2, 12)) for _ in range(10)} - {o for o, _ in bom}
        vung0 = [o for o in dung_ban(bom, tam=3, hop=hop).vung(bom[0][0]) if o != bom[0][0] and o[1] >= 2 and o not in hop]   # thân đứng TRONG tia của quả đầu
        if not vung0: continue
        tu = random.choice(vung0)
        if tu in {o for o, _ in bom}: continue
        dh = [(random.randint(0, 14), random.randint(2, 12))]
        kq = {}
        for bat in (False, True):
            NH.NE_CAM_KET = bat
            b = dung_ban(bom, tam=random.Random(it).randint(2, 4), hop=hop)
            d, te = b.tim_cho(tu, 0.2, dh, (), None, {tu}, 3, False)
            kq[bat] = (d, list(b.xuyen_cuoi), b.ly_cuoi)
        NH.NE_CAM_KET = cu
        if kq[False][0] is None and kq[True][0] is None: continue
        n_xet += 1
        if kq[False][0] != kq[True][0]: n_khac += 1
        x_cu, x_moi = len(kq[False][1]), len(kq[True][1])
        n_xuyen_cu += x_cu > 0; n_xuyen_moi += x_moi > 0
        n_moi_hon += x_moi > x_cu
    print(f"   1500 tình huống ngẫu nhiên: {n_xet} có đường; đường khác nhau {n_khac}; có ô XUYÊN tia: cũ {n_xuyen_cu}, mới {n_xuyen_moi}; mới xuyên nhiều hơn cũ {n_moi_hon}")
    kt(n_moi_hon == 0, "cam kết / lượt 1: không có ca đường mới xuyên NHIỀU ô tia hơn đường cũ")
    kt(n_xuyen_moi <= n_xuyen_cu, "cam kết: số ca đường có xuyên tia không tăng")
    # ---- 3. bậc biên: tình huống kẹt ở biên 0,6 mà còn đường ở biên nhỏ
    NH.NE_CAM_KET = cu
    random.seed(5); tim = 0; hop_ok = 0; sai = 0
    for it in range(3000):
        nb = random.randint(2, 4)
        bom = [((random.randint(1, 13), random.randint(2, 11)), random.uniform(-2.7, -1.0)) for _ in range(nb)]
        if len({o for o, _ in bom}) != nb: continue
        hop = {(random.randint(0, 14), random.randint(2, 12)) for _ in range(14)} - {o for o, _ in bom}
        tu = (random.randint(1, 13), random.randint(2, 11))
        if tu in hop or tu in {o for o, _ in bom}: continue
        b = dung_ban(bom, tam=3, hop=hop)
        d0, _ = b.tim_cho(tu, 0.2, [], (), None, {tu}, 3, False)
        if d0 is not None and b.ly_cuoi != "chay_dai": continue
        tim += 1
        for bien in (0.35, 0.15, 0.05):
            d, _ = b.tim_cho(tu, 0.2, [], (), None, {tu}, 3, False, bien, True)
            if d is not None: hop_ok += 1; break
    print(f"   {tim} tình huống không có ô an toàn ở biên 0,6 (ket / chạy tới ô nổ muộn): thử bậc 0,35 / 0,15 / 0,05 tìm được đường ở {hop_ok}")
    kt(tim == 0 or hop_ok > 0, "bậc biên tìm được đường ở ít nhất 1 tình huống kẹt giả")
    # ---- 4. giữ phím: DiO không xung / không phanh giữa đường khi đang né
    from nao.di_o import DiO, xay_cam
    from chung.hang_so import PHAI, TRAI, XUONG
    def dio_thu(giu):
        di = DiO(chan=lambda o: False); di.toc.uoc = 6.0; di.toc.do_duoc = True
        di.giu_phim = giu
        kq = []
        for k in range(10):   # thân chạy sang phải, đích (7,5)
            t = 1.0 + 0.1 * k; p = (3.5 + 0.55 * k, 5.5)
            di.cap_nhat(t, p)
            toi = (int(p[0]), 5)
            duong = [(c, 5) for c in range(toi[0] + 1, 8)] if toi[0] < 7 else [(7, 5)]
            L = di.duyet(t, p, PHAI, duong, toi, {})
            di.ghi_lenh(t, L.huong, (L.xung_phim, L.xung_s) if L.xung_s else None)
            kq.append((L.huong, L.xung_s, L.ly_do))
        return kq
    a = dio_thu(False); b_ = dio_thu(True)
    print("   DiO tắt:", [(x[2] or ("giu" if x[0] else "-")) for x in a]); print("   DiO bật:", [(x[2] or ("giu" if x[0] else "-")) for x in b_])
    kt(all(x[1] is None for x in b_[:-3]) and sum(1 for x in b_ if x[0] is None) <= sum(1 for x in a if x[0] is None), "giữ phím: bật không xung giữa đường, số khung nhả phím không nhiều hơn tắt")
    # ---- 4b. góc rẽ giữa đường: cũ nhả / xung khi còn < 1 khung tới tâm (thân đứng sát góc), mới giữ phím
    def dio_goc(giu):
        di = DiO(chan=lambda o: False); di.toc.uoc = 6.0; di.toc.do_duoc = True; di.giu_phim = giu
        ra = []
        for k in range(8):
            t = 1.0 + 0.1 * k; p = (4.6 + 0.6 * k, 5.54)
            di.cap_nhat(t, p); toi = (int(p[0]), 5)
            duong = [(c, 5) for c in range(toi[0] + 1, 7)] + [(6, 6), (6, 7)] if toi[0] < 6 else [(6, 6), (6, 7)]
            hd = PHAI if toi[0] < 6 else XUONG
            L = di.duyet(t, p, hd, duong, toi, {})
            di.ghi_lenh(t, L.huong, (L.xung_phim, L.xung_s) if L.xung_s else None)
            ra.append("giu" if L.huong is not None else ("xung" if L.xung_s else "nha"))
        return ra
    a_g = dio_goc(False); b_g = dio_goc(True)
    print("   thân chạy tới góc rẽ (6,5): tắt:", a_g, " bật:", b_g)
    kt(b_g.count("nha") + b_g.count("xung") <= a_g.count("nha") + a_g.count("xung") and "xung" not in b_g, "góc rẽ: bật không xung, số khung nhả / xung không nhiều hơn tắt")
    # ---- 5. đổi ô khi lệnh phím không nhích
    from nao.nao import NaoNe, Viec
    from chung.hang_so import NE_KET_PHIM_S
    def thu_chan(ne_gap):
        n = NaoNe("bluee_thu", False); v = Viec(); p = (5.5, 5.5); toi = (5, 5); nxt = (6, 5); t = 10.0; ra = None
        for k in range(14):
            n._bi_chan([nxt], PHAI, p, toi, False, t, v, True, ne_gap)
            if nxt in n.chan_cung and ra is None: ra = round(t - 10.0, 2)
            t += 0.06
        return ra, n.chan_cung.get(nxt, 0) - t if nxt in n.chan_cung else None
    ra_n, h_n = thu_chan(True); ra_o, _ = thu_chan(False)
    print(f"   chặn tạm ô kế sau: đang né {ra_n} s (hạn còn {h_n and round(h_n, 1)} s), thường {ra_o} s")
    kt(ra_n is not None and ra_n <= NE_KET_PHIM_S + 0.2 and (ra_o is None or ra_o > ra_n), "không nhích: đang né chặn ô kế sớm hơn đường thường")
    print("KẾT QUẢ:", "TẤT CẢ ĐẠT" if not LOI else f"HỎNG {len(LOI)}: {LOI}")
    return 0 if not LOI else 1


def do_ms():
    """đo ms / khung não NE3=0 so NE3=1: XEN KẼ từng trận (cùng tải máy), 1 tiến trình; ms_ne = riêng phần _tim_duong_ne"""
    ca_list = json.load(open(CA)); tens = sorted({c["ten"] for c in ca_list})[:6]
    base = os.path.join(tempfile.gettempdir(), "kiem_ne3_ms"); res = {"0": [], "1": []}; rne = {"0": [], "1": []}
    for t in tens:
        for nen in ("0", "1"):
            d = os.path.join(base, nen); f = os.path.join(d, t + ".json")
            if os.path.exists(f): os.remove(f)
            chay_lo({"NE3": nen}, d, [t], n_proc=1)
            r = doc_dir(d, t)
            if r: res[nen] += r["ms"]; rne[nen] += r.get("ms_ne", [])
    for nen in ("0", "1"):
        ms, mn = res[nen], rne[nen]
        if not ms: continue
        print(f"  NE3={nen}: {len(ms)} khung, não TB {S.mean(ms):.1f} ms, trung vị {S.median(ms):.1f}, p95 {sorted(ms)[int(len(ms) * .95)]:.1f}, max {max(ms):.0f} | riêng _tim_duong_ne: TB {S.mean(mn):.2f} ms, p95 {sorted(mn)[int(len(mn) * .95)]:.2f}, max {max(mn):.1f}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--worker" in a:
        i = a.index("--worker"); worker(os.environ.get("NE3", "1"), a[i + 1], a[i + 2:]); sys.exit(0)
    if "--do-ms" in a: do_ms(); sys.exit(0)
    if "--phat-lai" in a: phat_lai(a); sys.exit(0)
    sys.exit(don_vi())
