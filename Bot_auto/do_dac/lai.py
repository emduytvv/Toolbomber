"""Lái đơn giản cho việc ĐO (không phải não bot): tính ô nguy theo giờ, tìm đường tới ô an toàn, đi theo tâm ô, đếm thùng.

    b = BanDo(s, nho, v)         # s = trạng thái DocGame, nho = NhoBong (nhớ giờ thấy bóng), v = tốc px/s
    b.duong(dau, dich=None)      # [ô ...] đường an toàn tới ô thoả `dich` (None = ô an toàn mãi)
Ô = (c, r). Tầm bóng không biết: giả định TAM_LA (dài cho an toàn).
"""
from collections import deque
from doc_game import COT, HANG
from phim import VEC_HUONG

NO_SAU, TIA_CON, TAM_LA = 2.93, 0.75, 8
KE = [(1, 0), (-1, 0), (0, 1), (0, -1)]
MA = {v: k for k, v in VEC_HUONG.items()}


def minh(s): return next((n for n in s["nguoi"] if n["minh"]), None)
def o_cua(n): return int(n["x"] // 40), int(n["y"] // 40)
def trong_ban(c, r): return 0 <= c < COT and 0 <= r < HANG


class NhoBong:
    """nhớ giờ máy lúc thấy từng bóng lần đầu + tầm (của mình nếu mình đứng trên lúc bóng hiện)"""
    def __init__(self): self.b = {}

    def cap_nhat(self, s):
        m = minh(s); con = {}
        for x in s["bong"]:
            con[x[0]] = self.b.get(x[0]) or (s["t"], m["suc"] if m and o_cua(m) == (x[1], x[2]) else None)
        self.b = con


class BanDo:
    def __init__(self, s, nho, v=200.0, them=None):
        """them = (c, r, tầm): giả định đặt thêm 1 bóng ngay bây giờ"""
        self.s, self.v, self.luoi = s, v, s["luoi"]
        self.bong = {(b[1], b[2]): (nho.b[b[0]][0] + NO_SAU - s["t"], b[5] or nho.b[b[0]][1] or TAM_LA) for b in s["bong"] if b[0] in nho.b}
        if them: self.bong[them[:2]] = (NO_SAU, them[2])
        self.nguy = {}                        # ô -> [(từ, tới)] giây kể từ bây giờ
        for t in s["tia"]: self.nguy.setdefault((t[0], t[1]), []).append((-9, t[2] + 0.1))
        gio = {o: te for o, (te, _) in self.bong.items()}; vung = {o: self.tia(o, tam) for o, (_, tam) in self.bong.items()}
        for _ in range(len(gio)):             # dây chuyền: bóng nằm trong tia của quả nổ sớm hơn thì nổ theo
            doi = False
            for o in gio:
                for q in vung[o]:
                    if q in gio and gio[q] > gio[o]: gio[q] = gio[o]; doi = True
            if not doi: break
        for o, te in gio.items():
            for q in vung[o]: self.nguy.setdefault(q, []).append((te - 0.25, te + TIA_CON))

    def o(self, c, r): return self.luoi[r * COT + c] if trong_ban(c, r) else "1"
    def di_duoc(self, q): return self.o(*q) == "0" and q not in self.bong

    def tia(self, o, tam):
        ra = [o]
        for dc, dr in KE:
            for k in range(1, tam + 1):
                q = (o[0] + dc * k, o[1] + dr * k)
                if self.o(*q) != "0": break
                ra.append(q)
        return ra

    def an(self, q, tu, toi): return all(toi < a or tu > b for a, b in self.nguy.get(q, ()))

    def duong(self, dau, dich=None, gioi_han=40):
        """BFS theo thời gian; ô đích phải an toàn mãi từ lúc tới và thoả `dich`"""
        buoc = 40 / self.v; hang = deque([(dau, 0)]); cha = {(dau, 0): None}
        while hang:
            q, k = hang.popleft(); t = k * buoc
            if self.an(q, t, 99) and (dich is None or dich(q)):
                d = [(q, k)]
                while cha[d[-1]]: d.append(cha[d[-1]])
                return [x[0] for x in d[::-1]]
            if k >= gioi_han: continue
            for e in KE + [(0, 0)]:
                n = (q[0] + e[0], q[1] + e[1]); key = (n, k + 1)
                if key in cha or (n != q and not self.di_duoc(n)): continue
                if not self.an(n, t, t + 2 * buoc) or not self.an(q, t, t + buoc): continue
                cha[key] = (q, k); hang.append(key)
        return None

    def so_thung(self, o, tam):
        n = 0
        for dc, dr in KE:
            for k in range(1, tam + 1):
                v = self.o(o[0] + dc * k, o[1] + dr * k)
                if v == "2": n += 1
                if v != "0": break
        return n


def phim_toi(n, q, lech=6):
    """phím để người n đi tới tâm ô q (ô đang đứng hoặc ô kề): về giữa hành lang trước rồi mới đi; None = đã ở tâm q"""
    c, r = o_cua(n); dx, dy = q[0] * 40 + 20 - n["x"], q[1] * 40 + 20 - n["y"]
    px = MA[(1 if dx > 0 else -1, 0)]; py = MA[(0, 1 if dy > 0 else -1)]
    if q[0] != c: return py if abs(dy) > lech else px
    if q[1] != r: return px if abs(dx) > lech else py
    if max(abs(dx), abs(dy)) <= lech: return None
    return px if abs(dx) >= abs(dy) else py
