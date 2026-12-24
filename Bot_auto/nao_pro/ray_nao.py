"""NOI RAY VAO NAO (tai_lieu/thiet_ke/ke_hoach_noi_ray.md; luat: di_theo_ray.md B7). Chi duoc nap khi nua_o.ray.bat (chon_nao.tao_nao).

  NoiRay   lop noi mong giua nao va ray.py / lai_ray.py
  CuaRay   = CuaPro + duyet phim bang ray + khong ha tre mang khi ray con loi
  NaoRay   = NaoPro + cho cam A (LAI). Chon viec, cham diem, ban do kq theo o: giu nguyen cua NaoPro
Khoa con (nua_o.ray): viec = viec giao ray lai (cho mua don nhat farm; rong thi moi thu y het NaoPro) · cua = cua dat biet loi ray (SanRayThu) · mon = mo Bong dieu khien / Dinh khien tu tren vach · noi = buoc 4-5 (dang tat) · xa = viec van do bo lai cu lam nhung ray di doan duong con cach dich > 60 px.
Log: ray_san_that (moi phim khac cham tia that: giu phim cua ray du co the bi bom bit) ray_quay ray_lan ray_loi_bom (ray tra phim dam vao loi 25 px cua bom: loi mang duong) ray_bat (dau tran) ray_chu ray_ep ray_gap ray_qua_cua ray_het_loi cuu_cu.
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
HOI_TAI, NUT_TAI = int(os.environ.get("RAY_HOI_TAI", "2")), int(os.environ.get("RAY_NUT_TAI", "120"))      # cau hoi truoc cho gio tuong lai: so lan moi nhip, tran nut moi lan
DU_TAI = 0.06                                                # nhu DU_DU, cho cau HOI TRUOC (duyet_tai, gio tuong lai): qua muc cua doi la du, khoi hoi ray (70 % so lan goi R4)
TRAN_HOI, DU_DU = 2, 0.2                                     # so lan hoi loi ray cho SAN THU moi nhip (dem luot, khong do gio); duong theo o da du ngan nay giay thi khoi hoi
DU_BOT = float(os.environ.get("RAY_DU_BOT", "0.06"))         # s: du cua tuyen RAY tru bot chung nay khi dua vao cua dat. Tuyen ray tinh sat gio that, duong theo O von da co san bot (tron o); so thang thi cua nhan ca loi mong (232433 giay 165,1)
DU_BANG = 0.1                                                # s: tuyen ray du duoi muc nay coi la mong (hoi them tuyen du hon; khong nhan tuyen lam moi)
BO = set(os.environ.get("RAY_BO", "").split(","))            # tat tung ban va de do rieng: nhuong rut dat vo lammoi nhich
THUONG = ("mua", "cho", "don")                                # viec di toi mot o khong gap: duoc giu dich / doi sang dich tuan
CAM, DOI_LAU = float(os.environ.get("RAY_CAM", "0.4")), float(os.environ.get("RAY_DOI_LAU", "0.03"))      # s: giu dich da nhan toi da; tuyen con bat doi tia qua muc nay la DOI DICH (nguoi dung chot 23/12: phai doi thi chon dich / viec khac)
THOAT = 0.3                                                  # s: o dang dung chay trong chung nay = dang chay thoat
HAI = os.environ.get("RAY_HAI", "1") == "1"                  # buoc 5 (day hai qua theo ray); 0 chi de do rieng buoc 4
def _doc(t):
    with open(os.path.join(os.path.dirname(os.path.abspath(ray.__file__)), t), "rb") as f: return f.read()
MA_RAY = hashlib.sha1(_doc("ray.py") + _doc("lai_ray.py") + _doc("ray_loi.c")).hexdigest()[:8]      # ban ray dang chay, ghi vao ban ghi tran


def bat_khoa(doc_tsp):
    """boc doc_tsp: khoa tong bat (cho kiem_pro --ray va so_tat --bat-moi)"""
    def doc():
        t = copy.deepcopy(doc_tsp()); t["nua_o"].setdefault("ray", {})["bat"] = True; return t
    return doc


class NoiRay:
    """goi API R1-R8 cua ray.py (9d1adb8)"""
    loi_kq = ""                                              # ket qua SAU thu lai: "doi" = co tuyen khac | "giu" = cam thi het loi, giu phim cu
    loi = -9.0                                               # gio gan nhat ray tra phim dam vao loi bom
    def __init__(self): self.theo = ray.TheoRay(); self.lai = lai_ray.LaiRay()      # vong choi khong hen gio bam duoc: co_hen = False

    def bo(self):
        """quen tuyen, nhip sau nhan lai tu cho than that"""
        self.theo.bo(); self.lai.xoa()

    def phim(self, m, x, y, giu, dich, tru=(), hen=None, dat=False, ngay=False):
        """phim nhip nay de toi o `dich` (None = chi can cho sach), khong dung cac phim `tru` vua bi cua bac -> (trang thai, phim, tuyen). hen = (tu, den): phai co mat o `dich` trong khoang do, toi som thi nhich trong o. dat: `dich` la o sap tha bom, vach doc ngam lech vao trong o. ngay: hen NOI ma dich vua doi thi theo dich moi ngay: giu quang toi giao diem ke cua tuyen cu lam tre ~75 ms (RAY-V4). Goi lai cung nhip duoc"""
        ng = ngay or "ngay" in BO; t = self.theo.nhip(m, x, y, giu, dich, hen=hen, tru=tru, dat=dat, ngay=ng); h = self.lai.nhip(t, x, y, giu, m.now, m.v)
        if h is not None and h in (cam := _de_bom(m, x, y)):                 # ray tu biet loi 25 px (048884e); con tra phim dam vao loi la LOI CUA MANG DUONG: xin tuyen khac mot lan, het thi giu cau tra loi cu (khong cam mu), ghi log ray_loi_bom
            self.loi = m.now; self.loi_kq = "doi"; t2 = self.theo.nhip(m, x, y, giu, dich, hen=hen, tru=frozenset(tru) | cam, dat=dat, ngay=ng)
            if self.theo.tt != HET: return self.theo.tt, self.lai.nhip(t2, x, y, giu, m.now, m.v), t2
            m.loi_mo = True; self.loi_kq = "giu"; self.theo.bo(); t = self.theo.nhip(m, x, y, giu, dich, hen=hen, tru=tru, dat=dat, ngay=ng); h = self.lai.nhip(t, x, y, giu, m.now, m.v)
        return self.theo.tt, h, t

    def dang_cat(self): return self.theo.dang_cat()


def _de_bom(M, x, y):
    """cac phim dam vao LOI 25 px cua bom dang duoc mien ma chi con duoi 4 px la dung im (Mang.dam_loi: luat cua ray, khong tu tinh lai o day). Con trong loi, sat canh loi (lech ngang >= 25) hoac con xa vach thi KHONG cam (soi 4 #62: cam tu 24,5 / 25,2 / 99 px lam mat loi thoat duy nhat). M.loi_mo: cam thi ray het loi -> khong cam gi"""
    if "loi25" in BO or getattr(M, "loi_mo", False): return frozenset()
    return frozenset(h for h in range(4) if M.dam_loi(x, y, h))


def _song(M, x, y, giu, h, tran=64):
    """Mang.phim_song khong dinh `tru` cua lan hoi TheoRay truoc (nhip(tru=) de lai tren cung Mang, lam ray bao HET / DO oan cho phim khac; soi 2 #38)"""
    if h is not None and h in _de_bom(M, x, y): return False
    cu, M.tru = M.tru, frozenset()
    try: return M.phim_song(x, y, giu, h, tran=tran)
    finally: M.tru = cu


def _tt(t): return CO if t else DO if t is ray.DO else HET


class SanRayThu(San):
    """SAN THU cua cua dat: tim() biet them loi thoat tren RAY toi mot O SACH (nhu SanDiem cua CuaPro). Khoa nut o * 16 + 13: chi san thu, khong ai doc so khe o day. Ban sao cua san_them (may tha them 1 qua) giu lop nay nen loi duoc xet lai tren san co qua do"""
    cua = None; rh = None
    def tim(self, x, y, cho=None, cam=(), qua=False):
        kq = San.tim(self, x, y, cho, cam, qua)
        if qua or cam or self.cua is None or kq.sach and max(kq.du(j) for j in kq.sach) >= (DU_DU if self.now <= self.cua.nao.now + 1e-6 else DU_TAI): return kq
        r = self.cua.nao._ray_thoat(self, x, y, self.rh)[1]
        if r is not None:
            kq.cua_o = {kq.buoc_dau(j) for j in kq.sach if kq.du(j) >= 0.03} - {None, kq.i0}      # cac cua ra dem theo duong O (truoc khi ghep loi ray), xem NaoRay._het_cua
            t, du = r; du -= DU_BOT; L = [(kq.i0, self.now)]
            if du < 0.0: return kq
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
                tt, z = n._ray_thoat(san, x1, y1, h, True)
                if tt == CO and z[0].bac == 2 and z[1] < 0.03: tt = HET      # tuyen bac 2 (sat gio) ma du < 30 ms: co the moi phim deu da cham (soi code ray 3, C4) -> coi nhu het loi, khong tha
                if tt != CO:
                    if n.now - n.rs.t_hl > 0.3: n.sk("ray_het_loi", gio=round(self.ban.mau.gio, 2), o=o_cua(x, y), tt=tt, px=(round(x - tam_px(o_cua(x, y))[0], 1), round(y - tam_px(o_cua(x, y))[1], 1)), viec=n.dang[0])
                    n.rs.t_hl = n.now; self.thu_ke = (); return False, "ray_het_loi" if tt == HET else "ray_do", None
        return r

    def duyet_tai(self, *a, **k): return self._hoi_ray(super().duyet_tai, None, *a, **k) if self._bat_cua() else super().duyet_tai(*a, **k)

    def duyet_di(self, x, y, h, san=None, qua=False):
        n = self.nao; r = n._ray_duyet(x, y, h, san or self.san, qua) if n is not None and n._ray_lai() else super().duyet_di(x, y, h, san, qua)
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
        self.rs = SimpleNamespace(bat=False, noi=NoiRay(), phim=None, duyet={}, nho={}, chu="cu", h_ray=-1, thay=None, cuu=None, da_lai=False, t_ep=-9.0, t_cuu=-9.0, t_hl=-9.0, tt_gap="", hoi=0, nhat=None, hut={}, da_ghi=False, rut=None, t_nhich=-9.0, di=(None, -9.0), t_buoc=-9.0, t_loi=-9.0, nhip_cu=None, lan=None, so_quay=0, cuoi=None, t_tuan=-9.0, t_that=-9.0, qua_lai=(None, -9.0, None, None), cam=None, vua=None, tuan=None, tranh={}, vua_qua={}, o_mua=(-1, 0.0, 0.0), dem={}, t_dem=-9.0, xa_bo=(None, None, -9.0), toi_nho=(-1, -9.0, None, 0), nhuong=-9.0, t_nh=-9.0)

    def _ray_khoa(self, k): return (self.tsp["nua_o"].get("ray") or {}).get(k)
    def _ray_viec(self): v = tuple(z for z in self._ray_khoa("viec") or () if z != "noi"); return (*v, "noi") if v and self._ray_khoa("noi") else v      # viec noi CHI theo khoa noi
    def _ray_lai(self):
        """nhip nay ray co giu phim khong: ray da bat, viec dang lam nam trong nua_o.ray.viec, khong do dang tha lech"""
        return self.rs.bat and getattr(self, "now", None) is not None and self.now != self.rs.nhuong and (self.dang[0] in self._ray_viec() or self._ray_xa()) and self._het_lech() and not (self.dang[0] == "nhat" and self.dang[1] in self.rs.hut)

    def _het_lech(self):
        """tha lech: bo lai cu chi can giu phim toi luc BAM (va trong viec noi). Da bam roi ma viec da doi thi ray lai: `lech` con treo toi khi co ket qua (1,4 s sau, 020722 giay 96,65-97,96: viec cho ma bo lai cu lac giua o)"""
        z = self.lech; return z is None or "lechtreo" not in BO and z["t_bam"] is not None and self.dang[0] != "noi"

    def _ray_xa(self):
        """viec van do bo lai cu lam (noi, cham) nhung con cach dich > 60 px = moi la "di toi o X": ray di phan duong, bo lai cu nhan phim o doan cuoi va giu toi het viec do (khong trao qua trao lai)"""
        rs = self.rs; v, o = self.dang[:2]; m = self.ban.minh if self.ban else None
        if v not in (self._ray_khoa("xa") or ()) or m is None or o is None or o < 0: return False
        if rs.xa_bo[:2] == (v, o) and self.now - rs.xa_bo[2] < 0.3: rs.xa_bo = (v, o, self.now); return False
        X, Y = tam_px(o)
        if abs(m.x - X) + abs(m.y - Y) > 60: return True
        rs.xa_bo = (v, o, self.now); return False

    def quyet(self, ban, tam, s, sks, giu):
        rs = self.rs; rs.phim = rs.cuu = None; rs.duyet = {}; rs.nho = {}; rs.da_lai = False; rs.h_ray = -1; rs.thay = None; rs.hoi = 0; rs.rut = None
        if self.danh and not rs.bat and self._ray_viec() and ban.trong_tran and ban.luoi is not None and ban.luoi.count("2") <= self.tsp["vong"]["thung"]: rs.bat = True      # bat roi thi giu toi het tran (xoa)
        if rs.dem and not ban.trong_tran: self._xong_lan(); self._chot_dem()               # het tran: ghi not phan le chua du 10 s (truoc khi xoa() quen no)
        q = super().quyet(ban, tam, s, sks, giu); rs = self.rs       # tran moi: xoa() da thay rs
        if rs.bat and getattr(self, "now", None) is not None:             # nhip dau (chua vao tran, NaoPro tra som) chua co gio
            if not rs.da_ghi: rs.da_ghi = True; self.sk("ray_bat", gio=round(ban.mau.gio, 2), viec=list(self._ray_viec()), cua=bool(self._ray_khoa("cua")), noi=bool(self._ray_khoa("noi")), mon=bool(self._ray_khoa("mon")), ray=MA_RAY, loi_c=ray.trang_thai_loi() if hasattr(ray, "trang_thai_loi") else ray.LOI_C is not None, ngan=(ray.NGAN, ray.NGAN_GAP), vi=getattr(ray.ray_loi, "LY_DO", ""))      # khong dich duoc loi C thi ray chay ban Python: ngan sach tim nho hon, cach di KHAC, cham hon -> phai thay trong ban ghi
            chu = "ray" if q.viec not in NGOAI_RAY and (rs.da_lai and (q.huong == rs.h_ray or self._ray_lai()) or q.viec == "farm" and self._ray_lai()) else "cu"      # chu = ai CHOT huong nhip nay: hoi ray o vong quet nhe roi viec khac thang thi la bo lai cu (Codex soi 1 #4)
            if chu == "cu" and rs.chu == "ray": rs.noi.bo()          # tra phim cho bo lai cu: lan sau nhan lai tu cho than that
            self._ray_dem(q, chu); self._ghi_luat_moi(ban, chu)
            if rs.noi.loi == self.now:
                k = "loi_bom_" + rs.noi.loi_kq; rs.dem[k] = rs.dem.get(k, 0) + 1
                if self.now - rs.t_loi > 0.3: self.sk("ray_loi_bom", gio=round(ban.mau.gio, 2), kq=rs.noi.loi_kq, viec=q.viec, dich=q.dich, tt=rs.noi.theo.tt, huong=q.huong, px=(round(ban.minh.x, 1), round(ban.minh.y, 1)) if ban.minh else None)
                rs.t_loi = self.now
            if chu != rs.chu:
                m = ban.minh; i = o_cua(m.x, m.y) if m else 0; rs.chu = chu
                self.sk("ray_chu", gio=round(ban.mau.gio, 2), chu=chu, viec=q.viec, o=i, px=(round(m.x - tam_px(i)[0], 1), round(m.y - tam_px(i)[1], 1)) if m else None, giu=giu, huong=q.huong)
        return q

    def _ghi_luat_moi(self, ban, chu):
        """hai luat nguoi dung chot 24/12 sau lo 28, ghi de dem trong tran that: ray_quay = dich doi luc dang chay giua doan thi QUAY DAU NGAY (so lan: ray_dem quay_giua_doan); ray_lan = vach cut hai dau (tuong + lua), BANG QUA GIUA O sang o trong va di qua lai o do: mot dong khi xong, tu / den = gio bat dau / ket thuc (ray_dem: lan_giua_o = so lan, s_ray_doi_ket_lan = giay). Doi o giua o vi ly do khac KHONG vao day"""
        rs = self.rs; m = ban.minh; g = round(ban.mau.gio, 2); th = rs.noi.theo; dang = chu == "ray" and getattr(rs.noi.lai, "cho", None) == "ket_lan"; z = rs.lan
        n = th.dem.get("quay_ngay", 0); moi, rs.so_quay = n > rs.so_quay, n      # TheoRay bi hoi nhieu lan mot nhip, `ly` cua lan sau de len lan truoc: so bo dem cua chinh no
        if moi and chu == "ray":
            rs.dem["quay_giua_doan"] = rs.dem.get("quay_giua_doan", 0) + 1; self.sk("ray_quay", gio=g, viec=self.dang[0], dich=self.dang[1], px=(round(m.x, 1), round(m.y, 1)) if m else None)
        if dang and m is not None:
            if z is None: rs.lan = z = [g, g, o_cua(m.x, m.y), m.x, m.x, m.y, m.y, self.now]; rs.dem["lan_giua_o"] = rs.dem.get("lan_giua_o", 0) + 1
            z[1] = g; z[3:7] = min(z[3], m.x), max(z[4], m.x), min(z[5], m.y), max(z[6], m.y); z[7] = self.now
        elif z is not None and (self.now - z[7] > 0.1 or chu != "ray" or m is None): self._xong_lan()

    def _xong_lan(self):
        z, self.rs.lan = self.rs.lan, None
        if z is not None: self.sk("ray_lan", gio=z[1], tu=z[0], den=z[1], o=z[2], x=(round(z[3], 1), round(z[4], 1)), y=(round(z[5], 1), round(z[6], 1)))

    def _chot_dem(self):
        rs = self.rs; d = {k: round(v, 2) if isinstance(v, float) else v for k, v in rs.dem.items()}; rs.dem = {}; rs.nhip_cu = None
        if d: self.sk("ray_dem", gio=round(self.ban.mau.gio, 2) if self.ban is not None and self.ban.mau else None, **d)

    def _tinh_giay(self, q, chu):
        """GIAY that theo nguyen nhan (#64: dem nhip thi nhip dai ngan khac nhau): quang tu nhip truoc toi nhip nay tinh cho quyet dinh cua nhip TRUOC. s_* = ca quang, y_* = phan than KHONG dich qua 0,3 px"""
        rs = self.rs; m = self.ban.minh; cu = rs.nhip_cu; la = rs.noi.lai
        if cu is not None and m is not None:
            dt = min(self.now - cu[0], 0.06)
            if dt > 0:
                for k in ("s_" + cu[3], *(("y_" + cu[3],) if abs(m.x - cu[1]) + abs(m.y - cu[2]) <= 0.3 else ())): rs.dem[k] = rs.dem.get(k, 0.0) + dt
        nha = q.huong is None; k = chu + "_" + (("nha_" + (getattr(la, "ly_dung", None) or "khac") if nha else "doi_" + la.cho if getattr(la, "cho", None) else "di") if chu == "ray" else q.viec + ("_nha" if nha else ""))
        rs.nhip_cu = (self.now, m.x, m.y, k) if m is not None else None

    def _ray_dem(self, q, chu):
        """moi 10 s mot dong ray_dem: nhip ray dung yen theo ly do, lan cua bac o o dich mua (lan hoi that / nhip lap lai ly do cu), so lan xem lai tuyen (Codex soi 1 #14, #17)"""
        self._tinh_giay(q, chu); rs = self.rs; d = rs.dem
        if rs.da_lai:
            d["ray"] = d.get("ray", 0) + 1
            la = rs.noi.lai
            if getattr(la, "cho", None): k = "di_" + la.cho; d[k] = d.get(k, 0) + 1      # dang di qua lai / tuan tren vach vi: doi_tia (buoc phai cho) | o_dich
            if q.huong is None:
                if getattr(la, "ly_dung", None): k = "ly_" + la.ly_dung; d[k] = d.get(k, 0) + 1
                p = rs.phim; t = p.t if p is not None else None; i = o_cua(self.ban.minh.x, self.ban.minh.y) if self.ban.minh else -1
                k = "dung_cua" if p is None or p.h is not None else "dung_o_dich" if q.dich == i else "dung_doi_tia" if t is not None and t.doi is not None else "dung_thuoc_vet" if rs.noi.lai.thay else "dung_khac"; d[k] = d.get(k, 0) + 1
        if q.viec == "mua" and not q.space and q.bac and self.bac_dat[2] and q.bac.endswith(str(self.bac_dat[2])): k = ("bac_" if self.bac_dat[1] == self.now else "lap_") + self.bac_dat[2]; d[k] = d.get(k, 0) + 1
        if self.now - rs.t_dem >= 10.0:
            cu = rs.nhip_cu
            if rs.t_dem > 0: self._chot_dem()
            rs.t_dem = self.now; rs.dem = {}; rs.nhip_cu = cu

    def _mang(self, san, x, y, now=None, troi=1.0):
        """troi: phan tre phim phai tinh cho cu bam dau, 1 = bam that ngay bay gio, 0 = cau hoi gia su (now o tuong lai)"""
        now = san.now if now is None else now; k = (id(san), x, y, now, troi); m = self.rs.nho.get(k)      # san.now doi trong luc hoi truoc (duyet_tai): phai nam trong khoa
        if m is None or m[0] is not san:
            lan = []                                                         # bom dang lan: moi o tu cho no toi o se dung deu bi chan
            for id_, d in self.cua.lan.items():
                b = self.cua.ban.bong.get(id_)
                if b is None: continue
                a = b.r * ray.COT + b.c; g = (d > a) - (d < a); g *= 1 if a // ray.COT == d // ray.COT else ray.COT; lan += [*range(a, d, g), d] if g else [a]
            if "vo" not in self.rs.nho: self.rs.nho["vo"] = None if "vo" in BO else self.thung_sap_vo()
            cu, san.now = san.now, now
            try: m = self.rs.nho[k] = (san, ray.Mang.tu_san(san, {c[0] for c in self.cua.cho}, x, y, troi=troi, lan=lan, toc=san.v / 0.957, vo=self.rs.nho["vo"]))      # San tinh bang 0,96 toc danh nghia; do duoc 333,8 px/s o toc 10
            finally: san.now = cu
        return m[1]

    # ---- A. LAI
    @staticmethod
    def _tren_vach(x, y):
        ex, ey = x - 40 * int(x // 40) - 20, y - 40 * int(y // 40) - 20; return abs(abs(ex) - 17) <= 2.5 or abs(ey - 8.5) <= 2.3

    def _ray_phim(self, dich, x, y, giu):
        """hoi bo lai ray mot lan cho moi (cho dung, dich, phim dang giu) cua nhip; phim vua bi cua bac thi xin phim khac (tru)"""
        dich = dich if dich is not None and dich >= 0 else None; k = (self.now, x, y, dich, giu, id(self.san)); p = self.rs.phim; dat = "dat" not in BO and dich is not None and self.dang[0] in ("mua", "don", "farm", "noi") and ("xa" in BO or dich == o_cua(x, y)); hen = self._hen_noi(dich); noi = hen is not None; xa = self.kh["tha"] + self.tsp["vong"]["tre_nhat"] if self.dang[0] == "noi" and not noi and self.kh else None      # noi, doan duong xa: o noi sap chay, chi tranh cac dot tia truoc han bam (xem _mang_hen)
        tru = p.tru | {p.h} if p is not None and p.k == k and self.rs.duyet.get(p.h) is False and len(p.tru) < 3 else frozenset()
        if p is None or p.k != k or tru:
            M = self._mang(self.rs.rut or self.san, x, y) if not noi and xa is None else self._mang_hen(x, y, hen[1] if noi else xa); tt, h, t = self.rs.noi.phim(M, x, y, giu, dich, tru, hen, dat, noi or self._gap_rut(dich))
            if noi and tt == CO and t is not None and t.toi_luc() > hen[1] and h not in tru and h == giu and (z := self._ray_toi(dich)) is not None and z is not ray.DO and z <= hen[1]:      # TheoRay thu tuyen KHONG quay dau truoc, du no toi sau han; quay dau thi kip: xin phim khac
                a = self.rs.noi.phim(M, x, y, giu, dich, tru | {h}, hen, dat, noi)
                if a[0] == CO and a[2] is not None and a[2].toi_luc() <= hen[1]: tt, h, t = a
                else: tt, h, t = self.rs.noi.phim(M, x, y, giu, dich, tru, hen, dat, noi)
            if self.rs.rut is not None and not tru and tt in (HET, KHONG_TOI): self.rs.rut = None; M = self._mang(self.san, x, y); tt, h, t = self.rs.noi.phim(M, x, y, giu, dich, tru, hen, dat)      # tren san co qua gia dinh khong toi noi: theo san that
            if tru and tt == HET: self.rs.noi.bo(); self.rs.da_lai = True; self.rs.h_ray = p.h; return p.h      # HET chi vi tru: khong phai het loi that (soi code ray 2, N2), giu cau tra loi dau; vong du phong cua viec.py thu phim khac
            h_ray = -2 if self.rs.noi.lai.thay else h                        # LaiRay da tu doi phim (thuoc vet bac phim cua tuyen): khong duoc mien kiem
            if h is None or self.now - self.rs.di[1] < 0.03 and t is not None and t.doi is not None and getattr(self.rs.noi.lai, "cho", None) != "ket_lan":
                g = self._dong(M, x, y, giu, t) if "dong" not in BO else None
                if g is not None: h = g
            if tru and h is None and self.rs.thay not in (None, *tru): h = self.rs.thay
            if dat and tt == CO and not tru and "nhich" not in BO: h = self._nhich_dat(x, y, h)
            p = self.rs.phim = SimpleNamespace(k=k, tru=tru, tt=tt, h=h, h_ray=h_ray, t=t, san=self.san)      # h_ray: phim LaiRay tra; h: phim gui (co the da thay)
        self.rs.da_lai = True; self.rs.h_ray = p.h; self.cua.tren_duong = self._tren_vach(x, y); self._dnc_dc = False; return p.h

    def _gap_rut(self, dich):
        """dang rut ve cho sach (viec cho) ma duong theo o con du duoi 0,2 s: ray phai quay dau NGAY, khong chay not toi giao diem ke (tran tap 1 giay 50,5: nen quay dau toi o sach luc 50,73, ray chay tiep 3 nhip roi het duong 50,758; soi 2 #37)"""
        kq = self.kq; return self.dang[0] == "cho" and dich is not None and kq is not None and dich in kq.sach and kq.du(dich) < 0.2

    def _dong(self, M, x, y, giu, t):
        """ray tra DUNG (doi tia, da o dich): nguoi dung khong cho dung yen -> phim DOC VACH con sach va con song, giu chieu dang di, chi dao chieu khi het cach; phai kip quay ve cho doi truoc gio roi. Ngoai vach thi phim ve vach gan nhat. None = moi chuyen dong tren vach deu khong an toan"""
        rs = self.rs; san = self.san; now = self.now; c, r_ = int(x // 40), int(y // 40); ex, ey = x - 40 * c - 20, y - 40 * r_ - 20; v = self.san.v
        doc = abs(abs(ex) - 17) <= 3.5; ng = abs(ey - 8.5) <= 3.5; P = [*((2, 3) if doc else ()), *((0, 1) if ng else ())]
        if not P: P = [0 if ex > 0 else 1, 2 if ey < 8.5 else 3] if abs(abs(ex) - 17) <= abs(ey - 8.5) else [2 if ey < 8.5 else 3, 0 if ex > 0 else 1]
        cu = rs.di[0] if now - rs.di[1] < 0.05 else giu; P.sort(key=lambda g: 0 if g == cu else 2 if cu is not None and g == cu ^ 1 else 1)
        p = t.doi[0] if t is not None and t.doi is not None else None; han = p.roi - now if p is not None and p.roi < 1e8 else 9.0; vat = lambda a, b: not (0 <= a < ray.COT and 0 <= b < ray.HANG) or M.vat[b * ray.COT + a] != 0; s_ = 1 if ex > 0 else -1; buoc = v * 0.012
        for g in P:
            dx, dy = ray.VEC[g]; tien = ex * dx + ey * dy                    # px da qua tam o theo huong g
            if tien > -4.0 and vat(c + dx, r_ + dy) or g > 1 and doc and tien > -4.0 and vat(c + s_, r_ + dy) or g < 2 and ng and tien > -4.0 and vat(c + dx, r_ + 1): continue
            if p is not None and han < 8.0 and abs(x + dx * buoc - p.x) + abs(y + dy * buoc - p.y) > max(han - 0.045, 0.0) * v: continue      # di nua thi khong kip quay ve cho roi
            if self._ray_cam_qua(san, x, y, g, True) or self._ray_quet(san, M, x, y, giu, g) or not _song(M, x, y, giu, g): continue
            rs.di = (g, now); return g
        rs.dem["dung_het_cach"] = rs.dem.get("dung_het_cach", 0) + 1; return None

    def _nhich_dat(self, x, y, h):
        """o o sap tha, than lech ngang qua 18 px (cach ranh cot < 2 px, bom_chac bac mai) ma ray dang dung yen hoac chay doc: nhich mot nhip ve phia giua o, doi 36 ms thay vi tri moi roi moi nhich nua. nhip(dat=True) chi ngam lai vach khi dang chay"""
        ex = x - 40 * int(x // 40) - 20; rs = self.rs
        if abs(ex) <= 18.0 or h in (0, 1) or self.now - rs.t_nhich < 0.036: return h
        rs.t_nhich = self.now; return 1 if ex > 0 else 0

    # ---- C. VONG NOI (khoa nua_o.ray.noi, buoc 4)
    def _noi_ray(self): return self.rs.bat and "noi" in self._ray_viec()
    def _hen_noi(self, dich):
        kh = self.kh
        if not kh or self.dang[0] != "noi" or dich != kh["o"] or not self._noi_ray(): return None
        c = self.tsp["vong"]; return kh["tha"] - (c["som_cuoi"] if kh["k"] == len(kh["day"]) - 1 else c["som"]), self._han_bam(kh, c["tre_nhat"])

    def _mang_hen(self, x, y, den):
        """ban cho chang TOI O NOI + dung doi trong o: chi tinh cac dot tia bat dau truoc han bam `den`. O noi nao cung sap chay (goc no), tren ban du ray coi la cho khong ve duoc nen di vong toi SAU dot no (192205 giay 153,2). Song sau khi bam: _ray_duyet va _uv_noi hoi tren ban DU"""
        k = ("hen", x, y, round(den, 4)); z = self.rs.nho.get(k)
        if z is None: s = copy.copy(self.san); s.khoang = [[g for g in K if g[0] <= den] if K else K for K in self.san.khoang]; z = self.rs.nho[k] = s
        return self._mang(z, x, y)

    def _uv_noi(self, kq, nen, ds):
        """dang di noi / da bam qua 1 ma tu CHO THAN THAT ray het loi song hoac du duoi du_rut: RUT (nen chi do du theo o)"""
        kh = self.kh; m = self.ban.minh
        if kh and self._noi_ray() and (kh["k"] or self.dang[0] == "noi") and self.cua.khien_con() < kh["no"] - self.now + 0.9:
            t = self._mang(self.san, m.x, m.y).thoat(m.x, m.y, self.cua.giu)
            if t is None or t and t.du < self.tsp["vong"]["du_rut"]:
                self.vi_don = "ray_mong" if t else "ray_het_loi"; self.t_vi = self.now; v = kh.get("v")
                if v is not None: self.vong_hong[(v.day, round(v.no, 1))] = self.now + 0.25
                self._bo_vong("rut"); return
        super()._uv_noi(kq, nen, ds)

    def _ray_toi(self, o):
        """gio som nhat than co mat o mot DIEM BAM cua o `o` theo tuyen ray tu cho than that | None = tim het ma khong toi duoc | ray.DO. Khong tru 14 / v: day la gio toi that"""
        k = ("toi", o); rs = self.rs
        if k not in rs.nho:
            m = self.ban.minh
            if o_cua(m.x, m.y) == o and self.cua.bom_chac(m.x, m.y, self.cua.giu): rs.nho[k] = self.now
            else:
                t = rs.noi.theo.t; z = rs.toi_nho; v = None; bong = len(self.san.bong)
                if t is not None and t.dich == o and rs.chu == "ray" and rs.noi.theo.tt == CO and rs.noi.theo.toi and self.dang == ("noi", o): v = t.toi_luc()      # dang chay toi do: gio toi cua chinh tuyen (TheoRay kiem moi nhip), khoi tim lai (R6 ton ~2 ms)
                if v is not None and v > self.now: rs.nho[k] = v
                elif z[0] == o and self.now - z[1] < 0.03 and z[3] == bong and z[2] is not None and z[2] > self.now: rs.nho[k] = z[2]      # vua hoi < 30 ms, chua co bom moi
                else:
                    kh = self.kh; han = kh["tha"] + self.tsp["vong"]["tre_nhat"] if kh and kh["o"] == o else None; L = [z[3] for z in self._mang(self.san, m.x, m.y).toi(o, m.x, m.y, self.cua.giu, han, dat=True)]; T = [z for z in L if z is not None and z is not ray.DO]; v = rs.nho[k] = min(T) if T else ray.DO if any(z is ray.DO for z in L) else None
                    if T: rs.toi_nho = (o, self.now, v, bong)
        return rs.nho[k]

    def _vong_kip(self, v):
        """NHAN HEN theo gio toi cua ray: khong kip thi khong nhan, bo tim lay vong khac (khong cat ve giua o de kip)"""
        if not self._noi_ray(): return True
        t = self._ray_toi(v.day[0])
        if t is ray.DO: return True
        tre = 9.0 if t is None else t - (v.gio[0] - self.tsp["vong"]["du_toi"])
        if tre <= 0.0: self._toi_ds = ({**self._toi_ds[0], v.day[0]: t}, 0.0); return True
        self.sk("ray_hen_tre", gio=round(self.ban.mau.gio, 2), o=v.day[0], K=len(v.day), tre=round(tre, 3)); return False

    def _toi_noi(self, kq, i, kh):
        t = self._ray_toi(i) if self._noi_ray() else ray.DO
        if t is ray.DO: return super()._toi_noi(kq, i, kh)
        if t is None or t >= kh["tha"] + self.tsp["vong"]["tre_nhat"]: return None
        t = max(t, self.now); return max(t, kh["tha"] - self.tsp["vong"]["vao_som"] + 1e-6) if self.dang == ("noi", i) else t      # da vao viec noi thi giu: gio toi cua ray nhap nhay quanh muc vao_som lam viec doi noi <-> cho moi nhip

    def _hoi_tai(self, o, t, ke, sau, cuoi, xa, truoc=()):
        """chi hoi tu diem bam tren vach: khong hoi lai tu gan giua o (bot khong bam o do nua)"""
        d = self._dung_noi(o, ke, sau, cuoi) if self._noi_ray() else None
        return super()._hoi_tai(o, t, ke, sau, cuoi, xa, truoc) if d is None else self._cua_diem(self.cua.duyet_tai, o, t, ke, self._may_tai_cho(*tam_px(o), xa), truoc=truoc, dung=d)

    def _dung_noi(self, i, j, sau, cuoi):
        """hoi va bam CUNG MOT TU THE: diem bam tren vach phia di tiep"""
        if not self._noi_ray(): return super()._dung_noi(i, j, sau, cuoi)
        c, r = i % ray.COT, i // ray.COT; cx, cy = tam_px(i); M = self._mang(self.san, self.ban.minh.x, self.ban.minh.y); co = lambda n: n is not None and M.co(n) == 1
        D = {s: co(n) for s, n in ((-1, ray.nut_d(c - 1, r, 1) if c else None), (1, ray.nut_d(c, r, 0) if c < ray.COT - 1 else None))}; N = r < ray.HANG - 1 and co(ray.nut_n(c, r)); dc = j % ray.COT - c
        if abs(dc) == 1 and j // ray.COT == r: return (cx + (ray.VACH_DAT if D[dc] else 9) * dc, cy + 8.5) if N else (cx + ray.VACH_DAT * dc, cy) if D[dc] else super()._dung_noi(i, j, sau, cuoi)
        s = (sau % ray.COT > c) - (sau % ray.COT < c) if sau is not None else 0
        for s in (s, 1, -1):
            if s and D[s]: return cx + ray.VACH_DAT * s, cy
        return super()._dung_noi(i, j, sau, cuoi)

    def _het_cua(self, x, y):
        """loi ray KHONG tinh la them mot cua: no hay di chung o voi loi cu hoac chi du rat mong, dem vao thi 1 may 1 cua thanh "con 2 cua" (232433 giay 164,97: nen bac may_bit_het_cua, ray cho tha, may tha #308 la het duong)"""
        kq = self.cua.kq_thu; cua = getattr(kq, "cua_o", None) if kq else None
        if cua is None: return super()._het_cua(x, y)
        gan = sum(abs(e["x"] - x) + abs(e["y"] - y) <= self.tsp["vong"]["gan_bit"] for e in self.td.dich); return gan > 0 and len(cua) <= gan

    # buoc 5: day HAI qua
    def _lich_hai(self, v, st):
        """them: quang tu diem bam 1 toi diem bam 2 la mot tuyen ray tren san da co qua 1; khong kip gio qua 2 thi khong nhan day nay"""
        r = super()._lich_hai(v, st)
        if r[0] is None or not HAI or not self._noi_ray(): return r
        g0, g1 = r[0].gio[:2]; t = self._quang_hai(v, g0)
        if t is ray.DO or t is not None and t <= g1: return r
        self.sk("ray_hen_tre", gio=round(self.ban.mau.gio, 2), o=v.day[1], K=2, qua=2, tre=None if t is None else round(t - g1, 3)); return None, None

    def _quang_hai(self, v, g0):
        """bam qua 1 o diem bam luc g0 thi toi diem bam cua qua 2 som nhat luc nao"""
        x, y = self._dung_noi(v.day[0], v.day[1], v.ra[0], False) or tam_px(v.day[0]); bt, l = self.cua._lich([(v.day[0], g0, self.tt.minh["suc"])]); san = self.cua._san(bt, l)
        L = [z[3] for z in self._mang(san, x, y, g0, 0.0).toi(v.day[1], x, y, None, dat=True)]; T = [z for z in L if z is not None and z is not ray.DO]; return min(T) if T else ray.DO if any(z is ray.DO for z in L) else None

    def _dau_ban(self):
        """them o + gio tung lenh Space dang cho hien (nen chi dem so lenh: hai lenh khac o ma bang so thi lich cu van duoc dung)"""
        d = super()._dau_ban(); return (*d, tuple((c[0], round(c[1], 3)) for c in self.cua.cho)) if HAI and self._noi_ray() else d

    def _lich_da_duyet(self, v):
        """goc no som len qua 20 ms so voi luc duyet thi duyet lai; muon di thi giu (gio du bao troi theo dong ho, lam tron 10 ms la duyet lai lien tuc)"""
        z = self.som_hai.get(v.day); return None if HAI and self._noi_ray() and z and v.no < z[0] - 0.02 else super()._lich_da_duyet(v)

    # ---- KHONG DUNG YEN (nguoi dung 23/12: phai doi thi di chuyen TREN VACH, doi lau thi doi dich, khong luon mot cho)
    def _chon(self, kq, suat, giu, sach):
        r = self._chon_ray(kq, suat, giu, sach); self.rs.cuoi = (r, self.now) if r else None; return r

    def _chon_ray(self, kq, suat, giu, sach):
        tot = super()._chon(kq, suat, giu, sach); rs = self.rs
        if rs.bat and tot:
            if rs.vua is not None and self._dang_thoat(kq, tot):
                cu = rs.vua[0]; j = cu[2] if cu[2] in kq.sach else max(kq.sach, key=kq.du); tot = cu if j == cu[2] else (cu[0], "cho", j, cu[3], None); self.dang = (tot[1], tot[2]); self.doi_ben = False; rs.dem["giu_thoat"] = rs.dem.get("giu_thoat", 0) + 1; rs.vua = (tot, self.now); return tot
            rs.vua = (tot, self.now)
        if rs.bat and tot and tot[3].startswith("thử lối") and "thuloi" not in BO and (cu := self._giu_khi_thu(kq)) is not None: return cu
        if not rs.bat or not tot or not sach or tot[1] not in THUONG or tot[1] not in self._ray_viec() or tot[3] == "rút đường chắc" or tot[3].startswith("thử lối"): rs.cam = None; return tot
        if "camket" not in BO: tot = self._cam_ket(kq, tot)
        return self._tuan_tra(kq, tot, giu) if "tuan" not in BO else tot

    def _dang_thoat(self, kq, tot):
        """ray dang dua than ra khoi o sap chay (duoi THOAT giay) theo dich vua nhan thi khong nhuong giua chung cho viec cua bo lai cu (noi, cham): 060749 giay 139,30 ray giu phim len, du 0,03 s, viec nhay sang noi, bo lai cu quay trai, het duong 139,44"""
        rs = self.rs; cu, t = rs.vua; K = self.san.khoang[kq.i0]
        return "thoat" not in BO and cu[1] in THUONG and tot[1] in ("noi", "cham") and tot[1] not in self._ray_viec() and rs.chu == "ray" and self.now - t < 0.05 and bool(K) and K[0][0] - self.now < THOAT and cu[2] != kq.i0 and bool(kq.sach) and cu[2] not in self.san.bong

    def _doi_lau(self, dich):
        """tuyen ray dang di toi `dich` con bat dung doi tia qua DOI_LAU giay"""
        th = self.rs.noi.theo; t = th.t; return t is not None and t.dich == dich and not t.cuu and hasattr(t, "phai_doi") and t.phai_doi(self.now) > DOI_LAU

    def _giu_khi_thu(self, kq):
        """nhip THU LOI (nen: hen nhip sau moi biet may co bit duoc khong, "dung lai 1 nhip" = dich la o dang dung): voi ray thi dich nhay ve cho dung roi nhay lai, 2-3 lan / giay, ray quay dau theo -> lac. Giu dich dang di them nhip do NEU het nhip than van con trong o nay (chua bang vao vung cho thu)"""
        z = self.rs.cuoi; m = self.ban.minh
        if z is None or self.now - z[1] >= 0.05 or m is None or z[0][1] not in THUONG or z[0][1] not in self._ray_viec(): return None
        cu = z[0]; o = cu[2]; x1, y1 = self.cua.diem_toi(m.x, m.y, self.cua.giu)
        if o == kq.i0 or o not in kq.sach or kq.du(o) < 0.15 or o in self.san.bong or o_cua(x1, y1) != kq.i0: return None
        if self.rs.cam is not None: self.rs.cam = (*self.rs.cam[:2], self.now)
        self.dang = (cu[1], o); self.doi_ben = False; self.rs.dem["giu_thu"] = self.rs.dem.get("giu_thu", 0) + 1; return cu

    def _cam_ket(self, kq, tot):
        """dich nhay 8 lan / giay lam than doi huong ngay trong mot o (tran tap 4: 58 % gio o li mot o > 0,3 s la co >= 3 dich): da nhan dich thi theo toi khi toi noi hoac CAM giay, tru khi dich cu mat an toan, phai doi lau, hoac viec moi hon hang (cho -> mua)"""
        rs = self.rs; now = self.now; z = rs.cam
        if z is not None and now - z[2] < 0.05:
            cu, t0, _ = z; o = cu[2]
            if (cu[1], o) == (tot[1], tot[2]): rs.cam = (tot, t0, now); return tot
            ke = "camke" in BO or cu[1] == tot[1] and abs(o % ray.COT - tot[2] % ray.COT) + abs(o // ray.COT - tot[2] // ray.COT) <= 1      # chi giu khi dich moi cung viec va chi khac MOT O KE (nhap nhay); dich doi han thi theo ngay de ray quay dau ngay (nguoi dung 24/12)
            if ke and now - t0 < CAM and o != kq.i0 and not (cu[1] == "cho" and tot[1] != "cho") and o in kq.sach and kq.du(o) >= 0.15 and o not in self.san.bong and not self._doi_lau(o): rs.cam = (cu, t0, now); self.dang = (cu[1], o); self.doi_ben = False; return cu
        rs.cam = (tot, now, now); return tot

    def _tuan_tra(self, kq, tot, giu):
        """het viec ma da o dich, hoac dich bat doi tia lau: lay mot o sach khac cach 2-5 o, di duoc NGAY khong phai doi, uu tien di tiep huong dang chay, tranh o vua qua -> ray di tiep tren vach thay vi dung"""
        rs = self.rs; now = self.now; san = self.san; i0 = kq.i0; rs.tranh = {i: t for i, t in rs.tranh.items() if t > now}; rs.vua_qua[i0] = now
        if self._doi_lau(tot[2]):
            rs.tranh[tot[2]] = now + 0.4
            if tot[1] == "mua": self.gia_goc[tot[2]] = (now, 0.0)            # nhip sau bo cham lay o mua khac khong phai doi
        can = tot[1] == "cho" and tot[2] == i0 or tot[2] in rs.tranh
        z = rs.tuan
        tiep = z and tot[1] == "cho" and now - z[1] < (1.2 if z[2] == tot[2] else 0.4 if "tuantiep" not in BO and now - rs.t_tuan < 0.05 else 0.0)      # nen nhap nhay giua hai cho nup (129 <-> 126): dang tuan do thi di tiep, khong doi dich moi nhip
        if not can and not tiep: rs.tuan = None; return tot
        rs.t_tuan = now
        yen = lambda p, g: not san.khoang[p] or san.khoang[p][0][0] > g + 0.8
        def duoc(j): return j in kq.sach and j != i0 and j not in rs.tranh and kq.du(j) >= 0.2 and all(yen(p[0], p[1]) for p in kq.duong(j))
        if z and now - z[1] < 1.2 and (duoc(z[0]) or len(z) > 3 and z[0] in kq.sach and z[0] != i0 and kq.du(z[0]) >= 0.2): j = z[0]
        else:
            ds = []; T = 40.0 / san.v
            for j in kq.sach:
                if not duoc(j): continue
                D = kq.duong(j); n = len(D) - 1
                if not 1 <= n <= 6 or kq.sach[j] - now > n * T + 0.1: continue
                a = D[1][0] - i0; h = 0 if a == 1 else 1 if a == -1 else 2 if a == ray.COT else 3; x = 0.3 * n + (1.0 if h == giu else -2.0 if giu is not None and h == giu ^ 1 else 0.0) - sum(now - rs.vua_qua.get(p[0], -9.0) < 1.5 for p in D[1:]) - 0.15 * (abs(j % ray.COT - tot[2] % ray.COT) + abs(j // ray.COT - tot[2] // ray.COT))
                if any(abs(e["x"] - j % ray.COT * 40 - 20) + abs(e["y"] - j // ray.COT * 40 - 20) < 100 for e in self.td.dich): x -= 1.5
                ds.append((x, j))
            m = self.ban.minh; ds = [j for _, j in sorted(ds, reverse=True)[:4]]
            if ds and hasattr(ray.Mang, "toi_doi"): ds = [z[0] for z in self._mang(san, m.x, m.y).toi_doi(ds, m.x, m.y, self.cua.giu) if z[2] is not None and z[2] <= DOI_LAU]      # ray xac nhan: toi duoc va KHONG phai doi dot tia nao
            if not ds and "it_doi" not in BO and self._doi_lau(tot[2]) and hasattr(ray.Mang, "toi_doi"):      # moi dich deu phai doi: lay dich doi IT NHAT, khong om dich cu doi 3-4 s (tran tap 5: 66,3 74,1 106,9 111,1)
                cu = self.rs.noi.theo.t.phai_doi(now); gan = sorted((len(kq.duong(j)), j) for j in kq.sach if j != i0 and j != tot[2] and kq.du(j) >= 0.2 and len(kq.duong(j)) <= 7)[:4] if cu > 0.5 else ()
                L = [(z[2], z[0]) for z in self._mang(san, m.x, m.y).toi_doi([j for _, j in gan], m.x, m.y, self.cua.giu) if z[2] is not None] if gan else ()
                if L and min(L)[0] < cu - 0.3:
                    j = min(L)[1]; rs.tuan = (j, now, tot[2], True); rs.dem["it_doi"] = rs.dem.get("it_doi", 0) + 1; self.dang = ("cho", j); self.doi_ben = False; return (tot[0], "cho", j, "đích đợi ít nhất", None)
            if not ds:                                                 # CA DAC BIET: khong con dich nao khong phai doi -> buoc phai cho: di qua lai tren vach (_dong / ray)
                rs.tuan = None; rs.dem["cho_buoc"] = rs.dem.get("cho_buoc", 0) + 1
                if now - rs.t_buoc > 0.3: self.sk("ray_cho_buoc", gio=round(self.ban.mau.gio, 2), viec=tot[1], dich=tot[2], o=i0, doi=round(self.rs.noi.theo.t.phai_doi(now), 2) if tot[2] in rs.tranh and self.rs.noi.theo.t is not None and hasattr(self.rs.noi.theo.t, "phai_doi") else None)
                rs.t_buoc = now; return tot
            j = ds[0]; rs.tuan = (j, now, tot[2]); rs.dem["tuan"] = rs.dem.get("tuan", 0) + 1
        self.dang = ("cho", j); self.doi_ben = False; return (tot[0], "cho", j, "tuần trên vạch", None)

    def _rut_chac(self, tot, kq):
        """nao rut theo DUONG song ca khi may gan tha bom ngay; ray chi nhan DICH nen co the di duong khac, qua dung o may se bit (chen 153,16 gia may o 116) -> cho ray tim tren chinh san co cac qua gia dinh do"""
        r = super()._rut_chac(tot, kq); rs = self.rs
        if "rut" not in BO and rs.bat and r and r[3] == "rút đường chắc" and "cho" in self._ray_viec():
            m = self.ban.minh; i0 = o_cua(m.x, m.y); s = self.san
            for o, t in sorted({z for k in self._may_tai_cho(m.x, m.y) or () for z in k}):
                if o != i0 and o not in s.bong and s.di[o]: s = self.cua.san_them(s, o, self.now + 0.05, min(t, 14))
            rs.rut = None if s is self.san else s
        return r

    def _huong(self, duong, i0, x, y, v, giu):
        if self.rs.bat and self.dang[0] == "nhat": self._xem_nhat(x, y)
        if self._ray_lai():
            h = self._ray_phim(self.dang[1], x, y, giu); rs = self.rs
            if self.dang[0] not in self._ray_viec():                         # doan duong xa cua noi / cham: ray toi muon hon di thang thi de bo lai cu di
                t = rs.phim.t; X, Y = tam_px(self.dang[1]); han = self.kh["tha"] if self.dang[0] == "noi" and self.kh else self.now + (abs(x - X) + abs(y - Y)) / v + 0.15
                if rs.phim.tt == CO and t is not None and t.dich == self.dang[1] and t.toi_luc() <= han: return h
                rs.xa_bo = (*self.dang[:2], self.now); rs.phim = None; rs.da_lai = False; rs.noi.bo(); rs.nho = {k: z for k, z in rs.nho.items() if k[0] != "duyet"}; return super()._huong(duong, i0, x, y, v, giu)
            if "nhuong" in BO or duong is None or rs.phim.tt != HET or self.kq is None or not self.kq.sach or max(self.kq.du(j) for j in self.kq.sach) <= 0.0: return h
            rs.nhuong = self.now; rs.phim = None; rs.da_lai = False; rs.nho = {k: z for k, z in rs.nho.items() if k[0] != "duyet"}      # ray HET loi ma duong theo O con loi: song truoc, bo lai cu + cua cu giu phim DUNG NHIP NAY, nhip sau hoi lai ray (nhuong khong bao dam thoat, Codex soi 1 #6). Roi vach o day dem la loi (ray_nhuong)
            if self.now - rs.t_nh > 0.3: self.sk("ray_nhuong", gio=round(self.ban.mau.gio, 2), o=i0, viec=self.dang[0], dich=self.dang[1], px=(round(x - tam_px(i0)[0], 1), round(y - tam_px(i0)[1], 1)))
            rs.t_nh = self.now
            return self._khong_de_mep(x, y, giu, super()._huong(duong, i0, x, y, v, giu))
        return super()._huong(duong, i0, x, y, v, giu)

    def _khong_de_mep(self, x, y, giu, h):
        """ngo cut: ray HET loi, nhuong bo lai cu, ma phim cua bo lai cu dam vao mep san / tuong / bom nen than dung im (020441 giay 139,95: de phim phai 1,3 s; soi 4 #66) -> di qua lai trong khoang con yen: phim di duoc >= XA px, ca quang va duong ve cho nup con yen (Mang.ve_kip), vet khong cham tia. Khong phim nao duoc thi giu phim cu"""
        if "mep" in BO: return h
        M = self._mang(self.san, x, y); tuong = M.the_gioi(M.now)[0]; XA = 12.0
        di = lambda g, px: abs((e := M.vet(x, y, g, px, tuong)[-1])[0] - x) + abs(e[1] - y)
        rs = self.rs; tiep = self.now - rs.qua_lai[1] < 0.05 and rs.qua_lai[3] == h      # dang di qua lai thi di tiep toi khi bo lai cu doi y: roi mep 3 px la phim cu "di duoc" lai, tra ngay thi thanh lac o mep
        if h is None or not tiep and di(h, 8.0) >= 2.0: return h
        phim_mep = h; cho = rs.qua_lai[2] if tiep else SimpleNamespace(x=x, y=y); cu = rs.qua_lai[0] if tiep else giu      # cho = cho nup luc bat dau: luc nao cung phai con kip ve do
        for g in sorted(range(4), key=lambda g: 0 if g == cu else 2 if cu is not None and g == cu ^ 1 else 1):
            if di(g, XA) < XA - 1.0 or M.dam_loi(x, y, g) or not M.ve_kip(x, y, g, XA, cho) or M.vet_chong(x, y, giu, g) >= ray.NGUONG: continue
            rs.qua_lai = (g, self.now, cho, phim_mep); rs.dem["qua_lai"] = rs.dem.get("qua_lai", 0) + 1; return g
        return h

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
        if not (self.rs.bat and self.dang[0] == "cham" and z and self.dang[1] == z[0]) or len(duong) > 2 or abs(z[1] - x) + abs(z[2] - y) >= self.tsp["cham"]["gan_px"] + 10 or self._cham_duoc(x, y, v, giu, z[1], z[2]): return super()._huong0(duong, i0, x, y, v, giu)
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
        """{o thung: gio som nhat no vo} trong `giay` toi, tu lich no cua nao (Mang.tu_san(vo=); ray lay gio som hon giua danh sach nay va gio tu suy tu o ke; soi code ray 2, N3)"""
        ra = {}; lich = self.cua.lich.du_bao; o = {b.id: b.r * ray.COT + b.c for b in self.cua.bt.bong.values() if not b.mat}
        for id_, d in lich.items():
            if id_ in o and d[0] <= self.now + giay:
                for q in phu_nho(self.ban.luoi, o[id_], min(self.cua.tam.tam_ne(id_)[0], 14) if id_ > -10 else self.suc)[1]: ra[q] = min(ra.get(q, 1e18), d[0])
        return ra

    def _bac_vet(self, san, h):
        """C0: thuoc vet phai cung BAC AN TOAN voi tuyen dang chay, khong thi bac dung phim cua tuyen sat gio, than dao / dung tai cho. Ban ray chua co Tuyen.bac_thuoc thi bien du"""
        p = self.rs.phim; t = p.t if p is not None and p.san is san else None; return {"bac": t.bac_thuoc(h)} if t is not None and hasattr(t, "bac_thuoc") else {}

    def _ray_quet(self, san, M, x, y, giu, h):
        """MOT THUOC chung voi ray (Mang.vet_chong: tre phim, keo, truot, vat sap no mat); roi thu lai voi o truoc mat vua bi bom moi bit, MOI LUC: khong co tia trong tam truot cua buoc do thi vet_chong tra 0 ngay; may xa van phai thu, nguon bit co the la bom an / du lieu may cu (Codex soi 1 #7: 330 px2) -> "" | ly do"""
        if not M.lua: return ""
        bac = self._bac_vet(san, h); k = ("quet", id(M), x, y, giu, h, bac.get("bac", 0)); z = self.rs.nho.get(k)
        if z is not None and z[0] is M: return z[1]                          # cung ban, cung than, cung phim trong nhip: phim thay vua thu lai duoc hoi lan nua o cua
        vi = "vet" if M.vet_chong(x, y, giu, h, **bac) >= ray.NGUONG else ""
        for g in {h if h is not None else giu} - {None} if not vi else ():      # o truoc mat theo phim MOI (nha phim thi than con troi theo phim cu): thu ca phim cu thi luc phim cu dang nguy moi phim deu bi coi la bit (soi 2 #39)
            c, r = int(x // 40) + ray.VEC[g][0], int(y // 40) + ray.VEC[g][1]
            if 0 <= c < ray.COT and 0 <= r < ray.HANG and M.vat[r * ray.COT + c] == 0 and M.vet_chong(x, y, giu, h, bit=r * ray.COT + c, **bac) >= ray.NGUONG: vi = "bit"; break
        self.rs.nho[k] = M, vi; return vi

    def _ray_duyet(self, x, y, h, san, qua=False):
        """cua di khi ray lai: moi phim, ke ca phim du phong, qua cung mot cua -> (duoc, ly do)"""
        k = ("duyet", id(san), x, y, h, qua, self.cua.giu); r = self.rs.nho.get(k)
        if r is not None and r[0] is san: return r[1]
        giu = self.cua.giu; M = self._mang(san, x, y); p = self.rs.phim; vi = self._ray_cam_qua(san, x, y, h, qua) or self._ray_quet(san, M, x, y, giu, h) or ("loi_bom" if h is not None and h in _de_bom(M, x, y) else "")
        if vi == "bit": self.rs.thay = next((g for g in (*(z for z in (giu,) if z is not None and z != h), *range(4)) if g != h and not self._ray_cam_qua(san, x, y, g, qua) and not self._ray_quet(san, M, x, y, giu, g) and _song(M, x, y, giu, g)), None)      # phim DI khac sach va song: dung no thay vi dung yen (xem _ray_phim)
        if vi: r = (False, "ray_" + vi)
        elif p is not None and p.san is san and p.h_ray == h and p.k[1:3] == (x, y) and p.t is not None and p.tt in (CO, KHONG_TOI) and self.dang[0] != "noi": r = (True, "")      # DUNG phim LaiRay tra cho tuyen dang song. Phim da thay (_nhich_dat), DO, HET, viec noi (tuyen chi song toi han bam): hoi lai duoi day
        else: z = _song(M, x, y, giu, h, tran=160 if self.dang[0] == "noi" else 64); r = (True, "") if z else (False, "ray_do" if z is ray.DO else "ray_het_loi")      # phim khac: sau nhip nay phai con tuyen thoat
        self.rs.nho[k] = san, r; return r

    def _ray_cam_qua(self, san, x, y, h, qua):
        """giu dung luat cua cua nen (nao/cua.py duyet_di): dang o cho sach ma buoc sang O KHAC sap chay thi phai la buoc di ngang da tinh gio (qua), va khong bao gio vao o cam_qua (bom khong chac gio no). Mang.tu_san mien o than dang de nen ray khong tu thay (Codex soi 1 #9a)"""
        if h is None: return ""
        dt = self.ts["tam_xet"]; x1, y1 = self.cua.diem_toi(x, y, h); i1 = o_cua(x1, y1)
        if i1 == o_cua(x, y) or not san.sach_diem(x, y, self.now) or san.sach_diem(x1, y1, self.now + dt): return ""
        return "cam_qua" if not qua or i1 in san.cam_qua else ""

    def _dat(self, x, y, h, *a):
        if self.rs.bat and self.rs.duyet.get(h) is False: return self.so_thung(o_cua(x, y))[0], False, "phim_bi_bac"      # nao/viec.py goi _dat voi phim VUA BI BAC (moi phim deu hong ma cho dung sach) roi ghi da_bam_space: bom cho ao
        if self._ray_lai(): self.cua.tren_duong = self._tren_vach(x, y)      # farm tai o dich khong qua _huong (nao/viec.py:203)
        kq = super()._dat(x, y, h, *a); i0, viec, dich = a[:3]; rs = self.rs
        if rs.bat and viec == "mua" and dich == i0 and not kq[1]:
            if rs.o_mua[0] != i0 or self.now - rs.o_mua[2] > 0.05: rs.o_mua = (i0, self.now, self.now)
            else: rs.o_mua = (*rs.o_mua[:2], self.now)
            if self.now - rs.o_mua[1] > 0.12: self.gia_goc[i0] = (self.now, 0.0)      # o trong o mua qua 0,12 s ma chua tha duoc: bo o nay 0,3 s, di o khac (khong dung doi cua)
        if self.rs.bat and viec == "mua" and not kq[1] and self.bac_dat[0] == i0 and self.bac_dat[1] == self.now and self.bac_dat[2] in ("ep_goc", "bit_cua", "khong_co_o_tru"):
            self.gia_goc[i0] = (self.now, 0.0)      # o nay khong tha duoc vi loi ra, khong phai vi vi tri: gia goc = 0 trong nho_goc (0,3 s) de bo cham lay o khac, dung dung doi (Codex soi 1 #16)
        return kq

    def chan_kip(self, x, y, h):
        """Bong dieu khien (moi nhanh): bom phai CHAC roi dung o tinh ca phim dang giu + phim nhip nay; hop cu (lech <= 15 px) khong biet than dang chay (T3 giay 54,22: P cach ranh 2,2 roi 0,8 px, bong hien o ben, phi mot qua)"""
        return self.rs.bat and not self.cua.bom_chac(x, y, h)

    def _giu_sau_ranh(self, ban, q):
        kp = self.mon.kip
        if self.rs.bat and self.giu_ranh is None and kp and kp.get("bam") == self.now: self.giu_ranh = (self.now, kp["o"])      # vua bam Bong dieu khien: huong tiep theo cung khong duoc dua than qua ranh truoc luc game chot o
        return super()._giu_sau_ranh(ban, q)

    def _chen_duoc(self, *a): return self.cua._hoi_ray(super()._chen_duoc, None, *a) if self.cua._bat_cua() else super()._chen_duoc(*a)

    def _ray_thoat(self, san, x, y, giu, bat_buoc=False):
        """tren san THU con tuyen ray toi mot O SACH (khong con dot tia nao) khong -> (trang thai, (tuyen, du) | None). bat_buoc: khong tinh vao tran"""
        rs = self.rs; troi = 0.0 if san.now > self.now + 1e-6 else TROI_DAT; k = ("thoat", id(san), x, y, giu, san.now); r = rs.nho.get(k)      # chi nho trong nhip: xac nhan bang ket qua nhip truoc da tung bao CO khi tim moi la HET (Codex soi 1 #10)
        if r is not None and r[0] is san: return r[1]
        if not bat_buoc:
            if rs.hoi >= (TRAN_HOI if san.now <= self.now + 1e-6 else HOI_TAI): return DO, None
        rs.hoi += 1                                                          # dem ca lan xac nhan bat buoc (khong bao gio bi tu choi, nhung an vao tran cua cac cau hoi them)
        M = self._mang(san, x, y, troi=troi); S = {i for i in range(ray.NO) if san.di[i] and i not in san.bong and san.sach_tu[i] < san.now}
        tai = san.now > self.now + 1e-6; tran = NUT_TAI if tai else 120; t = M.thoat(x, y, giu, S, tran=tran, it_du=DU_BANG if tai else 0.0)      # hoi truoc: du tru DU_BOT ma duoi muc cua doi thi cung vo dung, hoi thang loi du du (mot lan thay hai). None luc do = KHONG DU DU, chi dung trong tim() cua san thu, khong mo cuu
        if t and t.du < DU_BANG and not tai: t = M.thoat(x, y, giu, S, it_du=DU_BANG) or t      # tuyen toi som nhat ma mong: con tuyen du hon khong
        r = _tt(t), (t, t.du) if t else None; rs.nho[k] = (san, r)
        return r

    def _khong_di_bua(self, ban, q):
        """moi phim bi bac ma cho dung sach: phim nao qua cua thi di, khong thi phim it hai nhat. Khong tra lai phim da bi bac kem Space"""
        if not self._ray_lai(): return super()._khong_di_bua(ban, q)
        if not q.bac.startswith("di:") or q.viec in ("ngoai", "nhot", "cuu_nguy", "nhay") or ban.minh is None: return q
        x, y = ban.minh.x, ban.minh.y; san = self.san; giu = self.cua.giu; p = self.rs.phim
        for h in dict.fromkeys([q.huong, *([p.h] if p else []), None, giu, 0, 1, 2, 3]):
            if self._ray_duyet(x, y, h, san, True)[0]: return q if h == q.huong else q._replace(huong=h, space=False)
        M = self._mang(san, x, y); o = lambda h: (int(y // 40) + ray.VEC[h][1]) * ray.COT + int(x // 40) + ray.VEC[h][0]
        def gia(h):                                                          # khong phim nao qua cua: phim song ma vet that sach, roi chong it nhat ke ca khi o truoc mat bi bit; khong con thi vet that it nhat
            a = M.vet_chong(x, y, giu, h); b = a if h is None else max(a, M.vet_chong(x, y, giu, h, bit=o(h))); return a >= ray.NGUONG or not _song(M, x, y, giu, h), a if a >= ray.NGUONG else b
        h = min(dict.fromkeys([None, giu, 0, 1, 2, 3]), key=gia)
        if self.now - self.rs.t_ep > 0.5: self.sk("ray_ep", gio=round(ban.mau.gio, 2), o=o_cua(x, y), huong=h, bac=q.bac, px2=round(M.vet_chong(x, y, giu, h)))
        self.rs.t_ep = self.now; return q._replace(huong=h, space=False, bac="ray_ep:" + q.bac)

    # ---- het loi theo o: hoi ray truoc
    def _them_tru(self, san, kq, x, y, cho=None): return self._them_ray(san, kq, x, y, cho) if self.rs.bat else super()._them_tru(san, kq, x, y, cho)

    def _them_ray(self, san, kq, x, y, cho=None):
        """duong theo O cua SAN CHINH het sach loi (ca luot cho trong vung) ma ray con: them chuoi o cua tuyen ray vao kq. Khoa = o * 16 + SO KHE cua San.khoang luc toi (nao/viec.py:122-124, nao_pro.py:698-704 doc so khe lay han no; soi3 #57)"""
        m = self.ban.minh if self.ban else None
        if kq.sach or cho is None or m is None or san is not self.cua.san or abs(san.now - self.now) > 1e-9 or abs(m.x - x) > 0.01 or abs(m.y - y) > 0.01: return
        M = self._mang(san, x, y); giu = self.cua.giu; t = M.thoat(x, y, giu, {i for i in range(ray.NO) if san.di[i] and san.sach_tu[i] < san.now})
        if t is None or t is ray.DO: t = M.thoat(x, y, giu)                  # khong toi duoc o sach (hoac chua tim xong): nut dung duoc canh o chay (chi de song, cua dat van tu xet)
        if t is None or t is ray.DO: return                                  # HET: _cuu_nguy hoi lai tren san gap; DO: khong them gi, cung khong coi la het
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
        def di(h, t, tt, them=""):
            o = int((t.d[-1].y + 4) // 40) * ray.COT + int(t.d[-1].x // 40) if t is not None and tt != HET else i0; rs.h_ray = h
            if self.now - rs.t_cuu > 0.5: self.sk("ray_gap", gio=round(self.ban.mau.gio, 2), tt=tt, o=i0, toi=o, huong=h, tru=len(tru), them=them)
            if t is not None and t.bac == 2 and t.du is not None and t.du < 0.03: self.mon.cuu()      # tuyen bac 2 du < 30 ms: moi phim co the deu da sat tia (C4); van di theo ray, nhung sap chay thi khien bat truoc nhu luc cuu
            rs.t_cuu = self.now; self.dang = ("cho", o); return QuyetDinh(h, False, "cho", o, (i0, o) if o != i0 else (i0,), (o,), 1, 0.0, False, suat, 0, "ray: lối sống trên sân gấp" if tt != DO else "ray: chưa tìm xong, giữ lối đang có", "ray_gap" + (":" + vi if vi else ""))
        if vi == "ray_bit" and "santhat" not in BO and (r := self._tuyen_that(x, y, giu)) is not None: return di(*r, CO, "san_that")
        while len(tru) < 3:                                                  # phim nao bi cua bac thi xin ray phim khac
            tt, h, t = rs.noi.phim(M, x, y, giu, None, tru); dau = dau or (tt, h, t)
            if tt == HET:
                if tru: rs.noi.bo()                                          # HET chi vi tru (N2): khong mang sang nhip sau
                break
            rs.phim = SimpleNamespace(k=(self.now, x, y, None, giu, id(san)), tru=frozenset(tru), tt=tt, h=h, h_ray=h, t=t, san=san)      # cho thuoc vet biet bac cua tuyen nay
            if h in tru: break
            if not self._ray_quet(san, M, x, y, giu, h): return di(h, t, tt)
            tru.add(h)
        if dau[0] != HET or len(tru):                                        # het luot xin ray ma chua HET that: tu thu HET CAC HUONG truoc khi dung do (Codex soi 1 #8)
            bit = None
            for h in dict.fromkeys((None, giu, 0, 1, 2, 3)):
                v_ = self._ray_quet(san, M, x, y, giu, h)
                if v_ == "vet" or v_ and bit is not None or not _song(M, x, y, giu, h, tran=120): continue
                if not v_: rs.noi.bo(); return di(h, None, CO, "thu_huong")
                bit = (h,)
            if bit: rs.noi.bo(); self.sk("ray_qua_cua", gio=round(self.ban.mau.gio, 2), o=i0, tt=dau[0], h=bit[0]); return di(bit[0], None, CO, "bit")      # moi phim con lai deu hong NEU co bom moi dung o truoc mat: chuyen chua xay ra, con song thi hon la dung do
        tt, h, t = dau
        rs.cuu = (h, t) if t is not None and t.cuu else None; rs.tt_gap = tt; return super()._cuu_nguy(x, y, giu, suat, v, vi)

    def _tuyen_that(self, x, y, giu):
        """NGOAI LE HEP cua cua "bom bit" (#53): phim cua tuyen ray chi bi bac vi GIA SU may tha them bom ngay truoc mat, tuyen do con song tren san THAT theo lich dang biet, va MOI phim khac (ke ca dung yen) deu CHAM TIA THAT -> di tiep; bac nua thi chac chan te hon (060749 giay 82,89 quay dau mat 0,02 s; 83,78 bo phim dung ma "toi diem it tia"). Con mot phim khac khong cham tia thi KHONG ap: cua bac nhu cu (#7, #39). Du duoi 30 ms thi khien bat truoc nhu luc cuu -> (phim, tuyen) | None"""
        p = self.rs.phim; t = p.t if p is not None else None; san = self.san
        if t is None or p.h is None or p.san is not san or p.k[1:3] != (x, y) or p.tt not in (CO, KHONG_TOI) or t.cuu or t.bi: return None
        M = self._mang(san, x, y)
        if self._ray_quet(san, M, x, y, giu, p.h) != "bit" or not all(self._ray_quet(san, M, x, y, giu, g) == "vet" for g in (None, 0, 1, 2, 3) if g != p.h): return None
        if (M.du(t, x, y) or 0.0) < 0.03: self.mon.cuu()
        rs = self.rs; rs.dem["san_that"] = rs.dem.get("san_that", 0) + 1
        if self.now - rs.t_that > 0.3: self.sk("ray_san_that", gio=round(self.ban.mau.gio, 2), o=o_cua(x, y), huong=p.h, px=(round(x, 1), round(y, 1)))
        rs.t_that = self.now; return p.h, t

    def _cuu_diem(self, x, y, giu, suat, v, vi=""):
        rs = self.rs
        if rs.bat and rs.cuu is not None:                                    # het loi that: tuyen cuu cua ray (it giay trong tia nhat)
            h, t = rs.cuu; i0 = o_cua(x, y); o = int((t.d[-1].y + 4) // 40) * ray.COT + int(t.d[-1].x // 40); return QuyetDinh(h, False, "cuu_nguy", o, (i0, o), (o,), 2, 0.0, False, suat, 0, "HẾT ĐƯỜNG: tuyến cứu theo ray", "het_duong" + (":" + vi if vi else ""))
        if rs.bat: self.sk("cuu_cu", gio=round(self.ban.mau.gio, 2), o=o_cua(x, y), vi=vi, ray=rs.tt_gap); rs.da_lai = False      # luoi cuoi: moi lan dung DEM LA LOI
        return super()._cuu_diem(x, y, giu, suat, v, vi)
