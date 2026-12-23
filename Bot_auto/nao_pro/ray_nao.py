"""NOI RAY VAO NAO (tai_lieu/thiet_ke/ke_hoach_noi_ray.md; luat: di_theo_ray.md B7). Chi duoc nap khi nua_o.ray.bat (chon_nao.tao_nao).

  NoiRay   LOP NOI MONG giua nao va ray.py / lai_ray.py. MOI cho "TAM, doi R.." nam o day; ban ray moi toi thi chi sua lop nay
  CuaRay   = CuaPro + duyet phim bang ray + khong ha tre mang khi ray con loi
  NaoRay   = NaoPro + cho cam A (LAI). Chon viec, cham diem, ban do kq theo o: giu nguyen cua NaoPro
Khoa con (nua_o.ray): viec = viec giao ray lai (cho mua don nhat farm; rong thi moi thu y het NaoPro) · cua = cua dat biet loi ray (SanRayThu) · mon = mo Bong dieu khien / Dinh khien tu tren vach · noi = buoc 4-5, chua lam.
Log: ray_bat (dau tran) ray_chu ray_ep ray_gap ray_qua_cua ray_het_loi cuu_cu.
Khong import time o day: ban canh / dien tap thay dong ho cua nao_pro va vong_noi, tep nay tu goi dong ho thi chay sai gio."""
import copy, hashlib, os
from types import SimpleNamespace
import duong_nc, lai_ray, ray
from cua_pro import CuaPro
from duong import San, o_cua, tam_px
from nao_pro import NaoPro
from viec import QuyetDinh

CO, KHONG_TOI, HET, DO = "co", "khong_toi", "het", "do"      # bon cau tra loi cua ray (di_theo_ray.md B3): DO = chua ket luan, KHONG BAO GIO coi nhu HET
TRAN_HET = 60                                               # luot x ray.MO_LUOT nut: qua muc nay ma chua xong thi la DO
GIU_PHIM, TRE = 0.030, 0.0285                                # s: mot nhip dai nhat giu phim | p95 phim cu con an (duong_nc tre_p95)
NGOAI_RAY = ("ngoai", "nhot", "nhay", "da", "dinh")
TRAN_HOI, DU_DU = 2, 0.2                                     # so lan hoi loi ray cho SAN THU moi nhip (dem luot, khong do gio); duong theo o da du ngan nay giay thi khoi hoi
MA_RAY = hashlib.sha1(b"".join(open(os.path.join(os.path.dirname(os.path.abspath(ray.__file__)), t), "rb").read() for t in ("ray.py", "lai_ray.py"))).hexdigest()[:8]      # ban ray dang chay, ghi vao ban ghi tran


def bat_khoa(doc_tsp):
    """boc doc_tsp: khoa tong bat (cho kiem_pro --ray va so_tat --bat-moi)"""
    def doc():
        t = copy.deepcopy(doc_tsp()); t["nua_o"].setdefault("ray", {})["bat"] = True; return t
    return doc


class _Theo(ray.TheoRay):
    """TAM, doi R2: tren san GAP (bien da thu) khong duoc dung bac 2 (thu bien lan nua, soi code ray #13)"""
    def _tim_tu_cho(self, m, x, y, giu, dn, quanh=False):
        if not getattr(m, "gap", False): return super()._tim_tu_cho(m, x, y, giu, dn, quanh)
        for bac, quay in ((0, True), (1, True)) if quanh else ((0, False), (0, True), (1, False), (1, True)):
            xong, t = self._chay(m.tim_dan(dn, x, y, giu, bac=bac, quay=quay, tran=ray.TRAN))
            if not xong: return None, False, False
            if t is not None: return t, quay, True
        return None, False, True


class NoiRay:
    def __init__(self): self.bo()

    def bo(self):
        """quen tuyen, nhip sau nhan lai tu cho than that. TAM, doi R3"""
        self.theo = _Theo(); self.lai = lai_ray.LaiRay()

    @staticmethod
    def mang(san, cho, lan, x, y, now=None):
        """Mang tu San. cho = o da bam Space ma bom chua hien; lan = [o] tren duong bom dang lan. TAM, doi R1 (soi code ray #8, #15): luoi, mon hai duoi chan, bom lan, cam_qua do day tu gop"""
        now = san.now if now is None else now; than = ray.o_than(x, y); lan = set(lan); bong = set(san.bong) | set(cho) | lan
        mien = {i for i in ray.o_khung(x, y) if i in bong and i not in lan} | {i for i in than if not san.di[i] and san.luoi[i] == "0"}
        kh = san.khoang
        if san.cam_qua and not any(i in san.cam_qua for i in than):        # bom mu gio no / dang bay: coi vung cua no chay tu bay gio, khong duoc di xuyen; dang dung trong do thi phai cho ra
            kh = list(kh)
            for i in san.cam_qua:
                if kh[i]: kh[i] = [(now - 1.0, max(b for _, b in kh[i]))]
        m = ray.Mang(san.di, bong, kh, now, san.v, mien, san.luoi); m.gap = bool(san.gap_bien); return m

    @staticmethod
    def tim_het(m, x, y, giu, dich=None):
        """TAM, doi R4: con tuyen song tu day khong (dich None = nut sach gan nhat) -> (CO, tuyen) | (HET, None) | (DO, None). Dem nut, khong do gio"""
        con = TRAN_HET
        for bac in (0, 1):
            g = m.tim_dan(dich, x, y, giu, bac=bac, quay=True)
            while True:
                try: next(g)
                except StopIteration as e: t = e.value; break
                con -= 1
                if con <= 0: return DO, None
            if t is not None: return CO, t
        return HET, None

    def phim(self, m, x, y, giu, dich):
        """TAM, doi R2: phim nhip nay de toi o `dich` (None = chi can cho sach) -> (trang thai, phim, tuyen)"""
        th = self.theo; t = th.nhip(m, x, y, giu, dich); tt = CO
        if t is None or t.bi:                                 # 27ff8c1 tra "bi" ca khi moi chi het ngan sach nhip (soi code ray #6): tim lai cho xong truoc khi tin
            tt, z = self.tim_het(m, x, y, giu)
            if tt == CO:
                z.dich = -1; z.bi = False; th.t = z; th.viec = None; th.ly = "thoat"; t = th.nhip(m, x, y, giu, dich)
                if t is None or t.bi: th.t = t = z
        if tt == CO and dich is not None and th.hut: tt = KHONG_TOI
        h = self.lai.nhip(t, x, y, giu, m.now, m.v) if tt != DO or t is not None and not t.bi else giu
        return tt, h, t

    @staticmethod
    def vet(m, x, y, giu, h, bit=None):
        """VET THAT cua than khi bam h ngay bay gio: phim cu con an (hoac than con dung) 0 / 8,5 / 28,5 ms, giu h het nhip, nha roi troi tiep; co KEO vi o cheo, TRUOT, dung (Mang.vet_di) -> px2 chong tia lon nhat theo gio.
        bit = o vua bi bom moi bit. TAM, doi R7: mot nua phim_song"""
        v = m.v / 0.957; lon = 0.0; cu = None                                # toc that: San tinh bang 0,96 toc danh nghia; do duoc 333,8 px/s o toc 10
        bat = [p - m.now for i in ray.o_khung(x, y) + ray.o_khung(x, y + 20) for p, _ in m.khoang[i]]      # xet ca DUNG luc tung dot tia bat
        if bit is not None: cu = m.vat[bit]; m.vat[bit] = 3
        try:
            for tre in ((0.0, 0.0085, TRE) if giu != h else (0.0,)):
                d1 = m.vet_di(x, y, giu, v * tre) if tre and giu is not None else [(x, y)]; T = tre + GIU_PHIM + TRE; a, b = d1[-1]; d2 = m.vet_di(a, b, h, v * (T - tre)) if h is not None else [(a, b)]
                for t in [T * k / 16 for k in range(17)] + [z for z in bat if 0 < z < T]:
                    px, py = _tren(d1, v * t) if t < tre else _tren(d2, v * (t - tre)); chay = [i for i in ray.o_than(px, py) if any(p <= m.now + t <= q for p, q in m.khoang[i])]
                    if chay: lon = max(lon, ray.chong(px, py, chay))
        finally:
            if bit is not None: m.vat[bit] = cu
        return lon

    @staticmethod
    def du(m, t, x=None, y=None):
        """TAM, doi R5: tuyen bi tre them bao nhieu giay thi than cham 316 = nho nhat, theo mau 8 px tren tuyen ke tu cho dung, cua (gio chong tia dat nguong o do) - (gio than o do); 9 = khong dau sap chay"""
        P = [(m.now, x, y)] if x is not None else []; du = 9.0
        for p in t.d:
            if P:
                g, a, b = P[-1]; q = abs(p.x - a) + abs(p.y - b); n = int(q // 8)
                P += [(g + (p.den - g) * k / (n + 1), a + (p.x - a) * k / (n + 1), b + (p.y - b) * k / (n + 1)) for k in range(1, n + 1)]
            P.append((p.den, p.x, p.y))
        for g, a, b in P:
            o = [i for i in ray.o_than(a, b) if m.khoang[i]]
            for s in sorted({u for i in o for u, w in m.khoang[i] if u > g}):
                if s - g >= du: break
                if ray.chong(a, b, [i for i in o if any(u <= s <= w for u, w in m.khoang[i])]) >= ray.NGUONG: du = s - g; break
        return du

    t_can = -9.0
    def can_dat(self, x, y, h, now):
        """TAM, doi ray co muc bam vach rieng cho o SAP DAT: dang chay doc, o o can tha ma than lech qua 18 px thi P cach ranh cot < 2 px, bom_chac bac mai (do 23/12: 157 / 180 nhip sat_ranh tren vach doc la vi vay) -> nhich mot nhip ve phia giua o, doi 36 ms thay vi tri moi"""
        ex = x - 40 * int(x // 40) - 20
        if h not in (2, 3) or not 18.0 < abs(ex) or now - self.t_can < 0.036: return h
        self.t_can = now; return 1 if ex > 0 else 0

    def dang_cat(self):
        """TAM, doi R8: than dang giua khuc cat mot o (diem dang toi khong nam tren duong, khong phai doan nhap duong dau tuyen)"""
        t = self.theo.t; return t is not None and 0 < t.k < len(t.d) and t.d[t.k].n < 0

    @staticmethod
    def cac_o(t):
        """TAM, doi R5: [(o bom, gio vao)] tuyen di qua, khong lap o lien nhau"""
        ra = []
        for p in t.d:
            i = int((p.y + 4) // 40) * ray.COT + int(p.x // 40)
            if not ra or ra[-1][0] != i: ra.append((i, p.den))
        return ra


def _tren(d, s):
    """diem cach dau duong gap khuc d mot quang s; qua cuoi thi dung o cuoi"""
    for (a, b), (c, e) in zip(d, d[1:]):
        q = abs(c - a) + abs(e - b)
        if s <= q and q > 0: return a + (c - a) * s / q, b + (e - b) * s / q
        s -= q
    return d[-1]


class SanRayThu(San):
    """SAN THU cua cua dat: tim() biet them loi thoat tren RAY toi mot O SACH (nhu SanDiem cua CuaPro). Khoa nut o * 16 + 13: chi san thu, khong ai doc so khe o day. Ban sao cua san_them (may tha them 1 qua) giu lop nay nen loi duoc xet lai tren san co qua do"""
    cua = None; rh = None
    def tim(self, x, y, cho=None, cam=(), qua=False):
        kq = San.tim(self, x, y, cho, cam, qua)
        if qua or cam or self.cua is None or kq.sach and max(kq.du(j) for j in kq.sach) >= DU_DU: return kq
        r = self.cua.nao._ray_thoat(self, x, y, self.rh)[1]
        if r is not None:
            t, du = r; L = [(kq.i0, self.now)]
            for i, g in NoiRay.cac_o(t):
                if any(i == z[0] for z in L): L = L[:next(n for n, z in enumerate(L) if z[0] == i) + 1]
                else: L.append((i, max(g, L[-1][1])))
            j = L[-1][0]
            if j not in kq.sach or du > kq.du(j): _ghep(kq, [(i * 16 + 13, g) for i, g in L], du, self.now)
        return kq


def _ghep(kq, K, du, now):
    """them vao kq mot duong [(khoa nut, gio toi)] ket thuc o o sach; khoa khong duoc lap"""
    cha = None; dau = K[1][0] >> 4 if len(K) > 1 else None
    for n, (k, g) in enumerate(K): kq.nut[k] = (g, cha, now if cha is None else kq.nut[cha][0], du, None if n == 0 else dau); cha = k
    j = cha >> 4; kq.sach[j] = K[-1][1]; kq.khoa_sach[j] = cha; kq.o_qua.discard(j)


class CuaRay(CuaPro):
    nao = None
    # ---- B. CUA DAT (khoa nua_o.ray.cua)
    _ray_thu = False; _ray_h = None
    def _bat_cua(self): n = self.nao; return n is not None and n.rs.bat and bool(n._ray_khoa("cua"))

    def _hoi_ray(self, f, h, *a, **k):
        cu = self._ray_thu, self._ray_h; self._ray_thu, self._ray_h = True, h
        try: return f(*a, **k)
        finally: self._ray_thu, self._ray_h = cu

    def _san(self, bt, lich, gap=False):
        san = super()._san(bt, lich, gap)
        if self._ray_thu and not gap and type(san) is San: san.__class__ = SanRayThu; san.cua = self; san.rh = self._ray_h
        return san

    def duyet_dat(self, x, y, h, suat, lech=False):
        """HAI CHIEU: duong theo o thieu du ma ray con loi toi o sach du muc thi duoc (SanRayThu); cua cho ma ray HET loi tren dung san thu do (ca cac o bom co the roi) thi bac"""
        if lech or not self._bat_cua(): return super().duyet_dat(x, y, h, suat, lech)      # tha lech (chi con khi bo lai cu lai viec noi): loi ra la goc duoi rieng cua no, ray khong biet
        n = self.nao
        if n.rs.noi.dang_cat(): self.thu_ke = (); return False, "ray_dang_cat", None
        r = self._hoi_ray(super().duyet_dat, h, x, y, h, suat, lech)
        if r[0]:
            x1, y1 = self.diem_toi(x, y, h, self.ts["du_doan"])
            for san in (self.san_thu, *(z[1] for z in self.thu_ke)):
                tt = n._ray_thoat(san, x1, y1, h, True)[0]
                if tt != CO:
                    if n.now - n.rs.t_hl > 0.3: n.sk("ray_het_loi", gio=round(self.ban.mau.gio, 2), o=o_cua(x, y), tt=tt, px=(round(x - tam_px(o_cua(x, y))[0], 1), round(y - tam_px(o_cua(x, y))[1], 1)), viec=n.dang[0])
                    n.rs.t_hl = n.now; self.thu_ke = (); return False, "ray_het_loi" if tt == HET else "ray_do", None
        return r

    def duyet_tai(self, *a, **k): return self._hoi_ray(super().duyet_tai, None, *a, **k) if self._bat_cua() else super().duyet_tai(*a, **k)

    def duyet_di(self, x, y, h, san=None, qua=False):
        n = self.nao; r = n._ray_duyet(x, y, h, san or self.san) if n is not None and n._ray_lai() else super().duyet_di(x, y, h, san, qua)
        if n is not None and n.rs.bat: n.rs.duyet[h] = r[0]
        return r

    def moi_nhip(self, ban, tam, now):
        """mang tre: NaoPro bo phan tre ngay khi duong theo O het loi (tre_bo: cam dat). Ray con loi tren san DU TRE thi giu san du tre"""
        san = super().moi_nhip(ban, tam, now); n = self.nao; m = ban.minh
        if self.tre_bo and n is not None and n.rs.bat and m is not None and not m.nhot:
            self.tre_dung = getattr(self.tt, "tre_cu", 0.0); s2 = self._san(self.bt, self.lich)
            if NoiRay.tim_het(n._mang(s2, m.x, m.y), m.x, m.y, self.giu)[0] != HET or NoiRay.tim_het(n._mang(self._san(self.bt, self.lich, True), m.x, m.y), m.x, m.y, self.giu)[0] != HET: self.tre_bo = False; self.san = san = s2; self._gap = None      # san thuong du tre -> san gap du tre -> moi ha tre; DO khong phai het loi
            else: self.tre_dung = 0.0
        return san


class NaoRay(NaoPro):
    LOP_CUA = CuaRay
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        if self.danh: self.cua.nao = self

    # ---- trang thai ray cua TRAN nay
    rs = None
    def xoa(self):
        super().xoa(); self.q_cu = self.cho_tha = None; self.giu_mat = (-9.0, None)
        self.rs = SimpleNamespace(bat=False, noi=NoiRay(), phim=None, duyet={}, nho={}, chu="cu", cuu=None, da_lai=False, t_ep=-9.0, t_cuu=-9.0, t_hl=-9.0, tt_gap="", hoi=0, nhat=None, hut={}, da_ghi=False)

    def _ray_khoa(self, k): return (self.tsp["nua_o"].get("ray") or {}).get(k)
    def _ray_viec(self): return self._ray_khoa("viec") or ()
    def _ray_lai(self):
        """nhip nay ray co giu phim khong: ray da bat, viec dang lam nam trong nua_o.ray.viec, khong do dang tha lech"""
        return self.rs.bat and self.dang[0] in self._ray_viec() and self.lech is None and not (self.dang[0] == "nhat" and self.dang[1] in self.rs.hut)

    def quyet(self, ban, tam, s, sks, giu):
        rs = self.rs; rs.phim = rs.cuu = None; rs.duyet = {}; rs.nho = {}; rs.da_lai = False; rs.hoi = 0
        if self.danh and not rs.bat and self._ray_viec() and ban.trong_tran and ban.luoi is not None and ban.luoi.count("2") <= self.tsp["vong"]["thung"]: rs.bat = True      # bat roi thi giu toi het tran (xoa)
        q = super().quyet(ban, tam, s, sks, giu); rs = self.rs       # tran moi: xoa() da thay rs
        if rs.bat:
            if not rs.da_ghi: rs.da_ghi = True; self.sk("ray_bat", gio=round(ban.mau.gio, 2), viec=list(self._ray_viec()), cua=bool(self._ray_khoa("cua")), noi=bool(self._ray_khoa("noi")), mon=bool(self._ray_khoa("mon")), ray=MA_RAY)
            chu = "ray" if (rs.da_lai or q.viec == "farm" and self._ray_lai()) and q.viec not in NGOAI_RAY else "cu"
            if chu == "cu" and rs.chu == "ray": rs.noi.bo()          # tra phim cho bo lai cu: lan sau nhan lai tu cho than that
            if chu != rs.chu:
                m = ban.minh; i = o_cua(m.x, m.y) if m else 0; rs.chu = chu
                self.sk("ray_chu", gio=round(ban.mau.gio, 2), chu=chu, viec=q.viec, o=i, px=(round(m.x - tam_px(i)[0], 1), round(m.y - tam_px(i)[1], 1)) if m else None, giu=giu, huong=q.huong)
        return q

    def _mang(self, san, x, y, now=None):
        k = (id(san), x, y, san.now if now is None else now); m = self.rs.nho.get(k)      # san.now doi trong luc hoi truoc (duyet_tai): phai nam trong khoa
        if m is None or m[0] is not san:
            lan = []                                                         # bom dang lan: moi o tu cho no toi o se dung deu bi chan
            for id_, d in self.cua.lan.items():
                b = self.cua.ban.bong.get(id_)
                if b is None: continue
                a = b.r * ray.COT + b.c; g = (d > a) - (d < a); g *= 1 if a // ray.COT == d // ray.COT else ray.COT; lan += [*range(a, d, g), d] if g else [a]
            m = self.rs.nho[k] = (san, NoiRay.mang(san, {c[0] for c in self.cua.cho}, lan, x, y, now))
        return m[1]

    # ---- A. LAI
    @staticmethod
    def _tren_vach(x, y):
        ex, ey = x - 40 * int(x // 40) - 20, y - 40 * int(y // 40) - 20; return abs(abs(ex) - 17) <= 2.5 or abs(ey - 8.5) <= 2.3

    def _ray_phim(self, dich, x, y, giu):
        """hoi bo lai ray DUNG MOT LAN cho moi (cho dung, dich, phim dang giu) cua nhip"""
        dich = dich if dich is not None and dich >= 0 else None; k = (self.now, x, y, dich, giu, id(self.san)); p = self.rs.phim; dat = self.dang[0] in ("mua", "don", "farm") and dich == o_cua(x, y)
        if p is None or p.k != k:
            M = self._mang(self.san, x, y); tt, h, t = self.rs.noi.phim(M, x, y, giu, dich); h = self.rs.noi.can_dat(x, y, h, self.now) if dat and tt == CO else h; p = self.rs.phim = SimpleNamespace(k=k, tt=tt, h=h, t=t, san=self.san)
        self.rs.da_lai = True; self.cua.tren_duong = self._tren_vach(x, y); self._dnc_dc = False; return p.h

    def _huong(self, duong, i0, x, y, v, giu):
        if self.rs.bat and self.dang[0] == "nhat": self._xem_nhat(x, y)
        return self._ray_phim(self.dang[1], x, y, giu) if self._ray_lai() else super()._huong(duong, i0, x, y, v, giu)

    def _xem_nhat(self, x, y):
        """NHAT: di qua vach cua o mon truoc. Than da vao vung nhat (lech ngang <= 20, doc <= 16 px) roi ra khoi, hoac o trong do qua 0,15 s (tre may chu 86 ms + vai nhip), ma mon van con (viec nhat van nham o do) = HUT: bo lai cu ve giua o lay, dung mon do"""
        rs = self.rs; o = self.dang[1]; cx, cy = tam_px(max(o, 0)); trong = abs(x - cx) <= 20 and abs(y - cy) <= 16; rs.hut = {i: t for i, t in rs.hut.items() if self.now - t < 1.5}
        if rs.nhat is None or rs.nhat[0] != o or self.now - rs.nhat[2] > 0.5: rs.nhat = [o, None, self.now]
        z = rs.nhat; z[2] = self.now
        if trong and z[1] is None: z[1] = self.now
        elif z[1] is not None and o not in rs.hut and (not trong and self.now - z[1] > 0.03 or self.now - z[1] > 0.15): rs.hut[o] = self.now; self.sk("ray_nhat_hut", gio=round(self.ban.mau.gio, 2), o=o, sau=round(self.now - z[1], 3), px=(round(x - cx, 1), round(y - cy, 1)))

    def _huong0(self, duong, i0, x, y, v, giu):
        """viec "cham" van do bo lai cu, nhung chi nham thang may nhot khi _cham_duoc (chep tu 76d4c56; 060749 giay 156,4)"""
        z = self.nham_cham
        if not (self.rs.bat and self.dang[0] == "cham" and z and self.dang[1] == z[0]) or self._cham_duoc(x, y, v, giu, z[1], z[2]): return super()._huong0(duong, i0, x, y, v, giu)
        self.nham_cham = None
        try: return super()._huong0(duong, i0, x, y, v, giu)
        finally: self.nham_cham = z

    def _cham_duoc(self, x, y, v, giu, px, py):
        """di thang toi mep tam cham khong gap tia, ke ca phim an cham; VA toi do roi (ke ca khi het khien: San da tru khien san) con loi. Ban goc tra True ngay khi khien du toi luc cham: bo (soi2 #20)"""
        san, now = self.san, self.now; troi = v * TRE; a, b = (max(0.0, 0.75 * z - troi) for z in self.tsp["cham"]["cham_px"]); qx = min(max(x, px - a), px + a); qy = min(max(y, py - b), py + b)
        L = [(x, y), (qx, y), (qx, qy)] if abs(qx - x) >= abs(qy - y) else [(x, y), (x, qy), (qx, qy)]; t = now
        for t0 in (now, now + TRE):
            ok, t, _ = san.doan(L, t0)
            if not ok: return False
        return NoiRay.tim_het(self._mang(san, qx, qy, t), qx, qy, None)[0] == CO

    def vung_mon(self, mon, x, y, h):
        """khoa mon: Bong dieu khien mo duoc tu tren vach khi bom chac roi dung o; Dinh khien mo khi lech <= 18 px, viec "dinh" cua bo lai cu dua than ve giua o truoc khi dat"""
        if not self.rs.bat or not self._ray_khoa("mon"): return False
        if mon == "pin": i = o_cua(x, y); return max(abs(x - tam_px(i)[0]), abs(y - tam_px(i)[1])) <= 18
        return self._tren_vach(x, y) and self.cua.bom_chac(x, y, h)

    def _huong_nhe(self, q): m = self.ban.minh; return self._ray_phim(q.dich, m.x, m.y, self.cua.giu) if self._ray_lai() else q.huong

    def _nhip_tha(self, ban, tam, s, sks, giu):
        cu = (self.tt.minh or {}).get("toc")
        if self.rs.bat and ban.minh is not None and cu is not None and ban.minh.toc != cu: return None      # toc vua doi: quang troi, gio toi deu khac, tinh du ngay
        q = super()._nhip_tha(ban, tam, s, sks, giu); p = self.rs.phim
        return q._replace(huong=p.h) if q is not None and p is not None and self._ray_lai() else q      # NaoPro tra lai huong cua nhip truoc; phim vua duyet la phim ray

    # ---- duyet phim
    def _ray_quet(self, san, M, x, y, giu, h):
        """hai thuoc: quet phim cua NaoPro (nha phim cu o moi moc, toc cao nhat) va vet that co keo / truot; may cach o truoc mat < 60 px (kip toi trong ~0,15 s ke ca tre vi tri) thi thu ca luc no vua tha bom o do"""
        if self.dnc and self.dno and not duong_nc.quet_phim(san, self.dnc, self.cua.nl, self.dno, x, y, san.v, giu, h, san.now, max(self.dt_mau, self.dnc["nhip_dai"]))[0]: return "quet"
        if NoiRay.vet(M, x, y, giu, h) >= ray.NGUONG: return "vet"
        for g in {h, giu} - {None}:                                          # o truoc mat theo phim moi va theo phim cu con an
            c, r = int(x // 40) + ray.VEC[g][0], int(y // 40) + ray.VEC[g][1]; j = r * ray.COT + c
            if 0 <= c < ray.COT and 0 <= r < ray.HANG and M.vat[j] == 0 and any(max(abs(n.x2 - c * 40 - 20), abs(n.y2 - r * 40 - 20)) < 60 for n in self.ban.may if n.song and not n.guc and not n.nhot) and NoiRay.vet(M, x, y, giu, h, j) >= ray.NGUONG: return "bit"
        return ""

    def _ray_duyet(self, x, y, h, san):
        """cua di khi ray lai: moi phim, ke ca phim du phong, qua cung mot cua -> (duoc, ly do)"""
        k = ("duyet", id(san), x, y, h); r = self.rs.nho.get(k)
        if r is not None: return r
        giu = self.cua.giu; M = self._mang(san, x, y); p = self.rs.phim; vi = self._ray_quet(san, M, x, y, giu, h)
        if vi: r = (False, "ray_" + vi)
        elif p is not None and p.san is san and p.h == h and p.k[1:3] == (x, y) and p.tt in (CO, KHONG_TOI): r = (True, "")      # phim cua tuyen dang song
        else:                                                                # phim khac: tu cho se toi phai con tuyen thoat
            x1, y1 = M.vet_di(x, y, h, M.v * GIU_PHIM)[-1] if h is not None else (x, y); tt = NoiRay.tim_het(self._mang(san, x1, y1, san.now + GIU_PHIM), x1, y1, h)[0]
            r = (True, "") if tt == CO else (False, "ray_het_loi" if tt == HET else "ray_do")
        self.rs.nho[k] = r; return r

    def _dat(self, x, y, h, *a):
        if self.rs.bat and self.rs.duyet.get(h) is False: return self.so_thung(o_cua(x, y))[0], False, "phim_bi_bac"      # nao/viec.py goi _dat voi phim VUA BI BAC (moi phim deu hong ma cho dung sach) roi ghi da_bam_space: bom cho ao
        if self._ray_lai(): self.cua.tren_duong = self._tren_vach(x, y)      # farm tai o dich khong qua _huong (nao/viec.py:203)
        return super()._dat(x, y, h, *a)

    def _chen_duoc(self, *a): return self.cua._hoi_ray(super()._chen_duoc, None, *a) if self.cua._bat_cua() else super()._chen_duoc(*a)

    def _ray_thoat(self, san, x, y, giu, bat_buoc=False):
        """tren san THU con tuyen ray toi mot O SACH (khong con dot tia nao) khong -> (trang thai, (tuyen, du) | None). bat_buoc: khong tinh vao tran"""
        rs = self.rs; k = ("thoat", id(san), x, y, san.now); r = rs.nho.get(k)
        if r is not None: return r[1]
        if not bat_buoc:
            if rs.hoi >= TRAN_HOI: return DO, None
            rs.hoi += 1
        M = self._mang(san, x, y); D = {n for i in range(ray.NO) if san.di[i] and san.sach_tu[i] < san.now for n in ray._DAY[i] if n < ray._G and M.co(n) == 1}; tt, t = NoiRay.tim_het(M, x, y, giu, D) if D else (HET, None)
        r = tt, (t, NoiRay.du(M, t, x, y)) if t is not None else None; rs.nho[k] = (san, r); return r

    def _khong_di_bua(self, ban, q):
        """moi phim bi bac ma cho dung sach: phim nao qua cua thi di, khong thi phim it hai nhat. Khong tra lai phim da bi bac kem Space"""
        if not self._ray_lai(): return super()._khong_di_bua(ban, q)
        if not q.bac.startswith("di:") or q.viec in ("ngoai", "nhot", "cuu_nguy", "nhay") or ban.minh is None: return q
        x, y = ban.minh.x, ban.minh.y; san = self.san; giu = self.cua.giu; p = self.rs.phim
        for h in dict.fromkeys([q.huong, *([p.h] if p else []), None, giu, 0, 1, 2, 3]):
            if self._ray_duyet(x, y, h, san)[0]: return q if h == q.huong else q._replace(huong=h, space=False)
        M = self._mang(san, x, y); h = min(dict.fromkeys([None, giu, 0, 1, 2, 3]), key=lambda h: NoiRay.vet(M, x, y, giu, h))
        if self.now - self.rs.t_ep > 0.5: self.sk("ray_ep", gio=round(ban.mau.gio, 2), o=o_cua(x, y), huong=h, bac=q.bac, px2=round(NoiRay.vet(M, x, y, giu, h)))
        self.rs.t_ep = self.now; return q._replace(huong=h, space=False, bac="ray_ep:" + q.bac)

    # ---- het loi theo o: hoi ray truoc
    def _them_tru(self, san, kq, x, y, cho=None): return self._them_ray(san, kq, x, y, cho) if self.rs.bat else super()._them_tru(san, kq, x, y, cho)

    def _them_ray(self, san, kq, x, y, cho=None):
        """duong theo O cua SAN CHINH het sach loi (ca luot cho trong vung) ma ray con: them chuoi o cua tuyen ray vao kq. Khoa = o * 16 + SO KHE cua San.khoang luc toi (nao/viec.py:122-124, nao_pro.py:698-704 doc so khe lay han no; soi3 #57)"""
        m = self.ban.minh if self.ban else None
        if kq.sach or cho is None or m is None or san is not self.cua.san or abs(san.now - self.now) > 1e-9 or abs(m.x - x) > 0.01 or abs(m.y - y) > 0.01: return
        M = self._mang(san, x, y); D = {n for n in range(ray.NO, ray._G) if san.sach_tu[ray.XEP[n]] < san.now and M.co(n) == 1}; t = NoiRay.tim_het(M, x, y, self.cua.giu, D)[1] if D else None
        t = t or NoiRay.tim_het(M, x, y, self.cua.giu)[1]                    # khong toi duoc o sach: nut dung duoc canh o chay (chi de song, cua dat van tu xet)
        if t is None: return
        def khoa(i, g):
            for k, (a, b) in enumerate(san.khoang[i]):
                if g <= b: return i * 16 + k                                 # truoc dot k, hoac dang trong dot k (than tren vach van song): han da qua, nguoi doc tu loai
            return i * 16 + len(san.khoang[i])
        L = [(kq.i0, san.now)]
        for i, g in NoiRay.cac_o(t):
            if i != L[-1][0]: L.append((i, max(g, L[-1][1])))
        K = []
        for i, g in L:
            k = khoa(i, g)
            if any(z[0] == k for z in K): K = K[:next(n for n, z in enumerate(K) if z[0] == k) + 1]; continue      # quay lai o cu: cat vong, chuoi cha khong duoc lap
            K.append((k, g))
        _ghep(kq, K, NoiRay.du(M, t, x, y), san.now)

    def _cuu_nguy(self, x, y, giu, suat, v, vi=""):
        """ray truoc: con tuyen song tren san GAP thi di; DO thi giu loi dang co. Chi khi ray tra HET moi toi da bong / nhay / khien / diem it tia nhu cu"""
        rs = self.rs
        if not rs.bat or vi == "het_loi_nem": return super()._cuu_nguy(x, y, giu, suat, v, vi)
        san = self.cua.san_gap; M = self._mang(san, x, y); tt, h, t = rs.noi.phim(M, x, y, giu, None); i0 = o_cua(x, y); rs.da_lai = True
        if tt != HET:
            ds = [h] if tt == CO else []
            U = list(dict.fromkeys([*ds, giu, None, 0, 1, 2, 3])); qua = [u for u in U if not self._ray_quet(san, M, x, y, giu, u)]
            if not qua:                                                      # ray con loi ma thuoc quet (bao chu nhat, rong hon vet that) bac het: tin vet that, chua phai het loi. TAM: khi cua va ray dung chung mot thuoc thi so lan nay phai ve 0
                qua = [u for u in U if NoiRay.vet(M, x, y, giu, u) < ray.NGUONG]
                if qua: self.sk("ray_qua_cua", gio=round(self.ban.mau.gio, 2), o=i0, tt=tt, phim=qua)
            for u in qua:
                if u != h or tt != CO:
                    x1, y1 = M.vet_di(x, y, u, M.v * GIU_PHIM)[-1] if u is not None else (x, y); k = NoiRay.tim_het(self._mang(san, x1, y1, san.now + GIU_PHIM), x1, y1, u)[0]
                    if k == HET or k == DO and tt == CO: continue
                o = NoiRay.cac_o(t)[-1][0] if t is not None else i0
                if self.now - rs.t_cuu > 0.5: self.sk("ray_gap", gio=round(self.ban.mau.gio, 2), tt=tt, o=i0, toi=o, huong=u)
                rs.t_cuu = self.now; self.dang = ("cho", o); return QuyetDinh(u, False, "cho", o, (i0, o) if o != i0 else (i0,), (o,), 1, 0.0, False, suat, 0, "ray: lối sống trên sân gấp" if tt == CO else "ray: chưa tìm xong, giữ lối đang có", "ray_gap" + (":" + vi if vi else ""))
        rs.cuu = (h, t) if t is not None and t.cuu else None; rs.tt_gap = tt; return super()._cuu_nguy(x, y, giu, suat, v, vi)

    def _cuu_diem(self, x, y, giu, suat, v, vi=""):
        rs = self.rs
        if rs.bat and rs.cuu is not None:                                    # het loi that: tuyen cuu cua ray (it giay trong tia nhat)
            h, t = rs.cuu; i0 = o_cua(x, y); o = NoiRay.cac_o(t)[-1][0]; return QuyetDinh(h, False, "cuu_nguy", o, (i0, o), (o,), 2, 0.0, False, suat, 0, "HẾT ĐƯỜNG: tuyến cứu theo ray", "het_duong" + (":" + vi if vi else ""))
        if rs.bat: self.sk("cuu_cu", gio=round(self.ban.mau.gio, 2), o=o_cua(x, y), vi=vi, ray=rs.tt_gap); rs.da_lai = False      # luoi cuoi: moi lan dung DEM LA LOI
        return super()._cuu_diem(x, y, giu, suat, v, vi)
