"""3 ĐÒN NỔ: Đinh, Bóng điều khiển, Phi tiêu (và cuối file: Kim + pet cứu lúc mình bị nhốt). Mỗi món 1 lớp cùng giao diện; não quyết CÓ xả không và liều tới đâu, ở đây chỉ trả lời về vật lý và lo thao tác.

    m = Dinh()                                  # hoặc BongDieuKhien(), PhiTieu()
    x = m.xet(tt)                               # -> Xet: được không, vì sao không, báo trước cho địch w giây, từng địch kịp ra không (không bấm gì, gọi bao nhiêu lần cũng được)
    if <não thấy đáng>: m.mo(tt)                # bắt đầu đòn
    l = m.nhip(tt)                              # mỗi nhịp khi m.dang: -> Lenh(bam = món cần bấm, space, o = ô phải đứng yên, roi = vùng phải chạy ra, xong = None | "an" | "nem"... | "xit:<lý do>")
An toàn của MÌNH (đường lui, khiên đủ không theo lịch nguy) não vẫn phải duyệt lần cuối bằng cửa của nó trước khi gửi Space: Lenh.space chỉ nghĩa là đúng lúc về phía địch."""
from typing import NamedTuple
from nen_mon import BEN, MAI, TS, VEC, ban_trong, canh, kip, o_cua, p_an, p_vao, ra_khoi, tam_px, trong, vung

KHIEN = ("shield", "shieldplus", "tshield")                                # thứ tự mặc định: loại 3 s trước, để dành Khiên đội 5 s


class Xet(NamedTuple):
    duoc: bool; ly_do: str = ""; w: float = 0.0; du: dict = {}; vung: dict = {}; theo: tuple = (); ban: bool = False; ra: float = 0.0; kieu: str = "A"; p: dict = {}      # p = {id địch: xác suất ăn}
    @property
    def dinh(self): return [i for i, k in self.du.items() if k.dinh]        # địch không kịp ra theo số đo trung vị


class Lenh(NamedTuple):
    """o != None = ĐỨNG YÊN ngay tại ô đó bằng giu_phim.huong_tru, KHÔNG đưa cho bộ tìm đường: bom mới hiện làm ô thành "nguy" thì bộ tìm đường cho đi ra rồi quay lại, dù khiên đang bật
    (8 / 13 ca rời ô phát lại từng nhịp; đây là lý do lớn nhất phí Đinh + khiên: BLUEE 27/35, HLM36 4/5 Đinh không nổ ngay là do rời ô)"""
    bam: str = None; space: bool = False; o: int = None; roi: dict = None; xong: str = None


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
    ten, mon = "dinh", "pin"; hut_o = {}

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
