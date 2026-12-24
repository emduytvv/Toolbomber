"""LÁI THEO RAY (gói 1, sửa gói 1b, 1c 23/12/2026): tuyến (ray.Tuyen) + vị trí + phím đang giữ -> phím nhịp này. Không đọc game, không bấm, không biết việc gì đang làm. CHƯA nối vào não.

    l = LaiRay(); h = l.nhip(tuyen, x, y, giu, now, v)      # 0 phải 1 trái 2 xuống 3 lên | None = nhả hết, đứng yên (đợi ngắn / không có quãng nhích đủ dài)

SỐ CHÍNH là % quãng đường SÁT VẠCH (người dùng 23/12 ~16:00); số lần đổi hướng không quan trọng.
  - Mỗi lúc một trục.
  - RẼ: phím mới ăn sau 0-4 khung (P_TRE, đo được). Bấm ở nhịp mà xác suất thân rơi vào dải sát vạch là cao nhất, so với đợi thêm một nhịp (_re_luc_nay).
  - SỬA LỆCH, hai loại: để SỐNG (t.song, Mang.sua_song: lệch về phía sẽ cháy) thì sửa ngay; để BÁM VẠCH: ra khỏi dải sát vạch là nhích về, bấm đủ số nhịp ứng với px lệch, bao nhiêu lần cũng được, cách nhau đủ để thấy lần trước đã ăn (CHO_THAY).
  - ĐỢI ở một điểm (chờ tia tắt) (người dùng 23/12 ~23:15: "tôi không muốn đứng yên nữa", "move lại giữa đường nâng cao"): đợi bao lâu cũng quay lui NGAY dọc vạch, lui đúng nửa quãng dư (dài nhất có thể) rồi chạy tới, đến nơi vừa lúc hết đợi;
    không có quãng lùi định sẵn thì đi tuần dọc vạch theo thước an toàn từng nhịp (_tuan); mọi chiều đều không an toàn mới đứng. Chỗ đứng mà sắp cháy thì bấm phím đi ra phía yên."""
from ray import NGUONG, NHICH_IT, TRE_GIUA, DOI_KE, TROI_LAC, NO, _N, _G

BU_QUAY = 0.008                                           # s bù khi quay đầu ở giao điểm
KHUNG = 1 / 120.0                                         # s: một khung game
# ĐO TRONG GAME (23/12, 46.900 mẫu, 5.439 lần đổi phím; do_dac/thu_nua_o/di_ray/do_khung_game.py). Khung game đều 8,33 ms:
P_TRE = ((0, .48), (1, .465), (2, .02), (3, .025), (4, .01))      # bấm NGAY khi tính xong nhịp (giữa 4,1 ms sau lúc đọc): (số khung thân còn đi theo phím cũ, xác suất)
P_HEN = ((0, .92), (1, .06), (3, .02))                    # bấm HẸN GIỜ ngay sau mốc khung n (HEN_SAU): (trễ thêm mấy khung so với n, xác suất)
P_DOC = ((1, .65), (2, .28), (3, .07))                    # lần đọc sau cách mấy khung
HEN_SAU = 0.0005                                          # s
DAI_NGANG, DAI_DOC = 2.3, 2.5                             # px: còn trong chừng này quanh vạch là sát đường (cùng dải với thước do_ray_nhap)
SUA_IT = 12.0                                             # px: đoạn thẳng còn ít hơn chừng này thì thôi nhích về vạch (sắp rẽ rồi, lần rẽ tới tự đặt lại)
CHO_THAY = 0.036                                          # s: sau khi rẽ / nhích thì chờ THẤY thân đổi hướng rồi mới nhích tiếp (_nhin); quá chừng này mà không thấy thì coi như cú bấm không ăn
TON_NHICH = 0.07                                          # s: một lần nhích làm tuyến chậm 2-4 khung, cộng trễ phím và biên của `kiem` lúc đang giữ phím nhích; tuyến không còn dư ngần ấy thì thôi nhích để bám vạch
LECH_TUYEN = 11.0                                         # px: lệch khỏi đoạn đang chạy quá mức này thì báo tính lại tuyến
TUAN_DICH = 34.0                                          # px: đi tuần quanh đích không xa điểm cuối quá chừng này (TheoRay: QUANH + 18 = 38)
BAC_QUEN = 0.06                                           # s: quá chừng này không bị thước vệt bác nữa thì mới quên lần bác trước
GIU_LUI = True                                            # điểm đợi đổi thì chạy nốt chiều đang chạy rồi mới đảo (xem _nhich_doi). 5 hạt x 3 trận: lắc 4,25 -> 3,65 %, đứng 0,47 -> 0,29 %. Làm y vậy cho đi tuần (_tuan) thì đứng tăng 0,47 -> 0,50 %, bật cả hai 0,69 %: không dùng
DOI_SUA = True                                            # 83: đang đi tuần lúc đợi mà lệch vạch thì cũng nhích về
KET_QUA_LAN = True                                        # đợi mà vạch đang đứng CỤT HAI ĐẦU (tường / tia), ô bên còn trống: băng qua giữa ô sang ô bên rồi đi qua lại ở đó. Người dùng duyệt 24/12 ~06:20 ("Băng qua giữa ô"), CHỈ riêng ca này được vào giữa ô
VACH_CUT = 26.0                                           # px: cả hai phía dọc vạch cộng lại đi được ít hơn chừng này là cụt hai đầu (đi qua lại trong đó là lắc tại chỗ); 0 = chỉ khi không nhúc nhích được
SANG_O = 34.0                                             # px: từ vạch này qua giữa ô tới vạch bên kia
TUAN_XA = 12.0                                            # px: đi tuần thì trước mặt phải còn an toàn từng này mới đi tiếp chiều đó (một nhịp chậm nhất 8 px + trôi giữa 3 px)
VEC = ((1, 0), (-1, 0), (0, 1), (0, -1))


def lech_vach(h, x, y):
    """đang chạy theo trục của h: (px lệch khỏi vạch gần nhất, dải được coi là sát vạch). Đường dọc: hai vạch hai bên kẻ cách nhau 6 px, đứng đúng giữa hai vạch (trên kẻ) cũng coi là lệch"""
    if h < 2: return y - (40.0 * round((y - 28.5) / 40.0) + 28.5), DAI_NGANG
    k = 40.0 * round(x / 40.0); return x - k - (3.0 if x >= k else -3.0), DAI_DOC


class LaiRay:
    """co_hen = nơi gọi có HẸN GIỜ bấm phím được không. Có thì mỗi nhịp đọc thêm `hen` = [(phím, giây kể từ lúc đọc)]: tới giờ đó mà chưa có nhịp mới thì tự gửi phím ấy. Nhịp mới tới: phím hẹn nào đến hạn trong 6 ms nữa thì coi như đã bấm (vẫn gửi, truyền vào `giu`),
    còn lại bỏ hết, lấy `hen` mới. Lý do: đọc cách nhau 1-3 khung, bấm ngay thì thân rẽ lệch 0-1 khung không đoán được; hẹn giờ thì trúng đúng khung 92 %.
    đếm: n_nhich = số lần nhích sửa để BÁM VẠCH; n_song = số lần nhích sửa để SỐNG; doi = giây đang đợi; s_ne = giây phải né khỏi chỗ đứng đợi vì nó sắp cháy; n_nha = số nhịp nhả hết phím"""
    def __init__(self, co_hen=False): self.co_hen = co_hen; self.xoa()

    def xoa(self):
        """về như mới: gọi lúc bắt đầu trận / hồi sinh; đồng hồ lùi hay nhảy quá 1 s thì `nhip` tự gọi"""
        self.hen = []; self.co_y = False                                     # True = nhịp vừa rồi trả None vì CỐ Ý đứng yên (đợi tia), không phải mất phím: nơi gọi đừng coi là "mất phím, bỏ khúc đã chốt"
        self._dau = None; self.thay = False; self.n_thay = 0; self.giu = None; self.hen_ve = None; self.t_re = -9.0; self.t_song = -9.0; self.n_song = 0; self.t_cu = None; self.nhip_tb = 0.0095; self.n_nhich = 0; self.sua = None; self.an = True; self.cho_ngang = False; self.cu = None; self.truoc = (0.0, 0.0)      # sua = (phím vuông góc, giờ bắt đầu, đã thấy thân dạt chưa); an = lần đổi phím trước đã thấy ăn
        self.doi = 0.0; self.lui = None; self.da_lui = False; self.goc = 0.0; self.lui_khoa = None; self.s_ne = 0.0; self.n_nha = 0; self.n_sat = 0; self.tuan = self.lan = None; self.cho = None; self.ly_dung = None      # cho = nhịp này đi qua lại / tuần trên vạch vì: "doi_tia" (bắt buộc phải chờ tia, tuyến không còn lối khác) | "o_dich" (tới nơi mà chưa có đích mới) | None = đang đi đường của mình; tuan = chiều đang đi tuần; ly_dung = vì sao nhịp này phải đứng: ket | trong_o | thuoc_bac | None = không đứng

    def nhip(self, t, x, y, giu, now, v):
        """-> phím | None. co_y = True: None là CỐ Ý đứng yên; co_y = False mà None: không có tuyến, cũng không có phím nào đang giữ. Gọi lại cùng nhịp (sau TheoRay.nhip(tru=...)) thì tính lại từ đầu nhịp.
        thay = True: phím tuyến muốn bấm bị thước vệt thật (Mang.vet_chong, cùng thước với cửa của não) bác nên đã đổi phím khác"""
        if self.t_cu is not None and not -1e-6 <= now - self.t_cu <= 1.0: self.xoa()
        # t.k thì TheoRay.nhip tự trả về đầu nhịp TRƯỚC khi tính t.doi; trả ở đây là lệch với t.doi vừa tính
        if now == self.t_cu and self._dau is not None: self.__dict__.update(self._dau[0]); t is self._dau[1] and [setattr(t, a, b) for a, b in self._dau[2].items()]
        else: self._dau = None; self._dau = {k: z for k, z in self.__dict__.items() if k != "_dau"}, t, dict(moi=t.moi, lech=t.lech) if t is not None else {}
        h = self._nhip(t, x, y, giu, now, v); self.thay = False
        if t is not None:
            bac = t.vet is not None and t.vet(h) >= NGUONG
            if not bac:
                if t.bac_tu is not None and (now - t.bac_tu[2] > BAC_QUEN or h is not None and h != t.bac_tu[0] and h // 2 != t.bac_tu[0] // 2): t.bac_tu = None      # được cho một nhịp chưa phải là hết bị bác: hai thước cãi nhau thì phím cứ được cho / bị bác luân phiên, thân lắc tại chỗ
            elif h is not None and h not in t.tru: t.bac_tu = (h, now, now) if t.bac_tu is None or t.bac_tu[0] != h else (h, t.bac_tu[1], now)      # TheoRay đọc: bị bác lâu thì xin tuyến khác
            if bac or h in t.tru:
                cu = h; h = self._doi_phim(t, h, giu)
                if bac and cu not in t.tru and h != cu and t.con_song is not None and not t.bi and not t.cuu and t.vet_sat(cu) < NGUONG and t.con_song(h) is False and t.con_song(cu) is True: h = cu; t.sat_phim = (cu,); self.thay = False; self.n_thay -= 1; self.n_sat += 1      # phím thay thế chỉ yên được một nhịp rồi hết lối, còn phím định bấm (kể cả đứng yên) vẫn qua thước ở biên sát giờ VÀ sau đó còn tuyến sống: giữ phím định bấm (cảnh 313, 56 ms thùng vỡ)
                if h is None: self.ly_dung = "thuoc_bac"
        self.co_y = h is None and t is not None; return h

    def _doi_phim(self, t, h, giu):
        """phím h bị bác: phím khác qua được thước vệt thật, ưu tiên phím chính của tuyến, phím đang giữ, đứng yên. Không phím nào qua thì phím ít hại nhất trong các phím không bị nơi gọi bác"""
        chinh = t.d[min(t.k, len(t.d) - 1)].h; ds = [g for g in dict.fromkeys((h if chinh is None else chinh, h, giu, *(() if chinh is None else (chinh ^ 1,)), None, 0, 1, 2, 3)) if g not in t.tru]
        if not ds: return h
        if t.di_that is not None: ds.sort(key=lambda g: g is not None and t.di_that(g, 8.0) < 2.0)      # phím đâm vào vật cản / lõi bom = đứng: xếp sau cùng
        V = []
        for g in ds:
            V.append(t.vet(g) if t.vet is not None else 0.0)
            if V[-1] < NGUONG: break
        else: g = h if h in ds and V[ds.index(h)] <= min(V) + 1.0 else ds[V.index(min(V))]
        if g != h: self.thay = True; self.n_thay += 1; self.hen = []; self.sua = None
        return g

    def _nhip(self, t, x, y, giu, now, v):
        self.hen = []; self.giu = giu; self.ly_dung = self.cho = None
        if t is not None and t.da_re: t.da_re = False; self._bam(now); self.sua = None      # phím rẽ hẹn giờ từ nhịp trước đã gửi (TheoRay đã chuyển sang đoạn kế)
        if self.t_cu is not None and 0.002 < now - self.t_cu < 0.03: self.nhip_tb += 0.1 * (now - self.t_cu - self.nhip_tb)
        self.t_cu = now
        self._nhin(t.d[min(t.k, len(t.d) - 1)].h if t is not None else None, x, y, now)
        if t is None: self.n_nha += giu is None; return giu      # không có tuyến nào cả (bị bịt kín): giữ nguyên phím
        if t.song is not None and not t.moi and now - self.t_song > 0.022 and (t.nhich_duoc is None or t.nhich_duoc(t.song)):      # SỬA ĐỂ SỐNG: ngay, không giới hạn lần (cách nhau đủ để thấy lần trước ăn chưa)
            self.t_song = now; self._bam(now, True); self.sua = None; self.n_song += 1; self._ve_song(t, giu, now); self.doi += self.nhip_tb if t.doi else 0.0; return t.song
        if t.doi is not None:                                 # phải đợi ở đoạn đang chạy
            h = self._nhich_doi(t, x, y, giu, now, v)
            if h is not False:
                self.doi += self.nhip_tb; t.moi = False; self.cho = self.cho if self.cho == "ket_lan" else "o_dich" if t.o_dich else "doi_tia" if t.phai_doi(now) > DOI_KE else None
                if h is not None and (giu is None or h // 2 != giu // 2) and self.sua is None and self.an: self._bam(now)
                return h
        else: self.lui = None
        h = self._chay(t, x, y, giu, now, v)
        return h if h is not None else self._tuan(t, t.d[-1].h if t.d[-1].h is not None else giu if giu is not None else 0, x, y, giu, v)

    def _ve_song(self, t, giu, now):
        """vừa bấm nhích để sống: có hẹn giờ thì định luôn lúc trả phím (2 khung sau lúc đọc = dạt 1-2 khung), khỏi đợi nhịp đọc sau có khi cách 3 khung"""
        if self.co_hen and giu is not None and giu // 2 != t.song // 2: self.hen_ve = now + 2 * KHUNG + HEN_SAU; self.sua = (t.song, now, False); self.hen = [(giu, 2 * KHUNG + HEN_SAU)]

    def _chay(self, t, x, y, giu, now, v):
        """chạy theo tuyến, không có gì phải đợi ở đoạn này -> phím | None = đã ở ngay điểm cuối"""
        d = t.d; nua = v * self.nhip_tb / 2
        if t.moi:                                             # tuyến mới tinh: đoạn đầu phải được bấm ít nhất một nhịp (đoạn nhích chỉ dài vài px)
            t.moi = False; self.sua = None
            while t.k < len(d) - 1 and self._con(d[t.k], x, y) <= 0.7: t.k += 1                 # điểm đang đứng ngay trên đó
            h = d[t.k].h
            if t.k == len(d) - 1 and self._con(d[t.k], x, y) <= 0.7: return None                 # đang ở ngay điểm cuối: bấm nữa là chạy lố / trượt làn
            if h is not None:
                if h != giu: self._bam(now)
                return h
        while t.k < len(d):
            p = d[t.k]; h = p.h; con = self._con(p, x, y) if h is not None else 0.0
            if t.k == len(d) - 1:
                return self._giu(t, p, h, x, y, now, v) if h is not None and con > nua else None      # hết tuyến (TheoRay nối tiếp trước khi tới đây)
            h2 = d[t.k + 1].h
            if h2 == h or h is None:
                if con > 0 and h is not None: return self._giu(t, p, h, x, y, now, v)
                t.k += 1; continue
            n = (0 if con - BU_QUAY * v <= nua else -1) if h2 == h ^ 1 else self._re_luc_nay(p, h, h2, con, x, y, v, t)
            if n > 0: self.hen = [(h2, n * KHUNG + HEN_SAU)]; t.hen = t.k; self.sua = None; return h
            if n: return self._giu(t, p, h, x, y, now, v)
            t.k += 1; self._bam(now); self.sua = None
            q = d[t.k]; c2 = self._con(q, x, y)
            if q.doi and c2 <= 16.0 and q.roi > now + max(c2, 0.0) / v + DOI_KE: self.doi += self.nhip_tb; return self._tuan(t, h2, x, y, giu, v, q, (q.roi - now) * v)      # đoạn kế chỉ vài px mà tới đó phải đợi: chưa bấm sang, kẻo trôi qua luôn chỗ đợi
        return d[-1].h if d else None

    def _re_luc_nay(self, p, h, h2, con, x, y, v, t):
        """-> 0 bấm rẽ NHỊP NÀY | n > 0: hẹn bấm sau n khung | -1 đợi nhịp sau. con = px còn tới vạch"""
        if con > (5.5 if self.co_hen else 4.5) * v * KHUNG: return -1
        if con <= 0: return 0
        doc = h2 > 1 and abs(abs(p.x - 40.0 * round(p.x / 40.0)) - 3.0) < 0.1      # vào đường dọc: rơi vào vạch nào trong hai vạch bên kẻ cũng được. Vào giữa ô (khúc cắt) / đường dưới: đúng một vạch
        return self._doi_luc_nay((lambda q: self._lech(t, 2, p.x + VEC[h][0] * q, y, 1)) if doc else (lambda q: (q, DAI_NGANG)), -con, v)

    def _doi_luc_nay(self, lech, dau, v):
        """đổi phím lúc nào: trong lúc phím mới chưa ăn thân còn đi theo phím cũ -> so xác suất thân dừng trong dải sát vạch. lech(q) = (px lệch, dải) khi thân ở toạ độ q dọc hướng đang đi; dau = toạ độ hiện tại. -> 0 bấm ngay | n > 0 hẹn sau n khung | -1 đợi nhịp sau"""
        f = v * KHUNG
        def diem(q, P=P_TRE):
            z = 0.0
            for k, pr in P: le, dai = lech(q + k * f); z += pr * ((abs(le) <= dai) - 0.02 * abs(le))
            return z
        ngay = diem(dau)
        if self.co_hen:
            tot, n = max((diem(dau + n * f, P_HEN), -n) for n in range(1, 7)); return 0 if ngay >= tot else -n
        def cho(q, sau): return sum(pr * max(diem(q + g * f), cho(q + g * f, sau - 1) if sau else -9.0) for g, pr in P_DOC)
        return 0 if ngay >= cho(dau, 1) else -1

    @staticmethod
    def _lech(t, h, x, y, sau=0):
        """như lech_vach, nhưng tuyến có hẹn thì đoạn dọc cuối chỉ nhận đúng vạch t.ben. sau = 1: hỏi cho đoạn kế"""
        return (x - t.ben[1], t.ben[2] or DAI_DOC) if h > 1 and t.ben is not None and t.k + sau >= t.ben[0] else lech_vach(h, x, y)

    @staticmethod
    def _con(p, x, y):
        h = p.h
        return 0.0 if h is None else (p.x - x) * VEC[h][0] + (p.y - y) * VEC[h][1]

    def _giu(self, t, p, h, x, y, now, v):
        """đang chạy thẳng: giữ phím, lệch khỏi dải sát vạch thì nhích về (_bam_vach). Lệch hẳn (bị đẩy, bị kéo) thì xin tính lại"""
        ray_ = p.n >= _G or _N <= p.n < _G and h < 2 or NO <= p.n < _N and h > 1             # đoạn này nằm trên đường (không phải khúc cắt / đi thẳng giữa ô)
        le = y - p.y if h < 2 else x - p.x
        if h > 1 and ray_ and abs(le) <= 12.0: le = self._lech(t, h, x, y)[0]                       # đang ở vạch bên kia kẻ cũng là đúng đường
        if abs(le) > LECH_TUYEN and now - self.t_re > 0.06: t.lech = True
        if not ray_ or t.lech: self.sua = None; return h
        xa = 0.0
        for q in t.d[t.k:]:
            if q.h != h: break
            xa = self._con(q, x, y)
        g = self._bam_vach(t, h, x, y, now, v, xa); return h if g is None else g

    def _bam_vach(self, t, h, x, y, now, v, xa):
        """phím vuông góc phải bấm nhịp này để về vạch | None"""
        le, dai = self._lech(t, h, x, y)
        if self.sua is not None:                              # đang nhích: giữ tới khi THẤY thân dạt rồi mới tính lúc trả phím (trả sớm hơn thì hai lần đổi phím triệt tiêu nhau, không nhích được px nào)
            g, t0, thay = self.sua; dat = abs(y - self.truoc[1]) if h < 2 else abs(x - self.truoc[0]); thay = thay or dat > 0.5
            if self.hen_ve is not None:                       # nhích HẸN GIỜ: đã định sẵn giờ trả phím từ lúc bấm (nhích đúng số khung)
                if self.giu != g: self.sua = self.hen_ve = None; self._bam(now, True); return None      # đã trả phím
                if self.hen_ve - now > 0.001: self.hen = [(h, self.hen_ve - now)]; return g
                self.sua = self.hen_ve = None; self._bam(now, True); return None
            het = g // 2 == h // 2 or now - t0 > CHO_THAY or t.di_that is not None and t.di_that(g, 4.0) < 0.5 or t.nhich_duoc is not None and not t.nhich_duoc(g, 9.0)
            if not het and not (thay and self._doi_luc_nay(lambda qua: self._lech(t, h, x + VEC[g][0] * qua, y + VEC[g][1] * qua), 0.0, v) == 0): self.sua = (g, t0, thay); return g
            self.sua = None; self._bam(now, not thay); return None
        if not dai < abs(le) <= LECH_TUYEN or xa < SUA_IT or not self.an: return None
        g = (3 if le > 0 else 2) if h < 2 else (1 if le > 0 else 0)
        if t.di_that is not None and t.di_that(g, abs(le)) < min(abs(le), 4.0) - 0.5: return None      # vạch nằm trong lõi quả đang miễn / sau vật cản: nhích là đứng đè phím
        if t.nhich_duoc is not None and not t.nhich_duoc(g, 15.0, 6.0) or t.con_gio is not None and not t.con_gio(TON_NHICH): return None      # chạy thoát sát giờ: nhích mất 2-4 khung là không kịp
        self.n_nhich += 1
        if self.co_hen:                                       # bấm sau 1 khung, trả sau đúng số khung cần dạt: hai lần bấm đều trúng khung
            f = v * KHUNG; q = lambda n: self._lech(t, h, x + VEC[g][0] * n * f, y + VEC[g][1] * n * f); n = min((1, 2, 3, 4), key=lambda n: abs(q(n)[0])); a = KHUNG + HEN_SAU
            self.hen = [(g, a), (h, a + n * KHUNG)]; self.sua = (g, now, False); self.hen_ve = now + a + n * KHUNG; return h
        self.sua = (g, now, False); return g

    def _bam(self, now, nhich=False): self.t_re = now; self.an = False; self.cho_ngang = nhich      # vừa đổi phím: chờ thấy nó ăn

    def _nhin(self, h, x, y, now):
        """phím bấm lần trước đã ăn chưa, NHÌN VỊ TRÍ mà biết: sau khi rẽ thì phải thấy thân đi dọc trục h; sau khi nhích thì phải thấy thân dạt ngang rồi lại đi dọc trục h. Quá CHO_THAY giây thì thôi chờ (cú nhích không ăn)"""
        px, py = self.truoc = self.cu or (x, y); self.cu = (x, y)
        if self.an or h is None: return
        doc, ngang = (abs(x - px), abs(y - py)) if h < 2 else (abs(y - py), abs(x - px))
        if ngang > 0.5: self.cho_ngang = False
        elif doc > 0.5 and not self.cho_ngang or now - self.t_re >= CHO_THAY: self.an = True

    def _nhich_doi(self, t, x, y, giu, now, v):
        """đợi ở điểm t.doi -> phím | None = đứng yên | False = cứ chạy tiếp như không đợi"""
        if t.len_vach is not None and (self.lan is None or t.truc): self.lui = None; self.sua = None; return t.len_vach if t.len_vach >= 0 else None      # đợi ở giữa ô mà có vạch yên sát bên: lên vạch
        p, mep, h = t.doi; con = (p.x - x) * VEC[h][0] + (p.y - y) * VEC[h][1]; tre = TRE_GIUA * v; di = (p.roi - now) * v; khoa = (p.x, p.y, h)      # di = px chạy được từ giờ tới lúc hết đợi
        if self.lui_khoa != khoa: self.lui_khoa = khoa; self.da_lui = not GIU_LUI; self.lui = giu if GIU_LUI and giu is not None and giu // 2 == h // 2 else None      # GIU_LUI: điểm đợi đổi (đổi đích, tìm lại): đang chạy chiều nào thì chạy nốt chiều đó rồi mới đảo, đừng đảo ngay (đích đổi liên tục là lắc tại chỗ)
        if KET_QUA_LAN and VACH_CUT and not t.o_dich and di > DOI_KE * v + con and (self.lan is not None and not t.truc or di >= 2.5 * SANG_O and self._cut(t, p)):
            g = self._sang_o(t, x, y) if t.truc else None
            if g is not None and all(f(g) for f in ((lambda k: t.di_that(k, SANG_O) >= SANG_O - 2.0), (lambda k: t.ve_kip(k, SANG_O, p)), (lambda k: t.nhich_duoc(k, TUAN_XA)), (lambda k: t.vet(k) < NGUONG))): self.lan = g; self.lui = None; self.cho = "ket_lan"; return g
            if not t.truc: self.lui = self.sua = None; return self._tuan(t, h, x, y, giu, v, p, di)      # đang băng dở: đi cho hết
        du = di - con; duong = giu is not None and giu // 2 == h // 2; toi = con <= mep + (tre if mep or t.tai_cho else tre / 2) + (v * self.nhip_tb / 2 if duong else 0.0)      # toi = đã tới chỗ phải đảo phím
        sua = SUA_IT if du >= TON_NHICH * v else 0.0          # lượt đợi còn dư đủ một lần nhích: quãng nhích đợi ngắn mấy cũng được sửa lệch (nhích ngang không ăn vào quãng dọc)
        if self.lui == h ^ 1:                                 # đang lui: đủ rồi (kể cả trễ của lần đảo phím sắp tới) thì quay lại
            if con + tre >= t.lui or con + 2 * tre >= di: self.lui = h
            return self._sua_luc_doi(t, self.lui, x, y, now, v, max(t.lui - con, sua))
        it = min(NHICH_IT, du / 2, t.it)                            # quãng lùi ngắn nhất còn đáng lùi; bình thường lùi hết quãng dư (đợi ngắn) hoặc hết quãng an toàn t.lui (đợi lâu)
        if du > (2 * min(NHICH_IT, t.it) if self.lui == h and self.da_lui else DOI_KE * v) and t.lui >= mep + it and (toi or self.lui != h and t.lui >= con + max(it, t.it if t.it < 1e9 else 0.0)):      # phải đợi là lùi ngay, không đứng (người dùng 23/12 ~23:15)
            self.lui = h ^ 1; self.da_lui = True; self.goc = con; self.sua = None; return self.lui
        if not toi: return self._sua_luc_doi(t, h, x, y, now, v, max(con - mep, sua))      # còn xa: chạy tới gần đã
        if du <= DOI_KE * v: return False
        if not DOI_SUA: self.sua = None
        return self._tuan(t, h, x, y, giu, v, p, di)

    def _cut(self, t, p):
        """vạch đang đứng có CỤT HAI ĐẦU không: dọc mọi vạch đi qua đây, hai phía cộng lại đi được (không vật cản, chưa cháy trước khi kịp về điểm đợi p) dưới VACH_CUT px"""
        if not t.truc or t.khung is not None or t.di_that is None or t.ve_kip is None: return False
        xa = lambda g: next((q for q in (VACH_CUT, 17.0, 8.0) if g not in t.tru and t.di_that(g, q) >= q - 1.5 and t.ve_kip(g, q, p)), 0.0)
        return all(xa(2 * a) + xa(2 * a + 1) < VACH_CUT for a in t.truc)

    @staticmethod
    def _sang_o(t, x, y):
        """phím băng từ vạch đang đứng qua GIỮA ô mình sang vạch bên kia (phía tâm ô) | None = không ở ngang giữa ô / đang ở giao điểm"""
        if len(t.truc) != 1: return None
        a = 1 - t.truc[0]; e = x - int(x // 40) * 40 - 20, y - int(y // 40) * 40 - 20; g = 2 * a + (e[a] > 0)
        return g if abs(e[1 - a]) <= 6.5 and g not in t.tru else None

    def _sua_luc_doi(self, t, h, x, y, now, v, xa):
        """đang nhích đợi dọc đường mà lệch vạch thì cũng sửa (chỉ khi đang ở gần một đường, không phải lối giữa ô: tâm ô cách vạch dọc 17 px, cách vạch dưới 8,5 px). Có hẹn (t.ben) mà thân ở vạch BÊN KIA kẻ thì cũng kéo về vạch của ô hẹn"""
        g = self._bam_vach(t, h, x, y, now, v, xa) if abs(self._lech(t, h, x, y)[0]) <= (LECH_TUYEN if h > 1 else 7.0) else None; return h if g is None else g

    def _tuan(self, t, h, x, y, giu, v, p=None, di=0.0):
        """phải đợi mà không có quãng lùi định sẵn, hoặc đã tới nơi mà chưa có việc mới: ĐI TUẦN dọc vạch, chiều đang chạy chạy hết quãng an toàn rồi mới đảo; không rời vạch, không vào giữa ô. p, di: phải quay về kịp điểm p, còn di px chạy được.
        Mọi chiều trên vạch đều không an toàn thì: KET_QUA_LAN bật -> đi qua lại theo lối giữa hàng / cột vuông góc với vạch (cho = "ket_lan"); tắt -> đứng (ly_dung = "ket"). Ở ô sắp thả mà nhích là ra khỏi ô thì ly_dung = "trong_o" """
        if t.truc and (self.tuan is None or self.tuan // 2 not in t.truc): self.tuan = giu if giu is not None and giu // 2 in t.truc else h if h // 2 in t.truc else 2 * t.truc[0]
        g0 = self.tuan; ngoai = False; lan = self.lan is not None and not t.truc                  # lan = đang giữa chừng một lượt qua lối giữa: chạy cho hết lượt, đừng quay lại vạch vừa rời
        ds = (g0, g0 ^ 1, *(k for a in t.truc if a != g0 // 2 for k in (2 * a, 2 * a + 1))) if t.truc else () if lan else sorted(t.ve, key=lambda g: t.khung is None and g != giu)      # đang đi về vạch nào thì đi tiếp vạch đó; không ở trên vạch nào: về vạch đã
        if t.dam_loi is not None: ds = sorted(ds, key=lambda g: t.dam_loi(g, TUAN_XA))            # chạy về phía lõi bom chỉ còn vài px là cụt: để sau cùng
        for g in ds:
            z = self._duoc_tuan(t, g, x, y, v, p, di); ngoai = ngoai or z is None
            if z:
                self.lan = None
                if t.truc:
                    self.tuan = g
                    if DOI_SUA and t.khung is None and (p is None or di > 2 * TON_NHICH * v): return self._sua_luc_doi(t, g, x, y, self.t_cu, v, SUA_IT + 1.0)      # 83: lệch vạch thì kéo về ngay trong lúc đi tuần
                return g
        if KET_QUA_LAN and not ngoai and (lan or t.truc):
            e = x - int(x // 40) * 40 - 20, y - int(y // 40) * 40 - 20                            # phía tâm ô trước: quãng dài hơn
            for g in (self.lan, self.lan ^ 1) if self.lan is not None else tuple(k for a in (0, 1) if a not in t.truc and abs(e[1 - a]) <= 6.5 for k in ((2 * a, 2 * a + 1) if e[a] < 0 else (2 * a + 1, 2 * a))):
                z = self._duoc_tuan(t, g, x, y, v, p, di); ngoai = ngoai or z is None
                if z: self.lan = g; self.cho = "ket_lan"; return g
        self.lan = None; g = self._dung(t, h); self.ly_dung = None if g is not None else "trong_o" if ngoai else "ket"; return g

    @staticmethod
    def _duoc_tuan(t, g, x, y, v, p, di):
        """đi tuần thêm một nhịp theo hướng g có được không -> True | False | None = chỉ vì ra khỏi ô sắp thả"""
        if g in t.tru: return False
        u, w = x + VEC[g][0] * TUAN_XA, y + VEC[g][1] * TUAN_XA
        if p is not None and abs(p.x - u) + abs(p.y - w) > max(abs(p.x - x) + abs(p.y - y), di - TRE_GIUA * v): return False      # đi nữa thì không về kịp giờ rời
        if t.o_dich and (a := abs(t.d[-1].x - u) + abs(t.d[-1].y - w)) > TUAN_DICH and a > abs(t.d[-1].x - x) + abs(t.d[-1].y - y): return False      # tuần quanh đích: đi xa hơn nữa thì TheoRay coi là đã rời đích, bắt quay về, thành lắc ở ranh
        if t.khung is not None and not (t.khung[0] <= u <= t.khung[1] and t.khung[2] <= w <= t.khung[3]): return None
        if t.di_that is not None and t.di_that(g, TUAN_XA) < 4.0: return False                     # trước mặt là vật cản: giữ phím đó cũng là đứng
        if p is not None and not t.o_dich and t.ve_kip is not None and not t.ve_kip(g, TUAN_XA, p): return False      # đi nữa thì chỗ đó / đường về điểm đợi cháy trước khi kịp quay lại
        return (t.nhich_duoc is None or t.nhich_duoc(g, TUAN_XA)) and (t.vet is None or t.vet(g) < NGUONG)

    def _dung(self, t, h):
        """đứng yên (nhả phím) nếu chỗ này còn yên; sắp cháy thì bấm phím đi ra phía yên, ưu tiên trục h"""
        if t.yen is None or t.yen(): self.n_nha += 1; return None
        self.s_ne += self.nhip_tb
        for px, le in ((TROI_LAC, 6.0), (TROI_LAC, 0.0), (12.0, 0.0)):
            for g in (h ^ 1, h, *((2, 3) if h < 2 else (0, 1))):
                if t.nhich_duoc is None or t.nhich_duoc(g, px, le): return g
        for px in (12.0, 20.0, 28.0, 40.0):                   # chỗ này sắp cháy thật: không còn hướng nào yên suốt, tìm hướng CHẠY KỊP ra chỗ yên
            for g in (h, h ^ 1, *((2, 3) if h < 2 else (0, 1))):
                if t.ra_duoc is not None and t.ra_duoc(g, px): return g
        self.n_nha += 1; return None
