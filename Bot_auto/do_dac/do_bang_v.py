"""ĐO BẢNG V + Ô CTRL trong trận (19/12/2026). CHỈ ĐỌC bộ nhớ; phím gửi thẳng vào PID. Phòng: 1 máy Rất dễ.

    python do_dac/do_bang_v.py PID THU_MUC lo_xo    bóng nổ lúc đang bay: có dính không
    python do_dac/do_bang_v.py PID THU_MUC       V -> mũi tên -> Ctrl (chọn + dùng) cho Khoan, Radar; Lò xo qua bóng / thùng; Khiên Plus; Bẫy chuột, Keo, Vỏ chuối, Bóng tàng hình, Khiên đội
Mỗi bước: ảnh cửa sổ + vùng nhớ tĩnh 0x7b0000-0x7c8000 (so khác biệt để tìm cờ bảng mở / con trỏ) + nhật ký giờ đổi của món ô Ctrl, số món, vị trí.
"""
import json, os, struct, sys, threading, time
import cv2
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from doc_game import DocGame
from phim import Phim, TRAI, PHAI, XUONG, LEN, CTRL
from phong_do import PhongDo, M
V, ENTER = 9, 36
VUNG = (0x7b0000, 0x7c8000)


X_MAU = cv2.imread(os.path.join(D, "..", "..", "train", "mau", "v_x.png"))


def nhan_bang(a):
    """bảng V đang mở? khớp ô X giữa bảng"""
    return float(cv2.matchTemplate(a[40:600, 10:630], X_MAU, cv2.TM_CCOEFF_NORMED).max()) > 0.7


def main(pid, ra, kieu_do="bang"):
    os.makedirs(ra, exist_ok=True); os.environ["NHAN_VAT"] = "sieu_lucy,sieu_thien_su"; ph = PhongDo(pid, "hlm36")
    if not ph.dung(1, "rat_de", moi=ph.trong_phong()): print("dựng phòng hỏng"); return 1
    nk = []; ghi = lambda *a: (nk.append((round(time.perf_counter(), 4), *a)), print(*a, flush=True)); p = Phim(pid, ghi=lambda t, ma, x: nk.append((round(t, 4), "PHIM", ma, x)))
    try:
        if not ph.vao_tran(p): print("không vào được trận"); return 1
        g = DocGame(pid); ten = []; cu = {}; st = {}; so = [0]

        def doc():
            """đọc 1 lượt, ghi mọi thay đổi"""
            s = g.doc(); e = g.doc_nhieu([(g.goc + 0x7b5804, 8)])[0]
            if s is None or not e: return None
            m = next((n for n in s["nguoi"] if n["minh"]), None); t = s["t"]; ct = struct.unpack("<2i", e); k = {"ctrl": tuple(ten[i] if 0 <= i < len(ten) else i for i in ct), "man": s["man"], "chay": s["gio"] > 0.05, "dem": s["het_dem"][1], "radar_ms": bool(m and m["radar"] > 0)}
            if t - st.get("tt", 0) > 0.03: st["tt"] = t; st["tui"] = g.tui()
            k["tui"] = {a: b for a, b in st["tui"].items() if b}
            if m: st["m"] = m
            for a, b in k.items():
                if cu.get(a) != b: nk.append((round(t, 4), "DOI", a, b)); (a != "tui" or not cu.get("tui")) and print(f"  [{s['gio']:.2f}] {a} = {b}", flush=True); cu[a] = b
            st["s"] = s; return s

        def cho(dk, het):
            z = time.perf_counter() + het
            while time.perf_counter() < z:
                s = doc()
                if s and dk(s): return s
                time.sleep(0.002)

        def moc(ten_):
            so[0] += 1; f = f"{ra}/{so[0]:02d}_{ten_}"; b = g.doc_nhieu([(g.goc + VUNG[0], VUNG[1] - VUNG[0])])[0]; open(f + ".bin", "wb").write(b or b""); a = M.grab_raw(M.find_wid(pid)); a is not None and cv2.imwrite(f + ".png", a); ghi("MOC", so[0], ten_, round(st["s"]["gio"], 2))

        def bam(ma, giu=0.05, sau=0.12): p.bam(ma, giu); cho(lambda s: False, sau)
        q = g.doc_nhieu([(g.goc + 0x7b5b18, 39 * 8)])[0]
        for a in struct.unpack("<39Q", q): b = g.doc_nhieu([(a, 24)])[0] if a > 0x10000 else None; ten.append(b.split(b"\0")[0].decode("ascii", "replace") if b else "?")
        ghi("ten", ten); s = cho(lambda s: s["man"] == 4 and s["nguoi"], 20); ghi("vao tran", s and s["gio"]); cho(lambda s: False, 0.3); ghi("o_do", g.o_do()); moc("truoc")
        # lúc đếm ngược: V KHÔNG mở bảng, Enter khi bảng chưa mở thì MỞ Ô CHAT (đo 19/12) -> đợi trận chạy
        cho(lambda s: s["gio"] > 0.12, 8)
        BUOC = {"drill": (-2, -2), "autoshield": (-1, -2), "tshield": (-2, -1), "radar": (-1, -1), "glue": (1, -2), "trap": (2, -2), "hbomb": (1, -1), "banana": (2, -1), "scanner": (-1, 1)}
        VEC = {PHAI: (1, 0), TRAI: (-1, 0), LEN: (0, -1), XUONG: (0, 1)}
        def o(): m = st["m"]; return int(m["x"] // 40), int(m["y"] // 40)
        def luoi(c, r): return st["s"]["luoi"][r * 15 + c] if 0 <= c < 15 and 0 <= r < 13 and st["s"]["luoi"] else "1"
        def co_bong(c, r): return any((b[1], b[2]) == (c, r) for b in st["s"]["bong"])
        def quay(h, t=0.06): p.huong(h); cho(lambda s: False, t); p.huong(None); cho(lambda s: False, 0.03)
        def bang(mon, g1=0.025, g2=0.02):
            """V -> mũi tên -> Ctrl (chọn + dùng), không Enter"""
            t0 = time.perf_counter(); ghi("BANG", mon); bam(V, 0.04, 0.03); dx, dy = BUOC[mon]
            for k, n in ((TRAI if dx < 0 else PHAI, abs(dx)), (LEN if dy < 0 else XUONG, abs(dy))):
                for _ in range(n): bam(k, g1, g2)
            bam(CTRL, 0.04, 0.02); ghi("BANG xong", mon, round(time.perf_counter() - t0, 3)); cho(lambda s: False, 0.15)
        def sang(h):
            """đi 1 ô theo h tới tâm ô"""
            c, r = o(); dc, dr = VEC[h]; x, y = (c + dc) * 40 + 20, (r + dr) * 40 + 20; p.huong(h); cho(lambda s: abs(st["m"]["x"] - x) + abs(st["m"]["y"] - y) < 7, 0.6); p.huong(None); cho(lambda s: False, 0.03)
        def theo(ten_, giay):
            """ghi vị trí + byte nhảy từng mẫu"""
            vet = []; t0 = time.perf_counter()
            while time.perf_counter() - t0 < giay:
                s = doc()
                if s:
                    k = next(i for i, n in enumerate(s["nguoi"]) if n["minh"]); e = s["tho"]["nguoi"][k]; m = s["nguoi"][k]; v = (round(m["x"], 1), round(m["y"], 1), round(m["x2"], 1), round(m["y2"], 1), *struct.unpack_from("<2f", e, 0x88), m["khien"], m["khien_ms"], m["nhot"])
                    if not vet or vet[-1][1:] != v: vet.append((round(s["t"] - t0, 3), *v))
                time.sleep(0.002)
            nk.append((round(t0, 4), "VET", ten_, vet)); return vet
        if kieu_do == "lo_xo":                                                # bóng nổ đúng lúc mình đang bay trên nó: dính ngay lúc nổ hay chỉ lúc đáp?
            NG = {PHAI: TRAI, TRAI: PHAI, LEN: XUONG, XUONG: LEN}
            for lan, truoc in enumerate((0.15, 0.22, 0.12)):
                cho(lambda s: not st["m"]["nhot"] and not st["m"]["khien"] and not s["tia"] and not st["m"]["bat_tu"], 12); c, r = o()
                h = next((h for h in VEC if luoi(c + VEC[h][0], r + VEC[h][1]) == "0" and luoi(c - VEC[h][0], r - VEC[h][1]) == "0"), None)
                if h is None: h0 = next((h for h in VEC if luoi(c + VEC[h][0], r + VEC[h][1]) == "0"), None); ghi("đổi ô", o()); h0 and sang(h0); c, r = o(); h = next((h for h in VEC if luoi(c + VEC[h][0], r + VEC[h][1]) == "0" and luoi(c - VEC[h][0], r - VEC[h][1]) == "0"), None)
                if h is None: ghi("không có 3 ô trống thẳng hàng"); break
                p.bam(49, 0.05); s = cho(lambda s: co_bong(c, r), 0.4); t_b = time.perf_counter(); ghi("bong", (c, r), bool(s)); sang(h); quay(NG[h], 0.05); ghi("dung", o())
                cho(lambda s: False, max(0.0, 2.975 - truoc - (time.perf_counter() - t_b))); t_bam = time.perf_counter(); p.bam(18, 0.05); v = theo(f"nhay_{truoc}", 1.1); no = t_b + 2.975 - (t_bam + 0.055)
                dinh = next(((z[0], z[1:5]) for z in v if z[7] or z[9]), None); ghi("LAN", lan, "no sau bam", round(no + 0.055, 3), "| dinh (giay ke tu khi theo doi, vi tri)", dinh, "| nhay", [z[0] for z in v if z[5] > 0][:1], [z[0] for z in v if z[5] > 0][-1:], "dap", o())
            ghi("xong"); return 0
        h = next((h for h in VEC if luoi(o()[0] + VEC[h][0], o()[1] + VEC[h][1]) == "2"), None); quay(h); bang("drill"); bam(CTRL, 0.04, 0.2); bang("radar", 0.02, 0.015); moc("sau_radar")
        # Lò xo qua bóng: đặt bóng, sang ô kề, quay lại, nhảy
        h = next((h for h in VEC if luoi(o()[0] + VEC[h][0], o()[1] + VEC[h][1]) == "0"), None); ghi("o", o(), "huong trong", h)
        if h:
            nguoc = {PHAI: TRAI, TRAI: PHAI, LEN: XUONG, XUONG: LEN}[h]; t_dat = time.perf_counter(); p.bam(49, 0.05); cho(lambda s: False, 0.1); sang(h); quay(nguoc, 0.05); ghi("dung o", o(), "nhay qua bong"); p.bam(18, 0.05); theo("lo_xo_bong", 0.9); ghi("dap o", o()); moc("nhay_bong")
            cho(lambda s: False, max(0, 2.35 - (time.perf_counter() - t_dat))); p.bam(19, 0.05); theo("khien_plus", 2.2); ghi("sau no", o(), st["m"]["nhot"])
        cho(lambda s: False, 1.0)
        # Lò xo qua thùng: kề thùng mà ô sau thùng trống / không trống
        for _ in range(2):
            c, r = o(); ds = [(luoi(c + 2 * VEC[h][0], r + 2 * VEC[h][1]), h) for h in VEC if luoi(c + VEC[h][0], r + VEC[h][1]) == "2"]; ds.sort()
            if not ds: break
            kieu, h = ds[0]; quay(h, 0.05); ghi("lo xo qua thung, o sau la", kieu, "tu", o()); p.bam(18, 0.05); theo("lo_xo_thung", 0.9); ghi("dap o", o()); moc("nhay_thung")
            if o() != (c, r): break
        c, r = o(); ghi("bay tai", o(), "trai/phai", luoi(c - 1, r), luoi(c + 1, r), "tren/duoi", luoi(c, r - 1), luoi(c, r + 1)); bang("trap"); moc("bay1"); ghi("bay", [e[:32].hex() for e in st["s"]["tho"]["bay"]])
        h = next((h for h in VEC if luoi(c + VEC[h][0], r + VEC[h][1]) == "0" and not co_bong(c + VEC[h][0], r + VEC[h][1])), None)
        if h: sang(h); c, r = o(); ghi("bay tai", o(), "trai/phai", luoi(c - 1, r), luoi(c + 1, r), "tren/duoi", luoi(c, r - 1), luoi(c, r + 1)); bang("trap"); moc("bay2"); ghi("bay", [e[:32].hex() for e in st["s"]["tho"]["bay"]])
        for mon in ("glue", "banana", "hbomb", "tshield"): bang(mon); ghi("bay", [e[:32].hex() for e in st["s"]["tho"]["bay"]], "khien_ms", st["m"]["khien_ms"], "hu", st["m"]["hu"])
        moc("cuoi"); ghi("xong")
    finally:
        p.nha_het(); p.dong(); json.dump(nk, open(f"{ra}/nhat_ky.json", "w"), ensure_ascii=False)
        try: g.dong()
        except Exception: pass
    return 0


if __name__ == "__main__": sys.exit(main(int(sys.argv[1]), *sys.argv[2:4]))
