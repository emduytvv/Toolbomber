"""SLIDE "hoi sau soi": trong cac lan bot ray (goi 1, hat 1) di thang qua giua o, bao nhieu lan la DI NGANG ma duong duoi cua hang do chi mat vi BOM o hang duoi (tran that: chay ngang tren duong duoi canh bom game van cho qua, hoi_sat_vat.py).
   Chi DOC du lieu tam cua goi 1 (thu muc S). PY hoi_cut_ray.py"""
import sys, pickle, collections
S = "/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/"; sys.dont_write_bytecode = True; sys.path.insert(0, "/Users/duy/Toolbomber/.claude/worktrees/di-ray/Bot_auto/nao_pro")
import ray
K = collections.Counter()
for t in ("095952", "100307", "100621"):
    N = pickle.load(open(S + "san_%s.pkl" % t, "rb"))["N"]; V = pickle.load(open(S + "r_%s_h1.pkl" % t, "rb")); cu = None
    for i, (tu, k) in enumerate(V["tuyen"]):
        if k >= len(tu) or not 0 <= tu[k] < 195 or k == 0: cu = None; continue
        if cu == tu[k]: continue
        cu = tu[k]; c, r = cu % 15, cu // 15; n = N[V["V"][i][4]]; bom = set(n["bong"]) | set(n["cho"]); vao = tu[k - 1]
        nen = lambda a, b: 0 <= a < 15 and 0 <= b < 13 and n["luoi"][b * 15 + a] == "0"; mo = lambda a, b: nen(a, b) and b * 15 + a not in bom
        if vao < 0: K["tu cho bat ky"] += 1; continue
        ngang = ray.loai(vao) == "D"; ben = ((c, r - 1), (c, r + 1)) if ngang else ((c - 1, r), (c + 1, r)); loai = "kep" if not any(mo(*o) for o in ben) else "cut"; K[loai, "ngang" if ngang else "doc"] += 1
        if ngang and all(mo(c + x, r) and nen(c + x, r + 1) for x in (-1, 0, 1)): K[loai, "ngang, duong duoi chi mat vi bom"] += 1
print(dict(K), "tong", sum(v for q, v in K.items() if not isinstance(q, tuple) or q[1] in ("ngang", "doc")))
