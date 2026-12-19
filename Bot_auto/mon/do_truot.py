"""ĐO TRƯỢT LÀN từ bản ghi: đang ép phím h vào ô bị chặn, làn bên phía lệch + ô chéo trống -> trong 0,15 s có bị game đưa sang làn bên không. Chỉ đọc.   python do_truot.py BAN_GHI ..."""
import collections, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nen_mon import BEN, VEC, o_cua, tam_px
from do_mon import nap
H = {(1, 0): 0, (-1, 0): 1, (0, 1): 2, (0, -1): 3}; C = collections.defaultdict(lambda: [0, 0])
for f in sys.argv[1:]:
    try: L, _ = nap(f, huong=True)
    except Exception as e: print("bỏ", os.path.basename(f), e); continue
    cu = None
    for k, s in enumerate(L):
        m = next(n for n in s["ng"] if n["minh"]); h = H.get(tuple(s["hn"] or (0, 0)))
        if cu:                                                    # đang theo dõi 1 lần ép
            t = s["t"] - cu["t"]; d = (m["x"] - cu["x"]) * VEC[cu["g"]][0] + (m["y"] - cu["y"]) * VEC[cu["g"]][1]
            if h != cu["h"] or m["nhot"] or t > 0.15:
                if t > 0.05 or d > 3: C[cu["khoa"]][0] += 1; C[cu["khoa"]][1] += d > 3
                cu = None
            elif d > 3: C[cu["khoa"]][0] += 1; C[cu["khoa"]][1] += 1; cu = None
        if cu or h is None or m["nhot"] or m["guc"] or s["gio"] < 1: continue
        i = o_cua(m["x"], m["y"]); cx, cy = tam_px(i); ke = dict(BEN[i]); bom = {r * 15 + c for c, r in s["bong"].values()}; chan = lambda j: j is None or s["luoi"][j] != "0" or j in bom; j = ke.get(h)
        if j is None or not chan(j): continue
        doc = (m["x"] - cx) * VEC[h][0] + (m["y"] - cy) * VEC[h][1]
        if doc < -3: continue                                     # chưa chạm tới tâm ô: còn đang đi bình thường
        e = m["y"] - cy if h < 2 else m["x"] - cx
        if abs(e) < 0.5: continue
        g = (2 if e > 0 else 3) if h < 2 else (0 if e > 0 else 1); b = ke.get(g)
        if b is None or chan(b) or chan(dict(BEN[b]).get(h)): continue
        cu = dict(t=s["t"], x=m["x"], y=m["y"], h=h, g=g, khoa=("ngang lệch " + ("XUỐNG" if e > 0 else "LÊN") if h < 2 else "dọc", min(18, int(abs(e) // 1.5) * 1.5), "bóng" if j in bom else "thùng / khối"))
for loai in sorted({k[0] for k in C}):
    print(loai); [print(f"   lệch {k[1]:4.1f}-{k[1] + 1.5:4.1f} px, chặn bởi {k[2]:12}: trượt {C[k][1]:3} / {C[k][0]:3}") for k in sorted(C) if k[0] == loai]
