"""dia_hinh.py (đợt 1B, 15/12/2026): ĐỊA HÌNH Thuyền chiến 15 đọc TRƯỚC khi đi. Công tắc env SAN_TRUOC (mặc định "0" = nao.py chạy như nhin7).

Nền = bố cục gốc đo trong gia_lap/THIET_KE.md §3 (138 khối cố định, đối xứng trái-phải; 21 lượt đo, lệch <= 13 ô chỉ do người đứng).
Chỉ THEO DÕI thay đổi: khối vỡ (thấy sàn đúng màu >= 2 khung, hoặc có người / bóng đứng), thùng mới (đúng màu khối >= 3 khung).
- Ô chưa rõ (người đè, Radar, nước, hình tàu phủ) giữ nguyên trạng thái cũ; ô chưa rõ từ đầu coi là CHẶN tới khi thấy sàn.
- Tàu giữa bàn chỉ là hình vẽ đè lên khối vàng (cột 6–8 hàng 3–6): đầu trận cả vùng cột 5–9 hàng 3–6 là KHỐI (nhin7 xoá thành sàn
  -> húc (5,5), (5,6)). Thân tàu (6,6) (7,6) (8,6) chặn mãi. Cột buồm (7,4) (7,5) chỉ thành sàn khi có người đứng (hình tàu che màu).
- Không học "chặn" khi đang bị nhốt (bọt) hoặc ô đã chắc là sàn (cho_hoc_chan).

Móc vào nao.py (người ghép làm, xem báo cáo 1B):
    self.dia = DiaHinh() nếu not la_dh và SAN_TRUOC (trong __init__);
    _cap_nhat_hop (nhánh Thuyền chiến): ban.hop = self.dia.cap_nhat(a, now, nguoi, radar_hien, chac_san=...) - tuong_chan - than
    _hoc_vat_can: chỉ học chặn khi self.dia.cho_hoc_chan(o, nhot=self.da_nhot or now - self.t_bb_cao < 1.0, co_vat=<có bóng / người ở ô>)
Kiểm: nao/kiem_dia_hinh.py (bố cục, B48 (5,6), đếm ép)."""
import os
import numpy as np
from chung.hang_so import COT, HANG, DIA_THAN_VAO, DIA_VAO_LECH, DIA_VAO_N, DIA_VAO_S
from nhan_dien.nhin_ban import bang_chung_o, SAN_TRUOC   # noqa: SAN_TRUOC re-export cho nao.py

# bố cục §3 THIET_KE.md (V khối vàng, X thùng gỗ, . sàn, T trụ đá, B thân tàu, v khối dưới buồm / cột buồm, * điểm xuất phát = sàn)
BO_CUC = [
    "VXVV.*.V.*.VVXV",   # hàng 0
    "VTV.XXX.XXX.VTV",
    "VV.X.V.X.V.X.VV",
    "V.X.VVVVVVV.X.V",
    "V.XVVVVvVVVVX.V",
    "V*X.VVvvvVV.X*V",
    "V.XVVVBBBVVVX.V",
    "VV.X*VVVVV*X.VV",
    "VVV.XVVVVVX.VVV",
    "VVVV.X.V.X.VVVV",
    "VX.VV.XXX.VV.XV",
    "VT.VVV...VVV.TV",
    "V.*VVVVVVVVV*.V",   # hàng 12
]
SAN, KHOI, TRU, TAU, CHUA_RO = 0, 1, 2, 3, 4   # TAU = thân tàu (chặn mãi); CHUA_RO = chưa rõ, coi là chặn tới khi thấy sàn
# ô bố cục ít phiếu (THIET_KE §3: (1,4) (13,4) phiếu khối 0,2–0,3; (4,6) (10,6) 0,5–0,7) + 4 ô khối dưới buồm: chưa chắc
O_CHUA_RO = {(1, 4), (13, 4), (4, 6), (10, 6), (7, 4), (6, 5), (7, 5), (8, 5)}
O_BUOM = {(c, r) for c in (6, 7, 8) for r in (3, 4, 5)}   # hình tàu phủ: màu đáy ô không đọc được, sàn chỉ chắc khi sàn đúng màu / có người đứng
O_CHE_NGUOI = lambda c, r, q: abs(c + 0.5 - q[0]) < 1.3 and -1.6 < (r + 0.5) - q[1] < 1.3   # như nao._cap_nhat_hop: người đè đáy ô
KHUNG_SAN, KHUNG_KHOI = 2, 4     # số khung liền thấy sàn / khối mới đổi trạng thái
T_DAU = 3.0                      # giây đầu trận: chưa nhận chac_san
TRUNG_TAM = 0.28                 # đứng cách tâm ô <= chừng này (mỗi trục) thì ô đó là sàn


def _doc_bo_cuc():
    t = np.full((HANG, COT), SAN, np.int8)
    for r, hang in enumerate(BO_CUC):
        assert len(hang) == COT, (r, hang)
        for c, ch in enumerate(hang):
            t[r, c] = {"V": KHOI, "X": KHOI, "v": KHOI, "T": TRU, "B": TAU}.get(ch, SAN)
    for c, r in O_CHUA_RO:
        if t[r, c] == KHOI: t[r, c] = CHUA_RO
    return t


class DiaHinh:
    """trạng thái từng ô: SAN / KHOI / CHUA_RO (chặn) / TRU, TAU (chặn mãi). cap_nhat mỗi khung (rẻ: vài ms)."""

    def __init__(self):
        self.t = _doc_bo_cuc()
        self.dem_san = np.zeros((HANG, COT), np.int16); self.dem_chac = np.zeros((HANG, COT), np.int16); self.dem_khoi = np.zeros((HANG, COT), np.int16)
        self.nhat_ky = []   # (giây, ô, "san" | "khoi" | "dung" | "chac_san", lý do): để kiểm / log
        self.day_cap = {}   # DAY_THUNG: ô thùng cũ k -> ô sau b của lần đẩy ĐÃ tính xong (để hoan_day trả lại nếu hoá ra không đẩy được)
        self.vao = {}   # DIA_THAN_VAO: ô -> các giây tâm thân nằm trọn trong ô (vị trí thật) trong DIA_VAO_S giây qua
        self.x_moi = set(); self.v_moi = set()   # DAY_THUNG: ô thùng X do đẩy tới / ô bố cục X đã thành sàn (không còn là thùng X)

    # ---------- đọc ----------
    def hop(self):
        """ô chặn ĐI (khối + chưa rõ + thân tàu; KHÔNG gồm trụ đá: trụ là tuong_chan của Ban). Giống kiểu của nao.Ban.hop"""
        return {(c, r) for r in range(HANG) for c in range(COT) if self.t[r, c] in (KHOI, CHUA_RO, TAU)}

    def thung(self):
        """ô khối biết chắc phá được (để đếm 'khối kề' khi chọn ô đặt bóng; chưa rõ / thân tàu không tính, khỏi đặt bóng vô ích)"""
        return {(c, r) for r in range(HANG) for c in range(COT) if self.t[r, c] == KHOI}

    def la_khoi(self, o): return 0 <= o[0] < COT and 0 <= o[1] < HANG and self.t[o[1], o[0]] == KHOI   # khối chắc (không phải CHUA_RO / thân tàu)
    def la_thung_bo_cuc(self, o):
        """DAY_THUNG: ô là thùng gỗ X theo bố cục gốc (BO_CUC chữ X) hoặc thùng vừa được đẩy tới (x_moi). Khối vàng V thì False. Màu ô (nhin_ban.loai_khoi_mau) ưu tiên hơn khi đọc rõ"""
        return 0 <= o[0] < COT and 0 <= o[1] < HANG and (BO_CUC[o[1]][o[0]] == "X" or o in self.x_moi) and o not in self.v_moi

    def day_xong(self, now, k, b):
        """DAY_THUNG: thùng ở k vừa được đẩy sang b (thân đã vào ô k): k thành sàn, b thành thùng X (không chờ thấy màu: ô b bị người che)"""
        self._doi(now, k, SAN, "day"); self._doi(now, b, KHOI, "day")
        self.x_moi.add(b); self.x_moi.discard(k); self.v_moi.add(k); self.v_moi.discard(b); self.day_cap[k] = b

    def hoan_day(self, now, o):
        """16/12: ô o (k của 1 lần day_xong) bị húc mà không tiến (nao._bi_chan): lần "đẩy được" là báo nhầm -> trả o về KHỐI, ô sau (b) về sàn. True nếu có hoàn."""
        b = self.day_cap.pop(o, None)
        if b is None or o not in self.v_moi: return False
        self._doi(now, o, KHOI, "hoan_day"); self.x_moi.add(o); self.v_moi.discard(o)
        if b in self.x_moi and self.t[b[1], b[0]] == KHOI: self._doi(now, b, SAN, "hoan_day"); self.x_moi.discard(b)
        return True

    def chan(self, o): return 0 <= o[0] < COT and 0 <= o[1] < HANG and self.t[o[1], o[0]] in (KHOI, CHUA_RO, TAU, TRU)
    def la_san(self, o): return 0 <= o[0] < COT and 0 <= o[1] < HANG and self.t[o[1], o[0]] == SAN

    def cho_hoc_chan(self, o, nhot=False, co_vat=False):
        """nao._hoc_vat_can sắp học 'chặn' ô o (giữ hướng > 0,4 s mà tiến < 0,2 ô, 2 lần). Cho học khi: không phải đang bị nhốt (bọt giữ
        người đứng im, không phải tường), và (ô chưa phải sàn chắc, hoặc có bóng / người đứng ở ô: vật cản tạm thật)."""
        if nhot: return False
        if self.la_san(o) and not co_vat: return False
        return True

    # ---------- cập nhật ----------
    def _doi(self, now, o, tt, ly):
        c, r = o
        self.t[r, c] = tt; self.dem_san[r, c] = self.dem_khoi[r, c] = 0
        self.nhat_ky.append((round(now, 2), (c, r), "san" if tt == SAN else "khoi", ly))

    def cap_nhat(self, a, now, nguoi=(), radar_hien=False, chac_san=(), p=None):
        """a: ảnh 800x632. nguoi: [(cột, hàng)] số thực của mình / bạn / máy (đè đáy ô: giữ trạng thái cũ). radar_hien: Radar đang vẽ làn
        (sàn có sọc: không thêm khối mới). chac_san: ô chắc chắn là sàn nơi khác: ô có bóng (bóng chỉ đặt được trên sàn), ô có nước (tia nước tới ô khối là phá khối; ô hình tàu chỉ có hai bằng chứng này và đứng). p: vị trí mình.
        Trả tập ô chặn đi (hop())."""
        san, khoi_mau, toi = bang_chung_o(a)
        che = np.zeros((HANG, COT), bool)
        for r in range(HANG):
            for c in range(COT):
                if any(O_CHE_NGUOI(c, r, q) for q in nguoi): che[r, c] = True
        chac = np.zeros((HANG, COT), bool)
        if now >= T_DAU:   # 3 s đầu: ống kính "BẮT ĐẦU" xanh đè cột 7–8 hàng 4–5 (nhận nhầm nước)
            for c, r in chac_san:
                if 0 <= c < COT and 0 <= r < HANG: chac[r, c] = True
        self.dem_chac = np.where(chac, self.dem_chac + 1, 0)   # phải thấy >= KHUNG_SAN khung liền (nước / bóng nhận nhầm 1 khung)
        for r, c in zip(*np.nonzero(self.dem_chac >= KHUNG_SAN)):
            if self.t[r, c] in (KHOI, CHUA_RO): self._doi(now, (int(c), int(r)), SAN, "chac_san")
        if p is not None:   # đứng sát tâm ô = ô đó là sàn (nhìn hình tàu không đọc được màu: cột buồm (7,4) (7,5), thùng dưới buồm)
            c, r = int(p[0]), int(p[1])
            if 0 <= c < COT and 0 <= r < HANG and abs(p[0] - (c + 0.5)) <= TRUNG_TAM and abs(p[1] - (r + 0.5)) <= TRUNG_TAM and self.t[r, c] in (KHOI, CHUA_RO):
                self._doi(now, (c, r), SAN, "dung")
            if DIA_THAN_VAO and 0 <= c < COT and 0 <= r < HANG and self.t[r, c] in (KHOI, CHUA_RO) and (c, r) not in O_BUOM and (BO_CUC[r][c] == "X" or (c, r) in self.x_moi) \
               and abs(p[0] - (c + 0.5)) <= DIA_VAO_LECH and abs(p[1] - (r + 0.5)) <= DIA_VAO_LECH:
                # 17/12 (191700 (12,2)): thùng đã bị đẩy đi mà day_huy chưa kịp day_xong -> ô vẫn "khối" 40 s, người đứng cạnh che ô nên ảnh không sửa. Thân KHÔNG thể có tâm trong ô khối thật:
                # tâm nằm trong ô (cách tâm <= DIA_VAO_LECH) >= DIA_VAO_N khung trong DIA_VAO_S s thì ô là sàn. CHỈ ô thùng X (bố cục X / thùng vừa đẩy tới): khối vàng V không bị đẩy đi, 15/25 lần học thử trên 83 lượt là ô V (nhiều ô sát tường cột 0 / 14 = vị trí mũi tên lệch)
                ds = [t for t in self.vao.get((c, r), []) if now - t <= DIA_VAO_S] + [now]
                self.vao[(c, r)] = ds
                if len(ds) >= DIA_VAO_N:
                    self.vao.pop((c, r), None); self._doi(now, (c, r), SAN, "than_vao")
                    if BO_CUC[r][c] == "X": self.v_moi.add((c, r)); self.x_moi.discard((c, r))
        for r in range(HANG):
            for c in range(COT):
                s = self.t[r, c]
                if s in (TRU, TAU) or che[r, c]:
                    self.dem_san[r, c] = self.dem_khoi[r, c] = 0; continue
                if s in (KHOI, CHUA_RO):
                    self.dem_khoi[r, c] = 0
                    # ô hình tàu phủ: màu đáy ô KHÔNG tin được ((8,5) đọc "sàn" từ 2,25 s tới tận 85 s lúc người đầu tiên đứng được): chỉ chac_san / đứng
                    self.dem_san[r, c] = self.dem_san[r, c] + 1 if (san[r, c] and (c, r) not in O_BUOM) else 0
                    if self.dem_san[r, c] >= KHUNG_SAN: self._doi(now, (c, r), SAN, "thay_san")
                else:   # SAN
                    self.dem_san[r, c] = 0
                    # thùng mới: chỉ màu đúng khối (không phải dải tối chung chung: bóng đổ, hiệu ứng), không khi Radar vẽ, không ô hình tàu
                    moi = khoi_mau[r, c] and not radar_hien and (c, r) not in O_BUOM
                    self.dem_khoi[r, c] = self.dem_khoi[r, c] + 1 if moi else 0
                    if self.dem_khoi[r, c] >= KHUNG_KHOI: self._doi(now, (c, r), KHOI, "thay_khoi")
        return self.hop()
