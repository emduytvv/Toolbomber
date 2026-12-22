"""kiem_t0_lego.py: kiểm / đo LEGO_T0 (16/12/2026, lô tu7l 06:00–06:15; Ban.cap_nhat + Ban.dat_bong; hằng số DAT_TRE, LEGO_LUI, LEGO_GHEP_S). Không chụp, không bấm.
    cd ~/SacNuocAutoClick && CACHE_PB=cache_pb7l_truoc .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_t0_lego.py [giờ-tiền-tố, mặc định 06] [-v] [--tu-kiem]
Cần cache của kiem_phu_bong (bóng thô + nước thô từng khung: `CACHE_PB=cache_pb7l_truoc` trích bằng kiem_phu_bong.lay cho 10 thư mục `20261216_06*_{bluee,hlm36}_tap_boss`; xoá thì trích lại ~45 s / trận).
Mô phỏng RIÊNG Ban (không chạy não): nạp bóng thô từng khung (+ tập ô lego tính lại từ ảnh) + các lần `dat_bong` thật của từng nick (quyet_dinh.txt), bật / tắt LEGO_T0, đo sai số giờ nổ đoán của bóng BLUEE
(nick nào xem cũng được: BLUEE = bóng mình đặt, HLM36 = bóng lego của nick kia): (t0 sớm nhất + NO_SAU) − giờ tia hiện đầu tiên ở ô kề (quả không dây chuyền, tia hiện 3,0–3,6 s sau lần đặt). Âm = đoán nổ SỚM (an toàn); dương = đoán MUỘN (nguy).
--tu-kiem: kiểm đơn vị ghép lần đặt / lùi lego (thoát mã 1 nếu hỏng)."""
import sys, os, re, glob, pickle, statistics as S
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
import cv2
from chung import hang_so  # noqa
from chung.hang_so import GHI, DU_LIEU, NO_SAU
from nao import nguy_hiem as NH
from nhan_dien.nhin_ban import bong_lego, DsBong
CACHE = os.environ.get("CACHE_PB", "cache_phu_bong")
NB = [(0, 1), (0, -1), (1, 0), (-1, 0)]


def dat_that(d):
    return [(float(m[1]), (int(m[2]), int(m[3]))) for l in open(d + "/quyet_dinh.txt") for m in [re.match(r"^(\d+\.\d+) dat_bong \[(\d+), (\d+)\]", l)] if m]


def khung(d):
    f = os.path.join(DU_LIEU, CACHE, os.path.basename(d) + ".pkl")
    kh = [x for x in pickle.load(open(f, "rb")) if not x.get("skip")]
    g = os.path.join(DU_LIEU, CACHE, os.path.basename(d) + ".lego.pkl")
    if os.path.exists(g): lg = pickle.load(open(g, "rb"))
    else:
        lg = {}
        for x in kh:
            for ext in ("jpg", "png"):
                a = cv2.imread(os.path.join(d, f"{x['t']:07.2f}.{ext}"))
                if a is not None: lg[x["t"]] = frozenset(bong_lego(a)); break
        pickle.dump(lg, open(g, "wb"))
    for x in kh: x["lego"] = lg.get(x["t"], frozenset()) & frozenset(x["bong"])
    return kh


def chay_ban(kh, own, bat):
    NH.LEGO_T0 = bat
    ban = NH.Ban(); ban.tam = 2; own = sorted(own); i = 0; out = []
    for x in kh:
        b = DsBong(x["bong"]); b.lego = x["lego"]
        ban.che_nguoi = set(x.get("che", ()))
        ban.cap_nhat(b, x["t"], x["nuoc0"], x["nuoc0"])
        while i < len(own) and own[i][0] <= x["t"] + 1e-6: ban.dat_bong(own[i][1], own[i][0], 2); i += 1
        out.append((x["t"], dict(ban.thay)))
    return out


def do(gio, vb):
    ket = {}
    for db in sorted(glob.glob(os.path.join(GHI, f"20261216_{gio}*_bluee_tap_boss"))):
        dh = db.replace("_bluee_", "_hlm36_"); eb = dat_that(db); eh = dat_that(dh) if os.path.isdir(dh) else []
        for nick, d, own in (("BLUEE", db, eb), ("HLM36", dh, eh)):
            if not os.path.isdir(d): continue
            kh = khung(d)
            for bat in (False, True):
                ss = chay_ban(kh, own, bat)
                for td, c in eb:
                    t0s = set()
                    for t, th in ss:
                        if td - 0.1 <= t <= td + 3.2:
                            for o, t0 in th.items():
                                if abs(o[0] - c[0]) + abs(o[1] - c[1]) <= 1 and abs(t0 - td) < 2.5: t0s.add(round(t0, 2))
                    tno = next((x["t"] for x in kh if x["t"] >= td + 1.5 and any((c[0] + dc, c[1] + dr) in x["nuoc0"] for dc, dr in NB)), None)
                    ket.setdefault((nick, bat), []).append((os.path.basename(d)[9:15], td, c, sorted(t0s), tno))
                    if vb: print(nick, "LEGO_T0" if bat else "tu7l   ", os.path.basename(d)[9:15], f"{td:6.2f}", c, [round(v - td, 2) for v in sorted(t0s)], None if tno is None else round(tno - td, 2))
    NH.LEGO_T0 = True
    print("sai số giờ nổ đoán (s) = t0 sớm nhất + NO_SAU − giờ tia hiện; quả không dây chuyền; âm = đoán sớm (an toàn), dương = muộn (nguy)")
    for nick in ("BLUEE", "HLM36"):
        for bat in (False, True):
            L = ket.get((nick, bat), []); v = sorted(s[0] + NO_SAU - tno for ten, td, c, s, tno in L if s and tno and 3.0 <= tno - td <= 3.6)
            if not v: continue
            khong = sum(1 for ten, td, c, s, tno in L if not s)
            print(f"  {nick} {'LEGO_T0' if bat else 'tu7l   '}: n {len(v)} (không thấy {khong}/{len(L)})  median {S.median(v):+.2f}  p25 {v[len(v)//4]:+.2f}  p75 {v[3*len(v)//4]:+.2f}  p90 {v[int(.9*len(v))]:+.2f}  max {v[-1]:+.2f}   |sai| median {S.median([abs(x) for x in v]):.2f}  muộn > 0,2 s: {sum(1 for x in v if x > 0.2)}")
    return ket


def tu_kiem():
    loi = 0
    def t(ten, ok):
        nonlocal loi
        print(("ok   " if ok else "HỎNG ") + ten); loi += 0 if ok else 1
    NH.LEGO_T0 = True
    def ban_chay(ds, dat=(), lego=(), che=None):
        b = NH.Ban(); b.tam = 2; kq = {}
        for tt, cells in ds:
            bb = DsBong(cells); bb.lego = frozenset(c for c in cells if c in lego)
            b.cap_nhat(bb, tt, (), ())
            for td, o in dat:
                if abs(td - tt) < 1e-6: b.dat_bong(o, td, 2)
        return b
    # 1. dat_bong: t0 = bấm + DAT_TRE
    b = ban_chay([(1.0, [])], dat=[(1.0, (5, 5))])
    t("dat_bong: t0 = bấm + DAT_TRE", abs(b.thay[(5, 5)] - (1.0 + NH.DAT_TRE)) < 1e-6)
    # 2. bóng thấy ở ô KỀ ô vừa đặt (lệch ô) sau 0,6 s: lấy giờ lần đặt, bóng giả ở ô đặt biến mất
    ds = [(1.0, [])] + [(1.6 + 0.15 * k, [(6, 5)]) for k in range(6)]
    b = ban_chay(ds, dat=[(1.0, (5, 5))], lego={(6, 5)})
    t("ghép ô kề: t0 = giờ đặt + DAT_TRE", (6, 5) in b.thay and abs(b.thay[(6, 5)] - (1.0 + NH.DAT_TRE)) < 1e-6)
    t("ghép ô kề: không còn bóng giả ở ô đặt", (5, 5) not in b.thay)
    # 3. lego thấy lần đầu, không có lần đặt: lùi LEGO_LUI
    ds = [(10.0 + 0.15 * k, [(3, 3)]) for k in range(6)]
    b = ban_chay(ds, lego={(3, 3)})
    t("lego không ghép: t0 = thấy đầu − LEGO_LUI", abs(b.thay[(3, 3)] - (10.0 - NH.LEGO_LUI)) < 1e-6)
    b = ban_chay(ds)
    t("bóng thường không lego: t0 = thấy đầu (không lùi)", abs(b.thay[(3, 3)] - 10.0) < 1e-6)
    # 4. lần đặt quá cũ (> LEGO_GHEP_S): không ghép, lego lùi như thường
    ds = [(1.0, [])] + [(3.0 + 0.15 * k, [(6, 5)]) for k in range(6)]
    b = ban_chay(ds, dat=[(1.0, (5, 5))], lego={(6, 5)})
    t("đặt cũ > LEGO_GHEP_S: không ghép", abs(b.thay[(6, 5)] - (3.0 - NH.LEGO_LUI)) < 1e-6)
    # 5. tắt công tắc: như tu7l
    NH.LEGO_T0 = False
    b = ban_chay([(1.0, [])], dat=[(1.0, (5, 5))]); t("LEGO_T0=0: dat_bong t0 = bấm", abs(b.thay[(5, 5)] - 1.0) < 1e-6)
    b = ban_chay([(10.0 + 0.15 * k, [(3, 3)]) for k in range(6)], lego={(3, 3)}); t("LEGO_T0=0: lego t0 = thấy đầu", abs(b.thay[(3, 3)] - 10.0) < 1e-6)
    NH.LEGO_T0 = True
    return loi


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--tu-kiem" in a: sys.exit(1 if tu_kiem() else 0)
    gio = next((x for x in a if not x.startswith("-")), "06")
    do(gio, "-v" in a)
