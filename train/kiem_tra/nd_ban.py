"""nd_ban.py: ĐO nhận diện BÀN (ô sàn / khối) trên KHO ẢNH ĐÃ GHI (16/12/2026). Không chụp, không bấm, chỉ đọc ảnh + quyet_dinh.txt.

    .venv/bin/python train/kiem_tra/nd_ban.py tinh  [--map tc15|xk3|all] [--n 40] [--tmax 5] [--thu_vien] [-v]   # ĐỘ ĐÚNG theo bố cục đầu trận (nhãn tay xk3 + BO_CUC tc15)
    .venv/bin/python train/kiem_tra/nd_ban.py dong  [--map tc15|xk3] [--n 20] [--tmax 40] [--thu_vien | --lien_tiep]            # ĐỘNG cả trận: mình bước vào ô "khối" (lỗi chặn nhầm), so DiaHinh gán cứng (tc15)
    .venv/bin/python train/kiem_tra/nd_ban.py ve <thư mục lượt> <giây> [ra.png]                      # vẽ lớp BanHoc lên ảnh để xem bằng mắt

Cách đo `tinh`: chạy cách ĐỌC KHỐI theo màu cũ (nhin_ban.khoi, đường map lạ nhin7: SAN_TRUOC=0) và BanHoc (nhan_dien/ban_hoc.py: học mẫu sàn theo vết đi, không gán cứng)
TUẦN TỰ từng khung <= tmax s như trong trận (p = toi từ quyet_dinh; người đè = p + mũ đỏ), rồi chấm ở các giây 1,5 / 2,5 / 3,5 / tmax so với NHÃN bố cục đầu trận:
  tc15: BO_CUC của nao/dia_hinh.py (138 khối + trụ + thân tàu; bỏ 8 ô "chưa rõ"); xk3: nhãn tay bên dưới (đọc từ ảnh trung vị 3–12 s + đối xứng; bỏ ô có người / bọt / sprite).
Chỉ chấm ô KHÔNG bị người đè ở khung đó. Mỗi map: đúng % (sàn đoán sàn + khối đoán chặn), sàn bị chặn nhầm (mất đường), khối bị tưởng sàn (đi húc: nguy hơn).
Nhãn xk3 chỉ 1 lượt (140005_bluee, 54 s); gd10 bỏ (map mở hết khối sau ~5 s, người dùng bỏ map này)."""
import sys, os, re, json, glob, random, time
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
os.environ.setdefault("SAN_TRUOC", "0")      # đường map lạ (nhin7) cho khoi(); không ảnh hưởng nhận ô khác
import cv2, numpy as np
from chung import hang_so  # noqa
from chung.hang_so import GHI, COT, HANG
from nhan_dien import ban_hoc
from nhan_dien.nhin_ban import khoi, cac_mu

# ---------------------------------------------------------------- nhãn
XK3_KHOI = {0: [6, 7, 8], 1: [1, 2, 3, 5, 9, 11, 12, 13], 2: [1, 2, 12, 13], 3: [1, 13], 4: [5, 6, 7, 8, 9], 5: [0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13],
            6: [0, 1, 4, 5, 6, 7, 8, 9, 10, 13, 14], 7: [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13], 8: [5, 6, 7, 8, 9], 9: [13], 10: [12, 13],
            11: [1, 2, 3, 5, 9, 11, 12, 13], 12: [6, 7, 8]}
XK3_CUNG = {(5, 1), (9, 1), (3, 5), (3, 7), (11, 5), (11, 7), (5, 11), (9, 11), (6, 5), (7, 5), (8, 5), (6, 6), (7, 6), (8, 6), (6, 7), (7, 7), (8, 7)}   # trụ kem + bánh giữa (không vỡ, xem ảnh 44 s)
XK3_BO = {(10, 0), (14, 4), (14, 5), (14, 7), (14, 8), (14, 9), (2, 8), (2, 9), (2, 10), (0, 8), (0, 9), (1, 9), (1, 10), (14, 2), (14, 0), (14, 3), (12, 0), (12, 4), (13, 4), (0, 7), (13, 9)}
MAP_THU_MUC = {"xk3": "xk3_tap_boss"}   # tc15: mọi lượt còn lại (trừ xk3 / gd10)


def nhan(mp):
    """(13,15) int8: 0 sàn, 1 khối, -1 bỏ"""
    g = np.zeros((HANG, COT), np.int8)
    if mp == "xk3":
        for r, cs in XK3_KHOI.items():
            for c in cs: g[r, c] = 1
        for c, r in XK3_BO: g[r, c] = -1
    else:
        from nao.dia_hinh import BO_CUC
        for r, h in enumerate(BO_CUC):
            for c, ch in enumerate(h):
                if ch in "VXvTB": g[r, c] = 1
        for c, r in ((1, 4), (13, 4), (4, 6), (10, 6), (7, 4), (6, 5), (7, 5), (8, 5)): g[r, c] = -1
    return g


def cac_luot(mp, n):
    ds = sorted(os.listdir(GHI))
    if mp == "xk3": ds = [d for d in ds if "_xk3_" in d]
    else: ds = [d for d in ds if "_xk3_" not in d and "_gd10_" not in d and os.path.isdir(os.path.join(GHI, d)) and len(d) > 15]
    if len(ds) > n: ds = [ds[int(i * len(ds) / n)] for i in range(n)]
    return ds


def doc_dat(d):
    """[(giây, ô)] bóng MÌNH đặt (dòng `<t> dat_bong [c, r]` trong quyet_dinh.txt)"""
    out = []
    f = os.path.join(GHI, d, "quyet_dinh.txt")
    if os.path.exists(f):
        for ln in open(f, errors="replace"):
            m = re.match(r"^(\d+\.\d+) dat_bong \[(\d+), (\d+)\]", ln)
            if m: out.append((float(m.group(1)), (int(m.group(2)), int(m.group(3)))))
    return out


def doc_qd(d):
    out = {}
    f = os.path.join(GHI, d, "quyet_dinh.txt")
    if not os.path.exists(f): return out
    for ln in open(f, errors="replace"):
        if not ln.startswith("{"): continue
        try: j = json.loads(ln)
        except Exception: continue
        if "t" in j: out[round(float(j["t"]), 2)] = j
    return out


def ds_anh(d, tmax):
    m = {}
    for f in os.listdir(os.path.join(GHI, d)):
        g = re.match(r"^(\d{4}\.\d{2})\.(png|jpg)$", f)
        if g and float(g.group(1)) <= tmax:
            t = float(g.group(1))
            if t not in m or g.group(2) == "png": m[t] = os.path.join(GHI, d, f)
    return sorted(m.items())


# ---------------------------------------------------------------- chấm tĩnh
MOC_GIAY = (1.5, 2.5, 3.5, 5.0)


def hoc_luot(d, tmax=60.0, nuoc=False):
    """chạy BanHoc suốt 1 lượt (<= tmax s) -> BanHoc đã học (mẫu sàn, ô cứng nếu nuoc=True). Dùng làm 'thư viện từ trận trước'."""
    from nhan_dien.nhin_ban import bong_va_nuoc
    qd = doc_qd(d); bh = ban_hoc.BanHoc(); dat = doc_dat(d); k_dat = 0
    for t, f in ds_anh(d, tmax):
        a = cv2.imread(f)
        if a is None or a.shape[:2] != (632, 800): continue
        j = qd.get(round(t, 2)) or {}
        p = tuple(j["toi"]) if j.get("toi") else None
        while k_dat < len(dat) and dat[k_dat][0] <= t: bh.ghi_bom_minh(dat[k_dat][1], dat[k_dat][0], 2); k_dat += 1
        nu = ()
        if nuoc: nu = bong_va_nuoc(a, None, False, p)[1]
        bh.cap_nhat(a, t, ([p] if p else []) + list(cac_mu(a)), False, (), p, nu)
    return bh


def cham_tinh(mp, n, tmax, v=False, thu_vien=False):
    """thu_vien: BanHoc bắt đầu với mẫu sàn + ô cứng học từ 1 lượt KHÁC cùng map (lượt liền trước; xk3 chỉ có 1 lượt nên dùng chính nó: chỉ để xem trần)"""
    g = nhan(mp); ds = cac_luot(mp, n); tong = {}
    ds_hoc = cac_luot(mp, 10 ** 6)
    def dem(k, ten, x): tong.setdefault(k, {}).setdefault(ten, [0, 0, 0, 0]); tong[k][ten][x] += 1   # [sàn đúng, sàn bị chặn, khối đúng, khối tưởng sàn]
    luot = 0
    for d in ds:
        qd = doc_qd(d); anh = ds_anh(d, tmax)
        if len(anh) < 5: continue
        luot += 1
        bh = ban_hoc.BanHoc(); da_moc = set()
        if thu_vien:
            k = ds_hoc.index(d) if d in ds_hoc else 0
            lib = hoc_luot(ds_hoc[k - 1] if len(ds_hoc) > 1 else d, 60.0, nuoc=False)
            bh.mau = [[m[0].copy(), m[1]] for m in lib.mau]; bh.tru_truoc = lib.tru()
        for t, f in anh:
            a = cv2.imread(f)
            if a is None or a.shape[:2] != (632, 800): continue
            j = qd.get(round(t, 2)) or {}
            p = tuple(j["toi"]) if j.get("toi") else None
            nguoi = ([p] if p else []) + list(cac_mu(a))
            bh.cap_nhat(a, t, nguoi, False, (), p, ())
            moc = next((m for m in MOC_GIAY if m <= t + 0.1 and m not in da_moc and t - m < 1.2 and t >= m - 0.1), None)
            if moc is None: continue
            da_moc.add(moc)
            che = ban_hoc.che_nguoi(nguoi)
            k = khoi(a)
            for r in range(HANG):
                for c in range(COT):
                    if g[r, c] < 0 or che[r, c]: continue
                    for ten, chan in (("mau_cu", bool(k[r, c])), ("ban_hoc", bool(bh.t[r, c] != ban_hoc.SAN))):
                        if g[r, c] == 0: dem(moc, ten, 1 if chan else 0)
                        else: dem(moc, ten, 3 if not chan else 2)
        if v: print(d, "mẫu sàn", bh.so_mau(), flush=True)
    print(f"--- {mp}: {luot} lượt, ảnh <= {tmax} s")
    for moc in sorted(tong):
        for ten in ("mau_cu", "ban_hoc"):
            a_, b_, c_, d_ = tong[moc][ten]
            tot = a_ + b_ + c_ + d_
            print(f"  giây {moc:>3}  {ten:8}  đúng {100 * (a_ + c_) / max(1, tot):5.1f} %   sàn đúng {a_:5d} / bị chặn nhầm {b_:5d} ({100 * b_ / max(1, a_ + b_):4.1f} %)   khối chặn đúng {c_:5d} / tưởng sàn {d_:5d} ({100 * d_ / max(1, c_ + d_):4.1f} %)")
    return tong


def cung_that(mp):
    """ô CỨNG thật theo nhãn (tia dừng, không vỡ): tc15 = trụ T + thân tàu B (BO_CUC); xk3 = XK3_CUNG"""
    if mp == "xk3": return set(XK3_CUNG)
    from nao.dia_hinh import BO_CUC
    return {(c, r) for r, h in enumerate(BO_CUC) for c, ch in enumerate(h) if ch in "TB"}


def cham_dong(mp, n, tmax, thu_vien=False, v=False, lien_tiep=False):
    """ĐỘNG cả trận (ảnh <= tmax s): với mỗi ô mình ĐI TỚI lần đầu (|lệch tâm| <= 0,5), trạng thái dự đoán 0,5 s TRƯỚC đó có phải sàn không (bị chặn nhầm = đường bị cấm oan).
    tc15 so thêm DiaHinh gán cứng (cùng khung, cùng người). Cuối lượt: số ô CỨNG học được (xk3 so nhãn trụ + bánh)."""
    from nhan_dien.nhin_ban import bong_va_nuoc
    from nao.dia_hinh import DiaHinh
    import tempfile, shutil
    tmp_dir = tempfile.mkdtemp(prefix="nd_ban_")
    ds = cac_luot(mp, n); ds_hoc = cac_luot(mp, 10 ** 6); kq = {"luot": 0, "di": 0, "chan_bh": 0, "chan_dh": 0, "khoi_lech": [], "tru_dung": 0, "tru_sai": 0, "tru_thieu": 0, "khung": 0}
    for d in ds:
        qd = doc_qd(d); anh = ds_anh(d, tmax)
        if len(anh) < 20: continue
        kq["luot"] += 1
        bh = ban_hoc.BanHoc(khoa=mp, dir_luu=tmp_dir) if lien_tiep else ban_hoc.BanHoc()
        if thu_vien and not lien_tiep:
            k = ds_hoc.index(d) if d in ds_hoc else 0
            lib = hoc_luot(ds_hoc[k - 1] if len(ds_hoc) > 1 else d, tmax, nuoc=True); bh.mau = [[m[0].copy(), m[1]] for m in lib.mau]; bh.tru_truoc = lib.tru()
        dh = DiaHinh() if mp == "tc15" else None
        dat = doc_dat(d); k_dat = 0
        lich = []   # (t, bản chụp trạng thái BanHoc)
        da_di = set()
        for t, f in anh:
            a = cv2.imread(f)
            if a is None or a.shape[:2] != (632, 800): continue
            j = qd.get(round(t, 2)) or {}
            p = tuple(j["toi"]) if j.get("toi") else None
            mu = list(cac_mu(a)); nguoi = ([p] if p else []) + mu
            bong, nuoc = bong_va_nuoc(a, None, False, p)
            if p is not None:
                o = (int(p[0]), int(p[1]))
                if 0 <= o[0] < COT and 0 <= o[1] < HANG and abs(p[0] - o[0] - 0.5) <= 0.5 and abs(p[1] - o[1] - 0.5) <= 0.5 and o not in da_di and t > 2.0:
                    da_di.add(o); kq["di"] += 1
                    ref = [x for x in lich if x[0] <= t - 0.5]
                    if ref:
                        if ref[-1][1][o[1], o[0]] != ban_hoc.SAN: kq["chan_bh"] += 1
                        if dh is not None and ref[-1][2][o[1], o[0]] in (1, 3, 4, 2): kq["chan_dh"] += 1
            while k_dat < len(dat) and dat[k_dat][0] <= t: bh.ghi_bom_minh(dat[k_dat][1], dat[k_dat][0], 2); k_dat += 1
            bh.cap_nhat(a, t, nguoi, False, set(bong) | set(nuoc), p, nuoc)
            if dh is not None: dh.cap_nhat(a, t, nguoi, False, set(bong) | set(nuoc), p)
            lich.append((t, bh.t.copy(), dh.t.copy() if dh is not None else None)); kq["khung"] += 1
            if dh is not None and t > 3.0: kq["khoi_lech"].append(int(((bh.t != 0) != (dh.t != 0)).sum()))
        bh.luu(None)
        cg = cung_that(mp); tru = bh.tru() | bh.tru_truoc
        kq["tru_dung"], kq["tru_sai"], kq["tru_thieu"] = len(tru & cg), len(tru - cg), len(cg - tru)   # lượt cuối (tích luỹ nếu lien_tiep)
        if v: print(d, "mẫu", bh.so_mau(), "cứng", sorted(bh.tru()), "đúng", len(tru & cg), "sai", sorted(tru - cg), flush=True)
    print(f"--- {mp} ĐỘNG: {kq['luot']} lượt, {kq['khung']} khung; mình đi tới {kq['di']} ô lần đầu")
    print(f"  BanHoc: ô bị đoán chặn 0,5 s trước khi đi tới: {kq['chan_bh']} ({100 * kq['chan_bh'] / max(1, kq['di']):.1f} %)")
    if mp == "tc15":
        print(f"  DiaHinh gán cứng: {kq['chan_dh']} ({100 * kq['chan_dh'] / max(1, kq['di']):.1f} %); số ô BanHoc khác DiaHinh (sàn / chặn), TB {np.mean(kq['khoi_lech']):.1f} ô / khung (sau 3 s)")
    print(f"  ô CỨNG học được (lượt cuối{', tích luỹ qua các lượt' if lien_tiep else ''}): đúng {kq['tru_dung']} / sai {kq['tru_sai']} / thiếu {kq['tru_thieu']} (nhãn: {len(cung_that(mp))} ô cứng)")
    shutil.rmtree(tmp_dir, ignore_errors=True)


def quet(mp, n, tmax, thu_vien, cac):
    """quét tham số: cac = ['HOC_MAU_SAI=14,20', 'HOC_TUONG_PHAN=30,40'] (tích Descartes); ảnh / đặc trưng tính 1 lần, chấm ở giây 3,5 và tmax"""
    import itertools
    g = nhan(mp); ds = cac_luot(mp, n); ds_hoc = cac_luot(mp, 10 ** 6)
    luot = []
    for d in ds:
        qd = doc_qd(d); anh = ds_anh(d, tmax)
        if len(anh) < 5: continue
        lib = None
        if thu_vien:
            k = ds_hoc.index(d) if d in ds_hoc else 0
            lib = hoc_luot(ds_hoc[k - 1] if len(ds_hoc) > 1 else d, 60.0)
        fr = []
        for t, f in anh:
            a = cv2.imread(f)
            if a is None or a.shape[:2] != (632, 800): continue
            j = qd.get(round(t, 2)) or {}
            p = tuple(j["toi"]) if j.get("toi") else None
            nguoi = ([p] if p else []) + list(cac_mu(a))
            fr.append((t, nguoi, p, (ban_hoc.mo_ta_o(a), ban_hoc.tuong_phan_day(a))))
        luot.append((lib, fr))
    ten = [x.split("=")[0] for x in cac]; gt = [[float(v) for v in x.split("=")[1].split(",")] for x in cac]
    for tohop in itertools.product(*gt):
        for k, v in zip(ten, tohop): setattr(ban_hoc, k, v)
        dm = [0, 0, 0, 0]
        for lib, fr in luot:
            bh = ban_hoc.BanHoc()
            if lib is not None: bh.mau = [[m[0].copy(), m[1]] for m in lib.mau]
            for t, nguoi, p, dac in fr:
                bh.cap_nhat(None, t, nguoi, False, (), p, (), dac)
                if abs(t - 3.5) < 0.15 or (t >= 3.4 and not any(x for x in [0])) and False: pass
            # chấm trạng thái ở khung gần 3,5 s nhất: chạy lại tới đó
            bh = ban_hoc.BanHoc()
            if lib is not None: bh.mau = [[m[0].copy(), m[1]] for m in lib.mau]
            for t, nguoi, p, dac in fr:
                if t > 3.55: break
                bh.cap_nhat(None, t, nguoi, False, (), p, (), dac); tl = (t, nguoi)
            che = ban_hoc.che_nguoi(tl[1])
            for r in range(HANG):
                for c in range(COT):
                    if g[r, c] < 0 or che[r, c]: continue
                    chan = bh.t[r, c] != ban_hoc.SAN
                    dm[(1 if chan else 0) if g[r, c] == 0 else (2 if chan else 3)] += 1
        tot = sum(dm)
        print("  ", " ".join(f"{k}={v:g}" for k, v in zip(ten, tohop)), f"-> đúng {100 * (dm[0] + dm[2]) / max(1, tot):.1f} %  sàn bị chặn nhầm {100 * dm[1] / max(1, dm[0] + dm[1]):.1f} %  khối tưởng sàn {100 * dm[3] / max(1, dm[2] + dm[3]):.1f} %", flush=True)


def ve(d, t_ve, ra, mp=None, thu_vien=False):
    """chạy BanHoc tới giây t_ve rồi vẽ: xanh = sàn, đỏ = chặn; viền vàng = khác nhãn (nếu có nhãn)"""
    mp = mp or ("xk3" if "_xk3_" in d else "tc15"); g = nhan(mp)
    qd = doc_qd(d); bh = ban_hoc.BanHoc(); a = None
    if thu_vien:
        lib = hoc_luot(d, 60.0, nuoc=True); bh.mau = [[m[0].copy(), m[1]] for m in lib.mau]; bh.tru_truoc = lib.tru()
    for t, f in ds_anh(d, t_ve + 0.3):
        a = cv2.imread(f)
        if a is None or a.shape[:2] != (632, 800): continue
        j = qd.get(round(t, 2)) or {}
        p = tuple(j["toi"]) if j.get("toi") else None
        bh.cap_nhat(a, t, ([p] if p else []) + list(cac_mu(a)), False, (), p, ())
    o = a.copy()
    for r in range(HANG):
        for c in range(COT):
            x, y = 20 + 40 * c, 70 + 40 * r; s = bh.t[r, c]
            col = (0, 200, 0) if s == ban_hoc.SAN else (0, 0, 220) if s in (ban_hoc.KHOI, ban_hoc.CHUA_RO) else (200, 0, 200)
            ov = o.copy(); cv2.rectangle(ov, (x + 3, y + 3), (x + 36, y + 36), col, -1); o = cv2.addWeighted(ov, 0.35, o, 0.65, 0)
            if g[r, c] >= 0 and (g[r, c] == 0) != (s == ban_hoc.SAN): cv2.rectangle(o, (x + 1, y + 1), (x + 38, y + 38), (0, 255, 255), 2)
    cv2.imwrite(ra, o); print("mẫu sàn", bh.so_mau(), "->", ra)


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("tinh", "dong", "ve", "quet"): print(__doc__); return
    def opt(ten, mac):
        return type(mac)(a[a.index(ten) + 1]) if ten in a else mac
    mp = opt("--map", "all")
    if a[0] == "tinh":
        for m in (("tc15", "xk3") if mp == "all" else (mp,)):
            cham_tinh(m, opt("--n", 40 if m == "tc15" else 5), opt("--tmax", 5.0), "-v" in a, "--thu_vien" in a)
    elif a[0] == "quet":
        cac = [x for x in a[1:] if "=" in x and not x.startswith("--")]
        for m in (("tc15", "xk3") if mp == "all" else (mp,)):
            print(m); quet(m, opt("--n", 12 if m == "tc15" else 5), 3.6, "--thu_vien" in a, cac)
    elif a[0] == "dong":
        for m in (("tc15", "xk3") if mp == "all" else (mp,)):
            cham_dong(m, opt("--n", 12 if m == "tc15" else 5), opt("--tmax", 40.0), "--thu_vien" in a, "-v" in a, "--lien_tiep" in a)
    elif a[0] == "ve":
        ve(a[1], float(a[2]), a[3] if len(a) > 3 and not a[3].startswith("--") else "ve.png", thu_vien="--thu_vien" in a)


if __name__ == "__main__": main()
