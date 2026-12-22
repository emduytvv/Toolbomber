"""do_tau_som.py: chỉ đọc quyet_dinh.txt: giờ lần đầu nick mình đứng gần tâm từng ô vùng tàu (cột 4–10, hàng 2–7) -> ô đó lúc đầu trận là khối hay sàn."""
import json, glob, collections
G = "/Users/mai.ngx/BomberTool/train/du_lieu/ghi"
som = collections.defaultdict(list)
for d in sorted(glob.glob(G + "/*_tap_boss")):
    seen = {}
    for s in open(d + "/quyet_dinh.txt", errors="replace"):
        if not (s.startswith("{") and '"toi"' in s and '"bong"' in s): continue
        r = json.loads(s)
        if r.get("doan"): continue
        x, y = r["toi"]
        # chi tinh khi dung gan tam (|lech| < 0.25) de khoi nham o ke
        if abs(x - int(x) - .5) < .25 and abs(y - int(y) - .5) < .25:
            o = (int(x), int(y)); seen.setdefault(o, r["t"])
    for o, t in seen.items(): som[o].append(round(t, 1))
for r in range(2, 8):
    print(r, "  ".join(f"{c},{r}:{min(som[(c,r)]) if som[(c,r)] else '-'}" for c in range(4, 11)))
