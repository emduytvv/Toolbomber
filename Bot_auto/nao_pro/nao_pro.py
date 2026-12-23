"""NÃO CHUYÊN NGHIỆP (HLM36) = não né (nao/viec.py) + MÚA BOM + NỐI SÁT NÚT. Bước 1: chưa dùng món tấn công, không khiên tay.

    nao = NaoPro(so, ts, tsp, su_kien); qd = nao.quyet(ban, tam, s, sks, giu); nao.bam = [món cần bấm nhịp này]
1 luật cứng (cua_pro.py: không dính + còn đường sống), còn lại là điểm (thong_so_pro.json, đổi theo pha farm / xen / full).
Việc thêm: "don" (tới ô thả quả nối nhắm địch), "mua" (nuôi gốc lệch giờ), "cham" (địch hết đồ cứu), "khoan" (mở hốc đầu trận).
tsp["danh"] = false: gọi thẳng não né, quyết định y hệt.
"""
import copy, random, time
from bisect import bisect
from collections import deque
from dich_pro import TinhDon, Don
from cua_pro import CuaPro, TRON
from mon_danh import MonDanh
from vong_noi import VongNoi
import goc
import nua_o
import duong_nc
from nap_mon import nap_mon
di_dung, _dn = nap_mon("di_dung", "don_no"); Kim = _dn.Kim
from math import exp
from duong import BEN, VEC, MAI, N, cs, o_, o_cua, tam_px, buoc_tu, phu_nho
from giu_phim import toi_diem, huong_tru, chon_huong
from thong_tin import ThongTin, HUONG
import viec as _viec
from viec import BoNao, QuyetDinh
from kieu import O_PX, COT

_viec.TEN_VIEC.update(don="RA ĐÒN", mua="múa bom", cham="LAO TỚI CHẠM", khoan="khoan mở hốc", noi="QUAY LẠI NỐI", ra_kip="ra khỏi tia rồi kích", dinh="đòn Đinh", nem="tới chỗ ném", nhay="NHẢY LÒ XO", da="đá bóng mở lối")
def kq_i0(m): return o_cua(m.x, m.y)


_LOP_TRU = {}
def _lop_tru(base):
    """lớp con của lớp SÂN CHÍNH của nhịp (cua.san: San / SanLech), tim2() gọi thêm san._tru(san, kq, x, y, cho) để thêm CHỖ TRÚ NỬA Ô (NaoPro._them_tru).
    Chỉ sân chính được đổi lớp (NaoPro._boc_tru, sau moi_nhip); sân thử thả / thử bịt / cửa đặt / sân gấp dựng mới nên không bao giờ thấy chỗ trú (soi 22/12 #9: chỗ trú nâng dư cửa thả, vòng xong 6 -> 2).
    Đổi lớp chứ không gán hàm vào thể hiện: CuaPro.san_them sao chép nông (copy.copy) sân (bản sao vẫn có tim2 này nhưng _them_tru chỉ nhận đúng sân chính)"""
    k = _LOP_TRU.get(base)
    if k is None:
        def tim2(self, x, y, cho=None):
            kq = base.tim2(self, x, y, cho); f = getattr(self, "_tru", None)
            if f is not None: f(self, kq, x, y, cho)
            return kq
        k = _LOP_TRU[base] = type(base.__name__ + "Tru", (base,), {"tim2": tim2})
    return k
_TRU = {"tru_dy": 12.0, "tru_som": 0.06, "tru_xa": 1.0, "tru_may": 120.0, "tru_lac": 3.0}      # số chỗ trú nửa ô mặc định (thong_so_pro.json nua_o.dno đè; nghĩa: NaoPro._tim_tru)
MON_PHU = {27: 4, 45: 4, 50: 4, 51: 4, 54: 4}                 # Sâm, Khiên, Đinh, Bom radio, Radar rơi trong trận: có lợi, nhặt khi tiện


class TinPro(ThongTin):
    """chỉ số GỐC không lẫn Sâm / Superman; sắp hết Sâm thì tính đường bằng tốc gốc"""
    sam_tu = None; sam_bam = None; tsp = None; o_bay = {}; duoc_giam = False
    def o_cam(self):
        """ô có Keo / Bẫy chuột / Vỏ chuối (của ai cũng vậy, kể cả của mình) = ô cấm trên MỌI đường; chỉ khi hết mọi lối khác (sân mức gấp) mới được giẫm.
        Review 19/12: cờ chung `bay` đang tắt nên HLM36 giẫm Keo của chính mình 8 lần / 11 trận, 96 s chạy tốc 2, gây 1 lần dính + 2 lần hết đường"""
        return () if self.duoc_giam else tuple(i for i, k in self.o_bay.items() if k != "pin")

    def xoa(self): super().xoa(); self.sam_tu = self.sam_bam = None; self.goc_that = None; self.sup_tu = None; self.cu = False; self.tre_cu = 0.0; self.t_nhay = self.cu_den = -9.0; self.so_goi = 0; self.vet_tre = deque(); self.mang = (0.0, 0.0, 0.0); self.mang_doi = None

    cu = False; tre_cu = 0.0; t_nhay = -9.0; mang_doi = None; mang = (0.0, 0.0, 0.0); ngung_noi = False
    def _mang(self, s, m, now):
        """DỮ LIỆU CŨ / MẠNG TRỄ (review lô 6; 091251: trễ khứ hồi p50 488 ms, vị trí báo về lệch p95 153 px, 3 lần bị nhốt ở chỗ MÁY CHỦ còn thấy mình). Ngưỡng: thong_so_pro.json["cu"].
        3 dấu hiệu: trễ khứ hồi game tự đo (s["tre_mang"]), tuổi gói server cuối (s["goi"] không đổi), lệch giữa hình (x, y) và vị trí máy chủ báo về (x2, y2).
          cu      đang cũ (giữ thêm `giu` giây sau dấu hiệu cuối): não dừng nối sát / Đinh lướt / mở đòn món, tránh băng qua vùng sắp nổ
          tre_cu  giây phải ra khỏi tia SỚM hơn bình thường (cua_pro._san dời đầu mọi đợt nguy sớm lên chừng ấy); mạng sạch = 0, không đổi gì
          t_nhay  lần cuối có dấu hiệu nhẹ: lệnh bom bấm trước đó mà chưa hiện thì cửa giữ tiếp, không quên sau 0,25 s
          ngung_noi  cu, hoặc mới có dấu hiệu nhẹ trong giu_nhay giây: KHÔNG nối sát / đòn lẻ / mở món (quả nối chỉ dư ~0,04-0,3 s, trễ thêm 70 ms là hết; bàn trễ 060434 giây 118,5: nối lúc trễ 114 ms, lệch 75 px -> dính)"""
        c = self.tsp["cu"]; rtt = s.get("tre_mang") or 0.0; tuoi = now - self.t_goi if self.t_goi is not None and self.so_goi >= 3 else 0.0      # so_goi: đồng hồ gói phải đang chạy thật (bàn diễn tập để goi cố định)
        lech = 0.0 if m.get("nhot") or m.get("guc") else abs(m["x"] - m["x2"]) + abs(m["y"] - m["y2"]); v = self.vet_tre; self.mang = (rtt, tuoi, lech)
        if rtt >= c["nhay_tre"] or tuoi >= c["nhay_tuoi"] or lech >= c["nhay_lech"]: self.t_nhay = now
        if rtt >= c["tre_mang"] or tuoi >= c["tuoi_goi"] or lech >= c["lech_px"]: self.cu_den = now + c["giu"]
        cu = now < self.cu_den
        if cu:
            v.append((now, max(rtt - c["tre_chuan"], tuoi - c["tuoi_chuan"], lech / max(self.toc(now), 60.0) - self.ts["tre_server"], 0.0)))
            while v[0][0] < now - c["giu"]: v.popleft()
            self.tre_cu = min(max(z[1] for z in v), c["tre_tran"])
        elif v or self.tre_cu: v.clear(); self.tre_cu = 0.0
        if cu != self.cu: self.cu = cu; self.mang_doi = (cu, rtt, tuoi, lech)      # NaoPro ghi sự kiện pro_mang
        self.ngung_noi = cu or now - self.t_nhay < c["giu_nhay"]

    t_cn = None
    def cap_nhat(self, s, ban, sks=(), tam=None):
        if s["t"] == self.t_cn: return                                  # nhịp thả bom hỏng rồi tính lại đủ: không đếm món 2 lần
        if s.get("goi") != self.goi_cu: self.so_goi += 1
        self.t_cn = s["t"]; super().cap_nhat(s, ban, sks, tam); m = self.minh; now = s["t"]
        if not m: return
        self._mang(s, m, now)
        cs3 = (m["bong"], m["suc"], m["toc"]); g = self.goc_that; sup = bool(m.get("toi_da"))
        self.sup_tu = (self.sup_tu or now) if sup else None
        if self.sam_tu is not None and now - self.sam_tu > self.tsp["sam_dai"] + 0.4: self.sam_tu = None
        if self.sam_tu is None and not sup:
            if g and self.sam_bam and now - self.sam_bam < 1.0 and (cs3[1] >= g[1] + 2 or cs3[2] >= g[2] + 2): self.sam_tu = now
            else: self.goc_that = list(cs3)
        elif g:                                                        # đang tăng tạm: tự cộng món mình nhặt vào chỉ số gốc
            for k in sks:
                if k.loai == "do_nhat" and m["id"] in k.du["nguoi"]:
                    ma = k.du["ma"]
                    if ma == 1: g[0] = min(9, g[0] + 1)
                    elif ma == 2: g[1] = min(8, g[1] + 1)
                    elif ma == 3: g[2] = min(10, g[2] + 1)
                    elif ma == 4: g[1] = 8
                    elif ma == 13: g[2] = 10
        if self.goc_that: self.goc = tuple(self.goc_that)

    def tang_con(self, now):
        """giây còn lại của Sâm / Superman (0 = không có)"""
        a = self.sam_tu + self.tsp["sam_dai"] - now if self.sam_tu else 0.0; return max(a, self.sup_tu + 12.0 - now if self.sup_tu else 0.0)

    def toc(self, now):
        v = super().toc(now)
        return min(v, self.goc[2] * self.ts["px_moi_toc"]) if self.goc and 0 < self.tang_con(now) < self.tsp["sam_sap_het"] else v

    def mon_can(self):
        r = super().mon_can(); self.cuom = set()
        for ma in (1, 2, 3, 4, 13):
            if ma not in r: r[ma] = 4; self.cuom.add(ma)                # mình đầy rồi: cuỗm cho địch khỏi có
        for ma, b in MON_PHU.items(): r.setdefault(ma, b)
        return r


def huong_dung(ts, san, v, x, y, giu=None, da=False):
    """đứng trú 1 ô mà không bị game TRƯỢT sang làn bên: ép mép bàn / tường kín 2 bên trước; tường có làn bên trống thì phải gần đúng tâm mới ép
    (19/12/2026, trận 070605 giây 40: ép khối cứng lúc lệch ~8 px, bị trượt xuống hàng đang nổ)"""
    i = o_cua(x, y); cx, cy = tam_px(i); ke = dict(BEN[i]); tot = None
    def mo(h, g):                                                          # làn bên phía g + ô chéo trống: lệch về phía đó là bị trượt
        a = ke.get(g); b = None if a is None else dict(BEN[a]).get(h); return ke.get(h) is not None and a is not None and b is not None and san.luoi[a] == "0" and san.luoi[b] != "1"
    for h in range(4):
        j = ke.get(h)
        if j is not None and san.luoi[j] != "1": continue
        e = y - cy if h < 2 else x - cx; duong, am = (mo(h, 2), mo(h, 3)) if h < 2 else (mo(h, 0), mo(h, 1))      # ngang: lệch XUỐNG 2 px đã trượt, lệch LÊN 9 px chưa (đo 19/12, cua_pro.truot)
        if -(7 if h < 2 and am else 4 if am else 9) <= e <= ((0.5 if h < 2 else 4) if duong else 9) and (tot is None or (duong or am, h != giu) < tot[0]): tot = ((duong or am, h != giu), h)
    if tot: return tot[1]
    if any(j is None or san.luoi[j] == "1" for j in (ke.get(h) for h in range(4))):      # có tường mà đang lệch: về tâm theo trục lệch trước
        if giu is not None: x += VEC[giu][0] * v * ts["du_doan"]; y += VEC[giu][1] * v * ts["du_doan"]
        ex, ey = x - cx, y - cy
        if max(abs(ex), abs(ey)) > 4 or ey > 0.5: return (1 if ex > 0 else 0) if abs(ex) >= abs(ey) and abs(ex) > 4 else (3 if ey > 0 else 2)
    h = huong_tru(ts, san, v, x, y, giu)
    if da and ke.get(h) in san.bong:                                       # đang đá được bóng (Quỷ đỏ): ép vào bóng là nó lăn mất -> lắc quanh tâm theo trục khác
        q = [g for g in range(4) if ke.get(g) is not None and san.di[ke[g]] and ke[g] not in san.bong]
        if q: e = x - cx if q[0] < 2 else y - cy; h = next((g for g in q if (g in (0, 2)) == (e < 0)), q[0])
    return h


class HetLoiNem(Exception):
    """BoNao đòi _chon trả một đích. Ngắt trước khi đi và đặt nếu hết lối sau ném."""


class NaoPro(VongNoi, BoNao):
    LOP_CUA = CuaPro                                                        # ray_nao.NaoRay thay bằng CuaRay
    def _huong_nhe(self, q): return q.huong                                 # phím của nhịp nhẹ: giữ phím nhịp trước (NaoRay hỏi bộ lái ray)
    def vung_mon(self, mon, x, y, h): return False                          # thân lệch khỏi giữa ô mà vẫn được MỞ món này (NaoRay: đang trên đường nâng cao)
    def chan_kip(self, x, y, h): return False                               # chỗ này chưa được mở Bóng điều khiển dù thân ở giữa ô (NaoRay: bom chưa chắc rơi đúng ô)

    def __init__(self, so, ts, tsp, su_kien=None, xem=False):
        self.tsp, self.sk = tsp, su_kien or (lambda *a, **k: None); self.danh = tsp["danh"]; self.bam = []; super().__init__(so, ts, xem)
        if self.danh:
            self.tt = TinPro(ts); self.tt.tsp = tsp; self.cua = self.LOP_CUA(so, ts, tsp, self.tt); self.td = TinhDon(tsp); self.mon = MonDanh(self); self.cua.lay_mon = self._lay_mon; self.d_pha = {k: {**ts["diem"], **tsp["diem_" + k]} for k in ("farm", "danh")}; self.dnc = duong_nc.thong_so(self.cua.nl); self.dno = duong_nc.thong_so_diem(self.cua.nl); self.xoa()
            if self.dno and self.dno["tru"]: self._boc_tru()

    def xoa(self):
        super().xoa(); self.bam = []; self.ck = di_dung.ChongKet(self.sk); self.kim = Kim(dich_kip=self.tsp["pet"]["dich_kip"]); self.kh = None; self.gia_goc = {}; self._tt = None; self.noi_dem = {}; self.t_ke = -9.0; self.het_nhay = -9.0; self.nhay = None; self.hut_nhay = 0; self.dem_bac = {}; self.vi_don = ""; self._thoat_cho = None; self._kim0 = 0; self._khoa_nho = []
        if hasattr(self, "mon"): self.mon.xoa()
        self._loi_rut = (); self._loi_chen = None; self._dnc_tt = None; self._dnc_khong = {}; self._dnc_vong = None; self._dnc_dc = False
        self.pha = "farm"; self.muon = 1.0; self.muon_ghi = (9.0, -9.0); self.t_muon = self.t_con = -9.0; self.so_con = 0.0; self.goc_cu = [0, 0, 0]; self.t_goc = [0.0, 0.0, 0.0]; self.thieu = {}; self.d_tron = self.d_pha["farm"] if hasattr(self, "d_pha") else self.d; self.nho = {}; self.hang = deque(); self.kieu_cu = ""; self.so_don = 0; self.t_cum = -9.0; self.n_cum = 0; self.dich_tt = {}; self.don_i0 = None; self.n_khoan = 0; self.t_khoan = -9.0; self.khoan_o = None; self.t_minh_nhot = None
        self.hut_khoan = 0; self.o_do, self.tui = [], {}; self._it = {}; self.sat_dich = set(); self.muc_nho = {}; self.rinh = {}; self.luot = 0; self.hoan = False; self.theo_cham = {}; self.nham_cham = None; self.gian = []; self.bit = {}; self.can_thu = None; self.t_dung_san = -9.0; self.o_cum = []; self.cach = 0.15; self.nghi = 0.45; self.qua = 2
        self.lech = self.giu_ranh = self.mau_truoc = None
        self._toc_cu = (0.0, -9.0)
        self.dt_mau = self.dt_tinh = 0.0
        self.do_bom = []
        self._goc_tam = {}

    def dat_do(self, o_do, tui): self.o_do, self.tui = list(o_do), tui
    ctrl = None; mo_bang = False
    def con(self, mon, nhanh=False):
        """số cái còn dùng được; nhanh = phải nằm ở ô 1-8 (bấm gấp trong lúc đánh)"""
        return max(0, self.tui.get(mon, 0)) if mon in (self.o_do[:8] if nhanh else self.o_do) else 0

    def yen_bang(self):
        """đứng yên ~0,35 s để mở bảng V được không: ô đang đứng sạch, không tia nào sắp tới, địch không sát, không dở đòn"""
        m = self.ban.minh; i = o_cua(m.x, m.y); san = self.san
        return not self.mo_bang and not san.khoang[i] and san.sach_diem(m.x, m.y, self.now) and not self.mon.kip and not self.mon.buoc and not self.mon.dl.dang and self.now > self.het_nhay and not any(abs(e["x"] - m.x) + abs(e["y"] - m.y) < 90 for e in self.td.dich) and not self.cua.nhot_o(i)

    def kh_gap(self, now): return bool(self.kh and self.kh["tha"] - now < 1.0)

    def dang_khoan(self, gio): return gio < self.tsp["khoan"]["den_gio"] and self.con("drill") > 0 and self.n_khoan < self.tsp["khoan"]["toi_da"] and self.hut_khoan < 3

    # ---- 1 nhịp ----
    def quyet(self, ban, tam, s, sks, giu):
        self._tren_cu = self.cua.tren_duong; self.cua.tren_duong = False; self._tru_o = {}; self._tru_chon = None      # _tren_cu: nhịp nhẹ (_nhip_tha) dùng lại (vòng 2 nới luật, dno.tren_nhe)
        if not self.danh: return super().quyet(ban, tam, s, sks, giu)
        self.t_dau_nhip = time.perf_counter(); self.nhe, self.hoan = self.hoan, False; self.luot += 1; self.so_tinh = 0; self.bam = []; self.s_tho = s; self.sks = sks; self.cua.ranh_thuoc = False; self.cua.giu = giu
        if self.lech or self.do_bom:
            self._ket_qua_bom(ban, tam, s["t"])
        if any(k.loai == "tran_moi" for k in sks): self.xoa(); sks = [k for k in sks if k.loai != "tran_moi"]
        if self.mon.cho_gui or self.mon.cho_space: self.mon.gio_gui(s["t"])
        if self.kh and ban.xong: self._chot_lech(self.kh, "het_tran")
        self.dt_mau = s["t"] - self.mau_truoc if self.mau_truoc is not None else 0.0
        self.mau_truoc = s["t"]
        self.d = self.d_tron
        if ban.minh is not None:                                             # bị nhốt: Kim hay chờ pet -> lớp chung ../mon/don_no.Kim
            m = ban.minh; nh = bool(ban.trong_tran and m.nhot); pet = any(h and h[0] == m.id and "Pet" in (h[1] or "") for h in s.get("hieu_ung") or ())      # HIỆU ỨNG PET thật trong bộ nhớ (như não boss). Review lô 6: trước đây truyền nhầm "bảng V đang mở" vào đây nên 2 lần thoát bằng Kim của 091251 bị ghi là pet
            if nh and self.kim.tu is None: self._kim0 = self.tui.get("needle", 0)
            e = self.kim.nhip(s["t"], nh, self.tsp["pet"]["ma"], [(n.x2, n.y2) for n in ban.may if n.song and not n.guc and not n.nhot], m.x, m.y, pet, bool(m.guc))
            if e: self._thoat_cho = (s["t"], {**e, "pet_hieu_ung": bool(self.kim.thay_pet or pet)}, self._kim0)
            self._xn_thoat(s["t"])
            self.t_minh_nhot = self.kim.tu
        self._xn_nhay(s["t"])
        if s["t"] < self.het_nhay and self.q_cu is not None and ban.minh is not None and not ban.minh.nhot and not ban.minh.guc and not ban.xong and ban.trong_tran:      # đang bay bằng Lò xo
            self._bo_lech("nhay"); self.cua.ket = None
            self.q_cu = self.q_cu._replace(huong=self.nhay["h"], space=False, viec="nhay", ly_do="đang nhảy"); return self.q_cu
        if self.nhay and s["t"] >= self.het_nhay: self._xong_nhay(ban, s["t"])
        if self.mon.dl.dang:                                                 # đang Đinh lướt: giữ phím theo đúng bài, không qua bộ tìm đường
            q = self._nhip_luot(ban, tam, s, sks, giu)
            if q is not None:
                self._bo_lech("dinh"); self.cua.ket = None
                if q.space: self._ghi_o_bom(ban, q, q.dich)
                self.cho_tha = self.can_thu = None; self.q_cu = q; return q
        if self.mon.nl or self.mon.kl or self.mon.dung:                      # GÓI C: đang ra điểm lệch để ném / kích, hoặc vừa ném / kích xong đang đứng lệch chờ nổ: giữ phím theo bài, không qua bộ tìm đường
            q = self._nhip_mon_lech(ban, tam, s, sks, giu)
            if q is not None:
                self._bo_lech("mon_lech"); self.cua.ket = None; self.cho_tha = self.can_thu = None; self.q_cu = q; return q
            self.nhe = False  # Vừa bỏ tư thế. Tính đủ ngay, không dùng hướng của nhịp nhẹ.
        q = self._nhip_tha(ban, tam, s, sks, giu) if self.nhe and (self.cho_tha or self.can_thu) and self.lech is None and not self._loi_rut and not self._dnc_dc else None      # _dnc_dc: đang bấm căn làn (đường nâng cao), nhịp nhẹ giữ hướng cũ sẽ căn quá một khung
        self.cho_tha = self.can_thu = None                                             # _dat của nhịp đủ bên dưới có thể đặt lại cho nhịp sau
        if q is None:
            self.nhe = False; self.doi_ben = False
            try: q = super().quyet(ban, tam, s, sks, giu)
            except HetLoiNem as e:
                q = self._cuu_nguy(ban.minh.x, ban.minh.y, giu, e.args[0], self.san.v, "het_loi_nem")
            q = self._go_ranh(ban, self._khong_di_bua(ban, q))
            if self.doi_ben and not q.space and not self.bam and q.viec not in ("cuu_nguy", "nhot", "ngoai") and not self._lech_dang(s["t"]):      # đang bị ép mà bên kia quả bóng thoáng hơn hẳn: nhảy đổi bên
                z = self._nhay_thoat(ban.minh.x, ban.minh.y, giu, False)
                if z is not None: q = z
        q = self._giu_sau_ranh(ban, q)
        gm = self.giu_mat
        if s["t"] < gm[0] and q.huong != gm[1] and q.viec not in ("ngoai", "nhot", "cuu_nguy"):      # vừa bấm Phi tiêu: quay mặt sớm thì tiêu bay sai hướng
            if self.cua.duyet_di(ban.minh.x, ban.minh.y, gm[1], self.san, True)[0]: q = q._replace(huong=gm[1], bac="giu_mat_nem")
            elif self._giu_mat_chac(ban, gm, s["t"]): q = q._replace(huong=gm[1], space=False, bac="giu_mat_chac")      # cứu nguy (hết đường thật) thì _cuu_nguy đã xoá giu_mat: không ép giữ
            elif self.tsp["mon"].get("giu_mat_bo", True): self.giu_mat = (-9.0, None)      # SỬA SAU SOI 1 #2 (diễn tập hạt 1012, 22/12): cửa không cho giữ nên đã quay mặt (tiêu đã lệch); nhịp sau KHÔNG ép quay lại (đảo xuống / phải từng nhịp mất dư thoát -> hết đường). false = như cũ
        if self.lech and self.lech["t_bam"] is None and (q.space or self.lech["thay"] != self.now):
            self._bo_lech("dat_thuong" if q.space else "doi_viec")
        if q.space and self.mon.t_kich != self.now: self._ghi_o_bom(ban, q)
        self.cua.nho_ranh(ban.minh, q)
        if self.cua.nl["tha_lech"]: self.dt_tinh = time.perf_counter() - self.t_dau_nhip
        if self.dno and self.dno["tru"]: self._sau_tru(q)
        self.q_cu = q; return q

    _kim0 = 0; _thoat_cho = None
    def _xn_thoat(self, now):
        """XÁC NHẬN RIÊNG lần thoát nhốt (review lô 6): Kim = túi Kim thật sự bị trừ (túi cập nhật trễ tới ~0,2 s sau lúc thoát, đợi tối đa 0,6 s); pet = có hiệu ứng Pet trong bộ nhớ. Kim bị trừ mà lớp chung đoán "pet" thì sửa lại, trả lượt pet"""
        z = self._thoat_cho
        if z is None: return
        t, e, k0 = z; tru = k0 - self.tui.get("needle", 0)
        if tru <= 0 and now - t < 0.6: return
        self._thoat_cho = None
        if tru > 0 and e["nho"] == "pet" and not e["pet_hieu_ung"]: self.kim.pet = max(0, self.kim.pet - 1); e = {**e, "nho": "kim", "pet_da_cuu": self.kim.pet}
        self.sk("pro_thoat", **e, kim_tru=max(tru, 0))

    def _xn_nhay(self, now):
        """XÁC NHẬN RIÊNG Lò xo: túi Lò xo bị trừ = máy chủ đã cho nhảy (từ lúc đó mới bay `bay` giây). 091251 giây 32,63: bấm, 0,44 s sau báo hụt, 1,02 s sau máy chủ mới nhảy -> hình bật về, bấm thêm lần nữa"""
        z = self.nhay
        if z and not z.get("xn") and self.tui.get("spring", 0) < z.get("tui", 0):
            z["xn"] = True; self.het_nhay = max(self.het_nhay, now + self.tsp["lo_xo"]["bay"] + 0.05)

    def _nhip_luot(self, ban, tam, s, sks, giu):
        """1 nhịp của đòn Đinh lướt -> QuyetDinh | None (đòn vừa xong / bỏ: tính như thường). Chưa đặt Đinh mà đường lướt hết sống thì bỏ ngay; đã đặt thì đợi tại chỗ tới khi chính mình sắp nguy"""
        d = self.mon.dl; m = ban.minh; now = s["t"]
        if m is None or m.nhot or m.guc or not ban.trong_tran or ban.luoi is None or ban.xong: d.bo("ngat"); self.sk("pro_luot_xong", kq="ngat", gio=round(ban.mau.gio, 2)); return None
        self.ban, self.tam, self.now = ban, tam, now; tt = self.tt; tt.cap_nhat(s, ban, sks, tam); self.suc = max(m.suc, 1); san = self.san = self.cua.moi_nhip(ban, tam, now); self.giu_h = giu; self._ghi_mang()
        suat = m.bong - sum(not b.mat and b.id in tt.bong_minh for b in ban.bong.values()) - len(self.cua.cho); self._tt = None; self._nhin_dich(); t = self.mon._tt_luot(suat); o = d.o; chot = True; vi = ""
        if tt.ngung_noi and d.t_pin is None and d.dang != "luot_ra": d.bo("du_lieu_cu"); self.sk("pro_luot_xong", kq="xit:du_lieu_cu", vi="du_lieu_cu", gio=round(ban.mau.gio, 2)); return None      # dữ liệu cũ: chưa tốn Đinh thì thôi đòn lướt (review lô 6)
        if d.dang != "luot_ra":
            chot, vi = self.mon.duyet_luot(t, o, d.h)
            if chot and d.t_pin is None: chot = self.mon.canh_luot(o); vi = "" if chot else "dich_di_mat"      # canh máy TRƯỚC khi đặt Đinh; đặt rồi là phải nổ
            if not chot and (d.t_pin is None and (vi != "dich_di_mat" or now - d.t0 > (d.goc["cho_dich"] if d.goc else 0.25)) or any(a < now + 0.45 and b > now for a, b in san.khoang[o_cua(m.x, m.y)])): d.bo(vi)
        dang = d.dang; l = d.nhip(t, chot) if dang else None
        if l is None or l.xong:
            kq = d.kq[-1][1] if d.kq else "?"
            if d.t_pin is None and not (l and l.xong == "an") and self.tsp["mon"].get("luot_khoa_rieng"): self.mon.khoa_dinh = now + 0.6      # bỏ dở mà CHƯA bấm Đinh: chỉ khoá Đinh, món khác dùng được ngay
            else: self.mon.t_danh = now if l and l.xong == "an" else now - self.tsp["mon"]["cach_don"] + 0.6
            self.sk("pro_luot_xong", kq=kq, vi=vi, gio=round(ban.mau.gio, 2), khien=bool(m.khien), px=(round(m.x - tam_px(o)[0], 1), round(m.y - tam_px(o)[1], 1)), sau_no=round(now - d.t_no, 3) if d.t_no else None); return None
        if l.bam and not self.mon._bam(l.bam, now): d.t_pin = None
        if l.space:
            self.mon.ghi(now, "dinh", self.td.danh_gia([o], now + 0.07, 0.07, self.suc), o, now + 0.065, khien=0.0, cho=round(now - d.t0, 3), luot=True, lech=(round(m.x - tam_px(o)[0], 1), round(m.y - tam_px(o)[1], 1)), toc=round(t.v))
            self.t_space = now
            if not self.xem: self.cua.da_bam_space(o, now, self.suc)
        return QuyetDinh(l.h, l.space, "dinh", o, (o,), (o + (1 if d.h == 0 else -1) + 15,), 0, 0.5, False, suat, 0, f"Đinh lướt: {d.dang}", vi)

    def _giu_mat_chac(self, ban, gm, now):
        """GÓI C việc 2 (cú #128 lô 10: cửa ném đã duyệt cả quãng giữ mặt, nhịp sau duyet_di khắt khe hơn bác nên não đảo hướng 4,7 ms sau phím tiêu, tiêu hụt): quãng giữ mặt đã được cửa ném duyệt
        Chỉ ép giữ khi không có bóng mới, đoạn đi an toàn và cuối quãng giữ vẫn còn đường sống. Công tắc mon.giu_mat_chac"""
        if not self.tsp["mon"].get("giu_mat_chac") or len(gm) < 3 or ban.minh is None: return False
        if any(b.id not in gm[2] for b in ban.bong.values() if not b.mat): return False
        return self.cua.giu_nem(ban.minh.x, ban.minh.y, gm[1], gm[0] - now)

    def _nhip_mon_lech(self, ban, tam, s, sks, giu):
        """1 nhịp của đòn món từ tư thế ĐỨNG LỆCH (gói C; phần món: MonDanh.nhip_lech) -> QuyetDinh | None (đòn xong / bỏ: tính như thường). Mọi lệnh ĐI trong đòn vẫn qua cửa duyet_di;
        lệnh ĐỨNG thì MonDanh đã duyệt bằng thước nửa ô (CuaPro.duyet_dung), cửa theo ô không biết tư thế này nên không hỏi lại"""
        mon = self.mon; m = ban.minh; now = s["t"]
        if m is None or m.nhot or m.guc or not m.song or not ban.trong_tran or ban.luoi is None or ban.xong:
            mon.nl = mon.kl = mon.dung = None; self.sk("pro_mon_lech_ngat", gio=round(ban.mau.gio, 2)); return None
        self.ban, self.tam, self.now = ban, tam, now; tt = self.tt; tt.cap_nhat(s, ban, sks, tam); self.suc = max(m.suc, 1); san = self.san = self.cua.moi_nhip(ban, tam, now); self.giu_h = giu; self._ghi_mang()
        suat = m.bong - sum(not b.mat and b.id in tt.bong_minh for b in ban.bong.values()) - len(self.cua.cho); self._tt = None; self._nhin_dich(); i0 = o_cua(m.x, m.y)
        r = mon.nhip_lech(m.x, m.y, giu, i0)
        if r is None: return None
        h, space, viec, chu = r
        if h is not None and not self.cua.duyet_di(m.x, m.y, h, san, True)[0]:      # cửa không cho bước này: bỏ đòn, não tính lại đủ
            if mon.nl: mon._nl_bo("cua_di")
            if mon.kl: mon._kl_bo("cua_di")
            return None
        if space: self.t_space = now; self.cua.kich_space = False            # Space này là lệnh KÍCH Bóng điều khiển: không có bóng mới, không gọi da_bam_space
        self.dang = (viec, i0); self.dt_tinh = time.perf_counter() - self.t_dau_nhip      # chốt máy bận (_nhip_dai) của nhịp sau cần giờ tính của nhịp này
        return QuyetDinh(h, space, viec, i0, (i0,), (i0,), 0, 0.5, False, suat, 0, chu, "mon_lech")

    def _khong_di_bua(self, ban, q):
        """mọi hướng đều bị cửa bác mà đang đứng ô sạch thì nao/viec.py (bản khoá) vẫn trả hướng VỪA BỊ BÁC: 130312 giây 153,5 (bàn cảnh) lắc sát mép tia tới khi chạm. Đứng yên (nhả phím) nếu chỗ này không có tia"""
        if not q.bac.startswith("di:") or q.viec in ("ngoai", "nhot", "cuu_nguy", "nhay") or ban.minh is None: return q
        x, y = ban.minh.x, ban.minh.y; cua = self.cua; san = self.san
        if cua.duyet_di(x, y, q.huong, san, True)[0]: return q
        for h in (3, 2, 0, 1):                                               # lùi về phía giữa ô trước
            e = (x - tam_px(o_cua(x, y))[0]) * VEC[h][0] + (y - tam_px(o_cua(x, y))[1]) * VEC[h][1]
            if e < -2 and cua.duyet_di(x, y, h, san, True)[0]: return q._replace(huong=h, space=False)
        return q if san.cham(x, y, self.now + 0.03)[0] else q._replace(huong=None, space=False)

    cho_tha = None; q_cu = None; giu_mat = (-9.0, None)
    def _nhip_tha(self, ban, tam, s, sks, giu):
        """nhịp NHẸ ngay sau nhịp hoãn: dựng lại lịch nguy, duyệt quả định thả, giữ hướng cũ nếu cửa còn cho -> QuyetDinh | None (không giữ được: tính lại đủ)"""
        q = self.q_cu; tha = self.cho_tha
        if q is None or q.viec in ("ngoai", "nhot", "cuu_nguy") or not ban.trong_tran or ban.minh is None or ban.luoi is None or ban.xong or ban.minh.guc or ban.minh.nhot or not ban.minh.song: return None
        m = ban.minh; x, y = m.x, m.y; i0 = o_cua(x, y)
        if any(n.nhot and not n.guc and (self.dich_tt.get(n.id) or {}).get("nhot") is None for n in ban.may): return None      # địch vừa bị nhốt: cơ hội lao tới chạm, phải tính đủ lại ngay
        if tha and i0 != tha[0] or any(k.loai in ("bong_moi", "thung_vo", "thung_day", "khoang_mat") for k in sks): return None      # thế trận vừa đổi: quyết định cũ không còn đáng tin
        if self.mon.cho_nem and self.mon.cho_nem.get("vung"): return None      # vừa ném Phi tiêu, quả chưa nổ: nhịp nào cũng tính đủ để đi theo lối thoát (không giữ hướng cũ)
        v_cu = getattr(getattr(self, "san", None), "v", None); toc_cu = (self.tt.minh or {}).get("toc")      # tốc của nhịp hoãn (SỬA SAU SOI 2 #6)
        self.ban, self.tam, self.now = ban, tam, s["t"]; tt = self.tt; tt.cap_nhat(s, ban, sks, tam)
        self._ghi_mang()
        if tt.ngung_noi: return None      # Bỏ hướng và lệnh hoãn, tính đủ để chạy ra khỏi tia.
        self.suc = max(m.suc, 1); san = self.san = self.cua.moi_nhip(ban, tam, self.now); h = self._huong_nhe(q)
        if not self.cua.duyet_di(x, y, h, san, len(q.duong) > 1 or q.dich != i0)[0] or q.viec == "cho" and san.khoang[q.dich]: return None
        if self.dno and self.dno.get("quet_chung", True) and not self._mot_quet(x, y, san.v, giu, h): return None      # SỬA SAU SOI 2 #1: phím giữ lại ở nhịp nhẹ cũng là phím cuối gần tia -> quét như nhịp đủ; chạm thì tính đủ
        if tha and self.dno and self.dno.get("tren_nhe"):
            # VÒNG 2 nới luật (lô 22): quả hoãn duyệt ở nhịp nhẹ, cùng ô với nhịp hoãn -> giữ cờ "đang trên đường" của nhịp đó (đầu quyet xoá nó), không thì trên đường cột
            # (|lệch| 17 > hộp 15) cửa bác sat_ranh mãi (lô 22: 0 quả múa / farm bấm ở |lệch ngang| >= 15).
            # SỬA SAU SOI 2 #6: chỉ khi mẫu cách nhịp hoãn <= dnc.nhip_dai (30 ms), tốc không đổi, thân VẪN trong dải đường (dnc.dx_giu); không thì bỏ cờ (cửa xét như cũ)
            a, b = self.dnc["dx_giu"]
            self.cua.tren_duong = bool(self._tren_cu and 0.0 <= self.dt_mau <= self.dnc["nhip_dai"] + 1e-9 and v_cu == san.v
                                       and toc_cu == (tt.minh or {}).get("toc") and a <= abs(x - tam_px(i0)[0]) <= b)
        self.can = tt.mon_can(); self.do_can = {cs((d.c, d.r)) for d in ban.mau.do if d.ma in self.can}; self.da_pha = self._da_pha(); self._thung = {}; self.muc_nho = {}
        suat = m.bong - sum(not b.mat and b.id in tt.bong_minh for b in ban.bong.values()) - len(self.cua.cho); self._nhin_dich(); self.giu_h = giu
        if not tha:
            k, duong = self.can_thu; self.bit[k] = (self.now, self._bit_duoc(san, x, y, duong)); return q._replace(space=False, suat=suat, so_thung=0, bac="thu_loi")
        n, space, vs = self._dat(x, y, h, i0, *tha[1:], suat, 0)
        if space:
            self.t_space = self.now
            if not self.xem: self.cua.da_bam_space(i0, self.now, self.suc)
        return q._replace(space=space, suat=suat, so_thung=n, bac=vs)

    def _bit_duoc(self, san, x, y, duong):
        """máy gần có kịp thả 1 quả vào đích / cửa ra trên `duong` [(ô, giờ tới, giờ rời)] TRƯỚC khi mình qua, làm mình hết đường không? Tìm đường lại theo thời gian thật.
        -> ô bị bịt | None. (T3 giây 102, T7 giây 77 lô 19/12: đang băng qua vùng sắp nổ thì máy thả đúng lối ra)"""
        now = self.now; i0 = o_cua(x, y); con = self.tsp["bit"]["so_thu"]
        for e in sorted(self.td.dich, key=lambda e: abs(e["x"] - x) + abs(e["y"] - y))[:2]:
            if abs(e["x"] - x) + abs(e["y"] - y) > self.tsp["bit"]["gan_px"]: break
            T = O_PX / e["v"]; buoc = buoc_tu(san, [o_cua(e["x"], e["y"])], 6); h = self.tam.may.get(e["id"]); tam = min(h.tam if h else 8, 14); ps = []
            for i, t, _ in reversed(duong):
                if i != i0 and i in buoc and buoc[i] * T + 0.03 <= max(t - now, 0.0): ps.append(i)
            for p in dict.fromkeys(ps[:1] + ps[-1:]):                          # đích + ô gần nhất trên đường mà nó tới trước mình
                if con <= 0: return None
                con -= 1; k = next(k for k, z in enumerate(duong) if z[0] == p); q, tq = (duong[k - 1][0], duong[k - 1][1]) if k else (i0, now)
                tp = max(now + buoc[p] * T + 0.05, tq)                        # lúc XẤU NHẤT: mình vừa tới ô ngay trước đó (nó cố ý đợi hay tình cờ đều như nhau)
                if tp >= duong[k][1]: continue
                px, py = (x, y) if q == i0 else tam_px(q); s2 = self.cua.san_them(san, p, tp, tam); s2.now = tp
                if not s2.tim(px, py, qua=True).sach and not s2.tim(px, py, cho=9.0, qua=True).sach: return p
        return None

    def _nhin_dich(self):
        """dựng phần tính đòn của nhịp này + ô sát địch"""
        db = {i: t + self.tsp["tre_hien"] + self.tsp["no"] for i, t in self.cua.gio_bam.items()}; db.update({i: self.now + 60.0 for i in self.cua.xa}); db.update({i: (e[0] + e[1]) / 2 for i, e in self.cua.dang_no.items()})      # bóng mình hiện trễ: giờ nổ theo giờ BẤM
        self.td.moi_nhip(self.ban, self.tam, self.san, self.now, self._dich(), self.tt.bong_minh, db); self._tinh_lan_can(); self.td.lan_can = self.lan_can
        self.sat_dich = {j for e in self.td.dich for i in (o_cua(e["x"], e["y"]),) for j in (i, *(k for _, k in BEN[i]))}; self.sat_dich2 = self.sat_dich | {k for j in self.sat_dich for _, k in BEN[j]}

    def _ghi_mang(self):
        """ghi lúc dữ liệu chuyển cũ <-> mới và bóng mình hiện trễ (để chấm trận có 'sạch' không, và soi lại quyết định lúc mạng trễ)"""
        tt = self.tt; z = tt.mang_doi
        if z is not None: tt.mang_doi = None; self.sk("pro_mang", cu=z[0], gio=round(self.ban.mau.gio, 2), rtt=round(z[1], 3), tuoi=round(z[2], 3), lech=round(z[3]), tre=round(tt.tre_cu, 3))
        while self.cua.ghi_tre: i, o, tre = self.cua.ghi_tre.pop(0); self.sk("pro_bong_tre", id=i, o=o, tre=tre, gio=round(self.ban.mau.gio, 2))

    da_bong = False
    def _doc_da(self):
        """mình đang đá được bóng không (người +0xa4; Quỷ đỏ / Giày đá)"""
        tho = (self.s_tho.get("tho") or {}).get("nguoi") or (); k = next((k for k, n in enumerate(self.s_tho["nguoi"]) if n["minh"]), -1)
        z = bool(0 <= k < len(tho) and len(tho[k]) > 0xa4 and tho[k][0xa4])
        if z != self.da_bong: self.sk("pro_da_duoc", co=z, gio=round(self.ban.mau.gio, 2))
        self.da_bong = z

    def _da_mo_loi(self, x, y):
        """hết đường mà đá được bóng: đá quả chặn lối đi (nó lăn thẳng tới vật cản), có đường sống sau đó thì trả hướng"""
        san = self.cua.san; i0 = o_cua(x, y); cx, cy = tam_px(i0)
        if not self.da_bong: return None
        for h, j in BEN[i0]:
            if j not in san.bong or abs((y - cy) if h < 2 else (x - cx)) > 10: continue
            k = j
            while (n := dict(BEN[k]).get(h)) is not None and san.luoi[n] == "0" and n not in san.bong: k = n
            if k == j: continue
            s2 = copy.copy(san); s2.bong = (san.bong - {j}) | {k}
            if s2.tim(x, y, qua=True).sach: return h, j, k
        return None

    def _lay_mon(self, now):
        """cua_pro gọi đầu mỗi nhịp, sau khi có trạng thái mình"""
        if self.tt.mang_doi is not None: self._ghi_mang()      # nhịp đủ có thể vào cứu nguy trước _chon
        self._lech_dau_nhip(now)
        self._doc_da(); dinh, xa, ke = self.mon.doc(self.s_tho, now); self.cua.dat_mon(now, dinh, xa, ke)

    t_da = -9.0; t_minh_nhot = None
    def _dich(self):
        """trạng thái từng địch cho TinhDon + đếm số lần nó thoát nhốt"""
        now = self.now; tho = {n["id"]: n for n in self.s_tho["nguoi"]}; ds = []; self.gian = []
        for n in self.ban.may:
            z = self.dich_tt.setdefault(n.id, {"nhot": None, "cuu": 0, "khien": 0, "bt": 0.0, "k": 0}); t = tho.get(n.id) or {}
            if n.nhot and z["nhot"] is None: z["nhot"] = now
            elif not n.nhot and z["nhot"] is not None:
                if not n.guc and n.song:
                    if n.bat_tu or not self._ban_sat(n): z["cuu"] += 1; z["bt"] = now + 0.96      # TỰ thoát (có bất tử): mất 1 kim
                    else: z["ban"] = z.get("ban", 0) + 1      # máy khác chạm cứu: kim của nó còn nguyên, không bất tử -> đánh tiếp được ngay
                z["nhot"] = None
            if n.khien and not z["k"]: z["khien"] += 1; z["kt"] = now + 2.97
            z["k"] = n.khien
            if not n.song or n.guc or n.nhot: continue
            if now < z["bt"] + 0.1: self.gian.append(o_(o_cua(n.x2, n.y2)))       # vừa thoát nhốt, đang bất tử: giãn ra rồi múa tiếp (người dùng 19/12/2026)
            mien = max(z["bt"] if n.bat_tu else 0.0, z.get("kt", 0.0) if n.khien else 0.0, now + 0.3 if n.bat_tu or n.khien else 0.0)
            ds.append({"id": n.id, "x": n.x2, "y": n.y2, "v": max(33.3 * (t.get("toc") or 6), 120.0), "h": HUONG.get(t.get("huong")) if t.get("di") else None, "mien": mien})
        return ds

    def _ban_sat(self, n): return any(o.id != n.id and o.song and not o.guc and not o.nhot and abs(o.x2 - n.x2) <= 34 and abs(o.y2 - n.y2) <= 34 for o in self.ban.may)

    _han = None
    def _han_cuu(self, n):
        """giây sớm nhất máy khác CHẠY tới chạm cứu n (theo đường đi thật, không theo chim bay); 9 = không ai"""
        if self._han is None or self._han[0] != self.now: self._han = (self.now, {})
        r = self._han[1].get(n.id)
        if r is None:
            b = buoc_tu(self.san, [o_cua(n.x2, n.y2)], 9); r = min((max(b[o_cua(o.x2, o.y2)] * O_PX - 20, 0) / 220.0 for o in self.ban.may if o.id != n.id and o.song and not o.guc and not o.nhot and o_cua(o.x2, o.y2) in b), default=9.0); self._han[1][n.id] = r
        return r

    ve = {}; t_ve = -9.0
    def _tinh_ve(self):
        """RÚT VỀ PHÍA CHỐT ĐƯỢC MẠNG (review lô 3: 30 / 156 lần nhốt chết, 111 lần là do mình ở quá xa): ô nào gần máy đã HẾT KIM mà sắp dính bom mình (nổ trong 1,6 s) hoặc đang bị nhốt thì được cộng -> {ô: 0..1}"""
        now = self.now
        if now - self.t_ve < 0.08 or self.nhe: return
        self.t_ve = now; self.ve = {}; c = self.tsp["cham"]; ds = []
        for n in self.ban.may:
            z = self.dich_tt.get(n.id)
            if not z or not n.song or n.guc or z["cuu"] < c["het_kim"]: continue
            i = o_cua(n.x2, n.y2)
            if n.nhot: ds.append((i, 1.0))
            elif any(b[4] and 0.0 < b[3] - now < 1.6 and i in b[2] for b in self.td.bong): ds.append((i, 0.7))
        for i, g in ds[:3]:
            for j, b in buoc_tu(self.san, [i], 9).items(): self.ve[j] = max(self.ve.get(j, 0.0), g * (1.0 - b / 10.0))

    t_muon = -9.0
    def _pha(self):
        """ĐỘ MUỐN FARM 0..1 (người dùng 19/12/2026: ước lượng theo trận, không mốc cứng) = thiếu x còn gì để farm x so với địch x giờ còn lại; trượt mượt rồi pha trộn 2 bộ điểm farm / danh"""
        now = self.now; c = self.tsp["farm"]
        if now - self.t_muon < 0.1: return
        dt = now - self.t_muon; self.t_muon = now; ban = self.ban; g = self.tt.goc or (0, 0, 0); m = ban.minh; can = []
        if (self.tt.minh or {}).get("nguyen") and sum(self.goc_cu): g = tuple(self.goc_cu)      # lời nguyền đổi tốc tạm thời: không phải thiếu Giày
        for k in range(3):
            if self.goc_cu[k] != g[k]: self.goc_cu[k] = g[k]; self.t_goc[k] = now
            tua, dinh = c["tua"][k], c["dinh"][k]; x = min((tua - g[k]) / c["dai"], 1.0) + c["qua_tua"] if g[k] < tua else c["qua_tua"] * max(dinh - g[k], 0) / max(dinh - tua, 1)
            cho, giam = c["lau"]; can.append(min(x, 1.0) * exp(-max(now - self.t_goc[k] - cho, 0.0) / giam))      # thiếu mãi 1 thứ mà không rơi: thôi đi tìm
        b, n, t = can; self.thieu = {ma: w for ma, w in ((1, b), (2, n), (4, n), (3, t), (13, t)) if w > 0.02}
        thieu = 0.5 * max(can) + 0.5 * sum(can) / 3
        if now - self.t_con > 0.5: self.t_con = now; self.so_con = self._con_farm(c)
        con = 1.0 - exp(-self.so_con / c["thung_nua"]); d = min((e for e in ban.may if e.song and not e.guc), key=lambda e: abs(e.x - m.x) + abs(e.y - m.y), default=None); so = 0.0
        if d is not None:
            h = self.tam.may.get(d.id); z = next((q for q in self.s_tho["nguoi"] if q["id"] == d.id), {}); tam = h.tam if h is not None and h.chac else g[1]
            so = max(-1.0, min(1.0, ((z.get("toc") or g[2]) - g[2] + tam - g[1]) / c["so_chia"]))
        day, moc = c["gio"]; gio = day + (1 - day) * min(max(ban.mau.con or 0, 0) / moc, 1.0); tang = c["tang"] if self.tt.tang_con(now) > 1.0 and ban.mau.gio > 20 else 1.0
        dich = max(0.0, min(1.0, thieu * con * (1 + c["so"] * so) * gio * tang)); self.muon = dich if dt > 5 else self.muon + (dich - self.muon) * (1 - exp(-dt / c["tron"])); u = self.muon
        a, z = self.d_pha["farm"], self.d_pha["danh"]; self.d_tron = self.d = {k: a[k] * u + z[k] * (1 - u) if isinstance(a[k], (int, float)) else a[k] for k in a}
        self.pha = "farm" if u > 0.6 else "xen" if u > 0.25 else "danh"      # chỉ để đọc bản ghi, không quyết định gì
        if abs(u - self.muon_ghi[0]) > 0.08 or now - self.muon_ghi[1] > 5: self.muon_ghi = (u, now); self.sk("pro_muon", gio=round(ban.mau.gio, 1), muon=round(u, 2), dich=round(dich, 2), thieu=round(thieu, 2), tung=[round(v, 2) for v in can], con=round(con, 2), so_con=round(self.so_con, 1), so=round(so, 2), h_gio=round(gio, 2), tang=tang, goc=list(g))

    def _con_farm(self, c):
        """thùng kề vùng mình đi được (coi bóng là đi được) + `sau` x thùng phải phá thùng khác mới tới (đầu trận bị vây: kề có 5-10 thùng mà sau lưng còn cả map) + món cần đang nằm sàn"""
        m = self.ban.minh; luoi = self.ban.luoi; i = o_cua(m.x, m.y); thay = {i}; hang = [i]; thung = set()
        while hang:
            for _, j in BEN[hang.pop()]:
                if j in thay: continue
                if luoi[j] == "0": thay.add(j); hang.append(j)
                elif luoi[j] == "2": thung.add(j)
        return len(thung) + c["sau"] * (luoi.count("2") - len(thung)) + c["mon"] * sum(d.ma in self.thieu and cs((d.c, d.r)) in thay for d in self.ban.mau.do)

    # ---- đòn ----
    def _diem_don(self, d):
        """điểm trúng có tính không lặp kiểu 2 lần liền"""
        return d.p * (self.tsp["lap_kieu"] if d.kieu == self.kieu_cu else 1.0)

    def _quet_don(self, kq, suat):
        """rải việc: mỗi nhịp tính vài ô tới được trong tam_nhin giây, nhớ kết quả nho_o giây -> {ô: (điểm, Don, giờ thả)}"""
        ts = self.tsp; now = self.now; het = min(time.perf_counter() + ts["ngan_moi_nhip"], self.t_dau_nhip + ts["tran_nhip"]); td = self.td; gx = [(b[3], b[2]) for b in td.bong]
        self.nho = {i: z for i, z in self.nho.items() if now - z[0] < ts["nho_o"]}
        if self.tt.ngung_noi: self.nho.clear(); self.hang.clear(); return                                       # dữ liệu cũ: không đi tìm chỗ ra đòn nối (review lô 6)
        if suat <= 0 or not td.dich or self.nhe or self.luot % 3 == 0 or self._sat_noi(): return            # nhịp chia 3: 2 nhịp quét đòn, 1 nhịp tính chỗ rình; nhịp vừa hoãn việc đặt bom thì không quét gì
        if not self.hang:
            t_o = {}
            for k, v in kq.moi_nut():
                i = k >> 4
                if v[0] - now < ts["tam_nhin"] and (i not in t_o or v[0] < t_o[i]): t_o[i] = v[0]
            self.hang = deque(sorted(t_o, key=t_o.get)); self.t_o = t_o
        while self.hang and time.perf_counter() < het:
            i = self.hang.popleft(); t = max(self.t_o[i], now)
            if i in self.nho or i in td.o_bong: continue
            goc = next((no for no, p in gx if i in p and no > t + 0.3), None); x = None
            if goc is not None and goc - t < 1.9:
                x = td.don(i, t, self.suc) if goc - t - ts["tre_hien"] <= ts["ke"]["w"][1] else None; t2 = goc - ts["tre_hien"] - self.w_noi()                      # tới sớm thì đợi: thả lúc gốc còn đúng w_dich giây
                if t2 > t + 0.1 and t2 - now < ts["tam_nhin"]:
                    z = td.don(i, t2, self.suc)
                    if z and (x is None or z.p > x.p + 0.1): x, t = z, t2
            elif len([j for _, j in BEN[i] if self.san.di[j]]) <= 2: x = td.don(i, t, self.suc)      # hành lang hẹp: có thể bịt lối
            self.nho[i] = (now, x, t)

    def _tinh_lan_can(self):
        """{ô: mức địch có thể ở đó trong ~4 bước}, tính lại mỗi 0,06 s"""
        if self.now - self.t_lan_can < 0.06: return
        self.t_lan_can = self.now; self.lan_can = {}
        for e in self.td.dich:                                                # gồm chỗ nó đang đứng và chỗ sắp tới
            he = 0.15 if (self.dich_tt.get(e["id"]) or {}).get("khien", 0) >= 3 else 0.12      # đã mất 3 khiên: dính là bị nhốt
            for j, b in buoc_tu(self.san, {o_cua(e["x"], e["y"]), o_cua(*self.td.cho_dich(e, 0.4))}, 4).items(): self.lan_can[j] = self.lan_can.get(j, 0.0) + he / (1 + b)

    t_lan_can = -9.0; t_rinh = -9.0; lan_can = {}

    def _tinh_rinh(self, kq, suat):
        """CHỖ ĐỨNG SẴN: gốc còn truoc[0]..truoc[1] giây. Ô thả i = trong tia gốc, quả ở i phủ tới vùng địch, có lối ra nghiêng (ô ngoài mọi tia trong 2 bước).
        Chỗ đứng = ô sạch cách ô thả <= 2 bước -> {ô: (điểm, giờ muộn nhất phải có mặt)}"""
        c = self.tsp["rinh"]; now = self.now; td = self.td
        if self.luot % 3 or self.nhe or now - self.t_rinh < c["nghi"] or self._sat_noi(): return
        self.t_rinh = now; self.rinh = {}; m = self.ban.minh
        if suat <= 0 or not td.dich or self.d["rinh"] < 0.4: return
        self._tinh_lan_can(); san = self.san; T = O_PX / san.v; thay = set(); gx = []
        for b in td.bong:
            if c["truoc"][0] <= b[3] - now <= c["truoc"][1] and round(b[3], 1) not in thay: thay.add(round(b[3], 1)); gx.append(b)
        for g in gx[:2]:
            cung = set().union(*(b[2] for b in td.bong if abs(b[3] - g[3]) < 0.05)); tha = g[3] - self.tsp["tre_hien"] - self.w_noi(); ds = []
            for i in cung:
                if i in td.o_bong or abs(i % COT - m.x / 40) + abs(i // COT - m.y / 40) > c["xa"]: continue
                phu = self.phu(i)[0]; v = sum(self.lan_can.get(j, 0.0) for j in phu if j not in cung)
                if v > c["min"]: ds.append((v, i, phu))
            ds.sort(key=lambda z: -z[0])
            for v, i, phu in ds[:6]:
                ra = [k for _, j in BEN[i] if san.di[j] and j not in san.bong for _, k in BEN[j] if san.di[k] and k not in san.bong and k not in phu and k not in cung and not san.khoang[k]]
                if not ra: continue
                for k, b in buoc_tu(san, [i], 2).items():
                    if san.khoang[k]: continue
                    x = min(v, 1.2) * (1.0 - 0.2 * b); han = tha - b * T
                    if k not in self.rinh or x > self.rinh[k][0]: self.rinh[k] = (x, han)

    def w_noi(self):
        """báo trước nhắm tới (s từ lúc quả nối hiện tới lúc nổ): ngắn nhất mà mình còn ra kịp ở tốc này, không dưới w_dich"""
        return max(self.tsp["w_dich"], self.tsp["ra_noi"][0] + self.tsp["ra_noi"][1] / self.san.v - self.tsp["tre_hien"] + 0.02)

    def _thoat_noi(self, i, t, no, them=()):
        """thả ở ô i lúc t, cụm nổ lúc `no` (giờ trung vị): chạy theo px (không theo ô trọn như _thoat) có kịp ra khỏi mọi tia không -> (ô ra, False) | None. Cửa duyet_don vẫn kiểm lại lúc bấm"""
        san = self.san; a0, d1 = self.tsp["ra_noi"]; con = no - t - a0; phu = self.phu(i)[0] | them if them else self.phu(i)[0]; thay = {i}; lop = [i]
        for b in range(1, 5):
            if (d1 + (b - 2) * O_PX if b > 1 else d1 - O_PX + 15) / san.v > con: return None
            moi = []
            for a in lop:
                for _, j in BEN[a]:
                    if j in thay or not san.di[j] or j in san.bong: continue
                    thay.add(j); ks = san.khoang[j]
                    if j not in phu and (not ks or ks[0][0] > no + 1.2): return j, False
                    if not ks or ks[0][0] > t + b * O_PX / san.v: moi.append(j)
            if not moi: return None
            lop = moi
        return None

    _p_goc = None
    def _diem_goc(self, i, toi=0.0):
        """GỐC MÚA đáng bao nhiêu = lợi ích dự kiến của cả vòng nối lúc nó sắp nổ (goc.py); ô nằm trong vùng quả nổ trước thì gốc bị kéo nổ sớm, không nối được.
        toi = giây phải đi mới tới ô đó: địch cũng đi tiếp chừng ấy (chia nấc 0,5 s), quả nào nổ trước lúc mình tới thì không kéo được nữa"""
        if self._p_goc is None or self.now - self._p_goc[0] > 0.1 or self._p_goc[1] != self.ban.luoi:
            z = goc.Luoi.lay(self.ban.luoi); self._p_goc = (self.now, self.ban.luoi, z, {})
        _, _, z, P = self._p_goc; k = min(int(toi / 0.5 + 0.5), 2)
        if k not in P: P[k] = z.lan([(o_cua(e["x"], e["y"]), e["h"], e["v"], self._gia_dich(e["id"])) for e in self.td.dich], self.tsp["mua"]["goc_giay"] + 0.5 * k)
        ta = self.now + toi + 0.08; no = ta + self.tsp["no"]
        if no - self.now > self._con_tran() - 0.05: return 0.0             # không kịp nổ trước hết giờ (lô 5 A: 3 gốc cuối 177,34 / 178,16 / 179,32 thả phí)
        return 0.0 if any(i in b[2] and ta < b[3] < no - 0.25 for b in self.td.bong) else z.diem(P[k], i, min(self.suc, 14))      # 47 / 58 gốc nổ sớm ở 13 trận là vì thả vào ô đã nằm sẵn trong vùng quả khác. Lô 6 thử chấm cả gốc nổ cùng cụm có sẵn (review lô 5 lỗi 3): bàn cảnh lô 4+5 không ăn thêm (57 / 58 %), 1 cảnh dính mới -> gỡ

    def _con_tran(self):
        """giây còn lại của trận (trận 180 s, đồng hồ bộ nhớ)"""
        g = getattr(self.ban.mau, "gio", None); return 180.0 - g if g and g > 0 else 999.0

    def _ep_cuoi(self):
        """còn đúng 1 máy sống và trận sắp hết: phải ép nó, đừng đi xa nhặt đồ"""
        c = self.tsp["ep_cuoi"]; return self._con_tran() < c["giay"] and sum(bool(n.song and not n.guc) for n in self.ban.may) == 1

    def _gia_mua(self, i, toi=0.0):
        """điểm múa của ô i: phủ lối quanh địch, lệch giờ / lệch hàng với cụm đang có"""
        r = self.muc_nho.get(i)
        if r is not None: return r
        if self.tsp["mua"]["cham_goc"]: g = self._diem_goc(i, toi); g = self.muc_nho[i] = g * self.tsp["mua"]["goc_he"] if g >= self.tsp["mua"]["goc_min"] else 0.0; return g
        phu = self.phu(i)[0]; c, r = o_(i); kc = min((abs(e["x"] / 40 - c - 0.5) + abs(e["y"] / 40 - r - 0.5) for e in self.td.dich), default=9.0)
        g = sum(self.lan_can.get(j, 0.0) for j in phu) * next((v for k, v in self.tsp["mua"]["cu_ly"] if kc <= k), 0.3)       # quả múa gần (<= 4 ô) mới làm máy dính (Codex, 8 trận 19/12)
        trong = self._trong_cum(); oc = self.o_cum[-2:]
        if trong and len(oc) == 2 and (c == oc[0] % COT == oc[1] % COT or r == oc[0] // COT == oc[1] // COT): g *= 0.5      # 3 quả thẳng hàng: dễ đọc, dễ thành tường
        for b in self.td.bong:
            if trong and b[4] and b[3] - self.t_cum > 2.5: continue           # quả cùng cụm đang rải: thẳng hàng nhau là tốt
            if b[4] and (i in b[2] or b[1] in phu): g *= 0.55            # dính chuỗi với quả mình đang có: cùng giờ nổ, kém khó đoán
        self.muc_nho[i] = g; return g

    def _cho_mua(self, suat):
        c = self.tsp["mua"]; m = self.ban.minh; giu = min(c["giu"], m.bong // 3)
        if self.d["mua"] <= 0 or suat <= giu or self._sat_noi() or self.tt.cu: return False      # dữ liệu cũ: không thả gốc múa (không nối được thì gốc chỉ tự bó đường mình; bàn trễ 060434 giây 71: tự dồn vào góc giữa 2 gốc của mình, máy thả 1 quả là hết đường)
        if self._trong_cum(): return self.now - self.t_space >= self.cach      # nhịp + số quả mỗi cụm lấy ngẫu nhiên: khó đọc
        return self.now - self.t_space >= self.nghi and self.td.cum(c["cach_cum"]) < c["cum"]

    def _trong_cum(self):
        """đang rải dở 1 cụm (hàng 2-3 quả thả liền)"""
        c = self.tsp["mua"]; return self.now - self.t_cum < c["cach_cum"] and 0 < self.n_cum < (1 if self._may_sat() else self.qua)

    def _may_sat(self):
        """có địch trong 2 ô: mỗi lần chỉ rải 1 quả (9 lần hết đường lô 19/12 đa số là rải 2-3 quả lúc máy kề bên)"""
        m = self.ban.minh; return any(abs(e["x"] - m.x) + abs(e["y"] - m.y) <= self.tsp["mua"]["sat_px"] for e in self.td.dich)

    def _o_thoat(self, i, san=None, buoc=4, du=12):
        """số ô KHÔNG dính tia nào đi tới được từ ô i trong `buoc` bước, coi ô sát địch (<= 1) là không qua được (đếm tới `du`)"""
        san = san or self.san; thay = {i}; lop = [i]; n = 0 if san.khoang[i] else 1; gan = self.sat_dich
        for _ in range(buoc):
            moi = []
            for a in lop:
                for _, j in BEN[a]:
                    if j in thay or j in gan or not san.di[j] or j in san.bong: continue
                    thay.add(j); moi.append(j)
                    if not san.khoang[j]:
                        n += 1
                        if n >= du: return n
            lop = moi
            if not lop: break
        return n

    def _it_o(self, i):
        """chống ép góc: số ô thoát quanh i thiếu so với 12"""
        r = self._it.get(i)
        if r is None: r = self._it[i] = 12 - self._o_thoat(i)
        return r

    def _ung_vien(self, kq, suat, giu, sach):
        ds = super()._ung_vien(kq, suat, giu, sach)
        if not self.danh: return ds
        d, goc, now = self.d, self.d["goc"], self.now; nen = {}
        for z in ds:
            if z[1] == "cho": nen[z[2]] = z[0]
        for k, z in enumerate(ds):                                        # món mình đã đầy / món phụ: giá riêng
            if z[1] == "nhat" and self.can.get(z[4]) == 4:
                q = kq.sach[z[2]] - now; gan = len(kq.duong(z[2])) - 1 <= self.ts["gan_o"]; ds[k] = (z[0] + (d["mon_cuom"] - (d["mon_gan"] if gan else d["mon_xa"])) / (q + goc) - (0 if q < 1.2 else d["co_viec"]), *z[1:])
        for k, z in enumerate(ds):
            if z[1] == "nhat" and z[4] in self.thieu: ds[k] = (z[0] + d["mon_thieu"] * self.thieu[z[4]] / (kq.sach[z[2]] - now + goc), *z[1:])
        self._mon_sap_no(kq, ds)
        if self._ep_cuoi():                                                  # lô 5 A 163,78: còn 1 máy, 17 s cuối mà chạy 1 s đi nhặt Nước, gần 2 s không thả
            c = self.tsp["ep_cuoi"]
            for k, z in enumerate(ds):
                if z[1] == "nhat" and z[2] in kq.sach: ds[k] = (z[0] * c["nhat_he"] - c["nhat_giay"] * max(kq.sach[z[2]] - now, 0.0), *z[1:])
        if self.khoan_o is not None and self.khoan_o[0] in kq.sach: ds.append((nen.get(self.khoan_o[0], 0.0) + 30.0, "khoan", self.khoan_o[0], f"khoan {o_(self.khoan_o[1])}", None))
        self._uv_cham(kq, nen, ds); self._tinh_ve()
        if self.ve:
            for k, z in enumerate(ds):                                    # chờ / múa / nhặt thì chọn chỗ từ đó chạm được máy hết kim
                if z[1] in ("cho", "nhat") and z[2] in self.ve: ds[k] = (z[0] + d["ve_chot"] * self.ve[z[2]], *z[1:])
        self._quet_don(kq, suat); self._tinh_rinh(kq, suat); self._ke_hoach(kq, suat)
        if self.rinh:
            for k, z in enumerate(ds):                                    # đứng sẵn gần gốc sắp nổ: chỗ SẠCH, tới kịp trước giờ thả
                if z[1] == "cho":
                    r = self.rinh.get(z[2])
                    if r is not None and kq.sach[z[2]] <= r[1]: ds[k] = (z[0] + d["rinh"] * r[0], "cho", z[2], "rình gốc sắp nổ", None)
        cv, co = self.dich
        for i, (_, x, t) in self.nho.items():
            if x is None: continue
            p = self._diem_don(x)
            if p < self.tsp["ke"]["p_tha"] * (0.75 if t - now > 0.1 else 1.0): continue      # còn chạy tới: điểm đã bị trừ vì đoán xa, nới một chút
            q = max(t - now, 0.0); han = MAI if x.w > 2.0 else x.no
            ds.append((nen.get(i, q * d["giay_di"]) + d["co_viec"] + d["don"] * p / (q + goc) + (d["giu_dich"] if cv == "don" and co == i else 0.0), "don", i, f"{x.kieu} p {x.p:.2f} báo trước {x.w:.2f} s", (0, t, han, t)))
        self.muc_nho = {}
        if self._cho_mua(suat) and not (self.nhe and cv != "mua"):
            moi = self.tsp["mua"]["cham_goc"]; qg = self.tsp["mua"]["goc_q"]; ug = []
            if not moi: self._tinh_lan_can()
            for i, t in kq.sach.items():
                if t - now > 1.2 or i in self.san.bong: continue
                g = self._gia_mua(i, max(t - now, 0.0))
                if g >= self.tsp["mua"]["min"]: ug.append((g, i, t))
            ug.sort(reverse=True)
            for g, i, t in ug[:8 if moi else 14]:                                        # GỐC MỚI: chỉ ô nào có vòng nối khả thi, lệch giờ với các gốc đang có
                g = self._gia_goc(i, t, g, suat)
                if g > 0.05: q = t - now; ds.append((nen.get(i, 0.0) + d["co_viec"] * min(d["mua"], 1.0) + d["mua"] * (min(g, 2.0) * (qg + goc) / goc / (q + qg + goc) if moi else min(g, 1.5) / (q + goc)) + (d["giu_dich"] if cv == "mua" and co == i else 0.0), "mua", i, f"thả gốc {g:.2f}", (0, t, MAI, t)))
        if self.ve:
            for k, z in enumerate(ds):                                        # múa cũng được cộng điểm đứng phía chốt được mạng (trước đây cộng TRƯỚC khi có ứng viên múa nên múa không bao giờ hưởng)
                if z[1] == "mua" and z[2] in self.ve: ds[k] = (z[0] + d["ve_chot"] * self.ve[z[2]], *z[1:])
        self._uv_noi(kq, nen, ds); self.mon.ung_vien(kq, nen, ds); return ds

    def _mon_sap_no(self, kq, ds):
        """món cần nằm trong vùng SẼ nổ mà kịp chạy qua nhặt rồi ra (bộ sinh đích gốc chỉ xét ô sạch; T7, T8 bỏ lỡ Giày vì vậy)"""
        d, now = self.d, self.now; mon = {cs((x.c, x.r)): x.ma for x in self.ban.mau.do if x.dem_bay <= 0 and self.can.get(x.ma) in (2, 3) and self.san.khoang[cs((x.c, x.r))] and kq.sach.get(cs((x.c, x.r)), MAI) - now > 0.9}      # gồm ô chỉ sạch SAU khi tia tan
        if not mon or self.tt.cu: return                                     # dữ liệu cũ: không chạy vào vùng sắp nổ nhặt món
        for k, v in kq.moi_nut():
            i = k >> 4; ma = mon.get(i)
            if ma is None: continue
            ks = self.san.khoang[i]; g = k & 15; t = v[0]
            if g >= len(ks): continue
            han = ks[g][0]
            if t - now > 1.6 or i in self.san.cam_qua or not self._ra_kip(i, t, han): continue
            ds.append((d["co_viec"] + (d["mon_1"] if self.can[ma] == 2 else d["mon_gan"]) / (t - now + d["goc"]) + d["mon_thieu"] * self.thieu.get(ma, 0.0) / (t - now + d["goc"]) + d["qua_vung_no"] + (d["giu_dich"] if self.dich == ("nhat", i) else 0.0), "nhat", i, f"món {ma} trong vùng sắp nổ", ("khe", ma))); mon.pop(i)

    def _ra_kip(self, i, t, han):
        """tới ô i lúc t rồi chạy tiếp ra 1 ô sạch trước khi i nổ (han), mọi ô đi qua chưa nổ"""
        san = self.san; T = O_PX / san.v; du = self.tsp["du_mon"]; lop = [i]; thay = {i}; b = 0
        while lop and b < 6:
            b += 1; tj = t + b * T; moi = []
            if b == 1 and t + 0.6 * T + du > han: return False
            for a in lop:
                for _, j in BEN[a]:
                    if j in thay or not san.di[j] or j in san.bong: continue
                    ks = san.khoang[j]; g = san.so_khe(j, tj) if ks else 0
                    if g is None or g < len(ks) and (j in san.cam_qua or ks[g][0] < tj + 0.6 * T + du): continue
                    if g == len(ks): return True
                    thay.add(j); moi.append(j)
            lop = moi
        return False

    def _uv_cham(self, kq, nen, ds):
        """chạm địch đang bị nhốt. Đấu NGƯỜI: chỉ khi nó hết đồ cứu (nhốt quá hong_cuu giây). Đấu MÁY: thử cả lúc VỪA bị nhốt nếu rất gần, đi thẳng tới 1 điểm chạm ngoài tia"""
        c = self.tsp["cham"]; self.nham_cham = None; m = self.ban.minh; san = self.san; now = self.now; tre = self.ts["tre_server"]; tot = None; lao = None
        def tot_hon(p, t): return tot is None or p - 0.12 * t > tot[0] - 0.12 * tot[5]
        for n in self.ban.may:
            z = self.dich_tt.get(n.id); self._ghi_cham(n, z)
            if not n.nhot or n.guc or not n.song or not z or z["nhot"] is None: continue
            da = now - z["nhot"]; i = o_cua(n.x2, n.y2)
            het = self.la_may(n) and z["cuu"] >= c["het_kim"]                    # máy chỉ tự thoát nhanh đúng 3 lần đầu (đo 293 lần nhốt, 19/12): từ lần thứ 4 lao tới NGAY, khỏi đợi đủ 1 s
            if da >= c["hong_cuu"] or het:
                t = kq.sach.get(i); tin = 1.0 if da >= c["hong_cuu"] else c["tin_het_kim"]
                if (t is None or t - now > 0.8) and self.cua.khien_con() <= 0 and da >= c["lao_sau"]:      # ghi lại, xét HẾT mọi máy rồi mới tiêu khiên cho 1 máy đáng nhất; hết đồ cứu mà tia chắn đường: bật khiên băng qua
                    b = buoc_tu(san, [kq.i0], 30).get(i); q = None if b is None else tin * self._ban_cuu(n, b * O_PX / san.v + 0.25)
                    if q is not None and (lao is None or q > lao[0]): lao = (q, n, i, t)
                if t is not None and t - now <= c["toi_da"] and tot_hon(tin * self._ban_cuu(n, t - now), t - now): p = tin * self._ban_cuu(n, t - now); tot = (p, i, n.x2, n.y2, n, t - now)
            elif self.la_may(n) and c["som"] and abs(n.x2 - m.x) + abs(n.y2 - m.y) <= c["gan_px"]:
                for px, py in self._diem_cham(n, m):
                    ok, t, _ = san.doan([(m.x, m.y), (px, m.y), (px, py)] if abs(py - m.y) < abs(px - m.x) else [(m.x, m.y), (m.x, py), (px, py)], now)
                    if not ok: continue
                    p = self._con_nhot(da + t - now + tre); j = o_cua(px, py)
                    if p < c["p_min"] or tot and p <= tot[0] or j not in kq.sach and j != kq.i0: continue
                    cu = san.now; san.now = t                                  # tới nơi rồi vẫn phải còn đường sống
                    try: con = bool(san.tim(px, py).sach)
                    finally: san.now = cu
                    if con: tot = (p, j, px, py, n, t - now)
                    break
        if lao is not None and lao[0] >= 0.5 and (tot is None or lao[0] > tot[0] + 0.1): self.mon.lao(lao[1], lao[2], kq.i0, lao[3])
        if tot is None: return
        p, i, px, py, n, t = tot; self.nham_cham = (i, px, py)
        if i not in kq.sach: kq.lay_dich(i)
        self.theo_cham[n.id]["nham"] = True; ds.append((nen.get(i, 0.0) + c["diem"] * p, "cham", i, f"{n.ten} đang nhốt, tới sau {t:.2f} s, còn nhốt {p:.0%}", n.id))

    def _ban_cuu(self, n, t):
        """máy khác tới chạm cứu trước mình không (35 / 166 lần nhốt thoát kiểu này): hệ số theo mình tới sớm hay muộn hơn nó. Đo 178 lần nhốt máy hết kim, 41 trận: mình tới trước 69 % chết, chậm hơn <= 0,3 s 25 %, chậm hơn nữa 15 %"""
        h = self._han_cuu(n); return 1.0 if t <= h else 0.4 if t <= h + 0.3 else 0.2

    def la_may(self, n):
        """máy có mã nhân vật N.. (JSON phòng ghi bot = true, khớp 4 / 4 máy); người thật C.."""
        d = self.tt.nguoi.get(n.id) or {}; return (d.get("ma") or "").startswith("N") if self.tsp["doi_thu"] == "tu_nhan" else self.tsp["doi_thu"] == "may"

    def _diem_cham(self, n, m):
        """điểm đứng chạm được vào địch (lệch <= cham_px), gần mình trước; phải là chỗ đi được, không chui qua góc khối"""
        c = self.tsp["cham"]; a, b = c["cham_px"]; ra = []
        for dx in (-a, -a / 2, 0, a / 2, a):
            for dy in (-b, 0, b):
                px, py = n.x2 + dx, n.y2 + dy
                if not (20 <= px <= COT * 40 - 20 and 20 <= py <= 13 * 40 - 20): continue
                k = o_cua(px, py); g = o_cua(px, m.y) if abs(py - m.y) < abs(px - m.x) else o_cua(m.x, py)
                if self.san.di[k] and self.san.di[g] and k not in self.san.bong and (g not in self.san.bong or g == o_cua(m.x, m.y)): ra.append((abs(px - m.x) + abs(py - m.y), px, py))
        ra.sort(); return [z[1:] for z in ra[:6]]

    def _con_nhot(self, t):
        """xác suất địch vẫn còn nhốt sau t giây (đo 104 lần máy thoát, 8 trận 19/12)"""
        ds = self.tsp["cham"]["con_nhot"]; k = bisect([z[0] for z in ds], t)
        if k == 0: return ds[0][1]
        if k == len(ds): return ds[-1][1]
        (a, p), (b, q) = ds[k - 1], ds[k]; return p + (q - p) * (t - a) / (b - a)

    def _ghi_cham(self, n, z):
        """ghi mọi lần địch bị nhốt mà mình tới gần: gần nhất mấy px, sau bao lâu, nó chết hay thoát, đã dùng mấy khiên / mấy lần được cứu"""
        w = self.theo_cham.get(n.id); m = self.ban.minh
        if n.nhot and not n.guc and n.song and z is not None and z["nhot"] is not None:
            q = (abs(n.x2 - m.x), abs(n.y2 - m.y))
            if w is None: w = self.theo_cham[n.id] = {"t": z["nhot"], "dau": round(sum(q)), "gan": (999, 999), "luc": 0.0, "nham": False}
            if max(q) < max(w["gan"]): w["gan"] = q; w["luc"] = self.now - z["nhot"]
        elif w is not None:
            if w["nham"] or max(w["gan"]) < 60: self.sk("pro_cham", ai=n.ten, chet=bool(n.guc or not n.song), nhot_s=round(self.now - w["t"], 2), dau_px=w["dau"], gan_px=[round(v) for v in w["gan"]], luc=round(w["luc"], 2), nham=w["nham"], da_cuu=z["cuu"] if z else None, da_khien=z["khien"] if z else None)
            del self.theo_cham[n.id]

    def _chon(self, kq, suat, giu, sach):
        if not self.danh: return super()._chon(kq, suat, giu, sach)
        if self._tru_o and self._cat_tru(kq): return self._noi_tiep(kq, suat) or self._chi_tru(kq)     # chỗ trú nửa ô (dno.tru): rút khỏi kq trước khi chọn việc (không nâng dư cho nối / múa / đòn); ngoài nó không còn lối nào thì trú
        self.so_bit = 0; cho_hien = {c[0] for c in self.cua.cho}; self._bit_nho = {}; nut = None; self.giu_h = giu; self._it = {}; self._pha(); self._nhin_dich(); self._giu_khoa(); self._ghi_mang(); cu_qua = self.tsp["cu"]["qua"] if self.tt.cu else 0.0
        vn, ra_n = self.mon.vung_nem()
        thoat_nem = vn and self.mon.trong_vung(self.ban.minh.x, self.ban.minh.y, vn)
        if thoat_nem:
            # Không mở việc đánh hay gọi lay_dich (có thể ghi ô chưa sạch vào kq.sach).
            if self.tt.ngung_noi: self._ke_hoach(kq, suat)
            ds = super()._ung_vien(kq, suat, giu, sach)
        else:
            self._khoan(kq, sach); ds = self._ung_vien(kq, suat, giu, sach)
        if self.tt.cu and not sach:                                          # DỮ LIỆU CŨ mà đang đứng trong vùng sẽ nổ: việc duy nhất là RA KHỎI TIA, ô sạch tới sớm nhất trước (review lô 6)
            ra = self.tsp["cu"]["ra_giay"]; ds = [(z[0] - ra * (kq.sach[z[2]] - self.now), *z[1:]) for z in ds if z[1] == "cho" and z[2] in kq.sach] or ds
        if vn:                                                               # VỪA NÉM PHI TIÊU, quả bị ném chưa nổ (soi lô 8, 161448 giây 77,53: ném xong còn chọn NỐI ngay ô 71 trong vùng quả đó, đứng lắc tại chỗ tới lúc bí): ĐI THEO lối đã duyệt
            g, th = self.tsp["mon"]["nem_ra"]; ngoai = [z for z in ds if z[2] not in vn]
            if thoat_nem:
                ds = [(z[0] + (th if z[2] == ra_n else 0.0) - g * (kq.sach[z[2]] - self.now), *z[1:])
                      for z in ngoai if z[1] == "cho" and z[2] in kq.sach and kq.du(z[2]) >= self.tsp["mon"]["du_nem"]]
                if not ds: raise HetLoiNem(suat)
            else: ds = ngoai or ds
        ds.sort(key=lambda z: -z[0]); tot = None; d = self.d; phat = d["nhot"]; co_farm = False; self.ung = ds[:6]; han_chon = self.t_dau_nhip + self.tsp["tran_chon"]; gan = [o_(o_cua(e["x"], e["y"])) for e in self.td.dich]
        yen = self._bang_xet(kq)
        for n, (x, viec, i, chu, dl) in enumerate(ds):
            if yen and viec in ("don", "mua", "farm", "nhat", "noi") and not (viec == "noi" and self.kh and self.kh.get("k", 0)) and self._bang_mong(kq, i, viec): continue
            if viec in ("farm", "don", "mua", "noi") and i in cho_hien: continue      # vừa Space ở ô này, bóng chưa hiện (~0,08 s): ô đã có bom, ĐI NGAY. Trước đây còn đứng lại ~0,09 s định "ra đòn" ở chính ô đó, mất 1 / 3 giờ thoát (diễn tập hạt 295)
            if tot and (x <= tot[0] or n > 40 or time.perf_counter() > han_chon): break      # danh sách xếp theo điểm trên: đã có nước tốt mà nhịp quá dài thì thôi xét tiếp
            if i not in kq.sach or viec in ("don", "noi", "nem") or viec == "nhat" and isinstance(dl, tuple):      # ô nhớ từ nhịp trước (đòn lẻ nhớ 0,1 s) có thể vừa hết đường tới: lay_dich sẽ văng lỗi, bot chết giữa trận
                if nut is None: nut = {k >> 4 for k, _ in kq.moi_nut()}
                if i not in nut: continue
            if viec in ("farm", "don", "mua", "noi", "nem"):
                cu = self.ts["du_dat"]; self.ts["du_dat"] = self.tsp["du_don"] if viec in ("don", "noi", "nem") else cu      # cùng mức dư với cửa duyet_don (cửa vẫn kiểm lại lúc thả)
                try: tr = (self.kh["ra"][-1], False) if viec == "noi" and self.kh else self._thoat_noi(i, dl[3], dl[2]) if viec in ("don", "noi") and dl[2] < MAI else self._thoat(i, dl[3], dl[2])
                finally: self.ts["du_dat"] = cu
                if tr is None: continue
                co_farm = True; x += phat * tr[1] * (0.4 if viec in ("don", "noi", "nem") else 1.0); chu += f", trú {o_(tr[0])}"
            elif viec not in ("cham", "khoan", "ra_kip", "dinh") and self.cua.nhot_o(i): x += phat
            if i in kq.sach: x += d["nhot_duong"] * sum(self.cua.nhot_o(p[0]) for p in kq.duong(i)[:-1][:5] if p[0] != kq.i0)
            if i in kq.sach and i in kq.o_qua and viec != "cham" and any(p[0] in self.sat_dich2 for p in kq.duong(i)): x += d["qua_sat_dich"]      # băng qua ô sắp nổ ngay trước mặt địch: nó thả 1 quả là bịt lối
            if cu_qua and sach and i in kq.sach and i in kq.o_qua: x += cu_qua      # dữ liệu cũ + đang đứng chỗ sạch: đừng băng qua vùng sắp nổ (ưu tiên ở ngoài tia)
            if viec in ("cho", "mua", "nhat", "farm"):
                c, r = o_(i)
                if any(abs(a - c) + abs(b - r) <= 6 for a, b in gan): x += d["it_o"] * self._it_o(i)
            if i in kq.sach and self.bit:
                z = self.bit.get((kq.i0, i))
                if z and z[1] is not None and self.now - z[0] < 0.3: x += d["bit_loi"]
            if i in kq.sach and gan and viec not in ("khoan", "ra_kip", "dinh") and self.so_bit < 3 and (tot is None or x > tot[0]):
                du_ = kq.duong(i)
                if any(self.san.khoang[p[0]] for p in du_):
                    self.so_bit += 1
                    if self._bit_duong(kq, du_, self.kh["ra"][:1] if viec == "noi" and self.kh else ()): x += self.tsp["bit"]["dung"]; chu += ", máy đứng chặn lối"
            if viec not in ("cham", "noi", "khoan", "ra_kip", "dinh") and i in kq.sach and gan:      # dư mỏng cạnh máy: máy thả 1 quả vào lối ra là hết đường (lô 15:04: 4 / 6 lần hết đường kiểu này)
                u = kq.du(i)
                if u < self.tsp["mong"]["du"]:
                    c, r = o_(kq.i0)
                    if any(abs(a - c) + abs(b - r) <= 4 for a, b in gan): x += self.tsp["mong"]["tru"] * (1 - max(u, 0.0) / self.tsp["mong"]["du"])
            if self.gian and viec not in ("cham", "khoan", "ra_kip", "dinh"):
                c, r = o_(i); x += d["gian_ra"] * max(max(0, 4 - abs(a - c) - abs(b - r)) for a, b in self.gian)
            if tot is None or x > tot[0]: tot = (x, viec, i, chu, dl)
        if not co_farm and self.o_farm is None and (tot is None or tot[1] == "cho") and not vn:      # vn: đang đi theo lối thoát sau khi ném Phi tiêu, không đổi sang đẩy thùng
            z = self._tim_day(kq)
            if z: tot = (0.0, "day", z[0], f"đẩy thùng {o_(z[2])} mở lối", z)
        if tot and (tot[2] not in kq.sach or tot[1] == "nhat" and isinstance(tot[4], tuple) or tot[1] in ("don", "noi", "nem") and kq.sach[tot[2]] > tot[4][1] + 0.01):
            kq.lay_dich(tot[2])                                              # tới TRƯỚC khi nổ; kq.sach của ô này có thể là đường "trú chỗ khác, nổ xong mới quay lại" (lô 10:49: nối chỉ 5 và 1 quả vì lỗi này)
        tot = self._thu_loi(tot, kq, sach)
        if thoat_nem: tot = self._xac_nhan_ra(tot, kq, vn, suat)
        tot = self._rut_chac(tot, kq)
        if thoat_nem:
            tot = self._xac_nhan_ra(tot, kq, vn, suat)      # _rut_chac có thể thay cả cây đường
            self.dang = (tot[1], tot[2])
            return tot      # không nhảy đổi bên sau khi chốt lối ra
        if self._tru_o: tot = self._chon_tru(tot, kq)                       # chỉ khi việc chọn được là NÉ ("cho"): chỗ trú tới sớm hơn rõ / đang trú ở đó
        if tot and tot[1] == "cho" and tot[3] == "rình gốc sắp nổ": self.t_dung_san = self.now
        self.dang = (tot[1], tot[2]) if tot else (None, -1)
        self.doi_ben = bool(tot and tot[1] in ("cho", "mua") and self.san.bong and self._o_thoat(kq.i0) <= self.tsp["lo_xo"]["ep"] and any(abs(e["x"] - self.ban.minh.x) + abs(e["y"] - self.ban.minh.y) < 200 for e in self.td.dich)); return tot

    def _bang_xet(self, kq):
        """vong.bang_chac: chỗ đang đứng còn yên (không đợt tia nào trong yen_bang giây) mà có máy gần -> True: việc nào phải BĂNG QUA ô sắp nổ với dư mỏng thì không nhận (_bang_mong).
        232433 giây 94,69: đứng H12C7 còn yên 1,2 s, nhận đòn lẻ ở H10C4 băng qua H11C7 với dư 0,04 s; máy thả một quả ở lối ra là hết đường rồi dính. Điểm trừ `mong` cũ chỉ xét đích là ô sạch nên đòn lẻ / nối lọt"""
        if not self._g2("bang_chac") or not self.td.dich: return False
        c = self.tsp["vong"]; ks = self.san.khoang[kq.i0]; m = self.ban.minh
        return (not ks or ks[0][0] - self.now > c["yen_bang"]) and any(abs(e["x"] - m.x) + abs(e["y"] - m.y) <= self.tsp["bit"]["gan_px"] for e in self.td.dich)

    def _bang_mong(self, kq, i, viec):
        """đường SẼ ĐI tới ô i dư ít hơn du_bang giây. Đòn lẻ / nối luôn lấy đường tới SỚM nhất (lay_dich ở cuối _chon), không phải đường trú chỗ khác đợi nổ xong mới quay lại (dư đẹp nhưng không đi)"""
        if i in kq.sach and viec not in ("don", "noi"): return kq.du(i) < self.tsp["vong"]["du_bang"]
        z = min(((v[0], v[3]) for k, v in kq.moi_nut() if k >> 4 == i), default=None)
        return z is not None and z[1] < self.tsp["vong"]["du_bang"]

    def _xac_nhan_ra(self, tot, kq, vung, suat):
        if tot and tot[1] == "cho" and tot[2] not in vung and tot[2] in kq.sach and kq.du(tot[2]) >= self.tsp["mon"]["du_nem"]: return tot
        j = self.mon.loi_nem(kq, vung)
        if j is None: raise HetLoiNem(suat)
        return (0.0, "cho", j, "ra khỏi vùng Phi tiêu", None)

    doi_ben = False; _rut = (-9.0, None); _chac = (None, -9.0); _rut_buoc = None; _loi_chen = None
    def _rui(self, duong, i0):
        """số ô trên đường (tới ô sạch đầu tiên) mà máy gần kịp tới chen trước hoặc cùng lúc mình"""
        n = 0; m = self.ban.minh; may = [(e["x"], e["y"], e["v"]) for e in self.td.dich if abs(e["x"] - m.x) + abs(e["y"] - m.y) <= 260]
        for i, t, _ in duong:
            if i == i0: continue
            cx, cy = tam_px(i); n += any((abs(a - cx) + abs(b - cy) - 20) / v <= t - self.now + 0.03 for a, b, v in may)
            if not self.san.khoang[i]: break
        return n

    def _rut_chac(self, tot, kq):
        """ĐANG Ở TRONG VÙNG SẮP NỔ mà có máy gần: đường định đi còn sống không nếu máy thả bom ngay (ô nó đứng + ô nó sắp tới)? Không thì đi theo đường rút tìm được trong chính tình huống xấu đó.
        232748 giây 115,1: rút được cả 2 bên mà chọn bên đi qua ô máy đang tới -> bị bịt, hết đường"""
        san = self.san; i0 = kq.i0; ks = san.khoang[i0]; m = self.ban.minh
        # Nhớ các ô tới chỗ trú đầu tiên, không dùng lại cây đường nhịp cũ.
        loi, self._loi_rut = self._loi_rut, ()
        chen, self._loi_chen = self._loi_chen, None
        if loi and tot and i0 in loi and not san.sach_diem(m.x, m.y, self.now):
            loi = loi[loi.index(i0):]
            j = loi[-1]
            du_doi = max(self.dt_mau, self.cua.nl["nhip_max"]) + self.ts["tre_server"] + self.cua.tre_dung
            if j in kq.sach and kq.du(j) >= 0 and san.o_sach(j, kq.sach[j]):
                duong = tuple(p[0] for p in kq.duong(j) if p[0] != i0)
                if duong == loi[1:]:
                    # Đi tiếp cùng lối không phải đảo hướng. Đừng quên lối
                    # chỉ vì nhịp này chọn lại nó với dư lớn.
                    if tot[2] not in kq.sach or kq.du(tot[2]) < du_doi or (chen == j and kq.du(j) >= du_doi):
                        # Cả lối giữ vì dư thấp và lối sau quả chen đều phải thử máy thả ngay.
                        self._loi_rut = loi; self._loi_chen = chen; tot = (tot[0], "cho", j, "rút đường chắc", None)
                    elif tuple(p[0] for p in kq.duong(tot[2]) if p[0] != i0)[:len(duong)] == duong:
                        self._loi_rut = loi; self._loi_chen = chen
        if not tot or tot[1] in ("cham", "dinh", "ra_kip", "nhay", "khoan") or not ks or not 0 < ks[0][0] - self.now < 1.3 or self.cua.khien_con() > ks[0][0] - self.now + 0.9: return tot
        if tot[1] == "noi" and self.kh and self.kh["o"] == i0: return tot      # đang canh bấm trong ô nối: _dat_vong tự duyệt
        kb = self._may_tai_cho(m.x, m.y)
        if not kb: return tot
        khoa =(i0, tot[2], tuple(tuple(z) for z in kb), len(san.bong))
        if self._chac[0] == khoa and self.now - self._chac[1] < 0.04: return tot      # vừa xét: đường này chắc, bàn chưa đổi
        s = san; chan = set()
        for o, t in {z for k in kb for z in k}:
            if o != i0 and o not in s.bong and s.di[o]: s = self.cua.san_them(s, o, self.now + 0.05, min(t, 14)); chan.add(o)
        if s is san: return tot
        kx = s.tim(m.x, m.y)
        if not kx.sach: kx = s.tim(m.x, m.y, cho=9.0, qua=True)
        if not kx.sach: return tot                                             # kiểu gì cũng chết nếu nó thả: giữ ý cũ
        rui = lambda d: self._rui(d, i0)
        giu = tot[2] in kx.sach and not any(p[0] in chan for p in kq.duong(tot[2])); r0 = rui(kq.duong(tot[2])) if tot[2] in kq.sach else 9
        if giu and r0 == 0: self._chac = (khoa, self.now); return tot
        r, _, j = min((rui(kx.duong(j)), kx.sach[j], j) for j in sorted(kx.sach, key=kx.sach.get)[:14])
        b0 = self._rut_buoc if self.now - self._rut[0] < 0.3 else None; dau = lambda j: next((p[0] for p in kx.duong(j) if p[0] != i0), j)
        if b0 is not None and dau(j) != b0:                                  # giữ HƯỚNG rút nhịp trước nếu không kém hơn: lô 6 kiểm thấy rút đổi qua lại trái / phải 3 lần trong 0,15 s
            z = min(((rui(kx.duong(q)), kx.sach[q], q) for q in sorted(kx.sach, key=kx.sach.get)[:14] if dau(q) == b0), default=None)
            if z and z[0] <= r: j = z[2]
        if giu and r >= r0: return tot
        self._rut_buoc = dau(j)                                              # chỉ ghi hướng rút SAU khi thật sự nhận đường rút (soi lô 8: trước đây ghi cả lúc không nhận, nhịp rút sau "giữ" một hướng chưa từng đi)
        loi = [i0]
        for p, den, _ in kx.duong(j):
            if p != i0: loi.append(p)
            if s.o_sach(p, den): break
        self._loi_rut = tuple(loi); self._loi_chen = None if chen is None else loi[-1]      # đang giữ lối sau quả chen mà máy gần buộc đổi lối: lối mới cũng được giữ như vậy
        cu = [p[0] for p in kq.duong(tot[2])] if tot[2] in kq.sach else [tot[2]]
        kq.nut, kq.sach, kq.khoa_sach, kq.qua, kq.o_qua = kx.nut, kx.sach, kx.khoa_sach, kx.qua, kx.o_qua      # từ đây nhịp này đi theo đường của tình huống xấu
        kh = self.kh; huy = self._khoa_that(cu) if kh else None
        if self.now - self._rut[0] > 0.5 or huy: self.sk("pro_rut_chac", gio=round(self.ban.mau.gio, 2), tu=i0, toi=j, bo=(tot[1], tot[2]), cu=cu[:6], huy=huy, goc=kh and kh["goc"], may=[e["id"] for e in self.td.dich if abs(e["x"] - m.x) + abs(e["y"] - m.y) <= 170])
        self._rut = (self.now, j)
        if huy:                                                              # chỉ HUỶ vòng khi máy thật sự khoá được; còn lại chỉ ĐỔI ĐƯỜNG nhịp này, giữ kế hoạch (lô 5: 93 lần rút, 87 lần không thấy khoá)
            self.t_vi = self.now; self.vi_don = "may_khoa_lung"; self._bo_vong("rut")
            o, ma = kh["goc"], kh.get("id_goc")
            dung_id = kh.get("v") is None and ma is None and not any(b[1] == o for b in self.td.bong)
            if dung_id:
                # Kế hoạch cũ dựng bằng ID, không có Vong. Quy về ô và ID trước khi nhớ.
                o, ma = next(((b[1], b[0]) for b in self.td.bong if b[0] == o), (o, None))
            z = {"no": kh["no"], "duong": set(cu) | set(kh["day"]) | set(kh["ra"]), "tru": {kh["ra"][-1], cu[-1]},
                 "t": self.now, "thay": self.now, "huy": huy, "goc": o, "id": ma, "dung_id": dung_id}
            z["dau"] = self._dau_khoa(z)
            self._khoa_nho = [q for q in self._khoa_nho if q["goc"] != z["goc"]] + [z]
            self._giu_khoa(); self._loc_khoa()
        return (tot[0], "cho", j, "rút đường chắc", None)

    _khoa_nho = ()
    _cam_theo_gio = VongNoi.cam_goc
    _dang_tim_vong = False

    @property
    def cam_goc(self):
        """Chỉ kế hoạch cũ truyền ID thay ô mới đọc khoá qua thuộc tính này.
        Vòng thật và bộ tìm luôn dùng nguyên lệnh cấm theo giờ của VongNoi."""
        cam = self._cam_theo_gio
        if self._dang_tim_vong or not self._khoa_nho or cam[1] > self.now: return cam
        z = self._khoa_nho[-1]
        if not z["dung_id"]: return cam
        c = self.tsp["rut"]
        return z["no"], min(z["thay"] + c["nho_s"], z["no"] - c["goc_con"])

    @cam_goc.setter
    def cam_goc(self, cam):
        self._cam_theo_gio = cam

    def _giu_khoa(self):
        """GỐC VỪA BỊ HUỶ VÒNG VÌ MÁY KHOÁ: không dựng lại vòng cho chính gốc đó chừng nào NGUY CƠ CHƯA ĐỔI = phép thử khoá (_khoa_o, đúng đường cũ + ô vòng + lối ra lúc huỷ) còn báo có máy khoá,
        hoặc mới thôi báo chưa đủ rut.nho_s giây (máy đi qua lại sát mép ô thì phép thử bật tắt từng nhịp: 160507 thôi báo 0,06-0,1 s rồi báo lại).
        Hết nhớ khi: gốc đã nổ (goc_no); gốc còn < goc_con giây (goc_gan: từ đó _khoa_that không huỷ nữa, y như cũ); bàn đổi trên chính các ô đã nhớ (ban_doi, _dau_khoa); phép thử im đủ nho_s giây (het_khoa = máy đó đi khỏi / bị nhốt).
        Lọc theo ô gốc và ID. Không ghi vào cam_goc của các lệnh cấm theo giờ nổ.
        Cửa an toàn giữ nguyên: lần huỷ ĐẦU của mỗi ca vẫn do _khoa_that quyết y như cũ; đây chỉ thôi dựng lại rồi huỷ lại cùng một vòng (160507 giây 145,87-146,16: 3 lần; 163130 giây 67,78-67,89: 2 lần)"""
        if not self._khoa_nho: return
        now = self.now; c = self.tsp["rut"]; con = []
        for z in self._khoa_nho:
            vi = None
            b = next((b for b in self.td.bong if b[1] == z["goc"] and (z["id"] is None or b[0] == z["id"])), None)
            if b is not None: z["id"], z["no"] = b[0], b[3]
            if b is None: vi = "goc_no"
            elif z["no"] - now < c["goc_con"]: vi = "goc_gan"
            elif z["dau"] != self._dau_khoa(z): vi = "ban_doi"
            elif self._khoa_o(z["no"], z["duong"], z["tru"]): z["thay"] = now
            elif now - z["thay"] >= c["nho_s"]: vi = "het_khoa"
            if vi is None: con.append(z)
            else: self.sk("pro_khoa_het", gio=round(self.ban.mau.gio, 2), goc=z["goc"], huy=z["huy"], giu=round(now - z["t"], 3), vi=vi)
        self._khoa_nho = con

    def _nhan_vong(self, tot, lich=None):
        if tot and self.tt.ngung_noi: return
        cu = self.kh
        super()._nhan_vong(tot, lich)
        if self.kh:
            self.kh["id_goc"] = next((b[0] for b in self.td.bong if b[1] == self.kh["goc"]), None)
            if cu and cu["tao"] != self.kh["tao"]: self._chot_lech(cu, "doi_goc")
            elif cu:
                # Cùng giờ dựng có thể xếp lại A → B → A. Chưa ghi bỏ A khi
                # vừa chuyển sang B, vì A có thể trở lại và vào góc.
                self._goc_tam[cu["goc"], cu.get("id_goc")] = cu
                truoc = self._goc_tam.pop((self.kh["goc"], self.kh["id_goc"]), {})
                for k in ("vao_lech", "bac_lech", "da_ghi_lech"):
                    if k in truoc: self.kh[k] = truoc[k]

    def _bo_vong(self, vi):
        if self.kh: self._chot_lech(self.kh, vi)
        super()._bo_vong(vi)

    def _chot_lech(self, kh, vi):
        for cu in self._goc_tam.values(): self._ghi_khong_lech(cu, "doi_goc")
        self._goc_tam.clear()
        self._ghi_khong_lech(kh, vi)

    def _ghi_khong_lech(self, kh, ket):
        """Chốt một lần khi vòng kết thúc, kể cả vòng chưa đi tới ô cuối."""
        if kh.get("vao_lech") or kh.get("da_ghi_lech"): return
        kh["da_ghi_lech"] = True
        du, tha = len(kh["day"]), kh["k"]
        if du == 2 and tha == 1: vi = "hai_tha_mot"
        elif "bac_lech" in kh: vi = kh["bac_lech"][1]
        elif tha < du: vi = "chua_toi_qua_cuoi"
        elif kh["no"] - self.now - self.cua.nl["nhip_max"] < self.cua.nl["hien_min"] + self.tsp["tre_hien"]: vi = "thieu_gio"
        else: vi = "khong_cho_o_cuoi"
        self.sk("pro_tha_lech_khong", gio=round(self.ban.mau.gio, 3), goc=kh.get("goc"), id_goc=kh.get("id_goc"),
                tao=kh.get("tao"), o=kh["day"][-1], du=du, tha=tha, vi=vi, ket=ket)

    def _ke_hoach(self, kq, suat):
        """VongNoi cắt [:xet] ngay khi xếp hạng. Xin đủ danh sách rồi lọc trước khi cắt."""
        if not self._khoa_nho: return super()._ke_hoach(kq, suat)
        self._loc_khoa()
        tsp = self.tsp
        self._dang_tim_vong = True
        self.tsp = {**tsp, "vong": {**tsp["vong"], "xet": None}}
        try: super()._ke_hoach(kq, suat)
        finally: self.tsp = tsp; self._dang_tim_vong = False
        self._loc_khoa()
        if self._cho_cham:
            t0, ds = self._cho_cham
            self._cho_cham = (t0, ds[:tsp["vong"]["xet"]])

    def _loc_khoa(self):
        if not self._khoa_nho or not (self._cho_cham or self._cho_duyet): return
        # _giu_khoa đã đối chiếu ID với dự báo nhịp này. Vong chỉ mang ô gốc.
        cam = {z["goc"] for z in self._khoa_nho}
        if self._cho_cham:
            t0, ds = self._cho_cham
            ds = [z for z in ds if z[1].goc not in cam]
            self._cho_cham = (t0, ds) if ds else None
        if self._cho_duyet and self._cho_duyet[1][1].goc in cam: self._cho_duyet = None

    def _dau_khoa(self, z):
        """dấu của bàn trên các ô đã nhớ lúc huỷ vòng: lưới + bóng đang nằm / lệnh chờ hiện trên đường cũ, ô vòng, lối ra, chỗ trú. Khác đi = đường cũ hết đúng, phải xét lại từ đầu"""
        o = z["duong"] | z["tru"] | {z["goc"]}
        return (tuple(self.ban.luoi[i] for i in sorted(o)), self.san.bong.intersection(o), frozenset(c[0] for c in self.cua.cho if c[0] in o))

    def _khoa_that(self, cu):
        """máy gần (<= gan_px) tới kịp (<= toi_s) ô nằm trên đường cũ / ô vòng / lối ra của vòng, hoặc tới ô trong vùng sắp nổ mà bom nó nổ lây quét chỗ trú; chỉ khi gốc còn >= goc_con giây.
        -> mã máy đe doạ | None. Ngưỡng từ review lô 5 (giữ 6 / 6 ca khoá thật, còn 27 / 93 lượt)"""
        kh = self.kh; return self._khoa_o(kh["no"], set(cu) | set(kh["day"]) | set(kh["ra"]), {kh["ra"][-1], cu[-1]})

    def _khoa_o(self, no, duong, tru):
        """phép thử khoá của _khoa_that trên tập ô cho sẵn (duong = đường cũ + ô vòng + lối ra, tru = chỗ trú, no = giờ gốc nổ); _giu_khoa hỏi lại đúng phép thử này"""
        c = self.tsp["rut"]; m = self.ban.minh; san = self.san
        if no - self.now < c["goc_con"]: return None
        i0 = kq_i0(m); re_ = None
        for e in self.td.dich:
            if abs(e["x"] - m.x) + abs(e["y"] - m.y) > c["gan_px"]: continue
            h = self.tam.may.get(e["id"]); tam = min(h.tam if h else 8, 14); o0 = o_cua(e["x"], e["y"]); thang = {o0, o_cua(*self.td.cho_dich(e, c["toi_s"]))}
            for o in thang:
                if o in duong and o != i0: return e["id"]
                if san.khoang[o] and tru & set(phu_nho(san.luoi, o, tam)[0]): return e["id"]
            if re_ is None and c.get("re", True):                             # NHÁNH RẼ + Ô GIỮA (review lô 6: phép thử trên chỉ xét chỗ máy đứng và điểm đi thẳng sau toi_s, bỏ sót nhánh rẽ / ô giữa): chưa kiểm đủ -> tạm huỷ vòng như cách cũ, ghi "re:<mã máy>"
                du = e["v"] * c["toi_s"] + 20                                # tới MÉP ô (tâm ô trừ 20 px) theo đường đi được, quãng tính ngang + dọc từ chỗ máy đang đứng
                for o, b in buoc_tu(san, [o0], 2).items():
                    if o in thang or abs(e["x"] - tam_px(o)[0]) + abs(e["y"] - tam_px(o)[1]) > du: continue
                    if o in duong and o != i0 or san.khoang[o] and tru & set(phu_nho(san.luoi, o, tam)[0]): re_ = "re:" + e["id"]; break
        return re_

    def _thu_loi(self, tot, kq, sach):
        """nước định đi băng qua vùng sẽ nổ mà có máy gần: hẹn nhịp sau thử xem máy có bịt được không; đang ở ô sạch thì đứng lại 1 nhịp đợi kết quả"""
        if not tot or tot[1] in ("cham", "khoan", "day", "ra_kip", "dinh") or not self.td.dich: return tot
        duong = kq.duong(tot[2]); san = self.san; m = self.ban.minh
        if len(duong) < 2 and duong[0][0] == kq.i0 or not any(san.khoang[p[0]] for p in duong): return tot
        if min(abs(e["x"] - m.x) + abs(e["y"] - m.y) for e in self.td.dich) > self.tsp["bit"]["gan_px"]: return tot
        k = (kq.i0, tot[2]); z = self.bit.get(k)
        if z is None or self.now - z[0] > 0.1:
            self.bit = {a: b for a, b in self.bit.items() if self.now - b[0] < 0.3}; self.hoan = True; self.can_thu = (k, duong)
            if sach and (z is None or self.now - z[0] > 0.3) and kq.i0 in kq.sach: return (tot[0], "cho", kq.i0, "thử lối trước khi băng qua", None)
        return tot

    def _cuu_nguy(self, *a):
        if self.danh: self.sk("pro_het_duong", gio=round(self.ban.mau.gio, 2)) if self.now - getattr(self, "_t_hd", -9) > 0.5 else None; self._t_hd = self.now
        if self.danh:
            if self.mon.cho_nem: self.giu_mat = (-9.0, None)      # cả đá mở lối / nhảy cứu nguy cũng phải được đổi hướng
            z = self._da_mo_loi(a[0], a[1])
            if z is not None:
                if self.now - self.t_da > 0.5: self.t_da = self.now; self.sk("pro_da", gio=round(self.ban.mau.gio, 2), bong=z[1], toi=z[2])
                return QuyetDinh(z[0], False, "da", z[1], (o_cua(a[0], a[1]), z[1]), (), 0, 0.3, False, 0, 0, "đá bóng mở lối", "")
            z = self._nhay_thoat(*a[:3], True)
            if z is not None: return z
            self.mon.cuu()
            return self._cuu_diem(*a)
        return super()._cuu_nguy(*a)

    def _cuu_diem(self, x, y, giu, suat, v, vi=""):
        """= BoNao._cuu_nguy (nao/viec.py: HẾT ĐƯỜNG, chọn điểm tâm ô / ranh 2 ô / kẽ dưới ô chịu tia ít nhất; chép nguyên vì không sửa nao/), KHÁC hướng đi tới điểm:
        SỬA SAU SOI 2 #7 (NẶNG, 125856 giây 146,15-146,28): toi_diem dự phóng 12 ms nên tới điểm rồi vẫn đảo dọc qua lại, lần đảo xuống chồng tia ô 190 tới 320 px².
        Hướng chọn ở _giu_diem_cuu (duyệt cả quãng trôi phím cũ trước khi đảo)."""
        san = self.cua.san_gap; i0 = o_cua(x, y); cx, cy = tam_px(i0); ung = [(cx, cy), (cx, cy + 8.5)]
        for d, j in BEN[i0]:
            if san.luoi[j] != "0" or j in san.bong: continue
            jx, jy = tam_px(j); ung += [(jx, jy)] + ([((cx + jx) / 2, cy)] if d < 2 else [])
        tot = None
        for px, py in ung:
            chiu = 0; dau = MAI; a, b = abs(px - x), abs(py - y); q = a + b
            for k in range(45):
                t = k * 0.035; di = min(t * san.v, q)
                if a >= b: u = min(di, a); w = di - u
                else: w = min(di, b); u = di - w
                if san.cham(x + (u if px > x else -u), y + (w if py > y else -w), self.now + t)[0]: chiu += 1; dau = min(dau, t)
            z = (chiu, -dau, q)
            if tot is None or z < tot[0]: tot = (z, px, py)
        i = o_cua(tot[1], tot[2]); h0 = toi_diem(v, self.ts, x, y, tot[1], tot[2], giu)
        h = self._giu_diem_cuu(x, y, giu, v, tot[1], tot[2], h0) if (self.tsp["nua_o"].get("dno") or {}).get("giu_diem_cuu", duong_nc.DNO["giu_diem_cuu"]) else h0
        return QuyetDinh(h, False, "cuu_nguy", i, (i0, i), (i,), 2, 0.0, False, suat, 0, "HẾT ĐƯỜNG: tới điểm ít tia nhất", "het_duong" + (":" + vi if vi else ""))

    def _giu_diem_cuu(self, x, y, giu, v, px, py, h0):
        """SỬA SAU SOI 2 #7: hướng tới điểm cứu (px, py), tính cả quãng trôi phím cũ + giữ hết nhịp + trôi khi nhả (duong_nc.quet_phim, tốc cao nhất) với MỌI tia thật đã biết
        (lịch nguy, bỏ nguy cơ Đinh giả định dinh_ke: nó phủ kín ô, che mất chênh giữa các hướng) có thể có mặt trong cửa sổ.
          - đã TỚI điểm (thân thật cách điểm <= tốc x du_doan, không dùng chỗ dự phóng): đứng (None) nếu chồng < 316; không thì hướng chồng ít nhất (đứng, rồi h0, rồi hướng khác)
          - chưa tới mà h0 ĐẢO phím đang giữ và chạm tia: đứng / giữ phím cũ / hướng khác nếu sạch; không có thì h0 như cũ
          - còn lại: h0 như cũ (không tia gần: y hệt BoNao._cuu_nguy)"""
        c = self.dnc or duong_nc.MAC_DINH; dm = self.dno or duong_nc.DNO; now = self.now
        nhip = max(self.dt_mau, c["nhip_dai"]); den = now + nhip + 2 * c["tre_p95"]
        tia = sorted({r * COT + col for (col, r), ks in self.cua.lich.o.items() if any(k.loai != "dinh_ke" and k.som < den and k.muon > now for k in ks)})
        if not tia: return h0
        san = self.cua.san_gap; nl = self.cua.nl; dt = nl["dt_dinh"]
        def lon(h): return duong_nc.quet_phim(san, c, nl, dm, x, y, v, giu, h, now, nhip, tia)[1]
        gan = max(1.0, v * self.ts["du_doan"])
        if abs(x - px) <= gan and abs(y - py) <= gan:
            ds = [(lon(h), k, h) for k, h in enumerate([None, h0] + [h for h in range(4) if h != h0])]
            sach = [z for z in ds if z[0] < dt]
            return (sach[0] if sach else min(ds))[2]
        if giu is None or h0 != di_dung.NGUOC[giu] or lon(h0) < dt: return h0
        for h in [None, giu] + [h for h in range(4) if h not in (giu, h0)]:
            if lon(h) < dt: return h
        return h0

    # ---- LÒ XO: nhảy qua đúng 1 ô vật cản (bóng / thùng), đáp ô sau nó; bấm -> bay ~0,06 s, bay 0,33 s (SO_DO.md H)
    def _nhay_thoat(self, x, y, giu, gap):
        """gap: hết đường, chỗ nào đáp sống được là nhảy. Không gap: đổi bên khi bên kia quả bóng thoáng hơn hẳn mà đây đang bị ép -> QuyetDinh | None"""
        c = self.tsp["lo_xo"]; now = self.now; i0 = o_cua(x, y); cx, cy = tam_px(i0); san = self.cua.san
        if self.con("spring", True) <= 0 or self.hut_nhay >= 2 or self.mo_bang or now < self.het_nhay + 0.2: return None
        if not gap and (self.con("spring", True) < 2 or now < self.het_nhay + c["cach"]): return None      # chừa 1 cái để thoát hiểm
        dap = now + c["tre"] + c["bay"]; tot = None
        for h, j in BEN[i0]:
            if not (j in san.bong or san.luoi[j] == "2"): continue
            k = dict(BEN[j]).get(h)
            if k is None or not san.di[k] or k in san.bong or abs((y - cy) if h < 2 else (x - cx)) > 12 or any(a < dap + c["sau_dap"] and b > dap for a, b in san.khoang[k]) or not gap and san.khoang[k]: continue      # ô đáp bị chặn / có tia lúc đáp hoặc ngay sau đó
            tia_bay = any(a < dap and b > now + c["tre"] for a, b in san.khoang[j])      # tia quét ngang lúc bay
            if tia_bay and not c["qua_tia"]: continue
            cu = san.now; san.now = dap
            try: song = bool(san.tim(*tam_px(k), qua=True).sach)
            finally: san.now = cu
            if song: z = (self._o_thoat(k) - 6 * tia_bay, h, j, k, tia_bay); tot = z if tot is None or z > tot else tot
        if tot is None or not gap and tot[0] < self._o_thoat(i0) + c["hon"]: return None
        _, h, j, k, tia_bay = tot
        if giu == h and (self.s_tho.get("huong_nhan") is None or tuple(self.s_tho["huong_nhan"]) == VEC[h]):      # đã quay mặt đúng: bấm
            self.bam.append("spring"); self.nhay = {"h": h, "t": now, "tu": i0, "den": k, "tia": tia_bay, "tui": self.tui.get("spring", 0)}; self.het_nhay = now + c["tre"] + c["bay"] + 0.05 + self.tt.tre_cu      # mạng trễ: máy chủ nhảy muộn chừng ấy, giữ hướng chờ (túi trừ thì _xn_nhay tính lại)
            self.sk("pro_lo_xo", gio=round(self.ban.mau.gio, 2), tu=i0, den=k, qua="bong" if j in san.bong else "thung", gap=gap, tia_luc_bay=tia_bay)
        return QuyetDinh(h, False, "nhay", k, (i0, k), (k,), 0, 0.5, False, 0, 0, "nhảy Lò xo", "")

    def _xong_nhay(self, ban, now):
        z, self.nhay = self.nhay, None; m = ban.minh
        if m is None: return
        i = o_cua(m.x2, m.y2); xn = bool(z.get("xn")) or self.tui.get("spring", 0) < z.get("tui", 0); dung = i == z["den"] or o_cua(m.x, m.y) == z["den"]; self.hut_nhay += not (dung or xn)      # túi đã trừ = Lò xo có ăn, không tính hụt dù vị trí báo về còn trễ
        self.sk("pro_lo_xo_xong", dung=dung, o=i, nhot=m.nhot, khien=m.khien, tia_luc_bay=z["tia"], tui_tru=xn, sau=round(now - z["t"], 3))

    dang = (None, -1)
    def _huong0(self, duong, i0, x, y, v, giu):
        if self.dnc: self.cua.tren_duong = False; self._dnc_dc = False        # chỉ _huong_nc bật lại: tren_duong đúng nhịp thân đang ở trên đường; _dnc_dc đúng nhịp đang bấm phím căn làn
        if self.danh and self.dang[0] == "cham" and self.nham_cham and len(duong) <= 2 and self.dang[1] == self.nham_cham[0]:
            _, px, py = self.nham_cham
            # nua_o.dno.cham_thoat (23/12/2026, tách khỏi gio_than; 060749 giây 156,29 trễ phím 1-3 nhịp: đường bảo RA ô kế rồi mới quay lại chạm, mà cứ giữ phím nhắm Ghost tới khi dư = 0 rồi dính; bản gốc cũng dính khi bắt đầu lệch nửa giây):
            # ô đang đứng sắp nổ, đường tới chỗ chạm phải vòng ra ngoài và dư < du_vao thì theo đường, không nhắm nữa
            ra = self.dno and self.dno.get("cham_thoat") and self.dang[1] == i0 != duong[0][0] and i0 in self.kq.sach and self.kq.du(i0) < self.dno["du_vao"]
            if not ra and abs(px - x) + abs(py - y) < self.tsp["cham"]["gan_px"] + 10: return toi_diem(v, self.ts, x, y, px, py, giu)
        if self.danh and self.dang[0] == "dinh" and self.mon.o is not None and i0 == self.mon.o: return self._giu_tam(x, y, v, i0, giu)
        if self.danh and self.dang == ("ra_kip", i0):                          # tới ô sạch rồi vẫn phải kéo THÂN về giữa ô: lệch xuống >= 9 px là còn chạm tia hàng dưới, cửa không bao giờ cho kích, bot đứng im tới hết trận (diễn tập 2 / ~180 lượt)
            cx, cy = tam_px(i0); ey = y + (VEC[giu][1] * v * self.ts["du_doan"] if giu is not None else 0.0) - cy
            if ey > 3: return 3
            if ey < -8: return 2
        if self.danh and self.dang[0] == "khoan" and self.khoan_o and i0 == self.khoan_o[0]:      # về giữa làn rồi quay mặt vào thùng
            h = self.khoan_o[2]; cx, cy = tam_px(i0); return toi_diem(v, self.ts, x, y, cx if h > 1 else x, cy if h < 2 else y, giu) if (abs(y - cy) if h < 2 else abs(x - cx)) > 8 else h
        if not self.danh: return super()._huong(duong, i0, x, y, v, giu)
        if self.dang == ("nem", i0):
            h = self.mon.huong_nem(i0)
            if h is not None: return h
        z = self.lech
        if self._lech_dang(self.now) and getattr(self.san, "lech", None) and duong[0][0] == z["D"]:
            if i0 == z["o"]: return 0 if z["s"] > 0 else 1
            if i0 == z["o"] + z["s"] and (tam_px(z["D"])[0] - x) * z["s"] > v * self.ts["du_doan"]:
                return 0 if z["s"] > 0 else 1
        if self.dang == ("noi", i0) and self.kh and self.kh["o"] == i0:          # đợi trong ô nối: đứng lệch sẵn về phía lối ra
            if not self._g2("tron_diem") and self._lech_cho(i0): return self._huong_lech(i0, x, y, v, giu)      # quả cuối thả lệch được: ra góc dưới ô, đứng yên chờ giờ (tron_diem: điểm trú + thế góc thay đòn này)
            z = self.diem_cho_tha(i0)
            if self._g2("tha_khe") and self.dnc: self.cua.tren_duong = True      # đứng lệch có chủ đích: cửa đặt hỏi thước bom_chac thay phép so hộp 15 px
            if z:
                h = self._lac_khe(i0, x, y, z) if self._g2("tha_khe") else None
                return toi_diem(v, self.ts, x, y, *z, giu) if h is None else h
        h = self._thang_noi(i0, x, y)
        if h is not None: return h
        if self._tru_o and self._la_tru(duong): return self._huong_tru(i0, x, y, v, giu)      # đích là ĐÚNG nút chỗ trú nửa ô (dno.tru), không chỉ cùng số ô
        h = None
        if self.dnc:
            if self.dno:
                self._khe_dem()
                if self.dno.get("duong_co_khe"): duong = self._doi_duong(duong, i0, x, y, giu)      # LUẬT 6: đường cùng số bước mà có khe
            h = self._huong_diem(duong, i0, x, y, v, giu) if self.dno else self._huong_nc(duong, i0, x, y, v, giu)
        i, t, roi = duong[0]
        if h is None:
            if i == i0 and (len(duong) == 1 or roi - t > 0.03):
                h = huong_dung(self.ts, self.san, v, x, y, giu, self.da_bong)
            else:
                h = chon_huong(self.ts, v, x, y, i if i != i0 else duong[1][0], giu)
        if not self.dno: return h
        return self._diem_chot_huong(duong, i0, x, y, v, giu, h)

    def _lac_khe(self, i0, x, y, z):
        """đợi giờ bấm ở khe cột / góc của ô nối: thân đã ở lệch ngang đúng khe thì chỉ LẮC DỌC (lệch ngang không đổi, bom chắc ô ở mọi nhịp; nhắm một điểm thì phím ngang / dọc xen nhau, đúng nhịp phím ngang là cửa bác sat_ranh). None: chưa ở khe"""
        cx, cy = tam_px(i0); ax, ay = z[0] - cx, self._the_y; ex, ey = x - cx, y - cy; giu = self.cua.giu
        if abs(ax) < 10 or ex * ax <= 0 or not abs(ax) - 4.5 <= abs(ex) <= 17.8: return None
        if giu in (0, 1) and (giu == 0) == (ex > 0) and abs(ex) + self.san.v * self.ts["du_doan"] > 17.8 + 2.0: return 3 if ey > ay - 4 else 2
        # Còn trôi tới ~10 px mới chốt ô bom: chừa ranh hàng (+16 xuống, -24 lên) cả hai đầu. Ô trên bị chặn (thường là quả 1): lên quá tâm ô là bị trượt ngang, chỉ lắc ở nửa dưới.
        a, b = ((-8.0, -3.0) if ay < 0 else (min(ay, 4.0) - 5.0, min(ay, 4.0))) if self._con_giu_the(i0) else (4.0, 7.0)
        if giu == 2: return 3 if ey >= b else 2
        if giu == 3: return 2 if ey <= a else 3
        return 3 if ey > (a + b) / 2 else 2

    def _thang_noi(self, i0, x, y):
        """vong.tha_khe, luật 4 (vòng 2 quả = chạy THẲNG một khe, bấm hai lần): đã bấm quả trước, ô nối kế ở ngay bên cạnh -> phím chạy thẳng sang đó, giữ nguyên lệch đang có, không căn về giữa làn (căn mất ~40 ms, 152905 giây 111,62) | None: đi như cũ.
        Lệch xuống tới 13 px / lệch ngang tới 17 px chỉ giữ khi cả hai ô phía đang lệch đều trống (không vướng, không bị trượt làn)"""
        kh = self.kh
        if not self._g2("tha_khe") or not kh or not kh.get("k", 0) or self.dang != ("noi", kh["o"]) or self.lech is not None: return None
        o = kh["o"]; h = next((h for h, j in BEN[i0] if j == o), None); san = self.san
        if h is None: return None
        cx, cy = tam_px(i0); e = y - cy if h < 2 else x - cx; b = (COT if e > 0 else -COT) if h < 2 else (1 if e > 0 else -1); mo = lambda k: 0 <= k < N and san.di[k] and k not in san.bong
        if abs(e) > self.ts["lech_re"] and not ((0 < e <= 13 if h < 2 else abs(e) <= 17) and mo(i0 + b) and mo(o + b)) or di_dung.truot(san, x, y, h, self.now) is not None: return None
        if self.dnc: self.cua.tren_duong = True
        return h

    def _giu_tam(self, x, y, v, i, giu): return di_dung.giu_tam(self.san, x, y, v, i, giu, self.da_bong)

    def _huong(self, duong, i0, x, y, v, giu):
        """+ gỡ kẹt ranh ô (não tưởng ở ô này mà game tính ở ô bên, giữ phím vào vật cản mãi)"""
        h = self._huong0(duong, i0, x, y, v, giu)
        if not self.danh: return h
        i, t, roi = duong[0]; ke = i if i != i0 else duong[1][0] if len(duong) > 1 else None
        return self.ck.nhip(self.now, x, y, h, giu, ke, ke is not None and (i != i0 or roi - t <= 0.03) and self.dang[0] not in ("khoan", "day", "dinh"))

    # ---- ĐƯỜNG MOVE NÂNG CAO (bước 2 mở lại, 21/12/2026; luật chọn làn + số: duong_nc.py; công tắc thong_so_pro.json nua_o.duong_nang_cao) ----
    dnc = None; _dnc_tt = None; _dnc_khong = {}; _dnc_lang = {}; _dnc_dc = False; _dnc_vong = None
    def _huong_nc(self, duong, i0, x, y, v, giu):
        """Chọn LÀN cho bước đi nhịp này: trên đường nâng cao (trả hướng) hay như cũ (trả None, _huong0 đi tiếp cách cũ). Chỉ đổi CHỖ thân đi trong ô; đích, đường theo ô, mọi cửa (duyet_di, duyet_dat) giữ nguyên.
          - quãng chạy DỌC: giữ lệch ngang dx về phía s (đường cột). Vào làn ngay tại chỗ rẽ (rẽ sớm / muộn), không dừng lại căn; đã lệch đúng thì chạy dọc, game giữ nguyên độ lệch
          - quãng chạy NGANG: giữ lệch xuống dy (đường hàng), cùng cách
          - đứng chờ (việc "cho"): đứng trên đường cột, lắc DỌC trong nửa trên của ô (lệch ngang không đổi; luôn giữ một phím hướng, CHOT mục 5)
          - lịch nổ / thước không cho làn nào (thường là cột mình sắp nổ, đang chạy thoát): không chọn làn mới; đã ở sẵn trên đường cột và đang chạy dọc thì chạy thẳng theo đường (nhanh hơn về giữa làn)
            khi cột bên không có đợt tia nào sắp tới và San.doan báo đoạn đó không chạm tia
        Việc cần đứng đúng giữa làn (đẩy thùng, khoan, chạm, Đinh, ném, kíp) và việc đi tới ô NỐI (vòng nối, thả lệch: giữ nguyên như bản trước) không qua đây. Ô có món cần nhặt trên quãng: về giữa (chưa đo thân lệch 17 px có nhặt được không)"""
        c = self.dnc; san = self.san; now = self.now; viec, dich = self.dang; cua = self.cua; nl = cua.nl
        if viec in ("day", "khoan", "cham", "dinh", "ra_kip", "nhay", "nem", "da", "noi", None) or self.lech is not None: return self._dnc_ghi(None, False, i0, "")      # "noi": đề bài 1f, gói này không đổi logic nối bom / thả lệch (đường tới ô nối + giờ tới đã duyệt theo cách đi cũ)
        if self.kh and not c["co_vong"]: return self._dnc_ghi(None, False, i0, "co_vong")      # đang có vòng nối: giờ tới ô nối đã tính theo cách đi cũ, không đổi làn (đề bài 1f; bàn thả lệch của kiem_nua_o)
        farm = san.luoi.count("2") > c["farm_thung"]
        if farm and not c["farm"]: return self._dnc_ghi(None, False, i0, "")
        cho = {z[0] for z in cua.cho}; sach = san.sach_diem(x, y, now); cx, cy = tam_px(i0); ex, ey = x - cx, y - cy; tt = self._dnc_tt
        px, py = (x + VEC[giu][0] * v * c["tre"], y + VEC[giu][1] * v * c["tre"]) if giu is not None else (x, y)      # chỗ thân lúc phím mới ăn (như chon_huong, nhưng dùng quãng trôi ĐO được: duong_nc.MAC_DINH["tre"])
        tra = c["tra_thong_tha"] if viec in c["thong_tha"] and not farm and sach else c["tra"]
        def truot(h):
            if di_dung.truot(san, x, y, h, now) is not None: return True
            # Giữ nguyên phím không có quãng đổi hướng. Qua ranh ô không có nghĩa
            # là vẫn ép phím sau khi đã tới đích của quãng đang xét.
            if giu is None or giu == h: return False
            a, b = di_dung.diem_truot(san, x, y, giu, v * c["tre_p95"], now)
            return di_dung.truot(san, a, b, h, now) is not None

        # Chỉ giữ nguyên làn khi đã chạy dọc trên đó. Đang cắt ngang thì vẫn là vào mới.
        on_cot = giu in (2, 3) and c["dx_giu"][0] <= abs(ex) <= c["dx_giu"][1]
        chan_vao = "toc_doi" if now - self._toc_cu[1] < c["toc_on"] else "may_ban" if self.dt_mau > c["nhip_dai"] else ""
        i, t, roi = duong[0]
        if i == i0 and (len(duong) == 1 or roi - t > 0.03):                    # ---- đứng chờ
            if not c["dung"] or viec != "cho" or not sach: return self._dnc_ghi(None, False, i0, "")
            if chan_vao and not on_cot: return self._dnc_ghi(None, False, i0, chan_vao)
            X, s, ly = duong_nc.diem_dung(san, c, nl, x, y, i0, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, giu)
            if X is None: return self._dnc_ghi(None, False, i0, ly)
            tren = c["dx_giu"][0] <= ex * s <= c["dx_giu"][1]
            if chan_vao and not tren: return self._dnc_ghi(None, False, i0, chan_vao)
            k = self._dnc_can(X - x, X - px, tren, VEC[giu][0] if giu is not None else 0, c["dx_vao"])
            a, b = c["dung_y"]; e = py - cy
            if k: h = 0 if k > 0 else 1
            elif giu == 3: h = 2 if e < a else 3
            elif giu == 2: h = 3 if e > b else 2
            else: h = 3 if e > (a + b) / 2 else 2
            if truot(h): return self._dnc_ghi(None, False, i0, "het_lan")
            cua.tren_duong = tren; self._dnc_ghi(("cot", s), tren, i0, ""); self._dnc_dc = bool(k)
            return h
        q = duong_nc.chay(duong, i0)
        if q is None: return self._dnc_ghi(None, False, i0, "")
        truc, buoc, o, sau = q
        if any(k in self.do_can for k in o[1:]) or viec == "nhat" and dich in o: return self._dnc_ghi(None, False, i0, "lay_mon")
        if not c["doc" if truc else "ngang"]: return self._dnc_ghi(None, False, i0, "")
        if not duong_nc.mo(san, cho, o[1]):
            # Bom vừa bịt ô tới. Cách rẽ thường còn có thể giữ phím cũ ở lệch
            # 8–10 px. Nếu game sẽ trượt, trả thân về tâm trước khi tiến tiếp.
            self._dnc_ghi(None, False, i0, "het_lan")
            h = chon_huong(self.ts, v, x, y, o[1], giu)
            g = di_dung.truot(san, x, y, h, now)
            if g is None: return None
            for ve in (di_dung.NGUOC[g], di_dung.NGUOC[h]):
                if not truot(ve):
                    self._dnc_dc = True
                    return ve
            return None
        if len(o) < 3: tra = c["tra"]                                         # quãng chỉ 1 ô: không đáng tốn thêm px để vào đường
        if truc:                                                             # ---- chạy DỌC: đường cột
            hy = 2 if buoc > 0 else 3
            if chan_vao and not on_cot: return self._dnc_ghi(None, False, i0, chan_vao)
            X, s, ly = duong_nc.lan_doc(san, c, nl, x, y, v, o, sau, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, self.ts["lech_re"], giu)
            if X is None:                                                    # lịch nổ / thước không cho chọn làn (thường là cột mình sắp nổ, đang chạy thoát)
                s = (1 if ex > 0 else -1) if c["dx_giu"][0] <= abs(ex) <= c["dx_giu"][1] else 0      # theo chỗ thân THẬT, không theo trạng thái nhớ
                ben = [k + s for k in o[:3]] + [i0 + COT + s]                    # đang CHẠY / LẮC DỌC trên đường (không phải chạy ngang cắt qua), làn bên trống và cột bên không có đợt tia nào sắp tới: chạy thẳng theo đường, khỏi mất ~35 ms về giữa làn
                if (c["thoat"] and ly in ("lich_no", "hai_tia", "di_vong") and on_cot and 0 <= i0 % COT + s < COT
                        and all(duong_nc.mo(san, cho, k + s) for k in o) and not truot(hy)
                        and not duong_nc._tia(san, ben, now, now + 2 * O_PX / max(v, 60.0) + c["xa"])
                        and duong_nc.thoat_doc(san, c, nl, x, y, o, v, giu, hy, now)):
                    cua.tren_duong = True; self._dnc_ghi(("cot", s), True, i0, ""); return hy
                return self._dnc_ghi(None, False, i0, ly)
            tren = c["dx_giu"][0] <= ex * s <= c["dx_giu"][1]
            if chan_vao and not tren: return self._dnc_ghi(None, False, i0, chan_vao)
            if giu is not None and VEC[giu][0] == s: X -= s * c["ra_bot"]         # đang chạy RA phía ranh ô: nhắm gần hơn một chút, trôi quá tay không lọt sang ô bên (ranh ở 20 px)
            k = self._dnc_can(X - x, X - px, tren, VEC[giu][0] if giu is not None else 0, c["dx_vao"], giu is None and tra > c["tra"] or abs(X - x) <= c["sua"])
            if k is None: return self._dnc_ghi(None, False, i0, "dang_chay")
            h = hy if not k else 0 if k > 0 else 1
            if truot(h): return self._dnc_ghi(None, False, i0, "het_lan")
            cua.tren_duong = tren; self._dnc_ghi(("cot", s), tren, i0, ""); self._dnc_dc = bool(k)
            return h
        # ---- chạy NGANG: đường hàng
        dy_cu = tt[1] if tt and tt[0] == "hang" else None
        if now - self._toc_cu[1] < c["toc_on"]: return self._dnc_ghi(None, False, i0, "toc_doi")
        if dy_cu is None and self.dt_mau > c["nhip_dai"]: return self._dnc_ghi(None, False, i0, "may_ban")
        Y, d, ly = duong_nc.lan_ngang(san, c, nl, x, y, v, o, sau, now, cho, tra, dy_cu, self.ts["lech_re"], giu)
        if Y is None: return self._dnc_ghi(None, False, i0, ly)
        hx = 0 if buoc > 0 else 1; tren = abs(y - Y) <= c["dy_giu"]
        k = self._dnc_can(Y - y, Y - py, tren, VEC[giu][1] if giu is not None else 0, c["dy_vao"], giu is None and tra > c["tra"] or abs(Y - y) <= c["sua"])
        if k is None: return self._dnc_ghi(None, False, i0, "dang_chay")
        if k > 0 and abs(ex) > 4.0 and not duong_nc.mo(san, cho, i0 + COT + (1 if ex > 0 else -1)): k = 0
        h = hx if not k else 2 if k > 0 else 3
        if truot(h): return self._dnc_ghi(None, False, i0, "het_lan")
        self._dnc_ghi(("hang", d), tren, i0, ""); self._dnc_dc = bool(k)
        return h

    # ---- ĐIỂM NỬA Ô (người dùng 22/12/2026 ~06:10: "đi nửa ô chỉ khác điểm đứng của ô thôi mà vẫn ở ô đó, vẫn move kiểu bình thường"; số + luật: duong_nc.DNO, lan_ngang_diem) ----
    dno = None
    def _diem_gio_tha(self, duong, i0, x, y, v, giu, h):
        """Giờ sớm tới vùng bấm sau một nhịp bẻ hướng, theo đúng đường đang đi."""
        dt = self.dt_mau
        if giu is not None and giu != h:
            x, y = di_dung.diem_truot(self.san, x, y, giu, v * self.dnc["tre_p95"], self.now)
            dt += self.dnc["tre_p95"]
        x, y = di_dung.diem_truot(self.san, x, y, h, v * self.dt_mau, self.now)
        t = self.now + dt
        o = self.kh["o"]
        for j, _, roi in duong:
            # MAI đánh dấu điểm cuối, không phải giờ phải chờ ở ô này.
            if j == i0 and j != o and roi < MAI:
                t = max(t, roi)
                continue
            a, b = tam_px(j)
            if j == o:
                bien = O_PX / 2 - self.tsp["bien_space"]
                return t + (max(0, abs(x - a) - bien) + max(0, abs(y - b) - bien)) / v
            t += (abs(x - a) + abs(y - b)) / v
            if roi < MAI: t = max(t, roi)
            x, y = a, b
        # Đang làm việc xen giữa. Dùng số bước đã có của vòng, không tìm đường mới.
        buoc = self.kh.get("buoc", {}).get(duong[-1][0])
        return t + buoc * O_PX / v if buoc is not None else MAI

    def _truot_tia(self, x, y, v, giu, h):
        """phím h (nhả phím cũ giu trước) có bị game trượt vào tia khi ô phía trước bị bịt không -> hướng trượt | None"""
        san, c, nl = self.san, self.dnc, self.cua.nl; doi = giu is not None and giu != h
        g = duong_nc.truot_vao_tia(san, c, nl, x, y, v, h, self.now, doi=doi)
        if g is None and doi:
            a, b = di_dung.diem_truot(san, x, y, giu, v * c["tre_p95"], self.now)
            g = duong_nc.truot_vao_tia(san, c, nl, a, b, v, h, self.now, doi=True)
        return g

    def _phim_duoc(self, x, y, v, giu, h):
        """THƯỚC PHÍM chung của chỗ CHỌN khe (luật 4, dno.gio_than) và chỗ BẤM (_diem_chot_huong): không trượt vào tia, quét phím cuối theo giờ < 316"""
        return self._truot_tia(x, y, v, giu, h) is None and (not self.dno.get("quet_chung", True) or self._mot_quet(x, y, v, giu, h))

    def _diem_chot_huong(self, duong, i0, x, y, v, giu, h):
        """Kiểm cả hướng dự phòng. Cửa đi vẫn duyệt trên sân thật như cũ."""
        if self.dang[0] in ("day", "khoan", "cham", "dinh", "ra_kip", "nhay", "nem", "da", None) or self.lech is not None:
            return h
        san = self.san
        def truot(huong): return self._truot_tia(x, y, v, giu, huong)
        g = truot(h)
        if g is None and (not self.dno.get("quet_chung", True) or self._mot_quet(x, y, v, giu, h)): return h            # SỬA SAU SOI 2 #1 (22/12): phím cuối gần tia, MỌI làn (không chỉ mot_cot): nhả phím cũ ở mọi mốc + giữ hết nhịp + trôi < 316
        qua = len(duong) > 1 or duong[0][0] != i0
        if g is None:                                                        # (lấy ý patch Codex) không trượt mà quét vẫn chạm tia: ĐỨNG, đảo lại, rồi trục kia
            # SỬA BỘ LỌC 1430 (22/12): đứng TRƯỚC đảo. Đảo trước thì đẩy qua lại: 060434 giây 23,9-25,1 (ô 162, nhặt / farm) đảo trái / phải mỗi 70 ms suốt 1,1 s,
            # 060434 giây 150,99 đảo lên thay vì đứng chờ tia ô dưới tắt; quỹ đạo lệch -> hết đường về sau (bộ lọc 1430). Đứng cũng phải qua trượt + quét + duyet_di như cũ.
            dau = di_dung.NGUOC[h] if h is not None else di_dung.NGUOC[giu] if giu is not None else None
            lui = ([None] if h is not None else []) + [dau] + [k for k in (0, 1, 2, 3) if k != h and k != dau]
        else:
            lui = [di_dung.NGUOC[g], di_dung.NGUOC[h]]                       # ưu tiên về tâm ngược chiều trượt nếu còn kịp hẹn
        if self.kh:
            # Chỉ đổi ưu tiên giữa hai hướng tránh. Không chạy về phía trượt để kịp giờ.
            han = self.kh["tha"] + self.tsp["vong"]["tre_nhat"]
            lui = sorted(lui, key=lambda u: max(0, self._diem_gio_tha(duong, i0, x, y, v, giu, u) - han))
        for ve in (*lui, g) if g is not None else lui:
            if truot(ve) is None and (not self.dno.get("quet_chung", True) or self._mot_quet(x, y, v, giu, ve)) and self.cua.duyet_di(x, y, ve, san, qua)[0]:
                self.cua.tren_duong = False
                self._dnc_ghi(None, False, i0, "lich_no" if g is not None else "mot_quet")
                self._dnc_dc = True
                return ve
        return h

    def _huong_diem(self, duong, i0, x, y, v, giu):
        """Thay _huong_nc khi bật nua_o.diem_nua_o. Đường theo ô, việc, đích, cửa: như cũ; chỉ đổi ĐIỂM NHẮM trong ô (trả None = trục đó về tâm như cũ, _huong0 đi tiếp cách cũ).
        Khác _huong_nc: (1) mọi việc đi bình thường, kể cả đi TỚI ô nối khi đang có vòng (dno.co_vong); (2) xét dno.nhin ô trước mặt, riêng cột bên có tia phải trống cả quãng;
        (3) đường hàng không bỏ chỉ vì hàng dưới còn đợt tia ở xa (lan_ngang_diem); (4) px được đi thêm như _huong_nc (2 px; việc dno.thong_tha lúc sạch, ngoài farm: dnc.tra_thong_tha), tức đường không dài ra;
        (5) đứng chờ ở điểm nửa ô với các việc dno.dung_viec; (6) món cần nhặt: chỉ trục ngang về tâm (lệch xuống <= 12 px vẫn nhặt: SO_DO M). Mọi thước / quãng trôi / trượt / thoát dùng lại của _huong_nc."""
        c = self.dnc; dm = self.dno; san = self.san; now = self.now; viec, dich = self.dang; cua = self.cua; nl = cua.nl
        if viec in ("day", "khoan", "cham", "dinh", "ra_kip", "nhay", "nem", "da", None) or self.lech is not None: return self._dnc_ghi(None, False, i0, "", "lech" if self.lech is not None else "viec_loai")      # VÒNG 3: lối im lặng có tên (pro_duong_lang)
        ngoai = san.luoi.count("2") <= c["farm_thung"]                        # GÓI 1 (22/12 tối): bốn luật chỉ ngoài pha farm; mỗi luật cần công tắc nền của nó
        gt = ngoai and all(dm.get(k) for k in ("gio_than", "ca_duong", "tia_that")); hen = ngoai and bool(dm.get("hen_khi_noi") and dm.get("vong_mem")) and not dm["co_vong"]
        if ngoai and dm.get("khe_hang_11"): c = {**c, "dy": [dm["dy_khe"]]}
        kh = self.kh; ve_noi = dm["ve_noi"] if not self._g2("tha_khe") else 0.0      # tha_khe: tới sát giờ bấm vẫn chạy trên khe (còn kịp giờ hay không do _tra_vong quyết)
        if hen and kh and not self._hen_lai(duong, i0, x, y, v, giu): kh = None; self._khe_hen = True      # LUẬT 5: hẹn xa không lái thân
        vm = bool(dm.get("vong_mem")) and not dm["co_vong"]                   # ĐIỀU 2 (nới luật 22/12): có vòng vẫn nhắm nửa ô, mềm theo giờ bấm (_tra_vong)
        cd = bool(dm.get("ca_duong"))                                        # ĐIỀU 1 (A, 22/12 ~10:35): chọn làn theo cả đường
        if cd: self._do_chuyen(duong, i0, x, y)
        if kh and (not (dm["co_vong"] or vm) or kh.get("o") == i0 or kh.get("tha", MAI) - now < ve_noi):      # canh bấm trong ô nối (_dat_vong), sắp tới giờ bấm (về đúng tư thế cũ), hoặc tắt co_vong: như cũ
            return self._dnc_ghi(None, False, i0, "co_vong")
        farm = san.luoi.count("2") > c["farm_thung"]
        if farm and not c["farm"]: return self._dnc_ghi(None, False, i0, "", "farm_tat")
        cho = {z[0] for z in cua.cho}; sach = san.sach_diem(x, y, now); cx, cy = tam_px(i0); ex, ey = x - cx, y - cy; tt = self._dnc_tt
        px, py = (x + VEC[giu][0] * v * c["tre"], y + VEC[giu][1] * v * c["tre"]) if giu is not None else (x, y)
        if cd: tra = c["tra"] if farm else dm["tra_luon"] if sach else self._tra_ban(dich, v)      # ngoài farm: còn tốn vẫn đi (ô chưa sạch: trong phần dư của đường); farm: chỉ khi không tốn (điều 4)
        elif dm["luon"]: tra = dm["tra_luon"] if not farm and sach and (dm["luon_viec"] is None or viec in dm["luon_viec"]) else c["tra"]      # VÒNG 2 (người dùng: "gần như cả trận"): ngoài pha farm, đứng chỗ sạch thì luôn nhắm điểm nửa ô, chịu tốn px
        else: tra = c["tra_thong_tha"] if viec in dm["thong_tha"] and not farm and sach else c["tra"]
        mot = dm if dm.get("mot_cot") else None                               # ĐIỀU 3 (nới luật 22/12): tia chỉ ở cột mình thì giữ đường ở lệch mot_dx
        tg = dm if dm.get("tia_that") else None; nhin = 2 if dm.get("het_gan") or gt and dm.get("het_gan") is None else int(dm["nhin"]); g1 = dm if gt else None      # VÒNG 3: lịch nổ theo giờ (việc 3); làn chỉ đòi trống tới ô kế (việc 4)
        tra_tu = tra                                                         # px được tốn khi không có vòng: để biết lần bỏ nào là vì giờ nối ("noi_giua")
        if kh and vm:
            tra = self._tra_vong(duong, i0, x, y, v, tra, giu)
            if tra is None: return self._dnc_ghi(None, False, i0, "noi_giua")      # SỬA SAU SOI 2 #3: không kịp hộp bấm (tính trôi khi rẽ) -> giữa ô như cũ
        def truot(h):
            if di_dung.truot(san, x, y, h, now) is not None: return True
            if giu is None or giu == h: return False
            a, b = di_dung.diem_truot(san, x, y, giu, v * c["tre_p95"], now)
            return di_dung.truot(san, a, b, h, now) is not None
        on_cot = giu in (2, 3) and (c["dx_giu"][0] <= abs(ex) <= c["dx_giu"][1] or mot is not None and mot["mot_dx"] - mot["mot_tol"] <= abs(ex) < O_PX / 2)
        chan_vao = "toc_doi" if now - self._toc_cu[1] < c["toc_on"] else "may_ban" if self.dt_mau > c["nhip_dai"] else ""
        i, t, roi = duong[0]
        if i == i0 and (len(duong) == 1 or roi - t > 0.03):                    # ---- đứng chờ: luon chỉ áp khi đi
            dv = viec in dm["dung_viec"] or cd and not farm and viec not in dm["dung_khong"]      # ĐIỀU 1 (A): đứng sẵn trên làn với mọi việc ngoài pha farm (không về tâm giữa hai việc)
            if not c["dung"] or not dv or not sach: return self._dnc_ghi(None, False, i0, "", "dung_tat" if not c["dung"] else "dung_viec" if not dv else "dung_ban")      # VÒNG 3: dung_ban = ô đang đứng chưa sạch
            if chan_vao and not on_cot: return self._dnc_ghi(None, False, i0, chan_vao)
            X, s, ly = duong_nc.diem_dung(san, c, nl, x, y, i0, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, giu, thu_bit=True, mot=mot, ca=cd, tg=tg, gt=g1)
            if X is None: return self._dnc_ghi(None, False, i0, ly)
            tren = c["dx_giu"][0] <= ex * s <= c["dx_giu"][1] if ly != "mot_cot" else mot["mot_dx"] - mot["mot_tol"] <= ex * s < O_PX / 2
            if chan_vao and not tren: return self._dnc_ghi(None, False, i0, chan_vao)
            k = self._dnc_can(X - x, X - px, tren, VEC[giu][0] if giu is not None else 0, c["dx_vao"])
            # Nếu bấm tiếp tới mẫu sau, khi nhả vẫn còn trôi theo phím căn.
            den_phanh = v * (self.dt_mau + c["tre_p95"])
            phanh = False
            if k and k * ex >= 0 and k * ex + den_phanh >= O_PX / 2:
                # Cắt ngay phím ngang. Nếu còn trong hộp đặt và trôi hết vẫn
                # cùng ô thì lắc dọc luôn, tránh đảo ngang rồi phải căn lại.
                if abs(ex) + max(v * c["tre_p95"], self.ts["bien_space"]) < O_PX / 2:
                    k = 0
                    # Tính đủ đến khi thân thật về trong một quãng trôi quanh tâm.
                    phanh = abs(ey) > v * c["tre"]
                else:
                    if ly == "mot_cot" and not self._mot_quet(x, y, v, giu, 1 if ex > 0 else 0): return self._dnc_ghi(None, False, i0, "mot_quet")      # sửa sau soi 1 #1: quét phím cuối
                    self._dnc_ghi(None, False, i0, "sat_ranh")
                    self._dnc_dc = True
                    return 1 if ex > 0 else 0
            a, b = c["dung_y"]; e = py - cy
            if k: h = 0 if k > 0 else 1
            elif giu == 3: h = 2 if e < a else 3
            elif giu == 2: h = 3 if e > b else 2
            else: h = 3 if e > (a + b) / 2 else 2
            if not k and abs(ey) + den_phanh >= O_PX / 2:
                h = 2 if ey < 0 else 3
            if truot(h): return self._dnc_ghi(None, False, i0, "het_lan")
            if ly == "mot_cot":
                if not self._mot_quet(x, y, v, giu, h): return self._dnc_ghi(None, False, i0, "mot_quet")      # sửa sau soi 1 #1: dải lắc cũ không gồm quãng sau phanh; phím cuối giữ hết nhịp + trôi phải dưới 316, không thì như tắt mot_cot
                self._ghi_mot(i0, s, viec, ex)
            cua.tren_duong = tren; self._dnc_ghi(("cot", s), tren, i0, ""); self._dnc_dc = bool(k) or phanh
            return h
        q = duong_nc.chay(duong, i0)
        if q is None: return self._dnc_ghi(None, False, i0, "", "khong_quang")
        truc, buoc, o, sau = q; o_day = o                                    # làn bên / dưới chỉ đòi trống ở dno.nhin ô đầu (lan_doc_diem / lan_ngang_diem); lịch nổ quét cả quãng
        if (not dm["co_vong"] and viec == "cho" and i0 in cho and not sach
                and len(o) == 2 and sau is not None and dich in self.kq.sach):
            # Vừa thả, phải rẽ ngay ở ô kế. San tính bước sau từ tâm ô rẽ,
            # nhưng bước đầu có thể giữ lệch tới lech_re về phía NGƯỢC lối ra.
            # Nếu quãng thiếu đó ăn hết dư, căn về tâm khi cửa còn cho phép.
            re = next((h for h, j in BEN[o[1]] if j == sau), None)
            if re is not None and re // 2 != truc:
                thieu = -ex * VEC[re][0] - ey * VEC[re][1]
                if (thieu > v * c["tre"] and min(thieu, self.ts["lech_re"]) > v * self.kq.du(dich)
                        and not truot(re) and cua.duyet_di(x, y, re, san, True)[0]):
                    self._dnc_ghi(None, False, i0, "di_vong")
                    self._dnc_dc = True
                    return re
        if not c["doc" if truc else "ngang"]: return self._dnc_ghi(None, False, i0, "", "truc_tat")
        if not duong_nc.mo(san, cho, o[1]):                                  # bom vừa bịt ô tới: như _huong_nc
            self._dnc_ghi(None, False, i0, "het_lan")
            h = chon_huong(self.ts, v, x, y, o[1], giu)
            g = di_dung.truot(san, x, y, h, now)
            if g is None: return None
            for ve in (di_dung.NGUOC[g], di_dung.NGUOC[h]):
                if not truot(ve):
                    self._dnc_dc = True
                    return ve
            return None
        if len(o_day) < 3 and not cd: tra = tra_tu = c["tra"]                 # quãng chỉ 1 ô: không đáng tốn thêm px (ĐIỀU 1 A: px tính trên cả đường nên bỏ luật này)
        noi = "noi_giua" if kh and vm else "di_vong"                     # ĐIỀU 2: bỏ nửa ô vì giờ nối thì ghi riêng
        def bo(ly):
            if ly == "phim_chay" and self._khe_mong: ly = "du_mong"
            return self._dnc_ghi(None, False, i0, noi if ly == "di_vong" and noi != ly and tra < tra_tu - 1e-6 else ly)
        px_f = None
        if cd:                                                               # ĐIỀU 1 (A): px đi thêm của CẢ ĐƯỜNG so với đi giữa ô cả đường (duong_nc.px_ca_duong)
            giua, f_px = duong_nc.bang_px(san, cho, c, duong, i0, x, y, c["dy"][:1])      # bảng làn dựng 1 lần / nhịp (nhịp dài thì não sang chế độ nhẹ: bỏ quét đòn, Phi tiêu)
            px_f = lambda L: f_px(L) - giua
        def tre_re(k, lech, can, doc, h):
            # Khi đã có hẹn nối, đừng tiếp tục căn qua tâm nếu đến lúc rẽ.
            # them_px có thể bằng 0 nhờ bù ở cuối quãng, nhưng ô đầu vẫn tới trễ.
            if not (kh or cd and viec in dm["tre_viec"]) or not k or k * lech >= 0: return False      # ca_duong: việc có hẹn giờ (múa / nối) căn qua tâm làm trễ ô đầu thì cũng không (cảnh 232433 giây 94,94 hết đường); lượt 3: chỉ dno.tre_viec
            toi = duong[0 if i != i0 else 1][1]
            return (toi > now and abs(can) + abs(doc) > (toi - now) * v
                    and chon_huong(self.ts, v, x, y, o[1], giu) == h)
        if truc:                                                             # ---- chạy DỌC: lệch ngang (đường cột)
            if any(k in self.do_can for k in o[1:]) or viec == "nhat" and dich in o: return self._dnc_ghi(None, False, i0, "lay_mon")      # lệch ngang 15-21 px mới 2 mẫu nhặt (SO_DO M): ô có món thì trục ngang về tâm
            hy = 2 if buoc > 0 else 3
            if chan_vao and not on_cot: return self._dnc_ghi(None, False, i0, chan_vao)
            thu = (lambda X, s, tr, o_khe=False: self._thu_khe(x, y, v, giu, hy if tr else 0 if X > x else 1, 0.0 if tr or o_khe else abs(X - x), sach, dich)) if gt else None      # LUẬT 3 + 4
            X, s, ly = duong_nc.lan_doc_diem(san, c, nl, x, y, v, o, sau, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, self.ts["lech_re"], giu, nhin, mot=mot, px_f=px_f, tg=tg, gt=g1, thu=thu)
            if X is None:
                s = (1 if ex > 0 else -1) if c["dx_giu"][0] <= abs(ex) <= c["dx_giu"][1] else 0
                ben = [k + s for k in o[:3]] + [i0 + COT + s]
                if (c["thoat"] and ly in ("lich_no", "hai_tia", "di_vong") and on_cot and 0 <= i0 % COT + s < COT
                        and all(duong_nc.mo(san, cho, k + s) for k in o) and not truot(hy)
                        and not duong_nc._tia(san, ben, now, now + 2 * O_PX / max(v, 60.0) + c["xa"])
                        and duong_nc.thoat_doc(san, c, nl, x, y, o, v, giu, hy, now)):
                    cua.tren_duong = True; self._dnc_ghi(("cot", s), True, i0, ""); return hy
                return bo(ly)
            mc = ly == "mot_cot"
            tren = (c["dx_giu"][0] <= ex * s <= c["dx_giu"][1] or mot is not None and c["dx_giu"][1] < ex * s < O_PX / 2) if not mc else mot["mot_dx"] - mot["mot_tol"] <= ex * s < O_PX / 2      # ĐIỀU 3: đã nhích ra 19-20 px thì coi như trên đường, không căn ngược về 17 (về phía cột có tia)
            if chan_vao and not tren: return self._dnc_ghi(None, False, i0, chan_vao)
            if giu is not None and VEC[giu][0] == s and not mc: X -= s * c["ra_bot"]      # ĐIỀU 3: trôi RA ngoài chỉ bớt chồng với tia cột mình, không nhắm gần lại
            k = self._dnc_can(X - x, X - px, tren, VEC[giu][0] if giu is not None else 0, c["dx_vao"], cd or (giu is None or dm["luon"]) and tra > c["tra"] or abs(X - x) <= c["sua"] or mc)      # luon: được bấm căn giữa quãng; ca_duong: luôn được (px đã tính trên cả đường, gồm phần căn)
            if tre_re(k, ex, X - x, tam_px(o[1])[1] - y, hy): return self._dnc_ghi(None, False, i0, noi)
            if k is None: return self._dnc_ghi(None, False, i0, "dang_chay", "dang_chay_doc")
            h = hy if not k else 0 if k > 0 else 1
            if truot(h): return self._dnc_ghi(None, False, i0, "het_lan")
            if mc and not self._mot_quet(x, y, v, giu, h): return bo("mot_quet")      # sửa sau soi 1 #1: phím cuối giữ hết nhịp + trôi
            if mc: self._ghi_mot(i0, s, viec, ex)
            if px_f is not None: self._ke_chuyen(px_f(X if mc else cx + s * c["dx"]))
            cua.tren_duong = tren; self._dnc_ghi(("cot", s), tren, i0, ""); self._dnc_dc = bool(k)
            return h
        # ---- chạy NGANG: lệch xuống (đường hàng)
        dy_cu = tt[1] if tt and tt[0] == "hang" else None
        if now - self._toc_cu[1] < c["toc_on"]: return self._dnc_ghi(None, False, i0, "toc_doi")
        if dy_cu is None and self.dt_mau > c["nhip_dai"]: return self._dnc_ghi(None, False, i0, "may_ban")
        hx = 0 if buoc > 0 else 1
        thu = (lambda Y, d, tr, o_khe=False: self._thu_khe(x, y, v, giu, hx if tr else 2 if Y > y else 3, 0.0 if tr or o_khe else abs(Y - y), sach, dich)) if gt else None
        Y, d, ly, xa = duong_nc.lan_ngang_diem(san, c, dm, nl, x, y, v, o, sau, now, cho, tra, dy_cu, self.ts["lech_re"], giu, px_f=px_f, mot=mot, nhin=nhin, tg=tg, gt=g1, thu=thu)
        if Y is None: return bo(ly)
        tren = dm["dy_san_giu"][0] <= y - cy <= dm["dy_san_giu"][1] if xa else abs(y - Y) <= c["dy_giu"]
        k = self._dnc_can(Y - y, Y - py, tren, VEC[giu][1] if giu is not None else 0, c["dy_vao"], cd or (giu is None or dm["luon"]) and tra > c["tra"] or abs(Y - y) <= c["sua"])
        if tre_re(k, ey, Y - y, tam_px(o[1])[0] - x, hx): return self._dnc_ghi(None, False, i0, noi)
        if k is None: return self._dnc_ghi(None, False, i0, "dang_chay", "dang_chay_ngang")
        if k > 0 and abs(ex) > 4.0 and not duong_nc.mo(san, cho, i0 + COT + (1 if ex > 0 else -1)): k = 0
        h = hx if not k else 2 if k > 0 else 3
        if truot(h): return self._dnc_ghi(None, False, i0, "het_lan")
        if ly == "mot_hang":
            if not self._mot_quet(x, y, v, giu, h): return bo("mot_quet")      # sửa sau soi 1 #1: phím cuối giữ hết nhịp + trôi
            self._ghi_mot(i0, 0, viec, ey)
        if px_f is not None: self._ke_chuyen(px_f(Y))
        self._dnc_ghi(("hang", d), tren, i0, ""); self._dnc_dc = bool(k)
        return h

    # ---- NỚI LUẬT NỬA Ô sau lô 21 (người dùng 22/12/2026 ~09:15 + ~10:35 (A), CHOT mục 4; số: duong_nc.DNO ca_duong / vong_mem / mot_cot) ----
    _mot_ghi = None; _chuyen = None
    def _tra_ban(self, dich, v):
        """ĐIỀU 1, ô đang đứng CHƯA sạch: px được đi thêm = phần dư của đường tới đích (kq.du) trừ px_du giây, đổi ra px theo tốc; trong [dnc.tra, tra_luon]"""
        c, dm, kq = self.dnc, self.dno, self.kq
        if kq is None or dich is None or dich not in kq.sach: return c["tra"]
        return max(c["tra"], min(dm["tra_luon"], (kq.du(dich) - dm["px_du"]) * v))

    def _tra_vong(self, duong, i0, x, y, v, tra, giu):
        """ĐIỀU 2, đang có vòng nối: px được đi thêm sao cho vẫn tới HỘP BẤM của ô nối trước giờ bấm (kh.tha) noi_du giây -> px | None (không kịp: đi giữa ô như cũ, kể cả làn tốn 0 px).
        SỬA SAU SOI 2 #3 (22/12; ca soi: ô 67 -> 158 quá hạn 39 ms, đổi hướng 4 -> 29 lần): giờ tới = giờ trên đường theo ô tới tâm ô nối, trừ quãng từ mép hộp bấm
        (O_PX/2 - bien_space) tới tâm, CỘNG mỗi lần đổi trục (rẽ giữa các quãng, phím đang giữ khác trục quãng đầu, vào làn + ra làn) 2 x tre_p95 (trôi quá rồi căn ngược lại).
        Ô nối không nằm trên đường (việc xen giữa): cộng số bước sẵn có của vòng (như _diem_gio_tha) và thêm 1 lần rẽ; không biết số bước: None.
        (ý lấy từ patch Codex dở; bỏ phần dò nút kq.moi_nut của patch: khó soát, không cần cho hạn)"""
        toi = self._gio_hop(duong, i0, x, y, v, giu)
        if toi is None: return None
        du = self.kh.get("tha", MAI) - toi - self.dno["noi_du"]
        return min(tra, du * max(v, 60.0)) if du > 0 else None

    def _gio_hop(self, duong, i0, x, y, v, giu, rl=None):
        """giờ tới hộp bấm của ô nối theo đường đang đi, gồm rẽ + trôi (công thức ở _tra_vong) | None: không biết. rl = số lần đổi trục vì vào + ra làn (None: dno.re_lan; 0 = đi giữa ô)"""
        kh, c = self.kh, self.dnc; o = kh.get("o"); v = max(v, 60.0)
        k = next((k for k, z in enumerate(duong) if z[0] == o), None)
        if k is not None: t = duong[k][1]; dd = duong[:k + 1]; them = 0
        else:
            b = kh.get("buoc", {}).get(duong[-1][0])
            if b is None: return None
            t = duong[-1][1] + b * O_PX / v; dd = duong; them = 1
        qs = duong_nc.quang_duong(dd, i0)
        rl = self.dno.get("re_lan", 2) if rl is None else rl
        if rl and qs:                                                        # SỬA BỘ LỌC 1430: thân ĐÃ ở trên làn của quãng đầu (dọc: lệch ngang >= dx_giu[0]; ngang: lệch xuống >= dy_san_giu[0]) thì không tính lần "vào làn"
            cx, cy = tam_px(i0)                                              # (cảnh 232433 giây 92,69: đang ở +19 vẫn bị tính vào làn -> noi_giua, rẽ về tâm; quỹ đạo lệch -> hết đường 94,94)
            if (abs(x - cx) >= c["dx_giu"][0] if qs[0][0] == 1 else y - cy >= self.dno["dy_san_giu"][0]): rl -= 1
        re = max(0, len(qs) - 1) + them + (1 if qs and giu is not None and (giu < 2) != (qs[0][0] == 0) else 0) + rl
        return max(self.now, t - (O_PX / 2 - self.tsp["bien_space"]) / v) + re * 2 * c["tre_p95"]

    # ---- GÓI 1 TƯ DUY NỬA Ô (22/12/2026 tối; luật + số: duong_nc.DNO gio_than / hen_khi_noi / khe_hang_11 / duong_co_khe) ----
    _khe_hen = False; _khe_t = None; _khe_so = None; _khe_ly = ""; _khe_doi = None; _khe_mong = False
    def _thu_khe(self, x, y, v, giu, h, can, sach, dich):
        """LUẬT 3 + 4 cho một khe định chọn: phải căn `can` px (0 = đang ở trên khe) mà ô đang đứng chưa sạch thì dư của đường phải >= giờ căn + du_vao; phím h phải qua thước phím của chỗ bấm -> bool"""
        self._khe_mong = False
        if can > 0 and not sach:
            # dư = nhỏ hơn của dư đường và giờ còn lại của Ô ĐANG ĐỨNG: thân thấp >= 9 px thì San tính thân ở ô dưới, dư đường nhảy lên 2,2 s dù ô mình cháy sau 0,12 s (152905 giây 94,96: căn ngang phí ~100 ms rồi bí 95,21)
            kq = self.kq; du = kq.du(dich) if kq is not None and dich in kq.sach else 0.0
            du = min([du] + [a - self.now for a, b in self.san.khoang[o_cua(x, y)] if b > self.now])
            self._khe_mong = du < can / max(v, 60.0) + self.dno["du_vao"]
        return not self._khe_mong and self._phim_duoc(x, y, v, giu, h)

    def _hen_lai(self, duong, i0, x, y, v, giu):
        """LUẬT 5: hẹn nối có được lái thân nhịp này không. Có khi: việc "noi" / đích là ô nối / đang ở ô nối lúc còn < ve_noi giây; đã bấm quả 1; sắp đến hạn = đi khe có thể trễ (dư < hen_du) MÀ đi giữa ô còn kịp.
        Không khi: hẹn còn xa, hoặc theo đường đang đi thì đi giữa ô cũng quá giờ bấm muộn nhất (về giữa không cứu được hẹn; đo 22/12: ~45 % số nhịp có hẹn là như vậy)"""
        kh = self.kh; dm = self.dno; o = kh.get("o"); con = kh.get("tha", self.now) - self.now
        if self.dang[0] == "noi" or self.dang[1] == o or kh.get("k", 0) or i0 == o and con < dm["ve_noi"]: return True
        toi = self._gio_hop(duong, i0, x, y, v, giu)
        if toi is None: return False                                          # không biết đường tới ô nối (xa hơn 10 bước)
        if self._gio_hop(duong, i0, x, y, v, giu, 0) > self.now + con + self.tsp["vong"]["tre_nhat"]: return False      # lac quan cho đi giữa ô (không trừ noi_du), dè dặt cho đi khe
        return self.now + con - toi - dm["noi_du"] < dm["hen_du"]

    def _doi_duong(self, duong, i0, x, y, giu):
        """LUẬT 6: đổi sang đường cùng số bước có khe (duong_nc.duong_co_khe). Chỉ khi chỗ đang đứng sạch hoặc đường còn dư >= du_vao giây. Ghi pro_duong_doi (mỗi đích tối đa 1 lần / ghi_cach giây)"""
        dm, san = self.dno, self.san; viec, dich = self.dang
        if viec not in ("cho", "mua", "noi", "nhat", "farm", "don") or self.lech is not None or self._tru_o or len(duong) < 2 or san.luoi.count("2") > self.dnc["farm_thung"]: return duong
        if self.kh and (viec == "noi" or dich == self.kh.get("o") or self.kh.get("k", 0)): return duong      # đang đi nối: thêm chỗ rẽ là trễ giờ bấm, giữ đường cũ
        if not san.sach_diem(x, y, self.now) and not (dich in self.kq.sach and self.kq.du(dich) >= dm["du_vao"]): return duong
        r = duong_nc.duong_co_khe(san, {z[0] for z in self.cua.cho}, list(duong), i0, giu, self.now, dm["duong_toi_da"])
        if r is None: return duong
        if self._khe_doi is None or self._khe_doi[0] != dich or not 0.0 <= self.now - self._khe_doi[1] < self.dnc["ghi_cach"]:
            self._khe_doi = (dich, self.now); self.sk("pro_duong_doi", gio=round(self.ban.mau.gio, 2), o=i0, dich=dich, viec=viec, hep=(r[1], r[2]), cu=[z[0] for z in duong][:8], moi=[z[0] for z in r[0]][:8])
        return r[0]

    def _khe_dem(self):
        """ĐO gói 1: cộng giây theo lý do của nhịp trước (tren / vao / het_lan / hai_tia / lich_no / du_mong / phim_chay / noi_giua...; "hen" = giây có hẹn nối mà không để nó lái thân),
        mỗi 10 s ghi pro_khe_giay (chỉ pha đánh). Không đổi quyết định"""
        now = self.now; t = self._khe_t; dm = self.dno; so = self._khe_so
        if so is None or t is None or now < t: so = self._khe_so = {"t": now}
        elif self._khe_ly:
            d = min(now - t, 0.1); so[self._khe_ly] = so.get(self._khe_ly, 0.0) + d
            if self._khe_hen: so["hen"] = so.get("hen", 0.0) + d
        self._khe_t = now; self._khe_hen = False; self._khe_ly = ""
        if now - so["t"] >= 10.0:
            if len(so) > 1 and any(dm.get(k) for k in ("gio_than", "hen_khi_noi", "khe_hang_11", "duong_co_khe")):
                self.sk("pro_khe_giay", gio=round(self.ban.mau.gio, 2), **{k: round(z, 2) for k, z in so.items() if k != "t"})
            self._khe_so = {"t": now}

    def _mot_quet(self, x, y, v, giu, h):
        """PHÍM CUỐI h gần tia (sửa sau soi 1 #1; SOI 2 #1: mọi làn, gọi ở _diem_chot_huong + nhịp nhẹ, không chỉ mot_cot): nhả phím cũ ở mọi mốc trong quãng trôi,
        giữ tới hết nhịp (dài nhất của dt_mau, dnc.nhip_dai) + trôi tre_p95, tốc cao nhất dno.toc_quet: chồng tia < 316 (duong_nc.quet_phim) -> True"""
        c = self.dnc
        return duong_nc.quet_phim(self.san, c, self.cua.nl, self.dno, x, y, v, giu, h, self.now, max(self.dt_mau, c["nhip_dai"]))[0]

    def _ghi_mot(self, i0, s, viec, ex):
        """ĐIỀU 3: ghi pro_duong_mot_cot (giữ đường cột ở lệch mot_dx cho tia cột mình qua), mỗi ô tối đa 1 lần / dnc.ghi_cach giây"""
        if self._mot_ghi is None: self._mot_ghi = {}
        now = self.now
        if 0.0 <= now - self._mot_ghi.get(i0, -9.0) < self.dnc["ghi_cach"]: return      # giờ lùi (trận mới; xoa() không xoá dict này) thì ghi lại
        if len(self._mot_ghi) > 64: self._mot_ghi = {a: b for a, b in self._mot_ghi.items() if 0.0 <= now - b < self.dnc["ghi_cach"]}
        self._mot_ghi[i0] = now; self.sk("pro_duong_mot_cot", gio=round(self.ban.mau.gio, 2), o=i0, phia=s, viec=viec, px=round(ex, 1))

    def _do_chuyen(self, duong, i0, x, y):
        """ĐIỀU 1 (A), ĐO: mỗi CHUYẾN (cùng việc + đích) ghi pro_duong_px lúc tới đích: giua = px đi giữa ô cả đường tính từ chỗ lúc bắt đầu chuyến,
        di = px thân THẬT đã đi (cộng |dx| + |dy| giữa các nhịp não gọi), them = di - giua, ke = px đi thêm não tính lúc chọn làn đầu tiên của chuyến (None = chưa chọn làn).
        Chuyến bỏ dở (đổi việc / đích trước khi tới) không ghi."""
        k = self.dang; z = self._chuyen; now = self.now
        if z is not None and (z["k"] != k or now < z["t"]): z = None
        if z is None:
            # SỬA SAU SOI 2 #3b (lấy từ patch Codex): đo CÙNG MỐC. giua = đi giữa ô cả đường (mọi quãng) tới MÉP ô đích (tâm - nửa ô), di = px thật tới lúc thân cắt mép ô đích
            # (nội suy trong nhịp cắt mép). Trước: giua tới TÂM, di tới mép -> lô 22 có 180 / 193 chuyến múa báo âm.
            giua = duong_nc.bang_px(self.san, {q[0] for q in self.cua.cho}, self.dnc, duong, i0, x, y, self.dnc["dy"][:1], toi_da=None)[0]
            giua = max(0.0, giua - O_PX / 2)
            self._chuyen = z = {"k": k, "t": now, "giua": giua, "di": 0.0, "p": (x, y), "ke": None}
        a, b = z["p"]; phan = 1.0
        if i0 == k[1] and z["giua"] > 0:
            cx, cy = tam_px(i0)
            phan = max(((abs(p - tam) - O_PX / 2) / abs(q - p) for p, q, tam in ((a, x, cx), (b, y, cy)) if p != q and abs(p - tam) >= O_PX / 2), default=0.0)
        z["di"] += phan * (abs(x - a) + abs(y - b)); z["p"] = (x, y); z["t"] = now
        if i0 == k[1] and z["giua"] > 0:
            self.sk("pro_duong_px", gio=round(self.ban.mau.gio, 2), viec=k[0], o=k[1], giua=round(z["giua"], 1), di=round(z["di"], 1), them=round(z["di"] - z["giua"], 1), ke=z["ke"])
            z["giua"] = 0.0                                                   # đã ghi; còn đứng ở đích thì không ghi lại

    def _ke_chuyen(self, px):
        z = self._chuyen
        if z is not None and z["ke"] is None and z["k"] == self.dang: z["ke"] = round(px, 1)

    # ---- CHỖ TRÚ NỬA Ô (người dùng 22/12/2026 ~06:20: "nó sẽ né bom khác hơn 1 tý vì giờ ô an toàn sẽ nhiều hơn nếu move nửa ô"; công tắc nua_o.dno.tru) ----
    # VÒNG SỬA 22/12 (soi 20261222_diem_nua_o_soi1.md #9, #10): (1) chỉ SÂN CHÍNH có chỗ trú (sân thử thả / thử bịt / cửa đặt không: không nâng dư cửa thả);
    # (2) kq của nhịp có chỗ trú, nhưng _chon RÚT nó ra trước khi chọn việc, chọn xong mới xét: chỉ thay việc NÉ ("cho") khi chỗ trú tới sớm hơn rõ (tru_som), đang trú ở đó, hoặc ngoài nó hết lối;
    # (3) lái theo ĐÚNG nút trú (_la_tru), không theo số ô; (4) duyệt đường tới gồm quãng TRÔI theo phím đang giữ (dnc.tre_p95) và vùng ĐỨNG (lắc dọc, trôi khi tới nơi) qua thước nua_o
    # với MỌI đợt tia đã biết trên các ô thân có thể chạm (đứng tới hết tia); (5) cửa duyet_di bác "het_duong_lui" mà từ chỗ sắp tới vẫn tới được chỗ trú đã chọn thì cho (không bị đẩy đi qua lại).
    _tru_o = {}; _t_ghi_tru = -9.0; _tru_chon = None; _tru_dang = None
    def _boc_tru(self):
        """sân CHÍNH mỗi nhịp (cua.moi_nhip) đổi sang lớp có tim2() thêm chỗ trú nửa ô; cửa duyet_di của thể hiện này được bọc (_duyet_di_tru). Không sửa nao/ hay cua_pro.py"""
        cua = self.cua; goc_moi, goc_di = cua.moi_nhip, cua.duyet_di
        def moi_nhip(ban, tam, now):
            san = goc_moi(ban, tam, now)
            if san is cua.san: san.__class__ = _lop_tru(type(san)); san._tru = self._them_tru
            return san
        def duyet_di(x, y, h, san=None, qua=False):
            r = goc_di(x, y, h, san, qua)
            return r if r[0] or self._tru_chon is None else self._duyet_di_tru(x, y, h, san, r)
        cua.moi_nhip = moi_nhip; cua.duyet_di = duyet_di

    def _tim_tru(self, san, x, y, now, giu):
        """CHỖ TRÚ NỬA Ô tới được từ (x, y) lúc now khi đang giữ phím giu -> [bản ghi] xếp theo giờ tới. Ô i = ô đang đứng hoặc 4 ô kề, CHƯA sạch (có lịch tia), đợt tia đầu tới trong tru_xa giây;
        ô dưới d sạch hẳn, đi được, không bom. P = (tâm x, tâm y + tru_dy): thân lệch xuống, trên ô i chỉ còn 32 x 4 = 128 px². Phải qua HẾT:
          - VÙNG ĐỨNG R = x trong P ± (trôi + 1,5), y từ P - 1 tới P + 2 x trôi + tru_lac (tới nơi còn trôi theo đà, rồi lắc dọc: _huong_tru): thân không nới chỉ chạm ô đi được;
            thước nua_o.dinh (256 ở điểm, 316 khi xê dịch sai số theo tốc) ở mọi mốc đổi độ dốc của R (duong_nc._moc) với MỌI đợt tia đã biết của các ô thân (nới sai số) có thể chạm -> đứng tới hết tia;
          - ĐƯỜNG TỚI: thân còn trôi theo phím đang giữ trôi = v x dnc.tre_p95 px (p95 9,1 px ở tốc 10; vật cản chặn thì dừng như cua.diem_toi), rồi chữ L (dọc trước / ngang trước) tới P,
            San.doan (cùng luật diện tích + biên + lịch nổ của mọi đường khác) không chạm; chạy ngang ở lệch xuống thì cả đường lệch thêm trôi px cũng phải không chạm;
          - không máy nào cách P dưới tru_may px (máy thả 1 quả ở hàng dưới là hết chỗ trú)"""
        if self._tron():                                                     # GÓI 2 (vong.tron_diem): đang trốn cụm vừa nối thì dùng đúng phép hỏi điểm trú của cửa thả (cua_pro.diem_tru): cửa hứa điểm nào, lúc trốn tới được điểm đó
            z = self._tru_giu; cu = san.now; san.now = now
            try: r = self.cua.diem_tru(san, x, y, giu if now <= self.now + 1e-9 else None, z[:3] if z and self.now - z[3] < 0.2 else None)      # now > self.now: _duyet_di_tru hỏi từ chỗ sắp tới, quãng trôi đã tính rồi
            finally: san.now = cu
            return [r] if r is not None else []
        c = {**_TRU, **self.dno}; nl = self.cua.nl; v = san.v; i0 = o_cua(x, y); tp = self.dnc["tre_p95"]; troi = v * tp; e = nua_o.sai_so(v, nl); gan = 1.5
        D0 = self.cua.diem_toi(x, y, giu, tp) if giu is not None else (x, y); dau = [(x, y)] + ([D0] if abs(D0[0] - x) + abs(D0[1] - y) > 0.01 else [])
        # tim2 chạy trước _nhin_dich. Đọc đúng mẫu đang dùng để dựng sân.
        dich = [(m.x2, m.y2) for m in self.ban.may if m.song and not m.guc and not m.nhot]; ra = []
        for i in [i0] + [j for _, j in BEN[i0]]:
            d = i + COT
            if d >= N or not san.khoang[i] or not san.di[i] or (i in san.bong and i != i0) or san.khoang[i][0][0] - now > c["tru_xa"]: continue
            if not san.di[d] or d in san.bong or san.khoang[d]: continue
            cx, cy = tam_px(i); P = (cx, cy + c["tru_dy"])
            if o_cua(*P) != i or any(abs(a - P[0]) + abs(b - P[1]) < c["tru_may"] for a, b in dich): continue
            rx = troi + gan; x0, x1, y0, y1 = P[0] - rx, P[0] + rx, P[1] - 1.0, P[1] + 2 * troi + c["tru_lac"]
            if any(not san.di[q] or (q in san.bong and q != i0) for q in duong_nc._o_quet(P[0], P[0], y0, y1, 0.0)): continue
            tia = [q for q in duong_nc._o_quet(x0, x1, y0, y1, e) if san.khoang[q]]
            if any(nua_o.dinh(px, py, tia, v, nl) for px in duong_nc._moc(x0, x1, (-16, 16), e) for py in duong_nc._moc(y0, y1, (4, 19), e)): continue
            tot = None; a = dau[-1]
            if all(x0 <= px <= x1 and y0 <= py <= y1 for px, py in dau):      # thân (cả sau quãng trôi) đã trong vùng đứng: tới ngay, chỉ duyệt quãng trôi
                ok, t, du = san.doan(dau if len(dau) > 1 else dau * 2, now)
                if ok: ra.append({"o": i, "P": P, "t": now, "du": du, "doc": True, "troi": troi, "rx": rx})
                continue
            for doc in (True, False):                                          # hai kiểu chữ L: dọc trước / ngang trước (tính từ chỗ sau quãng trôi)
                g = (a[0], P[1]) if doc else (P[0], a[1])
                if any(not san.di[q] or (q in san.bong and q != i0) for q in nua_o.o_than(*g)): continue
                ok, t, du = san.doan(dau + [g, P], now)
                if ok and doc and abs(g[0] - P[0]) > gan: ok = san.doan(dau + [(g[0], P[1] + troi), (P[0], P[1] + troi)], now)[0]
                if ok and (tot is None or t < tot[0]): tot = (t, du, doc)
            if tot is not None: ra.append({"o": i, "P": P, "t": tot[0], "du": tot[1], "doc": tot[2], "troi": troi, "rx": rx})
        return sorted(ra, key=lambda r: r["t"])

    def _them_tru(self, san, kq, x, y, cho=None):
        """sau tim2 của SÂN CHÍNH từ chỗ thân thật của nhịp này, lúc thân KHÔNG đứng chỗ sạch: thêm chỗ trú (_tim_tru) vào kq như ô sạch (khoá ô * 16 + 15, giờ tới = lúc tới P)
        khi tới sớm hơn mọi ô sạch ít nhất tru_som giây, hoặc đang trú ở đó, hoặc kq không còn ô sạch nào sau lượt tìm "chờ trong vùng" (cho = 9; lượt đầu rỗng thì để viec.quyet tìm lại như cũ).
        Gọi từ chỗ khác (thử thả, thử bịt, cửa đứng, duyệt đi) thì không thêm gì"""
        m = self.ban.minh if self.ban else None; now = san.now
        if m is None or san is not self.cua.san or abs(now - self.now) > 1e-9 or abs(m.x - x) > 0.01 or abs(m.y - y) > 0.01: return
        if self.tt.cu or san.sach_diem(x, y, now) or not kq.sach and cho is None: return
        c = {**_TRU, **self.dno}; t_cu = min(kq.sach.values(), default=None); tron = self._tron()
        for r in self._tim_tru(san, x, y, now, self.cua.giu):
            if tron:                                                         # đang trốn: so bằng DƯ, không bằng giờ tới (điểm trú tới sâu mới tính là "tới")
                i = r["o"]; self._tru_o[i] = r = {**r, "cu": (kq.sach.get(i), kq.khoa_sach.get(i), i in kq.o_qua), "t_cu": t_cu, "rx": 0.0}; self._dat_tru(kq, r); continue
            i = r["o"]; k = i * 16 + 15
            if i in kq.sach and kq.sach[i] <= r["t"] or not (t_cu is None or r["t"] + c["tru_som"] <= t_cu or i == self._tru_dang): continue
            r = {**r, "cu": (kq.sach.get(i), kq.khoa_sach.get(i), i in kq.o_qua), "t_cu": t_cu}; self._tru_o[i] = r; self._dat_tru(kq, r)

    def _dat_tru(self, kq, r):
        i = r["o"]; k = i * 16 + 15; kq.nut[k] = (r["t"], None, self.now, r["du"], None if i == kq.i0 else i); kq.sach[i] = r["t"]; kq.khoa_sach[i] = k; kq.o_qua.discard(i)      # khoá nằm ở kq.nut, không ở cây "đi qua"

    def _cat_tru(self, kq):
        """rút mọi chỗ trú khỏi kq (trả lại giờ / khoá cũ của ô đó) trước khi _chon chọn việc -> True nếu kq không còn ô sạch nào"""
        for i, r in self._tru_o.items():
            k = i * 16 + 15
            if kq.khoa_sach.get(i) != k: continue
            kq.nut.pop(k, None); s, kh, q = r["cu"]
            if s is None: kq.sach.pop(i, None); kq.khoa_sach.pop(i, None)
            else: kq.sach[i] = s; kq.khoa_sach[i] = kh; kq.o_qua.add(i) if q else None
        return not kq.sach

    def _tot_tru(self, kq, r, ly):
        self._dat_tru(kq, r); self._tru_chon = r; return (0.0, "cho", r["o"], ly, None)

    def _chi_tru(self, kq):
        """ngoài chỗ trú không còn lối nào (kể cả chờ trong vùng): trú ở chỗ tới sớm nhất"""
        tot = self._tot_tru(kq, min(self._tru_o.values(), key=lambda r: r["t"]), "trú nửa ô (hết lối khác)"); self.dang = ("cho", tot[2]); self.doi_ben = False; return tot

    def _chon_tru(self, tot, kq):
        """sau khi _chon chọn xong (trên kq KHÔNG có chỗ trú): việc là NÉ ("cho", không phải rút đường chắc / rình gốc) mà chỗ trú tới sớm hơn ô đó ít nhất tru_som giây,
        hoặc nhịp trước đang trú đúng ô đó (đứng ở điểm trú thì sân vẫn coi là chưa sạch: không giữ thì nhịp sau lại tìm đường né, đi qua lại) -> thay bằng chỗ trú. Việc khác giữ nguyên"""
        if self._tron():
            if self.kh and tot is not None and tot[1] == "noi": return tot      # còn quả kế: _uv_noi / _dat_vong tự xét dư
            r = max(self._tru_o.values(), key=lambda r: r["du"]); d = kq.du(tot[2]) if tot is not None and tot[2] in kq.sach else -1.0; z = self._tru_giu; dang = z is not None and z[0] == r["o"] and self.now - z[3] < 0.2
            if d >= self.tsp["vong"]["tron_doi"] and not (dang and tot[1] == "cho" and r["du"] >= d) or r["du"] <= d + (-0.05 if dang else 0.02): return tot
            if tot is not None and (tot[3] == "rút đường chắc" or "rình" in tot[3]) and not self._tru_song(): return tot      # đường rút đã thử máy thả ngay: chỉ đổi sang điểm trú khi điểm trú cũng qua được đúng phép thử đó (soi 1 #4)
            z = self._tot_tru(kq, r, "trú điểm"); r["t_cu"] = kq.sach.get(tot[2]) if tot else None; return (tot[0] if tot else 0.0, *z[1:])
        if tot is not None and (tot[1] != "cho" or tot[3] == "rút đường chắc" or "rình" in tot[3]): return tot
        r = min(self._tru_o.values(), key=lambda r: r["t"]); t = kq.sach.get(tot[2]) if tot else None
        if t is not None and t - r["t"] < {**_TRU, **self.dno}["tru_som"] and r["o"] != self._tru_dang: return tot
        z = self._tot_tru(kq, r, "trú nửa ô"); r["t_cu"] = t; return (tot[0] if tot else 0.0, *z[1:])

    def _la_tru(self, duong):
        """đường là ĐÚNG nút chỗ trú (1 bước, giờ tới đúng giờ tới P), không phải đường thường tới cùng ô (soi #10: 28 / 103 lần lái theo số ô mà khoá cuối khác nút trú)"""
        r = self._tru_o.get(self.dang[1]); return r is not None and len(duong) == 1 and duong[0][0] == r["o"] and duong[0][1] == r["t"]

    def _duyet_di_tru(self, x, y, h, san, r):
        """cửa duyet_di bác vì từ chỗ sắp tới hết đường lui (đường theo ô không biết điểm trú) mà từ đó, giữ phím h, vẫn tới được ĐÚNG chỗ trú đã chọn nhịp này -> cho"""
        z = self._tru_chon
        if r[1] != "het_duong_lui" or h is None or (san is not None and san is not self.cua.san): return r
        dt = self.ts["tam_xet"]; x1, y1 = self.cua.diem_toi(x, y, h)
        return (True, "") if any(q["o"] == z["o"] for q in self._tim_tru(self.cua.san, x1, y1, self.now + dt, h)) else r

    def _sau_tru(self, q):
        z = self._tru_chon; o = z["o"] if z is not None and q.dich == z["o"] and q.viec == "cho" else None; moi = o is not None and self._tru_dang != o; self._tru_dang = o
        if o is not None: self._ghi_tru(q, moi)

    def _huong_tru(self, i0, x, y, v, giu):
        """đích nhịp này là ĐÚNG nút chỗ trú: tới P theo kiểu chữ L đã duyệt (dọc trước: xuống tới hàng P rồi ngang; ngang trước: ngang tới cột P rồi xuống); tới nơi thì LẮC DỌC (luôn giữ
        một phím, CHOT mục 5) trong vùng đứng đã duyệt: đang lên thì đổi xuống khi còn cách P trôi px (trôi hết vẫn >= P), đang xuống thì đổi lên khi quá P + trôi + tru_lac.
        Lệch ngang quá vùng đứng (trôi + 1,5 px) mới kéo ngang lại; đang kéo ngang thì kéo tới cách cột P <= nửa quãng trôi"""
        if "vung" in self._tru_o[self.dang[1]]: return self._huong_diem_tru(self._tru_o[self.dang[1]], x, y, giu)
        r = self._tru_o[self.dang[1]]; Px, Py = r["P"]; troi = r["troi"]; gan = 1.5; w = {**_TRU, **self.dno}["tru_lac"]; ngang = 0 if Px > x else 1; ax = max(gan, 0.5 * troi)
        if y < Py - gan: return 2 if r["doc"] or abs(x - Px) <= ax else ngang      # chưa xuống tới hàng P
        if abs(x - Px) > r["rx"] or giu in (0, 1) and abs(x - Px) > ax: return ngang
        if giu == 3: return 2 if y <= Py + troi else 3
        if giu == 2: return 3 if y >= Py + troi + w else 2
        return 2 if y < Py + troi + 0.5 * w else 3

    # ---- GÓI 2 (vong.tron_diem): trốn cụm vừa nối ở ĐIỂM cửa thả đã hứa ----
    _tru_giu = None
    def _tron(self): return self.now < self.tron_den      # tron_den chỉ được đặt khi bấm quả nối lúc tron_diem bật; đang trốn dở thì không tắt giữa chừng

    def _tru_song(self):
        """máy gần thả ngay tại chỗ (cùng kịch bản với _rut_chac) thì từ chỗ thân đang đứng còn tới được một điểm trú không"""
        m = self.ban.minh; cua = self.cua; san = self.san
        for kb in self._may_tai_cho(m.x, m.y):
            s = san
            for o, tam in kb:
                if o not in s.bong and s.di[o]: s = cua.san_them(s, o, self.now + 0.05, min(tam, 14))
            if s is san: continue
            r = cua.diem_tru(s, m.x, m.y, cua.giu)
            if r is None or r["du"] < TRON["du_may"]: return False
        return True

    def _noi_tiep(self, kq, suat):
        """đang giữa vòng nối, ngoài điểm trú không còn ô sạch nào: vẫn đi thả quả kế nếu dư tới điểm trú còn đủ (_uv_noi tự rút khi mỏng) -> việc "noi" | None"""
        if not self._tron() or not self.kh or not self.kh.get("k", 0): return None
        self._pha(); self._nhin_dich(); self._ke_hoach(kq, suat); ds = []
        if not self.kh: return None
        self._uv_noi(kq, {}, ds)
        if not ds or not self.kh: return None
        z = ds[0]
        if z[2] not in kq.sach: kq.lay_dich(z[2])
        self.dang = (z[1], z[2]); self.doi_ben = False; return z

    def _huong_diem_tru(self, r, x, y, giu):
        """tới vùng đứng của điểm trú (cua_pro.diem_tru) theo chữ L đã duyệt, tới nơi thì LẮC DỌC trong vùng (luôn giữ một phím); trôi troi px đã nằm trong vùng"""
        x0, x1, y0, y1 = r["vung"]; Px, Py = r["P"]; troi = r["troi"]; self._tru_giu = (r["o"], r["loai"], r["s"], self.now)
        ngang = None if x0 <= x <= x1 else 0 if Px > x else 1; doc = None if y0 <= y <= y1 else 2 if Py > y else 3
        if giu in (0, 1) and ngang is None and r["s"] and abs(x - Px) > 0.5 * troi and (Px > x) == (giu == 0): ngang = giu      # đang chạy ra khỏi cột có tia: đi hết tới P rồi mới lắc
        if ngang is not None or doc is not None:
            if r["doc"]: return doc if doc is not None else ngang
            return ngang if ngang is not None else doc
        if r["loai"] == "ben_tuong": return 3
        if giu == 3: return 2 if y - troi <= y0 else 3
        if giu == 2: return 3 if y + troi >= y1 else 2
        return 2 if y < (y0 + y1) / 2 else 3

    def _ghi_tru(self, q, moi):
        r = self._tru_chon; P = r["P"]; t_cu = r.get("t_cu")
        if not moi and self.now - self._t_ghi_tru < 0.5: return
        self._t_ghi_tru = self.now
        self.sk("pro_tru", gio=round(self.ban.mau.gio, 2), o=q.dich, moi=moi, ly=q.ly_do, toi=round(r["t"] - self.now, 3), cu=None if t_cu is None else round(t_cu - self.now, 3), px=(round(self.ban.minh.x - P[0], 1), round(self.ban.minh.y - P[1], 1)), h=q.huong)

    @staticmethod
    def _dnc_can(e, e_doan, tren, dang, vao, tu_do=True):
        """căn lệch trên trục VUÔNG GÓC với hướng chạy. e / e_doan = mục tiêu - chỗ thân thật / chỗ thân lúc phím mới ăn; tren = thân đã trong khoảng giữ; dang = -1 / +1 nếu phím đang giữ nằm trên trục này.
        -> 0 thôi căn (bấm hướng chạy) | -1 / +1 bấm về phía đó | None = đang chạy dọc theo quãng mà chưa ở trên làn và không được tự do căn (tu_do False): không chen phím vuông góc vào giữa quãng, đi như cũ.
        Vào làn là ở CHỖ RẼ (phím đang giữ nằm sẵn trên trục căn: đi tiếp tới mục tiêu rồi mới rẽ), lúc đang đứng, hoặc sửa lệch nhỏ sau khi rẽ. Đã trong khoảng giữ là thôi. Đang căn: tới nơi hoặc sắp vượt thì DỪNG, không đảo thẳng (đảo phím liền nhau là lắc qua lại quanh mục tiêu);
        lệch còn lại thì nhịp sau bấm lại một khung (2,8 px ở tốc 10, hẹp hơn khoảng giữ 3,3-3,8 px)"""
        if tren: return 0
        if dang: return 0 if abs(e_doan) <= vao or e_doan * dang < 0 else dang
        return (1 if e > 0 else -1) if tu_do else None

    def _dnc_ghi(self, moi, tren, i0, ly, lang=""):
        """nhớ làn đang đi + ghi sự kiện để chấm (thưa): pro_duong_vao lúc thân THẬT SỰ lên đường, pro_duong_roi lúc rời (kèm lý do), pro_duong_khong = muốn mà không đi được (mỗi lý do mỗi ô 1 lần / ghi_cach giây).
        moi = None | (loại "cot" | "hang" | "dung", phía ±1 hoặc lệch xuống px). Luôn trả None để _huong_nc `return` thẳng.
        VÒNG 3 (22/12): lang = tên lối thoát IM LẶNG (trước trả ly "" / "dang_chay", không ghi gì) -> ghi pro_duong_lang vi=lang, thưa như pro_duong_khong (mỗi tên mỗi ô 1 lần / ghi_cach).
        Sự kiện riêng: pro_duong_khong / pro_duong_roi giữ y hệt (ca bàn tay đếm pro_duong_khong)."""
        if self.san.luoi.count("2") <= self.dnc["farm_thung"]: self._khe_ly = ("tren" if tren else "vao") if moi is not None else ly or lang      # đo gói 1 (_khe_dem)
        if moi is None and lang and not (ly and ly != "dang_chay"):
            k = (lang, i0); d = self._dnc_lang; now = self.now
            if now - d.get(k, -9.0) >= self.dnc["ghi_cach"] or now < d.get(k, -9.0):
                if len(d) > 64: self._dnc_lang = d = {a: b for a, b in d.items() if 0.0 <= now - b < self.dnc["ghi_cach"]}
                d[k] = now; self.sk("pro_duong_lang", gio=round(self.ban.mau.gio, 2), o=i0, vi=lang, viec=self.dang[0])
        cu = self._dnc_tt; now = self.now
        if cu and cu[2] is not None and (moi is None or moi != cu[:2]):
            self.sk("pro_duong_roi", gio=round(self.ban.mau.gio, 2), loai=cu[0], phia=cu[1], o=i0, vi=ly or ("doi_lan" if moi else "het_quang"), viec=self.dang[0], giay=round(now - cu[2], 2))
        if moi is None:
            self._dnc_tt = None
            if ly == "co_vong":                                               # mỗi vòng nối ghi 1 lần (phát lại 21/12: ghi theo ô thì ~400 dòng mỗi trận)
                if self.kh and self.kh["tao"] != self._dnc_vong: self._dnc_vong = self.kh["tao"]; self.sk("pro_duong_khong", gio=round(self.ban.mau.gio, 2), o=i0, vi=ly, viec=self.dang[0])
            elif ly and ly != "dang_chay":                                    # "dang_chay" = chưa tới chỗ rẽ, không phải bị cản: không ghi
                k = (ly, i0)
                if now - self._dnc_khong.get(k, -9.0) >= self.dnc["ghi_cach"]:
                    if len(self._dnc_khong) > 64: self._dnc_khong = {a: b for a, b in self._dnc_khong.items() if now - b < self.dnc["ghi_cach"]}
                    self._dnc_khong[k] = now; self.sk("pro_duong_khong", gio=round(self.ban.mau.gio, 2), o=i0, vi=ly, viec=self.dang[0])
            return None
        t = cu[2] if cu and cu[:2] == moi else None
        if t is None and tren:
            t = now; m = self.ban.minh; cx, cy = tam_px(i0)
            self.sk("pro_duong_vao", gio=round(self.ban.mau.gio, 2), loai=moi[0], phia=moi[1], o=i0, viec=self.dang[0], px=(round(m.x - cx, 1), round(m.y - cy, 1)), sach=bool(self.san.sach_diem(m.x, m.y, now)))
        self._dnc_tt = (*moi, t)
        return None

    # ---- khoan mở hốc đầu trận ----
    def _khoan(self, kq, sach):
        """chọn (ô đứng, thùng, hướng) để khoan: đường ít thùng nhất từ chỗ mình ra vùng trống rộng nhất. Đứng đúng ô + nhìn đúng hướng thì bấm"""
        c = self.tsp["khoan"]; self.khoan_o = None; now = self.now; gio = self.ban.mau.gio
        if gio < 0.1 or gio > c["den_gio"] or self.n_khoan >= c["toi_da"] or self.con("drill") <= 0 or self.hut_khoan >= 3 or not sach: return
        if self.t_khoan > 0 and self.o_khoan is not None:
            if self.ban.luoi[self.o_khoan] == "0": self.n_khoan += 1; self.sk("pro_khoan", o=o_(self.o_khoan), sau=round(now - self.t_khoan, 3), gio=round(gio, 2)); self.o_khoan = None
            elif now - self.t_khoan < (c["cho"] if self.ctrl == "drill" and not self.mo_bang else 0.6): self.khoan_o = self.khoan_dang; return
            else: self.hut_khoan += 1; self.sk("pro_khoan_hut", o=o_(self.o_khoan)); self.o_khoan = None
        z = self._tim_khoan(kq.i0)
        if z is None: return
        self.khoan_o = z; i, j, h = z; x, y = self.ban.minh.x, self.ban.minh.y
        if kq.i0 == i and abs((y - tam_px(i)[1]) if h < 2 else (x - tam_px(i)[0])) <= 10 and self.giu_h == h and (self.s_tho.get("huong_nhan") is None or tuple(self.s_tho["huong_nhan"]) == VEC[h]):
            self.bam.append("drill"); self.t_khoan = now; self.o_khoan = j; self.khoan_dang = z; self.hang.clear()

    o_khoan = None; khoan_dang = None; giu_h = None; _kh_khoan = None; _z_khoan = None

    def _tim_khoan(self, i0):
        """thùng kề vùng mình đi được mà khoan xong lợi nhất: nối thêm vùng trống + mở thêm thùng mới, gần thì hơn -> (ô đứng, thùng, hướng)"""
        luoi = self.ban.luoi; kh = (luoi, i0)
        if self._kh_khoan == kh: return self._z_khoan
        self._kh_khoan = kh; buoc = buoc_tu(self.san, [i0], 8); tot = None
        for i, b in buoc.items():
            for h, j in BEN[i]:
                if luoi[j] != "2": continue
                moi = {j}; lop = [j]
                for a in lop:
                    for _, k in BEN[a]:
                        if k not in moi and k not in buoc and luoi[k] == "0": moi.add(k); lop.append(k)
                x = len(moi) + 0.35 * len({k for a in moi for _, k in BEN[a] if luoi[k] == "2"}) - 0.8 * b
                if tot is None or x > tot[0]: tot = (x, i, j, h)
        self._z_khoan = tot and tot[1:]; return self._z_khoan

    # ---- đặt ----
    def _dat(self, x, y, h, i0, viec, dich, dl, suat, muc):
        if not self.danh: return super()._dat(x, y, h, i0, viec, dich, dl, suat, muc)
        now = self.now; ts = self.ts; tsp = self.tsp; n = self.so_thung(i0)[0]
        if self.mon.cho_nem and self.mon.trong_vung(x, y, self.mon.cho_nem.get("vung")): return n, False, "cho_nem_no"
        if viec != "khoan":
            r = self.mon.nhip(x, y, h, i0, suat, muc)
            if r is not None: return n, r[0], r[1]
        if self.tt.ngung_noi and viec == "noi": return n, False, "du_lieu_cu"
        if viec == "khoan" or muc or suat <= 0 or now - self.t_space < ts["nghi_space"] or i0 in self.san.bong: return super()._dat(x, y, h, i0, viec, dich, dl, suat, muc) if viec != "khoan" else (n, False, "dang_khoan")
        if not self.tt.ngung_noi:
            z = self._dat_vong(x, y, h, i0, suat, n)
            if z is not None: return z
        tre = (time.perf_counter() - self.t_dau_nhip) > tsp["tran_dat"] and not self.nhe      # nhịp này đã dài: hoãn việc duyệt sang nhịp sau (nhịp đó không quét đòn)
        d = self.td.don(i0, now, self.suc) if self.td.dich and not self.tt.ngung_noi else None      # dữ liệu cũ: không ra đòn nối / kẹp (review lô 6); farm và gốc múa vẫn qua cửa, cửa đã dời giờ nổ sớm lên
        p = d.p if d is not None else 0.0; c = tsp["ke"]; v = 0.0      # p = bảng đo thật: địch cần bao lâu để ra so với giờ còn lại
        ra = d is not None and (p >= tsp["p_ra"] if not d.goc else d.w >= c["w"][0] and p >= c["p_tha"]) and self.noi_dem.get(round(d.no, 1), 0) < c["qua"]
        if d is not None and ra:
            if not (self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.02):
                if tre: self.hoan = True; self.cho_tha = (i0, viec, dich, dl); return n, False, "hoan_nhip_sau"
                kich = self.cua.gio_bi_kich(i0)
                ks = self.san.khoang[i0]
                if kich is not None and kich < (ks[0][0] if ks else d.no) - 0.05 and self._thoat(i0, now, kich) is None and p < 0.85:      # chỉ lo gốc KHÁC nổ sớm hơn gốc mình đang nối (cùng thước giờ xấu nhất)
                    vi = "bi_kich_ngay"; ok = False
                else:
                    ok, vi, du = self.cua.duyet_don(x, y, h, suat)
                    if ok: vi = self._duyet_sau(i0, x, y, d.no, tsp["thoat"]["don"], self.noi_dem.get(round(d.no, 1), 0)); ok = not vi
                    if ok and self._g2("ra_chac") and self.cua.khien_con() < d.no - now + 0.9 and self._ra_bi_khoa(x, y, d.no - now): ok, vi = False, "ra_mong"      # GÓI 2: quả nối lẻ cũng là quả cuối của cụm đó
                    if ok and not self._chen_duoc(i0, x, y, h, "don"): ok, vi = False, "chen_het_loi"
                if ok: k = round(d.no, 1); self.noi_dem[k] = self.noi_dem.get(k, 0) + 1; self._ghi_don(d, i0, x, y, du, d.kieu, n, v); return n, True, ""
                self.bac_dat = (i0, now, vi); self.vi_don = vi; self.dem_bac[vi] = self.dem_bac.get(vi, 0) + 1
        if tre and (n and self.so_thung(i0)[1] > 0 or viec == "mua" and self._cho_mua(suat)) and not (self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.03):
            self.hoan = True; self.cho_tha = (i0, viec, dich, dl); return n, False, "hoan_nhip_sau"
        goc = super()._dat(x, y, h, i0, viec, dich, dl, suat, muc)
        if goc[1] and self.td.dich:                                          # farm cũng qua cửa chung khi quả này sẽ nổ sớm theo cụm khác
            no = self.td.no_luc(i0, now, self.suc)[0]
            if now < self.cam_tha[1] and self.cam_tha[0] == i0 or no - now < 1.2:
                nho_thuoc = self.cua.ranh_thuoc
                ok2, vi2, _ = self.cua.duyet_don(x, y, h, suat)
                if ok2 and nho_thuoc: self.cua.ranh_thuoc = True
                if not ok2: vi = "cua_trai_y:" + vi2; self.bac_dat = (i0, now, vi); goc = (n, False, vi); self.dem_bac["cua_trai_y"] = self.dem_bac.get("cua_trai_y", 0) + 1; self.sk("pro_cua_trai_y", gio=round(self.ban.mau.gio, 2), o=i0, vi=vi2)      # review lô 6: cửa gốc cho mà cửa bổ sung từ chối (không nên xảy ra: cùng lịch, biên rộng hơn) -> ghi lại và KHÔNG thả, trước đây vẫn thả theo cửa gốc
                elif (vi := self._duyet_sau(i0, x, y, no, 1, nhanh="farm")): self.bac_dat = (i0, now, vi); goc = (n, False, vi)
        if goc[1] and not self._chen_duoc(i0, x, y, h, "farm"): self.bac_dat = (i0, now, "chen_het_loi"); goc = (n, False, "chen_het_loi")
        if goc[1]: self._ghi_don(None, i0, x, y, 0.0, "farm", n); return goc
        if viec == "mua" and self._cho_mua(suat) and self._gia_goc(i0, now, self._gia_mua(i0), suat) >= max(0.05, 0.8 * self._gia_goc(dich, now, self._gia_mua(dich), suat)):
            if self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.03: return n, False, self.bac_dat[2]
            ok, vi, self.cua.kq_thu = self.cua.duyet_dat(x, y, h, suat)
            if ok: vi = self._duyet_sau(i0, x, y, self.td.no_luc(i0, now, self.suc)[0], tsp["thoat"]["mua_sat" if self._may_sat() else "mua"], nhanh="mua"); ok = not vi
            if ok and not self._chen_duoc(i0, x, y, h, "mua"): ok, vi = False, "chen_het_loi"
            if not ok and vi in ("ep_goc", "bit_cua", "may_ke_sat", "may_bit_het_cua", "may_khoa_lung"): self.n_cum = 99                    # ngừng cụm đang rải, xoay ra phía trống
            if ok:
                c = tsp["mua"]
                if not self._trong_cum(): self.t_cum, self.n_cum, self.o_cum = now, 0, []; self.qua = random.choice(c["qua"]); self.nghi = random.uniform(*c["nghi"])
                self.n_cum += 1; self.o_cum.append(i0); self.cach = random.uniform(*c["cach"]); self._ghi_don(None, i0, x, y, 0.0, "mua", n); return n, True, ""
            self.bac_dat = (i0, now, vi)
        return goc

    def _may_tai_cho(self, x, y, xa=170, so=2):
        """mấy máy gần nhất thả bom thì ở đâu -> [kịch bản], mỗi kịch bản = [(ô, tầm)]: (1) ngay ô đang đứng, (2) ô nó tới sau 0,2 s nếu khác (232748 giây 115,17: K đi thêm 1 ô rồi mới thả)"""
        ds = sorted(((abs(e["x"] - x) + abs(e["y"] - y), e["id"], e) for e in self.td.dich), key=lambda z: z[:2]); a = []; b = []
        for d, id_, e in ds[:so]:
            if d <= xa: h = self.tam.may.get(id_); t = h.tam if h else 8; a.append((o_cua(e["x"], e["y"]), t)); b.append((o_cua(*self.td.cho_dich(e, 0.2)), t))
        return [a, b] if b != a else [a] if a else []

    def _chen_duoc(self, i0, x, y, h, nhanh):
        """QUẢ CHEN = quả thả ngoài kế hoạch vòng đang chạy (đòn lẻ / farm / múa lúc self.kh còn). Gọi SAU mọi cửa cũ, ngay trước khi bấm -> bấm được không.
        192205 giây 153,16 (soi 3B vòng cuối mục 4): đang nối gốc 101 ở ô 104 lại thả chen ở 102. Cửa đòn lẻ còn lối 117 -> 116 -> 115 (dư 0,23 s) nhưng nhánh "noi" tin lối ra cũ
        của vòng (không kiểm lại), _rut_chac không thấy máy gần nên không giữ lối: bot đuổi tiếp 104, đảo hướng ở 103, hết đường 153,37, phải bật khiên.
          - vòng còn làm được với quả chen (duyet_tai ô nối kế, cùng lịch, có quả chen; hoặc khiên che hết) thì giữ vòng, y như cũ, không tính gì thêm;
          - không thì dựng sân có quả chen: thả xong (thân ở chỗ sắp tới theo hướng h) không còn ô nào dư >= du_don thì KHÔNG thả (các cửa trước đã bảo đảm điều này, đây là chốt cuối);
            còn lối thì bỏ vòng ("chen"); quả chen SẮP NỔ (ô mình có tia trong 1,3 s, cùng mốc với _rut_chac: nổ lây theo gốc như ca 153,16) thì GIỮ lối ra cửa vừa thấy
            (self._loi_rut + _loi_chen, _rut_chac giữ tiếp kể cả khi không có máy gần). Quả chen còn lâu mới nổ (gốc múa / farm 2,9 s) thì chỉ bỏ vòng, đi tiếp như mọi quả múa / farm khác.
        Đo phát lại 3 trận lô 19 (21/12): 41-58 lần gọi lúc có vòng mỗi trận (múa 26-39, farm 6-13, đòn lẻ 2-9), bỏ vòng 5-12 (giữ lối 0-8), không thả 0; mỗi lần gọi ~2 ms."""
        kh = self.kh
        if not kh: return True
        cua = self.cua; now = self.now; du = self.tsp["du_don"]; chinh = cua.san_thu, cua.kq_thu; dv = j = loi = None
        try:
            n = kh["k"]; ke = kh["day"][n + 1] if n + 1 < len(kh["day"]) else kh["ra"][0]
            if i0 in kh["day"][n:]: song = False                              # chen ngay ô vòng sắp thả: vòng hết làm được
            elif cua.khien_con() >= kh["no"] - now + 0.9: song = True
            else: dv = self._cua_diem(cua.duyet_tai, kh["o"], max(kh["tha"], now), ke,self._may_tai_cho(*tam_px(kh["o"]), 150), truoc=[(i0, now)]); song = dv >= du
            if not song:
                san = cua._san(*cua._lich([(i0, now, self.tt.minh["suc"])])); kq = san.tim2(*cua.diem_toi(x, y, h, self.ts["du_doan"]))
                j = max((q for q in kq.sach if kq.du(q) >= du), key=kq.du, default=None); ks = san.khoang[i0]
                if j is not None and ks and ks[0][0] - now < 1.3:
                    loi = [i0]
                    for p, den, _ in kq.duong(j):
                        if p != i0: loi.append(p)
                        if san.o_sach(p, den): break
        finally: cua.san_thu, cua.kq_thu = chinh
        tha = song or j is not None
        self.sk("pro_chen", gio=round(self.ban.mau.gio, 2), o=i0, nhanh=nhanh, o_vong=kh["o"], tha=tha, giu_vong=song or not tha, du_vong=None if dv is None else round(dv, 3), ra=j, du=None if j is None else round(min(kq.du(j), 9.0), 3), giu_loi=bool(loi))
        if song or not tha: return tha
        if loi: self._loi_rut = tuple(loi); self._loi_chen = loi[-1]
        self.vi_don = "chen"; self.t_vi = now; self._bo_vong("chen")
        return True

    cam_tha = (None, -9.0, "", "")
    def _duyet_sau(self, i0, x, y, no, can, sau=0, nhanh="don"):
        cua = self.cua
        if not cua.thu_ke: return self._duyet_mot_o(i0, x, y, no, can, sau, nhanh)
        chinh = cua.san_thu, cua.kq_thu, cua.thu_ke
        try:
            ke, cua.thu_ke = cua.thu_ke, ()
            vi = self._duyet_mot_o(i0, x, y, no, can, sau, nhanh)
            if vi: return vi
            for j, san, kq in ke:
                cua.san_thu, cua.kq_thu = san, kq
                no_ke = self.td.no_luc(j, self.now, self.suc)[0]
                # Chỉ bom đổi ô. Đếm lối ra từ chỗ thân đang đứng.
                vi = self._duyet_mot_o(i0, x, y, no_ke, can, sau, nhanh)
                if vi: return vi
            return ""
        finally: cua.san_thu, cua.kq_thu, cua.thu_ke = chinh

    def _duyet_mot_o(self, i0, x, y, no, can, sau, nhanh):
        """CỬA CHUNG CHO MỌI NHÁNH (vòng nối, đòn lẻ, múa, farm) sau khi duyet_don / duyet_dat cho phép: thả quả này xong máy gần có bịt được lối ra không -> lý do bác | "".
        Nhánh này bác vì máy bịt thì 0,25 s sau nhánh khác cũng không được thả ở ô đó (145019 giây 138,6: vòng nối bác mà đòn lẻ vẫn thả -> hết đường).
        sau = số quả của vòng này đã thả trước đó. Đo lại 557 quả nối của 9 trận 19/12 (23 quả sau đó hết đường, 3 vụ dính): _bi_bit_cuoi bác 15 %, trúng 7 / 23, 2 / 3 vụ dính;
        "còn < 4 ô thoát" ở quả thứ 2 trở đi bắt nốt vụ thứ 3 (132359). _bit_sau_tha trúng 0 / 23 nên quả nối không dùng. KHÔNG dùng _het_cua cho quả cuối: cực sát thì chỉ còn 1 cửa là thường, dùng là vòng nào cũng đứt"""
        now = self.now
        if self.cam_tha[0] == i0 and now < self.cam_tha[1] and self.cam_tha[3] != nhanh: return self.cam_tha[2]      # chính nhánh đó thì xét lại mỗi nhịp: cửa sổ quả cực sát chỉ rộng ~35 ms
        if not self._con_thoat(i0, can): return "ep_goc"
        if no - now > 1.2: return "bit_cua" if self._bit_sau_tha(x, y) else ""
        if self.cua.khien_con() >= no - now + 0.9: return ""
        if any(abs(e["x"] - x) + abs(e["y"] - y) < 36 for e in self.td.dich): vi = "may_ke_sat"      # máy đứng ngay trên mình: 2 / 7 vòng kiểu này hết đường
        elif self._bi_bit_cuoi(no - now): vi = "may_bit_het_cua"
        elif sau and not self._con_thoat(i0, 4): vi = "may_bit_het_cua"
        elif not all(self.cua.song_neu_may_tha(self.cua.san_thu, x, y, z) for z in self._may_tai_cho(x, y)): vi = "may_khoa_lung"
        else: return ""
        self.cam_tha = (i0, now + 0.25, vi, nhanh); return vi

    def _bit_duong(self, kq, duong, them=()):
        """máy đang ĐỨNG trên đường băng qua chỗ sắp nổ (nó thả 1 quả tại chỗ là bịt) mà không còn lối khác -> True. 150751 giây 95,34: đi nối xuyên đúng ô 2 máy đang đứng, quả #191 chặn, dính"""
        san = self.san; ds = [p[0] for p in duong if p[0] != kq.i0] + list(them)
        if not ds or not any(san.khoang[i] for i in (kq.i0, *ds[:-1])) or self.cua.khien_con() > 1.5: return False
        chan = {i for i in ds[:6] if any(abs(e["x"] - i % COT * O_PX - 20) < 26 and abs(e["y"] - i // COT * O_PX - 20) < 26 for e in self.td.dich)}
        if not chan: return False
        k = frozenset(chan); r = self._bit_nho.get(k)
        if r is None: m = self.ban.minh; r = self._bit_nho[k] = not san.tim(m.x, m.y, cho=9.0, cam=chan, qua=True).sach      # nhiều đích chung 1 chỗ chặn: tìm đường 1 lần mỗi nhịp
        return r

    def _bit_sau_tha(self, x, y):
        """thả quả này rồi, máy gần thả ngay 1 quả vào lối ra thì mình có hết đường không (thử trên sân đã có quả của mình)"""
        kq = self.cua.kq_thu
        if not kq or not kq.sach: return False
        return self._bit_duoc(self.cua.san_thu, x, y, kq.duong(min(kq.sach, key=kq.sach.get))) is not None

    def _con_thoat(self, i0, can):
        """thả quả này rồi còn ít nhất `can` ô thoát (không đi sát địch, không dính tia nào kể cả cụm vừa rải) trong 5 bước; không địch nào gần thì thôi xét"""
        c, r = o_(i0)
        if not any(abs(e["x"] / 40 - c - 0.5) + abs(e["y"] / 40 - r - 0.5) <= 7 for e in self.td.dich): return True
        if self._o_thoat(i0, self.cua.san_thu, 6, can) < can: return False
        # Kíp gọi thẳng cửa này, không qua vòng lặp của _duyet_sau.
        return all(self._o_thoat(i0, san, 6, can) >= can for _, san, _ in self.cua.thu_ke)

    def _ghi_don(self, d, i0, x, y, du, kieu, thung, v=0.0):
        """ghi mọi quả thả ra; chỉ đòn thật (d) mới tính là kiểu vừa dùng"""
        self.so_don += 1; cx, cy = tam_px(i0); no, goc, _, _ = self.td.no_luc(i0, self.now, self.suc); self.nho.clear(); self.hang.clear()
        if d is not None: self.kieu_cu = kieu
        self.sk("pro_don", so=self.so_don, kieu=kieu, o=i0, gio=round(self.ban.mau.gio, 2), truoc=round(no - self.now - self.tsp["tre_hien"], 2), p=round(d.p, 2) if d else 0, nham=list(d.nham) if d else [], goc=[g[0] for g in goc], goc_dich=sum(not g[4] for g in goc),
                gan=round(min((abs(e["x"] / 40 - i0 % COT - 0.5) + abs(e["y"] / 40 - i0 // COT - 0.5) for e in self.td.dich), default=99), 1), tu_rinh=d is not None and self.now - self.t_dung_san < 1.5, keo_som=d.som if d else 0, du=round(du, 3), lech=(round(x - cx), round(y - cy)), thung=thung, v=round(v, 2), ke=kieu.startswith("vong"), pha=self.pha, muon=round(self.muon, 2), cum=self.td.cum(), toc=round(self.san.v), **({"cu": round(self.tt.tre_cu, 3)} if self.tt.ngung_noi else {}))

    # ---- NỬA Ô (bước 2 gói B, thước: nua_o.py): gỡ kẹt sát ranh, giữ chỗ sau Space sát ranh, quả nối THẢ LỆCH ----
    def _go_ranh(self, ban, q):
        """Kẹt tại đích và chưa có hướng đi thì nhích về điểm đặt được gần nhất."""
        m = ban.minh
        if m is None or q.space or q.viec not in ("farm", "mua", "don", "noi"): return q
        # Farm tại chỗ có thể đã tự chọn đúng hướng về tâm. Chỉ ghi nhận, không đổi hướng đó.
        tai_cho = q.viec == "farm" and q.duong == (q.dich,) and self.cua.giu is None
        if q.huong is not None and not tai_cho: return q
        if not self.cua.ket_ranh(m.x, m.y): return q
        x, y = m.x, m.y; i0 = o_cua(x, y); bd = self.bac_dat
        if q.dich != i0 or not (q.bac.endswith("sat_ranh") or bd[0] == i0 and self.now - bd[1] < 0.02 and bd[2].endswith("sat_ranh") and not q.bac.startswith("di:")): return q
        c = self.cua.nl; x0, y0, x1, y1 = nua_o.vung_chac(i0, c, c["go_bien"]); tx, ty = min(max(x, x0), x1), min(max(y, y0), y1)
        h = None if abs(tx - x) + abs(ty - y) < 0.5 else toi_diem(self.san.v, self.ts, x, y, tx, ty)      # đã trong vùng chắc mà còn bị bác = đang trôi ra ranh theo phím giữ: nhả phím
        if h is None or q.huong not in (None, h) or not self.cua.duyet_di(x, y, h, self.san, True)[0]: return q
        cx, cy = tam_px(i0)
        self.sk("pro_go_ranh", kieu="nhich", gio=round(ban.mau.gio, 2), o=i0, px=(round(x - cx, 1), round(y - cy, 1)), viec=q.viec, huong=h, toc=round(self.san.v), doi=h != q.huong)
        if h == q.huong: return q
        return q._replace(huong=h, bac="go_ranh:sat_ranh")

    def _giu_sau_ranh(self, ban, q):
        """vừa Space ở chỗ SÁT RANH (qua cửa nhờ thước, hoặc quả thả lệch): thước chỉ chắc ô khi thân KHÔNG qua ranh trước lúc game chốt ô bom (tới nua_o.quyet[1] giây sau bấm).
        Hướng nhịp này mà đưa thân qua ranh trong quãng còn lại thì đứng yên thêm (nếu đứng yên còn đường sống), hết hạn mới đi. Quả thả ở giữa ô (luật hộp cũ) không qua đây: y như trước"""
        z = self.giu_ranh
        if z is None: return q
        m = ban.minh; c = self.cua.nl; con = z[0] + min(0.03, c["quyet"][1]) - self.now
        if m is None or con <= 1e-9 or o_cua(m.x, m.y) != z[1] or q.viec in ("ngoai", "nhot", "cuu_nguy", "nhay", "da"): self.giu_ranh = None; return q
        if q.huong is None or self.cua.bom_chac(m.x, m.y, q.huong, con + c["tre_mau"]): return q
        if not self.cua.bom_chac(m.x, m.y, None, con + c["tre_mau"]) or not self.cua.duyet_di(m.x, m.y, None, self.san, True)[0]: return q
        if len(z) > 2: z[2]["giu"] += 1
        return q._replace(huong=None, bac=q.bac or "giu_cho_bom")

    def _lech_dang(self, now):
        """đã bấm quả thả lệch, đang giữ chỗ / lướt ra góc (0,5 s đầu)"""
        z = self.lech; return z is not None and z["t_bam"] is not None and now < z["t_bam"] + 0.5

    def _bo_lech(self, vi, bac=None):
        z = self.lech
        if z is not None and z["t_bam"] is None:
            if not bac and self.now - self.t_vi < 0.1: bac = self.vi_don
            self.sk("pro_tha_lech_bo", gio=round(self.ban.mau.gio, 3), o=z["o"], phia=z["s"], vi=vi, bac=bac)
            self.lech = self.cua.lech_o = None

    def _lech_dau_nhip(self, now):
        """Chưa bấm thì luôn dựng sân thường. Chỉ mở lối góc khi duyệt riêng quả lệch."""
        v = self.tt.toc(now); z = self.lech
        if abs(v - self._toc_cu[0]) > 15.0:
            self._toc_cu = (v, now if self._toc_cu[0] else now - 9.0)
        self.cua.lech_o = None
        if z is None: return
        m = self.ban.minh
        if z["t_bam"] is not None:
            if self._lech_dang(now) and self._toc_lech():
                self.cua.lech_o = (z["o"], z["s"], z["t_di"])
            return
        kh = self.kh
        if not kh or kh["o"] != z["o"] or abs(kh["no"] - z["no"]) > 0.09: self._bo_lech("doi_vong")
        elif self._nhip_dai(): self._bo_lech("nhip_dai")
        elif not self._toc_lech(): self._bo_lech("toc")
        elif self.tt.ngung_noi or m.nhot or o_cua(m.x, m.y) != z["o"]: self._bo_lech("ngung_noi")

    def _nhip_dai(self):
        """máy đang BẬN (không vào tư thế hẹp, A6): hai ngưỡng riêng (việc thêm 21/12 sau lô 11: chung một ngưỡng nhip_max 12 ms thì 9 / 11 lần bỏ thả lệch là vì chốt này, trong khi trận thật
        khoảng cách hai mẫu vốn hai đỉnh ~8 ms và ~20-25 ms: 094055 có 40 % khoảng > 12 ms, 0,6 % > 30 ms). nhip_dai: s giữa hai mẫu liền nhau (dt_mau); tinh_dai: s não tính nhịp trước (dt_tinh).
        nhip_max vẫn chỉ dùng cho công thức giờ bấm (_con_lech, vong_noi._dat_vong): không đổi"""
        c = self.cua.nl; return self.dt_mau > c.get("nhip_dai", 0.030) + 1e-9 or self.dt_tinh > c.get("tinh_dai", c["nhip_max"]) + 1e-9

    def _toc_lech(self):
        c = self.cua.nl; con = self.tt.tang_con(self.now)
        return (self.tt.toc(self.now) >= c["toc_min"] and self.now - self._toc_cu[1] >= c["on_toc"]
                and not 0 < con < self.tsp["sam_sap_het"] + c["on_toc"])

    def _con_lech(self, no):
        """Thời gian còn khi gửi. Gói thật dùng cùng đồng hồ với mẫu, phát lại dùng ngân sách A6."""
        c = self.cua.nl
        dk = getattr(getattr(self.sk, "__self__", None), "dk", None)
        tre = time.perf_counter() - self.now if hasattr(dk, "t_space") else 0.0
        return no - self.now - max(c["nhip_max"], tre + c["tre_mau"])

    def _lech_chon(self, i0, giu_s=None):
        """quả CUỐI của vòng ở ô nối i0 có THẢ LỆCH được không -> phía (+1 phải, -1 trái) | None. Đủ hết mới thả lệch, thiếu một điều là giữ cửa cũ:
        công tắc bật; mạng sạch; tốc đủ, không vừa đổi, Sâm / Superman không sắp hết; ô bên + ô dưới + ô chéo đi được, không bóng, không lệnh bom đang chờ hiện; ô chéo không có đợt tia nào đã biết;
        không máy nào sát ô dưới / ô chéo; thước (b): đứng ở điểm đáp (làn ô chéo, cùng độ lệch xuống) thì tia của quả sắp thả + của cụm quanh đó không trúng"""
        c = self.cua.nl; kh = self.kh; san = self.san; now = self.now
        if not kh or kh["o"] != i0 or kh["k"] != len(kh["day"]) - 1: return None
        def bac(buoc, vi):
            # Giữ cửa xa nhất đã tới qua cả hai phía và tất cả các nhịp.
            if buoc > kh.get("bac_lech", (-1,))[0]: kh["bac_lech"] = (buoc, vi)
        if not c["tha_lech"]: return bac(0, "tat")
        if self.tt.ngung_noi or self.cua.tre_dung > 0: return bac(1, "mang")
        if self.cua.khien_con() > 0: return bac(2, "khien")
        if self._nhip_dai(): return bac(3, "nhip_dai")
        if not self._toc_lech(): return bac(4, "toc")
        if self.nhe: return bac(5, "nhip_nhe")
        if self._con_lech(kh["no"]) < c["hien_min"] + self.tsp["tre_hien"]: return bac(6, "thieu_gio")
        v = self.tt.toc(now); m = self.ban.minh
        phu = self.phu(i0)[0]; cx, cy = tam_px(i0); cho = {z[0] for z in self.cua.cho}; ra = kh["ra"][0]; tot = None
        for s in (1, -1):
            z = nua_o.o_goc(i0, s)
            if z is None or any(not san.di[q] or q in san.bong or q in cho for q in z): bac(7, "thieu_khoi"); continue
            if san.khoang[z[2]]: bac(8, "tia_cheo"); continue
            S, U, D = z; dx = tam_px(D)[0]
            if any(max(abs(e["x"] - px), abs(e["y"] - py)) < c["may_xa"] for e in self.td.dich for px, py in (tam_px(U), tam_px(D))): bac(9, "may_sat"); continue
            tia = phu | {q for q in (i0 - s, U - s) if 0 <= q < N and abs(q % COT - i0 % COT) == 1 and san.khoang[q]}
            # Tiếp cận phải kịp giờ thường. Không vay thời gian của đường thoát.
            ex, ey = (m.x - cx) * s, m.y - cy
            if not giu_s:
                dx0, dy0 = c["vung_x"], c["vung_y"]
                con = max(0, dx0[0]-ex, ex-dx0[1]) + max(0, dy0[0]-ey, ey-dy0[1])
                if con and con / v + c["tre_phim"] > kh["tha"] - now: bac(10, "khong_kip_toi_goc"); continue
            if c["vung_y"][0] <= ey <= c["vung_y"][1] and nua_o.dinh(dx, m.y, tia, v, c): bac(11, "thuoc"); continue
            g = (s == giu_s, ra in (S, D), s)
            if tot is None or g > tot: tot = g
        return tot and tot[2]

    def _lech_cho(self, i0):
        """Xét lại từng nhịp. Khi chưa đứng chắc thì vẫn duyệt bằng sân thường."""
        z = self.lech
        if z is not None and z["t_bam"] is not None: return False
        s = self._lech_chon(i0, z and z["o"] == i0 and z["s"])
        if s is None:
            self._bo_lech("mat_dieu_kien")
            return False
        self.kh["vao_lech"] = True
        if z is None or z["o"] != i0 or z["s"] != s:
            self._bo_lech("doi_phia")
            self.lech = z = {"o": i0, "s": s, "D": nua_o.o_goc(i0, s)[2], "t_bam": None}
            self.sk("pro_tha_lech_vao", gio=round(self.ban.mau.gio, 3), o=i0, phia=s, cheo=z["D"])
        z["thay"] = self.now; z["no"] = self.kh["no"]
        return True

    def _huong_lech(self, i0, x, y, v, giu):
        """Nhả trước một khung để trôi vào vùng chờ. Kiểm lại vị trí thật khi duyệt."""
        z = self.lech; c = self.cua.nl; cx, cy = tam_px(i0); s = z["s"]
        if giu is not None:
            dt = min(self.dt_mau, self.ts["du_doan"])
            x += VEC[giu][0] * v * dt; y += VEC[giu][1] * v * dt
        ex, ey = (x - cx) * s, y - cy
        (x0, x1), (y0, y1) = c["vung_x"], c["vung_y"]
        if ey < y0: return 2
        if ey > y1: return 3
        if ex < x0: return 0 if s > 0 else 1
        if ex > x1: return 1 if s > 0 else 0
        return None

    def _san_sang_lech(self, i, x, y, h, no):
        z = self.lech; c = self.cua.nl
        if not z or z["t_bam"] is not None or z["o"] != i or z["thay"] != self.now: return False
        if h is not None or self.cua.giu is not None or self._nhip_dai() or self.nhe: return False
        if self._huong_lech(i, x, y, self.san.v, None) is not None: return False
        return self.cua.bom_chac(x, y, None) and self._con_lech(no) >= c["hien_min"] + self.tsp["tre_hien"]

    def _lech_goc(self):
        """lần duyet_don vừa rồi: đường sống tốt nhất có phải LỐI GÓC DƯỚI của đòn thả lệch không"""
        z = self.lech; kq = self.cua.kq_thu
        if z is None or z["t_bam"] is not None or not kq or not kq.sach: return False
        j = max(kq.sach, key=kq.du); return j == z["D"] and kq._nut(j)[kq.khoa_sach[j]][1] is None

    def _ghi_o_bom(self, ban, q, o=None):
        """Đo theo hướng ra của quyết định cuối. Không thay quyết định khi thước báo ngờ."""
        m = ban.minh
        if o is None: o = o_cua(m.x, m.y)
        cx, cy = tam_px(o)
        doan, chac = self.cua.do_bom(m.x, m.y, q.huong)
        lech = self.lech and self.lech["t_bam"] == self.now
        if self.cua.ranh_thuoc or lech:
            ten = "pro_go_ranh"
        elif not chac or doan != o:
            ten = "pro_o_ngo"
        else: return
        z = dict(o=o, ten=ten, t=self.now, giu=0, co_san=set(ban.bong))
        self.do_bom.append(z)
        if ten == "pro_go_ranh": self.giu_ranh = (self.now, o, z)
        self.sk(ten, kieu="dat", gio=round(ban.mau.gio, 3), t_mau=self.now, o=o, doan=doan, chac=chac,
                px=(round(m.x-cx, 2), round(m.y-cy, 2)), viec=q.viec, huong=q.huong, huong_cu=self.cua.giu,
                toc=round(self.san.v), nho_thuoc=self.cua.ranh_thuoc, lech=bool(lech))

    def _lech_bam(self, i0, x, y, h, no, du, goc):
        z = self.lech; c = self.cua.nl; cx, cy = tam_px(i0); now = self.now
        if self.kh.get("id_goc") is not None: goc = (self.kh["id_goc"],)
        z.update(t_bam=now, t_di=now + nua_o.giu_yen((x-cx)*z["s"], self.san.v, c),
                 no=no, goc=tuple(goc), bom=None, o_that=None, tre=None, t_no=None, t_goc=None,
                 dinh=False, auto=self.tui.get("autoshield"), thu=self.ban.minh.thu,
                 khien=self.ban.minh.khien, px_no=None, t_gui=None, t_sau_gui=None)
        # Vòng chơi có thể dừng trước khi giao mẫu xong. Giữ trạng thái này tới khi có kq cùng t_mau.
        self.sk("pro_tha_lech", gio=round(self.ban.mau.gio, 3), t_mau=now, o=i0, phia=z["s"], cheo=z["D"], trang_thai="chua_ro",
                px=(round(x-cx, 1), round(y-cy, 1)), huong=h, toc=round(self.tt.toc(now)), goc=z["goc"],
                goc_con=round(no-now, 3), hien_truoc=round(self._con_lech(no)-self.tsp["tre_hien"], 3),
                du=round(du, 3), giu_yen=round(z["t_di"]-now, 3))

    def _ket_qua_bom(self, ban, tam, now):
        """Gắn ID mới của mình ngay khi có xác nhận. Hết trận trước hạn thì ghi chưa rõ."""
        m = ban.minh
        het = not ban.trong_tran or ban.xong or m is None or m.guc or not m.song
        z = self.lech
        for d in self.do_bom[:]:
            p = d["o"]; t = d["t"]
            moi = [b for b in ban.bong.values() if b.id not in d["co_san"] and t <= b.t_dau <= t + self.ts["cho_hien_bong"]
                   and abs(b.c-p%COT) <= 1 and abs(b.r-p//COT) <= 1
                   and (b.id in self.tt.bong_minh or (tb := tam.tam_cua(b.id)) and tb.minh)]
            if not het and not moi and now-t < self.ts["cho_hien_bong"]: continue
            self.do_bom.remove(d)
            b = moi[0] if len(moi) == 1 else None
            o = b.r*COT+b.c if b else None
            self.sk(d["ten"]+"_kq", o=p, t_mau=t, o_that=o, bom=b.id if b else None, nhip_giu=d["giu"],
                    dung_o=o == p if b else None)
            if b and z and z["t_bam"] == t:
                z.update(bom=b.id, o_that=o, tre=b.t_dau-t)
        if z is None: return
        if z["t_bam"] is None:
            if het: self._bo_lech("het_tran")
            return
        self._lech_kq(ban, now, het)

    def _lech_kq(self, ban, now, het):
        z = self.lech; m = ban.minh; bong = ban.bong
        if z["t_gui"] is None:
            # Mốc DieuKhienV.space ghi ngay trước khi giao lệnh. Bàn giả không gửi phím.
            dk = getattr(getattr(self.sk, "__self__", None), "dk", None)
            gui = getattr(dk, "t_space", None)
            if gui is not None and z["t_bam"] <= gui < z["t_bam"] + self.ts["nghi_space"]:
                z["t_gui"] = gui
                # DieuKhien._nhap hẹn nhả 50 ms ngay sau khi gửi. Hai mốc kẹp giờ ghi phím.
                z["t_sau_gui"] = next((t-0.05 for t, ma in getattr(dk, "t_len", ()) if ma == 49 and t-0.05 >= gui), None)
                self.sk("pro_tha_lech_gui", t_mau=z["t_bam"], t_gui=gui, t_sau_gui=z["t_sau_gui"],
                        goc=z["goc"], o=z["o"], goc_con=z["no"]-gui)
        if z["t_goc"] is None:
            t = min((bong[i].t_mat for i in z["goc"] if i in bong and bong[i].mat and bong[i].t_mat is not None), default=None)
            if t is not None:
                z["t_goc"] = t
                if m:
                    cx, cy = tam_px(z["o"]); z["px_no"] = (round(m.x-cx, 1), round(m.y-cy, 1))
        if z["t_no"] is None and z["bom"] in bong and bong[z["bom"]].mat: z["t_no"] = bong[z["bom"]].t_mat
        a = self.tui.get("autoshield")
        if m and (m.nhot or m.guc or z["thu"] and not m.thu or
                  m.khien and not z["khien"] and now-self.mon.khien_tay >= 0.6): z["dinh"] = True
        if z["auto"] is not None and a is not None and a < z["auto"]: z["dinh"] = True
        du = now >= (z["t_goc"] or z["no"]) + 1.0
        if not du and not het: return
        dt = None if z["t_no"] is None or z["t_goc"] is None else round(z["t_no"]-z["t_goc"], 6)
        gui = z["t_gui"]
        self.sk("pro_tha_lech_kq", gio=round(ban.mau.gio, 3), t_mau=z["t_bam"], t_gui=gui, t_sau_gui=z["t_sau_gui"], o=z["o"],
                bom=z["bom"], goc=z["goc"], o_that=z["o_that"], dung_o=z["o_that"] == z["o"] if z["bom"] is not None else None,
                tre_hien=None if z["tre"] is None else round(z["tre"] - ((gui or z["t_bam"])-z["t_bam"]), 4),
                no_cung=None if dt is None else abs(dt) <= 0.05, lech_no=dt, px_no=z["px_no"],
                dinh=z["dinh"] if du or z["dinh"] else None, trang_thai="du" if du and dt is not None else "chua_ro")
        self.lech = self.cua.lech_o = None
