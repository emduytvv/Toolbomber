"""CHỌN NƯỚC ĐI: mỗi nhịp xét mọi ô tới được AN TOÀN, chấm điểm bằng MỘT hàm (diem), đi đường cao điểm nhất. Không đọc game, không gửi phím.

    nao = BoNao(so, ts); qd = nao.quyet(ban, tam, s, sks, giu)     # s = dict thô của mẫu, giu = hướng đang giữ (0-3 | None)
Luật cứng duy nhất nằm ở cua.py (không dính tia + còn đường sống). Nhặt, farm, chỗ thoáng, xa máy... chỉ là điểm trong thong_so_choi.json["diem"].
"""
from typing import NamedTuple, Optional
from duong import BEN, VEC, NGUOC, MAI, cs, o_, o_cua, tam_px, o_phu, phu_nho
from giu_phim import chon_huong, huong_tru, toi_diem
from cua import Cua
from thong_tin import ThongTin
from kieu import O_PX, ten_do


class QuyetDinh(NamedTuple):
    huong: Optional[int]; space: bool; viec: str; dich: int          # viec: nhat | farm | day | cho (trú / chỗ thoáng) | nhot | cuu_nguy | ngoai
    duong: tuple; lui: tuple                                         # (ô, ...) đường đi; đường lui
    muc: int                                                         # 0 thường, 1 thu biên của mình, 2 HẾT ĐƯỜNG (cứu nguy)
    du: float                                                        # giây dư nhỏ nhất trên đường (MAI = không qua vùng sẽ nổ)
    sach: bool; suat: int; so_thung: int; ly_do: str; bac: str       # so_thung: thùng mới phá được ở ô đang đứng; bac: lý do cửa bác


NGOAI = QuyetDinh(None, False, "ngoai", -1, (), (), 0, MAI, True, 0, 0, "ngoài trận", "")
TEN_VIEC = {"nhat": "nhặt", "farm": "farm", "day": "đẩy thùng", "cho": "né / chỗ thoáng", "nhot": "bị nhốt", "cuu_nguy": "CỨU NGUY", "ngoai": "ngoài trận"}


class BoNao:
    def __init__(self, so, ts, xem=False):
        """xem = True: chỉ tính, Space không gửi thật nên không giả định có bóng mới"""
        self.so, self.ts, self.d, self.xem = so, ts, ts["diem"], xem; self.tt = ThongTin(ts); self.cua = Cua(so, ts, self.tt); self.xoa()

    def xoa(self):
        self.tt.xoa(); self.cua.xoa(); self.soi = {}; self.dich = (None, -1); self.o_farm = None; self.day = None; self.t_space = -9.0
        self._thung = {}; self.bac_dat = (None, -9.0, ""); self._nho_day = (None, None); self.kq = None; self.ung = []

    # ---- thùng ----
    def phu(self, i):
        """(ô có tia, thùng chạm) nếu mình đặt ở ô i với sức nước hiện tại; nhớ theo lưới"""
        return phu_nho(self.ban.luoi, i, self.suc)

    def _da_pha(self):
        """thùng sẽ vỡ bởi bóng đang nằm (máy: tầm luật, không biết thì 2)"""
        ra = set()
        for b in self.ban.bong.values():
            if b.mat: continue
            t, chac = self.tam.tam_ne(b.id); tb = self.tam.tam_cua(b.id)
            if not chac: t = (tb and tb.tam_uoc) or 2
            ra.update(phu_nho(self.ban.luoi, cs(b.o), t)[1])
        for i, _, t in self.cua.cho: ra.update(phu_nho(self.ban.luoi, i, t)[1])
        return ra

    def so_thung(self, i):
        """(số thùng MỚI phá được, giá trị) nếu đặt ở ô i; thùng soi thấy món cần thì hơn, làm cháy món cần trên sàn thì trừ"""
        r = self._thung.get(i)                                          # nhớ trong nhịp
        if r is not None: return r
        phu, thung = self.phu(i); moi = [j for j in thung if j not in self.da_pha]; d = self.d; g = len(moi) * d["thung"]
        if moi:
            if self.soi: g += sum(self.soi.get(j, 0) in self.can for j in moi) * d["thung_mon"]
            if self.do_can: g += len(phu & self.do_can) * d["chay_mon"]
        self._thung[i] = r = (len(moi), g); return r

    def _thoat(self, i, t, han):
        """đặt ở ô i lúc t (ô i chỉ an toàn tới `han`) thì ra kịp ô trú nào -> (ô, máy có nhốt được không) | None"""
        san, ts = self.san, self.ts; phu = self.phu(i)[0]; T = O_PX / san.v; no = min(t + ts["han_no_dat"] - ts["tre_server"], han) - ts["du_dat"]
        thay = {i}; lop = [i]; b = 0; dau = None; so = 0
        while lop:
            b += 1; tj = t + b * T; moi = []
            if tj > no: break
            for a in lop:
                for _, j in BEN[a]:
                    if j in thay or not san.di[j] or j in san.bong: continue
                    ks = san.khoang[j]; g = san.so_khe(j, tj) if ks else 0
                    if g is None or (g < len(ks) and ks[g][0] < tj + T): continue
                    thay.add(j); moi.append(j)
                    if j not in phu and g == len(ks):
                        if not self.cua.bi_nhot(j, phu, i): return j, False
                        dau = dau or j; so += 1
                        if so >= 3: return dau, True
            lop = moi
        return (dau, True) if dau else None

    def _gio_co_suat(self):
        ds = [self.cua.lich.du_bao[b.id][0] - self.now for b in self.ban.bong.values() if not b.mat and b.id in self.tt.bong_minh and b.id in self.cua.lich.du_bao]
        return max(0.1, min(ds)) if ds else 0.3

    # ---- chấm điểm ----
    def _ung_vien(self, kq, suat, giu, sach):
        """[(điểm trên, việc, ô, chữ, dữ liệu)] mọi nước đi an toàn; điểm CHƯA trừ phần máy nhốt (tính sau, chỉ cho nước dẫn đầu)"""
        d, now, san, goc = self.d, self.now, self.san, self.d["goc"]; ds = []; cho_suat = 0.0 if suat > 0 else self._gio_co_suat()
        may = [o_(o_cua(*n.vt)) for n in self.ban.may if n.song and not n.guc]; di, bong = san.di, san.bong; cv, co = self.dich
        mon = {cs((x.c, x.r)): x.ma for x in self.ban.mau.do if x.dem_bay <= 0 and (x.ma in self.can or x.ma == 43)}; nen = {}; i0 = kq.i0; noi = self.cua.o_noi_no(); luoi = self.ban.luoi
        T = O_PX / san.v; khoang = san.khoang; goc_farm = self.o_farm if suat <= 0 and sach else None      # hết suất: đi dạo quanh chỗ farm kế thay vì đứng đợi
        giau, diaao, xg, dy, qr, qkr, gdi = d["giu_dich"], d["di_dao"], d["xa_giua"], d["dung_yen"], d["quay_ranh"], d["qua_khi_ranh"], d["giay_di"]
        for i, t in kq.sach.items():
            c, r = i % 15, i // 15; q = t - now; loi = 0; qua = i in kq.o_qua
            for _, j in BEN[i]:
                if di[j] and j not in bong: loi += 1
            kc = 6; thang = 0
            for a, b in may:
                k = abs(c - a) + abs(r - b); kc = min(kc, k); thang += (a == c or b == r) and k <= 5
            nut = (kq.qua.nut if qua else kq.nut)[kq.khoa_sach[i]]; du = nut[3]
            x = loi * d["loi"] + kc * d["xa_may"] + thang * d["thang_may"] + q * gdi
            if qua: x += d["qua_vung_no"]
            if i in noi: x += d["noi_no"]
            if du < 0.15: x += (0.15 - du) * d["thieu_du"]
            nen[i] = x; y = 0.0
            if sach:                                                     # rảnh: đi dạo chứ không đứng, không chui góc, không chọn chỗ phải đứng chờ tia tan mới tới được
                y = min(q, 1.0) * diaao - (abs(c - 7) + abs(r - 6)) * xg
                if i == i0: y += dy
                elif khoang[i] or q > 0.5: y += max(0.0, q - (abs(c - i0 % 15) + abs(r - i0 // 15)) * T - 0.3) * d["cho_tia"]
                if goc_farm is not None: y -= (abs(c - goc_farm % 15) + abs(r - goc_farm // 15)) * d["quanh_farm"]
            if cv == "cho" and co == i and i != i0: y += giau
            if qua: y += qkr
            if giu is not None and i != i0 and self._nguoc(nut[4], i0, giu): y += qr
            ds.append((x + y, "cho", i, "né / chỗ thoáng", None))
            ma = mon.get(i)
            if ma is not None:
                bac = self.can.get(ma); gan = len(kq.duong(i)) - 1 <= self.ts["gan_o"]; px, py = tam_px(i)
                g = d["kinh"] if bac is None else d["mon_1"] if bac == 2 else d["mon_gan"] if gan else d["mon_xa"]
                tranh = any(n.song and not n.guc and self.tt.tien_lai(n, px, py) and (abs(n.x2 - px) + abs(n.y2 - py)) < q * 33 * max(n.toc, 1) for n in self.ban.may)
                ds.append((x + d["co_viec"] + g / (q + goc) + tranh * d["may_tranh"] + (d["giu_dich"] if cv == "nhat" and co == i else 0.0), "nhat", i, ten_do(ma), ma))
        self.o_farm = None; tot_f = -1e9
        for k, (t, _, _, du, _) in (kq.moi_nut() if "2" in luoi else ()):                           # đặt bóng: ở ô sạch, hoặc ngang qua ô chưa nổ khi còn giờ
            i, g = k >> 4, k & 15; ks = san.khoang[i]; han = ks[g][0] if g < len(ks) else MAI
            if i in bong or (han < MAI and (suat <= 0 or t + 0.3 > han)): continue
            n, gt = self.so_thung(i)
            if gt > 0:
                q = max(t - now, cho_suat); x = nen.get(i, (t - now) * d["giay_di"] + d["qua_vung_no"])
                if suat <= 0:
                    if x + gt / (q + goc) > tot_f: tot_f, self.o_farm = x + gt / (q + goc), i
                    if cho_suat > t - now + 0.35: continue                # tới nơi còn phải đợi suất lâu: chưa đi vội, dạo quanh đó (điểm quanh_farm)
                ds.append((x + d["co_viec"] + gt / (q + goc) + (d["giu_dich"] if cv == "farm" and co == i else 0.0), "farm", i, f"{n} thùng", (n, t, han, max(t, now + cho_suat))))
        return ds

    def _chon(self, kq, suat, giu, sach):
        """nước đi điểm cao nhất sau khi kiểm đường sống (farm) + trừ điểm máy nhốt được"""
        ds = self._ung_vien(kq, suat, giu, sach); ds.sort(key=lambda z: -z[0]); tot = None; phat = self.d["nhot"]; co_farm = False; self.ung = ds[:6]
        for n, (x, viec, i, chu, dl) in enumerate(ds):
            if tot and (x <= tot[0] or n > 40): break
            if viec == "farm":
                tr = self._thoat(i, dl[3], dl[2])
                if tr is None: continue
                co_farm = True; x += phat * tr[1]; chu += f", trú {o_(tr[0])}"
            elif self.cua.nhot_o(i): x += phat
            if i in kq.sach: x += self.d["nhot_duong"] * sum(self.cua.nhot_o(p[0]) for p in kq.duong(i)[:-1][:5] if p[0] != kq.i0)      # đường đi ngang chỗ máy thả 1 quả là hết lối
            if tot is None or x > tot[0]: tot = (x, viec, i, chu, dl)
        if not co_farm and self.o_farm is None and (tot is None or tot[1] == "cho"):            # không có chỗ farm nào: thử đẩy thùng mở lối
            z = self._tim_day(kq)
            if z: tot = (0.0, "day", z[0], f"đẩy thùng {o_(z[2])} mở lối", z)
        return tot

    @staticmethod
    def _nguoc(j, i0, giu): return j is not None and (j % 15 - i0 % 15, j // 15 - i0 // 15) == VEC[NGUOC[giu]]

    def mo_ra(self, luoi, i, j, k):
        """đẩy thùng j sang k rồi, từ ô i đi bộ được tới chỗ nào đặt bóng có ô trú -> số thùng phá được nhiều nhất (0 = đẩy xong vẫn kẹt)"""
        l = list(luoi); l[j], l[k] = "0", "2"; l = "".join(l); thay = {i}; hang = [i]
        for a in hang:
            for _, b in BEN[a]:
                if b not in thay and l[b] == "0": thay.add(b); hang.append(b)
        tot = 0
        for a in hang[:40]:
            phu, thung = o_phu(l, a, self.suc)
            if len(thung) > tot and not thay <= phu: tot = len(thung)
        return tot

    def _tim_day(self, kq):
        """thùng đẩy được mở ra chỗ farm tốt nhất (rồi mới tới thùng gần)"""
        tot = None; san = self.san; kh = (san.luoi, kq.i0, len(self.tt.khong_day), self.tt.o_day is None); moi = {}
        nho = self._nho_day[1] if self._nho_day[0] == kh else moi; self._nho_day = (kh, nho)
        for i, t in kq.sach.items():
            for h, j in BEN[i]:
                if san.luoi[j] != "2": continue
                k = next((k for e, k in BEN[j] if e == h), None); biet = self.tt.day_duoc(j)
                if k is None or san.luoi[k] != "0" or k in san.bong or biet is False or j in self.da_pha or any(o_cua(*n.vt) == k for n in self.ban.may if n.song): continue
                if (i, j) not in nho: nho[(i, j)] = self.mo_ra(san.luoi, i, j, k)
                mo = nho[(i, j)]; x = (biet is not True, mo == 0, t - self.now - 0.25 * mo, i, h, j)
                if tot is None or x < tot: tot = x
        return tot and tot[3:]

    # ---- 1 nhịp ----
    def quyet(self, ban, tam, s, sks, giu):
        if any(k.loai == "tran_moi" for k in sks): self.xoa()
        if not ban.trong_tran or ban.minh is None or ban.luoi is None or ban.xong or ban.minh.guc or not ban.minh.song: return NGOAI
        self.ban, self.tam, self.now = ban, tam, s["t"]; m = ban.minh; tt, ts, now = self.tt, self.ts, self.now
        tt.cap_nhat(s, ban, sks, tam); self.suc = max(m.suc, 1); x, y = m.x, m.y; v = tt.toc(now); cua = self.cua; san = self.san = cua.moi_nhip(ban, tam, now)
        if m.nhot: self.day = None; return QuyetDinh(huong_tru(ts, san, v, x, y, giu), False, "nhot", -1, (), (), 0, 0.0, False, 0, 0, "bị nhốt", "")
        i0 = o_cua(x, y); muc = 0; self.can = tt.mon_can(); self.do_can = {cs((d.c, d.r)) for d in ban.mau.do if d.ma in self.can}; self.da_pha = self._da_pha(); self._thung = {}
        suat = m.bong - sum(not b.mat and b.id in tt.bong_minh for b in ban.bong.values()) - len(cua.cho)
        kq = san.tim2(x, y)
        if not kq.sach: kq = san.tim2(x, y, cho=9.0)
        if not kq.sach: san = self.san = cua.san_gap; muc = 1; kq = san.tim2(x, y, cho=9.0)      # mức gấp: thu biên, được giẫm món hại
        self.kq = kq; sach = san.sach_diem(x, y, now)
        if not kq.sach: return self._cuu_nguy(x, y, giu, suat, v)
        diem, viec, dich, ly_do, dl = self._chon(kq, suat, giu, sach); bac = ""
        if viec == "farm" and dl[2] < MAI: kq.lay_dich(dich)
        duong = kq.duong(dich); cx, cy = tam_px(i0)
        if viec == "day" and dich == i0:
            h, j = dl[1], dl[2]; lech = abs(y - cy) if h < 2 else abs(x - cx)
            if self.day is None or self.day[0] != j or ban.mau.gio < 0.1: self.day = (j, now)      # đang đếm ngược (giờ trận 0) chưa đi được: chưa tính giờ
            elif now - self.day[1] > ts["day_thung"] + 0.6: tt.khong_day.add(j); self.day = None       # gồm cả lúc về tâm: quá giờ thì bỏ thùng này, không bao giờ ép mãi
            if lech > ts["lech_re"]: h = toi_diem(v, ts, x, y, cx if h > 1 else x, cy if h < 2 else y, giu)   # về giữa làn rồi mới đẩy
        else:
            if viec == "farm" and dich == i0 and len(duong) == 1 and suat > 0: h = giu if giu is not None else huong_tru(ts, san, v, x, y, giu)
            else: h = self._huong(duong, i0, x, y, v, giu)
            if viec != "day": self.day = None
        self.dich = (viec, dich); qua = len(duong) > 1 or duong[0][0] != i0
        ok, vi = cua.duyet_di(x, y, h, san, qua)
        if not ok:
            bac = "di:" + vi
            for h2 in [self._huong(duong, i0, x, y, v, giu), huong_tru(ts, san, v, x, y, giu)] + ([giu] if giu is not None else []) + [0, 1, 3, 2]:
                if h2 != h and cua.duyet_di(x, y, h2, san, qua)[0]: h = h2; break
            else:
                if not sach: return self._cuu_nguy(x, y, giu, suat, v, vi)
        n, space, vs = self._dat(x, y, h, i0, viec, dich, dl, suat, muc)
        if space:
            self.t_space = now
            if not self.xem: cua.da_bam_space(i0, now, self.suc)
        lui = tuple(p[0] for p in duong) if not sach else (min((i for i in kq.sach if i != i0), key=kq.sach.get, default=i0),)
        return QuyetDinh(h, space, viec, dich, tuple(p[0] for p in duong), lui, muc, kq.du(dich), sach, suat, n, ly_do, bac or vs)

    def _huong(self, duong, i0, x, y, v, giu):
        i, t, roi = duong[0]
        if i != i0: return chon_huong(self.ts, v, x, y, i, giu)
        if len(duong) == 1 or roi - t > 0.03: return huong_tru(self.ts, self.san, v, x, y, giu)        # tới nơi / chờ ô kế hết tia
        return chon_huong(self.ts, v, x, y, duong[1][0], giu)

    def _dat(self, x, y, h, i0, viec, dich, dl, suat, muc):
        """bấm Space ngay khi chạy ngang ô phá được thùng -> (số thùng mới, bấm?, lý do không bấm)"""
        ts = self.ts; n, gt = self.so_thung(i0)
        if n == 0 or gt <= 0: return n, False, ""
        if muc: return n, False, "dang_thu_bien"
        if suat <= 0: return n, False, "het_suat"
        if self.now - self.t_space < ts["nghi_space"]: return n, False, "vua_bam"
        if suat == 1 and viec == "farm" and dich != i0 and n < dl[0]: return n, False, "de_danh_cho_dich"
        if viec == "nhat" and dich in self.phu(i0)[0]: return n, False, "chay_mat_mon"
        if self.bac_dat[0] == i0 and self.now - self.bac_dat[1] < 0.03: return n, False, self.bac_dat[2]
        ok, vi, _ = self.cua.duyet_dat(x, y, h, suat)
        if not ok: self.bac_dat = (i0, self.now, vi)
        return n, ok, vi

    def _cuu_nguy(self, x, y, giu, suat, v, vi=""):
        """HẾT ĐƯỜNG: chọn điểm (tâm ô, ranh 2 ô, kẽ dưới ô) chịu tia ít nhất, tới rồi lắc quanh đó"""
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
        i = o_cua(tot[1], tot[2])
        return QuyetDinh(toi_diem(v, self.ts, x, y, tot[1], tot[2], giu), False, "cuu_nguy", i, (i0, i), (i,), 2, 0.0, False, suat, 0, "HẾT ĐƯỜNG: tới điểm ít tia nhất", "het_duong" + (":" + vi if vi else ""))
