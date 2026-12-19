"""BỘ KIỂM của di_dung.py (không đụng game).   python kiem_di_dung.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from types import SimpleNamespace as NS
from di_dung import ChongKet, diem_truot, giu_tam, truot
from kiem_mon import HONG, O, luoi, xem
from nen_mon import VEC, o_cua, tam_px
PHAI, TRAI, XUONG, LEN = 0, 1, 2, 3
def san(*dat, bong=(), khoang=None): return NS(luoi=luoi(*dat), bong={O(*b) for b in bong}, khoang=khoang or [()] * 195)


def game(s, x, y, h, q):
    """bàn giả: đi q px theo hướng h, có trượt làn đúng số đo"""
    if h is None: return x, y
    g = truot(s, x, y, h); x1, y1 = diem_truot(s, x, y, h, q)
    if g is None and (abs(x - x1) + abs(y - y1) > 0): i = o_cua(x, y); cx, cy = tam_px(i)
    return x1, y1


CH = san((6, 5, "1"))                                            # ô (6,5) chặn, mình ở (5,5)
xem("trượt: ép ngang lệch XUỐNG 1 px là trượt xuống", truot(CH, 220, 221, PHAI) == XUONG)
xem("trượt: lệch LÊN 5 px thì không; đúng tâm thì không", truot(CH, 220, 215, PHAI) is None and truot(CH, 220, 220, PHAI) is None)
xem("trượt: ép dọc lệch 3 px không, 6 px có", truot(san((5, 6, "1")), 223, 220, XUONG) is None and truot(san((5, 6, "1")), 226, 220, XUONG) == PHAI)
xem("trượt: làn bên hoặc ô chéo bị chặn thì không", truot(san((6, 5, "1"), (5, 6, "1")), 220, 224, PHAI) is None and truot(san((6, 5, "1"), (6, 6, "1")), 220, 224, PHAI) is None)
kh = [()] * 195; kh[O(5, 6)] = ((100.1, 101.0),); xem("trượt: thùng chéo sắp vỡ thì coi như mở", truot(san((6, 5, "1"), (6, 6, "2"), khoang=kh), 220, 224, PHAI, 100.0) == XUONG and truot(san((6, 5, "1"), (6, 6, "2")), 220, 224, PHAI, 100.0) is None)
xem("trượt: ép mép bàn thì không; bị bóng chặn thì có", truot(san(), 580, 224, PHAI) is None and truot(san(bong=[(6, 5)]), 220, 224, PHAI) == XUONG)
xem("diem_truot: cộng phần trượt", diem_truot(CH, 220, 224, PHAI, 20) == (220, 244) and diem_truot(CH, 210, 220, PHAI, 20) == (220, 220) and diem_truot(san(), 220, 220, PHAI, 20) == (240, 220))
hong = []
for ten, s, da in (("trống 4 phía", san(), False), ("khối bên phải", CH, False), ("khối phải, thùng trái", san((6, 5, "1"), (4, 5, "2")), False), ("bóng phải, đá được bóng", san(bong=[(6, 5)]), True), ("góc", san((6, 5, "1"), (5, 6, "1")), False), ("hành lang dọc", san((6, 5, "1"), (4, 5, "1")), False)):
    for v in (200, 265, 334):
        for dx, dy in ((0, 0), (8, 3), (-9, 5), (2, 11), (0, -12), (12, 0)):
            x, y = 220 + dx, 220 + dy; giu = None; nho = []
            for k in range(150):
                nho.append(giu); giu = giu_tam(s, x, y, v, O(5, 5), giu, da); x, y = game(s, x, y, nho[-1], v / 100)       # phím ăn sau 1 nhịp 10 ms
                if da and giu == PHAI and abs(x - 220) < 1 and k > 60: hong.append((ten, "ép vào bóng"))
                if k > 12 and (o_cua(x, y) != O(5, 5) or max(abs(x - 220), abs(y - 220)) > 14): hong.append((ten, v, dx, dy, k, round(x), round(y))); break
xem("giu_tam: 6 kiểu chỗ đứng x 3 tốc x 6 lệch, 1,5 s không lần nào ra khỏi ô", not hong, hong[:5])
sk = []; ck = ChongKet(lambda t, **k: sk.append((t, k))); h = [ck.nhip(t / 100, 439.5, 205.0, LEN, LEN, O(11, 4)) for t in range(0, 40)]
xem("chống kẹt: ca thật 112007 (x 439,5, giữ LÊN vào bom mình, ô kế cột 11) -> đổi sang PHẢI sau 0,18 s", h[5] == LEN and h[25] == PHAI and [z[0] for z in sk] == ["ket_ranh"], h[::5], sk)
ck = ChongKet(); xem("chống kẹt: đang đi hoặc đang đứng chờ thì không đụng", all(ck.nhip(t / 100, 100 + t * 2, 220, PHAI, PHAI, O(9, 5)) == PHAI for t in range(60)) and all(ck.nhip(1 + t / 100, 220, 220, PHAI, PHAI, O(6, 5), muon=False) == PHAI for t in range(60)))
print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
