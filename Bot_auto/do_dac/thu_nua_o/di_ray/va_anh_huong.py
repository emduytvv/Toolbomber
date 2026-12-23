"""LUAT VA VAT, cau 6: trong cac lan bot ray (goi 1, hat 1) DI THANG giua o / CAT mot o, bao nhieu lan khong can neu mien moi bom ma o vuong 40 x 40 quanh (x, y) dang DE LEN (bom hien ra duoi than, cua ai cung vay).
   Chi doc du lieu tam goi 1 + ray.py cua cay di-ray.   PY va_anh_huong.py [THU_MUC ray_goi1]"""
import sys, pickle, collections
sys.dont_write_bytecode = True
S = (sys.argv[1:] or ["/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/"])[0]
G = "/Users/duy/Toolbomber/.claude/worktrees/di-ray/Bot_auto/"; sys.path[:0] = [G + "nao_pro", G + "do_dac/thu_nua_o/di_ray"]
import ray
from do_goi1 import ly_ray

def de40(x, y, i): return min(40 - abs(x - i % 15 * 40 - 20), 40 - abs(y - i // 15 * 40 - 20))

if __name__ == "__main__":
    K = collections.Counter(); VD = []
    for t in ("095952", "100307", "100621"):
        N = pickle.load(open(S + "san_%s.pkl" % t, "rb"))["N"]; R = pickle.load(open(S + "r_%s_h1.pkl" % t, "rb")); L = ly_ray(R); cu = ""; con = {}
        for i, (v, ly) in enumerate(zip(R["V"], L)):
            n = N[v[4]]; x, y = v[2], v[3]; bom = set(n["bong"]) | set(n["cho"])
            for b in bom:
                d = de40(x, y, b) > 1
                con[b] = d if b not in con else con[b] and d
            for b in [b for b in con if b not in bom]: del con[b]
            if ly == cu: continue
            cu = ly
            if ly not in ("thang", "cat"): continue
            K[ly] += 1; tu, k = R["tuyen"][i]; de = {b for b in bom if con[b]}
            mk = lambda b: ray.Mang(n["di"], b, n["khoang"], n["now"], n["v"], (), n["luoi"])
            A, B = mk(bom), mk(bom - de)
            j = next((j for j in (k, k - 1) if 0 <= j < len(tu) and 0 <= tu[j] < 195), None) if ly == "thang" else None
            quanh = {b for b in de if abs(b % 15 - int(x // 40)) <= 2 and abs(b // 15 - int((y + 4) // 40)) <= 2}
            K[ly, "co bom dang de duoi hop 40"] += bool(quanh)
            if j is not None and j and tu[j - 1] >= 0:
                a, o = tu[j - 1], tu[j]; h = ray._huong(ray.VT[a], ray.VT[o]); can0, can1 = A._qua_o(o, h, h), B._qua_o(o, h, h); K[ly, "van can" if can1 else "het can" if can0 else "ray.py hien tai cung khong can"] += 1
                if can0 and not can1: VD.append((t, round(v[1], 2), "thang", divmod(o, 15)))
            elif ly == "cat":
                c, r = int(x // 40), int((y + 4) // 40); gd = [ray.nut_g(q, w, p) for q in (c - 1, c) for w in (r - 1, r) for p in (0, 1) if 0 <= q < 14 and 0 <= w < 12]; doi = [g for g in gd if A.co(g) != B.co(g)]; K[ly, "co the het can (goc quanh minh mo lai)" if doi else "van can"] += 1
                if doi: VD.append((t, round(v[1], 2), "cat", (r, c)))
            else: K[ly, "bat dau tu cho bat ky"] += 1
    for k, v in sorted(K.items(), key=str): print(k, v)
    print(VD)
