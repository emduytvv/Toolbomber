"""Xếp 8 ô đồ săn boss cho BLUEE (người dùng cho phép 19/12/2026): Khiên, Khiên Plus, Khiên đội, Đinh, Bóng điều khiển, Nhân sâm, Kim, Radar.

    python xep_boss.py PID doc      # đọc 24 ô + chụp 5 trang túi (số lượng "x…"), không kéo
    python xep_boss.py PID keo2     # 1 cú kéo: Keo dính (ô góc 8) <-> Khiên Plus (ô 2): Khiên Plus không mang vào phòng Đại chiến được (19/12/2026)
    python xep_boss.py PID xep      # 3 cú kéo từ bộ cũ: Lò xo ô 2 -> ô góc trống; Khiên Plus (góc 4) -> ô 2; Khiên (góc 5) -> ô 8. Kiểm từng cú
    python xep_boss.py PID bo TÊN [thu]      # xếp 8 ô số theo BO[TÊN]: đọc 24 ô từ BỘ NHỚ, tự tính các cú kéo đổi chỗ, kiểm từng cú bằng ảnh (đúng 2 ô đó đổi); thu = chỉ in, không kéo
                                             # bộ nhớ chỉ cập nhật ô khi VÀO TRẬN: chạy ngay sau 1 trận, và kiểm lại bằng o_do của trận kế
    python xep_boss.py PID tui MÓN Ô [thu]   # kéo 1 món TỪ TÚI vào ô đang TRỐNG (ô số 1-8 hoặc ô góc g0-g15), vd: 54943 tui nhan_sam 7 (tên theo treo/mau/tui/); thu = chỉ tìm, không kéo. Nick phải ngoài trận và không có nick.py đang chạy
    python xep_boss.py PID doi TỪ TỚI [thu]   # kéo món ở ô TỪ sang ô TỚI (2 ô đổi chỗ); ô số 1-8 hoặc g0-g15 (ô góc, thứ tự O_GOC của treo/xep_do.py); thu = chỉ chụp ảnh ANH_BOSS/doi_truoc.png
(bộ cũ) Ô 1 Radar, 3 Đinh, 4 Kim, 5 Sâm, 6 Bóng điều khiển, 7 Khiên đội vốn đã đúng nên để nguyên. Ảnh ở $ANH_BOSS. Không bấm XÓA / TRANG BỊ.
"""
import os, sys, time
import cv2, numpy as np
GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for d in ("treo", "cap"): sys.path.insert(0, os.path.join(GOC, d))
import xep_do as xd
import phong

ANH = os.environ.get("ANH_BOSS", "/tmp/san_boss"); os.makedirs(ANH, exist_ok=True)
BO = {"cu": ("radar", "glue", "pin", "needle", "ginseng", "remote", "tshield", "shield"),                # tới 19/12/2026 13:00
      "moi": ("spring", "tshield", "shield", "glue", "remote", "pin", "dart", "needle")}                  # người dùng + main 19/12/2026: món bấm gấp ở ô số; Radar, Sâm, Khoan ra bảng V
BO["moi2"] = BO["moi"] + ("ginseng", None, None, None, "scanner")      # như "moi", thêm Sâm và Kính vào ô góc cách con trỏ 2 mũi tên (Radar đã ở ô 21 cũng 2): mở bảng V nhanh hơn 0,08 + 0,04 s
BO["phu"] = BO["moi"][:6] + ("ginseng", "needle") + (None,) * 12 + ("radar",)      # nick phụ cày vàng (người dùng 20/12 ~09:30 "đồng bộ"): y bộ "moi" của MxD, riêng ô 7 là Sâm (bấm gấp lúc boss gục), Radar ở ô 21 như MxD
NHO_MAN = (3, 2, 1, 0, 6, 7, 4, 5, 9, 8, 11, 10, 12, 13, 14, 15)      # ô góc thứ k trong bộ nhớ -> ô góc thứ mấy trên màn túi (đối chiếu hình học với mon/bam.py O_GOC)
def cho(k): return k + 1 if k < 8 else ("g", NHO_MAN[k - 8])          # chỉ số o_do -> vị trí trên màn


def cac_keo(o_do, bo):
    """[(món, từ chỉ số, tới chỉ số)]: mỗi cú kéo đổi chỗ 2 ô (ô tới trống thì ô đi thành trống)"""
    o = list(o_do); ra = []
    for k, mon in enumerate(bo):
        if mon is None or o[k] == mon: continue
        if mon not in o: raise SystemExit(f"không mang {mon} trong 24 ô: dừng, không kéo")
        j = o.index(mon); ra.append((mon, j, k)); o[j], o[k] = o[k], o[j]
    return ra, o


VI_TRI = list(range(1, 9)) + [("g", i) for i in range(16)]


def anh(cs, ten):
    cs.bam(*xd.CHO_TRONG); time.sleep(0.5); a = cs.chup(); cv2.imwrite(f"{ANH}/{ten}.png", a); return a


def vung(a, p):
    """lòng ô p; ô 1 bị mũ nhân vật che nửa dưới nên chỉ lấy nửa trên"""
    x, y = xd.toa_do(p); return a[y + 5:y + (16 if p == 1 else 26), x + 12:x + 28].astype(int)
def trong(a, p): return float(vung(a, p).std()) < 15
def khac(a, b): return [p for p in VI_TRI if float(np.abs(vung(a, p) - vung(b, p)).mean()) > 4]


def xep_bo(pid, ten, thu):
    sys.path.insert(0, os.path.join(GOC, "Bot_auto", "do_dac")); from doc_game import DocGame
    g = DocGame(pid); o = g.o_do(); man = (g.doc() or {}).get("man"); g.dong() if hasattr(g, "dong") else None
    ds, cuoi = cac_keo(o, BO[ten]); xd.log("24 ô:", o); xd.log("sẽ kéo:", [(m, cho(a), cho(b)) for m, a, b in ds]); xd.log("xong sẽ là:", cuoi)
    if thu or not ds: return 0
    if man == 4: xd.log("đang trong trận: không xếp"); return 1
    t = phong.Tab(pid, "bluee")
    if not t.ve_sanh(): xd.log("không về được sảnh"); return 1
    cs = xd.cua_so.CuaSo(xd.M.find_wid(pid), xd.M.cmd_file(pid), xd.M.click, pid)
    if not xd.mo_bang(cs): xd.log("không mở được CÁ NHÂN → Vật dụng"); return 1
    a = anh(cs, "bo_truoc"); ok = all(trong(a, cho(k)) == (not o[k]) for k in range(24)); xd.log("ô trống trên màn khớp bộ nhớ:", ok)
    for n, (mon, i, j) in enumerate(ds if ok else ()):
        (x1, y1), (x2, y2) = xd.toa_do(cho(i)), xd.toa_do(cho(j)); cs.keo(x1 + 15, y1 + 14, x2 + 15, y2 + 14); time.sleep(0.6); b = anh(cs, f"bo_{n + 1}_{mon}"); d = khac(a, b); dung = set(d) == {cho(i), cho(j)} and not trong(b, cho(j))
        xd.log(f"kéo {mon} {cho(i)} → {cho(j)}: ô đổi {d}, {'đúng' if dung else 'KHÔNG như dự tính: dừng'}"); a = b
        if not dung: ok = False; break
    cs.bam(*xd.DONG_LAI); time.sleep(0.6); cv2.imwrite(f"{ANH}/sau_dong.png", cs.chup()); xd.log("KẾT QUẢ:", "được" if ok else "HỎNG"); return 0 if ok else 1


def doi_cho(pid, tu, den, thu):
    o = lambda x: ("g", int(x[1:])) if x[0] == "g" else int(x); tu, den = o(tu), o(den); t = phong.Tab(pid, "nick")
    if not t.ve_sanh(): xd.log("không về được sảnh"); return 1
    cs = xd.cua_so.CuaSo(xd.M.find_wid(pid), xd.M.cmd_file(pid), xd.M.click, pid)
    if not xd.mo_bang(cs): xd.log("không mở được CÁ NHÂN → Vật dụng"); return 1
    a = anh(cs, "doi_truoc"); ok = not trong(a, tu); (x1, y1), (x2, y2) = xd.toa_do(tu), xd.toa_do(den); xd.log(f"{tu} ({x1},{y1}) → {den} ({x2},{y2}); ô trống: {[p for p in VI_TRI if trong(a, p)]}")
    if not ok: xd.log("ô TỪ đang trống: không kéo")
    elif not thu: cs.keo(x1 + 15, y1 + 14, x2 + 15, y2 + 14); time.sleep(0.6); b = anh(cs, "doi_sau"); d = khac(a, b); ok = set(d) == {tu, den} and not trong(b, den); xd.log(f"ô đổi {d}: {'đúng' if ok else 'KHÔNG như dự tính'}")
    cs.bam(*xd.DONG_LAI); time.sleep(0.6); cv2.imwrite(f"{ANH}/sau_dong.png", cs.chup()); xd.log("KẾT QUẢ:", "được" if ok else "HỎNG"); return 0 if ok else 1


def tu_tui(pid, mon, o, thu):
    t = phong.Tab(pid, "nick")
    if not t.ve_sanh(): xd.log("không về được sảnh"); return 1
    cs = xd.cua_so.CuaSo(xd.M.find_wid(pid), xd.M.cmd_file(pid), xd.M.click, pid)
    if not xd.mo_bang(cs): xd.log("không mở được CÁ NHÂN → Vật dụng"); return 1
    a = anh(cs, "tui_truoc"); ok = trong(a, o); xd.log("ô trống:", [p for p in VI_TRI if trong(a, p)])
    if not ok: xd.log(f"ô {o} không trống: không kéo")
    c = xd.tim_trong_tui(cs, mon) if ok else None
    if ok and c is None: xd.log(f"không thấy {mon} trong túi"); ok = False
    if ok:
        (x1, y1), (x2, y2) = xd.O_TUI[c[1]], xd.toa_do(o); a = anh(cs, "tui_thay"); xd.log(f"{mon} ở túi trang {c[0] + 1} ô {c[1] + 1} ({x1},{y1}) → ô {o}")
        if not thu:
            cs.keo(x1 + 20, y1 + 20, x2 + 15, y2 + 14); time.sleep(0.6); b = anh(cs, "tui_sau"); d = khac(a, b); ok = d == [o] and not trong(b, o); xd.log(f"ô đổi {d}: {'đúng' if ok else 'KHÔNG như dự tính'}")
    cs.bam(*xd.DONG_LAI); time.sleep(0.6); cv2.imwrite(f"{ANH}/sau_dong.png", cs.chup()); xd.log("KẾT QUẢ:", "được" if ok else "HỎNG"); return 0 if ok else 1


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
    if len(sys.argv) > 4 and sys.argv[2] == "doi": sys.exit(doi_cho(int(sys.argv[1]), sys.argv[3], sys.argv[4], "thu" in sys.argv[5:]))
    if len(sys.argv) > 4 and sys.argv[2] == "tui": sys.exit(tu_tui(int(sys.argv[1]), sys.argv[3], ("g", int(sys.argv[4][1:])) if sys.argv[4][0] == "g" else int(sys.argv[4]), "thu" in sys.argv[5:]))
    if len(sys.argv) > 3 and sys.argv[2] == "bo" and sys.argv[3] in BO: sys.exit(xep_bo(int(sys.argv[1]), sys.argv[3], "thu" in sys.argv[4:]))
    if len(sys.argv) < 3 or sys.argv[2] not in ("doc", "xep", "keo2"): print(__doc__); sys.exit(2)
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
