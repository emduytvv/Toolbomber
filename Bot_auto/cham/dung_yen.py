"""% thoi gian DUNG YEN theo vi tri (khong dich qua 1 px trong +-40 ms) cua minh, tinh tu luc ray_bat (hoac --tu giay) toi het tran. argv: tep jsonl.gz[:giay bat dau] ..."""
import sys, gzip, json, bisect
def do(tep, tu=None):
    T = []; X = []; Y = []; bat = None; doan = []
    for l in gzip.open(tep, "rt", encoding="utf-8"):
        try: d = json.loads(l)
        except Exception: continue
        if d.get("sk") == "ray_bat" and bat is None: bat = d.get("gio")
        ng = d.get("nguoi")
        if ng:
            m = next((z for z in ng if z and z[0] is True), None)
            if m is not None and d.get("gio", 0) > 0:
                if T and d["gio"] < T[-1] - 5: T.clear(); X.clear(); Y.clear()      # dong cu cua tran truoc (gio 180): bo
                if not T or d["gio"] > T[-1]: T.append(d["gio"]); X.append(m[5]); Y.append(m[6])
    t0 = tu if tu is not None else bat
    if t0 is None: t0 = 0.0
    tong = dung = 0.0; dai = 0.0; bd = None; lau = []
    for i in range(len(T) - 1):
        if T[i] < t0: continue
        dt = min(T[i + 1] - T[i], 0.06); tong += dt
        a = bisect.bisect_left(T, T[i] - 0.04); b = bisect.bisect_right(T, T[i] + 0.04)
        yen = max(X[a:b]) - min(X[a:b]) <= 1.0 and max(Y[a:b]) - min(Y[a:b]) <= 1.0
        if yen:
            dung += dt
            if bd is None: bd = T[i]
        elif bd is not None: lau.append((round(T[i] - bd, 2), round(bd, 2))); bd = None
    lau.sort(reverse=True)
    return t0, tong, dung, lau, lac(T, X, Y, t0)


def lac(T, X, Y, t0):
    """LAC tai cho (dinh nghia cua Codex soi 24/12, #67): ba luot lien nhau cung truc, dao chieu hai lan, moi luot >= 2 px va <= 0,5 s, nghi giua hai luot <= 60 ms, ca ba nam trong khung 20 px -> (so dot, giay, [(giay dai, bat dau)])"""
    L = []                                                          # luot: [t0, t1, truc, dau, dai, xmin, xmax, ymin, ymax]
    for i in range(len(T) - 1):
        if T[i] < t0: continue
        dx, dy = X[i + 1] - X[i], Y[i + 1] - Y[i]
        if abs(dx) < 0.05 and abs(dy) < 0.05: continue
        tr = 0 if abs(dx) >= abs(dy) else 1; d = (dx, dy)[tr]; dau = 1 if d > 0 else -1
        if L and L[-1][2] == tr and L[-1][3] == dau and T[i] - L[-1][1] <= 0.06:
            z = L[-1]; z[1] = T[i + 1]; z[4] += abs(d)
        else: L.append([T[i], T[i + 1], tr, dau, abs(d), X[i], X[i], Y[i], Y[i]]); z = L[-1]
        z[5] = min(z[5], X[i], X[i + 1]); z[6] = max(z[6], X[i], X[i + 1]); z[7] = min(z[7], Y[i], Y[i + 1]); z[8] = max(z[8], Y[i], Y[i + 1])
    K = []
    for a, b, c in zip(L, L[1:], L[2:]):
        if not (a[2] == b[2] == c[2] and a[3] == -b[3] == c[3]): continue
        if min(a[4], b[4], c[4]) < 2.0 or max(a[1] - a[0], b[1] - b[0], c[1] - c[0]) > 0.5: continue
        if b[0] - a[1] > 0.06 or c[0] - b[1] > 0.06: continue
        if max(a[6], b[6], c[6]) - min(a[5], b[5], c[5]) > 20.0 or max(a[8], b[8], c[8]) - min(a[7], b[7], c[7]) > 20.0: continue
        if K and a[0] <= K[-1][1]: K[-1][1] = max(K[-1][1], c[1])
        else: K.append([a[0], c[1]])
    return len(K), sum(k[1] - k[0] for k in K), sorted(((round(k[1] - k[0], 2), round(k[0], 2)) for k in K), reverse=True)
for tep in sys.argv[1:]:
    tu = None
    if ".gz:" in tep: tep, tu = tep.rsplit(":", 1); tu = float(tu)      # tep.gz:GIAY = tinh tu giay do (tran khong co ray_bat: lay "Mang tu giay" dau tien cua cham/do_ray.py)
    t0, tong, dung, lau, (nl, sl, ll) = do(tep, tu)
    n3 = sum(1 for d, _ in lau if d >= 0.3)
    print("%s  LAC tai cho %d dot, %.2f s = %.1f %%  (dai nhat: %s)" % (tep.split("/")[-1][:15], nl, sl, 100 * sl / max(tong, 1e-9), ll[:3]))
    print("%s  tu giay %.1f  pha %.0f s  DUNG YEN %.1f %% (%.1f s)  dot >= 0,3 s: %d  5 dot dai nhat (giay dai, bat dau): %s" % (tep.split("/")[-1][:15], t0, tong, 100 * dung / max(tong, 1e-9), dung, n3, lau[:5]))
