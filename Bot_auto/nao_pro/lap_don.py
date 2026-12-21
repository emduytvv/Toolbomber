"""BỘ LẬP ĐÒN "CỤM + KÍP" (bước 3 gói B, 21/12/2026). Không đọc game, không bấm: MonDanh gọi, phím vẫn đi qua MonDanh._bam và các cửa an toàn sẵn có.
Thiết kế: tai_lieu/thiet_ke/pro_tan_cong.md mục C4 (chọn món), C5 (kéo 2-3 quả rồi kích), C6 (hụt thì bồi), B3, B4; đề bài: tai_lieu/thiet_ke/de_bai_buoc3_goi_b.md.

Ý chung: CỤM = các quả bom THƯỜNG đang nằm (của mình hay của địch) sẽ nổ theo khi một món làm KÍP nổ ở ô đang xét. P trúng tính bằng tinh_trung.TinhTrung cho đúng lúc nổ dự kiến của cả cụm.
MỖI MỨC MỘT CÔNG TẮC trong thong_so_pro.json khối "cum" (mặc định ở MAC_DINH đều TẮT; tắt hết = quyết định y như bản trước gói B):
  kip_cum   1a  Bóng điều khiển làm kíp cho cụm đang nằm. ĐẶT khi: cụm + kíp phủ ô một địch đang đứng VÀ địch đó cần >= ra_min ô mới ra khỏi vùng (hốc / ngõ / cụm dày) VÀ P đặt của nó >= p_dat (ngưỡng thận trọng:
                P lúc đặt chấm kém trên 75 cú thật lô 14-16, không để nó một mình quyết định). Tới lúc KÍCH (mọi quả đặt ở ô có cụm, kể cả đặt theo cách cũ): P kích đạt ngưỡng chung
                (trung.nguong) thì kích ngay; GIỮ quả tối đa giu_kich giây (chờ địch vào vùng / hết khiên) chỉ khi P kích < giu_duoi và không có máy không khiên nào đang đứng trên vùng (giu_trong);
                hết quãng giữ, hoặc cụm sắp tự nổ, thì kích như cũ. Bộ mẫu: giữ MỌI cú chưa đạt là mất phần lớn cú nhốt (nhóm P kích 0,3-0,7 vẫn trúng ~90 %). Quả lẻ không có cụm: y như cũ (trung.chi_ghi).
  chon_p    1c  CHỌN MÓN THEO P: món tới lượt xoay đã đạt P, trước khi bấm thì tính P các món khả thi khác; món khác hơn >= lech_p (hoặc ngang nhau mà được ưu tiên: đòn GIẾT lấy Đinh, đòn bào lấy món còn nhiều)
                thì thử món đó trước, nó không bấm được (cửa bác) mới tới món đang tới lượt.
  tieu_cum  1b  Chỉ tìm chỗ ném bom địch khi mon.nem_bom_dich cũng bật. Khi tắt quyền này, chỉ ném bom mình và vẫn tính cả chuỗi nổ lây.
  keo_kich  2   BẢN ĐẦU, CHƯA ĐỦ (để TẮT): đang chạy thì thả 1 quả thường ở ô đang đứng rồi đặt kíp Bóng điều khiển ở ô kế phía trước (mo_keo; quả chót do mo_kip xét lại bằng đúng ngưỡng bấm, tụt thì bỏ,
                không tiêu món). Cần kip_cum bật để chốt. CHƯA có: lái đường tới ô kế (não vẫn tự chọn đường), dãy 3 quả, quả chót lên Đinh, chạy ra ném Phi tiêu.
  boi       3   HỤT CHẮC thì bồi: đòn món đã nổ đúng tâm, máy được nhắm (P >= boi_p) không dính, không khiên / bất tử, không sắp dính quả khác, đang ở túi <= tui_max ô cạnh tia còn cháy -> trong boi_han giây
                kể từ lúc nổ, một món khác được bấm bỏ qua mon.cach_don NẾU P của chính máy đó đạt đúng ngưỡng như một đòn mới. Không có thì thôi.
Sự kiện mới (khoá không trùng tên khác kiểu với sự kiện cũ): pro_cum_kip, pro_cum_giu, pro_cum_chon, pro_cum_nem, pro_keo_mo, pro_keo_bo, pro_boi_mo, pro_boi. Thêm khoá vào sự kiện cũ: pro_mon (kip): lap ("cum" = đặt theo luật cụm | "cu_cum" = đặt theo cách cũ mà có cụm | "le"), n_cum, P_luc_dat, giu; pro_mon: boi; pro_mon_kq: hut_chac, boi.
"""
from duong import BEN, VEC, cs, o_cua, tam_px, phu_nho
import nua_o

CONG_TAC = ("kip_cum", "chon_p", "tieu_cum", "keo_kich", "boi")
MAC_DINH = {
    "kip_cum": False, "chon_p": False, "tieu_cum": False, "keo_kich": False, "boi": False,
    "cum_con": 0.8,                                                 # s: quả thường của cụm còn ít hơn ngần này giây là sắp tự nổ, không tính vào cụm (không cần kíp)
    "ra_min": 2,                                                    # số ô địch phải đi mới ra khỏi vùng nổ của cụm + kíp ("cần hơn 1 ô": hốc / ngõ / cụm dày)
    "p_dat": 0.3,                                                   # P đặt tối thiểu của địch đó (thận trọng: chỉ lọc khiên / bất tử / P gần 0; phần ăn điểm là lúc kích)
    "cum_thay": False,                                              # true: ô có cụm mà điều kiện đòn cụm không đạt thì cách cũ cũng KHÔNG đặt ở nhịp đó; false: cách cũ vẫn xét như trước (đòn cụm chỉ THÊM)
    "giu_kich": 0.45,                                               # s tối đa giữ quả kíp khi P lúc kích chưa đạt ngưỡng
    "giu_duoi": None,                                               # None: giữ khi P kích chưa đạt trung.nguong; số: chỉ giữ khi P kích (tổng) DƯỚI mức này, từ mức này trở lên thì kích ngay như cũ
    "giu_trong": True,                                              # true: có máy không khiên đang đứng trên vùng nổ thì KHÔNG giữ (kích ngay như cũ); chỉ giữ khi chưa ai trên vùng / máy trên vùng còn khiên
    "giu_du": 0.45,                                                 # s: quả thường sớm nhất của cụm còn ít hơn ngần này giây thì thôi giữ, kích như cũ
    "lech_p": 0.1,                                                  # 1c: hai món lệch P dưới mức này coi là ngang nhau
    "he_p_dat": 0.7,                                                # 1c: P lúc ĐẶT của Bóng điều khiển nhân hệ số này khi so với món khác (P đặt >= 0,7 chỉ trúng 3 / 16 trên 75 cú thật lô 14-16: không ngang hàng với P của Đinh / Phi tiêu)
    "keo_nghi": 1.5,                                                # 2: s tối thiểu giữa hai lần mở dãy
    "nem_dich_max": 4, "nem_toi": 0.6,                             # 1b: mỗi lượt tìm chỗ ném chỉ tính P cho ngần này chỗ ném bom địch gần nhất, tới chỗ đứng trong ngần này giây
    "boi_sau": 0.1, "boi_han": 0.76, "tui_max": 4, "boi_p": 0.5,    # 3: s sau lúc nổ mới chốt hụt; tia cháy 0,76 s; túi tối đa mấy ô; P tối thiểu lúc bấm của máy bị coi là "nhắm mà hụt"
    "boi_chat": True,                                               # 3: true = hụt chắc chỉ nhận máy TỪNG nằm trên tia sống của đòn (trong_vung) mà không đổi cờ (đúng lời Claude chính 21/12); false = nhận cả máy được nhắm P >= boi_p đã né ra trước khi tia tới
}
LOAI = {"remote": 0, "dart": 1, "pin": 2}                           # lượt xoay của MonDanh.nhip


def thong_so(tsp):
    c = dict(MAC_DINH); c.update({k: v for k, v in (tsp.get("cum") or {}).items() if not k.startswith("_")}); return c


class LapDon:
    def __init__(self, mon):
        self.m = mon; self.c = thong_so(mon.nao.tsp); self.bat = any(self.c[k] for k in CONG_TAC); self.xoa()

    def xoa(self):
        self.a = None; self.ra = None; self.dang_chon = False; self.cum_bac = -9.0; self.kq_kich = None; self.kq_cuoi = {}; self.boi = None; self.da_soat = set(); self.t_dang_boi = -9.0; self.t_chon = -9.0; self.keo = None; self.t_keo = -9.0; self.t_nem_sk = {}

    @property
    def dang_boi(self):
        """nhịp NÀY đang mở đòn nhờ cửa sổ bồi (chưa đủ cach_don). Theo giờ của nhịp: không để cờ cũ dính sang nhịp khác (cú Đinh đang dở ở nhịp sau không bị cấm nhầm)"""
        return self.t_dang_boi == self.m.nao.now

    # ---- hình cụm
    def cum_tai(self, i0):
        """các quả THƯỜNG đang nằm nổ theo ngay nếu một quả tầm của mình nổ ở ô i0 (không tính Bóng điều khiển của mình, không tính quả sắp tự nổ)"""
        n = self.m.nao; td = n.td; now = n.now; tia = phu_nho(td.luoi, i0, n.suc)[0]; xa = n.cua.xa; con = self.c["cum_con"]
        return [b for b in td.bong if b[1] in tia and b[0] not in xa and b[3] > now + con]

    def buoc_ra(self, o, vung, chan=()):
        """số ô một địch đứng ở ô o phải đi mới ra khỏi `vung` (không qua tường / thùng / bóng / ô chan / ô đang cháy); 0 = đang ở ngoài, 9 = không lối ra"""
        if o not in vung: return 0
        td = self.m.nao.td; luoi = td.luoi; ob = td.o_bong; chay = td.chay; now = td.now; thay = {o}; lop = [o]
        for b in range(1, 7):
            moi = []
            for a in lop:
                for _, j in BEN[a]:
                    if j in thay or luoi[j] != "0" or j in ob or j in chan or chay.get(j, 0.0) > now: continue
                    if j not in vung: return b
                    thay.add(j); moi.append(j)
            if not moi: return 9
            lop = moi
        return 9

    def kho_ra(self, vung, chan=()):
        """{id địch: số ô phải đi} các địch có thân ở trong vùng và cần >= ra_min ô mới ra"""
        ra = {}; can = self.c["ra_min"]
        for d in self.m.nao.td.dich:
            o = o_cua(d["x"], d["y"])
            if o in vung:
                b = self.buoc_ra(o, vung, chan)
                if b >= can: ra[d["id"]] = b
        return ra

    def keo_dich(self, theo):
        """cửa sổ B4 "địch đang kéo bom": trong các quả nổ theo có >= 2 quả của địch vừa hiện trong 0,5 s gần nhất"""
        n = self.m.nao; bong = n.ban.bong; now = n.now; la_minh = {b[0] for b in n.td.bong if b[4]}
        return sum(1 for i in theo if i not in la_minh and i in bong and now - bong[i].t_dau <= 0.5) >= 2

    # ---- 1a: Bóng điều khiển làm kíp cho cụm đang nằm
    def _kip_duoc(self, i0, suat, giua):
        m = self.m; n = m.nao; now = n.now
        return m.con("remote") > 0 and suat > 0 and giua and i0 not in n.san.bong and i0 not in n.cua.dinh and not any(a < now + 1.0 for a, _ in n.san.khoang[i0])

    def _p_kip(self, x, y, i0):
        """P của Bóng điều khiển đặt ở ô đang đứng (cả cụm nổ theo), tính tới lúc kích sớm nhất -> (KQ | None, vùng, id nổ theo, giây ra khỏi tia, giây chờ kích)"""
        m = self.m; n = m.nao; now = n.now; tre = m.tr.c["tre"]; vung, theo = n.td.vung_no([i0], now + 0.3, n.suc); ra = m._ra(i0, vung, x, y)
        if ra > m.ts["ra_toi_da"]: return None, vung, theo, ra, 0.0
        cho = m._cho_kich_p(i0, vung, x, y)
        return m._xet("remote", [i0], now + cho + tre["kich_muon"], now + cho + tre["kich_som"], now + tre["hien_som"], n.suc, (i0,)), vung, theo, ra, cho

    def mo_kip(self, x, y, h, i0, suat, giua):
        """1 nhịp xét ĐẶT kíp vào cụm tại ô đang đứng -> (Space?, lý do) | None (không có đòn cụm: MonDanh xét tiếp như cũ)"""
        m = self.m; n = m.nao; now = n.now; cua = n.cua; ts = m.ts; c = self.c
        if not self._kip_duoc(i0, suat, giua): return None
        cum = self.cum_tai(i0)
        if not cum: return None
        vung, theo = n.td.vung_no([i0], now + 0.3, n.suc); kho = self.kho_ra(vung, (i0,))
        keo = self.keo if self.keo and now <= self.keo["han"] and i0 == self.keo["j"] else None      # đang ở ô kế của một dãy vừa mở (mo_keo): xét lại trước quả chót bằng ĐÚNG ngưỡng bấm chung
        if not kho:
            if c["cum_thay"] or keo: self.cum_bac = now
            if keo: self._keo_bo(keo, "dich_ra")
            return None
        kq, vung, theo, ra, cho = self._p_kip(x, y, i0)
        if kq is None: return None
        p = max((kq.P.get(i, 0.0) for i in kho), default=0.0); vi = "" if (self.dat_kho(kq, kho) if keo else p >= c["p_dat"]) else kq.ly_do or "p_thap"
        if vi and keo: self.cum_bac = now; self._keo_bo(keo, vi)              # địch đã đổi nhánh: BỎ quả chót, không tiêu món (cách cũ cũng không đặt ở nhịp này); quả thường đã thả cứ nổ theo giờ thường
        if not vi and self.hon("remote", kq): return None                    # 1c: món khác P cao hơn đã bấm
        vi = vi or ("" if cua.duyet_no(x, y, h, {}) and cua.duyet_don(x, y, h, suat)[0] and n._con_thoat(i0, n.tsp["thoat"]["don"]) else "cua_bac")
        if vi:
            if c["cum_thay"] or vi == "cua_bac": self.cum_bac = now      # cửa an toàn đã bác: cách cũ hỏi đúng các cửa đó ở cùng ô, khỏi tính lại trong nhịp này
            m._ghi_xet("remote", i0, kq, vi, False, None); return None
        w = max(ra + 0.05, 0.1) + ts["kich_tb"]; dg = n.td.danh_gia([i0], now + ts["tre_mon"] + w, w, n.suc); dg = (dg[0], dg[1] + 0.1 * min(len(dg[3]), 3), *dg[2:])
        bam = m._bam("remote", now); m._ghi_xet("remote", i0, kq, "" if bam else "phim", bam, dg[0])
        if not bam: return None
        tre = m.tr.c["tre"]; m.kip = {"o": i0, "t": now, "id": None, "hien": now, "dg": dg, "bam": now, "cum": len(cum), "P_luc_dat": round(kq.tong, 2), "lap": "cum"}
        m.sk("pro_kip_bam", o=i0, p=round(dg[0], 2), v=round(dg[1], 2), cum=len(dg[3]), ra=round(ra, 2), P=round(kq.tong, 2), P_no_sau=round(cho + tre["kich_muon"], 3))
        m.sk("pro_cum_kip", gio=round(n.ban.mau.gio, 2), o=i0, n_cum=len(cum), cum_o=sorted(b[1] for b in cum), cum_dich=sum(not b[4] for b in cum), kho_ra=kho, P_luc_dat=round(kq.tong, 2), P_may={i: round(q, 2) for i, q in kq.P.items()},
             cho=round(cho, 3), cum_con=round(min(b[3] for b in cum) - now, 2), keo_dich=self.keo_dich(theo), cu_dat=bool(m.khi.duoc("remote", dg)), keo=keo is not None)      # cu_dat: công thức cũ có chịu đặt ở nhịp này không (để so với bản trước); keo: quả chót của một dãy mo_keo
        if keo: self.keo = None
        m._kl_mo(x, y, i0); return False, "bam_kip"

    def _keo_bo(self, keo, vi):
        if not keo["bo"]: keo["bo"] = True; n = self.m.nao; self.m.sk("pro_keo_bo", gio=round(n.ban.mau.gio, 2), o=keo["o"], o_ke=keo["j"], ly_do=vi, sau=round(n.now - keo["t"], 3))

    # ---- 2: thả thêm 1 quả thường rồi kích (bản đầu: 1 quả + kíp Bóng điều khiển ở ô kế phía trước; chưa có lái đường, chưa có kíp Đinh / Phi tiêu)
    def dat_kho(self, kq, kho):
        """P của một địch khó ra đạt ĐÚNG ngưỡng bấm chung (trung.nguong) không"""
        m = self.m; giet = m._doc_dich()[2]
        return any(kq.P.get(i, 0.0) >= m.tr.nguong("remote", i in giet) for i in kho)

    def ra_truoc(self, j, vung, chan):
        """giây ngắn nhất để mình từ tâm ô j ra khỏi `vung` mà KHÔNG đi qua các ô chan (quả vừa thả sau lưng) -> giây | None (lối ra chỉ còn phía sau: không mở dãy)"""
        san = self.m.nao.san; thay = {j, *chan}; lop = [j]
        for b in range(1, 6):
            moi = []
            for a in lop:
                for _, k in BEN[a]:
                    if k in thay or not san.di[k] or k in san.bong: continue
                    thay.add(k); moi.append(k)
                    if k not in vung and not san.khoang[k]: return b * 40.0 / max(san.v, 60.0)
            lop = moi
        return None

    def mo_keo(self, x, y, h, i0, suat, giua):
        """đang chạy hướng h: thả 1 quả THƯỜNG ở ô đang đứng để nó cùng quả kíp (Bóng điều khiển sẽ đặt ở ô kế phía trước) làm thành cụm -> (True, "keo_kich") | None.
        Mở khi: cụm 2 quả phủ một địch cần >= ra_min ô mới ra VÀ P của nó (tính cho lúc kích dự kiến, địch thấy từ lúc quả ĐẦU hiện) đạt ngưỡng chung VÀ kíp một mình ở ô kế thì chưa đạt (quả đầu phải có ích: B3)
        VÀ lối ra của mình ở phía trước (không qua ô vừa thả) VÀ cửa duyệt cả quả này lẫn quả kế trước khi thả. Tới ô kế: mo_kip xét lại, P của địch khó ra tụt dưới ngưỡng thì bỏ, không tiêu món"""
        m = self.m; n = m.nao; now = n.now; cua = n.cua; c = self.c; san = n.san; ts = m.ts
        if h is None or n.giu_h != h or suat < 2 or not giua or self.dang_boi or m.con("remote") <= 0 or now - self.t_keo < c["keo_nghi"] or now - n.t_space < n.ts["nghi_space"]: return None
        if i0 in san.bong or i0 in cua.dinh or any(a < now + 1.2 for a, _ in san.khoang[i0]) or self.cum_tai(i0): return None
        j = next((k for g, k in BEN[i0] if g == h), None)
        if j is None or not san.di[j] or j in san.bong or j in cua.dinh or any(a < now + 1.2 for a, _ in san.khoang[j]): return None
        vung, theo = n.td.vung_no([i0, j], now + 0.3, n.suc); kho = self.kho_ra(vung, (i0, j))
        if not kho: return None
        ra = self.ra_truoc(j, vung, (i0,))
        if ra is None or ra > ts["ra_toi_da"]: return None
        cx, cy = tam_px(i0); tre = m.tr.c["tre"]; toi = max((40.0 - (x - cx) * VEC[h][0] - (y - cy) * VEC[h][1]) / max(san.v, 60.0), 0.13); cho = max(ts.get("kich_sau_dat", 0.0), tre["hien_som"], ra)
        t_no = now + toi + cho + tre["kich_muon"]; t_som = now + toi + cho + tre["kich_som"]; t_thay = now + n.tsp["tre_hien"]
        kq = m._xet("remote", [i0, j], t_no, t_som, t_thay, n.suc, (i0, j))
        if kq is None or not self.dat_kho(kq, kho): return None
        kq1 = m._xet("remote", [j], t_no, t_som, t_thay, n.suc, (j,))
        if kq1 is not None and self.dat_kho(kq1, kho): return None             # kíp một mình ở ô kế đã đủ: không cần quả đầu (tới đó luật cụm / cách cũ tự lo)
        if not cua.duyet_don(x, y, h, suat)[0] or n._duyet_sau(i0, x, y, now + n.tsp["no"], n.tsp["thoat"]["don"]): return None
        if cua.duyet_tai(j, now + toi, None, n._may_tai_cho(x, y), [(i0, now)]) < n.tsp["du_don"]: return None      # quả kế phải được cửa duyệt TRƯỚC khi thả quả đầu (lô 5: 23 / 27 dãy đứt vì cửa không cho quả hai)
        self.t_keo = now; self.keo = {"o": i0, "j": j, "t": now, "han": now + toi + 0.4, "bo": False}
        m.sk("pro_keo_mo", gio=round(n.ban.mau.gio, 2), o=i0, o_ke=j, kho_ra=kho, P_tong=round(kq.tong, 2), P_may={i: round(q, 2) for i, q in kq.P.items()}, P_le=None if kq1 is None else round(kq1.tong, 2), toi_s=round(toi, 3), cho=round(cho, 3), ra_s=round(ra, 3))
        return True, "keo_kich"

    def danh_dau(self, kip, i0, kq):
        """quả vừa đặt theo CÁCH CŨ: ghi P đặt + có cụm hay lẻ (để giữ lúc kích và để chấm)"""
        if not self.bat: return
        cum = self.cum_tai(i0); kip["P_luc_dat"] = None if kq is None else round(kq.tong, 2); kip["lap"] = "cu_cum" if cum else "le"
        if cum: kip["cum"] = len(cum)

    def giu(self, ids):
        """đã tới lúc KÍCH được. True = GIỮ quả thêm nhịp này (P lúc kích chưa đạt, còn trong quãng giữ). Chỉ cho quả kíp của một cụm; quả lẻ kích như cũ"""
        c = self.c; m = self.m; kip = m.kip; self.kq_kich = None
        if not c["kip_cum"] or not kip or not kip.get("cum") or kip.get("giu_xong"): return False
        n = m.nao; now = n.now; kq = m._xet_kich(ids); self.kq_kich = (now, kq)
        if kq is None: kip["giu_xong"] = "loi"; return False
        g0 = kip.get("giu0"); vi = ""
        if kq.dat or c["giu_duoi"] is not None and kq.tong >= c["giu_duoi"]: vi = "dat"
        elif g0 is not None and now - g0 >= c["giu_kich"]: vi = "het_gio"
        else:
            # Lấy cụm đang nằm. Lọc tại giờ kích sẽ bỏ mất quả sắp nổ trước kíp.
            vung, theo = n.td.vung_no([cs(n.ban.bong[i].o) for i in ids if i in n.ban.bong], now, n.suc)
            som = min((b[3] for b in n.td.bong if b[0] in theo and b[0] not in ids), default=None)
            if som is None: vi = "cum_mat"                                    # cụm đã nổ / không còn nối: không còn gì để chờ
            elif som - now < c["giu_du"]: vi = "cum_sap_no"
            elif c["giu_trong"] and self.tren_vung(vung, kq): vi = "dich_tren_vung"      # có máy không khiên đang đứng trên vùng: giữ thêm chỉ làm nó chắc chắn thoát -> kích ngay như cũ
        if not vi:
            if g0 is None: kip["giu0"] = now; kip["P_giu0"] = round(kq.tong, 2)
            return True
        kip["giu_xong"] = vi; kip["giu"] = 0.0 if g0 is None else round(now - g0, 3)
        if g0 is not None: m.sk("pro_cum_giu", gio=round(n.ban.mau.gio, 2), kq_giu=vi, giu=kip["giu"], P_dau=kip.get("P_giu0"), P_kich=round(kq.tong, 2), ly_do=kq.ly_do)
        return False

    def tren_vung(self, vung, kq):
        """có máy KHÔNG khiên / bất tử / nhốt sẵn mà thân đang chồng đủ diện tích dính (316 px²) lên vùng nổ không"""
        dt = nua_o.MAC_DINH["dt_dinh"]
        return any(d["id"] not in kq.vi and nua_o.chong(d["x"], d["y"], vung.intersection(nua_o.o_than(d["x"], d["y"]))) >= dt for d in self.m.nao.td.dich)

    def kq_kich_nhip(self, ids):
        """P lúc kích của nhịp này (dùng lại nếu giu() vừa tính)"""
        z = self.kq_kich
        return z[1] if z and z[0] == self.m.nao.now else self.m._xet_kich(ids)

    def ghi_kip(self):
        """khoá thêm cho pro_mon của cú kích: đòn cụm hay lẻ, số quả trong cụm lúc đặt, P đặt, quãng đã giữ"""
        kip = self.m.kip
        if not self.bat or not kip: return {}
        return dict(lap=kip.get("lap") or "le", n_cum=kip.get("cum", 0), P_luc_dat=kip.get("P_luc_dat"), giu=kip.get("giu", 0.0))

    # ---- 1c: chọn món theo P
    def _p_nhe(self, mon):
        """P của một món KHÁC nếu mở ngay nhịp này (chưa hỏi cửa an toàn: cửa do chính nhánh của món đó hỏi khi được thử) -> KQ | None (món không khả thi)"""
        m = self.m; n = m.nao; now = n.now; cua = n.cua; ts = m.ts; x, y, h, i0, suat, k, giua = self.a
        if m.con(mon) <= 0: return None
        if mon == "pin":
            if suat <= 0 or i0 in n.san.bong or cua.dinh or self.dang_boi: return None      # cú bồi không dùng Đinh (đòn nhiều bước, phải đứng ngay tâm túi)
            cx, cy = tam_px(i0); luot = ts["luot"]["bat"] and k <= 0 and not n._sat_noi()
            khien = max(abs(x - cx), abs(y - cy)) <= ts["lech_dinh"] and (k > ts["khien_can"] + 0.4 or m.khi.du_khien() and k <= 0 and now - m.khien_tay > m.dai_khien + 0.13) and now - m.khien_tay > (0 if k else ts["cach_dinh"])
            return m._xet_dinh(i0, 0.25 if luot else 0.3) if luot or khien else None
        if mon == "dart":
            if h is None or n.giu_h != h: return None
            z = m._qua_nem(i0, h)
            if z is None: return None
            b, d = z
            if b[3] - now < ts["nem_som"] or d < 2: return None
            t1, t2 = m.gio_nem(d); return m._xet("dart", [b[1]], now + min(t2, m.tr.tieu_muon(d)), now + t1, now + m.tr.c["tre"]["tieu_thay"])
        if not self._kip_duoc(i0, suat, giua): return None
        return self._p_kip(x, y, i0)[0]

    def _uu_tien(self, y, py, x, px, giet):
        """món y (P = py) có được thử TRƯỚC món x đang tới lượt (P = px) không"""
        d = py - px; lech = self.c["lech_p"]
        if d >= lech: return True
        if d <= -lech: return False
        if giet: return y == "pin"                                            # đòn GIẾT: Đinh trước
        return self.m.con(y) > self.m.con(x)                                  # đòn bào: món còn nhiều hơn (giờ còn lại như nhau)

    def hon(self, mon, kq):
        """món `mon` tới lượt và ĐÃ đạt (sắp hỏi cửa / sắp bấm). True = một món khác hơn nó đã mở đòn ngay nhịp này (kết quả để ở self.ra): món tới lượt phải thôi"""
        if not self.c["chon_p"] or self.dang_chon or kq is None or self.a is None: return False
        m = self.m; n = m.nao; he = self.c["he_p_dat"]; px = kq.tong * (he if mon == "remote" else 1.0); i = max(kq.P, key=kq.P.get) if kq.P else None; giet = i is not None and i in m._doc_dich()[2]; ung = []
        for y in ("pin", "remote", "dart"):
            if y == mon: continue
            ky = self._p_nhe(y)
            if ky is not None and ky.dat and self._uu_tien(y, ky.tong * (he if y == "remote" else 1.0), mon, px, giet): ung.append((ky.tong, y))
        if not ung: return False
        self.dang_chon = True
        try:
            for p, y in sorted(ung, reverse=True):
                r = self._thu(y)
                if r is not None or n.now - self.t_chon > 0.25: self.t_chon = n.now; m.sk("pro_cum_chon", gio=round(n.ban.mau.gio, 2), mon=mon, P_tong=round(kq.tong, 2), hon=y, P_hon=round(p, 2), giet=giet, bam=r is not None)
                if r is not None: self.ra = r; return True
        finally: self.dang_chon = False
        return False

    def _thu(self, mon):
        """thử mở đòn bằng món `mon` ngay nhịp này qua đúng nhánh sẵn có của nó (P + cửa an toàn của nhánh đó) -> (Space?, lý do) | None"""
        m = self.m; x, y, h, i0, suat, k, giua = self.a
        if mon == "remote" and self.c["kip_cum"]:
            r = self.mo_kip(x, y, h, i0, suat, giua)
            if r is not None: return r
        return m._mo(LOAI[mon], x, y, h, i0, suat, k, giua)

    # ---- 1b: chỗ ném cụm có bom địch
    def nem_dich(self, tt, ds, ids, uv):
        """ds = các chỗ ném (vong.Nem) mà quả đích là bom ĐỊCH. P trúng (cả chuỗi nổ lây, tính cho lúc mình tới nơi rồi ném) đạt ngưỡng thì thêm vào uv như chỗ ném bom mình"""
        if not self.m.ts.get("nem_bom_dich"): return
        m = self.m; n = m.nao; now = n.now; c = self.c; tre = m.tr.c["tre"]; dem = 0
        for v in sorted(ds, key=lambda v: v.toi):
            toi = v.toi - now
            if toi > c["nem_toi"] or dem >= c["nem_dich_max"]: break
            dem += 1; t1, t2 = m.gio_nem(v.d); kq = m._xet("dart", [v.bom], now + toi + min(t2, m.tr.tieu_muon(v.d)), now + toi + t1, now + toi + tre["tieu_thay"])
            if kq is None or not kq.dat: continue
            k = (v.dung, ids[v.bom])
            if k not in uv or kq.tong > uv[k][0]:
                if k not in uv and now - self.t_nem_sk.get(k, -9.0) > 1.0: self.t_nem_sk[k] = now; m.sk("pro_cum_nem", gio=round(n.ban.mau.gio, 2), o=v.bom, o_dung=v.dung, d=v.d, toi_s=round(toi, 2), P_tong=round(kq.tong, 2), keo_dich=self.keo_dich(n.td.vung_no([v.bom], now + 0.2, n.suc)[1]))      # cùng chỗ ném + cùng quả: 1 dòng mỗi giây (mỗi lượt tìm 0,12 s lại thấy lại)
                uv[k] = (kq.tong, v.h, v.toi + v.bay + v.som)

    # ---- 3: hụt chắc thì bồi
    def tui(self, o):
        """số ô địch ở ô o còn tới được (tia đang cháy là tường), đếm tới tui_max + 1"""
        td = self.m.nao.td; luoi = td.luoi; ob = td.o_bong; chay = td.chay; now = td.now; thay = {o}; hang = [o]; tran = self.c["tui_max"] + 1
        for a in hang:
            for _, j in BEN[a]:
                if j in thay or luoi[j] != "0" or j in ob or chay.get(j, 0.0) > now: continue
                thay.add(j); hang.append(j)
                if len(thay) >= tran: return len(thay)
        return len(thay)

    def soat_hut(self, now):
        """mỗi nhịp (MonDanh.doc, sau _kq_nhip): đòn vừa nổ mà HỤT CHẮC và máy hụt đang ở túi nhỏ cạnh tia -> mở cửa sổ bồi tới t_nổ + boi_han"""
        m = self.m; n = m.nao; c = self.c
        if self.boi and now > self.boi["han"] + 1.0: self.boi = None      # giữ thêm 1 s sau cửa sổ để cú kích của Bóng điều khiển bồi còn gắn được nhãn `boi`
        if self.boi and self.boi["da"] is None:
            # Khi đã mở cửa, một tia khác hoặc khiên vẫn có thể xuất hiện trước lúc bấm.
            con = m.hut_chac(self.boi["don"], c["boi_p"], c["boi_chat"])
            self.boi["ids"] = {i: s for i, s in self.boi["ids"].items() if i in con}
            if not self.boi["ids"]: self.boi = None
        for z in m.cho_kq:
            k = (z["t"], z["o"])
            if z["t_no"] is None or k in self.da_soat or now < z["t_no"] + c["boi_sau"]: continue
            self.da_soat.add(k)
            if z.get("boi") is not None or now > z["t_no"] + c["boi_han"]: continue      # cú bồi mà hụt thì không bồi tiếp
            sap = m.khi.sap_dinh(); vt = {d["id"]: o_cua(d["x"], d["y"]) for d in n.td.dich}
            tui = {i: self.tui(vt[i]) for i in m.hut_chac(z, c["boi_p"], c["boi_chat"]) if i in vt and i not in sap}; tui = {i: s for i, s in tui.items() if s <= c["tui_max"]}
            if not tui: continue
            self.boi = {"t_no": z["t_no"], "han": z["t_no"] + c["boi_han"], "ids": tui, "kieu": z["kieu"], "o": z["o"], "da": None, "don": z}
            m.sk("pro_boi_mo", gio=round(n.ban.mau.gio, 2), sau=round(now - z["t_no"], 3), kieu=z["kieu"], o=z["o"], tui=tui, P_may={i: round(z["P"].get(i, 0.0), 2) for i in tui}, trong_vung=sorted(i for i in tui if i in z["trong"]))

    def boi_mo(self, now):
        """đang trong cửa sổ bồi và chưa bồi cú nào"""
        b = self.boi
        return bool(self.c["boi"] and b and b["da"] is None and now <= b["han"])

    def boi_cam(self, mon, now):
        """MonDanh._bam hỏi: đang bấm NHỜ cửa sổ bồi (chưa đủ cach_don) thì P của chính máy hụt ở nhịp này phải đạt ngưỡng như một đòn mới; không đạt -> True (cấm bấm)"""
        if not self.dang_boi or mon not in LOAI: return False
        b = self.boi; m = self.m; z = self.kq_cuoi.get(mon); kq = z[1] if z and z[0] == now else None; giet = m._doc_dich()[2]
        if not b or kq is None or not any(kq.P.get(i, 0.0) >= m.tr.nguong(mon, i in giet) for i in b["ids"]): return True
        b["da"] = mon; n = m.nao; m.sk("pro_boi", gio=round(n.ban.mau.gio, 2), mon=mon, sau=round(now - b["t_no"], 3), P_tong=round(kq.tong, 2), P_may={i: round(kq.P.get(i, 0.0), 2) for i in b["ids"]}, kieu=b["kieu"]); return False

    def ghi_boi(self, kieu, now):
        """giây từ lúc đòn hụt nổ tới cú này nếu cú này là cú bồi (để gắn vào pro_mon / pro_mon_kq), không thì None"""
        b = self.boi
        return round(now - b["t_no"], 3) if b and b["da"] is not None and {"kip": "remote", "nem": "dart", "dinh": "pin"}.get(kieu) == b["da"] and now <= b["han"] + 1.0 else None
