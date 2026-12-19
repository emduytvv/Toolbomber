"""BẤM MÓN + BẢNG V, bản DUY NHẤT cho cả 2 não (CHOT: cấm chép). Đường bấm tính ở bam.py; file này gửi phím, khoá phím lúc mở bảng, và đóng bảng do NGƯỜI DÙNG lỡ mở.

    from bang_v import BamMon, CanhBang, doi_lop          # mon/ phải có trong sys.path (đặt SAU nao/)
    dk = doi_lop(dk)                                      # DieuKhien thường -> DieuKhienV: đang mở bảng thì nuốt lệnh đi / Space / món (mũi tên lúc đó chạy con trỏ)
    bm = BamMon(dk, sk);  bm.bam(mon, o_do, ctrl) -> "so" | "ctrl" | "bang" | None;  bm.ban = BOT đang mở bảng;  bm.huy() = nguy, đóng ngay (không tính là món xịt)
    cb = CanhBang(dk, chup, sk, bm);  cb.nhip(now, huong_nhan, di_duoc) -> True đúng 1 nhịp sau khi vừa đóng bảng người dùng mở: não nhả rồi giữ lại phím hướng từ đầu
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
    khoa = thu = False
    def huong(self, h, dao=False):
        if self.khoa or self.thu: self.giu = self.phim = None; return
        super().huong(h, dao)
    def space(self):
        if not self.khoa and not self.thu: super().space()
    def ctrl(self):
        if not self.khoa and not self.thu: self._nhap(CTRL, 0.045)
    def mon(self, o):
        if not self.khoa and not self.thu: super().mon(o)


def doi_lop(dk):
    """đổi lớp tại chỗ, gọi lại nhiều lần cũng được"""
    if type(dk) is DieuKhien: dk.__class__ = DieuKhienV
    return dk


class BamMon:
    def __init__(self, dk, sk=None): self.dk = doi_lop(dk); self.sk = sk or (lambda *a, **k: None); self.ban = False; self._huy = False; self.mon = None; self.gia = []; self.t = 0.0

    def bam(self, mon, o_do, ctrl=None):
        if self.ban or getattr(self.dk, "thu", False): return None
        c = cach_bam(mon, list(o_do), ctrl)
        if c is None: return None
        if c[0] == "so": self.dk.mon(c[1]); return "so"
        if c[0] == "ctrl": self.dk.ctrl(); return "ctrl"
        if self.dk.p is None: self.gia.append(mon); return "bang"          # diễn tập / phát lại: không có đường gửi phím
        self.ban = self.dk.khoa = True; self._huy = False; self.mon = mon; self.t = time.perf_counter(); p = self.dk.p; p.huong(None); self.dk.giu = self.dk.phim = None
        threading.Thread(target=self._chay, args=(p, c[1]), daemon=True).start(); return "bang"

    def huy(self): self._huy = True

    def _chay(self, p, phim):
        mo = xong = False; v, cho, mui, nghi, ct = GIO_BANG
        try:
            p.bam(V, v); mo = True; time.sleep(cho)
            for k in phim:
                if self._huy: return
                p.bam(k, mui); time.sleep(nghi)
            if self._huy: return
            p.bam(CTRL, ct); xong = True; time.sleep(0.012)
        finally:
            try:
                if mo and not xong: p.bam(V, v)                            # nguy / lỗi giữa chừng: đóng bảng
            finally: self.sk("bang_v", mon=self.mon, xong=xong, huy=self._huy, dai=round(time.perf_counter() - self.t, 3)); self.dk.khoa = False; self.ban = False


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
