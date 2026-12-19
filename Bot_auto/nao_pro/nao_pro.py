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
from cua_pro import CuaPro
from mon_danh import MonDanh
from duong import BEN, VEC, MAI, N, cs, o_, o_cua, tam_px, buoc_tu, phu_nho
from giu_phim import toi_diem, huong_tru, chon_huong
from thong_tin import ThongTin, HUONG
import viec as _viec
from viec import BoNao, QuyetDinh
from kieu import O_PX, COT

_viec.TEN_VIEC.update(don="RA ĐÒN", mua="múa bom", cham="LAO TỚI CHẠM", khoan="khoan mở hốc", noi="QUAY LẠI NỐI", ra_kip="ra khỏi tia rồi kích", dinh="đòn Đinh", nem="tới chỗ ném", nhay="NHẢY LÒ XO", da="đá bóng mở lối")
MON_PHU = {27: 4, 45: 4, 50: 4, 51: 4, 54: 4}                 # Sâm, Khiên, Đinh, Bom radio, Radar rơi trong trận: có lợi, nhặt khi tiện


class TinPro(ThongTin):
    """chỉ số GỐC không lẫn Sâm / Superman; sắp hết Sâm thì tính đường bằng tốc gốc"""
    sam_tu = None; sam_bam = None; tsp = None
    def xoa(self): super().xoa(); self.sam_tu = self.sam_bam = None; self.goc_that = None; self.sup_tu = None

    t_cn = None
    def cap_nhat(self, s, ban, sks=(), tam=None):
        if s["t"] == self.t_cn: return                                  # nhịp thả bom hỏng rồi tính lại đủ: không đếm món 2 lần
        self.t_cn = s["t"]; super().cap_nhat(s, ban, sks, tam); m = self.minh; now = s["t"]
        if not m: return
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
    for h in range(4):
        j = ke.get(h)
        if j is not None and san.luoi[j] != "1": continue
        e = y - cy if h < 2 else x - cx; truot = False
        for g in ((2, 3) if h < 2 else (0, 1)):
            a = ke.get(g); b = None if a is None else dict(BEN[a]).get(h)
            if j is not None and a is not None and san.luoi[a] == "0" and b is not None and san.luoi[b] == "0": truot = True
        if abs(e) <= (4 if truot else 9) and (tot is None or (truot, h != giu) < tot[0]): tot = ((truot, h != giu), h)
    if tot: return tot[1]
    if any(j is None or san.luoi[j] == "1" for j in (ke.get(h) for h in range(4))):      # có tường mà đang lệch: về tâm theo trục lệch trước
        if giu is not None: x += VEC[giu][0] * v * ts["du_doan"]; y += VEC[giu][1] * v * ts["du_doan"]
        ex, ey = x - cx, y - cy
        if max(abs(ex), abs(ey)) > 4: return (1 if ex > 0 else 0) if abs(ex) >= abs(ey) else (3 if ey > 0 else 2)
    h = huong_tru(ts, san, v, x, y, giu)
    if da and ke.get(h) in san.bong:                                       # đang đá được bóng (Quỷ đỏ): ép vào bóng là nó lăn mất -> lắc quanh tâm theo trục khác
        q = [g for g in range(4) if ke.get(g) is not None and san.di[ke[g]] and ke[g] not in san.bong]
        if q: e = x - cx if q[0] < 2 else y - cy; h = next((g for g in q if (g in (0, 2)) == (e < 0)), q[0])
    return h


class NaoPro(BoNao):
    def __init__(self, so, ts, tsp, su_kien=None, xem=False):
        self.tsp, self.sk = tsp, su_kien or (lambda *a, **k: None); self.danh = tsp["danh"]; self.bam = []; super().__init__(so, ts, xem)
        if self.danh:
            self.tt = TinPro(ts); self.tt.tsp = tsp; self.cua = CuaPro(so, ts, tsp, self.tt); self.td = TinhDon(tsp); self.mon = MonDanh(self); self.cua.lay_mon = self._lay_mon; self.d_pha = {k: {**ts["diem"], **tsp["diem_" + k]} for k in ("farm", "thieu", "xen", "full")}; self.xoa()

    def xoa(self):
        super().xoa(); self.bam = []; self.kh = None; self.noi_dem = {}; self.t_ke = -9.0; self.het_nhay = -9.0; self.nhay = None; self.hut_nhay = 0; self.dem_bac = {}; self.vi_don = ""
        if hasattr(self, "mon"): self.mon.xoa()
        self.pha = "farm"; self.nho = {}; self.hang = deque(); self.kieu_cu = ""; self.so_don = 0; self.t_cum = -9.0; self.n_cum = 0; self.dich_tt = {}; self.don_i0 = None; self.n_khoan = 0; self.t_khoan = -9.0; self.khoan_o = None; self.pet = 0; self.t_minh_nhot = None
        self.hut_khoan = 0; self.o_do, self.tui = [], {}; self._it = {}; self.sat_dich = set(); self.muc_nho = {}; self.rinh = {}; self.luot = 0; self.hoan = False; self.theo_cham = {}; self.nham_cham = None; self.gian = []; self.bit = {}; self.can_thu = None; self.t_dung_san = -9.0; self.o_cum = []; self.cach = 0.15; self.nghi = 0.45; self.qua = 2; self.thieu = set()

    def dat_do(self, o_do, tui): self.o_do, self.tui = list(o_do), tui
    ctrl = None; mo_bang = False
    def con(self, mon, nhanh=False):
        """số cái còn dùng được; nhanh = phải nằm ở ô 1-8 (bấm gấp trong lúc đánh)"""
        return max(0, self.tui.get(mon, 0)) if mon in (self.o_do[:8] if nhanh else self.o_do) else 0

    def yen_bang(self):
        """đứng yên ~0,35 s để mở bảng V được không: ô đang đứng sạch, không tia nào sắp tới, địch không sát, không dở đòn"""
        m = self.ban.minh; i = o_cua(m.x, m.y); san = self.san
        return not self.mo_bang and not san.khoang[i] and san.sach_diem(m.x, m.y, self.now) and not self.mon.kip and not self.mon.buoc and self.now > self.het_nhay and not any(abs(e["x"] - m.x) + abs(e["y"] - m.y) < 90 for e in self.td.dich) and not self.cua.nhot_o(i)

    def kh_gap(self, now): return bool(self.kh and self.kh["tha"] - now < 1.0)

    def dang_khoan(self, gio): return gio < self.tsp["khoan"]["den_gio"] and self.con("drill") > 0 and self.n_khoan < self.tsp["khoan"]["toi_da"] and self.hut_khoan < 3

    # ---- 1 nhịp ----
    def quyet(self, ban, tam, s, sks, giu):
        if not self.danh: return super().quyet(ban, tam, s, sks, giu)
        self.t_dau_nhip = time.perf_counter(); self.nhe, self.hoan = self.hoan, False; self.luot += 1; self.bam = []; self.s_tho = s; self.sks = sks
        if any(k.loai == "tran_moi" for k in sks): self.xoa(); sks = [k for k in sks if k.loai != "tran_moi"]
        self.d = self.d_pha[self.pha]
        if ban.trong_tran and ban.minh is not None and ban.minh.nhot and self.t_minh_nhot is None: self.t_minh_nhot = s["t"]
        if ban.minh is not None and not ban.minh.nhot and self.t_minh_nhot is not None:
            self.pet += self.t_kim_bam is None; self.sk("pro_thoat", sau=round(s["t"] - self.t_minh_nhot, 3), nho="pet" if self.t_kim_bam is None else "kim"); self.t_minh_nhot = None
        if self.t_minh_nhot is None: self.t_kim_bam = None
        if s["t"] < self.het_nhay and self.q_cu is not None and ban.minh is not None and not ban.minh.nhot and not ban.minh.guc and not ban.xong and ban.trong_tran:      # đang bay bằng Lò xo
            self.q_cu = self.q_cu._replace(huong=self.nhay["h"], space=False, viec="nhay", ly_do="đang nhảy"); return self.q_cu
        if self.nhay and s["t"] >= self.het_nhay: self._xong_nhay(ban, s["t"])
        q = self._nhip_tha(ban, tam, s, sks, giu) if self.nhe and (self.cho_tha or self.can_thu) else None
        self.cho_tha = self.can_thu = None                                             # _dat của nhịp đủ bên dưới có thể đặt lại cho nhịp sau
        if q is None:
            self.nhe = False; self.doi_ben = False; q = super().quyet(ban, tam, s, sks, giu)
            if self.doi_ben and not q.space and not self.bam and q.viec not in ("cuu_nguy", "nhot", "ngoai"):      # đang bị ép mà bên kia quả bóng thoáng hơn hẳn: nhảy đổi bên
                z = self._nhay_thoat(ban.minh.x, ban.minh.y, giu, False)
                if z is not None: q = z
        self.q_cu = q; return q

    cho_tha = None; q_cu = None
    def _nhip_tha(self, ban, tam, s, sks, giu):
        """nhịp NHẸ ngay sau nhịp hoãn: dựng lại lịch nguy, duyệt quả định thả, giữ hướng cũ nếu cửa còn cho -> QuyetDinh | None (không giữ được: tính lại đủ)"""
        q = self.q_cu; tha = self.cho_tha
        if q is None or q.viec in ("ngoai", "nhot", "cuu_nguy") or not ban.trong_tran or ban.minh is None or ban.luoi is None or ban.xong or ban.minh.guc or ban.minh.nhot or not ban.minh.song: return None
        m = ban.minh; x, y = m.x, m.y; i0 = o_cua(x, y)
        if tha and i0 != tha[0] or any(k.loai in ("bong_moi", "thung_vo", "thung_day", "khoang_mat") for k in sks): return None      # thế trận vừa đổi: quyết định cũ không còn đáng tin
        self.ban, self.tam, self.now = ban, tam, s["t"]; tt = self.tt; tt.cap_nhat(s, ban, sks, tam); self.suc = max(m.suc, 1); san = self.san = self.cua.moi_nhip(ban, tam, self.now); h = q.huong
        if not self.cua.duyet_di(x, y, h, san, len(q.duong) > 1 or q.dich != i0)[0] or q.viec == "cho" and san.khoang[q.dich]: return None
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
        db = {i: self.now + 60.0 for i in self.cua.xa}; db.update({i: (e[0] + e[1]) / 2 for i, e in self.cua.dang_no.items()})
        self.td.moi_nhip(self.ban, self.tam, self.san, self.now, self._dich(), self.tt.bong_minh, db); self._tinh_lan_can(); self.td.lan_can = self.lan_can
        self.sat_dich = {j for e in self.td.dich for i in (o_cua(e["x"], e["y"]),) for j in (i, *(k for _, k in BEN[i]))}; self.sat_dich2 = self.sat_dich | {k for j in self.sat_dich for _, k in BEN[j]}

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
        self._doc_da(); dinh, xa, ke = self.mon.doc(self.s_tho, now); self.cua.dat_mon(now, dinh, xa, ke)

    t_da = -9.0; t_kim_bam = None
    def kim_ngay(self, now, ban):
        """mình bị nhốt: pet cứu trong 0,01-0,10 s nên chờ ~0,12 s rồi mới Kim; địch sắp chạm tới thì bấm luôn"""
        c = self.tsp["pet"]; m = ban.minh
        if self.t_minh_nhot is None or self.pet >= c["toi_da"] or now - self.t_minh_nhot > c["cho"]: return True
        return any(n.song and not n.guc and not n.nhot and (abs(n.x2 - m.x) + abs(n.y2 - m.y)) / 333.0 < c["dich_kip"] for n in ban.may)

    def _dich(self):
        """trạng thái từng địch cho TinhDon + đếm số lần nó thoát nhốt"""
        now = self.now; tho = {n["id"]: n for n in self.s_tho["nguoi"]}; ds = []; self.gian = []
        for n in self.ban.may:
            z = self.dich_tt.setdefault(n.id, {"nhot": None, "cuu": 0, "khien": 0, "bt": 0.0, "k": 0}); t = tho.get(n.id) or {}
            if n.nhot and z["nhot"] is None: z["nhot"] = now
            elif not n.nhot and z["nhot"] is not None:
                if not n.guc and n.song: z["cuu"] += 1; z["bt"] = now + 0.96
                z["nhot"] = None
            if n.khien and not z["k"]: z["khien"] += 1; z["kt"] = now + 2.97
            z["k"] = n.khien
            if not n.song or n.guc or n.nhot: continue
            if now < z["bt"] + 0.1: self.gian.append(o_(o_cua(n.x2, n.y2)))       # vừa thoát nhốt, đang bất tử: giãn ra rồi múa tiếp (người dùng 19/12/2026)
            mien = max(z["bt"] if n.bat_tu else 0.0, z.get("kt", 0.0) if n.khien else 0.0, now + 0.3 if n.bat_tu or n.khien else 0.0)
            ds.append({"id": n.id, "x": n.x2, "y": n.y2, "v": max(33.3 * (t.get("toc") or 6), 120.0), "h": HUONG.get(t.get("huong")) if t.get("di") else None, "mien": mien})
        return ds

    def _pha(self):
        g = self.tt.goc or (0, 0, 0); c = self.tsp["du_ban"]; du = (g[0] >= c["bong"], g[1] >= c["suc"], g[2] >= c["toc"]); pha = ("farm", "farm", "thieu", "xen")[sum(du)]
        self.thieu = {ma for ma, ok in zip((1, 2, 3), du) if not ok} | ({4} if not du[1] else set()) | ({13} if not du[2] else set())
        if g[0] >= 9 and g[1] >= 8 and g[2] >= 10 or "2" not in self.ban.luoi: pha = "full"
        if pha != self.pha: self.sk("pro_pha", tu=self.pha, den=pha, goc=g, gio=round(self.ban.mau.gio, 1)); self.pha = pha
        self.d = self.d_pha[pha]

    # ---- đòn ----
    def _diem_don(self, d):
        """điểm trúng có tính không lặp kiểu 2 lần liền"""
        return d.p * (self.tsp["lap_kieu"] if d.kieu == self.kieu_cu else 1.0)

    def _quet_don(self, kq, suat):
        """rải việc: mỗi nhịp tính vài ô tới được trong tam_nhin giây, nhớ kết quả nho_o giây -> {ô: (điểm, Don, giờ thả)}"""
        ts = self.tsp; now = self.now; het = min(time.perf_counter() + ts["ngan_moi_nhip"], self.t_dau_nhip + ts["tran_nhip"]); td = self.td; gx = [(b[3], b[2]) for b in td.bong]
        self.nho = {i: z for i, z in self.nho.items() if now - z[0] < ts["nho_o"]}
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
        if suat <= 0 or not td.dich or self.pha == "farm": return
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

    def _ke_hoach(self, kq, suat):
        """NỐI LÀ ĐÒN CÓ KẾ HOẠCH (người dùng 19/12/2026): chọn trước gốc (biết giờ nổ) + ô nối (1 quả, hoặc CẶP i -> j vuông góc) + lối ra, rồi múa quanh đó và quay lại đúng giờ.
        self.kh = {no, o, o2, tha, p, ...}; địch đi mất (p tụt) hay không kịp về thì chọn gốc khác. Đang dở cặp (buoc 2) thì giữ nguyên"""
        c = self.tsp["ke"]; now = self.now; td = self.td; kh = self.kh
        if kh and now > kh["no"] - 0.15: self.sk("pro_ke", gio=round(self.ban.mau.gio, 2), noi=self.noi_dem.get(round(kh["no"], 1), 0), p=round(kh["p"], 2), o=kh["o"], o2=kh["o2"], buoc=kh["buoc"]); self.kh = kh = None
        if self.luot % 3 != 1 or self.nhe or now - self.t_ke < c["nghi"] or kh and (kh["buoc"] == 2 or kh["tha"] - now < 0.15): return
        self.t_ke = now; m = self.ban.minh; san = self.san; T = O_PX / san.v; mc, mr = m.x / 40 - 0.5, m.y / 40 - 0.5; tot = None; thay = set(); w2 = self.w_noi(); w1 = w2 + max(T, self.ts["nghi_space"]) + 0.02
        if suat <= 0 or not td.dich or self.mon.kip: self.kh = None; return
        toi = {}                                                             # giờ tới THẬT theo bộ tìm đường (lô 19/12 10:49: tính theo đường chim bay nên 63-83 gốc có kế hoạch mà chỉ 3-8 lần tới ô đúng giờ)
        for k, v in kq.moi_nut():
            i = k >> 4
            if v[0] - now < c["truoc"][1] and (i not in toi or v[0] < toi[i]): toi[i] = v[0]
        if kh and kh["o"] not in td.o_bong and toi.get(kh["o"], MAI) <= kh["tha"] + 0.02:      # đã chọn thì theo tới cùng, trừ khi địch bỏ đi (p tụt dưới một nửa mức cần)
            cung = set().union(*(b[2] for b in td.bong if abs(b[3] - kh["no"]) < 0.05), set()); dt = min(max(kh["tha"] - now, 0.0), 0.5)
            p = (self._p_cap(kh["o"], kh["o2"], cung, kh["no"], kh["w1"], kh["w2"], dt) if kh["o2"] is not None else self._p_noi(kh["o"], cung, kh["no"], kh["w2"], dt)) if cung else 0.0
            if p >= 0.5 * c["p_tha"]: kh["p"] = p; return
        for g in td.bong:
            k = round(g[3], 1)
            if k in thay or not c["truoc"][0] <= g[3] - now <= c["truoc"][1] or self.noi_dem.get(k, 0) >= c["qua"]: continue
            thay.add(k); cung = set().union(*(b[2] for b in td.bong if abs(b[3] - g[3]) < 0.05)); ds = []
            for i in cung:
                t = toi.get(i)
                if t is None or t > g[3] - 0.09 - w2 - c["du_toi"] or i in td.o_bong: continue
                b = (t - now) / T
                if b > c["xa_o"] or san.khoang[i] and san.khoang[i][0][0] < g[3] - 0.25: continue
                ds.append((sum(self.lan_can.get(j, 0.0) for j in self.phu(i)[0]) - 0.02 * b, i, b))
            ds.sort(reverse=True); dt = min(max(g[3] - now - w1, 0.0), 0.5)
            for _, i, b in ds[:c["xet"]]:
                giu = c["giu"] if kh and kh["o"] == i and abs(kh["no"] - g[3]) < 0.1 else 0.0; nen = 0.1 * g[4] - 0.03 * b - 0.06 * (g[3] - now) + giu; t2 = g[3] - 0.09 - w2
                p = self._p_noi(i, cung, g[3], w2, dt)
                if p >= c["p_tha"] and (tot is None or p + nen > tot[0]) and self._thoat_noi(i, t2, g[3], cung): tot = (p + nen, i, None, p, g, t2)
                if suat < 2 or now + b * T > g[3] - 0.09 - w1 - c["du_toi"]: continue
                for _, j in BEN[i]:
                    if not san.di[j] or j in td.o_bong or san.khoang[j] and san.khoang[j][0][0] < g[3] - 0.25: continue
                    p = self._p_cap(i, j, cung, g[3], w1, w2, dt)
                    if p >= c["p_tha"] + 0.05 and (tot is None or p + nen > tot[0]) and self._thoat_noi(j, t2, g[3], cung | self.phu(i)[0]): tot = (p + nen, i, j, p, g, g[3] - 0.09 - w1)
        self.kh = tot and {"no": tot[4][3], "o": tot[1], "o2": tot[2], "p": tot[3], "goc": tot[4][0], "minh": tot[4][4], "tha": tot[5], "buoc": 1, "w1": w1, "w2": w2}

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

    def _p_noi(self, i, cung, no, w, dt=0.0):
        """Σ xác suất địch kẹt khi quả ở i (nối vào vùng `cung`) hiện lúc gốc còn w giây; dt = đoán chỗ địch sau dt giây"""
        td = self.td; vung = self.phu(i)[0] | cung; r = 0.0
        for e in td.dich:
            if e["mien"] > no - 0.05: continue
            x, y = td.cho_dich(e, dt) if dt > 0 else (e["x"], e["y"])
            if o_cua(x, y) in vung: q = td.gio_thoat(x, y, e["v"], i, vung, ()); r += td.kep(q, w) if q > 0 else 0.0
        return r

    def _p_cap(self, i, j, cung, no, w1, w2, dt=0.0):
        """NỐI CẶP: quả 1 ở i hiện lúc gốc còn w1, chạy 1 ô thả quả 2 ở j lúc còn w2 -> quả 2 bịt lối bước ngang khỏi tia quả 1. Σ (chưa kịp ra khỏi vùng 1 lúc quả 2 hiện) x (kẹt trong cả 2 vùng)"""
        td = self.td; v1 = self.phu(i)[0] | cung; v2 = v1 | self.phu(j)[0]; r = 0.0
        for e in td.dich:
            if e["mien"] > no - 0.05: continue
            x, y = td.cho_dich(e, dt) if dt > 0 else (e["x"], e["y"]); c = o_cua(x, y)
            if c not in v2: continue
            con = 1.0
            if c in v1: q1 = td.gio_thoat(x, y, e["v"], i, v1, ()); con = td.kep(q1, w1 - w2) if q1 > 0 else 1.0
            q = td.gio_thoat(x, y, e["v"], i, v2, ()); r += con * td.kep(q, w2) if q > 0 else 0.0
        return r

    def _uv_noi(self, kq, nen, ds):
        """đưa kế hoạch nối vào danh sách nước đi: sắp tới giờ thì quay lại; chưa tới giờ thì múa tự do nhưng đừng đi quá xa"""
        kh = self.kh
        if not kh: return
        c = self.tsp["ke"]; now = self.now; d = self.d; i = kh["o"]; T = O_PX / self.san.v; m = self.ban.minh; can = (abs(i % COT + 0.5 - m.x / 40) + abs(i // COT + 0.5 - m.y / 40)) * T; du = kh["tha"] - now - can * 1.15
        if du <= c["di_truoc"]:
            t = min((v[0] for k, v in kq.moi_nut() if k >> 4 == i and v[0] < kh["tha"] + 0.08), default=None)
            if t is not None: ds.append((nen.get(i, 0.0) + d["co_viec"] + d["noi"] * min(kh["p"] + 0.4, 1.2) + 2.0, "noi", i, f"nối{' CẶP' if kh['o2'] is not None else ''} gốc còn {kh['no'] - now:.2f} s, kẹt {kh['p']:.2f}", (0, t, kh["no"], max(t, kh["tha"]))))
            return
        for k, z in enumerate(ds):
            if z[1] in ("cho", "mua", "farm") and z[2] in kq.sach:
                ve = kq.sach[z[2]] + (abs(z[2] % COT - i % COT) + abs(z[2] // COT - i // COT)) * T * 1.15
                if ve > kh["tha"]: ds[k] = (z[0] - c["xa"], *z[1:])

    def _gia_mua(self, i):
        """điểm múa của ô i: phủ lối quanh địch, lệch giờ / lệch hàng với cụm đang có"""
        r = self.muc_nho.get(i)
        if r is not None: return r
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
        if self.d["mua"] <= 0 or suat <= giu or self._sat_noi(): return False
        if self._trong_cum(): return self.now - self.t_space >= self.cach      # nhịp + số quả mỗi cụm lấy ngẫu nhiên: khó đọc
        return self.now - self.t_space >= self.nghi and self.td.cum(c["cach_cum"]) < c["cum"]

    def _sat_noi(self):
        """sắp tới giờ thả quả nối: đừng múa (Space vừa bấm là phải nghỉ 0,12 s, lỡ mất giờ nối), đừng quét việc khác (nhịp dài thì bị hoãn)"""
        return self.kh is not None and -0.1 < self.kh["tha"] - self.now < 0.2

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
            if z[1] == "nhat" and z[4] in self.thieu: ds[k] = (z[0] + d["mon_thieu"] / (kq.sach[z[2]] - now + goc), *z[1:])
        self._mon_sap_no(kq, ds)
        if self.khoan_o is not None and self.khoan_o[0] in kq.sach: ds.append((nen.get(self.khoan_o[0], 0.0) + 30.0, "khoan", self.khoan_o[0], f"khoan {o_(self.khoan_o[1])}", None))
        self._uv_cham(kq, nen, ds); self._quet_don(kq, suat); self._tinh_rinh(kq, suat); self._ke_hoach(kq, suat)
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
            self._tinh_lan_can()
            for i, t in kq.sach.items():
                q = t - now
                if q > 1.5 or i in self.san.bong: continue
                g = self._gia_mua(i)
                if g >= self.tsp["mua"]["min"]: ds.append((nen.get(i, 0.0) + d["co_viec"] + d["mua"] * min(g, 1.5) / (q + goc) + (d["giu_dich"] if cv == "mua" and co == i else 0.0), "mua", i, f"nuôi gốc {g:.2f}", (0, t, MAI, t)))
        self._uv_noi(kq, nen, ds); self.mon.ung_vien(kq, nen, ds); return ds

    def _mon_sap_no(self, kq, ds):
        """món cần nằm trong vùng SẼ nổ mà kịp chạy qua nhặt rồi ra (bộ sinh đích gốc chỉ xét ô sạch; T7, T8 bỏ lỡ Giày vì vậy)"""
        d, now = self.d, self.now; mon = {cs((x.c, x.r)): x.ma for x in self.ban.mau.do if x.dem_bay <= 0 and self.can.get(x.ma) in (2, 3) and self.san.khoang[cs((x.c, x.r))] and kq.sach.get(cs((x.c, x.r)), MAI) - now > 0.9}      # gồm ô chỉ sạch SAU khi tia tan
        if not mon: return
        for k, v in kq.moi_nut():
            i = k >> 4; ma = mon.get(i)
            if ma is None: continue
            ks = self.san.khoang[i]; g = k & 15; t = v[0]
            if g >= len(ks): continue
            han = ks[g][0]
            if t - now > 1.6 or i in self.san.cam_qua or not self._ra_kip(i, t, han): continue
            ds.append((d["co_viec"] + (d["mon_1"] if self.can[ma] == 2 else d["mon_gan"]) / (t - now + d["goc"]) + (d["mon_thieu"] / (t - now + d["goc"]) if ma in self.thieu else 0.0) + d["qua_vung_no"] + (d["giu_dich"] if self.dich == ("nhat", i) else 0.0), "nhat", i, f"món {ma} trong vùng sắp nổ", ("khe", ma))); mon.pop(i)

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
        c = self.tsp["cham"]; self.nham_cham = None; m = self.ban.minh; san = self.san; now = self.now; tre = self.ts["tre_server"]; tot = None
        for n in self.ban.may:
            z = self.dich_tt.get(n.id); self._ghi_cham(n, z)
            if not n.nhot or n.guc or not n.song or not z or z["nhot"] is None: continue
            da = now - z["nhot"]; i = o_cua(n.x2, n.y2)
            if da >= c["hong_cuu"]:
                t = kq.sach.get(i)
                if t is not None and t - now <= c["toi_da"] and (tot is None or 1.0 > tot[0]): tot = (1.0, i, n.x2, n.y2, n, t - now)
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
        if tot is None: return
        p, i, px, py, n, t = tot; self.nham_cham = (i, px, py)
        if i not in kq.sach: kq.lay_dich(i)
        self.theo_cham[n.id]["nham"] = True; ds.append((nen.get(i, 0.0) + c["diem"] * p, "cham", i, f"{n.ten} đang nhốt, tới sau {t:.2f} s, còn nhốt {p:.0%}", n.id))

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
        self.giu_h = giu; self._it = {}; self._pha(); self._nhin_dich()
        self._khoan(kq, sach); ds = self._ung_vien(kq, suat, giu, sach); ds.sort(key=lambda z: -z[0]); tot = None; d = self.d; phat = d["nhot"]; co_farm = False; self.ung = ds[:6]; han_chon = self.t_dau_nhip + self.tsp["tran_chon"]; gan = [o_(o_cua(e["x"], e["y"])) for e in self.td.dich]
        for n, (x, viec, i, chu, dl) in enumerate(ds):
            if tot and (x <= tot[0] or n > 40 or time.perf_counter() > han_chon): break      # danh sách xếp theo điểm trên: đã có nước tốt mà nhịp quá dài thì thôi xét tiếp
            if viec in ("farm", "don", "mua", "noi", "nem"):
                cu = self.ts["du_dat"]; self.ts["du_dat"] = self.tsp["du_don"] if viec in ("don", "noi", "nem") else cu      # cùng mức dư với cửa duyet_don (cửa vẫn kiểm lại lúc thả)
                try: tr = self._thoat_noi(i, dl[3], dl[2]) if viec in ("don", "noi") and dl[2] < MAI else self._thoat(i, dl[3], dl[2])
                finally: self.ts["du_dat"] = cu
                if tr is None: continue
                co_farm = True; x += phat * tr[1] * (0.4 if viec in ("don", "noi", "nem") else 1.0); chu += f", trú {o_(tr[0])}"
            elif viec not in ("cham", "khoan", "ra_kip", "dinh") and self.cua.nhot_o(i): x += phat
            if i in kq.sach: x += d["nhot_duong"] * sum(self.cua.nhot_o(p[0]) for p in kq.duong(i)[:-1][:5] if p[0] != kq.i0)
            if i in kq.sach and i in kq.o_qua and viec != "cham" and any(p[0] in self.sat_dich2 for p in kq.duong(i)): x += d["qua_sat_dich"]      # băng qua ô sắp nổ ngay trước mặt địch: nó thả 1 quả là bịt lối
            if viec in ("cho", "mua", "nhat", "farm"):
                c, r = o_(i)
                if any(abs(a - c) + abs(b - r) <= 6 for a, b in gan): x += d["it_o"] * self._it_o(i)
            if i in kq.sach and self.bit:
                z = self.bit.get((kq.i0, i))
                if z and z[1] is not None and self.now - z[0] < 0.3: x += d["bit_loi"]
            if self.gian and viec not in ("cham", "khoan", "ra_kip", "dinh"):
                c, r = o_(i); x += d["gian_ra"] * max(max(0, 4 - abs(a - c) - abs(b - r)) for a, b in self.gian)
            if tot is None or x > tot[0]: tot = (x, viec, i, chu, dl)
        if not co_farm and self.o_farm is None and (tot is None or tot[1] == "cho"):
            z = self._tim_day(kq)
            if z: tot = (0.0, "day", z[0], f"đẩy thùng {o_(z[2])} mở lối", z)
        if tot and (tot[2] not in kq.sach or tot[1] == "nhat" and isinstance(tot[4], tuple) or tot[1] in ("don", "noi", "nem") and kq.sach[tot[2]] > tot[4][1] + 0.01):
            kq.lay_dich(tot[2])                                              # tới TRƯỚC khi nổ; kq.sach của ô này có thể là đường "trú chỗ khác, nổ xong mới quay lại" (lô 10:49: nối chỉ 5 và 1 quả vì lỗi này)
        tot = self._thu_loi(tot, kq, sach)
        if tot and tot[1] == "cho" and tot[3] == "rình gốc sắp nổ": self.t_dung_san = self.now
        self.dang = (tot[1], tot[2]) if tot else (None, -1)
        self.doi_ben = bool(tot and tot[1] in ("cho", "mua") and self.san.bong and self._o_thoat(kq.i0) <= self.tsp["lo_xo"]["ep"] and any(abs(e["x"] - self.ban.minh.x) + abs(e["y"] - self.ban.minh.y) < 200 for e in self.td.dich)); return tot

    doi_ben = False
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
            z = self._da_mo_loi(a[0], a[1])
            if z is not None:
                if self.now - self.t_da > 0.5: self.t_da = self.now; self.sk("pro_da", gio=round(self.ban.mau.gio, 2), bong=z[1], toi=z[2])
                return QuyetDinh(z[0], False, "da", z[1], (o_cua(a[0], a[1]), z[1]), (), 0, 0.3, False, 0, 0, "đá bóng mở lối", "")
            z = self._nhay_thoat(*a[:3], True)
            if z is not None: return z
            self.mon.cuu()
        return super()._cuu_nguy(*a)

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
            self.bam.append("spring"); self.nhay = {"h": h, "t": now, "tu": i0, "den": k, "tia": tia_bay}; self.het_nhay = now + c["tre"] + c["bay"] + 0.05
            self.sk("pro_lo_xo", gio=round(self.ban.mau.gio, 2), tu=i0, den=k, qua="bong" if j in san.bong else "thung", gap=gap, tia_luc_bay=tia_bay)
        return QuyetDinh(h, False, "nhay", k, (i0, k), (k,), 0, 0.5, False, 0, 0, "nhảy Lò xo", "")

    def _xong_nhay(self, ban, now):
        z, self.nhay = self.nhay, None; m = ban.minh
        if m is None: return
        i = o_cua(m.x2, m.y2); dung = i == z["den"]; self.hut_nhay += not dung; self.sk("pro_lo_xo_xong", dung=dung, o=i, nhot=m.nhot, khien=m.khien, tia_luc_bay=z["tia"])

    dang = (None, -1)
    def _huong(self, duong, i0, x, y, v, giu):
        if self.danh and self.dang[0] == "cham" and self.nham_cham and len(duong) <= 2 and self.dang[1] == self.nham_cham[0]:
            _, px, py = self.nham_cham
            if abs(px - x) + abs(py - y) < self.tsp["cham"]["gan_px"] + 10: return toi_diem(v, self.ts, x, y, px, py, giu)
        if self.danh and self.dang[0] == "dinh" and self.mon.o is not None and i0 == self.mon.o: return self._giu_tam(x, y, v, i0, giu)
        if self.danh and self.dang[0] == "khoan" and self.khoan_o and i0 == self.khoan_o[0]:      # về giữa làn rồi quay mặt vào thùng
            h = self.khoan_o[2]; cx, cy = tam_px(i0); return toi_diem(v, self.ts, x, y, cx if h > 1 else x, cy if h < 2 else y, giu) if (abs(y - cy) if h < 2 else abs(x - cx)) > 8 else h
        if not self.danh: return super()._huong(duong, i0, x, y, v, giu)
        if self.dang == ("nem", i0):
            h = self.mon.huong_nem(i0)
            if h is not None: return h
        i, t, roi = duong[0]
        if i != i0: return chon_huong(self.ts, v, x, y, i, giu)
        if len(duong) == 1 or roi - t > 0.03: return huong_dung(self.ts, self.san, v, x, y, giu, self.da_bong)
        return chon_huong(self.ts, v, x, y, duong[1][0], giu)

    def _giu_tam(self, x, y, v, i, giu):
        """ở yên trong ô (± ~6 px) vài phần mười giây: ép vật cản không trượt được, không có thì nhích qua lại quanh tâm"""
        cx, cy = tam_px(i); ex, ey = x - cx, y - cy; ke = dict(BEN[i]); san = self.san
        if giu is not None: ex += VEC[giu][0] * v * 0.016; ey += VEC[giu][1] * v * 0.016      # phím ăn sau 1-2 nhịp
        if max(abs(ex), abs(ey)) <= 6:
            for h in ((giu, 0, 1, 2, 3) if giu is not None else (0, 1, 2, 3)):
                j = ke.get(h); e = ey if h < 2 else ex
                if (j is None or san.luoi[j] != "0" or j in san.bong and not self.da_bong) and abs(e) <= 4: return h
            if giu is not None and (ex * VEC[giu][0] + ey * VEC[giu][1]) < 5: return giu
        return (1 if ex > 0 else 0) if abs(ex) >= abs(ey) else (3 if ey > 0 else 2)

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
        if viec != "khoan":
            r = self.mon.nhip(x, y, h, i0, suat, muc)
            if r is not None: return n, r[0], r[1]
        if viec == "khoan" or muc or suat <= 0 or now - self.t_space < ts["nghi_space"] or i0 in self.san.bong: return super()._dat(x, y, h, i0, viec, dich, dl, suat, muc) if viec != "khoan" else (n, False, "dang_khoan")
        tre = (time.perf_counter() - self.t_dau_nhip) > tsp["tran_dat"] and not self.nhe      # nhịp này đã dài: hoãn việc duyệt sang nhịp sau (nhịp đó không quét đòn)
        d = self.td.don(i0, now, self.suc) if self.td.dich else None
        p = d.p if d is not None else 0.0; c = tsp["ke"]; v = 0.0      # p = bảng đo thật: địch cần bao lâu để ra so với giờ còn lại
        ra = d is not None and (p >= tsp["p_ra"] if not d.goc else d.w >= c["w"][0] and p >= c["p_tha"]) and self.noi_dem.get(round(d.no, 1), 0) < c["qua"]
        kh = self.kh; cap = 0
        if kh and kh["o2"] is not None and self.td.dich and i0 == (kh["o"] if kh["buoc"] == 1 else kh["o2"]):      # nối cặp: chấm bằng xác suất của CẢ cặp, đúng cửa giờ từng quả
            w = kh["no"] - now - tsp["tre_hien"]; cung = set().union(*(b[2] for b in self.td.bong if abs(b[3] - kh["no"]) < 0.05), set())
            if cung and abs(w - (kh["w1"] if kh["buoc"] == 1 else kh["w2"])) <= c["lech_w"]:
                p2 = self._p_cap(i0, kh["o2"], cung, kh["no"], w, kh["w2"]) if kh["buoc"] == 1 else self._p_noi(i0, cung, kh["no"], w)
                if p2 >= c["p_tha"]:
                    no, goc, _, som = self.td.no_luc(i0, now, self.suc)
                    if goc and abs(no - kh["no"]) < 0.06: ra = True; p = p2; cap = kh["buoc"]; d = Don(i0, now, no, w, p2, "cap", tuple(g[0] for g in goc), d.nham if d else (), som)
        if d is not None and ra:
            if not (self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.02):
                if tre: self.hoan = True; self.cho_tha = (i0, viec, dich, dl); return n, False, "hoan_nhip_sau"
                kich = self.cua.gio_bi_kich(i0)
                ks = self.san.khoang[i0]
                if kich is not None and kich < (ks[0][0] if ks else d.no) - 0.05 and self._thoat(i0, now, kich) is None and p < 0.85:      # chỉ lo gốc KHÁC nổ sớm hơn gốc mình đang nối (cùng thước giờ xấu nhất)
                    vi = "bi_kich_ngay"; ok = False
                else:
                    ok, vi, du = self.cua.duyet_don(x, y, h, suat)
                    if ok and not self._con_thoat(i0, tsp["thoat"]["don"]): ok, vi = False, "ep_goc"
                    if ok and self._bit_sau_tha(x, y): ok, vi = False, "bit_cua"
                if ok and cap: kh["buoc"] = 2; kh["o"] = kh["o2"]; kh["tha"] = kh["no"] - tsp["tre_hien"] - kh["w2"]; self.kh = None if cap == 2 else kh
                if ok: k = round(d.no, 1); self.noi_dem[k] = self.noi_dem.get(k, 0) + 1; self._ghi_don(d, i0, x, y, du, d.kieu, n, v); return n, True, ""
                self.bac_dat = (i0, now, vi); self.vi_don = vi; self.dem_bac[vi] = self.dem_bac.get(vi, 0) + 1
        if tre and (n and self.so_thung(i0)[1] > 0 or viec == "mua" and self._cho_mua(suat)) and not (self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.03):
            self.hoan = True; self.cho_tha = (i0, viec, dich, dl); return n, False, "hoan_nhip_sau"
        goc = super()._dat(x, y, h, i0, viec, dich, dl, suat, muc)
        if goc[1]: self._ghi_don(None, i0, x, y, 0.0, "farm", n); return goc
        if viec == "mua" and self._cho_mua(suat) and self._gia_mua(i0) >= max(tsp["mua"]["min"], 0.8 * self._gia_mua(dich)):
            if self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.03: return n, False, self.bac_dat[2]
            ok, vi, self.cua.kq_thu = self.cua.duyet_dat(x, y, h, suat)
            if ok and not self._con_thoat(i0, tsp["thoat"]["mua_sat" if self._may_sat() else "mua"]): ok, vi = False, "ep_goc"
            if ok and self._bit_sau_tha(x, y): ok, vi = False, "bit_cua"
            if not ok and vi in ("ep_goc", "bit_cua"): self.n_cum = 99                    # ngừng cụm đang rải, xoay ra phía trống
            if ok:
                c = tsp["mua"]
                if not self._trong_cum(): self.t_cum, self.n_cum, self.o_cum = now, 0, []; self.qua = random.choice(c["qua"]); self.nghi = random.uniform(*c["nghi"])
                self.n_cum += 1; self.o_cum.append(i0); self.cach = random.uniform(*c["cach"]); self._ghi_don(None, i0, x, y, 0.0, "mua", n); return n, True, ""
            self.bac_dat = (i0, now, vi)
        return goc

    def _bit_sau_tha(self, x, y):
        """thả quả này rồi, máy gần thả ngay 1 quả vào lối ra thì mình có hết đường không (thử trên sân đã có quả của mình)"""
        kq = self.cua.kq_thu
        if not kq or not kq.sach: return False
        return self._bit_duoc(self.cua.san_thu, x, y, kq.duong(min(kq.sach, key=kq.sach.get))) is not None

    def _con_thoat(self, i0, can):
        """thả quả này rồi còn ít nhất `can` ô thoát (không đi sát địch, không dính tia nào kể cả cụm vừa rải) trong 5 bước; không địch nào gần thì thôi xét"""
        c, r = o_(i0)
        if not any(abs(e["x"] / 40 - c - 0.5) + abs(e["y"] / 40 - r - 0.5) <= 7 for e in self.td.dich): return True
        return self._o_thoat(i0, self.cua.san_thu, 6, can) >= can

    def _ghi_don(self, d, i0, x, y, du, kieu, thung, v=0.0):
        """ghi mọi quả thả ra; chỉ đòn thật (d) mới tính là kiểu vừa dùng"""
        self.so_don += 1; cx, cy = tam_px(i0); no, goc, _, _ = self.td.no_luc(i0, self.now, self.suc); self.nho.clear(); self.hang.clear()
        if d is not None: self.kieu_cu = kieu
        self.sk("pro_don", so=self.so_don, kieu=kieu, o=i0, gio=round(self.ban.mau.gio, 2), truoc=round(no - self.now - self.tsp["tre_hien"], 2), p=round(d.p, 2) if d else 0, nham=list(d.nham) if d else [], goc=[g[0] for g in goc], goc_dich=sum(not g[4] for g in goc),
                gan=round(min((abs(e["x"] / 40 - i0 % COT - 0.5) + abs(e["y"] / 40 - i0 // COT - 0.5) for e in self.td.dich), default=99), 1), tu_rinh=d is not None and self.now - self.t_dung_san < 1.5, keo_som=d.som if d else 0, du=round(du, 3), lech=(round(x - cx), round(y - cy)), thung=thung, v=round(v, 2), ke=bool(self.kh and d is not None and abs(self.kh["no"] - d.no) < 0.12), pha=self.pha, cum=self.td.cum(), toc=round(self.san.v))
