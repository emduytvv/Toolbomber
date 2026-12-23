"""LAC TAI CHO theo dinh nghia cua Codex (soi 4 #67): ba luot lien nhau cung truc, dao chieu hai lan, moi luot >= 2 px va <= 0,5 s, nghi giua hai luot <= 60 ms, ca ba nam trong khung 20 px; phan chong nhau gop lai.
    do_lac.py BAN_GHI.jsonl.gz ..      ban ghi that, tu luc ray_bat
    do_lac.py --kq THU_MUC_KQ HAT,HAT  ket qua mo_phong.py"""
import sys, gzip, json, glob, pickle
def dot(Q, rong=20., it=2., dai=.5, nghi=.06):
    """Q = [(t, x, y)] -> [(tu, toi)] cac dot lac da gop"""
    L = []                                                 # luot: [truc, chieu, t0, t1, x0, y0, x1, y1]
    for (t, x, y), (u, v, w) in zip(Q, Q[1:]):
        if not 0 < u - t < .1: L.append(None); continue
        dx, dy = v - x, w - y
        if abs(dx) + abs(dy) < .05: continue
        a = 0 if abs(dx) >= abs(dy) else 1; c = 1 if (dx, dy)[a] > 0 else -1; p = L[-1] if L else None
        if p and p[0] == a and p[1] == c and t - p[3] <= nghi: p[3], p[6], p[7] = u, v, w
        else: L.append([a, c, t, u, x, y, v, w])
    R = []; L = [z for z in L if z is None or abs(z[6] - z[4]) + abs(z[7] - z[5]) >= it]
    for p, q, r in zip(L, L[1:], L[2:]):
        if None in (p, q, r) or not (p[0] == q[0] == r[0] and p[1] == r[1] == -q[1]) or any(z[3] - z[2] > dai for z in (p, q, r)) or q[2] - p[3] > nghi or r[2] - q[3] > nghi: continue
        X = [z[k] for z in (p, q, r) for k in (4, 6)]; Y = [z[k] for z in (p, q, r) for k in (5, 7)]
        if max(X) - min(X) > rong or max(Y) - min(Y) > rong: continue
        if R and p[2] <= R[-1][1] + 1e-6: R[-1] = (R[-1][0], max(R[-1][1], r[3]))
        else: R.append((p[2], r[3]))
    return R
def ban_ghi(f):
    """-> [(t, x, y)] cua minh tu luc ray_bat (khong co thi ca tran), [(t, chu, viec)]"""
    Q = []; bat = None; C = []
    for l in gzip.open(f, "rt"):
        try: z = json.loads(l)
        except ValueError: continue
        if z.get("sk") == "ray_bat": bat = z["t"]
        if z.get("sk") == "ray_chu": C.append((z["t"], z.get("chu"), z.get("viec")))
        if isinstance(z.get("nguoi"), list):
            for n in z["nguoi"]:
                if n[0]: Q.append((z["t"], n[5], n[6], z.get("gio")))
    return [q for q in Q if bat is None or q[0] >= bat], C
if __name__ == "__main__":
    if sys.argv[1] == "--kq":
        n = g = T = 0
        for f in sorted(q for h in sys.argv[3].split(",") for q in glob.glob("%s/r_*_h%s.pkl" % (sys.argv[2], h))): V = pickle.load(open(f, "rb"))["V"]; Q = [(v[1], v[2], v[3]) for v in V]; R = dot(Q); n += len(R); g += sum(b - a for a, b in R); T += Q[-1][0] - Q[0][0]
        print("%s: lac %d dot, %.1f giay tren %.0f = %.2f %%" % (sys.argv[2], n, g, T, 100 * g / T))
    else:
        for f in sys.argv[1:]: Q, _ = ban_ghi(f); R = dot([q[:3] for q in Q]); T = sum(b[0] - a[0] for a, b in zip(Q, Q[1:]) if 0 < b[0] - a[0] < .1); print(f[-28:-12], "lac %d dot, %.2f giay tren %.0f = %.2f %%" % (len(R), sum(b - a for a, b in R), T, 100 * sum(b - a for a, b in R) / T))
