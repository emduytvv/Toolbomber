"""gom nhom: can giua theo tam mang vat the, tuong quan chuan hoa (khong tim kiem), tham lam."""
import os, sys, pickle, json
import cv2, numpy as np
from quet import fg
D = os.path.expanduser("~/BomberTool/train/du_lieu/mon_trich/")
import glob
ung = []
for f in sorted(glob.glob(D.replace("mon_trich", "cache_mon") + "*.pkl")): ung += pickle.load(open(f, "rb"))
print(len(ung), "ung vien")
V = []; M = []
for u in ung:
    a = u["img"]; m = fg(a)
    ys, xs = np.nonzero(m[8:60, 8:48]); 
    cy, cx = int(ys.mean()) + 8, int(xs.mean()) + 8
    P = np.pad(a, ((24, 24), (24, 24), (0, 0)), mode="edge"); Pm = np.pad(m, ((24, 24), (24, 24)))
    t = P[cy:cy + 48, cx:cx + 48].astype(np.float32); mm = cv2.dilate(Pm[cy:cy + 48, cx:cx + 48], np.ones((3, 3), np.uint8)).astype(np.float32)
    t = cv2.resize(t, (24, 24), interpolation=cv2.INTER_AREA); mm = cv2.resize(mm, (24, 24), interpolation=cv2.INTER_AREA)
    u["cx"], u["cy"] = cx, cy
    v = (t * mm[..., None]); v = v.reshape(-1)
    V.append(v); M.append(mm.reshape(-1))
V = np.array(V); 
V = V - V.mean(1, keepdims=True); V /= (np.linalg.norm(V, axis=1, keepdims=True) + 1e-6)
S = V @ V.T
TH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.85
n = len(ung); lab = -np.ones(n, int); order = np.argsort(-(S > TH).sum(1)); reps = []
for i in order:
    if lab[i] >= 0: continue
    mem = np.nonzero((S[i] > TH) & (lab < 0))[0]
    lab[mem] = len(reps); reps.append(i)
groups = {}
for i, l in enumerate(lab): groups.setdefault(int(l), []).append(i)
G = sorted(groups.values(), key=lambda g: -len(g))
print("nhom", len(G), "nhom>=3:", sum(len(g) >= 3 for g in G), "ca le:", sum(len(g) for g in G if len(g) < 3))
pickle.dump({"ung": ung, "nhom": G, "th": TH}, open(D + "nhom.pkl", "wb"))
