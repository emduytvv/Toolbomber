"""Đưa Radar từ TÚI vào ô số 1, món đang ở ô 1 chuyển sang 1 ô góc TRỐNG trước (không để về túi). Dùng hàm của treo/xep_do.py.

    python xep_radar.py PID doc     # mở CÁ NHÂN → Vật dụng, đọc 24 ô, chụp ảnh, đóng
    python xep_radar.py PID xep     # kéo thật (2 cú kéo), kiểm sau mỗi cú; lệch thì dừng
Ảnh ở $ANH_RADAR. Không bấm XÓA / TRANG BỊ.
"""
import os, sys, time
import cv2, numpy as np
GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(GOC, "treo")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xep_do as xd
from doc_game import DocGame

ANH = os.environ.get("ANH_RADAR", "/tmp/radar"); os.makedirs(ANH, exist_ok=True)
VI_TRI = list(range(1, 9)) + [("g", i) for i in range(16)]


def o_bo_nho(pid):
    g = DocGame(pid)
    try: return g.o_do()
    finally: g.dong()


def anh(cs, ten):
    cs.bam(*xd.CHO_TRONG); time.sleep(0.5); a = cs.chup(); cv2.imwrite(f"{ANH}/{ten}.png", a); return a


def long_o(a, p): x, y = xd.toa_do(p); return a[y + 3:y + 27, x + 3:x + 29].astype(int)
def trong1(a): x, y = xd.toa_do(1); return float(a[y + 5:y + 16, x + 12:x + 28].std()) < 15      # ô 1: mũ nhân vật che nửa dưới, chỉ nhìn nửa trên
def khac(a, b): return [p for p in VI_TRI if float(np.abs(long_o(a, p) - long_o(b, p)).mean()) > 4]


def main(pid, che_do):
    wid, cmd = xd.M.find_wid(pid), xd.M.cmd_file(pid)
    if os.path.exists(f"/tmp/sacnuoc_autoclick_{pid}"): xd.M.ONCE.add(cmd)
    cs = xd.cua_so.CuaSo(wid, cmd, xd.M.click, pid)
    if not xd.mo_bang(cs): xd.log("không mở được bảng CÁ NHÂN → Vật dụng"); return 1
    ok = True; a0 = anh(cs, f"o_{che_do}_truoc"); o = xd.doc_o(a0); trong = [p for p in VI_TRI if (trong1(a0) if p == 1 else xd.o_trong(a0, p))]
    xd.log("đọc ảnh:", o); xd.log("ô trống:", trong); xd.log("bộ nhớ:", o_bo_nho(pid))
    if che_do == "xep":
        goc = [p for p in trong if not isinstance(p, int) and not xd.o_khoa(a0, p)]
        if o[1] == "radar": xd.log("Radar đã ở ô 1")
        elif not goc: xd.log("không có ô góc trống: dừng"); ok = False
        else:
            (x1, y1), (x2, y2) = xd.toa_do(1), xd.toa_do(goc[0]); ok = True
            if 1 not in trong:
                xd.log(f"kéo món ở ô 1 ({o[1]}) sang ô góc trống {goc[0]}"); cs.keo(x1 + 15, y1 + 14, x2 + 15, y2 + 14); time.sleep(0.6)
                a1 = anh(cs, "o_xep_giua"); d = khac(a0, a1); xd.log("ô đổi:", d, "ô 1 trống:", trong1(a1), "bộ nhớ:", o_bo_nho(pid))
                ok = set(d) == {1, goc[0]} and trong1(a1) and not xd.o_trong(a1, goc[0])
            else: a1 = a0
            if not ok: xd.log("cú kéo 1 không như dự tính: dừng")
            else:
                tt = xd.tim_trong_tui(cs, "radar")
                if tt is None: xd.log("không thấy Radar trong túi: dừng"); ok = False
                else:
                    cx, cy = xd.O_TUI[tt[1]]; cv2.imwrite(f"{ANH}/o_xep_tui.png", cs.chup()); xd.log(f"kéo Radar từ túi trang {tt[0] + 1} ô {tt[1] + 1} vào ô 1")
                    cs.keo(cx + 33, cy + 28, x1 + 15, y1 + 14); time.sleep(0.6); a2 = anh(cs, "o_xep_sau"); d = khac(a1, a2)
                    xd.log("ô đổi:", d, "ô 1 là:", xd.doc_o(a2)[1], "bộ nhớ:", o_bo_nho(pid)); ok = set(d) == {1} and not trong1(a2)
    cs.bam(*xd.DONG_LAI); time.sleep(0.5); cv2.imwrite(f"{ANH}/o_dong.png", cs.chup()); xd.log("KẾT QUẢ:", "được" if ok else "HỎNG"); return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in ("doc", "xep"): print(__doc__); sys.exit(2)
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
