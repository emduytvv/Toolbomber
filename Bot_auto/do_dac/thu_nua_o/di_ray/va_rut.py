"""LUAT VA VAT, buoc 1: rut tu ban ghi moi MAU cua minh: vi tri hinh (x, y), HUONG GAME DANG NHAN (o nho huong_nhan cua game, khong phai suy tu phim), luoi, bom. Chi doc.
   PY va_rut.py THU_MUC_RA BAN_GHI.jsonl.gz ...   -> THU_MUC_RA/<ten>.pkl = dict(
     A = mang [t, gio, x, y, hx, hy, ok, toc, i_luoi, i_bom],  L = [luoi],  B = [((c, r, id), ...)],
     Q = {id: (t hien, t mat, la bom minh, co doi o (lan / bay), x, y cua minh o mau TRUOC luc hien, x, y luc hien)})
   ok = song, khong nhot, khong guc, khong bi dao phim (rev), khong cuoi thu"""
import sys, os, json, gzip, pickle
import numpy as np

def rut(f):
    s = {}; T = []; D = {}; Q = {}; cu = None
    try:
        for l in gzip.open(f, "rt"):
            try: d = json.loads(l)
            except ValueError: break
            if "phim" in d or "sk" in d: continue
            s.update({k: d[k] for k in ("t", "gio", "nguoi", "bong", "luoi", "man", "huong_nhan") if k in d})
            if s.get("man") != 4 or not s.get("luoi") or not s.get("nguoi") or s.get("huong_nhan") is None: continue
            m = next((n for n in s["nguoi"] if n[0]), None)
            if m is None or cu is not None and s["t"] <= cu[0]: continue
            for b in s.get("bong") or []:
                D.setdefault(b[0], set()).add((b[1], b[2]))
                if b[0] not in Q: Q[b[0]] = [s["t"], s["t"], bool(b[6]), False, *(cu[1:] if cu else (m[5], m[6])), m[5], m[6]]
                Q[b[0]][1] = s["t"]
            cu = (s["t"], m[5], m[6])
            T.append((s["t"], s["gio"], m[5], m[6], *s["huong_nhan"], bool(m[11] and not m[10] and not m[12] and not m[4]), m[17] if isinstance(m[17], (int, float)) else 0, s["luoi"], tuple(sorted((b[1], b[2], b[0]) for b in s.get("bong") or []))))
    except (EOFError, OSError) as e: print("cat", f, e)
    for i, o in D.items(): Q[i][3] = len(o) > 1
    A = []; L = []; iL = {}; B = []; iB = {}
    for *a, luoi, K in T:
        if luoi not in iL: iL[luoi] = len(L); L.append(luoi)
        if K not in iB: iB[K] = len(B); B.append(K)
        A.append((*a, iL[luoi], iB[K]))
    return dict(A=np.array(A, float), L=L, B=B, Q=Q)

if __name__ == "__main__":
    ra = sys.argv[1]; os.makedirs(ra, exist_ok=True)
    for f in sys.argv[2:]:
        g = os.path.join(ra, os.path.basename(f).replace(".jsonl.gz", ".pkl"))
        if os.path.exists(g): continue
        z = rut(f)
        if len(z["A"]) > 100: pickle.dump(z, open(g, "wb"))
        print(os.path.basename(f), len(z["A"]), flush=True)
