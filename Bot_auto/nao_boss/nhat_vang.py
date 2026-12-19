"""PHA SAU KHI BOSS GỤC: lấy NHIỀU túi đỏ nhất trong ~5 s (đo 6 trận: mỗi túi ~5.600 vàng cho BLUEE, không giới hạn), tiện đường thì túi nhỏ / xu. Dùng cho cả BLUEE và xyztt (nick chỉ né).

Đo 1 trận (19/12/2026 05:38): 76 món hiện CÙNG LÚC rải khắp bàn, có ~5 s trước khi hết trận. Mã + giá trị ở thong_so_boss.json["vang"].
2 nick tự chia túi: hai tiến trình cùng tính một phép chia từ vị trí 2 người trong bộ nhớ nên ra cùng kết quả, không cần nói chuyện.
"""
from collections import Counter
from duong import cs, o_, o_cua, buoc_tu, tam_px
from kieu import MA_CAM, TEN_DO


def nhom_vang(ma): return 30 <= ma <= 38 or 67 <= ma <= 70 or 90 <= ma <= 98        # nhóm xu / túi trong mã game (TOAN_BO.md mục 12)
def nhat_thu(ma): return ma not in MA_CAM and (nhom_vang(ma) or ma not in TEN_DO)     # món lạ sau khi boss gục: nhặt thử; món hại đã biết: không


class NhatVang:
    dong_doi = frozenset()
    def __init__(self, cfg, su_kien): self.cfg, self.sk = cfg, su_kien; self.ma_tui = set(cfg["tui_do"]); self.gia = {int(k): v for k, v in cfg["gia"].items()}; self.xoa()
    def xoa(self): self.da_tui = self.ban_tui = False; self.tui_guc = set(); self.t_chet = None; self.cu35 = set(); self.bo = set(); self.thay = set(); self.dung = None; self.so = Counter(); self.lo = (); self.kh = None; self.kc = {}

    def mon(self, ban): return [d for d in ban.mau.do if nhat_thu(d.ma) and d.ma not in self.bo]
    def tui_ruong(self, ban): return sorted({cs((d.c, d.r)) for d in ban.mau.do if d.ma in self.ma_tui and d.ma not in self.bo} & self.tui_guc)

    def cap_nhat(self, ban, sks, now, vang=None, t_chet=None):
        """t_chet: giờ boss gục (None = còn sống). Túi đỏ có 2 loại CÙNG MÃ 35 (BOSS.md, 2 trận): rơi lúc boss BỊ NHỐT = không có Rương; mới hiện LÚC GỤC = có Rương Hero.
        vang = số vàng hiện tại nếu người gọi đọc được (chưa biết ô nhớ: None)"""
        mn = ban.minh; ds = [d for d in ban.mau.do if nhat_thu(d.ma)]; dem = Counter(d.ma for d in ds)
        nay = {cs((d.c, d.r)) for d in ds if d.ma in self.ma_tui}
        if t_chet is not None and now - t_chet < self.cfg["cua_so_guc"]: self.tui_guc |= nay - self.cu35
        if t_chet is None: self.cu35 = nay
        if t_chet is not None and self.t_chet is None: self.t_chet = t_chet; self.sk("boss_tui_guc", moi=[o_(i) for i in sorted(self.tui_guc)], cu=[o_(i) for i in sorted(self.cu35)])
        for m in dem:
            if m not in self.thay and (m in self.ma_tui or m not in TEN_DO): self.thay.add(m); self.sk("boss_mon_la", ma=m, so=dem[m], biet=m in self.gia or m in self.ma_tui, o=[(d.c, d.r) for d in ds if d.ma == m][:12])
        for k in sks:
            if k.loai != "do_nhat" or not nhat_thu(k.du["ma"]): continue
            m = k.du["ma"]; ai = k.du["nguoi"]
            if mn.id in ai: self.so[m] += 1; self.sk("boss_nhat", ma=m, o=(k.du["c"], k.du["r"]), vang=vang, mot_minh=len(ai) == 1)
            if m in self.ma_tui and cs((k.du["c"], k.du["r"])) in self.tui_guc:
                if ai == [mn.id]: self.da_tui = True; self.sk("boss_co_tui", ma=m, o=(k.du["c"], k.du["r"]))
                elif mn.id not in ai: self.ban_tui = True
        i = o_cua(mn.x, mn.y); ma = next((d.ma for d in ds if cs((d.c, d.r)) == i and d.dem_bay <= 0), None)      # đứng giữa món mà món không mất: hết phần mình với mã đó
        giua = max(abs(mn.x - tam_px(i)[0]), abs(mn.y - tam_px(i)[1])) < 12
        if ma is None or not giua: self.dung = None
        elif self.dung is None or self.dung[:2] != (i, ma): self.dung = (i, ma, now)
        elif now - self.dung[2] > self.cfg["khong_an_sau"] and ma not in self.bo:
            self.bo.add(ma); self.sk("boss_khong_nhat_duoc", ma=ma, o=o_(i))

    def _lo_trinh(self, dau, tui, kc, o_giay, con):
        """đường qua NHIỀU túi nhất trong `con` giây (hoà thì ngắn nhất) -> tuple ô. dau = {ô: bước} từ chỗ đứng; tối đa 8 túi gần nhất"""
        tui = sorted((i for i in tui if i in dau), key=lambda i: (dau[i], i))[:8]; tot = (0, 0.0, ()); chong = [(dau[i] / o_giay, (i,)) for i in tui]
        while chong:
            t, d = chong.pop()
            if t > con: continue
            if (-len(d), t, d) < (-tot[0], tot[1], tot[2]): tot = (len(d), t, d)
            chong += [(t + kc[d[-1]].get(i, 99) / o_giay, d + (i,)) for i in tui if i not in d]
        return tot[2]

    def tui_cua_minh(self, ban, san, chinh=True, now=None, toi=None, v=None):
        """ô túi đỏ mình nên tới ngay | None. Mỗi túi ~5.600 vàng cho nick ĐÁNH (chinh), ~1.000 cho nick né; không giới hạn số túi; Rương Hero thì mỗi người 1 cái, chỉ có ở túi hiện LÚC GỤC.
        -> nick né giữ đúng 1 túi-lúc-gục (cái làm nick đánh mất ít nhất), nick đánh đi lộ trình qua nhiều túi nhất, nick né lấy tiếp phần nick đánh không kịp.
        2 tiến trình cùng tính từ vị trí trong bộ nhớ, cùng tốc giả định (Tốc của đồng đội đọc từ nick kia SAI) nên ra cùng phép chia."""
        tui = tuple(sorted({cs((d.c, d.r)) for d in ban.mau.do if d.ma in self.ma_tui and d.ma not in self.bo})); mn = ban.minh
        if not tui: self.lo = (); return None
        dd = [n for n in ban.may if n.song and not n.guc and not n.nhot and n.id in self.dong_doi]; con = max(0.3, self.cfg["giay_nhat"] - (now - self.t_chet if now and self.t_chet else 0.0)); og = self.cfg["o_giay"]
        o0 = {"toi": o_cua(mn.x, mn.y), "ban": o_cua(*dd[0].vt) if dd else None}; kh = (tui, o0["toi"], o0["ban"], round(con, 1))
        if kh == self.kh: r = self.lo
        else:
            kc = self.kc = {i: buoc_tu(san, [i], 60) for i in tui}; dau = {k: {i: kc[i][o] for i in tui if o in kc[i]} for k, o in o0.items() if o is not None}; og_m = v / 40 if v else og; con_m = max(0.3, con)
            if not dd: r = self._lo_trinh(dau["toi"], tui, kc, og_m, con_m)
            else:
                c, n = ("toi", "ban") if chinh else ("ban", "toi"); rieng = [i for i in tui if i in self.tui_guc and i in dau[n] and dau[n][i] / og <= con]; giu = None
                if len(tui) > 1 and rieng and not (self.da_tui if not chinh else self.ban_tui): giu = min(rieng, key=lambda i: (-len(self._lo_trinh(dau[c], [k for k in tui if k != i], kc, og, con)), dau[n][i], i))
                lo_c = self._lo_trinh(dau[c], [k for k in tui if k != giu], kc, og, con)
                if chinh: r = self._lo_trinh(dau["toi"], [k for k in tui if k != giu], kc, og_m, con_m)
                else: r = (giu,) if giu is not None else self._lo_trinh(dau["toi"], [k for k in tui if k not in lo_c], kc, og_m, con_m)
            if self.lo and self.lo[0] in r and len(r) > 1 and r[0] != self.lo[0]:                  # giữ đích đang chạy nếu lộ trình mới không hơn số túi
                z = self._lo_trinh({self.lo[0]: dau["toi"].get(self.lo[0], 99)}, (self.lo[0],), kc, og_m, con_m)
                if z: tiep = self._lo_trinh({i: kc[z[0]].get(i, 99) for i in r if i != z[0]}, [i for i in r if i != z[0]], kc, og_m, con_m - dau["toi"].get(z[0], 99) / og_m); r = z + tiep if len(z + tiep) >= len(r) else r
            self.lo, self.kh = r, kh
        if toi is not None: r = tuple(i for i in r if i in toi) or tuple(sorted((i for i in self.lo if i in toi), key=lambda i: toi[i]))
        return r[0] if r else None

    def ung_vien(self, ban, kq, nen, now, goc, co_viec, tui):
        """[(điểm, việc, ô, chữ, None)]"""
        ds = []; c = self.cfg; mon = [(cs((d.c, d.r)), d) for d in self.mon(ban) if d.dem_bay <= 0]; gia = {}
        for i, d in mon:
            if i not in self.tui_guc: gia[i] = c["gia_tui_cu"] if d.ma in self.ma_tui else self.gia.get(d.ma, c["gia_la"])
        for i, d in mon:
            if i not in kq.sach: continue
            q = kq.sach[i] - now
            if d.ma in self.ma_tui:
                if i == tui: ds.append((nen.get(i, 0.0) + co_viec + c["diem_tui"] + c["diem_tui"] / (q + goc), "tui", i, "TÚI ĐỎ", None))
                continue
            day = sum(gia.get(i + a + 15 * b, 0.0) for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2) if (a or b) and abs(a) + abs(b) <= 2 and 0 <= i % 15 + a < 15)
            ds.append((nen.get(i, 0.0) + co_viec + (gia[i] + c["diem_day"] * day) / (q + c["goc"]), "vang", i, f"vàng mã {d.ma}", None))
        return ds
