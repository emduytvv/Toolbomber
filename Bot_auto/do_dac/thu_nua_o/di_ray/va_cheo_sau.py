"""LUAT VA VAT, buoc 4: O CHEO PHIA SAU bi chan (o truoc, o ben, o cheo truoc deu trong). Chi doc.   PY va_cheo_sau.py THU_MUC_PKL
   Moi lan giu 1 huong tu trong nua dau xa vat (vi tri qua tam o 0..12 px, lech >= 6 ngang / >= 10 doc ve phia vat) va tien >= 12 px: giu nguyen lech hay bi keo?"""
import sys, os, glob, collections
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import va_do as V
if __name__ == "__main__":
    C = collections.defaultdict(collections.Counter); VD = {}
    for f in sorted(glob.glob(sys.argv[1] + "/*.pkl")):
        z = V.nap(f); A = z["A"]; S = V.trang_thai(z); n = len(A); i = 1
        while i < n - 1:
            h = A[i, 4:6]
            if not A[i, 6] or (h[0] == 0) == (h[1] == 0): i += 1; continue
            j = i
            while j + 1 < n and (A[j + 1, 4:6] == h).all() and A[j + 1, 6] and A[j + 1, 0] - A[j, 0] < .05: j += 1
            ng = h[0] != 0; d = int(h[0] + h[1]); P, Q = (2, 3) if ng else (3, 2); k = i + 1
            while k < j - 2:
                p, q = A[k, P], A[k, Q]; cp, cq = int(p // 40), int(q // 40); t = (p - cp * 40 - 20) * d; e = q - cq * 40 - 20; s = 1 if e > 0 else -1
                if not (-.06 <= t <= 12 and abs(e) >= (6 if ng else 10)): k += 1; continue
                o = lambda a, b: V.o_(z["L"][int(A[k, 8])], S[k], *((a, b) if ng else (b, a)))
                if (o(cp - d, cq + s) not in "THBm") or o(cp, cq + s) != "." or o(cp + d, cq) != "." or o(cp + d, cq + s) != ".": k += 1; continue
                w = np.nonzero((A[k:j, P] - p) * d >= 12)[0]
                if len(w):
                    m = k + int(w[0]); dq = (A[m, Q] - q) * s; kh = ("NGANG" if ng else "DOC", ("xuong" if s > 0 else "len") if ng else ("phai" if s > 0 else "trai"), o(cp - d, cq + s)); C[kh]["giu duong" if abs(dq) < 1 else "bi keo"] += 1; VD.setdefault(kh, (z["ten"], round(float(A[k, 1]), 2)))
                k += 30 if len(w) else 5
            i = j + 1
    for k in sorted(C): print(*k, dict(C[k]), VD[k])
