"""NÃO CHUYÊN NGHIỆP (HLM36) = não né (nao/viec.py) + MÚA BOM + NỐI SÁT NÚT. Bước 1: chưa dùng món tấn công, không khiên tay.

    nao = NaoPro(so, ts, tsp, su_kien); qd = nao.quyet(ban, tam, s, sks, giu); nao.bam = [món cần bấm nhịp này]
1 luật cứng (cua_pro.py: không dính + còn đường sống), còn lại là điểm (thong_so_pro.json, đổi theo pha farm / xen / full).
Việc thêm: "don" (tới ô thả quả nối nhắm địch), "mua" (nuôi gốc lệch giờ), "cham" (địch hết đồ cứu), "khoan" (mở hốc đầu trận).
tsp["danh"] = false: gọi thẳng não né, quyết định y hệt.
"""
import time
from collections import deque
from dich_pro import TinhDon
from cua_pro import CuaPro
from duong import BEN, VEC, MAI, N, cs, o_, o_cua, tam_px, buoc_tu, phu_nho
from giu_phim import toi_diem, huong_tru, chon_huong
from thong_tin import ThongTin, HUONG
import viec as _viec
from viec import BoNao
from kieu import O_PX

_viec.TEN_VIEC.update(don="RA ĐÒN", mua="múa bom", cham="LAO TỚI CHẠM", khoan="khoan mở hốc")
MON_PHU = {27: 4, 45: 4, 50: 4, 51: 4, 54: 4}                 # Sâm, Khiên, Đinh, Bom radio, Radar rơi trong trận: có lợi, nhặt khi tiện


class TinPro(ThongTin):
    """chỉ số GỐC không lẫn Sâm / Superman; sắp hết Sâm thì tính đường bằng tốc gốc"""
    sam_tu = None; sam_bam = None; tsp = None
    def xoa(self): super().xoa(); self.sam_tu = self.sam_bam = None; self.goc_that = None; self.sup_tu = None

    def cap_nhat(self, s, ban, sks=(), tam=None):
        super().cap_nhat(s, ban, sks, tam); m = self.minh; now = s["t"]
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


def huong_dung(ts, san, v, x, y, giu=None):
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
    return huong_tru(ts, san, v, x, y, giu)


class NaoPro(BoNao):
    def __init__(self, so, ts, tsp, su_kien=None, xem=False):
        self.tsp, self.sk = tsp, su_kien or (lambda *a, **k: None); self.danh = tsp["danh"]; self.bam = []; super().__init__(so, ts, xem)
        if self.danh:
            self.tt = TinPro(ts); self.tt.tsp = tsp; self.cua = CuaPro(so, ts, tsp, self.tt); self.td = TinhDon(tsp); self.d_pha = {k: {**ts["diem"], **tsp["diem_" + k]} for k in ("farm", "xen", "full")}; self.xoa()

    def xoa(self):
        super().xoa(); self.bam = []
        self.pha = "farm"; self.nho = {}; self.hang = deque(); self.kieu_cu = ""; self.so_don = 0; self.t_cum = -9.0; self.n_cum = 0; self.dich_tt = {}; self.don_i0 = None; self.n_khoan = 0; self.t_khoan = -9.0; self.khoan_o = None; self.pet = 0; self.t_minh_nhot = None
        self.hut_khoan = 0; self.o_do, self.tui = [], {}; self._it = {}; self.sat_dich = set(); self.muc_nho = {}

    def dat_do(self, o_do, tui): self.o_do, self.tui = list(o_do), tui
    def con(self, mon): return max(0, self.tui.get(mon, 0)) if mon in self.o_do[:8] else 0

    # ---- 1 nhịp ----
    def quyet(self, ban, tam, s, sks, giu):
        if not self.danh: return super().quyet(ban, tam, s, sks, giu)
        self.t_dau_nhip = time.perf_counter(); self.bam = []; self.s_tho = s; self.sks = sks
        if any(k.loai == "tran_moi" for k in sks): self.xoa(); sks = [k for k in sks if k.loai != "tran_moi"]
        self.d = self.d_pha[self.pha]
        if ban.trong_tran and ban.minh is not None and ban.minh.nhot and self.t_minh_nhot is None: self.t_minh_nhot = s["t"]
        if ban.minh is not None and not ban.minh.nhot and self.t_minh_nhot is not None:
            self.pet += self.t_kim_bam is None; self.sk("pro_thoat", sau=round(s["t"] - self.t_minh_nhot, 3), nho="pet" if self.t_kim_bam is None else "kim"); self.t_minh_nhot = None
        if self.t_minh_nhot is None: self.t_kim_bam = None
        return super().quyet(ban, tam, s, sks, giu)

    t_kim_bam = None
    def kim_ngay(self, now, ban):
        """mình bị nhốt: pet cứu trong 0,01-0,10 s nên chờ ~0,12 s rồi mới Kim; địch sắp chạm tới thì bấm luôn"""
        c = self.tsp["pet"]; m = ban.minh
        if self.t_minh_nhot is None or self.pet >= c["toi_da"] or now - self.t_minh_nhot > c["cho"]: return True
        return any(n.song and not n.guc and not n.nhot and (abs(n.x2 - m.x) + abs(n.y2 - m.y)) / 333.0 < c["dich_kip"] for n in ban.may)

    def _dich(self):
        """trạng thái từng địch cho TinhDon + đếm số lần nó thoát nhốt"""
        now = self.now; tho = {n["id"]: n for n in self.s_tho["nguoi"]}; ds = []
        for n in self.ban.may:
            z = self.dich_tt.setdefault(n.id, {"nhot": None, "cuu": 0, "khien": 0, "bt": 0.0, "k": 0}); t = tho.get(n.id) or {}
            if n.nhot and z["nhot"] is None: z["nhot"] = now
            elif not n.nhot and z["nhot"] is not None:
                if not n.guc and n.song: z["cuu"] += 1; z["bt"] = now + 0.96
                z["nhot"] = None
            if n.khien and not z["k"]: z["khien"] += 1; z["kt"] = now + 2.97
            z["k"] = n.khien
            if not n.song or n.guc or n.nhot: continue
            mien = max(z["bt"] if n.bat_tu else 0.0, z.get("kt", 0.0) if n.khien else 0.0, now + 0.3 if n.bat_tu or n.khien else 0.0)
            ds.append({"id": n.id, "x": n.x2, "y": n.y2, "v": max(33.3 * (t.get("toc") or 6), 120.0), "h": HUONG.get(t.get("huong")) if t.get("di") else None, "mien": mien})
        return ds

    def _pha(self):
        g = self.tt.goc or (0, 0, 0); c = self.tsp["du_ban"]; pha = "farm"
        if g[0] >= c["bong"] and g[1] >= c["suc"] and g[2] >= c["toc"]: pha = "xen"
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
        self.luot = not getattr(self, "luot", False)
        if suat <= 0 or not td.dich or not self.luot: return            # cách nhịp quét 1 lần: nhịp nào cũng quét thì p99 vượt 6 ms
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
                x = td.don(i, t, self.suc); t2 = goc - ts["tre_hien"] - ts["w_dich"]                      # tới sớm thì đợi: thả lúc gốc còn đúng w_dich giây
                if t2 > t + 0.1 and t2 - now < ts["tam_nhin"]:
                    z = td.don(i, t2, self.suc)
                    if z and (x is None or z.p > x.p + 0.1): x, t = z, t2
            elif len([j for _, j in BEN[i] if self.san.di[j]]) <= 2: x = td.don(i, t, self.suc)      # hành lang hẹp: có thể bịt lối
            self.nho[i] = (now, x, t)

    def _gia_mua(self, i):
        """điểm múa của ô i: phủ lối quanh địch, lệch giờ / lệch hàng với cụm đang có"""
        r = self.muc_nho.get(i)
        if r is not None: return r
        phu = self.phu(i)[0]; g = sum(self.lan_can.get(j, 0.0) for j in phu)
        trong = self._trong_cum()
        for b in self.td.bong:
            if trong and b[4] and b[3] - self.t_cum > 2.5: continue           # quả cùng cụm đang rải: thẳng hàng nhau là tốt
            if b[4] and (i in b[2] or b[1] in phu): g *= 0.55            # dính chuỗi với quả mình đang có: cùng giờ nổ, kém khó đoán
        self.muc_nho[i] = g; return g

    def _cho_mua(self, suat):
        c = self.tsp["mua"]; m = self.ban.minh; giu = min(c["giu"], m.bong // 3)
        if self.d["mua"] <= 0 or suat <= giu: return False
        if self._trong_cum(): return self.now - self.t_space >= 0.12
        return self.now - self.t_space >= c["nghi"] and self.td.cum(c["cach_cum"]) < c["cum"]

    def _trong_cum(self):
        """đang rải dở 1 cụm (hàng 2-3 quả thả liền)"""
        c = self.tsp["mua"]; return self.now - self.t_cum < c["cach_cum"] and 0 < self.n_cum < c["qua"]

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
        if self.khoan_o is not None and self.khoan_o[0] in kq.sach: ds.append((nen.get(self.khoan_o[0], 0.0) + 30.0, "khoan", self.khoan_o[0], f"khoan {o_(self.khoan_o[1])}", None))
        self._uv_cham(kq, nen, ds); self._quet_don(kq, suat); cv, co = self.dich; gan_dich = [o_cua(e["x"], e["y"]) for e in self.td.dich]
        for i, (_, x, t) in self.nho.items():
            if x is None: continue
            p = self._diem_don(x)
            if p < self.tsp["p_vet"]: continue
            q = max(t - now, 0.0); han = MAI if x.w > 2.0 else x.no
            ds.append((nen.get(i, q * d["giay_di"]) + d["co_viec"] + d["don"] * p / (q + goc) + (d["giu_dich"] if cv == "don" and co == i else 0.0), "don", i, f"{x.kieu} p {x.p:.2f} báo trước {x.w:.2f} s", (0, t, han, t)))
        self.muc_nho = {}; self.lan_can = {}
        if self._cho_mua(suat):
            for i in gan_dich:
                for j, b in buoc_tu(self.san, [i], 4).items(): self.lan_can[j] = self.lan_can.get(j, 0.0) + 0.12 / (1 + b)
            for i, t in kq.sach.items():
                q = t - now
                if q > 1.5 or i in self.san.bong: continue
                g = self._gia_mua(i)
                if g >= self.tsp["mua"]["min"]: ds.append((nen.get(i, 0.0) + d["co_viec"] + d["mua"] * min(g, 1.5) / (q + goc) + (d["giu_dich"] if cv == "mua" and co == i else 0.0), "mua", i, f"nuôi gốc {g:.2f}", (0, t, MAI, t)))
        return ds

    def _uv_cham(self, kq, nen, ds):
        """địch bị nhốt quá lâu chưa thoát = hết đồ cứu: lao tới chạm, chỉ theo đường an toàn"""
        c = self.tsp["cham"]; self.nham_cham = None
        for n in self.ban.may:
            z = self.dich_tt.get(n.id)
            if not n.nhot or n.guc or not n.song or not z or z["nhot"] is None or self.now - z["nhot"] < c["hong_cuu"]: continue
            i = o_cua(n.x2, n.y2); t = kq.sach.get(i)
            if t is None or t - self.now > c["toi_da"]: continue
            ds.append((nen.get(i, 0.0) + c["diem"], "cham", i, f"{n.ten} nhốt {self.now - z['nhot']:.1f} s, tới sau {t - self.now:.1f} s", n.id)); self.nham_cham = (i, n.x2, n.y2)

    def _chon(self, kq, suat, giu, sach):
        if not self.danh: return super()._chon(kq, suat, giu, sach)
        self.giu_h = giu; self._it = {}; self._pha(); self.td.moi_nhip(self.ban, self.tam, self.san, self.now, self._dich(), self.tt.bong_minh); self.sat_dich = {j for e in self.td.dich for i in (o_cua(e["x"], e["y"]),) for j in (i, *(k for _, k in BEN[i]))}; self.sat_dich2 = self.sat_dich | {k for j in self.sat_dich for _, k in BEN[j]}
        self._khoan(kq, sach); ds = self._ung_vien(kq, suat, giu, sach); ds.sort(key=lambda z: -z[0]); tot = None; d = self.d; phat = d["nhot"]; co_farm = False; self.ung = ds[:6]; gan = [o_(o_cua(e["x"], e["y"])) for e in self.td.dich]
        for n, (x, viec, i, chu, dl) in enumerate(ds):
            if tot and (x <= tot[0] or n > 40): break
            if viec in ("farm", "don", "mua"):
                cu = self.ts["du_dat"]; self.ts["du_dat"] = self.tsp["du_don"] if viec == "don" else cu      # cùng mức dư với cửa duyet_don (cửa vẫn kiểm lại lúc thả)
                try: tr = self._thoat(i, dl[3], dl[2])
                finally: self.ts["du_dat"] = cu
                if tr is None: continue
                co_farm = True; x += phat * tr[1] * (0.4 if viec == "don" else 1.0); chu += f", trú {o_(tr[0])}"
            elif viec not in ("cham", "khoan") and self.cua.nhot_o(i): x += phat
            if i in kq.sach: x += d["nhot_duong"] * sum(self.cua.nhot_o(p[0]) for p in kq.duong(i)[:-1][:5] if p[0] != kq.i0)
            if i in kq.sach and i in kq.o_qua and viec != "cham" and any(p[0] in self.sat_dich2 for p in kq.duong(i)): x += d["qua_sat_dich"]      # băng qua ô sắp nổ ngay trước mặt địch: nó thả 1 quả là bịt lối
            if viec in ("cho", "mua", "nhat", "farm"):
                c, r = o_(i)
                if any(abs(a - c) + abs(b - r) <= 6 for a, b in gan): x += d["it_o"] * self._it_o(i)
            if tot is None or x > tot[0]: tot = (x, viec, i, chu, dl)
        if not co_farm and self.o_farm is None and (tot is None or tot[1] == "cho"):
            z = self._tim_day(kq)
            if z: tot = (0.0, "day", z[0], f"đẩy thùng {o_(z[2])} mở lối", z)
        if tot and tot[2] not in kq.sach: kq.lay_dich(tot[2])
        self.dang = (tot[1], tot[2]) if tot else (None, -1); return tot

    def _cuu_nguy(self, *a):
        if self.danh: self.sk("pro_het_duong", gio=round(self.ban.mau.gio, 2)) if self.now - getattr(self, "_t_hd", -9) > 0.5 else None; self._t_hd = self.now
        return super()._cuu_nguy(*a)

    dang = (None, -1)
    def _huong(self, duong, i0, x, y, v, giu):
        if self.danh and self.dang[0] == "cham" and self.nham_cham and len(duong) <= 2 and self.dang[1] == self.nham_cham[0]:
            _, px, py = self.nham_cham
            if abs(px - x) + abs(py - y) < 60: return toi_diem(v, self.ts, x, y, px, py, giu)
        if self.danh and self.dang[0] == "khoan" and self.khoan_o and i0 == self.khoan_o[0]:      # về giữa làn rồi quay mặt vào thùng
            h = self.khoan_o[2]; cx, cy = tam_px(i0); return toi_diem(v, self.ts, x, y, cx if h > 1 else x, cy if h < 2 else y, giu) if (abs(y - cy) if h < 2 else abs(x - cx)) > 8 else h
        if not self.danh: return super()._huong(duong, i0, x, y, v, giu)
        i, t, roi = duong[0]
        if i != i0: return chon_huong(self.ts, v, x, y, i, giu)
        if len(duong) == 1 or roi - t > 0.03: return huong_dung(self.ts, self.san, v, x, y, giu)
        return chon_huong(self.ts, v, x, y, duong[1][0], giu)

    # ---- khoan mở hốc đầu trận ----
    def _khoan(self, kq, sach):
        """chọn (ô đứng, thùng, hướng) để khoan: đường ít thùng nhất từ chỗ mình ra vùng trống rộng nhất. Đứng đúng ô + nhìn đúng hướng thì bấm"""
        c = self.tsp["khoan"]; self.khoan_o = None; now = self.now; gio = self.ban.mau.gio
        if gio < 0.1 or gio > c["den_gio"] or self.n_khoan >= c["toi_da"] or self.con("drill") <= 0 or self.hut_khoan >= 3 or not sach: return
        if self.t_khoan > 0 and self.o_khoan is not None:
            if self.ban.luoi[self.o_khoan] == "0": self.n_khoan += 1; self.sk("pro_khoan", o=o_(self.o_khoan), sau=round(now - self.t_khoan, 3), gio=round(gio, 2)); self.o_khoan = None
            elif now - self.t_khoan < c["cho"]: self.khoan_o = self.khoan_dang; return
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
        if viec == "khoan" or muc or suat <= 0 or now - self.t_space < ts["nghi_space"] or i0 in self.san.bong: return super()._dat(x, y, h, i0, viec, dich, dl, suat, muc) if viec != "khoan" else (n, False, "dang_khoan")
        d = self.td.don(i0, now, self.suc) if self.td.dich else None
        if d is not None:
            p = self._diem_don(d); ra = p >= tsp["p_ra"] or p >= tsp["p_vet"] and d.w < tsp["w_min"] + tsp["w_vet"]
            if ra and not (self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.02):
                kich = self.cua.gio_bi_kich(i0)
                if kich is not None and kich < d.no - 0.05 and self._thoat(i0, now, kich) is None and p < 0.85: vi = "bi_kich_ngay"; ok = False
                else:
                    ok, vi, du = self.cua.duyet_don(x, y, h, suat)
                    if ok and not self._con_thoat(i0, tsp["thoat"]["don"]): ok, vi = False, "ep_goc"
                if ok: self._ghi_don(d, i0, x, y, du, d.kieu, n); return n, True, ""
                self.bac_dat = (i0, now, vi)
        goc = super()._dat(x, y, h, i0, viec, dich, dl, suat, muc)
        if goc[1]: self._ghi_don(None, i0, x, y, 0.0, "farm", n); return goc
        if viec == "mua" and self._cho_mua(suat) and self._gia_mua(i0) >= max(tsp["mua"]["min"], 0.8 * self._gia_mua(dich)):
            if self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.03: return n, False, self.bac_dat[2]
            ok, vi, _ = self.cua.duyet_dat(x, y, h, suat)
            if ok and not self._con_thoat(i0, tsp["thoat"]["mua"]): ok, vi = False, "ep_goc"
            if ok:
                if not self._trong_cum(): self.t_cum, self.n_cum = now, 0
                self.n_cum += 1; self._ghi_don(None, i0, x, y, 0.0, "mua", n); return n, True, ""
            self.bac_dat = (i0, now, vi)
        return goc

    def _con_thoat(self, i0, can):
        """thả quả này rồi còn ít nhất `can` ô thoát (không đi sát địch, không dính tia nào kể cả cụm vừa rải) trong 5 bước; không địch nào gần thì thôi xét"""
        c, r = o_(i0)
        if not any(abs(e["x"] / 40 - c - 0.5) + abs(e["y"] / 40 - r - 0.5) <= 7 for e in self.td.dich): return True
        return self._o_thoat(i0, self.cua.san_thu, 6, can) >= can

    def _ghi_don(self, d, i0, x, y, du, kieu, thung):
        """ghi mọi quả thả ra; chỉ đòn thật (d) mới tính là kiểu vừa dùng"""
        self.so_don += 1; cx, cy = tam_px(i0); no, goc, _, _ = self.td.no_luc(i0, self.now, self.suc); self.nho.clear(); self.hang.clear()
        if d is not None: self.kieu_cu = kieu
        self.sk("pro_don", so=self.so_don, kieu=kieu, o=i0, gio=round(self.ban.mau.gio, 2), truoc=round(no - self.now - self.tsp["tre_hien"], 2), p=round(d.p, 2) if d else 0, nham=list(d.nham) if d else [], goc=[g[0] for g in goc], goc_dich=sum(not g[4] for g in goc),
                keo_som=d.som if d else 0, du=round(du, 3), lech=(round(x - cx), round(y - cy)), thung=thung, pha=self.pha, cum=self.td.cum(), toc=round(self.san.v))
