"""nd_bong_kho.py: ĐO nhận diện BÓNG + TIA NƯỚC trên KHO ẢNH ĐÃ GHI (du_lieu/ghi, 16/12/2026). Không chụp, không bấm, không ghi gì vào thư mục trận.

Bước 1 `trich`: chạy nhận diện (nhan_dien/nhin_ban.bong_va_nuoc, như nao._cap_nhat_ban: toi / bb lấy từ quyet_dinh.txt cùng khung) trên MỌI ảnh
  (.png hoặc .jpg: kho đang được nén dần) của từng thư mục trận, lưu cache du_lieu/cache_nd_bong/<ten>/<thư mục>.json.gz:
  mỗi ảnh: t, định dạng, bóng, ô bóng lego, nước thô, mũ đỏ, + đặc trưng thô từng ô nghi (n điểm xanh, R TB, % trắng, e5, e3, điểm lego, góc lego).
  Nặng (~40 ms / ảnh, 200 nghìn ảnh): chạy nice, nhiều tiến trình; thư mục đã có cache thì bỏ qua (`--lai` trích lại).
Bước 2 `do`: dựng "sự thật" từ cả hai màn (bluee + hlm36 cùng trận) + nước + lúc bấm Space (lenh.jsonl), rồi đếm lỗi: xem docstring `do_tran`.

    .venv/bin/python train/kiem_tra/nd_bong_kho.py trich [--ten goc] [--j 6] [--lai] [thư mục ... | --tat_ca | --gan N]
    .venv/bin/python train/kiem_tra/nd_bong_kho.py do [--ten goc] [--gan N] [-v] [--json ra.json]
Biến môi trường của nhan_dien (BONG_LEGO, ...) có tác dụng lúc trich: so trước / sau = trich 2 cache tên khác rồi `do` từng cái."""
import sys, os, glob, json, gzip, time, re
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))   # gốc train/
import cv2, numpy as np
from chung import hang_so  # noqa: thêm ../cap vào sys.path
from chung.hang_so import GHI, DU_LIEU, COT, HANG

CACHE = os.path.join(DU_LIEU, "cache_nd_bong")


# ---------------------------------------------------------------- trích
def doc_qd(d):
    """quyet_dinh.txt: {t (2 số lẻ): dict khung}"""
    out = {}
    f = os.path.join(d, "quyet_dinh.txt")
    if not os.path.exists(f): return out
    for ln in open(f, errors="replace"):
        if not ln.startswith("{"): continue
        try: j = json.loads(ln)
        except Exception: continue
        if "t" in j: out[round(float(j["t"]), 2)] = j
    return out


def ds_anh(d):
    """[(t, đường dẫn)] mọi ảnh khung (tên SSSS.ss.png|jpg), mỗi t một ảnh (ưu tiên png)"""
    m = {}
    for f in os.listdir(d):
        g = re.match(r"^(\d{4}\.\d{2})\.(png|jpg)$", f)
        if not g: continue
        t = float(g.group(1))
        if t not in m or g.group(2) == "png": m[t] = os.path.join(d, f)
    return sorted(m.items())


def dac_trung_day_du(a):
    """đặc trưng thô từng ô (giống công thức trong nhin_ban): mảng 13x15 n, r, trang, e5, e3, lego_n, lego_q"""
    from nhan_dien.nhin_ban import mat_xanh, dac_trung_o
    mx = mat_xanh(a)
    n, r, trang = dac_trung_o(a, mx)
    e5 = cv2.erode(mx, np.ones((5, 5), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
    e3 = cv2.erode(mx, np.ones((3, 3), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
    v = a[70:590, 20:620].astype(np.int16)
    m = ((v[..., 0] > 180) & (v[..., 2] < 90) & (v[..., 0] - v[..., 2] > 130) & (v[..., 1] < 170)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36]
    ln = m.sum(axis=(1, 3))
    lq = m.reshape(13, 2, 16, 15, 2, 16).sum(axis=(2, 5)).min(axis=(1, 3))
    return n, r, trang, e5, e3, ln, lq


def trich_mot(d, ra):
    cv2.setNumThreads(1)
    from nhan_dien.nhin_ban import bong_va_nuoc, cac_mu
    qd = doc_qd(d); kh = []
    for t, f in ds_anh(d):
        a = cv2.imread(f)
        if a is None or a.shape[:2] != (632, 800): continue
        j = qd.get(round(t, 2))
        p = tuple(j["toi"]) if j and j.get("toi") else None
        toi = (int(p[0]), int(p[1])) if p else None
        bb = float(j.get("bb") or 0) if j else 0.0
        bong, nuoc = bong_va_nuoc(a, toi, bo_toi=bb > 0.30, p=p)
        n, r, tr, e5, e3, ln, lq = dac_trung_day_du(a)
        o = [[int(c), int(rr), int(n[rr, c]), int(r[rr, c]), int(round(100 * tr[rr, c])), int(e5[rr, c]), int(e3[rr, c]), int(ln[rr, c]), int(lq[rr, c])]
             for rr, c in zip(*np.nonzero((n >= 40) | (ln >= 100)))]
        kh.append({"t": t, "f": f[-3], "b": [list(x) for x in bong], "l": [list(x) for x in getattr(bong, "lego", ())],
                   "w": sorted([list(x) for x in nuoc]), "mu": [[round(q[0], 2), round(q[1], 2)] for q in cac_mu(a)], "o": o})
    tmp = ra + ".tmp"
    with gzip.open(tmp, "wt") as g: json.dump({"d": os.path.basename(d), "khung": kh}, g)
    os.replace(tmp, ra)
    return os.path.basename(d), len(kh)


def _trich_bao(args):
    d, ra = args
    try: return trich_mot(d, ra)
    except Exception as e: return os.path.basename(d), f"LỖI {e!r}"


CO_GIA_TRI = ("--ten", "--j", "--gan", "--json", "--lo", "--mau", "--khung")


def tach_tham_so(args):
    """(danh sách vị trí, dict cờ): cờ trong CO_GIA_TRI lấy giá trị kế tiếp; cờ khác = True"""
    vt, co, i = [], {}, 0
    while i < len(args):
        x = args[i]
        if x in CO_GIA_TRI: co[x] = args[i + 1]; i += 2; continue
        if x.startswith("-"): co[x] = True
        else: vt.append(x)
        i += 1
    return vt, co


def chon_thu_muc(vt, co):
    if not vt or "--tat_ca" in co: ds = sorted(glob.glob(os.path.join(GHI, "2026*")))
    else: ds = [x if os.path.isabs(x) else os.path.join(GHI, x) for x in vt]
    ds = [d.rstrip("/") for d in ds if os.path.isdir(d)]
    if "--gan" in co: ds = ds[-int(co["--gan"]):]
    return ds


def trich(args):
    from multiprocessing import Pool
    vt, co = tach_tham_so(args)
    ten = co.get("--ten", "goc"); j = int(co.get("--j", "6"))
    thu = os.path.join(CACHE, ten); os.makedirs(thu, exist_ok=True)
    viec = []
    for d in chon_thu_muc(vt, co):
        ra = os.path.join(thu, os.path.basename(d) + ".json.gz")
        if os.path.exists(ra) and "--lai" not in co: continue
        viec.append((d, ra))
    viec.sort(reverse=True)   # trận mới trước
    print(f"{time.strftime('%H:%M:%S')} trích {len(viec)} thư mục -> {thu} ({j} tiến trình)", flush=True)
    t0 = time.time()
    with Pool(j) as pool:
        for i, (ten_d, so) in enumerate(pool.imap_unordered(_trich_bao, viec)):
            print(f"{time.strftime('%H:%M:%S')} [{i + 1}/{len(viec)}] {ten_d}: {so} ảnh ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    if a[0] == "trich": trich(a[1:])
    elif a[0] == "do":
        import nd_bong_do
        nd_bong_do.main(a[1:])
