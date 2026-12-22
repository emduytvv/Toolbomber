"""cua_goc.py (tu13, 17/12/2026, công tắc NE_GOC): CỬA AN TOÀN DUY NHẤT cho mọi lệnh đi.

Luật gốc người dùng chốt (NGUOI_DUNG_CHOT 38): chỉ KHÔNG BƯỚC VÀO Ô NGUY HIỂM (ô có / sắp có tia của bóng đã biết), còn lại đi tự do.
NaoNe.buoc() gọi duyet_lenh() ở CUỐI khung, sau khi mọi việc (né, farm, nhặt, tuần, vòng, lắc, đẩy thùng) đã ra lệnh phím, trước khi
gửi phím. Thuần: không chụp, không bấm (chạy lại được trên ảnh ghi).

Ô nguy hiểm D = ô có giờ nổ (Ban.te_cuoi: bóng đã biết, kể cả dây chuyền, Radar, bom ẩn, vùng vừa nổ) + nước còn hiện / vừa thấy.
Mỗi lệnh (giữ 1 phím 1 khung, xung ngắn, hoặc nhả) được dự báo quỹ đạo thân như di_o (trễ phím T_TRE + trôi + chỗ dừng), rồi:
 - THÂN ĐANG AN TOÀN (hộp thân ±THAN không chạm ô D): lệnh an toàn = không chạm cửa sổ tia trong lúc đi + 0,35 s đứng (giao_cam, như
   di_o) VÀ không đưa thân (±GOC_MEP ô) vào ô D nào (kể cả ô còn lâu mới nổ: luật gốc).
 - THÂN ĐANG TRONG VÙNG NGUY (phải ra): lệnh an toàn = không chạm cửa sổ tia trong lúc đi + 0,35 s VÀ từ chỗ dừng còn đường (BFS theo
   thời gian của Ban) tới 1 ô sạch (bậc biên BIEN_NO -> 0,35 -> 0,15 -> 0,05).
Lệnh của não an toàn thì giữ nguyên (đi tự do giữa ô an toàn). Không an toàn thì chọn trong {nhả, 4 phím}: lệnh an toàn có chỗ dừng
gần chỗ dừng não muốn nhất (đi tiếp việc); không còn lệnh an toàn thì lệnh ít nguy nhất (nguy tới MUỘN nhất, chạm ít nhất)."""
import os
from chung.hang_so import LEN, XUONG, TRAI, PHAI, SPACE, HANG, BIEN_NO, NE_GOC
from chung.hang_so import GOC_NGAY   # 17/12 kẹt trong ô biết nguy (GHI_CHU)
from chung.hang_so import GOC_MOI, GOC_MOI_HON, GOC_MOI_TE   # 17/12 né sau tu18 (GHI_CHU)
from chung.hang_so import MOVE_LIEN   # 17/12 chiều move liên tục (nao/move_lien.py)
VO_DO = os.environ.get("GOC_VO_DO", "1") != "0"   # kiem_lenh (chỉ ĐO): khối sắp vỡ không chặn khi dự báo, mọi cấu hình
VO_S = float(os.environ.get("MOVE_VO_S", "1.2"))   # s: MOVE_LIEN: khối có giờ nổ trong chừng này = sắp vỡ, không chặn thân khi dự báo
from nao.di_o import xay_cam, o_hop, KHUNG, THAN, T_TRE, TRUOC

MUI = (LEN, XUONG, TRAI, PHAI)
MEP = float(os.environ.get("GOC_MEP", "0.15"))      # ô: nửa hộp thân khi xét "bước vào ô nguy hiểm" lúc thân đang an toàn (ô còn lâu mới nổ); cửa sổ tia gần dùng THAN 0,3 như di_o
BAC = tuple(sorted({BIEN_NO, 0.35, 0.15, 0.05}, reverse=True))   # bậc biên BFS khi xét "từ chỗ dừng còn đường ra" (như NE_BIEN_BAC)
KHONG_RA = len(BAC)                                 # mức "không còn đường ra"
XUNG_GOC = tuple(float(x) for x in os.environ.get("GOC_XUNG", "0.08,0.04").split(",") if x)   # s: xung ngắn cùng hướng lệnh não khi lệnh đó bị chặn


class UngVien:
    __slots__ = ("k", "xs", "qd", "g", "gx", "moi", "som", "thoat", "dung", "moi_som", "moi_som_x")

    def ten(self):
        return "nha" if self.k is None else ({LEN: "len", XUONG: "xuong", TRAI: "trai", PHAI: "phai"}[self.k] + ("_x" if self.xs else ""))


def nguy_hiem_o(ban, cam, now):
    """tập ô nguy hiểm D (không theo thời gian): có giờ nổ (te_cuoi gồm vùng vừa nổ, Radar, bom ẩn) + ô có cửa sổ cấm còn hiệu lực (nước còn hiện / vừa thấy)"""
    D = set(ban.te_cuoi) | set(ban.vua)
    for o, ws in cam.items():
        if any(b > now for _, b in ws): D.add(o)
    return D


class Cua:
    """đánh giá 1 khung (giữ cache BFS theo ô dừng)"""

    def __init__(self, nao, now, p, nuoc_nay, nuoc, vo=None):
        self.nao, self.now, self.p = nao, now, p
        self.di, self.ban = nao.di_o, nao.ban
        self.nuoc = set(nuoc)          # nước nhớ (như tim_cho): ô không phải đích sạch
        self.cam = xay_cam(now, self.ban.te_cuoi, self.ban.vua, nuoc_nay, self.di.nuoc_thay)   # cửa sổ cấm như di_o._phanh
        self.D = nguy_hiem_o(self.ban, self.cam, now)
        self.S0 = set(o_hop(p[0], p[1], THAN)) & self.D
        self.an = not self.S0          # thân đang an toàn?
        self.vn = self.di.toc.toc_nhanh(); self.v0 = self.di.v0_ham(now)
        self._thoat = {}
        # bóng thân ĐANG đứng lên (vừa đặt): game cho bước ra khỏi bóng đó; di_o.chan coi ô bóng là chặn -> quy_dao kẹp thân lùi về sau (sai,
        # mô phỏng kiem_muot: cửa bác bước rút khỏi bóng vừa đặt -> chết 4 lần). Khi cửa đánh giá: ô bóng thân đang phủ KHÔNG chặn
        self.mien = {o for o in o_hop(p[0], p[1], THAN + 0.05) if o in self.ban.thay}
        if (MOVE_LIEN if vo is None else vo): self.mien |= {o for o in self.ban.hop if (o in self.ban.te_cuoi and self.ban.te_cuoi[o] - now < VO_S) or o in self.ban.vua or any(a_ <= now + VO_S and b_ > now for a_, b_ in self.cam.get(o, ()))}   # khối sắp nổ / đang nổ / có nước: vỡ ra là sàn có tia   # MOVE_LIEN: thùng / khối sắp bị tia phá (nổ trong VO_S s) KHÔNG coi là tường khi dự báo thân (ép vào đó thì vỡ ra là ngã vào tia: mô phỏng kiem_muot 3 lần chết)
        self.t_s0 = min((t for t in (self._bat_dau(o) for o in self.S0) if t is not None), default=9e9)   # GOC_MOI: lúc ô thân đang phủ sắp nổ (không có = 9e9)

    def _bat_dau(self, o):
        """GOC_MOI: lúc ô o bắt đầu cửa sổ tia SẮP TỚI (te − TRUOC, chỉ khi chưa nổ: te > now); ô chỉ còn nước / vừa nổ (đang tan) = None (giao_cam lo)"""
        te = self.ban.te_cuoi.get(o)
        return te - TRUOC if te is not None and te > self.now else None

    def _moi_som(self, u):
        """thân nguy: lệnh đưa hộp thân vào ô nguy MỚI sắp nổ trong GOC_MOI_TE s VÀ sớm hơn ô thân (GOC_MOI_HON)"""
        if self.an: return False
        han = min(self.t_s0 + GOC_MOI_HON, self.now + GOC_MOI_TE)
        return any(t is not None and t < han for t in (self._bat_dau(o) for o in u.moi))

    def _qd(self, k, hold):
        if not self.mien: return self.di.quy_dao(self.p, self.v0, k, self.vn, hold)
        c0 = self.di.chan; mien = self.mien
        self.di.chan = lambda o: o not in mien and c0(o)
        try: return self.di.quy_dao(self.p, self.v0, k, self.vn, hold)
        finally: self.di.chan = c0

    def danh_gia(self, k, xs=None):
        u = UngVien(); u.k, u.xs = k, xs
        hold = (xs if xs is not None else KHUNG) if k is not None else 0.0
        u.qd = self._qd(k, hold)
        u.g, u.gx = self.di.giao_cam(self.now, u.qd, self.cam, True)
        cham = set()
        for _, x, y in u.qd: cham.update(o_hop(x, y, MEP if self.an else THAN))
        u.moi = (cham & self.D) - self.S0
        som = 9e9
        te = self.ban.te_cuoi
        for o in u.moi:
            ws = self.cam.get(o)
            if ws: som = min(som, min(a for a, _ in ws))
            elif o in te: som = min(som, te[o] - TRUOC)
            else: som = min(som, self.now)
        u.som = som
        u.moi_som_x = self._moi_som(u)   # (1) thân nguy: bước vào ô nguy MỚI sắp nổ, sớm hơn ô thân (đo cả khi tắt)
        u.moi_som = GOC_MOI and u.moi_som_x
        u.dung = (u.qd[-1][1], u.qd[-1][2])
        u.thoat = 0 if self.an else self._thoat_tu(u, hold)
        return u

    def _thoat_tu(self, u, hold):
        """0..KHONG_RA: bậc biên đầu tiên mà từ chỗ dừng có đường (BFS theo thời gian) tới 1 ô sạch; chỗ dừng không chạm ô D thì 0"""
        x, y = u.dung
        L = set(o_hop(x, y, THAN))
        if not (L & self.D): return 0
        lo = (int(x), int(y))
        if lo in self._thoat: return self._thoat[lo]
        ban = self.ban; te = ban.te_cuoi
        luu = (ban.cay, ban._cha, getattr(ban, "_t_bfs", None), getattr(ban, "_te_bfs", None), ban.xuyen_cuoi)
        hmin = 0 if ban.hang_mo else 2
        kq = KHONG_RA
        try:
            for i, b in enumerate(BAC):
                tot = ban._bfs(lo, self.now + hold, te, self.nuoc, True, bien=b)
                if any(q not in te and q not in self.nuoc and q[1] >= hmin and q not in self.D for q in tot): kq = i; break
        finally:
            ban.cay, ban._cha, ban._t_bfs, ban._te_bfs, ban.xuyen_cuoi = luu
        self._thoat[lo] = kq
        return kq

    def _ra_tiep(self, u):
        """MOVE_LIEN (đề xuất 2 Codex tu19+20: ca 0836 82,85 s, 0899 88,93 s): thân ĐANG nguy, giữ phím k đi tiếp (không dừng ở chỗ dừng 1 khung:
        luật 48 không nhả) thì quỹ đạo 2,5 khung không chạm cửa sổ tia (KHÔNG cộng 0,35 s đứng chờ như giao_cam) và hộp thân cuối quỹ đạo ra hẳn khỏi
        ô nguy -> an toàn. Trước: g0 > 0 chỉ vì phần "đứng thêm 0,35 s" ở chỗ dừng sát mép ô cũ -> cửa đổi thành NHẢ 5–7 khung."""
        if u.k is None or u.xs is not None: return False
        from nao.di_o import DT
        qd = self._qd(u.k, 2.5 * KHUNG)
        for tau, x, y in qd:
            t = self.now + tau
            for o in o_hop(x, y, THAN):
                ws = self.cam.get(o)
                if ws and any(a <= t <= b for a, b in ws): return False
        x, y = qd[-1][1], qd[-1][2]
        return not (set(o_hop(x, y, THAN)) & self.D) and not u.moi_som

    def an_toan(self, u):
        if u.g > 1e-9 and not (MOVE_LIEN and not self.an and self._ra_tiep(u)): return False
        return not u.moi if self.an else (u.thoat < KHONG_RA and not u.moi_som)


def duyet_lenh(nao, now, huong, bam):
    """CỬA AN TOÀN: lệnh cuối của khung (huong = phím giữ, bam = [(phím, giây)] gồm xung mũi tên nếu có) -> (huong, bam, ghi).
    ghi = None (giữ nguyên lệnh) hoặc dict ghi vào quyet_dinh ("goc"). Không làm gì khi: NE_GOC tắt, không có di_o, vị trí đoán,
    khung đặt bóng (Space), đang bị nhốt."""
    ctx = getattr(nao, "_goc_ctx", None)
    if not NE_GOC or nao.di_o is None or ctx is None or ctx.get("doan"): return huong, bam, None
    if any(k == SPACE for k, _ in bam) or nao.da_nhot: return huong, bam, None
    p = ctx["p"]
    xung = next(((k, s) for k, s in bam if k in MUI), None)
    k0, xs0 = xung if xung else (huong, None)
    c = Cua(nao, now, p, ctx["nuoc_nay"], ctx["nuoc"])
    u0 = c.danh_gia(k0, xs0)
    dem = nao.goc_dem
    dem["khung"] += 1
    if not c.an: dem["nguy"] += 1
    if c.an_toan(u0): return huong, bam, None
    ds = [u0] + [c.danh_gia(k) for k in (None,) + MUI if not (k == k0 and xs0 is None)]
    if k0 is not None:   # xung ngắn cùng hướng não muốn: tới sát mép ô nguy thay vì nhả đứng (lệnh giữ 1 khung trượt ~1 ô, mô phỏng: phần lớn lệnh bị chặn là trượt quá ô đích)
        ds += [c.danh_gia(k0, x) for x in XUNG_GOC if xs0 is None or x < xs0 - 1e-9]
    def kc(u): return ((u.dung[0] - u0.dung[0]) ** 2 + (u.dung[1] - u0.dung[1]) ** 2) ** 0.5
    tot = [u for u in ds if c.an_toan(u)]
    if tot:
        chon = min(tot, key=lambda u: (u.thoat, round(kc(u), 2), u.k is not None))
        ly = "doi_an_toan"
    elif c.an:
        chon = min(ds, key=lambda u: (u.g > 1e-9, -round(u.som, 2), round(u.g, 3), len(u.moi), round(kc(u), 2)))
        ly = "it_nguy"
    else:
        if GOC_NGAY: chon = min(ds, key=lambda u: (u.g > 1e-9, u.moi_som, u.thoat >= KHONG_RA, u.thoat, round(u.g, 3), round(u.gx, 3), round(kc(u), 2)))   # GOC_MOI: moi_som luôn False khi tắt   # 17/12: chạm tia ngay (lúc trôi + 0,35 s) tệ hơn "chưa thấy đường ra"
        else: chon = min(ds, key=lambda u: (u.moi_som, u.thoat >= KHONG_RA, u.g > 1e-9, u.thoat, round(u.g, 3), round(u.gx, 3), round(kc(u), 2)))
        ly = "it_nguy"
    dem[ly] += 1
    ghi = {"m": "an" if c.an else "nguy", "cu": u0.ten(), "moi": chon.ten(), "ly": ly, "g0": round(u0.g, 2),
           "vao": sorted(u0.moi)[:3], "thoat0": u0.thoat}
    if u0.moi_som: ghi["moi_som"] = True
    if chon is u0: ghi["ly"] = ly + "_giu"; return huong, bam, ghi
    bam = [(k, s) for k, s in bam if k not in MUI]
    if chon.xs: huong = None; bam.append((chon.k, chon.xs))
    else: huong = chon.k
    nao.di_o.sua_lenh(now, huong, (chon.k, chon.xs) if chon.xs else None)
    if nao.lenh_dio is not None:
        nao.lenh_dio.huong = huong; nao.lenh_dio.xung_s = chon.xs; nao.lenh_dio.xung_phim = chon.k if chon.xs else None
        nao.lenh_dio.ly_do = (nao.lenh_dio.ly_do or "") + "|goc"
    return huong, bam, ghi


def kiem_lenh(nao, now, huong, bam):
    """ĐO (không đổi lệnh): lệnh cuối của khung có đưa thân vào ô nguy hiểm không, có lệnh an toàn khác không.
    Trả None (không xét được) hoặc dict {an: thân đang an toàn, vao: lệnh không an toàn, tranh_duoc: có lệnh khác an toàn, g, moi}."""
    ctx = getattr(nao, "_goc_ctx", None)
    if nao.di_o is None or ctx is None or ctx.get("doan"): return None
    if any(k == SPACE for k, _ in bam) or nao.da_nhot: return None
    p = ctx["p"]
    xung = next(((k, s) for k, s in bam if k in MUI), None)
    k0, xs0 = xung if xung else (huong, None)
    c = Cua(nao, now, p, ctx["nuoc_nay"], ctx["nuoc"], vo=VO_DO)   # VO_DO: đo với khối sắp vỡ = không chặn (như MOVE_LIEN) cho cả bản tắt: so cùng thước
    u0 = c.danh_gia(k0, xs0)
    r = {"an": c.an, "vao": not c.an_toan(u0), "g": round(u0.g, 3), "moi": sorted(u0.moi), "thoat": u0.thoat, "k": u0.ten(), "moi_som": u0.moi_som_x,
         "qd": [(round(now + t, 3), round(x, 3), round(y, 3)) for t, x, y in u0.qd[::3]] + [(round(now + u0.qd[-1][0] + 0.35, 3), round(u0.dung[0], 3), round(u0.dung[1], 3))]}
    if r["vao"]:
        ds = [c.danh_gia(k) for k in (None,) + MUI if not (k == k0 and xs0 is None)]
        r["tranh_duoc"] = any(c.an_toan(u) for u in ds)
    else: r["tranh_duoc"] = False
    return r
