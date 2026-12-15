"""nguy_hiem.py: mô hình NGUY HIỂM của bàn: đồng hồ nổ từng bóng, vùng nổ (kể cả dây chuyền), làn Radar, ô đã học là
chặn; tìm chỗ đứng an toàn (BFS). Không nhìn ảnh, không bấm: chỉ tính."""
from collections import deque
from hang_so import *

class Ban:
    def __init__(self):
        self.thay = {}     # ô bóng -> lúc thấy lần đầu
        self.hop = set()
        self.radar = set()  # ô Radar đang vẽ làn chấm (vùng tia nước của mọi bóng)
        self.tuong_chan, self.tuong_di = TUONG_CHAN, TUONG_DI
        self.hoc = {}       # ô -> lúc học được là không đi vào được (bấm đi mà đứng im); quên sau 3 s (thùng vỡ) – map lạ
        self.bo_hoc = False
        self.tam = TAM      # tầm nổ giả định; map lạ (chưa biết tường) 5 ô + làn Radar thật (phân tích 11:44)

    def cap_nhat(self, bong, t, nuoc=()):
        """giữ đồng hồ nổ: bóng mới khớp bóng cũ trong ±1 ô thì giữ lúc thấy cũ (sớm nhất); bóng khuất giữ thêm 0,5 s
        (trừ khi ô đã có nước = đã nổ); quá NO_SAU + NUOC_LAU thì bỏ (phân tích HLM36 11:50: đồng hồ bị đặt lại 162 lần)"""
        cu = getattr(self, "_cu", {})   # ô -> (lúc thấy đầu, lúc thấy cuối)
        truoc = getattr(self, "_truoc", set())
        self._truoc = set(bong)
        # bóng mới (không khớp bóng cũ ±1 ô) phải thấy 2 khung liền mới nhận (phân tích BLUEE 11:55)
        bong = [b for b in bong if b in truoc or any(abs(o[0] - b[0]) + abs(o[1] - b[1]) <= 1 for o in cu)]
        moi = {}
        for b in bong:
            gan = [v[0] for o, v in cu.items() if abs(o[0] - b[0]) + abs(o[1] - b[1]) <= 1]
            moi[b] = (min(gan) if gan else t, t)
        for o, (t0, t1) in cu.items():
            if o in moi or any(abs(o[0] - b[0]) + abs(o[1] - b[1]) <= 1 for b in moi): continue
            if t - t1 < 0.5 and o not in nuoc and t - t0 < NO_SAU + NUOC_LAU: moi[o] = (t0, t1)
        self._cu = {o: v for o, v in moi.items() if t - v[0] < NO_SAU + NUOC_LAU + 0.5}
        self.thay = {o: v[0] for o, v in self._cu.items()}

    def chan(self, c, r): return (c, r) in self.tuong_chan or (c, r) in self.hop

    def vung(self, b):
        o = [b]
        for dc, dr in HUONG:
            for k in range(1, self.tam + 1):
                c, r = b[0] + dc * k, b[1] + dr * k
                if not (0 <= c < COT and 0 <= r < HANG) or (c, r) in self.tuong_chan: break
                o.append((c, r))
                if (c, r) in self.hop: break
        return o

    def gio_no(self, t):
        """ô -> lúc nổ sớm nhất (kể cả nổ dây chuyền)"""
        no = {b: t0 + NO_SAU for b, t0 in self.thay.items()}
        for _ in range(4):
            doi = False
            for b in list(no):
                for o in self.vung(b):
                    if o in no and o != b and no[o] > no[b]: no[o] = no[b]; doi = True
            if not doi: break
        te = {}
        for b, tb in no.items():
            for o in self.vung(b): te[o] = min(te.get(o, 9e9), tb)
        for o in self.radar:   # Radar thấy mà mình chưa tính ra (bóng bị che / tầm khác): coi như nổ sau 1 s
            if o not in te: te[o] = t + 1.0
        return te

    def di_duoc(self, o):
        c, r = o
        # hàng 0: khung che mũi tên (mất vị trí) -> cấm đi vào (phân tích 11:44)
        # hàng 0–1: thanh trên che mũi tên (mất vị trí – phân tích BLUEE 11:49) -> cấm đi vào
        return 0 <= c < COT and 2 <= r < HANG and o not in self.tuong_di and o not in self.hop and o not in self.thay and \
            (self.bo_hoc or o not in self.hoc)

    def tim_cho(self, tu, t, dh=None, nuoc=(), dich_truoc=None):
        """BFS: ô an toàn gần nhất (không thuộc vùng nổ nào), đường đi không dính nước lúc đi qua.
        Trả (đường [ô...], te ô hiện tại) – đường rỗng = đứng yên được."""
        te = self.gio_no(t)
        dich = [] if dh is None else ([dh] if isinstance(dh, tuple) else list(dh))
        def an_toan(o): return o not in te and o not in nuoc
        def kc_dh(o): return 99 if not dich else min(abs(o[0] - d[0]) + abs(o[1] - d[1]) for d in dich)
        # hàng 0: mũi tên bị khung che (mất vị trí) -> không chọn làm chỗ đứng
        if an_toan(tu) and kc_dh(tu) >= 3 and tu[1] >= 2: return [], te.get(tu)
        q = deque([(tu, 0)]); truoc = {tu: None}; ung = []
        while q:
            o, d = q.popleft()
            if o != tu and an_toan(o): ung.append((d - min(kc_dh(o), 4), -min(kc_dh(o), 6), o))
            if d >= 10: continue
            for dc, dr in HUONG:
                n = (o[0] + dc, o[1] + dr)
                if n in truoc or not self.di_duoc(n) or n in nuoc: continue
                den = t + (d + 1) * BUOC
                if n in te and te[n] - 0.25 < den < te[n] + NUOC_LAU: continue
                truoc[n] = o; q.append((n, d + 1))
        if not ung:   # không có ô an toàn: chạy tới ô (đi tới được) nổ muộn nhất thay vì đứng yên (phân tích 11:44)
            if len(truoc) <= 1: return None, te.get(tu)
            dc = max((o for o in truoc if o != tu), key=lambda o: (te.get(o, 9e9), -abs(o[0] - tu[0]) - abs(o[1] - tu[1])))
            if te.get(dc, 9e9) <= te.get(tu, 9e9) + 0.3: return None, te.get(tu)
            duong = []
            while dc != tu: duong.append(dc); dc = truoc[dc]
            return duong[::-1], te.get(tu)
        _, _, dc = min(ung)
        if dich_truoc is not None and dich_truoc != tu and any(o == dich_truoc for _, _, o in ung): dc = dich_truoc   # giữ đích cũ: chống lật đường
        if an_toan(tu) and tu[1] >= 2 and kc_dh(tu) >= 3 and kc_dh(dc) <= kc_dh(tu): return [], te.get(tu)
        duong = []
        while dc != tu: duong.append(dc); dc = truoc[dc]
        return duong[::-1], te.get(tu)

