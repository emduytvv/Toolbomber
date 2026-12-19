"""Xếp 8 ô đồ săn boss cho BLUEE (người dùng cho phép 19/12/2026): Khiên, Khiên Plus, Khiên đội, Đinh, Bóng điều khiển, Nhân sâm, Kim, Radar.

    python xep_boss.py PID doc      # đọc 24 ô + chụp 5 trang túi (số lượng "x…"), không kéo
    python xep_boss.py PID keo2     # 1 cú kéo: Keo dính (ô góc 8) <-> Khiên Plus (ô 2): Khiên Plus không mang vào phòng Đại chiến được (19/12/2026)
    python xep_boss.py PID xep      # 3 cú kéo từ bộ cũ: Lò xo ô 2 -> ô góc trống; Khiên Plus (góc 4) -> ô 2; Khiên (góc 5) -> ô 8. Kiểm từng cú
Ô 1 Radar, 3 Đinh, 4 Kim, 5 Sâm, 6 Bóng điều khiển, 7 Khiên đội vốn đã đúng nên để nguyên. Ảnh ở $ANH_BOSS. Không bấm XÓA / TRANG BỊ.
"""
import os, sys, time
import cv2, numpy as np
GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for d in ("treo", "cap"): sys.path.insert(0, os.path.join(GOC, d))
import xep_do as xd
import phong

ANH = os.environ.get("ANH_BOSS", "/tmp/san_boss"); os.makedirs(ANH, exist_ok=True)
VI_TRI = list(range(1, 9)) + [("g", i) for i in range(16)]


def anh(cs, ten):
    cs.bam(*xd.CHO_TRONG); time.sleep(0.5); a = cs.chup(); cv2.imwrite(f"{ANH}/{ten}.png", a); return a


def vung(a, p):
    """lòng ô p; ô 1 bị mũ nhân vật che nửa dưới nên chỉ lấy nửa trên"""
    x, y = xd.toa_do(p); return a[y + 5:y + (16 if p == 1 else 26), x + 12:x + 28].astype(int)
def trong(a, p): return float(vung(a, p).std()) < 15
def khac(a, b): return [p for p in VI_TRI if float(np.abs(vung(a, p) - vung(b, p)).mean()) > 4]


def main(pid, che_do):
    t = phong.Tab(pid, "bluee")
    if not t.ve_sanh(): xd.log("không về được sảnh"); return 1
    cs = xd.cua_so.CuaSo(xd.M.find_wid(pid), xd.M.cmd_file(pid), xd.M.click, pid)
    if not xd.mo_bang(cs): xd.log("không mở được CÁ NHÂN → Vật dụng"); return 1
    a = anh(cs, f"o_{che_do}_truoc"); o = xd.doc_o(a); ok = True; xd.log("ô:", o); xd.log("trống:", [p for p in VI_TRI if trong(a, p)])
    if che_do == "keo2":
        (x1, y1), (x2, y2) = xd.toa_do(("g", 8)), xd.toa_do(2); truoc = {p: vung(a, p) for p in (2, ("g", 8))}; cs.keo(x1 + 15, y1 + 14, x2 + 15, y2 + 14); time.sleep(0.6)
        b = anh(cs, "o_keo2_sau"); d = khac(a, b); ok = set(d) == {2, ("g", 8)} and not trong(b, 2) and not trong(b, ("g", 8)); xd.log(f"kéo ô góc 8 ↔ ô 2: ô đổi {d}: {'đúng' if ok else 'KHÔNG như dự tính'}")
    if che_do == "xep":
        goc = [p for p in VI_TRI if not isinstance(p, int) and trong(a, p)]
        if o[2] != "lo_xo" or o[("g", 5)] != "khien" or not trong(a, 8) or not goc: xd.log("ô không như bộ cũ đã biết: dừng, không kéo"); ok = False
        for ten, tu, den in ([("Lò xo", 2, goc[0]), ("Khiên Plus", ("g", 4), 2), ("Khiên", ("g", 5), 8)] if ok else []):
            (x1, y1), (x2, y2) = xd.toa_do(tu), xd.toa_do(den); cs.keo(x1 + 15, y1 + 14, x2 + 15, y2 + 14); time.sleep(0.6)
            b = anh(cs, f"o_xep_{ten.replace(' ', '_')}"); d = khac(a, b); dung = set(d) == {tu, den} and trong(b, tu) and not trong(b, den)
            xd.log(f"kéo {ten} {tu} → {den}: ô đổi {d}, {'đúng' if dung else 'KHÔNG như dự tính: dừng'}"); a = b
            if not dung: ok = False; break
    for i, (x, y) in enumerate(xd.TRANG_TUI): cv2.imwrite(f"{ANH}/tui_{che_do}_{i + 1}.png", xd.lat_trang(cs, x, y))
    cs.bam(*xd.DONG_LAI); time.sleep(0.6); cv2.imwrite(f"{ANH}/sau_dong.png", cs.chup()); xd.log("KẾT QUẢ:", "được" if ok else "HỎNG"); return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in ("doc", "xep", "keo2"): print(__doc__); sys.exit(2)
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
