"""Tầm từng bóng (SO_DO.md mục 6, 8): tầm CHỐT LÚC ĐẶT, nhặt Nước sau đó KHÔNG làm dài bóng đã đặt (26 / 26).

Tầm DÙNG ĐỂ NÉ (tam_ne), theo thứ tự:
  pw > 0                      Radar (bóng nào cũng có) hoặc bóng mình: dùng THẲNG, nhớ theo id bóng     nguon "pw"
  chủ là 1 máy, hồ sơ chắc    tầm = 2 + số Nước máy nhặt (tối đa so.tam_toi_da_may)                      nguon "may_luat"
  máy đã nhặt Ultra           tầm thật là mức tối đa riêng từng máy (ít mẫu): né bằng giả định dài       nguon "may_ultra"
  mọi trường hợp không chắc   giả định dài tới vật cản (so.tam_may_dai)                                  nguon "gia_dinh", ly_do:
      doc_giua_tran (bắt đầu đọc sau đầu trận) · mat_mau (đồ / thùng đổi trong khoảng mất mẫu > ngưỡng) · tranh_mon (2 người cùng sát 1 món)
      thieu_mau_nhat (Nước / Ultra / món lạ biến mất mà không rõ ai nhặt) · mon_chua_ro (máy nhặt món lạ) · chu_khong_ro (chủ bóng không rõ)
Quỷ xanh lá (mã 17): chưa đủ mẫu, KHÔNG rút ngắn tầm (giữ tầm cũ). Hồ sơ máy hết "chắc" thì chắc lại ở trận sau.
Đo tầm thật từ tia sau mỗi vụ nổ (quan_sat) chỉ để KIỂM ĐỘC LẬP (kiem_nguy.py), không đưa ngược vào hồ sơ.
"""
from kieu import HUONG_VEC, TEN_DO, o_luoi

MA_NUOC, MA_ULTRA, MA_QUY_XANH = 2, 4, 17


class TamBong:
    __slots__ = ("id", "ung_vien", "tam_ne", "nguon", "chac", "tam_uoc", "ly_do", "minh")

    def __init__(self, id, ung_vien, tam_ne, nguon, chac, tam_uoc, ly_do, minh):
        self.id, self.ung_vien, self.tam_ne, self.nguon, self.chac = id, ung_vien, tam_ne, nguon, chac
        self.tam_uoc, self.ly_do, self.minh = tam_uoc, ly_do, minh      # tam_uoc: mức luật / đo được (để HIỆN và SO, không để né)


class HoSoMay:
    def __init__(self, id, ten, so, ly_do=None):
        self.id, self.ten, self.so = id, ten, so
        self.nuoc_nhat = self.ultra_nhat = self.nuoc_co_the = 0
        self.ly_do = ly_do                 # None = hồ sơ chắc

    @property
    def chac(self): return self.ly_do is None
    @property
    def tam(self):                         # tầm luật cho bóng đặt BÂY GIỜ
        if self.ultra_nhat: return self.so.tam_toi_da_theo_ten.get(self.ten, self.so.tam_toi_da_may)
        return min(self.so.tam_dau_may + self.nuoc_nhat, self.so.tam_toi_da_may)
    def mat_chac(self, ly_do):
        if self.ly_do is None: self.ly_do = ly_do


class Tam:
    def __init__(self, so): self.so = so; self.xoa()

    def xoa(self):
        self.bong = {}; self.may = {}; self.cho_no = []; self.quan_sat = []; self.da_no = []; self.giua_tran = False

    def tam_cua(self, id): return self.bong.get(id)

    def tam_ne(self, id):
        t = self.bong.get(id)
        return (t.tam_ne, t.chac) if t else (self.so.tam_may_dai, False)

    def _ho_so(self, n):
        h = self.may.get(n.id)
        if h is None:
            h = self.may[n.id] = HoSoMay(n.id, n.ten, self.so, "doc_giua_tran" if self.giua_tran else None)
        return h

    def cap_nhat(self, ban, sks):
        for sk in sks:
            if sk.loai == "tran_moi": self.xoa(); self.giua_tran = sk.du["gio"] > self.so.dau_tran_gio
        if not ban.trong_tran: return
        for n in ban.may: self._ho_so(n)
        minh = ban.minh
        for sk in sks:
            d = sk.du
            if sk.loai == "bong_moi": self._gan_chu(ban, d, minh)
            elif sk.loai == "do_nhat": self._nhat(ban, d)
            elif sk.loai == "do_mat": self._mat_do(ban, d)
            elif sk.loai == "bong_mat":
                td = ban.bong[d["id"]]
                self.da_no.append((sk.t, td.c, td.r, td.id))
                self.cho_no.append({"id": td.id, "c": td.c, "r": td.r, "t_mat": sk.t, "t_cuoi": td.t_cuoi, "luoi": ban.luoi_truoc or ban.luoi,
                                    "cung": [0, 0, 0, 0], "tam": 0})
        if ban.vua_mat_mau and any(sk.loai in ("do_mat", "thung_vo") for sk in sks):     # đồ có thể đã rơi + bị máy nhặt trong khoảng mất mẫu
            for h in self.may.values(): h.mat_chac("mat_mau")
        self._pw_den_sau(ban)
        self._do_tia(ban)

    # ---- chủ + tầm lúc đặt ----
    def _gan_chu(self, ban, d, minh):
        uv = tuple(d["ung_vien"]); dai = self.so.tam_may_dai; chu = d.get("chu")
        if d["pw"] > 0: tb = TamBong(d["id"], uv, d["pw"], "pw", True, d["pw"], None, chu == "minh")          # Radar: pw = tầm thật, NHỚ theo id (hết Radar pw về 0)
        elif chu == "minh" and minh and minh.suc > 0: tb = TamBong(d["id"], uv, minh.suc, "minh", True, minh.suc, None, True)
        elif chu == "may" and uv and all(i in self.may for i in uv):
            hs = [self.may[i] for i in uv]; sai = next((h for h in hs if not h.chac), None)
            if sai: tb = TamBong(d["id"], uv, dai, "gia_dinh", False, max(h.tam for h in hs), sai.ly_do, False)
            elif any(h.ultra_nhat for h in hs): tb = TamBong(d["id"], uv, dai, "may_ultra", False, max(h.tam for h in hs), "ultra_chua_biet_muc_tren", False)
            else: tt = max(h.tam for h in hs); tb = TamBong(d["id"], uv, tt, "may_luat", True, tt, None, False)   # nhập nhằng 2 máy: tầm dài hơn
        else: tb = TamBong(d["id"], uv, dai, "gia_dinh", False, None, d.get("cach_chu") if chu == "khong_ro" else "chu_khong_ro", False)
        self.bong[d["id"]] = tb

    def _pw_den_sau(self, ban):
        """bóng đã nằm sẵn / đặt trước lúc bật Radar: pw hiện lên SAU -> đổi sang pw và nhớ. (Radar hết thì pw về 0 nhưng tầm đã nhớ giữ nguyên.)"""
        for b in ban.bong_song():
            tb = self.bong.get(b.id)
            if tb is not None and b.pw > 0 and tb.nguon != "pw": tb.tam_ne, tb.nguon, tb.chac, tb.tam_uoc, tb.ly_do = b.pw, "pw", True, b.pw, None

    # ---- đồ máy nhặt ----
    def _nhat(self, ban, d):
        ma = d["ma"]; ai = d["nguoi"]; may = [h for h in (self.may.get(i) for i in ai) if h]
        if not may: return                                          # chỉ mình nhặt
        if len(ai) > 1:
            for h in may:
                if ma == MA_NUOC: h.nuoc_co_the += 1
                h.mat_chac("tranh_mon")
        else:
            h = may[0]
            if ma == MA_NUOC: h.nuoc_nhat += 1
            elif ma == MA_ULTRA: h.ultra_nhat += 1
            elif ma not in TEN_DO: h.mat_chac("mon_chua_ro")        # món lạ có thể đổi tầm; món đã biết (kể cả mã 17) giữ tầm cũ

    def _mat_do(self, ban, d):
        if d["ma"] in (MA_NUOC, MA_ULTRA) or d["ma"] not in TEN_DO:     # có thể bị máy nhặt trong khe mẫu
            for i in d["nguoi"]:
                if i in self.may: self.may[i].mat_chac("thieu_mau_nhat")

    # ---- đo tầm thật từ tia (chỉ để kiểm độc lập) ----
    def _do_tia(self, ban):
        t = ban.mau.t; con = []
        for p in self.cho_no:
            for d in range(4):
                dc, dr = HUONG_VEC[d]; j = p["cung"][d] + 1
                while any(self._cua_no(e, d, j, p, t) for e in ban.tia_o.get((p["c"] + dc * j, p["r"] + dr * j), ())): p["cung"][d] = j; j += 1
            if (p["c"], p["r"]) in ban.tia_o: p["tam"] = 1
            if t - p["t_mat"] < self.so.doi_do_tia: con.append(p); continue
            self.quan_sat.append(self._ket(p))
        self.cho_no = con

    def _cua_no(self, e, d, j, p, t):
        """ô tia e thuộc vụ nổ p: đúng hướng, thân / đầu, giờ hiện khớp giờ nổ + trễ lan (tránh nhầm tia bóng khác cùng hàng)"""
        if e.huong != d or e.loai not in (1, 2): return False
        hien = t - (self.so.tia_song_con - e.con)
        return p["t_cuoi"] - 0.05 <= hien <= p["t_mat"] + 0.04 + self.so.tre_lan_max_moi_o * max(j - 1, 0) + 0.03

    def _ket(self, p):
        tb = self.bong.get(p["id"]); co_no = bool(p["tam"]); chinh, duoi, xet = None, 0, []
        for d in range(4):
            dc, dr = HUONG_VEC[d]; m = p["cung"][d]; ke_o = (p["c"] + dc * (m + 1), p["r"] + dr * (m + 1)); ke = o_luoi(p["luoi"], *ke_o)
            vat_can = ke != "0" or m == 0        # bóng / đồ KHÔNG chặn tia; hướng 0 ô mà ô kề trống = bị chặn bởi thứ không rõ
            xet.append((d, m, "chan" if vat_can else "tu_nhien")); duoi = max(duoi, m)
            if not vat_can: chinh = m if chinh is None else (chinh if chinh == m else -1)
        if chinh == -1: chinh = None
        chong = any(i != p["id"] and abs(t - p["t_mat"]) <= self.so.no_chong_s and (c == p["c"] or r == p["r"]) for t, c, r, i in self.da_no)   # nổ cùng lúc cùng hàng / cột: tia lẫn nhau
        if chong: chinh = None
        return {"chong": chong, "id": p["id"], "c": p["c"], "r": p["r"], "co_no": co_no, "t_no": p["t_mat"], "huong": xet, "chinh_xac": chinh, "duoi": duoi,
                "ung_vien": tb.ung_vien if tb else (), "nguon": tb.nguon if tb else None, "tam_ne": tb.tam_ne if tb else None,
                "tam_uoc": tb.tam_uoc if tb else None, "ly_do": tb.ly_do if tb else None, "minh": tb.minh if tb else None,
                "pw": tb.tam_ne if tb and tb.nguon == "pw" else None}
