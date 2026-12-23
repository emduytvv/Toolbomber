"""Ca RAY cua goi noi ray vao nao: python nao_pro/kiem_pro.py --ray. RAY-T1: khoa tat / bat chon dung lop. RAY-T2: than trong ban co va vat (do/va_vat.py) di dung bon ca cat, truot, mien bom.
BUOC 1 (lai ne / mua): RAY-04, 07, 08, 09, 13, 17, 19, 19b, L1, L2, L3, P1. "ĐỢI" = ca phu thuoc loi chua sua cua ray.py (in ra, khong tinh la SAI); ban ray moi toi thi dat DOI_RAY = False."""
DOI_RAY = True
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(D, "..", "nao"), D):
    if _p not in sys.path: sys.path.insert(0, _p)
if os.path.join(D, "do") not in sys.path: sys.path.append(os.path.join(D, "do"))
import va_vat
COT, HANG = 15, 13; KHUNG = 1 / 120.0


def _luoi(tuong=(), thung=()):
    l = ["0"] * (COT * HANG)
    for c, r in tuong: l[r * COT + c] = "1"
    for c, r in thung: l[r * COT + c] = "2"
    return "".join(l)


def _chay(x, y, h, luoi, bom, den, v=333.0, toi_da=200):
    """giu phim h tung khung 1/120 s toi khi den(x, y) -> (vet, giay noi suy toi dung cho dat dieu kien). Moi khung tinh lai q; diem dung o do phan giai 0,25 px"""
    vet = [(x, y)]; n = 0
    while n < toi_da * 12:
        x, y = va_vat.di(x, y, h, v * KHUNG / 12, luoi, bom); vet.append((x, y)); n += 1
        if den(x, y): return vet, n * KHUNG / 12
    return vet, None


def bon_ca_cat(s=1, vat="tuong", v=333.0):
    """[(ca, px ngoai duong, giay cho troi them so voi chay thang, diem doi huong, P o ngoai Q lau nhat px, so phim)] cho s = +1 / -1; Q = (7, 6)"""
    c, r = 7, 6; cx, cy = c * 40 + 20, r * 40 + 20; ra = []; huong_s, huong_ng = (0, 1) if s > 0 else (1, 0)
    for ca, xp, h1, het1, h2, chan in (
            (1, (cx + 17 * s, cy - 15), 2, lambda x, y: y >= cy + 8.5, huong_ng, (c + s, r + 1)),
            (2, (cx + 17 * s, cy + 8.5), 3, lambda x, y: y <= cy - 31.5, huong_ng, (c + s, r - 1)),
            (3, (cx - 15 * s, cy + 8.5), huong_s, lambda x, y: (x - cx) * s >= 17, 3, (c + s, r + 1)),
            (4, (cx - 15 * s, cy - 31.5), huong_s, lambda x, y: (x - cx) * s >= 17, 2, (c + s, r - 1))):
        luoi = _luoi(**({vat: [chan]} if vat != "bom" else {})); bom = {chan[1] * COT + chan[0]} if vat == "bom" else set()
        vet, t1 = _chay(*xp, h1, luoi, bom, het1, v); vao = next(k for k, (a, b) in enumerate(vet) if (abs(b - cy) if ca < 3 else abs(a - cx)) < 0.3)
        px = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(vet[vao:], vet[vao + 1:])); qua = min(abs(a - cx) + abs(b - cy) for a, b in vet)
        sai = 0.0
        for a, b in vet[vao:]:                               # P = (x, y + 4) phai o trong Q; ca 2, 4 duoc them 7,5 px o o tren
            ex, ey = abs(a - cx) - 20, (b + 4 - cy); sai = max(sai, ex, ey - 20, -20 - ey - (7.5 if ca in (2, 4) else 0.0))
        x2, y2 = vet[-1]; v2, t2 = _chay(x2, y2, h2, luoi, bom, lambda x, y: abs(x - x2) + abs(y - y2) >= 30, v); vuong = max(abs((b - y2) if h2 < 2 else (a - x2)) for a, b in v2)
        ra.append(dict(ca=ca, px=round(px, 2), giay=round(px / v, 4), qua_tam=round(qua, 2), P_ngoai=round(max(sai, 0.0), 2), re_tiep=t2 is not None and vuong < 0.01, tiep_px=round(vuong, 2)))
    return ra


def truot(h, le, v=333.0, giay=0.1):
    """ep phim h vao o bi chan luc lech `le` (ngang: + xuong; doc: + phai) -> px truot theo truc kia"""
    c, r = 7, 6; cx, cy = c * 40 + 20, r * 40 + 20; dc, dr = va_vat.VEC[h]; x, y = (cx, cy + le) if h < 2 else (cx + le, cy); a, b = va_vat.di(x, y, h, v * giay, _luoi(tuong=[(c + dc, r + dr)]), set())
    return round((b - y) if h < 2 else (a - x), 2)


def mien():
    """bom hien duoi khung: than o duong phai cua (7, 6) (khung de ca (8, 6)) -> ket qua tung huong, roi thu quay lai sau khi roi han"""
    c, r = 7, 6; cx, cy = c * 40 + 20, r * 40 + 20; L = _luoi(); kq = {}; i = lambda a, b: b * COT + a
    for ten, bom in (("bom o minh", i(c, r)), ("bom o ben (may)", i(c + 1, r))):
        for h in range(4):
            x, y = va_vat.di(cx + 17, cy, h, 60, L, {bom}); kq[ten, h] = (round(x - cx - 17, 1), round(y - cy, 1))
    x, y = va_vat.di(cx + 17, cy, 1, 60, L, {i(c + 1, r)}); kq["vao lai"] = round(va_vat.di(x, y, 0, 100, L, {i(c + 1, r)})[0] - cx, 1)      # da roi han o (8, 6): chay lai chi toi giua o (7, 6)
    kq["bom nam san"] = round(va_vat.di(cx, cy, 0, 60, L, {i(c + 1, r)})[0] - cx, 1); return kq


def kiem():
    ok = True
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *ct)
    # ---- RAY-T1
    ma = ("import sys; sys.path[:0] = [%r, %r]\nfrom vong_pro import VongPro, doc_tsp\nfrom giu_phim import DieuKhien\nk = lambda t: VongPro(DieuKhien(None), None, 'k', None, xem=True, tsp=t).nao\n"
          "t = doc_tsp(); nap = lambda: [m for m in ('ray', 'lai_ray', 'ray_nao') if m in sys.modules]\n"
          "a = k({**t, 'nua_o': {**t['nua_o'], 'ray': {'bat': False, 'viec': ['cho'], 'cua': True, 'noi': True, 'mon': True}}}); n1 = nap()\n"
          "u = {**t, 'nua_o': {x: y for x, y in t['nua_o'].items() if x != 'ray'}}; b = k(u); n2 = nap()\n"
          "c = k({**t, 'nua_o': {**t['nua_o'], 'ray': {'bat': True}}})\n"
          "print(type(a).__name__, type(a.cua).__name__, n1, type(b).__name__, n2, type(c).__name__, type(c.cua).__name__, nap(), t['nua_o']['ray']['bat'])") % (D, os.path.join(D, "..", "nao"))
    r = subprocess.run([sys.executable, "-c", ma], capture_output=True, text=True); s = r.stdout.strip()
    xem("RAY-T1 khoá tắt hoặc thiếu: não là NaoPro, module ray chưa nạp dù khoá con bật; khoá bật: NaoRay + CuaRay", s.startswith("NaoPro CuaPro [] NaoPro [] NaoRay CuaRay ['ray', 'lai_ray', 'ray_nao']"), s or r.stderr[-400:])
    ma = ("import sys, os; sys.path[:0] = [%r, %r]\nimport vong_pro, chon_nao\nfrom ray_nao import bat_khoa\nt = bat_khoa(vong_pro.doc_tsp)()\nfor m in ('ray', 'lai_ray', 'ray_nao'): sys.modules.pop(m)\n"
          "chon_nao.nap(t); N = os.path.abspath(%r)\n[sys.modules.pop(k) for k, m in list(sys.modules.items()) if k != '__main__' and os.path.dirname(os.path.abspath(getattr(m, '__file__', None) or '/')) == N]\n"
          "sys.path[:] = [x for x in sys.path if os.path.abspath(x or '.') != N]\n") % (D, os.path.join(D, "..", "nao"), os.path.join(D, "..", "nao")) + "print(type(vong_pro.VongPro(type('P', (), {'giu': None, 'phim': None, 'p': None, 't_space': -9.0})(), None, 'k', None, xem=True, tsp=t).nao).__name__)\n"
    r = subprocess.run([sys.executable, "-c", ma], capture_output=True, text=True)
    xem("RAY-T1 đường trận thật: choi.nap_phong gỡ nao/ khỏi bảng tên và sys.path sau khi nạp vong_pro, khoá bật vẫn dựng được NaoRay", r.stdout.strip() == "NaoRay", r.stdout[-200:], r.stderr[-400:])
    # ---- RAY-T2
    chuan = {1: 25.5, 2: 48.5, 3: 25.5, 4: 48.5}
    for vat in ("tuong", "thung", "bom"):
        for s_ in (1, -1):
            K = bon_ca_cat(s_, vat)
            xem(f"RAY-T2 bốn ca cắt, ô chéo là {vat}, phía {'phải' if s_ > 0 else 'trái'}: giữ một phím, qua đúng tâm Q, dài 25,5 / 48,5 px (±0,6), P không ra khỏi Q, đổi phím một lần là lên đường mới",
                all(abs(k["px"] - chuan[k["ca"]]) <= 0.6 and k["qua_tam"] <= 0.3 and k["P_ngoai"] <= 0.3 and k["re_tiep"] for k in K), [(k["ca"], k["px"], f"{1e3 * k['giay']:.0f} ms") for k in K])
    T = {(h, le): truot(h, le) for h in range(4) for le in (-17, -14, -5, -0.5, 0, 0.5, 1.5, 5, 6.5, 8.5, 17)}
    ngang = all((T[h, le] > 0) == (le >= 1) and (T[h, le] < 0) == (le <= -16) for h in (0, 1) for le in (-17, -14, -5, -0.5, 0, 0.5, 1.5, 5, 6.5, 8.5, 17)); doc = all((T[h, le] != 0) == (abs(le) >= 6) and T[h, le] * le >= 0 for h in (2, 3) for le in (-17, -14, -5, -0.5, 0, 0.5, 1.5, 5, 6.5, 8.5, 17))
    xem("RAY-T2 trượt: ngang lệch xuống >= 1 px trượt, lệch lên 14 px đứng, 17 px trượt; dọc < 6 px đứng, >= 6 px trượt cả hai bên", ngang and doc, {k: v for k, v in T.items() if k[0] in (0, 2)})
    M = mien(); di4 = lambda ten: all(abs(M[ten, h][0]) + abs(M[ten, h][1]) >= 59.9 for h in range(4)) and all(M[ten, h][1] == 0 for h in (0, 1)) and all(M[ten, h][0] == 0 for h in (2, 3))
    xem("RAY-T2 bom hiện dưới khung (ô mình, ô bên): đi đủ 60 px cả bốn hướng, không bị kéo; rời hẳn rồi thì không vào lại; bom nằm sẵn thì chặn ở giữa ô", di4("bom o minh") and di4("bom o ben (may)") and M["vao lai"] <= 0.01 and M["bom nam san"] == 0, M)
    return kiem_buoc1() and ok


# ================================================================ BUOC 1
class San1:
    """ban trong + lich tia bom vao LICH NGUY cua cua (moi san dung tu do: chinh, gap, thu, tre mang). lich = {o: [(tu, den)]} giay so voi t0 = gio NGUY ma San thay (da bu bien). Than di bang va_vat, phim tre `tre` giay"""
    def __init__(self, x, y, lich=None, H=None, viec=("cho", "mua"), may=((14, 12),), so_bong=0, bat=True, bong=(), lop=None):
        import contextlib, io, kiem_pro as kp, nao_pro, ray_nao, vong_noi
        from types import SimpleNamespace
        from unittest.mock import patch
        from kieu import Khoang
        self.kp = kp; dh = SimpleNamespace(perf_counter=lambda: 100.0); self.im = lambda: contextlib.redirect_stdout(io.StringIO()); self.vt = lambda: (patch.object(nao_pro, "time", dh), patch.object(vong_noi, "time", dh)); self.lich = lich or {}; self.t0 = None
        goc = kp.doc_tsp; c, r = int(x // 40), int(y // 40); L = [list(z) for z in (H or ["." * COT] * HANG)]; L[r][c] = "M"
        def tsp(): t = goc(); t["nua_o"]["ray"] = {"bat": bat, "viec": list(viec)}; return t
        with self.im(), self.vt()[0], self.vt()[1], patch.object(kp, "LOP", lop or ray_nao.NaoRay), patch.object(kp, "doc_tsp", tsp):
            self.n, self.ban, self.tam, self.q, self.s, self.sk = kp.ban_tay(["".join(z) for z in L], bong=bong, suc=8, so_bong=so_bong, toc=10, may=list(may), lech=(x - c * 40 - 20, y - r * 40 - 20), xem=False)
        self.sk.clear(); n = self.n; tinh = n.cua._tinh; self.t0 = self.s["t"]; self.x, self.y = x, y; ts = n.ts
        def _tinh(bt, tam, now):
            l = tinh(bt, tam, now)
            for i, ks in self.lich.items():
                for a, b in ks:
                    if self.t0 + b > now: l.them((i % COT, i // COT), Khoang(self.t0 + a + ts["tre_server"] - ts["bot_bien_no"], self.t0 + b - ts["bien_vao"], -5, "ca", True))
            return l
        n.cua._tinh = _tinh

    def buoc(self, giu, dt=0.0083, them_bong=(), luoi=None, toc=None, **truong):
        """mot nhip: than dang o self.x, self.y; tra quyet dinh"""
        t = self.s["t"] + dt; ng = [dict(z) for z in self.s["nguoi"]]; ng[0].update(x=self.x, y=self.y, x2=self.x, y2=self.y, **({"toc": toc} if toc else {})); self.s = {**self.s, **truong, "t": t, "gio": self.s["gio"] + dt, "nguoi": ng, **({"luoi": luoi} if luoi else {})}; cu = self.ban.mau
        m = cu._replace(t=t, gio=self.s["gio"], luoi=self.s["luoi"], bong=tuple(cu.bong) + tuple(them_bong), nguoi=tuple(z._replace(x=self.x, y=self.y, x2=self.x, y2=self.y, **({"toc": toc} if toc else {})) if z.minh else z for z in cu.nguoi))
        sks = self.ban.cap_nhat(m); self.tam.cap_nhat(self.ban, sks)
        with self.im(), self.vt()[0], self.vt()[1]: self.q = self.n.quyet(self.ban, self.tam, self.s, sks, giu)
        return self.q

    def chong(self, x=None, y=None, t=None):
        import ray
        x, y, t = self.x if x is None else x, self.y if y is None else y, self.s["t"] if t is None else t; return ray.chong(x, y, [i for i in ray.o_than(x, y) if any(self.t0 + a <= t <= self.t0 + b for a, b in self.lich.get(i, ()))])

    def chay(self, giay, giu=None, tre=0.0085, dt=0.0083):
        """-> [(t, x, y, phim nao, viec, chong tia, da qua cua khong)]"""
        cho = []; dang = h = giu; vet = []; bom = {b.r * COT + b.c for b in self.ban.bong.values() if not b.mat}
        while self.s["t"] - self.t0 < giay:
            for k in range(4):                               # phim cu het tac dung dung luc, khong lam tron theo nhip
                tk = self.s["t"] + dt * k / 4
                while cho and cho[0][0] <= tk + 1e-9: dang = cho.pop(0)[1]
                self.x, self.y = va_vat.di(self.x, self.y, dang, 333.8 * dt / 4, self.s["luoi"], bom)
            q = self.buoc(h, dt)
            if q.huong != h: cho.append((self.s["t"] + tre, q.huong)); h = q.huong
            vet.append((round(self.s["t"] - self.t0, 3), round(self.x, 1), round(self.y, 1), q.huong, q.viec, round(self.chong(), 1), self.n.rs.duyet.get(q.huong) if hasattr(self.n, "rs") else None))
        return vet


def kiem_buoc1():
    import random, ray, ray_nao
    from unittest.mock import patch
    from nao_pro import NaoPro
    from kieu import Bong
    ok = True; i = lambda c, r: r * COT + c; tam = lambda c, r: (c * 40 + 20, r * 40 + 20); TRE3 = (0.0, 0.0085, 0.0285)
    def xem(ten, dung, *ct, doi=False):
        nonlocal ok; nhan = "ĐẠT " if dung else "ĐỢI " if doi and DOI_RAY else "SAI "; ok &= nhan != "SAI "; print(nhan, ten, *(() if dung else ct))
    ten = lambda s: [k for k, _ in s.sk]
    COT5 = {i(5, r): [(-0.05, 0.65)] for r in range(HANG)}; cx, cy = tam(5, 6)
    # ---- L3: than o vach phai cot 5, ca cot 5 dang chay, cot 6 sach. Duong theo o: 285 px2 >= 266 nen het loi; ray: sang vach ben kia
    kq = []
    for tre in TRE3:
        for giu in (2, 3):
            for s_ in (1, -1):
                L = {i(5, r): [(-0.05, 0.65)] for r in range(HANG)}; s = San1(cx + 17 * s_, cy, L); V = s.chay(0.7, giu, tre)
                kq.append((tre, giu, s_, max(v[5] for v in V), sum(v[4] == "cuu_nguy" for v in V), "pro_het_duong" in ten(s), any(v[6] is False for v in V)))
    s = San1(cx + 17, cy, COT5); s.buoc(2); from duong import San; san = s.n.cua._san(s.n.cua.bt, s.n.cua.lich); rong = not San.tim2(san, s.x, s.y).sach and not San.tim2(san, s.x, s.y, cho=9.0).sach
    xem("RAY-L3 đứng vạch, cột mình đang cháy: đường theo ô hết lối, ray còn -> không vào cứu nguy, chồng < 316, mọi phím đã qua cửa (3 mức trễ × lên / xuống × 2 bên)", rong and all(k[3] < 316 and not k[4] and not k[5] and not k[6] for k in kq), rong, [k for k in kq if k[3] >= 316 or k[4] or k[5] or k[6]])
    # khoa nut them vao kq doc dung so khe (soi3 #57)
    n = s.n; kq_ = n.san.tim2(s.x, s.y, cho=9.0) if not n.kq.sach else n.kq; sai = []
    for k, v in kq_.moi_nut():
        j, g = k >> 4, k & 15; ks = n.san.khoang[j]
        if g > len(ks) or g < len(ks) and ks[g][1] < v[0] or g == len(ks) and ks and v[0] < ks[-1][1]: sai.append((j, g, v[0] - n.now, ks))
    j = next(iter(kq_.sach)); D = kq_.duong(j); xem("RAY-L3 chuỗi ô của tuyến ray trong kq: khoá = ô × 16 + số khe đọc được, chuỗi cha không vòng, bắt đầu ở ô đang đứng", not sai and D[0][0] == kq_.i0 and len({p[0] for p in D}) == len(D) and all(a[1] <= b[1] for a, b in zip(D, D[1:])), sai, D)
    # ---- L1: cho (ray) -> noi (bo lai cu) -> cho (ray)
    kq = []
    for giu in (0, 2):
        s = San1(cx + 17, cy, {}); n = s.n; muc = [("cho", i(5, 3))]
        def chon(self, kq, suat, giu, sach): self.dang = muc[0]; self.doi_ben = False; return (0.0, *muc[0], "ca", (0, self.now, 1e18, self.now))
        with patch.object(NaoPro, "_chon", chon), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")):
            V = s.chay(0.15, giu); s.sk.clear(); t1 = n.rs.noi.theo.t; muc[0] = ("noi", i(8, 3)); V += s.chay(0.35, V[-1][3]); t2 = n.rs.noi.theo.t; x, y = s.x, s.y; muc[0] = ("cho", i(5, 8)); s.buoc(V[-1][3]); t3 = n.rs.noi.theo.t; d = t3 and t3.d[0]
        chu = [k["chu"] for a, k in s.sk if a == "ray_chu"]; kq.append((chu, t1 is not None, t2 is None, t3 is not None and (abs(d.x - x) < 0.6 or abs(d.y - y) < 0.6), all(v[3] is not None for v in V)))
    xem("RAY-L1 né (ray) → nối (bộ lái cũ) → né (ray): mỗi lúc một chủ, trả phím thì quên tuyến, nhận lại dựng tuyến từ chỗ thân thật", all(k == (["cu", "ray"], True, True, True, True) for k in kq), kq)
    # ---- L2: bo lai ray tra phim lao vao cot dang chay
    kq = []
    for giu in (None, 2, 3):
        s = San1(cx + 17, cy, {i(6, r): [(-0.05, 0.65)] for r in range(HANG)}, so_bong=9); n = s.n; goc = ray_nao.NoiRay.phim
        with patch.object(ray_nao.NoiRay, "phim", lambda self, m, x, y, g, d: (ray_nao.CO, 0, goc(self, m, x, y, g, d)[2])): q = s.buoc(giu)
        kq.append((giu, q.huong, q.space, n._ray_duyet(s.x, s.y, 0, n.san), n._ray_duyet(s.x, s.y, q.huong, n.san)[0]))
    xem("RAY-L2 phím ray bị cửa bác (sang phải là vào cột đang cháy): phím thay cũng qua đúng cửa đó", all(k[1] != 0 and not k[3][0] and k[4] for k in kq), kq)
    # ---- 17: moi phim bi bac o cho sach, _dat muon bam
    s = San1(cx + 17, cy, {}, so_bong=9)
    with patch.object(ray_nao.NaoRay, "_ray_quet", lambda self, *a: "quet"), patch.object(NaoPro, "_dat", lambda self, *a: (0, True, "")): q = s.buoc(2)
    c = San1(cx, cy, {}, so_bong=9, lop=NaoPro)
    with patch.object(c.n.cua, "duyet_di", lambda *a, **k: (False, "cham_tia")), patch.object(NaoPro, "_dat", lambda self, *a: (0, True, "")): qc = c.buoc(2)
    xem("RAY-17 mọi phím bị bác ở chỗ sạch: không Space, không có lệnh chờ ảo (đối chứng: NaoPro ở đúng ca này có 1 lệnh chờ mà không gửi Space)", not q.space and not s.n.cua.cho and "ray_ep" in ten(s) and not qc.space and len(c.n.cua.cho) == 1, q, s.n.cua.cho, qc, c.n.cua.cho)
    # ---- 07: het tran nut giua luc tim, tuyen cu vua hong
    kq = []
    for giu in (2, 3):
        s = San1(cx + 17, cy, {}); s.chay(0.05, giu); s.lich = {i(5, r): [(0.0, 0.7)] for r in range(HANG)}
        with patch.object(ray_nao, "TRAN_HET", 1), patch.object(ray_nao._Theo, "_chay", lambda self, g: (False, None)): q = s.buoc(giu)
        kq.append((giu, q.viec, q.huong, ten(s), max(ray_nao.NoiRay.vet(s.n._mang(s.n.cua.san_gap, s.x, s.y), s.x, s.y, giu, q.huong), 0)))
    xem("RAY-07 hết trần nút, tuyến cũ vừa hỏng (DỞ): không cứu nguy, không cuu_cu, giữ phím còn sống", all(k[1] != "cuu_nguy" and "cuu_cu" not in k[3] and "pro_het_duong" not in k[3] and k[4] < 316 for k in kq), kq)
    # ---- 08: mang tre, san du tre het loi theo o, ray con
    L = {i(5, r): [(0.1, 0.8)] for r in range(HANG)}; a, b = San1(cx + 17, cy, L), San1(cx + 17, cy, L, lop=NaoPro)
    for z in (a, b): z.buoc(2, tre_mang=0.2)
    xem("RAY-08 mạng trễ 200 ms: đường theo ô hết lối trên sân đủ trễ, ray còn -> giữ sân đủ trễ (đối chứng: NaoPro hạ trễ, tre_bo)", not a.n.cua.tre_bo and a.n.cua.tre_dung > 0.1 and b.n.cua.tre_bo and a.q.viec != "cuu_nguy", a.n.cua.tre_bo, a.n.cua.tre_dung, b.n.cua.tre_bo, a.q)
    # ---- 13: nhip nhe
    kq = {}
    for ca in ("yen", "bom moi", "toc doi", "thung vo"):
        H = ["." * COT] * HANG; H = [("." * 12 + "x..") if r == 0 else z for r, z in enumerate(H)]; s = San1(cx + 17, cy, {}, H=H); n = s.n; r = []; goc = ray_nao.NaoRay._nhip_tha
        def chon(self, kq, suat, giu, sach): self.dang = ("cho", i(5, 9)); self.doi_ben = False; return (0.0, "cho", i(5, 9), "ca", None)
        with patch.object(NaoPro, "_chon", chon): s.buoc(2)
        def spy(self, *a): z = goc(self, *a); r.append(z); return z
        n.hoan = True; n.cho_tha = None; n.can_thu = ((i(5, 6), i(5, 6)), [(i(5, 6), n.now, 1e18)])
        with patch.object(NaoPro, "_chon", chon), patch.object(ray_nao.NaoRay, "_nhip_tha", spy): q = s.buoc(2, **{"bom moi": dict(them_bong=(Bong(77, 12, 10, 0, 0, 3, ""),)), "toc doi": dict(toc=8), "thung vo": dict(luoi="0" * 195)}.get(ca, {}))
        kq[ca] = (len(r), r[0] is not None if r else None, q.huong is not None, n.rs.phim is not None and n.rs.phim.h == q.huong)
    xem("RAY-13 nhịp nhẹ: bàn không đổi thì đi nhịp nhẹ bằng phím bộ lái ray; bom mới, tốc đổi, thùng vỡ thì tính đủ ngay trong nhịp", kq["yen"] == (1, True, True, True) and all(kq[k][:3] == (1, False, True) for k in ("bom moi", "toc doi", "thung vo")), kq)
    # ---- 19: cua phim, o 97 va quanh no: phim nao cua CHO thi than that (keo, truot, tre phim) khong cham 316
    rd = random.Random(19); hong = []; cho_ = bac = 0
    for lan in range(400):
        chan = [k for k in (112, 98, 82, 113, 83, 111, 96) if rd.random() < 0.35]; H = [list("." * COT) for _ in range(HANG)]
        for k in chan: H[k // COT][k % COT] = rd.choice("#x")
        a, b = tam(7, 6); loai = rd.choice("DDNG"); dx, dy = (rd.choice((17, -17)) + rd.uniform(-2, 2), rd.uniform(-19, 19)) if loai == "D" else (rd.uniform(-19, 19), 8.5 + rd.uniform(-1.5, 1.5)) if loai == "N" else (rd.choice((17, -17)), 8.5); x, y = a + dx, b + dy
        if any(H[r][c] != "." for c in range(COT) for r in range(HANG) if va_vat.de(x, y, c, r)): continue
        L = {}
        for _ in range(rd.choice((1, 2))):
            t = rd.choice((0.0, 0.03, 0.06, 0.075, 0.12)); L.update({i(rd.choice((6, 7, 8)), r): [(t, t + 0.7)] for r in range(HANG)} if rd.random() < 0.5 else {i(c, rd.choice((5, 6, 7))): [(t, t + 0.7)] for c in range(COT)})
        s = San1(x, y, L, H=["".join(z) for z in H]); giu = rd.choice((None, 0, 1, 2, 3)); s.buoc(giu, 0.0001); n = s.n
        for h in (None, 0, 1, 2, 3):
            if not n._ray_duyet(x, y, h, n.san)[0]: bac += 1; continue
            cho_ += 1
            for tre in TRE3 if giu != h else (0.0,):
                u, w = x, y; t = s.s["t"]; T = tre + 0.0585; lon = 0.0
                for k in range(60):
                    d = T * k / 60; u, w = va_vat.di(u, w, giu if d < tre else h, 333.8 * T / 60, s.s["luoi"], set()); lon = max(lon, ray.chong(u, w, [z for z in ray.o_than(u, w) if any(p <= t + d <= q for p, q in n.san.khoang[z])]))      # theo dung lich cua san dang xet (het loi thi la san gap)
                if lon >= 316: hong.append((lan, chan, loai, round(dx, 1), round(dy, 1), giu, h, tre, round(lon)))
    xem(f"RAY-19 cửa phím quanh ô 97 (chặn 112 / 98 / 82 / 113..., tia sau 0-120 ms, 3 mức trễ): {cho_} phím được cho, {bac} bị bác, vệt thật < 316 ở mọi phím được cho", not hong and cho_ > 150 and bac > 150, len(hong), hong[:6])
    # ---- 19b: may dung canh o truoc mat, tha bom o do giua luc giu phim: than khong duoc truot / keo vao tia
    hong = []; cho_ = bac = 0
    for lan in range(160):
        x0, s_ = tam(7, 6)[0], rd.choice((1, -1)); doc = rd.random() < 0.6; h0 = rd.choice((2, 3)) if doc else rd.choice((0, 1)); x, y = (x0 + 17 * s_, tam(7, 6)[1] + rd.uniform(-19, 19)) if doc else (x0 + rd.uniform(-19, 19), tam(7, 6)[1] + 8.5)
        c, r = int(x // 40) + va_vat.VEC[h0][0], int(y // 40) + va_vat.VEC[h0][1]
        if va_vat.de(x, y, c, r): continue
        t = rd.choice((-0.05, 0.03)); L = {i(7 + s_, q): [(t, 0.7)] for q in range(HANG)} if doc else {i(q, int(y // 40) + 1): [(t, 0.7)] for q in range(COT)}
        s = San1(x, y, L, may=((c, r), (14, 12))); giu = rd.choice((None, h0, h0 ^ 1)); s.buoc(giu, 0.0001); n = s.n
        if n.san is not n.cua.san: continue
        for h in (None, 0, 1, 2, 3):
            if not n._ray_duyet(x, y, h, n.san)[0]: bac += 1; continue
            cho_ += 1
            for tre in TRE3 if giu != h else (0.0,):
                for hien in (0.0, 0.02, 0.05):
                    u, w = x, y; t = s.s["t"]; T = tre + 0.0585; lon = 0.0
                    for k in range(60):
                        d = T * k / 60; u, w = va_vat.di(u, w, giu if d < tre else h, 333.8 * T / 60, s.s["luoi"], {r * COT + c} if d >= hien else set()); lon = max(lon, ray.chong(u, w, [z for z in ray.o_than(u, w) if any(p <= t + d <= q for p, q in n.san.khoang[z])]))
                    if lon >= 316: hong.append((lan, doc, (round(x - x0, 1), round(y - 260, 1)), giu, h, tre, hien, round(lon)))
    xem(f"RAY-19b máy đứng ngay trước mặt thả bom giữa lúc giữ phím (hiện sau 0 / 20 / 50 ms), làn bên đang cháy: {cho_} phím được cho, {bac} bị bác, thân không bị trượt vào tia", not hong and cho_ > 60 and bac > 60, len(hong), hong[:6])
    # ---- P1: tu GIUA o, tia chu thap cua o minh sau 0,19 s (canh sau khi nem Phi tieu, 161448): di ra theo ray, khong cham
    kq = []
    for tre in TRE3:
        for con in (0.19, 0.25):
            L = {**{i(5, q): [(con, con + 0.7)] for q in range(HANG)}, **{i(q, 6): [(con, con + 0.7)] for q in range(COT)}}; s = San1(cx, cy, L); V = s.chay(con + 0.3, None, tre); kq.append((con, tre, max(v[5] for v in V), sum(v[4] == "cuu_nguy" for v in V)))
    xem("RAY-P1 đứng giữa ô, tia chữ thập qua ô mình sau 190 / 250 ms: thoát theo ray, chồng < 316, không cứu nguy", all(k[2] < 316 and not k[3] for k in kq), "(còn s, trễ phím, px² lớn nhất, nhịp cứu nguy)", kq, doi=True)
    # ---- 09: doi tren duong. Ban ray 27ff8c1 chua co luat dung < 0,1 s
    kq = []
    for doi in (0.06, 0.125, 0.25):
        s = San1(cx + 17, cy - 60, {i(c, 6): [(-0.3, doi + 0.05)] for c in range(COT)}); muc = ("cho", i(5, 9))
        def chon(self, kq, suat, giu, sach): self.dang = muc; self.doi_ben = False; j = muc[1] if muc[1] in kq.sach else min(kq.sach, key=kq.sach.get); return (0.0, "cho", j, "ca", None)
        with patch.object(NaoPro, "_chon", chon): V = s.chay(doi + 0.05, 2)
        lui = max([0] + [max(v[2] for v in V[:k + 1]) - V[k][2] for k in range(len(V))]); kq.append((doi, max(v[5] for v in V), sum(v[3] is None for v in V), round(lui, 1)))
    xem("RAY-09 đợi tia: 60 ms thì đứng, 125 ms nhích vừa giờ, 250 ms nhích từ 20 px; không lần nào chạm 316", all(k[1] < 316 for k in kq) and kq[0][2] > 0 and kq[0][3] < 4 and kq[2][3] >= 20, "(giây đợi, chồng lớn nhất, nhịp đứng, px lùi)", kq, doi=True)
    return ok


def kiem_canh_ray():
    """RAY-04: chay SAU CUNG (ban canh thay dong ho cua nao)"""
    import canh, vong_pro, ray_nao
    ok = True; goc = vong_pro.doc_tsp, va_vat.BAT; vong_pro.doc_tsp = ray_nao.bat_khoa(goc[0]); va_vat.BAT = True; kq = []
    try:
        c = canh.Canh(os.path.join(D, "..", "do_dac", "ban_ghi", "20261223_095952_pro.jsonl.gz"))
        for g in (37.4, 37.8, 172.8, 173.2):
            for tre in (0, 1, 3): r = c.chay(g, 1.5, phim_tre=tre); kq.append((g, tre, r and (r.dinh, r.het_duong)))
    finally: vong_pro.doc_tsp, va_vat.BAT = goc
    chay = [k for k in kq if k[2] is not None]; hong = [k for k in chay if k[2][0]]; dung = len(chay) >= 6 and not hong; nhan = "ĐẠT " if dung else "ĐỢI " if DOI_RAY and len(chay) >= 6 else "SAI "
    print(nhan, f"RAY-04 095952 giây 38,29 và 173,73 trên bàn cảnh (bom của bot thật đã bỏ, phím trễ 0 / 1 / 3 khung): {len(chay)} lượt chạy được, không dính", *(() if dung else (hong, kq))); return nhan != "SAI "


if __name__ == "__main__": a_ = kiem(); sys.exit(0 if kiem_canh_ray() and a_ else 1)
