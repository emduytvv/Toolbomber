"""SOI tung ca chong tia >= 316 px2 cua mo_phong.py: o chay do nao biet truoc bao lau, bot ray dang lam gi truoc do. PY -I mo_phong_soi.py SAN.pkl RA.pkl [so ca in chi tiet]"""
import sys, os, pickle, bisect
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.abspath(os.path.join(D, "../../../nao_pro"))]; sys.dont_write_bytecode = True
import ray


def bao_truoc(N, tn, o, t):
    """o co tia luc t: gio tia BAT DAU, va lich da bao truoc bao nhieu giay (lien tuc toi luc chay)"""
    i = bisect.bisect_right(tn, t) - 1
    while i > 0 and o in N[i]["tia"]: i -= 1
    on = tn[min(i + 1, len(tn) - 1)]; k = i
    while k > 0 and any(a <= on <= b for a, b in N[k]["khoang"][o]): k -= 1
    return on, on - tn[k + 1] if k < i else 0.0


def main():
    S = pickle.load(open(sys.argv[1], "rb")); R = pickle.load(open(sys.argv[2], "rb")); N = S["N"]; tn = [n["t"] for n in N]; V = R["V"]; tv = [v[0] for v in V]; ct = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    for c in R["ca"]:
        ot = [(o, *bao_truoc(N, tn, o, c["t"])) for o in c["o_chay"]]; i = bisect.bisect_right(tv, c["t"]) - 1; n = N[V[i][4]]
        that = ray.chong(n["x"], n["y"], set(n["tia"])); print("CA", R["tran"], "gio %.2f" % c["gio"], "px2 %.0f" % c["px2"], "khung", c["khung"], "viec", c["viec"], "ly", c["ly"], "| o chay (cot,hang): tia bat dau truoc luc dinh; lich bao truoc:", [("%d,%d" % (o % 15, o // 15), "%.2f" % (c["t"] - on), "%.2f" % b) for o, on, b in ot], "| bot that luc do chong %.0f o %.0f,%.0f khien %s" % (that, n["x"], n["y"], n["khien"]))
        if ct:
            cu = None
            for j in range(max(i - 60, 0), i + 3):
                z = R["ly"][j]; k = (z[0], z[1], z[2])
                if k != cu: v = V[j]; m = N[v[4]]; print("     %.3f (%.0f, %.1f) %s phim %s dich %s viec %s hut %s bac %s | o than %s tia %s tuyen %s" % (v[1], v[2], v[3], z[0], z[1], z[2] and (z[2] % 15, z[2] // 15), z[3], z[4], z[5], [((o % 15, o // 15), [(round(a - m["now"], 2), round(b - m["now"], 2)) for a, b in m["khoang"][o]]) for o in ray.o_than(v[2], v[3])], [(o % 15, o // 15) for o in m["tia"] if o in ray.o_than(v[2], v[3])], [("%s%d,%d" % (ray.loai(q), ray.XEP[q] % 15, ray.XEP[q] // 15) if q >= 0 else "-") for q in R["tuyen"][j][0][R["tuyen"][j][1]:]][:6])); cu = k
            ct -= 1


if __name__ == "__main__": main()
