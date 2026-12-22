"""ban_hoc.py (16/12/2026): BÀN map-agnostic, KHÔNG gán cứng bố cục. Học ô sàn / khối / cứng ngay trong trận từ ảnh + vị trí mình.

Ý (số đo: GHI_CHU "Nhận diện bàn + thân: số đo 16/12"):
- SÀN học theo VẾT ĐI: ô mình vừa đi qua (đã rời, không bị người che) chắc chắn là sàn -> lấy MÔ TẢ ô đó (ảnh 40x40 thu 8x8x3) làm MẪU SÀN. Ô khác giống một mẫu
  sàn (sai số nhỏ) VÀ đáy ô phẳng (không dải tối chân khối) = sàn; còn lại = khối. Sàn có nhiều biến thể (ô chẵn / lẻ, chấm): thêm mẫu mỗi khi đi qua ô mới.
- KHỐI = KHÔNG phải sàn. Màu hộp vàng / thùng nâu / bánh kem khác nhau mỗi map nên KHÔNG dùng ngưỡng màu; tương phản đáy (dải tối chân khối) là dấu độc lập màu.
- CỨNG hay THÙNG theo ĐỘNG, chỉ bằng BÓNG CỦA MÌNH (biết ô đặt + tầm + giờ): tia đi từ ô bóng theo 4 hướng qua ô sàn tới khối ĐẦU TIÊN; khối đó nằm trong tầm mà sau nổ
  HOC_CUNG_S giây vẫn là khối = 1 lần CỨNG, HOC_CUNG_LAN lần thì TRU (tia dừng, không vỡ); khối vỡ thành sàn = thùng, cả LOẠI khối (hình nửa dưới ô giống nhau) cũng là thùng.
  (Thử dùng ô nước máy nhìn thấy sát khối: SAI nhiều, 31 / 73 khối bị coi cứng, vì không biết tầm bóng máy nên tia hết tầm sát khối cũng giống tia bị khối chặn.)
  Chưa biết cứng hay thùng thì coi là THÙNG (hậu quả: đặt vài bóng vô ích, không nguy hiểm).
- Chưa biết (đầu trận, chưa có mẫu sàn) = CHUA_RO = chặn.
API giống nao/dia_hinh.DiaHinh (hop, thung, la_khoi, la_san, chan, cho_hoc_chan, hoan_day, day_xong, cap_nhat, nhat_ky) + tru() để nao.py dùng thay thế.
Công tắc env BAN_HOC (chung/hang_so.py); đo + cách chạy: kiem_tra/nd_ban.py. Thuần numpy / cv2, không chụp, không bấm."""
import os, json
import cv2, numpy as np
from chung.hang_so import COT, HANG, HUONG, DU_LIEU, THUNG_VO

SAN, KHOI, TRU, TAU, CHUA_RO = 0, 1, 2, 3, 4   # như nao/dia_hinh.py


def _f(ten, mac): return float(os.environ.get(ten, str(mac)))


HOC_MAU_SAI = _f("HOC_MAU_SAI", 20.0)      # sai số trung bình tuyệt đối (thang 0–255, mô tả 8x8x3) tối đa so với 1 mẫu sàn để là SÀN
HOC_TUONG_PHAN = _f("HOC_TUONG_PHAN", 30.0)   # tương phản đáy tối đa của SÀN (khối: dải tối ở đáy)
HOC_MAU_DEDUP = _f("HOC_MAU_DEDUP", 6.0)   # mẫu mới gần mẫu cũ hơn mức này thì không thêm
HOC_MAU_MAX = int(_f("HOC_MAU_MAX", 40))
THU_MUC_BAN = os.environ.get("BAN_HOC_DIR") or os.path.join(DU_LIEU, "ban_hoc")   # <khoá map>.json: mẫu sàn + ô cứng đã học (qua các trận cùng map)
BAN_HOC_HAT = os.environ.get("BAN_HOC_HAT", "1") != "0"   # 17/12 (GHI_CHU "Xứ Kẹo 6: không đặt bóng đầu trận"): BAN_HOC_DIR khác mặc định chưa có <map>.json thì nạp BẢN HẠT du_lieu/ban_hoc/<map>.json (trận đầu của lô không mù). 0 = như tu19
THU_MUC_HAT = os.path.join(DU_LIEU, "ban_hoc")
LUU_NUOC = os.environ.get("LUU_NUOC", "0") != "0"   # 17/12: ô "cứng" học từ tia nước MÁY (cung_nuoc) KHÔNG ghi vào file nhớ: máy Cực khó đặt nhiều bóng tầm dài, tia hết tầm sát khối nào cũng giống bị khối chặn -> tu19 xk6 file nhớ 24 ô "cứng" sai (cả thùng bánh quy) làm trận sau đặt ít bóng. 1 = như tu19
HOC_KHUNG_SAN, HOC_KHUNG_KHOI = int(_f("HOC_KHUNG_SAN", 2)), int(_f("HOC_KHUNG_KHOI", 3))
HOC_LOP_SAI = _f("HOC_LOP_SAI", 15.0)      # sai số nửa dưới ô để 2 ô khối cùng LOẠI (nâu / vàng / kem...): 1 ô loại đó vỡ thì cả loại là thùng
HOC_CUNG_LAN = int(_f("HOC_CUNG_LAN", 2))  # số lần tia bóng MÌNH dừng ở khối mà khối không vỡ thì CỨNG
HOC_CUNG_TAM = int(_f("HOC_CUNG_TAM", 2))   # ô xa nhất tính bằng chứng "tia dừng ở khối" (chắc chắn nằm trong tầm bóng của mình)
HOC_NUOC_DAI = int(_f("HOC_NUOC_DAI", 4))   # tia nước máy / bóng khác: dãy nước thẳng >= chừng này ô kết thúc SÁT khối = khối chặn tia (tầm bóng khác không biết nên cần dãy dài)
HOC_NUOC_LAN = int(_f("HOC_NUOC_LAN", 3))   # số lần (cách nhau >= 1,5 s) tia dài dừng sát khối mà khối không vỡ thì CỨNG
HOC_CUNG_S = _f("HOC_CUNG_S", 1.0)         # s: bóng nổ rồi chờ chừng này mà ô vẫn là khối mới tính 1 lần (thùng vỡ chậm ~0,5 s)
HOC_XA_SAN = _f("HOC_XA_SAN", 30.0)    # ô dưới phải xa mọi mẫu sàn hơn mức này mới tính là "khối cao đè lên ô trên"
HOC_QUA_SAI = _f("HOC_QUA_SAI", 9.0)      # sai số tối đa của ô nằm TRÊN khối cao (đầu khối đè xuống ô: tương phản đáy lớn dù là sàn)
HOC_ON_DINH = _f("HOC_ON_DINH", 6.0)       # ô đổi mô tả > mức này giữa 2 khung liền (máy / người / nước chạy ngang) = đang bị che: không lấy làm bằng chứng
HOC_ROI_S = _f("HOC_ROI_S", 0.35)          # s: ô mình đã rời tối thiểu chừng này mới lấy mẫu (khỏi dính bóng chân / bóng đổ)


def mo_ta_o(a):
    """(13,15,192) mô tả từng ô: thu 40x40 ảnh ô về 8x8x3 (float32). Chỉ ảnh bàn (a[70:590, 20:620])."""
    v = a[70:590, 20:620]
    s = cv2.resize(v, (COT * 8, HANG * 8), interpolation=cv2.INTER_AREA).astype(np.float32)   # INTER_AREA cả bàn = từng ô (40 chia hết cho 8)
    return s.reshape(HANG, 8, COT, 8, 3).transpose(0, 2, 1, 3, 4).reshape(HANG, COT, 192)


def tuong_phan_day(a):
    """(13,15) tương phản đáy ô: sáng TB thân ô (hàng ảnh 8–27) trừ sáng TB dải đáy (31–37), lõi ngang x 4..35. Khối có dải tối / viền dưới -> lớn; sàn phẳng ~0."""
    g = a[70:590, 20:620].astype(np.float32).mean(-1).reshape(HANG, 40, COT, 40)[:, :, :, 4:36].mean(axis=3)   # (13,40,15)
    return g[:, 8:28, :].mean(axis=1) - g[:, 31:38, :].mean(axis=1)


def che_nguoi(nguoi):
    """(13,15) bool: ô bị người / mũ / máy đè (đáy ô không đọc được): như DiaHinh O_CHE_NGUOI"""
    che = np.zeros((HANG, COT), bool)
    for q in nguoi:
        if q is None: continue
        for r in range(max(0, int(q[1]) - 2), min(HANG, int(q[1]) + 3)):
            for c in range(max(0, int(q[0]) - 2), min(COT, int(q[0]) + 3)):
                if abs(c + 0.5 - q[0]) < 1.3 and -1.6 < (r + 0.5) - q[1] < 1.3: che[r, c] = True
    return che


class BanHoc:
    """trạng thái từng ô như DiaHinh: SAN / KHOI (thùng, chưa biết cứng) / TRU (cứng, tia dừng) / CHUA_RO (chặn tới khi biết). cap_nhat mỗi khung (~4 ms)."""

    def __init__(self, khoa=None, dir_luu=None):
        """khoa: tên map (tc15 / xk3 / ...) để NHỚ mẫu sàn + ô cứng qua các trận (None = không nhớ). Cùng map thì bàn y hệt mỗi trận: đầu trận đã biết sàn, khỏi chờ vết đi."""
        self.khoa, self.dir_luu = khoa, dir_luu or THU_MUC_BAN
        self.tru_truoc = set(); self.mau_dau = 0; self.da_luu = (0, 0); self.t_luu = -99.0
        self.cung_dem = {}; self.tru_nuoc = set()   # tru_nuoc: ô TRU học từ tia nước máy (không ghi file nhớ khi LUU_NUOC=0)
        self.t = np.full((HANG, COT), CHUA_RO, np.int8)
        self.mau = []                     # mẫu sàn: [vec192, số lần thấy]
        self.dem_san = np.zeros((HANG, COT), np.int16); self.dem_khoi = np.zeros((HANG, COT), np.int16)
        self.nhat_ky = []                 # (giây, ô, "san"|"khoi"|"cung"|"chua_ro", lý do)
        self.di_qua = {}                  # ô -> lần cuối mình ở ô (lệch tâm <= 0,5)
        self.da_lay = set()               # ô đã lấy mẫu từ lần đi qua hiện tại
        self.lop = []                     # loại khối: [vec nửa dưới ô (96), đã thấy 1 ô vỡ?]
        self.o_lop = {}                   # ô -> loại khối
        self.bom = []                     # bóng của mình chờ xét tia: [ô, giờ đặt, tầm, ảnh chụp trạng thái]
        self.nuoc_ev = {}                 # ô khối -> [lần tia dài dừng sát cuối, số lần]
        self.cung_dem = {}                # ô khối -> số lần tia từ bóng mình dừng ở đó mà ô không vỡ
        self.day_cap = {}; self.x_moi = set(); self.v_moi = set()   # tương thích DayThung (không dùng)
        self.D_truoc = None; self.t_truoc = -9.0
        if khoa: self.nap()

    # ---------- đọc (giống DiaHinh) ----------
    def hop(self): return {(c, r) for r in range(HANG) for c in range(COT) if self.t[r, c] in (KHOI, CHUA_RO, TAU)}
    def tru(self): return {(c, r) for r in range(HANG) for c in range(COT) if self.t[r, c] == TRU}
    def thung(self): return {(c, r) for r in range(HANG) for c in range(COT) if self.t[r, c] == KHOI}
    def la_khoi(self, o): return 0 <= o[0] < COT and 0 <= o[1] < HANG and self.t[o[1], o[0]] == KHOI
    def la_thung_bo_cuc(self, o): return False            # không biết thùng X: DayThung không dùng
    def day_xong(self, now, k, b): pass
    def hoan_day(self, now, o): return False
    def chan(self, o): return 0 <= o[0] < COT and 0 <= o[1] < HANG and self.t[o[1], o[0]] in (KHOI, CHUA_RO, TAU, TRU)
    def la_san(self, o): return 0 <= o[0] < COT and 0 <= o[1] < HANG and self.t[o[1], o[0]] == SAN
    def so_mau(self): return len(self.mau)

    def cho_hoc_chan(self, o, nhot=False, co_vat=False):
        if nhot: return False
        if self.la_san(o) and not co_vat: return False
        return True

    # ---------- nhớ qua các trận ----------
    def duong_dan(self): return os.path.join(self.dir_luu, f"{self.khoa}.json")

    def nap(self):
        """đọc mẫu sàn + ô cứng của các trận trước (cùng map). Mẫu chỉ là CÁCH SÀN TRÔNG, ô cứng chỉ là ưu tiên (ô trông như sàn thì vẫn là sàn)."""
        try: j = json.load(open(self.duong_dan()))
        except Exception:
            j = None
            if BAN_HOC_HAT and os.path.abspath(self.dir_luu) != os.path.abspath(THU_MUC_HAT):   # lô dùng BAN_HOC_DIR riêng, map này chưa có file: lấy bản hạt (không ghi đè, luu() ghi vào dir_luu)
                try: j = json.load(open(os.path.join(THU_MUC_HAT, f"{self.khoa}.json")))
                except Exception: j = None
            if j is None: return
        self.mau = [[np.array(v, np.float32), int(n)] for v, n in j.get("mau", []) if len(v) == 192][:HOC_MAU_MAX]
        self.tru_truoc = {(int(c), int(r)) for c, r in j.get("tru", [])}
        self.cung_dem = {(int(k.split(",")[0]), int(k.split(",")[1])): int(n) for k, n in j.get("cung_dem", {}).items()}
        self.mau_dau = len(self.mau); self.da_luu = (len(self.mau), len(self.tru_truoc), sum(self.cung_dem.values()))

    def luu(self, now=None, cach=5.0):
        """ghi nếu có mẫu / ô cứng mới (tối đa mỗi `cach` s); nguyên tử (os.replace)"""
        if not self.khoa: return
        if now is not None and now - self.t_luu < cach: return
        tru = (self.tru() if LUU_NUOC else self.tru() - self.tru_nuoc) | self.tru_truoc
        if (len(self.mau), len(tru), sum(self.cung_dem.values())) == self.da_luu: return
        try:
            os.makedirs(self.dir_luu, exist_ok=True)
            tmp = self.duong_dan() + ".tmp"
            json.dump({"mau": [[[round(float(x), 1) for x in m[0]], m[1]] for m in sorted(self.mau, key=lambda m: -m[1])[:HOC_MAU_MAX]],
                       "tru": sorted(tru), "cung_dem": {f"{c},{r}": n for (c, r), n in self.cung_dem.items()}}, open(tmp, "w"))
            os.replace(tmp, self.duong_dan()); self.da_luu = (len(self.mau), len(tru), sum(self.cung_dem.values()))
        except Exception: pass
        if now is not None: self.t_luu = now

    # ---------- học ----------
    def _doi(self, now, o, tt, ly):
        c, r = o
        cu = self.t[r, c]
        if cu == tt: return
        if tt == TRU and ly == "cung_nuoc": self.tru_nuoc.add((c, r))
        elif tt != TRU: self.tru_nuoc.discard((c, r))
        self.t[r, c] = tt; self.dem_san[r, c] = self.dem_khoi[r, c] = 0
        if tt == SAN:
            self.tru_truoc.discard((c, r))   # ô cứng đã nhớ mà hoá ra sàn: bố cục map đã đổi
            if cu in (KHOI, TRU) and ly == "thay_san" and (c, r) in self.o_lop: self.lop[self.o_lop[(c, r)]][1] = True   # 1 ô loại này vỡ = cả loại là thùng
            self.o_lop.pop((c, r), None)
        self.nhat_ky.append((round(now, 2), (c, r), {SAN: "san", KHOI: "khoi", TRU: "cung"}.get(tt, "chua_ro"), ly))

    def _lop_cua(self, o, v):
        """gán / tìm loại khối của ô o theo mô tả nửa dưới v (96)"""
        if o in self.o_lop: return self.o_lop[o]
        for i, l in enumerate(self.lop):
            if np.abs(l[0] - v).mean() <= HOC_LOP_SAI: self.o_lop[o] = i; return i
        self.lop.append([v.copy(), False]); self.o_lop[o] = len(self.lop) - 1
        return len(self.lop) - 1

    def la_thung_loai(self, o):
        """ô khối thuộc loại đã thấy vỡ (chắc chắn thùng)"""
        i = self.o_lop.get(o)
        return i is not None and self.lop[i][1]

    def _them_mau(self, v):
        if self.mau:
            d = np.abs(np.stack([m[0] for m in self.mau]) - v).mean(axis=1)
            j = int(d.argmin())
            if d[j] < HOC_MAU_DEDUP: self.mau[j][1] += 1; return False
        if len(self.mau) >= HOC_MAU_MAX: return False
        self.mau.append([v.copy(), 1]); return True

    def khoang_cach_san(self, D):
        """(13,15) x 3: sai số nhỏ nhất của mô tả (cả ô / 10 hàng ảnh trên / nửa dưới; mỗi nửa chọn mẫu sàn riêng gần nhất) tới mẫu sàn (inf nếu chưa có mẫu)"""
        if not self.mau: return (np.full((HANG, COT), np.inf, np.float32),) * 3
        M = np.stack([m[0] for m in self.mau])
        d = np.abs(D.reshape(-1, 1, 192) - M[None])
        return (d.mean(axis=2).min(axis=1).reshape(HANG, COT), d[:, :, :48].mean(axis=2).min(axis=1).reshape(HANG, COT),
                d[:, :, 96:].mean(axis=2).min(axis=1).reshape(HANG, COT))

    def cap_nhat(self, a, now, nguoi=(), radar_hien=False, chac_san=(), p=None, nuoc=(), dac=None):
        """a: ảnh 800x632. nguoi: [(cột, hàng) số thực] mình / bạn / máy (đè đáy ô). chac_san: ô chắc là sàn (có bóng / nước). p: vị trí mình (số thực | None).
        nuoc: ô nước khung này (không dùng để học cứng; chỉ coi ô nước là bị che). dac: đặc trưng tính sẵn (chỉ bộ đo). radar_hien: Radar vẽ làn (sàn có sọc: không đổi ô). Trả tập ô chặn đi (hop())."""
        D, TP = dac if dac is not None else (mo_ta_o(a), tuong_phan_day(a))   # dac: (mo_ta_o, tuong_phan_day) đã tính sẵn (bộ đo quét tham số)
        che = che_nguoi(nguoi)
        if self.D_truoc is not None and 0 < now - self.t_truoc <= 0.6:   # ô đổi hình giữa 2 khung = có vật chạy ngang: coi là bị che
            che |= np.abs(D - self.D_truoc).mean(axis=2) > HOC_ON_DINH
        self.D_truoc, self.t_truoc = D, now
        for c, r in nuoc:
            if 0 <= c < COT and 0 <= r < HANG: che[r, c] = True
        if p is not None:   # vết đi
            o = (int(p[0]), int(p[1]))
            if 0 <= o[0] < COT and 0 <= o[1] < HANG and abs(p[0] - (o[0] + 0.5)) <= 0.5 and abs(p[1] - (o[1] + 0.5)) <= 0.5:
                self.di_qua[o] = now; self.da_lay.discard(o)
                self._doi(now, o, SAN, "di_qua")
        for o, t0 in self.di_qua.items():
            if o in self.da_lay: continue
            c, r = o
            xa = p is None or max(abs(p[0] - (c + 0.5)), abs(p[1] - (r + 0.5))) >= 1.2
            if xa and now - t0 >= HOC_ROI_S and not che[r, c]:
                self._them_mau(D[r, c]); self.da_lay.add(o)
        if self.mau:
            d_ca, d_tren, d_duoi = self.khoang_cach_san(D)
            nhin_san = (d_ca <= HOC_MAU_SAI) & (TP <= HOC_TUONG_PHAN)
            # ô ngay TRÊN đầu khối cao (trụ kem: dâu nhô lên ô trên làm tương phản đáy lớn): giống mẫu sàn sát (<= HOC_QUA_SAI) mà ô kề dưới KHÔNG phải sàn -> sàn
            duoi_khong_san = np.zeros((HANG, COT), bool); duoi_khong_san[:-1] = ~nhin_san[1:] & (d_ca[1:] > HOC_XA_SAN)   # ô dưới là khối XA sàn (không phải khối giống sàn)
            nhin_san = nhin_san | ((d_ca <= HOC_QUA_SAI) & duoi_khong_san)
            nhin_ro = True
        else: nhin_san = np.zeros((HANG, COT), bool); nhin_ro = False
        chac = np.zeros((HANG, COT), bool)
        for c, r in chac_san:
            if 0 <= c < COT and 0 <= r < HANG: chac[r, c] = True
        for r in range(HANG):
            for c in range(COT):
                s = self.t[r, c]
                if che[r, c] or (radar_hien and not (THUNG_VO and s != SAN)): self.dem_san[r, c] = self.dem_khoi[r, c] = 0; continue
                if chac[r, c] and s != SAN:
                    self.dem_san[r, c] += 1
                    if self.dem_san[r, c] >= 2: self._doi(now, (c, r), SAN, "chac_san")
                    continue
                if not nhin_ro: continue
                moi_qua = (c, r) in self.di_qua and now - self.di_qua[(c, r)] <= 1.5   # vừa đi qua: sàn chắc, đợi (bóng chân / bóng đổ)
                if nhin_san[r, c]:
                    self.dem_khoi[r, c] = 0
                    if s != SAN:
                        self.dem_san[r, c] += 1
                        if self.dem_san[r, c] >= HOC_KHUNG_SAN: self._doi(now, (c, r), SAN, "thay_san")
                    else: self.dem_san[r, c] = 0
                elif radar_hien: self.dem_san[r, c] = self.dem_khoi[r, c] = 0   # THUNG_VO: Radar hiện (sàn có sọc / làn giả) chỉ cho học chiều -> SÀN, không học khối / loại
                else:
                    self.dem_san[r, c] = 0
                    if s != SAN: self._lop_cua((c, r), D[r, c][96:])
                    if s in (CHUA_RO, SAN) and not moi_qua:
                        self.dem_khoi[r, c] += 1
                        if self.dem_khoi[r, c] >= HOC_KHUNG_KHOI: self._doi(now, (c, r), TRU if (c, r) in self.tru_truoc else KHOI, "thay_khoi")
                    else: self.dem_khoi[r, c] = 0
        self._hoc_cung(now, nuoc)
        if HOC_NUOC_LAN > 0: self._hoc_nuoc(now, nuoc)
        self.luu(now)
        return self.hop()

    def ghi_bom_minh(self, o, now, tam):
        """nao báo: vừa đặt bóng của MÌNH ở ô o, tầm tam (ô). Chụp trạng thái ô lúc đặt để lát nữa xét khối đầu tiên trên mỗi tia."""
        self.bom.append([o, now, int(tam), self.t.copy()])

    def _hoc_nuoc(self, now, nuoc):
        """bằng chứng từ tia nước BẤT KỲ (máy, bóng khác): dãy nước thẳng dài >= HOC_NUOC_DAI ô kết thúc ngay sát khối b -> 1 lần tia dài dừng ở b (cách lần trước >= 1,5 s).
        Khối vỡ thì thành sàn (_doi) và loại thùng; đủ HOC_NUOC_LAN lần mà vẫn khối = CỨNG."""
        ns = set(nuoc)
        if len(ns) < HOC_NUOC_DAI: return
        for (c, r) in ns:
            for dc, dr in HUONG:
                b = (c + dc, r + dr)
                if not (0 <= b[0] < COT and 0 <= b[1] < HANG) or self.t[b[1], b[0]] not in (KHOI, TRU) or b in ns: continue
                if all((c - dc * k, r - dr * k) in ns for k in range(HOC_NUOC_DAI)):   # (c, r) là ô nước cuối dãy (ô kề b), lùi HOC_NUOC_DAI ô nước liền
                    e = self.nuoc_ev.get(b)
                    if e is None: self.nuoc_ev[b] = [now, 1]
                    elif now - e[0] >= 1.5: e[0] = now; e[1] += 1      # đợt mới
                    else: e[0] = now                                    # cùng đợt: dời mốc thấy cuối
        for b, e in list(self.nuoc_ev.items()):
            if self.t[b[1], b[0]] == SAN: del self.nuoc_ev[b]; continue
            if e[1] >= HOC_NUOC_LAN and now - e[0] >= HOC_CUNG_S and self.t[b[1], b[0]] == KHOI and not self.la_thung_loai(b): self._doi(now, b, TRU, "cung_nuoc")

    def _hoc_cung(self, now, nuoc=()):
        """bóng của mình đã nổ (3,2 s) + HOC_CUNG_S s: mỗi hướng, khối ĐẦU TIÊN trong tầm mà vẫn là khối = 1 lần cứng; thành sàn = loại thùng (_doi lo)."""
        con = []
        for b in self.bom:
            o, t0, tam, snap = b
            if now - t0 < 3.2 + HOC_CUNG_S: con.append(b); continue
            if now - t0 > 12.0: continue                          # quá cũ (mất khung dài): bỏ
            for dc, dr in HUONG:
                for d in range(1, min(tam, HOC_CUNG_TAM) + 1):   # chỉ tin tầm tối thiểu (2): tầm thật có thể thấp hơn tầm nao tưởng (nước nhặt chưa chắc)
                    c, r = o[0] + dc * d, o[1] + dr * d
                    if not (0 <= c < COT and 0 <= r < HANG): break
                    if snap[r, c] == SAN: continue
                    if snap[r, c] in (KHOI, TRU):                    # khối biết chắc lúc đặt: nếu giờ còn khối (không phải sàn) thì tia đã dừng ở đây
                        if self.t[r, c] in (KHOI, TRU) and not self.la_thung_loai((c, r)):
                            self.cung_dem[(c, r)] = self.cung_dem.get((c, r), 0) + 1
                            if self.cung_dem[(c, r)] >= HOC_CUNG_LAN and self.t[r, c] == KHOI: self._doi(now, (c, r), TRU, "cung")
                    break                                           # CHUA_RO / khối: tia dừng (hoặc không rõ): không xét ô sau
        self.bom = con
        for o in list(self.tru_truoc) + [(c, r) for r in range(HANG) for c in range(COT) if self.t[r, c] == TRU]:   # loại đã thấy vỡ ở ô khác: không thể là cứng
            if self.la_thung_loai(o):
                self.tru_truoc.discard(o); self.cung_dem.pop(o, None)
                if self.t[o[1], o[0]] == TRU: self._doi(now, o, KHOI, "loai_thung")
