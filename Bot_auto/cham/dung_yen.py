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
    return t0, tong, dung, lau
for tep in sys.argv[1:]:
    tu = None
    if ".gz:" in tep: tep, tu = tep.rsplit(":", 1); tu = float(tu)      # tep.gz:GIAY = tinh tu giay do (tran khong co ray_bat: lay "Mang tu giay" dau tien cua cham/do_ray.py)
    t0, tong, dung, lau = do(tep, tu)
    n3 = sum(1 for d, _ in lau if d >= 0.3)
    print("%s  tu giay %.1f  pha %.0f s  DUNG YEN %.1f %% (%.1f s)  dot >= 0,3 s: %d  5 dot dai nhat (giay dai, bat dau): %s" % (tep.split("/")[-1][:15], t0, tong, 100 * dung / max(tong, 1e-9), dung, n3, lau[:5]))
