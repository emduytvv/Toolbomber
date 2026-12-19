"""CỬA AN TOÀN: mọi lệnh đi và mọi Space phải qua đây. Chỉ duyệt khi sau lệnh đó vẫn còn đường trú qua HẾT các đợt nổ đã biết.

    c = Cua(so, ts, tt); c.moi_nhip(ban, tam, now)          # dựng lịch nguy + sân của nhịp này (gồm cả bóng vừa bấm Space chưa hiện)
    c.duyet_di(x, y, huong)  -> (được, lý do)               # huong 0-3 hoặc None (đứng)
    c.duyet_dat(x, y, huong, suat) -> (được, lý do, kq sau khi đặt)
    c.bi_nhot(i, them=None)                                 # máy gần có thể đặt 1 bóng nhốt mình ở ô i không
Không dùng khiên, pet, Kim, nửa ô làm điều kiện duyệt.
"""
import nguy
from ban import TheoDoiBong
from duong import San, BEN, VEC, N, MAI, o_cua, o_, tam_px, phu_nho, buoc_tu
from kieu import Bong, Khoang, COT, HANG, O_PX
from tam import TamBong


class TamThem:
    """Tam + tầm của bóng giả định (không sửa Tam gốc)"""
    def __init__(self, tam, them): self.g, self.them = tam, them
    def tam_cua(self, id): return self.them.get(id) or self.g.tam_cua(id)
    def tam_ne(self, id): return (self.them[id].tam_ne, True) if id in self.them else self.g.tam_ne(id)


class BanThem:
    """Ban + bóng giả định (không sửa Ban gốc). Bóng nổ quá 0,5 s: tia đã lan hết và đọc được từng ô, bỏ khỏi phần dự báo
    (giữ lại thì bóng mới đặt vào chỗ vừa tan tia bị tính nổ lây ngay)."""
    def __init__(self, ban, them, now): self.g = ban; self.bong = {**{i: b for i, b in ban.bong.items() if not b.mat or now - b.t_mat < 0.5}, **them}
    def __getattr__(self, k): return getattr(self.g, k)


def bong_gia(id, i, t):
    b = TheoDoiBong(Bong(id, *o_(i), 1, 0, 0, ""), t, 0.0, t, ()); return b


class Cua:
    def __init__(self, so, ts, tt): self.so, self.ts, self.tt = so, ts, tt; self.cho = []; self.ban = None      # cho = [(ô, giờ bấm, tầm)] Space chưa thấy bóng

    def xoa(self): self.cho = []

    def da_bam_space(self, i, t, tam): self.cho.append((i, t, tam))

    def _lich(self, them=()):
        """lịch nguy gồm bóng thật + Space đang chờ + bóng định đặt `them` = [(ô, giờ, tầm)]"""
        ban, tam, now = self.ban, self.tam, self.now; gia = {}; tb = {}
        for n, (i, t, s) in enumerate(self.cho + list(them)): gia[-10 - n] = bong_gia(-10 - n, i, t); tb[-10 - n] = TamBong(-10 - n, (), s, "minh", True, s, None, True)
        bt = BanThem(ban, gia, now); lich = nguy.tinh(bt, TamThem(tam, tb), self.so, now)
        for x in ban.tia:                                                      # ô đang có tia: tắt lúc hiện + tia_song (số "con" về 0 rồi tia vẫn còn ~0,12 s)
            hien = now - ((0.48 if x.loai == 0 else self.so.tia_song_con) - x.con)
            lich.them((x.c, x.r), Khoang(now, max(now, hien + self.so.tia_song) + self.so.bien_tan, -1, "tia_that", True))
        return bt, lich

    def _san(self, bt, lich, gap=False): return San(bt, lich, self.so, self.ts, self.now, self.v, gap, cam_them=self.tt.o_cam(), tre_them=self.tt.tre_them(self.now))

    def moi_nhip(self, ban, tam, now):
        self.ban, self.tam, self.now = ban, tam, now; self.v = self.tt.toc(now) * self.ts["he_so_toc"]
        co = {b.r * COT + b.c for b in ban.bong.values() if not b.mat}
        self.cho = [c for c in self.cho if c[0] not in co and now - c[1] < self.ts["cho_hien_bong"]]
        self.bt, self.lich = self._lich(); self.san = self._san(self.bt, self.lich); self._gap = None; self._may = None; self._nhot = {}
        return self.san

    @property
    def san_gap(self):
        if self._gap is None: self._gap = self._san(self.bt, self.lich, True)
        return self._gap

    # ---- đi ----
    def diem_toi(self, x, y, h, dt=None):
        """vị trí sau dt giây nếu giữ hướng h (không qua được vật cản: dừng ở tâm ô)"""
        if h is None: return x, y
        q = self.tt.toc(self.now) * (self.ts["tam_xet"] if dt is None else dt); i = o_cua(x, y); cx, cy = tam_px(i); dc, dr = VEC[h]
        e = (x - cx) * dc + (y - cy) * dr; j = next((j for d, j in BEN[i] if d == h), None)
        if j is None or self.san.luoi[j] != "0" or (j in self.san.bong): q = min(q, max(0.0, -e))
        return x + dc * q, y + dr * q

    def duyet_di(self, x, y, h, san=None, qua=False):
        """qua = True: lệnh này là bước đi ngang ô chưa nổ theo đường đã tính (được từ ô sạch bước vào, miễn còn đủ giờ ra)"""
        san = san or self.san; x1, y1 = self.diem_toi(x, y, h); dt = self.ts["tam_xet"]; i0, i1 = o_cua(x, y), o_cua(x1, y1); now = self.now
        if i1 != i0 and not san.di[i1]: return False, "o_cam"
        for k in (0.5, 1.0):
            if san.cham(x + (x1 - x) * k, y + (y1 - y) * k, now + dt * k)[0]: return False, "cham_tia"
        if san.sach_diem(x, y, now):
            if san.sach_diem(x1, y1, now + dt): return True, ""
            if not qua or i1 in san.cam_qua: return False, "tu_sach_vao_nguy"
        if san.sach_diem(x1, y1, now + dt): return True, ""
        luu = san.now; san.now = now + dt                                       # còn trong vùng nguy: từ chỗ sắp tới phải còn đường ra
        try:
            kq = san.tim(x1, y1)
            if not kq.sach: kq = san.tim(x1, y1, cho=9.0)                          # chờ ngay trong vùng sẽ nổ tới khi lối kế hết tia: vẫn là đường sống
        finally: san.now = luu
        return (True, "") if kq.sach else (False, "het_duong_lui")

    # ---- đặt ----
    def duyet_dat(self, x, y, h, suat):
        """Space ngay bây giờ khi đang giữ hướng h"""
        ts = self.ts; i = o_cua(x, y); x1, y1 = self.diem_toi(x, y, h, ts["du_doan"]); cx, cy = tam_px(i)
        if suat <= 0: return False, "het_suat", None
        if self.san.bong and i in self.san.bong or any(c[0] == i for c in self.cho): return False, "o_co_bong", None
        if o_cua(x1, y1) != i or max(abs(x1 - cx), abs(y1 - cy), abs(x - cx), abs(y - cy)) > 20 - ts["bien_space"]: return False, "sat_ranh", None
        if self.tt.tre_them(self.now) > 0: return False, "mang_khung", None
        suc = self.tt.minh["suc"]; bt, lich = self._lich([(i, self.now, suc)]); san = self._san(bt, lich); kq = san.tim2(x1, y1)
        ds = [j for j in kq.sach if kq.du(j) >= ts["du_dat"]]
        if not ds: return False, "khong_co_o_tru", None
        return True, "", kq

    # ---- máy nhốt ----
    def _may_gan(self):
        """{ô: tầm lớn nhất của máy có thể đặt bóng ở đó trong vài bước}"""
        if self._may is None:
            self._may = {}; x, y = self.ban.minh.x, self.ban.minh.y
            for n in self.ban.may:
                if not n.song or n.guc or n.nhot: continue
                h = self.tam.may.get(n.id); t = self.so.tam_may_dai if h is None or not h.chac or h.ultra_nhat else h.tam
                for i in buoc_tu(self.san, [o_cua(*n.vt)], self.tt.buoc_may(n, x, y)): self._may[i] = max(t, self._may.get(i, 0))
        return self._may

    def nhot_o(self, i):
        """bi_nhot của ô i trong nhịp này (nhớ lại, dùng cho ô đích + các ô trên đường)"""
        r = self._nhot.get(i)
        if r is None: r = self._nhot[i] = self.bi_nhot(i)
        return r

    def o_noi_no(self):
        """ô dễ bị nổ bất ngờ: máy gần thả bóng vào chỗ sắp nổ trong 1,5 s thì quả đó nổ lây ngay -> tập ô nó phủ tới (chỉ để trừ điểm)"""
        ra = set(); kh = self.san.khoang
        for p, t in self._may_gan().items():
            if kh[p] and kh[p][0][0] - self.now < 1.5: ra |= phu_nho(self.san.luoi, p, t)[0]
        return ra

    def bi_nhot(self, q, them=(), chan=-1, san=None):
        """đứng ở ô q, máy gần đặt 1 bóng trúng q: có thoát kịp ra ô sạch không (them = ô cũng sắp nổ, chan = ô bị chặn thêm)"""
        san = san or self.san; may = self._may_gan()
        if not may: return False
        luoi = san.luoi; c, r = o_(q); bo = self.ts["tre_server"] + self.ts["du_dat"]; T = O_PX / self.v
        for dc, dr in VEC:
            for k in range(1, 15):
                a, b = c + dc * k, r + dr * k
                if not (0 <= a < COT and 0 <= b < HANG) or luoi[b * COT + a] != "0": break
                p = b * COT + a; t = may.get(p)
                if t is None or t < k: continue
                han = self.ts["han_no_dat"]; phu = phu_nho(luoi, p, t)[0]
                if san.khoang[p]: han = min(han, max(0.0, san.khoang[p][0][0] - self.now))    # thả vào chỗ sắp nổ: nổ lây sớm
                buoc = max(1, int((han - bo) / T))
                thay = {q}; lop = [q]; thoat = False
                for _ in range(buoc):
                    moi = []
                    for i in lop:
                        for _, j in BEN[i]:
                            if j in thay or j == p or j == chan or not san.di[j] or j in san.bong: continue
                            thay.add(j)
                            if j not in phu and j not in them and san.sach_tu[j] < self.now + 1.0: thoat = True; break
                            moi.append(j)
                        if thoat: break
                    if thoat or not moi: break
                    lop = moi
                if not thoat: return True
        return False
