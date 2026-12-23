"""LÁI THEO RAY (gói 1, sửa gói 1b 23/12/2026): tuyến (ray.Tuyen) + vị trí + phím đang giữ -> phím nhịp này. Không đọc game, không bấm, không biết việc gì đang làm. CHƯA nối vào não.

    l = LaiRay(); h = l.nhip(tuyen, x, y, giu, now, v)      # 0 phải 1 trái 2 xuống 3 lên | None = nhả hết (chỉ khi mọi phím đều đưa thân vào tia; đếm ở n_nha)

  - Mỗi lúc một trục. Trên đoạn thẳng giữ nguyên một phím.
  - RẼ có bù trễ: phím mới ăn sau ~1 khung nên bấm ở nhịp mà quãng còn lại gần mức bù nhất (vào đường ngang 4,5 ms ~ 1,5 px, vào đường dọc 8 ms ~ 2,7 px ở tốc 10; số đo: thiết kế di_theo_ray.md B2 / B6).
  - SỬA LỆCH = nhích một nhịp phím vuông góc rồi đợi thấy vị trí mới. Hai loại: để SỐNG (t.song, Mang.sua_song: lệch về phía sẽ cháy) thì sửa ngay, bao nhiêu lần cũng được; để BÁM VẠCH thì chỉ khi lệch > SAI px, còn chạy thẳng >= DAI_NHICH px, một lần mỗi ô.
  - ĐỢI ở một điểm (chờ tia tắt): KHÔNG nhả phím. Biết phải đợi là quay lui dọc đường NGAY, lui đúng nửa quãng dư rồi chạy tới, đến nơi vừa lúc hết đợi; mỗi lượt >= ray.NHICH_IT px (TheoRay đã duyệt quãng lui trống và an toàn: t.doi, t.lui)."""
from ray import NHICH_IT, TRE_GIUA, DOI_KE, TROI_LAC, NO, _N, _G

BU_NGANG, BU_DOC = 0.0045, 0.008                            # s bù khi rẽ vào đường ngang / đường dọc
GIUA = 0.0045                                             # s: xem chỗ dùng
SAI, DAI_NHICH = 2.4, 36.0                                 # px: lệch khỏi toạ độ đường quá mức này, mà còn chạy thẳng ít nhất chừng này nữa, thì nhích về đường
LECH_TUYEN = 7.0                                           # px: lệch khỏi đoạn đang chạy quá mức này thì báo tính lại tuyến
LAC = 0.06                                                # s: không có quãng nào nhích được thì lắc tại chỗ, đổi phím mỗi chừng này (sát tia cả hai phía thì nửa chừng này)
VEC = ((1, 0), (-1, 0), (0, 1), (0, -1))


class LaiRay:
    """đếm: n_nhich = số lần nhích sửa để BÁM VẠCH; n_song = số lần nhích sửa để SỐNG; doi = giây đang đợi; s_lac = giây phải lắc tại chỗ (không lui được); n_nha = số nhịp nhả hết phím"""
    def __init__(self):
        self.t_re = -9.0; self.t_song = -9.0; self.n_song = 0; self.t_cu = None; self.nhip_tb = 0.0095; self.doan = None; self.nhich = 0; self.n_nhich = 0
        self.doi = 0.0; self.lui = None; self.goc = 0.0; self.lui_khoa = None; self.lac = None; self.lac_rong = False; self.t_lac = -9.0; self.s_lac = 0.0; self.n_nha = 0

    def nhip(self, t, x, y, giu, now, v):
        if self.t_cu is not None and 0.002 < now - self.t_cu < 0.03: self.nhip_tb += 0.1 * (now - self.t_cu - self.nhip_tb)
        self.t_cu = now
        if t is None: return self._het(giu)
        if t.song is not None and not t.moi and now - self.t_song > 0.022 and (t.nhich_duoc is None or t.nhich_duoc(t.song)):      # SỬA ĐỂ SỐNG: ngay, không giới hạn lần (cách nhau đủ để thấy lần trước ăn chưa)
            self.t_song = self.t_re = now; self.n_song += 1; self.doi += self.nhip_tb if t.doi else 0.0; return t.song
        if t.doi is not None:                                 # phải đợi ở đoạn đang chạy
            h = self._nhich_doi(t, x, y, now, v)
            if h is not False:
                self.doi += self.nhip_tb; t.moi = False
                if h is not None and h != giu: self.t_re = now
                return h
        else: self.lui = None
        h = self._chay(t, x, y, giu, now, v)
        return h if h is not None else self._lac_tai_cho(t, t.d[-1].h if t.d[-1].h is not None else giu if giu is not None else 0, now)

    def _het(self, giu):
        """không có tuyến nào cả (bị bịt kín): giữ nguyên phím"""
        if giu is None: self.n_nha += 1
        return giu

    def _chay(self, t, x, y, giu, now, v):
        """chạy theo tuyến, không có gì phải đợi ở đoạn này -> phím | None = đã ở ngay điểm cuối"""
        d = t.d; nua = v * self.nhip_tb / 2
        if t.moi:                                             # tuyến mới tinh: đoạn đầu phải được bấm ít nhất một nhịp (đoạn nhích chỉ dài vài px)
            t.moi = False
            while t.k < len(d) - 1 and self._con(d[t.k], x, y) <= 0.7: t.k += 1                 # điểm đang đứng ngay trên đó
            h = d[t.k].h
            if t.k == len(d) - 1 and self._con(d[t.k], x, y) <= 0.7: return None                 # đang ở ngay điểm cuối: bấm nữa là chạy lố / trượt làn
            if h is not None:
                if h != giu: self.t_re = now
                return h
        while t.k < len(d):
            p = d[t.k]; h = p.h; con = self._con(p, x, y) if h is not None else 0.0
            if t.k == len(d) - 1:
                return self._giu(t, p, h, x, y, now) if h is not None and con > nua else None      # hết tuyến (TheoRay nối tiếp trước khi tới đây)
            h2 = d[t.k + 1].h
            if h2 == h or h is None:
                if con > 0 and h is not None: return self._giu(t, p, h, x, y, now)
                t.k += 1; continue
            bu = (BU_DOC if h2 == h ^ 1 else BU_NGANG if h2 < 2 else BU_DOC) * v
            if h < 2 and h2 > 1:                                                          # vào đường dọc: hai đường hai bên kẻ cách nhau 6 px, nhắm lệch 1,5 px về phía kẻ thì hụt hay lố đều còn đúng đường
                k = 40.0 * round(p.x / 40.0); bu += GIUA * v if (k - p.x) * VEC[h][0] < 0 else -GIUA * v
            if con - bu > nua: return self._giu(t, p, h, x, y, now)
            t.k += 1; self.t_re = now
            q = d[t.k]; c2 = self._con(q, x, y)
            if q.doi and c2 <= 16.0 and q.roi > now + max(c2, 0.0) / v + DOI_KE: self.doi += self.nhip_tb; return self._lac_tai_cho(t, h2, now)      # đoạn kế chỉ vài px mà tới đó phải đợi: chưa bấm sang, kẻo trôi qua luôn chỗ đợi
        return d[-1].h if d else None

    @staticmethod
    def _con(p, x, y):
        h = p.h
        return 0.0 if h is None else (p.x - x) * VEC[h][0] + (p.y - y) * VEC[h][1]

    def _giu(self, t, p, h, x, y, now):
        """đang chạy thẳng: giữ phím. Vừa rẽ xong mà lệch khỏi TOẠ ĐỘ ĐƯỜNG quá SAI px, đoạn trước mặt còn dài: nhích một nhịp phím vuông góc (tối đa 1 lần mỗi ô đi qua). Lệch hẳn (bị đẩy, bị kéo) thì xin tính lại"""
        le = y - p.y if h < 2 else x - p.x
        if abs(le) > LECH_TUYEN and now - self.t_re > 0.06: t.lech = True
        ray_ = p.n >= _G or _N <= p.n < _G and h < 2 or NO <= p.n < _N and h > 1             # đoạn này nằm trên đường (không phải khúc cắt / đi thẳng giữa ô)
        if not ray_ or abs(le) > LECH_TUYEN: return h
        xa = 0.0
        for q in t.d[t.k:]:
            if q.h != h: break
            xa = self._con(q, x, y)
        if h > 1: k = 40.0 * round(x / 40.0); le = 0.0 if abs(abs(x - k) - 3.0) <= SAI else le      # đường dọc: lọt sang đường bên kia kẻ cũng là đúng đường
        dn = (h, p.y if h < 2 else round(p.x / 40.0), (x if h < 2 else y) // 40)
        if self.doan != dn: self.doan = dn; self.nhich = 0
        if abs(le) > SAI and xa >= DAI_NHICH and now - self.t_re > 0.036 and self.nhich < 1:
            g = (3 if le > 0 else 2) if h < 2 else (1 if le > 0 else 0)
            if t.nhich_duoc is None or t.nhich_duoc(g, 15.0, 6.0): self.nhich += 1; self.t_re = now; self.n_nhich += 1; return g
        return h

    def _nhich_doi(self, t, x, y, now, v):
        """đợi ở điểm t.doi: nhích dọc đường, đến nơi đúng lúc hết đợi -> phím | False = cứ chạy tiếp như không đợi"""
        p, mep, h = t.doi; con = (p.x - x) * VEC[h][0] + (p.y - y) * VEC[h][1]; tre = TRE_GIUA * v; di = (p.roi - now) * v; khoa = (p.x, p.y, h)      # di = px chạy được từ giờ tới lúc hết đợi
        moi = self.lui_khoa != khoa
        if moi: self.lui_khoa = khoa; self.lui = None
        if self.lui == h ^ 1:                                 # đang lui: đủ rồi (kể cả trễ của lần đảo phím sắp tới) thì quay lại
            if con + tre >= t.lui or con - self.goc >= NHICH_IT - tre and con + 2 * tre >= di: self.lui = h
            return self.lui
        du = di - con
        if self.lui == h and con > mep + tre and du < 2 * NHICH_IT: return h                       # đã lui một lượt, đang chạy tới, chỉ còn sớm vài px
        if con <= mep + tre and du <= 2 * DOI_KE * v and not moi and self.lui == h: return False
        if t.lui >= mep + NHICH_IT and (t.lui >= con + NHICH_IT or con <= mep + tre): self.lui = h ^ 1; self.goc = con; return self.lui
        if con > mep + tre: return h                          # chưa lui được ở đây: chạy tới gần đã
        return self._lac_tai_cho(t, h, now)

    def _lac_tai_cho(self, t, h, now):
        """không có quãng >= NHICH_IT px nào nhích được: lắc tại chỗ dọc trục h; phím nào cũng đưa vào tia thì mới nhả"""
        self.s_lac += self.nhip_tb
        if self.lac not in (h, h ^ 1): self.lac = h ^ 1; self.t_lac = now
        elif now - self.t_lac >= (LAC if self.lac_rong else LAC / 2): self.lac ^= 1; self.t_lac = now
        for px, le in ((TROI_LAC, 6.0), (TROI_LAC, 0.0), (15.0, 0.0)):      # phía nào trôi quá tay vẫn không vào tia thì đi phía đó; cả hai đều sát thì chịu mức thấp hơn
            for g in (self.lac, self.lac ^ 1):
                if t.nhich_duoc is None or t.nhich_duoc(g, px, le):
                    if g != self.lac: self.lac = g; self.t_lac = now
                    self.lac_rong = px >= TROI_LAC; return g
        self.n_nha += 1; return None
