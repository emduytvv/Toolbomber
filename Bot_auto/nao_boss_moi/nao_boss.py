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
from duong import BEN, NGUOC, VEC, MAI, cs, o_, tam_px, buoc_tu, o_cua, phu_nho
from mo_hinh_boss import MoHinhBoss
from nhat_vang import NhatVang
from tinh_don import Don as Don_, TinhDon
import os, sys
if os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mon") not in sys.path: sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mon"))
from di_dung import ChongKet, giu_tam, truot
import vong                                      # mon/vong.py: vòng nối sát nút chung 2 não
from nen_mon import Dich, TinhThe
from don_no import Dinh, PhiTieu
from dat_san import LoXo
from bam import cach_bam, giay_bam
from thong_tin import ThongTin
import viec as _viec
from viec import BoNao, NGOAI

_viec.TEN_VIEC.update(ap_sat="ÁP SÁT BOSS", chan="chặn lối boss", danh="RA ĐÒN", vang="nhặt vàng", tui="LẤY TÚI ĐỎ", cham="LAO TỚI CHẠM", keo="đón đường thả KEO", dat_xa="tới chỗ thả bóng điều khiển", roi="RA KHỎI TIA", noi_day="NỐI SÁT GỐC", rinh="rình gốc sắp nổ", ngam="NGẮM PHI TIÊU")


class TinBoss(ThongTin):
    """Sâm sắp hết thì tính đường bằng tốc GỐC: đường đang tính bằng tốc Sâm mà hết giữa chừng là không kịp"""
    tran_toc = None
    tre_mang = 0.0
    def tre_them(self, now): return max(super().tre_them(now), self.tre_mang)
    def toc(self, now): v = super().toc(now); return min(v, self.tran_toc) if self.tran_toc else v


class NaoBoss(BoNao):
    def __init__(self, so, ts, tsb, dong_doi=(), su_kien=None, xem=False, coi_la_boss=None, danh=True):
        self.tsb = tsb; self.sk = su_kien or (lambda *a, **k: None); self.ck = ChongKet(self.sk); self.mon_dinh = Dinh(); self.db = DocBoss(tsb, dong_doi, coi_la_boss); self.mh = MoHinhBoss(tsb); self.don = Don(tsb, self.sk); self.bam = []; self.boss = None; self.danh = danh; self.nv = NhatVang(tsb["vang"], self.sk); self.td = TinhDon(tsb["noi"])
        super().__init__(so, ts, xem); self.tt = TinBoss(ts); self.cua = CuaBoss(so, ts, tsb, self.tt); self.d_ne, self.d_boss = ts["diem"], {**ts["diem"], **tsb["diem"]} if danh else ts["diem"]; self.xoa()

    def xoa(self):
        super().xoa()
        if hasattr(self, "mh"): self.db.xoa(); self.mh.xoa(); self.don.xoa(); self.bam = []; self.boss = None; self.t_chet = self.t_mat = None; self.so_dinh = 0; self.xong_sam = True; self.tt.tran_toc = None; self.vung = {}; self.dang = (None, -1); self.ca_cham = None; self.pet = 0; self.t_minh_nhot = None; self.sup_tu = None; self.nv.xoa(); self.so_nhot = 0; self.da_tk = self.da_tk_v = False; self.ly_vong = {}; self.keo_cu = False; self.dd_khien = {}; self.giu_mang = False; self.yeu = False; self.goi = None; self.t_goi = None; self.t_xau = -9.0; self.lang = (0.0, -9.0); self.tre_bong = {}; self.da_hien = set(); self.mang_xau = False; self.t_dau = None; self.t_goc = -9.0; self.noi = {}; self.tieu = None; self.quay = (None, -9.0); self.t_nhay = -9.0; self.t_ngam = None; self.ngam_nghi = -9.0; self.cam_vg = {}; self.vg = {}; self.cho_vg = {}; self.khoa_vg = None; self.bo_goc = {}; self.chot_v = None; self.t_bit = -9.0

    ctrl = None; mo_bang = False

    def dat_do(self, o_do, tui): d = self.don; d.o_do, d.tui = list(o_do), tui; d.ctrl, d.mo_bang, d.yen_bang = self.ctrl, self.mo_bang, self.yen_de_mo_bang

    def yen_de_mo_bang(self):
        """đứng im được 0,2-0,4 s để mở bảng V không: ô sạch đủ lâu, đứng gần tâm ô, không đang ra đòn / chờ kích / sắp chạm boss, boss không ở sát. Mù tầm (hết Radar) đã lâu thì bỏ bớt điều kiện về boss"""
        c = self.tsb["bang_v"]; m = self.ban.minh; b = self.boss
        dau = self.danh and not self.xong_sam and self.ban.mau.gio < 2.0      # 2 s đầu chưa quả nào kịp nổ (2,97 s): đứng 0,3 s uống Sâm thì boss đứng sát hay bom mới đặt cạnh cũng không sao, chỉ cần giữa ô
        if not self.sach_truoc and not dau or self.mang_xau or self.san is None or m is None or self.don.buoc or self.tieu or self.cua.xa_minh: return False      # Space / món đang chờ hiện thì không mở bảng: mon/bang_v.py noi_vong lo (bm.duoc_mo), không viết trùng ở đây
        i = o_cua(m.x, m.y); cx, cy = tam_px(i)
        if max(abs(m.x - cx), abs(m.y - cy)) > c["lech"] or any(a < self.now + c["yen_s"] for a, _ in self.san.khoang[i]): return False
        mu = self.t_mu is not None and self.now - self.t_mu > c["mu_s"]
        if b is None or self.t_chet or dau: return True
        if b.nhot and self.cuoi or not mu and self.dang[0] in ("cham", "noi_day", "rinh", "ngam"): return False
        return abs(b.x - m.x) + abs(b.y - m.y) > 40 * (c["boss_o_mu"] if mu else c["boss_o"])

    # ---- Phi tiêu: bắn cho bom nổ SỚM (mon/don_no.py) ----
    def _tt_mon(self):
        m = self.ban.minh; td = self.td; b = self.boss; dk = td.dich[0]; mat = {"Right": 0, "Left": 1, "Down": 2, "Up": 3}.get(self.tt.minh.get("huong"))
        bong = {z[1]: (None if z[0] in self.cua.xa else z[3], min(self.tam.tam_ne(z[0])[0], 10), z[4]) for z in td.bong}
        hien = {z.r * 15 + z.c: z.t_dau for z in self.ban.bong.values() if not z.mat}; cho = frozenset(c[0] for c in self.cua.cho if c[0] not in hien)
        return TinhThe(now=self.now, luoi=self.san.luoi, x=m.x, y=m.y, v=self.san.v, h=mat, suc=self.suc, suat=1, bong=bong, hien=hien, cho_space=cho, bay={r * 15 + c: l for c, r, l in self.db.bay}, het_khien=self.cua.het_khien, tui=self.don.tui, dich=[Dich(b.id, b.x, b.y, dk["v"], dk["h"], self.tsb["phan_xa"], dk["mien"], b.nhot, self.ten_thu, self.keo_cu)], ban=[tuple(n.vt) for n in self.ban.may if n.id != b.id and n.song and not n.guc])

    def _td_moi(self):
        b = self.boss; mh = self.mh; don = self.don; san = self.san; now = self.now; xa_ = {k: now + 60.0 for k in self.cua.xa}      # bóng điều khiển không tự nổ: không làm gốc được
        self.td.moi_nhip(self.ban, self.tam, san, now, [{"id": b.id, "x": b.x, "y": b.y, "v": max(mh.v, 60.0), "h": mh.h if b.di and not b.nhot else None, "mien": don.ho_luc if don.ho_luc > now and not self.tren_thu else 0.0}], self.tt.bong_minh, xa_)

    def _phi_tieu(self):
        """còn Phi tiêu mà có bom thẳng hàng: bắn nếu boss không kịp ra hoặc đang bước vào tia. Chưa quay đúng mặt thì quay trước"""
        d = self.don; c = self.tsb["tieu"]; now = self.now
        if self.tieu:
            t, ids, e = self.tieu; self.cua.dang_tieu = {} if now - t > 0.8 else self.cua.dang_tieu
            if not any(k in self.ban.bong and not self.ban.bong[k].mat for k in ids): self.sk("boss_tieu_no", sau=round(now - t, 3), **e); self.tieu = None
            elif now - t > 1.0: self.sk("boss_tieu_hut", **e); self.tieu = None
            else: return
        if not c["bat"] or d.con("dart") <= 0 or d.buoc or self.cua.xa_minh or d.song_da or self.mang_xau or d.ho_luc > now + 0.5 and not self.tren_thu or self.boss.nhot or d.so_chieu_toi(o_(o_cua(self.boss.x, self.boss.y))): return
        tre = giay_bam(cach_bam("dart", d.o_do, d.ctrl)); tt = self._tt_mon(); pt = PhiTieu(); tot = None
        if tre > 0.05 and not self.yen_de_mo_bang(): return
        for h in range(4):
            x = pt.xet(tt, h)
            if not x.duoc or x.ban: continue
            p = x.p.get(self.boss.id, 0.0); q = self.td.mep(self.td.dich[0], set(x.vung), set(), now + tre + x.w); kieu = "trong" if p >= q else "mep"; p = max(p, q) * (0.75 if tre > 0.05 else 1.0)
            if tot is None or p > tot[0]: tot = (p, h, x, kieu)
        if tot is None or tot[0] < (c["p"] if d.lau < c["lau"] and d.con("pin") > 0 and not d.gap else c["p_lau"]): return
        p, h, x, kieu = tot; o = pt.nham(tt, h)[0]; ids = frozenset(k for k, z in self.ban.bong.items() if not z.mat and z.r * 15 + z.c == o)
        som = now + tre + pt.gio(pt.nham(tt, h)[1])[0]
        if not ids or not self.cua.duyet_no(self.ban.minh.x, self.ban.minh.y, h, {k: som for k in ids}, c["du"]): return
        if tt.h != h or self.giu not in (None, h): self.quay = (h, now); return      # phím đang giữ là hướng khác: game quay mặt lại trước khi nhận Phi tiêu, ném ra hướng sai
        if d._bam("dart", now, self.bam):
            e = dict(o=o_(o), p=round(p, 2), kieu=kieu, w=round(x.w + tre, 2), cua_minh=any(z[1] == o and z[4] for z in self.td.bong)); self.tieu = (now, ids, e); self.dung_quay = (h, now + tre + c["giu_mat"]); self.cua.dang_tieu = {k: som for k in ids}; self.sk("boss_tieu", **e)

    len_bom = None

    def _len_bom(self):
        """GẶP DỊP: đang có khiên, đứng giữa ô TRÊN quả bom đã hiện (của ai cũng được), boss không kịp ra -> bấm Đinh, quả đó nổ ngay ~0,07 s (6 / 9 lần; 3 lần không nổ là bom vừa thả <= 0,04 s + lệch tâm). Không đi tìm dịp này"""
        d = self.don; c = self.tsb["len_bom"]; now = self.now; m = self.ban.minh
        if self.len_bom:
            t, i, e = self.len_bom; z = self.ban.bong.get(i)
            if z is None or z.mat: d.dinh_no += 1; self.sk("boss_len_bom_no", sau=round(now - t, 3), **e); self.len_bom = None
            elif now - t > 0.35: d.dinh_xit = (*d.dinh_xit, "len_bom"); self.sk("boss_dinh_xit", ly_do="len_bom", **e); self.len_bom = None
            return
        if self.cua.khien_con() < 1.0 or d.con("pin") <= 0 or not d.o_nhanh("pin") or d.buoc in ("dinh", "bong") or d.song_da or self.mang_xau or self.boss.nhot or d.ho_luc > now + 0.1: return
        i0 = o_cua(m.x, m.y); z = next((z for z in self.ban.bong.values() if not z.mat and z.r * 15 + z.c == i0 and z.id not in self.cua.xa), None)
        if z is None or not d.chac and self._dd_trong(phu_nho(self.san.luoi, i0, min(self.tam.tam_ne(z.id)[0], 10))[0]): return
        tt = self._tt_mon(); x = self.mon_dinh.xet_len_bom(tt)
        if not x.duoc or tt.lech() > c["lech"] or x.p.get(self.boss.id, 0.0) < c["p"] or not self.cua.duyet_no(m.x, m.y, None, {z.id: now + 0.1}, 0.0): return
        if d._bam("pin", now, self.bam): d.cho_bay = None; d.dinh_dat += 1; e = dict(kieu=x.kieu, p=round(x.p[self.boss.id], 2), o=o_(i0)); self.len_bom = (now, z.id, e); self.sk("boss_len_bom", **e); d.bo(now, "len_bom")

    def _lo_xo(self, q, ban):
        """LÒ XO: hết đường thì nhảy qua đúng 1 bóng / thùng sang ô sạch (đang bay tia không chạm); hoặc nhảy qua bóng để chạm boss lần nhốt cuối"""
        d = self.don; now = self.now; b = self.boss; m = ban.minh
        if not self.tsb["lo_xo"]["bat"] or d.con("spring") <= 0 or not d.o_nhanh("spring") or now - self.t_nhay < 0.6 or m.nhot or b is None: return q      # ở bảng V thì không kịp cứu
        cham = q.viec == "cham" and len(q.duong) > 4; nguy = q.muc == 2 and self.cua.khien_con() <= 0
        if not cham and not nguy: return q
        self._td_moi(); tt = self._tt_mon(); san = self.cua.san_gap; ib = o_cua(b.x, b.y); tot = None
        for h in range(4):
            ok, _, k = LoXo.xet(tt, h)
            if not ok or nguy and any(a < now + 1.2 for a, _ in san.khoang[k]): continue
            kc = abs(k % 15 - ib % 15) + abs(k // 15 - ib // 15)
            if cham and (kc > 1 or any(a < now + 0.9 for a, _ in san.khoang[k])): continue
            x = (kc if cham else len(san.khoang[k]), h); tot = x if tot is None or x < tot else tot
        if tot is None: return q
        h = tot[1]
        if tt.h == h and self.giu in (None, h) and d._bam("spring", now, self.bam): self.t_nhay = now; self.sk("boss_nhay", o=o_(o_cua(m.x, m.y)), huong=h, vi="cham" if cham else "het_duong")
        return q._replace(huong=h)

    def quyet(self, ban, tam, s, sks, giu):
        self.bam = []
        if any(k.loai == "tran_moi" for k in sks): self.xoa()
        if not ban.trong_tran or ban.minh is None or ban.luoi is None: return super().quyet(ban, tam, s, [k for k in sks if k.loai != "tran_moi"], giu)
        now = s["t"]; la_minh = lambda i, g=tam: bool(g.tam_cua(i) and g.tam_cua(i).minh); b = self.db.cap_nhat(s, ban, la_minh)
        co = b is not None and b.song; c = self.tsb["chieu"]
        if co: self.t_chet = self.t_mat = None
        elif self.db.da_thay and self.t_chet is None and not (b is None and (ban.xong or self._gio_con(ban) <= 1.0)):      # hết giờ thì danh sách người bị xoá: không phải boss chết
            self.t_mat = self.t_mat or now
            if b is not None or now - self.t_mat > self.tsb["cho_mat_boss"]: self.t_chet = now; self.sk("boss_chet", gio=round(ban.mau.gio, 2), bien_mat=b is None, so_nhot=self.db.so_nhot); self.don.bo(now, "boss_chet")
        self.boss = b if co else None; self.cua.vang = self.t_chet is not None; self.d = self.d_boss if co else self.d_ne; bat = self.db.da_thay; cua = self.cua
        self.so_nhot = max(self.db.so_nhot, int((s.get("so_nhot") or {}).get(self.db.id, 0))); self.so_chet = self.tsb["ma_boss"].get(self.db.ma, {}).get("so_chet")
        self.cuoi = bool(self.so_chet) and self.so_nhot >= self.so_chet                  # lần nhốt này là lần CHẾT
        self.sap_guc = co and b.nhot and self.db.t_nhot is not None and (self.cuoi and self.so_chet == self.tsb["ma_boss"][self.db.ma].get("chac_chet") or now - self.db.t_nhot > c["nam_chet"])      # Dark Hero chết ở lần 5 hoặc 6: lần 5 chưa chắc, chỉ coi là gục khi nó nằm lâu
        if bat:
            self._theo_mang(s, ban, now)
            self.tt.minh = next((n for n in s["nguoi"] if n["minh"]), {}); tam = TamBoss(tam, self.tsb["tam_boss"]); cua.dat_trang_thai(True, self.db.dinh, self.db.xa, now); self.don.theo_khien(now, cua.het_khien, cua.k_het or 0.0); cua.o_boss = o_cua(b.x, b.y) if co and not b.nhot else None
            thu = co and bool(next((n["thu"] for n in s["nguoi"] if n["id"] == self.db.id), "")); self.ten_thu = next((n["thu"] for n in s["nguoi"] if n["id"] == self.db.id), "") if co else ""
            if thu != self.tren_thu: self.sk("boss_thu", cuoi=self.ten_thu or False); self.t_mat_thu = now if not thu else self.t_mat_thu; self.tren_thu = thu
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
        self.t_len_thu = (self.t_len_thu if self.t_len_thu is not None else now) if co and self.tren_thu else None
        if co and self.tren_thu and self.danh:      # CƯỠI THÚ: trúng nước chỉ mất thú, nhưng để nó cưỡi thì 40-70 s không nhốt được lần nào (131718: 68,7 s, 131433: 43,5 s, đều hoà) -> PHÁ THÚ là việc số 1
            ct = self.tsb["thu"]; lau = now - self.t_len_thu; self.don.ho_luc = now if lau > ct["mon_sau"] else now + ct["mon_sau"] - lau      # Bóng điều khiển + Phi tiêu + nối: dùng ngay (với boss thường chúng nhốt kém: 4 / 26 và 0 / 4, đem phá thú là đáng nhất)
            self.don.cam_dinh = not (lau > ct["dinh_sau"] and (self.don.con("pin") >= 2 or self.don.gap or lau > ct["dinh_lau"]))      # Đinh là đòn nhốt tốt nhất (17 / 25): chỉ đem phá thú khi còn >= 2 cái, sắp hết giờ, hoặc nó cưỡi đã quá lâu
        else:
            self.don.cam_dinh = False
            if co and now - self.t_mat_thu < self.tsb["bat_tu_mat_thu"]: self.don.ho_luc = max(self.don.ho_luc, self.t_mat_thu + self.tsb["bat_tu_mat_thu"])
        if co: self.mh.cap_nhat(b, now, self.keo_cu or self.ten_thu == "turtle")
        m_ = self.tt.minh; self.yeu = co and self.danh and not self.keo_cu and (self.don.co_sam(now) or (m_.get("suc") or 0) < 5 or (m_.get("bong") or 0) < 4)
        self.don.dang_keo = self.keo_cu; self.giu_mang = co and self.danh and (self._cuu_con() < 1 or self.mang_xau)
        if co and self.danh: self.mot_cuu = not self.giu_mang and self._cuu_con() < 2            # còn đúng 1 lần gỡ (không có pet đỡ thêm): vẫn đánh nhưng sợ góc chết hơn
        if co and self.danh: self.d = {**self.d_boss, **self.tsb["diem_giu_mang"]} if self.giu_mang else self.d_boss
        if co and self.danh and self.mot_cuu: self.d = {**self.d, **self.tsb["diem_mot_cuu"]}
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
        self.do_chua = self._chua_do(ban) if co and not self.danh else frozenset(); self.cua.chua = (self.do_chua if self.sach_truoc else frozenset()) | (self._o_keo(ban) if bat else frozenset())
        self.muon_no = False; self.cua.giu = giu; xong = ban.xong; self.cua.dinh_ke = self._dinh_ke(ban) if bat else frozenset()
        if bat and not self.da_tk and (self.t_chet or xong or ban.minh.guc or self._gio_con(ban) <= 0.3) and self.don.dinh_dat: self.da_tk = True; self.sk("boss_dinh_tk", dat=self.don.dinh_dat, no_ngay=self.don.dinh_no, xit=self.don.dinh_dat - self.don.dinh_no, ly_do=list(self.don.dinh_xit), con_san=len(self.db.dinh))
        if bat and not self.da_tk_v and (self.t_chet or xong or ban.minh.guc) and self.ly_vong: self.da_tk_v = True; self.sk("boss_vong_tk", **{"ly_do": self.ly_vong})
        self.giu = giu; self.t_mu = None if self.tt.minh.get("radar") else now if self.t_mu is None else self.t_mu      # từ lúc nào không đọc được tầm bom (hết Radar)
        if self.t_chet: ban.xong = 0                                        # trận đã gặp: gục -> 5,0 s nhặt đồ rồi mới hết; giữ chơi tới khi rời màn trận
        try: q = super().quyet(ban, tam, s, [k for k in sks if k.loai != "tran_moi"], giu)
        finally: ban.xong = xong
        self.sach_truoc = q.sach and q.muc == 0
        if bat and q.viec not in ("ngoai", "nhot") and q.huong is not None and now - self.t_nhay > 0.05: q = q._replace(huong=self._khong_truot(q.huong, ban.minh.x, ban.minh.y, q.duong))
        if bat and self.tieu and now >= self.dung_quay[1] and self.cua.khien_con() <= 0 and q.viec not in ("ngoai", "nhot", "cham") and q.huong is not None and self._nua_o_an(ban.minh.x, ban.minh.y):
            q = q._replace(huong=None)      # vừa ném Phi tiêu từ chỗ né NỬA Ô (lệch khỏi hàng tia): đứng yên tới khi tia tan, đừng quay về giữa làn (225304 giây 5,71: y lệch 8 px -> -1 px sau 0,06 s, dính quả vừa bắn)
        if self._cho_sam() and q.muc == 0 and q.viec not in ("ngoai", "nhot", "cuu_nguy"): m = ban.minh; cx, cy = tam_px(o_cua(m.x, m.y)); q = q._replace(huong=toi_diem(self.san.v, self.ts, m.x, m.y, cx, cy, giu) if max(abs(m.x - cx), abs(m.y - cy)) > 8 else None)
        if bat and self.boss is not None and self.danh and q.viec not in ("ngoai", "nhot"): q = self._lo_xo(q, ban)
        sat = self.mang_xau and q.viec != "nhot" and not q.sach and q.du < 0.6 or self.don.con("needle") == 0 and q.viec != "nhot" and (q.muc == 1 or not q.sach and q.du < 0.12)      # hết Kim: suýt soát là bật khiên luôn, khiên giữ tới lúc chết là phí (070355 gục còn 2 Khiên)
        if bat and (q.muc == 2 or q.viec == "cuu_nguy" or sat) and not ban.minh.nhot and self.cua.khien_con() <= 0 and not cua.chieu_gan(now) and self.don._bam_khien(("shield", "shieldplus", "tshield"), now, self.bam): self.sk("boss_khien_cuu", gio=round(ban.mau.gio, 2))
        return q

    def _cho_sam(self, dat=False):
        """đầu trận, Sâm ở bảng V mà chưa bấm: đứng giữa ô chờ mở bảng. Không thì vừa vào đã chạy đi áp sát, mãi không đứng yên đủ để mở: bàn thử có ván 2,7 s mới uống được Sâm 15 s"""
        d = self.don; b = self.boss; m = self.ban.minh; c = self.tsb["bang_v"]
        if b is None or not self.danh or self.xong_sam or self.san is None or m is None or not (-9.0 if dat else -0.3) < self.ban.mau.gio < 2.0 or d.con("ginseng") <= 0 or d.o_nhanh("ginseng") or self.mo_bang or self.now - d.t_mon.get("ginseng", -9.0) < 0.6: return False
        return dat or not any(a < self.now + c["yen_s"] + 0.2 for a, _ in self.san.khoang[o_cua(m.x, m.y)])      # dat: khoan thả bom (phím Space lúc bảng mở cũng mất)

    # ---- mình bị nhốt: pet, Kim, Superman ----
    def _theo_minh(self, s, ban, now):
        m = ban.minh; sup = self.co_pet and bool(self.tt.minh.get("toi_da"))
        if sup and self.sup_tu is None: self.sup_tu = now; self.sk("boss_superman", gio=round(ban.mau.gio, 2))
        if not sup: self.sup_tu = None
        self.don.superman = sup
        if m.nhot and self.t_minh_nhot is None: self.t_minh_nhot = now
        if not m.nhot and self.t_minh_nhot is not None:
            pet = self.co_pet and any(h and h[0] == m.id and "Pet" in (h[1] or "") for h in s.get("hieu_ung") or ()) or self.co_pet and self.don.t_mon.get("needle", -9) < self.t_minh_nhot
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
    co_pet = False; phe_minh = frozenset()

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

    mot_cuu = False; sach_truoc = False; do_chua = frozenset()

    def _chua_do(self, ban):
        """nick né: ô có Bóng / Nước / Giày phải chừa cho nick đánh. Lô 2-4 nick né nhặt ~2/3 đồ tăng sức (082516: 10 / 0) nên nick đánh chỉ còn 2 bóng / tầm 2 cả trận"""
        dd = [n for n in ban.may if n.id != self.db.id and n.song and not n.guc]
        if not dd or self.san is None: return frozenset()
        i0 = o_cua(ban.minh.x, ban.minh.y); do = {cs((d.c, d.r)) for d in ban.mau.do if d.ma in self.tsb["do_tang_suc"]}
        return frozenset(do - {i0})

    san = None

    def _buoc_ra(self, phu):
        """boss phải đi mấy ô mới ra khỏi vùng `phu` (99 = không ra được)"""
        ib = o_cua(self.boss.x, self.boss.y)
        return min((k for j, k in buoc_tu(self.san, [ib], 6).items() if j not in phu), default=99)

    def _gio_con(self, ban):
        """giây còn lại của trận: ô `con` trong bộ nhớ luôn = -1 ở map boss (Codex tìm ra, kiểm lại 3 trận) -> tự tính theo loại boss"""
        return self.tsb["ma_boss"].get(self.db.ma, {}).get("tran_dai", 180) - ban.mau.gio

    def _o_keo(self, ban):
        """ô có Keo: cả 2 nick tránh giẫm (lô 4 nick mình dính keo của mình 3 lần, 36 s)"""
        i0 = o_cua(ban.minh.x, ban.minh.y); return frozenset(r * 15 + c for c, r, l in self.db.bay if l == "glue") - {i0}

    def _cut_vi_keo(self):
        """các ô nằm trong hốc nhỏ (< 6 ô) mà lối ra duy nhất là ô có Keo: vào đó rồi nguy là phải giẫm Keo của chính mình (130544 giây 52,3)"""
        if not self.cua.chua: return ()
        san = self.san; thay = set(self.cua.chua); ra = []
        for k in self.cua.chua:
            for _, a in BEN[k]:
                if a in thay or not san.di[a]: continue
                vung_ = [a]; thay.add(a)
                for i in vung_:
                    for _, j in BEN[i]:
                        if j not in thay and san.luoi[j] == "0" and j not in san.bong: thay.add(j); vung_.append(j)
                if len(vung_) < 6: ra += vung_
        for k in self.cua.chua:                                             # ô SÁT Keo mà ngoài Keo chỉ còn <= 1 lối: boss thả 1 quả vào lối đó là phải giẫm Keo để ra. 130544 giây 51,7-52,3: thả Keo (13,0) rồi sang góc (14,0) định đặt bom chặn,
            for _, a in BEN[k]:                                             # boss thả (14,1) -> quay lại qua Keo, tốc 7 -> 2 suốt 12 s. Hốc ở đó KHÔNG nhỏ (cột 14 thông) nên luật hốc < 6 ô ở trên không bắt được
                if a in ra or not san.di[a] or a in san.bong: continue
                if sum(1 for _, j in BEN[a] if san.di[j] and j not in san.bong) <= 1: ra.append(a)
        return ra

    t_len_thu = None; ten_thu = ""; tren_thu = False; t_mat_thu = -9.0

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
        c = self.tsb["cham"]; ib = o_cua(b.x, b.y); now = self.now; t = kq.sach.get(ib); som = min((v[0] for k, v in kq.moi_nut() if k >> 4 == ib), default=None)
        if t is not None and som is not None and som < t - 0.1: t = None      # ô nó sắp có tia: "ô sạch" là SAU đợt nổ (đứng chờ 3 s cạnh nó). Vào chạm TRƯỚC khi nổ nếu cửa còn cho ra
        if t is None: t = min((v[0] for k, v in kq.moi_nut() if k >> 4 == ib), default=None)      # ô nó đang / sắp có tia: chỉ qua được khi cửa (khiên) còn cho
        if t is None: return []
        con = 99.0 if self.sap_guc or self.cuoi else c["nhot_dai"].get(self.db.ma, c["nhot_la"]) - (now - self.db.t_nhot)
        if t - now > con + 0.03: return []                                  # không kịp: để sức lo chiêu / chạy
        if ib not in kq.sach or som is not None and som < kq.sach[ib] - 0.1: kq.lay_dich(ib)
        return [(nen.get(ib, 0.0) + c["diem"], "cham", ib, f"boss đang nhốt, tới sau {t - now:.2f} s", None)]

    def _chon(self, kq, *a):
        r = super()._chon(kq, *a)
        if r and r[1] == "noi_day": kq.lay_dich(r[2])      # LUÔN lấy đường tới sớm nhất: kq.sach có sẵn ô này thì thường là "trú chỗ khác, nổ xong mới quay lại" -> đứng chờ cạnh ô thả tới hết giờ (lý do bản trước hầu như không nối được)
        self.o_noi = r[2] if r and r[1] == "noi_day" else self.o_noi if r and r[1] == "rinh" else -1
        self.dang = (r[1], r[2]) if r else (None, -1); self.chot_v = None if not r or r[1] != "noi_day" else (r[2], self.vg[r[2]][1]) if r[2] in self.vg and len(self.vg[r[2]][1].day) == 1 else self.chot_v if self.chot_v and self.chot_v[0] == r[2] else None
        if r and r[1] == "ngam":                                           # đứng ngắm mà mãi không ném được (130845: 7,15 s, 131433: 3,75 s): thôi, nghỉ ngắm một lúc
            self.t_ngam = self.now if self.t_ngam is None else self.t_ngam
            if self.now - self.t_ngam > self.tsb["tieu"]["ngam_s"]: self.ngam_nghi = self.now + self.tsb["tieu"]["ngam_nghi"]; self.t_ngam = None
        elif self.now >= self.ngam_nghi: self.t_ngam = None
        return r

    t_ngam = None; ngam_nghi = -9.0

    da_tk = da_tk_v = False

    def _huong(self, duong, i0, x, y, v, giu):
        """+ CHỐNG KẸT: muốn đi mà giữ 1 phím >= ket_s giây vẫn không nhúc nhích thì đổi hướng (112007 giây 82,6: sát ranh cột 10 / 11, giữ ↑ vào bóng của mình 2,7 s rồi dính)"""
        h = self._huong_goc(duong, i0, x, y, v, giu)
        if not self.db.da_thay or not duong: return h
        muon = len(duong) > 1 and (duong[0][2] - self.now < 0.05 or duong[0][0] != i0) or self.dang[0] == "cham"; o_ke = duong[1][0] if len(duong) > 1 and duong[0][0] == i0 else duong[0][0]
        return self.ck.nhip(self.now, x, y, h, giu, o_ke, muon)

    t_mu = None; dung_quay = (None, -9.0); giu = None

    def _khong_truot(self, h, x, y, duong):
        """ép phím vào vật cản mà hơi lệch tâm là game TỰ TRƯỢT mình sang làn bên (ép ngang lệch xuống >= 0,5 px: 82 / 83 lần). 131718 giây 43,9: đứng (0,11) lắc → / ↑ cạnh tường, mỗi lần → trôi xuống vài px,
        tới y + 11 thì chạm tia hàng 12, mất Kim. -> giữ chỗ bằng phím KHÔNG trượt: mép bàn / vật cản mà làn bên cũng bị chặn; không có thì về tâm theo trục lệch rồi mới ép"""
        g = truot(self.san, x, y, h, self.now)
        if g is None: return h
        i0 = o_cua(x, y); ke = dict(BEN[i0]); san = self.san; toi = next((k for k in (z[0] if isinstance(z, tuple) else z for z in duong or ()) if k != i0), None)
        a0 = san.khoang[i0][0][0] if san.khoang[i0] else 1e18; gap = a0 < self.now + 1.0      # ô đang đứng sắp có tia
        if gap and toi is not None and ke.get(g) == toi and (not san.khoang[toi] or san.khoang[toi][0][0] > a0 + 0.2): return h      # game trượt đúng sang ô mình đang chạy tới (ô đó cháy sau): cứ bấm
        cx, cy = tam_px(i0); sat = {0: x >= cx - 1, 1: x <= cx + 1, 2: y >= cy - 1, 3: y <= cy + 1}      # ép phím đó có đứng yên thật không: đang lệch thì ép ngược vào tường vẫn chạy về giữa ô (225304 giây 5,72: ép lên, y 390 -> 379, lọt lại vào hàng sắp cháy)
        for e in (1, 0, 3, 2):
            j = ke.get(e)
            if e != h and (sat[e] or not gap) and (j is None or san.luoi[j] != "0" or j in san.bong) and truot(san, x, y, e, self.now) is None and (j is not None or e < 2 or abs(x - tam_px(i0)[0]) < 4): return e
        return None if self._nua_o_an(x, y) else NGUOC[g]               # về tâm trước; đang né nửa ô (lệch khỏi hàng tia sắp nổ) thì về tâm là chui lại vào tia: thả phím

    def _nua_o_an(self, x, y):
        """ô đang đứng sắp có tia mà chỗ đứng LỆCH này không dính suốt 1 s tới"""
        san = self.san; return san is not None and bool(san.khoang[o_cua(x, y)]) and all(not san.cham(x, y, self.now + k * 0.05)[0] for k in range(21))

    def _huong_goc(self, duong, i0, x, y, v, giu):
        b = self.boss; k = self.cua.khien_con()
        if self.now < self.dung_quay[1] and not self.don.buoc: return None      # vừa ném Phi tiêu: thả phím (mặt giữ nguyên) tới khi game nhận. Trước đây vẫn giữ phím hướng ném nên chạy thêm ~16 px về phía quả sắp nổ
        if self.quay[0] is not None and self.now - self.quay[1] < 0.02 and not self.don.buoc: return self.quay[0]      # quay mặt về quả bom sắp bắn
        if self.don.buoc in ("dinh", "bong") and i0 == self.don.o and k > 0.9: return giu_tam(self.san, x, y, v, i0, giu)      # đang ra đòn Đinh, khiên phủ: Ở YÊN trong ô dù bóng mới làm ô "nguy" (27/35 lần Đinh không nổ là do rời ô)
        if self.db.da_thay and self.dang[0] != "cham" and duong[0][0] == i0 and (len(duong) == 1 or duong[0][2] - duong[0][1] > 0.03):      # đứng chờ mà lệch tâm > 4 px: về tâm, đừng tì vào tường (070355 giây 6,2: tì tường ở mép tia, game tự đẩy 3 px vào tia)
            cx, cy = tam_px(i0)
            if max(abs(x - cx), abs(y - cy)) > 4 and self.san.doan([(x, y), (cx, cy)], self.now)[0]: return toi_diem(v, self.ts, x, y, cx, cy, giu)
        if self.dang[0] == "cham" and b is not None and abs(b.x - x) + abs(b.y - y) < 60 and len(duong) <= 2:      # đoạn cuối: thẳng vào tâm nó, không phải tâm ô; hướng đó bị bóng / thùng chặn thì đi theo đường đã tính
            h = toi_diem(v, self.ts, x, y, b.x, b.y, giu); j = next((j for e, j in BEN[i0] if e == h), None); cx, cy = tam_px(i0); con = (cx - x) * VEC[h][0] + (cy - y) * VEC[h][1]
            if j is not None and self.san.luoi[j] == "0" and j not in self.san.bong or con > 2: return h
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
        for j in self._cut_vi_keo(): phat[j] = min(phat.get(j, 0.0), d["hoc_keo"])
        trong = not any(not z.mat and z.id in self.tt.bong_minh for z in self.ban.bong.values()); gan = 5.0 if self.giu_mang else 3.5
        if self.danh and not self.don.song_da and not self.keo_cu:      # ở sát boss (2-4 ô) để nối được, đừng rải rồi bỏ đi
            he = d["bam_boss"] * (d["san_trong"] if trong else 1.0)      # sân KHÔNG có quả nào của mình mà boss ở xa: lỗi lớn nhất lô 4 (158 s) -> tiến lại gần là việc chính, thôi đi dạo
            ds = [(x - he * max(0.0, abs(i % 15 - bo[0]) + abs(i // 15 - bo[1]) - gan), v, i, chu, dl) for x, v, i, chu, dl in ds]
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
            if not self.danh: ds = [z for z in ds if not (z[1] == "nhat" and z[2] in self.do_chua)]; return ds + self._uv_tui(kq, {z[2]: z[0] for z in ds if z[1] == "cho"})
        if self.sap_guc:                                                    # nằm chờ chết ~6 s: thôi đánh, ra giữa bàn chờ (trận đã gặp món rơi RẢI KHẮP bàn)
            self.don.bo(self.now, "boss_sap_guc"); self.o_farm = -1
            return [(x - self.d["cho_roi"] * (abs(i % 15 - 7) + abs(i // 15 - 6)), v, i, "chờ món rơi", dl) for x, v, i, chu, dl in super()._ung_vien(kq, 0, giu, sach) if v == "cho"]
        m = self.ban.minh; b = self.boss; mh = self.mh; san = self.san; now = self.now; i0 = kq.i0; cx, cy = tam_px(i0); mh.dung(san)
        giua = max(abs(m.x - cx), abs(m.y - cy)) <= 20 - self.ts["bien_space"]; phu = lambda i: self.phu(i)[0]; don = self.don
        don.buoc_ra = self._buoc_ra
        don.ra_sau = lambda phu_: max(0.0, min((t for i, t in kq.sach.items() if i not in phu_ and i not in kq.o_qua), default=now + 9) - now - 18 / san.v)      # thân ra khỏi tia sớm hơn lúc tới tâm ô kế ~18 px
        giu_dinh = don.buoc in ("dinh", "bong") and self.cua.khien_con() > self.tsb["khien_can"]      # Đinh ĐÃ đặt, khiên còn phủ: gói server trễ 0,15 s cũng thả bom cho nổ, không để xịt (224516 giây 24,68)
        if self.mang_xau:
            if not giu_dinh: don.bo(now, "mang_giat")
            don.phu_xa = frozenset(); don.kich = False
        don.gap = self._gio_con(self.ban) < self.tsb["gap_gio"] and not self.db.co_chieu      # Dark Hero chỉ có 120 s: gần hết giờ thì dám đánh, dùng hết món
        don.gio_con = self._gio_con(self.ban); don._theo_bay(now, {r * 15 + c: l for c, r, l in self.db.bay}, i0)
        self._td_moi()
        don.sap_dinh = lambda giay: any(z[3] <= now + giay and o_cua(*self.td.cho_dich(self.td.dich[0], max(0.0, z[3] - now))) in z[2] for z in self.td.bong) or self.td.chay.get(o_cua(b.x, b.y), 0.0) > now      # quả khác sắp trúng boss: đừng tốn Đinh cho lần nhốt đó
        don.p_ngay = lambda i, w: 0.0 if i in self.td.o_bong else self.td.danh_gia([i], now + self.tsb["tre_mon"] + w, w, self.suc)[0]
        dk = self.td.dich[0]; tk = self.tsb["tre_kich"]
        don.p_kich_ngay = lambda phu_: self.td.p_du(tk - self.td.gio_thoat(b.x, b.y, dk["v"], -1, phu_, set())) if o_cua(b.x, b.y) in phu_ else 0.0
        don.p_mep_ngay = lambda phu_: self.td.mep(dk, set(phu_), set(), now + tk)
        def chac(phu_, t, gan=None):
            """ĐO 210 Đinh nổ lúc boss không che (19/12, do/dinh.py): boss đi thẳng tiếp mà lúc tia TỚI ô nó vẫn trong tia VÀ cách ô Đinh <= 3 ô: nhốt 114 / 133 = 86 %; còn lại 45 / 77 = 58 %. Cách 0-2 ô: 104 / 118; từ 4 ô: 26 / 49 (tia chạy 0,033 s mỗi ô)"""
            o = o_cua(*self.td.cho_dich(dk, t)); kc = abs(o % 15 - i0 % 15) + abs(o // 15 - i0 // 15); toi = 0.033 * max(0, kc - 1)
            return kc <= (gan or self.tsb["dinh"]["gan"]) and o in phu_ and o_cua(*self.td.cho_dich(dk, t + toi + 0.03)) in phu_
        don.chac_trong = chac      # boss đi thẳng tiếp thì lúc nổ còn trong tia: 5 / 28 Đinh nổ hụt là nó vừa rẽ ra khỏi hàng / cột ngay trước lúc nổ
        don.dd_gan = lambda i: any(abs(o_(j)[0] - i % 15) + abs(o_(j)[1] - i // 15) <= 1 for o, _ in self.dd for j in o)
        mon, self.muon_no = ([], False) if self.mang_xau and not giu_dinh or self._cho_sam(True) else don.nhip(now, b, mh, self.cua, m.x, m.y, i0, phu, suat, giua, sach); self.bam += mon
        if not self._cho_sam(True): self._len_bom(); self._phi_tieu()
        ds = super()._ung_vien(kq, suat, giu, sach); ds += self._quet_noi(kq, suat); d, goc = self.d, self.d["goc"]; nen = {i: x for x, v, i, _, _ in ds if v == "cho"}; cv, co = self.dich
        ib = o_cua(b.x, b.y); xb = buoc_tu(san, [ib], 9); dem = [0] * 10      # boss NÉ mọi bóng nó thấy: 1 s trước lúc nổ chỉ 2% còn trong tia (349 bóng, 13 trận); nó dính vì BƯỚC VÀO tia đang cháy ngay sau khi bóng nổ
        for k in xb.values(): dem[k] += 1                                    # -> bóng thường phải phủ chỗ nó có thể Ở sau ~3 s (lệch 3 / 5,9 / 9,4 ô), càng nhiều đợt nổ rời nhau càng tốt
        vw = self.tsb["vong_3s"]; self.vung = {i: self.tsb["he_so_vung"] * vw[k] / dem[k] for i, k in xb.items()}
        ds += self._uv_tui(kq, nen)
        if don.con("dart") > 0 and now >= self.ngam_nghi and not don.buoc and not self.cua.xa_minh and don.ho_luc < now + 1.0 and not don.song_da:      # có Phi tiêu: đứng sẵn chỗ sạch, thẳng hàng với quả bom mà boss đang trong tia / sát mép
            o_b = o_cua(b.x, b.y); sat = {o_b} | {j for _, j in BEN[o_b]}; hang = {}
            for z in self.td.bong:
                if z[0] in self.cua.xa or z[3] - now < 0.6 or not sat & z[2]: continue
                for j in phu_nho(san.luoi, z[1], 9)[0]:
                    if abs(j % 15 - z[1] % 15) + abs(j // 15 - z[1] // 15) >= 2: hang[j] = max(hang.get(j, 0.0), 1.0 if z[4] else 0.8)
            ds += [(nen.get(i, 0.0) + d["co_viec"] + d["tieu"] * hang[i] / (t - now + goc) + (d["giu_dich"] if (cv, co) == ("ngam", i) else 0.0), "ngam", i, "ngắm bom để bắn Phi tiêu", None) for i, t in kq.sach.items() if i in hang and t - now < 1.0 and not san.khoang[i]]
        if don.phu_xa and self.cua.khien_con() < 1.0:                       # bóng điều khiển của mình vừa thả: ra khỏi tia nhanh nhất rồi Space
            ds += [(nen.get(i, 0.0) + d["co_viec"] + d["roi_tia"] / (t - now + 0.15), "roi", i, "ra khỏi tia rồi kích", None) for i, t in kq.sach.items() if i not in don.phu_xa and t - now < 1.2]
        if don.buoc in ("dinh", "bong"):
            if don.o in kq.sach: ds.append((nen.get(don.o, 0) + d["danh"], "danh", don.o, f"đòn {don.so}: {don.buoc}", None))
            return ds
        so_ = don.so_chieu_toi(o_(ib)); d_ = 0.25 if don.song_da and not don.che_ngay else 1.0; san1 = not self.giu_mang and not self.cua.xa_minh and don.san_don1(max(suat, 0), self.cua.khien_con(), self.cua.dinh); san2 = don.con("remote") > 0 and not self.cua.xa_minh and suat > 0 and now - don.t_mon.get("remote", -9) > 0.3; keo_ = don.keo_san(now, don.gio_con) and not self.tren_thu; cham_ = self.keo_cu; tre = self.tsb["tre_mon"] * 2 + self.tsb["tre_dinh_no"]; cb, rb = ib % 15, ib // 15
        trong_ = not any(not z_.mat and z_.id in self.tt.bong_minh for z_ in self.ban.bong.values())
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
            if san2 and not so_ and i not in san.bong and not san.khoang[i] and q < 1.2 and mh.p_trung(p, min(q + 0.3, 1.6)) > 0.3 and any(k not in p and san.di[k] and k not in san.bong for _, j in BEN[i] if san.di[j] and j not in san.bong for _, k in BEN[j]):      # ô thả rồi rẽ 1 cái là khỏi tia
                z = don.p_ngay(i, 0.2 if self.cua.khien_con() > 1.8 else 0.4)
                if z > 0.3: ds.append((x + d["co_viec"] + d["dat_xa"] * sm * z / (q + goc) + (d["giu_dich"] if cv == "dat_xa" and co == i else 0.0), "dat_xa", i, f"thả bóng điều khiển {z:.0%}", None))
            z = 0.0 if so_ or self.cua.xa_minh or not self._duoc_goc(now + q, suat) else self.chan(i) * self.bo_goc.get(i, (0, 1.0))[1]
            if z > (0.05 if trong_ else 0.1) and suat > 0 and i not in san.bong: ds.append((x + d["co_viec"] + d["chan"] * sm * z / (q + goc) + (d["giu_dich"] if cv == "chan" and co == i else 0.0), "chan", i, f"phủ {z:.0%} lối boss", None))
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

    # ---- NỐI SÁT GỐC (người dùng 19/12/2026 ~10:15) ----
    def _giu_suat(self):
        """số suất luôn chừa để nối: 2 bóng -> 1 gốc + 1 nối; từ 5 bóng chừa 2"""
        b = self.ban.minh.bong; xa = abs(self.boss.x - self.ban.minh.x) + abs(self.boss.y - self.ban.minh.y) > 280; return 0 if b <= 1 or xa else 2 if b >= 5 and self.tsb["vong"]["bat"] else 1      # boss xa > 7 ô: chưa nối được gì, khỏi chừa

    def _duoc_goc(self, t, suat):
        """lúc t có được rải thêm 1 quả GỐC không: còn suất ngoài phần chừa, và lệch giờ với gốc trước để có nhiều đợt nổ rời nhau"""
        g = self._giu_suat(); c = self.tsb["noi"]
        if self.tsb["vong"]["bat"] and not self.vg and not self.cho_vg: g = min(g, 1); gian = c["cach_goc"]      # không có vòng nào với tới: giữ nhiều suất cũng chẳng để làm gì
        else: gian = max(c["cach_goc"], c["no"] / max(1, self.ban.minh.bong - g))
        self.ly_goc = "chua_suat_noi" if suat <= g else "gian_goc"      # lô 9: 114 s mang lý do "chua_suat_noi", 97 s trong đó còn >= 2 suất = thật ra là GIÃN GIỜ giữa 2 gốc; nay ghi riêng
        return suat > g and t - self.t_goc >= gian

    def _loi_ra(self, i, cung, phu, T):
        """giây để thân MÌNH rời tâm ô i tới chỗ khỏi mọi tia của đợt này (9 = không có)"""
        san = self.san; thay = {i}; lop = [i]
        for b in range(1, 5):
            moi = []
            for a in lop:
                for _, j in BEN[a]:
                    if j in thay or not san.di[j] or j in san.bong: continue
                    thay.add(j); moi.append(j)
                    if j not in cung and j not in phu and not (san.khoang[j] and san.khoang[j][0][0] < T + 1.0): return (b * 40 - 18) / san.v + self.tsb["noi"]["bien_ra"]
            lop = moi
        return 9.0

    # ---- VÒNG: gốc -> ô chờ -> kéo 1-3 quả -> thoát (mon/vong.py); ở đây chỉ chấm vòng nào đáng với boss ----
    vg = {}; cho_vg = {}; chot_v = None; t_bit = -9.0; t_vg = -9.0; khoa_vg = None; bo_goc = {}; vong_dang = None; cam_vg = {}; ly_goc = "chua_suat_noi"

    ly_vong = {}

    def _ly_vong(self, vi): self.ly_vong = {**self.ly_vong, vi: self.ly_vong.get(vi, 0) + 1}      # số nhịp đứng đúng ô thả mà từng lý do giữ lại: in ở boss_vong_tk

    def _tt_vong(self, suat): tt = self._tt_mon(); tt.suat = suat; return tt

    def _cham_vong(self, v, tt):
        """xác suất boss dính: ở từng ô nó CÓ THỂ đứng lúc quả nối đầu hiện ra (mo_hinh_boss), nó thấy quả phủ ô đó rồi có chạy kịp ra khỏi CẢ vùng không"""
        td = self.td; c = self.tsb["noi"]; d = td.dich[0]; now = self.now
        if d["mien"] > v.no - 0.05: return 0.0
        P = self.mh.o_sau(max(v.gio[0] - now, 0.0) + c["tre_hien"]); U = None; p = 0.0
        for o, q in P.items():
            if q < 0.03: continue
            if v.moi >> o & 1:
                if U is None: U = set(vong.o_trong(v.vung)); cam = set().union(*[z[2] for z in td.bong if v.no - 0.8 < z[3] < v.no + 0.4 and abs(z[3] - v.no) > 0.05])
                k = next((n for n, j in enumerate(v.day) if vong.phu(tt.luoi, j, tt.suc) >> o & 1), len(v.day) - 1); w = v.no - v.gio[k] - c["tre_hien"]; x, y = tam_px(o)
                p += q * max(td.p_du(w - td.gio_thoat(x, y, d["v"], -1, U, cam)), td.o_lai(w))
            elif not v.vung >> o & 1 and any(v.moi >> j & 1 for _, j in BEN[o]): p += q * c["p_mep"]      # đứng sát mép phần mới: hay tự bước vào tia đang cháy
        return p

    def _tim_vong(self, suat):
        """vg = {ô thả kế: (điểm, Vong)} cho gốc SẮP tới giờ (chọn theo chỗ boss đang đứng);  cho_vg = {ô chờ: (điểm, giờ vào)} cho gốc còn lâu: lúc này đoán boss ở đâu là vô ích, chỉ cần chọn
        chỗ đứng mà từ đó với tới được nhiều ô boss có thể trú nhất. Tính lại khi sân bom đổi hoặc quá tinh_lai giây"""
        cv = self.tsb["vong"]; khoa = (tuple(z[0] for z in self.td.bong), suat); now = self.now; tre = self.tsb["noi"]["tre_hien"]
        if khoa == self.khoa_vg and now - self.t_vg < cv["tinh_lai"]: return self.vg
        self.khoa_vg, self.t_vg = khoa, now; tt = self._tt_vong(suat); P = {}; gan = []; xa = {}; self.vg = {}; self.cho_vg = {}
        for v in vong.tim(tt, toi_da=min(cv["keo_nhanh"] if tt.v >= cv["toc_nhanh"] else cv["keo"], suat)):      # quả nối TRƯỚC quả cuối báo cho boss sớm thêm 1 nhịp (40 px / tốc): tốc 6 là +0,21 s mỗi quả -> lúc chậm chỉ nối 1 quả cực sát
            g = v.gio[0] - now
            if g > cv["chot"]: z = xa.setdefault(v.no, {}); z[v.day[0]] = z.get(v.day[0], 0) | v.moi; continue
            k = round(g, 1); o = P.get(k) or P.setdefault(k, self.mh.o_sau(max(k, 0.0) + tre)); gan.append((sum(q for i, q in o.items() if v.moi >> i & 1) + 0.002 * bin(v.moi).count("1"), v))
        gan.sort(key=lambda z: -z[0])
        for _, v in gan[:cv["xet_ky"]]:
            p = self._cham_vong(v, tt)
            if v.day[0] not in self.vg or p > self.vg[v.day[0]][0]: self.vg[v.day[0]] = (p, v)
        if xa:
            no = min(xa); D_ = self.mh.o_sau(min(max(no - 0.5 - now, 0.0), 1.6)); M = {}
            for i, m in xa[no].items():
                for k in {i} | {j for _, a in BEN[i] for j in (a, *(e for _, e in BEN[a]))}:
                    if self.san.di[k]: M[k] = M.get(k, 0) | m
            self.cho_vg = {k: (sum(q for i, q in D_.items() if m >> i & 1), no - cv["chot"] - 0.2) for k, m in M.items()}
        return self.vg

    def _goc_noi_duoc(self, i, suat):
        """thả GỐC ở ô i bây giờ thì có vòng nào kéo tới chỗ boss hay trú không -> 1 có, 0.6 có vòng mà không tới chỗ nó, 0.3 không vòng nào"""
        if suat < 2 or self.keo_cu: return 1.0
        tt = self._tt_vong(suat); ds = vong.tim(tt, goc=[(i, self.now)], toi_da=min(2, suat - 1))
        if not ds: return self.tsb["vong"]["goc_khong"]
        m = 0; gan = vong.gan_dich(tt, 3)
        for v in ds: m |= v.moi
        return 1.0 if m & gan else self.tsb["vong"]["goc_xa"]

    def _quet_noi(self, kq, suat):
        """mỗi GỐC (bóng mình hoặc boss) sắp nổ: ô nào trong tia gốc mà thả 1 quả lúc gốc còn ~0,3-0,5 s thì boss không kịp ra. Chấm bằng giờ boss cần để RA HẾT vùng nổ (tinh_don.py), không bằng đoán vị trí.
        -> việc "noi_day" (tới ô thả, đúng giờ thì _dat thả) và "rinh" (đứng sẵn ô sạch cách ô thả <= 2 bước)"""
        self.noi = {}; b = self.boss; c = self.tsb["noi"]; self.vong_dang = None
        if self.tieu: return []      # Phi tiêu đang bay: quả đó nổ trong ~0,1-0,4 s chứ không phải giờ cũ, "nối" / "rình" lúc này là đi vào đúng tia nó (225304 giây 5,74: việc "nối sát" kéo về giữa làn rồi dính)
        if suat <= 0 or self.cua.xa_minh or self.mang_xau or self.don.song_da or self.don.so_chieu_toi(o_(o_cua(b.x, b.y))): return []
        san = self.san; now = self.now; td = self.td; d = self.d; goc_ = d["goc"]; ds = []; den = {}; khien = self.cua.khien_con(); gx = []; cu = -9.0
        for g in td.bong:
            if c["truoc"][0] <= g[3] - now <= c["truoc"][1] and g[3] - cu > 0.05: gx.append(g); cu = g[3]
        if not gx and not self.tsb["vong"]["bat"]: return []
        for k, v in kq.moi_nut():
            if not k & 15 and (k >> 4 not in den or v[0] < den[k >> 4]): den[k >> 4] = v[0]
        if self.tsb["vong"]["bat"]:
            for i, (p, v) in self._tim_vong(suat).items():
                if p >= self.tsb["vong"]["p_min"] * (self.tsb["vong"]["giu"] if self.dich == ("noi_day", i) else 1.0) and i in den and den[i] <= v.gio[0] + 0.04 and now - self.cam_vg.get(i, -9.0) > 0.8: self.noi[i] = (min(p, 1.0), v.gio[0], v.no, v.no - v.gio[0] - c["tre_hien"])
            if self.chot_v:                                                 # ĐÃ chọn vòng 1 quả: theo tới lúc cửa an toàn bảo thả. vong.tim thôi trả vòng khi gốc còn < 0,45 s, mà cực sát là thả lúc còn ~0,4 s -> không giữ thì bỏ đi ngay trước lúc thả
                i, v = self.chot_v; w = v.no - now - c["tre_hien"]
                if i not in self.noi and w > 0.15 and now - self.cam_vg.get(i, -9.0) > 0.8 and i in den and den[i] <= max(v.gio[0], now) + 0.04 and any(abs(z[3] - v.no) < 0.06 for z in td.bong):
                    p = self._cham_vong(v._replace(gio=(max(v.gio[0] - 0.1, now),)), self._tt_vong(suat))
                    if p >= self.tsb["vong"]["p_min"] * self.tsb["vong"]["giu"]: self.vg = {**self.vg, i: (p, v)}; self.noi[i] = (min(p, 1.0), max(v.gio[0], now), v.no, w)
            for k, (p, tp) in self.cho_vg.items():
                if p > 0.1 and k in kq.sach and not san.khoang[k]: ds.append((d["co_viec"] + d["rinh"] * p / (0.5 * max(tp - now, 0.0) + max(kq.sach[k] - now, 0.0) + goc_) + (d["giu_dich"] if self.dich == ("rinh", k) else 0.0), "rinh", k, "chờ gốc, với tới %d%% chỗ boss hay trú" % (p * 100), None))
        for g in gx[:4]:
            T = g[3]; cung = set().union(*(z[2] for z in td.bong if abs(z[3] - T) < 0.05)); bx, by = td.cho_dich(td.dich[0], min(T - now, 0.6)); cac = {o_cua(bx, by), o_cua(b.x, b.y)}; ung = set(); cac |= {j for o in list(cac) for e, j in BEN[o] if san.luoi[j] == "0"}      # + ô kề: tia quét sát mép trước mặt nó
            for o in cac: ung |= self.phu(o)[0]                                # quả ở i phủ tới o khi và chỉ khi quả ở o phủ tới i (cùng tầm)
            for i in ung & cung:
                if i in td.o_bong or not san.di[i] or i not in den: continue
                phu = self.phu(i)[0]; co = khien > T - now + c["tia_khien"]; w = c["w_khien"] if co else max(c["w_min"], self._loi_ra(i, cung, phu, T))
                tp = T - c["tre_hien"] - w
                if w > c["w_max"] and T - now > c["w_mep"] or w > c["w_mep"] or den[i] > tp + 0.04: continue
                z = td.don(i, max(tp, now), self.suc)
                if z is None or z.p < c["p_min"] or z.w > (c["w_mep"] if z.kieu == "mep" else c["w_max"] + 0.1): continue
                if i not in self.noi or z.p > self.noi[i][0]: self.noi[i] = (z.p, tp, T, w)
        nn = self.cua.o_noi_no() if khien <= 0 else ()                      # ô boss thả 1 quả vào chỗ sắp nổ là cháy lây ngay: không khiên thì đừng đứng rình ở đó
        for i, (p, tp, T, w) in sorted(self.noi.items(), key=lambda z: -z[1][0])[:5]:
            giu = d["giu_dich"] if self.dich[0] in ("noi_day", "rinh") else 0.0; cho = tp - max(den[i], now); p = min(1.0, p * (1.4 if i == self.o_noi else 1.0))      # đã chọn ô nào thì theo tới cùng, đổi qua đổi lại là trễ giờ
            if cho < c["vao"]: ds.append((d["co_viec"] + d["noi_day"] * p / (max(tp - now, 0.0) + goc_) + giu + (0.3 * d["noi_no"] if i in nn else 0.0), "noi_day", i, f"nối gốc còn {T - now:.2f} s, {p:.0%}", None)); continue
            for k, buoc in buoc_tu(san, [i], 2).items():
                if k in kq.sach and k not in nn and not san.khoang[k] and kq.sach[k] <= tp - buoc * 40 / san.v: ds.append((d["co_viec"] + d["rinh"] * p / (0.5 * (tp - now) + goc_) - 0.3 * buoc + giu, "rinh", k, f"rình gốc còn {T - now:.2f} s", None))
        return ds

    o_noi = -1

    def _xet_noi(self, i0, suat):
        """đang đứng ô i0: thả nối NGAY không -> (thả?, Don). Còn chờ được thì chờ cho sát thêm"""
        c = self.tsb["noi"]; z = self.td.don(i0, self.now, self.suc); cv = self.tsb["vong"]
        if cv["bat"] and i0 in self.vg:
            p, v = self.vg[i0]; con = v.gio[0] - self.now; som = cv["som_cua"] if len(v.day) == 1 else cv["som"]      # vòng 1 quả: hỏi cửa an toàn từ sớm, thả ở nhịp CUỐI cùng cửa còn cho (_dat); vòng nhiều quả: quả đầu là cầu nối, theo lịch
            self._ly_vong("diem_thap" if p < cv["p_min"] else "chua_toi_gio" if con >= som else "tre_gio" if con <= -0.08 else "duoc")
            if p >= (cv["p_tha"] if suat <= 1 else cv["p_min"]) * (cv["giu"] if self.dich == ("noi_day", i0) else 1.0) and -0.08 < con < som: self.vong_dang = v; return True, Don_(i0, self.now, v.no, v.no - self.now - c["tre_hien"], p, "vong%d" % len(v.day), (), (), 0)
        if z is None: return False, None
        if z.w > 1.6: return z.p >= c["p_bit"] and self.now - self.t_goc >= c["cach_goc"] and (suat > self._giu_suat() or z.p > 0.6), z      # đủ giờ: chỉ khi boss HẾT LỐI ra (bịt lối), mỗi lần 1 quả chứ không trút hết
        if z.p < (c["p_tha"] if suat <= 1 else c["p_min"]): return False, z
        n = self.noi.get(i0); con = z.no - self.now - c["tre_hien"]
        if n and z.p < c["p_chac"] and con - 0.03 > n[3]: return False, z            # còn giờ thoát: đợi sát hơn thì boss càng khó ra
        return z.w <= (c["w_mep"] if z.kieu == "mep" else c["w_tha"]), z

    def chan(self, i):
        """phần lối quanh boss (3 bước) mà bóng đặt ở i phủ tới, trừ lối đã có bóng phủ sẵn. Boss dính keo: chỗ nó sẽ bò tới đúng lúc bóng nổ"""
        phu = self.phu(i)[0]; ks = self.san.khoang[i]; a = ks[0][0] - self.now if ks else 9.0; ho = self.don.ho_luc - self.now
        if a < 2.2 and not self.keo_cu: return 0.0      # nằm trong tia đợt sắp nổ: thành nổ chung, không phải gốc mới (nối thì _xet_noi lo)
        if self.keo_cu:
            k = self.mh.p_trung(phu, 2.9) * (0.4 if ho > 3.3 else 1.0) * (0.5 if ks else 1.0)      # ô đã có bóng phủ: nổ chung 1 lúc, không nối được
            return k
        return sum(self.vung.get(j, 0.0) for j in phu) * (0.5 if ks else 1.0)      # ô đang có tia phủ: nổ chung một đợt

    # ---- đặt ----
    def _dat(self, x, y, h, i0, viec, dich, dl, suat, muc):
        if self.cua.bat and (self.cua.xa_minh or self.now - self.don.t_mon.get("remote", -9) < 0.3):      # còn bóng điều khiển của mình: MỌI Space (cả farm) là lệnh KÍCH hết, không đặt được bóng thường
            if not self.don.kich or muc or self.boss is None or self.mang_xau: return 0, False, "co_bong_dieu_khien"
            self.don.da_kich(self.now, self.cua.xa_minh); self.cua.kich_space = True; self.cua.dang_kich = (self.cua.xa_minh, self.now); return 0, True, ""
        if self.boss is not None and self.boss.nhot and self.cuoi: return 0, False, "nhot_lan_cuoi"      # lần nhốt có thể chết: lo chạm, đừng thả bom thừa
        if self.t_chet or self.sap_guc or viec == "cham": return 0, False, "boss_da_guc" if viec != "cham" else "dang_lao_toi"
        if self.boss is None or not self.danh: return super()._dat(x, y, h, i0, viec, dich, dl, suat, muc)
        if self._cho_sam(True): return 0, False, "cho_sam"
        n, _ = self.so_thung(i0)
        if self.mang_xau and not (self.muon_no and self.don.buoc in ("dinh", "bong")): return n, False, "mang_giat"
        if self.don.buoc:
            if not self.muon_no: return n, False, "trong_don"
            if self.now - self.t_space < 0.1: return n, False, "vua_bam"
            ok, vi = self.cua.duyet_dinh(x, y, i0)
            if ok: self.don.da_space(self.now)
            return n, ok, vi
        if muc or suat <= 0 or self.now - self.t_space < self.ts["nghi_space"] or i0 in self.db.dinh: return n, False, "dang_thu_bien" if muc else "het_suat" if suat <= 0 else "vua_bam"
        if not self.don.song_da and not self.don.so_chieu_toi(o_(o_cua(self.boss.x, self.boss.y))):
            tha, dn = self._xet_noi(i0, suat)
            if tha and dn.w < 0.7 and not self.don.chac and self._dd_trong(self.phu(i0)[0]): return n, False, "dong_doi_trong_tia"      # nối sát thì đồng đội cũng không kịp né
            if tha:
                cv = self.tsb["vong"]; la_vong = dn.kieu[:4] == "vong"; sat = dn.w <= 1.6 and self.dich == ("noi_day", i0); dd = cv["du_noi"] if sat else self.ts["du_dat"]; ok, vi, kq2 = self.cua.duyet_dat(x, y, h, suat, dd)
                if ok and dn.w <= 1.6 and dn.p < self.tsb["noi"]["p_chac"] and (self.dich == ("noi_day", i0) if not la_vong else len(self.vong_dang.day) == 1):      # đi ngang qua (không phải đích) thì thả như cũ
                    # NỐI CỰC SÁT (người dùng nhắc 3 lần): boss né bom đã nằm, bom hiện sát nút thì không kịp. Chưa thả thì boss chưa biết gì -> đứng trong ô, nhịp nào cũng hỏi cửa an toàn,
                    # tới khi đường ra chỉ còn dư du_tha giây mới thả (cửa đã trừ nổ sớm nhất + trễ server + du_dat). Có khiên che / lối ra không qua tia: theo giờ của vòng (mon/vong.py)
                    du = max(kq2.du(j) for j in kq2.sach) - dd
                    if (du > cv["du_tha"] and du < 9.0 or la_vong and du >= 9.0 and self.vong_dang.gio[0] - self.now > 0.0) and dn.w > cv["w_san"]:
                        if self.cua.khien_con() <= 0 and self.now - self.t_bit > 0.04:      # đang đợi TRONG vùng sắp nổ: boss thả 1 quả là bịt mất lối rút (214335 giây 66,8) -> thôi ô này, đi ra ngay
                            self.t_bit = self.now; ib = o_cua(self.boss.x, self.boss.y); gan = [j for j in [ib] + [j for _, j in BEN[ib]] if j != i0 and self.san.luoi[j] == "0" and j not in self.san.bong][:3]
                            if gan and self.cua.bit_loi(x, y, h, i0, gan, 10): self.cam_vg = {**{k: t for k, t in self.cam_vg.items() if self.now - t < 1.0}, i0: self.now}; self._ly_vong("boss_bit_loi"); return n, False, "boss_bit_duoc_loi"
                        self._ly_vong("cho_sat"); return n, False, "cho_sat"
                if not ok and la_vong and vi == "khong_co_o_tru": self.cam_vg = {**{k: t for k, t in self.cam_vg.items() if self.now - t < 1.0}, i0: self.now}      # cửa không cho ra: thôi ô này, đừng đứng lì
                if ok and dn.w > 1.6: self.t_goc = self.now
                if ok and dn.kieu[:4] == "vong" and len(self.vong_dang.day) > 1: self.o_noi = self.vong_dang.day[1]
                if dn.kieu[:4] == "vong": self._ly_vong("THA" if ok else "cua:" + vi)
                if ok: self.khoa_vg = None; self.chot_v = None; self.sk("boss_noi", o=o_(i0), p=round(dn.p, 2), w=round(dn.w, 2), kieu=dn.kieu, khien=round(self.cua.khien_con(), 2), suat=suat)
                return n, ok, vi or "noi"
        if i0 in self.noi: return n, False, "cho_noi"
        if suat == 1 and abs(self.boss.x - x) + abs(self.boss.y - y) < 160 and self.don.san_don1(suat, self.cua.khien_con()): return n, False, "de_danh_cho_don"
        z = 0.0 if self.don.so_chieu_toi((int(self.boss.x // 40), int(self.boss.y // 40))) else self.chan(i0)
        if suat == 1 and self.don.con("remote") and not self.don.song_da and abs(self.boss.x - x) + abs(self.boss.y - y) < 280 and (self.don.lau > self.tsb["cho_lau"][0] or self.don.gap or self.keo_cu or self.cua.khien_con() > 1.0): return n, False, "de_danh_bong_dieu_khien"      # bóng điều khiển cũng tốn 1 suất; nó nổ tức khắc nên đáng hơn 1 quả thường (boss né ~97%)
        if abs(self.boss.x - x) + abs(self.boss.y - y) < 170 and not self.giu_mang and not self.don.song_da and self.don.ho_luc - self.now < 0.6 and self.don.san_don1(suat, self.cua.khien_con(), self.cua.dinh): return n, False, "de_danh_cho_don"      # sát boss mà còn Khiên + Đinh: ra đòn chứ đừng rải bóng làm nó né đi
        pha = n and self.so_thung(i0)[1] > 0 and (self.yeu or suat > self._giu_suat()) and (abs(self.boss.x - x) + abs(self.boss.y - y) > 200 or suat > self._giu_suat())
        if not pha and not self._duoc_goc(self.now, suat): return n, False, self.ly_goc      # cấm thả hết suất rồi bỏ đi
        if self.tsb["vong"]["bat"] and not pha:
            if self.now - self.bo_goc.get(i0, (-9.0, 1.0))[0] > 0.3: self.bo_goc = {i: x for i, x in self.bo_goc.items() if self.now - x[0] < 0.7}; self.bo_goc[i0] = (self.now, self._goc_noi_duoc(i0, suat))
            z *= self.bo_goc[i0][1]
        nguong = 0.06 if not any(not z_.mat and z_.id in self.tt.bong_minh for z_ in self.ban.bong.values()) else 0.18      # tầm 2 thì chỗ tốt nhất cũng chỉ ~0,1: sân trống thì cứ thả
        if z < nguong and not (n and self.so_thung(i0)[1] > 0): return n, False, "khong_chan_duoc"
        if self.bac_dat[0] == i0 and self.now - self.bac_dat[1] < 0.03: return n, False, self.bac_dat[2]
        ok, vi, _ = self.cua.duyet_dat(x, y, h, suat)
        if ok and self.cua.khien_con() <= 0:                                # không khiên: boss thả thêm 1 quả ngay cạnh thì còn đường không
            p = {}
            for t in (0.0, 0.2, 0.45):
                for j, q in self.mh.o_sau(t).items(): p[j] = max(p.get(j, 0.0), q)
            gan = sorted((j for j in p if p[j] > 0.12 and j != i0 and abs(j % 15 - i0 % 15) + abs(j // 15 - i0 // 15) <= 6), key=lambda j: -p[j])[:4]
            if gan and self.cua.bit_loi(x, y, h, i0, gan, 10): ok, vi = False, "boss_bit_duoc_loi"
        if ok: self.t_goc = self.now
        if not ok: self.bac_dat = (i0, self.now, vi)
        return n, ok, vi
