"""3 ĐÒN NỔ: Đinh, Bóng điều khiển, Phi tiêu (và cuối file: Kim + pet cứu lúc mình bị nhốt). Mỗi món 1 lớp cùng giao diện; não quyết CÓ xả không và liều tới đâu, ở đây chỉ trả lời về vật lý và lo thao tác.

    m = Dinh()                                  # hoặc BongDieuKhien(), PhiTieu()
    x = m.xet(tt)                               # -> Xet: được không, vì sao không, báo trước cho địch w giây, từng địch kịp ra không (không bấm gì, gọi bao nhiêu lần cũng được)
    if <não thấy đáng>: m.mo(tt)                # bắt đầu đòn
    l = m.nhip(tt)                              # mỗi nhịp khi m.dang: -> Lenh(bam = món cần bấm, space, o = ô phải đứng yên, roi = vùng phải chạy ra, xong = None | "an" | "nem"... | "xit:<lý do>")
An toàn của MÌNH (đường lui, khiên đủ không theo lịch nguy) não vẫn phải duyệt lần cuối bằng cửa của nó trước khi gửi Space: Lenh.space chỉ nghĩa là đúng lúc về phía địch."""
from typing import NamedTuple
from nen_mon import BEN, MAI, TS, VEC, ban_trong, canh, kip, o_cua, p_an, p_vao, ra_khoi, tam_px, trong, vung

LUOT = {"dy": 13.5, "dy_du": [11.6, 15.5], "dy_cham": [12.2, 15.6], "v_cham": 270.0, "dx_vao": 9.0, "toc_min": 160.0, "no_som": 0.035, "no_muon": 0.13, "cho_dinh": 0.45, "canh": 0.9, "canh_dinh": 1.3, "yen": 0.02}
# ĐINH LƯỚT (số đo: do_dac/do_dinh_luot.py, bảng ở ../tai_lieu/thiet_ke/mon_chung.md). Thân = hộp [x±16] x [y+4, y+19], dính khi chồng tia >= 316 px2. Đứng lệch xuống dy trong ô Đinh, chạy ngang dx:
# phần ra ngoài tia = (dx - 4)(dy - 1), phải > 164 LÚC NỔ. Bom rơi ô (y + 4) // 40 nên dy <= ~15,5. Space -> nổ: sớm nhất 0,039 s, trung vị 0,065, muộn 0,118.


# ĐINH GÓC (23/12/2026, chỉ não pro). Mạng nhanh (rtt 11 ms) thì Space -> nổ có cú chỉ ~12-25 ms nên "vừa chạy vừa bấm" dính 4 / 18 cú (lô 25). Thay bằng ĐỨNG YÊN ở góc dưới ô Đinh: tâm thân còn thuộc ô đó nên bom rơi trúng Đinh
# (đo lúc đứng yên: lệch ngang tới 19,5, lệch xuống tới 15,8 vẫn cùng ô; đầu file nao_pro/nua_o.py), mà phần thân ngoài tia (dx - 4)(dy - 1) đã > 164 px2 -> nổ sớm hay muộn đều không dính, không phụ thuộc mạng.
#   tich = phần ngoài tia tối thiểu (172: chồng <= 308 px2, dính từ 316) · dx, dy = mép ngoài cùng · dy_min = lệch xuống thấp nhất đáng chỉnh ngang · muc = điểm nhắm · yen = s đứng yên thật trước khi bấm · tre = s trớn sau khi nhả phím
#   noi = px còn thiếu để đổi thẳng từ xuống sang ngang · xa = px quá ranh ô thì coi là rời ô · giu = s đứng yên tối đa sau Space đợi thấy nổ (đi ngay thì bom có thể rơi ô bên) · cho_dich = s từ lúc mở, địch chưa kẹt thì thôi (chưa tốn Đinh)
GOC = {"tich": 172.0, "dx": 19.5, "dy": 15.8, "dy_min": 13.4, "muc": [18.2, 14.7], "yen": 0.02, "tre": 0.014, "noi": 6.0, "xa": 10.0, "giu": 0.15, "cho_dich": 0.4}


def nguong_luot(v, dy):
    """lệch ngang tối thiểu lúc bấm Space để lúc nổ SỚM NHẤT thân đã ở ngoài tia (dư 2 px)"""
    return min(dx_max(v) - 1.5, max(3.0, 5.0 + 164.0 / max(dy - 1.0, 1.0) - 0.035 * v))


def dx_max(v):
    """lệch ngang tối đa lúc bấm mà bom còn rơi vào ô Đinh: bom tính theo chỗ đứng ~16 ms sau khi bấm (224349 giây 23,35: tốc 6 bấm ở 16,6 px -> rơi sang ô bên, Đinh không nổ)"""
    return 19.0 - 0.018 * v


def dy_du(v):
    """khoảng lệch xuống cần có trước khi chạy: chạy chậm thì phải thấp hơn để ra khỏi tia bằng quãng ngang ngắn hơn"""
    return LUOT["dy_cham"] if v < LUOT["v_cham"] else LUOT["dy_du"]

KHIEN = ("shield", "shieldplus", "tshield")                                # thứ tự mặc định: loại 3 s trước, để dành Khiên đội 5 s


class Xet(NamedTuple):
    duoc: bool; ly_do: str = ""; w: float = 0.0; du: dict = {}; vung: dict = {}; theo: tuple = (); ban: bool = False; ra: float = 0.0; kieu: str = "A"; p: dict = {}; h: int = None      # p = {id địch: xác suất ăn}
    @property
    def dinh(self): return [i for i, k in self.du.items() if k.dinh]        # địch không kịp ra theo số đo trung vị


class Lenh(NamedTuple):
    """o != None = ĐỨNG YÊN ngay tại ô đó bằng giu_phim.huong_tru, KHÔNG đưa cho bộ tìm đường: bom mới hiện làm ô thành "nguy" thì bộ tìm đường cho đi ra rồi quay lại, dù khiên đang bật
    (8 / 13 ca rời ô phát lại từng nhịp; đây là lý do lớn nhất phí Đinh + khiên: BLUEE 27/35, HLM36 4/5 Đinh không nổ ngay là do rời ô)"""
    bam: str = None; space: bool = False; o: int = None; roi: dict = None; xong: str = None; luot: bool = False; h: int = None      # luot = đang Đinh lướt: não GIỮ ĐÚNG hướng h (None = nhả hết phím), không qua bộ tìm đường


def xet_dich(tt, v, thay, luc):
    """{id: Kip} của từng địch trúng được (bỏ địch đang khiên / bất tử / nhốt sẵn)"""
    return {d.id: kip(tt, d, v, thay) for d in tt.dich if not trong(tt, d, luc)}


def _xet(tt, w, thay, luc, v, theo, ra=0.0, kieu="A"):
    du = xet_dich(tt, v, thay, luc); D = {d.id: d for d in tt.dich}; return Xet(True, "", w, du, v, tuple(theo), ban_trong(tt, v), ra, kieu, {i: max(p_an(k, D[i]), p_vao(tt, D[i], v)) for i, k in du.items()})


def con(tt, mon): return tt.tui.get(mon, 0)


class Khien:
    """bấm 1 khiên và chờ bộ nhớ xác nhận. Khiên cũ còn thì cái mới bị từ chối; loại vừa hụt xếp sau"""
    def __init__(self, thu_tu=KHIEN): self.thu_tu = thu_tu; self.t = {}; self.hut = {}
    def so(self, tt): return sum(con(tt, m) for m in KHIEN)
    def bam(self, tt, thu_tu=None):
        """-> tên khiên cần bấm, hoặc None (khiên cũ còn / vừa bấm xong / hết)"""
        if not tt.vao_game or tt.khien > 0: return None
        gan = max(self.t.values(), default=-9.0)
        if tt.now - gan < TS["cho_mon"]: return None
        for m, t in list(self.t.items()):
            if tt.het_khien <= t and self.hut.get(m, (0, 0))[1] != t: self.hut[m] = (self.hut.get(m, (0, 0))[0] + 1, t)
        for m in sorted(thu_tu or self.thu_tu, key=lambda m: self.hut.get(m, (0, 0))[0]):
            if con(tt, m) > 0 and self.hut.get(m, (0, 0))[0] < 3: self.t[m] = tt.now; return m
        return None
    def len(self, tt):
        if tt.khien > 0: self.hut.clear()


class Mon:
    ten = ""; mon = ""
    def __init__(self, khien=None): self.khien = khien or Khien(); self.dang = None; self.t = self.t0 = 0.0; self.o = None; self.kq = []      # kq = [(ô, kết quả)] các đòn đã đánh
    def _xong(self, kq): self.kq.append((self.o, kq)); self.dang = None; return Lenh(xong=kq)
    def bo(self, vi): return self._xong("xit:" + vi) if self.dang else Lenh()


class Dinh(Mon):
    """khiên -> Đinh dưới chân -> Space trên Đinh: nổ sau 0,07 s nên địch trong tia gần như không kịp ra (đo: không che thì dính 44/58 boss, 7/11 máy).
    Chờ địch BẰNG KHIÊN chứ không bằng Đinh: Đinh hiện rồi mà địch đi mất thì phí cả hai"""
    ten, mon = "dinh", "pin"; hut_o = {}; sot = {}

    def bo(self, vi):
        """xịt đòn. Đinh ĐÃ BẤM (t_pin) thì có thể còn nằm sàn: nhớ ô -> sot {ô: giờ bấm} để não dọn sau (nao_pro MonDanh, công tắc mon.dinh_don). Chỉ ghi nhớ, không đổi bước nào của đòn"""
        if self.dang and self.dang != "len_bom" and self.t_pin is not None: self.sot = {**self.sot, self.o: self.t_pin}
        return super().bo(vi)

    def xet(self, tt, o=None):
        o = tt.o if o is None else o; c = TS["dinh"]; san = tt.bay.get(o) == "pin"
        if not tt.vao_game: return Xet(False, "dang_dem_nguoc")
        if tt.xa_minh: return Xet(False, "con_bong_dieu_khien")                 # Space lúc này = kích quả đó
        if not san and con(tt, "pin") <= 0: return Xet(False, "het_dinh")
        if tt.suat <= 0: return Xet(False, "het_suat")
        if o in tt.cho_space: return Xet(False, "cho_bom_hien")                 # vừa Space, bóng chưa hiện trong bộ nhớ: ô này KHÔNG trống
        if o in tt.bong or tt.luoi[o] != "0": return Xet(False, "o_khong_trong")      # ô đang có bom: xem xet_len_bom
        if not san and o in tt.bay: return Xet(False, "o_co_bay")
        if tt.now - self.hut_o.get(o, -9.0) < TS["bay"]["quen_o_hut"]: return Xet(False, "o_vua_hut")
        if 0 < tt.khien <= c["khien_can"]: return Xet(False, "khien_cu_sap_het")      # bấm khiên mới bây giờ bị từ chối
        if tt.khien <= 0 and self.khien.so(tt) <= 0: return Xet(False, "het_khien")
        if o == tt.o and (tt.se_o(c["truot"]) != o or tt.lech() > c["lech"] and tt.h is None): return Xet(False, "dang_truot")      # quán tính: bật khiên xong là trượt khỏi ô
        luc = tt.now + (0 if tt.khien else TS["tre_mon"]) + (0 if san else TS["tre_mon"]) + c["no"]; v, theo = vung(tt, o, tt.suc, luc)
        return _xet(tt, c["no"], luc - c["no"], luc, v, theo)

    def xet_len_bom(self, tt):
        """đang đứng TRÊN ô có bom đã hiện: bấm Đinh là quả đó nổ ngay (~0,07 s). Không tốn suất bóng; khiên phải ĐANG bật đủ qua nổ + tia. kieu "B" bom mình, "C" bom người khác (khi não có ghi chủ)"""
        o = tt.o; c = TS["dinh"]; d = c["len_bom"]; b = tt.bong.get(o)
        if not tt.vao_game: return Xet(False, "dang_dem_nguoc")
        if con(tt, "pin") <= 0: return Xet(False, "het_dinh")
        if b is None: return Xet(False, "cho_bom_hien" if o in tt.cho_space else "o_khong_co_bom")
        if b[0] is None: return Xet(False, "la_bong_dieu_khien")
        if o in tt.bay: return Xet(False, "o_co_bay")
        if tt.now - self.hut_o.get(o, -9.0) < TS["bay"]["quen_o_hut"]: return Xet(False, "o_vua_hut")
        hien = tt.hien.get(o)
        if hien is None or tt.now - hien < d["bom_hien"]: return Xet(False, "bom_vua_hien")      # không biết hiện lúc nào thì cũng không bấm
        if tt.lech() > d["lech"]: return Xet(False, "lech_tam")
        if tt.se_o(c["truot"]) != o: return Xet(False, "dang_truot")
        if tt.khien < c["khien_can"]: return Xet(False, "khien_chua_du")
        if b[0] - tt.now < TS["tre_mon"] + d["no"] + 0.1: return Xet(False, "bom_sap_tu_no")
        luc = tt.now + TS["tre_mon"] + d["no"]; v, theo = vung(tt, o, b[1], luc); return _xet(tt, d["no"], luc - d["no"], luc, v, theo, 0.0, "C" if b[2] is False else "B")      # địch biết bom nằm đó, nhưng chỉ biết nó nổ SỚM lúc Đinh hiện

    def mo_len_bom(self, tt): self.dang = "len_bom"; self.o = tt.o; self.t = self.t0 = self.t_pin = tt.now; self.roi = self.space = None; return Lenh("pin", o=self.o)

    def mo(self, tt): self.dang = "khien"; self.o = tt.o; self.t = self.t0 = tt.now; self.t_pin = None; self.roi = None; self.space = None

    def nhip(self, tt, chot=True):
        """chot: não cho phép bước kế (bấm Đinh / thả) ở nhịp này không"""
        if not self.dang: return Lenh()
        if self.dang.startswith("luot"): return self._nhip_luot(tt, chot)
        c = TS["dinh"]; cho = tt.now - self.t; self.khien.len(tt)
        if self.dang == "len_bom":
            if self.o not in tt.bong: return self._xong("an")
            if cho > c["cho_dinh"]: self.hut_o = {**self.hut_o, self.o: tt.now}; return self.bo("len_bom_khong_no")
            return Lenh(o=self.o)
        if self.dang == "no":
            if tt.bay.get(self.o) != "pin": return self._xong("an")             # Đinh biến mất = đã nổ
            return self.bo("khong_no") if cho > 0.6 else Lenh(o=self.o)
        if tt.o != self.o:
            if self.t_pin is None and tt.o not in tt.bong and tt.o not in tt.bay: self.o = tt.o; self.roi = None      # chưa tốn Đinh: đánh luôn ở ô mới
            else:
                self.roi = self.roi or tt.now
                return self.bo("roi_o") if tt.now - self.roi > c["cho_ve_o"] else Lenh(o=self.o)
        else: self.roi = None
        if self.dang == "khien":
            if tt.khien > c["khien_can"]: self.dang = "dinh"; self.t = tt.now; cho = 0.0
            elif cho > c["cho_khien"]: return self.bo("khien_khong_len")
            else: return Lenh(self.khien.bam(tt), o=self.o)
        if tt.khien < c["khien_can"]: return self.bo("khien_sap_het")
        if self.dang == "dinh":
            if tt.bay.get(self.o) == "pin": self.dang = "canh"; self.t = tt.now
            elif self.t_pin is None:
                if self.o in tt.bay: return self.bo("o_co_bay")
                if chot and tt.lech() <= c["lech"]: self.t_pin = tt.now; return Lenh("pin", o=self.o)
                return self.bo("dich_di_mat") if cho > c["canh"] else Lenh(o=self.o)
            elif tt.now - self.t_pin > c["cho_dinh"]: self.hut_o = {**self.hut_o, self.o: tt.now}; return self.bo("dinh_khong_len")      # não thấy xong = xit: đổi ô
            else: return Lenh(o=self.o)
        if tt.now - self.t > c["canh"]: return self.bo("dich_di_mat")
        if chot and self.xet(tt, self.o).duoc: self.dang = "no"; self.t = tt.now; return Lenh(space=True, o=self.o)
        return Lenh(o=self.o)


    # ---- ĐINH LƯỚT: không tốn khiên, không ăn tia (người dùng 19/12: "đi 1/2 rồi giẫm ở góc, move nhanh") ----
    def diem_luot(self, o, h):
        """(điểm vào, hết đoạn chạy ngang, chỗ sạch cuối) px"""
        cx, cy = tam_px(o); nx = cx + (40 if h == 0 else -40)
        if self.goc: a, b = self.goc["muc"]; return (cx + (a if h == 0 else -a), cy + b), (nx, cy + b), (nx, cy + 40)
        return (cx, cy + LUOT["dy"]), (nx, cy + LUOT["dy"]), (nx, cy + 40)

    def xet_luot(self, tt, o=None, tru=()):
        """ô Đinh o, chạy ngang sang ô bên rồi rẽ xuống ô chéo: cần ô bên + 2 ô dưới trống, ô chéo ngoài tia (kể cả bom nổ lây). -> Xet(kieu = "L", h = 0 chạy sang phải | 1 sang trái). Không cần khiên. tru = hướng đã thử mà não bác"""
        o = tt.o if o is None else o; san = tt.bay.get(o) == "pin"; c = TS["dinh"]
        if not tt.vao_game: return Xet(False, "dang_dem_nguoc")
        if tt.xa_minh: return Xet(False, "con_bong_dieu_khien")
        if not san and con(tt, "pin") <= 0: return Xet(False, "het_dinh")
        if tt.suat <= 0: return Xet(False, "het_suat")
        if tt.v < LUOT["toc_min"]: return Xet(False, "toc_thap")
        if o in tt.cho_space: return Xet(False, "cho_bom_hien")
        if o in tt.bong or tt.luoi[o] != "0": return Xet(False, "o_khong_trong")
        if not san and o in tt.bay: return Xet(False, "o_co_bay")
        if tt.now - self.hut_o.get(o, -9.0) < TS["bay"]["quen_o_hut"]: return Xet(False, "o_vua_hut")
        if o // 15 >= 12: return Xet(False, "khong_co_loi")
        luc = tt.now + abs(tt.y - tam_px(o)[1] - LUOT["dy"]) / tt.v + (0 if san else TS["tre_mon"]) + 12.0 / tt.v + c["no"]; v, theo = vung(tt, o, tt.suc, luc); tot = None
        trong_ = lambda j: tt.luoi[j] == "0" and j not in tt.bong and j not in tt.bay and j not in tt.cho_space and tt.tia.get(j, 0.0) <= tt.now
        ex = tt.x - tam_px(o)[0] + (0.0 if tt.h not in (0, 1) else (tt.v * 0.03) * (1 if tt.h == 0 else -1))
        for h in sorted((0, 1), key=(lambda h: ex < 0 if h == 0 else ex >= 0) if self.goc else lambda h: h != tt.h):      # đang chạy hướng nào thì ưu tiên hướng đó; Đinh góc: góc nào gần thân hơn thì thử trước
            n = dict(BEN[o]).get(h)
            if h in tru or n is None or n + 15 in v or not all(trong_(j) for j in (n, n + 15, o + 15)): continue
            if any(d.o == n or d.o != o and d.h is not None and tt.luoi[d.o] == "0" and dict(BEN[d.o]).get(d.h) == n for d in tt.dich): continue      # máy đang đứng / sắp bước vào ô mình phải chạy qua: nó thả 1 quả là mình kẹt trong ô Đinh
            tot = h; break
        return Xet(False, "khong_co_loi") if tot is None else _xet(tt, c["no"], luc - c["no"], luc, v, theo, kieu="L")._replace(h=tot)

    def mo_luot(self, tt, h): self.dang = "luot_vao"; self.o = tt.o; self.h = h; self.t = self.t0 = tt.now; self.t_pin = self.t_no = None; self.cu = (tt.x, tt.y); self.t_x = self.t_y = -9.0; self.t_nh = tt.now; self.dt = 0.0; self.n_tho = 0; self.t_tho = None; self.t_dong = tt.now
    h = None; t_pin = t_no = None; cu = (0.0, 0.0); t_x = t_y = t_nh = -9.0; dt = 0.0               # cu = chỗ nhịp trước; t_x, t_y = lần cuối thấy mình nhúc nhích theo chiều chạy / chiều dọc

    goc = None; t_dong = -9.0                                                                       # goc = None: lướt như cũ (vừa chạy vừa bấm, não boss); não pro đặt = GOC (công tắc mon.luot_goc). t_dong = lần cuối thân nhúc nhích / còn giữ phím

    def o_goc(self, dx, dy):
        """đứng yên ở (dx theo chiều chạy, dy) thì bom vẫn vào ô Đinh VÀ tia của nó không trúng thân"""
        g = self.goc; return dx <= g["dx"] and dy <= g["dy"] and dx > 4 and dy > 1 and (dx - 4.0) * (dy - 1.0) >= g["tich"]

    def _ve_goc(self, tt, dx, dy):
        """phím để tới góc: chỉnh lệch xuống trước, xong đổi thẳng sang ngang. Đang nhấn thì nhả khi tới gần đích (tính cả trớn); đã nhả thì đợi thân đứng yên rồi mới xét nhấn tiếp. None = nhả phím"""
        g = self.goc; ra, ve = (0, 1) if self.h == 0 else (1, 0); troi = tt.v * g["tre"]
        if tt.h is not None:
            doc = tt.h > 1; e, d = (dy, 1 if tt.h == 2 else -1) if doc else (dx, 1 if tt.h == ra else -1)
            if (g["muc"][doc] - e) * d > troi: return tt.h
            return ra if doc and (g["muc"][0] - dx) > g["noi"] else None      # xuống đủ rồi, còn xa góc: đổi thẳng sang ngang, khỏi đợi
        if tt.now - self.t_dong < g["yen"] or self.o_goc(dx, dy): return None
        if not g["dy_min"] <= dy <= g["dy"]: return 2 if dy < g["dy_min"] else 3
        return ra if dx <= g["dx"] else ve

    def _nhip_goc(self, tt, chot, dx, dy, co):
        """đòn Đinh góc, tới lúc Space: tới góc -> đứng yên -> Đinh -> Space. Chưa đứng yên đúng góc thì không bấm gì"""
        yen = tt.h is None and tt.now - self.t_dong >= self.goc["yen"] and self.o_goc(dx, dy) and tt.o == self.o; di = Lenh(luot=True, h=self._ve_goc(tt, dx, dy))
        if co:
            if chot and yen: self.dang = "luot_ra"; self.t = tt.now; return Lenh(space=True, luot=True)
            return di
        if self.t_pin is None:
            if tt.o != self.o and max(dx - 20, dy - 16, -20 - dx, -24 - dy) > self.goc["xa"]: return self.bo("roi_o")      # qua ranh vài px lúc nhích vào góc thì nhích lại; xa hơn mới là rời ô
            if chot and yen: self.t_pin = tt.now; return Lenh("pin", luot=True)
            return di
        if tt.now - self.t_pin > LUOT["cho_dinh"]: self.hut_o = {**self.hut_o, self.o: tt.now}; return self.bo("dinh_khong_len")
        return di

    doi_nhip = None; n_tho = 0; t_tho = None                                                       # doi_nhip = (số nhịp, giây) được ĐỢI khi nhịp vừa rồi thô, trước khi bấm Đinh; None = bỏ đòn ngay (mặc định, não boss). Não pro đặt theo công tắc mon.luot_doi_nhip

    def doi_huong(self, h):
        """đòn lướt đang dở (chưa Space) đổi sang chạy hướng h: hướng cũ bị chặn sau khi đã bấm Đinh. Giữ nguyên giờ bấm Đinh (qua_lau vẫn đếm từ đó); quên mốc 'đang nhúc nhích theo chiều chạy' của hướng cũ"""
        self.h = h; self.t_x = -9.0

    def _ve_vao(self, tt, dx, dy):
        """hướng để về điểm vào (giữa ô, lệch xuống dy); None = đã đúng chỗ / đang trớn tới đúng chỗ. dx tính theo chiều chạy"""
        troi = tt.v * 0.012; a, b = dy_du(tt.v); ra, ve = (0, 1) if self.h == 0 else (1, 0)
        if abs(dx) > LUOT["dx_vao"]: return ve if dx > 0 else ra
        if a <= dy <= b or tt.h is None and tt.now - self.t_y < LUOT["yen"]: return None      # vừa nhích xong: đợi phím trước ăn hết rồi mới nhích tiếp (phím trễ 1-2 nhịp)
        y = dy + (troi if tt.h == 2 else -troi if tt.h == 3 else 0.0); return None if tt.h is not None and (y >= a if dy < a else y <= b) else 2 if dy < a else 3

    def _nhip_luot(self, tt, chot):
        cx, cy = tam_px(self.o); s = 1 if self.h == 0 else -1; dx = (tt.x - cx) * s; dy = tt.y - cy; L = LUOT; co = tt.bay.get(self.o) == "pin"
        if (tt.x - self.cu[0]) * s > 0.3: self.t_x = tt.now
        if abs(tt.y - self.cu[1]) > 0.3 or tt.h in (2, 3): self.t_y = tt.now
        if abs(tt.x - self.cu[0]) + abs(tt.y - self.cu[1]) > 0.3 or tt.h is not None: self.t_dong = tt.now
        self.cu = (tt.x, tt.y); d = tt.now - self.t_nh; self.t_nh = tt.now; self.dt = max(d, self.dt * 0.8) if d < 0.1 else self.dt      # dt = nhịp thô nhất gần đây
        if self.dang == "luot_ra":                                          # đã Space: chạy hết đoạn ngang rồi rẽ xuống ô chéo, không dừng
            if not co and self.t_no is None: self.t_no = tt.now
            if self.t_no is None and tt.now - self.t > 0.6: return self.bo("khong_no")
            if self.goc and self.t_no is None and tt.now - self.t < self.goc["giu"]: return Lenh(luot=True)      # Đinh góc: đứng yên tới khi nổ (đi ngay thì bom có thể rơi ô bên; đứng đây không dính)
            n2 = self.o + s + 15; n1 = self.o + s
            if self.goc and (n1 in tt.bong or n1 in tt.bay or n2 in tt.bay): return self._xong("an") if self.t_no and tt.now - self.t_no > 0.85 else self.bo("khong_no") if tt.now - self.t > 1.6 else Lenh(luot=True)      # lối ra vừa bị bịt: góc này tia không trúng, đứng yên đợi tia tan
            if n2 in tt.bong or tt.bay.get(n2) in ("glue", "net"):           # ô chéo vừa bị bịt: dừng ở góc dưới ô bên (thân chỉ chồng tia ~80 px2, dưới ngưỡng 316), đợi tia tan
                if self.t_no and tt.now - self.t_no > 0.85: return self._xong("an")
                if tt.now - self.t > 1.6: return self.bo("khong_no")
                return Lenh(luot=True, h=self.h if dx < 40 - tt.v * 0.012 - 1 else 2 if dy < LUOT["dy_du"][0] else None)
            if dx >= 34 and dy >= 34 or tt.now - self.t > 0.75: return self._xong("an") if self.t_no else self.bo("khong_no")
            return Lenh(luot=True, h=self.h if dx < 40 - tt.v * 0.012 - 1 else 2)
        if tt.now - (self.t_pin or self.t0) > (L["canh_dinh"] if self.t_pin else L["canh"]): return self.bo("qua_lau")
        if self.goc: return self._nhip_goc(tt, chot and tt.suat > 0, dx, dy, co)
        ve = self._ve_vao(tt, dx, dy); chot = chot and tt.suat > 0          # hết suất bóng thì Space không ra gì, phí Đinh (đo 221612 giây 28,3)
        if not co:
            if self.t_pin is None:
                if tt.o != self.o: return self.bo("roi_o")                  # chưa tốn Đinh
                a, b = dy_du(tt.v)
                if chot and abs(dx) <= L["dx_vao"] + 2 and a <= dy <= b and tt.now - self.t_y >= L["yen"]:      # ĐỨNG ĐÚNG CHỖ RỒI MỚI TIÊU ĐINH (68 / 1.080 ca nhịp thô: bấm Đinh trước, canh không nổi, phí)
                    if dx_max(tt.v) - nguong_luot(tt.v, dy) < tt.v * self.dt * 0.9:      # mỗi nhịp đi xa hơn cửa sổ bấm: dễ lỡ, thôi
                        if self.doi_nhip is None: return self.bo("nhip_tho")
                        self.t_tho = self.t_tho or tt.now; self.n_tho += 1      # n_tho = nhịp thứ mấy đang thô; chưa bấm gì, điều kiện bấm giữ nguyên, nhịp sau não vẫn duyệt lại từ đầu (chot)
                        return self.bo("nhip_tho") if self.n_tho > self.doi_nhip[0] or tt.now - self.t_tho > self.doi_nhip[1] else Lenh(luot=True, h=ve)
                    self.t_pin = tt.now; return Lenh("pin", luot=True, h=None)
                return Lenh(luot=True, h=ve)
            if tt.now - self.t_pin > L["cho_dinh"]: self.hut_o = {**self.hut_o, self.o: tt.now}; return self.bo("dinh_khong_len")
            return Lenh(luot=True, h=ve)
        a, b = dy_du(tt.v); m = dx_max(tt.v)
        if chot and a <= dy <= b and dx <= 19 and tt.now - self.t_y >= L["yen"]:       # đúng làn, hết trớn dọc: chạy ngang, tới ngưỡng thì Space
            if dx >= nguong_luot(tt.v, dy) and tt.now - self.t_x < 0.025 and tt.o == self.o and dx <= m: self.dang = "luot_ra"; self.t = tt.now; return Lenh(space=True, luot=True, h=self.h)
            if dx < m: return Lenh(luot=True, h=self.h)
        return Lenh(luot=True, h=ve)


class BongDieuKhien(Mon):
    """thả -> ra khỏi tia (hoặc có khiên thì đứng yên) -> Space kích. Còn quả trên sàn thì MỌI Space là kích. Địch thấy quả suốt lúc mình chạy ra, nên chỉ ăn khi địch KẸT
    hoặc chạy vào (đo 105 quả: địch trong vùng lúc quả hiện, không che: boss dính 4/50, máy 1/9). Não nên đợi p cao (địch kẹt / dính Keo / mình có khiên đứng kích liền), đừng coi địch đứng trong tia là sẽ trúng"""
    ten, mon = "bdk", "remote"

    def xet(self, tt, o=None):
        o = tt.o if o is None else o; c = TS["bdk"]
        if not tt.vao_game: return Xet(False, "dang_dem_nguoc")
        if tt.xa_minh or self.dang: return Xet(False, "con_bong_dieu_khien")
        if con(tt, "remote") <= 0: return Xet(False, "het_mon")
        if tt.suat <= 0: return Xet(False, "het_suat")
        if o in tt.bong or tt.luoi[o] != "0": return Xet(False, "o_khong_trong")
        if tt.bay.get(o) == "pin": return Xet(False, "o_co_bay")                 # bóng lên Đinh là nổ ngay dưới chân
        som = min((b[0] for p, b in tt.bong.items() if b[0] is not None and o in dict(canh(tt.luoi, p, b[1]))), default=MAI)
        hien = tt.now + TS["tre_mon"]; v, _ = vung(tt, o, tt.suc, hien); ra, toi = (0.0, o) if tt.khien > TS["tre_mon"] + c["kich_max"] + TS["tia"] else ra_khoi(tt, v, o)
        if ra >= 9: return Xet(False, "khong_ra_kip")
        luc = max(hien, tt.now + ra + c["bien_ra"]) + c["kich"]
        if som < luc + 0.1: return Xet(False, "sap_bi_no_lay", ra=ra)
        v, theo = vung(tt, o, tt.suc, luc); return _xet(tt, luc - hien, hien, luc, v, theo, ra)

    def mo(self, tt): self.dang = "cho_hien"; self.o = tt.o; self.t = self.t0 = tt.now; self.t_kich = None; return Lenh("remote", o=self.o)

    def vung_gio(self, tt): return vung(tt, self.o, tt.suc, tt.now + TS["bdk"]["kich"])[0]

    def nhip(self, tt, chot=True):
        if not self.dang: return Lenh()
        c = TS["bdk"]
        if self.dang == "cho_hien":
            if tt.xa_minh: self.dang = "ra"; self.t = tt.now; self.o = min(tt.xa_minh, key=lambda i: abs(i % 15 - self.o % 15) + abs(i // 15 - self.o // 15))
            elif tt.now - self.t > c["cho_hien"]: return self.bo("khong_len")
            else: return Lenh(roi=self.vung_gio(tt))
        if not tt.xa_minh: return self._xong("an" if self.t_kich else "xit:no_lay")
        v = self.vung_gio(tt); ngoai = tt.o not in v and tt.se_o(0.05) not in v or tt.khien > c["kich_max"] + TS["tia"] + TS["khien"]["bien"]
        if ngoai and chot and (self.t_kich is None or tt.now - self.t_kich > c["cho_kich"]): self.t_kich = tt.now; return Lenh(space=True, roi=None if tt.khien else v)
        return Lenh(roi=None if tt.khien > 1.0 else v)


class PhiTieu(Mon):
    """ném theo hướng đang quay mặt, trúng bom đầu tiên trên đường thẳng: bom đó nổ ngay. Dùng để cho BOM MÌNH nổ sớm từ xa"""
    ten, mon = "phi_tieu", "dart"

    def nham(self, tt, h):
        """(ô bom, cách) đầu tiên trên hướng h; None nếu vướng"""
        i = tt.o
        for k in range(1, TS["phi_tieu"]["xa_nhat"] + 1):
            i = next((j for g, j in BEN[i] if g == h), None)
            if i is None or tt.luoi[i] != "0": return None
            if i in tt.bong: return i, k
        return None

    def gio(self, d):
        """(sớm, giữa, muộn) giây từ lúc bấm tới lúc quả cách d ô nổ"""
        c = TS["phi_tieu"]; g = c["goc"] + c["moi_o"] * d; return max(0.04, g - c["bien"] / 2), g, g + c["bien"]

    def xet(self, tt, h=None):
        c = TS["phi_tieu"]; h = tt.h if h is None else h
        if not tt.vao_game: return Xet(False, "dang_dem_nguoc")
        if con(tt, "dart") <= 0: return Xet(False, "het_mon")
        if h is None: return Xet(False, "chua_quay_mat")
        cx, cy = tam_px(tt.o)
        if abs(tt.y - cy if h < 2 else tt.x - cx) > c["lech"]: return Xet(False, "lech_lan")
        n = self.nham(tt, h)
        if n is None: return Xet(False, "khong_co_bom_thang_hang")
        o, d = n; b = tt.bong[o]
        if d < c["gan_nhat"]: return Xet(False, "qua_gan")
        _, g, muon = self.gio(d)
        if b[0] is not None and b[0] - tt.now < muon + 0.1: return Xet(False, "bom_sap_tu_no")
        v, theo = vung(tt, o, b[1], tt.now + g); ra = 0.0 if tt.khien > muon + TS["tia"] else ra_khoi(tt, v)[0]
        if tt.o in v and tt.khien <= muon + TS["tia"] and ra > v[tt.o] - tt.now - 0.1: return Xet(False, "minh_trong_vung", g, {}, v, tuple(theo), ra=ra)
        return _xet(tt, g, tt.now + 0.04, tt.now + g, v, (o, *theo), ra)      # địch chỉ thấy phi tiêu bay, coi như thấy từ lúc bấm

    def mo(self, tt, h=None): o, d = self.nham(tt, tt.h if h is None else h); self.dang = "bay"; self.o = o; self.t = self.t0 = tt.now; self.d = d; return Lenh("dart")
    def nhip(self, tt, chot=True):
        if not self.dang: return Lenh()
        if self.o not in tt.bong: return self._xong("an")
        return self.bo("bom_khong_no") if tt.now - self.t > self.gio(self.d)[2] + 0.3 else Lenh()


class Kim:
    """KIM + PET CỨU: mình bị nhốt thì bấm Kim ngay hay chờ pet. Chung cho mọi não, không gửi phím.
    
        k = Kim()                                              # mỗi trận 1 cái (hoặc k.xoa())
        e = k.nhip(now, nhot, ma_pet, ban_phe_dich, x, y, pet_hien, guc)      # mỗi nhịp, kể cả lúc không bị nhốt -> None | {"sau", "nho": "pet" | "kim" | "khac", "pet_da_cuu"} đúng nhịp vừa thoát
        if k.bam_ngay(): <não bấm "needle" bằng bam.py / bang_v.py>; k.da_bam()
    ma_pet = chuỗi mã pet đang mang (có "Pet051" = Thủy Long mới biết cứu); dich = [(x2, y2)] địch còn đánh được mình, KHÔNG kể nick cùng phe, đã gục, đang bị nhốt; pet_hien = bộ nhớ có hiệu ứng Pet trên người mình.
    Đếm cả lúc Kim đã bấm mà chưa ăn: quá kim.thu_lai giây thì bam_ngay() lại đúng. Kim Plus không dùng được trong trận: không nhắc tới ở đây."""
    def __init__(self, **doi): self.c = {**TS["kim"], **doi}; self.xoa()              # doi: não muốn khác số chung thì ghi đè ở đây, vd dich_kip=0.45

    def xoa(self): self.tu = None; self.bam = None; self.pet = 0; self.ma = ""; self.gan = 9.0; self.now = 0.0; self.thay_pet = False

    def con_pet(self): return self.pet < self.c["toi_da"] and any(m in self.ma for m in self.c["ma_cuu"])

    def nhip(self, now, nhot, ma_pet="", dich=(), x=0.0, y=0.0, pet_hien=False, guc=False):
        if guc: self.tu = self.bam = None; return None                     # chết trong bọt: không phải thoát, không ghi
        self.now = now; self.ma = ma_pet or ""; self.gan = min(((abs(a - x) + abs(b - y)) / self.c["toc_dich"] for a, b in dich), default=9.0)
        if nhot:
            if self.tu is None: self.tu = now; self.bam = None; self.thay_pet = False
            self.thay_pet |= bool(pet_hien); return None
        if self.tu is None: return None
        # hiệu ứng pet là bằng chứng chắc nhất; không thấy thì ai chưa bấm Kim mà thoát được là nhờ pet (nếu mang pet cứu)
        nho = "pet" if self.con_pet() and (self.thay_pet or pet_hien or self.bam is None) else "kim" if self.bam is not None else "khac"
        self.pet += nho == "pet"; e = {"sau": round(now - self.tu, 3), "nho": nho, "pet_da_cuu": self.pet}; self.tu = self.bam = None; return e

    def bam_ngay(self):
        """chỉ đúng khi đang bị nhốt. Pet còn lượt mà địch chưa chạm tới kịp thì chờ nó kim.cho giây"""
        if self.tu is None or self.bam is not None and self.now - self.bam < self.c["thu_lai"]: return False
        return self.bam is not None or not self.con_pet() or self.now - self.tu > self.c["cho"] or self.gan < self.c["dich_kip"]

    def da_bam(self, now=None): self.bam = self.now if now is None else now
