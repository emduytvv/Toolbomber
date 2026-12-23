"""LÁI THEO RAY (gói 1, 23/12/2026): tuyến (ray.Tuyen) + vị trí + phím đang giữ -> phím nhịp này. Không đọc game, không bấm, không biết việc gì đang làm. CHƯA nối vào não.

    l = LaiRay(); h = l.nhip(tuyen, x, y, giu, now, v)      # 0 phải 1 trái 2 xuống 3 lên | None = nhả (chỉ khi phải đợi mà không nhích được)

  - Mỗi lúc một trục. Trên đoạn thẳng giữ nguyên một phím.
  - RẼ có bù trễ: phím mới ăn sau ~1 khung nên bấm ở nhịp mà quãng còn lại gần mức bù nhất (vào đường ngang 4,5 ms ~ 1,5 px, vào đường dọc 8 ms ~ 2,7 px ở tốc 10; số đo: thiết kế di_theo_ray.md B2 / B6).
  - SỬA LỆCH = nhích một nhịp phím vuông góc rồi đợi thấy vị trí mới. Tuyến tự có đoạn nhích ngắn khi cần (ray.py bat_dau); ở đây chỉ lo bấm đúng một nhịp. Lệch mà vô hại thì không sửa.
  - Phải ĐỢI ở một nút (chờ tia tắt): còn lâu thì nhích dọc đường (chạy lui rồi chạy lại, chỗ đó đã an toàn), còn ngắn thì đứng."""
BU_NGANG, BU_DOC = 0.0045, 0.008                            # s bù khi rẽ vào đường ngang / đường dọc
GIUA = 0.0045                                             # s: xem chỗ dùng
SAI, DAI_NHICH = 2.4, 36.0                                 # px: lệch khỏi toạ độ đường quá mức này, mà còn chạy thẳng ít nhất chừng này nữa, thì nhích về đường
LECH_TUYEN = 7.0                                           # px: lệch khỏi đoạn đang chạy quá mức này thì báo tính lại tuyến
VEC = ((1, 0), (-1, 0), (0, 1), (0, -1))


class LaiRay:
    def __init__(self): self.t_re = -9.0; self.t_cu = None; self.nhip_tb = 0.0095; self.doi = 0.0; self.lui = None; self.doan = None; self.nhich = 0; self.n_nhich = 0

    def nhip(self, t, x, y, giu, now, v):
        if self.t_cu is not None and 0.002 < now - self.t_cu < 0.03: self.nhip_tb += 0.1 * (now - self.t_cu - self.nhip_tb)
        self.t_cu = now
        if t is None: return None
        d = t.d; nua = v * self.nhip_tb / 2
        if t.moi:                                             # tuyến mới tinh: đoạn đầu phải được bấm ít nhất một nhịp (đoạn nhích chỉ dài vài px)
            t.moi = False; self.lui = None
            while t.k < len(d) - 1 and self._con(d[t.k], x, y) <= 0.7 and not now + 0.006 < d[t.k].roi < 1e17: t.k += 1      # điểm đang đứng ngay trên đó, không phải đợi
            h = d[t.k].h
            if h is not None and self._cho(t, now): return self._doi_(t, x, y, giu, now, v, h)
            if t.k == len(d) - 1 and self._con(d[t.k], x, y) <= 0.7: return None                       # đang ở ngay điểm cuối: bấm nữa là chạy lố / trượt làn
            if h is not None:
                if t.diem_doi(x, y, now, v)[0] is None:
                    if h != giu: self.t_re = now
                    return h
        while t.k < len(d):
            p = d[t.k]; h = p.h; con = self._con(p, x, y) if h is not None else 0.0
            if self._cho(t, now): return self._doi_(t, x, y, giu, now, v, h)
            if t.k == len(d) - 1:
                return self._giu(t, p, h, x, y, now) if h is not None and con > nua else None      # hết tuyến (TheoRay nối tiếp trước khi tới đây, trừ khi phải đứng)
            h2 = d[t.k + 1].h; q, xa = t.diem_doi(x, y, now, v)
            if q is not None:                                                             # phía trước có nút phải ĐỢI (chờ tia tắt): dừng TRƯỚC nút, không để trôi quá vào chỗ đang cháy
                if xa > nua + (16.0 if t.lui > 0 else 4.0) + 0.008 * v and self.lui is None:
                    t.k += con <= 0 and t.k < q; return self._giu(t, p, h, x, y, now)
                return self._doi_(t, x, y, giu, now, v, h, d[q])
            self.lui = None
            if h2 == h or h is None:
                if con > 0 and h is not None: return self._giu(t, p, h, x, y, now)
                t.k += 1; continue
            bu = (BU_DOC if h2 == h ^ 1 else BU_NGANG if h2 < 2 else BU_DOC) * v
            if h < 2 and h2 > 1:                                                          # vào đường dọc: hai đường hai bên kẻ cách nhau 6 px, nhắm lệch 1,5 px về phía kẻ thì hụt hay lố đều còn đúng đường
                k = 40.0 * round(p.x / 40.0); bu += GIUA * v if (k - p.x) * VEC[h][0] < 0 else -GIUA * v
            if con - bu > nua: return self._giu(t, p, h, x, y, now)
            t.k += 1; self.t_re = now
        return d[-1].h if d else None

    @staticmethod
    def _con(p, x, y):
        h = p.h
        return 0.0 if h is None else (p.x - x) * VEC[h][0] + (p.y - y) * VEC[h][1]

    def _giu(self, t, p, h, x, y, now):
        """đang chạy thẳng: giữ phím. Vừa rẽ xong mà lệch khỏi TOẠ ĐỘ ĐƯỜNG quá SAI px, đoạn trước mặt còn dài: nhích một nhịp phím vuông góc (tối đa 1 lần mỗi ô đi qua). Lệch hẳn (bị đẩy, bị kéo) thì xin tính lại"""
        le = y - p.y if h < 2 else x - p.x
        if abs(le) > LECH_TUYEN and now - self.t_re > 0.06: t.lech = True
        ray_ = p.n >= 739 or 559 <= p.n < 739 and h < 2 or 195 <= p.n < 559 and h > 1                              # đoạn này nằm trên đường (không phải khúc cắt / đi thẳng giữa ô)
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
            if t.nhich_duoc is None or t.nhich_duoc(g): self.nhich += 1; self.t_re = now; self.n_nhich += 1; return g
        return h

    @staticmethod
    def _cho(t, now): return t.k == 0 and t.cho is not None and t.cho > now + 0.004

    def _doi_(self, t, x, y, giu, now, v, h, p=None):
        """đợi khe tia mở ở điểm p: nhích dọc đường giữa p - 16 px và p - t.lui px (ray.py đã duyệt quãng đó an toàn suốt lúc đợi), không bao giờ quá p; không lui được thì nhả phím"""
        self.doi += self.nhip_tb
        if p is None or h is None or t.lui < 20.0: return None
        con = self._con(p, x, y); tre = 0.008 * v
        if self.lui is None: self.lui = h ^ 1
        if self.lui == h ^ 1 and con + tre >= t.lui: self.lui = h
        elif self.lui == h and con - tre <= 16.0: self.lui = h ^ 1
        return self.lui
