"""NÃO SĂN BOSS = não né (nao/viec.py) + đánh. KHÔNG có boss: chạy y nguyên não né (cùng quyết định từng nhịp).

    nao = NaoBoss(so, ts, tsb, dong_doi=(...)); qd = nao.quyet(ban, tam, s, sks, giu); nao.bam = [món cần bấm nhịp này]
Vẫn 1 luật cứng (cua_boss.py) + chấm điểm: thêm nước "ap_sat" (tới ô đánh được đòn 1), "chan" (bóng thường chặn lối boss), "danh" (giữ ô trong đòn), "keo" (tới ô đón đường thả keo).
Boss chết ở lần nhốt thứ so_chet (Dark Hero 5, Super Fighter 3): chỉ lao tới chạm ở lần đó; các lần trước thì chuẩn bị đòn kế.
Đồ cứu cạn (hết khiên + Kim, pet không chắc): GIỮ MẠNG, đánh từ xa bằng bóng thường + Keo + bóng điều khiển.
danh = False: nick CHỈ NÉ (xyztt): không ra đòn, vẫn né chiêu + khiên che chiêu + khiên cứu + pha nhặt vàng (nhat_vang.py).
"""
from cua_boss import CuaBoss, TamBoss
from giu_phim import toi_diem
from doc_boss import DocBoss
from don import Don
from duong import BEN, MAI, cs, o_, tam_px, buoc_tu, o_cua, phu_nho
from mo_hinh_boss import MoHinhBoss
from nhat_vang import NhatVang
from thong_tin import ThongTin
import viec as _viec
from viec import BoNao, NGOAI

_viec.TEN_VIEC.update(ap_sat="ÁP SÁT BOSS", chan="chặn lối boss", danh="RA ĐÒN", vang="nhặt vàng", tui="LẤY TÚI ĐỎ", cham="LAO TỚI CHẠM", keo="đón đường thả KEO", dat_xa="tới chỗ thả bóng điều khiển", roi="RA KHỎI TIA", noi_day="NỐI DÂY TRÚNG BOSS")


class TinBoss(ThongTin):
    """Sâm sắp hết thì tính đường bằng tốc GỐC: đường đang tính bằng tốc Sâm mà hết giữa chừng là không kịp"""
    tran_toc = None
    tre_mang = 0.0
    def tre_them(self, now): return max(super().tre_them(now), self.tre_mang)
    def toc(self, now): v = super().toc(now); return min(v, self.tran_toc) if self.tran_toc else v


class NaoBoss(BoNao):
    def __init__(self, so, ts, tsb, dong_doi=(), su_kien=None, xem=False, coi_la_boss=None, danh=True):
        self.tsb = tsb; self.sk = su_kien or (lambda *a, **k: None); self.db = DocBoss(tsb, dong_doi, coi_la_boss); self.mh = MoHinhBoss(tsb); self.don = Don(tsb, self.sk); self.bam = []; self.boss = None; self.danh = danh; self.nv = NhatVang(tsb["vang"], self.sk)
        super().__init__(so, ts, xem); self.tt = TinBoss(ts); self.cua = CuaBoss(so, ts, tsb, self.tt); self.d_ne, self.d_boss = ts["diem"], {**ts["diem"], **tsb["diem"]} if danh else ts["diem"]; self.xoa()

    def xoa(self):
        super().xoa()
        if hasattr(self, "mh"): self.db.xoa(); self.mh.xoa(); self.don.xoa(); self.bam = []; self.boss = None; self.t_chet = self.t_mat = None; self.so_dinh = 0; self.xong_sam = True; self.tt.tran_toc = None; self.vung = {}; self.dang = (None, -1); self.ca_cham = None; self.pet = 0; self.t_minh_nhot = None; self.sup_tu = None; self.nv.xoa(); self.so_nhot = 0; self.keo_cu = False; self.dd_khien = {}; self.giu_mang = False; self.yeu = False; self.goi = None; self.t_goi = None; self.t_xau = -9.0; self.lang = (0.0, -9.0); self.tre_bong = {}; self.da_hien = set(); self.mang_xau = False; self.t_dau = None

    def dat_do(self, o_do, tui): self.don.o_do, self.don.tui = list(o_do), tui

    def quyet(self, ban, tam, s, sks, giu):
        self.bam = []
        if any(k.loai == "tran_moi" for k in sks): self.xoa()
        if not ban.trong_tran or ban.minh is None or ban.luoi is None: return super().quyet(ban, tam, s, [k for k in sks if k.loai != "tran_moi"], giu)
        now = s["t"]; la_minh = lambda i, g=tam: bool(g.tam_cua(i) and g.tam_cua(i).minh); b = self.db.cap_nhat(s, ban, la_minh)
        co = b is not None and b.song; c = self.tsb["chieu"]
        if co: self.t_chet = self.t_mat = None
        elif self.db.da_thay and self.t_chet is None and not (b is None and (ban.xong or ban.mau.con <= 0)):      # hết giờ thì danh sách người bị xoá: không phải boss chết
            self.t_mat = self.t_mat or now
            if b is not None or now - self.t_mat > self.tsb["cho_mat_boss"]: self.t_chet = now; self.sk("boss_chet", gio=round(ban.mau.gio, 2), bien_mat=b is None, so_nhot=self.db.so_nhot); self.don.bo(now, "boss_chet")
        self.boss = b if co else None; self.cua.vang = self.t_chet is not None; self.d = self.d_boss if co else self.d_ne; bat = self.db.da_thay; cua = self.cua
        self.so_nhot = max(self.db.so_nhot, int((s.get("so_nhot") or {}).get(self.db.id, 0))); self.so_chet = self.tsb["ma_boss"].get(self.db.ma, {}).get("so_chet")
        self.cuoi = bool(self.so_chet) and self.so_nhot >= self.so_chet                  # lần nhốt này là lần CHẾT
        self.sap_guc = co and b.nhot and self.db.t_nhot is not None and (self.cuoi and self.so_chet == self.tsb["ma_boss"][self.db.ma].get("chac_chet") or now - self.db.t_nhot > c["nam_chet"])      # Dark Hero chết ở lần 5 hoặc 6: lần 5 chưa chắc, chỉ coi là gục khi nó nằm lâu
        if bat:
            self._theo_mang(s, ban, now)
            self.tt.minh = next((n for n in s["nguoi"] if n["minh"]), {}); tam = TamBoss(tam, self.tsb["tam_boss"]); cua.dat_trang_thai(True, self.db.dinh, self.db.xa, now); self.don.theo_khien(now, cua.het_khien, cua.k_het or 0.0); cua.o_boss = o_cua(b.x, b.y) if co and not b.nhot else None
            self._theo_dong_doi(s, now); self.t_dau = now if self.t_dau is None and ban.mau.gio > 0 else self.t_dau; nh = self.db.t_nhot or self.db.t_thoat; moc = max(self.t_dau or now, nh); self.don.lau = now - moc if co else 0.0; self.don.song_da = co and self.db.co_chieu and self.so_nhot >= 1 and now - nh < c["song_da"]; self.don.chac = bool(self.so_chet) and self.so_nhot >= self.so_chet - 1 and (self.keo_cu or b is not None and b.nhot)
            self.don.ho_luc = now + self.tsb["bat_tu_boss"] + max(0.0, c["thoat_nhot"] - (now - (self.db.t_nhot or now))) if co and b.nhot else now + max(b.khien, self.tsb["bat_tu_boss"] - (now - self.db.t_thoat) if b.bat_tu else 0.0, 0.3 if b.bat_tu and now - self.db.t_thoat > self.tsb["bat_tu_boss"] else 0.0) if co else 0.0      # giờ boss bắt đầu ăn được dame
            self._theo_keo(s, b, now, co); self.don.co_chieu = self.db.co_chieu; con_sam = self.don.sam_het - now if self.don.sam_het > now else self.sup_tu + self.tsb["pet"]["superman_dai"] - now if self.sup_tu else 0.0; self.tt.tran_toc = self.don.goc[2] * self.ts["px_moi_toc"] if self.don.goc and 0 < con_sam < self.tsb["sam_sap_het"] else None
            self.xong_sam = not (self.danh and co) or self.don.vao_tran(now, ban.mau.gio, self.tt.minh, self.bam)
            cua.chieu = self.db.chieu; song = self.db.chieu_song(ban); cua.che = self.don.che_chieu(now, song, cua, self.bam) and not ban.minh.nhot
            cua.sap_thoat = ((int(b.x // 40), int(b.y // 40)), max(now, self.db.t_nhot + c["thoat_som"])) if co and b.nhot and self.db.co_chieu and not self.sap_guc and self.db.t_nhot else None
            cua.du_kien = None                                              # boss đang nhốt, sắp thoát ra chiêu mà mình hết khiên: chạy khỏi vùng ngay từ bây giờ
            if co and b.nhot and not self.sap_guc and self.db.co_chieu and self.don.co_khien() == 0 and self.db.so_nhot <= c["so_toi_da"]: cua.du_kien = (int(b.x // 40), int(b.y // 40), max(now, self.db.t_nhot + c["thoat_nhot"]))
            for k in sks:
                if k.loai == "bong_mat" and k.du["id"] in self.tt.bong_minh: self.don.thay_no(k.du["id"], (k.du["c"], k.du["r"]), k.t)
        else: self.tt.tre_mang = 0.0; cua.dat_trang_thai(False, set(), set(), now); cua.chieu = {}; cua.che = False; cua.du_kien = cua.sap_thoat = None
        if co: self.mh.cap_nhat(b, now, self.keo_cu)
        m_ = self.tt.minh; self.yeu = co and self.danh and not self.keo_cu and (self.don.co_sam(now) or (m_.get("suc") or 0) < 5 or (m_.get("bong") or 0) < 4)
        self.don.dang_keo = self.keo_cu; self.giu_mang = co and self.danh and (self._cuu_con() < 1 or self.mang_xau)
        if co and self.danh: self.d = {**self.d_boss, **self.tsb["diem_giu_mang"]} if self.giu_mang else self.d_boss
        if self.yeu: self.d = {**self.d, **self.tsb["diem_yeu"]}                    # hết Sâm mà chỉ còn 2 bóng / tầm 2 thì gần như không trúng ai (3 trận lô 2 đứng ở 2 / 2 suốt 50 s): phá thùng lấy đồ
        self._theo_minh(s, ban, now)
        if self.ca_cham and (not co or not b.nhot):                         # ghi mọi lần tới gần lúc boss bị nhốt: khoảng cách gần nhất + nó gục hay thoát
            if self.ca_cham[0] < 60: self.sk("boss_cham", px=self.ca_cham[1], sau=round(now - self.ca_cham[2], 2), guc=b is not None and not b.song)
            self.ca_cham = None
        if co and b.nhot:
            p = (round(b.x - ban.minh.x2), round(b.y - ban.minh.y2)); q = max(abs(p[0]), abs(p[1]))
            if self.ca_cham is None or q < self.ca_cham[0]: self.ca_cham = (q, p, self.db.t_nhot or now)
        if self.db.so_nhot > self.so_dinh:
            self.so_dinh = self.db.so_nhot; tn = self.don.t_no; self.sk("boss_dinh", lan=self.so_dinh, tu_no=None if tn is None else round(now - tn, 3), don=self.don.so, o=(int(b.x // 40), int(b.y // 40)), mau=b.mau)
        if bat and (self.t_chet or ban.mau.do): self.nv.dong_doi = {n.id for n in ban.may if n.id != self.db.id}; self.nv.cap_nhat(ban, sks, now, s.get("vang"), self.t_chet)
        self.muon_no = False; self.cua.giu = giu; xong = ban.xong; self.cua.dinh_ke = self._dinh_ke(ban) if bat else frozenset()
        if self.t_chet: ban.xong = 0                                        # trận đã gặp: gục -> 5,0 s nhặt đồ rồi mới hết; giữ chơi tới khi rời màn trận
        try: q = super().quyet(ban, tam, s, [k for k in sks if k.loai != "tran_moi"], giu)
        finally: ban.xong = xong
        sat = self.mang_xau and q.viec != "nhot" and not q.sach and q.du < 0.6 or self.don.con("needle") == 0 and q.viec != "nhot" and (q.muc == 1 or not q.sach and q.du < 0.12)      # hết Kim: suýt soát là bật khiên luôn, khiên giữ tới lúc chết là phí (070355 gục còn 2 Khiên)
        if bat and (q.muc == 2 or q.viec == "cuu_nguy" or sat) and not ban.minh.nhot and self.cua.khien_con() <= 0 and not cua.chieu_gan(now) and self.don._bam_khien(("shield", "shieldplus", "tshield"), now, self.bam): self.sk("boss_khien_cuu", gio=round(ban.mau.gio, 2))
        return q

    # ---- mình bị nhốt: pet, Kim, Superman ----
    def _theo_minh(self, s, ban, now):
        m = ban.minh; sup = bool(self.tt.minh.get("toi_da"))
        if sup and self.sup_tu is None: self.sup_tu = now; self.sk("boss_superman", gio=round(ban.mau.gio, 2))
        if not sup: self.sup_tu = None
        self.don.superman = sup
        if m.nhot and self.t_minh_nhot is None: self.t_minh_nhot = now
        if not m.nhot and self.t_minh_nhot is not None:
            pet = any(h and h[0] == m.id and "Pet" in (h[1] or "") for h in s.get("hieu_ung") or ()) or self.don.t_mon.get("needle", -9) < self.t_minh_nhot
            self.pet += pet; self.sk("minh_thoat", sau=round(now - self.t_minh_nhot, 3), nho="pet" if pet else "kim", pet_da_cuu=self.pet); self.t_minh_nhot = None

    def bam_kim(self, now, ban):
        """đang bị nhốt: True = bấm Kim ngay. Còn lượt pet và địch chưa tới kịp thì chờ pet vài phần trăm giây"""
        c = self.tsb["pet"]; m = ban.minh
        if self.t_minh_nhot is None or not self.co_pet or self.pet >= c["toi_da"] or now - self.t_minh_nhot > c["cho"]: return True
        return any(n.song and not n.guc and not n.nhot and n.id not in self.phe_minh and (abs(n.x2 - m.x) + abs(n.y2 - m.y)) / 333.0 < c["dich_kip"] for n in ban.may)

    def _theo_keo(self, s, b, now, co):
        """ghi lại KEO có ăn boss không: cờ dính keo (+0xd4) và tốc đo được"""
        if not co: return
        k = next((k for k, n in enumerate(s["nguoi"]) if n["id"] == self.db.id), -1); tho = (s.get("tho") or {}).get("nguoi") or ()
        d = bool(tho[k][0xd4]) if 0 <= k < len(tho) and len(tho[k]) > 0xd4 else False
        if d != self.keo_cu: self.keo_cu = d; self.sk("boss_dinh_keo", dinh=d, toc=s["nguoi"][k]["toc"], px_s=round(self.mh.v), o=(int(b.x // 40), int(b.y // 40)))

    keo_cu = False
    co_pet = True; phe_minh = frozenset()

    def _dinh_ke(self, ban):
        """ô trong tia của những Đinh đang có người khác đứng sát (<= 1,5 ô). Mình đang ở sẵn trong tia đó thì thôi (điểm tia_dinh lo việc đi ra)"""
        ra = set(); m = ban.minh; t = {o_cua(m.x + a, m.y + b) for a, b in ((0, 0), (14, 0), (-14, 0), (0, 28), (0, -6)) if 0 <= m.x + a < 600 and 0 <= m.y + b < 520}
        for i in self.db.dinh:
            px, py = tam_px(i)
            if any(n.song and not n.guc and not n.nhot and abs(n.vt[0] - px) + abs(n.vt[1] - py) < 60 for n in ban.may):
                phu = phu_nho(ban.luoi, i, 10)[0]
                if not t & phu: ra |= phu
        return frozenset(ra)

    def _theo_mang(self, s, ban, now):
        """MẠNG GIẬT: bình thường gói server không bao giờ cách nhau > 0,1 s (11 trận), trận 091523 đứng 0,6-2,2 s. Lúc đó dữ liệu là CŨ: thôi đánh, thôi bấm món, né rộng hơn"""
        c = self.tsb["mang"]; g = s.get("goi")
        if g != self.goi or self.t_goi is None:
            if self.t_goi is not None and now - self.t_goi > c["lang"]: self.lang = (now - self.t_goi, now)
            self.goi, self.t_goi = g, now
        lag = now - self.t_goi if g is not None else 0.0; tre = max(0.0, (s.get("tre_mang") or 0.0) - c["tre_thuong"])
        if lag > c["lang"] or tre > c["tre"]: self.t_xau = now
        x = now - self.t_xau < c["nghi"]
        if x != self.mang_xau: self.mang_xau = x; self.sk("boss_mang", xau=x, lang=round(max(lag, self.lang[0] if now - self.lang[1] < 0.1 else 0.0), 2), tre=round(s.get("tre_mang") or 0.0, 3))
        self.tt.tre_mang = min(c["toi_da"], max(0.0, lag - c["lang"]) + tre) if x else 0.0; self.cua.mang_tot = not x
        for i in ban.bong.keys() - self.da_hien: self.da_hien.add(i); lui = (self.lang[0] if now - self.lang[1] < 0.25 else 0.0) + (tre if x else 0.0); lui > 0.1 and self.tre_bong.__setitem__(i, min(lui, 2.5))
        self.cua.tre_bong = self.tre_bong

    def _cuu_con(self):
        """số lần còn gỡ được nếu dính: khiên, Kim; pet chỉ 60% nên tính 0,6"""
        return self.don.co_khien() + (self.cua.khien_con() > 1.0) + self.don.con("needle") + (0.6 if self.co_pet and self.pet < self.tsb["pet"]["toi_da"] else 0.0)

    def _theo_dong_doi(self, s, now):
        """[(ô nó có thể chạm trong 0,2 s tới, còn khiên đủ qua đợt nổ)] của từng đồng đội: đòn nổ NGAY thì nó không kịp né"""
        self.dd = []
        for n in s["nguoi"]:
            if n["minh"] or n["id"] == self.db.id or not n["song"] or n["guc"]: continue
            if not n["khien"]: self.dd_khien.pop(n["id"], None)
            else: self.dd_khien.setdefault(n["id"], now)
            x, y = n["x2"], n["y2"]; dx, dy = {"Right": (1, 0), "Left": (-1, 0), "Down": (0, 1), "Up": (0, -1)}.get(n.get("huong"), (0, 0)); q = 45 if n.get("di") else 0
            o = {o_cua(min(max(a, 1), 599), min(max(b, 1), 519)) for k in (0, 0.5, 1) for lx, ly in ((0, 0), (14, 0), (-14, 0), (0, 14), (0, -8)) for a, b in ((x + dx * q * k + lx, y + dy * q * k + ly),)}
            self.dd.append((o, n["id"] in self.dd_khien and now - self.dd_khien[n["id"]] < 1.6 or bool(n["bat_tu"])))      # khiên 3 s: mới bật < 1,6 s thì phủ hết tia 0,76 s
        self.don.dd_trong = self._dd_trong

    def _dd_trong(self, phu):
        """đồng đội có nằm trong tia của đòn nổ ngay này không, kể cả bóng khác bị kéo nổ theo"""
        phu = set(phu); con = [b for b in self.ban.bong.values() if not b.mat]; doi = True
        if all(an for _, an in self.dd): return False
        while doi:
            doi = False
            for b in list(con):
                i = b.r * 15 + b.c
                if i in phu: con.remove(b); phu |= phu_nho(self.ban.luoi, i, min(self.tam.tam_ne(b.id)[0], 10))[0]; doi = True
        return any(o & phu for o, an in self.dd if not an)

    dd = ()

    # ---- boss đang bị nhốt: lao tới chạm ----
    def _uv_cham(self, kq, nen):
        b = self.boss
        if b is None or not b.nhot or self.db.t_nhot is None: return []
        if self.so_chet and not self.cuoi: return []                  # chạm ở lần nhốt chưa chết được thì không ăn (Dark Hero, 4 lần thử)
        c = self.tsb["cham"]; ib = o_cua(b.x, b.y); now = self.now; t = kq.sach.get(ib)
        if t is None: t = min((v[0] for k, v in kq.moi_nut() if k >> 4 == ib), default=None)      # ô nó đang / sắp có tia: chỉ qua được khi cửa (khiên) còn cho
        if t is None: return []
        con = 99.0 if self.sap_guc else c["nhot_dai"].get(self.db.ma, c["nhot_la"]) - (now - self.db.t_nhot)
        if t - now > con + 0.03: return []                                  # không kịp: để sức lo chiêu / chạy
        if ib not in kq.sach: kq.lay_dich(ib)
        return [(nen.get(ib, 0.0) + c["diem"], "cham", ib, f"boss đang nhốt, tới sau {t - now:.2f} s", None)]

    def _chon(self, kq, *a):
        r = super()._chon(kq, *a)
        if r and r[1] == "noi_day" and r[2] not in kq.sach: kq.lay_dich(r[2])      # chỉ ô được CHỌN mới thành đích tạm; ô sắp nổ khác không được lẫn vào danh sách ô sạch
        self.dang = (r[1], r[2]) if r else (None, -1); return r

    def _huong(self, duong, i0, x, y, v, giu):
        b = self.boss
        if self.db.da_thay and duong[0][0] == i0 and (len(duong) == 1 or duong[0][2] - duong[0][1] > 0.03):      # đứng chờ mà lệch tâm > 4 px: về tâm, đừng tì vào tường (070355 giây 6,2: tì tường ở mép tia, game tự đẩy 3 px vào tia)
            cx, cy = tam_px(i0)
            if max(abs(x - cx), abs(y - cy)) > 4 and self.san.doan([(x, y), (cx, cy)], self.now)[0]: return toi_diem(v, self.ts, x, y, cx, cy, giu)
        if self.dang[0] == "cham" and b is not None and abs(b.x - x) + abs(b.y - y) < 60 and len(duong) <= 2: return toi_diem(v, self.ts, x, y, b.x, b.y, giu)      # đoạn cuối: thẳng vào tâm nó, không phải tâm ô
        return super()._huong(duong, i0, x, y, v, giu)

    # ---- chấm điểm ----
    def _ung_vien(self, kq, suat, giu, sach):
        ds = self._uv(kq, suat, giu, sach)
        if self.boss is None or self.t_chet: return ds
        d = self.d_boss if self.danh else self.tsb["diem"]; phat = {}; kh = self.cua.khien_con() > 1.0; b = self.boss; bo = (b.x / 40 - 0.5, b.y / 40 - 0.5)
        if not kh:
            for i in self.cua.xa:                                           # đứng trong tia bóng điều khiển (của mình: không kích được; của bạn: nó kích lúc nào không biết)
                z = self.ban.bong.get(i)
                if z is not None and not z.mat:
                    for j in phu_nho(self.san.luoi, z.r * 15 + z.c, min(self.tam.tam_ne(i)[0], 10))[0]: phat[j] = d["tia_xa"]
            for i in self.cua.dinh:                                         # ô có Đinh mà có NGƯỜI KHÁC đứng gần: nó thả bóng vào là nổ tức khắc (071332 giây 37,0)
                c, r = o_(i); ng = min((abs(n.vt[0] / 40 - 0.5 - c) + abs(n.vt[1] / 40 - 0.5 - r) for n in self.ban.may if n.song and not n.guc), default=99)
                if ng < 3.5:
                    for j in phu_nho(self.san.luoi, i, 10)[0]: phat[j] = min(phat.get(j, 0.0), d["tia_dinh"])
        bam = -6.0 if self.keo_cu and self.danh else 0.0      # boss dính keo: bám nó, thôi đi nhặt / farm xa (071332: 9,1 s boss hở mà không có bóng nào)
        if not phat and not self.giu_mang and not bam: return ds
        xa = self.tsb["giu_mang_o_keo" if self.keo_cu else "giu_mang_o"]                  # nó dính keo thì bò 65 px/s: lại gần được
        return [(x + (bam if v in ("nhat", "farm") else 0.0) - (0.35 * max(0.0, abs(i % 15 - bo[0]) + abs(i // 15 - bo[1]) - 2) if bam else 0.0) + (0.0 if v in ("danh", "cham") else phat.get(i, 0.0)) - (d["giu_mang"] * max(0.0, xa - abs(i % 15 - bo[0]) - abs(i // 15 - bo[1])) if self.giu_mang and v != "cham" else 0.0), v, i, chu, dl) for x, v, i, chu, dl in ds]

    def _uv(self, kq, suat, giu, sach):
        if self.t_chet: return self._uv_vang(kq, giu, sach)
        if self.boss is None: return super()._ung_vien(kq, suat, giu, sach)
        if self.boss.nhot and (self.cuoi or not self.so_chet) or not self.danh:
            ds = super()._ung_vien(kq, suat if not self.boss.nhot else 0, giu, sach); cham = self._uv_cham(kq, {z[2]: z[0] for z in ds if z[1] == "cho"})
            if cham: self.don.bo(self.now, "lao_toi_cham"); return ds + cham
            if not self.danh: return ds + self._uv_tui(kq, {z[2]: z[0] for z in ds if z[1] == "cho"})
        if self.sap_guc:                                                    # nằm chờ chết ~6 s: thôi đánh, ra giữa bàn chờ (trận đã gặp món rơi RẢI KHẮP bàn)
            self.don.bo(self.now, "boss_sap_guc"); self.o_farm = -1
            return [(x - self.d["cho_roi"] * (abs(i % 15 - 7) + abs(i // 15 - 6)), v, i, "chờ món rơi", dl) for x, v, i, chu, dl in super()._ung_vien(kq, 0, giu, sach) if v == "cho"]
        m = self.ban.minh; b = self.boss; mh = self.mh; san = self.san; now = self.now; i0 = kq.i0; cx, cy = tam_px(i0); mh.dung(san)
        giua = max(abs(m.x - cx), abs(m.y - cy)) <= 20 - self.ts["bien_space"]; phu = lambda i: self.phu(i)[0]; don = self.don
        don.ra_sau = lambda phu_: max(0.0, min((t for i, t in kq.sach.items() if i not in phu_ and i not in kq.o_qua), default=now + 9) - now - 18 / san.v)      # thân ra khỏi tia sớm hơn lúc tới tâm ô kế ~18 px
        if self.mang_xau: don.bo(now, "mang_giat"); don.phu_xa = frozenset(); don.kich = False
        mon, self.muon_no = ([], False) if self.mang_xau else don.nhip(now, b, mh, self.cua, m.x, m.y, i0, phu, suat, giua, sach); self.bam += mon
        ds = super()._ung_vien(kq, suat, giu, sach); ds += self._uv_noi_day(kq, suat); d, goc = self.d, self.d["goc"]; nen = {i: x for x, v, i, _, _ in ds if v == "cho"}; cv, co = self.dich
        ib = o_cua(b.x, b.y); xb = buoc_tu(san, [ib], 3); tong = sum(1 / (1 + k) for k in xb.values()); self.vung = {i: 1 / (1 + k) / tong for i, k in xb.items()}
        ds += self._uv_tui(kq, nen)
        if don.phu_xa and self.cua.khien_con() < 1.0:                       # bóng điều khiển của mình vừa thả: ra khỏi tia nhanh nhất rồi Space
            ds += [(nen.get(i, 0.0) + d["co_viec"] + d["roi_tia"] / (t - now + 0.15), "roi", i, "ra khỏi tia rồi kích", None) for i, t in kq.sach.items() if i not in don.phu_xa and t - now < 1.2]
        if don.buoc:
            if don.o in kq.sach: ds.append((nen.get(don.o, 0) + d["danh"], "danh", don.o, f"đòn {don.so}: {don.buoc}", None))
            return ds
        so_ = don.so_chieu_toi(o_(ib)); d_ = 0.25 if don.song_da and not don.che_ngay else 1.0; san1 = not self.giu_mang and not self.cua.xa_minh and don.san_don1(max(suat, 0), self.cua.khien_con(), self.cua.dinh); san2 = don.con("remote") > 0 and not self.cua.xa_minh and suat > 0 and now - don.t_mon.get("remote", -9) > 0.3; keo_ = don.keo_san(now, self.ban.mau.con); cham_ = self.keo_cu; tre = self.tsb["tre_mon"] * 2 + self.tsb["tre_dinh_no"]; cb, rb = ib % 15, ib // 15
        for i, t in kq.sach.items():
            q = t - now; x = nen[i] if i in nen else 0.0
            if q > 2.5: continue
            if d_ < 1.0: x += self.tsb["chieu"]["gian_ra"] * min(abs(i % 15 - cb) + abs(i // 15 - rb), 9)      # sau mỗi lần nhốt: giãn khỏi boss, chừa chỗ chạy
            p = phu(i); sm = d_ * (d["he_so_sam"] if don.co_sam(now) else 1.0) * (d["he_so_keo"] if cham_ else 1.0)      # 15 s Sâm, lúc boss dính keo: dồn sức đánh
            if keo_ and q < 1.2 and not san.khoang[i]:
                z = mh.p_qua(i, q + 0.15, q + 1.0)
                if z > 0.3: ds.append((x + d["co_viec"] + d["keo"] * z / (q + goc) + (d["giu_dich"] if cv == "keo" and co == i else 0.0), "keo", i, f"boss sắp qua {z:.0%}", None))
            if san1 and i not in san.bong and (don.con("pin") or i in self.cua.dinh):
                z = mh.p_trung(p, min(q + tre, 1.6))
                if z > 0.15: ds.append((x + d["co_viec"] + d["ap_sat"] * sm * z / (q + goc) + (abs(i % 15 - cb) + abs(i // 15 - rb)) * d["gan_boss"] + (self.tsb["cham"]["diem_gan_don"] if abs(i % 15 - cb) + abs(i // 15 - rb) <= self.tsb["cham"]["gan_don"] else 0.0) + (d["giu_dich"] if cv == "ap_sat" and co == i else 0.0), "ap_sat", i, f"boss trong tia {z:.0%}", None))
            if san2 and not so_ and i not in san.bong and not san.khoang[i] and any(k not in p and san.di[k] and k not in san.bong for _, j in BEN[i] if san.di[j] and j not in san.bong for _, k in BEN[j]):      # ô thả rồi rẽ 1 cái là khỏi tia
                z = mh.p_trung(p, min(q + 0.45, 1.6))
                if z > 0.3: ds.append((x + d["co_viec"] + d["dat_xa"] * sm * z / (q + goc) + (d["giu_dich"] if cv == "dat_xa" and co == i else 0.0), "dat_xa", i, f"thả bóng điều khiển {z:.0%}", None))
            z = 0.0 if so_ or self.cua.xa_minh else self.chan(i)
            if z > 0.1 and suat > 0 and i not in san.bong: ds.append((x + d["co_viec"] + d["chan"] * sm * z / (q + goc) + (d["giu_dich"] if cv == "chan" and co == i else 0.0), "chan", i, f"phủ {z:.0%} lối boss", None))
        return ds

    def _uv_tui(self, kq, nen):
        """túi đỏ giữa trận (rơi lúc boss bị nhốt): mỗi túi ~5.600 vàng cho nick đánh, ~1.000 cho nick né (BOSS.md) -> nick đánh được ưu tiên, nick né chỉ lấy túi gần mình hơn hẳn"""
        ds = []; d = self.tsb["diem"]; tui = [cs((x.c, x.r)) for x in self.ban.mau.do if x.ma in self.nv.ma_tui and x.dem_bay <= 0]
        if not tui: return ds
        ban_ = [n for n in self.ban.may if n.id != self.db.id and n.song and not n.guc]
        xa = None if self.danh or not ban_ else (buoc_tu(self.san, [o_cua(*ban_[0].vt)], 40), buoc_tu(self.san, [kq.i0], 40))
        for j in tui:
            if j not in kq.sach or kq.sach[j] - self.now > 3.0 or xa and xa[0].get(j, 99) < xa[1].get(j, 99) + self.tsb["vang"]["nhuong"]: continue
            ds.append((nen.get(j, 0.0) + self.d["co_viec"] + d["tui_som"] / (kq.sach[j] - self.now + self.d["goc"]) + (1.5 if self.dich == ("tui", j) else 0.0), "tui", j, "túi đỏ", None))
        return ds

    def _uv_vang(self, kq, giu, sach):
        ds = [z for z in super()._ung_vien(kq, 0, giu, sach) if z[1] == "cho"]; self.o_farm = -1; d = self.d; nen = {z[2]: 0.0 for z in ds}      # o_farm = -1: không đi đẩy thùng
        tui = self.nv.tui_cua_minh(self.ban, self.san, self.danh, self.now, kq.sach, self.san.v); cv, co = self.dich
        if tui is not None and self.cua.khien_con() <= 0:                   # túi nằm trong chỗ nguy mà gần: dùng nốt khiên
            m = self.ban.minh; buoc = buoc_tu(self.san, [o_cua(m.x, m.y)], 14).get(tui); T = 40 / self.san.v
            if buoc is not None and buoc * T <= self.tsb["vang"]["khien_khi_toi_trong"] and kq.sach.get(tui, MAI) - self.now > buoc * T + 0.6: self.don._bam_khien(("shield", "shieldplus", "tshield"), self.now, self.bam)
        return ds + [(x + (0.3 if cv == v and co == i else 0.0), v, i, chu, dl) for x, v, i, chu, dl in self.nv.ung_vien(self.ban, kq, nen, self.now, d["goc"], d["co_viec"], tui)]

    def _uv_noi_day(self, kq, suat):
        """ô SẮP NỔ mà thả 1 quả vào đó thì quả ấy nổ theo, trúng boss: chỉ xét ô còn đủ giờ thả rồi chạy (cửa duyet_dat kiểm lại lúc thả)"""
        if suat <= 0 or self.cua.xa_minh or self.don.so_chieu_toi(o_(o_cua(self.boss.x, self.boss.y))): return []
        ds = []; san = self.san; now = self.now; d = self.d; bo = (self.boss.x / 40 - 0.5, self.boss.y / 40 - 0.5)
        for k, (t, _, _, du, _) in kq.moi_nut():
            i, g = k >> 4, k & 15; ks = san.khoang[i]
            if g or not ks or i in san.bong or t - now > 0.7 or not 0.45 < ks[0][0] - t < 1.4 or abs(i % 15 - bo[0]) + abs(i // 15 - bo[1]) > 9: continue
            z = self.mh.p_trung(self.phu(i)[0], ks[0][0] - now + 0.1) if self.don.ho_luc < ks[0][0] + 0.2 else 0.0
            if z > 0.4: ds.append((d["co_viec"] + d["noi_day"] * z / (t - now + d["goc"]) + (d["giu_dich"] if self.dich == ("noi_day", i) else 0.0), "noi_day", i, f"nối dây trúng boss {z:.0%}", None))
        ds.sort(key=lambda z: -z[0]); return ds[:3]

    def chan(self, i):
        """phần lối quanh boss (3 bước) mà bóng đặt ở i phủ tới, trừ lối đã có bóng phủ sẵn. Boss dính keo: chỗ nó sẽ bò tới đúng lúc bóng nổ"""
        phu = self.phu(i)[0]; ks = self.san.khoang[i]; a = ks[0][0] - self.now if ks else 9.0; ho = self.don.ho_luc - self.now
        z = 0.0
        if 0.2 < a < 1.6 and ho < a + 0.3: z = self.mh.p_trung(phu, a + 0.1)      # thả vào chỗ sắp nổ: nổ theo sau a giây, boss không kịp né -> đòn nhanh không tốn món
        if self.keo_cu:
            k = self.mh.p_trung(phu, 2.9) * (0.4 if ho > 3.3 else 1.0) * (0.5 if ks else 1.0)      # ô đã có bóng phủ: nổ chung 1 lúc, không nối được
            return max(z, k)
        if z > 0.45: return z
        return sum(self.vung.get(j, 0.0) for j in self.phu(i)[0] if not self.san.khoang[j])

    # ---- đặt ----
    def _dat(self, x, y, h, i0, viec, dich, dl, suat, muc):
        if self.cua.bat and (self.cua.xa_minh or self.now - self.don.t_mon.get("remote", -9) < 0.3):      # còn bóng điều khiển của mình: MỌI Space (cả farm) là lệnh KÍCH hết, không đặt được bóng thường
            if not self.don.kich or muc or self.boss is None or self.mang_xau: return 0, False, "co_bong_dieu_khien"
            self.don.da_kich(self.now, self.cua.xa_minh); self.cua.kich_space = True; self.cua.dang_kich = (self.cua.xa_minh, self.now); return 0, True, ""
        if self.t_chet or self.sap_guc or viec == "cham": return 0, False, "boss_da_guc" if viec != "cham" else "dang_lao_toi"
        if self.boss is None or not self.danh: return super()._dat(x, y, h, i0, viec, dich, dl, suat, muc)
        n, _ = self.so_thung(i0)
        if self.mang_xau: return n, False, "mang_giat"
        if self.don.buoc:
            if not self.muon_no: return n, False, "trong_don"
            ok, vi = self.cua.duyet_dinh(x, y, i0)
            if ok: self.don.da_space(self.now)
            return n, ok, vi
        if muc or suat <= 0 or self.now - self.t_space < self.ts["nghi_space"] or i0 in self.db.dinh: return n, False, "dang_thu_bien" if muc else "het_suat" if suat <= 0 else "vua_bam"
        if suat == 1 and self.don.san_don1(suat, self.cua.khien_con()): return n, False, "de_danh_cho_don"
        z = 0.0 if self.don.so_chieu_toi((int(self.boss.x // 40), int(self.boss.y // 40))) else self.chan(i0)
        if z < 0.18 and not (n and self.so_thung(i0)[1] > 0): return n, False, "khong_chan_duoc"
        if self.bac_dat[0] == i0 and self.now - self.bac_dat[1] < 0.03: return n, False, self.bac_dat[2]
        ok, vi, _ = self.cua.duyet_dat(x, y, h, suat)
        if ok and self.cua.khien_con() <= 0:                                # không khiên: boss thả thêm 1 quả ngay cạnh thì còn đường không
            p = {}
            for t in (0.0, 0.2, 0.45):
                for j, q in self.mh.o_sau(t).items(): p[j] = max(p.get(j, 0.0), q)
            gan = sorted((j for j in p if p[j] > 0.12 and j != i0 and abs(j % 15 - i0 % 15) + abs(j // 15 - i0 // 15) <= 6), key=lambda j: -p[j])[:4]
            if gan and self.cua.bit_loi(x, y, h, i0, gan, 10): ok, vi = False, "boss_bit_duoc_loi"
        if not ok: self.bac_dat = (i0, self.now, vi)
        return n, ok, vi
