"""Cửa an toàn của não chuyên nghiệp = nao/cua.py + duyệt quả NỐI (biên đặt riêng, vẫn tính giờ nổ xấu nhất) + kiểm cụm bị kích sớm."""
from cua import Cua, BanThem, TamThem, bong_gia
from duong import phu_nho
from kieu import Khoang
from nguy_pro import tinh
from tam import TamBong


class CuaPro(Cua):
    def __init__(self, so, ts, tsp, tt): super().__init__(so, ts, tt); self.tsp = tsp

    def _lich(self, them=()):
        """chép cua.Cua._lich, dùng nguy_pro.tinh (đã sửa lỗi báo thiếu)"""
        ban, tam, now = self.ban, self.tam, self.now; gia = {}; tb = {}
        for n, (i, t, s) in enumerate(self.cho + list(them)): gia[-10 - n] = bong_gia(-10 - n, i, t); tb[-10 - n] = TamBong(-10 - n, (), s, "minh", True, s, None, True)
        bt = BanThem(ban, gia, now); lich = tinh(bt, TamThem(tam, tb), self.so, now)
        for x in ban.tia:
            hien = now - ((0.48 if x.loai == 0 else self.so.tia_song_con) - x.con)
            lich.them((x.c, x.r), Khoang(now, max(now, hien + self.so.tia_song) + self.so.bien_tan, -1, "tia_that", True))
        return bt, lich

    san_thu = None
    def _san(self, bt, lich, gap=False):
        """nhớ sân của lần thử gần nhất (đã có quả định đặt) để đếm ô thoát sau khi thả"""
        self.san_thu = super()._san(bt, lich, gap); return self.san_thu

    def duyet_don(self, x, y, h, suat):
        """như duyet_dat, cho phép thả lúc thân đã gần ra khỏi ô (nửa ô) và dư ít hơn -> (được, lý do, dư giây lớn nhất)"""
        ts = self.ts; cu = ts["bien_space"], ts["du_dat"]; ts["bien_space"], ts["du_dat"] = self.tsp["bien_space"], self.tsp["du_don"]
        try: ok, vi, kq = self.duyet_dat(x, y, h, suat)
        finally: ts["bien_space"], ts["du_dat"] = cu
        if not ok: return False, vi, 0.0
        return True, "", min(9.0, max(kq.du(j) for j in kq.sach))

    def gio_bi_kich(self, i):
        """địch gần có thể thả quả vào chỗ sắp nổ mà tia tới ô i: giờ sớm nhất cụm ở i bị kích (None nếu không)"""
        kh = self.san.khoang; som = None
        for p, t in self._may_gan().items():
            if kh[p] and kh[p][0][0] - self.now < 1.5 and i in phu_nho(self.san.luoi, p, t)[0] and (som is None or kh[p][0][0] < som): som = kh[p][0][0]
        return som
