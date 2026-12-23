"""HẸN GIỜ BẤM PHÍM cho tay lái ray (LaiRay(co_hen=True)). Không tự bấm: `gui(h)` do nơi gọi đưa vào (vd lambda h: dk.huong(h)). Không cần luồng riêng: nhờ vòng chờ mẫu mới.
Vì sao cần: khung game đều 8,33 ms nhưng công cụ đọc cách 1-3 khung, nên bấm ngay khi tính xong thì chỗ rẽ lệch 0-1 khung (2,8 px ở tốc 10) không đoán được; hẹn giờ thì trúng đúng khung 92 % (đo 5.439 lần đổi phím 23/12).

    hp = HenPhim(gui)                          # gui(h): gửi phím hướng h (0..3 | None = nhả) NGAY
    vòng:  s = hp.cho(g, lambda s: s["t"] > t, 1.0)          # thay cho g.cho(...): trong lúc đợi mẫu mới, tới giờ thì gửi phím hẹn
           giu = hp.dau_nhip(s["t"], giu)      # phím hẹn sắp đến hạn coi như đã bấm; phần còn lại bỏ
           ... t_ = th.nhip(m, x, y, giu, ...); h = la.nhip(t_, x, y, giu, now, v)
           hp.cuoi_nhip(h, giu, la.hen, s["t"])                 # gửi phím mới nếu đổi, đặt hẹn mới -> phím đang giữ
Giờ dùng chung với s["t"] (time.perf_counter). Mất quyền lái / hết trận: hp.bo()."""
import time

HAN = 0.006                                               # s: phím hẹn đến hạn trong chừng này kể từ lúc đọc thì coi như đã bấm (tính một nhịp mất chừng đó)
NGAY = 0.0015                                             # s: đến hạn sát tới mức này thì gửi luôn, khỏi đợi tính xong mới gửi trễ


class HenPhim:
    def __init__(self, gui, gio=time.perf_counter, ngu=time.sleep): self.gui, self.gio, self.ngu = gui, gio, ngu; self.L = []; self.chac = []

    def bo(self): self.L = []; self.chac = []

    def _den_han(self, L, toi):
        while L and L[0][0] <= toi: self.gui(L.pop(0)[1])

    def cho(self, g, dk, gioi_han):
        """đợi mẫu mới như g.cho; trong lúc đợi, tới giờ hẹn nào thì gửi phím ấy"""
        het = self.gio() + gioi_han
        while self.L:
            s = g.cho(dk, max(self.L[0][0] - self.gio(), 0.0))
            if s is not None: return s
            self._den_han(self.L, self.gio() + 0.0001)
        return g.cho(dk, max(het - self.gio(), 0.0))

    def dau_nhip(self, t, giu):
        """đầu nhịp của mẫu đọc lúc t -> phím đang giữ (tính cả phím hẹn chắc chắn sẽ gửi trong lúc đang tính)"""
        self.chac = [z for z in self.L if z[0] <= t + HAN]; self.L = []
        if self.chac: giu = self.chac[-1][1]
        self._den_han(self.chac, self.gio() + NGAY); return giu

    def cuoi_nhip(self, h, giu, hen, t):
        """h = phím LaiRay trả; giu = giá trị dau_nhip trả; hen = LaiRay.hen -> phím đang giữ"""
        for luc, k in self.chac:
            con = luc - self.gio()
            if con > 0: self.ngu(min(con, HAN))
            self.gui(k)
        self.chac = []
        if h != giu: self.gui(h)
        self.L = sorted((t + g, k) for k, g in hen); return h
