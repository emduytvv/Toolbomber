#!/usr/bin/env python
# !!! DUNG NEN THEM (16/12/2026 chieu, nguoi dung chot): JPG lam nhoe chu so thanh vat pham (HUD khong doc duoc so);
# !!! du lieu nay o o Samsung T5 nen khong can tiet kiem cho. CHI CHAY KHI NGUOI DUNG BAO. Khong dung anh da nen.
"""nen_anh.py: NEN anh trong du_lieu/ghi: giu PNG goc cho khung co gia tri, con lai PNG -> JPG q95 4:4:4 (cung ten, doi duoi).
Khong xoa thu muc tran, khong dung vao lenh.jsonl / quyet_dinh.txt / log / cuu_khung.json. Khong can game.

    .venv/bin/python train/cong_cu/nen_anh.py --kho                   # chay kho: dem PNG giu / doi theo tung ly do (khong ghi)
    .venv/bin/python train/cong_cu/nen_anh.py [--thuc] <thu_muc_tran> ...   # khong --thuc = chay kho tung thu muc
    .venv/bin/python train/cong_cu/nen_anh.py --thuc --het            # moi tran du dieu kien (nen chay `nice`)

QUY TAC GIU PNG (moi luot, 16/12/2026; xem GHI_CHU.md muc "Luu anh"):
  1. PNG ma code / json / md nhac ten (vd 0112.49.png cung ma luot, hoac khong ro luot thi giu o moi luot): tham_chieu
  2. 10 s truoc LAN TRUNG DAU (bb >= 0,3 trong quyet_dinh hoac vong khien trong cuu_khung.json; +1,5 s sau) va 10 s truoc luc chet
  3. bong moi hien / bong no (tu cot "bong" cua quyet_dinh, o co mat >= 3 ban ghi lien): moi su kien 1 PNG, toi da CAP_BONG (30) su kien moi loai rai deu
  4. mon do tren ban: lan dau thay "di nhat X o (c, r)" va moi lan "nhat" (+-0,5 s)
  5. dau tran 0-3 s (HUD);  6. 1 PNG moi 5 s (gan giua quang)
BO QUA: luot ten co gio >= BOQUA_TU (lo dang chay; env BOQUA_TU, mac dinh tu "20261216_1320") va thu muc sua trong 15 phut gan nhat.
Dung neu dia trong < 3 GB. Moi anh doi: ma hoa -> kiem giai ma -> ghi .jpg.tmp -> doc lai -> doi ten (giu mtime) -> moi xoa PNG.
Log: du_lieu/log/nen_anh.log (HH:MM:SS noi dung)."""
import os, sys, re, json, time
import cv2, numpy as np
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # train/
REPO = os.path.dirname(GOC)
GHI = os.path.join(GOC, "du_lieu", "ghi")
LOG = os.path.join(GOC, "du_lieu", "log", "nen_anh.log")
CAP_BONG = int(os.environ.get("CAP_BONG", "30"))
BOQUA_TU = os.environ.get("BOQUA_TU", "20261216_1320")
PAR = [cv2.IMWRITE_JPEG_QUALITY, int(os.environ.get("JPG_Q", "95"))]
if os.environ.get("JPG_444", "1") == "1": PAR += [cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]   # 4:2:0 lam sai tia / bong gap 3-4 lan (do 16/12)
DIA_TOI_THIEU = 3.0e9


def log(s):
    l = time.strftime("%H:%M:%S ") + s
    print(l, flush=True)
    try: open(LOG, "a").write(l + "\n")
    except OSError: pass


def dia_trong():
    s = os.statvfs(GHI); return s.f_bavail * s.f_frsize


def quet_tham_chieu():
    """(refs {thu_muc: {khung}}, chung {khung}): khung PNG (vd '0112.49') duoc .py / .md / .json / .txt nhac. Moi dong: cung ma luot (6 so / 20261216_011052)
    -> chi luot do; khong co ma thi lay ma trong ten file md (vd 20261215_2148_hlm36.md); van khong ro -> giu o moi luot"""
    ds = sorted(os.listdir(GHI)); by6 = {}
    for d in ds: by6.setdefault(d[9:15], []).append(d)
    refs = {}; chung = set()
    for root, dn, fn in os.walk(REPO):
        if any(x in root for x in (".git", "du_lieu/ghi", ".venv", "du_lieu/cache", "du_lieu/game_goc", "__pycache__")): continue
        for f in fn:
            if not f.endswith((".py", ".md", ".json", ".txt", ".sh")): continue
            try: txt = open(os.path.join(root, f), errors="ignore").read()
            except OSError: continue
            if not re.search(r"\d{4}\.\d{2}\.png", txt): continue
            fm = re.match(r"(\d{8})_(\d{4,6})", f); fid = fm.group(1) + "_" + fm.group(2) if fm else None
            for l in txt.split("\n"):
                fr = re.findall(r"(\d{4}\.\d{2})\.png", l)
                if not fr: continue
                ids = set(re.findall(r"(?<!\d)(\d{6})(?!\d)", l)) | set(m[9:15] for m in re.findall(r"\d{8}_\d{6}", l))
                ok = False
                for i6 in ids:
                    for d in by6.get(i6, []):
                        refs.setdefault(d, set()).update(fr); ok = True
                if not ok and fid:
                    for d in ds:
                        if d.startswith(fid): refs.setdefault(d, set()).update(fr); ok = True
                if not ok: chung.update(fr)
    return refs, chung


def doc_td(d):
    rec = []; ev = []
    for l in open(os.path.join(d, "quyet_dinh.txt"), errors="ignore"):
        if l.startswith("{"):
            try: rec.append(json.loads(l))
            except ValueError: pass
        elif l.startswith("# "):
            m = re.match(r"# (\d+\.?\d*) (.*)", l)
            if m: ev.append((float(m.group(1)), m.group(2)))
    return rec, ev


def ds_anh(d):
    out = []
    for f in os.listdir(d):
        if f[:1].isdigit() and f.endswith((".png", ".jpg")):
            try: out.append((float(f[:-4]), f))
            except ValueError: pass
    return sorted(out)


def ke_hoach(d, refs, chung):
    """(giu {ten_png: ly_do}, png [(giay, ten)], mọi ảnh)"""
    ten = os.path.basename(d.rstrip("/"))
    ds = ds_anh(d); rec, ev = doc_td(d)
    png = [(t, f) for t, f in ds if f.endswith(".png")]
    khoang = {}
    def them(ld, a, b): khoang.setdefault(ld, []).append((a, b))
    them("hud0-3", 0, 3.0)
    hit = [r["t"] for r in rec if r.get("bb", 0) >= 0.30]; mag = []
    cf = os.path.join(d, "cuu_khung.json")
    if os.path.exists(cf):
        try: mag = [k["t"] for k in json.load(open(cf))["khung"] if k.get("mag", 0) >= 200]
        except Exception: pass
    if hit or mag:
        t_h = min(hit + mag); them("10s_truoc_trung", t_h - 10.0, t_h + 1.5)
    for r in [r for r in rec if r.get("chet")]:
        tm = r.get("t_mat", r["t"]) or r["t"]; them("10s_truoc_chet", tm - 10.0, r["t"] + 0.5)
    cells = {}; sk_moi = []; sk_no = []
    for i, r in enumerate(rec):
        for c in r.get("bong") or []: cells.setdefault(tuple(c), []).append(i)
    for c, idx in cells.items():
        run = [idx[0]]; runs = []
        for j in idx[1:]:
            if j - run[-1] <= 2: run.append(j)
            else: runs.append(run); run = [j]
        runs.append(run)
        for run in runs:
            if len(run) < 3: continue
            sk_moi.append(rec[run[0]]["t"]); sk_no.append(rec[min(run[-1] + 1, len(rec) - 1)]["t"])
    for ld, lst in (("bong_moi", sk_moi), ("bong_no", sk_no)):
        lst.sort()
        if len(lst) > CAP_BONG: lst = [lst[int(i * len(lst) / CAP_BONG)] for i in range(CAP_BONG)]
        for t0 in lst:
            ts = [t for t, f in png if t0 - 0.1 <= t <= t0 + 0.3]
            if ts:
                tm = min(ts, key=lambda t: abs(t - t0 - 0.05)); them(ld, tm - 0.0005, tm + 0.0005)
    seen = set()
    for t, s in ev:
        m = re.match(r"đi nhặt (\S+) ở \((\d+), (\d+)\)", s)
        if m:
            if m.groups() not in seen: seen.add(m.groups()); them("mon_thay", t - 0.5, t + 0.5)
        elif s.startswith("nhặt "): them("mon_nhat", t - 0.6, t + 0.6)
    for k in range(0, int((ds[-1][0] if ds else 0) // 5) + 1):
        tt = [t for t, f in png if 5 * k <= t < 5 * k + 5]
        if tt: tm = min(tt, key=lambda t: abs(t - (5 * k + 2.5))); them("5s", tm - 0.001, tm + 0.001)
    ref = refs.get(ten, set()) | chung
    giu = {}
    for t, f in png:
        if f[:-4] in ref: giu[f] = "tham_chieu"; continue
        for ld, lst in khoang.items():
            if any(a <= t <= b for a, b in lst): giu[f] = ld; break
    return giu, png, ds


def doi_thu_muc(d, giu, png, thuc):
    """doi PNG khong giu sang JPG. tra (so doi, byte PNG, byte JPG, loi)"""
    ten = os.path.basename(d.rstrip("/")); doi = b0 = b1 = loi = 0
    for t, f in png:
        if f in giu: continue
        p = os.path.join(d, f); j = p[:-4] + ".jpg"
        if os.path.exists(j): loi += 1; log(f"  {ten}/{f}: da co .jpg cung ten, bo qua"); continue
        a = cv2.imread(p)
        if a is None: loi += 1; log(f"  {ten}/{f}: khong doc duoc PNG, giu"); continue
        ok, b = cv2.imencode(".jpg", a, PAR)
        r = cv2.imdecode(b, 1) if ok else None
        if r is None or r.shape != a.shape or float(np.abs(a.astype(np.int16) - r).mean()) > 6: loi += 1; log(f"  {ten}/{f}: kiem giai ma lech, giu"); continue
        b0 += os.path.getsize(p); b1 += len(b)
        if not thuc: doi += 1; continue
        tmp = j + ".tmp"
        with open(tmp, "wb") as fo: fo.write(b.tobytes())
        c = cv2.imdecode(np.fromfile(tmp, np.uint8), 1)
        if c is None or c.shape != a.shape: os.remove(tmp); loi += 1; log(f"  {ten}/{f}: ghi JPG hong, giu PNG"); continue
        st = os.stat(p); os.rename(tmp, j); os.utime(j, (st.st_atime, st.st_mtime)); os.remove(p); doi += 1
    return doi, b0, b1, loi


def du_dieu_kien(ten):
    d = os.path.join(GHI, ten)
    if not os.path.isdir(d): return "khong phai thu muc"
    if ten[:13] >= BOQUA_TU: return f"lo dang chay (>= {BOQUA_TU})"
    if not os.path.exists(d + "/quyet_dinh.txt"): return "thieu quyet_dinh.txt"
    if time.time() - max([os.stat(os.path.join(d, f)).st_mtime for f in os.listdir(d)] + [os.stat(d).st_mtime]) < 900: return "sua trong 15 phut gan nhat"
    return None


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    thuc = "--thuc" in a; kho = "--kho" in a
    ds = sorted(os.listdir(GHI)) if ("--het" in a or kho) else [x.rstrip("/").split("/")[-1] for x in a if not x.startswith("--")]
    refs, chung = quet_tham_chieu()
    tong = [0, 0, 0, 0, 0]; ly = {}
    log(f"bat dau thuc={thuc} q={PAR} so thu muc {len(ds)} dia trong {dia_trong()/1e9:.1f} GB")
    for ten in ds:
        v = du_dieu_kien(ten)
        if v:
            if not kho: log(f"BO QUA {ten}: {v}")
            continue
        if thuc and dia_trong() < DIA_TOI_THIEU: log(f"DUNG: dia con {dia_trong()/1e9:.2f} GB < 3 GB"); break
        d = os.path.join(GHI, ten); giu, png, _ = ke_hoach(d, refs, chung)
        for f, l in giu.items(): ly[l] = ly.get(l, 0) + 1
        doi, b0, b1, loi = doi_thu_muc(d, giu, png, thuc)
        tong[0] += doi; tong[1] += len(giu); tong[2] += b0; tong[3] += b1; tong[4] += loi
        if not kho: log(f"{ten}: PNG {len(png)} giu {len(giu)} doi {doi} loi {loi}; {b0/1e6:.0f} MB -> {b1/1e6:.0f} MB; dia {dia_trong()/1e9:.1f} GB")
    log(f"XONG{' (kho)' if not thuc else ''}: doi {tong[0]} giu {tong[1]} loi {tong[4]}; PNG doi {tong[2]/1e9:.2f} GB -> JPG {tong[3]/1e9:.2f} GB; dia trong {dia_trong()/1e9:.1f} GB; giu theo ly do {ly}")
