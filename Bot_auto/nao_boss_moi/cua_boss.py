"""Cửa an toàn của não săn boss = cửa của nao/ + 3 điều (chỉ khi `bat`, tức là CÓ boss; không có boss thì y hệt nao/):
  - KHIÊN đã xác nhận trong bộ nhớ: tia tắt hẳn trước (giờ hết khiên - bien_khien) không tính là nguy; phần tia còn sau mốc đó vẫn cấm.
  - BÓNG ĐIỀU KHIỂN không tự nổ: chỉ nguy khi bị tia khác chạm (nổ lây) hoặc khi mình định kích (kich = tập id). KÍCH = phím SPACE, nổ MỌI quả của mình
    cùng lúc, và lần Space đó KHÔNG đặt bóng (đo lô 1: 12/12 lần, nổ sau 84-178 ms) -> còn quả nào trên sàn thì Space thường bị khoá.
  - BÓNG CHIÊU của boss: nổ HÌNH CHỮ NHẬT xuyên vật cản (không phải chữ thập). che = True: đã có kế hoạch bật khiên đúng lúc nổ (còn đủ giờ +
    còn khiên) nên chưa coi là nguy; quá hạn mà khiên chưa xác nhận thì hiện nguyên vùng nổ ra.
  - Ô CÓ ĐINH: bóng nào thả vào đó là nổ ngay.
"""
import nguy
from cua import Cua, BanThem, TamThem, bong_gia
from duong import San, MAI, buoc_tu, cs, gop, o_cua, tam_px
from kieu import Khoang, COT, HANG
from nhat_vang import nhat_thu
from tam import TamBong
from di_dung import diem_truot, truot

NGAY = 2.99                                                 # bóng giả định "đặt từ ngần này giây trước" = sắp nổ ngay


class BanBoss(BanThem):
    def __init__(self, ban, them, now, xa, kich, ep=None, tre=None): super().__init__(ban, them, now); self.xa, self.kich, self.ep, self.tre = xa, kich, ep or {}, tre or {}

    def du_bao_goc(self, b, now):
        if b.id in self.kich: return now, now + 0.3
        if b.id in self.xa and not b.mat: return now + 60.0, now + 60.0
        som, muon = self.g.du_bao_goc(b, now); e = self.ep.get(b.id); som -= self.tre.get(b.id, 0.0)      # bóng hiện ra ngay sau 1 đợt mất gói: thật ra nó đã được đặt từ trước đó
        return (min(som, e), muon) if e is not None and not b.mat else (som, muon)


class TamBoss:
    """tầm khi có boss: pw đọc được / bóng mình thì đúng số đó; mọi bóng khác (boss, đồng đội, không rõ chủ) giả định dài"""
    def __init__(self, tam, dai): self.g, self.dai = tam, dai
    def __getattr__(self, k): return getattr(self.g, k)
    @property
    def may(self): return {}                                # không có hồ sơ tầm: cửa coi ai cũng có tầm dài
    def tam_ne(self, id):
        tb = self.g.tam_cua(id); n, chac = self.g.tam_ne(id)
        return (n, chac) if tb is not None and (tb.minh or tb.nguon == "pw") else (max(n, self.dai), False)


class CuaBoss(Cua):
    def __init__(self, so, ts, tsb, tt): super().__init__(so, ts, tt); self.tsb = tsb; self.bat = False; self.xoa()

    def xoa(self): super().xoa(); self.dinh = set(); self.xa = set(); self.cho_no = []; self.het_khien = 0.0; self.vang = False; self.chieu = {}; self.che = False; self.du_kien = None; self.no_chieu = {}; self.dang_kich = None; self.sap_thoat = None; self.giu = None; self.kich_space = False; self.xa_minh = frozenset(); self.dinh_ke = frozenset(); self.tre_bong = {}; self.k_het = None; self.chua = frozenset()

    def dat_trang_thai(self, bat, dinh, xa, now):
        """gọi TRƯỚC moi_nhip"""
        m = self.tt.minh; self.bat, self.dinh, self.xa, self.now = bat, dinh, xa, now; self.kich_space = False
        self.xa_minh = frozenset(i for i in xa if i in self.tt.bong_minh)                     # tam.cap_nhat nhận chủ ngay nhịp bóng hiện; bong_minh cập nhật trong quyet nên trễ 1 nhịp
        ms = m.get("khien_ms") or 0; self.het_khien = 0.0
        if bat and m.get("khien") and ms > 0:
            het = now + ms / 1000; cu = self.k_het      # mất gói thì số ms ĐỨNG YÊN (091523: khiên "còn 3,0 s" suốt 6 s rồi gục) -> trong 1 lần khiên, giờ hết chỉ được lùi về sớm hơn
            self.k_het = het if cu is None or het > cu + 1.0 and self.mang_tot else min(het, cu); self.het_khien = self.k_het - self.tsb["bien_khien"] if self.k_het > now else 0.0
        else: self.k_het = None
        self.cho_no = [c for c in self.cho_no if now - c[1] < self.tsb["cho_bong"]]

    mang_tot = True

    def _may_gan(self):
        """như nao/ nhưng boss tính xa hơn (5 bước, tầm 10): nó chạy 8 ô/s, tới bịt ngõ cụt trong nửa giây (082233 giây 49,5)"""
        cu = self._may; r = super()._may_gan()
        if cu is None and self.bat and self.o_boss is not None:
            for i in buoc_tu(self.san, [self.o_boss], self.tsb["buoc_boss"]): r[i] = max(10, r.get(i, 0))
        return r

    o_boss = None

    def khien_con(self): return max(0.0, self.het_khien - self.now) if self.het_khien else 0.0

    def da_bam_space(self, i, t, tam):
        if self.kich_space: self.kich_space = False; return            # Space này là lệnh KÍCH: không có bóng mới
        if self.bat and i in self.dinh: self.cho_no.append((i, t, tam))
        else: super().da_bam_space(i, t, tam)

    dang_tieu = {}                                                      # {id bóng: giờ sớm nhất Phi tiêu ĐÃ ném làm nó nổ}

    def _lich(self, them=(), kich=None, som=None):
        if not self.bat: return super()._lich(them)
        ban, tam, now = self.ban, self.tam, self.now; gia = {}; tb = {}; thu = kich is not None or som is not None
        if kich is None and self.dang_kich and now - self.dang_kich[1] < self.tsb["cho_bong"]: kich = self.dang_kich[0]
        kich = kich or frozenset()      # ĐÃ bấm kích, chưa thấy nổ: nổ bất cứ lúc nào
        ds = [(i, now - NGAY if i in self.dinh else t, s) for i, t, s in self.cho + list(them)] + [(i, now - NGAY, s) for i, _, s in self.cho_no]
        for n, (i, t, s) in enumerate(ds): gia[-10 - n] = bong_gia(-10 - n, i, t); tb[-10 - n] = TamBong(-10 - n, (), s, "minh", True, s, None, True)
        hcn = self._chu_nhat(); ep = {b.id: a for o, a, _, _ in hcn for b in ban.bong.values() if not b.mat and b.id not in self.chieu and (b.c, b.r) in o}      # bóng nằm trong vùng chiêu: nổ lây theo
        for i, t in {**self.dang_tieu, **(som or {})}.items(): ep[i] = min(t, ep.get(i, t))      # Phi tiêu: nổ từ giờ sớm nhất tiêu tới nơi (trượt thì vẫn nổ đúng giờ cũ nên giữ giờ muộn)
        ok = {(k.c, k.r) for k in (ban.bong.get(i) for i in kich) if k is not None}
        if ok: ep.update({b.id: now for b in ban.bong.values() if not b.mat and b.id not in kich and (b.c, b.r) in ok})      # bóng cùng ô nổ theo
        bt = BanBoss(ban, gia, now, self.xa, kich, ep, self.tre_bong); tt_ = TamThem(tam, tb); cu = {i: b for i, b in bt.bong.items() if b.mat}
        if cu:                                              # bóng ĐÃ nổ không kéo được bóng đang còn nổ theo (nổ dây là cùng nhịp; tia đang cháy không làm bóng mới thả nổ: 40/40) -> tính riêng 2 nhóm.
            het = bt.bong; bt.bong = {i: b for i, b in het.items() if not b.mat}; lich = nguy.tinh(bt, tt_, self.so, now); bt.bong = cu; l2 = nguy.tinh(bt, tt_, self.so, now); bt.bong = het      # trộn chung thì chiêu thả ngay sau 1 vụ nổ bị tưởng là nổ liền: 2 nick cùng phí khiên (091358 giây 11,8)
            for o, ks in l2.o.items(): lich.o[o] += [k for k in ks if k.nguon != -1]
            lich.du_bao.update(l2.du_bao)
        else: lich = nguy.tinh(bt, tt_, self.so, now)
        yen = {i for i in self.xa if i not in kich and i in lich.du_bao and not lich.du_bao[i][2]}          # bóng điều khiển không bị lây: chưa nguy
        if yen:
            for o in list(lich.o): lich.o[o] = [k for k in lich.o[o] if k.nguon not in yen]
        c = self.tsb["chieu"]; an = set()
        for o, a, z, i in hcn:
            d = lich.du_bao.get(i); b = self.ban.bong.get(i)
            if b is not None: d = min((lich.du_bao[k.id] for k in bt.bong.values() if k.id in lich.du_bao and k.id not in yen and (k.c, k.r) == (b.c, b.r)), default=d)      # bóng khác nằm CÙNG Ô cũng kéo nổ theo
            lay = d is not None and d[0] < a - 0.05          # bị bóng khác nổ lây: chiêu nổ SỚM (chưa biết game có cho lây không: tính phía xấu)
            if lay: a = d[0]
            if not them and not thu and i >= 0: self.no_chieu[i] = (a, a + 2 * c["bien_no"] + c["tia"] + c["bien_tia"] if lay else z)
            if self.che and (not lay or self.no_chieu.get(i, (0,))[0] <= a + 0.05): an.add(i); continue      # khiên đã lên lịch che đúng lúc này; lệnh đang xét làm nó nổ sớm hơn lịch thì KHÔNG che
            for q in o: lich.them(q, Khoang(a, z, i, "chieu", True))
        if self.sap_thoat and not them and not thu:              # boss đang nhốt, sắp thả chiêu xuống ô nó: bóng nào nổ trúng ô đó SAU lúc ấy thì chiêu nổ lây, có khi chỉ 0,2 s sau khi hiện
            o, t = self.sap_thoat; a = min((max(k.som, t) for k in lich.o.get(o, ()) if k.loai != "tia_that" and k.nguon in lich.du_bao and lich.du_bao[k.nguon][1] - 0.1 > t), default=None)      # chỉ bóng có thể nổ SAU lúc nó thoát sớm nhất (giờ nổ muộn nhất đã cộng ~0,1 s biên). Tia ĐANG cháy không làm bóng mới thả nổ (40/40 bóng, bản ghi 18-19/12)
            self.no_chieu[-5000] = (a, a + 2 * c["bien_no"] + c["tia"] + c["bien_tia"]) if a is not None and a < t + c["no"] - c["bien_no"] - 0.3 else None
        if an:
            for o in list(lich.o): lich.o[o] = [k for k in lich.o[o] if k.nguon not in an]
        for q in self.dinh_ke: lich.them((q % COT, q // COT), Khoang(now, now + 0.95, -3, "dinh_ke", True))      # ô Đinh có người khác đứng sát: nó thả bóng là nổ tức khắc -> đừng ĐI VÀO tia của ô đó
        for x in ban.tia:
            hien = now - ((0.48 if x.loai == 0 else self.so.tia_song_con) - x.con)
            lich.them((x.c, x.r), Khoang(now, max(now, hien + self.so.tia_song) + self.so.bien_tan, -1, "tia_that", True))
        return bt, lich

    def chieu_gan(self, now):
        """có chiêu đang nằm mà bật khiên bây giờ sẽ phí (hết trước lúc nổ)"""
        return any(i in self.no_chieu and self.no_chieu[i][1] - now > self.tsb["khien_dai"] - self.tsb["bien_khien"] for i in self.chieu if i in self.ban.bong and not self.ban.bong[i].mat)

    def _chu_nhat(self):
        """[(tập ô, sớm, muộn, id)] của mọi bóng chiêu đang nằm + chiêu dự kiến (boss đang nhốt, sắp thoát)"""
        c = self.tsb["chieu"]; ra = []; luoi = self.ban.luoi; ds = [(b.c, b.r, t, i) for i, t in self.chieu.items() for b in (self.ban.bong.get(i),) if b is not None and not b.mat]
        if self.du_kien: ds.append((*self.du_kien, -5000))
        for bc, br, t, i in ds:
            o = {(x, y) for x in range(max(0, bc - c["cot"]), min(COT, bc + c["cot"] + 1)) for y in range(max(0, br - c["hang"]), min(HANG, br + c["hang"] + 1)) if luoi[y * COT + x] != "1"}
            ra.append((o, max(self.now, t + c["no"] - c["bien_no"]), max(self.now, t + c["no"] + c["bien_no"]) + c["tia"] + c["bien_tia"], i))
        return ra

    def _san(self, bt, lich, gap=False):
        san = super()._san(bt, lich, gap)
        if not self.bat: return san
        if not gap:
            for i in self.chua: san.di[i] = False                  # nick né chừa đồ tăng sức cho nick đánh: không giẫm qua (chỉ khi đang đứng chỗ sạch)
        e = self.het_khien
        if e > self.now:                                    # khiên: chỉ còn phần tia sau lúc hết khiên
            for i, ks in enumerate(san.khoang):
                if ks:
                    m = [(max(a, e), b) for a, b in ks if b > e]; san.khoang[i] = gop(m) if m else (); san.sach_tu[i] = san.khoang[i][-1][1] if m else -MAI
                    if not m: san.cam_qua.discard(i)
        if self.vang or any(d.ma in self.tsb["vang"]["tui_do"] for d in self.ban.mau.do):      # boss gục: mọi món lạ; chưa gục: chỉ túi đỏ
            for d in self.ban.mau.do:
                if (nhat_thu(d.ma) if self.vang else d.ma in self.tsb["vang"]["tui_do"]) and 0 <= d.c < COT and 0 <= d.r < HANG and san.luoi[cs((d.c, d.r))] == "0": san.di[cs((d.c, d.r))] = True
        return san

    def diem_toi(self, x, y, h, dt=None):
        """+ TRƯỢT LÀN: ép phím ngang vào vật cản mà hơi lệch xuống là game tự đẩy mình xuống làn dưới (82 / 83 lần, 70 trận BLUEE)"""
        if not self.bat or h is None or truot(self.san, x, y, h, self.now) is None: return super().diem_toi(x, y, h, dt)
        return diem_truot(self.san, x, y, h, self.tt.toc(self.now) * ((self.ts["tam_xet"] if dt is None else dt) + 0.035), self.now)      # + 0,035 s: đổi phím xong 1-2 khung hình sau mới hết trượt

    def duyet_dat(self, x, y, h, suat, du=None):
        """du = biên dư đòi hỏi riêng cho quả NỐI (nhỏ hơn du_dat 0,15 của quả thường: giờ nổ của gốc đã biết chắc, biên ~0,2 s của lịch nguy vẫn giữ nguyên)"""
        if du is None: return super().duyet_dat(x, y, h, suat)
        cu = self.ts; self.ts = {**cu, "du_dat": du}
        try: return super().duyet_dat(x, y, h, suat)
        finally: self.ts = cu

    def duyet_kich(self, x, y):
        """bấm Space kích MỌI bóng điều khiển của mình ngay bây giờ: mình không chạm tia và còn đường trú"""
        if not self.xa_minh: return False
        bt, l = self._lich(kich=self.xa_minh); san = self._san(bt, l); x1, y1 = self.diem_toi(x, y, self.giu, 0.05)      # đang chạy: phải an toàn cả ở chỗ trôi tới trước khi đổi được hướng
        if not (san.sach_diem(x, y, self.now) and san.sach_diem(x1, y1, self.now)): return False
        return not san.cham(x, y, self.now + 0.05)[0] and not san.cham(x1, y1, self.now + 0.05)[0] and bool(self._ds_tru(san, x, y))

    def duyet_no(self, x, y, h, som, du):
        """ném Phi tiêu: som = {id bóng: giờ sớm nhất tiêu làm nó nổ}. Được đứng trong tia quả đó miễn là giữ mặt hướng h thêm một nhịp rồi vẫn kịp ra với biên `du` giây"""
        bt, l = self._lich(som=som); san = self._san(bt, l); x1, y1 = self.diem_toi(x, y, h, 0.015)
        if san.cham(x, y, self.now)[0] or san.cham(x1, y1, self.now + 0.05)[0]: return False
        cu = san.now; san.now = self.now + 0.05                           # giữ mặt 0,05 s rồi mới bước được
        try: kq = san.tim2(x1, y1); return any(kq.du(j) >= du for j in kq.sach)
        finally: san.now = cu

    def duyet_dinh(self, x, y, i):
        """thả bóng lên ô Đinh mình đang đứng: nổ ngay dưới chân. Chỉ khi khiên ĐÃ XÁC NHẬN còn đủ lâu và sau khi hết khiên vẫn có đường"""
        if o_cua(x, y) != i or max(abs(x - tam_px(i)[0]), abs(y - tam_px(i)[1])) > 20 - self.ts["bien_space"]: return False, "sat_ranh"
        if self.khien_con() < self.tsb["khien_can"]: return False, "khien_khong_du"
        bt, l = self._lich([(i, self.now - NGAY, self.tt.minh["suc"])]); san = self._san(bt, l)
        if san.cham(x, y, self.now)[0]: return False, "cham_tia"
        return (True, "") if self._ds_tru(san, x, y) else (False, "khong_co_o_tru")

    def bit_loi(self, x, y, h, i, o_boss, tam):
        """đặt bóng ở ô i rồi boss thả ngay 1 quả ở 1 trong `o_boss`: có ô nào bịt hết đường sống của mình không (071332 giây 42,1: kẹt giữa 2 quả rồi gục)"""
        x1, y1 = self.diem_toi(x, y, h, self.ts["du_doan"]); suc = self.tt.minh["suc"]
        for c in o_boss:
            bt, l = self._lich([(i, self.now, suc), (c, self.now + 0.1, tam)]); san = self._san(bt, l); kq = san.tim2(x1, y1)
            if not any(kq.du(j) >= 0.1 for j in kq.sach): return True
        return False

    def _ds_tru(self, san, x, y): return san.tim2(x, y).sach or san.tim2(x, y, cho=9.0).sach

