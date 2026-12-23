"""LUAT VA VAT, buoc 3. Chi doc.   PY va_bom_de.py THU_MUC_PKL E.pkl
   A. BOM DE: bom hien ra luc HOP40 (o vuong 40 x 40 tam (x, y)) cua minh dang de len o do va chua roi han. Giu 1 phim >= 50 ms (bo 2 mau dau, 1 mau cuoi cua quang giu phim: buoc ~3 px theo phim kia), quanh minh khong co vat chan nao khac: di binh thuong hay bi keo / khung?
   B. QUAY LAI: bom do sau khi HOP40 da roi han, minh ep phim ve phia no: vao lai duoc khong?
   C. TRUOT SANG LAN BEN: o truoc chan, o cheo trong, giu phim >= 40 ms sau khi cham giua o: truot tu lech bao nhieu px, toc bao nhieu"""
import sys, os, glob, pickle, collections
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import va_do as V
CH = lambda o: o not in ".L?"

if __name__ == "__main__":
    E = collections.defaultdict(list); [E[q["ten"]].append(q) for q in pickle.load(open(sys.argv[2], "rb"))]
    C = collections.defaultdict(collections.Counter); BD = collections.defaultdict(list); QL = collections.Counter(); VQ = []; F = collections.defaultdict(collections.Counter); T = []; hut = collections.Counter()
    for f in sorted(glob.glob(sys.argv[1] + "/*.pkl")):
        z = V.nap(f); A = z["A"]; S = V.trang_thai(z); Q = z["Q"]; n = len(A); i = 1
        def quanh(k):
            x, y = A[k, 2:4]; c0, r0 = int(x // 40), int(y // 40); l = z["L"][int(A[k, 8])]
            return [(c, r, o) for c in range(c0 - 2, c0 + 3) for r in range(r0 - 2, r0 + 3) if V.de40(x, y, c, r) > -14 and (o := V.o_(l, S[k], c, r)) != "."]
        while i < n - 1:
            h = A[i, 4:6]
            if not A[i, 6] or (h[0] == 0) == (h[1] == 0): i += 1; continue
            j = i
            while j + 1 < n and (A[j + 1, 4:6] == h).all() and A[j + 1, 6] and A[j + 1, 0] - A[j, 0] < .05: j += 1
            ng = h[0] != 0; d = int(h[0] + h[1]); k = i + 2; j1 = j - 1                       # bo mau CUOI: vi tri da theo phim moi ma o huong_nhan chua kip doi (doc cung khung)
            while k < j1:
                ds = quanh(k)
                if len(ds) != 1 or ds[0][2] != "m": hut["mau quanh minh co vat khac / khong co bom de"] += 1; k += 1; continue
                m = k
                while m < j1 and quanh(m + 1) == ds: m += 1
                c, r, _ = ds[0]; dt = A[m, 0] - A[k, 0]
                if dt >= .05:
                    x, y = A[k, 2:4]; X, Y = A[m, 2:4]; v = max(A[k, 7] * 33.35, 100); par = ((X - x) if ng else (Y - y)) * d; per = abs((Y - y) if ng else (X - x)); b = next(b for cc, rr, b in z["B"][int(A[k, 9])] if (cc, rr) == (c, r))
                    rel = ((c * 40 + 20 - x) if ng else (r * 40 + 20 - y)) * d; per0 = abs((r * 40 + 20 - y) if ng else (c * 40 + 20 - x)); trong = int(x // 40) == c and int((y + 4) // 40) == r
                    vt = "1 minh dang O TRONG o bom" if trong else "2 o ngoai, dam thang VAO bom" if rel > 20 else "3 o ngoai, chay DOC THEO canh bom" if per0 > 20 else "4 o ngoai, di RA xa"
                    kq = "BI KEO > 1 px" if per > 1 else "binh thuong" if par > .8 * v * dt else "cham / khung"; kh = (vt, "NGANG" if ng else "DOC", "bom minh" if Q[b][2] else "bom may"); C[kh][kq] += 1
                    if kq[0] == "B": BD[kh].append((z["ten"], round(float(A[k, 1]), 2), "(%.1f, %.1f) -> (%.1f, %.1f)" % (x, y, X, Y), "bom", (c, r)))
                else: hut["quang < 50 ms"] += 1
                k = m + 1
            x, y = A[i + 1, 2:4] if i + 1 < n else A[i, 2:4]                                          # B: quay lai
            for c, r, b in z["B"][int(A[i, 9])]:
                q = Q[b]
                if S[i].get((c, r)) != "B" or V.de40(q[6], q[7], c, r) <= .05 or j - i < 5: continue      # bom tung de, nay da roi
                kc = (((c * 40 + 20 - x) if ng else (r * 40 + 20 - y)) * d) - 40; ngg = abs((r * 40 + 20 - y) if ng else (c * 40 + 20 - x))
                if not (-.06 <= kc <= 12 and ngg < 38) or A[j, 0] - A[i, 0] < kc / 333 + .03: continue
                e = max((V.de40(A[u, 2], A[u, 3], c, r) for u in range(i, j + 1) if (c, r) in S[u]), default=0); w = "VAO LAI DUOC (de > 2 px)" if e > 2 else "bi chan"; QL[w] += 1
                if e > 2: VQ.append((z["ten"], round(float(A[i, 1]), 2), "(%.1f, %.1f)" % (x, y), (c, r), round(float(e), 1)))
            i = j + 1
        for q in E[z["ten"]]:                                                                       # C
            if not (CH(q["o"][0]) and q["o"][1] == "."): continue
            a, b = q["i"], q["j"]; s = 1 if q["e"] > 0 else -1; cot = 3 if q["ng"] else 2; k = a + int(np.nonzero(A[a:b + 1, 0] - A[a, 0] <= .15)[0][-1]); dq = (A[k, cot] - A[a, cot]) * s; dur = A[k, 0] - A[a, 0]
            if dq <= 1.5 and dur < .04: hut["ep vao vat < 40 ms"] += 1; continue
            F["NGANG" if q["ng"] else "DOC", int(np.floor(q["e"]))]["truot" if dq > 1.5 else "yen"] += 1
            if dq > 12: T.append(dq / dur)
    print("== A. BOM DE (bom hien luc o vuong 40 cua minh dang de len)"); [print("  ", *k, dict(C[k]), *BD[k][:2]) for k in sorted(C)]
    print("== B. QUAY LAI bom da roi han:", dict(QL), VQ[:8])
    print("== C. TRUOT SANG LAN BEN, lech (px, + = xuong / phai): truot / tong")
    for g in ("NGANG", "DOC"): print("  ep", g, "  ".join("%d: %d/%d" % (k[1], F[k]["truot"], sum(F[k].values())) for k in sorted(F) if k[0] == g))
    print("   toc truot px/s p10 p50 p90", np.percentile(T, (10, 50, 90)).round(), "n", len(T)); print("bo:", dict(hut))
