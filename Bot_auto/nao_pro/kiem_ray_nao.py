"""Ca RAY cua goi noi ray vao nao: python nao_pro/kiem_pro.py --ray. RAY-T1: khoa tat / bat chon dung lop. RAY-T2: than trong ban co va vat (do/va_vat.py) di dung bon ca cat, truot, mien bom.
BUOC 1 (lai ne / mua): RAY-04, 07, 08, 09, 13, 17, 19, 19b, L1, L2, L3, P1. "ĐỢI" = ca phu thuoc loi chua sua cua ray.py (in ra, khong tinh la SAI); ban ray moi toi thi dat DOI_RAY = False."""
DOI_RAY = False
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(D, "..", "nao"), D):
    if _p not in sys.path: sys.path.insert(0, _p)
if os.path.join(D, "do") not in sys.path: sys.path.append(os.path.join(D, "do"))
import va_vat
COT, HANG = 15, 13; KHUNG = 1 / 120.0


def _sach_env(**e):
    """bien moi truong cho tien trinh con: bo moi RAY_* dang dat (chay ca duoi bo khoa cua lo thi RAY-T1 thua ke RAY_BAT=1, Codex soi 1 #24)"""
    return {**{k: v for k, v in os.environ.items() if not k.startswith("RAY_")}, **e}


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
    r = subprocess.run([sys.executable, "-c", ma], capture_output=True, text=True, env=_sach_env()); s = r.stdout.strip()
    xem("RAY-T1 khoá tắt hoặc thiếu: não là NaoPro, module ray chưa nạp dù khoá con bật; khoá bật: NaoRay + CuaRay", s.startswith("NaoPro CuaPro [] NaoPro [] NaoRay CuaRay ['ray', 'lai_ray', 'ray_nao']"), s or r.stderr[-400:])
    ma = ("import sys, os; sys.path[:0] = [%r, %r]\nimport vong_pro, chon_nao\nfrom ray_nao import bat_khoa\nt = bat_khoa(vong_pro.doc_tsp)()\nfor m in ('ray', 'lai_ray', 'ray_nao'): sys.modules.pop(m)\n"
          "chon_nao.nap(t); N = os.path.abspath(%r)\n[sys.modules.pop(k) for k, m in list(sys.modules.items()) if k != '__main__' and os.path.dirname(os.path.abspath(getattr(m, '__file__', None) or '/')) == N]\n"
          "sys.path[:] = [x for x in sys.path if os.path.abspath(x or '.') != N]\n") % (D, os.path.join(D, "..", "nao"), os.path.join(D, "..", "nao")) + "print(type(vong_pro.VongPro(type('P', (), {'giu': None, 'phim': None, 'p': None, 't_space': -9.0})(), None, 'k', None, xem=True, tsp=t).nao).__name__)\n"
    r = subprocess.run([sys.executable, "-c", ma], capture_output=True, text=True, env=_sach_env())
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
    def __init__(self, x, y, lich=None, H=None, viec=("cho", "mua"), may=((14, 12),), so_bong=0, bat=True, bong=(), lop=None, **khoa):
        import contextlib, io, kiem_pro as kp, nao_pro, ray_nao, vong_noi
        from types import SimpleNamespace
        from unittest.mock import patch
        from kieu import Khoang
        self.kp = kp; dh = SimpleNamespace(perf_counter=lambda: 100.0); self.im = lambda: contextlib.redirect_stdout(io.StringIO()); self.vt = lambda: (patch.object(nao_pro, "time", dh), patch.object(vong_noi, "time", dh)); self.lich = lich or {}; self.t0 = None
        goc = kp.doc_tsp; c, r = int(x // 40), int(y // 40); L = [list(z) for z in (H or ["." * COT] * HANG)]; L[r][c] = "M"
        def tsp(): t = goc(); t["nua_o"]["ray"] = {"bat": bat, "viec": list(viec), **khoa}; return t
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
        """-> [(t, x, y, phim nao, viec, chong tia, da qua cua khong, ray co y dung?)]"""
        cho = []; dang = h = giu; vet = []; bom = {b.r * COT + b.c for b in self.ban.bong.values() if not b.mat}
        while self.s["t"] - self.t0 < giay:
            for k in range(4):                               # phim cu het tac dung dung luc, khong lam tron theo nhip
                tk = self.s["t"] + dt * k / 4
                while cho and cho[0][0] <= tk + 1e-9: dang = cho.pop(0)[1]
                self.x, self.y = va_vat.di(self.x, self.y, dang, 333.8 * dt / 4, self.s["luoi"], bom)
            q = self.buoc(h, dt)
            if q.huong != h: cho.append((self.s["t"] + (tre() if callable(tre) else tre), q.huong)); h = q.huong
            vet.append((round(self.s["t"] - self.t0, 3), round(self.x, 1), round(self.y, 1), q.huong, q.viec, round(self.chong(), 1), self.n.rs.duyet.get(q.huong) if hasattr(self.n, "rs") else None, hasattr(self.n, "rs") and self.n.rs.noi.lai.co_y))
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
        chu = [k["chu"] for a, k in s.sk if a == "ray_chu"]; kq.append((chu, t1 is not None, t2 is None, t3 is not None and (abs(d.x - x) < 0.6 or abs(d.y - y) < 0.6), all(v[3] is not None or v[7] for v in V)))
    xem("RAY-L1 né (ray) → nối (bộ lái cũ) → né (ray): mỗi lúc một chủ, trả phím thì quên tuyến, nhận lại dựng tuyến từ chỗ thân thật", all(k == (["cu", "ray"], True, True, True, True) for k in kq), kq)
    # ---- L2: bo lai ray tra phim lao vao cot dang chay
    kq = []
    for giu in (None, 2, 3):
        s = San1(cx + 17, cy, {i(6, r): [(-0.05, 0.65)] for r in range(HANG)}, so_bong=9); n = s.n; goc = ray_nao.NoiRay.phim
        with patch.object(ray_nao.NoiRay, "phim", lambda self, m, x, y, g, d, tru=(), hen=None, dat=False, ngay=False: (ray_nao.CO, 0, goc(self, m, x, y, g, d)[2]) if not tru else goc(self, m, x, y, g, d, tru, hen, dat, ngay)): q = s.buoc(giu)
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
        with patch.object(ray.TheoRay, "_chay", lambda self, g: (False, None)), patch.object(ray.Mang, "thoat", lambda self, *a, **k: ray.DO), patch.object(ray.Mang, "phim_song", lambda self, *a, **k: ray.DO): q = s.buoc(giu)
        kq.append((giu, q.viec, q.huong, ten(s), s.n._mang(s.n.cua.san_gap, s.x, s.y).vet_chong(s.x, s.y, giu, q.huong)))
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
            bot = ray.BAC[n._bac_vet(n.san, h).get("bac", 0)][3]               # phim ke tiep cua tuyen bac 2 (het loi khac): tuyen va cua cung bot 40 ms bien TRUOC gio chay (C0), gio chay that khong doi
            for tre in TRE3 if giu != h else (0.0,):
                u, w = x, y; t = s.s["t"]; T = tre + 0.0585; lon = 0.0
                for k in range(60):
                    d = T * k / 60; u, w = va_vat.di(u, w, giu if d < tre else h, 333.8 * T / 60, s.s["luoi"], set()); lon = max(lon, ray.chong(u, w, [z for z in ray.o_than(u, w) if any(p + bot <= t + d <= q for p, q in n.san.khoang[z])]))      # theo dung lich cua san dang xet (het loi thi la san gap)
                if lon >= 316: hong.append((lan, chan, loai, round(dx, 1), round(dy, 1), giu, h, tre, round(lon)))
    xem(f"RAY-19 cửa phím quanh ô 97 (chặn 112 / 98 / 82 / 113..., tia sau 0-120 ms, 3 mức trễ): {cho_} phím được cho, {bac} bị bác, vệt thật < 316 ở mọi phím được cho", not hong and cho_ > 100 and bac > 100, len(hong), hong[:6])
    # ---- 19b: may dung canh o truoc mat, tha bom o do giua luc giu phim: than khong duoc truot / keo vao tia
    hong = []; cho_ = bac = 0
    for lan in range(160):
        x0, s_ = tam(7, 6)[0], rd.choice((1, -1)); doc = rd.random() < 0.6; h0 = rd.choice((2, 3)) if doc else rd.choice((0, 1)); x, y = (x0 + 17 * s_, tam(7, 6)[1] + rd.uniform(-19, 19)) if doc else (x0 + rd.uniform(-19, 19), tam(7, 6)[1] + 8.5)
        c, r = int(x // 40) + va_vat.VEC[h0][0], int(y // 40) + va_vat.VEC[h0][1]
        if va_vat.de(x, y, c, r): continue
        t = rd.choice((-0.05, 0.03)); L = {i(7 + s_, q): [(t, 0.7)] for q in range(HANG)} if doc else {i(q, int(y // 40) + 1): [(t, 0.7)] for q in range(COT)}
        s = San1(x, y, L, may=((c, r), (14, 12))); giu = rd.choice((None, h0, h0 ^ 1)); s.buoc(giu, 0.0001); n = s.n
        if n.san is not n.cua.san: continue
        def vet19(h, tre, hien):
            u, w = x, y; t = s.s["t"]; T = tre + 0.0585; lon = 0.0
            for k in range(60): d = T * k / 60; u, w = va_vat.di(u, w, giu if d < tre else h, 333.8 * T / 60, s.s["luoi"], {r * COT + c} if d >= hien else set()); lon = max(lon, ray.chong(u, w, [z for z in ray.o_than(u, w) if any(p <= t + d <= q for p, q in n.san.khoang[z])]))
            return lon
        for h in (None, 0, 1, 2, 3):
            if not n._ray_duyet(x, y, h, n.san)[0]: bac += 1; continue
            cho_ += 1
            for tre in TRE3 if giu != h else (0.0,):
                for hien in (0.0, 0.02, 0.05):
                    u, w = x, y; t = s.s["t"]; T = tre + 0.0585; lon = 0.0
                    for k in range(60):
                        d = T * k / 60; u, w = va_vat.di(u, w, giu if d < tre else h, 333.8 * T / 60, s.s["luoi"], {r * COT + c} if d >= hien else set()); lon = max(lon, ray.chong(u, w, [z for z in ray.o_than(u, w) if any(p <= t + d <= q for p, q in n.san.khoang[z])]))
                    if lon >= 316 and min(vet19(g_, tre, hien) for g_ in (None, 0, 1, 2, 3)) < 316: hong.append((lan, doc, (round(x - x0, 1), round(y - 260, 1)), giu, h, tre, hien, round(lon)))
    xem(f"RAY-19b máy đứng ngay trước mặt thả bom giữa lúc giữ phím (hiện sau 0 / 20 / 50 ms), làn bên đang cháy: {cho_} phím được cho, {bac} bị bác, thân không bị trượt vào tia ở ca nào còn phím tránh được (phím nào cũng dính = thân trôi theo phím CŨ trước khi phím mới kịp ăn)", not hong and cho_ > 60 and bac > 60, len(hong), hong[:6])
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
    xem("RAY-09 đợi tia: 60 ms thì không lùi (đứng, hoặc tới vừa kịp khỏi đứng), 125 ms nhích vừa giờ, 250 ms nhích từ nửa ô (≥ 18 px); không lần nào chạm 316", all(k[1] < 316 for k in kq) and kq[0][3] < 4 and kq[2][3] >= 18, "(giây đợi, chồng lớn nhất, nhịp đứng, px lùi)", kq, doi=True)
    return kiem_buoc23() and ok


HET_VIEC = ("cho", "mua", "don", "nhat", "farm")
def kiem_buoc23():
    """BUOC 2 (cua dat) + BUOC 3 (don / nhat / farm, mon, cham). Goi cuoi kiem_buoc1"""
    import random, ray, ray_nao
    from unittest.mock import patch
    from kieu import Bong
    from nao_pro import NaoPro
    ok = True; i = lambda c, r: r * COT + c; tam = lambda c, r: (c * 40 + 20, r * 40 + 20); TRE3 = (0.0, 0.0085, 0.0285); cx, cy = tam(5, 6)
    def xem(ten, dung, *ct, doi=False):
        nonlocal ok; nhan = "ĐẠT " if dung else "ĐỢI " if doi and DOI_RAY else "SAI "; ok &= nhan != "SAI "; print(nhan, ten, *(() if dung else ct))
    # ---- D1: tu tren vach, cua theo o bac vi het loi, ray con loi toi o sach. Cho roi thi chay that phai thoat
    rd = random.Random(23); noi = giong = chat = 0; xau = []; hoi = 0
    for lan in range(140):
        s_ = rd.choice((1, -1)); con = rd.uniform(0.14, 0.42); doc = rd.random() < 0.7; x, y = (cx + 17 * s_, cy + rd.uniform(-14, 10)) if doc else (cx + rd.uniform(-14, 14), cy + 8.5); giu = rd.choice((2, 3)) if doc else rd.choice((0, 1))
        B = dict(bong=[(9, 6, 2.975 - con, 8)])                               # goc that o (9, 6) no sau `con` giay, quet hang 6: qua tha o (5, 6) no lay cung luc, quet them cot 5
        s = San1(x, y, {}, so_bong=9, **B, viec=HET_VIEC, cua=True); n = s.n
        with patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): s.buoc(giu, 0.0001)
        if n.san is not n.cua.san: continue
        n.cua.tren_duong = True; n.rs.hoi = 0; a = n.cua.duyet_don(x, y, giu, 3); hoi = max(hoi, n.rs.hoi); n.tsp["nua_o"]["ray"]["cua"] = False; n.cua.tren_duong = True; b = n.cua.duyet_don(x, y, giu, 3); n.tsp["nua_o"]["ray"]["cua"] = True
        giong += a[0] == b[0]; chat += b[0] and not a[0]
        if a[0] and not b[0]:
            noi += 1
            for tre in TRE3:
                z = San1(x, y, {}, viec=HET_VIEC, cua=True, **B); z.lich = {**{i(q, 6): [(con, con + 0.76)] for q in range(COT)}, **{i(5, q): [(con, con + 0.76)] for q in range(HANG)}}      # tia THAT, dung gio no
                with patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): z.buoc(giu, 0.0001); z.n.cua.da_bam_space(i(5, 6), z.n.now, 8); V = z.chay(con + 0.3, giu, tre)
                if max(v[5] for v in V) >= 316 or any(v[4] == "cuu_nguy" for v in V): xau.append((lan, round(con, 3), round(x - cx), round(y - cy), giu, tre, max(v[5] for v in V), a[2]))
    xem(f"RAY-D1 đứng trên vạch, gốc sắp nổ: cửa ô bác mà ray còn lối thì cho ({noi} ca nới, {chat} ca ray bác thêm, {giong} ca như cũ trên 140); ca nào nới thì chạy thật thoát được cả ba mức trễ phím", noi >= 5 and not xau, len(xau), xau[:6], doi=noi >= 5)
    xem("RAY-D1 trần: một lần hỏi cửa không hỏi ray cho sân thử quá 2 lượt", 0 < hoi <= ray_nao.TRAN_HOI, hoi)
    # ---- D2, D3
    s = San1(cx + 17, cy, {}, so_bong=9, viec=HET_VIEC, cua=True); n = s.n
    with patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): s.buoc(3)
    n.cua.tren_duong = True; a = n.cua.duyet_dat(s.x, s.y, 3, 3)[:2]; kq = []
    for tt in (ray_nao.HET, ray_nao.DO):
        with patch.object(ray_nao.NaoRay, "_ray_thoat", lambda self, *a: (tt, None)): n.cua.tren_duong = True; kq.append(n.cua.duyet_dat(s.x, s.y, 3, 3)[:2])
    xem("RAY-D2 cửa ô cho mà ray hết lối (hoặc chưa kết luận): không thả, ghi ray_het_loi", a == (True, "") and kq == [(False, "ray_het_loi"), (False, "ray_do")] and any(k == "ray_het_loi" for k, _ in s.sk), a, kq)
    H = [list("." * COT) for _ in range(HANG)]
    for c, r in ((4, 5), (6, 5), (4, 4), (6, 4), (4, 7), (6, 7), (5, 8), (4, 6), (5, 3)): H[r][c] = "#"      # tu (5, 6) chi con loi sang (6, 6) roi di tiep, len cot 5 la ngo cut trong tia
    s = San1(cx, cy, {}, H=["".join(z) for z in H], so_bong=9, viec=HET_VIEC, cua=True); n = s.n
    with patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): s.buoc(None)
    a = n.cua.duyet_don(s.x, s.y, None, 3); san = n.cua.san_thu; n.rs.hoi = 0; b = n.cua.song_neu_may_tha(san, s.x, s.y, [(i(6, 6), 8)]); n.rs.hoi = 0; c = n.cua.song_neu_may_tha(san, s.x, s.y, [(i(14, 12), 3)])
    xem("RAY-D3 máy thả ngay ở ô duy nhất trên lối ray: phép thử máy thả vẫn báo hết lối; thả chỗ xa thì không", a[0] and not b and c, a, b, c)
    # ---- 02, 03: bom minh hien duoi khung / hien muon
    kq = []
    for h in range(4):
        s = San1(cx + 17, cy, {}, viec=HET_VIEC); s.buoc(h, 0.0001, them_bong=(Bong(77, 5, 6, 0, 0, 8, ""), Bong(78, 6, 7, 0, 0, 8, ""))); M = s.n._mang(s.n.san, s.x, s.y); x1, y1 = M.vet(s.x, s.y, h, 60, M.the_gioi(M.now)[0])[-1]; kq.append((h, round(abs(x1 - s.x) + abs(y1 - s.y), 1), M.vat[i(5, 6)], M.vat[i(6, 7)]))
    M = s.n._mang(s.n.san, cx - 45, cy); kq.append(("roi", M.vat[i(5, 6)]))
    xem("RAY-02 bom hiện dưới khung (ô mình): ray không coi là chặn; ô khung chưa đè thì chặn; rời hẳn thì chặn", all(k[2] == ray.MIEN for k in kq[:4]) and kq[0][3] == 3 and kq[4][1] == 3, kq)
    kq = []
    for hien in (0.036, 0.07, 0.09):
        for giu in (0, 1):
            x = cx + (17 if giu == 0 else -17); L = {i(5, q): [(0.5, 1.2)] for q in range(HANG)}; s = San1(x, cy + 8.5, L, viec=HET_VIEC); s.buoc(giu, 0.0001); s.n.cua.da_bam_space(i(5, 6), s.n.now, 8); V = s.chay(hien, giu); s.buoc(V[-1][3] if V else giu, 0.0083, them_bong=(Bong(90, 5, 6, 0, 0, 8, ""),)); V += s.chay(0.8, s.q.huong); roi = False; vao = 0
            for v in V:
                d = va_vat.de(v[1], v[2], 5, 6); vao += roi and d; roi = roi or not d
            kq.append((hien, giu, roi, vao, max(v[5] for v in V)))
    xem("RAY-03 bom của mình hiện 36 / 70 / 90 ms sau khi bấm lúc đang chạy ra khỏi ô: ra khỏi ô trước khi nổ (chồng < 316), rời hẳn rồi thì không quay vào", all(k[2] and not k[3] and k[4] < 316 for k in kq), kq)
    # ---- 21, dang cat
    kq = []
    for giu, h in ((0, 3), (3, 3), (None, 3), (0, 0)):
        s = San1(cx + 17, cy, {}, so_bong=9, viec=HET_VIEC, cua=True); n = s.n
        with patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): s.buoc(giu)
        n.cua.tren_duong = True; r = n.cua.duyet_dat(s.x, s.y, h, 3); kq.append((giu, h, r[0], r[1]))
    xem("RAY-21 bấm sát ranh cột từ vạch dọc: phím cũ còn trôi sang cột bên thì không bấm; đang chạy dọc hoặc đứng thì bấm", [k[2] for k in kq] == [False, True, True, False], kq)
    with patch.object(ray_nao.NoiRay, "dang_cat", lambda self: True): r = n.cua.duyet_dat(s.x, s.y, 3, 3)
    xem("RAY-21 đang giữa khúc cắt một ô: không đặt", r[:2] == (False, "ray_dang_cat"), r)
    # ---- 10, 11
    kq = []; C15 = [(c, 0) for c in range(15)]
    for ca in ("hen k0", "hen k1", "dang bay", "Dinh luot"):
        H = [list("." * COT) for _ in range(HANG)]
        for c, r in C15: H[r][c] = "x"
        s = San1(cx, cy, {}, H=["".join(z) for z in H], bong=[(8, 6, 1.0, 8)], viec=HET_VIEC); n = s.n; s.buoc(2); truoc = n.rs.bat; l14 = "0" + s.s["luoi"][1:]; no = n.now + 1.9
        kh = {"no": no, "day": (i(5, 6), i(5, 7)), "gio": (no - 0.5, no - 0.3), "k": int(ca == "hen k1"), "ra": (i(5, 8),), "o": i(5, 7) if ca == "hen k1" else i(5, 6), "tha": no - 0.3, "cho": -1, "moi": 0, "cuoi": 0, "v": None, "buoc": {}, "p": 0.5, "x": 1.0, "goc": 1, "tao": n.now}
        ct = [patch.object(NaoPro, "_ke_hoach", lambda self, *a: None)]
        if ca.startswith("hen"): n.kh = kh
        elif ca == "dang bay": n.nhay = {"h": 0, "t": n.now, "tu": i(5, 6), "den": i(7, 6), "tia": False, "tui": 0}; n.het_nhay = n.now + 0.3; n.q_cu = s.q
        else: n.mon.dl.dang = "luot_vao"; ct.append(patch.object(NaoPro, "_nhip_luot", lambda self, *a: s.q._replace(viec="dinh", huong=1)))
        for z in ct: z.start()
        try: q = s.buoc(2, luoi=l14)
        finally: [z.stop() for z in ct]
        kq.append((ca, truoc, n.rs.bat, q.viec, q.huong is not None, n.rs.chu, n.kh is kh if ca.startswith("hen") else True))
    xem("RAY-10 sân 15 → 14 thùng lúc có hẹn, đã bấm một quả, đang bay, đang Đinh lướt: ray bật đúng nhịp đó, không mất hẹn, đang bay / lướt thì bài ấy giữ phím", all(not k[1] and k[2] and k[4] and k[6] for k in kq) and kq[2][3] == "nhay" and kq[3][3] == "dinh" and kq[2][5] == kq[3][5] == "cu", kq)
    s = San1(cx + 17, cy, {}, viec=HET_VIEC); n = s.n; s.buoc(2); n.giu_mat = (n.now + 9, 1); n.cho_tha = (1, "mua", 1, None); t = n.rs.noi; n.xoa()
    xem("RAY-11 đổi trận: q_cu, giu_mat, cho_tha và tuyến ray của trận cũ bị xoá, ray tắt tới khi sân mới còn ≤ 14 thùng", n.q_cu is None and n.cho_tha is None and n.giu_mat[1] is None and not n.rs.bat and n.rs.noi is not t and n.rs.noi.theo.t is None, n.q_cu, n.giu_mat, n.rs.bat)
    H = [list("." * COT) for _ in range(HANG)]; H[6][11] = "x"; H[2][2] = "x"
    s = San1(cx, cy, {}, H=["".join(z) for z in H], bong=[(9, 6, 2.6, 5), (2, 4, 0.5, 5)], viec=HET_VIEC); s.buoc(2); a = s.n.thung_sap_vo()
    xem("RAY-T4 danh sách thùng sắp vỡ lấy từ lịch nổ: thùng trong tầm quả nổ sau 0,4 s có, thùng của quả còn 2,5 s thì chưa", list(a) == [i(11, 6)] and 0 < a[i(11, 6)] - s.n.now < 0.5, a, s.n.now)
    M = s.n._mang(s.n.san, s.x, s.y); V = dict(M._de_vo); xem("RAY-T4b thùng lịch nổ báo sắp vỡ đều nằm trong danh sách ray tự suy ra (ô kề nó bắt đầu cháy), giờ không muộn hơn", all(j in V and V[j] <= g + 1e-6 for j, g in a.items()), a, V)
    # ---- 18: mat phim giua chung (bang V / nha het): nhan lai tu mau that
    s = San1(cx + 17, cy, {i(5, q): [(0.35, 1.0)] for q in range(HANG)}, viec=HET_VIEC); V = s.chay(0.05, 2)
    for _ in range(12): s.buoc(None)                                         # 0,1 s phim bi nuot, than dung yen
    V = s.chay(0.6, None)
    xem("RAY-18 phím bị nuốt 0,1 s, thân đứng yên: ray nhận lại từ chỗ thật, ra kịp trước khi cột mình cháy, chồng < 316", max(v[5] for v in V) < 316 and V[0][3] is not None and not any(v[4] == "cuu_nguy" for v in V), V[:3], max(v[5] for v in V))
    # ---- 23 + sau ca chep tu 76d4c56
    def cham(tia=(), cho=0.0, lech=(0, 0), khien=0.0, them=(), luat=False, bat=True):
        H = [list("." * COT) for _ in range(HANG)]
        for q in them: H[q // COT][q % COT] = "x" if len(them) <= 14 else "#"
        s = San1(300 + lech[0], 300 + lech[1], {}, H=["".join(z) for z in H], viec=HET_VIEC, bat=bat, lop=None if bat else NaoPro); n = s.n
        with patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): s.buoc(None, 0.0001)
        if bat: n.rs.bat = True; n.rs.nho = {}
        now = n.now; v = n.san.v; het = now + khien
        for q, a, b in tia:
            ks = [(max(now + a, het) if khien else now + a, now + b)]; n.san.khoang[q] = ks if ks[0][0] < ks[0][1] else []; n.san.sach_tu[q] = now + b if n.san.khoang[q] else -1e18
        n.cua.khien_con = lambda: khien; n.kh = None; n.dang = ("cham", 97); n.nham_cham = (97, 300, 260); n.kq = n.san.tim2(s.x, s.y); n.kq.sach.setdefault(97, now + 0.2); d = [(97, now + cho + 0.13, 1e18)]
        if luat: return n._cham_duoc(s.x, s.y, v, None, 300, 260)
        with s.im(): return n._huong0([(112, now, now + cho)] + d if cho else d, 112, s.x, s.y, v, None)
    CHAY = [(97, -.1, .5)]; NGO = dict(luat=True, them=(82, 96, 98, 111, 113, 126, 128, 141, 143, 157)); COT7 = [97, 112, 127, 142]
    kq = [cham(CHAY, 0.5, (0, -8)) != 3, cham(CHAY, 0.5, (0, -8), bat=False) == 3, cham([(97, .05, .6)], 0.6) != 3, cham() == 3, cham([(97, 1.0, 1.6)]) == 3, not cham([(q, .3, .9) for q in COT7], **NGO), cham(**NGO), cham(CHAY, 0.0, (0, -8), 2.0) == 3]
    xem("RAY-23 chạm máy nhốt (chép 76d4c56): ô đang cháy / sắp cháy thì không lao vào (NaoPro thì lao), ô sạch hoặc còn 1 s thì vẫn chạm, ngõ cụt sắp cháy thì không, khiên che đủ thì băng qua", all(kq), kq)
    kq = [cham([(q, -.1, 3.0) for q in COT7], khien=0.6, **NGO), cham([(q, -.1, .5) for q in COT7], khien=0.6, **NGO)]
    xem("RAY-23 có khiên tới lúc chạm: hết khiên mà ngõ còn cháy, không còn lối thì KHÔNG chạm; tia tắt trước khi hết khiên thì chạm", kq == [False, True], kq)
    # ---- M1, M2
    kq = []
    for mon_ in (True, False):
        for dx, dy, giu in ((17, 0, 3), (-17, 5, 3), (17, 0, 0), (12, 8.5, 1), (17, 0, None), (3, -12, 3)):
            s = San1(cx + dx, cy + dy, {}, so_bong=9, viec=HET_VIEC, mon=mon_); n = s.n
            with patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): s.buoc(giu)
            h = giu if giu != 0 else 3; kq.append((mon_, dx, giu, n.vung_mon("remote", s.x, s.y, h), n.vung_mon("pin", s.x, s.y, h)))
    xem("RAY-M1 / M2 khoá mon: Bóng điều khiển mở được từ vạch khi bom chắc rơi đúng ô (phím cũ còn trôi sang cột bên thì không), Đinh khiên mở khi lệch ≤ 18 px; khoá tắt thì không đổi gì", [k[3] for k in kq[:6]] == [True, True, False, True, True, False] and all(k[4] for k in kq[:6]) and not any(k[3] or k[4] for k in kq[6:]), kq)
    kq = []
    for dx in (17, -17):
        s = San1(cx + dx, cy, {}, viec=HET_VIEC, mon=True); n = s.n; o = i(5, 6)
        def chon(self, kq, suat, giu, sach): self.mon.o = o; self.dang = ("dinh", o); self.doi_ben = False; return (0.0, "dinh", o, "ca", None)
        with patch.object(NaoPro, "_chon", chon), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): V = s.chay(0.2, 3)
        kq.append((dx, n.rs.chu, next((v[0] for v in V if abs(v[1] - cx) <= 12), None), round(V[-1][1] - cx, 1)))
    xem("RAY-M2 việc Đinh khiên mở từ vạch: bộ lái cũ đưa thân về trong 12 px quanh giữa ô (mức đòi lúc đặt) dưới 0,1 s", all(k[1] == "cu" and k[2] is not None and k[2] < 0.1 and abs(k[3]) <= 12 for k in kq), kq)
    # ---- N1: nhat
    kq = []
    for an in (True, False):
        s = San1(cx + 17, cy - 70, {}, viec=HET_VIEC); n = s.n; o = i(5, 6); con = [True]
        def chon(self, kq, suat, giu, sach):
            if an and abs(self.ban.minh.x - cx) <= 20 and abs(self.ban.minh.y - cy) <= 8: con[0] = False
            self.dang = ("nhat", o) if con[0] else ("cho", i(5, 9)); self.doi_ben = False; return (0.0, *self.dang, "ca", None)
        with patch.object(NaoPro, "_chon", chon), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): V = s.chay(0.75, 2)
        kq.append((an, sum(k == "ray_nhat_hut" for k, _ in s.sk), min(abs(v[1] - cx) for v in V), min(abs(v[1] - cx) + abs(v[2] - cy) for v in V)))
    xem("RAY-N1 nhặt: món mất khi thân đi qua vạch thì không rời vạch (lệch ngang giữ ≥ 14 px); đi qua mà món còn thì mới về giữa ô lấy", kq[0][1] == 0 and kq[0][2] >= 14 and kq[1][1] >= 1 and kq[1][2] <= 6, "(món mất?, số lần báo hụt, lệch ngang nhỏ nhất, cách tâm nhỏ nhất)", kq)
    # ---- C2: 11 canh an toan cua goi 1 nua o (kiem_pro "an toàn: 11 cảnh") di bang ray, than va vat that. Ca cu chi dem di dung chuoi o cho truoc (LAC), khong hop voi ray tu chon duong
    from types import SimpleNamespace
    DX = 142; CANH = {"98 / 113 lệch 220 ms": (DX, [(98, .31, .76), (113, .53, .98)], (16.14, 8.5), 0, ()), "chạy phải về 98": (DX, [(98, .53, .98)], (10.8, 0), 0, ()),
            "cột mình 112 / 127 sau 0,6 s": (DX, [(112, .6, 1.1), (127, .6, 1.1)], (17, 0), 2, ()), "thùng hai bên hàng 8": (DX, [], (0, 0), None, (126, 128)),
            "ô chéo thứ ba bịt, 97 sắp cháy": (DX, [(97, .72, 1.2)], (17, 0), 2, (128,)), "thùng hai bên hàng 9": (DX, [], (17, 0), 2, (141, 143)),
            "hai cột cùng cháy sau 0,9 s": (DX, [(q, .9, 1.4) for q in (111, 112, 126, 127)], (-17, 0), 2, ()), "hai cột cháy đúng lúc tới": (DX, [(q, .15, .6) for q in (111, 112, 113)], (17, 0), 2, ()),
            "cột mình ĐANG cháy phía trước": (DX, [(112, -.1, .3)], (17, 0), 2, ()), "ngang, hàng dưới cháy giữa chừng": (96, [(q, .2, .7) for q in range(105, 115)], (0, 0), None, ()),
            "ngang, hàng mình cháy sau khi qua": (96, [(q, .55, 1.0) for q in range(92, 95)], (0, 0), None, ()), "chữ thập + cột bên cùng cháy (thoát 4)": (DX, [(q, .35, .9) for q in (*range(7, 195, 15), *range(6, 195, 15))], (-17, 0), 2, ())}
    kq = []
    for ten_, (dich, tia, (dx, dy), giu, vat) in CANH.items():
        for tre in TRE3:
            H = [["."] * COT for _ in range(HANG)]; goc = 91 if dich == 96 else 97; X, Y = tam(goc % COT, goc // COT)
            for q in vat: H[q // COT][q % COT] = "x"
            s = San1(X + dx, Y + dy, {q: [(a_, b_)] for q, a_, b_ in tia}, H=["".join(h) for h in H], viec=HET_VIEC); s.sk.clear()
            def chon(self, kq, suat, giu, sach): j = dich if dich in kq.sach else min(kq.sach, key=kq.sach.get); self.dang = ("cho", j); self.doi_ben = False; return (0.0, "cho", j, "ca", None)
            with patch.object(NaoPro, "_chon", chon), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): V = s.chay(1.5, giu, tre)
            kq.append((ten_, tre, max(v[5] for v in V), "pro_het_duong" in [k for k, _ in s.sk], (round(V[-1][1] - X), round(V[-1][2] - Y))))
    xem("RAY-C2 12 cảnh an toàn (11 cảnh của gói 1 nửa ô + hai cột cùng cháy lúc thoát) × trễ phím 0 / 8,5 / 28,5 ms, đi bằng ray trên thân có va vật: chồng tia < 316 mọi nhịp, không hết đường", all(k[2] < 316 and not k[3] for k in kq), [k for k in kq if k[2] >= 316 or k[3]])
    # ---- X: cac ca Codex soi vong 1 (20261223_noi_ray_code_soi1.md)
    import random
    s = San1(317, 254, {98: [(-0.01, 0.49)]}, viec=HET_VIEC); s.buoc(2); n = s.n; M = n._mang(n.san, 317, 254); q = n._ray_quet(n.san, M, 317, 254, 2, 2); d = n.cua.duyet_di(317, 254, 2, n.san, True)
    xem("RAY-X7 đang chạy xuống ở vạch, ô bên cháy, máy ở XA: nếu bom hiện ngay ô trước mặt thì trượt vào tia (330 px²) -> cửa bác phím xuống dù không máy nào kịp tới", q == "bit" and not d[0], q, d)
    kq = []
    for bat in (True, False):
        for x in range(272, 280):
            s = San1(260, 260, {97: [(0.6, 1.2)]}, viec=HET_VIEC, bat=bat, lop=None if bat else NaoPro); s.buoc(0); n = s.n; n.san.cam_qua.add(97); n.dang = ("cho", i(9, 6)); n.cua.giu = 0
            if bat: n.rs.nho = {}; n._ray_phim(i(9, 6), x, 260, 0)
            kq.append((bat, x, n.cua.duyet_di(x, 260, 0, n.san, True)[0]))
    xem("RAY-X9a ô 97 cấm qua (bom không chắc giờ nổ): đang ở ô sạch mà bấm vào đó thì cửa của ray bác đủ 8/8 vị trí, như cửa nền", not any(k[2] for k in kq), kq)
    kq = []
    for ms in (5, 15, 25, 35):
        s = San1(232, 260, {i(6, q_): [(ms / 1000, 0.8)] for q_ in range(HANG)}, viec=HET_VIEC, cua=True); s.buoc(0, dt=0.0001); n = s.n; san = n.san; n.rs.nho = {}; a = n._ray_thoat(san, 232, 260, 0, True); n.now += 0.0083; n.rs.nho = {}; b = n._ray_thoat(san, 239.8, 260, 0, True); n.rs.nho = {}; c_ = n._ray_thoat(san, 239.8, 260, 0, True); kq.append((ms, a[0], b[0], c_[0]))
    k_ = n._ray_thoat(san, 239.8, 260, 2, True), [z for z in n.rs.nho if z[0] == "thoat"]
    xem("RAY-X10 xác nhận lối thoát lúc thả không dùng kết quả nhịp trước: hỏi ở x=232 rồi x=239,8 ra đúng bằng tìm mới; phím giữ khác thì là câu hỏi khác", all(k[2] == k[3] for k in kq) and len(k_[1]) == 2 and not hasattr(n.rs, "thoat_cu"), kq, k_[1])
    s = San1(cx + 17, cy, {}, viec=HET_VIEC); n = s.n
    with patch.object(NaoPro, "_chon", lambda self, *a: (setattr(self, "dang", ("mua", i(5, 6))), setattr(self, "doi_ben", False), (0.0, "mua", i(5, 6), "ca", (0, self.now, 1e18, self.now)))[2]), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "ep_goc")): V = s.chay(0.4, 2)
    xem("RAY-X17a đứng trong ô múa mà cửa không cho thả: không đặt hẹn 300 ms lặp mỗi nhịp, không đứng yên quá 0,1 s liền", n.rs.noi.theo.hen is None and max((sum(1 for _ in g) for k, g in __import__("itertools").groupby(v[3] is None for v in V) if k), default=0) * 0.0083 <= 0.1, [v[3] for v in V])
    from viec import QuyetDinh
    s = San1(cx + 17, cy, {}, viec=HET_VIEC); s.buoc(2); n = s.n
    def gia(self, ban, tam, s_, sks, giu): h = self._ray_phim(i(5, 9), self.ban.minh.x, self.ban.minh.y, giu); self.dang = ("cham", i(5, 5)); return QuyetDinh(3 if h != 3 else 2, False, "cham", i(5, 5), (i(5, 6), i(5, 5)), (i(5, 6),), 0, 1.0, True, 3, 0, "ca", "")
    with patch.object(NaoPro, "quyet", gia): s.buoc(2)
    xem("RAY-X4 vòng quét nhẹ đã hỏi ray rồi việc chạm máy thắng: chủ phím là bộ lái cũ, tuyến ray bị xoá ngay nhịp đó", n.rs.chu == "cu" and n.rs.noi.theo.t is None, n.rs.chu, n.rs.noi.theo.t)
    kq = []
    for x, giu, h in ((189.8, 0, 0), (195.8, 0, 0), (180.0, None, None), (163.0, 2, 2)): s = San1(x, 420, {}, viec=HET_VIEC, mon=True); s.buoc(giu); s.n.cua.giu = giu; kq.append((x, s.n.chan_kip(x, 420, h)))
    s = San1(189.8, 420, {}, viec=HET_VIEC, bat=False, lop=NaoPro); s.buoc(0); kq.append(("khoa tat", s.n.chan_kip(189.8, 420, 0)))
    xem("RAY-X22 Bóng điều khiển (T3 giây 54,22): ô 154, thân lệch 9,8 / 15,8 px đang chạy phải -> chưa được mở; đứng giữa ô, chạy dọc trên vạch -> được; khoá tắt: không đổi", [k[1] for k in kq] == [True, True, False, False, False], kq)
    v_ = San1(cx, cy, {}, viec=("cho", "noi"), noi=False).n
    xem("RAY-X32 danh sách việc có chữ noi mà khoá noi tắt: nối vẫn của bộ lái cũ", "noi" not in v_._ray_viec() and not v_._noi_ray(), v_._ray_viec())
    # ---- X37-39: soi vong 2
    from types import SimpleNamespace
    s = San1(cx + 17, cy, {}, viec=HET_VIEC); s.buoc(0); n = s.n; ng_ = []; g0 = ray_nao.NoiRay.phim
    with patch.object(ray_nao.NoiRay, "phim", lambda self, m, x, y, g, d, tru=(), hen=None, dat=False, ngay=False: (ng_.append(ngay), g0(self, m, x, y, g, d, tru, hen, dat, ngay))[1]):
        for du_ in (0.06, 0.5):
            n.rs.phim = None; n.rs.nho = {}; n.dang = ("cho", i(4, 6)); n.kq = SimpleNamespace(sach={i(4, 6): n.now}, du=lambda j: du_); n._ray_phim(i(4, 6), s.x, s.y, 0)
    xem("RAY-X37 rút về chỗ sạch mà đường theo ô chỉ dư 0,06 s: ray được lệnh quay đầu ngay; dư 0,5 s thì không ép", ng_[0] is True and ng_[-1] is False, ng_)
    rd = random.Random(3); oan = khac = 0
    for _ in range(1200):
        kh = [[] for _ in range(ray.NO)]
        for _ in range(130): o = rd.randrange(ray.NO); a_ = rd.uniform(.03, .6); kh[o] = ray._gop(kh[o] + [(a_, a_ + .6)])
        q_ = rd.randrange(ray._D, ray._G); x, y = ray.VT[q_]; g = rd.randrange(4); m = ray.Mang([True] * ray.NO, set(), kh, 0.0, 333.8); th = ray.TheoRay(); t = th.nhip(m, x, y, g, None)
        if t is None or t.d[min(t.k, len(t.d) - 1)].h is None: continue
        h = t.d[t.k].h; th.nhip(m, x, y, g, None, tru={h})
        for q in range(4):
            if q == h: continue
            tho = m.phim_song(x, y, g, q); cu = m.tru; a_ = ray_nao._song(m, x, y, g, q); m.tru = frozenset(); b_ = m.phim_song(x, y, g, q); khac += a_ is not b_ and a_ != b_ or m.tru != frozenset(); m.tru = cu; oan += b_ is True and tho is not True
    xem("RAY-X38 hỏi 'phím này còn sống không' sau khi một phím vừa bị bác: trả lời không dính phím bị bác (ray tới 16d8d04 hỏi thẳng thì sai oan; từ 4a6e3f2 ray tự xoá)", khac == 0, khac, oan)
    sai = []; L0 = [[] for _ in range(ray.NO)]                           # tran tap 5 (20261224_001646): than bi giu dung 25 px tinh tu tam bom khi bam ve phia bom con de duoi khung
    for o, ex, ey, bom, cam in ((107, -19, 15, {106, 121}, {2}), (155, -15, 10, {154}, {1}), (86, -17, 15, {100}, {2}), (116, -15, 9, {115}, {1}), (101, -15, 8, {100}, {1}), (107, 17, 9, {107}, set()), (107, 24.6, 0, {107}, set()), (107, 27, 9, {107}, {1}), (107, 30, 9, {107}, set())):
        x, y = ray_nao.tam_px(o)[0] + ex, ray_nao.tam_px(o)[1] + ey; m = ray.Mang([True] * ray.NO, bom, L0, 0.0, 333.8, mien=bom & set(ray.o_khung(x, y))); z = set(ray_nao._de_bom(m, x, y))
        if not cam <= z or not cam and z: sai.append((o, ex, ey, z))
        for g in range(4):
            for d in (o - 1, o + 1, o + 15, o - 15):
                r_ = ray_nao.NoiRay(); h = r_.phim(m, x, y, g, d)[1]
                if h in z: sai.append(("phim", o, g, d, h))
    xem("RAY-X40 lõi 25 px của bom: thân đã ra ngoài mà còn dưới 4 px tới vạch lõi thì phím đâm lại bị cấm, ray không trả phím đó; còn trong lõi (tới 24,6 px) hoặc còn cách vạch 5 px thì không cấm", not sai, sai[:4])
    # soi 4 #62: (a) hanh lang 76-82, bom 81 duoi chan (tuoi 0,5 s), than con TRONG loi (24,6 px), o 82 sap chay: phai di trai thoat, khong bi cam oan; (b) lech ngang 25,1 px: chay lướt canh loi
    kq = []; A_, B_ = (*range(76, 83), 194), (67, *range(76, 83), *range(91, 98), 194)
    for ten_, x, y, giu, mo_, lich in (("trong lõi 24,6", 284.6, 220.0, None, A_, {82: [(0.12, 0.95)]}), ("lệch ngang 25,1", 290.0, 245.1, 1, B_, {82: [(0.10, 0.95)], 97: [(0.10, 0.95)]})):      # ban 1b89389: 309 px2 (dung yen) va 390 px2 (dao phai, tre 17 ms)
        for tre in (0.0, 0.0085, 0.017, 0.025, 0.0285):
            H = ["".join("." if r * COT + c in mo_ else "#" for c in range(COT)) for r in range(HANG)]
            s = San1(x, y, lich, H=H, viec=HET_VIEC, bong=[(6, 5, 0.5, 1)], cua=True); V = s.chay(0.4, giu, tre, 1 / 120); kq.append((ten_, tre, V[0][3], max(v[5] for v in V)))
    m = ray.Mang([True] * ray.NO, {81}, L0, 0.0, 333.8, mien={81}); hh = [set(ray_nao._de_bom(m, x, y)) for x, y in ((284.6, 220), (290, 245.1), (288, 244.9), (290, 220), (285, 220))]
    xem("RAY-X44 ranh cấm phím vào lõi: trong lõi 24,6 không cấm, lệch ngang 25,1 không cấm, lệch 24,9 mà còn 3 px thì cấm, còn 5 px thì chưa, sát vạch thì cấm", hh == [set(), set(), {1}, set(), {1}], hh)
    xem("RAY-X43 còn trong lõi bom (24,6 px) ở hành lang sắp cháy, hoặc chạy lướt cạnh lõi (lệch ngang 25,1): phím đầu là trái (lối thoát), chồng dưới 256", all(k[2] == 1 and k[3] < ray.NGUONG for k in kq), "(ca, trễ phím, phím đầu, chồng lớn nhất)", kq)
    sai = []                                                             # soi 4 #66: ngo cut, bo lai cu de phim vao mep san
    s = San1(580, 457, {}, viec=HET_VIEC); s.buoc(None); n = s.n; X = []
    for k_ in range(120):
        n.now += 0.0085; n.rs.nho = {}; h = n._khong_de_mep(s.x, s.y, None if not X else X[-1][2], 0); s.x, s.y = va_vat.di(s.x, s.y, h, 2.8, s.s["luoi"], set()); X.append((s.x, s.y, h))
    xem("RAY-X45 bộ lái cũ đè phím phải vào mép sân: đổi thành đi qua lại, không đè mép", sum(z[2] == 0 for z in X) == 0 and max(z[0] + z[1] for z in X) - min(z[0] + z[1] for z in X) >= 25 and sum(p[2] != q[2] for p, q in zip(X, X[1:])) <= 12, (min(z[1] for z in X), max(z[1] for z in X)), [z[2] for z in X][::15])
    r1 = va_vat.di(100.0 + 0, 85.9, 3, 5.0, "0" * 195, {1 * COT + 2}), va_vat.di(100.0, 85.0, 3, 5.0, "0" * 195, {1 * COT + 2}), va_vat.di(100.0, 80.0, 3, 5.0, "0" * 195, {1 * COT + 2}), va_vat.di(100.0, 99.5, 3, 5.0, "0" * 195, {1 * COT + 2})
    xem("RAY-X46 bàn va vật: cách tâm bom 25,9 px thì tiến đúng 0,9 rồi dừng ở 25; đúng 25 thì đứng; trong lõi thì đi tự do; còn đè 0,5 px (39,5) vẫn được miễn", [round(z[1], 2) for z in r1] == [85.0, 85.0, 75.0, 94.5], r1)
    ra_ = []
    for it in (0.4, 3.7):                                                # moi dich deu phai doi (tran tap 5 giay 66,3 74,1 106,9 111,1: om dich doi 3,4-3,9 s)
        s = San1(cx + 17, cy, {}, viec=HET_VIEC); s.buoc(0); n = s.n; k_ = n.kq; xa_ = i(4, 6); ds_ = [j for j in k_.sach if j not in (k_.i0, xa_) and len(k_.duong(j)) <= 7]; n.rs.tuan = None; n.rs.tranh = {}
        n.rs.noi.theo.t = SimpleNamespace(dich=xa_, cuu=False, phai_doi=lambda now: 3.8); hoi = []
        with patch.object(ray.Mang, "toi_doi", lambda self, d, *a, **k: (hoi.append(list(d)), [(j, self.now + 1.0, it if j == min(d) else 3.75) for j in d])[1]): q = n._tuan_tra(k_, (0.0, "cho", xa_, "ca", None), 0)
        ra_.append((it, len(ds_), hoi and min(hoi[-1]), q[1:4]))
    xem("RAY-X41 mọi đích đều phải đợi tia: đích đang đợi 3,8 s mà có đích chỉ đợi 0,4 s thì sang đích đó; đích nào cũng đợi như nhau thì giữ đích", ra_[0][3][1] == ra_[0][2] and ra_[0][3][2] == "đích đợi ít nhất" and ra_[1][3][1] == i(4, 6), ra_)
    kq = []; that = []
    for x, y, giu, tia, viec in ((317, 260, 3, 98, i(7, 6)), (311.5, 268, 0, 112, i(10, 6))):
        s = San1(x, y, {tia: [(-0.01, 0.49)]}, viec=HET_VIEC); s.buoc(giu)
        def chon(self, kq_, suat, giu_, sach, v_=viec): self.dang = ("cho", v_); self.doi_ben = False; return (0.0, "cho", v_ if v_ in kq_.sach else min(kq_.sach, key=kq_.sach.get), "ca", None)
        with patch.object(NaoPro, "_chon", chon), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "")): q = s.buoc(giu)
        n = s.n; n.rs.nho = {}; kq.append((giu, n._ray_duyet(s.x, s.y, giu, n.san, True), q.huong)); n.rs.phim = SimpleNamespace(k=(n.now, s.x, s.y, viec, giu, 0), tru=frozenset(), tt="co", h=giu, h_ray=giu, t=SimpleNamespace(cuu=False, bi=False), san=n.san); that.append((n._tuyen_that(s.x, s.y, giu), n.rs.dem.get("san_that")))
    xem("RAY-X49 ngoại lệ 'giữ phím ray khi chỉ bị bác vì giả sử bom bịt' KHÔNG áp cho hai ca của #39: còn phím khác không chạm tia", all(z == (None, None) for z in that), that)
    xem("RAY-X39 hai ca 'bom bịt' của bàn tay (chờ 97 đang lên, tia 98; 97 → 100, tia 112): cửa BÁC giữ nguyên phím nguy, phím chốt là phím khác", all(k[1] == (False, "ray_bit") and k[2] != k[0] for k in kq), kq)
    # ---- BUOC 4: noi mot qua. Vong dat tay, moi thu khac la code that (_uv_noi, lai, hen); bam = cua chac o bao roi dung o trong khoang [tha - som, han]
    def noi(dx, dy, giu, o, tha, no=0.75, toi_da=0.6, sau_bam=None, tre=0.0085, L=None, o2=None, tha2=None):
        s = San1(cx + dx, cy + dy, L or {}, viec=HET_VIEC, noi=True); n = s.n; c = n.tsp["vong"]; t0 = s.t0; bam = []
        n.kh = {"no": t0 + no, "day": (o, o2) if o2 else (o,), "gio": (t0 + tha, *([t0 + tha2] if o2 else [])), "k": 0, "ra": (o + 1, o + 2), "o": o, "tha": t0 + tha, "cho": (), "moi": 0, "cuoi": 0, "v": None, "buoc": {}, "p": 1.0, "x": 1.0, "goc": (), "tao": t0}
        def chon(self, kq, suat, giu, sach):
            ds = []; self._uv_noi(kq, {}, ds); z = max(ds, default=None, key=lambda q: q[0]); self.dang = ("noi", self.kh["o"]) if z else ("cho", sau_bam if bam and sau_bam is not None else i(5, 6)); self.doi_ben = False; return (0.0, *self.dang, "ca", z and z[4])
        def dat(self, x, y, h, i0, *a):
            kh = self.kh
            if kh and i0 == kh["o"] and kh["tha"] - c["som_cuoi"] <= self.now <= self._han_bam(kh, c["tre_nhat"]) and self.now >= kh["tha"] - 0.0 and self.cua.bom_chac(x, y, h): 
                bam.append((round(self.now - t0, 3), round(x - tam_px(i0)[0], 1), round(y - tam_px(i0)[1], 1)))
                if kh["k"] + 1 < len(kh["day"]): kh.update(k=1, o=o2, tha=t0 + tha2)
                else: self.kh = None
            return 0, False, ""
        with patch.object(NaoPro, "_ke_hoach", lambda self, *a: None), patch.object(NaoPro, "_chon", chon), patch.object(ray_nao.NaoRay, "_dat", dat): V = s.chay(toi_da, giu, tre)
        return s, V, bam
    import random, lai_ray
    from types import SimpleNamespace
    from duong import o_cua, tam_px
    kq = []
    for dx in (17, -17):
        for hat in range(12):                                # tre phim 0-3 khung theo dung phan bo do duoc (lai_ray.P_TRE)
            R = random.Random(hat); tre = lambda: R.choices([k for k, _ in lai_ray.P_TRE], [p for _, p in lai_ray.P_TRE])[0] / 120.0
            o = i(5, 6); s, V, bam = noi(dx, -70, 2, o, 0.45, no=0.85, tre=tre); W = [v for v in V if o_cua(v[1], v[2]) == o]; T = [v for v in V if v[0] >= (W[0][0] if W else 9) and v[0] <= (bam[0][0] if bam else 9)]
            kq.append((dx, hat, bam, W and W[0][0], all(o_cua(v[1], v[2]) == o for v in T), s.n.rs.chu == "ray" or bool(bam)))
    xem("RAY-V1 hẹn nối còn 0,45 s, tới sớm: ở lại trong ô rồi bấm; 24 lượt trễ phím ngẫu nhiên: lượt nào cũng bấm được trong hạn (≤ 0,1 s), ≥ 22 lượt trễ ≤ 30 ms, bom rơi đúng ô", all(k[2] and k[2][0][0] - 0.45 <= 0.1 and k[4] for k in kq) and sum(k[2][0][0] - 0.45 <= 0.03 for k in kq) >= 22, kq)
    kq = []; HANG6 = {i(c, 6): [(0.75, 1.3)] for c in range(COT)}
    for dx in (17, -17):
        for giu, dy in ((2, -110), (3, 110)):
            for tre in TRE3: s, V, bam = noi(dx, dy, giu, i(5, 6), 0.35, no=0.75, toi_da=1.4, tre=tre, L=HANG6, sau_bam=i(5, 9 if dy < 0 else 3)); kq.append((dx, dy, tre, bam, max(v[5] for v in V), sum(v[4] == "cuu_nguy" for v in V)))
    xem("RAY-V3 ô nối nằm giữa hàng SẮP NỔ (gốc còn 0,75 s): ray vẫn đi thẳng tới, bấm trong hạn (≤ 0,1 s), bấm xong thoát ra ngoài trước khi nổ, thân không dính (< 316), không cứu nguy (12 lượt)", all(k[3] and k[3][0][0] <= 0.45 and k[4] < 316 and not k[5] for k in kq), kq)
    kq = []
    for tha in (0.60, 0.20):
        s = San1(cx + 17, cy, {}, viec=HET_VIEC, noi=True); s.buoc(2); n = s.n; n.rs.nho = {}; n._toi_ds = ({}, 0.04); o = i(8, 6); v = SimpleNamespace(day=(o,), gio=(n.now + tha,)); t = n._ray_toi(o); s.sk.clear(); kq.append((tha, n._vong_kip(v), t and round(t - n.now, 3), "ray_hen_tre" in [k for k, _ in s.sk]))
    xem("RAY-V2 ray tới ô nối sau ~0,3 s: vòng còn 0,6 s thì nhận, còn 0,2 s thì không nhận và ghi ray_hen_tre", kq[0][1] and not kq[0][3] and not kq[1][1] and kq[1][3] and 0.2 < kq[0][2] < 0.6, kq)
    s = San1(cx + 17, cy, {}, viec=HET_VIEC, noi=True); s.buoc(2); n = s.n; o = i(8, 6); D_ = {j: n._dung_noi(o, j, k, True) for j, k in ((o + 1, None), (o - 1, None), (o + COT, o + COT + 1), (o - COT, o - COT - 1))}; X, Y = tam_px(o)
    xem("RAY-V2b chỗ hỏi trước = điểm bấm trên vạch phía đi tiếp (bốn phía)", [(round(a - X, 1), round(b - Y, 1)) for a, b in D_.values()] == [(round(k * ray.VACH_DAT, 1), h) for h in (8.5, 0) for k in (1, -1)] and all(n._tren_vach(*z) and o_cua(*z) == o for z in D_.values()), D_)
    kq = []
    for dx in (17, -17):
        for giu, oa, ob, dy in ((2, i(5, 5), i(5, 6), -110), (3, i(5, 7), i(5, 6), 110)):
            s, V, bam = noi(dx, dy, giu, oa, 0.32, no=0.9, toi_da=0.75, o2=ob, tha2=0.47); P = [v[3] for v in V if len(bam) == 2 and bam[0][0] <= v[0] <= bam[1][0]]; kq.append((dx, giu, bam, P))
    xem("RAY-V4 hai ô liền trên cùng vạch: bấm đủ hai quả đúng hẹn (trễ ≤ 30 ms), giữa hai quả không bấm phím ngang, không quay đầu quá một lần", all(len(k[2]) == 2 and k[2][0][0] <= 0.35 and k[2][1][0] <= 0.50 and not any(p in (0, 1) for p in k[3]) and sum(a != b for a, b in zip(k[3], k[3][1:])) <= 1 for k in kq), kq)
    s = San1(cx + 17, cy, {}, viec=HET_VIEC, noi=True, so_bong=0); s.buoc(2); n = s.n; o = i(5, 6); kq = []
    for ob in (i(5, 7), i(7, 6)): v = SimpleNamespace(day=(o, ob), ra=(ob + COT, ob + COT + 1), no=n.now + 1.0); t = n._quang_hai(v, n.now + 0.3); kq.append(t and round(t - n.now - 0.3, 3))
    xem("RAY-V5 quãng từ điểm bấm 1 tới điểm bấm 2 theo ray: ô kề dưới ~0,12 s, cách hai ô ngang ~0,15-0,40 s (vòng hẹn sớm hơn thì không nhận)", kq[0] is not None and kq[1] is not None and 0.08 <= kq[0] <= 0.20 and 0.14 <= kq[1] <= 0.42, kq)
    v = SimpleNamespace(day=(o, i(5, 7)), no=n.now + 1.0); n.som_hai = {v.day: (v.no, (n.now + 0.3, n.now + 0.45), n._dau_ban())}; a = [n._lich_da_duyet(SimpleNamespace(day=v.day, no=v.no + d)) is not None for d in (0.0, 0.03, -0.015, -0.03)]; n.cua.cho.append((o, n.now, 8)); a.append(n._lich_da_duyet(v) is not None); n.cua.cho.pop()
    xem("RAY-V6 lịch hai quả đã duyệt: gốc nổ trôi muộn 30 ms hoặc sớm 15 ms thì giữ, sớm 30 ms hoặc thêm lệnh Space đang chờ thì duyệt lại", a == [True, True, True, False, False], a)
    # ---- bat khoa bang bien moi truong
    ma = "import sys; sys.path[:0] = [%r, %r]\nfrom vong_pro import doc_tsp\nprint(doc_tsp()['nua_o']['ray'])" % (D, os.path.join(D, "..", "nao")); r = []
    for e in ({}, {"RAY_BAT": "1", "RAY_VIEC": "cho,mua", "RAY_CUA": "1"}): z = eval(subprocess.run([sys.executable, "-c", ma], capture_output=True, text=True, env=_sach_env(**e)).stdout or "{}"); r.append({k: z.get(k) for k in ("bat", "viec", "cua", "noi", "mon")})
    import json; J = json.load(open(os.path.join(D, "thong_so_pro.json"), encoding="utf-8"))["nua_o"]["ray"]
    xem("RAY-T3 biến môi trường RAY_*: không đặt thì đúng như JSON; RAY_BAT=1 RAY_VIEC=cho,mua RAY_CUA=1 thì bật đúng khoá đó", r[0] == {k: J[k] for k in r[0]} and not r[0]["bat"] and r[1] == {**r[0], "bat": True, "viec": ["cho", "mua"], "cua": True}, r)
    return ok


def _dai_lac(V):
    """V = [(gio, x, y, phim)] -> giay dai nhat than quanh quan trong khung 20 px ma doi phim huong >= 5 lan (Codex soi 3 #52)"""
    dai = 0.0; a = 0
    for b in range(len(V)):
        while max(z[1] for z in V[a:b + 1]) - min(z[1] for z in V[a:b + 1]) >= 20 or max(z[2] for z in V[a:b + 1]) - min(z[2] for z in V[a:b + 1]) >= 20: a += 1
        P = [z[3] for z in V[a:b + 1] if z[3] is not None]
        if sum(p != q for p, q in zip(P, P[1:])) >= 5: dai = max(dai, V[b][0] - V[a][0])
    return dai


def kiem_lac():
    """RAY-52: hai doan than lac tai cho 0,92 s tren 2b114d0"""
    import canh, vong_pro, ray_nao
    goc = vong_pro.doc_tsp, va_vat.BAT, ray_nao.NaoRay.quyet; vong_pro.doc_tsp = ray_nao.bat_khoa(goc[0]); va_vat.BAT = True; V = []; kq = []
    def quyet(self, ban, *a):
        q = goc[2](self, ban, *a); m = ban.minh
        if m is not None and self.rs.chu == "ray" and getattr(self, "now", None) is not None: V.append((self.now, m.x, m.y, q.huong))
        return q
    ray_nao.NaoRay.quyet = quyet
    try:
        for f, G in (("20261223_212222", (51.0, 52.0, 53.0)), ("20261220_060434", (119.0, 120.0, 121.0))):
            c = canh.Canh(os.path.join(D, "..", "do_dac", "ban_ghi", f + "_pro.jsonl.gz"))
            for g in G: V.clear(); r = c.chay(g, 3.0); kq.append((f[-6:], g, r and (r.dinh, r.het_duong), round(_dai_lac(V), 2)))
        c = canh.Canh(os.path.join(D, "..", "do_dac", "ban_ghi", "20261220_060749_pro.jsonl.gz")); r = c.chay(138.0, 3.0); thoat = r is not None and r.dinh is None and not r.het_duong
        dem = [0]; goc_t = ray_nao.NaoRay._tuyen_that
        def tuyen_that(self, *a): z = goc_t(self, *a); dem[0] += z is not None; return z
        ray_nao.NaoRay._tuyen_that = tuyen_that; bit_ = []
        try:
            for g in (79.0, 83.0): dem[0] = 0; r_ = c.chay(g, 5.0); bit_.append((g, r_ and (r_.dinh, r_.het_duong), dem[0]))
        finally: ray_nao.NaoRay._tuyen_that = goc_t
    finally: vong_pro.doc_tsp, va_vat.BAT, ray_nao.NaoRay.quyet = goc
    chay = [k for k in kq if k[2] is not None]; dung = len(chay) >= 4 and not any(k[2][0] or k[3] > 0.4 for k in chay)
    print("ĐẠT " if dung else "SAI ", "RAY-52 212222 giây 53,7 và 060434 giây 121,5: thân không lắc tại chỗ quá 0,4 s, không dính", kq)
    print("ĐẠT " if thoat else "SAI ", "RAY-X42 060749 giây 139,30: ray đang chạy thoát khỏi ô sắp cháy thì không nhường giữa chừng cho việc nối của bộ lái cũ: không hết đường, không dính", *(() if thoat else ((r and (r.dinh, r.het_duong)),))); 
    bit = all(z[1] == (None, []) for z in bit_) and bit_[1][2] > 0
    print("ĐẠT " if bit else "SAI ", "RAY-X48 060749 từ giây 79 và 83: mọi phím khác chạm tia thật, phím của tuyến ray chỉ bị bác vì giả sử bom bịt: đi tiếp, không khai hết đường, không dính", bit_); return dung and thoat and bit


def kiem_canh_ray():
    """RAY-04: chay SAU CUNG (ban canh thay dong ho cua nao)"""
    import canh, vong_pro, ray_nao
    lac = kiem_lac(); goc = vong_pro.doc_tsp, va_vat.BAT; vong_pro.doc_tsp = ray_nao.bat_khoa(goc[0]); va_vat.BAT = True; kq = []
    try:
        c = canh.Canh(os.path.join(D, "..", "do_dac", "ban_ghi", "20261223_095952_pro.jsonl.gz"))
        for g in (37.4, 37.8, 172.8, 173.2):
            for tre in (0, 1, 3): r = c.chay(g, 1.5, phim_tre=tre); kq.append((g, tre, r and (r.dinh, r.het_duong)))
    finally: vong_pro.doc_tsp, va_vat.BAT = goc
    chay = [k for k in kq if k[2] is not None]; hong = [k for k in chay if k[2][0]]; dung = len(chay) >= 6 and not hong; nhan = "ĐẠT " if dung else "ĐỢI " if DOI_RAY and len(chay) >= 6 else "SAI "
    print(nhan, f"RAY-04 095952 giây 38,29 và 173,73 trên bàn cảnh (bom của bot thật đã bỏ, phím trễ 0 / 1 / 3 khung): {len(chay)} lượt chạy được, không dính", *(() if dung else (hong, kq))); return nhan != "SAI " and lac


if __name__ == "__main__": a_ = kiem(); sys.exit(0 if kiem_canh_ray() and a_ else 1)
