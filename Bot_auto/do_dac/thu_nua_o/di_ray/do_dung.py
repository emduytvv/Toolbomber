"""DUNG YEN tren ban gia: do_dung.py THU_MUC_KQ HAT,HAT.. [biet]  (doc r_<tran>_h<hat>.pkl cua mo_phong.py)
Dung yen = trong +-40 ms than khong dich qua 1 px (cach dem cua Claude chinh 23/12). Tach theo ly do; dao chieu A -> B -> A trong 0,5 s; % gio giua o luc doi."""
import pickle, sys, glob, collections, bisect
def do(K, hat, duoi=""):
    C = collections.Counter(); T = dung = 0.; aba = 0; giay = 0.; lac = 0.
    for f in sorted(g for h in hat for g in glob.glob("%s/r_*_h%s%s.pkl" % (K, h, duoi))):
        R = pickle.load(open(f, "rb")); V = R["V"]; L = R["ly"]; n = len(V); t = [v[1] for v in V]; i = j = 0; doi = []
        for k in range(n - 1):
            dt = t[k + 1] - t[k]
            if not 0 < dt < .1: continue
            while t[i] < t[k] - .04: i += 1
            while j < n - 1 and t[j] < t[k] + .04: j += 1
            T += dt; dx = V[k + 1][2] - V[k][2], V[k + 1][3] - V[k][3]; h = None if abs(dx[0]) + abs(dx[1]) < .3 else (0 if dx[0] > 0 else 1) if abs(dx[0]) > abs(dx[1]) else (2 if dx[1] > 0 else 3)
            if h is not None and (not doi or doi[-1][1] != h): doi.append((t[k], h))
            if max(abs(V[q][2] - V[k][2]) + abs(V[q][3] - V[k][3]) for q in range(i, j + 1)) <= 1.:
                l = L[k]; ld = l[9] if len(l) > 9 else None; dung += dt
                C["ket" if ld == "ket" else "trong o sap tha" if ld == "trong_o" else "thuoc bac" if ld == "thuoc_bac" else "het loi (bi)" if l[0] == "bi" else "DO" if l[0] == "do" else "cho o dich" if l[1] is None and l[0] in ("dung", "quanh_dich") else "doi tia" if l[1] is None else "co phim ma khong dich (khung / va / tre)"] += dt
        for a, b, c in zip(doi, doi[1:], doi[2:]): aba += a[1] == c[1] and a[1] ^ 1 == b[1] and c[0] - a[0] < .5
        giay += t[-1] - t[0]
    print("%-10s %4.0f giay | DUNG YEN %.2f %% |" % (K, T, 100 * dung / T), {k: "%.2f" % (100 * v / T) for k, v in C.most_common()}, "| dao A-B-A trong 0,5 s: %.2f lan / giay" % (aba / T))
if __name__ == "__main__": do(sys.argv[1], sys.argv[2].split(","), "_biet" if len(sys.argv) > 3 else "")
