"""kiem_di_o.py (đợt 1D, 15/12/2026): kiểm nao/di_o.py (PHANH_SOM) KHÔNG cần game, không chạm vào game.

    .venv/bin/python train/kiem_tra/kiem_di_o.py            # mô phỏng 1-D các tốc 1,76-8,60 ô/s + phát lại 4 mốc chết nhin7
    .venv/bin/python train/kiem_tra/kiem_di_o.py --lam-moi  # dựng lại kiem_tra/di_o_4ca.json từ ảnh ghi (replay NaoNe trên ảnh, cần du_lieu/ghi)

Phần 1 (mô phỏng): vật 1-D, phím có hiệu lực / hết hiệu lực sau 0,10 s (tuổi ảnh + trễ phím, đo H45 44,90), tốc thật v, nhịp khung 0,08-0,12 s.
Mục tiêu: dừng đúng tâm ô đích (<= 0,2 ô); không chạm ô cấm kề sau ô đích; không bác thừa. So với "nhin7" = giữ phím tới khi ô đổi /
căn tâm bằng giữ phím nguyên khung (_huong_di). Giả định CHƯA đo: xung ngắn (bấm rồi nhả sau xung_s) đi đúng v·xung_s (việc đo D6).
Phần 2 (phát lại): dữ liệu thật 4 lượt (p từng khung từ quyet_dinh.txt, nguy hiểm te / vua / nước từ replay NaoNe trên ảnh), đề nghị nhin7
tái dựng từ duong + vị trí. Với từng mốc chết: khung muộn nhất còn kịp phanh, khung đầu module can thiệp, các bước sai bị bác.
Mốc: B45 121,98 (214545_bluee), H45 44,90 (214545_hlm36), B48 76,13 (214805_bluee), H48 112,17 (214805_hlm36)."""
import sys, os, json, random, glob
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))   # gốc train/
from chung import hang_so  # noqa: thêm ../cap vào sys.path
from chung.hang_so import LEN, XUONG, TRAI, PHAI, GHI
from nao import di_o
from nao.di_o import DiO, xay_cam, tam_o, DIR, o_hop, T_TRE, KHUNG, THAN
di_o.BAC_DIO = True   # tu13: kiểm phần BÁC BƯỚC của riêng DiO (dùng khi NE_GOC=0 / GOC_DIO_BAC=1). NE_GOC=1 thì bác do cửa nao/cua_goc.py: kiểm bằng kiem_goc.py + kiem_muot.py --so NE_GOC

DATA = os.path.join(K, "di_o_4ca.json")
CA = {   # tên: (thư mục ghi, giây chết, ô gây chết [những ô tia thật], cửa sổ tia thật (giây))
    "B45": ("20261215_214545_bluee_tap_boss", 121.98, [(4, 3), (4, 4), (4, 5), (4, 6)], (122.2, 122.9)),
    "H45": ("20261215_214545_hlm36_tap_boss", 44.90, [(1, 9), (1, 10)], (44.7, 45.5)),
    "B48": ("20261215_214805_bluee_tap_boss", 76.13, [(11, 7), (12, 7)], (75.9, 76.9)),
    "H48": ("20261215_214805_hlm36_tap_boss", 112.17, [(0, 7), (1, 7)], (112.1, 112.8)),
}
CUA_SO = {"B45": (110, 124), "H45": (34, 47), "B48": (66, 80), "H48": (102, 114)}
EPS = 0.05   # giây-ô: chạm sượt <= 2 mẫu quét (0,02 s) coi là 0
TOC_DS = (1.76, 2.5, 3.5, 5.0, 6.3, 7.5, 8.6)
L_TRE = 0.10   # trễ thật của phím (mô phỏng)


# ======================================================================= phần 1: mô phỏng 1-D
class Vat:
    """thân 1-D: phím (dấu +1 / -1 / 0) có hiệu lực từ giây t_hieu_luc; vận tốc tức thời = dấu · v; ghi nếu hộp thân chạm ô o_cam"""
    def __init__(self, x, v, o_cam=None, cua=None):
        self.x, self.v, self.t = x, v, 0.0; self.su_kien = []; self.o_cam = o_cam; self.cua = cua; self.cham = False
    def them(self, t, dau): self.su_kien.append((t, dau))
    def toi(self, t):
        while self.t < t - 1e-9:
            h = min(0.005, t - self.t); dau = 0
            for te, d in self.su_kien:
                if te <= self.t + 1e-9: dau = d
            self.x += dau * self.v * h; self.t += h
            if self.o_cam is not None and hop_cham(self.x, self.o_cam) and (self.cua is None or self.cua[0] <= self.t <= self.cua[1]): self.cham = True


def hop_cham(x, cell, h=THAN): return int((x - h) // 1) <= cell <= int((x + h) // 1)


def _chay(v, che_do, rng, c0, dich, cam_o, cua, d):
    """một lượt: thân tâm ô c0 đi sang phải tới ô dich. Trả (vat, giây cuối)"""
    vat = Vat(c0 + di_o.TAM_X, v, cam_o, cua); t = 0.0
    d.chan = lambda o: o[1] != 5     # hành lang 1 hàng (hàng 5): module không được 'thoát' sang hàng khác trong mô phỏng 1-D
    cam = {(cam_o, 5): [(cua[0] - 0.15, cua[1] + 0.15) if cua else (-9, 99)]} if cam_o is not None else {}   # module có biên 0,15 s hai đầu (thật: TRUOC 0,30 / SAU 0,80 quanh giờ nổ)
    while t < 5.0:
        p = (vat.x, 5.0 + di_o.TAM_Y); toi = (int(p[0]), 5)
        if dich is None: de = PHAI; duong = [(c, 5) for c in range(toi[0] + 1, 13)]
        elif toi[0] < dich: duong = [(c, 5) for c in range(toi[0] + 1, dich + 1)]; de = PHAI
        else:
            duong = [(dich, 5)]; lech = p[0] - (dich + di_o.TAM_X if False else dich + 0.5)   # nhin7: lệch so với tâm +0,5, nhích khi > 0,15
            de = (PHAI if lech < 0 else TRAI) if abs(lech) > 0.15 else None
            if toi[0] > dich: duong = [(dich, 5)]; de = TRAI
        xs = None
        if che_do == "nhin7": phim = de
        else:
            d.cap_nhat(t, p); L = d.duyet(t, p, de, duong, toi, cam); phim, xs = L.huong, L.xung_s
            d.ghi_lenh(t, phim, (L.xung_phim, xs) if xs else None)
        if xs:   # xung: bấm tới hiệu lực sau L_TRE, nhả sau xs
            dau = DIR[L.xung_phim][0]
            vat.them(t + L_TRE, dau); vat.them(t + L_TRE + xs, 0)
        else: vat.them(t + L_TRE, 0 if phim is None else DIR[phim][0])
        dtk = rng.uniform(0.08, 0.12); vat.toi(t + dtk); t += dtk
    return vat


def mo_phong(v, che_do, seed=0, so_lan=200):
    """thân tâm ô 2 đi sang phải tới ô đích 3..6, ô sau đích là ô cấm (tia luôn bật). che_do: 'nhin7' | 'dio' (frame-only) | 'dio_xung'.
    Nửa số lượt khởi tạo tốc chưa đo (giả định nhanh 7,0), nửa đã đo (sai số 10%)."""
    rng = random.Random(seed); sai = []; cham = 0
    di_o.XUNG = che_do == "dio_xung"
    for k in range(so_lan):
        n = rng.randint(1, 4); dich = 2 + n; d = DiO()
        if k % 2: d.toc.do_duoc = True; d.toc.uoc = v * rng.uniform(0.9, 1.1)
        vat = _chay(v, che_do, rng, 2, dich, dich + 1, None, d)
        cham += vat.cham; sai.append(abs(vat.x - (dich + di_o.TAM_X)))
    sai.sort(); n = len(sai)
    return {"p98": sai[int(0.98 * n) - 1], "tb": sum(sai) / n, "dat02": sum(1 for e in sai if e <= 0.2) / n, "cham": cham / n, "max": sai[-1]}


def mo_phong_tia(v, che_do, seed=0, so_lan=200):
    """đi thẳng sang phải, ô cấm cách 3..6 ô bật ở giây ts 0,3..1,2 (cửa sổ 0,8 s). Đo: thân chạm ô cấm trong cửa sổ.
    Lượt vốn không thể né (thân đã sát ô cấm trước ts) không có: ô cấm cách >= 3 ô, ts >= 0,3 s."""
    rng = random.Random(seed + 7); cham = 0; qua = 0
    di_o.XUNG = True
    for k in range(so_lan):
        d = DiO(); d.toc.do_duoc = True; d.toc.uoc = v
        cam_o = rng.randint(4, 7); ts = rng.uniform(0.3, 1.2)
        vat = _chay(v, che_do, rng, 1, None, cam_o, (ts, ts + 0.8), d)
        cham += vat.cham
    return cham / so_lan


def phan_1():
    print("=== PHẦN 1: mô phỏng 1-D (200 lượt / ô, tốc thật v, trễ phím 0,10 s, khung 0,08-0,12 s) ===")
    print("  dừng đúng tâm ô đích: tỉ lệ lượt |sai| <= 0,2 ô; sai P98; chạm ô cấm kề sau đích (vật tự trôi / giữ quá)")
    print(f"  {'v ô/s':>6} | {'nhin7 <=0,2':>11} {'P98':>5} {'chạm':>5} | {'dio khung':>9} {'P98':>5} {'chạm':>5} | {'dio+xung':>8} {'P98':>5} {'chạm':>5}")
    ok = True; xau_nhat = 1.0
    for v in TOC_DS:
        a = mo_phong(v, "nhin7"); b = mo_phong(v, "dio"); c = mo_phong(v, "dio_xung")
        print(f"  {v:6.2f} | {a['dat02']*100:10.0f}% {a['p98']:5.2f} {a['cham']*100:4.0f}% | {b['dat02']*100:8.0f}% {b['p98']:5.2f} {b['cham']*100:4.0f}% | {c['dat02']*100:7.0f}% {c['p98']:5.2f} {c['cham']*100:4.0f}%")
        if c["cham"] > 0.02: ok = False   # 2%: lượt đầu chưa đo tốc ở 8,6 ô/s (xung nhỏ nhất 0,04 s = 0,34 ô): xem báo cáo
        xau_nhat = min(xau_nhat, c["dat02"])
    print("  Qua tia bật ngang đường (vật đi thẳng tới ô cấm, cửa sổ 0,8 s): tỉ lệ lượt thân chạm ô cấm trong cửa sổ")
    print(f"  {'v ô/s':>6} | {'nhin7':>6} | {'dio':>6}")
    for v in TOC_DS:
        a = mo_phong_tia(v, "nhin7"); b = mo_phong_tia(v, "dio")
        print(f"  {v:6.2f} | {a*100:5.0f}% | {b*100:5.0f}%")
        if b > 0.0: ok = False
    print(f"  => dio+xung: chạm ô cấm kề đích <= 2% mọi tốc, qua tia ngang đường 0%: {'ĐẠT' if ok else 'CHƯA'}; dừng <= 0,2 ô xấu nhất {xau_nhat*100:.0f}% các lượt (tiêu chí bậc 1 >= 98%)")
    return ok


# ======================================================================= phần 2: phát lại 4 mốc chết
def tai_lai_de_nghi(p, toi, duong):
    """tái dựng phím nhin7 _huong_di (không có hysteresis canh): không đủ chính xác từng khung nhưng giống tinh thần"""
    if not duong: return None
    n = duong[0]; dc, dr = n[0] - toi[0], n[1] - toi[1]
    lech_x, lech_y = p[0] - (toi[0] + 0.5), p[1] - (toi[1] + 0.5)
    if (dc, dr) == (0, 0):
        if len(duong) == 1 and max(abs(lech_x), abs(lech_y)) > 0.15:
            return (PHAI if lech_x < 0 else TRAI) if abs(lech_x) >= abs(lech_y) else (XUONG if lech_y < 0 else LEN)
        return None
    if dc and dr: dr = 0 if abs(dc) >= abs(dr) else dr; dc = dc if dr == 0 else 0   # ô kế không kề (toi lệch so với log): chọn trục lớn
    dc, dr = (dc > 0) - (dc < 0), (dr > 0) - (dr < 0)
    h = {(0, -1): LEN, (0, 1): XUONG, (-1, 0): TRAI, (1, 0): PHAI}[(dc, dr)]
    if dc and abs(lech_y) > 0.3: return XUONG if lech_y < 0 else LEN
    if dr and abs(lech_x) > 0.3: return PHAI if lech_x < 0 else TRAI
    return h


def lam_moi():
    import cv2
    from nao.nao import NaoNe
    ra = {}
    for ten, (thu, tc, _, _) in CA.items():
        d = os.path.join(GHI, thu)
        a0, a1 = CUA_SO[ten]
        anh = sorted(glob.glob(d + "/*.jpg") + glob.glob(d + "/*.png"), key=lambda x: os.path.basename(x)[:-4])
        nao = NaoNe(thu, False); khung = []; tam = {}
        orig = nao._tim_duong_ne
        def tim(now, toi, than, dh, nuoc, nuoc_nay, nao=nao, orig=orig, tam=tam):
            r = orig(now, toi, than, dh, nuoc, nuoc_nay); b = nao.ban
            tam.update(t=now, te={f"{o[0]},{o[1]}": round(v, 2) for o, v in b.te_cuoi.items() if v - now < 3.0},
                       vua={f"{o[0]},{o[1]}": round(v, 2) for o, v in b.vua.items()}, nuoc=sorted([list(o) for o in nuoc_nay]))
            return r
        nao._tim_duong_ne = tim
        for p in anh:
            try: now = float(os.path.basename(p)[:-4])
            except ValueError: continue
            if now < a0 - 12 or now > a1: continue
            im = cv2.imread(p)
            if im is None: continue
            tam.clear(); nao.buoc(im, now)
            if tam and now >= a0: khung.append(dict(tam))
        thuc = []
        for l in open(os.path.join(d, "quyet_dinh.txt")):
            l = l.strip()
            if not l.startswith("{"): continue
            j = json.loads(l)
            if "toi" in j and a0 <= j["t"] <= a1: thuc.append({"t": j["t"], "p": j["toi"], "duong": j["duong"], "doan": j.get("doan", False), "te": j.get("te")})
        ra[ten] = {"thu_muc": thu, "khung": khung, "thuc": thuc}
    json.dump(ra, open(DATA, "w"), ensure_ascii=False)
    print("ghi", DATA)


def cam_tai(khung, t, nuoc_thay):
    """cam từ khung replay gần nhất không muộn hơn t (thông tin có sẵn lúc đó); nhớ nước"""
    k = None
    for f in khung:
        if f["t"] <= t + 1e-6: k = f
        else: break
    if k is None: return {}
    te = {tuple(map(int, o.split(","))): v for o, v in k["te"].items()}
    vua = {tuple(map(int, o.split(","))): v for o, v in k["vua"].items()}
    nuoc = [tuple(o) for o in k["nuoc"]]
    for o in nuoc: nuoc_thay[o] = k["t"]
    return xay_cam(t, te, vua, [] if t - k["t"] > 0.3 else nuoc, nuoc_thay)


def phan_2():
    print("\n=== PHẦN 2: phát lại 4 mốc chết nhin7 (p thật từng khung; nguy hiểm te / vua / nước từ replay NaoNe; đề nghị nhin7 tái dựng từ duong) ===")
    print("  nhin7 = bước THẬT suy từ chuyển động của thân (lệnh khung i hiện ở dịch chuyển i+1 -> i+2). giao_tia = giây-ô thân dự báo chạm ô tia THẬT (cửa sổ đo từ ảnh) nếu giữ bước đó. 'nhin7' = bước nhin7 đề nghị; 'dio' = bước module chọn.")
    if not os.path.exists(DATA): print("  chưa có", DATA, "(chạy --lam-moi)"); return False
    D = json.load(open(DATA)); tat_ca = True; nm = {None: "nhả ", LEN: "LÊN ", XUONG: "XUỐNG", TRAI: "TRÁI", PHAI: "PHẢI"}
    for ten, (thu, tchet, kill_o, kill_w) in CA.items():
        cas = D[ten]; tat_ = [r for r in cas["thuc"] if r["t"] <= tchet + 0.8]; thuc = [r for r in tat_ if r["t"] <= tchet + 0.05]
        d = DiO(); nuoc_thay = {}; kill = {o: [kill_w] for o in kill_o}
        print(f"\n--- {ten} ({thu}): mốc chết {tchet} s; ô tia thật {kill_o}, cửa sổ {kill_w} ---")
        print("  t        p              v    nhin7  dio    ly do         chỗ dừng(dio)   giao_tia nhin7 -> dio")
        sai = []; t_cap = None; kip = None; hang = []
        for i, r in enumerate(thuc):
            t = r["t"]; p = tuple(r["p"]); toi = (int(p[0]), int(p[1])); duong = [tuple(o) for o in (r["duong"] or [])]
            d.cap_nhat(t, p, r["doan"])
            de = tai_lai_de_nghi(p, toi, duong)
            # bước THẬT nhin7 suy từ chuyển động: lệnh quyết ở khung i có hiệu lực ~0,1 s sau => thấy ở dịch chuyển giữa khung i+1 và i+2
            if i + 2 < len(tat_):
                q1, q2 = tat_[i + 1]["p"], tat_[i + 2]["p"]; dx, dy = q2[0] - q1[0], q2[1] - q1[1]
                if max(abs(dx), abs(dy)) >= 0.15: de = (PHAI if dx > 0 else TRAI) if abs(dx) >= abs(dy) else (XUONG if dy > 0 else LEN)
                else: de = None
            if t < tchet - 3.0 or r["doan"]: continue
            cam = cam_tai(cas["khung"], t, nuoc_thay)
            L = d.duyet(t, p, de, duong, toi, cam)
            v0 = d.v0_ham(t); vn = d.toc.toc_nhanh()
            def gk(k, xs=None):
                return d.giao_cam(t, d.quy_dao(p, v0, k, vn, xs if xs else (KHUNG if k is not None else 0.0)), kill)
            g_de = gk(de); g_mo = gk(L.xung_phim, L.xung_s) if L.xung_s else gk(L.huong)
            # còn kịp phanh? có bước nào (nhả / 4 hướng) làm thân dự báo không chạm tia thật không
            kha = min(gk(k) for k in (None, LEN, XUONG, TRAI, PHAI))
            if kha <= EPS: kip = t
            if g_de > EPS and kha <= EPS: sai.append((t, de, g_de, g_mo))   # chỉ tính khung CÒN tránh được (có bước làm giao = 0)
            if t_cap is None and t >= tchet - 2.0 and (L.huong != de or L.xung_s) and g_mo < g_de - 1e-9: t_cap = t
            if t >= tchet - 1.3:
                k_ = L.huong if not L.xung_s else L.xung_phim
                vm = max(abs(v0(0.0)[0]), abs(v0(0.0)[1]))
                print(f"  {t:7.2f}  ({p[0]:5.2f},{p[1]:5.2f})  {vm:4.1f}  {nm[de]}  {nm[k_]}{'~' if L.xung_s else ' '}  {L.ly_do or '-':12s}  ({L.dung[0]:5.2f},{L.dung[1]:5.2f})   {g_de:4.2f} -> {g_mo:4.2f}{'  BÁC' if L.bac else ''}")
        bac_het = all(g_mo <= EPS for t_, _, _, g_mo in sai if kip is not None and t_ <= kip)
        ok = t_cap is not None and (kip is None or t_cap <= kip + 1e-6) and bac_het
        tat_ca &= bool(ok)
        print(f"  => khung muộn nhất còn kịp phanh (có bước làm thân dự báo thoát tia thật): {kip}")
        print(f"  => khung đầu module can thiệp (đổi bước nhin7 sang bước ít chạm tia thật hơn): {t_cap}")
        print(f"  => các khung nhin7 giữ bước dẫn thân chạm tia thật (t <= {kip}): {[round(s_[0], 2) for s_ in sai if kip is not None and s_[0] <= kip]}; module bác hết (giao <= 0,05): {bac_het}")
        print(f"  => {'ĐẠT' if ok else 'CHƯA'}")
    return tat_ca


def phan_3():
    print("\n=== PHẦN 3: tắt PHANH_SOM = y nguyên nhin7; đổi tốc / S ===")
    di_o.PHANH_SOM = False
    d = DiO(); L = d.duyet(1.0, (3.0, 5.5), PHAI, [(4, 5)], (3, 5), {(4, 5): [(0, 9)]}); ok1 = L.huong == PHAI and not L.bac
    di_o.PHANH_SOM = True
    print(f"  tắt: huong giữ nguyên = {ok1}")
    d = DiO(); t = 0.0; x = 1.0
    for v in (5.0,) * 8 + (8.0,) * 8:   # đổi tốc 5 -> 8 ô/s lúc giữa
        x += v * 0.1; t += 0.1; d.cap_nhat(t, (x, 5.5))
    print(f"  tốc ước sau khi đổi 5 -> 8: {d.toc.uoc:.2f} (nhật ký {d.toc.nhat_ky[-1:]})")
    ok2 = abs(d.toc.uoc - 8.0) < 0.8
    d2 = DiO(); t = 0.0; x = 1.0
    for v in (5.0,) * 8: x += v * 0.1; t += 0.1; d2.cap_nhat(t, (x, 5.5))
    n0 = d2.toc.toc_nhanh(); d2.toc.bao_s(t, True); n1 = d2.toc.toc_nhanh()
    print(f"  S bật: toc_nhanh {n0:.2f} -> {n1:.2f} (phanh sớm hơn trong lúc S: {n1 > n0})")
    return ok1 and ok2 and n1 > n0


if __name__ == "__main__":
    if "--lam-moi" in sys.argv: lam_moi(); sys.exit(0)
    a = phan_1(); b = phan_2(); c = phan_3()
    print(f"\nTỔNG: mô phỏng {'ĐẠT' if a else 'CHƯA'} · 4 mốc {'ĐẠT' if b else 'CHƯA'} · tắt/đổi tốc/S {'ĐẠT' if c else 'CHƯA'}")
    sys.exit(0 if (a and b and c) else 1)
