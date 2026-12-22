"""day_thung.py (16/12/2026, công tắc DAY_THUNG trong chung/hang_so.py): ĐẨY THÙNG X mở đường khi xuất phát bị KÍN.

Người dùng chốt (NGUOI_DUNG_CHOT mục 21): Thuyền chiến 15 có ô xuất phát bị khối vàng V + thùng gỗ X bao 4 phía ((10,7), (4,7), hốc hàng 0 (5,0) / (9,0)).
Đứng chờ máy dọn mất 40 s+, đặt bóng ở ô kín là tự nhốt -> bỏ luật "không đẩy thùng" CHỈ cho trường hợp này (lúc bình thường vẫn không đẩy thùng vô cớ).

Cách làm (thuần, không bấm; trả hướng cho nao.buoc, tran.py giữ phím qua đường gửi phím cũ doi_phim -> postToPid):
 1. KÍN = vùng đi được từ ô đang đứng (không đẩy; chặn = khối / chưa rõ / thân tàu / trụ / bóng) <= DAY_VUNG_KIN ô, không có nguy hiểm gấp
    (nao.buoc truyền `an`: đường né rỗng, không te, không tia trong 3 ô tới 2 s, không bị nhốt).
 2. ỨNG VIÊN = (ô đứng s trong vùng, hướng d) sao cho ô k = s + d là thùng X (màu `loai_khoi_mau` ưu tiên, không rõ thì bố cục gốc `DiaHinh.la_thung_bo_cuc`;
    khối vàng V, tường, trụ, thân tàu KHÔNG phải) và ô sau b = k + d là SÀN trống (không bóng / người / máy / đồ / tia / bom ẩn, không đánh dấu "không đẩy được").
    CHỌN: vùng đi được sau khi đẩy (BFS từ k, thùng dời sang b) LỚN NHẤT (mở ra nhiều sàn nhất), hoà thì đường tới ô đứng ngắn hơn. Ô đứng khác ô hiện tại:
    đi tới đó trước (hốc hàng 0: ô giữa (9,0) có thùng dưới mà sau nó là khối V -> đi sang (8,0) / (10,0) rồi đẩy xuống).
 3. GIỮ phím d tối đa DAY_GIU_S s. Mỗi khung (khi thấy mũi tên thật): tiến = (p - p0)·d. tiến >= DAY_DICH = thùng / thân bắt đầu dịch ("day_dich");
    tiến >= DAY_XONG = đẩy được, thả phím ("day_xong", DiaHinh.day_xong: ô thùng cũ thành sàn, ô sau thành thùng). Hết DAY_GIU_S mà chưa dịch = "day_hut":
    đánh dấu (thùng, hướng) không đẩy được DAY_NHO_S s (hụt trước 3 s đầu chỉ 1 s: có thể chưa điều khiển được) rồi thử hướng khác; hết hướng thì
    trả None = hành vi cũ (chờ), log "day_het_huong" (không spam).
 4. Nguy hiểm tới (nao truyền an = False): bỏ đẩy ngay ("day_huy"), né ưu tiên. Ra khỏi vùng kín thì module không làm gì nữa -> farm / né như thường.
GHI ĐO (quyet_dinh.txt; dạng "giây day_xxx {json}", cham_diem.py --day đếm): day_bat_dau (hướng, ô thùng, ô đứng, p, lệch tâm, ứng viên), day_dich (sau bao lâu giữ phím),
day_xong / day_hut (giữ bao lâu, tiến tối đa, thùng tới ô nào), day_thay (3 s sau: DiaHinh thấy ô thùng cũ thành sàn / ô sau thành thùng lúc nào), day_het_huong,
day_huy. Mỗi khung trong lúc đẩy: trường "day" của dòng JSON khung {pha, k, d, tien, xk, xb: màu thùng X còn ở ô k / đã ở ô b}.
Kiểm: kiem_tra/kiem_day.py (không cần game)."""
import json
from chung.json_an import dumps_an
from collections import deque
from chung.hang_so import (COT, HANG, LEN, XUONG, TRAI, PHAI, DAY_GIU_S, DAY_VUNG_KIN, DAY_DICH, DAY_XONG, DAY_HOAN_S, DAY_LECH,
                           DAY_NHO_S, DAY_TOI_DA, DAY_T_MIN, DAY_HUT_TAT, DAY_BEN, DAY_NHO_MOI, DAY_LAC, DAY_HOC, DAY_HOC_NHO_S, DAY_HOC_TOI_DA)
from nhan_dien.nhin_ban import loai_khoi_mau

D4 = ((0, -1), (0, 1), (-1, 0), (1, 0))
PHIM = {(0, -1): LEN, (0, 1): XUONG, (-1, 0): TRAI, (1, 0): PHAI}
TEN_HUONG = {(0, -1): "len", (0, 1): "xuong", (-1, 0): "trai", (1, 0): "phai"}
TAM_X, TAM_Y = 0.54, 0.47      # tâm thân so với góc ô (như di_o.py)
CAN_MAX = 0.6                  # s: căn tâm tối đa trước khi giữ phím đẩy
MAT_DAU_S = 3.0                # s: mất mũi tên quá chừng này thì bỏ đẩy (nao cũng coi là mất dấu / gục sau 3 s)
BUOC_DI_S = 0.35               # s mỗi ô: mất mũi tên khi đang đi tới ô đứng thì tính giờ thay vị trí


# DAY_HOC: (thùng, hướng) đo thật 16–17/12 (du_lieu/ghi quyet_dinh day_xong / day_hut): (10,8) đẩy XUỐNG chỉ 11 được / 62 hụt (hướng phải (11,7): 59 / 61 được, (3,7) trái 50 / 2, (4,8) xuống 24 / 0):
# chưa rõ vì sao ((10,9) trông là sàn). Chỉ xếp SAU khi hoà điểm (vùng sau đẩy bằng nhau): thử hướng chắc trước, khỏi mất ~1,5 s giữ phím hụt đầu trận
DAY_KHO = {((10, 8), (0, 1))}


class Day:
    """kết quả 1 khung: huong = phím mũi tên giữ (None = thả), duong = đường đi tới ô đứng (cho duong_cu), ghi = dict nối vào JSON khung, dong / log như nao.Viec"""
    __slots__ = ("huong", "duong", "ghi", "dong", "log")
    def __init__(self): self.huong = None; self.duong = []; self.ghi = None; self.dong = []; self.log = []


def _trong(o): return 0 <= o[0] < COT and 0 <= o[1] < HANG


def vung_di_duoc(chan, s, cap=40):
    """các ô đi được từ s (không đẩy gì), tối đa cap ô"""
    thay = {s}; q = deque([s])
    while q and len(thay) < cap:
        o = q.popleft()
        for d in D4:
            n = (o[0] + d[0], o[1] + d[1])
            if _trong(n) and n not in chan and n not in thay: thay.add(n); q.append(n)
    return thay


def duong_toi(chan, s, e):
    """đường ngắn nhất s -> e: list ô SAU s (rỗng nếu s == e), None nếu không tới được"""
    if s == e: return []
    cha = {s: None}; q = deque([s])
    while q:
        o = q.popleft()
        for d in D4:
            n = (o[0] + d[0], o[1] + d[1])
            if not _trong(n) or n in cha or n in chan: continue
            cha[n] = o
            if n == e:
                kq = []
                while n != s: kq.append(n); n = cha[n]
                return kq[::-1]
            q.append(n)
    return None


class DayThung:
    def __init__(self, dia):
        self.dia = dia
        self.khong_day = {}      # (ô thùng, hướng) -> hết hạn (giây trong trận)
        self.dang = None         # lần đẩy đang làm (dict) hoặc None
        self.so_lan = 0          # số lần ĐÃ bắt đầu giữ phím (chống lặp)
        self.dem = {"bat_dau": 0, "duoc": 0, "hut": 0, "huy": 0}
        self.theo = None         # theo dõi 3 s sau khi kết thúc: DiaHinh thấy gì
        self.nk_da = 0
        self.hut_lien = 0        # số lần hụt liền (chưa có lần được nào): >= DAY_HUT_TAT thì tắt đẩy cả trận (HLM36 17/19 hụt, tiến đúng 0,00: thùng không đẩy được)
        self.ranh = None; self.tat = False; self.lac_o = None; self.lac_t = -9.0
        self.so_hoc = 0          # DAY_HOC: số lần giữ phím trong hốc 1 ô (giới hạn riêng DAY_HOC_TOI_DA)
        self.hoc_xet = False     # khung này đang trong hốc 1 ô (DAY_HOC): _da_hut nhớ hụt ngắn hơn
        self.hoc_ghi = False     # đã ghi day_hoc của lần kẹt hốc này (chống spam)
        self.ly_cuoi = None      # lý do không có hướng lần cuối (log khi đổi)
        self.cho_dong = []; self.cho_log = []   # dòng ghi / log phát sinh khi buoc() trả None (kết thúc, huỷ, hết hướng, theo dõi): nao lấy qua lay_dong()

    def _chu_ky(self, k):
        """chữ ký bàn quanh thùng k (ô trong 2 bước của k): đổi = có thùng / khối quanh nó vỡ hoặc mới, đáng thử lại"""
        t = self.dia.t; c0, r0 = k
        return tuple(int(t[r, c]) for r in range(max(0, r0 - 2), min(HANG, r0 + 3)) for c in range(max(0, c0 - 2), min(COT, c0 + 3)) if abs(c - c0) + abs(r - r0) <= 2)

    def _da_hut(self, k, d, now):
        """16/12 (lô tu2: HLM36 hụt 17/19 lần, thử lại CÙNG thùng mỗi 1,7 s vì nhớ hụt chỉ 1 s trước 3 s đầu / hết 15 s): hụt 1 lần = coi không đẩy được cho tới khi bàn quanh thùng ĐỔI (hoặc hết DAY_NHO_S)"""
        e = self.khong_day.get((k, d))
        if e is None: return False
        het, sig, t_hut = e
        if self.hoc_xet and now - t_hut >= DAY_HOC_NHO_S: self.khong_day.pop((k, d), None); return False   # trong hốc 1 ô: thử lại sớm (đứng chờ 40 s+ đắt hơn)
        if now >= het or (DAY_NHO_MOI and sig != self._chu_ky(k)): self.khong_day.pop((k, d), None); return False
        return True

    def _la_hoc(self, nao, toi, vung):
        """DAY_HOC: hốc 1 ô THẬT: vùng đi được = đúng 1 ô và cả 4 mặt là khối / tường / trụ / mép bàn (không mặt nào chỉ vì bóng / người đứng tạm)"""
        if len(vung) != 1: return False
        ban = nao.ban; kho = self.dia.hop() | set(ban.tuong_chan) | set(ban.tuong_di); tam = set(ban.thay) | set(nao.nguoi_o)
        for d in D4:
            o = (toi[0] + d[0], toi[1] + d[1])
            if not _trong(o): continue
            if o in tam or o not in kho: return False
        return True

    # ---------- hình học ----------
    def _chan(self, nao):
        ban = nao.ban
        return self.dia.hop() | set(ban.tuong_chan) | set(ban.tuong_di) | set(ban.thay)

    def _cam_sau(self, nao):
        """ô KHÔNG được đẩy thùng tới (bóng, người, máy, đồ, tia, bom ẩn, ô cấm vĩnh viễn)"""
        ban = nao.ban
        return set(ban.thay) | set(nao.nguoi_o) | set(nao.do) | set(ban.te_cuoi) | set(nao.nuoc_nho) | set(ban.bom_an or ()) | set(ban.vinh) | set(ban.vua)

    def ung_vien(self, nao, a, now, toi, chan, vung):
        """mọi (ô đứng, hướng) đẩy được; mỗi phần tử dict; sắp theo (vùng sau đẩy giảm, đường tới ngắn, thứ tự). a: ảnh (đọc màu thùng)"""
        xm, vm = loai_khoi_mau(a)
        cam = self._cam_sau(nao); dia = self.dia; kq = []
        for s in sorted(vung):
            for d in D4:
                k = (s[0] + d[0], s[1] + d[1]); b = (k[0] + d[0], k[1] + d[1])
                if not (_trong(k) and _trong(b)) or not dia.la_khoi(k): continue
                if self._da_hut(k, d, now): continue
                la_x = bool(xm[k[1], k[0]]) or (not vm[k[1], k[0]] and dia.la_thung_bo_cuc(k))
                if not la_x or not dia.la_san(b) or b in cam or b in chan: continue
                dd = duong_toi(chan, toi, s)
                if dd is None: continue
                sau = len(vung_di_duoc((chan - {k}) | {b}, k))
                kq.append({"s": s, "d": d, "k": k, "b": b, "sau": sau, "di": len(dd), "mau": bool(xm[k[1], k[0]])})
        kq.sort(key=lambda u: (-u["sau"], (u["k"], u["d"]) in DAY_KHO if DAY_HOC else 0, u["di"], u["s"], u["d"]))
        return kq

    # ---------- một khung ----------
    def buoc(self, nao, a, now, doan, an):
        """trả Day (đang đẩy / đi tới ô đẩy: nao dùng huong, bỏ qua Kính / viec_yen / phanh) hoặc None (không việc gì: não làm như cũ).
        an = không có nguy hiểm gấp (nao.buoc tính)."""
        self._theo_doi(now); self.ranh = None
        if now < DAY_T_MIN: return None
        if not an:
            if self.dang is not None: return self._huy(now, "nguy")
            return None
        pc = nao.p_cu
        if pc is None or now - nao.t_p > MAT_DAU_S:   # mất mũi tên lâu (hàng 0–1 hay mất): vẫn dùng vị trí thật cuối cùng tới chừng này giây
            if self.dang is not None: return self._huy(now, "mat_dau")
            return None
        toi = (int(pc[0]), int(pc[1]))
        chan = self._chan(nao)
        if self.dang is None:
            vung = vung_di_duoc(chan, toi)
            if len(vung) > DAY_VUNG_KIN: self.ly_cuoi = None; self.hoc_xet = False; self.hoc_ghi = False; return None
            hoc = bool(DAY_HOC and self._la_hoc(nao, toi, vung)); self.hoc_xet = hoc
            if not hoc: self.hoc_ghi = False
            if DAY_HUT_TAT > 0 and self.hut_lien >= DAY_HUT_TAT and not self.tat and not hoc:
                self.tat = True
                self.cho_dong.append(f"{now:.2f} day_tat " + dumps_an({"hut_lien": self.hut_lien, "dung": list(toi)})); self.cho_log.append(f"hụt {self.hut_lien} lần liền, chưa lần nào được: tắt đẩy thùng cả trận, đi lại trong vùng kín ({now:.1f}s)")
            het_luot = (self.so_hoc >= DAY_HOC_TOI_DA) if hoc else (self.tat or self.so_lan >= DAY_TOI_DA)   # trong hốc: giới hạn riêng, không theo "tắt vì hụt liền" / DAY_TOI_DA
            uv = [] if het_luot else self.ung_vien(nao, a, now, toi, chan, vung)
            if hoc and not self.hoc_ghi:
                self.hoc_ghi = True
                self.cho_dong.append(f"{now:.2f} day_hoc " + dumps_an({"dung": list(toi), "ung_vien": [(list(x["k"]), TEN_HUONG[x["d"]], list(x["b"])) for x in uv], "so_hoc": self.so_hoc}))
                self.cho_log.append(f"HỐC 1 ô bốn mặt chặn ({toi}): {len(uv)} thùng đẩy được ({now:.1f}s)")
            if not uv:
                if self.ly_cuoi != "het":
                    self.ly_cuoi = "het"
                    self.cho_dong.append(f"{now:.2f} day_het_huong " + dumps_an({"dung": list(toi), "vung": len(vung)}))
                    self.cho_log.append(f"kín (vùng {len(vung)} ô) mà không có thùng X nào đẩy được ({now:.1f}s)")
                self.ranh = (toi, vung, chan)   # nao gọi lac() nếu viec_yen (đặt bóng / nhặt / đi tuần) cũng không có việc
                return None
            u = uv[0]; self.ly_cuoi = None
            self.dang = {"s": u["s"], "d": u["d"], "k": u["k"], "b": u["b"], "pha": "di", "t_bat": now, "t0": None, "p0": None, "t_dich": None,
                         "hoc": hoc, "tien_max": 0.0, "t_can": None, "lech0": None, "uv": [(list(x["s"]), TEN_HUONG[x["d"]], list(x["k"]), x["sau"]) for x in uv[:4]], "sau": u["sau"], "mau": u["mau"]}
        r = self._tiep(nao, a, now, pc, toi, chan, doan)
        return r

    def lac(self, now):
        """nao gọi khi kín + hết hướng đẩy + viec_yen không có việc: trả Day (lắc / đi qua lại trong vùng) hoặc None"""
        if not DAY_LAC or self.ranh is None: return None
        toi, vung, chan = self.ranh
        return self._lac(None, toi, vung, chan, now)

    def _lac(self, pc, toi, vung, chan, now):
        """16/12: kín mà hết hướng đẩy (hoặc đã tắt đẩy) thì KHÔNG đứng chờ máy dọn (luật 22 / 30): vùng >= 2 ô thì đi qua lại giữa các ô vùng; vùng 1 ô thì lắc nhẹ trong ô
        (lần lượt giữ 4 phím mỗi 0,3 s: bị khối chặn nên thân chỉ nhích trong ô; khối vỡ thì thân tự ra, vùng lớn lên và não làm việc thường)."""
        r = Day()
        if len(vung) <= 1:
            r.huong = (TRAI, LEN, PHAI, XUONG)[int(now / 0.3) % 4]; r.ghi = {"pha": "lac", "o": list(toi)}
            return r
        if self.lac_o is None or self.lac_o == toi or self.lac_o not in vung or now - self.lac_t > 4.0:
            ds = sorted(o for o in vung if o != toi); self.lac_o = ds[int(now * 7) % len(ds)]; self.lac_t = now
        dg = duong_toi(chan, toi, self.lac_o)
        if not dg: self.lac_o = None; return None
        r.huong = PHIM[(dg[0][0] - toi[0], dg[0][1] - toi[1])]; r.duong = dg; r.ghi = {"pha": "lac", "o": list(self.lac_o)}
        return r

    def lay_dong(self):
        """(dòng ghi, dòng log) phát sinh khi buoc() trả None (day_het_huong, day_xong / day_hut / day_huy, day_thay); gọi mỗi khung, xoá sau khi lấy"""
        d, l = self.cho_dong, self.cho_log; self.cho_dong = []; self.cho_log = []
        return d, l

    def _tiep(self, nao, a, now, pc, toi, chan, doan):
        d = self.dang; dd = d["d"]; k = d["k"]; b = d["b"]; s = d["s"]
        r = Day()
        # kiểm lại điều kiện còn đúng (thùng còn đó, sau thùng vẫn trống) chỉ khi chưa giữ phím
        if d["pha"] == "di":
            if not self.dia.la_khoi(k) or b in self._cam_sau(nao) or not self.dia.la_san(b):
                return self._huy(now, "doi_canh")
            if "n_di" not in d: d["n_di"] = len(duong_toi(chan, toi, s) or [])
            den = toi == s or (doan and now - d["t_bat"] > 0.4 + BUOC_DI_S * d["n_di"])   # mất mũi tên quá lâu: coi như đã tới (đi tới tường tự dừng)
            if not den:
                dg = duong_toi(chan, toi, s)
                if dg is None: return self._huy(now, "het_duong")
                r.huong = PHIM[(dg[0][0] - toi[0], dg[0][1] - toi[1])]; r.duong = dg
                r.ghi = {"pha": "di", "s": list(s), "k": list(k), "d": TEN_HUONG[dd]}
                return r
            # đã tới ô đứng: căn tâm theo trục ngang với hướng đẩy
            lat = 0.0 if toi != s else ((pc[0] - (s[0] + TAM_X)) if dd[0] == 0 else (pc[1] - (s[1] + TAM_Y)))
            if d["t_can"] is None: d["t_can"] = now
            if abs(lat) > DAY_LECH and now - d["t_can"] < CAN_MAX:
                if dd[0] == 0: r.huong = TRAI if lat > 0 else PHAI
                else: r.huong = LEN if lat > 0 else XUONG
                r.ghi = {"pha": "can", "s": list(s), "k": list(k), "d": TEN_HUONG[dd], "lech": round(lat, 2)}
                return r
            d["pha"] = "giu"; d["t0"] = now; d["p0"] = (float(pc[0]), float(pc[1])) if toi == s else (s[0] + TAM_X, s[1] + TAM_Y); d["lech0"] = round(lat, 2)
            self.so_lan += 1; self.dem["bat_dau"] += 1
            if d.get("hoc"): self.so_hoc += 1
            r.dong.append(f"{now:.2f} day_bat_dau " + dumps_an({"thung": list(k), "huong": TEN_HUONG[dd], "dung": list(s), "sau": list(b), "p": [round(pc[0], 2), round(pc[1], 2)],
                                                                  "lech": d["lech0"], "vung_sau": d["sau"], "mau_x": d["mau"], "ung_vien": d["uv"], "lan": self.so_lan}, ensure_ascii=False))
            r.log.append(f"ĐẨY thùng {k} hướng {TEN_HUONG[dd]} (đứng {s}, sau thùng {b}, vùng sau đẩy {d['sau']} ô, lệch {d['lech0']}) ({now:.1f}s)")
        # ---- giữ phím ----
        tien = d.get("tien", 0.0)
        if not doan:
            tien = float((pc[0] - d["p0"][0]) * dd[0] + (pc[1] - d["p0"][1]) * dd[1])
            d["tien"] = tien
            if tien > d["tien_max"]: d["tien_max"] = tien
            # 16/12 (HLM36 015552: 1 khung nhiễu lúc 1,33 s báo tiến 0,52 -> "dịch" -> 1,2 s sau coi là ĐẨY ĐƯỢC, DiaHinh xoá thùng (3,7), tool húc thùng thật 50 s):
            # dịch / xong chỉ tính khi >= 2 khung THẬT liền nhau đều vượt ngưỡng; kết "dich_roi_dung" xét tiến HIỆN TẠI (trung bình 3 khung cuối), không phải tien_max
            d["gan"] = (d.get("gan", []) + [tien])[-3:]
            d["n_dich"] = d.get("n_dich", 0) + 1 if tien >= DAY_DICH else 0
            d["n_xong"] = d.get("n_xong", 0) + 1 if tien >= DAY_XONG else 0
        tien_gan = sum(d.get("gan", [0.0])) / max(1, len(d.get("gan", [0.0])))
        n_can = 2 if DAY_BEN else 1   # DAY_BEN=0: như tu2 gốc (1 khung vượt ngưỡng là tính; kết "dich_roi_dung" theo tien_max; không có "tut_lai")
        if not DAY_BEN: tien_gan = d["tien_max"]
        if d["t_dich"] is None and d.get("n_dich", 0) >= n_can:
            d["t_dich"] = now
            r.dong.append(f"{now:.2f} day_dich " + dumps_an({"sau_s": round(now - d["t0"], 2), "tien": round(d["tien_max"], 2), "thung": list(k), "huong": TEN_HUONG[dd]}))
            r.log.append(f"thùng / thân bắt đầu dịch sau {now - d['t0']:.2f} s giữ phím ({now:.1f}s)")
        if d.get("n_xong", 0) >= n_can and tien_gan >= DAY_XONG * 0.8: return self._ket(nao, now, True, "xong", r)
        if DAY_BEN and d["t_dich"] is not None and tien_gan < 0.15 and len(d.get("gan", [])) >= 3: return self._ket(nao, now, False, "tut_lai", r)   # đã "dịch" mà thân quay về chỗ cũ: nhiễu / thùng không dịch
        if d["t_dich"] is not None and now - d["t_dich"] > DAY_HOAN_S: return self._ket(nao, now, bool(tien_gan >= 0.5), "dich_roi_dung", r)   # bool() thật: np.bool_ làm json.dumps chết (16/12 lô tu2 trận 3)
        if d["t_dich"] is None and now - d["t0"] > DAY_GIU_S: return self._ket(nao, now, False, "het_gio", r)
        xm, _ = loai_khoi_mau(a)
        r.huong = PHIM[dd]
        r.ghi = {"pha": "giu", "k": list(k), "d": TEN_HUONG[dd], "tien": round(tien, 2), "xk": bool(xm[k[1], k[0]]), "xb": bool(xm[b[1], b[0]]), "t_giu": round(now - d["t0"], 2)}
        return r

    def _ket(self, nao, now, duoc, ly, r):
        duoc = bool(duoc)
        """kết thúc lần đẩy: trả Day thả phím (huong None) để khung này nao không chen Kính soi / việc rảnh giữa 2 lần thử"""
        d = self.dang; dd = d["d"]; k, b = d["k"], d["b"]
        gi = round(now - d["t0"], 2)
        thong = {"thung": list(k), "huong": TEN_HUONG[dd], "giu_s": gi, "tien_max": round(d["tien_max"], 2), "sau_s": None if d["t_dich"] is None else round(d["t_dich"] - d["t0"], 2),
                 "den": list(b) if duoc else None, "ly": ly}
        if duoc:
            self.dem["duoc"] += 1; self.hut_lien = 0; self.dia.day_xong(now, k, b)
            r.dong.append(f"{now:.2f} day_xong " + dumps_an(thong)); r.log.append(f"ĐẨY ĐƯỢC thùng {k} -> {b} (giữ {gi:.2f} s, tiến {d['tien_max']:.2f} ô) ({now:.1f}s)")
        else:
            self.dem["hut"] += 1
            self.khong_day[(k, dd)] = (now + (DAY_NHO_S if DAY_NHO_MOI else (1.0 if now < 3.0 else 15.0)), self._chu_ky(k), now)   # DAY_NHO_MOI=0: như tu2 gốc (1 s trước 3 s đầu, 15 s sau; bàn đổi không xoá)
            self.hut_lien += 1
            r.dong.append(f"{now:.2f} day_hut " + dumps_an(thong)); r.log.append(f"KHÔNG đẩy được thùng {k} hướng {TEN_HUONG[dd]} (giữ {gi:.2f} s, tiến {d['tien_max']:.2f} ô) -> thử hướng khác ({now:.1f}s)")
        self.theo = {"k": k, "b": b, "t": now, "nk": len(self.dia.nhat_ky)}
        self.dang = None
        di = getattr(nao, "di_o", None)
        if di is not None: di.toc.doan = None   # đoạn đẩy chậm không được lẫn vào đo tốc
        r.huong = None; r.duong = []; r.ghi = {"pha": "het", "duoc": duoc, "ly": ly}
        return r

    def _huy(self, now, ly):
        d = self.dang; self.dang = None; self.dem["huy"] += 1
        r = Day()
        r.dong.append(f"{now:.2f} day_huy " + dumps_an({"ly": ly, "thung": list(d["k"]), "pha": d["pha"], "giu_s": None if d["t0"] is None else round(now - d["t0"], 2)}))
        r.log.append(f"bỏ đẩy thùng {d['k']}: {ly} ({now:.1f}s)")
        self.cho_dong += r.dong; self.cho_log += r.log
        return None

    def _theo_doi(self, now):
        """3 s sau lần đẩy: ghi lúc DiaHinh thấy ô thùng cũ thành sàn / ô sau thành thùng (đo tốc độ thùng dịch từ ảnh)"""
        t = self.theo
        if not t: return
        nk = self.dia.nhat_ky; moi = nk[t["nk"]:]; t["nk"] = len(nk)
        for tt, o, loai, ly in moi:
            if o in (t["k"], t["b"]) and ly != "day": self.cho_dong.append(f"{now:.2f} day_thay " + dumps_an({"o": list(o), "loai": loai, "ly": ly, "sau_ket_s": round(now - t["t"], 2)}))
        if now - t["t"] > 3.0: self.theo = None
