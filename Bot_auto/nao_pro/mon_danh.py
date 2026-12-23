"""DÙNG MÓN TẤN CÔNG (người dùng 19/12/2026: dùng ngay, đổi kiểu liên tục). Không gửi phím: thêm tên món vào nao.bam, trả Space.

  kip   Bóng điều khiển kiểu NHANH: thả ở cuối cụm (tia chạm cụm) -> chạy ra khỏi tia -> Space kích ngay (~0,2-0,5 s). Space kích có thể ra bom thường.
  nem   Phi tiêu: ném vào cụm của MÌNH cho nổ nhanh từ xa. Tốc / tầm đo ngay từ bộ nhớ (0x7bd448); chưa đo thì chỉ ném khi đứng NGOÀI vùng nổ hoặc có khiên
  dinh  Khiên -> Đinh dưới chân -> bóng (nổ ngay), khi máy ở sát trong chỗ chật. Mỗi bước chờ bộ nhớ xác nhận
Chấm CHUNG một thang: p (tổng xác suất địch không kịp ra) + he_v * V (mức phủ vùng địch). Ngưỡng hạ dần khi món còn nhiều so với giờ còn lại, tăng khi đã xài nhanh.
"""
import struct
from giu_phim import PHIM_O
from dataclasses import replace as _dn_thay
from duong import BEN, VEC, buoc_tu, cs, o_, o_cua, tam_px, phu_nho
from kieu import COT, HANG, O_PX
from nguy import dien_tich_chong
from nap_mon import nap_mon
vong, _dn, di_dung = nap_mon("vong", "don_no", "di_dung")
import nua_o
from tinh_trung import TinhTrung
from lap_don import LapDon

MAT = {"Right": 0, "Left": 1, "Down": 2, "Up": 3}                  # trường `huong` (hướng mặt) của người trong bộ nhớ -> chỉ số hướng
KHIEN ={"shield": 2.97, "shieldplus": 2.97, "tshield": 4.97}      # giây che. Không chia cứng (người dùng 19/12): hết đường hoặc chủ động vào dame. Khiên đội (tshield) trước đây bị bỏ quên; Khiên Plus HLM36 không mang nữa
TEN = {"remote": "kip", "dart": "nem", "pin": "dinh", "khien": "khien"}


def k_(cua): return cua.khien_con()


class KhiNao:
    """PHẦN RIÊNG của não chuyên nghiệp: KHI NÀO ĐÁNG XẢ (ngưỡng, nhịp, chừa đồ, chỗ đáng đặt bẫy). Phần món HOẠT ĐỘNG thế nào (số đo, điều kiện, các bước, ăn / xịt) ở MonDanh: sẽ thay bằng ../mon/ dùng chung 2 não"""
    def __init__(self, mon): self.m = mon; self.ts = mon.ts

    def nguong(self, mon, luot=False):
        """điểm cần có để xài 1 cái: còn nhiều hơn phần giờ còn lại thì dễ tính hơn"""
        m = self.m; n = m.nao; gio = max(min(max(n.ban.mau.con or 1, 1) / 180.0, 1.0), 0.05); r = (m.con(mon) / m.so[mon]) / gio
        if mon == "pin" and not luot and n.cua.khien_con() <= 0: r = min(r, (m.con("khien") / m.so["khien"]) / gio)      # tốn kèm 1 khiên
        return min(self.ts["tran"], max(self.ts["san"], self.ts["co_so"][mon] / max(r, 0.2) ** self.ts["mu"])) * (1.25 if TEN[mon] == m.kieu_cu else 1.0)

    P = None      # BƯỚC 3 GÓI A: kết quả phép tính trúng dùng chung (tinh_trung.KQ) của đòn đang hỏi; MonDanh._hoi đặt trước khi gọi duoc / nem / dinh / dat_dinh rồi xoá ngay
    def _theo_p(self, mon):
        """công tắc trung.bat BẬT và đòn này có P -> False: P dưới ngưỡng, KHÔNG bấm | True: P đạt ngưỡng (KQ.dat), bấm | "boc": P đạt nhưng món này nằm trong trung.boc (P chỉ BỌC cách cũ: còn phải qua cả công thức cũ);
        None = chỉ hỏi cách cũ (công tắc tắt, hoặc phép tính không chạy được)"""
        if self.P is None or not self.m.tr.bat or mon in self.m.tr.c["chi_ghi"]: return None      # trung.chi_ghi: món chỉ GHI P, quyết định như cũ (công tắc riêng từng món)
        return False if not self.P.dat else "boc" if mon in self.m.tr.c["boc"] else True

    def duoc(self, mon, dg, luot=False):
        r = self._theo_p(mon)
        return r if isinstance(r, bool) else dg[0] + self.ts["he_v"] * min(dg[1], 1.5) >= self.nguong(mon, luot)

    def nem(self, dg):
        """Phi tiêu: phải có địch không kịp ra (p), KHÔNG ném chỉ vì phủ được nhiều ô: 12 lần ném 4 trận 19/12, 5 lần p ~0 và trúng 1 / 12 tuy bom nổ đúng giờ 11 / 12"""
        r = self._theo_p("dart")
        return r if isinstance(r, bool) else dg[0] >= self.ts["p_nem"] and self.duoc("dart", dg)

    def ranh(self, now): return now - self.m.t_danh >= (self.ts["cach_co_khien"] if self.m.nao.cua.khien_con() > 0.6 else self.ts["cach_don"])      # đang có khiên: đánh tiếp liền tay

    def dinh(self, dg, luot=False):      # luot: Đinh lướt không tốn khiên
        r = self._theo_p("pin")
        return r if isinstance(r, bool) else dg[0] >= self.ts["p_dinh"] and self.duoc("pin", dg, luot)

    def du_khien(self):
        """được BẬT khiên để đứng chịu tia Đinh không (chỉ Đinh hỏi: MonDanh._mo và LapDon._p_nhe). Công tắc mon.dinh_khong_khien (người dùng 22/12/2026: "kh dùng khiên để chịu dame như vậy phí khiên"): không bao giờ;
        Đinh chỉ còn kiểu LƯỚT, hoặc tận dụng khiên ĐANG bật sẵn vì việc khác (nhánh k > khien_can + 0,4, không hỏi hàm này).
        Tắt = như cũ: bộ 19/12 12:00 chỉ còn 2 Khiên + 1 Khiên đội nên chừa 1 cái để cứu mạng, ~40 s cuối thì xả hết"""
        if self.ts.get("dinh_khong_khien"): return False
        m = self.m; return m.con("khien") > (self.ts["chua_khien"] if (m.nao.ban.mau.con or 0) > self.ts["xa_khien"] else 0)

    def khien_lao(self, can, cho):
        """đáng bật khiên băng tia đi chạm không: can = giây phải đi, cho = giây tới nếu đợi đường an toàn (None: không có đường). Giết 1 máy đáng giá hơn mọi đòn khác"""
        dai = 4.97 if self.m.con("tshield") else 2.97; return can < dai - 0.5 and (cho is None or cho - can > 0.7) and self.m.con("khien") > 0

    def dat_dinh(self, dg):
        """đặt Đinh là chắc chắn thả: địch phải đang kẹt, trừ phần địch sắp dính quả khác (danh_gia đã bỏ địch đang khiên / bất tử)"""
        r = self._theo_p("pin")
        if isinstance(r, bool): return r                                      # phép tính trúng đã bỏ địch sắp dính quả khác (sap_dinh)
        n = self.m.nao; now = n.now; sap = set()
        for b in n.td.bong:
            if b[3] < now + 0.35: sap |= b[2]
        p = dg[0] * sum(o_cua(e["x"], e["y"]) not in sap for e in n.td.dich if e["id"] in dg[2]) / max(len(dg[2]), 1); return p >= self.ts["p_dinh"]

    def sap_dinh(self):
        """id các địch đang đứng trong ô sắp có tia của quả KHÁC (nổ trong 0,35 s): dính thì không phải công của Đinh, không tính vào P"""
        n = self.m.nao; now = n.now; sap = set()
        for b in n.td.bong:
            if b[3] < now + 0.35: sap |= b[2]
        return {e["id"] for e in n.td.dich if o_cua(e["x"], e["y"]) in sap} if sap else ()

    def bay(self, i0, loi):
        """(đáng đặt Bẫy chuột, đáng đặt Keo / Vỏ chuối) ở ô này: ô địch hay qua (lan_can cao), ít lối"""
        muc = self.m.nao.lan_can.get(i0, 0.0); c = self.ts["bay"]["muc"]; return muc >= c * 0.4, loi <= 2 and muc >= c or muc >= c * 2

    def tang_hinh(self, now):
        n = self.m.nao; return n.muon < self.ts["tang_hinh_muon"] and now > self.m.het_tang and n.ban.minh.bong >= 5 and n.ban.mau.con > 8


class MonDanh:
    def __init__(self, nao): self.nao = nao; self.ts = nao.tsp["mon"]; self.sk = nao.sk; self.tr = TinhTrung(nao.tsp); self.khi = KhiNao(self); self.toc_pt = None; self.tre_pt = None; self.ld = LapDon(self); self.xoa()      # ld: bộ lập đòn "cụm + kíp" (bước 3 gói B; công tắc ở khối "cum" của JSON, tắt hết = như trước)

    def xoa(self):
        self.ld.xoa()
        self.cho_gui = self.cho_space = None
        self.cho_bom_kich = []
        self.xet_pin = None
        self.tia_cho = {}
        self.tia_da_doc = None
        self.khoa_dinh = -9.0; self.dl = _dn.Dinh(); self.dl.goc = _dn.GOC if self.ts.get("luot_goc") else None; self.dl.doi_nhip = tuple(self.ts["luot_doi_nhip_han"]) if self.ts.get("luot_doi_nhip") else None; self.t_thu_luot = -9.0; self.vi_luot = ""; self.t_mon = {}; self.hut = {}; self.so = {"remote": 3, "dart": 3, "pin": 3, "khien": 3}; self.kip = None; self.t_kich = -9.0; self.buoc = None; self.t = 0.0; self.o = None; self.t_danh = -9.0; self.cho_nem = None; self.dinh_cu = set(); self.khien_tay = -9.0; self.luot = 0; self.kieu_cu = ""; self.da_dung = {}; self.t_bay = -9.0; self.cho_bay = None; self.o_bay = {}; self.het_tang = -9.0; self.hb = 0; self.dinh_bay = {}; self.t_mo_xong = -9.0; self.n_o_bay = True; self.nem_bo = None
        self.t_nem_bo = {}; self.nho_nem = {}; self._nem_uv = {}; self.t_tim_nem = -9.0
        self.nl = self.kl = self.dung = None; self.t_nl_bo = {}; self.nl_khong = None; self.theo = []      # gói C: đòn ném lệch / kích lệch đang làm, đang đứng lệch chờ nổ, các cú đang theo dõi kết quả
        self.dinh_sot = {}; self.don_o = None; self.don_t = -9.0; self.vi_don = ""; self.pw_may = {}; self._n_tb = 0; self.vi_loi = ""      # Đinh MÌNH đã bấm mà đòn bỏ dở, còn nằm sàn {ô: [giờ, đã thấy trên sàn]}; ô / giờ mở lướt dọn (công tắc mon.dinh_don)
        self.xet = {}; self.cho_kq = []; self._dd = None; self.kq_nem = None; self.xet_loi = False      # bước 3 gói A: các lần XÉT đang gộp (theo món), các cú đã bấm đang chờ kết quả thật, số địch của nhịp (nhớ), P của cú ném đang xét

    # ---- BƯỚC 3 GÓI A (21/12/2026): PHÉP TÍNH TRÚNG dùng chung cho Đinh / Phi tiêu / Bóng điều khiển (tinh_trung.py) + ghi mỗi lần xét + kết quả thật từng địch
    def _doc_dich(self):
        """số về địch cho phép tính trúng, nhớ trong nhịp: {id: (giờ hết khiên / bất tử, loại)} theo cờ + khien_ms trong bộ nhớ, id đã hết Kim (đòn GIẾT), giây phản xạ từng địch, [(id, x, y)] đang bị nhốt sẵn"""
        n = self.nao; now = n.now
        if self._dd and self._dd[0] == now: return self._dd
        mien = {}; giet = set(); px = {}; nhot = []; dt = n.dich_tt; het = n.tsp["cham"]["het_kim"]; loai = n.tsp.get("doi_thu")
        for q in n.s_tho.get("nguoi") or ():
            if q.get("minh") or not q.get("song", 1): continue
            i = q["id"]; z = dt.get(i) or {}
            if q.get("nhot"): nhot.append((i, q["x2"], q["y2"])); continue
            if q.get("khien"): mien[i] = (max(now + max((q.get("khien_ms") or 0) / 1000.0, 0.3), z.get("kt", 0.0)), "khien")      # khien_ms: đồng hồ khiên đọc từ bộ nhớ (Khiên đội 4,97 s: mốc cũ 2,97 s kể từ lúc thấy bật là thiếu)
            elif q.get("bat_tu"): mien[i] = (max(z.get("bt", 0.0), now + 0.3), "bat_tu")
            if z.get("cuu", 0) >= het: giet.add(i)
            px[i] = self.tr.phan_xa(q.get("ten"), loai == "may" or loai != "nguoi" and str(q.get("ma") or "").startswith("N"))
        self._dd = (now, mien, giet, px, nhot); return self._dd

    def _xet(self, mon, cac_o, t_no, t_som, t_thay, suc=2, chan=(), bo=()):
        """P trúng của một đòn món đang xét -> tinh_trung.KQ | None (phép tính không chạy được: ghi pro_xet_loi một lần, quyết định về cách cũ)"""
        try:
            _, mien, giet, px, nhot = self._doc_dich(); kq = self.tr.tinh(self.nao.td, mon, cac_o, t_no, t_som, t_thay, suc, mien, chan, bo, giet, px, nhot)
            if self.ld.bat: self.ld.kq_cuoi[mon] = (self.nao.now, kq)      # gói B: P mới nhất của từng món trong nhịp (cú bồi hỏi lại ở _bam)
            return kq
        except Exception as e:                                                # não đang trong trận: không để một lỗi của phần mới làm văng nhịp
            if not self.xet_loi: self.xet_loi = True; self.sk("pro_xet_loi", mon=mon, loi=repr(e)[:200])
            return None

    def _xet_dinh(self, o, sau, bo=()):
        """Đinh: bom lên Đinh sau `sau` giây nữa (mốc cũ của từng bước) -> KQ. Nổ MUỘN = mốc cũ + (dinh_muon - 0,065); địch chỉ thấy lúc bom hiện trên Đinh (dinh_thay giây trước nổ)"""
        now = self.nao.now; tre = self.tr.c["tre"]; t = now + sau + tre["dinh_muon"] - 0.065
        return self._xet("pin", [o], t, now + sau + tre["dinh_som"] - 0.065, t - tre["dinh_thay"], self.nao.suc, (o,), bo)

    def _xet_kich(self, ids):
        """P lúc bấm KÍCH Bóng điều khiển (để ghi + chấm; món đã tiêu từ lúc đặt nên vẫn kích ngay khi cửa cho như cũ): địch thấy từ lúc HỘP HIỆN, nổ muộn kich_muon sau Space"""
        n = self.nao; now = n.now; tre = self.tr.c["tre"]
        return self._xet("remote", [cs(n.ban.bong[i].o) for i in ids if i in n.ban.bong], now + tre["kich_muon"], now + tre["kich_som"], self.kip["hien"] if self.kip else now)

    def _hoi(self, ham, kq, *a, **kw):
        """hỏi KhiNao (duoc / nem / dinh / dat_dinh) kèm P của đòn: công tắc trung.bat bật thì nó trả theo P, tắt thì theo cách cũ"""
        self.khi.P = kq
        try: return ham(*a, **kw)
        finally: self.khi.P = None

    def _ghi_xet(self, mon, o, kq, ly_do, bam=False, p_cu=None):
        """một lần XÉT đòn món (kể cả không bấm). Các nhịp liên tiếp cùng món + cùng ô gộp thành MỘT dòng pro_xet_mon: giữ P của nhịp cao nhất, lý do của nhịp cuối, có bấm không.
        ly_do: "" (đạt, đã / sắp bấm) | p_thap | dich_khien | khong_dich | cua_bac (cửa an toàn của mình bác) | cach_cu (công tắc tắt, cách cũ bác) | phim | thieu_mon"""
        if kq is None or (kq.tong < 0.05 and not kq.vi and not bam): return      # không có địch nào đáng kể trong tầm: không phải một lần xét
        n = self.nao; now = n.now; z = self.xet.get(mon)
        if z and (z["o"] != o or now - z["t1"] > self.tr.c["gom"]): self._xa_xet(mon); z = None
        if z is None: z = self.xet[mon] = {"o": o, "t0": now, "gio": round(n.ban.mau.gio, 2), "n": 0, "kq": None, "p_cu": None, "bam": False, "dat": 0}
        z["n"] += 1; z["t1"] = now; z["ly_do"] = ly_do; z["dat"] += kq.dat
        if kq.tong >= z.get("tong_cao", -1.0):
            z.update(tong_cao=kq.tong, ly_do_cao=ly_do, t_dinh=now)
        if z["kq"] is None or kq.tong >= z["kq"].tong or bam: z["kq"] = kq; z["p_cu"] = p_cu; z["t_cao"] = now
        if bam: z["bam"] = True; z["ly_do"] = ""; self._xa_xet(mon)

    def _xa_xet(self, mon=None, now=None):
        """ghi các lần xét đã ngừng (mon = None: mọi món đã quá `gom` giây không xét tiếp)"""
        for m in ([mon] if mon else list(self.xet)):
            z = self.xet.get(m)
            if z is None or (mon is None and now - z["t1"] <= self.tr.c["gom"]): continue
            del self.xet[m]; kq = z["kq"]
            self.sk("pro_xet_mon", mon=m, o=z["o"], gio=z["gio"], dai=round(z["t1"] - z["t0"], 3), n=z["n"], n_dat=z["dat"], bam=z["bam"], ly_do=z["ly_do"], p_cu=None if z["p_cu"] is None else round(z["p_cu"], 2), luc_cao=round(z["t_cao"] - z["t0"], 3), bat=self.tr.bat,
                    ly_do_cao=z["ly_do_cao"], tong_cao=round(z["tong_cao"], 2), luc_dinh=round(z["t_dinh"] - z["t0"], 3), **kq.ghi())

    def _tia_song(self):
        """Khoá tia thật theo ô, loại và hướng. Byte 0x31 khác 0 là tia chưa tới."""
        n = self.nao; tho = (getattr(n, "s_tho", {}).get("tho") or {}).get("tia") or ()
        song = {}
        for k, a in enumerate(getattr(n.ban, "tia", ())):
            if a.con <= 0.25: continue
            if k < len(tho) and len(tho[k]) > 0x31:
                if tho[k][0x31]: continue
            elif self.tia_cho.get((a.c, a.r, a.loai, a.huong)): continue
            song[cs((a.c, a.r)), a.loai, a.huong] = a.con
        return song

    def _kq_mo(self, kieu, now, o, ids, kq):
        """Theo đúng ID quả bị kích. Đinh thường nổ giữa hai mẫu, chỉ thấy tâm mới."""
        n = self.nao
        self.cho_kq.append(dict(kieu=kieu, t=now, gio=round(n.ban.mau.gio, 2), o=o, suc=n.suc,
                                ids=tuple(i for i in ids if i is not None), P=dict(kq.P) if kq else {},
                                vi=dict(kq.vi) if kq else {}, tong=kq.tong if kq else None,
                                cu={e.id: (e.nhot, e.khien, e.bat_tu) for e in n.ban.may},
                                tia_cu=self._tia_song(), tia={}, tam={}, nguon=set(), trong=set(), cung_mau=set(),
                                tranh=set(), dang_trong=set(),
                                kq={e.id: "dang_nhot" for e in n.ban.may if e.nhot}, t_no=None))

    def _tia_don(self, z, now, song):
        """Tâm cùng đợt chỉ thuộc chuỗi khi nối được từ gốc. Ghép thân tia theo hướng và giờ lan."""
        ban = self.nao.ban
        for k, con in song.items():
            if k not in z["tia_cu"] or con > z["tia_cu"][k] + 0.05: z["tia"][k] = now
        z["tia_cu"] = song
        # Mất ID chưa chứng minh quả đã nổ. Tâm mới và ID mất có thể
        # hiện ở hai mẫu liền nhau, theo cả hai thứ tự.
        for (o, loai, h), t in z["tia"].items():
            if loai or t != now: continue
            b = next((b for b in ban.bong.values() if b.mat and b.t_mat is not None and cs(b.o) == o and abs(b.t_mat - t) <= 0.05), None)
            suc = (b and b.pw) or (z["suc"] if o == z["o"] and z["kieu"] == "dinh" else 14)
            luoi = (b and b.luoi_no) or ban.luoi_truoc or ban.luoi
            z["tam"][o] = (t, phu_nho(luoi, o, min(suc, 14))[0])
            if z["kieu"] == "dinh" and o == z["o"] and z["t_no"] is None and now - z["t"] <= 0.4:
                z["nguon"].add(o); z["t_no"] = now
        for i in z["ids"]:
            b = ban.bong.get(i)
            if not (b and b.mat and b.t_mat is not None and b.t_mat >= z["t"]): continue
            o = cs(b.o)
            if o not in z["tam"]: continue
            t = z["tam"][o][0]
            if abs(t - b.t_mat) <= 0.05 and (z["t_no"] is None or abs(t - z["t_no"]) <= 0.05):
                z["nguon"].add(o)
                z["t_no"] = t if z["t_no"] is None else min(t, z["t_no"])
        if z["t_no"] is None: return set(), set()
        hang = list(z["nguon"])
        for o in hang:
            for j, (t, _) in z["tam"].items():
                if j not in z["nguon"] and 0 <= t - z["tam"][o][0] <= 0.05 and j in z["tam"][o][1]:
                    z["nguon"].add(j); hang.append(j)

        # Giữ cả hai nguồn nếu cùng ô có tia của hai cụm. Mỗi nguồn
        # chỉ được cộng diện tích ô đó một lần, kể cả khi có nhiều hướng.
        vung, khac = set(), set()
        for k in song:
            j, loai, h = k
            if not loai:
                (vung if j in z["nguon"] else khac).add(j)
                continue
            if k not in z["tia"] or h not in (0, 1, 2, 3):
                khac.add(j); continue
            dc, dr = ((-1, 0), (0, -1), (1, 0), (0, 1))[h]
            khop = False
            for o, (t, phu) in z["tam"].items():
                if j not in phu: continue
                dx, dy = j % COT - o % COT, j // COT - o // COT
                d = abs(dx) + abs(dy)
                dt = z["tia"][k] - t
                if d and dt >= 0 and (dx, dy) == (d * dc, d * dr) and abs(dt - (d-1) * self.tr.c["lan_tia"]) <= 0.15:
                    (vung if o in z["nguon"] else khac).add(j)
                    khop = True
            if not khop: khac.add(j)
        return vung, khac

    def _kq_nhip(self, now):
        """Chỉ nhận chuyển cờ khi thân máy đang trúng tia của đòn, từ mẫu nổ thật trở đi."""
        n = self.nao; may = n.ban.may; het = not n.ban.trong_tran or n.ban.xong
        song = self._tia_song()
        for z in self.cho_kq[:]:
            vung, khac = self._tia_don(z, now, song)
            z["dang_trong"].clear()
            han = z["t_no"] + self.tr.c["kq_sau"] if z["t_no"] is not None else z["t"] + (0.4 if z["kieu"] == "dinh" else 1.2)
            for e in may:
                cu = z["cu"].get(e.id)
                if cu is None: continue
                z["cu"][e.id] = (e.nhot, e.khien, e.bat_tu)
                if z["kq"].get(e.id) in ("nhot", "mat_khien", "dang_nhot", "nhot_truoc_no"): continue
                than = set(nua_o.o_than(e.x2, e.y2)) if vung and now <= han else set()
                nguong = nua_o.MAC_DINH["dt_dinh"]
                cham = than & vung
                trung = nua_o.chong(e.x2, e.y2, cham) >= nguong
                if cham: z["dang_trong"].add(e.id)
                if trung: z["trong"].add(e.id)
                if cu[0]: continue
                # Một nguồn khác tự đủ gây dính, hoặc phải cộng hai nguồn
                # mới đủ. Không gán riêng biến cố cho đòn đang chấm.
                if cham and than & khac and nua_o.chong(e.x2, e.y2, than & (khac if trung else khac | vung)) >= nguong:
                    z["tranh"].add(e.id)
                if e.id in z["tranh"]:
                    z["kq"].setdefault(e.id, "khong_ro")
                elif z["kq"].get(e.id) == "khong_ro": continue
                elif trung and (cu[1] or cu[2]):
                    z["kq"][e.id] = "gap_khien"
                elif trung and (e.nhot or e.khien and not cu[1]):
                    z["kq"][e.id] = "nhot" if e.nhot else "mat_khien"
                    if now == z["t_no"]: z["cung_mau"].add(e.id)
                elif e.nhot and z["t_no"] is None:
                    # Cờ mới bật sau bấm. Chưa có bằng chứng đòn này gây nhốt.
                    z["kq"][e.id] = "nhot_truoc_no"
                elif (z["t_no"] is None or now == z["t_no"] or trung) and (e.khien or e.bat_tu):
                    z["kq"].setdefault(e.id, "gap_khien")
                elif e.nhot or e.khien or e.bat_tu:
                    z["kq"].setdefault(e.id, "khong_ro")
            if not het and now < han: continue
            self.cho_kq.remove(z)
            xem = set(z["P"]) | set(z["vi"]) | z["trong"] | z["tranh"]
            hut = self.hut_chac(z) if now >= han else []
            kq = {i: z["kq"].get(i, "thoat" if i in hut else "khong_ro") for i in xem}
            if z["t_no"] is None:
                for i in kq:
                    if kq[i] == "nhot_truoc_no": kq[i] = "nhot_khong_ro"
            self.sk("pro_mon_kq", kieu=z["kieu"], o=z["o"], gio=z["gio"], no=z["t_no"] is not None, no_sau=None if z["t_no"] is None else round(z["t_no"] - z["t"], 3), P={i: round(p, 2) for i, p in z["P"].items()}, tong=None if z["tong"] is None else round(z["tong"], 2),
                    kq=kq, trung=sum(k in ("nhot", "mat_khien") for k in kq.values()), trong_vung=sorted(z["trong"]),
                    nguon=sorted(z["nguon"]), cung_mau=sorted(z["cung_mau"]), tranh_nguon=sorted(z["tranh"]),
                    hut_chac=sorted(hut), **({} if z.get("boi") is None else {"boi": z["boi"]}))

    def hut_chac(self, z, p_min=0.5, chat=False):
        """GÓI B việc 3: id các máy HỤT CHẮC của đòn z (một mục của cho_kq) tính tới nhịp này: đã thấy nổ đúng tâm của đòn, máy được nhắm (P lúc bấm >= p_min) hoặc từng nằm trên tia sống của đòn,
        KHÔNG có nhãn nào (nhot / mat_khien / gap_khien / nhot_truoc_no / dang_nhot = không phải hụt chắc), và lúc này không nhốt / khiên / bất tử. `trung == 0` chưa đủ để coi là hụt (Codex soi cf33657)"""
        if z["t_no"] is None or not z["nguon"]: return []
        # Phần ghi chạy trước _dich cập nhật số lần tự cứu. Chỉ đọc cờ của
        # mẫu hiện tại, không làm nóng bộ nhớ _dd dành cho quyết định.
        # chat = True: chỉ nhận máy TỪNG nằm trên tia sống của đòn (khoá trong_vung) mà không đổi cờ; False: nhận cả máy được nhắm (P >= p_min) đã né ra trước khi tia tới
        return [e.id for e in self.nao.ban.may
                if e.id in z["cu"] and e.id not in z["dang_trong"] and e.id not in z["tranh"]
                and z["kq"].get(e.id) is None and (e.id in z["trong"] or not chat and z["P"].get(e.id, 0.0) >= p_min)
                and e.song and not (e.guc or e.nhot or e.khien or e.bat_tu)]

    # ---- đồ ----
    def con(self, mon):
        if mon == "khien": return sum(self.con(m) for m in KHIEN)
        if mon == "pin" and self.nao.now < self.khoa_dinh: return 0           # đòn lướt vừa bỏ dở khi chưa bấm Đinh (mon.luot_khoa_rieng): coi như chưa có Đinh để dùng, cả bộ chọn món (lap_don) cũng vậy
        return 0 if self.hut.get(mon, 0) >= 3 else self.nao.con(mon, True)

    def _bam_khien(self, now, dai=False):
        """bật 1 khiên; dai: việc cần che lâu (chuỗi Đinh, băng tia đi chạm) -> Khiên đội 5 s trước; cứu nguy -> khiên ngắn trước"""
        m = next((m for m in sorted(KHIEN, key=lambda m: (self.hut.get(m, 0), -KHIEN[m] if dai else KHIEN[m])) if self._bam(m, now)), None)
        if m: self.khien_tay = now; self.dai_khien = KHIEN[m]
        return m is not None
    dai_khien = 2.97

    def lao(self, n, i, i0, t):
        """địch n nằm ở ô i đã hết đồ cứu, đường an toàn bị tia chắn (t = giờ tới an toàn | None): bật khiên rồi băng thẳng qua tia để chạm"""
        nao = self.nao; now = nao.now; b = buoc_tu(nao.san, [i0], 30).get(i)
        if b is None or self.buoc or self.kip or now - self.khien_tay < 0.6 or now - self.t_lao < 2.0: return
        can = b * O_PX / nao.san.v + 0.25; k = self.khi.khien_lao(can, None if t is None else t - now) and can < nao._han_cuu(n) + 0.1      # máy khác tới cứu trước thì phí khiên (150437 giây 51,95)
        if k and self._bam_khien(now, can > 2.2): self.t_lao = now; self.sk("pro_khien_lao", ai=n.ten, can=round(can, 2), cho=None if t is None else round(t - now, 2), gio=round(nao.ban.mau.gio, 2))
    t_lao = -9.0

    def _bam(self, mon, now, *, nem=None):
        if self.nao.mo_bang: return False                                 # bảng V đang mở: phím bị nuốt (19/12 trận 105248 giây 43,9: mất 1 lần mở đòn Đinh)
        if self.con(mon) <= 0 or now - self.t_mon.get(mon, -9) < self.ts["nghi_mon"] or now - max(self.t_mon.values(), default=-9) < self.ts["cach_bam"]: return False
        # Chốt cuối trước khi xếp phím, chưa ghi giờ dùng hay trừ món.
        if mon == "dart" and not self.ts.get("nem_bom_dich"):
            if not nem or not self._dung_qua_nem(*nem) or not self._duong_nem_con(*nem):
                if self.nl: self._nl_bo("doi_qua")
                return False
        if self.ld.dang_boi and self.ld.boi_cam(mon, now): return False      # gói B việc 3: cú bồi (chưa đủ cach_don) chỉ bấm khi P của chính máy vừa hụt đạt ngưỡng như một đòn mới
        if mon in ("remote", "dart"):
            self.cho_gui = (mon, now, PHIM_O[self.nao.o_do.index(mon) + 1])
        if mon == "pin" and self.xet_pin and self.xet_pin[0] == now:
            _, o, kq, luot = self.xet_pin
            if kq is not None:
                self.sk("pro_dinh_dat", gio=round(self.nao.ban.mau.gio, 3), o=o, luot=luot, P_dat=kq.dat, **kq.ghi())
        self.t_mon[mon] = now; self.nao.bam.append(mon); self.da_dung[mon] = self.da_dung.get(mon, 0) + 1; return True

    def gio_gui(self, now):
        """Nhịp sau khi bấm. DieuKhien._nhap lưu giờ ngay sau xuống phím + thời gian giữ.
        Hai món nhanh chỉ dùng ô 1–8. Phát lại không có phím thật nên dùng giờ mô phỏng."""
        n = self.nao
        dk = getattr(getattr(n.sk, "__self__", None), "dk", None)
        gui, space = self.cho_gui, self.cho_space
        self.cho_gui = self.cho_space = None
        if getattr(dk, "p", None) is None: return
        if gui:
            mon, mau, ma = gui
            # Đứt mẫu, phím đã nhả thì chờ đủ từ mẫu mới, không đoán lùi.
            t = max((t - 0.06 for t, k in dk.t_len if k == ma and t - 0.06 >= mau), default=now)
            if mon == "remote" and self.kip and self.ts.get("kich_sau_dat"):
                self.kip["bam"] = t
            if mon == "dart":
                if self.ts.get("giu_mat_chac") and n.giu_mat[0] > mau:
                    n.giu_mat = (t + self.ts["giu_mat"], *n.giu_mat[1:])
                for z in self.theo:
                    if z["kieu"] == "nem" and z["t"] == mau: z["t"] = z["t_truoc"] = t
        if space:
            z, mau = space
            t = next((t - 0.05 for t, k in dk.t_len if k == 49 and t - 0.05 >= mau), None)
            if t is not None:
                z["kich"][-1] = round(t - z["t"], 5)
                if self.cho_bom_kich and self.cho_bom_kich[-1]["mau"] == mau:
                    self.cho_bom_kich[-1]["gui"] = t

    def ghi(self, now, kieu, dg, o, no, kq=None, ids=(), **kw):
        """kq = P của phép tính trúng lúc BẤM (Đinh: tính ngay ở đây); ids = id các quả bị kích (để biết lúc nổ thật)"""
        n = self.nao; self.kieu_cu = kieu; self.t_danh = now; n.kieu_cu = kieu; n.hang.clear(); n.nho.clear()
        if kieu == "dinh" and o == self.don_o and now - self.don_t < 3.0: kw["don"] = True; self.don_o = None      # Space lướt DỌN Đinh sót (mon.dinh_don): không phải đòn nhắm địch, bảng món tách riêng
        if kq is None and kieu == "dinh": kq = self._xet_dinh(o, 0.065); self._ghi_xet("pin", o, kq, "", True, dg[0])
        if kq is not None: kw.update(P={i: round(p, 2) for i, p in kq.P.items()}, P_tong=round(kq.tong, 2), P_vi=dict(kq.vi), P_dat=kq.dat)
        boi = self.ld.ghi_boi(kieu, now) if self.ld.boi else None
        if boi is not None: kw["boi"] = boi                                   # gói B việc 3: cú này là cú BỒI, bấm `boi` giây sau lúc đòn hụt nổ
        self.sk("pro_mon", kieu=kieu, o=o, gio=round(n.ban.mau.gio, 2), p=round(dg[0], 2), v=round(dg[1], 2), nham=dg[2], cum=dg[3], vung=sorted(dg[4]), no=round(no - now, 2), **kw)
        self._kq_mo(kieu, now, o, ids, kq)
        if boi is not None: self.cho_kq[-1]["boi"] = boi

    # ---- ĐINH LƯỚT (phần món: ../mon/don_no.Dinh; duyệt sống: cua_pro.duyet_luot; NaoPro._nhip_luot giữ phím) ----
    def _tt_luot(self, suat):
        n = self.nao; tt = n._tt_chung(suat); return _dn_thay(tt, tui=n.tui, cho_space=frozenset(c[0] for c in n.cua.cho), xa_minh=frozenset(cs(n.ban.bong[i].o) for i in n.cua.xa if i in n.ban.bong))

    def duyet_luot(self, tt, o, h, cho=None):
        """cửa duyệt đường lướt hướng h. Công tắc mon.dinh_doi_huong: Đinh của đòn đang làm ĐÃ BẤM (hoặc đã nằm sàn) mà hướng h bị bác (125856 giây 56,83: máy thả bom vào ô bên ngay lúc Đinh hiện,
        đứng chờ 1,3 s rồi bỏ, Đinh nằm sàn tới hết trận) thì thử hướng kia: xet_luot + cửa cùng duyệt thì đổi hướng của đòn"""
        r = self._duyet_luot(tt, o, h, cho); d = self.dl; self._tt_l = tt      # canh_luot (gọi ngay sau ở nao_pro._nhip_luot) dùng lại tình thế này
        if r[0] or not self.ts.get("dinh_doi_huong") or not (d.dang and d.dang != "luot_ra" and d.o == o and d.h == h and (d.t_pin is not None or o in self.nao.cua.dinh)): return r
        x = d.xet_luot(tt, o, (h,))
        if not x.duoc: return r
        r2 = self._duyet_luot(tt, o, x.h, cho)
        if not r2[0]: return r
        d.doi_huong(x.h); self.sk("pro_luot_doi_huong", o=o, h_cu=h, h=x.h, vi_cu=r[1], gio=round(self.nao.ban.mau.gio, 2)); return r2

    def _duyet_luot(self, tt, o, h, cho=None):
        n = self.nao; vao, ngang, cuoi = self.dl.diem_luot(o, h); dy = tt.y - tam_px(o)[1]; L = _dn.LUOT; co = o in n.cua.dinh
        if self.dl.goc:                                                      # ĐINH GÓC (mon.luot_goc)
            if cho is None: cho = (0.0 if self.dl.o_goc((tt.x - tam_px(o)[0]) * (1 if h == 0 else -1), dy) else 0.02) if co else max(0.1 - (n.now - self.dl.t_pin), 0.02) if self.dl.dang and self.dl.t_pin else 0.12
            return n.cua.duyet_goc(n.ban.minh.x, n.ban.minh.y, o, vao, ngang, cuoi, cho, self.dl.goc["giu"], self.ts.get("dinh_som_nhat", 0.012))
        if cho is None: cho = 0.0 if co and _dn.dy_du(tt.v)[0] <= dy <= _dn.dy_du(tt.v)[1] else 0.02 if co else max(0.1 - (n.now - self.dl.t_pin), 0.02) if self.dl.dang and self.dl.t_pin else 0.1
        return n.cua.duyet_luot(n.ban.minh.x, n.ban.minh.y, o, h, vao, ngang, cuoi, _dn.nguong_luot(tt.v, dy if cho <= 0 else L["dy"]), cho)

    def mo_luot(self, i0, suat):
        """mở đòn Đinh lướt ngay tại ô đang đứng: máy đang kẹt trong tia + có đường lướt sống -> bool"""
        n = self.nao; now = n.now
        if now - self.t_thu_luot < self.ts["luot"]["nghi"]: return False
        self.t_thu_luot = now; dg = n.td.danh_gia([i0], now + (0.35 if self.dl.goc else 0.25), 0.1, n.suc); kq = self._xet_dinh(i0, 0.35 if self.dl.goc else 0.25)
        if not self._hoi(self.khi.dinh, kq, dg, True): self._ghi_xet("pin", i0, kq, kq and kq.ly_do or "cach_cu", False, dg[0]); return False
        if self.ld.hon("pin", kq): return False                               # gói B việc 1c: món khác P cao hơn đã mở đòn ở nhịp này (kết quả ở ld.ra)
        tt = self._tt_luot(suat); x = self.dl.xet_luot(tt, i0); vi = x.ly_do
        if x.duoc:
            ok, vi = self.duyet_luot(tt, i0, x.h)
            if not ok:                                                        # hướng này cửa bác: thử hướng kia
                x2 = self.dl.xet_luot(tt, i0, (x.h,))
                if x2.duoc: x = x2; ok, vi = self.duyet_luot(tt, i0, x.h)
        if not x.duoc or not ok:
            if vi != self.vi_luot: self.vi_luot = vi; self.sk("pro_luot_khong", vi=vi, o=i0, gio=round(n.ban.mau.gio, 2), p=round(dg[0], 2))
            self._ghi_xet("pin", i0, kq, "cua_bac", False, dg[0]); return False
        self.vi_luot = ""; self.dl.mo_luot(tt, x.h); self.dg = dg; self._ghi_xet("pin", i0, kq, "", False, dg[0])
        self.sk("pro_luot_mo", o=i0, h=x.h, gio=round(n.ban.mau.gio, 2), p=round(dg[0], 2), toc=round(tt.v), lech=(round(tt.x - tam_px(i0)[0], 1), round(tt.y - tam_px(i0)[1], 1)), P=kq and round(kq.tong, 2)); return True

    def canh_luot(self, o):
        """Đinh lướt: canh máy TRƯỚC khi đặt Đinh (đặt rồi là phải nổ) -> còn đáng đặt không. NaoPro._nhip_luot gọi mỗi nhịp tới khi Đinh được bấm"""
        n = self.nao; dg = n.td.danh_gia([o], n.now + 0.2, 0.1, n.suc); kq = self._xet_dinh(o, 0.2, self.khi.sap_dinh()); r = self._hoi(self.khi.dat_dinh, kq, dg)
        self.xet_pin = (n.now, o, kq, True)
        self._ghi_xet("pin", o, kq, "" if r else kq and kq.ly_do or "cach_cu", False, dg[0])
        if r and self.dl.goc and self.dl.dang and getattr(self, "_tt_l", None) is not None and not self.dl.xet_luot(self._tt_l, o, (1 - self.dl.h,)).duoc: return False      # lối đang nhắm vừa có bẫy / bom / máy: chưa bấm Đinh (soi 22/12 #6a)
        if r and self.ts.get("dinh_loi_chac") and self.dl.dang and self.dl.o == o and self.dl.t_pin is None and getattr(self, "_tt_l", None) is not None:
            ok, vi = self._loi_chac(self._tt_l, o, self.dl.h)
            if not ok:
                if vi != self.vi_loi: self.vi_loi = vi; self.sk("pro_luot_loi_chua_chac", o=o, h=self.dl.h, vi=vi, gio=round(n.ban.mau.gio, 2))
                return False
            self.vi_loi = ""
        return r

    def _loi_chac(self, tt, o, h):
        """CHẮC LỐI TRƯỚC KHI BẤM ĐINH (công tắc mon.dinh_loi_chac; người dùng 22/12: 'phải tìm cách fix chứ sao lại hụt để sót đinh'). Đã bấm là Đinh nằm sàn nếu không Space được.
        Được bấm khi: (1) hướng kia cũng là lối sống (xet_luot + cửa duyet_luot) = lối dự phòng, đòn đổi hướng được (dinh_doi_huong); hoặc (2) không máy nào kịp vào ô bên / ô chéo
        của hướng chạy trong dinh_chan_s giây (máy thả bom chắn: 125856 g56,79 máy cách ô bên 4 px thả bom 113 đúng lúc Đinh hiện) -> (được, lý do)"""
        x = self.dl.xet_luot(tt, o, (h,))
        if x.duoc and self._duyet_luot(tt, o, x.h)[0]: return True, ""
        n_ = dict(BEN[o]).get(h)
        if n_ is None: return False, "khong_ben"
        han = self.ts.get("dinh_chan_s", 0.4)
        for e in self.nao.td.dich:
            for j in (n_, n_ + 15):
                dc, dr = abs(e["x"] / O_PX - j % COT - 0.5), abs(e["y"] / O_PX - j // COT - 0.5)
                px = max(0.0, max(0.0, dc * O_PX - O_PX / 2) + max(0.0, dr * O_PX - O_PX / 2) - 4.0)
                if px / max(e["v"], 60.0) <= han: return False, "may_chan_" + ("ben" if j == n_ else "cheo")
        return True, ""

    def _don_dinh(self, i0, suat):
        """DỌN ĐINH SÓT (công tắc mon.dinh_don): đang đứng trên Đinh MÌNH đã bấm mà đòn bỏ dở. Đinh chỉ nổ khi có bom đặt lên, nằm đó thì máy bước vào thả là nổ tức khắc (021722 giây 92,6)
        và não coi hàng + cột của nó là nguy (dinh_ke). Lướt Space lên nó y như Đinh lướt (xet_luot + cửa duyet_luot cả quãng; nao_pro._nhip_luot giữ phím), KHÔNG cần địch trong vùng.
        Không tốn Đinh (nằm sẵn), tốn 1 suất bóng -> (Space?, lý do) | None"""
        n = self.nao; now = n.now
        if self.dl.dang or suat <= 0 or n.tt.ngung_noi or n._sat_noi() or now - self.t_thu_luot < self.ts["luot"]["nghi"]: return None
        if any(a < now + 1.0 for a, _ in n.san.khoang[i0]): return None      # dọn không gấp: ô đang đứng sắp có nguy (kể cả dinh_ke) thì để lúc yên
        self.t_thu_luot = now; tt = self._tt_luot(suat); x = self.dl.xet_luot(tt, i0); vi = x.ly_do; ok = False
        if x.duoc:
            ok, vi = self.duyet_luot(tt, i0, x.h)
            if not ok:
                x2 = self.dl.xet_luot(tt, i0, (x.h,))
                if x2.duoc: x = x2; ok, vi = self.duyet_luot(tt, i0, x.h)
        if not x.duoc or not ok:
            if vi != self.vi_don: self.vi_don = vi; self.sk("pro_dinh_don_khong", vi=vi, o=i0, gio=round(n.ban.mau.gio, 2))
            return None
        self.vi_don = ""; self.dl.mo_luot(tt, x.h); self.dl.t_pin = now; self.don_o = i0; self.don_t = now      # t_pin = Đinh đã nằm sẵn: não không canh địch trước khi đặt (canh_luot), qua_lau đếm từ giờ
        self.sk("pro_dinh_don_mo", o=i0, h=x.h, gio=round(n.ban.mau.gio, 2), toc=round(tt.v), lech=(round(tt.x - tam_px(i0)[0], 1), round(tt.y - tam_px(i0)[1], 1)), sot=round(now - self.dinh_sot[i0][0], 1)); return False, "mo_don_dinh"

    # ---- đọc bộ nhớ ----
    def _nhan_bom_kich(self, now, xa, minh):
        """Ghép một lần kích với một ID mới, trước khi cửa ghép các lệnh đặt thường."""
        n = self.nao; cua = n.cua
        def gan(b, o):
            return abs(b.c - o % COT) <= 1 and abs(b.r - o // COT) <= 1

        cho = []; khop = []; so_lenh = {}
        for z in self.cho_bom_kich:
            t = z["gui"] if z["gui"] is not None else z["mau"]
            han = n.tsp["cu"]["cho_toi_da"] if n.tt.t_nhay >= t else cua.ts["cho_hien_bong"]
            if now - t > han: continue
            moi = [b for b in n.ban.bong.values()
                   if not b.mat and b.t_dau >= t and b.id not in z["cu"] and b.id not in xa
                   and gan(b, z["o"])
                   and (b.id in n.tt.bong_minh or (tb := n.tam.tam_cua(b.id)) and tb.minh)]
            if not moi:
                cho.append(z)
                continue
            khop.append((z, t, moi))
            for b in moi: so_lenh[b.id] = so_lenh.get(b.id, 0) + 1
        # Chốt cả nhóm cùng mẫu. Không biến ca mơ hồ thành chắc ở mẫu sau khi một ID mất.
        self.cho_bom_kich = cho
        for z, t, moi in khop:
            tranh = [p for p, g, _ in cua.cho if any(g <= b.t_dau and gan(b, p) for b in moi)]
            if len(moi) != 1 or so_lenh[moi[0].id] != 1 or tranh:
                self.sk("pro_kich_mo_ho", gio=round(n.ban.mau.gio, 3), id_kip=z["id"], lan=z["lan"],
                        t_mau=z["mau"], t_gui=z["gui"], o_chan=z["o"], o_cho=tranh,
                        ung_vien=[(b.id, cs(b.o), so_lenh[b.id]) for b in moi])
                continue
            self._xac_nhan_bom_kich(z, t, moi[0], minh)

    def _xac_nhan_bom_kich(self, z, t, b, minh):
        n = self.nao; cua = n.cua
        if b.t_dau - t > n.tsp["cu"]["tre_hien_la"]: cua.gio_bam[b.id] = t
        # Bom của lần trước có thể hiện sau khi đã bấm lại. Không xoá dự báo của lần sau.
        con = z["ids"] & minh
        if self.t_kich <= z["mau"]:
            for i in con: cua.dang_no.pop(i, None)
            if self.dung and self.dung["kieu"] == "kip": self._dung_bo("kich_ra_bom")
        self.sk("pro_kich_ra_bom", gio=round(n.ban.mau.gio, 3), id_kip=z["id"], id_bom=b.id,
                o_kip=z["o_kip"], o_chan=z["o"], o_bom=cs(b.o), kip_con=bool(con), lan=z["lan"],
                t_mau=z["mau"], t_gui=z["gui"], tre=round(b.t_dau - t, 4))

    def doc(self, s, now):
        """Đinh đang nằm, Bóng điều khiển của mình, phi tiêu đang bay"""
        # Bản phát lại chỉ lưu phần thay đổi. Trận thật có đủ byte trong tho.
        doi = s.get("tho_tia")
        if doi and doi is not self.tia_da_doc and not s.get("tho"):
            self.tia_da_doc = doi
            for key, data in doi.items():
                if len(data) >= 2 * 0x32:
                    self.tia_cho[tuple(map(int, key.split(",")))] = data[2 * 0x31:2 * 0x32] != "00"
        tho = s.get("tho") or {}; ds = tho.get("bay") or [bytes.fromhex(h) for h in s.get("tho_bay") or ()]; dinh = set()
        for b in ds:
            if len(b) >= 0x20 and b[8:8 + min(b[8 + 23], 22)] == b"pin":
                c, r = struct.unpack_from("<2i", b, 0)
                if 0 <= c < COT and 0 <= r < HANG: dinh.add(r * COT + c)
        xa = {b[0] for b, e in zip(s.get("bong") or (), tho.get("bong") or ()) if e[0x5c]}; nao = self.nao; minh = {i for i in xa if (z := nao.tam.tam_cua(i)) and z.minh}
        if self.cho_bom_kich: self._nhan_bom_kich(now, xa, minh)
        if self.kip and self.kip["id"] is None and minh: self.kip["id"] = max(minh); self.kip["hien"] = now; self.sk("pro_kip_hien", tre=round(now - self.kip["t"], 3))
        if self.kip and (self.kip["id"] is None and now - self.kip["t"] > 0.4 or self.kip["id"] is not None and not minh):
            if self.kip["id"] is None: self.hut["remote"] = self.hut.get("remote", 0) + 1
            self.sk("pro_kip_xong", co_hien=self.kip["id"] is not None, sau_kich=round(now - self.t_kich, 3) if self.t_kich > self.kip["t"] else None, tong=round(now - self.kip["t"], 3)); self.kip = None
        if minh and not self.kip: self.kip = {"o": None, "t": now, "id": max(minh), "hien": now, "dg": None}
        for o, t in self.dl.sot.items(): self.dinh_sot[o] = [t, False]      # Đinh lướt bỏ dở sau khi đã bấm Đinh (don_no.Dinh.bo)
        self.dl.sot = {}
        for o, z in list(self.dinh_sot.items()):
            if o in dinh: z[1] = True
            elif z[1] or now - z[0] > 1.0: del self.dinh_sot[o]                # Đinh đã nổ / mất, hoặc bấm mà không bao giờ hiện
        if self.ts.get("dinh_radar"): self._doc_pw_may()
        if self.ts.get("dinh_ke_bo"): ke = ()                                 # Đinh nằm sàn không phải vùng nguy (người dùng 22/12 ~15:20): nguy chỉ khi nổ = tia thật
        elif self.ts.get("dinh_ke_may"): ke = self._dinh_ke(dinh)
        else:
            gan = [(abs(e["x"] / 40 - i % COT - 0.5) + abs(e["y"] / 40 - i // COT - 0.5), i) for e in nao.td.dich for i in dinh] if dinh else (); m = nao.ban.minh; ke = set()
            for k, i in gan:
                if k <= 1.3 and i != o_cua(m.x, m.y): ke |= nao.phu(i)[0] if nao.ban.luoi else set()
        for c0, r0, c1, r1, ms in s.get("phi_tieu") or ():
            if self.cho_nem and self.cho_nem.get("ms") is None and ms > 0:
                d = abs(c1 - c0) + abs(r1 - r0); self.cho_nem["ms"] = ms
                if d: self.toc_pt = d / (ms / 1000.0); self.tre_pt = now - self.cho_nem["t"]
                self.sk("pro_nem_bay", tu=[round(c0, 2), round(r0, 2)], den=[round(c1, 2), round(r1, 2)], ms=ms, o_moi_giay=self.toc_pt and round(self.toc_pt, 1), tre=round(now - self.cho_nem["t"], 3))
        if self.cho_nem:
            b = nao.ban.bong.get(self.cho_nem["id"])
            if b is None or b.mat: self.sk("pro_nem_no", sau=round((b.t_mat if b else now) - self.cho_nem["t"], 3), d=self.cho_nem["d"], som=round(self.cho_nem["tn"] - (b.t_mat if b else now), 2)); self.cho_nem = None
            elif now - self.cho_nem["t"] > 0.9: self.hut["dart"] = self.hut.get("dart", 0) + 1; self.sk("pro_nem_hut", d=self.cho_nem["d"], ms=self.cho_nem.get("ms")); self.cho_nem = None
        if self.theo: self._theo_nhip(now)
        if self.xet: self._xa_xet(None, now)
        if self.cho_kq: self._kq_nhip(now)
        if self.ld.c["boi"] and (self.cho_kq or self.ld.boi): self.ld.soat_hut(now)
        self.theo_bay(s, now); return dinh, frozenset(minh), tuple(ke)

    def _dinh_ke(self, dinh):
        """THƯỚC dinh_ke THEO CÁI NỔ ĐƯỢC THẬT (công tắc mon.dinh_ke_may) -> ((ô, giây bắt đầu, giây hết) tính từ bây giờ, ...) cho cua_pro._lich.
        Đinh chỉ nổ khi có BOM đặt lên nó; tia đi qua thì không (125856: tia phủ ô Đinh >= 10 lần, Đinh nằm tới hết trận). Máy đứng sát (<= 1,3 ô, như cũ) bước vào ô Đinh rồi thả:
        - tầm = tầm bom của CHÍNH MÁY ĐÓ, cùng luật né bom máy của nao/cua.py (hồ sơ không chắc / đã nhặt Ultra = tam_may_dai), không phải sức của mình;
        - sớm nhất lúc máy kịp vào ô Đinh: quãng px tới mép ô (trừ 4 px bom rơi theo chân) / tốc máy; không cộng giờ bom -> nổ (bù trễ mạng). Hết = bắt đầu + 0,95 s như cũ.
        Mình đứng trên ô Đinh thì bỏ qua Đinh đó (như cũ)."""
        nao = self.nao; m = nao.ban.minh; luoi = nao.ban.luoi
        if not dinh or not luoi or m is None: return ()
        om = o_cua(m.x, m.y); ra = {}
        for i in dinh:
            if i == om: continue
            tam = 0; som = None
            for e in nao.td.dich:
                dc, dr = abs(e["x"] / O_PX - i % COT - 0.5), abs(e["y"] / O_PX - i // COT - 0.5)
                if dc + dr > 1.3: continue
                tam = max(tam, self.tam_may(e["id"]))
                px = max(0.0, max(0.0, dc * O_PX - O_PX / 2) + max(0.0, dr * O_PX - O_PX / 2) - 4.0); t = px / max(e["v"], 60.0)
                som = t if som is None else min(som, t)
            if som is None: continue
            for j in phu_nho(luoi, i, tam)[0]: ra[j] = min(ra.get(j, som), som)
        return tuple((j, a, a + 0.95) for j, a in sorted(ra.items()))

    def _doc_pw_may(self):
        """RADAR CẢ TRẬN (người dùng 22/12 ~15:20, công tắc mon.dinh_radar): bom máy có pw = tầm thật lúc đặt (nao/tam.py nguồn "pw"). Nhớ quả MỚI NHẤT chắc chủ (1 ứng viên, không phải mình)
        của từng máy kèm số Nước / Ultra máy đó đã nhặt lúc ấy -> self.pw_may {id: (pw, nước lúc đó, ultra lúc đó)}"""
        tam = self.nao.tam
        if len(tam.bong) < self._n_tb: self._n_tb = 0; self.pw_may = {}      # trận mới (Tam.xoa)
        if len(tam.bong) == self._n_tb: return
        for id_, tb in list(tam.bong.items())[self._n_tb:]:
            if tb.nguon == "pw" and not tb.minh and len(tb.ung_vien) == 1 and tb.tam_ne > 0:
                h = tam.may.get(tb.ung_vien[0]); self.pw_may[tb.ung_vien[0]] = (tb.tam_ne, h.nuoc_nhat if h else 0, h.ultra_nhat if h else 0)
        self._n_tb = len(tam.bong)

    def tam_may(self, id_):
        """tầm bom máy id_ nếu nó thả BÂY GIỜ. dinh_radar: pw Radar quả gần nhất + Nước nhặt sau đó (nhặt Ultra sau đó / chưa thấy quả nào: như cũ). Như cũ = luật né bom máy của nao/cua.py
        (hồ sơ không chắc / đã nhặt Ultra = tam_may_dai)"""
        tam = self.nao.tam; so = tam.so; h = tam.may.get(id_); z = self.pw_may.get(id_) if self.ts.get("dinh_radar") else None
        if z is not None and (h is None or h.ultra_nhat <= z[2]): return min(z[0] + max((h.nuoc_nhat if h else 0) - z[1], 0), so.tam_may_dai)
        return so.tam_may_dai if h is None or not h.chac or h.ultra_nhat else h.tam

    # ---- chấm ----
    def _ra(self, i0, vung, x, y):
        """giây ngắn nhất để mình ra khỏi `vung` từ chỗ đứng (9 = không ra được)"""
        n = self.nao; san = n.san; thay = {i0}; lop = [i0]
        if i0 not in vung: return 0.0
        for b in range(1, 6):
            moi = []
            for a in lop:
                for h, j in BEN[a]:
                    if j in thay or not san.di[j] or j in san.bong: continue
                    thay.add(j); moi.append(j)
                    if j not in vung and not san.khoang[j]:
                        cx, cy = tam_px(i0); lech = (x - cx) * VEC[h][0] + (y - cy) * VEC[h][1] if b == 1 else 0.0; return max(0.0, (b * O_PX - 3 - lech) / san.v)
            lop = moi
        return 9.0

    def _cho_kich_p(self, i0, vung, x, y):
        """Chỉ cho P khi đặt. Có thể chạy ngay trong lúc chờ hộp hiện.
        Tính tới mép hết chồng 316 px² khi rẽ vào ô trú, không cần tới tâm ô trú."""
        n = self.nao; san = n.san; tre = self.tr.c["tre"]
        som = max(tre["hien_som"], self.ts.get("kich_sau_dat", 0.0))
        if n.cua.khien_con() >= som + tre["kich_muon"] + n.so.tia_song: return som
        cx, cy = tam_px(i0); lop = {i0: 0.0}; thay = {i0}; tot = float("inf")
        for _ in range(5):
            moi = {}
            for i, q in lop.items():
                for h, j in BEN[i]:
                    if j in thay or not san.di[j] or j in san.bong: continue
                    dc, dr = VEC[h]
                    le = (x-cx)*dc + (y-cy)*dr if i == i0 else 0.0
                    if j not in vung and not san.khoang[j]:
                        # Đo ở làn đi qua tâm ô cuối trước khi rẽ.
                        a, b = tam_px(i)
                        r = self.tr.c["than"][h]
                        while r < O_PX and nua_o.chong(a + dc*r, b + dr*r, vung.intersection(nua_o.o_than(a + dc*r, b + dr*r))) >= nua_o.MAC_DINH["dt_dinh"]:
                            r += 1.0
                        tot = min(tot, q + max(0.0, r - le))
                    else: moi[j] = min(moi.get(j, float("inf")), q + O_PX - le)
            if not moi or min(moi.values()) >= tot: break
            thay.update(moi); lop = moi
        return max(som, tot / san.v) if tot < float("inf") else self.ts["ra_toi_da"]

    # ---- 1 nhịp, gọi từ _dat: trả (Space?, lý do) hoặc None nếu không dính gì tới món ----
    def nhip(self, x, y, h, i0, suat, muc):
        n = self.nao; now = n.now; cua = n.cua; td = n.td; ts = self.ts; self.luot += 1; cx, cy = tam_px(i0); giua = max(abs(x - cx), abs(y - cy)) <= 20 - n.tsp["bien_space"] or n.vung_mon("remote", x, y, h); giua_k = giua and not n.chan_kip(x, y, h)      # giua_k: riêng các nhánh Bóng điều khiển; giua: Đinh như cũ
        # -- đang có Bóng điều khiển: mọi Space đều là KÍCH
        if self.kip or cua.xa:
            du_gio = not self.kip or now - self.kip.get("bam", -9.0) >= ts.get("kich_sau_dat", 0.0)      # GÓI C việc 3a: Space sớm hơn 120 ms sau phím ĐẶT thì 13 / 38 lần phải bấm lại, từ 120 ms 0 / 110 (SO_DO mục L)
            if cua.xa and du_gio and now - self.t_kich > ts["cho_kich"] and now - n.t_space > 0.07:
                e = (now + ts["kich"][0], now + ts["kich"][1]); lau = now - self.kip["hien"] if self.kip else 0.0      # còn quả này trên sàn thì MỌI Space bị giữ lại: để lâu là bot đứng im (diễn tập 19/12: 2 / ~45 lần kẹt tới hết trận, chưa rõ gốc)
                if lau > 1.2 and self.kip and not self.kip.get("bao"): self.kip["bao"] = True; self.sk("pro_kip_ket", gio=round(n.ban.mau.gio, 2), o=[cs(n.ban.bong[i].o) for i in cua.xa if i in n.ban.bong], minh=i0, px=(round(x - cx), round(y - cy)), viec=n.dang, khoang=bool(n.san.khoang[i0]))
                if lau > 2.0 and k_(cua) <= 0: self._bam_khien(now)               # kẹt thật: bật khiên rồi kích tại chỗ
                # Khiên đã được trừ trong sân thử. Vẫn phải còn lối khi khiên hết.
                if cua.duyet_no(x, y, h, {i: e for i in cua.xa}, ts["du_kich"] if lau < 1.0 else 0.0, kich=True):
                    ids = list(cua.xa)
                    if self.ld.bat and self.ld.giu(ids): return False, "giu_kip"      # GÓI B việc 1a: quả kíp của một cụm mà P lúc kích chưa đạt: GIỮ một quãng ngắn (cum.giu_kich) chờ địch vào vùng / hết khiên; hết quãng thì kích như cũ
                    dg = td.danh_gia([cs(n.ban.bong[i].o) for i in ids], now + ts["kich_tb"], ts["kich_tb"]); self.t_kich = now; cua.dang_no.update({i: e for i in ids}); cua.kich_space = True
                    o = cs(n.ban.bong[ids[0]].o); px = (round(x - tam_px(o)[0], 1), round(y - tam_px(o)[1], 1)); self._theo_kich(now, "thuong", px)
                    self.ghi(now, "kip", dg, o, now + ts["kich_tb"], self.ld.kq_kich_nhip(ids) if self.ld.bat else self._xet_kich(ids), ids, gia=round(now - self.kip["hien"], 2), loi="thuong", px=px, dat_kich=round(now - self.kip["bam"], 3) if self.kip.get("bam") else None, **self.ld.ghi_kip()); return True, "kich"
            return False, "con_bong_dieu_khien"
        if muc or not td.dich: return None
        k = cua.khien_con()
        if self.buoc: return self._dinh(x, y, i0, suat, k, giua)
        if i0 in self.dinh_sot and self.ts.get("dinh_don") and i0 in cua.dinh:
            r = self._don_dinh(i0, suat)
            if r is not None: return r
        if now - self.t_mon.get("remote", -9) < 0.25: return False, "vua_bam_kip"
        ld = self.ld; ranh = self.khi.ranh(now); ld.t_dang_boi = now if not ranh and ld.boi_mo(now) else -9.0      # GÓI B việc 3: vừa có đòn HỤT CHẮC, máy hụt đang ở túi nhỏ cạnh tia còn cháy: riêng cú bồi bỏ qua cach_don (P vẫn phải đạt: _bam hỏi lại)
        if not (ranh or ld.dang_boi) or self.cho_nem: return None
        if n.tt.ngung_noi: return None                                       # DỮ LIỆU CŨ / mạng trễ (review lô 6): không MỞ đòn món mới (Bóng điều khiển, Phi tiêu, Đinh lướt, Đinh khiên); đòn đang dở vẫn làm nốt
        if not ld.bat: return self._mo(self.luot % 3, x, y, h, i0, suat, k, giua_k)
        # GÓI B: bộ lập đòn "cụm + kíp" (lap_don.py). Kíp vào cụm đang nằm xét trước; rồi tới lượt xoay như cũ, nhưng món tới lượt đã đạt mà món khác P cao hơn thì món kia được thử trước (kết quả của nó để ở ld.ra)
        ld.a = (x, y, h, i0, suat, k, giua_k); ld.ra = None
        r = ld.mo_kip(x, y, h, i0, suat, giua_k) if ld.c["kip_cum"] and self.luot % 3 == 0 else None      # cùng lượt xoay với Bóng điều khiển: không thêm việc cho hai nhịp kia
        if r is None and ld.ra is None and ld.c["keo_kich"] and self.luot % 3 == 0 and ld.cum_bac != now: r = ld.mo_keo(x, y, h, i0, suat, giua_k)      # việc 2 (bản đầu, đang tắt): thả 1 quả thường làm cụm cho kíp ở ô kế
        if r is None and ld.ra is None: r = self._mo(self.luot % 3, x, y, h, i0, suat, k, giua_k)
        if ld.ra is not None: r, ld.ra = ld.ra, None
        return r

    def _mo(self, loai, x, y, h, i0, suat, k, giua):
        """mở đòn bằng MỘT loại món (0 Bóng điều khiển, 1 Phi tiêu, 2 Đinh): mỗi nhịp xét 1 loại cho nhẹ -> (Space?, lý do) | None. Tách khỏi nhip ở gói B để bộ lập đòn thử được món khác ngay trong nhịp; nội dung từng nhánh như cũ"""
        n = self.nao; now = n.now; cua = n.cua; td = n.td; ts = self.ts; cx, cy = tam_px(i0)
        if loai == 0 and self.ld.cum_bac != now and self.con("remote") > 0 and suat > 0 and giua and i0 not in n.san.bong and i0 not in cua.dinh and not any(a < now + 1.0 for a, _ in n.san.khoang[i0]):
            vung, _ = td.vung_no([i0], now + 0.3, n.suc); ra = self._ra(i0, vung, x, y)
            if ra <= ts["ra_toi_da"]:
                w = max(ra + 0.05, 0.1) + ts["kich_tb"]; dg = td.danh_gia([i0], now + ts["tre_mon"] + w, w, n.suc); dg = (dg[0], dg[1] + 0.1 * min(len(dg[3]), 3), *dg[2:])
                # BƯỚC 3 GÓI A: P trúng tính từ lúc HỘP HIỆN (sớm nhất hien_som sau phím đặt) tới lúc nổ MUỘN = chờ ra khỏi tia (không ngắn hơn kich_sau_dat) + kích muộn
                tre = self.tr.c["tre"]; cho = self._cho_kich_p(i0, vung, x, y)
                kq = self._xet("remote", [i0], now + cho + tre["kich_muon"], now + cho + tre["kich_som"], now + tre["hien_som"], n.suc, (i0,))
                vi = "" if self._hoi(self.khi.duoc, kq, "remote", dg) else kq and kq.ly_do or "cach_cu"
                vi = vi or ("" if cua.duyet_no(x, y, h, {}) and cua.duyet_don(x, y, h, suat)[0] and n._con_thoat(i0, n.tsp["thoat"]["don"]) else "cua_bac")
                if not vi and self.ld.hon("remote", kq): vi = "nhuong"        # gói B việc 1c: món khác P cao hơn đã mở đòn ở nhịp này
                bam = not vi and self._bam("remote", now); self._ghi_xet("remote", i0, kq, vi or ("" if bam else "phim"), bam, dg[0])
                if bam:
                    self.kip = {"o": i0, "t": now, "id": None, "hien": now, "dg": dg, "bam": now}; self.ld.danh_dau(self.kip, i0, kq); self.sk("pro_kip_bam", o=i0, p=round(dg[0], 2), v=round(dg[1], 2), cum=len(dg[3]), ra=round(ra, 2), P=kq and round(kq.tong, 2), P_no_sau=round(cho + tre["kich_muon"], 3)); self._kl_mo(x, y, i0); return False, "bam_kip"
        if loai == 1 and self.con("dart") > 0 and h is not None and n.giu_h == h: return self._nem(x, y, h, i0)
        if loai == 2 and self.ld.dang_boi: return None                        # gói B việc 3: cú bồi không dùng Đinh (đòn nhiều bước; bấm khiên trước khi biết P)
        if loai == 2 and self.ts["luot"]["bat"] and self.con("pin") > 0 and suat > 0 and k <= 0 and i0 not in n.san.bong and not cua.dinh and not n._sat_noi() and self.mo_luot(i0, suat): return False, "mo_dinh_luot"      # ưu tiên kiểu không tốn khiên
        if loai == 2 and self.ld.ra is None and self.con("pin") > 0 and suat > 0 and (max(abs(x - cx), abs(y - cy)) <= ts["lech_dinh"] or n.vung_mon("pin", x, y, h)) and i0 not in n.san.bong and (k > ts["khien_can"] + 0.4 or self.khi.du_khien() and k <= 0 and now - self.khien_tay > self.dai_khien + 0.13) and now - self.khien_tay > (0 if k else ts["cach_dinh"]):      # gói B: cú bồi không mở Đinh kiểu khiên (tốn khiên trước khi biết P)
            dg = td.danh_gia([i0], now + 0.3, 0.12, n.suc); kq = self._xet_dinh(i0, 0.3); mo = self._hoi(self.khi.dinh, kq, dg)
            if mo and self.ld.hon("pin", kq): return None                     # gói B việc 1c
            self._ghi_xet("pin", i0, kq, "" if mo else kq and kq.ly_do or "cach_cu", False, dg[0])
            if mo:
                self.buoc = "khien"; self.o = i0; self.t = now; self.dg = dg
                if k <= ts["khien_can"] + 0.4:
                    if not self._bam_khien(now, True): self.buoc = None; return None
                return False, "mo_don_dinh"
        return None

    def _qua_nem(self, i0, h):
        """Dừng ở quả đầu tiên, kể cả khi không được phép ném vào nó."""
        n = self.nao; dc, dr = VEC[h]; c, r = o_(i0)
        o_b = {b[1]: b for b in n.td.bong}; d = 0
        while True:
            d += 1; a, e = c + dc * d, r + dr * d
            if not (0 <= a < COT and 0 <= e < HANG) or n.san.luoi[e * COT + a] != "0" or d > self.ts["tam_nem"]: return None
            b = o_b.get(e * COT + a)
            if b:
                if not self.ts.get("nem_bom_dich") and b[4] is not True: return None
                return b, d

    def _dung_qua_nem(self, i0, h, ma, d):
        """Đích đã chấm P và duyệt an toàn vẫn là quả đầu tiên ở đúng ô."""
        if self.ts.get("nem_bom_dich"): return True
        z = self._qua_nem(i0, h)
        return z is not None and z[0][0] == ma and z[1] == d

    def _duong_nem_con(self, i0, h, ma, d):
        """Đối chiếu bàn vừa đọc, phòng có quả chen chưa vào dự báo."""
        dc, dr = VEC[h]
        buoc = dc + dr * COT
        bong = self.nao.ban.bong
        b = bong.get(ma)
        if b is None or b.mat or cs(b.o) != i0 + d * buoc: return False
        duong = {i0 + k * buoc for k in range(1, d + 1)}
        return not any(not q.mat and q.id != ma and cs(q.o) in duong for q in bong.values())

    def _nem_xet(self, x, y, h, i0):
        """quả đích theo hướng h từ ô i0 + chấm ĐÁNG ném không -> (bóng, cách mấy ô, sớm, muộn, đánh giá, p từng máy) | None. Chưa xét an toàn của mình"""
        n = self.nao; now = n.now; ts = self.ts; td = n.td
        z = self._qua_nem(i0, h)
        if z is None: return None
        b, d = z
        if b[3] - now < ts["nem_som"] or d < 2: return None      # cách 1 ô: ném mà bom không nổ (1 lần)
                                    # sắp tự nổ rồi: ném phí
        t1, t2 = self.gio_nem(d); dg = td.danh_gia([b[1]], now + (t1 + t2) / 2, (t1 + t2) / 2)
        tt = n._tt_chung(1); D_ = n._doan_dich(1); p = vong.p_kip_ra_than(tt, [z for z in D_.cho(0.0) if z[0].mien <= now + t1], sum(1 << i for i in dg[4]), b[1], (t1 + t2) / 2); dg = (min(sum(q * n._gia_dich(k) for k, q in p.items()), 1.0), *dg[1:])      # lô 5: nhánh rẽ + thân đúng giờ tia tới từng ô; tổng nhiều máy kẹp <= 1      # trước đây dự đoán lùi về đúng lúc bấm (t - w = bây giờ): nhắm ô cũ
        if not b[4]: dg = (dg[0] * 0.8, dg[1] * 0.6, *dg[2:])                      # ưu tiên bom của mình (người dùng 19/12)
        # BƯỚC 3 GÓI A: P trúng dùng chung: địch thấy từ lúc tiêu rời tay, quả đích nổ MUỘN (bảng theo số ô, không muộn hơn t2 của cửa), cả chuỗi nổ lây cùng nhịp
        tre = self.tr.c["tre"]; self.kq_nem = kq = self._xet("dart", [b[1]], now + min(t2, self.tr.tieu_muon(d)), now + t1, now + tre["tieu_thay"])
        if not self._hoi(self.khi.nem, kq, dg): self._ghi_xet("dart", b[1], kq, kq and kq.ly_do or "cach_cu", False, dg[0]); return None
        self._ghi_xet("dart", b[1], kq, "", False, dg[0])
        return b, d, t1, t2, dg, p

    def _nem(self, x, y, h, i0):
        n = self.nao; dc, dr = VEC[h]; hn = n.s_tho.get("huong_nhan"); lech = abs(y - tam_px(i0)[1]) if h < 2 else abs(x - tam_px(i0)[0])
        if hn is not None and tuple(hn) != (dc, dr): return None
        if lech > 12:
            # Đã đứng ở dải ném dọc. Không mở rộng cửa ném rồi rẽ.
            if h < 2 or not self.ts.get("nem_lech") or not self.ts.get("nem_lech_doc"): return None
            a, b = nua_o.so_mon(n.cua.nl, "nem_x")
            if not a <= lech <= b: return None
        z = self._nem_xet(x, y, h, i0)
        if z is None: return None
        if self.ld.hon("dart", self.kq_nem): return None                      # gói B việc 1c: món khác P cao hơn đã mở đòn ở nhịp này
        if lech > 12: return (False, "nem_lech_vao") if self._nl_mo(x, y, h, i0, *z[:4]) else None
        # GÓI C việc 1: hai lối sống của cú ném. nem_lech_truoc = true: có điểm ĐỨNG LỆCH hợp lệ thì ra đó đứng yên mà ném, không có mới dùng lối cũ (đúng thứ tự đề bài).
        # false (đang để): lối cũ "ném ngay rồi rẽ" duyệt thì ném ngay như trước, cửa cũ BÁC mới thử lối lệch -> không mất cú ném nào bản trước ném được (ném từ lệch >= 10 px chưa có mẫu trúng / hụt)
        truoc = self.ts.get("nem_lech_truoc")
        if truoc and self._nl_mo(x, y, h, i0, *z[:4]): return False, "nem_lech_vao"
        self.nem_bac = False; r = self._nem_re(x, y, h, i0, *z)
        if r is None and self.nem_bac and not truoc and self._nl_mo(x, y, h, i0, *z[:4]): return False, "nem_lech_vao"
        return r
    nem_bac = False

    def _nem_re(self, x, y, h, i0, b, d, t1, t2, dg, p):
        """lối cũ: ném lúc đang chạy rồi RẼ ra ô trú"""
        n = self.nao; now = n.now; ts = self.ts; td = n.td
        cua = n.cua; cua.kq_thu = None                                        # CỬA NÉM (soi lô 8, 161448 giây 77,45: tự ném kích bom máy cách 2 ô rồi bí): duyệt theo giờ nổ SỚM nhất t1, tính cả giu_mat giây còn giữ mặt (chưa chạy được), dư >= du_nem; thiếu thì KHÔNG ném
        ok = cua.duyet_no(x, y, h, {b[0]: (now + t1, now + t2)}, ts["du_nem"], ts["giu_mat"])
        ra = self.loi_nem(cua.kq_thu, dg[4]) if ok else None
        if not ok or (ra is None and cua.khien_con() < t2 + 0.9 and self.trong_vung(x, y, dg[4])):
            self.t_nem_bo[(i0, b[0])] = now + ts["nghi_ru_nem"]; self.nem_bac = True
            if self.nem_bo != b[0]:
                self.nem_bo = b[0]; kq = cua.kq_thu; cx, cy = tam_px(i0)      # vi = NHÁNH bác của lối rẽ (gói C việc 4; kể cả khi bác trước bước tìm đường): cua.vi_no, hoặc cửa cho nhưng không có ô trú NGOÀI vùng quả đích
                self.sk("pro_nem_khong", gio=round(n.ban.mau.gio, 2), o=b[1], d=d, minh=i0, trong=i0 in dg[4], p=round(dg[0], 2), du=round(max((min(kq.du(j), 9.0) for j in kq.sach), default=-1.0), 3) if kq else None, som=round(t1, 3),
                        vi=(cua.vi_no or "khac") if not ok else "khong_o_tru_ngoai_vung", px=(round(x - cx, 1), round(y - cy, 1)), huong=h, bom_con=round(b[3] - now, 2))
            self._ghi_xet("dart", b[1], self.kq_nem, "cua_bac", False, dg[0]); return None
        if not self._bam("dart", now, nem=(i0, h, b[0], d)): return None
        self._ghi_xet("dart", b[1], self.kq_nem, "", True, dg[0]); cx, cy = tam_px(i0)
        cua.dang_no[b[0]] = (now + t1, now + t2); n.giu_mat = (now + ts["giu_mat"], h, frozenset(z[0] for z in td.bong)); self.cho_nem = {"id": b[0], "t": now, "d": d, "tn": b[3], "vung": frozenset(dg[4]), "muon": now + t2, "ra": ra, "loi": "re"}
        self._theo_mo("nem", now, id=b[0], loi="re", d=d, h=h, px=(round(x - cx, 1), round(y - cy, 1)), giu=n.giu_h)
        self.ghi(now, "nem", dg, b[1], now + (t1 + t2) / 2, self.kq_nem, (b[0],), d=d, minh=b[4], muc="nhot", may_vung=sum(o_cua(e["x"], e["y"]) in dg[4] for e in td.dich), p_may={k: round(q, 2) for k, q in p.items()}, loi="re", px=(round(x - cx, 1), round(y - cy, 1)), mat=self._mat(), huong=h); return False, "nem"

    # ---- GÓI C (bước 2, 21/12/2026): NÉM / KÍCH từ tư thế ĐỨNG LỆCH. Mở ở đây, NaoPro._nhip_mon_lech giữ phím từng nhịp qua nhip_lech
    def _mat(self):
        """hướng MẶT của mình (trường `huong` của người trong bộ nhớ) -> 0-3 | None nếu không đọc được (bàn dựng tay để trống)"""
        z = next((q for q in self.nao.s_tho.get("nguoi") or () if q.get("minh")), None)
        return MAT.get(z.get("huong")) if z else None

    def _may_tha(self, x, y):
        """[(ô, tầm)] chỗ mấy máy gần có thể thả bom ngay: gộp các kịch bản của NaoPro._may_tai_cho (ô đang đứng + ô nó tới sau 0,2 s), cùng thước với các cửa nối"""
        return [z for kb in self.nao._may_tai_cho(x, y) for z in kb]

    def _lech_duoc(self):
        """điều kiện chung để vào tư thế hẹp (như thả lệch gói B): mạng sạch, không dời giờ vì trễ, không khiên (có khiên thì lối cũ đã an toàn), bảng V đóng, nhịp không dài, tốc đủ và không vừa đổi"""
        return not self._lech_vi()

    def _lech_vi(self):
        """"" nếu đủ điều kiện chung, không thì tên điều kiện thiếu (để ghi log)"""
        n = self.nao; cua = n.cua
        return "dk:mang" if n.tt.ngung_noi or cua.tre_dung > 0 else "dk:khien" if cua.khien_con() > 0 else "dk:bang" if n.mo_bang else "dk:nhip_dai" if n._nhip_dai() else "" if n._toc_lech() else "dk:toc"

    def _nl_mo(self, x, y, h, i0, b, d, t1, t2):
        """LỐI ĐỨNG LỆCH của cú ném: trong ô đang đứng có điểm lệch (ném ngang: lệch xuống; ném dọc: lệch ngang về phía cột sạch) mà đứng yên suốt lúc quả đích nổ không dính theo thước -> mở đòn, trả True.
        Khối 2 x 2 (ô đứng, ô dựa, ô trước mặt, ô chéo) phải trống thì nhích quay mặt mới giữ được độ lệch; không máy nào sát ô dựa / ô chéo; quả đích còn đủ giờ cho cả lúc ra điểm"""
        n = self.nao; now = n.now; ts = self.ts; cua = n.cua; c = cua.nl; san = n.san
        if not ts.get("nem_lech") or self.nl or self.kl or self.dung or now < self.t_nl_bo.get((i0, b[0]), -9.0): return False
        if not self._dung_qua_nem(i0, h, b[0], d): return False
        han = nua_o.so_mon(c, "nem_han"); cho = {q[0] for q in cua.cho}; cx, cy = tam_px(i0); a0, a1 = nua_o.so_mon(c, "nem_y" if h < 2 else "nem_x"); tb = (a0 + a1) / 2; tot = None; san_t = None
        vi = "tat_nem_doc" if h > 1 and not ts.get("nem_lech_doc") else "bom_sap_no" if b[3] - now < ts["nem_som"] + han else self._lech_vi() or "khoi"      # khoi = khối 2 x 2 không trống
        for lx, ly, o3 in nua_o.khoi_nem(i0, h) if vi == "khoi" else ():
            if any(not san.di[q] or q in san.bong or q in cho for q in o3): continue
            if san_t is None: san_t, den = cua.san_no({b[0]: (now + t1, now + han + t2)})
            tx, ty = (x, cy + tb) if h < 2 else (cx + lx * tb, y); lan = (0, i0 // COT) if h < 2 else (1, i0 % COT)
            for k in (0.0, 6.0):                                              # nhích quay mặt sẽ đi thêm vài px về phía quả đích: điểm đó cũng phải đứng được. "Máy thả bom" xét như thể ném sau 0,1 s nữa (giờ nổ thật để rộng tới nem_han); lúc bấm ném xét lại đủ
                ok, vi, xau, _ = cua.duyet_dung(tx + VEC[h][0] * k, ty + VEC[h][1] * k, san_t, den, lan, may=self._may_tha(x, y))      # không dùng chốt "máy sát ô dựa" của thả lệch: bom máy đặt ở ô SẠCH nổ sau ~3 s, chỉ quả đặt vào chỗ sắp nổ mới nguy (xét ở đây)
                if not ok: break
            if ok and (tot is None or abs(tx - x) + abs(ty - y) < tot[0]): tot = (abs(tx - x) + abs(ty - y), lx, ly, xau)
        if tot is None:
            if self.nl_khong != (b[0], vi): self.nl_khong = (b[0], vi); self.sk("pro_nem_lech_khong", gio=round(n.ban.mau.gio, 2), o=b[1], minh=i0, d=d, h=h, vi=vi, px=(round(x - cx, 1), round(y - cy, 1)), bom_con=round(b[3] - now, 2))      # nhánh bác của lối LỆCH: khoi | tia_ben | thuoc | cham | may_tha | het_duong_sau | bom_sap_no | dk:... | tat_nem_doc
            return False
        self.nl = {"id": b[0], "o": i0, "h": h, "lx": tot[1], "ly": tot[2], "t0": now, "mat": False, "nhich": 0, "vt": None, "lui": 0, "d": d}
        self.sk("pro_nem_lech_vao", gio=round(n.ban.mau.gio, 2), o=b[1], minh=i0, d=d, h=h, dua=(tot[1], tot[2]), px=(round(x - cx, 1), round(y - cy, 1)), chong=round(tot[3]), bom_con=round(b[3] - now, 2)); return True

    def _nl_bo(self, vi):
        z = self.nl; self.nl = None; n = self.nao
        self.t_nl_bo[(z["o"], z["id"])] = n.now + self.ts["nghi_ru_nem"]      # ngần ấy giây không thử lối lệch với quả này từ ô này nữa: lối cũ (ném rồi rẽ) được xét lại ngay nhịp tới
        self.sk("pro_nem_lech_bo", gio=round(n.ban.mau.gio, 2), minh=z["o"], vi=vi, sau=round(n.now - z["t0"], 3)); return None

    def nhip_lech(self, x, y, giu, i0):
        """1 nhịp của đòn đứng lệch -> (hướng | None, Space?, việc, chữ) | None (đòn xong / bỏ: não tính như thường)"""
        if self.dung: return self._dung_nhip(x, y, giu, i0)
        if self.nl: r = self._nl_nhip(x, y, giu, i0)
        elif self.kl: r = self._kl_nhip(x, y, giu, i0)
        else: return None
        if not r or r[0] is not None or self.dung: return r
        # Nhả, đợi yên hoặc đợi đủ giờ. Quả điều khiển chưa kích không có tia
        # trên sân thường, nên thử thêm lịch kích sớm với vị trí máy vừa đọc.
        n = self.nao; cua = n.cua; now = n.now; may = self._may_tha(x, y)
        lan = None
        if self.nl:
            truc = self.nl["h"] // 2
            lan = (truc, i0 // COT if truc == 0 else i0 % COT)
        ok, vi, *_ = cua.duyet_dung(x, y, lan=lan, may=may)
        if ok and (self.nl or cua.xa):
            if self.nl:
                a, b = self.gio_nem(self.nl["d"]); ids = (self.nl["id"],)
            else:
                a, b = self.ts["kich"]; ids = cua.xa
                b += max(0.0, self.kip.get("bam", -9.0) + self.ts.get("kich_sau_dat", 0.0) - now)
            san, den = cua.san_no({i: (now + a, now + b) for i in ids})
            ok, vi, *_ = cua.duyet_dung(x, y, san, den, lan, may=may)
        if ok: return r
        return self._nl_bo("cho:" + vi) if self.nl else self._kl_bo("cho:" + vi)

    def _nl_nhip(self, x, y, giu, i0):
        """tới điểm lệch -> nhích 1-2 khung về phía quả đích cho quay mặt -> nhả, đợi đứng yên -> ném -> đứng yên (self.dung)"""
        n = self.nao; now = n.now; z = self.nl; cua = n.cua; c = cua.nl; san = n.san; h = z["h"]; b = n.ban.bong.get(z["id"])
        vi = "qua_han" if now - z["t0"] > nua_o.so_mon(c, "nem_han") else "roi_o" if i0 != z["o"] else "bom_mat" if b is None or b.mat else "het_mon" if self.con("dart") <= 0 else "" if self._lech_duoc() else "dieu_kien"
        if vi: return self._nl_bo(vi)
        if not self._dung_qua_nem(i0, h, z["id"], z["d"]): return self._nl_bo("doi_qua")
        cx, cy = tam_px(i0); lx = z["lx"]; ngang = h < 2; e = (y - cy) if ngang else (x - cx) * lx; a0, a1 = nua_o.so_mon(c, "nem_y" if ngang else "nem_x")
        ra = 2 if ngang else (0 if lx > 0 else 1); vao = 3 if ngang else (1 if lx > 0 else 0); v = san.v; dt = min(n.dt_mau, n.ts["du_doan"]) if n.dt_mau > 0 else n.ts["du_doan"]
        if giu is None and z["mat"]:                                          # đã quay mặt, đang đứng: đợi yên 1 mẫu rồi ném
            if z["vt"] is None or abs(x - z["vt"][0]) + abs(y - z["vt"][1]) > nua_o.so_mon(c, "dung_yen"): z["vt"] = (x, y); return None, False, "nem", "ném lệch: đợi đứng yên"
            return self._nl_nem(x, y, i0, e, a0, ra, vao)
        ep = e + (v * dt if giu == ra else -v * dt if giu == vao else 0.0)      # mép gần tính theo chỗ SẮP tới (nhả sớm 1 khung cho trôi vào), mép xa tính theo chỗ đang đứng thật
        if ep < a0 or e > a1:
            lui = e > a1
            if lui != z.get("lui_truoc", lui): z["dao"] = z.get("dao", 0) + 1
            if z.get("dao", 0) > 1: return self._nl_bo("khong_toi_diem")      # vùng hẹp hơn 1 khung hình (ném dọc: 0,8 px): không lắc qua lại, về lối cũ
            z["lui_truoc"] = lui; z["mat"] = False
            return (vao, False, "nem", "ném lệch: lùi về điểm lệch") if lui else (ra, False, "nem", "ném lệch: ra điểm lệch")
        mat = self._mat()
        if giu == h:                                                          # đang nhích về phía quả đích
            z["nhich"] += 1
            if mat == h or mat is None: z["mat"] = True; z["vt"] = None; return None, False, "nem", "ném lệch: đã quay mặt, nhả"
            if z["nhich"] >= 4: return self._nl_bo("khong_quay_mat")
            return h, False, "nem", "ném lệch: quay mặt"
        if mat == h and giu is None: z["mat"] = True; z["vt"] = (x, y); return None, False, "nem", "ném lệch: mặt sẵn đúng hướng"
        if di_dung.truot(san, x, y, h, now) is not None: return self._nl_bo("truot_lan")
        z["nhich"] = 0; return h, False, "nem", "ném lệch: quay mặt"

    def _nl_nem(self, x, y, i0, e, a0, ra, vao):
        n = self.nao; now = n.now; z = self.nl; cua = n.cua; c = cua.nl; ts = self.ts; h = z["h"]; truc = h // 2
        r = self._nem_xet(x, y, h, i0)
        if r is None or r[0][0] != z["id"]: return self._nl_bo("het_dang_nem")
        b, d, t1, t2, dg, p = r; k, bien = nua_o.lan_tieu(x, y, h, c); lan = (truc, i0 // COT if truc == 0 else i0 % COT)
        if k != lan[1] or bien < nua_o.so_mon(c, "nem_bien")[truc]:           # sát ranh hàng / cột: tiêu có thể bay làn bên -> lùi vào 1 khung
            z["lui"] += 1; z["mat"] = False
            return self._nl_bo("sat_ranh_lan") if z["lui"] > 3 else (vao, False, "nem", "ném lệch: lùi khỏi ranh")
        san_t, den = cua.san_no({b[0]: (now + t1, now + t2)}); ok, vi, xau, het = cua.duyet_dung(x, y, san_t, den, lan, may=self._may_tha(x, y))
        if not ok:
            if vi == "thuoc" and e < a0 and z["lui"] <= 3: z["lui"] += 1; z["mat"] = False; return ra, False, "nem", "ném lệch: ra thêm"
            return self._nl_bo("cua:" + vi)
        if not self._bam("dart", now, nem=(i0, h, b[0], d)):
            return (None, False, "nem", "ném lệch: chờ phím món") if self.nl else None
        self._ghi_xet("dart", b[1], self.kq_nem, "", True, dg[0]); cx, cy = tam_px(i0); px = (round(x - cx, 1), round(y - cy, 1)); self.nl = None
        cua.dang_no[b[0]] = (now + t1, now + t2); self.cho_nem = {"id": b[0], "t": now, "d": d, "tn": b[3], "vung": frozenset(dg[4]), "muon": now + t2, "ra": None, "loi": "lech"}
        self.dung = {"kieu": "nem", "t": now, "x": x, "y": y, "lan": lan, "xau": xau, "o": i0}
        self._theo_mo("nem", now, id=b[0], loi="lech", d=d, h=h, px=px, giu=None, chong=round(xau))
        self.ghi(now, "nem", dg, b[1], now + (t1 + t2) / 2, self.kq_nem, (b[0],), d=d, minh=b[4], muc="nhot", may_vung=sum(o_cua(q["x"], q["y"]) in dg[4] for q in n.td.dich), p_may={k_: round(q, 2) for k_, q in p.items()}, loi="lech", px=px, mat=self._mat(), huong=h, chong=round(xau), cho=round(now - z["t0"], 3))
        return None, False, "nem", "ném lệch: đã ném, đứng yên"

    def _dung_bo(self, vi, xong=False):
        z = self.dung; self.dung = None; n = self.nao; cx, cy = tam_px(z["o"])
        self.sk("pro_dung_lech", gio=round(n.ban.mau.gio, 2), kieu=z["kieu"], kq="xong" if xong else "bo", vi=vi, sau=round(n.now - z["t"], 3), chong=round(z["xau"]), px=(round(n.ban.minh.x - cx, 1), round(n.ban.minh.y - cy, 1))); return None

    def _dung_nhip(self, x, y, giu, i0):
        """đã ném / kích từ tư thế lệch: ĐỨNG YÊN tới khi tia tắt. Mỗi nhịp soát lại bằng lịch thật (mọi đợt tia tới thân trong dung_xa giây): thước báo dính, hoặc thân bị trôi khỏi chỗ đã duyệt, thì trả quyền cho não chạy"""
        n = self.nao; now = n.now; z = self.dung; cua = n.cua; c = cua.nl; ts = self.ts
        if abs(x - z["x"]) + abs(y - z["y"]) > 6.0: return self._dung_bo("troi")
        ok, vi, xau, _ = cua.duyet_dung(x, y, lan=z["lan"], may=self._may_tha(x, y)); z["xau"] = max(z["xau"], xau)
        if not ok: return self._dung_bo(vi)
        if z["kieu"] == "kip" and cua.xa and now - self.t_kich > ts["cho_kich"]:      # Space đầu không ăn (đo: 0 / 110 khi đã chờ đủ 120 ms): còn đứng được thì kích lại tại chỗ
            if now - z["t"] > 1.2: return self._dung_bo("kich_khong_an")
            if now - n.t_space > 0.07:
                r = self._kich_lech(x, y, i0, None)
                if r is not None: return r
        if vi == "ngoai" and not (self.cho_nem if z["kieu"] == "nem" else cua.xa) and now - z["t"] > 0.1: return self._dung_bo("", True)
        return None, False, "nem" if z["kieu"] == "nem" else "ra_kip", "đứng lệch chờ nổ"

    # -- Bóng điều khiển: đặt xong lướt ra góc dưới ô bên, đủ kich_sau_dat giây + thước báo không dính thì kích rồi đứng yên
    def _kl_mo(self, x, y, i0):
        n = self.nao; now = n.now; ts = self.ts; cua = n.cua; c = cua.nl; san = n.san
        if not ts.get("kip_lech") or self.nl or self.dung: return
        cho = {q[0] for q in cua.cho}; cx, cy = tam_px(i0); (x0, x1), (y0, y1) = nua_o.so_mon(c, "kip_x"), nua_o.so_mon(c, "kip_y"); phu = n.phu(i0)[0]; tot = None; vi = self._lech_vi() or "khoi"
        for s in (1, -1) if vi == "khoi" else ():
            g = nua_o.o_goc(i0, s)
            if g is None or any(not san.di[q] or q in san.bong or q in cho for q in g): continue
            if san.khoang[g[2]]: vi = "o_cheo_co_tia"; continue
            if any(max(abs(e["x"] - px), abs(e["y"] - py)) < c["may_xa"] for e in n.td.dich for px, py in (tam_px(g[1]), tam_px(g[2]))): vi = "may_sat"; continue
            qx, qy = cx + s * (x0 + x1) / 2, cy + (y0 + y1) / 2; tia = phu | {q for q in nua_o.o_than(qx, qy, c["sai_so"][0]) if any(a < now + 1.0 for a, _ in san.khoang[q])}
            if not nua_o.dung_lech(qx, qy, tia, None, c)[0]: vi = "thuoc"; continue
            k = (abs(qx - x), s)
            if tot is None or k < tot: tot = k
        if tot is None: self.sk("pro_kip_lech_khong", gio=round(n.ban.mau.gio, 2), o=i0, vi=vi, px=(round(x - cx, 1), round(y - cy, 1))); return      # nhánh không dùng được kiểu lệch: dk (mạng / khiên / bảng / nhịp dài / tốc) | khoi (khối 2 x 2 không trống) | o_cheo_co_tia | may_sat | thuoc
        self.kl = {"P": i0, "s": tot[1], "t0": now, "vt": None}; self.sk("pro_kip_lech_vao", gio=round(n.ban.mau.gio, 2), o=i0, phia=tot[1], px=(round(x - cx, 1), round(y - cy, 1)))

    def _kl_bo(self, vi):
        z = self.kl; self.kl = None; n = self.nao; self.sk("pro_kip_lech_bo", gio=round(n.ban.mau.gio, 2), o=z["P"], vi=vi, sau=round(n.now - z["t0"], 3)); return None

    def _kl_nhip(self, x, y, giu, i0):
        n = self.nao; now = n.now; z = self.kl; cua = n.cua; c = cua.nl; san = n.san; P = z["P"]; s = z["s"]; ts = self.ts
        vi = "bong_mat" if not self.kip else "qua_han" if now - z["t0"] > 0.35 else "roi_o" if i0 not in (P, P + s) else "" if self._lech_duoc() else "dieu_kien"
        if vi: return self._kl_bo(vi)
        cx, cy = tam_px(P); (x0, x1), (y0, y1) = nua_o.so_mon(c, "kip_x"), nua_o.so_mon(c, "kip_y"); v = san.v; dt = min(n.dt_mau, n.ts["du_doan"]) if n.dt_mau > 0 else n.ts["du_doan"]
        px, py = (x + VEC[giu][0] * v * dt, y + VEC[giu][1] * v * dt) if giu is not None else (x, y); ex, ey = (px - cx) * s, py - cy      # mép gần theo chỗ SẮP tới, mép xa theo chỗ thật (như ném lệch)
        if y - cy > y1 or (x - cx) * s > x1: return self._kl_bo("qua_diem")      # trôi quá vùng: không lắc ngược lại (mất giờ, máy kịp chạy), trả cho cách cũ kích ngay khi cửa cho
        if ey < y0: return 2, False, "ra_kip", "kích lệch: xuống góc"
        if ex < x0: return (0 if s > 0 else 1), False, "ra_kip", "kích lệch: lướt ra"
        if giu is not None: z["vt"] = None; return None, False, "ra_kip", "kích lệch: nhả"
        if z["vt"] is None or abs(x - z["vt"][0]) + abs(y - z["vt"][1]) > nua_o.so_mon(c, "dung_yen"): z["vt"] = (x, y); return None, False, "ra_kip", "kích lệch: đợi đứng yên"
        if not cua.xa or now - self.kip.get("bam", -9.0) < ts.get("kich_sau_dat", 0.0) or now - n.t_space <= 0.07: return None, False, "ra_kip", "kích lệch: chờ đủ giờ"
        r = self._kich_lech(x, y, i0, z)
        return r if r is not None else self._kl_bo("cua")

    def _kich_lech(self, x, y, i0, z):
        """đang ĐỨNG YÊN ở điểm lệch: thước + cửa đứng lệch cho thì Space kích mọi Bóng điều khiển của mình rồi đứng tiếp -> quyết định | None (cửa bác)"""
        n = self.nao; now = n.now; cua = n.cua; ts = self.ts; ids = [i for i in cua.xa if i in n.ban.bong]
        if not ids: return None
        e = (now + ts["kich"][0], now + ts["kich"][1])
        ok, vi, xau, _ = cua.duyet_kich_lech(x, y, {i: e for i in ids}, self._may_tha(x, y))
        if not ok:
            if z is not None: self.sk("pro_kip_lech_khong", gio=round(n.ban.mau.gio, 2), vi=vi, chong=round(xau))
            return None
        o = cs(n.ban.bong[ids[0]].o); cx, cy = tam_px(o); dg = n.td.danh_gia([cs(n.ban.bong[i].o) for i in ids], now + ts["kich_tb"], ts["kich_tb"]); self.t_kich = now; cua.dang_no.update({i: e for i in ids}); px = (round(x - cx, 1), round(y - cy, 1))
        if z is not None: self.kl = None; self.dung = {"kieu": "kip", "t": now, "x": x, "y": y, "lan": None, "xau": xau, "o": o}
        self._theo_kich(now, "lech", px, xau)
        self.ghi(now, "kip", dg, o, now + ts["kich_tb"], self._xet_kich(ids), ids, gia=round(now - self.kip["hien"], 2) if self.kip else None, loi="lech", px=px, chong=round(xau), dat_kich=round(now - self.kip["bam"], 3) if self.kip and self.kip.get("bam") else None, **self.ld.ghi_kip())
        return None, True, "ra_kip", "kích lệch"

    # -- GÓI C việc 4: theo dõi kết quả từng cú ném / từng quả Bóng điều khiển để chấm (ghi 1 dòng khi đã qua 1 s sau lúc nổ / hụt)
    def _theo_mo(self, kieu, now, **kw):
        m = self.nao.ban.minh
        self.theo.append({"kieu": kieu, "t": now, "t_truoc": now, "t_huong": None, "t_no": None, "hut": False, "px_no": None, "dinh": False, "auto": self.nao.tui.get("autoshield"), "thu": m.thu, "khien": m.khien, "kich": [], **kw})

    def _theo_kich(self, now, loi, px, xau=None):
        z = next((q for q in self.theo if q["kieu"] == "kip" and q["t_no"] is None), None)
        if z is None: self._theo_mo("kip", self.kip["bam"] if self.kip and self.kip.get("bam") else now, id=self.kip and self.kip["id"], loi=loi, co_bam=bool(self.kip and self.kip.get("bam")), giu=self.nao.giu_h); z = self.theo[-1]
        z["kich"].append(round(now - z["t"], 3)); z["loi"] = loi; z["px_kich"] = px
        self.cho_space = (z, now)
        n = self.nao; m = n.ban.minh; i = z["id"]
        self.cho_bom_kich.append(dict(mau=now, gui=None, id=i, ids=frozenset(n.cua.xa), cu=frozenset(n.ban.bong),
                                     o=nua_o.bom_roi_diem([(m.x, m.y)], n.cua.nl)[0], lan=len(z["kich"]),
                                     o_kip=cs(n.ban.bong[i].o) if i in n.ban.bong else None))
        if xau is not None: z["chong"] = round(xau)

    def _theo_nhip(self, now):
        """gọi mỗi nhịp từ doc(): phím hướng kế tiếp sau cú ném, quả nổ lúc nào, mình có dính trong 1 s không"""
        n = self.nao; m = n.ban.minh; giu = n.cua.giu; a = n.tui.get("autoshield")
        for z in self.theo[:]:
            if z["t_huong"] is None and giu != z["giu"] and now > z["t"]: z["t_huong"] = round(z["t_truoc"] - z["t"], 4)      # phím đổi ở nhịp TRƯỚC (đầu vào nhịp này đã là phím mới)
            z["t_truoc"] = now
            if z["t_no"] is None and z["kieu"] == "kip" and z.get("id") is None and self.kip: z["id"] = self.kip["id"]; z["co"] = z["id"] is not None and z["id"] in n.ban.bong
            b = n.ban.bong.get(z["id"]) if z.get("id") is not None else None; z["co"] = z.get("co") or b is not None      # co: đã từng thấy quả này trên sân (chưa thấy thì "không còn trong bộ nhớ" chưa phải là đã nổ)
            if z["t_no"] is None and z["co"] and (b is not None and b.mat or z.get("id") is not None and b is None or z["kieu"] == "nem" and now - z["t"] > 0.9):
                z["hut"] = z["kieu"] == "nem" and not (b is None or b.mat); z["t_no"] = (b.t_mat if b is not None and b.mat and b.t_mat is not None else now)
                if m is not None and b is not None: cx, cy = tam_px(cs(b.o)); z["px_no"] = (round(m.x - cx, 1), round(m.y - cy, 1))
            if m is not None and (m.nhot or m.guc or z["thu"] and not m.thu or m.khien and not z["khien"] and now - self.khien_tay >= 0.6): z["dinh"] = True
            if z["auto"] is not None and a is not None and a < z["auto"]: z["dinh"] = True
            het = m is None or not n.ban.trong_tran or n.ban.xong
            if not het and (z["t_no"] is None or now < z["t_no"] + 1.0) and now - z["t"] < 6.0: continue
            self.theo.remove(z); chung = dict(gio=round(n.ban.mau.gio, 2), loi=z["loi"], dinh=z["dinh"], px_no=z["px_no"], chong=z.get("chong"), du=z["t_no"] is not None and now >= z["t_no"] + 1.0)
            if z["kieu"] == "nem": self.sk("pro_nem_kq", **chung, d=z["d"], huong=z["h"], px=z["px"], trung=z["t_no"] is not None and not z["hut"], no_sau=None if z["t_no"] is None else round(z["t_no"] - z["t"], 3), huong_sau=z["t_huong"])
            else: self.sk("pro_kip_kq", **chung, co_bam=z["co_bam"], dat_kich=z["kich"][0] if z["kich"] else None, bam_lai=max(len(z["kich"]) - 1, 0), kich=z["kich"], px_kich=z.get("px_kich"), no=z["t_no"] is not None, no_sau=None if z["t_no"] is None else round(z["t_no"] - z["t"], 3))

    def trong_vung(self, x, y, vung):
        """Tâm hoặc thân còn trong vùng, kể cả khi thân vắt qua nhiều ô tia."""
        if not vung: return False
        san = self.nao.san
        return (o_cua(x, y) in vung or san.o_trung(x, y) in vung or
                sum(dien_tich_chong(x, y, o_(j)) for j in vung) >= san.dien_tich)

    def loi_nem(self, kq, vung):
        """Trong các đường đã duyệt ở nhịp này, lấy ô trú ngoài vùng dư nhiều nhất."""
        return max((j for j in kq.sach if j not in vung and kq.du(j) >= self.ts["du_nem"]),
                   key=lambda j: (min(kq.du(j), 9.0), -kq.sach[j]), default=None)

    def vung_nem(self):
        """vừa ném Phi tiêu, quả bị ném CHƯA nổ: vùng nổ của nó (frozenset ô) + ô trú đã duyệt lúc ném; không thì (None, None). Có khiên che hết vụ nổ thì thôi.
        NaoPro dùng để ĐI THEO lối đã duyệt: không nhận việc nằm trong vùng này, không thả bom trong vùng này cho tới khi quả nổ (soi lô 8: 161448 giây 77,53 ném xong còn chọn NỐI ngay ô 71 trong vùng)"""
        c = self.cho_nem; n = self.nao
        if not c or not c.get("vung") or n.now > c["muon"] + 0.2 or n.cua.khien_con() >= c["muon"] - n.now + 0.9: return None, None
        return c["vung"], c["ra"]

    def gio_nem(self, d):
        """(sớm, muộn) từ lúc bấm tới lúc quả cách d ô nổ"""
        ts = self.ts
        if self.toc_pt is None: return 0.04 + 0.034 * d, 0.2 + 0.055 * d      # SO_DO.md I: 0,16 s cách 2 ô, 0,37 s cách 7 ô; để rộng 2 phía
        return ts["tre_mon"] * 0.5 + 0.9 * d / self.toc_pt, ts["tre_mon"] + 1.1 * d / self.toc_pt + 0.12

    def _dinh(self, x, y, i0, suat, k, giua):
        n = self.nao; now = n.now; cua = n.cua; ts = self.ts; cho = now - self.t
        def bo(vi):
            if self.o in cua.dinh: self.dinh_sot[self.o] = [now, True]      # bỏ đòn khi Đinh đã nằm sàn: nhớ để dọn (mon.dinh_don)
            self.sk("pro_dinh_bo", buoc=self.buoc, vi=vi, cho=round(cho, 2)); self.buoc = None; self.t_danh = now - ts["cach_don"] + 0.4; return False, "bo_dinh"
        if i0 != self.o:
            if self.buoc in ("khien", "dinh") and self.t_mon.get("pin", -9) < self.t and giua and i0 not in n.san.bong: self.o = i0      # chưa bấm Đinh: đánh luôn ở ô mới
            elif cho > 0.35: return bo("roi_o")
            else: return False, "cho_ve_o"
        if self.buoc == "khien":
            if k > ts["khien_can"]: self.buoc = "dinh"; self.t = now
            elif cho > 0.45: return bo("khien_khong_len")
            return False, "don_dinh"
        if k < (ts["khien_can"] if self.buoc == "dinh" else ts["khien_tha"]): return bo("khien_sap_het")
        if self.buoc == "dinh":                                               # CANH TRƯỚC khi đặt: địch còn trong vùng lúc bom nổ (~0,16 s nữa), không sắp dính quả khác, mình thả được ngay
            if self.o in cua.dinh: self.buoc = "tha"; self.t = now
            elif self.t_mon.get("pin", -9) < self.t:
                dg = n.td.danh_gia([self.o], now + ts["dinh_no"], ts["dinh_no"], n.suc)
                if cho > ts["canh"]: return bo("dich_di_mat")
                kq = self._xet_dinh(self.o, ts["dinh_no"], self.khi.sap_dinh()); dat = self._hoi(self.khi.dat_dinh, kq, dg); self._ghi_xet("pin", self.o, kq, "" if dat else kq and kq.ly_do or "cach_cu", False, dg[0])
                self.xet_pin = (now, self.o, kq, False)
                if dat and suat > 0 and k > ts["khien_can"] + 0.15 and max(abs(x - tam_px(i0)[0]), abs(y - tam_px(i0)[1])) <= 12 and cua.duyet_dinh(x, y, self.o, True): self._bam("pin", now)
            elif now - self.t_mon["pin"] > 0.45: return bo("dinh_khong_an")      # đếm từ lúc BẤM Đinh (hiện sau ~0,08 s), không từ đầu bước: canh địch 0,76 s rồi mới bấm thì 0,05 s sau đã bỏ đòn, phí Đinh + để sót Đinh trên sàn (diễn tập hạt 70)
            return False, "don_dinh"
        # ĐÃ ĐẶT ĐINH: thả bom NGAY, không canh nữa (người dùng 19/12: không được xịt Đinh)
        if suat > 0 and cua.duyet_dinh(x, y, self.o): self.ghi(now, "dinh", n.td.danh_gia([self.o], now + 0.07, 0.07, n.suc), self.o, now + 0.065, khien=round(k, 2), cho=round(cho, 3)); self.buoc = None; return True, "tha_dinh"
        if cho > 1.4: return bo("khong_tha_duoc")                             # Đinh đã tiêu: còn khiên thì cứ đợi cửa mở (hết khiên đã có luật khien_sap_het ở trên)
        return False, "cho_tha_dinh"

    # ---- BẪY + tàng hình (ở bảng V, phải đứng yên ~0,3 s): Keo, Bẫy chuột, Vỏ chuối, Bóng tàng hình. Gọi lúc đang yên
    BAY = {"trap": "net", "glue": "glue", "banana": "banana"}
    bang_huy = False
    def dat_bay(self, i0, now):
        """tên món nên đặt ngay tại chỗ, hoặc None. Bẫy: ô địch hay qua (lan_can cao, ít lối); Bẫy chuột cần 2 thùng kẹp 2 bên. Tàng hình: lúc đủ suất sắp rải"""
        n = self.nao; ts = self.ts["bay"]; san = n.san
        if now - self.t_bay < ts["cach"] or self.cho_bay or not self.n_o_bay: return None
        loi = sum(san.di[j] and j not in san.bong for _, j in BEN[i0]); ke = dict(BEN[i0]); la_thung = lambda h: ke.get(h) is not None and san.luoi[ke[h]] == "2"
        if i0 not in self.o_bay and not san.khoang[i0]:
            # Bẫy chuột: THÔI (19/12: 3 lần đặt không bắt được máy nào, trận 121015 giây 27,9 mình giẫm lại bẫy của mình và bị nhốt, Khiên tự động không cứu)
            if self.khi.bay(i0, loi)[1]:
                for m in ("glue", "banana"):
                    if n.con(m): return m
        if n.con("hbomb") and self.khi.tang_hinh(now): return "hbomb"
        return None

    def da_dat_bay(self, mon, i0, now): self.t_bay = now; self.cho_bay = (mon, i0, now); self.sk("pro_bay", mon=mon, o=i0, gio=round(self.nao.ban.mau.gio, 2))

    def theo_bay(self, s, now):
        """bộ nhớ: bẫy có lên sàn không; địch nào dính keo (+0xd4) / bẫy (+0xd3) / trượt (+0xe0); tàng hình có trừ món không"""
        n = self.nao; tho = s.get("tho") or {}; o = {}
        for b in tho.get("bay") or ():
            c, r = struct.unpack_from("<2i", b, 0); o[r * COT + c] = b[8:8 + min(b[31], 22)].decode("ascii", "replace")
        self.o_bay = o; n.tt.o_bay = o
        if self.cho_bay:
            mon, i, t = self.cho_bay; t = max(t, self.t_mo_xong)
            if mon == "hbomb": len_ = n.tui.get("hbomb", 0) < self.hb
            else: len_ = o.get(i) == self.BAY[mon]
            if len_: self.sk("pro_bay_len", mon=mon, o=i, sau=round(now - self.cho_bay[2], 2)); self.cho_bay = None; self.het_tang = now + 16 if mon == "hbomb" else self.het_tang
            elif self.bang_huy: self.sk("pro_bay_huy", mon=mon, o=i); self.cho_bay = None; self.bang_huy = False; self.t_bay = now - self.ts["bay"]["cach"] + 1.5      # bảng đóng vì nguy: chưa tốn món, thử lại sớm
            elif now - t > 0.8 and not n.mo_bang: self.sk("pro_bay_hut", mon=mon, o=i); self.cho_bay = None
        self.hb = n.tui.get("hbomb", 0) if not self.cho_bay else self.hb
        if n.mo_bang: self.t_mo_xong = now
        for k, e in enumerate(tho.get("nguoi") or ()):
            q = s["nguoi"][k]
            if q["minh"] or len(e) < 0xe4: continue
            for ten, off in (("net", 0xd3), ("glue", 0xd4), ("truot", 0xe0)):
                z = bool(e[off]); cu = self.dinh_bay.get((q["id"], ten), False)
                if z and not cu: self.sk("pro_bay_dinh", ai=q["ten"], loai=ten, gio=round(n.ban.mau.gio, 2), o=o_cua(q["x2"], q["y2"]))
                self.dinh_bay[q["id"], ten] = z

    # ---- chỗ đi ----
    def ung_vien(self, kq, nen, ds):
        """đang có kíp: chạy khỏi vùng nổ NGAY; đang mở đòn Đinh: ở yên ô đó"""
        n = self.nao; now = n.now
        if self.kip:
            o = [cs(n.ban.bong[i].o) for i in n.cua.xa if i in n.ban.bong] or ([self.kip["o"]] if self.kip["o"] is not None else [])
            if not o: return
            vung, _ = n.td.vung_no(o, now + 0.2, n.suc); lau = max(now - self.kip["hien"] - 0.6, 0.0)
            for i, t in kq.sach.items():
                if i not in vung and not n.san.khoang[i] and t - now < 1.2 + lau: ds.append((nen.get(i, 0.0) + 24.0 + 20.0 * min(lau, 2.0) - 22.0 * min(t - now, 1.2 + lau), "ra_kip", i, "ra khỏi tia rồi kích", None))
        elif not self.buoc and self.con("dart") > 0 and self.khi.ranh(now) and not self.cho_nem and not n.tt.ngung_noi: self._cho_nem(kq, nen, ds)
        elif self.buoc and self.o is not None and self.o in kq.sach: ds.append((40.0, "dinh", self.o, f"đòn Đinh: {self.buoc}", None))

    def _cho_nem(self, kq, nen, ds):
        """chỗ đứng ném Phi tiêu cho cụm của MÌNH nổ sớm: tìm bằng ../mon/vong.tim_nem (thẳng hàng, đường trống, ném xong bước ngang khỏi tia kịp); chỉ đi khi có địch không kịp ra"""
        n = self.nao; now = n.now; ts = self.ts
        if n.luot % 3 == 2 and not n.nhe and now - self.t_tim_nem > 0.12 and not n._sat_noi():
            self.t_tim_nem = now; self._nem_uv = {}; tt = n._tt_chung(1)
            self.t_nem_bo = {k: t for k, t in self.t_nem_bo.items() if t > now}
            ids = {b[1]: b[0] for b in n.td.bong if ts.get("nem_bom_dich") or b[4] is True}
            dich = ts.get("nem_bom_dich") and self.ld.c["tieu_cum"]; cua_dich = []
            for v in vong.tim_nem(tt, cua_minh=not dich):
                if v.bom not in ids: continue
                if tt.bong[v.bom][2] is not True:
                    if dich and tt.bong[v.bom][2] is False and v.bom in ids: cua_dich.append(v)      # GÓI B việc 1b: cụm có bom ĐỊCH: chấm bằng P trúng cả chuỗi (lap_don.nem_dich), không qua công thức cũ
                    continue
                p = sum(q * n._gia_dich(k) for k, q in vong.cham_nem_du(tt, v).items())
                if p >= ts["p_nem"] and p >= self.khi.nguong("dart"):
                    self._nem_uv[v.dung, ids[v.bom]] = (p, v.h, v.toi + v.bay + v.som)
            if cua_dich: self.ld.nem_dich(tt, cua_dich, ids, self._nem_uv)
        if not self._nem_uv: self.nho_nem = {}; return
        # Một chỗ có thể ném nhiều quả. Lọc theo đúng ID trước khi chọn hướng tốt nhất.
        self.nho_nem = nho = {}
        for (i, ma), z in self._nem_uv.items():
            if now < self.t_nem_bo.get((i, ma), -9.0): continue
            if not ts.get("nem_bom_dich"):
                qua = self._qua_nem(i, z[1])
                if qua is None or qua[0][0] != ma: continue
            if i not in nho or z[0] > nho[i][0]: nho[i] = z
        for i, (x, h, no) in nho.items():
            t = kq.sach.get(i); t = t if t is not None and t < no - 0.8 else min((v[0] for k, v in kq.moi_nut() if k >> 4 == i and v[0] < no - 0.8), default=None)
            if t is not None and t - now < 0.9: ds.append((nen.get(i, 0.0) + n.d["co_viec"] + n.d["don"] * min(x, 1.5) / (t - now + n.d["goc"]), "nem", i, "chỗ ném phi tiêu", (0, t, no, t)))

    def huong_nem(self, i0):
        """đang ở ô ném: quay mặt về phía bom"""
        z = self.nho_nem.get(i0); return z[1] if z else None

    def cuu(self):
        """hết đường: bật khiên tay nếu tia sắp tới"""
        n = self.nao; now = n.now; m = n.ban.minh
        if self.con("khien") <= 0 or n.cua.khien_con() > 0 or now - self.khien_tay < 0.5: return
        i = n.san.o_trung(m.x, m.y); ks = [a for a, b in (n.san.khoang[i] if i is not None else ()) if b > now]
        if ks and ks[0] - now < self.ts["cuu_truoc"] and self._bam_khien(now): self.sk("pro_khien_cuu", gio=round(n.ban.mau.gio, 2), con=round(ks[0] - now, 2))
