"""Cửa an toàn của não chuyên nghiệp = nao/cua.py + duyệt quả NỐI + MÓN (cách làm theo nao_boss/cua_boss.py, chép phần cần, không import):
  - KHIÊN đã xác nhận trong bộ nhớ: tia tắt hẳn trước giờ hết khiên (trừ bien_khien) không tính là nguy.
  - BÓNG ĐIỀU KHIỂN của mình không tự nổ: chỉ nguy khi bị lây (nằm trong tia quả khác: nổ cùng lúc quả đó) hoặc đã / đang xét bấm kích (no_som).
  - Ô CÓ ĐINH: bóng nào thả vào là nổ ngay.
  - no_som = {id bóng: (sớm, muộn)}: quả sẽ nổ sớm vì mình kích / ném phi tiêu.
"""
import copy
from nap_mon import nap_mon
import nguy
from cua import Cua, BanThem, TamThem, bong_gia
from duong import San, MAI, BEN, VEC, o_phu, phu_nho, gop, o_cua, tam_px
from kieu import Khoang, COT
from tam import TamBong
import nua_o

di_dung, _dn = nap_mon("di_dung", "don_no")
NGAY = 2.99                                                 # bóng giả định "đặt từ ngần này giây trước" = sắp nổ ngay
TRE_HIEN = 0.09                                             # bấm Space -> bóng hiện, mạng bình thường (SO_DO.md: 83-90 ms)


# ---- CHỖ TRÚ THEO ĐIỂM (gói 2 tư duy nửa ô 23/12/2026, công tắc vong.tron_diem; dùng chung cho cửa thả quả nối và lúc trốn sau khi thả) ----
TRON = {
    "dy": 12.0,                       # px lệch XUỐNG của điểm trú kiểu "duoi" (tia ngang hàng mình còn 32 x 4 = 128 px²; hàng dưới phải sạch)
    "dx": 22.0,                       # px lệch NGANG của điểm trú kiểu "ben" (tia cột mình còn 14 x 15 = 210 px², xê 4 px 270; cột bên phải sạch)
    "troi": 0.0285,                   # s trôi khi đổi phím (= dnc.tre_p95): vùng đứng chừa hai đầu
    "lac": 3.0,                       # px thêm cho quãng lắc dọc
    "han": 0.9,                       # s: các đợt tia bắt đầu trong ngần này giây thuộc "đợt đang trốn"; phải đứng yên được tới khi chúng tắt hẳn
    "o_ben": 0.6,                     # s: ô bên không có đợt tia nào bắt đầu trong ngần này giây thì được coi là chỗ tới (còn đợt sau thì phải đi tiếp được từ đó)
    "du_may": 0.03,                   # s: thử máy thả ngay cho QUẢ NỐI thì đường sống phải còn dư ngần này (soi 1 #3; cách cũ: >= 0)
    "du_du": 0.2,                 # s: ô sạch kiểu cũ đã dư ngần này thì khỏi tìm điểm
}
_NHO_VUNG = {}


def _vung_yen(loai, s, nong, v, c, troi, lac):
    """vùng đứng (px so với tâm ô mốc) của điểm trú có qua thước nua_o.dinh ở mọi điểm không; nong = tập (dc, dr) ô có tia quanh ô mốc. Nhớ theo hình -> (vùng, được)"""
    k = (loai, s, nong, round(v), round(troi, 1)); r = _NHO_VUNG.get(k)
    if r is None:
        from duong_nc import _moc
        dai = 2 * troi + lac
        if loai == "duoi": z = (-(troi + 1.5), troi + 1.5, TRON["dy"] - 1.0, TRON["dy"] + dai)
        else: a, b = TRON["dx"] - 1.0, TRON["dx"] + troi + 1.5; z = (*((a, b) if s > 0 else (-b, -a)), *((1.0 - dai, 1.0) if loai == "ben_tren" else (-1.0, 1.0) if loai == "ben_tuong" else (0.0, dai)))
        e = nua_o.sai_so(v, c); tia = [(3 + a, 3 + b) for a, b in nong]; X, Y = 140.0, 140.0      # ô mốc giả (3, 3)
        ok = not any(nua_o.dinh(x, y, tia, v, c) for x in _moc(X + z[0], X + z[1], (-16, 16), e) for y in _moc(Y + z[2], Y + z[3], (4, 19), e))
        if len(_NHO_VUNG) > 4000: _NHO_VUNG.clear()
        r = _NHO_VUNG[k] = (z, ok)
    return r


class SanDiem(nua_o.SanLech):
    """sân THỬ của cửa quả nối (CuaPro.diem_bat): tim() biết thêm chỗ trú theo điểm (CuaPro.diem_tru) như ô sạch, khoá ô * 16 + 14. Bản sao của san_them (thử máy thả thêm 1 quả) giữ lớp này nên điểm trú được xét lại trên sân có quả đó"""
    cua = None; lech = None; tru = None
    def tim(self, x, y, cho=None, cam=(), qua=False):
        kq = nua_o.SanLech.tim(self, x, y, cho, cam, qua)
        if qua or cam or self.cua is None: return kq
        if kq.sach and max(kq.du(j) for j in kq.sach) >= TRON["du_du"]: return kq
        r = self.tru = self.cua.diem_tru(self, x, y, self.cua.giu if self.cua.diem_that and abs(self.now - self.cua.now) < 1e-9 else None)      # hỏi để bấm NGAY thì thân còn trôi theo phím đang giữ, như lúc trốn thật (soi 1 #2: thiếu thì dư cửa hứa cao hơn thật giữa 13, tối đa 74 ms); hỏi trước cho giờ khác thì không biết phím nào
        if r is not None:
            i = r["o"]; k = i * 16 + 14
            if i not in kq.sach or r["du"] > kq.du(i): kq.nut[k] = (r["t"], None, self.now, r["du"], None if i == kq.i0 else i); kq.sach[i] = r["t"]; kq.khoa_sach[i] = k; kq.o_qua.discard(i)
        return kq


class BanPro(BanThem):
    def __init__(self, ban, them, now, xa, no_som, gio_bam=None): super().__init__(ban, them, now); self.xa, self.no_som, self.gio_bam = xa, no_som, gio_bam or {}
    def du_bao_goc(self, b, now):
        if not b.mat:
            e = self.no_som.get(b.id)
            if e: return max(e[0], now), max(e[1], now + 0.02)
            if b.id in self.xa: return now + 60.0, now + 60.0
            t = self.gio_bam.get(b.id)
            if t is not None:                                               # bóng của lệnh MÌNH hiện trễ bất thường (mạng): lịch nổ theo GIỜ BẤM như lúc còn chờ hiện, không theo lúc mới thấy (091251: #4 hiện trễ 349 ms, #92 trễ 2,8 s)
                so = self.g.so; som = max(now, t + so.no_sau_min - so.bien_no); muon = t + TRE_HIEN + so.no_sau_max + so.bien_no
                if now > muon: muon = now + so.qua_gio_gia_han
                return min(som, muon), muon
        return self.g.du_bao_goc(b, now)


class CuaPro(Cua):
    def __init__(self, so, ts, tsp, tt): super().__init__(so, ts, tt); self.tsp = tsp; self.nl = nua_o.thong_so(tsp); self.xoa_mon()

    san_thu = None; kq_thu = None; thu_ke = ()
    lech_o = None; ranh_thuoc = False                       # lech_o = (ô P, phía ±1, giờ được rời chỗ | None): não đang THẢ LỆCH quả nối ở ô P -> sân có thêm lối góc dưới (nua_o.SanLech); ranh_thuoc: lần duyet_dat vừa rồi qua được nhờ thước nửa ô
    ket = None
    tren_duong = False                                      # não báo thân đang ở trên ĐƯỜNG MOVE NÂNG CAO (duong_nc.py; lệch ngang ~17 px có chủ đích): duyet_dat được hỏi thước bom_chac thay cho phép so hộp, như lúc kẹt sát ranh
    def xoa(self): super().xoa(); self.xoa_mon(); self.lech_o = self.ket = self.tam = None; self.tren_duong = False

    def ket_ranh(self, x, y):
        z = self.ket
        return (z is not None and z[0] == o_cua(x, y) and self.now - z[1] >= self.nl["ket_giay"]
                and max(abs(x - z[2]), abs(y - z[3])) <= self.nl["ket_px"])

    def nho_ranh(self, m, q):
        """Đếm chuỗi quyết định bị bác, kể cả nhịp dùng lại lý do trong bac_dat."""
        if m is None or q.space or not (q.bac.endswith("sat_ranh") or q.bac == "hoan_nhip_sau"):
            self.ket = None
            return
        # Bóng luôn đặt tại ô thân, kể cả đang định tới đích khác.
        z = self.ket; o = o_cua(m.x, m.y)
        if not z or z[0] != o or max(abs(m.x-z[2]), abs(m.y-z[3])) > self.nl["ket_px"]:
            self.ket = None if q.bac == "hoan_nhip_sau" else (o, self.now, m.x, m.y)
    def xoa_mon(self):
        self._san_kip = {}
        self.dinh = set(); self.xa = frozenset(); self.het_khien = 0.0; self.dang_no = {}; self.kich_space = False; self.dinh_ke = (); self.lan = {}; self.vet_bong = {}; self.gio_bam = {}; self.ghi_tre = []
        self.da_xet_id = set(); self.thu_ke = ()

    def dat_mon(self, now, dinh, xa, dinh_ke=()):
        """gọi TRƯỚC moi_nhip: trạng thái món đọc từ bộ nhớ"""
        m = self.tt.minh; ms = m.get("khien_ms") or 0; self.now = now; self.kich_space = False
        self.het_khien = now + ms / 1000 - self.tsp["bien_khien"] if m.get("khien") and ms > 0 else 0.0
        self.cho = [c for c in self.cho if c[0] not in self.dinh or c[0] in dinh]      # Đinh vừa mất = quả trên đó đã nổ
        self.dinh, self.xa, self.dinh_ke = dinh, xa, dinh_ke; self.dang_no = {i: e for i, e in self.dang_no.items() if now < e[1] + 0.15}

    lay_mon = None
    def moi_nhip(self, ban, tam, now):
        self._san_kip.clear()
        self.ban, self.tam, self.now = ban, tam, now
        if self.lay_mon: self.lay_mon(now)
        self.lan = self._lan_bong() if ban.luoi else {}
        self._doi_chieu(ban, now); cu = self.ts["cho_hien_bong"]; self.ts["cho_hien_bong"] = 1e9      # lệnh chờ đã lọc ở _doi_chieu; nao/cua.py (bản chung 2 não, KHÔNG sửa) chỉ còn bỏ lệnh ở ô đã có bóng
        self.tre_dung = getattr(self.tt, "tre_cu", 0.0); self.tre_bo = False
        try:
            san = super().moi_nhip(ban, tam, now); m = ban.minh
            if self.tre_dung > 0 and m is not None and not m.nhot and not san.tim2(m.x, m.y, cho=9.0).sach:      # dời sớm cả `tre` giây thì KHÔNG còn đường nào (theo lịch đó mình "đã dính"): đứng im chịu trận là tệ nhất (bàn trễ 091251 giây 51: kẹt cứu nguy 1,3 s ngay trong vùng sắp nổ)
                self.tre_dung = 0.0; self.tre_bo = True; self.san = san = self._san(self.bt, self.lich); self._gap = None      # -> nhịp này tính theo giờ thấy được để CHẠY RA; não không thả gì lúc này (duyet_dat bác)
            return san
        finally: self.ts["cho_hien_bong"] = cu

    tre_dung = 0.0; tre_bo = False
    def duyet_dat(self, x, y, h, suat, lech=False):
        """Giữ hộp cũ, trừ khi kẹt thật hoặc duyệt riêng tư thế lệch đã đứng chắc."""
        self.thu_ke = ()
        self.ranh_thuoc = False
        if self.tre_bo: return False, "mang_tre_het_duong", None
        r = super().duyet_dat(x, y, h, suat)
        if r[0]:
            i = o_cua(x, y)
            doan, chac = self.do_bom(x, y, h)
            if chac and doan == i: return r
            # Hai khả năng loại trừ nhau. Mỗi lần chỉ thêm MỘT quả.
            o = {doan}
            if not chac:
                bien = self.nl["bien"]
                for px, py in self._diem_bom(x, y, h, None):
                    for a in (-bien, bien):
                        for b in (-bien, bien):
                            o.add(nua_o.bom_roi_diem([(px + a, py + b)], self.nl)[0])
            chinh = self.san_thu
            x1, y1 = self.diem_toi(x, y, h, self.ts["du_doan"])
            ke = []
            try:
                for j in sorted(o - {i}):
                    if self.san.luoi[j] != "0" or j in self.san.bong or any(z[0] == j for z in self.cho):
                        return False, "o_ke_bi_chan", None
                    san = self._san(*self._lich([(j, self.now, self.tt.minh["suc"])]))
                    kq = san.tim2(x1, y1)
                    if not any(kq.du(q) >= self.ts["du_dat"] for q in kq.sach):
                        return False, "o_ke_het_loi", None
                    ke.append((j, san, kq))
            finally: self.san_thu = chinh
            self.thu_ke = ke
            return r
        if r[1] != "sat_ranh" or not (lech or self.tren_duong or self.ket_ranh(x, y)) or not self.bom_chac(x, y, h): return r
        ts = self.ts; cu = ts["bien_space"]; ts["bien_space"] = -1e9         # chỉ bỏ phép so hộp; "sau du_doan giây vẫn trong ô" của bản chung giữ nguyên
        try: r = super().duyet_dat(x, y, h, suat)
        finally: ts["bien_space"] = cu
        self.ranh_thuoc = r[0]
        return r

    giu = None                                              # phím hướng ĐANG giữ từ nhịp trước (não gán đầu mỗi nhịp): thân còn đi theo nó vài ms sau khi đổi phím
    def bom_chac(self, x, y, h, con=None):
        o, chac = self.do_bom(x, y, h, con)
        return chac and o == o_cua(x, y)

    def _diem_bom(self, x, y, h, con):
        c = self.nl; con = c["tre_mau"] + c["quyet"][1] if con is None else con; ta = min(con, c["tre_mau"] + c["tre_phim"]); g = self.giu
        x1, y1 = self.diem_toi(x, y, g, ta) if g is not None else (x, y)
        x2, y2 = self.diem_toi(x1, y1, h, con - ta) if con > ta and h is not None else (x1, y1)
        return [(x, y), (x1, y1), (x2, y2)]

    def do_bom(self, x, y, h, con=None):
        """thước (a): Space (đã / sắp bấm) mà từ nhịp này giữ hướng h thì bom CHẮC rơi vào ô đang đứng không. Thân đi theo phím đang giữ thêm tre_mau + tre_phim giây rồi mới theo h, tới hết quãng game chốt ô
        (con = giây còn lại của quãng đó tính từ mẫu này; None = vừa bấm ở nhịp này). Quãng đi có tính vật cản + trượt làn (diem_toi)"""
        c = self.nl; con = c["tre_mau"] + c["quyet"][1] if con is None else con; ta = min(con, c["tre_mau"] + c["tre_phim"]); g = self.giu
        diem = self._diem_bom(x, y, h, con)
        o, chac = nua_o.bom_roi_diem(diem, c)
        if not chac:
            px, py = self.diem_toi(x, y, g, min(ta, c["quyet_tb"])) if g is not None else (x, y)
            o = nua_o.bom_roi_diem([(px, py)], c)[0]
        return o, chac

    def _doi_chieu(self, ban, now):
        """LỆNH BOM CHƯA HIỆN (review lô 6, P0; bản chung quên sau cho_hien_bong = 0,25 s dù mạng đang trễ):
          - bóng hiện ĐÚNG Ô sau lúc bấm = của lệnh đó; hiện trễ hơn tre_hien_la thì nhớ {id: giờ bấm} để lịch nổ tính theo giờ bấm (BanPro.du_bao_goc);
          - chưa hiện: giữ tiếp tới cho_toi_da giây khi từ lúc bấm mạng có dấu hiệu trễ (TinPro.t_nhay) hoặc ô còn Đinh (Space trên Đinh: Đinh mất mới là đã nổ; 091251 giây 47,81: quên sau 0,25 s, 0,68 s sau nó mới nổ);
          - mạng sạch thì y như cũ: quá cho_hien_bong mà không thấy = lệnh bị nuốt, bỏ."""
        c = self.tsp["cu"]; han = self.ts["cho_hien_bong"]; o_b = {b.r * COT + b.c: b for b in ban.bong.values() if not b.mat}; giu = []; nhay = getattr(self.tt, "t_nhay", -9.0)
        # Ưu tiên khớp đúng ô. Chỉ dùng ô kề khi duy nhất theo cả hai chiều.
        ke = {}
        if self.cho:
            dung = {z[0] for z in self.cho}
            # Nạp lệnh cũ có thể đi trước moi_nhip đầu tiên của trận.
            tam = getattr(self, "tam", None)
            for i, b in o_b.items():
                if i in dung or b.id in self.da_xet_id or b.id in self.gio_bam: continue
                if b.id not in self.tt.bong_minh and not (tam and (tb := tam.tam_cua(b.id)) and tb.minh): continue
                for k, (j, t, _) in enumerate(self.cho):
                    if j not in o_b and t < b.t_dau <= t + c["cho_toi_da"] and abs(i % COT - j % COT) + abs(i // COT - j // COT) == 1:
                        ke.setdefault(k, []).append(b)
        for k, z in enumerate(self.cho):
            b = o_b.get(z[0])
            if len(ke.get(k, ())) == 1:
                q = ke[k][0]
                if sum(q in ds for ds in ke.values()) == 1: b = q
            if b is not None:
                if b.t_dau >= z[1] - 0.02 and b.t_dau - z[1] > c["tre_hien_la"] and b.id not in self.gio_bam: self.gio_bam[b.id] = z[1]; self.ghi_tre.append((b.id, b.r * COT + b.c, round(b.t_dau - z[1], 3)))
                continue
            tuoi = now - z[1]
            if tuoi < han or tuoi < c["cho_toi_da"] and (z[0] in self.dinh or nhay >= z[1]): giu.append(z)
        self.cho = giu
        # Chỉ đối chiếu ô kề ở lần đầu thấy ID. Không biến ca mơ hồ thành
        # duy nhất vì một trong hai bóng vừa mất hoặc một lệnh hết hạn.
        self.da_xet_id = {b.id for b in o_b.values()}
        if self.gio_bam: self.gio_bam = {i: t for i, t in self.gio_bam.items() if i in ban.bong and not ban.bong[i].mat}

    def _lan_bong(self):
        """bóng đang LĂN (bị đá: 0,055 s / ô, lăn thẳng tới vật cản; SO_DO.md K): {id: ô sẽ dừng}"""
        now = self.now; luoi = self.ban.luoi; o_b = {b.r * COT + b.c for b in self.ban.bong.values() if not b.mat}; ra = {}
        for b in self.ban.bong.values():
            if b.mat: self.vet_bong.pop(b.id, None); continue
            i = b.r * COT + b.c; v = self.vet_bong.get(b.id)
            if v is None or v[0] == i: self.vet_bong[b.id] = (i, now, v[2] if v and now - v[1] < 0.2 else None) if v is None else v; v = self.vet_bong[b.id]
            else:
                dc, dr = i % COT - v[0] % COT, i // COT - v[0] // COT; h = next((h for h, (a, e) in enumerate(VEC) if (a, e) == ((dc > 0) - (dc < 0), (dr > 0) - (dr < 0))), None); self.vet_bong[b.id] = v = (i, now, h)
            if v[2] is not None and now - v[1] < 0.2:
                k = i
                while True:
                    j = next((j for g, j in BEN[k] if g == v[2]), None)
                    if j is None or luoi[j] != "0" or j in o_b: break
                    k = j
                if k != i: ra[b.id] = k
        return ra

    def _them_lan(self, lich):
        """vùng nổ của bóng đang lăn tính thêm ở ô nó sẽ dừng"""
        for id, k in self.lan.items():
            d = lich.du_bao.get(id)
            if d:
                for q in phu_nho(self.ban.luoi, k, min(self.tam.tam_ne(id)[0], 14))[0]: lich.them((q % COT, q // COT), Khoang(d[0], d[1] + self.so.tia_song + self.so.bien_tan + 0.3, id, "lan", True))
        return lich

    def khien_con(self): return max(0.0, self.het_khien - self.now)

    def da_bam_space(self, i, t, tam):
        if self.kich_space: self.kich_space = False; return  # MonDanh theo dõi riêng, chưa xác nhận có bom thường
        super().da_bam_space(i, t, tam)

    tach = True
    def _tinh(self, bt, tam, now):
        """nguy.tinh nhưng tính RIÊNG bóng đã nổ và bóng đang nằm: quả đã nổ (nao/ giữ thêm 0,5 s để dự báo tia) KHÔNG kéo nổ quả thả sau nó. Trộn chung thì quả vừa thả cạnh vụ nổ bị tưởng là
        nổ ngay (agent não boss tìm ra 19/12). Thùng quả đã nổ với tới: coi như đã vỡ khi tính tia của bóng đang nằm (báo rộng hơn, không hẹp hơn)"""
        het = bt.bong; cu = {i: b for i, b in het.items() if b.mat}
        if not cu or not self.tach or len(cu) == len(het): return nguy.tinh(bt, tam, self.so, now)
        luoi = bt.luoi; vo = set()
        try:
            bt.bong = cu; a = nguy.tinh(bt, tam, self.so, now); bt.bong = {i: b for i, b in het.items() if not b.mat}
            for b in cu.values(): vo |= {j for j in o_phu(b.luoi_no or luoi, b.r * COT + b.c, tam.tam_ne(b.id)[0])[1] if luoi[j] == "2"}
            if vo: bt.luoi = "".join("0" if i in vo else z for i, z in enumerate(luoi))
            lich = nguy.tinh(bt, tam, self.so, now)
        finally: bt.bong = het; bt.luoi = luoi
        for o, ks in a.o.items():
            for k in ks:
                if k.nguon != -1: lich.them(o, k)
        lich.du_bao.update(a.du_bao); return lich

    def _lich(self, them=(), no_som=None):
        ban, tam, now = self.ban, self.tam, self.now
        gia = {}; tb = {}; ns = {**self.dang_no, **(no_som or {})}
        for n, (i, t, s) in enumerate(self.cho + list(them)): gia[-10 - n] = bong_gia(-10 - n, i, now - NGAY if i in self.dinh else t); tb[-10 - n] = TamBong(-10 - n, (), s, "minh", True, s, None, True)
        bt = BanPro(ban, gia, now, self.xa, ns, self.gio_bam); lich = self._tinh(bt, TamThem(tam, tb), now)
        yen = {i for i in self.xa if i not in ns and i in lich.du_bao and not lich.du_bao[i][2]}
        if yen:
            for o in list(lich.o): lich.o[o] = [k for k in lich.o[o] if k.nguon not in yen]
        lay = {i for i in self.xa if i not in ns and i not in yen and i in lich.du_bao}      # Bóng điều khiển nằm trong tia quả khác: nổ THEO quả đó (đo 3 / 3), giờ muộn nhất = quả thường nổ muộn nhất, không phải +60 s
        if lay:
            tran = max((e[1] for i, e in lich.du_bao.items() if i not in self.xa), default=now + 60.0) - (now + 60.0)
            if tran < 0:
                for o in list(lich.o): lich.o[o] = [k._replace(muon=k.muon + tran) if k.nguon in lay else k for k in lich.o[o]]
        for q in self.dinh_ke:                                                # Đinh có địch đứng sát: nó thả bóng là nổ tức khắc
            q, a, b = q if isinstance(q, tuple) else (q, 0.0, 0.95)           # (ô, bắt đầu, hết) giây từ bây giờ: thước theo máy (mon.dinh_ke_may, MonDanh._dinh_ke); ô trơn = như cũ
            lich.them((q % COT, q // COT), Khoang(now + a, now + b, -3, "dinh_ke", True))
        for x in ban.tia:
            hien = now - ((0.48 if x.loai == 0 else self.so.tia_song_con) - x.con)
            lich.them((x.c, x.r), Khoang(now, max(now, hien + self.so.tia_song) + self.so.bien_tan, -1, "tia_that", True))
        return bt, self._them_lan(lich)

    def _san(self, bt, lich, gap=False):
        """+ khiên; nhớ sân của lần thử gần nhất (đã có quả định đặt) để đếm ô thoát sau khi thả"""
        self.tt.duoc_giam = gap
        try: san = self.san_thu = super()._san(bt, lich, gap)
        finally: self.tt.duoc_giam = False
        if self.lech_o is not None:
            o, s, _ = self.lech_o
            goc = nua_o.o_goc(o, s)
            if goc and all(san.di[i] and i not in san.bong for i in goc) and not san.khoang[goc[2]]:
                san.__class__ = nua_o.SanLech; san.lech = self.lech_o; san.nl = self.nl
        if self.diem_bat and not gap:
            if type(san) is San: san.__class__ = SanDiem; san.nl = self.nl
            elif type(san) is nua_o.SanLech: san.__class__ = SanDiem
            san.cua = self
        tre = self.tre_dung
        if tre > 0:                                                          # MẠNG TRỄ: máy chủ chấm trúng ở chỗ nó còn thấy mình (chỗ mình đứng `tre` giây trước) -> phải ra khỏi tia sớm hơn chừng ấy: mọi đợt nguy bắt đầu sớm lên (đầu kết thúc giữ nguyên = phía an toàn)
            for i, ks in enumerate(san.khoang):
                if ks: san.khoang[i] = gop([[a - tre, b] for a, b in ks])
        e = self.het_khien - tre                                             # khiên cũng hết "sớm" chừng ấy với chỗ máy chủ còn thấy mình
        if e > self.now:
            for i, ks in enumerate(san.khoang):
                if ks:
                    m = [(max(a, e), b) for a, b in ks if b > e]; san.khoang[i] = gop(m) if m else (); san.sach_tu[i] = san.khoang[i][-1][1] if m else -MAI
                    if not m: san.cam_qua.discard(i)
        return san

    kq_tai = None                                           # các lối trốn của lần duyet_tai vừa rồi (sân: san_thu)
    diem_that = False                                       # lần hỏi này là cho lệnh bấm ngay nhịp này (VongNoi._cua_diem đặt)
    diem_bat = False                                  # não bật quanh các lần hỏi cửa của QUẢ NỐI (VongNoi._cua_diem) khi vong.tron_diem: sân thử lúc đó là SanDiem
    def _doan_diem(self, san, diem, t, het):
        """đi qua các điểm (tốc san.v, mẫu 4 px) -> (an toàn, giờ tới, dư). Dư = giờ nổ sớm nhất của các ô thân đang chồng (tổng >= 256 px²) trừ lúc thân ở đó: chỉ đếm tới lúc thân RA khỏi tia.
        Giờ nổ trong san.khoang đã trừ đủ biên một lần (sớm nhất đo được + trễ máy chủ, ~0,2 s), ở đây không trừ thêm"""
        x, y = diem[0]; v = max(san.v, 60.0); du = 9.0; kh = san.khoang; at = self.nl["dt_an_toan"]
        def xet(px, py, tt):
            ch, _ = san.cham(px, py, tt)
            if ch: return -1.0
            tong = 0.0; som = 1e18
            for i in nua_o.o_than(px, py):
                for a, b in kh[i]:
                    if b > tt and a < het: tong += nua_o.chong(px, py, (i,)); som = min(som, a); break
            return som - tt if tong >= at else 9.0
        du = xet(x, y, t)
        if du < 0: return False, t, 0.0
        for x1, y1 in diem[1:]:
            q = abs(x1 - x) + abs(y1 - y); n = int(q // 4) + 1; dt = q / n / v
            for k in range(1, n + 1):
                t += dt; d = xet(x + (x1 - x) * k / n, y + (y1 - y) * k / n, t)
                if d < 0: return False, t, 0.0
                du = min(du, d)
            x, y = x1, y1
        return True, t, du

    def diem_tru(self, san, x, y, giu=None, dang=None):
        """CHỖ TRÚ THEO ĐIỂM tới được từ (x, y) lúc san.now -> {o, loai, s, P, vung (x0, x1, y0, y1), t, du, doc, troi} dư lớn nhất | None. Ô mốc = ô đang đứng + 4 ô kề, CÓ tia trong đợt đang trốn (ô sạch thì đường cũ đã biết).
        Kiểu "duoi": lệch xuống TRON.dy, ô dưới sạch. Kiểu "ben": lệch ngang TRON.dx sang cột bên sạch, lắc dọc ở nửa trên ("ben_tren") hoặc nửa dưới ("ben_duoi"), hay ép vào mép bàn / tường kín phía trên ("ben_tuong", không bị trượt).
        Phải đủ: (1) cả VÙNG đứng (chỗ lắc + trôi) qua thước nua_o.dinh với MỌI đợt tia tới khi đợt đang trốn tắt hẳn; (2) đường chữ L tới đó không chạm tia, thân không va vật cản; (3) tia tắt rồi từ đó còn đường đi tiếp.
        Máy thả thêm 1 quả: gọi lại trên sân của san_them (SanDiem tự làm). giu = phím đang giữ thật (lúc trốn): thân còn trôi theo nó. dang = (ô, loại, s) đang trú: ưu tiên giữ nếu vẫn được"""
        now = san.now; kh = san.khoang; i0 = o_cua(x, y); v = max(san.v, 60.0); troi = v * TRON["troi"]; di, bong = san.di, san.bong
        dau = [(x, y)]
        if giu is not None:
            D0 = self.diem_toi(x, y, giu, TRON["troi"])
            if abs(D0[0] - x) + abs(D0[1] - y) > 0.01: dau.append(D0)
        gan = [i0] + [j for _, j in BEN[i0]]; het = now
        for i in {j for g in gan for j in (g, *(q for _, q in BEN[g]))}:
            for a, b in kh[i]:
                if a < now + TRON["han"] and b > now: het = max(het, b)
        if het <= now: return None
        nong = lambda i: any(a < het and b > now for a, b in kh[i])
        mo = lambda c, r, q0=None: 0 <= c < COT and 0 <= r < 13 and di[r * COT + c] and (r * COT + c not in bong or r * COT + c == q0)
        cung = lambda c, r: r < 0 or san.luoi[r * COT + c] == "1"; ds = []
        for i in gan:
            c, r = i % COT, i // COT
            if not mo(c, r, i0) or not nong(i): continue
            cx, cy = tam_px(i); quanh = frozenset((a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if 0 <= c + a < COT and 0 <= r + b < 13 and nong((r + b) * COT + c + a))
            ung = []
            if mo(c, r + 1) and (0, 1) not in quanh: ung.append(("duoi", 0, TRON["dy"]))
            for s in (-1, 1):
                if not mo(c + s, r): continue
                if not any(a < now + TRON["o_ben"] and b > now for a, b in kh[i + s]): P = (cx + s * 40, cy); a = dau[-1]; ds.append((abs(P[0] - a[0]) + abs(P[1] - a[1]), i + s, "o_ben", s, P, (P[0] - 6.0, P[0] + 6.0, P[1] - 8.0, P[1] + 1.0)))      # ô bên chưa cháy trong đợt này: đi thẳng chữ L tới đó, đường theo ô thì phải về giữa ô kề trước rồi mới rẽ (tốn ~10 px khi đang ở khe)
                if (s, 0) in quanh: continue
                if mo(c, r - 1) and mo(c + s, r - 1): ung.append(("ben_tren", s, None))
                elif cung(c, r - 1) and cung(c + s, r - 1): ung.append(("ben_tuong", s, 0.0))
                if mo(c, r + 1) and mo(c + s, r + 1) and (s, 1) not in quanh: ung.append(("ben_duoi", s, None))
            for loai, s, dy in ung:
                z, ok = _vung_yen(loai, s, quanh, v, self.nl, troi, TRON["lac"])
                if not ok: continue
                a = dau[-1]; P = (cx + s * TRON["dx"], cy + (dy if dy is not None else min(max(a[1] - cy, z[2] + troi), z[3] - troi)))
                ds.append((abs(P[0] - a[0]) + abs(P[1] - a[1]), i, loai, s, P, (cx + z[0], cx + z[1], cy + z[2], cy + z[3])))
        ds.sort(); tot = None; a = dau[-1]
        for q, i, loai, s, P, z in ds:
            if tot is not None and q > 95: break
            trong = all(z[0] <= px <= z[1] and z[2] <= py <= z[3] for px, py in dau); r = None
            for doc in (True, False):
                g = (a[0], P[1]) if doc else (P[0], a[1])
                if any(not di[k] or k in bong and k != i0 for k in nua_o.o_than(*g)): continue
                ok, t, du = self._doan_diem(san, dau if trong else dau + [g, P], now, het)
                if ok and (r is None or du > r["du"]): r = {"o": i, "loai": loai, "s": s, "P": P, "vung": z, "t": now if trong else t, "du": min(du, 9.0), "doc": doc, "troi": troi, "het": het}
                if trong: break
            if r is None: continue
            uu = r["du"] + (0.03 if dang == (i, loai, s) else 0.0)
            if tot is None or uu > tot[0] + 1e-9:
                ben = loai == "o_ben"
                if any(k and k[-1][1] > het for k in kh) if not ben else kh[i]:      # còn đợt tia SAU đợt đang trốn: tắt rồi (o_ben: tới nơi rồi) phải đi tiếp được
                    cu = san.now; san.now = r["t"] if ben else het + 0.01
                    try: sau = San.tim(san, *P); sau = sau if sau.sach else San.tim(san, *P, cho=9.0, qua=True)
                    finally: san.now = cu
                    if not sau.sach: continue
                    if ben:
                        r["du"] = min(r["du"], max(sau.du(q) for q in sau.sach))
                        if tot is not None and r["du"] <= tot[0]: continue
                        uu = r["du"]
                tot = (uu, r)
        return tot and tot[1]

    def san_them(self, san, p, tp, tam):
        """bản sao nhẹ của `san` có thêm 1 bóng ĐỊCH thả ở ô p lúc tp (chặn đường + vùng nổ; p nằm trong tia sắp nổ thì nổ lây theo)"""
        s = copy.copy(san); s.khoang = list(san.khoang); s.sach_tu = list(san.sach_tu); s.bong = san.bong | {p}; so = self.so
        a = tp + so.no_sau_min - so.bien_no - self.ts["tre_server"] + self.ts["bot_bien_no"]; dai = 2 * so.bien_no + so.tia_song + 0.2
        for u, v in san.khoang[p]:
            if v > tp: a = min(a, max(u, tp)); break
        for c in phu_nho(san.luoi, p, tam)[0]: k = gop([list(z) for z in san.khoang[c]] + [[a, a + dai]]); s.khoang[c] = k; s.sach_tu[c] = k[-1][1]
        return s

    def song_neu_may_tha(self, san, x, y, may, t=None, du=0.0):
        """GIẢ SỬ mấy máy gần thả bom NGAY TẠI CHỖ chúng đang đứng (may = [(ô, tầm)]): bom đó chặn ô, và nằm trong vùng sắp nổ thì nổ lây theo, tia quét luôn lối ra -> từ (x, y) lúc t mình còn đường sống không.
        232433 giây 165,13: thả 2 quả nối cạnh máy, #308 hiện ngay ô nó đứng, không nằm trên đường ra nhưng tia nổ lây quét cột thoát -> dính (bàn cảnh 4 / 5 mốc)"""
        tp = (self.now if t is None else t) + 0.05; s = san
        for o, tam in may:
            if o not in s.bong and s.di[o]: s = self.san_them(s, o, tp, min(tam, 14))
        if s is san: return True
        if self.diem_bat: du = max(du, TRON["du_may"])                       # quả nối theo điểm trú: đòi dư thật, không chỉ >= 0
        cu = s.now; s.now = self.now if t is None else t
        try: kq = s.tim(x, y); kq = kq if kq.sach else s.tim(x, y, cho=9.0, qua=True)
        finally: s.now = cu
        return any(kq.du(j) >= du for j in kq.sach)

    def diem_toi(self, x, y, h, dt=None):
        """+ game TỰ TRƯỢT sang làn bên khi ép vật cản lúc lệch tâm (luật + số đo: ../mon/di_dung.py; trận 114418 bị trượt 3 lần vào làn vừa nổ). Cộng 0,035 s: đổi phím xong 1-2 khung hình sau mới hết trượt"""
        if h is None or di_dung.truot(self.san, x, y, h, self.now) is None: return super().diem_toi(x, y, h, dt)
        return di_dung.diem_truot(self.san, x, y, h, self.tt.toc(self.now) * ((self.ts["tam_xet"] if dt is None else dt) + 0.035), self.now)

    def duyet_don(self, x, y, h, suat, lech=False):
        """như duyet_dat, cho phép thả lúc thân đã gần ra khỏi ô (nửa ô) và dư ít hơn -> (được, lý do, dư giây lớn nhất)"""
        ts = self.ts; cu = ts["bien_space"], ts["du_dat"]; ts["bien_space"], ts["du_dat"] = self.tsp["bien_space"], self.tsp["du_don"]
        try: ok, vi, kq = self.duyet_dat(x, y, h, suat, lech) if lech else self.duyet_dat(x, y, h, suat)
        finally: ts["bien_space"], ts["du_dat"] = cu
        self.kq_thu = kq
        if not ok: return False, vi, 0.0
        du = max(kq.du(j) for j in kq.sach)
        for _, _, khac in self.thu_ke: du = min(du, max(khac.du(j) for j in khac.sach))
        return True, "", min(9.0, du)

    def duyet_tai(self, o, t, huong_ra=None, may=(), truoc=(), dung=None):
        """hỏi TRƯỚC: lúc t (tương lai) đứng ở ô o (lệch sẵn 9 px về phía ô `huong_ra`) mà thả thì cửa có cho không -> dư giây lớn nhất (< 0: không có chỗ trú). Cùng lịch, cùng biên với duyet_don.
        Lô 4b: 11 / 86 vòng nối đi tới nơi mới biết cửa không bao giờ cho thả dù gốc còn 0,5 s"""
        bt, l = self._lich([(i, g, self.tt.minh["suc"]) for i, g in truoc] + [(o, t, self.tt.minh["suc"])]); san = self._san(bt, l); cu = san.now; san.now = t; x, y = tam_px(o)      # truoc = [(ô, giờ)] quả của vòng sẽ bấm trước quả này (lô 5: hỏi quả hai TRƯỚC khi bấm quả đầu)
        if dung is not None: x, y = dung                                     # gói 2: thế bấm thật (khe / góc) thay chỗ lệch 9 px
        elif huong_ra is not None: x += 9 * (huong_ra % COT - o % COT); y += 9 * (huong_ra // COT - o // COT)
        try: kq = san.tim(x, y)                                              # đang đứng trong vùng sắp nổ thì lượt tìm "băng qua" của tim2 không thêm gì, chỉ tốn gấp đôi
        finally: san.now = cu
        self.kq_tai = kq
        if kq.sach and not all(self.song_neu_may_tha(san, x, y, z, t) for z in may): return -1.0      # may = [kịch bản máy thả bom]
        return max((min(kq.du(j), 9.0) for j in kq.sach), default=-1.0)

    def _san_mot_kha_nang(self, no_som=None, them=()):
        """Chỉ nhớ sân trong nhịp hiện tại. Mỗi lần hỏi vẫn thử lại lối từ vị trí và hướng thật."""
        lich = {**self.dang_no, **(no_som or {})}
        khoa = (self.now, self.xa, frozenset(lich.items()), tuple(self.cho), them,
                self.lech_o, self.het_khien, self.tre_dung)
        if khoa not in self._san_kip:
            self._san_kip[khoa] = self._san(*self._lich(them, no_som))
        self.san_thu = self._san_kip[khoa]
        return self.san_thu

    def _san_thu_kich(self, x, y, h, no_som):
        """Kích hoặc đặt thường. Mỗi khả năng tính nổ lây và tìm lối riêng."""
        yield self._san_mot_kha_nang(no_som)
        # 4/10 lần sinh bom ở ô kề. Xét cả chân (x, y+4) và quãng trôi tới khi chốt ô.
        diem = self._diem_bom(x, y, h, None)
        o, chac = nua_o.bom_roi_diem(diem, self.nl)
        cac_o = {o}
        if not chac:
            bien = self.nl["bien"]
            for px, py in diem:
                for a in (-bien, bien):
                    for b in (-bien, bien):
                        cac_o.add(nua_o.bom_roi_diem([(px+a, py+b)], self.nl)[0])
        for j in sorted(cac_o):
            # Luôn thử ô chân, kể cả khi còn lệnh chờ tại đó. Bỏ ô phụ bị bịt.
            if j != o and (self.san.luoi[j] != "0" or j in self.san.bong): continue
            yield self._san_mot_kha_nang(them=((j, self.now, self.tt.minh["suc"]),))

    def duyet_no(self, x, y, h, no_som, du=None, giu=0.0, *, kich=False):
        """các quả trong no_som nổ SỚM trong khoảng đã cho thì mình còn đường sống (tính cả trôi theo hướng đang giữ) không.
        giu > 0 (ném Phi tiêu; soi lô 8, 161448 giây 77,45: ném xong còn giữ mặt 0,05 s rồi mới chạy, cửa cũ coi như chạy được ngay -> bí): `giu` giây đầu thân còn bị GIỮ theo hướng h,
        đường sống phải tính TỪ chỗ + TỪ lúc hết giữ (giờ nổ sớm nhất của no_som không đổi), suốt lúc giữ không chạm tia.
        kich=True cho Space kích Bóng điều khiển, kể cả lần bấm lại."""
        if kich:
            return all(self._duyet_no_san(san, x, y, h, du, giu) for san in self._san_thu_kich(x, y, h, no_som))
        return self._duyet_no_san(self._san(*self._lich((), no_som)), x, y, h, du, giu)

    def _duyet_no_san(self, san, x, y, h, du, giu):
        x1, y1 = self.diem_toi(x, y, h, self.ts["du_doan"] + giu); self.vi_no = ""      # vi_no (gói C việc 4): NHÁNH bác của lần hỏi này, chỉ để ghi log
        if san.cham(x1, y1, self.now)[0]: self.vi_no = "cham_tia"; return False
        if o_cua(x1, y1) != o_cua(x, y) and not san.tim2(x, y).sach: self.vi_no = "qua_ranh_het_duong"; return False      # sắp qua ranh ô mà chưa qua: chỗ ĐANG đứng cũng phải có đường sống (diễn tập hạt 340: kích xong nhịp sau thân chưa qua ranh, não báo bí, quay đầu, phí Lò xo)
        du = self.tsp["du_don"] if du is None else du
        if giu <= 0: kq = self.kq_thu = san.tim2(x1, y1)
        else:
            if not san.doan([(x, y), (x1, y1)], self.now)[0]: self.vi_no = "giu_mat_cham_tia"; return False      # giờ nổ SỚM nhất tới trước khi hết quãng giữ mặt (quả cách 2 ô: sớm nhất ~0,05 s sau bấm)
            san.now = self.now + giu                                         # san này cũng là san_thu: trả giờ lại ngay sau khi tìm
            try: kq = self.kq_thu = san.tim2(x1, y1)
            finally: san.now = self.now
        if any(kq.du(j) >= du for j in kq.sach): return True
        self.vi_no = "thieu_du" if kq.sach else "khong_o_tru"; return False
    vi_no = ""

    def san_no(self, no_som):
        """sân thử khi các quả no_som = {id: (sớm, muộn)} bị kích nổ sớm (cùng cách dựng với duyet_no, cả nổ lây) -> (sân, giờ hết quãng phải xét = nổ muộn nhất + tia sống + dung_them)"""
        if no_som and self.xa.issuperset(no_som):
            return self._san_mot_kha_nang(no_som), self._het_tia(no_som)
        return self._san(*self._lich((), no_som)), self._het_tia(no_som)

    def _het_tia(self, no_som):
        return max(e[1] for e in no_som.values()) + self.so.tia_song + self.so.bien_tan + nua_o.so_mon(self.nl, "dung_them")

    def duyet_kich_lech(self, x, y, no_som, may):
        den = self._het_tia(no_som)
        for san in self._san_thu_kich(x, y, None, no_som):
            kq = self.duyet_dung(x, y, san, den, may=may)
            if not kq[0]: return kq
        return kq

    def duyet_dung(self, x, y, san=None, den=None, lan=None, sau=True, may=()):
        """ĐỨNG LỆCH (bước 2 gói C): ĐỨNG YÊN tại (x, y) suốt từ bây giờ tới khi mọi đợt tia chạm thân trong quãng đó tắt, mình có an toàn không -> (được, lý do, px² xấu nhất theo thước, giờ tia cuối tắt).
        san, den = san_no(no_som) của quả sắp bị kích (ném Phi tiêu / Space kích); để None = sân của nhịp này, xét dung_xa giây tới (đang đứng chờ nổ). Phải qua HẾT:
          - thước nửa ô (nua_o.dung_lech): gộp mọi ô có tia trong quãng, tổng chồng < ngưỡng an toàn, xê dịch trong sai số < 316; lan = (trục, số) thì phía thân dựa sang không được có tia nào;
          - luật vùng trúng của sân (San.cham, biên riêng của nó) ở đầu từng đợt tia;
          - may: máy gần thả 1 quả vào chỗ sắp nổ (nổ lây cùng lúc) mà tia quét phần thân ngoài các ô đã tính thì bác (song_neu_may_tha chỉ biết đường theo ô, không biết tư thế lệch);
          - sau: tia cuối tắt rồi từ đó phải còn đường sống theo cách tính thường.
        Trả lý do "ngoai" (được) khi không đợt tia nào chạm thân trong quãng."""
        c = self.nl; now = self.now
        if san is None: san = self.san; den = now + nua_o.so_mon(c, "dung_xa")
        kh = san.khoang; quanh = nua_o.o_than(x, y, c["sai_so"][0]); tia = [i for i in quanh if any(a < den and b > now for a, b in kh[i])]
        ok, vi, xau = nua_o.dung_lech(x, y, tia, lan, c)
        if not ok: return False, vi, xau, now
        het = now
        for i in tia:
            for a, b in kh[i]:
                if a < den and b > now:
                    het = max(het, b)
                    if san.cham(x, y, max(a, now) + 1e-4)[0]: return False, "cham", xau, now
        ngoai = set(quanh) - set(tia)
        for p, t in may if ngoai else ():                                    # may = [(ô, tầm)]: chỗ máy gần có thể thả bom ngay (cùng kịch bản với song_neu_may_tha: NaoPro._may_tai_cho = ô nó đang đứng + ô nó tới sau 0,2 s)
            if kh[p] and kh[p][0][0] < den and san.di[p] and p not in san.bong and ngoai & phu_nho(san.luoi, p, min(t, 14))[0]: return False, "may_tha", xau, now      # thả vào chỗ sắp nổ = nổ lây cùng lúc: tia quả đó không được quét phần thân còn lại
        if sau:
            cu = san.now; san.now = het + 0.01
            try:
                kq = san.tim2(x, y)
                if not kq.sach: kq = san.tim2(x, y, cho=9.0)
            finally: san.now = cu
            if not kq.sach: return False, "het_duong_sau", xau, now
        return True, "" if tia else "ngoai", xau, het

    def giu_nem(self, x, y, h, con):
        """Chỉ ép giữ khi cả đoạn đi và lối ra từ cuối đoạn còn sạch. diem_toi đã cộng quãng trượt làn."""
        san = self.san; cu = san.now
        # Thử cả lúc được nhả và vị trí sau quãng trôi khi đổi phím.
        cuoi = di_dung.diem_truot(san, x, y, h, self.tt.toc(self.now) * con, self.now)
        troi = self.diem_toi(x, y, h, con + self.ts["du_doan"])
        for x1, y1 in (cuoi, troi) if cuoi != troi else (cuoi,):
            # Khi ép vào vật cản, thân đi tới tâm rồi mới trượt ngang.
            goc = (x1, y) if h < 2 else (x, y1)
            ok, den, _ = san.doan([(x, y), goc, (x1, y1)], self.now)
            if not ok: return False
            try:
                san.now = max(den, self.now + con)
                if san.cham(x1, y1, san.now)[0]: return False
                kq = san.tim2(x1, y1)
                if not any(kq.du(j) >= self.tsp["mon"]["du_nem"] for j in kq.sach): return False
            finally: san.now = cu
        return True

    def duyet_dinh(self, x, y, i, sap_dat=False):
        """thả bóng lên ô Đinh mình đang đứng: nổ dưới chân sau 58-73 ms. Chỉ khi khiên ĐÃ XÁC NHẬN còn đủ lâu và hết khiên vẫn có đường"""
        if o_cua(x, y) != i or max(abs(x - tam_px(i)[0]), abs(y - tam_px(i)[1])) > 20 - self.tsp["bien_space"]: return False
        if self.khien_con() < self.tsp["mon"]["khien_can" if sap_dat else "khien_tha"]: return False
        cu = self.dinh; self.dinh = cu | {i}                                  # sap_dat: thử như Đinh đã nằm đó
        try: bt, l = self._lich([(i, self.now, self.tt.minh["suc"])])
        finally: self.dinh = cu
        san = self._san(bt, l)
        return not san.cham(x, y, self.now)[0] and bool(san.tim2(x, y).sach)

    def duyet_goc(self, x, y, i, vao, ngang, cuoi, cho, giu, no_som):
        """ĐINH GÓC (../mon/don_no.GOC): đi tới góc `vao` của ô Đinh i, đứng đợi `cho` giây (Đinh hiện), Space, đứng yên tới khi nổ (0 .. `giu` giây) rồi chạy tới `ngang`, `cuoi`. Bom nổ no_som .. no_muon giây sau Space, theo mạng nhanh nhất đo được.
        Mọi chỗ đứng + cả hai trường hợp đi sớm / đi muộn đều không chạm tia (kể cả bom nổ lây), tới nơi còn đường sống -> (được, lý do)"""
        ts = self.ts; now = self.now; v = max(self.v, 60.0); dau = [(x, y)] if cho <= 0 else [(x, y), vao]; x0, y0 = dau[-1]; t1 = now + (abs(x0 - x) + abs(y0 - y)) / v + max(cho, 0.0)
        bu = ts["tre_server_gap"] - ts["bot_bien_no_gap"]; cu = self.dinh; self.dinh = cu | {i}
        try: bt, l = self._lich([(i, now, self.tt.minh["suc"])], {-10 - len(self.cho): (t1 + no_som + bu, t1 + _dn.LUOT["no_muon"] + bu)})
        finally: self.dinh = cu
        san = self._san(bt, l, True)
        if cho > 0:
            if not san.doan(dau, now)[0]: return False, "duong_vao"
            if any(san.cham(x0, y0, t1 - cho * k)[0] for k in (0.75, 0.5, 0.25, 0.0)): return False, "cho_dinh"
        if any(san.cham(x0, y0, t1 + giu * k / 4)[0] for k in range(5)): return False, "dung_goc"
        for g in (0.0, giu):
            ok, t, _ = san.doan([(x0, y0), (ngang[0], y0), cuoi], t1 + g)
            if not ok: return False, "duong_ra"
        san.now = t; kq = san.tim2(*cuoi); return (True, "") if any(kq.du(j) >= 0.05 for j in kq.sach) else (False, "het_duong_lui")

    def duyet_luot(self, x, y, i, h, vao, ngang, cuoi, nguong, cho):
        """ĐINH LƯỚT (../mon/don_no.Dinh): đi tới điểm `vao`, đợi `cho` giây (Đinh hiện), chạy ngang tới lệch `nguong` px thì Space, chạy tiếp tới `ngang` rồi `cuoi`. Bom ở ô i nổ 0,035-0,13 s sau Space.
        Suốt đường không chạm tia nào (kể cả bom nổ lây) và tới nơi vẫn còn đường sống -> (được, lý do)"""
        ts = self.ts; now = self.now; v = max(self.v, 60.0); cx = tam_px(i)[0]; s = 1 if h == 0 else -1; L = _dn.LUOT
        dau = [(x, y)] if cho <= 0 else [(x, y), vao]; x0, y0 = dau[-1]; t1 = now + (abs(x0 - x) + abs(y0 - y)) / v + max(cho, 0.0); tsp = t1 + max(0.0, nguong - (x0 - cx) * s) / v
        bu = ts["tre_server_gap"] - ts["bot_bien_no_gap"]; cu = self.dinh; self.dinh = cu | {i}
        try: bt, l = self._lich([(i, now, self.tt.minh["suc"])], {-10 - len(self.cho): (tsp + L["no_som"] + bu, tsp + L["no_muon"] + bu)})
        finally: self.dinh = cu
        san = self._san(bt, l, True)
        if cho > 0:
            if not san.doan(dau, now)[0]: return False, "duong_vao"
            if any(san.cham(x0, y0, t1 - cho * k)[0] for k in (0.75, 0.5, 0.25, 0.0)): return False, "cho_dinh"
        ok, t, _ = san.doan([(x0, y0), (ngang[0], y0), cuoi], t1)
        if not ok: return False, "duong_ra"
        san.now = t; kq = san.tim2(*cuoi); return (True, "") if any(kq.du(j) >= 0.05 for j in kq.sach) else (False, "het_duong_lui")

    def gio_bi_kich(self, i):
        """địch gần có thể thả quả vào chỗ sắp nổ mà tia tới ô i: giờ sớm nhất cụm ở i bị kích (None nếu không)"""
        kh = self.san.khoang; som = None
        for p, t in self._may_gan().items():
            if kh[p] and kh[p][0][0] - self.now < 1.5 and i in phu_nho(self.san.luoi, p, t)[0] and (som is None or kh[p][0][0] < som): som = kh[p][0][0]
        return som
