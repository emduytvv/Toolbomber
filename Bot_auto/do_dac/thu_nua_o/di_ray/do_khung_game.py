"""DO TU BAN GHI (chi doc): khung game dai bao nhieu, cong cu doc cach may khung, phim gui di bao lau thi than di theo. So nay nam trong mo_phong.Phim va lai_ray.P_TRE / P_DOC.
    PY -I do_khung_game.py [ban ghi ...]      mac dinh: 3 tran lo 27 + 3 tran thu tay lai 23/12"""
import gzip, json, collections, glob, sys, bisect
B = "/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"; H = {124: (1, 0), 123: (-1, 0), 125: (0, 1), 126: (0, -1)}


def q(X): X = sorted(X); return (len(X), [round(X[int(len(X) * p)], 1) for p in (.05, .25, .5, .75, .9, .97)]) if X else None
def so_khung(ms): return 1 if ms < 13 else 2 if ms < 23.5 else 3 if ms < 31 else round(ms / 8.33)


def main():
    F = sys.argv[1:] or [B + "20261223_%s_pro.jsonl.gz" % t for t in ("095952", "100307", "100621")] + sorted(glob.glob(B + "20261223_16*_thu_game_ray.jsonl.gz")); R = collections.defaultdict(list); J = collections.Counter(); G = collections.Counter(); CP = []; TR = collections.defaultdict(collections.Counter)
    for f in F:
        P = []; PH = []
        for l in gzip.open(f, "rt"):
            e = json.loads(l)
            if "nguoi" in e and e.get("gio", 0) > 5:
                m = next((n for n in e["nguoi"] if n[0]), None)
                if m: P.append((e["t"], m[5], m[6], m[17]))
            if "phim" in e and e["phim"][0] in H: PH.append((e["t"], e["phim"][0], e["phim"][1]))
        for a, b in zip(P, P[1:]):
            dt = 1000 * (b[0] - a[0]); v = 33.38 * max(b[3], 1); dx, dy = abs(b[1] - a[1]), abs(b[2] - a[2]); G[so_khung(dt)] += dt < 40
            if dt < 40 and min(dx, dy) < .05 and .3 < max(dx, dy) < 14: g = 1000 * (dx + dy) / v; R[int(dt // 4) * 4].append(g); J[so_khung(dt) == round(g / 8.33)] += 1
        t = [p[0] for p in P]; down = [(a, k) for a, k, u in PH if u == 1]
        for (tp, k), nx in zip(down, down[1:] + [(1e18, 0)]):                  # doi phim sang truc khac: than con di theo phim cu may khung
            i = bisect.bisect_right(t, tp)
            if i < 3 or i + 6 >= len(P) or P[i][0] - P[i - 1][0] > .04: continue
            vx, vy = H[k]; a, b = P[i - 2], P[i - 1]; ox, oy = b[1] - a[1], b[2] - a[2]; L = abs(ox) + abs(oy)
            if L < .3 or abs(ox) > .05 and abs(oy) > .05 or abs(ox * vx + oy * vy) > .3: continue
            ox /= L; oy /= L; v = 33.38 * max(b[3], 1) / 120; CP.append(1000 * (tp - P[i - 1][0])); cu = 0.0
            for j in range(i, i + 7):
                if P[j][0] > nx[0]: break
                m = (P[j][1] - P[j - 1][1]) * vx + (P[j][2] - P[j - 1][2]) * vy; cu += (P[j][1] - P[j - 1][1]) * ox + (P[j][2] - P[j - 1][2]) * oy
                if m > .3: TR[so_khung(1000 * (P[i][0] - P[i - 1][0])), min(int(1000 * (P[i][0] - tp) // 3) * 3, 12)][max(round(cu / v), 0)] += 1; break
    print("than di duoc bao nhieu ms (px / toc) giua hai lan doc, theo khoang doc (ms): so mau, [p5 p25 p50 p75 p90 p97]")
    for k in sorted(R): print("   %2d-%2d" % (k, k + 4), q(R[k]))
    n = sum(G.values()); print("doc cach may khung:", {k: round(v / n, 3) for k, v in sorted(G.items())}, "| luat dem khung dung %.0f %%" % (100 * J[True] / sum(J.values()))); print("tu luc doc toi luc phim gui di (ms):", q(CP)); T = collections.Counter()
    for k in sorted(TR): n = sum(TR[k].values()); print("   mau ke cach %d khung, phim gui truoc mau ke >= %2d ms: %4d lan, so khung con di theo phim cu" % (*k, n), {a: round(b / n, 2) for a, b in sorted(TR[k].items())}); T.update(TR[k])
    n = sum(T.values()); print("tat ca:", n, {a: round(b / n, 3) for a, b in sorted(T.items())})


if __name__ == "__main__": main()
