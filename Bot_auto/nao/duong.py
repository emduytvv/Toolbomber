"""Tìm đường theo Ô x THỜI GIAN trên lịch nguy. Không đọc game, không bấm gì.

    san = San(ban, lich, so, ts, now, v)          # v = tốc tính đường (px/s)
    kq = san.tim2(x, y)                           # từ điểm đứng thật -> đường sớm nhất tới MỌI ô tới được (tim: 1 lượt, tim2: gộp 2 lượt)
    kq.sach[i] -> giờ tới ô i (ô SẠCH: từ lúc tới không còn tia nào đã biết);  kq.duong(i) -> [(ô i, giờ tới, giờ rời)]
Ô = chỉ số i = hàng * 15 + cột. Luật (CHOT mục 5):
  - Đích luôn là ô SẠCH. Được ĐI QUA ô sẽ nổ khi chưa tới giờ (qua = True): thân ra khỏi vùng trúng trước giờ nổ SỚM NHẤT ít nhất du_qua giây
    (giờ nổ đã trừ sai số, nổ lây, trễ server), không dừng trong đó; giữa hai đợt thì đợt trước phải tan hẳn. Bóng không chắc giờ nổ: cấm qua tia của nó.
  - Đường không qua vùng sẽ nổ mà chậm hơn không quá uu_tien_sach giây thì chọn đường đó.
  - Vùng trúng theo thân thật (SO_DO.md 7): mỗi điểm đứng chỉ chịu tia của ĐÚNG 1 ô (o_trung): ô mình, hoặc ô ngay DƯỚI khi lệch xuống.
"""
from heapq import heappush, heappop
from kieu import COT, HANG, O_PX, o_luoi, do_cam
from nguy import dien_tich_chong

N = COT * HANG
PHAI, TRAI, XUONG, LEN = 0, 1, 2, 3                     # chỉ số hướng, khớp KE trong kieu.py
VEC = ((1, 0), (-1, 0), (0, 1), (0, -1))
NGUOC = (1, 0, 3, 2)
BEN = [[(d, r * COT + c + dc + dr * COT) for d, (dc, dr) in enumerate(VEC) if 0 <= c + dc < COT and 0 <= r + dr < HANG] for r in range(HANG) for c in range(COT)]
MAI = 1e18


def cs(o): return o[1] * COT + o[0]
def o_(i): return i % COT, i // COT
def tam_px(i): return i % COT * O_PX + 20, i // COT * O_PX + 20
def o_cua(x, y): return min(max(int(y // O_PX), 0), HANG - 1) * COT + min(max(int(x // O_PX), 0), COT - 1)


def gop(ks):
    """gộp khoảng chồng nhau (hở < 0,05 s coi như liền)"""
    ks.sort(); ra = [list(ks[0])]
    for a, b in ks[1:]:
        if a <= ra[-1][1] + 0.05: ra[-1][1] = max(ra[-1][1], b)
        else: ra.append([a, b])
    return ra


class KetQua:
    """nut[khoá] = (giờ tới, khoá cha | None, giờ rời ô cha, dư giờ nhỏ nhất, ô bước đầu | None); khoá = i * 16 + số khe; sach[i] = giờ tới ô sạch i"""
    def __init__(self, i0, now): self.i0, self.now, self.nut, self.sach, self.khoa_sach = i0, now, {}, {}, {}; self.qua = None; self.o_qua = set()

    def gop(self, b, uu_tien):
        """nhận thêm đường có đi qua vùng chưa nổ (b) khi không có đường sạch hoặc nhanh hơn rõ"""
        self.qua = b
        for i, t in b.sach.items():
            if i not in self.sach or t < self.sach[i] - uu_tien: self.sach[i], self.khoa_sach[i] = t, b.khoa_sach[i]; self.o_qua.add(i)

    def moi_nut(self):
        yield from self.nut.items()
        if self.qua: yield from ((k, v) for k, v in self.qua.nut.items() if k not in self.nut)

    def lay_dich(self, i):
        """lấy ô i (đang trong vùng sẽ nổ, còn khe) làm đích: đặt bóng ngang qua rồi ra"""
        t, k = min((v[0], k) for k, v in self.moi_nut() if k >> 4 == i); self.sach[i], self.khoa_sach[i] = t, k
        if k not in self.nut: self.o_qua.add(i)

    def duong_khoa(self, k, nut=None):
        ra = []; roi = MAI; nut = nut or self.nut
        while k is not None:
            t, cha, t_roi, _, _ = nut[k]; ra.append((k >> 4, t, roi)); roi = t_roi; k = cha
        return ra[::-1]

    def buoc_dau(self, i):
        """ô bước đầu tiên của đường tới i (khác ô đang đứng); None nếu i là ô đang đứng"""
        return self._nut(i)[self.khoa_sach[i]][4]

    def _nut(self, i): return self.qua.nut if i in self.o_qua else self.nut
    def duong(self, i): return self.duong_khoa(self.khoa_sach[i], self._nut(i)) if i in self.sach else None
    def du(self, i): return self._nut(i)[self.khoa_sach[i]][3]


class San:
    def __init__(self, ban, lich, so, ts, now, v, gap=False, cam_mon=True, cam_them=(), tre_them=0.0):
        self.now, self.v, self.so, self.ts = now, v, so, ts; self.luoi = ban.luoi; self.gap_bien = gap
        bt = ts["bien_than_gap"] if gap else ts["bien_than"]; tre = (ts["tre_server_gap"] if gap else ts["tre_server"]) + tre_them; co = ts["bot_bien_no_gap"] if gap else ts["bot_bien_no"]
        self.ngang, self.tren, self.duoi = so.trung_dx + bt, so.trung_dy_tren + bt, so.trung_dy_duoi + bt
        # rời ô A: hết chịu tia của A sau fa px; bắt đầu chịu tia của B từ eb px
        self.dien_tich = so.trung_dien_tich - bt * 25; self.fa = (self.ngang, self.ngang, self.duoi, self.tren); self.eb = (40 - self.ngang, 40 - self.ngang, 40 - self.tren, 40 - self.duoi)
        self.khoang = [()] * N; vao = ts["bien_vao"]; self.cam_qua = set()
        mo = {b.id for b in ban.bong.values() if not b.mat and (b.a is None or b.bay)}      # không chắc giờ nổ / chỗ nổ: cấm đi qua tia
        for o, ks in lich.o.items():
            if mo and any(k.nguon in mo for k in ks): self.cam_qua.add(cs(o))
            ks = [(k.som - tre + (co if k.loai != "tia_that" else 0.0), k.muon + vao) for k in ks if k.muon + vao > now]
            if ks and 0 <= o[0] < COT and 0 <= o[1] < HANG: self.khoang[cs(o)] = gop(ks)
        self.sach_tu = [k[-1][1] if k else -MAI for k in self.khoang]
        self.bong = {cs(b.o) for b in ban.bong.values() if not b.mat}
        self.di = [ch == "0" for ch in ban.luoi]
        if cam_mon and not gap:
            for d in ban.mau.do:
                if do_cam(d.ma) and 0 <= d.c < COT and 0 <= d.r < HANG: self.di[cs((d.c, d.r))] = False
        for i in cam_them: self.di[i] = False

    # ---- thân ----
    def o_trung(self, x, y):
        """chỉ số ô mà tia ở đó trúng người đứng tại (x, y); None = kẽ giữa các ô"""
        c, r = int(x // O_PX), int(y // O_PX)
        if not (0 <= c < COT and 0 <= r < HANG) or abs(x - c * O_PX - 20) >= self.ngang: return None
        ey = y - r * O_PX - 20
        if ey < self.duoi: return r * COT + c
        if ey > 40 - self.tren and r + 1 < HANG: return (r + 1) * COT + c
        return None

    def cham(self, x, y, t):
        """đứng ở (x, y) lúc t có trong khoảng nguy không; trả (có, giây tới đợt nguy kế)"""
        i = self.o_trung(x, y); du = MAI
        if i is not None:
            for a, b in self.khoang[i]:
                if t < a: du = a - t; break
                if t <= b: return True, 0.0
        c, r = int(x // O_PX), int(y // O_PX); ex, ey = x - c * O_PX - 20, y - r * O_PX - 20
        if -4 <= ex <= 4 and -24 <= ey <= 1: return False, du               # hộp thân nằm gọn trong 1 ô
        tong = 0                                                               # thân vắt nhiều ô: công thức của game, cộng diện tích chồng với MỌI ô đang có tia
        for q in (c - 1, c, c + 1):
            for p in (r, r + 1):
                if 0 <= q < COT and 0 <= p < HANG and self.khoang[p * COT + q] and any(a <= t <= b for a, b in self.khoang[p * COT + q]): tong += dien_tich_chong(x, y, (q, p))
        return (True, 0.0) if tong >= self.dien_tich else (False, du)

    def doan(self, diem, t):
        """đi qua các điểm với tốc v, lấy mẫu mỗi 4 px -> (an toàn, giờ tới, dư nhỏ nhất)"""
        x, y = diem[0]; ch, du = self.cham(x, y, t)
        if ch: return False, t, 0.0
        for x1, y1 in diem[1:]:
            q = abs(x1 - x) + abs(y1 - y); n = int(q // 4) + 1; dt = q / n / self.v
            for k in range(1, n + 1):
                t += dt; ch, d = self.cham(x + (x1 - x) * k / n, y + (y1 - y) * k / n, t)
                if ch: return False, t, 0.0
                if d < du: du = d
            x, y = x1, y1
        return True, t, du

    def so_khe(self, i, t):
        """số khe an toàn chứa giờ t (0 = trước đợt đầu); None nếu t đang trong đợt nguy"""
        g = 0
        for a, b in self.khoang[i]:
            if t < a: return g
            if t <= b: return None
            g += 1
        return g

    def o_sach(self, i, t): return self.sach_tu[i] < t

    def sach_diem(self, x, y, t):
        """ô đang đứng và ô có tia chạm thân đều sạch từ giờ t"""
        i = self.o_trung(x, y); return self.sach_tu[o_cua(x, y)] < t and (i is None or self.sach_tu[i] < t)

    # ---- tìm ----
    def tim2(self, x, y, cho=None):
        """đường sạch + đường đi qua ô chưa nổ khi nhanh hơn rõ"""
        kq = self.tim(x, y, cho)
        if any(self.khoang): kq.gop(self.tim(x, y, cho, qua=True), self.ts["uu_tien_sach"])
        return kq

    def tim(self, x, y, cho=None, cam=(), qua=False):
        """Dijkstra từ điểm thật. cho = giây tối đa đứng chờ trong ô sắp nổ; cam = tập ô cấm thêm; qua = cho đi ngang ô sẽ nổ"""
        now, v = self.now, self.v; cho = self.ts["cho_o_ban"] if cho is None else cho; lech = self.ts["lech_re"]
        i0 = o_cua(x, y); kq = KetQua(i0, now); nut = kq.nut; dong = []; di, khoang, sach_tu = self.di, self.khoang, self.sach_tu
        cx, cy = tam_px(i0); strict = sach_tu[i0] < now; dq = self.ts["du_qua"]; du_min = dq if strict else 0.0; cam_qua = self.cam_qua; ex, ey = x - cx, y - cy

        def nap(i, g, t, cha, roi, du, dau):
            k = i * 16 + g; cu = nut.get(k)
            if cu is None or t < cu[0] - 1e-9: nut[k] = (t, cha, roi, du, dau); heappush(dong, (t, k))

        ok, t, du = self.doan([(x, y), (cx, y), (cx, cy)] if abs(ex) >= abs(ey) else [(x, y), (x, cy), (cx, cy)], now)
        if ok:
            g = self.so_khe(i0, t)
            if g is not None: nap(i0, g, t, None, now, du, None)
        for d, j in BEN[i0]:                                           # đi thẳng sang ô kề, không cần qua tâm
            if not di[j] or j in self.bong or j in cam: continue
            jx, jy = tam_px(j)
            if d < 2: giua = (x, jy + max(-lech, min(lech, ey))); cuoi = (jx, giua[1])
            else: giua = (jx + max(-lech, min(lech, ex)), y); cuoi = (giua[0], jy)
            ban_ = strict and sach_tu[j] > now + (abs(giua[0] - x) + abs(giua[1] - y)) / v
            if ban_ and (not qua or j in cam_qua): continue
            ok, t, du = self.doan([(x, y), giua, cuoi], now)
            if not ok or (ban_ and du < dq): continue
            g = self.so_khe(j, t)
            if g is not None: nap(j, g, t, None, now, du, j)
        fa, eb = [f / v for f in self.fa], [e / v for e in self.eb]; T = O_PX / v; fa_min = min(fa); xong = set(); sach = kq.sach; bong = self.bong
        while dong:
            t, k = heappop(dong)
            if k in xong: continue
            xong.add(k); i, g = k >> 4, k & 15; ks = khoang[i]; du, dau = nut[k][3:5]
            if g >= len(ks):                                            # ô SẠCH: chỉ sang ô sạch
                if i not in sach: sach[i] = t; kq.khoa_sach[i] = k
                for d, j in BEN[i]:
                    if not di[j] or j in cam or j in sach or (j in bong and not khoang[j]): continue
                    kj = khoang[j]; roi = max(t, sach_tu[j] - eb[d]); nap(j, len(kj), roi + T, k, roi, du, dau if dau is not None else j)
                    if not qua or not kj or j in cam_qua: continue
                    for h in range(1 if j in bong else 0, len(kj)):      # đi ngang trước giờ nổ / giữa hai đợt
                        roi = max(t, kj[h - 1][1] - eb[d]) if h else t; con = kj[h][0] - roi - T
                        if con > dq + fa_min: nap(j, h, roi + T, k, roi, min(du, con), dau if dau is not None else j)
                continue
            het = ks[g][0]
            for d, j in BEN[i]:
                if not di[j] or j in cam or (du_min and j in cam_qua): continue
                kj = khoang[j]
                for h in range(1 if j in bong else 0, len(kj) + 1):
                    if h < len(kj) and kj[h][0] <= t + T: continue
                    roi = max(t, kj[h - 1][1] - eb[d]) if h else t
                    if roi > t + cho or roi + fa[d] + du_min >= het: break
                    if h < len(kj) and roi + T >= kj[h][0]: continue
                    nap(j, h, roi + T, k, roi, min(du, het - roi - fa[d]), dau if dau is not None else j)
        return kq


_nho_phu = {}


def phu_nho(luoi, i, tam):
    """o_phu có nhớ theo lưới (lưới đổi thì quên)"""
    if _nho_phu.get("luoi") is not luoi:
        if _nho_phu.get("luoi") != luoi: _nho_phu.clear()
        _nho_phu["luoi"] = luoi
    k = i * 16 + min(tam, 15); r = _nho_phu.get(k)
    if r is None: r = _nho_phu[k] = o_phu(luoi, i, tam)
    return r


def o_phu(luoi, i, tam):
    """bóng tầm `tam` nổ ở ô i -> (tập ô có tia gồm tâm, [thùng chạm]); tia dừng trước tường / thùng"""
    c, r = o_(i); phu = {i}; thung = []
    for dc, dr in VEC:
        for k in range(1, tam + 1):
            ch = o_luoi(luoi, c + dc * k, r + dr * k)
            if ch == "2": thung.append((r + dr * k) * COT + c + dc * k)
            if ch != "0": break
            phu.add((r + dr * k) * COT + c + dc * k)
    return phu, thung


def buoc_tu(san, nguon, toi_da):
    """số bước đi từ các ô `nguon` (không qua tường / thùng / bóng) -> {i: bước}"""
    ra = {i: 0 for i in nguon}; lop = list(ra)
    for b in range(1, toi_da + 1):
        moi = []
        for i in lop:
            for _, j in BEN[i]:
                if j not in ra and san.luoi[j] == "0" and j not in san.bong: ra[j] = b; moi.append(j)
        if not moi: break
        lop = moi
    return ra
