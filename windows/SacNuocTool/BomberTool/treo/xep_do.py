"""Kiểm và tự xếp ô vật phẩm 1–8 theo kiểu treo (CÁ NHÂN → VẬT PHẨM → Vật dụng, kéo thả).

    .venv/bin/python treo/xep_do.py PID bot2000|bot800|darkhero|tap_ne  # xếp
    .venv/bin/python treo/xep_do.py PID bot2000|bot800|darkhero|tap_ne --thu    # chỉ mở bảng, đọc ô, in ra; không kéo

Kiểu có GOC (Dark Hero): thêm món AUTO phải nằm ở một ô góc (không số) bất kỳ trong 24 ô mang theo.

Ô có số 1–6 ở màn này = phím 1–6 trong trận (TUI_DO.md). Kéo một món vào ô số: hai món đổi chỗ cho nhau.
Món chưa nằm trong 24 ô mang theo (chỉ có trong túi hoặc chưa có) thì báo thiếu (chưa tự lấy từ túi).
Cần game mở bằng ~/BomberTool/dylib/mo_game.sh (dylib có lệnh "keo"). Không bao giờ bấm XÓA.
Cửa sổ 1200×932 (15/12/2026): chụp thu về 800×632, bấm / kéo thả nhân toạ độ 1,5, qua dylib/cua_so.py (CuaSo): toạ độ,
mẫu ở treo/mau/ vẫn đo ở 800. Sau mỗi cú bấm con trỏ game được dời lên góc trời (tắt chú thích / con trỏ to che ô).
"""
import sys, os, time, glob
_GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # thư mục chứa BomberTool + SacNuocAutoClick
_TMP = __import__("tempfile").gettempdir()  # thay /tmp của Mac
import cv2, numpy as np
sys.path.insert(0, os.path.join(_GOC, "SacNuocAutoClick"))
sys.path.insert(0, os.path.join(_GOC, "BomberTool/dylib"))
import macro as M
import chuot
import cua_so

D = os.path.dirname(os.path.abspath(__file__))
# cách xếp của từng kiểu treo: ô số -> món (tên mẫu ở treo/mau/do/)
KIEU = {
    "bot2000": {1: "bong_dieu_khien", 2: "dinh", 3: "khien_tu_dong_doi", 4: "khien_tu_dong", 5: "khien", 6: "khien_plus"},
    "bot800": {1: "khoan", 2: "lo_xo", 3: "dinh", 5: "nhan_sam"},
    # Dark Hero (người dùng chốt 15/12/2026; ô 4 Kim thay Kim Plus: Kim Plus không dùng được trong trận)
    "darkhero": {1: "radar", 2: "khien_plus", 3: "khien", 4: "kim", 5: "dinh", 6: "bong_dieu_khien", 7: "khien_doi",
                 8: "nhan_sam"},
    # tập né (người dùng chốt 16/12/2026): như darkhero nhưng ô 5 = Khiên tự động, 6 = Khiên tự động đôi (đọc SỐ LƯỢNG ở thanh
    # vật phẩm trong trận: số giảm = vừa ăn dame); Đinh + Bóng điều khiển về ô góc
    "tap_ne": {1: "radar", 2: "khien_plus", 3: "khien", 4: "kim", 5: "khien_tu_dong", 6: "khien_tu_dong_doi", 7: "khien_doi",
               8: "nhan_sam"},
}
# món AUTO chỉ cần nằm trong 24 ô mang theo: đặt ở ô góc (không số) nào cũng được
# BOT 800 (người dùng chốt 16/12/2026): thêm Khiên tự động ở ô góc (khiên bị động dự phòng, trận nào cũng tốn)
GOC = {"darkhero": ["khien_tu_dong", "khien_tu_dong_doi"], "tap_ne": ["dinh", "bong_dieu_khien"], "bot800": ["khien_tu_dong"]}
TEN = {"bong_dieu_khien": "Bóng điều khiển", "dinh": "Đinh bẫy", "khien_tu_dong_doi": "Khiên tự động đôi",
       "khien_tu_dong": "Khiên tự động", "khien": "Khiên", "khien_plus": "Khiên Plus", "lo_xo": "Lò xo",
       "khoan": "Khoan", "nhan_sam": "Nhân sâm", "radar": "Radar", "kim_plus": "Kim Plus", "kim": "Kim", "kim": "Kim", "khien_doi": "Khiên đội"}
# 24 ô mang theo (cửa sổ 800×632, dò khung xám 15/12/2026): góc trên-trái khung, mỗi ô 31×29.
# 8 ô số + 4 cụm 2×2 ở 4 góc. Biểu tượng ở ô số có chữ số đè góc trên-trái -> mẫu chỉ lấy phần dưới-phải lòng ô.
O_SO = {5: (570, 173), 1: (570, 208), 6: (451, 268), 2: (490, 268), 4: (650, 268), 8: (689, 268), 3: (570, 328), 7: (570, 363)}
O_GOC = [(455, 177), (494, 177), (455, 211), (494, 211), (646, 177), (685, 177), (646, 211), (685, 211),
         (455, 325), (494, 325), (455, 359), (494, 359), (646, 325), (685, 325), (646, 359), (685, 359)]
# túi đồ bên dưới (Vật dụng): 8 ô / trang (góc trên-trái, mỗi ô 67×56), 5 trang; mẫu ở treo/mau/tui/
O_TUI = [(443, 415), (515, 415), (587, 415), (659, 415), (443, 474), (515, 474), (587, 474), (659, 474)]
TRANG_TUI = [(488, 541), (524, 541), (558, 541), (592, 541), (626, 541)]
MAU_TUI = {os.path.basename(f)[:-4]: cv2.imread(f) for f in glob.glob(f"{D}/mau/tui/*.png")}
CA_NHAN, VAT_DUNG, DONG_LAI, CHO_TRONG = (660, 615), (497, 137), (306, 553), (765, 300)
MAU = {}  # tên món -> [mẫu]; file "ten.png" hoặc "ten__goc.png" / "ten__so.png" (ô số và ô góc vẽ hơi khác)
for _f in glob.glob(f"{D}/mau/do/*.png"): MAU.setdefault(os.path.basename(_f)[:-4].split("__")[0], []).append(cv2.imread(_f))


def mau_o(a, x, y): return a[y + 9:y + 27, x + 9:x + 29]   # phần dưới-phải lòng ô: lưu làm mẫu


KHOA = cv2.imread(f"{D}/mau/o_goc_khoa.png").astype(np.int16)  # ô góc bị khoá (nick chưa mở bằng "Slot mở rộng")


def o_khoa(a, p):
    """Ô góc p bị khoá: nền xanh có hoa văn, không phải ô xám (HLM36 15/12/2026: cả 16 ô góc khoá, khớp lệch 0)."""
    x, y = toa_do(p); return float(np.abs(mau_o(a, x, y).astype(np.int16) - KHOA).mean()) < 10


def o_trong(a, p):
    """Ô p trống (lòng ô xám phẳng: độ lệch màu ~3; ô có món ≥ 20)."""
    x, y = toa_do(p); return float(mau_o(a, x, y).std()) < 15


def diem(a, x, y):
    r = a[y + 6:y + 30, x + 6:x + 32]
    return {n: max(float(cv2.matchTemplate(r, t, cv2.TM_CCOEFF_NORMED).max()) for t in ts) for n, ts in MAU.items()}


def log(*a): print(time.strftime("%H:%M:%S"), "[xếp đồ]", *a, flush=True)


def doc_o(a):
    """{vị trí: tên món hoặc None}; vị trí là số ô (1–8) hoặc ("g", i) cho ô góc."""
    out = {}
    for k, (x, y) in list(O_SO.items()) + [(("g", i), p) for i, p in enumerate(O_GOC)]:
        sc = diem(a, x, y)
        b = max(sc, key=sc.get)
        out[k] = b if sc[b] > 0.8 else None
    return out


def lat_trang(cs, x, y):
    """Bấm số trang túi, chờ vùng túi đổi rồi đứng yên 2 khung (game vẽ chậm: đọc ngay là ra trang cũ, thấy
    15/12/2026). Trang bấm trùng trang đang mở thì không đổi: chờ tối đa 1,2 s."""
    vung = lambda a: a[415:530, 443:726].astype(np.int16)
    truoc = vung(cs.chup()); cs.bam(x, y)
    end = time.perf_counter() + 1.2; doi = False; cu = truoc
    while time.perf_counter() < end:
        time.sleep(0.08); a = cs.chup(); v = vung(a)
        if not doi: doi = float(np.abs(v - truoc).mean()) > 3
        elif float(np.abs(v - cu).mean()) < 1: return a
        cu = v
    return cs.chup()


def tim_trong_tui(cs, mon):
    """Lật túi từng trang tìm món (mẫu tui/<mon>.png). Trả (trang, ô) và để túi ở trang đó; không thấy -> None."""
    t = MAU_TUI.get(mon)
    if t is None: return None
    for tr, (x, y) in enumerate(TRANG_TUI):
        a = lat_trang(cs, x, y)
        for c, (cx, cy) in enumerate(O_TUI):
            if float(cv2.matchTemplate(a[cy + 4:cy + 44, cx:cx + 40], t, cv2.TM_CCOEFF_NORMED).max()) > 0.85: return tr, c
    return None


def toa_do(k): return O_SO[k] if isinstance(k, int) else O_GOC[k[1]]   # góc trên-trái khung ô (kéo vào giữa ô: +15, +14)


def mo_bang(cs):
    """Mở CÁ NHÂN → Vật dụng (đang mở sẵn thì thôi). True nếu thấy các ô (đọc được ít nhất 1 món)."""
    a = cs.chup()
    if a is not None and any(doc_o(a).values()): return True
    cs.bam(*CA_NHAN); time.sleep(1.2)
    cs.bam(*VAT_DUNG); time.sleep(0.6)
    cs.bam(*CHO_TRONG); time.sleep(0.3)  # dời chuột khỏi các ô để tắt chú thích
    a = cs.chup()
    return a is not None and any(doc_o(a).values())


def hoc(a, ten, p, lon=False):
    """Học mẫu mới: lưu ảnh ô p làm mẫu của món ten. Chỉ học khi ảnh ô KHÔNG giống món nào khác và ô không trống:
    15/12/2026 cú kéo chưa kịp đổi chỗ, tool lưu ảnh Đinh bẫy làm mẫu "Lò xo ở ô số" và "Khiên tự động đôi ở ô góc"
    -> lần sau nhận Đinh thành món khác, xếp sai ô (mẫu sai cất ở mau/do_sai_20261215/)."""
    x, y = toa_do(p); m = mau_o(a, x, y); loai = "so" if isinstance(p, int) else "goc"
    giong = {n: v for n, v in diem(a, x, y).items() if n != ten and v > 0.8}  # = ngưỡng nhận món của doc_o
    if giong or float(m.std()) < 15:
        log(f"  KHÔNG học mẫu {TEN.get(ten, ten)} ở ô {p}: " + (f"ảnh giống {', '.join(TEN.get(n, n) for n in giong)}"
            if giong else "ô trống") + " (cú kéo chưa ăn?) - đọc lại ở vòng sau")
        return False
    # cửa sổ 1200: ảnh đã thu về 800 nhưng nhoè khác ảnh gốc -> lưu mẫu riêng "__1200" (không đè mẫu đo ở 800; MAU gộp theo tên món)
    f = f"{D}/mau/do/{ten}__{loai}{'__1200' if lon else ''}.png"; cv2.imwrite(f, m); MAU.setdefault(ten, []).append(cv2.imread(f))
    log(f"  học mẫu mới: {TEN.get(ten, ten)} ở ô {loai}")
    return True


thieu_cuoi = []  # món thiếu ở lần xep() gần nhất: rỗng mà xep() trả False = hỏng vì màn lạ (thử lại được), không vì thiếu đồ


def xep(pid, kieu, thu=False):
    global thieu_cuoi
    thieu_cuoi = []
    wid, cmd = M.find_wid(pid), M.cmd_file(pid)
    if os.path.exists(f"{_TMP}/sacnuoc_autoclick_{pid}"): M.ONCE.add(cmd)
    cs = cua_so.CuaSo(wid, cmd, M.click, pid)   # chụp về 800×632, bấm / kéo theo toạ độ 800 (cả cửa sổ 1200×932)
    if not mo_bang(cs): log("không mở được bảng CÁ NHÂN → Vật dụng"); return False
    can = KIEU[kieu]; goc = list(GOC.get(kieu, [])); thieu = []
    for lan in range(len(can) + len(goc) + 4):
        cs.bam(*CHO_TRONG); time.sleep(0.3)  # dời chuột khỏi ô (chú thích che ô), chờ game vẽ xong
        o = doc_o(cs.chup())
        for _ in range(3):  # đọc 2 lần khớp nhau mới tin
            time.sleep(0.15); o2 = doc_o(cs.chup())
            if o2 == o: break
            o = o2
        log("ô 1–8: " + ", ".join(f"{k}={TEN.get(o[k], '-') if o[k] else 'trống'}" for k in range(1, 9)))
        if goc: log("ô góc: " + ", ".join(f"{TEN[m]} ở góc {p[1]}" for p, m in o.items() if not isinstance(p, int) and m in goc))
        sai = [(k, mon) for k, mon in can.items() if o[k] != mon]
        sai_goc = [m for m in goc if not any(v == m for p, v in o.items() if not isinstance(p, int))]
        if not sai and not sai_goc: log(f"ô đã đúng kiểu {kieu}"); break
        if thu:
            log("cần xếp: " + ", ".join([f"ô {k} ← {TEN[m]}" for k, m in sai] + [f"ô góc ← {TEN[m]}" for m in sai_goc])); break
        if not sai:  # ô số đã đúng: đưa món AUTO vào một ô góc
            mon = sai_goc[0]; can_het = set(can.values()) | set(goc)
            # ô góc đích: ưu tiên ô trống, không có thì ô góc chứa món kiểu này không cần
            a = cs.chup(); goc_o = [("g", i) for i in range(len(O_GOC)) if not o_khoa(a, ("g", i))]
            if not goc_o:
                log("CẢ 16 ô góc đều bị KHOÁ (nick chưa mở bằng \"Slot mở rộng\", shop trang 04, 9.000 vàng; tool không tự mua): "
                    "không đặt được " + ", ".join(TEN[m] for m in goc))
                thieu += goc; goc = []; continue
            dich = next((p for p in goc_o if o_trong(a, p)), None) or next((p for p in goc_o if o[p] not in can_het), None)
            if dich is None: thieu.append(mon); log(f"không còn ô góc nào để đặt {TEN[mon]}"); goc.remove(mon); continue
            tu = next((p for p, v in o.items() if v == mon and isinstance(p, int)), None)
            if tu is not None:
                (x1, y1) = toa_do(tu); log(f"kéo {TEN[mon]} từ ô {tu} vào ô góc {dich[1]}")
            else:
                tt = tim_trong_tui(cs, mon)
                if tt is None:
                    thieu.append(mon); log(f"thiếu {TEN[mon]}: không có trong ô mang theo lẫn túi (chưa mua?)"); goc.remove(mon); continue
                cx, cy = O_TUI[tt[1]]; x1, y1 = cx + 33 - 15, cy + 28 - 14
                log(f"kéo {TEN[mon]} từ túi (trang {tt[0] + 1}, ô {tt[1] + 1}) vào ô góc {dich[1]}")
            x2, y2 = toa_do(dich)
            cs.keo(x1 + 15, y1 + 14, x2 + 15, y2 + 14); cs.bam(*CHO_TRONG); time.sleep(0.4)
            a = cs.chup()
            if doc_o(a).get(dich) != mon: hoc(a, mon, dich, cs.lon)
            continue
        k, mon = sai[0]
        tu = next((p for p, v in o.items() if v == mon and not (isinstance(p, int) and can.get(p) == mon)), None)
        if tu is None:  # không có trong 24 ô mang theo: tìm trong túi, thấy thì kéo thẳng từ túi vào ô số
            tt = tim_trong_tui(cs, mon)
            if tt is None:
                thieu.append(mon); log(f"thiếu {TEN[mon]}: không có trong ô mang theo lẫn túi (chưa mua?)")
                can = {a: b for a, b in can.items() if b != mon}; continue
            (cx, cy), (x2, y2) = O_TUI[tt[1]], O_SO[k]
            log(f"kéo {TEN[mon]} từ túi (trang {tt[0] + 1}, ô {tt[1] + 1}) vào ô {k}")
            cs.keo(cx + 33, cy + 28, x2 + 15, y2 + 14); cs.bam(*CHO_TRONG); time.sleep(0.4)
            a = cs.chup()
            if doc_o(a).get(k) != mon: hoc(a, mon, k, cs.lon)  # chưa có mẫu ô số của món này: học từ ô vừa kéo vào
            continue
        log(f"kéo {TEN[mon]} từ ô {tu} vào ô {k}")
        cu = o[k]  # món đang ở ô k: sau khi kéo nó sang ô tu
        (x1, y1), (x2, y2) = toa_do(tu), toa_do(k)
        cs.keo(x1 + 15, y1 + 14, x2 + 15, y2 + 14); cs.bam(*CHO_TRONG); time.sleep(0.4)
        a = cs.chup(); o2 = doc_o(a)
        # tự học mẫu: món đổi chỗ sang loại ô chưa có mẫu thì không nhận ra -> lưu ảnh ô đó làm mẫu mới
        for ten, p in ((mon, k), (cu, tu)):
            if ten and o2.get(p) != ten: hoc(a, ten, p, cs.lon)
    cs.bam(*DONG_LAI); time.sleep(0.5)
    if thieu: log("THIẾU (chưa mang theo / chưa có): " + ", ".join(TEN[m] for m in thieu))
    thieu_cuoi = thieu
    return not thieu


if __name__ == "__main__":
    ok = xep(int(sys.argv[1]), sys.argv[2], "--thu" in sys.argv)
    sys.exit(0 if ok else 1)
