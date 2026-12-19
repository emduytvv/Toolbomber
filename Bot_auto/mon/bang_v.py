"""BẤM MÓN + BẢNG V, bản DUY NHẤT cho cả 2 não (CHOT: cấm chép). Đường bấm tính ở bam.py; file này gửi phím, khoá phím lúc mở bảng, và đóng bảng do NGƯỜI DÙNG lỡ mở.

    from bang_v import BamMon, CanhBang, doi_lop          # mon/ phải có trong sys.path (đặt SAU nao/)
    dk = doi_lop(dk)                                      # DieuKhien thường -> DieuKhienV: đang mở bảng thì nuốt lệnh đi / Space / món (mũi tên lúc đó chạy con trỏ)
    bm = BamMon(dk, sk);  bm.bam(mon, o_do, ctrl) -> "so" | "ctrl" | "bang" | None;  bm.ban = BOT đang mở bảng;  bm.huy() = nguy, đóng ngay (không tính là món xịt)
    cb = CanhBang(dk, chup, sk, bm);  cb.nhip(now, huong_nhan, di_duoc) -> True đúng 1 nhịp sau khi vừa đóng bảng người dùng mở: não nhả rồi giữ lại phím hướng từ đầu
    noi_vong(v, dang_don=..., ngung=..., gom=...)         # 1 DÒNG cuối __init__ của vòng chơi mỗi não (v có .nao .vp .dk .bm): lo hết các việc dưới đây
      - bảng V đang mở thì nao._dat trả (0, False, "bang_v_mo"): KHÔNG ghi đã đặt, không cập nhật giờ gốc; đóng xong nhịp sau tự tính lại (19/12: 16/511 rồi 35/904 lệnh đặt của BLUEE mất Space)
      - không mở bảng V khi vừa bấm Space / Đinh / Bóng điều khiển / Phi tiêu / Keo mà chưa hiện, hoặc khi dang_don() đúng (não báo: đang dở đòn, còn quả điều khiển chờ kích). Kim lúc bị nhốt thì luôn được
      - Radar / Kính / Sâm bấm mà số trong túi không giảm: giãn dần 0,7 - 1,4 - 2,8 s (131100: 13 lần bấm Radar vô ích trong 4,2 s)
      - Kính soi bấm qua bảng V vẫn mở được cửa nhận kết quả của vp.mon_thung
      - ngung() đúng (trận đã ngã ngũ, boss chết): thôi bấm Radar / Kính / Sâm. Đo 24 trận boss 19/12: 15 / 15 lần bấm Radar sau khi boss chết không ăn, trước đó 55 / 55 ăn
      - gom=("ginseng", "radar", "scanner"): não bấm món ĐẦU qua bảng V thì các món sau (còn trong túi, nằm ở bảng V, chưa bấm lần nào) được bấm liền trong CÙNG một lần khoá phím,
        không chờ từng món. Đo: 22 / 22 lần mở bảng cách lần trước 13-49 ms đều ăn. 3 lần khoá rải 1,0-1,4 s đầu trận còn 1 lần ~0,7 s. Món chưa tới lượt mà bị huỷ: báo "bang_v" xong=False như thường
Sự kiện chung: "bang_v" {mon, xong, huy, dai} mỗi lần BOT mở bảng; "bang_v_dong" {diem} khi đóng bảng NGƯỜI DÙNG mở.
KHÔNG bấm Enter (bảng chưa mở thì Enter mở ô chat). V là phím bật / tắt: không bấm mù để đóng, phải nhìn ảnh chắc là bảng đang mở."""
import os, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__)); NAO = os.path.join(D, "..", "nao")
for p in (NAO, D):
    if p not in sys.path: sys.path.append(p)
from giu_phim import DieuKhien
from bam import GIO_BANG, cach_bam
V, CTRL = 9, 59


class DieuKhienV(DieuKhien):
    """khoa: BOT đang mở bảng V; thu: đang nhả phím thử xem người dùng có bấm không. Cả 2 lúc đều nuốt lệnh đi + Space + món"""
    khoa = thu = False; t_space = -9.0; nuot_space = 0                     # nuot_space phải luôn = 0: lệnh đặt mà phím bị nuốt thì não ghi sai sổ
    @property
    def ban_v(self): return self.khoa or self.thu
    def huong(self, h, dao=False):
        if self.khoa or self.thu: self.giu = self.phim = None; return
        super().huong(h, dao)
    def space(self):
        if self.khoa or self.thu: self.nuot_space += 1; return False
        self.t_space = time.perf_counter(); super().space(); return True
    def ctrl(self):
        if not self.khoa and not self.thu: self._nhap(CTRL, 0.045)
    def mon(self, o):
        if not self.khoa and not self.thu: super().mon(o)


def doi_lop(dk):
    """đổi lớp tại chỗ, gọi lại nhiều lần cũng được"""
    if type(dk) is DieuKhien: dk.__class__ = DieuKhienV
    return dk


CHO_HIEN = {"pin": 0.2, "remote": 0.45, "dart": 0.2, "glue": 0.2}; CHO_SPACE = 0.12      # s sau khi bấm mà chưa được mở bảng V: ĐK hiện sau ~0,1 s rồi còn phải chạy ra (131718 86,53: V mở 0,025 s sau khi thả ĐK, đứng chôn chân)
GIAN = ("radar", "scanner", "ginseng"); LUI = (0.0, 0.7, 1.4, 2.8)      # món thụ động: lần bấm thứ n liền nhau không ăn thì đợi ngần này mới cho bấm nữa
GOM_NGHI = 0.015                                                       # s nghỉ thêm giữa 2 món bấm liền (sau 12 ms sẵn có): khe ngắn nhất đã đo ăn là 13 ms


class BamMon:
    dang_don = None                                                    # hàm não đưa vào: đang dở đòn / còn Bóng điều khiển chờ kích -> khoan mở bảng V
    ngung = None                                                       # hàm não đưa vào: trận đã ngã ngũ -> thôi bấm món thụ động
    gom = ()                                                           # món thụ động bấm liền đầu trận trong 1 lần khoá phím (xem đầu file)
    def __init__(self, dk, sk=None): self.t_mon = {}; self.hut = {}; self.tui = {}; self.huy_kinh = False; self.dk = doi_lop(dk); self.sk = sk or (lambda *a, **k: None); self.ban = False; self._huy = False; self.mon = None; self.gia = []; self.t = 0.0; self.vua_gom = []

    def bam(self, mon, o_do, ctrl=None):
        if self.ban or getattr(self.dk, "thu", False) or mon in GIAN and self.ngung is not None and self.ngung(): return None
        c = cach_bam(mon, list(o_do), ctrl)
        if c is None or not self.duoc_thu(mon) or c[0] == "bang" and mon != "needle" and not self.duoc_mo(): return None
        self._nho(mon)
        if c[0] == "so": self.dk.mon(c[1]); return "so"
        if c[0] == "ctrl": self.dk.ctrl(); return "ctrl"
        if self.dk.p is None: self.gia.append(mon); return "bang"          # diễn tập / phát lại: không có đường gửi phím
        chuoi = [(mon, c[1])]
        if self.gom and mon == self.gom[0]:
            for m in self.gom[1:]:
                k = cach_bam(m, list(o_do), ctrl)
                if k and k[0] == "bang" and self.tui.get(m, 0) > 0 and m not in self.t_mon: self._nho(m); chuoi.append((m, k[1])); self.vua_gom.append(m)
        self.ban = self.dk.khoa = True; self._huy = False; self.mon = mon; self.t = time.perf_counter(); p = self.dk.p; p.huong(None); self.dk.giu = self.dk.phim = None
        threading.Thread(target=self._chay, args=(p, chuoi), daemon=True).start(); return "bang"

    def huy(self): self._huy = True

    def duoc_mo(self):
        """lúc này mở bảng V được không (chỉ xét chuyện đang dở tay; chỗ đứng có sạch không là việc của não)"""
        now = time.perf_counter()
        return not (self.ban or getattr(self.dk, "thu", False) or now - getattr(self.dk, "t_space", -9.0) < CHO_SPACE or any(now - self.t_mon.get(m, -9.0) < t for m, t in CHO_HIEN.items()) or self.dang_don is not None and self.dang_don())

    def theo(self, tui):
        """mỗi nhịp: túi vơi đi = món đã ăn"""
        if not tui: return                                             # nhịp chưa đọc được túi
        for m in list(self.hut):
            if tui.get(m, 0) < self.hut[m][1]: del self.hut[m]
        self.tui = tui

    def duoc_thu(self, mon):
        h = self.hut.get(mon); return h is None or time.perf_counter() - self.t_mon.get(mon, -9.0) >= LUI[min(h[0] - 1, len(LUI) - 1)]

    def _nho(self, mon):
        self.t_mon[mon] = time.perf_counter()
        if mon in GIAN and mon in self.tui: self.hut[mon] = (self.hut.get(mon, (0,))[0] + 1, self.tui[mon])

    def _chay(self, p, chuoi):
        con = list(chuoi)
        try:
            while con and not self._huy:
                mon, phim = con.pop(0); self.mon = mon; t = time.perf_counter(); xong = False
                try: xong = self._mot(p, phim)
                finally: self._bao(mon, xong, t)
                if not xong: break
                if con: time.sleep(GOM_NGHI)
        finally:
            try:
                for mon, _ in con: self._bao(mon, False, time.perf_counter())      # món gom chưa tới lượt: chưa bấm, não bấm lại sau
            finally: self.dk.khoa = False; self.ban = False

    def _mot(self, p, phim):
        """V -> mũi tên -> Ctrl cho 1 món -> đã bấm Ctrl chưa. Nguy / lỗi giữa chừng: đóng bảng"""
        mo = xong = False; v, cho, mui, nghi, ct = GIO_BANG
        try:
            p.bam(V, v); mo = True; time.sleep(cho)
            for k in phim:
                if self._huy: return False
                p.bam(k, mui); time.sleep(nghi)
            if self._huy: return False
            p.bam(CTRL, ct); xong = True; time.sleep(0.012); return True
        finally:
            if mo and not xong: p.bam(V, v)

    def _bao(self, mon, xong, t):
        if not xong: self.hut.pop(mon, None); self.t_mon.pop(mon, None); self.huy_kinh |= mon == "scanner"      # chưa bấm món: không phải hụt
        self.sk("bang_v", mon=mon, xong=xong, huy=self._huy, dai=round(time.perf_counter() - t, 3))


def noi_vong(v, dang_don=None, ngung=None, gom=()):
    """bọc ngoài 1 vòng chơi (VongBoss / VongPro): xem đầu file. Gọi nhiều lần cũng chỉ bọc 1 lần"""
    if getattr(v, "_da_noi_v", False): v.bm.dang_don = dang_don or v.bm.dang_don; v.bm.ngung = ngung or v.bm.ngung; v.bm.gom = tuple(gom) or v.bm.gom; return v
    v._da_noi_v = True; nao, vp, dk, bm = v.nao, v.vp, v.dk, v.bm; bm.dang_don = dang_don; bm.ngung = ngung; bm.gom = tuple(gom); dat0, vp0, xl0 = nao._dat, vp.nhip, v.xu_ly

    def dat(*a, **k): return (0, False, "bang_v_mo") if getattr(dk, "ban_v", False) else dat0(*a, **k)

    def vp_nhip(qd, ban, o_do, tui, now, soi=()):
        n = vp.lan.get("scanner", 0); o = vp0(qd, ban, o_do, tui, now, soi)
        if vp.lan.get("scanner", 0) > n and vp.t_soi is None: vp.soi_truoc, vp.t_soi = tuple(soi), now
        return o

    def xu_ly(s, *a, **k):
        bm.theo(s.get("tui") or {})
        while bm.vua_gom:                                                # món bấm gom theo món đầu: ghi vào sổ của vp như chính não vừa bấm (Kính: mở cửa nhận kết quả từ lúc này)
            mon = bm.vua_gom.pop(0); vp.t_bam[mon] = s["t"]; vp.lan[mon] = vp.lan.get(mon, 0) + 1
            if mon == "scanner" and vp.t_soi is None: vp.soi_truoc, vp.t_soi = tuple(s.get("soi") or ()), s["t"]
        if bm.huy_kinh: bm.huy_kinh = False; vp.t_soi = None             # mở bảng bị huỷ trước khi bấm Kính: lần sau bấm lại
        if vp.t_soi is not None and "scanner" in bm.hut and s["t"] - vp.t_soi > 1.5: vp.t_soi = None      # bấm rồi mà túi không vơi: Kính chưa ăn, cho bấm lại
        return xl0(s, *a, **k)
    nao._dat, vp.nhip, v.xu_ly = dat, vp_nhip, xu_ly
    for ten in ("yen_de_mo_bang", "yen_bang"):
        if hasattr(nao, ten): setattr(nao, ten, (lambda goc: lambda: bm.duoc_mo() and goc())(getattr(nao, ten)))
    return v


class CanhBang:
    """người dùng mở cửa sổ game rồi bấm V xem đồ: mũi tên chỉ chạy con trỏ, nhân vật đứng im tới chết (san_boss 115418: đứng 8 s rồi gục). Dấu hiệu: bot giữ hướng mà game nhận (0, 0) quá CHO s.
    Lúc đó mới chụp (luồng riêng, không chặn nhịp chơi), khớp mẫu ô X giữa bảng mới bấm V. chup() -> ảnh BGR cỡ 800x632 | None"""
    CHO, CACH, NGUONG = 0.3, 0.5, 0.85                                     # mẫu: bảng mở >= 0,95; 8.300 ảnh khác <= 0,62
    _mau = None

    def __init__(self, dk, chup, sk=None, bm=None): self.dk = dk; self.chup = chup; self.sk = sk or (lambda *a, **k: None); self.bm = bm; self.t = None; self.t_soi = -9.0; self.dang = self._xong = False

    def nhip(self, now, huong_nhan, di_duoc=True, giu=None):
        """di_duoc: trận đang chạy, mình không bị nhốt / gục; giu: có đang giữ hướng không (mặc định xem dk.phim)"""
        if self._xong: self._xong = False; self.t = None; return True
        dk = self.dk; bot = (self.bm is not None and self.bm.ban) or getattr(dk, "khoa", False) or getattr(dk, "thu", False)
        if bot or not di_duoc or dk.p is None or huong_nhan is None or tuple(huong_nhan) != (0, 0) or not (dk.phim is not None if giu is None else giu): self.t = None; return False      # bảng do BOT mở: BamMon tự lo
        self.t = self.t if self.t is not None else now
        if now - self.t > self.CHO and now - self.t_soi > self.CACH and not self.dang: self.t_soi = now; self.dang = True; threading.Thread(target=self._soi, daemon=True).start()
        return False

    @classmethod
    def diem(cls, a):
        """độ khớp mẫu bảng V đang mở trong ảnh (0..1)"""
        import cv2
        if cls._mau is None: cls._mau = cv2.imread(os.path.join(D, "mau", "bang_v_x.png"))
        return float(cv2.matchTemplate(a[60:600], cls._mau, cv2.TM_CCOEFF_NORMED).max())

    def _soi(self):
        try:
            a = self.chup(); d = self.diem(a) if a is not None else 0.0
            if d > self.NGUONG and not (self.bm is not None and self.bm.ban): self.dk.p.bam(V, GIO_BANG[0]); self.sk("bang_v_dong", diem=round(d, 2)); time.sleep(0.15); self._xong = True
        finally: self.dang = False
