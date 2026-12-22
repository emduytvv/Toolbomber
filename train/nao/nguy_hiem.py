"""nguy_hiem.py: mô hình NGUY HIỂM của bàn: đồng hồ nổ từng bóng, vùng nổ (kể cả dây chuyền), làn Radar, bom ẩn (Radar chữ
thập quanh ô bị che), ô đã học là chặn; tìm chỗ đứng an toàn bằng BFS THEO THỜI GIAN (đi xuyên vùng chưa tới giờ nổ khi
cần, chờ tại chỗ cũng là 1 bước); giả lập đặt bóng của mình. Không nhìn ảnh, không bấm: chỉ tính."""
from collections import deque
from chung.hang_so import (BONG_GIA_LOC, GIA_LOC_S, GIA_LOC_NUOC, GIA_LOC_KE, BONG_LE, BONG_LE_N, BONG_LE_S, BONG_LE_W, BIEN_NO, BOM_AN, BOM_AN_HAN, BONG_CHAC_GIU, BONG_DOI, BONG_DOI_GIU_S, BONG_DOI_GOC_S, BONG_KHUNG, BONG_NGAY, DAT_TRE, LEGO_GHEP_S, LEGO_LUI, LEGO_T0, BONG_NOI, BUOC, CHAN_VINH_CUNG, COT, DI_XUYEN, HANG, HUONG,
                           LICH_SAU, LICH_TIA, LICH_TRE, CANH_CUA, CANH_PHAT_HEP,
                           HOC_MOI_S, KET_BIEN_NO, KET_TE_MAX, NHO_NO, NO_SAU, NO_SOM_NUOC, PHAN_HOI, PHAT_HOC, PHAT_XUYEN, TAM, TAM_DAU, TAM_SAN, TIA_LAU,
                           TUONG_CHAN, TUONG_DI, NE_CAM_KET, CK_GIU_S, CK_HON_SOM, CK_HON, TIA_DAI, TIA_DAI_S, DAT_MOT_O, HANG_MO_DAT, GOC_RONG, NE_GOC, TIA_MAY_HET, TIA_MAY_TAM, BONG_NO_MUON, BONG_CHAN_NGAY, BONG_GIA, BONG_GIA_S, BONG_GIA_KHE)

TIA_CUOI = max(TIA_LAU, TIA_DAI_S) if TIA_DAI else TIA_LAU   # TIA_DAI (mặc định tắt): đuôi cửa nguy hiểm sau giờ nổ
from chung.hang_so import GOC_XUYEN, GOC_XUYEN_HON, GOC_DAT_RUT   # 17/12 né sau tu18 (GHI_CHU)
from chung.hang_so import NO_MAY_CHE, NO_MAY_CHE_S, NO_MAY_CHE_KHE   # 17/12 giờ nổ khi máy che (GHI_CHU "Thùng vỡ sát thân + giờ nổ khi máy che")
from chung.hang_so import DUONG_CAT, DUONG_CAT_K, DUONG_CAT_R, BONG_LECH, BONG_LECH_S, RADAR_NOI   # 17/12 chiều (GHI_CHU "Đường né / bóng lệch / Radar che")
from chung.hang_so import RADAR_VAN, RADAR_VAN_NUOC, RADAR_GIO, RADAR_GIO_S, RADAR_BO_S, GIO_NO_THUAN   # 17/12 tối (GHI_CHU "Radar Xứ Kẹo 6 + cách dùng làn")
PHAN_HOI_BFS = PHAN_HOI + (LICH_TRE if LICH_TIA else 0.0)   # đợt 2b LICH_TIA: biên thêm cho trễ phím (chưa đo; LICH_TRE = 0 thì như tu5)


class Te(dict):
    """te của gio_no: ô -> giờ nổ SỚM NHẤT (như tu5) + .lich: ô -> [giờ nổ của MỌI đợt phủ ô] (đợt 2b LICH_TIA; None = tắt)"""
    lich = None
    vua = cam = bom_an = None   # GIO_NO_THUAN: trạng thái của chính lần gio_no này (vùng vừa nổ / ô cấm cứng / bom ẩn)


class Ban:
    def __init__(self, buoc=BUOC):
        self.thay = {}     # ô bóng (đã nhận) -> lúc thấy lần đầu (t0)
        self.hop = set()
        self.radar = set()  # ô Radar đang vẽ làn chấm (vùng tia nước của mọi bóng)
        self.tuong_chan, self.tuong_di = TUONG_CHAN, TUONG_DI
        self.hoc = {}       # ô -> lúc học được là không đi vào được (bấm đi mà đứng im); quên sau 3 s (thùng vỡ) – map lạ
        self.bo_hoc = False
        self.tam = TAM      # tầm nổ giả định của bóng máy
        self.tam_dong = False
        self.tam_do = 0     # tầm lớn nhất đo được cả trận (nhin4: không quên – máy nhặt bình nên tầm chỉ tăng)
        self.tam_rieng = {}  # ô bóng -> tầm riêng (bóng của mình)
        self.te_cuoi = {}
        self.buoc = buoc
        self.che_than = set()  # ô thân mình
        self.che_o = set()  # ô bị che (mũ / người / máy quanh mình): xét bom ẩn
        self.bom_an = {}    # ô -> lúc suy ra có bom ẩn
        self._an_ds = {}    # nhin5: ô -> (lúc bắt đầu nghi, lúc thấy cuối): bom ẩn có hạn BOM_AN_HAN, không reset khi nhấp nháy
        self.no_roi = {}    # nhin5: ô bóng đã nổ (rời thay) -> (lúc nổ, tầm): vùng nổ nguy hiểm tới t_nổ + TIA_LAU + 0,1
        self.vua = {}       # nhin5: ô -> lúc hết nguy hiểm vì bóng vừa nổ (tính lại mỗi gio_no)
        self.vinh = set()   # nhin5: ô học chặn vĩnh viễn (nao.chan_vinh): vật cản cả khi bo_hoc
        self.che_nguoi = set()   # đợt 2b BONG_DOI: ô có thể che khuất bóng (quanh chân mình / bạn / máy; nao._che_nguoi gán mỗi khung trước cap_nhat); rỗng = như tu5
        self._che_t = {}         # đợt 2b BONG_DOI: ô -> lúc cuối thấy bị che
        self._che_tu = {}        # đợt 2b BONG_DOI: ô -> lúc bắt đầu bị che LIÊN TỤC (người / mũ / nước); bóng mới hiện ở ô đó thì giờ gốc lùi về lúc này (tối đa BONG_DOI_GOC_S)
        self.ma = {}             # đợt 2b BONG_DOI: ô -> giờ gốc t0 của bóng "ma" (đang giữ vì bị che); chỉ để ghi log / kiểm
        self.hang_mo = set()   # đợt 2a MO_HOC: ô hàng 0–1 đi được (nao gán khi nick đang đứng ở hàng 0–1 và DiaHinh biết ô là sàn); rỗng = hàng 0–1 cấm như cũ
        self.xuyen_cuoi = []
        self.cay = {}       # BFS cuối: ô -> (bước, số ô xuyên) sớm nhất tới được an toàn
        self.cho_chan = set()   # nhin6: ô bóng raw >= 2 khung (chưa nhận) nằm trên đường cũ / kề chân: vật cản ngay
        self.duong_cu = ()  # nhin6: đường khung trước (nao.py gán trước cap_nhat)
        self.toi_hien = None
        self.tam_cong = 0   # đợt 1D: +1 tầm mọi bóng trong lúc hiệu ứng S (nao.py gán; 0 = y hệt nhin7). Biên an toàn: S có thể tăng cả tầm bóng
        self._tnow = 0.0    # nhin7: giây của lần tim_cho cuối (di_duoc: bo_hoc không bỏ chặn ô vừa học < HOC_MOI_S s)
        self._cha = {}; self._dat = {}
        self._ck = None      # NE_CAM_KET: (đích né cam kết, lúc chọn, lúc cập nhật cuối); None = chưa có / đã tới nơi / yên
        self.ck_dem = {"co": 0, "giu": 0, "doi_re_hon": 0, "doi_mat": 0}   # NE_CAM_KET: thống kê (cam kết có sẵn / giữ / đổi vì đích khác rẻ hơn rõ / đổi vì đích cũ hết hợp lệ)
        self.may = set()     # tu13 GOC_MAY: ô máy gần (nao gán mỗi khung): vật cản, không đi xuyên
        self._ta_lui = {}    # 17/12 BONG_NO_MUON: ô bóng có giờ gốc LÙI -> lúc thấy đầu (giờ nổ muộn nhất = ta + NO_SAU)
        self._dung = {}      # 17/12 BONG_GIA: ô -> (lúc bắt đầu thấy LIÊN TỤC, lúc thấy cuối) trong `bong` thô
        self.dk_dung = set() # 17/12 BONG_GIA: ô có "bóng" đứng liền > BONG_GIA_S (bóng điều khiển không tự nổ): vật cản, KHÔNG vào đồng hồ nổ
        self._ng_tu, self._ng_cuoi, self._ng_het = {}, {}, {}   # 17/12 NO_MAY_CHE: ô -> lúc bắt đầu bị NGƯỜI / MÁY che liên tục (che_nguoi, không tính nước) / lúc cuối thấy che / đoạn che vừa hết (đầu, cuối)
        self.ly_cuoi = ""    # lần tim_cho cuối: "dich" (đích an toàn) | "chay_dai" (không ô an toàn: chạy tới ô nổ muộn nhất) | "ket" | "yen"

    # ---------------- đồng hồ nổ ----------------
    def cap_nhat(self, bong, t, nuoc=(), nuoc_tho=()):
        """giữ đồng hồ nổ. Mỗi ô theo dõi: (lúc thấy đầu, lúc thấy cuối, lúc bắt đầu thấy LIÊN TỤC).
        - nhin4: ô mới phải thấy >= BONG_KHUNG khung liền mới nhận, t0 vẫn = lần thấy đầu (phân tích HLM36 18:34: 84% vệt
          bóng giả sống 1–3 khung, bóng thật >= 10 khung). Vùng tàu giữa bàn (cột buồm che): >= 2 lần thấy trong 0,6 s.
        - ô mới thừa hưởng t0 của ô cũ cách <= 1 VỪA MẤT ở khung này (bóng xê dịch), nhận ngay;
        - bóng đã chắc (thấy liên tục >= 1 s) mà khuất thì GIỮ tới t0 + NO_SAU + 0,15, trừ khi ô đã có nước;
        - đo tầm (nhin4, phân tích BLUEE 18:34): đoạn nước thẳng dài nhất từng khung, tam_do = max cả trận (L − 1)."""
        if BONG_GIA:   # 17/12: bóng đứng liền > BONG_GIA_S s ở cùng ô = bóng điều khiển (không tự nổ): vật cản, bỏ khỏi đồng hồ nổ
            dg = self._dung
            for o in bong: dg[o] = (dg[o][0], t) if (o in dg and t - dg[o][1] <= BONG_GIA_KHE) else (t, t)
            for o in [o for o, v in dg.items() if t - v[1] > 2.0]: del dg[o]
            self.dk_dung = {o for o, v in dg.items() if v[1] - v[0] > BONG_GIA_S and t - v[1] <= BONG_GIA_KHE}
            if self.dk_dung:
                lg = getattr(bong, "lego", frozenset()); bong = type(bong)(o for o in bong if o not in self.dk_dung)
                try: bong.lego = frozenset(o for o in lg if o not in self.dk_dung)
                except AttributeError: pass
        if BONG_DOI:   # đợt 2b: ô nào đang bị che liên tục từ lúc nào
            occ = set(nuoc) | self.che_nguoi
            for o in occ: self._che_tu.setdefault(o, t)
            for o in [o for o in self._che_tu if o not in occ]: del self._che_tu[o]
            if NO_MAY_CHE:   # 17/12: nhớ cả đoạn che ĐÃ HẾT (máy đặt bóng rồi bước đi: bóng hiện sau khi hết che)
                for o in self.che_nguoi: self._ng_tu.setdefault(o, t); self._ng_cuoi[o] = t
                for o in [o for o in self._ng_tu if o not in self.che_nguoi]: self._ng_het[o] = [v for v in self._ng_het.get(o, ()) if t - v[1] <= 4.0] + [(self._ng_tu.pop(o), self._ng_cuoi.get(o, t))]   # mọi đoạn che 4 s gần nhất (nhận máy chập chờn: che đứt nhiều đoạn)
                if len(self._ng_het) > 80: self._ng_het = {o: v for o, v in self._ng_het.items() if t - v[-1][1] <= 4.0}
        cu = getattr(self, "_cu", {})   # ô -> (t0, t1, tl)
        mat = getattr(self, "_mat", {})  # nhin7: ô bóng vừa rời đồng hồ (khuất / chập chờn) -> (t0, t1, tl), nối lại nếu hiện lại <= BONG_NOI s
        truoc = getattr(self, "_truoc", set())
        cho = getattr(self, "_cho", {})  # ô chưa nhận -> (t đầu, số khung liền, t cuối, các lần thấy)
        nay = set(bong)
        self._truoc = nay
        if RADAR_GIO or RADAR_VAN:   # ô -> lúc cuối thấy nước THẬT (khung này) cho _radar_gio / cap_radar (RADAR_VAN)
            rn = getattr(self, "_rg_nuoc", {})
            for o in nuoc_tho: rn[o] = t
            self._rg_nuoc = {o: x for o, x in rn.items() if t - x <= 6.0}
        if BONG_GIA_LOC:   # ô -> lúc cuối thấy nước (lọc bóng giả: bọt nhốt / mảnh tia ở ô vừa có nước)
            nt = getattr(self, "_nuoc_t", {})
            for o in nuoc: nt[o] = t
            self._nuoc_t = {o: x for o, x in nt.items() if t - x <= GIA_LOC_NUOC + 3.0}
        vua_mat = [o for o in truoc if o not in nay and o in cu]
        moi = {}; cho_moi = {}
        for b in bong:
            if b in cu:
                t0, t1b, tl = cu[b]
                if BONG_CHAC_GIU and b not in truoc and t1b - tl >= 1.0 and t < t0 + NO_SAU + 0.15: moi[b] = (t0, t, tl)   # nhin7: bóng đã chắc chập chờn không mất cờ chắc (HLM36 20:56 24,58 s)
                else: moi[b] = (t0, t, tl if b in truoc else t)
                continue
            if BONG_NOI > 0 and b in mat and t - mat[b][1] <= BONG_NOI and t < mat[b][0] + NO_SAU + 0.15 and b not in self.no_roi:   # nhin7: bóng hiện lại cùng ô: nối vào bóng cũ (không thành ô chờ mới)
                t0m, t1m, tlm = mat[b]; moi[b] = (t0m, t, tlm if t1m - tlm >= 1.0 else t); continue
            gan = [cu[o][0] for o in vua_mat if abs(o[0] - b[0]) + abs(o[1] - b[1]) <= 1]
            if gan: moi[b] = (min(gan), t, t); continue
            ta, k, _, ds = cho.get(b, (t, 0, t, []))
            k = k + 1 if b in truoc else 1
            if b not in truoc and t - ta > (BONG_LE_S if BONG_LE else 0.6): ta, ds = t, []
            ds = [x for x in ds if t - x <= (max(0.6, BONG_LE_W) if BONG_LE else 0.6)] + [t]
            tau = 5 <= b[0] <= 9 and 3 <= b[1] <= 6
            nhan = k >= BONG_KHUNG or (tau and sum(1 for x in ds if t - x <= 0.6) >= 2) or (BONG_LE and len(ds) >= BONG_LE_N)
            if nhan and BONG_GIA_LOC and t - ta < GIA_LOC_S:   # bóng nghi giả (ô / ô kề vừa có nước trước lần thấy đầu): chờ thêm, trừ ô sát chân mình
                tt = self.toi_hien; nt = getattr(self, "_nuoc_t", {})
                gan_toi = tt is not None and abs(b[0] - tt[0]) + abs(b[1] - tt[1]) <= 1
                if not gan_toi and any(ta - GIA_LOC_NUOC <= nt.get((b[0] + dc, b[1] + dr), -99.0) for dc, dr in (((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)) if GIA_LOC_KE else ((0, 0),))):
                    nhan = False; self.gia_loc_dem = getattr(self, "gia_loc_dem", 0) + 1
            if nhan:
                lui = 0.0
                if BONG_DOI and BONG_DOI_GOC_S > 0 and b in self._che_tu: lui = max(0.0, min(BONG_DOI_GOC_S, ta - self._che_tu[b]))   # bóng có thể đặt lúc ô đang bị che: giờ gốc sớm nhất = lúc bắt đầu che
                if NO_MAY_CHE and BONG_DOI:   # 17/12: ô bị người / máy che tới lúc (hoặc <= NO_MAY_CHE_KHE s trước) thấy bóng đầu: bóng có thể đặt từ lúc bắt đầu che (máy đặt rồi bước đi)
                    cs = self._ng_tu.get(b)
                    if cs is None or cs > ta:   # đoạn che (đã hết) chứa lúc thấy đầu, hoặc hết <= NO_MAY_CHE_KHE s trước đó: lấy đoạn muộn nhất
                        h = [v for v in self._ng_het.get(b, ()) if v[0] <= ta and v[1] >= ta - NO_MAY_CHE_KHE]; cs = h[-1][0] if h else None
                    if cs is not None: lui = max(lui, min(NO_MAY_CHE_S, ta - cs))
                t0n = ta - lui
                if BONG_NO_MUON and lui > 0.25: self._ta_lui[b] = ta   # 17/12: lùi có thể sai (đo 46 trận: che bởi thân mình / người khác, lùi làm sai > 0,5 s 2 lần nhiều hơn giờ thấy đầu): nhớ cả giờ muộn nhất
                if LEGO_T0:   # bóng ở ô mình vừa đặt (<= LEGO_GHEP_S s, cùng ô / ô kề): giờ của lần đặt; bóng lego không ghép được: lùi LEGO_LUI (lego thấy trễ)
                    g = [x for x in getattr(self, "_dat_ds", ()) if -0.3 <= ta - x[1] <= LEGO_GHEP_S and abs(x[0][0] - b[0]) + abs(x[0][1] - b[1]) <= 1]
                    if g: t0n = max(g, key=lambda x: x[1])[1] + DAT_TRE
                    elif b in getattr(bong, "lego", ()): t0n = min(t0n, ta - LEGO_LUI)
                moi[b] = (t0n, t, ta)
            else: cho_moi[b] = (ta, k, t, ds)
        for o, v in cho.items():   # chưa nhận, khung này mất: giữ 0,6 s (vùng tàu cần nhiều lần thấy rời)
            if o not in cho_moi and o not in moi and t - v[2] < (BONG_LE_S if BONG_LE else 0.6) and o not in nuoc: cho_moi[o] = (v[0], 0, v[2], v[3])
        self._cho = cho_moi
        if DUONG_CAT and self.toi_hien is not None:   # 17/12 chiều (3): bóng raw vừa hiện (chưa nhận) trên đường cũ / gần thân: vùng nổ tạm ngay (gio_no) + vật cản
            tt = self.toi_hien; dm = [x for x in getattr(self, "_dat_cat", ()) if t - x[1] <= 2.0]   # bóng MÌNH vừa đặt (ô ghi / ô kề): không phải bóng mới cắt đường
            self.cat = {o: v[0] for o, v in cho_moi.items() if o in nay and v[1] >= DUONG_CAT_K and o != tt and o not in self.che_than and o not in nuoc and o not in self.dk_dung
                        and (o in self.duong_cu or abs(o[0] - tt[0]) + abs(o[1] - tt[1]) <= DUONG_CAT_R) and not any(abs(o[0] - x[0][0]) + abs(o[1] - x[0][1]) <= 1 for x in dm)}
        else: self.cat = {}
        if BONG_NGAY:   # nhin6: bóng máy mới đặt vào đường thoát: coi là vật cản ngay khi thấy >= 2 khung liền (phân tích BLUEE 20:12, 118,9–119,2 s)
            tt = self.toi_hien
            self.cho_chan = {o for o, v in cho_moi.items() if v[1] >= 2 and (o in self.duong_cu or
                             (tt is not None and abs(o[0] - tt[0]) + abs(o[1] - tt[1]) <= 1))}
        else: self.cho_chan = set()
        if BONG_CHAN_NGAY and self.toi_hien is not None:   # 17/12: bóng VỪA hiện (chưa đủ khung để nhận) trong 3 bước quanh thân = vật cản ngay (không làm đích / đường né; trừ ô thân)
            tt = self.toi_hien
            self.cho_chan = set(self.cho_chan) | {o for o in cho_moi if o in nay and o != tt and o not in self.che_than and abs(o[0] - tt[0]) + abs(o[1] - tt[1]) <= 3}
        if self.cat: self.cho_chan = set(self.cho_chan) | set(self.cat)
        mat_moi = {o: v for o, v in mat.items() if o not in moi and t - v[1] <= BONG_NOI}
        if BONG_DOI:   # đợt 2b bước 2: nhớ ô nào vừa bị người / mũ che; bóng đã nhận (>= 0,3 s) mà biến mất trong ô bị che là "ma": giữ giờ gốc t0 tới giờ nổ (như bóng chắc), không reset khi thấy lại
            for o in self.che_nguoi: self._che_t[o] = t
            self._che_t = {o: tt for o, tt in self._che_t.items() if t - tt <= BONG_DOI_GIU_S + 1.0}
        self.ma = {}
        for o, (t0, t1, tl) in cu.items():
            if o in moi: continue
            if any(abs(o[0] - b[0]) + abs(o[1] - b[1]) <= 1 and moi[b][0] == t0 for b in moi) and not (BONG_LECH and o in getattr(self, "_lech_giu", ())): continue   # đã chuyển sang ô kề (BONG_LECH: bóng mình dời / giữ cả 2 ô thì không gộp)
            chac = t1 - tl >= 1.0
            if BONG_DOI and not chac and t1 - t0 >= 0.3 and t - self._che_t.get(o, -99.0) <= BONG_DOI_GIU_S: chac = True; self.ma[o] = t0   # bóng ma: bị che, coi như chắc (giữ tới nổ + 0,15 s)
            if o in nuoc and not (NO_SOM_NUOC >= 0 and t < t0 + NO_SAU - NO_SOM_NUOC):   # nhin7: nước kề / mũ kéo dài ở ô bóng khi còn sớm không phải bóng nổ (HLM36 20:56 64,3 s)
                if NHO_NO and chac: self.no_roi[o] = (t, self.tam_rieng.get(o, self.tam))   # nhin5: bóng nổ (thấy nước ở ô bóng)
                self._ta_lui.pop(o, None)   # BONG_NO_MUON: đã thấy nổ thật
                continue
            if chac:   # chắc: giữ tới lúc nổ (+ 0,15 s trễ tool)
                if t < t0 + NO_SAU + 0.15: moi[o] = (t0, t1, tl)
                elif NHO_NO: self.no_roi[o] = (t0 + NO_SAU, self.tam_rieng.get(o, self.tam))   # hết hạn mà chưa thấy nước: coi như nổ đúng giờ
            elif t - t1 < 0.5 and t - t0 < NO_SAU + TIA_CUOI: moi[o] = (t0, t1, tl)
            if o not in moi and BONG_NOI > 0 and not (o in self.no_roi): mat_moi[o] = (t0, t1, tl)
        self._mat = mat_moi
        self._cu = {o: v for o, v in moi.items() if t - v[0] < NO_SAU + 1.0}
        if BONG_LECH and getattr(self, "_minh", None): self._lech(bong, t)
        self.no_roi = {o: v for o, v in self.no_roi.items() if t < v[0] + TIA_CUOI + 0.1 and o not in moi}
        self.thay = {o: v[0] for o, v in self._cu.items()}
        if self._ta_lui: self._ta_lui = {o: x for o, x in self._ta_lui.items() if t < x + NO_SAU + TIA_CUOI + 0.1}
        self.tam_rieng = {o: k for o, k in self.tam_rieng.items() if o in self.thay}
        if self.tam_dong:
            self._do_tam(nuoc_tho)
            san = max([TAM_DAU] + [k for tt, k in TAM_SAN if t >= tt])
            self.tam = max(san, min(14, self.tam_do))
            if TIA_MAY_HET: self.tam = max(self.tam, TIA_MAY_TAM)   # 17/12 TIA_MAY_HET: bóng không phải của mình = tầm tối đa (luật 38: chưa biết tầm máy thì tia tới vật cản)

    def _lech(self, bong, t):
        """17/12 chiều BONG_LECH (4): bóng MÌNH ghi ô o (ô thân lúc bấm) mà game đặt ở ô KỀ (thân sát ranh 2 ô / vị trí lệch ở mép trên) và
        ô thật bị che (mũi tên mình đè ở hàng 0, đỉnh trụ bánh đè khối lego): bong không nhận ô thật -> não giữ bóng ma ở o, tính tầm sai cột.
        Ô kề q có bóng / dấu bóng bị che (bong.lech) >= 2 khung trong BONG_LECH_S s sau đặt, o chưa từng thấy bóng -> thêm bóng ở q (giờ gốc + tầm
        của bóng mình); o lộ rõ (không bị người / thân che) mà trống -> bỏ o (dời hẳn), không thì giữ cả hai (an toàn)."""
        nay = set(bong); lech = set(getattr(bong, "lech", ()))   # chỉ dấu bóng BỊ CHE (bóng thấy rõ ở ô kề: LEGO_T0 + "đã chuyển sang ô kề" đã gộp; không ghi đè giờ bóng máy)
        che = set(self.che_nguoi) | set(self.che_than)
        for o, m in list(self._minh.items()):
            if t - m["t"] > NO_SAU + 1.0: del self._minh[o]; continue
            if m["xong"]: continue
            if o in nay: m["xong"] = True; continue   # thấy bóng đúng ô ghi
            if t - m["t"] < 0.1 or t - m["t"] > BONG_LECH_S: continue
            for dc, dr in HUONG:
                q = (o[0] + dc, o[1] + dr)
                if q in lech and q not in self.dk_dung and q not in self._cu: m["ke"][q] = m["ke"].get(q, 0) + 1
            ds = [q for q, k in m["ke"].items() if k >= 2]
            if not ds: continue
            q = max(ds, key=lambda x: m["ke"][x])
            t0 = self._cu[o][0] if o in self._cu else m["t0"]
            self._cu[q] = (t0, t, t - 1.0); self.tam_rieng[q] = m["tam"]   # chắc: khuất vẫn giữ tới giờ nổ
            if o in self._cu and o not in che: del self._cu[o]; self.tam_rieng.pop(o, None)
            self._lech_giu = {x for x in getattr(self, "_lech_giu", set()) if x in self._cu} | {q, o}
            m["xong"] = True; self.lech_ghi = getattr(self, "lech_ghi", []) + [(round(t, 2), o, q, o not in self._cu)]

    def _do_tam(self, nuoc):
        """đoạn nước thẳng dài nhất (ô) trong khung này -> tầm >= L − 1 (an toàn: tia 1 phía có thể dài cả đoạn)"""
        s = set(nuoc); L = 0
        for o in s:
            for dc, dr in ((1, 0), (0, 1)):
                if (o[0] - dc, o[1] - dr) in s: continue
                k = 1
                while (o[0] + dc * k, o[1] + dr * k) in s: k += 1
                L = max(L, k)
        if L >= 2: self.tam_do = max(self.tam_do, L - 1)

    def dat_bong(self, o, t, tam):
        """bóng của MÌNH vừa đặt: đưa ngay vào đồng hồ (t0 = lúc đặt, coi là chắc để khuất dưới chân vẫn giữ)"""
        if not hasattr(self, "_cu"): self._cu = {}
        t0 = t + (DAT_TRE if LEGO_T0 else 0.0)   # LEGO_T0: tia hiện ~3,3 s sau bấm (không phải 2,85): t0 theo quy ước "giờ thấy" = bấm + DAT_TRE
        self._cu[o] = (t0, t, t - 1.0); self.thay[o] = t0; self.tam_rieng[o] = tam
        if BONG_LECH: self._minh = {**getattr(self, "_minh", {}), o: {"t": t, "t0": t0, "tam": tam, "xong": False, "ke": {}}}
        if DUONG_CAT: self._dat_cat = [x for x in getattr(self, "_dat_cat", []) if t - x[1] <= 2.0] + [(o, t)]
        if LEGO_T0: self._dat_ds = [x for x in getattr(self, "_dat_ds", []) if t - x[1] <= 4.0] + [(o, t)]

    def cap_radar(self, radar, t):
        """ô Radar: nhớ lúc thấy làn LIÊN TỤC từ khi nào (te đếm ngược theo đó)"""
        r0 = getattr(self, "_radar_t0", {})
        if RADAR_VAN and RADAR_VAN_NUOC > 0:   # ô đang / vừa có nước: vân tia giống làn
            rn = getattr(self, "_rg_nuoc", {}); radar = {o for o in radar if t - rn.get(o, -99.0) > RADAR_VAN_NUOC}
        if RADAR_NOI: radar = self._radar_noi(set(radar), t, r0)
        if RADAR_GIO: self._radar_gio(set(radar), t)
        self._radar_t0 = {o: r0.get(o, t) for o in radar}
        self.radar = set(radar)

    def _radar_gio(self, radar, t):
        """17/12 tối RADAR_GIO: lúc làn hiện của từng ô (cho gio_no). Ô mất <= 1 s rồi thấy lại giữ lúc cũ; ô vừa có nước thật (bóng đã nổ)
        mà vẫn còn làn = làn của bóng khác: lúc hiện = lúc thấy nước cuối. self._rg: ô -> lúc hiện (sớm nhất đoạn làn liền cùng hàng / cột:
        ô bị che / nhận trễ thấy sau ô khác cùng làn)"""
        nho = getattr(self, "_rg_nho", {})   # ô -> [lúc hiện, lúc thấy cuối]
        nt = getattr(self, "_rg_nuoc", {})
        for o in radar:
            v = nho.get(o)
            if v is None or t - v[1] > 1.0: v = [t, t]
            else: v[1] = t
            if o in nt and nt[o] > v[0]: v[0] = nt[o]   # đã nổ ở ô này sau lúc hiện: làn còn lại là bóng khác
            nho[o] = v
        self._rg_nho = {o: v for o, v in nho.items() if t - v[1] <= 1.0}
        g = {}
        for o in radar:
            m = nho[o][0]
            for dc, dr in HUONG:
                k = 1
                while True:
                    q = (o[0] + dc * k, o[1] + dr * k)
                    if q not in radar: break
                    m = min(m, nho[q][0]); k += 1
            g[o] = m
        self._rg = g

    def _radar_noi(self, radar, t, r0):
        """17/12 chiều RADAR_NOI (5): làn Radar bị NGƯỜI / mũ / máy che (mũ đỏ, máy đứng trên làn, buồm) không mất làn / không reset giờ gốc:
        (a) ô làn thấy lại sau khi mất <= 1 s (che chập chờn) giữ giờ gốc cũ (lần thấy đầu), không đếm lại từ đầu;
        (b) ô bị che (che_nguoi / che_than / may) nằm GIỮA 2 đầu làn cùng hàng / cột (đoạn che liền, <= 3 ô; 1 đầu có thể là bóng đã biết) là làn,
        giờ gốc = sớm nhất 2 đầu; dừng ở khối / tường thật (hop, tuong_chan).
        Đã thử, không dùng: giữ MỌI ô làn vừa thấy (<= RADAR_GIU_S s) khi bị che: độ chính xác làn tc15 0,86 -> 0,81, xk6 0,67 -> 0,63 (giữ cả làn đã tắt)."""
        nho = getattr(self, "_radar_nho", {})   # ô -> (giờ gốc, lúc thấy cuối)
        for o in radar: nho[o] = (nho[o][0] if o in nho and t - nho[o][1] <= 1.0 else r0.get(o, t), t); r0[o] = nho[o][0]
        che = set(self.che_nguoi) | set(self.che_than) | set(self.may)
        chan = self.hop | self.tuong_chan
        ra = set(radar)
        dau = ra | set(self.thay)
        for X in che:
            if X in ra or X in chan or not (0 <= X[0] < COT and 0 <= X[1] < HANG): continue
            for dc, dr in ((1, 0), (0, 1)):
                hai = []
                for sg in (1, -1):
                    k = 1; q = None
                    while k <= 3:
                        o = (X[0] + sg * dc * k, X[1] + sg * dr * k)
                        if not (0 <= o[0] < COT and 0 <= o[1] < HANG) or o in chan: break
                        if o in dau: q = o; break
                        if o not in che: break
                        k += 1
                    hai.append(q)
                if hai[0] is not None and hai[1] is not None and (hai[0] in ra or hai[1] in ra):
                    ra.add(X); r0.setdefault(X, min(r0.get(q, t) for q in hai)); break
        self._radar_nho = {o: v for o, v in nho.items() if t - v[1] <= 1.0}
        return ra

    def chan(self, c, r): return (c, r) in self.tuong_chan or (c, r) in self.hop

    def vung(self, b, tam=None):
        tam = (tam if tam is not None else self.tam_rieng.get(b, self.tam)) + self.tam_cong
        o = [b]
        for dc, dr in HUONG:
            for k in range(1, tam + 1):
                c, r = b[0] + dc * k, b[1] + dr * k
                if not (0 <= c < COT and 0 <= r < HANG) or (c, r) in self.tuong_chan: break
                o.append((c, r))
                if (c, r) in self.hop: break
        return o

    def gio_no(self, t, ghi=True):
        """ô -> lúc nổ SỚM NHẤT (kể cả dây chuyền: bóng trong vùng bóng khác nổ theo bóng sớm hơn), + bom ẩn, + Radar.
        te.vua / te.cam / te.bom_an = trạng thái của lần tính này; ghi = True mới chép vào self (vua, cam, bom_an, _an_ds: bàn THẬT).
        ghi = False (GIO_NO_THUAN, thu_dat giả lập đặt bóng / giờ tới nơi): không đổi gì trong Ban."""
        no = {b: t0 + NO_SAU for b, t0 in self.thay.items()}
        for b, ta in getattr(self, "cat", {}).items(): no.setdefault(b, ta + NO_SAU)   # DUONG_CAT: bóng raw vừa hiện (chưa nhận): vùng nổ tạm, giờ = lần thấy đầu + NO_SAU
        own = dict(no)   # giờ riêng của từng quả (trước khi bị kích sớm): đợt 2b LICH_TIA giữ cả hai
        for _ in range(30 if LICH_TIA else 6):   # LICH_TIA: chuỗi nổ lan tới khi không đổi nữa (tu5: tối đa 6 vòng)
            doi = False
            for b in list(no):
                for o in self.vung(b):
                    if o in no and o != b and no[o] > no[b]: no[o] = no[b]; doi = True
            if not doi: break
        te = Te()
        for b, tb in no.items():
            for o in self.vung(b): te[o] = min(te.get(o, 9e9), tb)
        # nhin5 (phân tích 19:26: cả 2 nick chết đúng lúc bóng vừa nổ biến khỏi thay, vùng nổ chỉ còn "nước nhìn thấy", đoạn bị buồm che bị quên):
        # bóng đã nổ: cả vùng nổ (theo tầm, kể cả phần buồm che) nguy hiểm tới t_nổ + TIA_LAU + 0,1. te = lúc nổ (đã qua) + 0,1
        vua = {}
        for b, (tn, tam_b) in self.no_roi.items():
            if t >= tn + TIA_CUOI + 0.1: continue
            for o in self.vung(b, tam_b):
                vua[o] = max(vua.get(o, 0.0), tn + TIA_CUOI + 0.1)
                if o not in te: te[o] = tn + 0.1
        # bom ẩn (phân tích HLM36 18:34, chết 81,6 s): ô bị che mà Radar có làn ở >= 2 hướng thẳng quanh nó (làn không do
        # bóng đã biết) -> coi ô đó có bom, cả hàng / cột nguy hiểm
        an = {}
        if BOM_AN and self.radar:
            # chỉ ô thân mình + 4 ô kề (chỗ mũ đỏ che). Ô thân: làn ở >= 2 hướng (kể cả 2 phía đối nhau = làn chạy qua dưới
            # chân); ô kề: phải chữ thập (có cả hướng ngang lẫn dọc). Làn ở ô kề, hoặc cách 1 ô nếu ô giữa cũng bị che.
            vb_all = {b: set(self.vung(b)) for b in no}
            for X in self.che_o | self.che_than:
                if X in te or X in self.radar or X in self.thay or X in self.hop or X in self.tuong_chan: continue
                if not (0 <= X[0] < COT and 0 <= X[1] < HANG): continue
                ngang = doc = 0
                for dc, dr in HUONG:
                    for k in (1, 2):
                        o = (X[0] + dc * k, X[1] + dr * k)
                        if not (0 <= o[0] < COT and 0 <= o[1] < HANG) or o in self.tuong_chan or o in self.hop: break
                        # làn ở o theo hướng này "đã giải thích" nếu có bóng đã biết CÙNG hàng (hướng ngang) / cột (dọc) phủ o
                        giai = any((b[1] == o[1] if dc else b[0] == o[0]) and o in vb for b, vb in vb_all.items())
                        if o in self.radar and not giai:
                            if dc: ngang += 1
                            else: doc += 1
                            break
                        if o not in self.che_o and o not in self.che_than: break
                if (X in self.che_than and ngang + doc >= 2) or (ngang and doc): an[X] = self.bom_an.get(X, t)
        if BOM_AN_HAN > 0:   # nhin5: bom ẩn chỉ tin BOM_AN_HAN s kể từ lần đầu nghi; nhấp nháy (mất < 1 s) không reset; hết hạn thì bỏ
            ds = self._an_ds if ghi else dict(self._an_ds)
            for X in an:
                ds[X] = (ds[X][0] if X in ds else t, t)
            for X in [X for X, (ta0, tc) in ds.items() if X not in an and t - tc > 1.0]: del ds[X]
            an = {X: ds[X][0] for X in an if t - ds[X][0] <= BOM_AN_HAN}
        cam = set(an)   # ô bom ẩn + ô chỉ có làn Radar: luôn cấm đi qua (giờ nổ chỉ đoán, không áp luật xuyên)
        for X, ta in an.items():   # chỉ ô bị che: các ô làn thấy được đã có te từ Radar (Radar vẽ đúng tầm thật)
            te[X] = min(te.get(X, 9e9), max(ta + 1.5, t + 0.5))
        r0 = getattr(self, "_radar_t0", {})
        if ghi: self._chi_radar = {o for o in self.radar if o not in te}   # (chỉ để đo: cong_cu/do_radar) ô làn Radar chưa có bóng đã biết giải thích
        if RADAR_GIO:   # 17/12 tối: làn hiện sau lúc bấm Radar = bóng vừa đặt: nổ ~ lúc hiện + RADAR_GIO_S, không cấm cứng; quá RADAR_BO_S chưa thấy nước = làn cũ / giả: bỏ
            rg = getattr(self, "_rg", {}); bam = getattr(self, "radar_bam", -99.0)
            for o in self.radar:
                if o in te: continue
                h = rg.get(o, r0.get(o, t))
                if t - h > RADAR_BO_S: continue
                if h - bam > 0.5: te[o] = h + RADAR_GIO_S
                else: te[o] = max(h + 1.5, t + 0.5); cam.add(o)
        for o in self.radar:   # Radar thấy mà mình chưa tính ra: đếm ngược từ lúc thấy làn (nổ sau ~1,5 s)
            if o not in te and not RADAR_GIO: te[o] = max(r0.get(o, t) + 1.5, t + 0.5); cam.add(o)
        if LICH_TIA: te.lich = self._lich(no, own, te)
        if BONG_NO_MUON and self._ta_lui: self._no_muon(t, no, te, vua)
        if BONG_NO_MUON:   # bóng CÒN HIỆN ở ô (thấy khung này) mà đã quá giờ nổ ước = chưa nổ: vùng nổ còn nguy tới ít nhất bây giờ + 0,3 s + đuôi tia
            for b in self.thay:
                if b in getattr(self, "_truoc", ()) and b in no and t >= no[b] - 0.05:
                    for o in self.vung(b): vua[o] = max(vua.get(o, 0.0), t + 0.3 + TIA_CUOI)
        te.vua, te.cam, te.bom_an = vua, cam, an
        if ghi or not GIO_NO_THUAN: self.vua, self.cam, self.bom_an, self._an_ds = vua, cam, an, (ds if BOM_AN_HAN > 0 else self._an_ds)
        return te

    def _no_muon(self, t, no, te, vua):
        """17/12 BONG_NO_MUON: bóng có giờ gốc lùi -> vùng nổ nguy hiểm tới giờ nổ MUỘN nhất (thấy đầu + NO_SAU + đuôi tia). Chưa qua giờ
        sớm: thêm 1 đợt vào lịch (LICH_TIA); đã qua giờ sớm mà chưa thấy nước ở ô bóng: kéo dài vùng 'vừa nổ' (vua) tới giờ muộn + đuôi"""
        lich = getattr(te, "lich", None)
        for b, ta in self._ta_lui.items():
            tm = ta + NO_SAU
            if t >= tm + TIA_CUOI + 0.1: continue
            tam_b = self.tam_rieng.get(b, self.tam)
            qua = b not in no or t >= no[b]
            for o in self.vung(b, tam_b):
                if qua:
                    vua[o] = max(vua.get(o, 0.0), tm + TIA_CUOI + 0.1)
                    if o not in te: te[o] = tm
                elif lich is not None:
                    v = lich.setdefault(o, [])
                    if all(abs(x - tm) > 0.05 for x in v): v.append(round(tm, 3)); v.sort()

    def _vung_vo(self, b, tam, vo):
        """vùng nổ của bóng b khi các thùng trong vo (đã bị đợt nổ sớm hơn phá) KHÔNG còn chắn tia"""
        o = [b]
        for dc, dr in HUONG:
            for k in range(1, tam + 1):
                c, r = b[0] + dc * k, b[1] + dr * k
                if not (0 <= c < COT and 0 <= r < HANG) or (c, r) in self.tuong_chan: break
                o.append((c, r))
                if (c, r) in self.hop and (c, r) not in vo: break
        return o

    def _lich(self, no, own, te):
        """đợt 2b bước 3 (LICH_TIA): ô -> [giờ nổ của MỌI đợt tia phủ ô] (tu5 chỉ giữ giờ sớm nhất nên đường tính cho giữa 2 đợt vẫn chạm đợt sau).
        Mỗi bóng: vùng nổ theo thùng hiện tại + (đợt sau thùng bị đợt sớm hơn >= 0,1 s phá: tia XUYÊN qua chỗ thùng cũ) + (bị kích sớm bởi dây chuyền: cả giờ riêng của nó, chưa rõ thứ tự thì giữ cả hai).
        Giờ nổ ước từ Radar / bom ẩn (te đã có, không thuộc bóng thấy): thêm nguyên giá trị."""
        lich = {}
        def them(o, tn): lich.setdefault(o, []).append(tn)
        da_vo = []   # [(giờ nổ, {thùng bị phá})]
        for b, tb in sorted(no.items(), key=lambda x: x[1]):
            tam = self.tam_rieng.get(b, self.tam) + self.tam_cong
            cells = self.vung(b)
            for o in cells: them(o, tb)
            vo = set()
            for tk, ths in da_vo:
                if tk < tb - 0.1: vo |= ths
            if vo:
                cells2 = self._vung_vo(b, tam, vo)
                for o in cells2:
                    if o not in cells: them(o, tb)
            if own[b] > tb + 0.05:
                for o in cells: them(o, own[b])
            da_vo.append((tb, {o for o in cells if o in self.hop}))
        for o, tn in te.items():
            if o not in lich or tn < min(lich[o]) - 1e-6: them(o, tn)
        return {o: sorted(set(round(x, 3) for x in v)) for o, v in lich.items()}

    def di_duoc(self, o):
        c, r = o
        # hàng 0–1: thanh trên che mũi tên (mất vị trí) -> cấm đi vào (MO_HOC: trừ ô sàn hàng 0–1 khi nick đang ở đó: hang_mo)
        return 0 <= c < COT and (2 <= r < HANG or o in self.hang_mo) and o not in self.tuong_di and o not in self.hop and o not in self.thay and o not in self.dk_dung and \
            (o not in self.hoc or (self.bo_hoc and (HOC_MOI_S <= 0 or self._tnow - self.hoc[o] >= HOC_MOI_S))) and not (CHAN_VINH_CUNG and o in self.vinh) and o not in self.cho_chan and o not in self.may

    def loi(self, o, tu=None):
        """số lối đi ra từ ô o (ô kề đi được)"""
        return sum(1 for dc, dr in HUONG if self.di_duoc((o[0] + dc, o[1] + dr)) or (o[0] + dc, o[1] + dr) == tu)

    def phat_hoc(self, o, tu):
        """nhin6: điểm phạt đích hốc (<= 1 lối) / hành lang cụt (<= 5 ô đi được trong 3 bước): 3/3 cú kẹt lớn HLM36 20:12 là túi"""
        if PHAT_HOC <= 0: return 0.0
        if self.loi(o, tu) <= 1: return PHAT_HOC
        thay = {o}; tang = [o]
        for _ in range(3):
            moi = []
            for q in tang:
                for dc, dr in HUONG:
                    n = (q[0] + dc, q[1] + dr)
                    if n not in thay and (self.di_duoc(n) or n == tu): thay.add(n); moi.append(n)
            tang = moi
        r = PHAT_HOC * 0.6 if len(thay) - 1 <= 5 else 0.0
        if CANH_CUA and CANH_PHAT_HEP > 0 and self.loi(o, tu) == 2: r = max(r, CANH_PHAT_HEP)   # đợt 2b: ô trú 2 lối cũng kém hơn ô thoáng (giữ nhiều lối thoát)
        return r

    # ---------------- tìm chỗ an toàn ----------------
    def tim_cho(self, tu, t, dh=None, nuoc=(), dich_truoc=None, than=None, xa=3, chat=False, bien=None, chi_an_toan=False):
        """ô an toàn gần nhất (không thuộc vùng nổ nào, không nước), đường đi không dính nổ lúc đi qua.
        than = các ô thân mình đang phủ (đứng lệch nửa ô: phân tích BLUEE 18:34) – đứng yên chỉ khi CẢ tập an toàn.
        xa = cách máy tối thiểu; chat = hết Kim: tránh ô chỉ có 1 lối.
        NE3: bien = biên BFS (None = BIEN_NO; NE_BIEN_BAC thử bậc nhỏ hơn); chi_an_toan = không có ô an toàn thì trả None (không "chạy tới ô nổ muộn nhất");
        NE_CAM_KET = đích né cam kết + ưu tiên đường không bước vào ô tia sắp nổ (xem _bfs khong_xuyen). self.ly_cuoi ghi lý do.
        Trả (đường [ô...], te sớm nhất của các ô thân). Đường rỗng = đứng yên được; [tu] = nhích vào tâm ô; ô lặp = chờ."""
        self._tnow = t
        te = self.te_cuoi = self.gio_no(t)
        than = set(than or ()) | {tu}
        dich = [] if dh is None else ([dh] if isinstance(dh, tuple) else list(dh))
        te_than = min([te[o] for o in than if o in te], default=None)
        def an_toan(o): return o not in te and o not in nuoc
        def kc_dh(o): return 99 if not dich else min(abs(o[0] - d[0]) + abs(o[1] - d[1]) for d in dich)
        # 16/12/2026 (tu1, lô 00:53): hàng 0–1 là vùng cấm (vị trí đọc sai ở mép), NHƯNG nick xuất phát ở hàng 0–1 (Thuyền chiến 15 có ô xuất
        # phát (5,0) (9,0)) thì không còn ô "tốt" nào -> tim_cho trả None -> viec "ket" mãi. Đang đứng ở hàng 0–1 thì cho các ô hàng 0–1 là tốt.
        hang_min = 0 if tu[1] < 2 else 2
        def dich_tot(o): return an_toan(o) and o[1] >= hang_min and (not chat or self.loi(o, tu) >= 2)
        xuyen_ok = DI_XUYEN
        self.xuyen_cuoi = []
        mien_yen = than if (NE_GOC and xuyen_ok) else None   # tu13 NE_GOC: cây cho việc rảnh KHÔNG đi xuyên ô sắp nổ (luật 38, cùng luật cửa an toàn: kế hoạch không đòi bước mà cửa sẽ chặn)
        if all(an_toan(o) for o in than) and kc_dh(tu) >= xa and dich_tot(tu):
            self._bfs(tu, t, te, nuoc, xuyen_ok, bien=bien, mien=mien_yen)   # cây BFS cho đi tuần / nhặt đồ / đặt bóng
            self._ck = None; self.ly_cuoi = "yen"
            return [], te_than
        if dich_tot(tu) and kc_dh(tu) >= xa and not all(an_toan(o) for o in than):
            self._bfs(tu, t, te, nuoc, xuyen_ok, bien=bien, mien=mien_yen)
            self._ck = None; self.ly_cuoi = "dich"
            return [tu], te_than   # ô mình an toàn, thân lấn sang ô nguy hiểm: nhích vào tâm
        rc = {}
        def ung_cua(tot):
            u = []
            for o, (k, x) in tot.items():
                if o != tu and dich_tot(o): u.append((k + PHAT_XUYEN * x - min(kc_dh(o), 4) + (2 if kc_dh(o) < xa else 0) + self.phat_hoc(o, tu) - (GOC_RONG * self._rong(o, te, nuoc, rc) if GOC_RONG > 0 else 0.0), -min(kc_dh(o), 6), x, o))
            return u
        tot = ung = None
        if NE_CAM_KET and xuyen_ok:   # lượt 1: KHÔNG bước vào ô có tia sắp nổ (trừ ô thân đang phủ); không có đường như vậy thì lượt 2 (như cũ) = "đường duy nhất ra"
            tot = self._bfs(tu, t, te, nuoc, xuyen_ok, bien=bien, mien=than)
            ung = ung_cua(tot)
        if not ung and GOC_XUYEN and NE_CAM_KET and xuyen_ok and te_than is not None:   # 17/12 GOC_XUYEN (né sau tu18): lượt 1b chỉ xuyên ô nổ MUỘN hơn ô thân >= GOC_XUYEN_HON s (không băng qua ô nổ trước / ngang ô mình)
            tot = self._bfs(tu, t, te, nuoc, xuyen_ok, bien=bien, mien=than | {o for o, tt in te.items() if tt >= te_than + GOC_XUYEN_HON})
            ung = ung_cua(tot)
        if not ung:
            tot = self._bfs(tu, t, te, nuoc, xuyen_ok, bien=bien)
            ung = ung_cua(tot)
        if not ung:   # không có ô an toàn: chạy tới ô (tới được) nổ muộn nhất thay vì đứng yên
            self._ck = None
            if len(tot) <= 1 or chi_an_toan: self.ly_cuoi = "ket"; return None, te_than
            dc = max((o for o in tot if o != tu), key=lambda o: (te.get(o, 9e9), -tot[o][0]))
            if te.get(dc, 9e9) <= te.get(tu, 9e9) + 0.3: self.ly_cuoi = "ket"; return None, te_than
            self.ly_cuoi = "chay_dai"
            return self.duong_toi(dc), te_than
        ung.sort(); dc = ung[0][3]
        if NE_CAM_KET:   # cam kết đích: giữ đích đã chọn (còn an toàn, tới được) CK_GIU_S đầu trừ khi đích khác rẻ hơn CK_HON_SOM bước, sau đó rẻ hơn CK_HON bước; tới nơi / yên / quá 0,6 s không gọi thì thôi
            ck = self._ck
            if ck is not None and (t - ck[2] > 0.6 or ck[0] == tu): ck = None
            if ck is not None:
                self.ck_dem["co"] += 1
                for u in ung:
                    if u[3] == ck[0]:
                        if u[0] <= ung[0][0] + (CK_HON_SOM if t - ck[1] < CK_GIU_S else CK_HON): dc = ck[0]; self.ck_dem["giu"] += 1
                        else: self.ck_dem["doi_re_hon"] += 1
                        break
                else: self.ck_dem["doi_mat"] += 1   # đích cũ không còn trong danh sách (không tới được / hết an toàn)
            self._ck = (dc, ck[1] if (ck is not None and ck[0] == dc) else t, t)
        elif dich_truoc is not None and dich_truoc != tu:
            for u in ung:
                if u[3] == dich_truoc and u[0] <= ung[0][0] + 1: dc = dich_truoc; break   # giữ đích cũ: chống lật đường
        if dich_tot(tu) and all(an_toan(o) for o in than) and kc_dh(tu) >= 3 and kc_dh(dc) <= kc_dh(tu): self._ck = None; self.ly_cuoi = "yen"; return [], te_than
        self.ly_cuoi = "dich"
        return self.duong_toi(dc), te_than

    def _rong(self, o, te, nuoc, cache):
        """tu13 GOC_RONG: số ô SẠCH (không giờ nổ, không nước) liền nhau tới được trong 2 bước từ o (chỉ đi qua ô sạch), tối đa 8: vùng an toàn rộng"""
        if o in cache: return cache[o]
        thay = {o}; tang = [o]; n = 0
        for _ in range(2):
            moi = []
            for q in tang:
                for dc, dr in HUONG:
                    m = (q[0] + dc, q[1] + dr)
                    if m in thay or m in te or m in nuoc or not self.di_duoc(m): continue
                    thay.add(m); moi.append(m); n += 1
            tang = moi
        cache[o] = min(n, 8)
        return cache[o]

    def tim_thoat(self, tu, t, dh=None, nuoc=(), than=None):
        """nhin6: thoát gấp khi tim_cho bó tay (duong None) mà te(thân) − t < KET_TE_MAX: BFS lại với biên KET_BIEN_NO, ô cam (làn / bom ẩn
        giả định) không cấm cứng, chọn ô an toàn gần nhất; không có thì ô NGOÀI trục tia gần nhất, nổ muộn nhất. Dùng te của lần tim_cho trước
        (self.te_cuoi). Trả (đường hoặc None, te sớm nhất của thân)."""
        te = self.te_cuoi
        than = set(than or ()) | {tu}
        te_than = min([te[o] for o in than if o in te], default=None)
        if te_than is None or te_than - t > KET_TE_MAX: return None, te_than
        dich = [] if dh is None else ([dh] if isinstance(dh, tuple) else list(dh))
        def kc_dh(o): return 99 if not dich else min(abs(o[0] - d[0]) + abs(o[1] - d[1]) for d in dich)
        tot = self._bfs(tu, t, te, nuoc, True, bien=KET_BIEN_NO, bo_cam=True)
        ung = sorted((k + PHAT_XUYEN * x, o) for o, (k, x) in tot.items() if o != tu and o not in te and o not in nuoc and kc_dh(o) >= 2)
        if ung: return self.duong_toi(ung[0][1]), te_than
        cand = [o for o in tot if o != tu]
        if not cand: return None, te_than
        bs = [b for b in self.thay if tu in self.vung(b)]
        truc = set(self.vung(min(bs, key=lambda b: self.thay[b]))) if bs else {tu}
        dc = min(cand, key=lambda o: (o in truc, -min(te.get(o, 9e9), te_than + 2.0), tot[o][0]))
        return self.duong_toi(dc), te_than

    def _bfs(self, tu, t, te, nuoc, xuyen_ok, bien=None, bo_cam=False, mien=None, cam_khac=None):
        """BFS theo thời gian trên (ô, bước). Bước k bắt đầu lúc t + PHAN_HOI + k·buoc. Đi vào ô n ở bước k: chiếm ô từ
        đầu bước tới hết bước k+1 (chưa chắc rời kịp); chờ tại chỗ: chiếm hết bước k+1. Ô có te: cấm nếu khoảng chiếm
        chạm [te − BIEN_NO, te + TIA_LAU]. Không DI_XUYEN: như nhin3 (cấm ô te khi tới trong [te − 0,25, te + NUOC_LAU]).
        mien != None (NE_CAM_KET): KHÔNG bước vào ô có đợt nổ sắp tới (đi vào ô trước giờ nổ − biên = "xuyên") trừ ô trong tập mien (ô thân đang phủ); chờ rồi đi sau khi nổ xong vẫn được.
        Trả {ô: (bước sớm nhất, số ô xuyên)}; cha lưu để dựng đường."""
        B = self.buoc; K = 14
        bien = BIEN_NO if bien is None else bien   # nhin6: tim_thoat dùng biên nhỏ
        def tk(k): return t + PHAN_HOI_BFS + k * B
        if GIO_NO_THUAN and getattr(te, "cam", None) is not None: cam = set() if bo_cam else te.cam; vua = te.vua   # trạng thái của CHÍNH lần gio_no ra te (thu_dat giả lập không đè Ban)
        else: cam = set() if bo_cam else getattr(self, "cam", set()); vua = self.vua
        lich = getattr(te, "lich", None) if LICH_TIA else None   # đợt 2b: te do gio_no trả có .lich (mọi đợt); te tự dựng / cũ thì như tu5
        def chiem_ok(o, a, b):
            if o in vua and a < vua[o]: return False   # bóng vừa nổ: cấm vào tới t_nổ + TIA_LAU + 0,1 (kể cả khi còn bóng khác sắp nổ ở ô đó)
            if o not in te: return True
            if o in cam: return False
            if lich is not None and o in lich:   # LICH_TIA: kiểm TỪNG đợt (nổ tn: cấm [tn − bien, tn + TIA_LAU + LICH_SAU])
                for tn in lich[o]:
                    if not (b <= tn - bien or a >= tn + TIA_CUOI + LICH_SAU): return False
                return True
            return b <= te[o] - bien or a >= te[o] + TIA_CUOI
        def xuyen_cam(n, b):   # NE_CAM_KET lượt 1: bước vào n trước giờ nổ − biên của MỘT đợt nào đó
            if n in mien or n not in te: return False
            if lich is not None and n in lich: return any(b <= tn - bien for tn in lich[n])
            return b <= te[n] - bien
        cha = {(tu, 0): None}; tot = {tu: (0, 0)}; xu = {(tu, 0): 0}
        tang = [(tu, 0)]
        for k in range(K):
            moi = []
            for s in tang:
                o = s[0]; x0 = xu[s]
                cand = [(o[0] + dc, o[1] + dr) for dc, dr in HUONG]
                if xuyen_ok: cand.append(o)   # chờ tại chỗ
                for n in cand:
                    if n != o and (not self.di_duoc(n) or n in nuoc): continue
                    if xuyen_ok:
                        if not chiem_ok(n, tk(k), tk(k + 1) + (0 if n == o else 0.5 * B)): continue
                        if mien is not None and n != o and xuyen_cam(n, tk(k + 1)): continue
                    else:
                        den = tk(k + 1)
                        if n in cam and n != o: continue
                        if n in vua and den < vua[n]: continue
                        if n in te and te[n] - 0.25 < den < te[n] + TIA_CUOI: continue
                        if cam_khac and n in cam_khac and den < cam_khac[n] + TIA_CUOI: continue   # GOC_DAT_RUT (thu_dat): không bước vào ô bóng khác trước khi nó nổ xong
                        if n in tot: continue
                    x = x0 + (1 if n in te and te[n] > t and n != o else 0)   # te đã qua (bóng vừa nổ) không phải xuyên
                    st = (n, k + 1)
                    if st in xu and xu[st] <= x: continue
                    if not xuyen_ok and st in xu: continue
                    xu[st] = x; cha[st] = s; moi.append(st)
                    if n not in tot or (tot[n][0] == k + 1 and tot[n][1] > x): tot[n] = (k + 1, x)
            tang = list(dict.fromkeys(moi))
            if not tang: break
        self.cay = tot; self._cha = cha; self._t_bfs = t; self._te_bfs = te
        return tot

    def duong_toi(self, o):
        """đường (các ô, lặp = chờ) tới ô o theo cây BFS cuối, bước sớm nhất; ghi các ô xuyên (te, lúc qua)"""
        if o not in self.cay: return None
        k = self.cay[o][0]; st = (o, k)
        if st not in self._cha:
            st = min((s for s in self._cha if s[0] == o), key=lambda s: s[1], default=None)
            if st is None: return None
        duong = []
        while self._cha.get(st) is not None: duong.append(st[0]); st = self._cha[st]
        duong = duong[::-1]
        te, t = self._te_bfs, self._t_bfs
        self.xuyen_cuoi = [(o2, round(te[o2] - t, 2), round(PHAN_HOI + (i + 1) * self.buoc, 2))
                           for i, o2 in enumerate(duong) if o2 in te and te[o2] > t and o2 != duong[-1]]
        return duong

    # ---------------- bóng của mình ----------------
    def thu_dat(self, o, t, tam, dh=(), nuoc=(), du=1.0):
        """giả lập đặt bóng ở ô o lúc t (tầm tam): còn đường tới >= 1 ô an toàn (DAT_MOT_O=0: >= 2), ô gần nhất tới trước lúc nổ >= du giây?
        Trả (đường tới ô an toàn gần nhất hoặc None, lý do)."""
        luu = (dict(self.thay), dict(self.tam_rieng), dict(getattr(self, "_cu", {})))
        try:
            te_khac = dict(self.gio_no(t, ghi=False)) if GOC_DAT_RUT else None   # (5) giờ nổ của bóng KHÁC (trước khi thêm bóng mình)
            self.thay[o] = t; self.tam_rieng[o] = tam
            te = self.gio_no(t, ghi=False)
            if te.get(o, 9e9) < t + NO_SAU - 0.01: return None, "dây chuyền: bóng mình nổ sớm"
            tot = self._bfs(o, t, te, nuoc, False, cam_khac=te_khac)   # đường chạy khỏi bóng mình: KHÔNG chờ, không xuyên vùng bóng khác (chừa dư)
            dich = list(dh or ())
            def kc(q): return 99 if not dich else min(abs(q[0] - d[0]) + abs(q[1] - d[1]) for d in dich)
            hmin = 0 if (HANG_MO_DAT and self.hang_mo) else 2   # HANG_MO_DAT: nick ở hốc hàng 0–1 (thật) thì ô trú hàng 0–1 (sàn, hang_mo) cũng được
            ung = sorted((k, q) for q, (k, x) in tot.items() if q not in te and q not in nuoc and q[1] >= hmin and kc(q) >= 2)
            if len(ung) < (1 if DAT_MOT_O else 2): return None, f"chỉ {len(ung)} ô an toàn tới được"   # DAT_MOT_O (mục 33): 1 ô an toàn tới kịp là đủ
            k, q = ung[0]
            if PHAN_HOI_BFS + k * self.buoc > NO_SAU - du: return None, f"ô an toàn gần nhất {q} xa {k} bước"
            return self.duong_toi(q), "ok"
        finally:
            self.thay, self.tam_rieng = luu[0], luu[1]; self._cu = luu[2]
