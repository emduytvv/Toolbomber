"""Mua DUY NHẤT 1 món bằng vàng, 1 lần × 999 (mặc định Radar; món khác: biến môi trường MON=khien, tên theo VI_TRI trong treo/mua_do.py).
Người dùng cho tự mua đồ bằng vàng (CLAUDE.md mục An toàn, 19/12/2026). Dùng lại màn shop của treo/mua_do.py.

    python mua_radar.py PID doc                      # đọc "có N", giá trị vàng, chụp ảnh ô; không mở bảng mua
    python mua_radar.py PID thu                      # mở bảng mua, gõ 999, kiểm, lưu ảnh bảng (bang_thu.png) rồi HỦY
    python mua_radar.py PID mua --co N --vang V      # mua thật đúng 1 lần; chỉ khi số đang có / vàng đúng N / V và bảng giống hệt ảnh đã duyệt (người xem bang_thu.png rồi chép thành bang_duyet.png)
Ảnh ở $ANH_RADAR. Hỏng giữa chừng: chạy `doc` để xem số thật, KHÔNG chạy `mua` lại (--co sẽ chặn nếu đã mua rồi).
"""
import os, sys
import cv2, numpy as np
GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(GOC, "treo"))
import mua_do as md

md.MAU_MON = {k: v for k, v in md.MAU_MON.items() if v[0] is not None and v[1] is not None}      # thiếu mẫu "kim" (SHOP.md, lỗi đã biết)
MON = os.environ.get("MON", "radar"); assert MON in md.MAU_MON, f"không có mẫu món {MON}"
ANH = os.environ.get("ANH_RADAR", "/tmp/radar"); os.makedirs(ANH, exist_ok=True)
VUNG_BANG = (slice(282, 386), slice(290, 476))          # tên món, đơn giá, Vàng / Xu, ô số, dòng Tổng


class ShopRadar(md.Shop):
    che_do = "doc"; da_bam = 0; lech_toi_da = 2.0

    def bam(self, x, y):
        if (x, y) == md.HUY and self.che_do == "thu": cv2.imwrite(f"{ANH}/bang_thu.png", self.anh())
        if (x, y) == md.XAC_NHAN:
            a = self.anh(); cv2.imwrite(f"{ANH}/bang_mua_that.png", a); mau = cv2.imread(f"{ANH}/bang_duyet.png")
            lech = 99 if mau is None else float(np.abs(a[VUNG_BANG].astype(int) - mau[VUNG_BANG]).mean())
            md.log(f"  kiểm cuối trước XÁC NHẬN: lệch bảng đã duyệt {lech:.2f}, món {md.ten_bang(a)}, đã bấm {self.da_bam}")
            if self.che_do != "mua" or self.da_bam or lech > self.lech_toi_da or md.ten_bang(a) != MON:
                super().bam(*md.HUY); self.dung("kiểm cuối không đạt → đã HỦY", a)
            self.da_bam += 1
        super().bam(x, y)


def main(a):
    pid, che_do = int(a[0]), a[1]; s = ShopRadar(pid, che_do != "mua"); s.che_do = che_do; ok = False
    gt = lambda k: int(a[a.index(k) + 1])
    try:
        s.mo(); t = s.tim(MON)
        if t is None: s.dung(f"không thấy {MON} trong shop")
        X, Y, _ = t; n = s.doc(X, Y); anh = s.anh(); vang = md.doc_vang(anh); cv2.imwrite(f"{ANH}/shop_{che_do}_truoc.png", anh)
        md.log(f"{md.TEN[MON]}: MUA ({X},{Y}), có {n}, vàng {vang}")
        if n is None or vang is None: s.dung("không đọc được số có / vàng", anh)
        if che_do == "thu": s.mua_1(MON, X, Y, n); ok = True
        elif che_do == "mua":
            if (n, vang) != (gt("--co"), gt("--vang")): s.dung(f"số đang có / vàng khác lúc duyệt: {n}, {vang}", anh)
            s.mua_1(MON, X, Y, n); cv2.imwrite(f"{ANH}/shop_sau.png", s.anh()); ok = True
        else: ok = True
    except RuntimeError: pass
    finally:
        try:
            if s.trong_shop(s.anh()) and s.cho(lambda a: not s.co_bang(a), 2) is not None: s.thoat()
            else: md.log("chú ý: không tự thoát shop")
        finally: s.dong()
    md.log(f"xong {che_do}: {'ĐƯỢC' if ok else 'HỎNG'}, số lần bấm XÁC NHẬN: {s.da_bam}"); return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in ("doc", "thu", "mua"): print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
