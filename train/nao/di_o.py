"""di_o.py (đợt 1D, 15/12/2026, công tắc PHANH_SOM): BỘ ĐIỀU KHIỂN ĐI THEO Ô, phanh sớm trước tia. Thuần (không chụp, không bấm,
không đọc ảnh): nhận vị trí p từng khung + dữ liệu nguy hiểm (te / vua / nước) + hướng não đề nghị, trả Lenh (hướng giữ, xung ngắn,
lý do). Chạy lại được trên ảnh ghi (kiem_tra/kiem_di_o.py).

Lỗi gốc (4/4 cú chết nhin7, B45 121,98, H45 44,90, B48 76,13, H48 112,17): thân đang đi 5-8,6 ô/s, não chỉ biết ô CŨ, giữ phím tới
khi ô đổi hoặc căn tâm bằng cách giữ phím nguyên một khung (~0,11 s = 0,5-1 ô), nên trượt quá tâm ô / rẽ muộn / căn tâm quá đà vào tia
đã biết. Phím có hiệu lực sau T_TRE (~0,1 s: tuổi ảnh + trễ phím), nhả cũng vậy: thân còn trôi v·T_TRE sau khi nhả.

Gồm 3 phần:
 1. DoToc: đo tốc thật (ô/s) từng đoạn thẳng, cập nhật khi đổi tốc (giày, đĩa bay, hiệu ứng S). S = SUPERMAN do pet kích hoạt
    (người dùng xác nhận 15/12; giống Nhân sâm: tăng chỉ số tạm thời, gồm TỐC ĐỘ, và có thể cả tầm bóng): bao_s(now, bat) cho biết
    S bật / tắt; ngoài ra tự nhận đổi tốc đột ngột (> 30%). Dải đo được 1,76-8,60 ô/s, trung vị 5,0. Chưa đo: giả định NHANH 8,6 (= tốc đo nhanh nhất)
    (an toàn cho phanh). Rút kịp thì dùng tốc CHẬM (toc_cham); phanh thì dùng tốc NHANH (toc_nhanh), rộng hơn trong lúc S / vừa đổi tốc.
 2. xay_cam(): cửa sổ cấm từng ô = [giờ nổ - DIO_TRUOC, giờ nổ + DIO_SAU] (tia hiện ~0,5 s, 90% <= 0,64 s) + ô bóng vừa nổ (vua) +
    nước còn hiện (+ DIO_NUOC_BIEN sau lần thấy cuối: mảnh băng / tan dần).
 3. DiO.duyet(): quỹ đạo thân DỰ BÁO (chỗ thân ở lúc phím có hiệu lực + quãng chạy tới khung kế + chỗ dừng), quét hộp thân ±0,3 ô mỗi
    trục (CO_CHE.md "Luật trúng tia theo vị trí thân"): (a) phanh / xung ngắn để dừng đúng TÂM ô cuối đoạn thẳng (rẽ, hết đường, căn
    tâm), (b) BÁC bước nào làm thân dự báo chạm ô đang cấm: đổi sang bước có giao ít nhất (nhả; thân đã lấn vào ô cấm thì bước ra),
    (c) không căn tâm khi đã lệch <= 0,2 ô, không căn tâm về phía ô cấm. Đứng lệch ô là chỗ trú CUỐI CÙNG (não tự quyết, module không tạo).

Chạy thử không cần game: python train/kiem_tra/kiem_di_o.py. Móc vào nao.py: xem HUONG_DAN_MOC ở cuối file."""
import os
from collections import deque
from chung.hang_so import GOC_LAC, GOC_LAC_BIEN   # 17/12 né sau tu18 (GHI_CHU): lắc không chạm ô nguy
from chung.hang_so import MOVE_LIEN   # 17/12 chiều move liên tục (nao/move_lien.py)
from chung.hang_so import TIA_DAI, TIA_DAI_S, LEN, XUONG, TRAI, PHAI, COT, HANG, PHANH_SOM, DIO_XUNG, DIO_KET, LICH_TIA, LICH_TRE, NE_GIU_PHIM, DI_MUOT, MUOT_DUNG_CHAC, MUOT_RE_GIU, LAC_TE, LAC_XA, MUOT_LAC_NHE, LAC_XUNG, MUOT_RE_HOP, RE_TROI, NE_GOC

# ---------------- công tắc + thông số (env; tắt = hành vi y hệt nhin7) ----------------
# PHANH_SOM, DIO_XUNG: công tắc trong chung/hang_so.py (TU_DUY=0 hoặc "0" = tắt; tắt = hành vi y hệt nhin7)
def _f(k, d): return float(os.environ.get(k, d))
TUOI_ANH = _f("DIO_TUOI", "0.05")        # s: ảnh chụp -> não ra lệnh (đo 0,03-0,08)
TRE_PHIM = _f("DIO_TRE_PHIM", "0.05")    # s: lệnh -> phím có hiệu lực (cả bấm và nhả). Tổng T_TRE = 0,10 s khớp H45: đổi hướng ở 44,90 mà thân còn trôi 0,8 ô
T_TRE = TUOI_ANH + TRE_PHIM + (LICH_TRE if LICH_TIA else 0.0)   # đợt 2b LICH_TIA: biên thêm cho trễ phím (LICH_TRE, chưa đo; 0 = như tu5)
KHUNG = _f("DIO_KHUNG", "0.12")          # s: nhịp khung (thật 0,08-0,11; ảnh ghi 0,11-0,12); khung chậm hơn thì phải phanh sớm hơn
THAN = _f("DIO_THAN", "0.3")             # ô: nửa hộp thân chạm tia mỗi trục (CO_CHE.md: thấy chắc 0,10-0,20 ô đã trúng -> 0,3 là biên an toàn)
CHAN_BUOC = _f("DIO_CHAN", "0.45")       # ô: tâm thân dừng cách mép ô chặn (đo: x thấp nhất 0,55)
TOL_VUOT = _f("DIO_TOL_VUOT", "0.15")    # ô: cho phép vượt tâm ô đích khi giữ thêm 1 khung
TOL_TAM = _f("DIO_TOL_TAM", "0.2")       # ô: lệch tâm <= mức này thì không căn tâm (tiêu chí bậc 1: dừng cách tâm <= 0,2)
TRUOC = _f("DIO_TRUOC", "0.30")          # s: cấm ô từ trước giờ nổ ước tính chừng này (bóng thật nổ sớm hơn te 0,15-0,25 s: B45 nổ 122,3 vs te 122,43)
SAU = max(_f("DIO_SAU", "0.80"), TIA_DAI_S + 0.1 if TIA_DAI else 0.0)              # s: cấm ô tới giờ nổ + chừng này (tia 0,48 s trung vị, 0,64 s P90, + mảnh tan)
NUOC_BIEN = _f("DIO_NUOC_BIEN", "0.35")  # s: ô nước thấy lần cuối + chừng này vẫn cấm
NHIN_XA = _f("DIO_NHIN_XA", "1.2")       # s: bỏ cửa sổ bắt đầu sau chừng này (thân không tới kịp)
XUNG = DIO_XUNG and not DI_MUOT          # DI_MUOT: không xung (16/12). Cho phép xung ngắn (bấm rồi nhả sau xung_s) để căn gần: tran.py dùng t.bam_phim(k, xung_s)
XUNG_MIN = _f("DIO_XUNG_MIN", "0.04")    # s: xung ngắn nhất tin cậy (CHƯA đo, việc D6): 0,04 s ~ 0,2-0,35 ô tuỳ tốc
TOC_MIN, TOC_MAX, TOC_GIUA, TOC_CHUA_DO = 1.76, 8.60, 5.0, 8.6   # ô/s: dải đo 15/12 (đĩa bay 1,76; Giày / S tới 8,6), trung vị, giả định nhanh khi chưa đo
NE_VUOT = _f("DIO_NE_VUOT", "0.35")       # ô: NE_GIU_PHIM (đang né, giữa đường): chỉ phanh khi sẽ trượt quá tâm ô cuối đoạn thẳng hơn chừng này (tu7: 0,15 -> phanh / xung liên tục làm thân đứng)
TAM_X, TAM_Y = 0.54, 0.47                # tâm thân so với góc ô (x k+0,52-0,55, y k+0,40-0,53; gia_lap/THIET_KE.md)
GOC_MEP = _f("GOC_MEP", "0.15")          # tu13: nửa hộp thân khi xét "bước vào ô nguy hiểm" (như nao/cua_goc.py MEP)
BAC_DIO = not NE_GOC or os.environ.get("GOC_DIO_BAC", "0") != "0"   # tu13 NE_GOC: di_o KHÔNG tự bác bước (cửa nao/cua_goc.py thay, 1 cửa duy nhất); GOC_DIO_BAC=1 giữ bác cũ
BIEN_DU = _f("DIO_BIEN_DU", "0.0")        # ô: biên thêm cho hộp thân khi QUÉT dự báo (sai số tốc / nhịp khung); hộp thật = THAN
DT = 0.02                                # s: bước quét quỹ đạo
MUOT = DI_MUOT and PHANH_SOM            # DI_MUOT (chung/hang_so.py): đi liền mạch (DiO._muot), 0 = y hệt tu8
RE_SOM = _f("DIO_RE_SOM", "0.2")         # ô: DI_MUOT: rẽ (đổi sang phím hướng mới) khi thân dự báo (lúc lệnh có hiệu lực) còn <= chừng này tới tâm ô rẽ. Đo 16/12 (lenh.jsonl tu2–tu8, rẽ thật theo đường
                                         # khi đang chạy): lệnh rẽ lúc còn 0,2 ô trước tâm: 86 % đi được hướng mới >= 0,4 ô trong 0,4 s (n 29), tại tâm 83 % (126), quá tâm 0,4–0,6 ô 76–81 % (tu8 hay rẽ ở đây)
TOL_MIN, TOL_MAX = _f("DIO_TOL_MIN", "0.2"), _f("DIO_TOL_MAX", "0.35")   # ô: DI_MUOT: ô đích coi là "tới" khi còn cách tâm <= nửa quãng 1 khung (v·KHUNG/2), kẹp trong khoảng này
KHOI_MAX = _f("DIO_KHOI_MAX", "0.4")     # s: DI_MUOT: giữ phím từ đứng yên chưa quá chừng này mà thân chưa dịch = đang khởi động (quãng sẽ đi ≈ tốc × giây giữ; đo 16/12: giữ 0,10 / 0,15 / 0,25 s từ đứng yên -> dịch 0,43 / 0,75 / 1,1 ô)
KHOI_V = _f("DIO_KHOI_V", "6.5")         # ô/s: MUOT_DUNG_CHAC: tốc giả định khi tính quãng đang khởi động mà chưa đo được tốc (HLM36 6,5 / BLUEE 5: lấy nhanh -> nhả sớm)
KET = DIO_KET   # (công tắc ở chung/hang_so.py) 16/12: thân đứng im >= 0,3 s dù đã có lệnh phím (vật cản): v0_ham không dự báo trôi theo lệnh cũ (xem DiO._ket)

DIR = {LEN: (0, -1), XUONG: (0, 1), TRAI: (-1, 0), PHAI: (1, 0)}


def tam_o(o): return (o[0] + TAM_X, o[1] + TAM_Y)


# ---------------- 1. đo tốc ----------------
class DoToc:
    """tốc thật (ô/s) từ các đoạn đi thẳng. Một đoạn = chuỗi mẫu liên tiếp dịch cùng trục, cùng chiều, mỗi bước >= 0,2 ô."""

    def __init__(self):
        self.uoc = TOC_GIUA; self.do_duoc = False
        self.nhanh_tam = False       # S / vừa đổi tốc: phanh theo tốc nhanh hơn tới khi đo lại
        self.t_doi = -9.0; self.ly_do_doi = ""
        self.s_bat = False; self.t_s = -9.0
        self.cu = None               # (t, p)
        self.t_cuoi = -9.0
        self.doan = None             # {"truc", "dau", "buoc": [tốc từng bước]}
        self.tuc = None              # (giây, tốc) bước thứ 2+ trong đoạn (bước 1 có khởi động nên thấp): dùng ngay cho phanh khi chưa đủ 3 bước
        self.nhat_ky = []            # (t, ly_do, tốc cũ, tốc mới)

    def bao_s(self, now, bat):
        """hiệu ứng S (superman: pet / nhân sâm) bật / tắt: tốc đổi, đo lại ngay; trong lúc đó phanh theo tốc nhanh"""
        if bat is None or bool(bat) == self.s_bat: return
        self.nhat_ky.append((round(now, 2), "S bật" if bat else "S tắt", round(self.uoc, 2), None))
        self.s_bat = bool(bat); self.t_s = now; self.doi(now, "S bật" if bat else "S tắt")
        self.doan = None
        if bat: self.uoc = min(TOC_MAX, max(self.uoc, 6.3))     # S: 0,153-0,167 s/ô (~6,3 ô/s)

    def doi(self, now, ly_do):
        self.t_doi = now; self.ly_do_doi = ly_do; self.nhanh_tam = True; self.do_duoc = False

    def them(self, t, p, on_dinh=True):
        """on_dinh=False: phím đổi / xung có hiệu lực giữa hai mẫu -> bước dịch không phải tốc thật, bỏ"""
        cu = self.cu; self.cu = (t, p); self.t_cuoi = t
        if cu is None: return
        dt = t - cu[0]
        if dt < 0.04 or dt > 0.4 or not on_dinh: self.chot(); return
        dx, dy = p[0] - cu[1][0], p[1] - cu[1][1]
        truc = 0 if abs(dx) >= abs(dy) else 1
        d, ngang = (dx, dy) if truc == 0 else (dy, dx)
        if abs(d) < 0.2 or abs(ngang) > 0.2: self.chot(); return   # đứng yên / trôi chéo / dừng cuối đoạn (bước phanh không tính)
        dau = 1 if d > 0 else -1
        if self.doan is None or self.doan["truc"] != truc or self.doan["dau"] != dau:
            self.chot(); self.doan = {"truc": truc, "dau": dau, "buoc": []}
        self.doan["buoc"].append(abs(d) / dt)
        b = self.doan["buoc"]
        if len(b) >= 2: self.tuc = (t, min(TOC_MAX, b[-1]))
        if len(b) >= 3: self.cap_nhat(t, self.v_doan(b))   # đủ 3 bước: bước đầu (khởi động) bỏ, lấy trung vị phần còn lại

    @staticmethod
    def v_doan(b):
        s = sorted(b[1:] if len(b) >= 3 else b)
        return s[len(s) // 2]

    def chot(self):
        d = self.doan; self.doan = None
        if d and len(d["buoc"]) >= 2: self.cap_nhat(self.t_cuoi, self.v_doan(d["buoc"]))

    def cap_nhat(self, t, v):
        v = min(TOC_MAX, max(TOC_MIN, v))
        if self.do_duoc and abs(v - self.uoc) / self.uoc > 0.30:
            self.nhat_ky.append((round(t, 2), "đổi tốc", round(self.uoc, 2), round(v, 2))); self.t_doi = t; self.ly_do_doi = "đổi tốc"
            self.uoc = v                                    # đổi tốc đột ngột (giày / đĩa bay / S): bỏ ước cũ ngay
        elif self.do_duoc: self.uoc = 0.6 * self.uoc + 0.4 * v
        else:
            self.uoc = v; self.do_duoc = True               # lần đo đầu (hoặc sau đổi tốc): lấy thẳng
        if t - self.t_doi > 1.0 and not self.s_bat: self.nhanh_tam = False

    def toc_nhanh(self):
        """tốc dùng cho quãng TRƯỢT (phanh): chưa đo / vừa đổi tốc / đang S thì lấy biên rộng; bước tức thời nhanh hơn ước thì tin ngay"""
        tuc = self.tuc[1] * 1.05 if (self.tuc is not None and self.t_cuoi - self.tuc[0] < 0.5) else 0.0
        if not self.do_duoc: return max(TOC_CHUA_DO, self.uoc * 1.1, min(9.5, tuc))
        k = 1.25 if (self.nhanh_tam or self.s_bat) else 1.1
        return max(min(9.5, self.uoc * k), min(9.5, tuc))

    def toc_cham(self):
        """tốc dùng cho RÚT KỊP (tới ô trước giờ nổ): chậm hơn ước 15%"""
        return max(TOC_MIN, self.uoc * (0.85 if self.do_duoc else 0.7))

    def s_moi_o_cham(self): return 1.0 / self.toc_cham()
    def s_moi_o_nhanh(self): return 1.0 / self.toc_nhanh()


# ---------------- 2. cửa sổ cấm ----------------
def xay_cam(now, te=None, vua=None, nuoc=(), nuoc_thay=None):
    """{ô: [(từ, tới)]} giây tuyệt đối. te: {ô: giờ nổ sớm nhất} (Ban.te_cuoi, đã gồm đã-nổ, Radar, bom ẩn); vua: {ô: hết nguy hiểm}
    (Ban.vua); nuoc: ô nước đang hiện (cả mảnh băng); nuoc_thay: {ô: lần thấy cuối} (nhớ thêm, DiO.nuoc_thay)."""
    cam = {}
    def them(o, a, b):
        if b > now - 0.3 and a < now + NHIN_XA: cam.setdefault(o, []).append((a, b))
    lich = getattr(te, "lich", None) if LICH_TIA else None   # đợt 2b LICH_TIA: cửa sổ cấm cho MỌI đợt nổ phủ ô (tu5: chỉ giờ nổ sớm nhất)
    if lich:
        for o, tns in lich.items():
            for tn in tns: them(o, tn - TRUOC, tn + SAU)
    else:
        for o, tn in (te or {}).items(): them(o, tn - TRUOC, tn + SAU)
    for o, hh in (vua or {}).items(): them(o, now - 1.0, hh + 0.2)
    for o in nuoc: them(o, now - 1.0, now + NUOC_BIEN)
    for o, ts in (nuoc_thay or {}).items(): them(o, ts - 1.0, ts + NUOC_BIEN)
    return cam


def o_hop(x, y, h=THAN):
    """các ô hộp thân (tâm x, y) ±h phủ"""
    return [(c, r) for c in range(int((x - h) // 1), int((x + h) // 1) + 1) for r in range(int((y - h) // 1), int((y + h) // 1) + 1)]


# ---------------- 3. lệnh ----------------
class Lenh:
    __slots__ = ("huong", "xung_s", "xung_phim", "ly_do", "bac", "dung", "giao", "toc")
    def __init__(self, huong=None):
        self.huong = huong      # phím giữ tới khung kế (None = nhả)
        self.xung_s = None      # != None: bấm xung_phim rồi nhả sau chừng này s (t.bam_phim), KHÔNG giữ phím (huong = None)
        self.xung_phim = None
        self.ly_do = ""         # "", "phanh_tam", "xung_tam", "can_tam_bo", "bac_tia", "thoat_o_cam"
        self.bac = False        # đã bác bước não đề nghị vì thân dự báo chạm ô cấm
        self.dung = (0.0, 0.0)  # chỗ dừng dự báo (x, y)
        self.giao = 0.0         # giây-ô thân dự báo chạm cấm của bước đã chọn
        self.toc = 0.0

    def dong(self):
        return {"h": self.huong, "xung": self.xung_s, "ld": self.ly_do, "bac": self.bac, "toc": round(self.toc, 2),
                "dung": [round(self.dung[0], 2), round(self.dung[1], 2)], "giao": round(self.giao, 2)}


class DiO:
    def __init__(self, chan=None):
        self.toc = DoToc()
        self.chan = chan or (lambda o: False)       # hàm: ô có chặn thân không (tường, thân tàu, hộp, bóng đặt); nao gán. Hàng < 2 và ngoài bàn luôn chặn
        self.lich = []                              # [(giây phím CÓ HIỆU LỰC, phím hoặc None)] theo lệnh đã gửi (ghi_lenh)
        self.lenh_cu = None
        self.mau = deque(maxlen=8)                  # (t, p)
        self.nuoc_thay = {}
        self.bac_dem = 0
        self.giu_phim = False                       # NE_GIU_PHIM: nao gán mỗi khung = đang né (te < NE_GIU_TE): giữ phím liên tục, không xung_tam, chỉ phanh ở ô đích / khi sẽ trượt quá xa
        self.hang_min = 2                           # đợt 2a MO_HOC: hàng nhỏ nhất thân được đi (nao gán 0 khi nick đang ở hốc hàng 0–1 và hàng đó mở)
        self.qua_dich = False                       # DI_MUOT: nao gán mỗi khung = việc không cần dừng ở ô đích (tuần / vòng, không đang né): giữ phím XUYÊN ô đích để nối việc kế
        self.lac_goc = None; self.lac_t = -9.0; self.lac_k = None   # MUOT_LAC_CHO: chỗ bắt đầu lắc, lần lắc cuối, phím lắc cuối
        self._cam_hien = None                       # MUOT_RE_HOP: cửa sổ cấm của khung (duyet gán)
        self.re_nho = None                          # MUOT_RE_GIU: (ô rẽ, phím rẽ, giây) lần rẽ sớm gần nhất
        self.bat_dau = None                         # DI_MUOT: (giây gửi, phím) lần đổi phím hướng gần nhất (đo quãng đang khởi động)

    # ---- trạng thái ----
    def cap_nhat(self, now, p, doan=False, bat_s=None, nuoc=()):
        """gọi MỖI khung có p thật (doan = vị trí đoán thì không cập nhật tốc). bat_s: hiệu ứng S đang bật? (None = chưa biết)"""
        self.toc.bao_s(now, bat_s)
        if not doan:
            on_dinh = True
            if self.lich and self.mau:
                t_cu = self.mau[-1][0]
                if MUOT:   # DI_MUOT: chỉ lệnh ĐỔI phím mới làm bước dịch không ổn định (tu8: lệnh ghi mỗi khung kể cả giữ nguyên phím -> không bao giờ đo được tốc, luôn 8,6 ô/s)
                    on_dinh = not any(t_cu < te <= now and ph != ph0 for (te, ph), (_, ph0) in zip(self.lich[1:], self.lich))
                else: on_dinh = not any(t_cu < te <= now for te, _ in self.lich)   # có lệnh đổi phím có hiệu lực giữa 2 mẫu thì bước dịch không phải tốc thật
            self.toc.them(now, p, on_dinh); self.mau.append((now, p))
        for o in nuoc: self.nuoc_thay[o] = now
        self.nuoc_thay = {o: t for o, t in self.nuoc_thay.items() if now - t < 2.0}

    def ghi_lenh(self, now, huong_cuoi, xung=None):
        """phím THẬT gửi ở khung này sau mọi chỉnh (kể cả QUAN_TINH / thả khi đặt bóng). xung = (phím, giây) nếu đã gửi xung ngắn"""
        if xung: self.lich += [(now + T_TRE, xung[0]), (now + T_TRE + xung[1], None)]
        else: self.lich.append((now + T_TRE, huong_cuoi))
        k = None if xung else huong_cuoi
        if self.bat_dau is None or self.bat_dau[1] != k: self._bd_truoc = self.bat_dau; self.bat_dau = (now, k)
        self.lich = self.lich[-12:]; self.lenh_cu = (now, huong_cuoi)

    def sua_lenh(self, now, huong_cuoi, xung=None):
        """tu13 (cửa an toàn): thay lệnh đã ghi ở khung này (ghi_lenh) bằng lệnh khác"""
        self.lich = [x for x in self.lich if x[0] < now + T_TRE - 1e-9]
        if self.bat_dau is not None and self.bat_dau[0] == now: self.bat_dau = getattr(self, "_bd_truoc", None)
        self.ghi_lenh(now, huong_cuoi, xung)

    def _ket(self, now):
        """16/12 (HLM36 015552: thân đứng yên x=4,55 suốt 50+ s, phím trái bấm-nhả từng khung): thân KHÔNG nhúc nhích >= 0,3 s (< 0,2 ô) dù trong khoảng đó đã có lệnh giữ phím
        -> lệnh cũ chưa đẩy được thân, dự báo "còn trôi v·T_TRE theo lệnh cũ" là sai (làm _phanh_tam thả phím mỗi khung chẵn, thân không bao giờ tới đích)."""
        if not KET or len(self.mau) < 3: return False
        t1, p1 = self.mau[-1]
        if now - t1 > 0.3: return False
        cs = [(t, p) for t, p in self.mau if t1 - t <= 0.6]
        if not cs or t1 - cs[0][0] < 0.3: return False
        dau = cs[0]
        if max(p[0] for _, p in cs) - min(p[0] for _, p in cs) > 0.22 or max(p[1] for _, p in cs) - min(p[1] for _, p in cs) > 0.22: return False   # cả cửa sổ đứng im (mũi tên nhấp nhô ±0,07)
        giu = 0.0   # tổng giây phím được GIỮ (đã có hiệu lực) trong cửa sổ; xung ngắn (0,04–0,1 s) không đủ để kết luận bị chặn
        lich = [(te, ph) for te, ph in self.lich] + [(t1, None)]
        k_moi = self.lich[-1][1] if (MOVE_LIEN and self.lich) else None   # MOVE_LIEN: ép tường (giữ phím mà thân đứng) là cố ý; chỉ tính "kẹt" theo phím MỚI NHẤT (mô phỏng: ép tường 0,7 s rồi đi -> dự báo thân vẫn đứng, cửa cho đi sát tia, chết)
        for (te, ph), (te2, _) in zip(lich, lich[1:]):
            if ph is not None and (k_moi is None or ph == k_moi): giu += max(0.0, min(te2, t1) - max(te, dau[0]))
        return giu >= 0.2

    def v0_ham(self, now):
        """hàm τ -> vận tốc (vx, vy) của thân tại now + τ do các lệnh ĐÃ gửi (còn đang trong T_TRE); chưa có lệnh gần đây thì đo từ 2 mẫu cuối"""
        vn = self.toc.toc_nhanh()
        if self._ket(now): return lambda tau: (0.0, 0.0)
        if self.lich and now - self.lich[-1][0] <= 0.5:
            lich = list(self.lich)
            def f(tau):
                k = None
                for te, ph in lich:
                    if te <= now + tau + 1e-9: k = ph
                d = DIR.get(k); return (0.0, 0.0) if d is None else (d[0] * vn, d[1] * vn)
            return f
        if len(self.mau) >= 2:
            (t0, p0), (t1, p1) = self.mau[-2], self.mau[-1]
            if 0.03 < t1 - t0 < 0.4 and now - t1 < 0.2:
                vx, vy = (p1[0] - p0[0]) / (t1 - t0), (p1[1] - p0[1]) / (t1 - t0)
                if (vx * vx + vy * vy) ** 0.5 > 1.0:
                    v = (vn if vx > 0 else -vn, 0.0) if abs(vx) >= abs(vy) else (0.0, vn if vy > 0 else -vn)
                    return lambda tau: v
        return lambda tau: (0.0, 0.0)

    def van_toc(self, now):
        """vận tốc thân lúc chụp ảnh (chỉ để hiển thị)"""
        return self.v0_ham(now)(0.0)

    # ---- quỹ đạo ----
    def _chan_o(self, o): return not (0 <= o[0] < COT and self.hang_min <= o[1] < HANG) or self.chan(o)

    def quy_dao(self, p, v0, key, vn, hold_s):
        """[(τ, x, y)] mỗi DT s: giây tương đối so với lúc chụp ảnh. v0 (tuple hoặc hàm τ -> (vx, vy)) chạy tới T_TRE, rồi key (tốc vn)
        trong hold_s, rồi dừng. Thân không đi vào ô chặn quá CHAN_BUOC."""
        d = DIR.get(key, (0, 0)); v1 = (d[0] * vn, d[1] * vn)
        x, y = p; ra = [(0.0, x, y)]; tau = 0.0
        tong = T_TRE + max(hold_s, 0.0)
        while tau < tong - 1e-9:
            h = min(DT, tong - tau); v = (v0(tau + h / 2) if callable(v0) else v0) if tau < T_TRE - 1e-9 else v1   # tốc ở GIỮA bước (lệnh đổi giữa bước không mất 1 bước)
            for ax in (0, 1):
                if v[ax] == 0: continue
                n = (x + v[0] * h, y) if ax == 0 else (x, y + v[1] * h)
                s = 1 if v[ax] > 0 else -1; xe, ye = n
                for tn in (-THAN, THAN):   # ô phía trước mép thân theo chiều đi (thân rộng ± THAN)
                    c = (int((xe + s * CHAN_BUOC) // 1), int((ye + tn) // 1)) if ax == 0 else (int((xe + tn) // 1), int((ye + s * CHAN_BUOC) // 1))
                    if self._chan_o(c):
                        ox = c[0] if ax == 0 else c[1]
                        gioi = (ox + (0 if s > 0 else 1)) - s * CHAN_BUOC
                        n = (gioi, y) if ax == 0 else (x, gioi)
                        break
                x, y = n
            tau += h; ra.append((round(tau, 4), x, y))
        return ra

    def giao_cam(self, now, qd, cam, dai=False):
        """số giây-ô hộp thân dự báo chạm cửa sổ cấm trong lúc đi + 0,35 s đứng chờ sau khi dừng. dai=True: trả thêm số giây-ô khi ĐỨNG
        CHỜ tiếp tới NHIN_XA (chỗ dừng nằm lấn vào ô sắp cấm thì tệ hơn chỗ dừng ngoài ô đó)"""
        if not cam: return (0.0, 0.0) if dai else 0.0
        tong = 0.0; cuoi = qd[-1]; xa = 0.0
        cho = int(0.35 / DT)
        for tau, x, y in qd + [(cuoi[0] + k * DT, cuoi[1], cuoi[2]) for k in range(1, int(NHIN_XA / DT) + 1 if dai else cho + 1)]:
            t = now + tau; moi = tau > qd[-1][0] + cho * DT + 1e-9
            for o in o_hop(x, y, THAN + BIEN_DU):
                ws = cam.get(o)
                if ws and any(a <= t <= b for a, b in ws):
                    if moi: xa += DT
                    else: tong += DT
        return (tong, xa) if dai else tong

    # ---- chọn lệnh ----
    @staticmethod
    def _doan_thang(toi, duong, huong):
        """ô cuối đoạn thẳng đang đi theo huong: chỗ đường rẽ / hết / chờ"""
        d = DIR.get(huong)
        if d is None: return None
        o = toi
        for n in (duong or []):
            if (n[0] - o[0], n[1] - o[1]) == d: o = n
            else: break
        return o

    def duyet(self, now, p, huong, duong, toi, cam, doan=False):
        """huong: phím não đề nghị (khung này). duong: đường não (ô kế tiếp...), toi: ô chọn đường. cam: xay_cam(...).
        Trả Lenh. PHANH_SOM tắt hoặc vị trí đoán: Lenh(huong) y nguyên."""
        L = Lenh(huong)
        if not PHANH_SOM or doan: return L
        vn = self.toc.toc_nhanh(); L.toc = vn
        v0 = self.v0_ham(now)
        self._cam_hien = cam
        if MUOT: de = self._muot(now, p, huong, duong, toi, vn, v0, L)   # DI_MUOT: giữ phím qua ô giữa, rẽ sớm, dừng ở đích theo sai số nhỏ nhất (không xung)
        else: de = self._phanh_tam(p, huong, duong, toi, vn, v0, L)        # (a) phanh / xung / căn tâm theo tâm ô cuối đoạn thẳng
        if not BAC_DIO:   # tu13 NE_GOC: chỉ phanh / rẽ / dừng (de); an toàn do cửa nao/cua_goc.py (1 cửa duy nhất)
            L.huong, L.xung_s = de
            if de[1] is not None: L.xung_phim = de[0]; L.huong = None
            qd = self.quy_dao(p, v0, de[0], vn, (de[1] if de[1] is not None else KHUNG) if de[0] is not None else 0.0)
            L.dung = qd[-1][1:]; L.giao = self.giao_cam(now, qd, cam)
            return L
        cands = [("de_nghi", de)]
        if de[0] is not None or de[1] is not None: cands.append(("nha", (None, None)))
        for k in (LEN, XUONG, TRAI, PHAI):
            if k != de[0]: cands.append(("khac", (k, None)))
        ket = []
        goc = None
        for ten, (k, xs) in cands:
            hold = (xs if xs is not None else KHUNG) if k is not None else 0.0
            qd = self.quy_dao(p, v0, k, vn, hold)
            if goc is None:
                goc = (ten, k, xs, self.giao_cam(now, qd, cam), qd, 0.0); ket.append(goc)
                if goc[3] <= 1e-9: break          # bước đề nghị sạch: xong, không cần xét bước khác
                goc = (ten, k, xs) + self.giao_cam(now, qd, cam, True)[:1] + (qd,) + self.giao_cam(now, qd, cam, True)[1:]; ket[0] = goc
            else:
                g, gx = self.giao_cam(now, qd, cam, True)
                ket.append((ten, k, xs, g, qd, gx))
        tot = goc
        if goc[3] > 1e-9:   # (b) bác: bước đề nghị chạm ô cấm -> bước giao ít nhất (hoà: chỗ dừng đỡ lấn ô sắp cấm, rồi nhả, rồi giữ bước đề nghị)
            ut = {"nha": 0, "de_nghi": 1, "khac": 2}
            tot = min(ket, key=lambda r: (round(r[3], 4), round(r[5], 3), ut[r[0]]))
            if tot[3] + 1e-9 >= goc[3]: tot = goc
        if tot is not goc:
            L.huong, L.xung_s, L.xung_phim = tot[1], None, None; L.bac = True; self.bac_dem += 1
            L.ly_do = "bac_tia" if tot[3] <= 1e-9 else "thoat_o_cam"
        else:
            L.huong, L.xung_s = goc[1], goc[2]
            if goc[2] is not None: L.xung_phim = goc[1]; L.huong = None
        L.dung = tot[4][-1][1:]; L.giao = tot[3]
        return L

    def _phanh_tam(self, p, huong, duong, toi, vn, v0, L):
        """(phím, xung) sau khi phanh / căn tâm. xung != None: bấm xung_s rồi nhả (phím trả về = phím xung).
        Lệnh mới chỉ có hiệu lực sau T_TRE, tới lúc đó thân đã trôi theo lệnh cũ: pe = vị trí LÚC LỆNH CÓ HIỆU LỰC.
        Giữ phím tới khung kế -> dừng ở pe + vn·KHUNG; nhả / xung -> dừng ở pe (+ quãng xung)."""
        if huong is None or huong not in DIR: return (huong, None)
        d = DIR[huong]; ax = 0 if d[0] else 1; s = d[ax]
        cuoi = self._doan_thang(toi, duong, huong)
        if cuoi is None: return (huong, None)
        pe = self.quy_dao(p, v0, None, vn, 0.0)[-1]
        rem = s * (tam_o(cuoi)[ax] - pe[1 + ax])      # ô còn lại (theo chiều đi) từ chỗ thân ở khi lệnh có hiệu lực, tới tâm ô cuối đoạn thẳng
        ne = bool(NE_GIU_PHIM and self.giu_phim and duong)   # đang né (te < NE_GIU_TE): không nhả phím giữa đường, không xung (đo 2822 lần bấm: xung 0,04–0,05 s làm thân dịch >= 0,1 ô chỉ ở 1–4 % lần)
        if ne and cuoi != toi and cuoi != duong[-1]:   # giữa đường (đoạn thẳng tới chỗ rẽ): GIỮ phím, rẽ ở khung sau (canh tâm của _huong_di); chỉ nhả khi sẽ trượt quá chỗ rẽ hơn NE_VUOT
            if rem < -NE_VUOT: L.ly_do = "phanh_tam"; return (None, None)
            return (huong, None)
        if cuoi == toi and abs(rem) <= TOL_TAM:       # chỉ nhích tâm mà đã gần đủ (kể cả phần thân còn trôi)
            L.ly_do = "can_tam_bo"; return (None, None)
        if rem < -TOL_VUOT:                           # đã (sẽ) trượt quá tâm theo chiều đi: giữ phím chỉ đẩy xa hơn
            L.ly_do = "phanh_tam"; return (None, None)
        if rem - vn * KHUNG >= -TOL_VUOT: return (huong, None)   # giữ thêm 1 khung vẫn chưa vượt tâm quá TOL_VUOT: kịp
        L.ly_do = "phanh_tam"
        if XUNG and not ne and rem >= 0.5 * vn * XUNG_MIN:      # còn một đoạn ngắn: xung đúng quãng (đang né thì KHÔNG: xung không đủ đẩy thân) (giả định thân đi vn·xung_s; cần đo D6)
            L.ly_do = "xung_tam"; return (huong, round(max(XUNG_MIN, rem / vn), 3))
        return (None, None)

    def _lac_cham(self, now, p, qd, cam, te):
        """GOC_LAC (17/12, luật 38): lắc chạm ô nguy MỚI? = ô thân CHƯA phủ (hộp THAN quanh p) mà hộp thân (THAN) dọc quỹ đạo, hoặc hộp chỗ dừng
        (THAN + GOC_LAC_BIEN: game đi xa hơn dự báo), phủ: ô nổ trong LAC_TE s / cửa sổ cấm còn hiệu lực (nước, vừa nổ, tia sắp tới).
        Ô nổ xa hơn LAC_TE s: như cũ (GOC_MEP). Thử bản chặt (mọi ô có giờ nổ, kể cả ô thân đang phủ): đứng 20,7 -> 24,6 %, nhả-bấm 20,6 -> 27,1 / phút."""
        cu = set(o_hop(p[0], p[1], THAN))
        def nguy(o): return o not in cu and ((te is not None and o in te and te[o] - now < LAC_TE) or any(b > now for _, b in cam.get(o, ())))
        for _, x, y in qd:
            if any(nguy(o) for o in o_hop(x, y, THAN)): return True
        x, y = qd[-1][1], qd[-1][2]
        return any(nguy(o) for o in o_hop(x, y, THAN + GOC_LAC_BIEN))

    # ---- MUOT_LAC_CHO (16/12/2026 13h): khung não quyết đứng -> lắc an toàn ----
    def lac(self, now, p, cam, te=None, giu_o=False):
        """phím lắc an toàn hoặc None. Ứng viên: 4 phím, giữ 1 khung (quy_dao, tốc nhanh). Loại: chạm cửa sổ cấm lúc đi / đứng chờ tới NHIN_XA (giao_cam dai=True) > 0;
        thân dịch < 0,15 ô (tường / bóng chặn: ép tường không phải lắc); ô hộp thân chỗ dừng nổ trong LAC_TE s (te: Ban.te_cuoi); chỗ dừng xa chỗ bắt đầu lắc > LAC_XA ô.
        Chọn chỗ dừng GẦN chỗ bắt đầu nhất (khung sau quay về), ưu tiên phím ngược phím lắc trước."""
        if self.lac_goc is None or now - self.lac_t > 0.5: self.lac_goc = p; self.lac_k = None
        self.lac_t = now
        vn = self.toc.toc_nhanh(); v0 = self.v0_ham(now); g0 = self.lac_goc
        nguoc = {LEN: XUONG, XUONG: LEN, TRAI: PHAI, PHAI: TRAI}
        ung = []
        for k in (LEN, XUONG, TRAI, PHAI):
            qd = self.quy_dao(p, v0, k, vn, KHUNG)
            x, y = qd[-1][1], qd[-1][2]
            if abs(x - p[0]) + abs(y - p[1]) < 0.15: continue
            if abs(x - g0[0]) > LAC_XA or abs(y - g0[1]) > LAC_XA: continue
            if giu_o and (int(x) != int(p[0]) or int(y) != int(p[1])): continue   # đang né / chờ tia: không rời ô (kế hoạch BFS tính từ ô này)
            if te and any(c in te and te[c] - now < LAC_TE for c in o_hop(x, y, THAN)): continue
            if NE_GOC and te and any(c in te and c not in o_hop(p[0], p[1], THAN) for c in o_hop(x, y, GOC_MEP)): continue   # tu13 (luật 38): lắc không bước vào ô sắp nổ dù còn lâu (như cửa an toàn)
            if GOC_LAC and self._lac_cham(now, p, qd, cam, te): continue
            g, gx = self.giao_cam(now, qd, cam, True)
            if g > 1e-9 or gx > 1e-9: continue
            ung.append((abs(x - g0[0]) + abs(y - g0[1]) - (0.3 if self.lac_k is not None and k == nguoc[self.lac_k] else 0.0), k))
        if not ung: return self._lac_nhe(now, p, cam, te, v0, vn, giu_o) if MUOT_LAC_NHE else None
        self.lac_k = min(ung)[1]
        return self.lac_k

    def _lac_nhe(self, now, p, cam, te, v0, vn, giu_o=False):
        """1 ô trú: (phím, LAC_XUNG) = xung ngắn về phía an toàn (quỹ đạo xung + chỗ dừng không chạm cửa sổ cấm, ô hộp thân không nổ trong LAC_TE s); phía đổi mỗi 0,3 s. None nếu không có"""
        ung = []
        for k in (LEN, XUONG, TRAI, PHAI):
            qd = self.quy_dao(p, v0, k, vn, LAC_XUNG)
            x, y = qd[-1][1], qd[-1][2]
            if abs(x - p[0]) + abs(y - p[1]) < 0.1: continue   # ép tường: không nhích
            if giu_o and (int(x) != int(p[0]) or int(y) != int(p[1])): continue
            if te and any(c in te and te[c] - now < LAC_TE for c in o_hop(x, y, THAN)): continue
            if NE_GOC and te and any(c in te and c not in o_hop(p[0], p[1], THAN) for c in o_hop(x, y, GOC_MEP)): continue   # tu13 (luật 38): lắc không bước vào ô sắp nổ dù còn lâu (như cửa an toàn)
            if GOC_LAC and self._lac_cham(now, p, qd, cam, te): continue
            g, gx = self.giao_cam(now, qd, cam, True)
            if g > 1e-9 or gx > 1e-9: continue
            ung.append(k)
        if not ung: return None
        return (ung[int(now / 0.3) % len(ung)], LAC_XUNG)

    # ---- DI_MUOT (16/12/2026): đi liền mạch ----
    def _con_lai(self, now, p, k, ax, s, tam, vn, v0):
        """ô còn lại (theo chiều phím k) từ chỗ thân SẼ DỪNG nếu nhả ngay, tới toạ độ tam. Đang chạy: chỗ thân lúc lệnh nhả có hiệu lực (quy_dao, tốc nhanh).
        Đứng yên + phím k đang giữ < KHOI_MAX s mà thân chưa dịch (đang khởi động): thân sẽ còn đi ≈ tốc × giây đã giữ (đo: giữ 0,10 / 0,15 / 0,25 s từ đứng yên -> 0,43 / 0,75 / 1,1 ô).
        Trả (còn lại, đang chạy?)"""
        dy = self._dung_yen(now)
        bd = self.bat_dau
        if dy and bd is not None and bd[1] == k and now - bd[0] <= KHOI_MAX:
            truoc = [q for t, q in self.mau if t <= bd[0] + 0.02]
            da_di = s * (p[ax] - truoc[-1][ax]) if truoc else 0.0
            v_k = self.toc.uoc if (self.toc.do_duoc or not MUOT_DUNG_CHAC) else KHOI_V   # MUOT_DUNG_CHAC: tốc chưa đo thì giả định nhanh (KHOI_V) -> nhả sớm, không vượt đích khi đi 1 ô từ đứng yên
            se_di = max(0.0, v_k * (now - bd[0]) - max(0.0, da_di))
            return s * (tam - p[ax]) - se_di, False
        if dy: return s * (tam - p[ax]), False
        pe = self.quy_dao(p, v0, None, vn, 0.0)[-1]
        return s * (tam - pe[1 + ax]), True

    def _dung_yen(self, now):
        """thân đứng yên: 2 mẫu cuối (trong 0,3 s) dịch < 0,08 ô"""
        if len(self.mau) < 2: return True
        (t0, p0), (t1, p1) = self.mau[-2], self.mau[-1]
        if now - t1 > 0.3 or t1 - t0 > 0.3: return True
        return abs(p1[0] - p0[0]) < 0.08 and abs(p1[1] - p0[1]) < 0.08

    def _muot(self, now, p, huong, duong, toi, vn, v0, L):
        """(phím, None) cho DI_MUOT. Không bao giờ xung. (1) Căn tâm ngang (phím vuông góc với bước đầu của đường, _huong_di canh): tới gần tâm thì ĐỔI sang hướng đi chính
        (tu8: nhả -> đứng mãi khi lệch 0,12–0,2 ô). (2) Ô cuối đoạn thẳng là chỗ RẼ giữa đường: giữ phím, còn <= RE_SOM ô thì bấm hướng mới (rẽ liền, không nhả).
        (3) Ô đích của việc không cần dừng (qua_dich: tuần / vòng): giữ phím đi xuyên, não chọn việc kế khi chân vào ô. (4) Ô đích còn lại (né, tới đặt bóng, nhặt, nhích tâm):
        còn lại > dung_sai (= nửa quãng 1 khung) thì giữ, không thì nhả (sai số nhỏ hơn giữa "nhả ngay" và "giữ thêm 1 khung"); đứng yên thì luôn nhích được (tu8: đứng yên cách
        tâm 0,15–0,88 ô bị phanh mãi vì dự báo giữ 1 khung đi 1 ô ở tốc chưa đo 8,6)."""
        if huong is None or huong not in DIR: return (huong, None)
        d = DIR[huong]; ax = 0 if d[0] else 1; s = d[ax]
        tol = min(TOL_MAX, max(TOL_MIN, 0.5 * self.toc.uoc * KHUNG))
        if duong and duong[0] != toi:
            hd = (duong[0][0] - toi[0], duong[0][1] - toi[1])
            chinh = next((k for k, v in DIR.items() if v == hd), None)
            if chinh is not None and chinh != huong and (hd[0] * d[0] + hd[1] * d[1]) == 0:   # (1) căn tâm ngang
                rem, _ = self._con_lai(now, p, huong, ax, s, tam_o(toi)[ax], vn, v0)
                if rem <= tol: L.ly_do = "muot_canh"; return (chinh, None)
                return (huong, None)
        cuoi = self._doan_thang(toi, duong, huong)
        if cuoi is None: return (huong, None)
        rem, _ = self._con_lai(now, p, huong, ax, s, tam_o(cuoi)[ax], vn, v0)
        dl = list(duong or [])
        if cuoi != toi and cuoi in dl and dl.index(cuoi) + 1 < len(dl):   # (2) chỗ rẽ giữa đường
            nxt = dl[dl.index(cuoi) + 1]
            hr = (nxt[0] - cuoi[0], nxt[1] - cuoi[1])
            re = next((k for k, v in DIR.items() if v == hr), None)
            if re is not None:
                rn = self.re_nho
                if MUOT_RE_GIU and rn is not None and rn[0] == cuoi and rn[1] == re and now - rn[2] <= 0.45:   # đã rẽ sớm ở góc này: giữ phím rẽ (lệnh rẽ đã gửi làm v0 trục cũ = 0 nên rem tính lại sẽ "còn xa" -> quay về phím thẳng = rẽ hụt)
                    L.ly_do = "muot_re"; return (re, None)
                if rem <= RE_SOM:
                    if MUOT_RE_HOP and self._cam_hien:   # hộp thân trôi thêm RE_TROI ô theo hướng cũ (trượt góc) có chạm tia không
                        qd = self.quy_dao(p, v0, huong, vn, RE_TROI / max(vn, 1.0))
                        if self.giao_cam(now, qd, self._cam_hien) > 1e-9: L.ly_do = "re_dung"; return (None, None)   # nhả: dừng ở góc (khung sau rẽ từ đứng yên, không trôi)
                    L.ly_do = "muot_re"; self.re_nho = (cuoi, re, now); return (re, None)
                return (huong, None)
            # nxt == cuoi (đường có bước chờ ở chỗ rẽ): dừng ở cuoi như ô đích
        if self.qua_dich and cuoi != toi and dl and cuoi == dl[-1]:   # (3) đi xuyên ô đích
            L.ly_do = "muot_qua"; return (huong, None)
        if rem > tol: return (huong, None)                              # (4) còn xa: giữ (kể cả đang đứng yên: nhích)
        if cuoi != toi and rem > -tol and (not MUOT_DUNG_CHAC or self._dung_yen(now)): return (huong, None)             # (MUOT_DUNG_CHAC: chỉ khi đứng yên; đang chạy thì quán tính tự đưa thân vào ô) não chưa coi là tới (toi có trễ 0,62 ô: đổi ô khi thân qua mép 0,12 ô = còn 0,35–0,42 ô tới tâm): giữ tiếp, không đứng ở mép (mô phỏng: đứng 11,12 mà toi vẫn ô trên -> đặt bóng ô dưới rồi kẹt)
        L.ly_do = "toi_noi" if rem >= -tol else "phanh_tam"
        return (None, None)

HUONG_DAN_MOC = """
Móc vào nao/nao.py (người ghép), tất cả sau 1 công tắc: from nao.di_o import DiO, xay_cam, PHANH_SOM
 1. NaoNe.__init__:  self.di_o = DiO(chan=lambda o: o in self.ban.tuong_di or o in self.ban.hop or o in self.ban.thay)
 2. buoc(): ngay sau khi có p (p, doan = self._vi_tri(...)):  self.di_o.cap_nhat(now, p, doan, bat_s=<chữ S trên đầu đang hiện? hoặc None>, nuoc=nuoc_nay)
 3. buoc(): sau  huong = self._huong_di(...)  (kể cả nhánh khong_di), TRƯỚC _hoc_vat_can:
        if PHANH_SOM:
            cam = xay_cam(now, ban.te_cuoi, ban.vua, nuoc_nay, self.di_o.nuoc_thay)
            lenh = self.di_o.duyet(now, p, huong, duong, toi, cam, doan)
            huong = lenh.huong
            if lenh.xung_s: v.bam.append((lenh.xung_phim, lenh.xung_s))   # xung: bấm rồi nhả (tran.py: t.bam_phim); huong = None
            self.di_o.ghi_lenh(now, huong, (lenh.xung_phim, lenh.xung_s) if lenh.xung_s else None)   # phím THẬT sau cùng
            v.dong ghi thêm "dio": lenh.dong() vào json _ghi_khung
 4. QUAN_TINH trong _huong_di: nên tắt khi PHANH_SOM bật (di_o đã dự báo quán tính); _than_du dùng self.di_o.quy_dao(...) thay p + v·QUAN_T.
 5. BUOC_NICK / PHAN_HOI cố định -> thay bằng self.di_o.toc.s_moi_o_cham() khi tính rút kịp (Ban.buoc); phanh dùng toc_nhanh().
 6. Tầm bóng trong lúc S: tam_cong = 1 nếu self.di_o.toc.s_bat (hoặc < 3 s sau khi tắt): cộng vào tầm khi tính vung() (biên an toàn).
 7. Cần tran.py thi hành v.bam (phím, giây) cho mũi tên (xung). Nếu chưa có, đặt DIO_XUNG=0 (module vẫn phanh theo khung).
"""
