"""ghi.py <trận> <ra.pkl>: phát lại VÒNG HỞ 1 trận, ghi mỗi khung (nước thật nuoc0, làn Radar, ô chỉ-Radar, lệnh, cửa an toàn, giờ nổ ô thân / kề)
để đo Radar + 2 số theo NƯỚC THẬT (do.py). CODE env = gốc train/ muốn đo (mặc định train/ này; đo trên bản chụp code thì trỏ CODE vào đó).
17/12 tối (GHI_CHU "Radar Xứ Kẹo 6 + cách dùng làn"). Chạy cả loạt: chay.sh."""
import os, sys, glob, json, pickle, time
GOC = os.environ.get("CODE", os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, GOC)
import cv2
from nao import nao as N
from nao.nao import NaoNe
from nao import cua_goc
from chung.hang_so import LEN, XUONG, TRAI, PHAI
DIR = {LEN: (0, -1), XUONG: (0, 1), TRAI: (-1, 0), PHAI: (1, 0)}
thu = sys.argv[1].rstrip('/'); ra = sys.argv[2]
_cap = {}
_bvn = N.bong_va_nuoc
def bvn(*a, **k):
    r = _bvn(*a, **k); _cap.setdefault("n", set(r[1])); return r
N.bong_va_nuoc = bvn
nao = NaoNe(os.path.basename(thu), False)
anh = sorted(glob.glob(thu + '/*.jpg') + glob.glob(thu + '/*.png'), key=lambda x: os.path.basename(x)[:-4])
bam = []
for s in open(thu + '/quyet_dinh.txt', errors='ignore'):
    if 'bấm Radar' in s and s.startswith('#'):
        try: bam.append(float(s.split()[1]))
        except ValueError: pass
K = []; tg = 0.0
for p in anh:
    try: now = float(os.path.basename(p)[:-4])
    except ValueError: continue
    a = cv2.imread(p)
    if a is None: continue
    _cap.clear(); q = time.perf_counter(); v = nao.buoc(a, now); tg += time.perf_counter() - q
    ban = nao.ban
    r = {"t": now, "nuoc": _cap.get("n"), "dat": any(isinstance(s, str) and ' dat_bong ' in s for s in v.dong)}
    viec = None; toi = None
    for s in v.dong:
        if isinstance(s, str) and s.startswith('{') and '"viec"' in s:
            try: j = json.loads(s); viec = j.get('viec'); toi = tuple(j['toi']) if j.get('toi') else None
            except ValueError: pass
    r["viec"] = viec; r["toi"] = toi
    r["dk"] = nao.t_dk is not None and not getattr(nao, 'chet', False) and now >= 1.0
    kv = any(isinstance(s, str) and 'kinh_soi' in s for s in v.dong) or (nao.ks is not None and nao.ks.dang_mo())
    r["kv"] = kv
    r["h"] = DIR.get(v.huong) if v.huong is not None else None
    r["xung"] = [DIR[k] for k, *_ in (v.bam or []) if k in DIR]
    r["ph"] = tuple(nao.p_hien) if nao.p_hien is not None else None
    r["radar"] = set(ban.radar); r["chi"] = set(getattr(ban, "_chi_radar", ()))
    r["r0"] = {o: getattr(ban, "_radar_t0", {}).get(o) for o in ban.radar}
    te = ban.te_cuoi or {}
    r["te_than"] = te.get(toi) if toi else None
    if toi:
        o = (int(toi[0]), int(toi[1]))
        r["ke"] = {n: (te.get(n), n in r["chi"], n in r["radar"], ban.vua.get(n), n in getattr(ban, "cam", ())) for n in [o] + [(o[0] + dc, o[1] + dr) for dc, dr in DIR.values()]}
    r["ly"] = ban.ly_cuoi; r["bom_an"] = set(ban.bom_an or ()); r["kd"] = [s for s in v.dong if isinstance(s, str) and (" khong_dat " in s or " dat_bac " in s)]
    g = None
    if r["dk"] and nao.p_hien is not None and not kv and getattr(nao, "_goc_ctx", None):
        try: g = cua_goc.kiem_lenh(nao, now, v.huong, v.bam)
        except Exception: g = None
    r["goc"] = None if g is None else {"an": g["an"], "vao": g["vao"], "moi_som": bool(g.get("moi_som"))}
    K.append(r)
pickle.dump({"tran": os.path.basename(thu), "bam": bam, "K": K, "ms": 1000 * tg / max(1, len(K))}, open(ra, "wb"))
print(os.path.basename(thu), len(K), round(1000 * tg / max(1, len(K)), 1))
