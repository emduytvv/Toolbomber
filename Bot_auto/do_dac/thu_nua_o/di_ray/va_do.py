"""LUAT VA VAT, buoc 2: dem tu cac tep .pkl cua va_rut.py. Chi doc.   PY va_do.py THU_MUC_PKL [--vd] [--luu TEP.pkl]
   HOP40 = o vuong 40 x 40 tam (x, y) (dung bang 1 o). Moi con so duoi day dem theo HOP40, vi do thay no la bien va vat (bang 3).
   SU KIEN "qua tam o": dang giu MOT huong h khong doi (huong_nhan cua game), vi tri theo truc h cham duong giua o (x hoac y = 40k + 20) roi HOP40 sap lan sang cot / hang moi.
     truoc = o ngay truoc mat (hang / cot co tam GAN minh nhat), cheo = o canh "truoc" ve phia minh dang lech. e = do lech vuong goc so voi tam hang / cot do (-20..20; + = xuong / phai)
   Ket qua (chi tinh khi h con giu): THANG (tien >= 8 px, lech doi < 1 px) | KEO (dung tien, bi dich ve tam lan minh) | TRUOT (bi dich sang lan ben) | DUNG (>= 80 ms khong nhuc nhich) | DO (doi phim truoc khi ro)
   Loai o: '.' trong, T tuong, H thung, M ngoai san, B bom da nam san (HOP40 cua minh chua de len no, hoac da roi han), m bom HIEN RA luc HOP40 dang de len no va chua roi han. Bom lan / bay: bo."""
import sys, os, glob, pickle, collections
import numpy as np

def nap(f):
    z = pickle.load(open(f, "rb")); A = z["A"]; g = A[:, 1]; k = len(A)                              # het tran chinh: gio nhay lui ve 180 (map thuong) -> cat
    j = np.nonzero(np.diff(g) < -3)[0]; dau = int(j[0]) + 1 if len(j) and j[0] < 200 else 0; sau = [q for q in j if q >= 200]; k = int(sau[0]) + 1 if sau else k
    z["A"] = A[dau:k]; z["ten"] = os.path.basename(f)[:-4]; return z

def de40(x, y, c, r): return min(40 - abs(x - c * 40 - 20), 40 - abs(y - r * 40 - 20))               # px HOP40 de len o (canh ngan); <= 0: khong de

def trang_thai(z):
    """moi mau: {(c, r): ky tu} cua bom, tinh 'm' / 'B' theo HOP40"""
    A = z["A"]; Q = z["Q"]; con = {}; ra = []
    for a in A:
        d = {}
        for c, r, b in z["B"][int(a[9])]:
            v = de40(a[2], a[3], c, r) > .05
            if b not in con: con[b] = v
            elif con[b] and not v: con[b] = False
            d[(c, r)] = "L" if Q[b][3] else "m" if con[b] else "B"
        ra.append(d)
    return ra

def o_(l, bom, c, r):
    if not (0 <= c < 15 and 0 <= r < 13): return "M"
    if (c, r) in bom: return bom[(c, r)]
    return {"0": ".", "1": "T", "2": "H"}.get(l[r * 15 + c], "?")

def su_kien(z, S=None):
    A = z["A"]; L = z["L"]; S = S or trang_thai(z); n = len(A); ra = []; bo = collections.Counter(); i = 1
    while i < n - 1:
        h = (int(A[i, 4]), int(A[i, 5]))
        if not A[i, 6] or (h[0] == 0) == (h[1] == 0): i += 1; continue
        j = i
        while j + 1 < n and A[j + 1, 4] == h[0] and A[j + 1, 5] == h[1] and A[j + 1, 6] and A[j + 1, 0] - A[j, 0] < .05: j += 1
        ng = h[0] != 0; d = h[0] + h[1]; p = A[i:j + 1, 2 if ng else 3] * d; q = A[i:j + 1, 3 if ng else 2]; t = A[i:j + 1, 0]; k = 0      # p tang dan theo huong chay
        while k < len(p) - 1:
            moc = np.floor((p[k] - 20 * d) / 40 + 1e-3) * 40 + 20 * d                                 # duong tam o o ngay SAU / dung cho minh (theo p)
            if p[k] - moc > .06: moc += 40                                                          # da qua: cho duong tam ke tiep
            w = np.nonzero(p[k:] >= moc - .06)[0]
            if not len(w): break
            a = k + int(w[0])                                                                      # mau dau tien cham / qua duong tam
            tr = max(a - 1, 0); T0 = t[a]; e0 = q[tr] if a else q[a]; cot = int(round((moc * d - 20) / 40)); hang = int(np.floor(e0 / 40)); e = e0 - hang * 40 - 20; s = 1 if e > 0 else -1
            def nhin(m):
                u = i + m; l = L[int(A[u, 8])]; b = S[u]; f = (lambda c, r: o_(l, b, c, r)) if ng else (lambda r, c: o_(l, b, c, r)); return f(cot + d, hang), f(cot + d, hang + s), f(cot, hang + s), f(cot, hang)
            v0 = nhin(tr); kq = None; m = a; te = None
            while m < len(p):
                if nhin(m)[:2] != v0[:2]:
                    kq = "VAT DOI"; break
                tien = p[m] - moc; dq = (q[m] - e0) * s
                if tien >= 8: kq = ("THANG" if abs(dq) < 1 else "KEO" if abs(q[m] - hang * 40 - 20) < 1 else "TRUOT" if abs(q[m] - (hang + s) * 40 - 20) < 1 else "LECH"); break
                if te is None and tien > .06 and m > a: te = t[m]
                if t[m] - T0 > .08 and abs(q[m] - q[max(a, m - 8)]) < .3 and tien < .06: kq = "DUNG"; break
                m += 1
            if kq is None: dq = (q[-1] - e0) * s; kq = "DO keo" if dq < -1 else "DO truot" if dq > 1 else "DO"; m = len(p) - 1
            ra.append(dict(ten=z["ten"], gio=A[i + a, 1], ng=ng, d=d, e=e, o=v0, kq=kq, x=A[i + tr, 2], y=A[i + tr, 3], giu=T0 - t[0], cho=(t[m] - T0) - (p[m] - moc) / max(A[i + a, 7] * 33.35, 100), cot=cot, hang=hang, i=i + a, j=i + m))      # cho = giay mat them so voi chay thang
            k = max(m, a + 1)
            if p[min(k, len(p) - 1)] - moc < .06: break                                              # con dung o duong tam: het lan nay
        i = j + 1
    return ra

DAI = ((0, .5), (.5, 2), (2, 6), (6, 11), (11, 16), (16, 20.01)); DAID = ((0, .5), (.5, 4), (4, 10), (10, 14), (14, 20.01))
def dai(e, D): return next("%g-%g" % (a, round(b)) if b > 1 else "0" for a, b in D if a <= abs(e) < b)

if __name__ == "__main__":
    TM = sys.argv[1]; E = []; n = 0; P40 = collections.defaultdict(collections.Counter); P32 = collections.defaultdict(collections.Counter); VD = collections.defaultdict(list)
    for f in sorted(glob.glob(TM + "/*.pkl")):
        z = nap(f); S = trang_thai(z); A = z["A"]; E += su_kien(z, S); lc = tl = None
        for a, b in zip(A, S):                                                                    # bang 3: px de
            if not a[6]: continue
            l = z["L"][int(a[8])]; n += 1
            if lc is not None and l != lc: tl = a[0]
            lc = l
            if tl is not None and a[0] - tl < .15: continue                                         # thung vua vo / vua bi day
            c0, r0 = int(a[2] // 40), int(a[3] // 40); M4 = {}; M3 = {}
            for c in range(c0 - 1, c0 + 2):
                for r in range(r0 - 1, r0 + 2):
                    k = o_(l, b, c, r)
                    if k in ".L?": continue
                    v = de40(a[2], a[3], c, r)
                    if v > .05: M4[k] = max(M4.get(k, 0), v)
                    dx = 36 - abs(a[2] - c * 40 - 20); dy = min(a[3] + 19, r * 40 + 40) - max(a[3] + 4, r * 40)
                    if dx > .05 and dy > .05: M3[k] = max(M3.get(k, (0, 0)), (round(min(dx, dy), 1), 0))
            for k, v in M4.items():
                P40[k]["<0,5" if v < .5 else "0,5-2" if v < 2 else "2-4" if v < 4 else "4-10" if v < 10 else ">=10"] += 1
                if v >= 2 and k != "m": VD[k].append((z["ten"], round(a[1], 2), round(a[2], 1), round(a[3], 1), round(v, 1)))
            for k, v in M3.items(): P32[k]["<0,5" if v[0] < .5 else "0,5-2" if v[0] < 2 else "2-4" if v[0] < 4 else ">=4"] += 1
    if "--luu" in sys.argv: pickle.dump(E, open(sys.argv[sys.argv.index("--luu") + 1], "wb"))
    print("mau", n, "su kien qua tam o", len(E))
    print("\n== BANG 3: so MAU ma HOP40 / than 32x15 de len o chan, theo px de"); [print("  HOP40", k, dict(v)) for k, v in P40.items()]; [print("  THAN ", k, dict(v)) for k, v in P32.items()]
    for k, v in VD.items():
        u = None; g = []
        for q in v:
            if u is None or q[0] != u[0] or abs(q[1] - u[1]) > .3: g.append(q)
            u = q
        print("  de >= 2 px len", k, ": so lan", len(g), g[:12] if "--vd" in sys.argv else g[:3])
    for ten, loc in (("BANG 1-2-4: TRUOC trong, CHEO chan", lambda o: o[0] == "." and o[1] not in ".L?"), ("TRUOC trong, CHEO trong, BEN (cung cot / hang) chan", lambda o: o[0] == "." and o[1] == "." and o[2] not in ".L?"), ("TRUOC chan, CHEO trong", lambda o: o[0] not in ".L?" and o[1] == "."), ("ca hai chan", lambda o: o[0] not in ".L?" and o[1] not in ".L?"), ("ca hai trong, ben trong (doi chung)", lambda o: o[:3] == (".", ".", "."))):
        print("\n==", ten); C = collections.defaultdict(collections.Counter); W = collections.defaultdict(list)
        for q in E:
            if not loc(q["o"]) or q["giu"] < 0: continue
            D = DAI if q["ng"] else DAID; h = ("PHAI" if q["d"] > 0 else "TRAI") if q["ng"] else ("XUONG" if q["d"] > 0 else "LEN")
            vat = q["o"][1] if ten[0] == "B" else q["o"][2] if "BEN" in ten else q["o"][0] if "TRUOC chan" in ten else "".join(sorted(q["o"][:2])) if "hai chan" in ten else "-"
            k = ("NGANG" if q["ng"] else "DOC", h if "--huong" in sys.argv else "", vat, ("xuong" if q["e"] > 0 else "len") if q["ng"] else ("phai" if q["e"] > 0 else "trai"), dai(q["e"], D)); C[k][q["kq"]] += 1
            if q["kq"] in ("KEO", "TRUOT"): W[k].append(q["cho"])
        for k in sorted(C, key=lambda k: (k[:4], float(k[4].split("-")[0]))): print("  ", *k, dict(C[k]), "| mat them ms p50 %.0f p90 %.0f" % tuple(1000 * np.percentile(W[k], (50, 90))) if W[k] else "")
