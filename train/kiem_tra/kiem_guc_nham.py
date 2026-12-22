"""kiem_guc_nham.py: KIỂM chống "gục nhầm" (16/12/2026, lô tu4) KHÔNG DÙNG GAME: ảnh trận đã ghi trong du_lieu/ghi/ (thiếu ảnh thì bỏ qua ca đó).
    ~/SacNuocAutoClick/.venv/bin/python ~/BomberTool/train/kiem_tra/kiem_guc_nham.py
(1) chan_dung.khoc: ảnh lúc còn sống KHÔNG khóc, ảnh sau lúc gục thật (mất dấu cuối lượt) KHÓC - 4 lượt gục thật + 2 lượt sống hết trận;
(2) mu_cat_mep / toi_o (MU_MEP_RONG): ảnh HLM36 031053 (nghiêng mặt ở hàng 0) và BLUEE 030210 (hàng 1) tìm lại được vị trí mình;
(3) NaoNe phát lại: 031053 HLM36 giây 0–12 và 030210 BLUEE giây 0–60 KHÔNG ghi "chet" (trước: gục nhầm lúc 6 s / 53 s), lượt gục thật 030524 HLM36 /
    BLUEE CÓ ghi "chet" bằng chân dung (t_mat = giây mất dấu) trong <= 2 s sau lúc mất dấu;
(4) cham_diem: 031053 HLM36 và 030210 BLUEE bị đánh dấu nghi gục nhầm (nham, diem_moi NA); lượt gục thật / sống hết trận thì không."""
import os, sys, glob, json
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC)
import cv2
from chung import hang_so as hs
from nhan_dien import chan_dung, nhin_ban as nb
from nao.nao import NaoNe

GHI = os.path.join(GOC, "du_lieu", "ghi")
LOI = []
def kt(ok, mo_ta):
    print(("  ĐẠT  " if ok else "  HỎNG ") + mo_ta, flush=True)
    if not ok: LOI.append(mo_ta)


def anh(thu):
    d = os.path.join(GHI, thu)
    fs = sorted(glob.glob(d + "/0*.jpg") + glob.glob(d + "/0*.png"), key=lambda x: os.path.basename(x)[:-4])
    return [(float(os.path.basename(f)[:-4]), f) for f in fs]


def gan(ds, t):
    return min(ds, key=lambda x: abs(x[0] - t))


def phat(thu, t_toi, bat_dau=0.0):
    """NaoNe chạy trên ảnh tới giây t_toi; trả [(giây, dòng JSON chet)] + [log]"""
    nao = NaoNe(thu, False); chet = []; log = []
    for t, f in anh(thu):
        if t > t_toi: break
        a = cv2.imread(f)
        if a is None: continue
        v = nao.buoc(a, t)
        for s in v.dong:
            if s.startswith("{") and '"chet"' in s: chet.append((t, json.loads(s)))
        for s in v.log: log.append((t, s))
    return chet, log


def main():
    print("(1) chân dung khóc / sống")
    ca = [("20261216_030524_hlm36_tap_boss", 80.7), ("20261216_030738_hlm36_tap_boss", 123.4), ("20261216_031053_hlm36_tap_boss", 138.4),
          ("20261216_030524_bluee_tap_boss", 119.9), ("20261216_031407_bluee_tap_boss", 135.2), ("20261216_031407_hlm36_tap_boss", 59.7)]
    for thu, t_guc in ca:
        ds = anh(thu)
        if not ds: print("  (thiếu ảnh)", thu); continue
        h = chan_dung.hang_cua(thu)
        song = [f for t, f in ds if 5 < t < t_guc - 0.5][::25]
        chet = [f for t, f in ds if t > t_guc + 1.5][::25]
        ks = [chan_dung.khoc(cv2.imread(f), *h) for f in song]
        kc = [chan_dung.khoc(cv2.imread(f), *h) for f in chet]
        kt(song and not any(ks), f"{thu[9:15]} {thu[16:21]}: {len(song)} ảnh còn sống không khóc")
        kt(chet and all(kc), f"{thu[9:15]} {thu[16:21]}: {len(chet)} ảnh sau gục ({t_guc:.0f}s) đều khóc")
    for thu in ("20261216_030738_bluee_tap_boss", "20261216_031053_bluee_tap_boss", "20261216_030210_hlm36_tap_boss"):
        ds = anh(thu)
        if not ds: continue
        h = chan_dung.hang_cua(thu)
        ks = [chan_dung.khoc(cv2.imread(f), *h) for t, f in ds[::12]]
        kt(not any(ks), f"{thu[9:15]} {thu[16:21]}: sống hết trận, {len(ks)} ảnh không khóc")

    print("(2) mu_cat_mep / toi_o")
    for thu, ts in (("20261216_031053_hlm36_tap_boss", (5.47, 6.10, 6.34)), ("20261216_030210_bluee_tap_boss", (47.72, 48.33, 51.6))):
        ds = anh(thu)
        if not ds: print("  (thiếu ảnh)", thu); continue
        for t in ts:
            tt, f = gan(ds, t); p = nb.toi_o(cv2.imread(f))
            kt(p is not None and p[1] < 2.0, f"{thu[9:15]} {thu[16:21]} {tt:.2f}s toi_o = {None if p is None else (round(float(p[0]), 2), round(float(p[1]), 2))}")

    print("(3) NaoNe phát lại")
    for thu, t_toi in (("20261216_031053_hlm36_tap_boss", 12.0), ("20261216_030210_bluee_tap_boss", 60.0)):
        if not anh(thu): print("  (thiếu ảnh)", thu); continue
        chet, log = phat(thu, t_toi)
        kt(not chet, f"{thu[9:15]} {thu[16:21]} tới {t_toi:.0f}s: không ghi chet ({len(chet)} lần)")
    for thu, t_mat, t_toi in (("20261216_030524_hlm36_tap_boss", 80.7, 90.0), ("20261216_030524_bluee_tap_boss", 119.9, 130.0)):
        if not anh(thu): print("  (thiếu ảnh)", thu); continue
        chet, log = phat(thu, t_toi)
        ok = bool(chet) and chet[0][1].get("bang") == "chan_dung" and abs(chet[0][1].get("t_mat", -9) - t_mat) < 1.0 and chet[0][0] - t_mat <= 2.0
        kt(ok, f"{thu[9:15]} {thu[16:21]} gục thật {t_mat}s: " + (f"chet lúc {chet[0][0]:.2f}s {chet[0][1]}" if chet else "KHÔNG ghi chet"))

    print("(4) cham_diem: nghi gục nhầm")
    from cong_cu import cham_diem as cd
    for thu, mong in (("20261216_031053_hlm36_tap_boss", True), ("20261216_030210_bluee_tap_boss", True), ("20261216_030524_hlm36_tap_boss", False),
                      ("20261216_030738_bluee_tap_boss", False), ("20261216_030210_hlm36_tap_boss", False)):
        f = os.path.join(GHI, thu, "quyet_dinh.txt")
        if not os.path.exists(f): print("  (thiếu)", thu); continue
        kq = cd.cham(f)
        kt(bool(kq.get("nham")) == mong and (not mong or kq.get("diem_moi") == "NA"), f"{thu[9:15]} {thu[16:21]}: nham={kq.get('nham')} diem_moi={kq.get('diem_moi')} (mong nham={mong})")
    print("HỎNG %d" % len(LOI) if LOI else "TẤT CẢ ĐẠT")
    return 1 if LOI else 0


if __name__ == "__main__":
    sys.exit(main())
