"""NỀN CHUNG cho mọi món: tình thế, địch, vùng nổ, địch có kịp ra không. Không đọc game, không bấm, không có ngưỡng liều.

    tt = TinhThe(now=..., luoi=..., x=..., y=..., ...)          # não tự điền từ bộ nhớ mỗi nhịp
    vung(tt, ô, tầm, lúc) -> ({ô: giờ tia tới}, [ô bóng nổ theo])
    p_an(kip, dich) -> xác suất ăn vì không ra kịp (1 biến "dư", đúng cho cả boss lẫn máy);  p_vao(tt, dich, vùng) -> xác suất tự bước vào tia còn cháy
    kip(tt, dich, vùng, thấy_lúc) -> Kip(dinh, du, loi)          # dinh: ngay lúc tia tới nó còn trong vùng; du = giây nó còn thiếu (+) / thừa (−)
Ô = chỉ số hàng * 15 + cột (nao/duong.py). Giờ = giây máy, cùng đồng hồ với tt.now."""
import json, os, sys
from dataclasses import dataclass, field
from typing import NamedTuple
D = os.path.dirname(os.path.abspath(__file__)); NAO = os.path.join(D, "..", "nao")
if NAO not in sys.path: sys.path.append(NAO)
from duong import BEN, VEC, o_cua, tam_px
from kieu import COT as COT_
TS = json.load(open(os.path.join(D, "thong_so_mon.json"), encoding="utf-8")); MAI = 1e9


@dataclass
class Dich:
    """1 đối thủ. Khác nhau giữa boss / máy / người nằm HẾT ở đây, không có code riêng"""
    id: str; x: float; y: float; v: float; h: int = None               # px, px/s, hướng đang chạy (0 phải 1 trái 2 xuống 3 lên) hoặc None
    phan_xa: float = 0.15                                              # phản xạ thuần: giây từ lúc thấy bóng tới lúc bắt đầu chạy (thong_so_mon.json doi_thu)
    mien: float = 0.0                                                  # giờ máy hết khiên / bất tử (0 = không che)
    nhot: bool = False; thu: str = ""; keo: bool = False; mat: int = None; loai: str = "boss"      # mat: hướng đang QUAY MẶT kể cả khi đứng; loai: khoá trong thong_so_mon.json doi_thu; thu: đang cưỡi thú -> trúng chỉ mất thú
    @property
    def o(self): return o_cua(self.x, self.y)


@dataclass
class TinhThe:
    now: float; luoi: str; x: float; y: float; v: float                # mình
    h: int = None                                                      # hướng đang chạy (kể cả trớn); None = đứng yên
    suc: int = 2; suat: int = 1
    bong: dict = field(default_factory=dict)                           # {ô: (giờ nổ dự kiến, tầm, của mình?)}; Bóng điều khiển: giờ nổ = None
    xa_minh: frozenset = frozenset()                                   # ô các Bóng điều khiển của mình đang nằm
    bay: dict = field(default_factory=dict)                            # {ô: "pin" | "glue" | "net" | "banana"} mọi bẫy đang trên sàn
    tia: dict = field(default_factory=dict)                            # {ô: giờ tia tan}
    het_khien: float = 0.0                                             # giờ máy khiên mình tắt (0 = không có)
    tui: dict = field(default_factory=dict); dich: list = field(default_factory=list); ban: list = field(default_factory=list)      # ban = [(x, y)] nick mình khác
    vao_game: bool = True                                              # trận đang chạy (đếm ngược thì món bị từ chối)
    hien: dict = field(default_factory=dict)                           # {ô: giờ máy bóng ở đó HIỆN trong bộ nhớ}
    cho_space: frozenset = frozenset()                                 # ô vừa bấm Space mà bóng chưa hiện (~0,08 s): coi như đã có bóng
    # thêm trường mới thì thêm Ở CUỐI: não đóng băng gọi TinhThe theo thứ tự
    @property
    def o(self): return o_cua(self.x, self.y)
    @property
    def khien(self): return max(0.0, self.het_khien - self.now)
    def lech(self): cx, cy = tam_px(self.o); return max(abs(self.x - cx), abs(self.y - cy))
    def se_o(self, dt):
        """ô của tâm mình sau dt giây nếu còn trớn (không qua vật cản)"""
        if self.h is None: return self.o
        o = self.o; n = o_cua(self.x + VEC[self.h][0] * self.v * dt, self.y + VEC[self.h][1] * self.v * dt); return n if n == o or self.luoi[n] == "0" and n not in self.bong else o


class Kip(NamedTuple): dinh: bool; du: float; loi: int                 # loi = ô chạy ra (-1: không có lối)


def canh(luoi, o, tam, chan=()):
    """[(ô, cách)] chữ thập của 1 quả"""
    ra = [(o, 0)]
    for h in range(4):
        i = o
        for k in range(1, tam + 1):
            i = next((j for g, j in BEN[i] if g == h), None)
            if i is None or luoi[i] != "0": break
            ra.append((i, k))
    return ra


def vung(tt, o, tam, luc):
    """quả ở ô o nổ lúc `luc`, kéo theo mọi bóng nằm trong tia, KỂ CẢ Bóng điều khiển chưa kích (giờ nổ None). Đo 19/12 bằng do_lay.py, 209 bản ghi, 352 quả điều khiển:
    3 quả nằm trong chữ thập của bom khác lúc bom đó nổ, cả 3 nổ theo ngay (121026 giây 7,29; 130544 giây 17,39; 133011 giây 14,68), 0 quả nằm trong tia mà không nổ"""
    ra = {}; hang = [(o, tam, luc)]; da = {o}; theo = []
    while hang:
        i, s, t = hang.pop(0)
        for j, k in canh(tt.luoi, i, s):
            g = t + max(0, k - 1) * TS["lan_tia"]
            if g < ra.get(j, MAI): ra[j] = g
            b = tt.bong.get(j)
            if b and j not in da and (b[0] is None or b[0] > g): da.add(j); theo.append(j); hang.append((j, b[1], g))
    return ra, theo


def kip(tt, d, v, thay, cam=()):
    """địch `d` thấy quả lúc `thay`: chạy ra khỏi vùng v kịp không. Còn đứng trong vùng lúc tia TỚI ô nó thì dính. Bóng đang nằm chặn đường; `cam` = ô nó không trú được"""
    o = d.o
    if o not in v:                                                     # ngoài vùng: chỉ dính nếu đang chạy thẳng vào
        return Kip(False, o_xa(v, o), o)
    ra_di = max(thay + d.phan_xa, tt.now); cx, cy = tam_px(o); gio = {o: -MAI}; hang = [(o, 0)]; tot = None
    while hang:                                                        # gio[ô] = lần trễ xấu nhất trên đường tới đó: (giờ tâm nó rời ô trước) - (giờ tia tới ô trước)
        i, b = hang.pop(0)
        if b > 8: continue
        for h, j in BEN[i]:
            if j in gio or tt.luoi[j] != "0" or j in tt.bong: continue
            lech = (d.x - cx) * VEC[h][0] + (d.y - cy) * VEC[h][1] if b == 0 else 0.0; t = ra_di + max(0.0, (b + 1) * 40 - 20 - (lech if b == 0 else 0.0)) / max(d.v, 1.0)
            gio[j] = max(gio[i], t - v[i])
            if j not in v and j not in cam: tot = (gio[j], j) if tot is None or gio[j] < tot[0] else tot
            elif j in v: hang.append((j, b + 1))
    if tot is None: return Kip(True, MAI, -1)
    return Kip(tot[0] > 0, tot[0], tot[1])


def noi_suy(b, s):
    if s <= b[0][0]: return b[0][1]
    for (a, x), (c, y) in zip(b, b[1:]):
        if s <= c: return x + (y - x) * (s - a) / (c - a)
    return b[-1][1]


def p_an(k, d):
    """xác suất đòn ăn địch `d` vì nó KHÔNG RA KỊP; k = Kip của nó. Ngoài vùng: 0 (xem p_vao). Để CHẤM; não tự đặt ngưỡng"""
    if d.o == k.loi: return 0.0                                        # đang ở ngoài vùng
    return (0.97 if k.loi < 0 else noi_suy(TS["con_trong"], d.phan_xa - k.du)) * TS["an_neu_con"]


def p_vao(tt, d, v):
    """xác suất địch đang NGOÀI vùng lúc nổ tự bước vào tia còn cháy rồi dính (boss hay vậy, máy Cực khó thì không)"""
    c = TS["doi_thu"][d.loai]["vao"]; o = d.o
    if o in v: return 0.0
    ke = [(h, j) for h, j in BEN[o] if j in v]
    if ke: return c["mat"] if any(h == d.mat for h, _ in ke) else c["khac"]
    thay = {o}; lop = [o]
    for b in (1, 2, 3, 4):
        moi = []
        for a in lop:
            for _, j in BEN[a]:
                if j in v: return 0.0 if b > 4 else c["xa2_chay" if d.h is not None else "xa2_dung"] if b == 2 else c["xa3"]
                if j not in thay and tt.luoi[j] == "0" and j not in tt.bong: thay.add(j); moi.append(j)
        lop = moi
    return 0.0


def o_xa(v, o): return -min((abs(o % 15 - i % 15) + abs(o // 15 - i // 15) for i in v), default=99) * 0.2


def trong(tt, d, luc):
    """địch không dính được lúc `luc`: khiên / bất tử, hoặc đang bị nhốt sẵn"""
    return d.nhot or d.mien > luc


def ban_trong(tt, v):
    """nick mình khác đang đứng trong vùng"""
    return any(o_cua(x, y) in v for x, y in tt.ban)


def ra_khoi(tt, v, o=None):
    """(giây ngắn nhất để MÌNH ra khỏi vùng, ô tới) ; (9, -1) = không ra được"""
    o0 = tt.o if o is None else o
    if o0 not in v: return 0.0, o0
    cx, cy = tam_px(o0); thay = {o0}; lop = [o0]
    for b in range(1, 8):
        moi = []
        for a in lop:
            for h, j in BEN[a]:
                if j in thay or tt.luoi[j] != "0" or j in tt.bong or tt.bay.get(j) == "glue" or tt.tia.get(j, 0) > tt.now + b * 40 / tt.v: continue      # Keo là ô tránh của MỌI nick mình
                thay.add(j); moi.append(j)
                if j not in v: lech = (tt.x - cx) * VEC[h][0] + (tt.y - cy) * VEC[h][1] if b == 1 else 0.0; return max(0.0, (b * 40 - 3 - lech) / tt.v), j
        lop = moi
    return 9.0, -1
