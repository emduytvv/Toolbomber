"""Dung lech giua 2 o ma CA 2 o deu co tia thi co dinh khong?   python do_dac/do_nua_o.py FILE.jsonl.gz ...   (chay tu Bot_auto/, chi doc)
Moi luot = chuoi khung lien tiep nhan vat MINH (khong khien, khong bat tu, chua nhot) o cung 1 loai vi tri. Dinh = nhot hoac khien bat len trong 60 ms sau khung cuoi (khien tu bam cung tinh, nen so dinh la TRAN TREN).
Loai: hop = trong hop trung (|dx|<15, -29<dy<6) cua 1 o tia; giua_ngang = ngoai moi hop, giua 2 cot deu co tia cung hang; giua_doc = ngoai moi hop, giua 2 hang deu co tia cung cot; goc = ngoai moi hop, o dang dung co tia, o ben khong"""
import sys, collections
sys.path.insert(0, "do_dac")
from ghi import doc_ban_ghi
K = []
for f in sys.argv[1:]:
    ep = None; ten = f.split("/")[-1][9:-9]
    try:
        for s, e in doc_ban_ghi(f):
            if e or s.get("man") != 4 or not s.get("nguoi") or s.get("gio") is None: continue
            m = next((n for n in s["nguoi"] if n["minh"]), None)
            if not m: continue
            g = s["gio"]; x, y = m["x"], m["y"]; loai = None; px = None
            if ep and (m["nhot"] or m["khien"]) and g - ep["b"] < 0.06: K.append((ep, True, "nhot" if m["nhot"] else "khien")); ep = None
            if not (m["nhot"] or m["khien"] or m["bat_tu"] or m["guc"]) and not m["thu"]:
                T = {(t[0], t[1]) for t in s["tia"]}; c, r = int(x // 40), int(y // 40); dx = x - c * 40 - 20; dy = y - r * 40 - 20
                if T:
                    hop = any((a, b) in T and abs(x - a * 40 - 20) < 15 and -29 < y - b * 40 - 20 < 6 for a in (c - 1, c, c + 1) for b in (r - 1, r, r + 1))
                    ben = c + (1 if dx > 0 else -1); hang = [b for b in (r, r + 1) if -29 < y - b * 40 - 20 < 6]
                    if hop: loai = "hop"
                    elif abs(dx) >= 15 and any((c, b) in T and (ben, b) in T for b in hang): loai = "giua_ngang"
                    elif abs(dx) < 15 and 6 <= dy <= 11 and (c, r) in T and (c, r + 1) in T: loai = "giua_doc"
                    elif (c, r) in T: loai = "goc"
                    px = (round(dx, 1), round(dy, 1))
            if ep and (loai != ep["loai"] or g - ep["b"] > 0.1 or g < ep["b"]): K.append((ep, False, "")); ep = None
            if loai:
                if not ep: ep = dict(f=ten, loai=loai, a=g, b=g, px=px, n=0, bom=0)
                ep["b"] = g; ep["n"] += 1; ep["cuoi"] = px
    except Exception as ex: print("LOI", ten, ex, file=sys.stderr)
    for ep, d, k in K: print(ep["f"], ep["loai"], round(ep["a"], 3), round(ep["b"] - ep["a"], 3), *ep["px"], *ep["cuoi"], int(d), k or "-", sep="\t", flush=True)
    K.clear()
