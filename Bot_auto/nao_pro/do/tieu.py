"""mọi cú PHI TIÊU đã ghi: dự báo cũ (địch đứng ô cũ lúc bấm) và mới (địch ở đâu lúc TIA TỚI) so với máy dính thật.  python tieu.py"""
from chung import *; from mo_hinh import NO; from nap_mon import nap_mon
vong_ = nap_mon("vong")[0]
def moi(m, tr, vung, o, no, boom, than=False):
    """tổng xác suất dính theo GIÂY DƯ để địch chạy ra khỏi vùng trước khi tia TỚI thân nó (máy thấy tiêu bay là chạy ngay: 16 / 59 cú còn máy trong vùng)"""
    U = sum(1 << i for i in vung); bg = sum(1 << b[1] for b in m[5]); xau = sum(1 << z[0] for z in {(q[0],) for q in m[6] if q[1] > .1}); s = 0; ds = []
    for e in tr.dich(m):
        x, y = e[2], e[3]; c = o_cua(x, y)
        if not U >> c & 1: ds.append(None); continue
        d = abs(c % 15 - o % 15) + abs(c // 15 - o // 15); g = vong_.giay_du_than(m[2], bg & ~(1 << c), c, x, y, max(33.3 * e[4], 120), U, xau, no, o) if than else vong_.giay_du(m[2], bg & ~(1 << c), c, x, y, max(33.3 * e[4], 120), U, xau, no + .033 * max(0, d - 1)); p = vong_.p_dinh(g); s += p; ds.append(round(g, 2))
    return s, ds
if __name__ == "__main__":
    R_ = []
    for f in sorted(os.path.basename(p)[:-4] for p in glob.glob(G + "*.pkl")):
        tr = Tr(f)
        for e in tr.ev:
            if e["sk"] != "pro_mon" or e["kieu"] != "nem": continue
            m = tr.mau(e["t"]); vung = set(e["vung"]); mine = min((i for i, b in tr.B.items() if b[1] == e["o"] and b[0] < e["t"] < b[4] + .05), key=lambda i: -tr.B[i][0], default=None)
            if mine is None: continue
            tn = tr.B[mine][4]; a = tr.mau(tn - .03); tu_do = {x[0] for x in tr.dich(a)}; hit = set()
            for k in range(40):
                q = tr.mau(tn + k * .02)
                for x in q[4]:
                    if x[0] in tu_do and (x[6] or x[7]) and o_cua(x[2], x[3]) in vung | {j for i in vung for _, j in BEN[i]}: hit.add(x[0])
            s, ds = moi(m, tr, vung, e["o"], e["no"], mine); s2, ds2 = moi(m, tr, vung, e["o"], e["no"], mine, True); s2 = min(s2, 1.0); that = sum(o_cua(x[2], x[3]) in vung for x in tr.dich(tr.mau(tn + .05))); R_.append((e["p"], s, len(hit), that, s2)); print(f, e["gio"], "p cu", e["p"], "p moi %.2f" % s, ds, "p THAN %.2f" % s2, ds2, "no sau", round(tn - e["t"], 2), "du tinh", e["no"], "| con trong vung luc tia:", that, "| dinh", len(hit))
    for ten, k in (("cu", 0), ("moi", 1), ("than", 4)):
        for a, b in ((0, .1), (.1, .3), (.3, .6), (.6, 1.), (1., 9)): z = [r for r in R_ if a <= r[k] < b]; print(ten, (a, b), "n", len(z), "may con trong vung", sum(r[3] for r in z), "dinh", sum(r[2] for r in z))
