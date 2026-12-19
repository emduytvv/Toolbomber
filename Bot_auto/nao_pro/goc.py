"""CHẤM CHỖ THẢ GỐC = lợi ích dự kiến của cả vòng nối ~2,6 s sau. Không đọc game, không bấm.

    z = Luoi.lay(luoi); p = z.lan([(ô địch, hướng | None, px/s, trọng số)], giay); z.diem(p, o, tam) -> tổng xác suất máy dính dự kiến nếu thả gốc ở ô o
p = phân bố địch sau `giay` (lan truyền từng bước 40 px: đi thẳng / rẽ / quay đầu / đứng lại theo mon/vong.DI).
Bảng goc_bang.json[trên tia gốc? + số lối thoát của ô địch][cách gốc mấy ô]: lúc đó địch ở ô này thì vòng nối TỐT NHẤT làm nó khó ra thêm bao nhiêu (tính từ ~20.000 bàn thật, do/goc_bang.py).
Đo 41 trận (do/goc_*.py): ô gốc bản cũ chọn đáng 0,23, bằng chọn bừa một ô tới được (0,24); cách này 0,35-0,37; biết trước tương lai 0,93."""
import json, os
import numpy as np
from duong import BEN
from nap_mon import nap_mon
vong = nap_mon("vong")[0]
BANG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "goc_bang.json"))); N = 195
DEN = np.array([[next((j for g, j in BEN[i] if g == a), i) for a in range(4)] for i in range(N)])
TU = [np.nonzero(DEN[:, a] != np.arange(N))[0] for a in range(4)]; TOI = [DEN[TU[a], a] for a in range(4)]      # đi hướng a từ ô TU sang ô TOI (mỗi ô đích đúng 1 ô nguồn); mép bàn bỏ ra ngoài
CACH = np.array([[abs(a % 15 - b % 15) + abs(a // 15 - b // 15) for b in range(N)] for a in range(N)])
_B = np.zeros((2, 5, 40))
for _k, _v in BANG.items(): _B[int(_k[0]), int(_k[1]), 1:10] = _v; _B[int(_k[0]), int(_k[1]), 10] = _v[8]


class Luoi:
    nho = {}

    @classmethod
    def lay(c, luoi):
        z = c.nho.get(luoi)
        if z is None:
            if len(c.nho) > 40: c.nho.clear()
            z = c.nho[luoi] = c(luoi)
        return z

    def __init__(self, luoi):
        re_, quay, dung = vong.DI[:3]; self.luoi = luoi; self.trong = np.frombuffer(luoi.encode(), np.uint8) == 48; mo = self.trong[DEN] & (DEN != np.arange(N)[:, None]); W = np.zeros((N, 5, 5)); W[:, :, 4] = dung
        for h in range(5):
            for a in range(4): W[:, h, a] = mo[:, a] * (1.0 if a == h else quay if h < 4 and a == h ^ 1 else re_)
        self.W = W / W.sum(2, keepdims=True); self.loi = np.clip(mo.sum(1), 1, 4); self.K = {}

    def lan(self, dich, giay, he=0.8):
        """he: quãng đi thật ngắn hơn tốc x giờ (đứng, vướng)"""
        p = np.zeros((N, 5))
        if not dich: return p[:, 0]
        nhom = {}
        for d in dich: nhom.setdefault(int(round(giay * he * d[2] / 40)), []).append(d)
        return sum(self._lan(ds, n) for n, ds in nhom.items())              # mỗi máy đi theo tốc của nó

    def _lan(self, dich, n):
        p = np.zeros((N, 5))
        for o, h, _, g in dich: p[o, 4 if h is None else h] += g
        for _ in range(n):
            q = (p[:, :, None] * self.W).sum(1); p = np.zeros((N, 5)); p[:, 4] = q[:, 4]
            for a in range(4): p[TOI[a], a] = q[TU[a], a]
        return p.sum(1)

    def diem(self, p, o, tam):
        k = self.K.get((o, tam))
        if k is None:
            G = vong.phu(self.luoi, o, tam); tia = np.array([G >> e & 1 for e in range(N)]); k = self.K[o, tam] = _B[tia, self.loi, CACH[o]] * self.trong; k[o] = 0.0
        return float(p @ k)
