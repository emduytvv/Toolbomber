"""do_dung_lech.py: chỉ đọc quyet_dinh.txt: lúc thả phím (duong -> []) thì dừng lệch tâm ô đích bao nhiêu, mất bao lâu."""
# vuot khi dung han: sau khung cuoi co duong (di) -> cac khung duong [] lien tiep >= 0.5 s, p dung yen o dau so voi tam o dich
import json, glob, collections
G = "/Users/mai.ngx/BomberTool/train/du_lieu/ghi"
bad = {"113341", "114428", "114550", "114644", "114914"}
lech = []; tg = []
for d in sorted(glob.glob(G + "/*_tap_boss")):
    if any(b in d for b in bad): continue
    rec = [json.loads(s) for s in open(d + "/quyet_dinh.txt", errors="replace") if s.startswith("{") and '"toi"' in s and '"bong"' in s]
    rec = [r for r in rec if not r.get("doan")]
    for k in range(1, len(rec) - 8):
        a, b = rec[k-1], rec[k]
        if not (a.get("duong") and b.get("duong") == []): continue
        sau = [r for r in rec[k:k+15] if r["t"] - b["t"] <= 0.8]
        if sau[-1]["t"] - b["t"] < 0.6 or any(r.get("duong") for r in sau): continue
        dich = a["duong"][-1]; pc = sau[-1]["toi"]
        if (int(pc[0]), int(pc[1])) != tuple(dich) and abs(pc[0]-dich[0]-.5) + abs(pc[1]-dich[1]-.5) > 1.2: continue
        lech.append(max(abs(pc[0]-dich[0]-.5), abs(pc[1]-dich[1]-.5)))
        # thoi gian tu luc tha toi luc p on dinh (< 0.05 o / khung)
        for i in range(1, len(sau)):
            if abs(sau[i]["toi"][0]-sau[i-1]["toi"][0]) + abs(sau[i]["toi"][1]-sau[i-1]["toi"][1]) < 0.05: tg.append(sau[i-1]["t"] - b["t"]); break
x = sorted(lech); print("lech tam khi dung yen (o) n", len(x), "p50/75/90", [round(x[int(len(x)*q)], 2) for q in (.5, .75, .9)])
x = sorted(tg); print("tg tu luc tha toi dung (s) n", len(x), "p50/75/90", [round(x[int(len(x)*q)], 2) for q in (.5, .75, .9)])
