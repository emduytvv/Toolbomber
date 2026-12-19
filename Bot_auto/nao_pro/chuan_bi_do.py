"""Đồ của HLM36, đúng 2 việc người dùng cho phép 19/12/2026: mua 1 x 999 Radar + 1 x 999 Khoan bằng VÀNG (25 vàng / cái), xếp 8 ô số.

    python chuan_bi_do.py PID thu                           mở bảng mua từng món, gõ 999, lưu ảnh bảng_<món>.png rồi HỦY (không mua)
    python chuan_bi_do.py PID mua MON --co N --vang V       mua đúng 1 lần; chặn nếu số đang có / vàng khác, hoặc bảng khác ảnh duyet_<món>.png (người xem rồi chép)
    python chuan_bi_do.py PID xep_1200                      bộ 19/12 ~12:00 từ bộ 10:00 (bỏ Khiên Plus, 2 Khiên đội, 4 Keo, Kim ra góc)
    python chuan_bi_do.py PID xep                           xếp bộ 19/12 ~10:00 từ bộ 06:50; kiểm từng cú kéo, lệch là dừng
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


TUI_MOI = {"lo_xo": (3, 2), "keo": (1, 1), "bay_chuot": (3, 4), "tang_hinh": (1, 2), "vo_chuoi": (0, 1)}      # (trang, ô) trong túi, nhìn ảnh 19/12 10:1x; trước khi kéo so ô túi với ảnh đã xem


def xep(pid):
    """Bộ người dùng chốt 19/12/2026 ~10:00 (CHOT.md mục 8): 1 Lò xo, 2 Khiên Plus, 3 Khiên, 4 Kim, 5 Bóng điều khiển, 6 Đinh, 7 Phi tiêu, 8 Sâm; Radar, Khoan, Keo... ra ô góc (bảng V)"""
    cmd = xd.M.cmd_file(pid)
    if os.path.exists(f"/tmp/sacnuoc_autoclick_{pid}"): xd.M.ONCE.add(cmd)
    cs = xd.cua_so.CuaSo(xd.M.find_wid(pid), cmd, xd.M.click, pid)
    if not xd.mo_bang(cs): xd.log("không mở được bảng Vật dụng"); return 1
    a = anh(cs, "xep_truoc"); o = xd.doc_o(a); ok = True; xd.log("trước:", o); tam = lambda p: (xd.toa_do(p)[0] + 15, xd.toa_do(p)[1] + 14)
    if any(o[k] != v for k, v in {1: "radar", 2: "khoan", 3: "khien", 6: "bong_dieu_khien", 7: "dinh", 8: "nhan_sam"}.items()) or any(trong(a, k) for k in (4, 5, ("g", 0))) or not all(trong(a, ("g", k)) for k in (3, 4, 5, 6, 7)): xd.log("ô khác bộ cũ đã biết: dừng, không kéo"); ok = False

    def keo(ten, x1, y1, den, doi):
        """kéo từ điểm (x1, y1) vào ô `den`; `doi` = đúng các ô phải đổi"""
        nonlocal a, ok
        x2, y2 = xd.toa_do(den); cs.keo(x1, y1, x2 + 15, y2 + 14); time.sleep(0.6); b = anh(cs, "xep_" + ten.replace(" ", "_")); d = khac(a, b); dung = set(d) == set(doi) and not trong(b, den)
        xd.log(f"kéo {ten} → {den}: ô đổi {d} {'đúng' if dung else 'KHÔNG như dự tính: dừng'}"); a = b; ok = ok and dung
    for ten, tu, den, doi in (("Khiên Plus đổi chỗ Khoan", ("g", 0), 2, (2, ("g", 0))), ("Radar ra góc", 1, ("g", 3), (1, ("g", 3))), ("Bóng điều khiển đổi chỗ Phi tiêu", 6, 5, (5, 6)), ("Đinh đổi chỗ Phi tiêu", 7, 6, (6, 7))):
        if ok: keo(ten, *tam(tu), den, doi)
    for ten, den in (("lo_xo", 1), ("keo", ("g", 4)), ("bay_chuot", ("g", 5)), ("tang_hinh", ("g", 6)), ("vo_chuoi", ("g", 7))):
        if not ok: break
        tr, k = TUI_MOI[ten]; x, y = xd.O_TUI[k]; b = xd.lat_trang(cs, *xd.TRANG_TUI[tr]); m = cv2.imread(f"{ANH}/tui_{tr + 1}.png"); lech = float(np.abs(b[y + 18:y + 40, x + 8:x + 40].astype(int) - m[y + 18:y + 40, x + 8:x + 40]).mean()); xd.log(f"ô túi {ten} lệch ảnh đã xem {lech:.1f}")
        if lech > 8: ok = False; break
        keo(ten, x + 33, y + 28, den, (den,))
    b = anh(cs, "xep_sau"); xd.log("sau:", xd.doc_o(b)); cs.bam(*xd.DONG_LAI); time.sleep(0.5); xd.log("KẾT QUẢ:", "được" if ok else "HỎNG"); return 0 if ok else 1


def xep_1200(pid):
    """Bộ người dùng chốt 19/12/2026 ~12:00: bỏ Khiên Plus khỏi mọi ô (kéo về túi, KHÔNG XÓA), 2 Khiên đội, 4 Keo, Kim ra ô góc. Chạy ở phòng chờ. Từng cú kéo lệch dự tính là dừng"""
    cmd = xd.M.cmd_file(pid)
    if os.path.exists(f"/tmp/sacnuoc_autoclick_{pid}"): xd.M.ONCE.add(cmd)
    cs = xd.cua_so.CuaSo(xd.M.find_wid(pid), cmd, xd.M.click, pid)
    if not xd.mo_bang(cs): xd.log("không mở được bảng Vật dụng"); return 1
    a = anh(cs, "x12_truoc"); o = xd.doc_o(a); ok = True; xd.log("trước:", o); G = lambda k: ("g", k); tui = (xd.O_TUI[0][0] + 33, xd.O_TUI[0][1] + 28)
    if o.get(1) != "lo_xo" and o.get(3) != "khien" or any(trong(a, p) for p in (2, 4, G(2), G(4))): xd.log("ô khác bộ 10:02: dừng, không kéo"); ok = False
    for ten, tu, den, doi in (("Khiên đội đổi chỗ Khiên Plus", G(2), 2, (2, G(2))), ("Keo đổi chỗ Kim", G(4), 4, (4, G(4))), ("Khiên Plus về túi", G(2), None, (G(2),))):
        if not ok: break
        x, y = xd.toa_do(tu); x2, y2 = tui if den is None else (xd.toa_do(den)[0] + 15, xd.toa_do(den)[1] + 14); cs.keo(x + 15, y + 14, x2, y2); time.sleep(0.6); b = anh(cs, "x12_" + ten.replace(" ", "_")); d = khac(a, b)
        dung = set(d) == set(doi) and (trong(b, tu) if den is None else not trong(b, den)); xd.log(f"kéo {ten}: ô đổi {d} {'đúng' if dung else 'KHÔNG như dự tính: dừng'}"); a = b; ok = dung
    b = anh(cs, "x12_sau"); xd.log("sau:", xd.doc_o(b)); cs.bam(*xd.DONG_LAI); time.sleep(0.5); xd.log("KẾT QUẢ:", "được" if ok else "HỎNG"); return 0 if ok else 1


if __name__ == "__main__":
    v = sys.argv
    if len(v) < 3 or v[2] not in ("thu", "mua", "xep", "xep_1200"): print(__doc__); sys.exit(2)
    if v[2] == "thu": sys.exit(shop(int(v[1]), "thu", CHO_MUA))
    if v[2] == "xep_1200": sys.exit(xep_1200(int(v[1])))
    if v[2] == "xep": sys.exit(xep(int(v[1])))
    if v[3] not in CHO_MUA: sys.exit("chỉ được mua radar / khoan")
    sys.exit(shop(int(v[1]), "mua", (v[3],), int(v[v.index("--co") + 1]), int(v[v.index("--vang") + 1])))
