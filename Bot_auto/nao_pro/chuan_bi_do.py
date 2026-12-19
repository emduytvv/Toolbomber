"""Đồ của HLM36, đúng 2 việc người dùng cho phép 19/12/2026: mua 1 x 999 Radar + 1 x 999 Khoan bằng VÀNG (25 vàng / cái), xếp 8 ô số.

    python chuan_bi_do.py PID thu                           mở bảng mua từng món, gõ 999, lưu ảnh bảng_<món>.png rồi HỦY (không mua)
    python chuan_bi_do.py PID mua MON --co N --vang V       mua đúng 1 lần; chặn nếu số đang có / vàng khác, hoặc bảng khác ảnh duyet_<món>.png (người xem rồi chép)
    python chuan_bi_do.py PID xep                           món bị thay ra ô góc TRỐNG trước, rồi kéo món mới vào; kiểm từng cú kéo, lệch là dừng
Ảnh ở $ANH_DO. Không bấm XÓA / TRANG BỊ, không trả Xu. Dựa trên do_dac/mua_radar.py, do_dac/xep_radar.py, treo/xep_do.py.
"""
import os, sys, time
import cv2, numpy as np
GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(GOC, "treo"))
import mua_do as md
import xep_do as xd

md.MAU_MON = {k: v for k, v in md.MAU_MON.items() if v[0] is not None and v[1] is not None}      # thiếu mẫu "kim" (SHOP.md)
ANH = os.environ.get("ANH_DO", "/tmp/do_hlm36"); os.makedirs(ANH, exist_ok=True)
VUNG_BANG = (slice(282, 386), slice(290, 476)); CHO_MUA = ("radar", "khoan"); GIA = 25
VI_TRI = list(range(1, 9)) + [("g", i) for i in range(16)]
DICH = {2: "khoan", 5: "phi_tieu", 6: "bong_dieu_khien", 7: "dinh"}                                  # ô 1 Radar, 3 Khiên, 4 Kim, 8 Sâm đã đúng
O_TUI_PHI_TIEU = (0, 5)                                                                             # trang 1 ô 6 (nhìn ảnh 06:47)


class Shop1(md.Shop):
    che_do = "thu"; da_bam = 0; mon = None

    def bam(self, x, y):
        if (x, y) == md.HUY and self.che_do == "thu": cv2.imwrite(f"{ANH}/bang_{self.mon}.png", self.anh())
        if (x, y) == md.XAC_NHAN:
            a = self.anh(); cv2.imwrite(f"{ANH}/bang_that_{self.mon}.png", a); mau = cv2.imread(f"{ANH}/duyet_{self.mon}.png")
            lech = 99 if mau is None else float(np.abs(a[VUNG_BANG].astype(int) - mau[VUNG_BANG]).mean()); md.log(f"  kiểm cuối: lệch bảng đã duyệt {lech:.2f}, món {md.ten_bang(a)}, đã bấm {self.da_bam}")
            if self.che_do != "mua" or self.da_bam or lech > 2.0 or md.ten_bang(a) != self.mon: super().bam(*md.HUY); self.dung("kiểm cuối không đạt → đã HỦY", a)
            self.da_bam += 1
        super().bam(x, y)


def shop(pid, che_do, mons, co=None, vang=None):
    s = Shop1(pid, che_do != "mua"); s.che_do = che_do; s.so_mua = 999; ok = False
    try:
        s.mo()
        for mon in mons:
            s.mon = mon; t = s.tim(mon)
            if t is None: s.dung(f"không thấy {mon}")
            X, Y, _ = t; n = s.doc(X, Y); a = s.anh(); v = md.doc_vang(a); cv2.imwrite(f"{ANH}/o_{mon}_{che_do}.png", a); md.log(f"{mon}: có {n}, vàng {v}, nút MUA ({X},{Y})")
            if n is None or v is None: s.dung("không đọc được số có / vàng", a)
            if che_do == "mua" and (n, v) != (co, vang): s.dung(f"số đang có / vàng khác lúc duyệt: {n}, {v}", a)
            s.mua_1(mon, X, Y, n)
        ok = True
    except RuntimeError: pass
    finally:
        try:
            if s.trong_shop(s.anh()) and s.cho(lambda a: not s.co_bang(a), 2) is not None: s.thoat()
            else: md.log("chú ý: không tự thoát shop")
        finally: s.dong()
    md.log(f"xong {che_do} {mons}: {'ĐƯỢC' if ok else 'HỎNG'}, bấm XÁC NHẬN {s.da_bam} lần"); return 0 if ok else 1


def vung(a, p): x, y = xd.toa_do(p); return a[y + 5:y + (16 if p == 1 else 26), x + 12:x + 28].astype(int)      # ô 1: mũ che nửa dưới
def trong(a, p): return float(vung(a, p).std()) < 15
def khac(a, b): return [p for p in VI_TRI if float(np.abs(vung(a, p) - vung(b, p)).mean()) > 4]


def anh(cs, ten): cs.bam(*xd.CHO_TRONG); time.sleep(0.5); a = cs.chup(); cv2.imwrite(f"{ANH}/{ten}.png", a); return a


def xep(pid):
    cmd = xd.M.cmd_file(pid)
    if os.path.exists(f"/tmp/sacnuoc_autoclick_{pid}"): xd.M.ONCE.add(cmd)
    cs = xd.cua_so.CuaSo(xd.M.find_wid(pid), cmd, xd.M.click, pid)
    if not xd.mo_bang(cs): xd.log("không mở được bảng Vật dụng"); return 1
    a = anh(cs, "xep_truoc"); o = xd.doc_o(a); ok = True; xd.log("trước:", o)
    muon = {1: "radar", 2: "khien_plus", 3: "khien", 5: "khien_tu_dong", 7: "khien_doi", 8: "nhan_sam"}
    if any(o[k] != v for k, v in muon.items()) or not trong(a, 6) or trong(a, 4): xd.log("ô khác lúc đọc 06:47: dừng, không kéo"); ok = False

    def keo(ten, x1, y1, den, doi):
        """kéo từ điểm (x1, y1) vào ô `den`; `doi` = đúng các ô phải đổi"""
        nonlocal a, ok
        x2, y2 = xd.toa_do(den); cs.keo(x1, y1, x2 + 15, y2 + 14); time.sleep(0.6); b = anh(cs, "xep_" + ten.replace(" ", "_")); d = khac(a, b); dung = set(d) == set(doi) and not trong(b, den)
        xd.log(f"kéo {ten} → {den}: ô đổi {d} {'đúng' if dung else 'KHÔNG như dự tính: dừng'}"); a = b; ok = ok and dung; return dung
    tam = lambda p: (xd.toa_do(p)[0] + 15, xd.toa_do(p)[1] + 14)
    if ok:
        goc = [p for p in VI_TRI if not isinstance(p, int) and trong(a, p) and not xd.o_khoa(a, p)]; xd.log("ô góc trống:", goc)
        for k in (2, 5, 7):                                                 # món cũ ra góc trống
            g = goc.pop(0)
            if not keo(f"mon cu o {k}", *tam(k), g, (k, g)) or not trong(a, k): ok = False; break
    if ok:
        for k, p in ((6, ("g", 13)), (7, ("g", 12))):                       # Bóng điều khiển, Đinh từ ô góc
            if o[p] != DICH[k]: xd.log(f"ô góc {p} không phải {DICH[k]}"); ok = False; break
            if not keo(DICH[k], *tam(p), k, (k, p)): break
    if ok:
        tt = xd.tim_trong_tui(cs, "khoan")
        if tt is None: xd.log("không thấy Khoan trong túi"); ok = False
        else: x, y = xd.O_TUI[tt[1]]; xd.log("Khoan ở túi", tt); keo("khoan", x + 33, y + 28, 2, (2,))
    if ok:
        b = xd.lat_trang(cs, *xd.TRANG_TUI[O_TUI_PHI_TIEU[0]]); cv2.imwrite(f"{ANH}/tui_phi_tieu.png", b); x, y = xd.O_TUI[O_TUI_PHI_TIEU[1]]
        lech = float(np.abs(b[y + 4:y + 38, x + 8:x + 52].astype(int) - cv2.imread(f"{ANH}/mau_phi_tieu.png")).mean()); xd.log(f"ô túi Phi tiêu lệch ảnh đã xem {lech:.1f}")
        if lech > 8: ok = False
        else: keo("phi_tieu", x + 33, y + 28, 5, (5,))
    b = anh(cs, "xep_sau"); xd.log("sau:", xd.doc_o(b))
    for i, (x, y) in enumerate(xd.TRANG_TUI): cv2.imwrite(f"{ANH}/tui_sau_{i + 1}.png", xd.lat_trang(cs, x, y))
    cs.bam(*xd.DONG_LAI); time.sleep(0.5); xd.log("KẾT QUẢ:", "được" if ok else "HỎNG"); return 0 if ok else 1


if __name__ == "__main__":
    v = sys.argv
    if len(v) < 3 or v[2] not in ("thu", "mua", "xep"): print(__doc__); sys.exit(2)
    if v[2] == "thu": sys.exit(shop(int(v[1]), "thu", CHO_MUA))
    if v[2] == "xep": sys.exit(xep(int(v[1])))
    if v[3] not in CHO_MUA: sys.exit("chỉ được mua radar / khoan")
    sys.exit(shop(int(v[1]), "mua", (v[3],), int(v[v.index("--co") + 1]), int(v[v.index("--vang") + 1])))
