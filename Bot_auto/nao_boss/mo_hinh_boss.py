"""Đoán boss ở ô nào trong ~1 s tới: chạy tiếp hướng đang chạy, tới ngã rẽ thì chia xác suất.

    mh = MoHinhBoss(tsb); mh.cap_nhat(boss, now); mh.dung(san)         # mỗi nhịp
    mh.o_sau(tau) -> {ô: xác suất};  mh.p_trung(phu, tau)              # phu = tập ô có tia
"""
from collections import deque
from duong import BEN, NGUOC, VEC, o_cua, tam_px
from kieu import O_PX


class MoHinhBoss:
    def __init__(self, tsb): self.tsb = tsb; self.xoa()
    def xoa(self): self.vet = deque(); self.b = None; self.v = self.tsb["toc_boss"] * O_PX; self.h = None; self.t_di = 0.0; self.buoc = []; self.lech = 0.0; self.keo = False; self.v_cu = self.v

    def cap_nhat(self, b, now, keo=False):
        """keo: đang dính KEO (+0xd4): tốc tụt ngay còn ~65 px/s (đo lô 1: 63-66), hết dính thì về tốc cũ ngay"""
        v = self.vet
        if keo != self.keo: self.keo = keo; v.clear(); self.v_cu, self.v = (self.v, self.tsb["keo"]["toc_dinh"]) if keo else (self.v, max(self.v_cu, 200.0))
        if v and now - v[-1][0] > 0.3: v.clear()
        if not v or v[-1][1:] != (b.x, b.y): v.append((now, b.x, b.y)); moi = True
        else: moi = False
        while v and now - v[0][0] > 0.6: v.popleft()
        self.b, self.now = b, now
        if moi and len(v) >= 2:
            dx, dy = v[-1][1] - v[-2][1], v[-1][2] - v[-2][2]
            if abs(dx) + abs(dy) > 0.5: self.h = (0 if dx > 0 else 1) if abs(dx) >= abs(dy) else (2 if dy > 0 else 3); self.t_di = now
        if len(v) >= 4 and v[-1][0] - v[0][0] > 0.25:
            q = sum(abs(p[1] - o[1]) + abs(p[2] - o[2]) for o, p in zip(v, list(v)[1:])) / (v[-1][0] - v[0][0])
            if 60 < q < 600 and not (keo and q > 100): self.v = 0.7 * self.v + 0.3 * q
        if b.huong is not None and b.di: self.h = b.huong

    @property
    def dung_yen(self): return self.now - self.t_di > 0.25 and not self.b.di

    def dung(self, san, toi_da=None):
        """dựng sẵn phân bố từng bước 1 ô"""
        toi_da = toi_da or (3.4 if self.v < 100 else 1.8)
        i = o_cua(self.b.x, self.b.y); cx, cy = tam_px(i); h = self.h; self.lech = 0.0
        if h is not None: self.lech = (self.b.x - cx) * VEC[h][0] + (self.b.y - cy) * VEC[h][1]
        tt = {(i, h): 1.0}; self.buoc = [{i: 1.0}]; qua = lambda j: san.luoi[j] == "0" and j not in san.bong
        for _ in range(int(toi_da * self.v / O_PX) + 1):
            moi = {}
            for (a, d), p in tt.items():
                ke = {e: j for e, j in BEN[a] if qua(j)}
                if not ke: moi[(a, d)] = moi.get((a, d), 0) + p; continue
                ts = {e: (0.06 if d is not None and e == NGUOC[d] else 1.0 if e == d else 0.22) if d is not None else 1.0 for e in ke}
                if d is not None and d not in ke and len(ke) > 1: ts = {e: (0.25 if e == NGUOC[d] else 1.0) for e in ke}
                tong = sum(ts.values())
                for e, j in ke.items():
                    q = p * ts[e] / tong
                    if q > 0.01: moi[(j, e)] = moi.get((j, e), 0) + q
            tt = moi; o = {}
            for (a, _), p in tt.items(): o[a] = o.get(a, 0) + p
            self.buoc.append(o)

    def o_sau(self, tau):
        if self.b.nhot or self.dung_yen: return self.buoc[0]
        if self.keo and tau >= 0.6:                                  # dính keo nó hay đứng / quay đầu: sau 1 / 2 / 3 s chỉ lệch 0,8 / 1,4 / 1,9 ô (trung vị, 7 trận), không phải 1,6 ô/s
            k = ((0.4, 0.45, 0.15, 0.0), (0.3, 0.35, 0.25, 0.1), (0.2, 0.3, 0.3, 0.2))[0 if tau < 1.5 else 1 if tau < 2.4 else 2]; ra = {}
            for w, o in zip(k, self.buoc + [self.buoc[-1]] * 4):
                for i, p in o.items(): ra[i] = ra.get(i, 0.0) + w * p
            return ra
        n = (max(tau, 0.0) * self.v + self.lech) / O_PX + 0.5; return self.buoc[min(max(int(n), 0), len(self.buoc) - 1)]

    def p_qua(self, i, t0, t1):
        """xác suất boss ghé ô i trong khoảng t0..t1 giây tới"""
        n = int((t1 - t0) / 0.1) + 1; return max(self.o_sau(t0 + k * 0.1).get(i, 0.0) for k in range(n))

    def p_trung(self, phu, tau):
        """xác suất boss ở trong vùng tia lúc tia bật, hoặc chạy vào khi tia còn (0,25 s sau)"""
        return max(sum(p for i, p in self.o_sau(t).items() if i in phu) for t in (tau, tau + 0.25))
