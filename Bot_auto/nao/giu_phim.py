"""Giữ phím hướng LIÊN TỤC (CHOT 5): luôn >= 1 phím, bấm phím mới trước rồi mới nhả phím cũ (do_dac/phim.py làm đúng thứ tự đó).

    chon_huong(ts, san, v, x, y, dich_ke, giu)     -> hướng để tới ô kề dich_ke (hoặc về tâm ô đang đứng)
    huong_tru(ts, san, v, x, y, giu)               -> hướng khi cần ở yên 1 ô: ép tường cứng > lắc trong ô > ép vật không dịch được
    toi_diem(x, y, px, py, giu)                    -> cứu nguy: tới 1 ĐIỂM rồi lắc quanh đó
    DieuKhien(pid | None, ghi).huong(h) / .space() / .mon(o)      pid None = không gửi gì (chế độ xem)
Hướng: 0 phải, 1 trái, 2 xuống, 3 lên.
"""
import os, sys, time
from duong import BEN, VEC, NGUOC, o_cua, o_, tam_px
from kieu import COT, HANG
MA_PHIM = (124, 123, 125, 126)                                   # khớp do_dac/phim.py
PHIM_O = {1: 83, 2: 84, 3: 85, 4: 86, 5: 87, 6: 88, 7: 89, 8: 91}  # ô vật phẩm 1-8 = bàn phím số (KEYS.md)


def chon_huong(ts, v, x, y, j, giu=None):
    """về giữa hành lang trước (lệch <= lech_re) rồi mới rẽ; tính theo vị trí lúc phím ăn"""
    if giu is not None: x += VEC[giu][0] * v * ts["du_doan"]; y += VEC[giu][1] * v * ts["du_doan"]
    jx, jy = tam_px(j); dx, dy = jx - x, jy - y; c, r = o_(o_cua(x, y)); jc, jr = o_(j); lech = ts["lech_re"]
    hx, hy = (0 if dx > 0 else 1), (2 if dy > 0 else 3)
    if jc != c and jr == r: return hy if abs(dy) > lech + 4 * (giu == hx) else hx      # đã rẽ rồi thì nới 4 px: khỏi nhảy qua lại giữa 2 phím ở sát ngưỡng
    if jr != r and jc == c: return hx if abs(dx) > lech + 4 * (giu == hy) else hy
    return hx if abs(dx) >= abs(dy) else hy


def _vat(san, i, h):
    """thứ kề ô i theo hướng h: '0' trống, '1' cứng / mép bàn, '2' thùng, 'b' bóng"""
    j = next((j for d, j in BEN[i] if d == h), None)
    return "1" if j is None else ("b" if j in san.bong else san.luoi[j])


def huong_tru(ts, san, v, x, y, giu=None):
    i = o_cua(x, y); cx, cy = tam_px(i); ex, ey = x - cx, y - cy; lech = ts["lech_re"]; vat = [_vat(san, i, h) for h in range(4)]
    if giu is not None: ex += VEC[giu][0] * v * ts["du_doan"]; ey += VEC[giu][1] * v * ts["du_doan"]
    tuong = [h for h in range(4) if vat[h] == "1"]
    if giu is not None and giu in tuong and abs(ey if giu < 2 else ex) <= lech + 3: return giu       # đang ép tường, chưa lệch tới mức trượt: giữ nguyên
    if abs(ex) > lech + 4 or abs(ey) > lech + 4:                                 # lệch nhiều: về tâm đã (ép tường lúc lệch >= 10 px bị trượt sang làn bên)
        return (1 if ex > 0 else 0) if abs(ex) >= abs(ey) else (3 if ey > 0 else 2)
    if tuong: return tuong[0]
    for h in (range(4) if giu is None else (giu, 0, 1, 2, 3)):                   # ép thùng không dịch được: đỡ phải lắc qua lại
        if vat[h] == "2":
            j = next(j for d, j in BEN[i] if d == h)
            if _vat(san, j, h) != "0": return h
    for a, b in ((0, 1), (3, 2)):                                                # lắc ngang trước; dọc thì lắc về phía TRÊN (vùng trúng lấn từ dưới lên)
        e = ex if a == 0 else -ey; ra, rb = vat[a] == "0" and a != 2, vat[b] == "0" and b != 2
        if not ra and not rb: continue
        tam = 0 if ra and rb else (ts["lac"] if ra else -ts["lac"])
        if giu == a: return b if e > tam + ts["lac"] else a
        if giu == b: return a if e < tam - ts["lac"] else b
        return a if e < tam else b
    return next((h for h in range(4) if vat[h] == "b"), giu if giu is not None else 0)


def toi_diem(v, ts, x, y, px, py, giu=None):
    if giu is not None: x += VEC[giu][0] * v * ts["du_doan"]; y += VEC[giu][1] * v * ts["du_doan"]
    dx, dy = px - x, py - y
    return (0 if dx > 0 else 1) if abs(dx) >= abs(dy) else (2 if dy > 0 else 3)


class DieuKhien:
    def __init__(self, pid=None, ghi=None):
        self.giu = self.phim = None; self.p = None
        if pid is not None:
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "do_dac"))
            from phim import Phim
            self.p = Phim(pid, ghi=ghi)
        self.t_len = []                                                          # [(giờ, mã)] phím nhấn ngắn chờ nhả (không ngủ trong vòng lặp)

    def huong(self, h, dao=False):
        """h = hướng muốn ĐI; dao = đang bị nguyền đảo phím: gửi phím ngược lại"""
        ph = h if h is None or not dao else NGUOC[h]
        if ph != self.phim and self.p: self.p.huong(None if ph is None else MA_PHIM[ph])
        self.phim = ph; self.giu = h

    def _nhap(self, ma, giu=0.05):
        if self.p: self.p.xuong(ma); self.t_len.append((time.perf_counter() + giu, ma))

    def space(self): self._nhap(49)
    def mon(self, o): self._nhap(PHIM_O[o], 0.06)

    def nhip(self):
        """nhả các phím nhấn ngắn đã đủ giờ"""
        now = time.perf_counter()
        for t, ma in self.t_len:
            if now >= t: self.p.len(ma)
        self.t_len = [(t, ma) for t, ma in self.t_len if now < t]

    def nha_het(self):
        self.giu = self.phim = None; self.t_len = []
        if self.p: self.p.nha_het()

    def dong(self):
        if self.p: self.p.dong()
