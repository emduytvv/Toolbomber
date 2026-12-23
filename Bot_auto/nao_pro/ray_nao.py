"""NOI RAY VAO NAO (tai_lieu/thiet_ke/ke_hoach_noi_ray.md; luat: di_theo_ray.md B7). Chi duoc nap khi nua_o.ray.bat (chon_nao.tao_nao).

  NoiRay   lop noi mong giua nao va ray.py / lai_ray.py
  CuaRay   = CuaPro + duyet phim bang ray + khong ha tre mang khi ray con loi
  NaoRay   = NaoPro + cho cam A (LAI). Chon viec, cham diem, ban do kq theo o: giu nguyen cua NaoPro
Khoa con (nua_o.ray): viec = viec giao ray lai (cho mua don nhat farm; rong thi moi thu y het NaoPro) · cua = cua dat biet loi ray (SanRayThu) · mon = mo Bong dieu khien / Dinh khien tu tren vach · noi = buoc 4-5, chua lam.
Log: ray_bat (dau tran) ray_chu ray_ep ray_gap ray_qua_cua ray_het_loi cuu_cu.
Khong import time o day: ban canh / dien tap thay dong ho cua nao_pro va vong_noi, tep nay tu goi dong ho thi chay sai gio."""
import copy, hashlib, os
from types import SimpleNamespace
import lai_ray, ray
from cua_pro import CuaPro
from duong import San, o_cua, phu_nho, tam_px
from nao_pro import NaoPro
from viec import QuyetDinh

CO, KHONG_TOI, HET, DO = "co", "khong_toi", "het", "do"      # TheoRay.tt, bon cau tra loi cua ray (di_theo_ray.md B3): DO = chua ket luan, KHONG BAO GIO coi nhu HET
TRE = 0.0285                                                 # s: p95 phim cu con an (duong_nc tre_p95)
TROI_DAT = (TRE - 0.012) / TRE                               # cua dat da day than di truoc du_doan = 12 ms: phim cu con an not phan nay (soi3 #58); hoi truoc cho gio tuong lai thi 0
NGOAI_RAY = ("ngoai", "nhot", "nhay", "da", "dinh")
TRAN_HOI, DU_DU = 2, 0.2                                     # so lan hoi loi ray cho SAN THU moi nhip (dem luot, khong do gio); duong theo o da du ngan nay giay thi khoi hoi
DU_BANG, YEN = 0.1, 0.6                                      # s: dang dung cho con yen YEN giay thi khong theo tuyen bang qua vung sap no ma du < DU_BANG (cung muc vong.du_bang / yen_bang)
NHUONG = 0.06                                                # s: ray HET loi ma duong theo o con: bo lai cu giu phim chung nay roi hoi lai ray
BIT = os.environ.get("RAY_BIT", "gan")                       # thu "o truoc mat vua bi bom bit": gan = khi co may toi kip | luon = moi luc (nhu NaoPro)
def _doc(t):
    with open(os.path.join(os.path.dirname(os.path.abspath(ray.__file__)), t), "rb") as f: return f.read()
MA_RAY = hashlib.sha1(_doc("ray.py") + _doc("lai_ray.py")).hexdigest()[:8]      # ban ray dang chay, ghi vao ban ghi tran


def bat_khoa(doc_tsp):
    """boc doc_tsp: khoa tong bat (cho kiem_pro --ray va so_tat --bat-moi)"""
    def doc():
        t = copy.deepcopy(doc_tsp()); t["nua_o"].setdefault("ray", {})["bat"] = True; return t
    return doc


class NoiRay:
    """goi API R1-R8 cua ray.py (9d1adb8)"""
    def __init__(self): self.theo = ray.TheoRay(); self.lai = lai_ray.LaiRay()      # vong choi khong hen gio bam duoc: co_hen = False

    def bo(self):
        """quen tuyen, nhip sau nhan lai tu cho than that"""
        self.theo.bo(); self.lai.xoa()

    def phim(self, m, x, y, giu, dich, tru=()):
        """phim nhip nay de toi o `dich` (None = chi can cho sach), khong dung cac phim `tru` vua bi cua bac -> (trang thai, phim, tuyen). Goi lai cung nhip duoc"""
        t = self.theo.nhip(m, x, y, giu, dich, tru=tru); return self.theo.tt, self.lai.nhip(t, x, y, giu, m.now, m.v), t

    def dang_cat(self): return self.theo.dang_cat()

    t_can = -9.0
    def can_dat(self, x, y, h, now):
        """TAM, doi so do bom roi khi chay doc sat ranh: o o can tha ma than lech qua 18 px thi P cach ranh cot < 2 px, bom_chac bac mai -> nhich mot nhip ve phia giua o, doi 36 ms thay vi tri moi"""
        ex = x - 40 * int(x // 40) - 20
        if h not in (2, 3) or not 18.0 < abs(ex) or now - self.t_can < 0.036: return h
        self.t_can = now; return 1 if ex > 0 else 0


def _tt(t): return CO if t else DO if t is ray.DO else HET


class SanRayThu(San):
    """SAN THU cua cua dat: tim() biet them loi thoat tren RAY toi mot O SACH (nhu SanDiem cua CuaPro). Khoa nut o * 16 + 13: chi san thu, khong ai doc so khe o day. Ban sao cua san_them (may tha them 1 qua) giu lop nay nen loi duoc xet lai tren san co qua do"""
    cua = None; rh = None
    def tim(self, x, y, cho=None, cam=(), qua=False):
        kq = San.tim(self, x, y, cho, cam, qua)
        if qua or cam or self.cua is None or kq.sach and max(kq.du(j) for j in kq.sach) >= DU_DU: return kq
        r = self.cua.nao._ray_thoat(self, x, y, self.rh)[1]
        if r is not None:
            t, du = r; L = [(kq.i0, self.now)]
            for i, g, _ in t.o(x, y, self.now):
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
            if any(n._mang(z(), m.x, m.y).thoat(m.x, m.y, self.giu) is not None for z in (lambda: s2, lambda: self._san(self.bt, self.lich, True))): self.tre_bo = False; self.san = san = s2; self._gap = None      # san thuong du tre -> san gap du tre -> moi ha tre; DO khong phai het loi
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
        self.rs = SimpleNamespace(bat=False, noi=NoiRay(), phim=None, duyet={}, nho={}, chu="cu", cuu=None, da_lai=False, t_ep=-9.0, t_cuu=-9.0, t_hl=-9.0, tt_gap="", hoi=0, nhat=None, hut={}, da_ghi=False, mong={}, nhuong=-9.0, t_nh=-9.0)

    def _ray_khoa(self, k): return (self.tsp["nua_o"].get("ray") or {}).get(k)
    def _ray_viec(self): return self._ray_khoa("viec") or ()
    def _ray_lai(self):
        """nhip nay ray co giu phim khong: ray da bat, viec dang lam nam trong nua_o.ray.viec, khong do dang tha lech"""
        return self.rs.bat and self.now >= self.rs.nhuong and self.dang[0] in self._ray_viec() and self.lech is None and not (self.dang[0] == "nhat" and self.dang[1] in self.rs.hut)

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

    def _mang(self, san, x, y, now=None, troi=1.0):
        """troi: phan tre phim phai tinh cho cu bam dau, 1 = bam that ngay bay gio, 0 = cau hoi gia su (now o tuong lai)"""
        now = san.now if now is None else now; k = (id(san), x, y, now, troi); m = self.rs.nho.get(k)      # san.now doi trong luc hoi truoc (duyet_tai): phai nam trong khoa
        if m is None or m[0] is not san:
            lan = []                                                         # bom dang lan: moi o tu cho no toi o se dung deu bi chan
            for id_, d in self.cua.lan.items():
                b = self.cua.ban.bong.get(id_)
                if b is None: continue
                a = b.r * ray.COT + b.c; g = (d > a) - (d < a); g *= 1 if a // ray.COT == d // ray.COT else ray.COT; lan += [*range(a, d, g), d] if g else [a]
            cu, san.now = san.now, now
            try: m = self.rs.nho[k] = (san, ray.Mang.tu_san(san, {c[0] for c in self.cua.cho}, x, y, troi=troi, lan=lan, toc=san.v / 0.957))      # San tinh bang 0,96 toc danh nghia; do duoc 333,8 px/s o toc 10
            finally: san.now = cu
        return m[1]

    # ---- A. LAI
    @staticmethod
    def _tren_vach(x, y):
        ex, ey = x - 40 * int(x // 40) - 20, y - 40 * int(y // 40) - 20; return abs(abs(ex) - 17) <= 2.5 or abs(ey - 8.5) <= 2.3

    def _ray_phim(self, dich, x, y, giu):
        """hoi bo lai ray mot lan cho moi (cho dung, dich, phim dang giu) cua nhip; phim vua bi cua bac thi xin phim khac (tru)"""
        dich = dich if dich is not None and dich >= 0 else None; k = (self.now, x, y, dich, giu, id(self.san)); p = self.rs.phim; dat = self.dang[0] in ("mua", "don", "farm") and dich == o_cua(x, y)
        tru = p.tru | {p.h} if p is not None and p.k == k and self.rs.duyet.get(p.h) is False and len(p.tru) < 3 else frozenset()
        if p is None or p.k != k or tru:
            M = self._mang(self.san, x, y); tt, h, t = self.rs.noi.phim(M, x, y, giu, dich, tru)
            if tru and tt == HET: self.rs.noi.bo(); self.rs.da_lai = True; return p.h      # HET chi vi tru: khong phai het loi that (soi code ray 2, N2), giu cau tra loi dau; vong du phong cua viec.py thu phim khac
            h = self.rs.noi.can_dat(x, y, h, self.now) if dat and tt == CO and not tru else h; p = self.rs.phim = SimpleNamespace(k=k, tru=tru, tt=tt, h=h, t=t, san=self.san)
            if not tru and tt in (CO, KHONG_TOI) and dich is not None and self._bang_mong_ray(M, t, x, y, giu):
                self.rs.mong[dich] = self.now + 0.2; self.sk("ray_mong", gio=round(self.ban.mau.gio, 2), o=o_cua(x, y), dich=dich, viec=self.dang[0], du=round(t.du_kiem, 3)); tt, h, t = self.rs.noi.phim(M, x, y, giu, None); p.tt, p.h, p.t = tt, h, t
        self.rs.da_lai = True; self.cua.tren_duong = self._tren_vach(x, y); self._dnc_dc = False; return p.h

    def _bang_mong_ray(self, M, t, x, y, giu):
        """dang dung cho YEN (>= YEN giay) ma tuyen toi dich phai bang qua vung sap no voi du < DU_BANG giay: khong di. Nao cham viec theo duong O (ngan hon, du nhieu hon), ray di vong len vach nen du that mong hon (060434 giay 90,5: o noi du 0,31, toi noi con 0,04 roi bi). Chi tinh khi tuyen vua doi"""
        if t is None or not M.lua or hasattr(t, "du_kiem"): return False
        t.du_kiem = 9.0
        if not M.vung_yen([(x, y), (x, y)], 1, M.now, M.now + YEN, (0.3, 0.3)): return False
        t.du_kiem = M.du(t, x, y, giu); return t.du_kiem < DU_BANG

    def _chon(self, kq, suat, giu, sach):
        """dich vua bi bo vi bang qua qua mong (_bang_mong_ray) thi 0,2 s khong nhan lai: dung cho sach dang dung"""
        tot = super()._chon(kq, suat, giu, sach); rs = self.rs
        if rs.mong: rs.mong = {i: t for i, t in rs.mong.items() if t > self.now}
        if rs.bat and sach and tot and tot[2] in rs.mong and tot[1] in self._ray_viec() and kq.i0 in kq.sach: self.dang = ("cho", kq.i0); self.doi_ben = False; return (tot[0], "cho", kq.i0, "ray: chỗ kia băng qua quá mỏng", None)
        return tot

    def _huong(self, duong, i0, x, y, v, giu):
        if self.rs.bat and self.dang[0] == "nhat": self._xem_nhat(x, y)
        if self._ray_lai():
            h = self._ray_phim(self.dang[1], x, y, giu); rs = self.rs
            if rs.phim.tt != HET or self.kq is None or not self.kq.sach or max(self.kq.du(j) for j in self.kq.sach) <= 0.0: return h
            rs.nhuong = self.now + NHUONG; rs.phim = None; rs.da_lai = False; rs.nho = {k: z for k, z in rs.nho.items() if k[0] != "duyet"}      # ray HET loi ma duong theo O con loi: song truoc, bo lai cu + cua cu giu phim. Roi vach o day dem la loi (ray_nhuong)
            if self.now - rs.t_nh > 0.3: self.sk("ray_nhuong", gio=round(self.ban.mau.gio, 2), o=i0, viec=self.dang[0], dich=self.dang[1], px=(round(x - tam_px(i0)[0], 1), round(y - tam_px(i0)[1], 1)))
            rs.t_nh = self.now
        return super()._huong(duong, i0, x, y, v, giu)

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
        return bool(self._mang(san, qx, qy, t, 0.0).thoat(qx, qy, None))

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
    def thung_sap_vo(self, giay=0.5):
        """{o thung: gio som nhat no vo} trong `giay` toi, tu lich no cua nao (cho Mang.tu_san khi ray nhan danh sach vat sap mat; soi code ray 2, N3)"""
        ra = {}; lich = self.cua.lich.du_bao; o = {b.id: b.r * ray.COT + b.c for b in self.cua.bt.bong.values() if not b.mat}
        for id_, d in lich.items():
            if id_ in o and d[0] <= self.now + giay:
                for q in phu_nho(self.ban.luoi, o[id_], min(self.cua.tam.tam_ne(id_)[0], 14) if id_ > -10 else self.suc)[1]: ra[q] = min(ra.get(q, 1e18), d[0])
        return ra

    def _may_kip(self, c, r):
        """co may nao toi kip o (c, r) trong 0,3 s khong (toc may x 0,3 + 40 px toi tam o), hoac bom dang lan / bay toi do"""
        x, y = c * 40 + 20, r * 40 + 20; o = r * ray.COT + c
        return any(abs(e["x"] - x) + abs(e["y"] - y) <= e["v"] * 0.3 + 40 for e in self.td.dich) or o in self.cua.lan.values() or any(b.bay and max(abs(b.c - c), abs(b.r - r)) <= 1 for b in self.ban.bong.values() if not b.mat)

    def _ray_quet(self, san, M, x, y, giu, h):
        """MOT THUOC chung voi ray (Mang.vet_chong: tre phim, keo, truot, vat sap no mat); roi thu lai voi o truoc mat vua bi bom moi bit -> "" | ly do"""
        if not M.lua: return ""
        if M.vet_chong(x, y, giu, h) >= ray.NGUONG: return "vet"
        for g in {h, giu} - {None}:                                          # o truoc mat theo phim moi va theo phim cu con an
            c, r = int(x // 40) + ray.VEC[g][0], int(y // 40) + ray.VEC[g][1]
            if 0 <= c < ray.COT and 0 <= r < ray.HANG and M.vat[r * ray.COT + c] == 0 and (BIT == "luon" or self._may_kip(c, r)) and M.vet_chong(x, y, giu, h, bit=r * ray.COT + c) >= ray.NGUONG: return "bit"
        return ""

    def _ray_duyet(self, x, y, h, san):
        """cua di khi ray lai: moi phim, ke ca phim du phong, qua cung mot cua -> (duoc, ly do)"""
        k = ("duyet", id(san), x, y, h); r = self.rs.nho.get(k)
        if r is not None: return r
        giu = self.cua.giu; M = self._mang(san, x, y); p = self.rs.phim; vi = self._ray_quet(san, M, x, y, giu, h)
        if vi: r = (False, "ray_" + vi)
        elif p is not None and p.san is san and p.h == h and p.k[1:3] == (x, y) and p.tt != HET: r = (True, "")      # phim cua tuyen dang song; DO: tuyen de song qua nhip nay, da qua vet that
        else: z = M.phim_song(x, y, giu, h); r = (True, "") if z else (False, "ray_do" if z is ray.DO else "ray_het_loi")      # phim khac: sau nhip nay phai con tuyen thoat
        self.rs.nho[k] = r; return r

    def _dat(self, x, y, h, *a):
        if self.rs.bat and self.rs.duyet.get(h) is False: return self.so_thung(o_cua(x, y))[0], False, "phim_bi_bac"      # nao/viec.py goi _dat voi phim VUA BI BAC (moi phim deu hong ma cho dung sach) roi ghi da_bam_space: bom cho ao
        if self._ray_lai(): self.cua.tren_duong = self._tren_vach(x, y)      # farm tai o dich khong qua _huong (nao/viec.py:203)
        return super()._dat(x, y, h, *a)

    def _chen_duoc(self, *a): return self.cua._hoi_ray(super()._chen_duoc, None, *a) if self.cua._bat_cua() else super()._chen_duoc(*a)

    def _ray_thoat(self, san, x, y, giu, bat_buoc=False):
        """tren san THU con tuyen ray toi mot O SACH (khong con dot tia nao) khong -> (trang thai, (tuyen, du) | None). bat_buoc: khong tinh vao tran"""
        rs = self.rs; troi = 0.0 if san.now > self.now + 1e-6 else TROI_DAT; k = ("thoat", id(san), x, y, san.now); r = rs.nho.get(k)
        if r is not None: return r[1]
        if not bat_buoc:
            if rs.hoi >= TRAN_HOI: return DO, None
            rs.hoi += 1
        t = self._mang(san, x, y, troi=troi).thoat(x, y, giu, {i for i in range(ray.NO) if san.di[i] and i not in san.bong and san.sach_tu[i] < san.now}); r = _tt(t), (t, t.du) if t else None; rs.nho[k] = (san, r); return r

    def _khong_di_bua(self, ban, q):
        """moi phim bi bac ma cho dung sach: phim nao qua cua thi di, khong thi phim it hai nhat. Khong tra lai phim da bi bac kem Space"""
        if not self._ray_lai(): return super()._khong_di_bua(ban, q)
        if not q.bac.startswith("di:") or q.viec in ("ngoai", "nhot", "cuu_nguy", "nhay") or ban.minh is None: return q
        x, y = ban.minh.x, ban.minh.y; san = self.san; giu = self.cua.giu; p = self.rs.phim
        for h in dict.fromkeys([q.huong, *([p.h] if p else []), None, giu, 0, 1, 2, 3]):
            if self._ray_duyet(x, y, h, san)[0]: return q if h == q.huong else q._replace(huong=h, space=False)
        M = self._mang(san, x, y); h = min(dict.fromkeys([None, giu, 0, 1, 2, 3]), key=lambda h: M.vet_chong(x, y, giu, h))
        if self.now - self.rs.t_ep > 0.5: self.sk("ray_ep", gio=round(ban.mau.gio, 2), o=o_cua(x, y), huong=h, bac=q.bac, px2=round(M.vet_chong(x, y, giu, h)))
        self.rs.t_ep = self.now; return q._replace(huong=h, space=False, bac="ray_ep:" + q.bac)

    # ---- het loi theo o: hoi ray truoc
    def _them_tru(self, san, kq, x, y, cho=None): return self._them_ray(san, kq, x, y, cho) if self.rs.bat else super()._them_tru(san, kq, x, y, cho)

    def _them_ray(self, san, kq, x, y, cho=None):
        """duong theo O cua SAN CHINH het sach loi (ca luot cho trong vung) ma ray con: them chuoi o cua tuyen ray vao kq. Khoa = o * 16 + SO KHE cua San.khoang luc toi (nao/viec.py:122-124, nao_pro.py:698-704 doc so khe lay han no; soi3 #57)"""
        m = self.ban.minh if self.ban else None
        if kq.sach or cho is None or m is None or san is not self.cua.san or abs(san.now - self.now) > 1e-9 or abs(m.x - x) > 0.01 or abs(m.y - y) > 0.01: return
        M = self._mang(san, x, y); giu = self.cua.giu; t = M.thoat(x, y, giu, {i for i in range(ray.NO) if san.di[i] and san.sach_tu[i] < san.now}) or M.thoat(x, y, giu)      # khong toi duoc o sach: nut dung duoc canh o chay (chi de song, cua dat van tu xet)
        if not t: return
        def khoa(i, g):
            for k, (a, b) in enumerate(san.khoang[i]):
                if g <= b: return i * 16 + k                                 # truoc dot k, hoac dang trong dot k (than tren vach van song): han da qua, nguoi doc tu loai
            return i * 16 + len(san.khoang[i])
        L = [(kq.i0, san.now)]
        for i, g, _ in t.o(x, y, san.now):
            if i != L[-1][0]: L.append((i, max(g, L[-1][1])))
        K = []
        for i, g in L:
            k = khoa(i, g)
            if any(z[0] == k for z in K): K = K[:next(n for n, z in enumerate(K) if z[0] == k) + 1]; continue      # quay lai o cu: cat vong, chuoi cha khong duoc lap
            K.append((k, g))
        _ghep(kq, K, t.du, san.now)

    def _cuu_nguy(self, x, y, giu, suat, v, vi=""):
        """ray truoc: con tuyen song tren san GAP thi di; DO thi giu loi dang co. Chi khi ray tra HET moi toi da bong / nhay / khien / diem it tia nhu cu"""
        rs = self.rs
        if not rs.bat or vi == "het_loi_nem": return super()._cuu_nguy(x, y, giu, suat, v, vi)
        san = self.cua.san_gap; M = self._mang(san, x, y); i0 = o_cua(x, y); rs.da_lai = True; tru = set(); dau = None
        while True:                                                          # phim nao bi cua bac thi xin ray phim khac, toi da 3 lan
            tt, h, t = rs.noi.phim(M, x, y, giu, None, tru); dau = dau or (tt, h, t)
            if tt == HET:
                if tru: rs.noi.bo()                                          # HET chi vi tru (N2): khong mang sang nhip sau
                break
            vi_ = self._ray_quet(san, M, x, y, giu, h)
            if vi_ == "bit" and len(tru) >= 2: vi_ = ""; self.sk("ray_qua_cua", gio=round(self.ban.mau.gio, 2), o=i0, tt=tt, phim=h)      # phim nao cung hong NEU may tha dung o truoc mat: chuyen chua xay ra, khong phai het loi
            if not vi_:
                o = int((t.d[-1].y + 4) // 40) * ray.COT + int(t.d[-1].x // 40) if t is not None else i0
                if self.now - rs.t_cuu > 0.5: self.sk("ray_gap", gio=round(self.ban.mau.gio, 2), tt=tt, o=i0, toi=o, huong=h, tru=len(tru))
                rs.t_cuu = self.now; self.dang = ("cho", o); return QuyetDinh(h, False, "cho", o, (i0, o) if o != i0 else (i0,), (o,), 1, 0.0, False, suat, 0, "ray: lối sống trên sân gấp" if tt != DO else "ray: chưa tìm xong, giữ lối đang có", "ray_gap" + (":" + vi if vi else ""))
            if h in tru or len(tru) >= 3: break
            tru.add(h)
        tt, h, t = dau
        rs.cuu = (h, t) if t is not None and t.cuu else None; rs.tt_gap = tt; return super()._cuu_nguy(x, y, giu, suat, v, vi)

    def _cuu_diem(self, x, y, giu, suat, v, vi=""):
        rs = self.rs
        if rs.bat and rs.cuu is not None:                                    # het loi that: tuyen cuu cua ray (it giay trong tia nhat)
            h, t = rs.cuu; i0 = o_cua(x, y); o = int((t.d[-1].y + 4) // 40) * ray.COT + int(t.d[-1].x // 40); return QuyetDinh(h, False, "cuu_nguy", o, (i0, o), (o,), 2, 0.0, False, suat, 0, "HẾT ĐƯỜNG: tuyến cứu theo ray", "het_duong" + (":" + vi if vi else ""))
        if rs.bat: self.sk("cuu_cu", gio=round(self.ban.mau.gio, 2), o=o_cua(x, y), vi=vi, ray=rs.tt_gap); rs.da_lai = False      # luoi cuoi: moi lan dung DEM LA LOI
        return super()._cuu_diem(x, y, giu, suat, v, vi)
