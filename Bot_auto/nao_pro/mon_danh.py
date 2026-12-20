"""DÙNG MÓN TẤN CÔNG (người dùng 19/12/2026: dùng ngay, đổi kiểu liên tục). Không gửi phím: thêm tên món vào nao.bam, trả Space.

  kip   Bóng điều khiển kiểu NHANH: thả ở cuối cụm (tia chạm cụm) -> chạy ra khỏi tia -> Space kích ngay (~0,2-0,5 s). KHÔNG đặt rồi chờ. Còn quả trên sàn thì mọi Space = kích
  nem   Phi tiêu: ném vào cụm của MÌNH cho nổ nhanh từ xa. Tốc / tầm đo ngay từ bộ nhớ (0x7bd448); chưa đo thì chỉ ném khi đứng NGOÀI vùng nổ hoặc có khiên
  dinh  Khiên -> Đinh dưới chân -> bóng (nổ ngay), khi máy ở sát trong chỗ chật. Mỗi bước chờ bộ nhớ xác nhận
Chấm CHUNG một thang: p (tổng xác suất địch không kịp ra) + he_v * V (mức phủ vùng địch). Ngưỡng hạ dần khi món còn nhiều so với giờ còn lại, tăng khi đã xài nhanh.
"""
import struct
from dataclasses import replace as _dn_thay
from duong import BEN, VEC, buoc_tu, cs, o_, o_cua, tam_px
from kieu import COT, HANG, O_PX
from nguy import dien_tich_chong
from nap_mon import nap_mon
vong, _dn = nap_mon("vong", "don_no")

KHIEN = {"shield": 2.97, "shieldplus": 2.97, "tshield": 4.97}      # giây che. Không chia cứng (người dùng 19/12): hết đường hoặc chủ động vào dame. Khiên đội (tshield) trước đây bị bỏ quên; Khiên Plus HLM36 không mang nữa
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

    def duoc(self, mon, dg, luot=False): return dg[0] + self.ts["he_v"] * min(dg[1], 1.5) >= self.nguong(mon, luot)

    def nem(self, dg):
        """Phi tiêu: phải có địch không kịp ra (p), KHÔNG ném chỉ vì phủ được nhiều ô: 12 lần ném 4 trận 19/12, 5 lần p ~0 và trúng 1 / 12 tuy bom nổ đúng giờ 11 / 12"""
        return dg[0] >= self.ts["p_nem"] and self.duoc("dart", dg)

    def ranh(self, now): return now - self.m.t_danh >= (self.ts["cach_co_khien"] if self.m.nao.cua.khien_con() > 0.6 else self.ts["cach_don"])      # đang có khiên: đánh tiếp liền tay

    def dinh(self, dg, luot=False): return dg[0] >= self.ts["p_dinh"] and self.duoc("pin", dg, luot)      # luot: Đinh lướt không tốn khiên

    def du_khien(self):
        """được dùng khiên để CHỦ ĐỘNG đánh không: bộ 19/12 12:00 chỉ còn 2 Khiên + 1 Khiên đội nên chừa 1 cái để cứu mạng, ~40 s cuối thì xả hết"""
        m = self.m; return m.con("khien") > (self.ts["chua_khien"] if (m.nao.ban.mau.con or 0) > self.ts["xa_khien"] else 0)

    def khien_lao(self, can, cho):
        """đáng bật khiên băng tia đi chạm không: can = giây phải đi, cho = giây tới nếu đợi đường an toàn (None: không có đường). Giết 1 máy đáng giá hơn mọi đòn khác"""
        dai = 4.97 if self.m.con("tshield") else 2.97; return can < dai - 0.5 and (cho is None or cho - can > 0.7) and self.m.con("khien") > 0

    def dat_dinh(self, dg):
        """đặt Đinh là chắc chắn thả: địch phải đang kẹt, trừ phần địch sắp dính quả khác (danh_gia đã bỏ địch đang khiên / bất tử)"""
        n = self.m.nao; now = n.now; sap = set()
        for b in n.td.bong:
            if b[3] < now + 0.35: sap |= b[2]
        p = dg[0] * sum(o_cua(e["x"], e["y"]) not in sap for e in n.td.dich if e["id"] in dg[2]) / max(len(dg[2]), 1); return p >= self.ts["p_dinh"]

    def bay(self, i0, loi):
        """(đáng đặt Bẫy chuột, đáng đặt Keo / Vỏ chuối) ở ô này: ô địch hay qua (lan_can cao), ít lối"""
        muc = self.m.nao.lan_can.get(i0, 0.0); c = self.ts["bay"]["muc"]; return muc >= c * 0.4, loi <= 2 and muc >= c or muc >= c * 2

    def tang_hinh(self, now):
        n = self.m.nao; return n.muon < self.ts["tang_hinh_muon"] and now > self.m.het_tang and n.ban.minh.bong >= 5 and n.ban.mau.con > 8


class MonDanh:
    def __init__(self, nao): self.nao = nao; self.ts = nao.tsp["mon"]; self.sk = nao.sk; self.khi = KhiNao(self); self.toc_pt = None; self.tre_pt = None; self.xoa()

    def xoa(self):
        self.dl = _dn.Dinh(); self.t_thu_luot = -9.0; self.vi_luot = ""; self.t_mon = {}; self.hut = {}; self.so = {"remote": 3, "dart": 3, "pin": 3, "khien": 3}; self.kip = None; self.t_kich = -9.0; self.buoc = None; self.t = 0.0; self.o = None; self.t_danh = -9.0; self.cho_nem = None; self.dinh_cu = set(); self.khien_tay = -9.0; self.luot = 0; self.kieu_cu = ""; self.da_dung = {}; self.t_bay = -9.0; self.cho_bay = None; self.o_bay = {}; self.het_tang = -9.0; self.hb = 0; self.dinh_bay = {}; self.t_mo_xong = -9.0; self.n_o_bay = True; self.nem_bo = None
        self.t_nem_bo = {}; self.nho_nem = {}; self._nem_uv = {}; self.t_tim_nem = -9.0

    # ---- đồ ----
    def con(self, mon):
        if mon == "khien": return sum(self.con(m) for m in KHIEN)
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

    def _bam(self, mon, now):
        if self.nao.mo_bang: return False                                 # bảng V đang mở: phím bị nuốt (19/12 trận 105248 giây 43,9: mất 1 lần mở đòn Đinh)
        if self.con(mon) <= 0 or now - self.t_mon.get(mon, -9) < self.ts["nghi_mon"] or now - max(self.t_mon.values(), default=-9) < self.ts["cach_bam"]: return False
        self.t_mon[mon] = now; self.nao.bam.append(mon); self.da_dung[mon] = self.da_dung.get(mon, 0) + 1; return True

    def ghi(self, now, kieu, dg, o, no, **kw):
        n = self.nao; self.kieu_cu = kieu; self.t_danh = now; n.kieu_cu = kieu; n.hang.clear(); n.nho.clear()
        self.sk("pro_mon", kieu=kieu, o=o, gio=round(n.ban.mau.gio, 2), p=round(dg[0], 2), v=round(dg[1], 2), nham=dg[2], cum=dg[3], vung=sorted(dg[4]), no=round(no - now, 2), **kw)

    # ---- ĐINH LƯỚT (phần món: ../mon/don_no.Dinh; duyệt sống: cua_pro.duyet_luot; NaoPro._nhip_luot giữ phím) ----
    def _tt_luot(self, suat):
        n = self.nao; tt = n._tt_chung(suat); return _dn_thay(tt, tui=n.tui, cho_space=frozenset(c[0] for c in n.cua.cho), xa_minh=frozenset(cs(n.ban.bong[i].o) for i in n.cua.xa if i in n.ban.bong))

    def duyet_luot(self, tt, o, h, cho=None):
        n = self.nao; vao, ngang, cuoi = self.dl.diem_luot(o, h); dy = tt.y - tam_px(o)[1]; L = _dn.LUOT; co = o in n.cua.dinh
        if cho is None: cho = 0.0 if co and _dn.dy_du(tt.v)[0] <= dy <= _dn.dy_du(tt.v)[1] else 0.02 if co else max(0.1 - (n.now - self.dl.t_pin), 0.02) if self.dl.dang and self.dl.t_pin else 0.1
        return n.cua.duyet_luot(n.ban.minh.x, n.ban.minh.y, o, h, vao, ngang, cuoi, _dn.nguong_luot(tt.v, dy if cho <= 0 else L["dy"]), cho)

    def mo_luot(self, i0, suat):
        """mở đòn Đinh lướt ngay tại ô đang đứng: máy đang kẹt trong tia + có đường lướt sống -> bool"""
        n = self.nao; now = n.now
        if now - self.t_thu_luot < self.ts["luot"]["nghi"]: return False
        self.t_thu_luot = now; dg = n.td.danh_gia([i0], now + 0.25, 0.1, n.suc)
        if not self.khi.dinh(dg, True): return False
        tt = self._tt_luot(suat); x = self.dl.xet_luot(tt, i0); vi = x.ly_do
        if x.duoc:
            ok, vi = self.duyet_luot(tt, i0, x.h)
            if not ok:                                                        # hướng này cửa bác: thử hướng kia
                x2 = self.dl.xet_luot(tt, i0, (x.h,))
                if x2.duoc: x = x2; ok, vi = self.duyet_luot(tt, i0, x.h)
        if not x.duoc or not ok:
            if vi != self.vi_luot: self.vi_luot = vi; self.sk("pro_luot_khong", vi=vi, o=i0, gio=round(n.ban.mau.gio, 2), p=round(dg[0], 2))
            return False
        self.vi_luot = ""; self.dl.mo_luot(tt, x.h); self.dg = dg; self.sk("pro_luot_mo", o=i0, h=x.h, gio=round(n.ban.mau.gio, 2), p=round(dg[0], 2), toc=round(tt.v), lech=(round(tt.x - tam_px(i0)[0], 1), round(tt.y - tam_px(i0)[1], 1))); return True

    # ---- đọc bộ nhớ ----
    def doc(self, s, now):
        """Đinh đang nằm, Bóng điều khiển của mình, phi tiêu đang bay"""
        tho = s.get("tho") or {}; ds = tho.get("bay") or [bytes.fromhex(h) for h in s.get("tho_bay") or ()]; dinh = set()
        for b in ds:
            if len(b) >= 0x20 and b[8:8 + min(b[8 + 23], 22)] == b"pin":
                c, r = struct.unpack_from("<2i", b, 0)
                if 0 <= c < COT and 0 <= r < HANG: dinh.add(r * COT + c)
        xa = {b[0] for b, e in zip(s.get("bong") or (), tho.get("bong") or ()) if e[0x5c]}; nao = self.nao; minh = {i for i in xa if (z := nao.tam.tam_cua(i)) and z.minh}
        if self.kip and self.kip["id"] is None and minh: self.kip["id"] = max(minh); self.kip["hien"] = now; self.sk("pro_kip_hien", tre=round(now - self.kip["t"], 3))
        if self.kip and (self.kip["id"] is None and now - self.kip["t"] > 0.4 or self.kip["id"] is not None and not minh):
            if self.kip["id"] is None: self.hut["remote"] = self.hut.get("remote", 0) + 1
            self.sk("pro_kip_xong", co_hien=self.kip["id"] is not None, sau_kich=round(now - self.t_kich, 3) if self.t_kich > self.kip["t"] else None, tong=round(now - self.kip["t"], 3)); self.kip = None
        if minh and not self.kip: self.kip = {"o": None, "t": now, "id": max(minh), "hien": now, "dg": None}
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
        self.theo_bay(s, now); return dinh, frozenset(minh), tuple(ke)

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

    # ---- 1 nhịp, gọi từ _dat: trả (Space?, lý do) hoặc None nếu không dính gì tới món ----
    def nhip(self, x, y, h, i0, suat, muc):
        n = self.nao; now = n.now; cua = n.cua; td = n.td; ts = self.ts; self.luot += 1; cx, cy = tam_px(i0); giua = max(abs(x - cx), abs(y - cy)) <= 20 - n.tsp["bien_space"]
        # -- đang có Bóng điều khiển: mọi Space đều là KÍCH
        if self.kip or cua.xa:
            if cua.xa and now - self.t_kich > ts["cho_kich"] and now - n.t_space > 0.07:
                e = (now + ts["kich"][0], now + ts["kich"][1]); lau = now - self.kip["hien"] if self.kip else 0.0      # còn quả này trên sàn thì MỌI Space bị giữ lại: để lâu là bot đứng im (diễn tập 19/12: 2 / ~45 lần kẹt tới hết trận, chưa rõ gốc)
                if lau > 1.2 and self.kip and not self.kip.get("bao"): self.kip["bao"] = True; self.sk("pro_kip_ket", gio=round(n.ban.mau.gio, 2), o=[cs(n.ban.bong[i].o) for i in cua.xa if i in n.ban.bong], minh=i0, px=(round(x - cx), round(y - cy)), viec=n.dang, khoang=bool(n.san.khoang[i0]))
                if lau > 2.0 and k_(cua) <= 0: self._bam_khien(now)               # kẹt thật: bật khiên rồi kích tại chỗ
                if cua.duyet_no(x, y, h, {i: e for i in cua.xa}, ts["du_kich"] if lau < 1.0 else 0.0) or lau > 1.2 and k_(cua) > 1.2:
                    ids = list(cua.xa); dg = td.danh_gia([cs(n.ban.bong[i].o) for i in ids], now + ts["kich_tb"], ts["kich_tb"]); self.t_kich = now; cua.dang_no.update({i: e for i in ids}); cua.kich_space = True
                    self.ghi(now, "kip", dg, cs(n.ban.bong[ids[0]].o), now + ts["kich_tb"], gia=round(now - self.kip["hien"], 2)); return True, "kich"
            return False, "con_bong_dieu_khien"
        if muc or not td.dich: return None
        k = cua.khien_con()
        if self.buoc: return self._dinh(x, y, i0, suat, k, giua)
        if now - self.t_mon.get("remote", -9) < 0.25: return False, "vua_bam_kip"
        if not self.khi.ranh(now) or self.cho_nem: return None
        if n.tt.ngung_noi: return None                                       # DỮ LIỆU CŨ / mạng trễ (review lô 6): không MỞ đòn món mới (Bóng điều khiển, Phi tiêu, Đinh lướt, Đinh khiên); đòn đang dở vẫn làm nốt
        # -- mở đòn: mỗi nhịp xét 1 loại cho nhẹ
        loai = self.luot % 3
        if loai == 0 and self.con("remote") > 0 and suat > 0 and giua and i0 not in n.san.bong and i0 not in cua.dinh and not any(a < now + 1.0 for a, _ in n.san.khoang[i0]):
            vung, _ = td.vung_no([i0], now + 0.3, n.suc); ra = self._ra(i0, vung, x, y)
            if ra <= ts["ra_toi_da"]:
                w = max(ra + 0.05, 0.1) + ts["kich_tb"]; dg = td.danh_gia([i0], now + ts["tre_mon"] + w, w, n.suc); dg = (dg[0], dg[1] + 0.1 * min(len(dg[3]), 3), *dg[2:])
                if self.khi.duoc("remote", dg) and cua.duyet_no(x, y, h, {}) and cua.duyet_don(x, y, h, suat)[0] and n._con_thoat(i0, n.tsp["thoat"]["don"]) and self._bam("remote", now):
                    self.kip = {"o": i0, "t": now, "id": None, "hien": now, "dg": dg}; self.sk("pro_kip_bam", o=i0, p=round(dg[0], 2), v=round(dg[1], 2), cum=len(dg[3]), ra=round(ra, 2)); return False, "bam_kip"
        if loai == 1 and self.con("dart") > 0 and h is not None and n.giu_h == h: return self._nem(x, y, h, i0)
        if loai == 2 and self.ts["luot"]["bat"] and self.con("pin") > 0 and suat > 0 and k <= 0 and i0 not in n.san.bong and not cua.dinh and not n._sat_noi() and self.mo_luot(i0, suat): return False, "mo_dinh_luot"      # ưu tiên kiểu không tốn khiên
        if loai == 2 and self.con("pin") > 0 and suat > 0 and max(abs(x - cx), abs(y - cy)) <= ts["lech_dinh"] and i0 not in n.san.bong and (k > ts["khien_can"] + 0.4 or self.khi.du_khien() and k <= 0 and now - self.khien_tay > self.dai_khien + 0.13) and now - self.khien_tay > (0 if k else ts["cach_dinh"]):
            dg = td.danh_gia([i0], now + 0.3, 0.12, n.suc)
            if self.khi.dinh(dg):
                self.buoc = "khien"; self.o = i0; self.t = now; self.dg = dg
                if k <= ts["khien_can"] + 0.4:
                    if not self._bam_khien(now, True): self.buoc = None; return None
                return False, "mo_don_dinh"
        return None

    def _nem(self, x, y, h, i0):
        n = self.nao; now = n.now; ts = self.ts; san = n.san; td = n.td; dc, dr = VEC[h]; c, r = o_(i0); hn = n.s_tho.get("huong_nhan"); lech = abs(y - tam_px(i0)[1]) if h < 2 else abs(x - tam_px(i0)[0])
        if hn is not None and tuple(hn) != (dc, dr) or lech > 12: return None
        o_b = {b[1]: b for b in td.bong}; d = 0
        while True:
            d += 1; a, e = c + dc * d, r + dr * d
            if not (0 <= a < COT and 0 <= e < HANG) or san.luoi[e * COT + a] != "0" or d > ts["tam_nem"]: return None
            b = o_b.get(e * COT + a)
            if b: break
        if b[3] - now < ts["nem_som"] or d < 2: return None      # cách 1 ô: ném mà bom không nổ (1 lần)
                                    # sắp tự nổ rồi: ném phí
        t1, t2 = self.gio_nem(d); dg = td.danh_gia([b[1]], now + (t1 + t2) / 2, (t1 + t2) / 2)
        tt = n._tt_chung(1); D_ = n._doan_dich(1); p = vong.p_kip_ra_than(tt, [z for z in D_.cho(0.0) if z[0].mien <= now + t1], sum(1 << i for i in dg[4]), b[1], (t1 + t2) / 2); dg = (min(sum(q * n._gia_dich(k) for k, q in p.items()), 1.0), *dg[1:])      # lô 5: nhánh rẽ + thân đúng giờ tia tới từng ô; tổng nhiều máy kẹp <= 1      # trước đây dự đoán lùi về đúng lúc bấm (t - w = bây giờ): nhắm ô cũ
        if not b[4]: dg = (dg[0] * 0.8, dg[1] * 0.6, *dg[2:])                      # ưu tiên bom của mình (người dùng 19/12)
        if not self.khi.nem(dg): return None
        cua = n.cua; cua.kq_thu = None                                        # CỬA NÉM (soi lô 8, 161448 giây 77,45: tự ném kích bom máy cách 2 ô rồi bí): duyệt theo giờ nổ SỚM nhất t1, tính cả giu_mat giây còn giữ mặt (chưa chạy được), dư >= du_nem; thiếu thì KHÔNG ném
        ok = cua.duyet_no(x, y, h, {b[0]: (now + t1, now + t2)}, ts["du_nem"], ts["giu_mat"])
        ra = self.loi_nem(cua.kq_thu, dg[4]) if ok else None
        if not ok or (ra is None and cua.khien_con() < t2 + 0.9 and self.trong_vung(x, y, dg[4])):
            self.t_nem_bo[(i0, b[0])] = now + ts["nghi_ru_nem"]
            if self.nem_bo != b[0]: self.nem_bo = b[0]; kq = cua.kq_thu; self.sk("pro_nem_khong", gio=round(n.ban.mau.gio, 2), o=b[1], d=d, minh=i0, trong=i0 in dg[4], p=round(dg[0], 2), du=round(max((min(kq.du(j), 9.0) for j in kq.sach), default=-1.0), 3) if kq else None, som=round(t1, 3))
            return None
        if not self._bam("dart", now): return None
        cua.dang_no[b[0]] = (now + t1, now + t2); n.giu_mat = (now + ts["giu_mat"], h); self.cho_nem = {"id": b[0], "t": now, "d": d, "tn": b[3], "vung": frozenset(dg[4]), "muon": now + t2, "ra": ra}; self.ghi(now, "nem", dg, b[1], now + (t1 + t2) / 2, d=d, minh=b[4], muc="nhot", may_vung=sum(o_cua(e["x"], e["y"]) in dg[4] for e in td.dich), p_may={k: round(q, 2) for k, q in p.items()}); return False, "nem"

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
        def bo(vi): self.sk("pro_dinh_bo", buoc=self.buoc, vi=vi, cho=round(cho, 2)); self.buoc = None; self.t_danh = now - ts["cach_don"] + 0.4; return False, "bo_dinh"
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
                if self.khi.dat_dinh(dg) and suat > 0 and k > ts["khien_can"] + 0.15 and max(abs(x - tam_px(i0)[0]), abs(y - tam_px(i0)[1])) <= 12 and cua.duyet_dinh(x, y, self.o, True): self._bam("pin", now)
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
            ids = {b[1]: b[0] for b in n.td.bong}
            for v in vong.tim_nem(tt):
                if tt.bong[v.bom][2] is not True: continue
                p = sum(q * n._gia_dich(k) for k, q in vong.cham_nem_du(tt, v).items())
                if p >= ts["p_nem"] and p >= self.khi.nguong("dart"):
                    self._nem_uv[v.dung, ids[v.bom]] = (p, v.h, v.toi + v.bay + v.som)
        if not self._nem_uv: self.nho_nem = {}; return
        # Một chỗ có thể ném nhiều quả. Lọc theo đúng ID trước khi chọn hướng tốt nhất.
        self.nho_nem = nho = {}
        for (i, ma), z in self._nem_uv.items():
            if now < self.t_nem_bo.get((i, ma), -9.0): continue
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
