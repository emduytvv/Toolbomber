"""ĐO: lúc 1 đợt bom nổ, địch đang đứng NGOÀI tia thì trong lúc tia còn (0,76 s) nó có tự bước vào không. Chỉ đọc bản ghi.

    python do_vao.py --ra FILE.json BAN_GHI ...
Mỗi lượt: {cach: số bước tới ô có tia gần nhất, vao: bước kế theo hướng đang chạy có lọt vào tia không, nhot: bị nhốt ĐÚNG lúc đứng trên ô đang cháy của chính đợt này và ô đó không bị đợt khác thắp lại,
mat: đang QUAY MẶT vào ô có tia kề bên, kể cả khi đứng yên, khac: bị nhốt trong lúc đó vì nguồn khác (= nền), buoc_vao: có đặt chân vào ô cháy không, loại}"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nen_mon import BEN, TS, VEC, canh
from do_mon import PHE, nap
from tinh_the import DocTinhThe, HUONG


def cach_vung(luoi, o, v, bong):
    if o in v: return 0
    thay = {o}; lop = [o]
    for b in range(1, 7):
        moi = []
        for a in lop:
            for _, j in BEN[a]:
                if j in v: return b
                if j in thay or luoi[j] != "0" or j in bong: continue
                thay.add(j); moi.append(j)
        lop = moi
    return 9


def mot(f, loai):
    L, _ = nap(f); dt = DocTinhThe(PHE, 0.0); ra = []; mo = []; cu = {}; pw = {}
    for k, s in enumerate(L):
        tt = dt.nhip(s["t"], s["luoi"], s["ng"], s["bong"], s["tia"], s["bay"], s["tui"], s["pw"], s["xa"], s["keo"], gio=s["gio"])
        for i, p in s["pw"].items():
            if p > 0: pw[i] = p
        if tt is None: cu = dict(s["bong"]); continue
        lua = {r * 15 + c: z for (c, r), z in s["tia"].items()}; truoc = {r * 15 + c: z for (c, r), z in L[k - 1]["tia"].items()} if k else {}; moi_lua = {o for o, z in lua.items() if z > truoc.get(o, 0) + 0.02}
        D = {d.id: d for d in tt.dich}; no = [i for i in cu if i not in s["bong"]]
        for z in list(mo):
            d = D.get(z["id"]); t = s["t"] - z["t"]; z["khac_lua"] |= {o for o in moi_lua if t > 0.033 * z["xa"] + 0.12}
            if d is None: mo.remove(z); continue
            if d.o in z["v"] and d.o in lua: z["buoc_vao"] = True
            if d.nhot or t > TS["tia"] + 0.05:
                if d.nhot: gan = {d.o} | {j for _, j in BEN[d.o]}; z["nhot"] = bool(gan & z["v"] & set(lua)) and d.o not in z["khac_lua"]; z["khac"] = not z["nhot"]
                mo.remove(z); ra.append({**{a: z[a] for a in ("cach", "vao", "nhot", "khac", "buoc_vao", "toc", "keo", "phan", "mat")}, "loai": loai, "tran": os.path.basename(f)[9:15]})
        if no and all(pw.get(i, 0) > 0 for i in no) and s["gio"] > 1:
            v = set(); xa = 0; luoi = L[k - 1]["luoi"]
            for i in no:
                c, r = cu[i]; x = canh(luoi, r * 15 + c, pw[i]); v |= {o for o, _ in x}; xa = max(xa, max(q for _, q in x))
            for d in tt.dich:
                if d.nhot or d.mien > tt.now or d.thu or d.o in v: continue
                n = next((j for g, j in BEN[d.o] if g == d.h), None); h = HUONG.get(next(x["huong"] for x in s["ng"] if x["id"] == d.id)); mo.append(dict(id=d.id, t=s["t"], v=v, xa=xa, cach=cach_vung(luoi, d.o, v, tt.bong), vao=n in v if n is not None else False, nhot=False, khac=False, buoc_vao=False, khac_lua=set(), toc=d.v, keo=d.keo, phan=d.h is None, mat=any(g == h and j in v for g, j in BEN[d.o])))
        cu = dict(s["bong"])
    return ra


if __name__ == "__main__":
    i = sys.argv.index("--ra"); R = []
    for f in sys.argv[i + 2:]:
        try: R += mot(f, "may" if f.endswith("_pro.jsonl.gz") else "boss")
        except Exception as e: print("bỏ", os.path.basename(f), type(e).__name__, e, file=sys.stderr)
    json.dump(R, open(sys.argv[i + 1], "w")); print(len(R), "lượt")
