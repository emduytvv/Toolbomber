"""Cửa an toàn của não chuyên nghiệp = nao/cua.py + duyệt quả NỐI (biên đặt riêng, vẫn tính giờ nổ xấu nhất) + kiểm cụm bị kích sớm."""
import copy
from cua import Cua
from duong import phu_nho, gop


class CuaPro(Cua):
    def __init__(self, so, ts, tsp, tt): super().__init__(so, ts, tt); self.tsp = tsp

    san_thu = None; kq_thu = None
    def san_them(self, san, p, tp, tam):
        """bản sao nhẹ của `san` có thêm 1 bóng ĐỊCH thả ở ô p lúc tp (chặn đường + vùng nổ; p nằm trong tia sắp nổ thì nổ lây theo)"""
        s = copy.copy(san); s.khoang = list(san.khoang); s.sach_tu = list(san.sach_tu); s.bong = san.bong | {p}; so = self.so
        a = tp + so.no_sau_min - so.bien_no - self.ts["tre_server"] + self.ts["bot_bien_no"]; dai = 2 * so.bien_no + so.tia_song + 0.2
        for u, v in san.khoang[p]:
            if v > tp: a = min(a, max(u, tp)); break
        for c in phu_nho(san.luoi, p, tam)[0]: k = gop([list(z) for z in san.khoang[c]] + [[a, a + dai]]); s.khoang[c] = k; s.sach_tu[c] = k[-1][1]
        return s

    def _san(self, bt, lich, gap=False):
        """nhớ sân của lần thử gần nhất (đã có quả định đặt) để đếm ô thoát sau khi thả"""
        self.san_thu = super()._san(bt, lich, gap); return self.san_thu

    def duyet_don(self, x, y, h, suat):
        """như duyet_dat, cho phép thả lúc thân đã gần ra khỏi ô (nửa ô) và dư ít hơn -> (được, lý do, dư giây lớn nhất)"""
        ts = self.ts; cu = ts["bien_space"], ts["du_dat"]; ts["bien_space"], ts["du_dat"] = self.tsp["bien_space"], self.tsp["du_don"]
        try: ok, vi, kq = self.duyet_dat(x, y, h, suat)
        finally: ts["bien_space"], ts["du_dat"] = cu
        self.kq_thu = kq
        if not ok: return False, vi, 0.0
        return True, "", min(9.0, max(kq.du(j) for j in kq.sach))

    def gio_bi_kich(self, i):
        """địch gần có thể thả quả vào chỗ sắp nổ mà tia tới ô i: giờ sớm nhất cụm ở i bị kích (None nếu không)"""
        kh = self.san.khoang; som = None
        for p, t in self._may_gan().items():
            if kh[p] and kh[p][0][0] - self.now < 1.5 and i in phu_nho(self.san.luoi, p, t)[0] and (som is None or kh[p][0][0] < som): som = kh[p][0][0]
        return som
