"""MÓN ĐẶT SÀN + LÒ XO: Keo, Bẫy chuột, Vỏ chuối (bẫy), Bóng tàng hình, Lò xo. Chỉ trả lời đặt được không và đã lên / ăn / xịt chưa; chỗ nào đáng đặt là việc của não.
Keo: 51 lần ăn / 137 cái lên sàn (BLUEE, 85 trận); 33 lần ăn trong 0,3 s đầu, 48 lần trong 1 s; nằm quá 1 s thì 3 ăn / 76. -> chỉ đặt khi địch sắp giẫm trong ~1 s, đừng đặt để dành.

    b = Bay(); b.xet("glue", tt) -> (được?, lý do);  b.da_bam("glue", tt);  b.nhip(tt) -> [("len" | "xit" | "dinh_dich" | "dinh_minh", món, ô, id)]
    b.o_tranh(tt) -> ô mọi nick MÌNH phải tránh (Keo, Bẫy chuột, Vỏ chuối đang trên sàn; Đinh thì không hại người đi qua)
    LoXo().xet(tt, hướng) -> (được?, lý do, ô đáp)"""
from nen_mon import BEN, TS, tam_px, o_cua
TEN_SAN = {"pin": "pin", "glue": "glue", "trap": "net", "banana": "banana"}      # tên món -> tên trong vector bẫy của bộ nhớ


class Bay:
    def __init__(self): self.cho = None; self.hut = {}; self.cua_minh = {}; self.dinh = {}

    def xet(self, mon, tt, o=None):
        o = tt.o if o is None else o
        if not tt.vao_game: return False, "dang_dem_nguoc"
        if tt.tui.get(mon, 0) <= 0: return False, "het_mon"
        if self.cho: return False, "dang_cho_mon_truoc"
        if tt.luoi[o] != "0" or o in tt.bong: return False, "o_khong_trong"
        if o in tt.bay: return False, "o_co_bay"                        # game từ chối, có lần vẫn mất khiên / lượt
        if tt.now - self.hut.get(o, -9.0) < TS["bay"]["quen_o_hut"]: return False, "o_vua_hut"
        if mon == "trap":
            t = {h: tt.luoi[j] == "2" for h, j in BEN[o]}
            if not (t.get(0) and t.get(1) or t.get(2) and t.get(3)): return False, "khong_kep_2_thung"      # người dùng + đo 19/12
        return True, ""

    def da_bam(self, mon, tt, tre=0.0): self.cho = (mon, tt.o, tt.now + tre, tt.tui.get(mon, 0))      # tre = giờ thao tác bấm (bam.giay_bam): đi bảng V mất 0,2-0,36 s

    def huy(self):
        """não tự đóng bảng V giữa chừng vì nguy: KHÔNG phải xịt, không cấm ô (5/5 lần "hụt" Keo của HLM36 ngày 19/12 là kiểu này)"""
        self.cho = None

    def nhip(self, tt, keo=()):
        """keo = [(id, ô, mình?)] những người bộ nhớ báo đang dính keo / bẫy"""
        ra = []
        if self.cho:
            mon, o, t, n = self.cho; moi = [i for i, k in tt.bay.items() if k == TEN_SAN.get(mon) and i not in self.cua_minh and (i == o or i in [j for _, j in BEN[o]])]      # có lần lên lệch 1 ô
            if moi: self.cua_minh[moi[0]] = mon; ra.append(("len", mon, moi[0], None)); self.cho = None
            elif mon == "hbomb" and tt.tui.get(mon, 0) < n: ra.append(("len", mon, o, None)); self.cho = None
            elif tt.now - t > TS["bay"]["cho_len"]: self.hut[o] = tt.now; ra.append(("xit", mon, o, None)); self.cho = None
        for i, o, minh in keo:
            if i not in self.dinh: ra.append(("dinh_minh" if minh else "dinh_dich", None, o, i))
        self.dinh = {i: o for i, o, _ in keo}; self.cua_minh = {o: m for o, m in self.cua_minh.items() if o in tt.bay}; return ra

    @staticmethod
    def o_tranh(tt): return {o for o, k in tt.bay.items() if k != "pin"}


class LoXo:
    """nhảy qua đúng 1 ô vật cản (bóng / thùng), đáp ô sau nó; 0,33 s bay không dính tia"""
    @staticmethod
    def xet(tt, h):
        c = TS["lo_xo"]
        if not tt.vao_game: return False, "dang_dem_nguoc", None
        if tt.tui.get("spring", 0) <= 0: return False, "het_mon", None
        j = next((j for g, j in BEN[tt.o] if g == h), None); k = next((k for g, k in BEN[j] if g == h), None) if j is not None else None
        if k is None: return False, "ngoai_ban", None
        if tt.luoi[j] == "0" and j not in tt.bong: return False, "khong_co_vat_can", None      # chưa đo nhảy qua ô trống
        if tt.luoi[j] == "1": return False, "khoi_cung_chua_do", None
        if tt.luoi[k] != "0" or k in tt.bong: return False, "o_dap_bi_chan", None
        if k in Bay.o_tranh(tt): return False, "o_dap_co_bay", None
        toi = tt.now + c["tre"] + c["bay"]
        if tt.tia.get(k, 0) > toi: return False, "o_dap_con_tia", None
        return True, "", k
