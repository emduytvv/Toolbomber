"""Bàn + lịch sử: dựng từ chuỗi Mau, nhớ từng bóng (lần đầu thấy / lần cuối chưa có / lúc mất), tia, thùng vỡ, đồ bị nhặt.

    b = Ban(so);  ds_su_kien = b.cap_nhat(mau)       # gọi lần lượt từng Mau; trận mới tự xoá hết
Sự kiện: SuKien(loai, t, du): tran_moi, khoang_mat, bong_moi, bong_mat, tia_moi, thung_vo, thung_day, do_moi, do_nhat, do_tia, do_mat.
Giờ `t` là giờ máy của Mau. Bóng: a = lần đọc tốt cuối CHƯA có bóng (None = không biết), t_dau = lần đầu thấy: bóng đặt trong (a, t_dau].
"""
from collections import Counter, defaultdict
from typing import NamedTuple
from kieu import COT, HANG, O_PX, KE, ten_do


class SuKien(NamedTuple):
    loai: str; t: float; du: dict


class TheoDoiBong:
    __slots__ = ("id", "c", "r", "t_dau", "gio_dau", "a", "t_cuoi", "mat", "t_mat", "minh_dung", "kieu", "pw", "bay", "x", "y", "ung_vien", "co_san", "luoi_no")

    def __init__(self, b, t, gio, a, ung_vien):
        self.id, self.c, self.r, self.t_dau, self.gio_dau, self.a = b.id, b.c, b.r, t, gio, a
        self.t_cuoi, self.mat, self.t_mat = t, False, None
        self.minh_dung, self.kieu, self.pw, self.bay, self.x, self.y = b.minh_dung, b.kieu, b.pw, b.bay, b.x, b.y
        self.ung_vien, self.co_san, self.luoi_no = tuple(ung_vien), a is None, None

    @property
    def o(self): return (self.c, self.r)


class TheoDoiDo:
    __slots__ = ("c", "r", "ma", "t_dau", "t_cuoi", "mat", "t_mat", "ket")

    def __init__(self, c, r, ma, t): self.c, self.r, self.ma, self.t_dau, self.t_cuoi, self.mat, self.t_mat, self.ket = c, r, ma, t, t, False, None, None


class Ban:
    def __init__(self, so):
        self.so = so; self.xoa(); self.tran_so = 0

    def xoa(self):
        self.mau = None; self.luoi = self.luoi_truoc = None; self.trong_tran = False; self.xong = 0
        self.bong = {}; self.do = {}; self.tia = (); self.tia_o = {}; self.nguoi = (); self.minh = None; self.may = ()
        self.t_truoc = None; self.gio_truoc = None; self.man_truoc = None; self.t_bat_dau = None; self.so_mau = 0
        self.thung_vo = []                    # [(t, c, r)] cả trận
        self.dem_bst = {}                    # {id máy: số quả đã đặt (theo bst)}
        self.vua_mat_mau = False             # mẫu này ngay sau 1 khoảng mất mẫu

    # ---- truy vấn ----
    def bong_song(self): return [b for b in self.bong.values() if not b.mat]
    def o_bong(self): return {b.o: b for b in self.bong.values() if not b.mat}
    def thung(self, c, r): return self.luoi is not None and 0 <= c < COT and 0 <= r < HANG and self.luoi[r * COT + c] == "2"

    def du_bao_goc(self, b, now):
        """(sớm, muộn) giờ nổ của bóng, chưa tính dây chuyền. Bóng đã mất: nổ trong (t_cuoi, t_mat]."""
        s = self.so
        if b.mat: return b.t_cuoi, b.t_mat
        som = now if b.a is None else max(now, b.a + s.no_sau_min - s.bien_no)
        muon = b.t_dau + s.no_sau_max + s.bien_no
        if now > muon: muon = now + s.qua_gio_gia_han          # quá giờ mà còn hiện: vẫn sắp nổ
        return min(som, muon), muon

    # ---- cập nhật ----
    def cap_nhat(self, m):
        sk = []; t = m.t
        moi = (self.mau is None or (self.gio_truoc is not None and m.gio < self.gio_truoc - 0.5)
               or (m.man == 4 and self.man_truoc != 4))
        if moi:
            self.xoa(); self.tran_so += 1
            sk.append(SuKien("tran_moi", t, {"tran": self.tran_so, "gio": m.gio, "man": m.man}))
        self.mau, self.so_mau, self.xong = m, self.so_mau + 1, m.xong
        self.gio_truoc, self.man_truoc = m.gio, m.man
        self.nguoi = m.nguoi; self.minh = next((n for n in m.nguoi if n.minh), None); self.may = tuple(n for n in m.nguoi if not n.minh)
        self.trong_tran = m.man == 4
        if not self.trong_tran: self.t_truoc = None; return sk       # ngoài trận: vector giữ dữ liệu cũ, không theo dõi
        if m.gio < 6:                                                # trận mới dựng: bóng không thể đặt trước lúc này (giờ trận đầu trận chỉ nhảy từng 1 s: trừ sai số)
            moc = t - m.gio - self.so.dau_tran_sai_so; self.t_bat_dau = moc if self.t_bat_dau is None else min(self.t_bat_dau, moc)
        a = self.t_truoc; self.vua_mat_mau = False
        if a is not None and t - a > self.so.khoang_mat_tin_cay:
            sk.append(SuKien("khoang_mat", t, {"tu": a, "den": t})); a = None; self.vua_mat_mau = True
        if self.t_bat_dau is not None and m.gio < 6: a = self.t_bat_dau if a is None else max(a, self.t_bat_dau)

        # lưới: nhớ lưới cũ, so khác biệt (thùng vỡ / thùng bị đẩy)
        self.luoi_truoc = self.luoi
        if m.luoi is not None:
            if self.luoi is not None and moi is False: sk += self._so_luoi(self.luoi, m.luoi, t)
            self.luoi = m.luoi

        # bóng
        co = set()
        for b in m.bong:
            co.add(b.id); td = self.bong.get(b.id)
            if td is None:
                uv, loai, cach = self._chu(b, m)
                td = self.bong[b.id] = TheoDoiBong(b, t, m.gio, a, uv)
                sk.append(SuKien("bong_moi", t, {"id": b.id, "c": b.c, "r": b.r, "a": a, "ung_vien": td.ung_vien, "pw": b.pw, "minh_dung": b.minh_dung, "chu": loai, "cach_chu": cach, "bst": b.bst}))
            else:
                td.t_cuoi, td.pw, td.bay, td.x, td.y, td.c, td.r = t, b.pw, b.bay, b.x, b.y, b.c, b.r
        for td in self.bong.values():
            if not td.mat and td.id not in co:
                td.mat, td.t_mat, td.luoi_no = True, t, self.luoi_truoc or self.luoi
                sk.append(SuKien("bong_mat", t, {"id": td.id, "c": td.c, "r": td.r, "t_dau": td.t_dau, "t_cuoi": td.t_cuoi}))

        # tia
        cu = Counter((x.c, x.r) for x in self.tia); self.tia = m.tia; self.tia_o = defaultdict(list)
        for x in m.tia: self.tia_o[(x.c, x.r)].append(x)
        for o, n in Counter((x.c, x.r) for x in m.tia).items():
            if n > cu[o]: sk.append(SuKien("tia_moi", t, {"c": o[0], "r": o[1], "con": max(x.con for x in self.tia_o[o])}))

        # đồ
        sk += self._do(m, t)
        self.t_truoc = t
        return sk

    def _chu(self, b, m):
        """chủ bóng -> (ứng viên [id], loai "minh" | "may" | "khong_ro", cách nhận). Theo thứ tự (SO_DO.md A, F):
        1. MÌNH bằng kiểu bóng (+0x30): kiểu của mình khác mọi máy thì bóng mang kiểu đó là của mình, bóng khác là của máy (máy luôn rỗng).
           Không biết kiểu của mình: bóng có kiểu khác rỗng = mình; còn lại: không Radar thì pw > 0 = mình, pw = 0 = máy; có Radar mà pw > 0: không phân biệt được
           bằng pw -> mình nếu pw = sức nước và mình đứng sát ô, còn lại máy gần nhất.
        2. MÁY bằng bst (+0x88): máy đã đặt đúng bst - 1 quả (đếm từ đầu trận); trùng số thì máy gần nhất theo (x2, y2), nếu máy thứ hai sát
           (< so.chu_nhap_nhang ô) thì giữ cả hai (ứng viên > 1: tầm lấy dài hơn); không máy nào khớp số đếm = MẤT ĐẾM -> không rõ chủ, đếm lại theo máy gần nhất.
        3. Không có bst: mọi máy trong so.ban_kinh_chu quanh tâm ô là ứng viên (nhiều hơn 1 thì tầm lấy dài nhất)."""
        mn = next((n for n in m.nguoi if n.minh), None); kb = m.kieu_bong; km = kb.get(mn.id) if mn else None
        gan = lambda n: max(abs(n.vt[0] / O_PX - b.c - 0.5), abs(n.vt[1] / O_PX - b.r - 0.5))
        if mn and km and sum(v == km for v in kb.values()) == 1: la_minh = b.kieu == km
        elif mn and (not kb or km is None) and b.kieu: la_minh = True
        elif mn and not mn.radar: la_minh = b.pw > 0
        elif mn and b.pw > 0 and b.pw == mn.suc and gan(mn) <= self.so.ban_kinh_chu: la_minh = None            # mơ hồ: mình hay máy
        else: la_minh = False
        if la_minh: return [mn.id], "minh", "kieu"
        may = [n for n in m.nguoi if not n.minh and n.song]
        gan_may = sorted((gan(n), n.id) for n in may if gan(n) <= self.so.ban_kinh_chu)
        if la_minh is None: return [mn.id] + [i for _, i in gan_may[:1]], "khong_ro", "mo_ho_minh_may"
        if b.bst is not None and may:
            ds = [n for n in may if self.dem_bst.get(n.id, 0) + 1 == b.bst]
            if len(ds) == 1: self.dem_bst[ds[0].id] = b.bst; return [ds[0].id], "may", "bst"
            if len(ds) > 1:
                d2 = sorted((gan(n), n.id) for n in ds)
                if len(d2) > 1 and d2[1][0] < d2[0][0] + self.so.chu_nhap_nhang: return [i for _, i in d2[:2]], "may", "bst_nhap_nhang"   # không đếm: tránh lệch số
                self.dem_bst[d2[0][1]] = b.bst; return [d2[0][1]], "may", "bst_gan_nhat"
            if gan_may: self.dem_bst[gan_may[0][1]] = b.bst                                  # mất đếm: đếm lại theo máy gần nhất, quả này coi như không rõ chủ
            return [], "khong_ro", "mat_dem"
        if not gan_may: return [], "khong_ro", "khong_ai_gan"
        ds = [i for d, i in gan_may]                       # không bst: MỌI máy trong tầm với của chủ (<= 35 px, SO_DO.md F) đều có thể là chủ -> tầm lấy dài nhất
        return ds, "may", "gan_nhat" if len(ds) == 1 else "gan_nhap_nhang"

    def _so_luoi(self, cu, moi, t):
        sk = []; vo = []; day = []
        for i, (x, y) in enumerate(zip(cu, moi)):
            if x == y: continue
            c, r = i % COT, i // COT
            if x == "2" and y == "0": vo.append((c, r))
            elif x == "0" and y == "2": day.append((c, r))
        for d in day:
            gan = [v for v in vo if abs(v[0] - d[0]) + abs(v[1] - d[1]) == 1]
            if gan: vo.remove(gan[0]); sk.append(SuKien("thung_day", t, {"tu": gan[0], "den": d}))
        for c, r in vo: self.thung_vo.append((t, c, r)); sk.append(SuKien("thung_vo", t, {"c": c, "r": r}))
        return sk

    def _do(self, m, t):
        sk = []; co = set()
        for d in m.do:
            k = (d.c, d.r, d.ma); co.add(k)
            if k not in self.do or self.do[k].mat:
                self.do[k] = TheoDoiDo(d.c, d.r, d.ma, t); sk.append(SuKien("do_moi", t, {"c": d.c, "r": d.r, "ma": d.ma, "ten": ten_do(d.ma), "bay": d.dem_bay}))
            else: self.do[k].t_cuoi = t
        for k, td in self.do.items():
            if td.mat or k in co: continue
            td.mat, td.t_mat = True, t
            # mất vì: người đứng sát ô (nhặt) / tia đang ở ô (bị phá) / không rõ. Người = MÌNH theo x, y, MÁY theo x2, y2
            kc = lambda n: max(abs(n.vt[0] / O_PX - td.c - 0.5), abs(n.vt[1] / O_PX - td.r - 0.5))
            ng = [n.id for n in m.nguoi if n.song and kc(n) <= self.so.ban_kinh_nhat]
            gan = [n.id for n in m.nguoi if n.song and kc(n) <= self.so.ban_kinh_nhat_rong]
            tia = (td.c, td.r) in self.tia_o or any((td.c + dc, td.r + dr) in self.tia_o for dc, dr in KE)
            base = {"c": td.c, "r": td.r, "ma": td.ma, "ten": ten_do(td.ma)}
            if ng and (td.c, td.r) not in self.tia_o: td.ket = "nhat"; sk.append(SuKien("do_nhat", t, {**base, "nguoi": ng}))
            elif tia: td.ket = "tia"; sk.append(SuKien("do_tia", t, base))
            else: td.ket = "mat"; sk.append(SuKien("do_mat", t, {**base, "nguoi": gan}))
        return sk
