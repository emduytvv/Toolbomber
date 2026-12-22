"""(cong_cu/mon_quet) chay: python mot.py LUOT... (cache du_lieu/cache_mon/<luot>.pkl), roi cum.py [nguong], export.py [min]. quet kho anh: tim cho thung vo (ô khoi True>=3 khung roi False>=4 khung), cat o 0.9 s va 2.0 s sau vo; giu neu vat the nam yen."""
import os, sys, glob, pickle
sys.path.insert(0, os.path.expanduser("~/BomberTool/train"))
import cv2, numpy as np
cv2.setNumThreads(1)
from nhan_dien.nhin_ban import khoi
from multiprocessing import Pool
GHI = os.path.expanduser("~/BomberTool/train/du_lieu/ghi")

def fg(a):
    h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
    wood = (h[..., 0] >= 8) & (h[..., 0] <= 30) & (h[..., 1] >= 60)
    return cv2.morphologyEx((~wood).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))

def crop(a, c, r):
    x, y = 20 + 40 * c, 70 + 40 * r
    return a[max(0, y - 28):y + 40, max(0, x - 8):x + 48]

def run(name):
    d = os.path.join(GHI, name); fs = []
    for p in glob.glob(d + "/0*.png") + glob.glob(d + "/0*.jpg"):
        try: fs.append((float(os.path.basename(p)[:-4]), p))
        except ValueError: pass
    fs.sort()
    if len(fs) < 20: return name, []
    K = []
    for t, p in fs:
        a = cv2.imread(p)
        K.append(khoi(a) if a is not None and a.shape[:2] == (632, 800) else None)
    out = []
    for r in range(13):
        for c in range(15):
            s = [None if k is None else bool(k[r, c]) for k in K]; i = 0
            while i < len(s):
                if s[i] is True and i >= 2 and all(x is True for x in s[i-2:i+1]):
                    j = i + 1
                    while j < len(s) and s[j] is True: j += 1
                    if j + 4 <= len(s) and all(x is False for x in s[j:j+4]):
                        tb = fs[j][0]; cs = []
                        for dt in (0.9, 2.0):
                            q = next((k for k in range(j, len(fs)) if fs[k][0] >= tb + dt), None)
                            if q is None: break
                            a = cv2.imread(fs[q][1])
                            if a is None: break
                            cs.append((fs[q][0], crop(a, c, r)))
                        if len(cs) == 2 and cs[0][1].shape == cs[1][1].shape == (68, 56, 3):
                            m1, m2 = fg(cs[0][1]), fg(cs[1][1])
                            s1, s2 = m1[10:62, 12:44].sum(), m2[10:62, 12:44].sum()
                            iou = (m1 & m2)[10:62, 12:44].sum() / max(1, (m1 | m2)[10:62, 12:44].sum())
                            if min(s1, s2) >= 150 and iou > 0.7 and m2.sum() < 1500:
                                out.append({"run": name, "tb": tb, "o": (c, r), "t2": cs[1][0], "img": cs[1][1]})
                    i = j
                else: i += 1
    return name, out

def tien(name):
    f = os.path.join(CACHE, name + ".pkl")
    if os.path.exists(f): return name, -1
    n, o = run(name)
    pickle.dump(o, open(f + ".tmp", "wb")); os.replace(f + ".tmp", f)
    return n, len(o)

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "du_lieu", "cache_mon")
if __name__ == "__main__":
    os.makedirs(CACHE, exist_ok=True)
    runs = sorted(os.listdir(GHI))
    runs = [r for r in runs if r[:8] in ("20261215", "20261216") and not r.startswith("20261216_1337") and "tap_boss" in r]
    with Pool(5, maxtasksperchild=4) as p:
        for name, n in p.imap_unordered(tien, runs):
            print(name, n, flush=True)
    allo = []
    for r in runs:
        f = os.path.join(CACHE, r + ".pkl")
        if os.path.exists(f): allo += pickle.load(open(f, "rb"))
    os.makedirs(os.path.expanduser("~/BomberTool/train/du_lieu/mon_trich"), exist_ok=True)
    pickle.dump(allo, open(os.path.expanduser("~/BomberTool/train/du_lieu/mon_trich/ung_vien.pkl"), "wb"))
    print("tong", len(allo))
