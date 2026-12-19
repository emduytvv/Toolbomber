"""ĐO TẦM HÚT của pet (Pet054): món biến mất mà người nhặt không đứng trên ô đó.   python do_hut.py [--tu GIO_PHUT] FILE.jsonl.gz ...   (chỉ đọc bản ghi)
Bảng theo độ lệch ô (dc, dr) giữa món và người gần nhất: số món mất / số giây món còn nằm ở độ lệch đó. Mất nhanh = trong tầm hút. Bỏ món bị tia quét và món nằm sát 2 người như nhau."""
import collections, math, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "do_dac"))
from ghi import doc_ban_ghi
NICK = ("MxD", "xyztt")


def vat(luoi, o, p):
    """có ô không phải sàn trên đoạn thẳng nối 2 tâm ô (không tính 2 đầu)"""
    n = 4 * max(abs(o[0] - p[0]), abs(o[1] - p[1])); ra = set()
    for i in range(1, n): c, r = round(o[0] + (p[0] - o[0]) * i / n), round(o[1] + (p[1] - o[1]) * i / n); ra.add((c, r))
    return any(luoi[r][c] != "0" for c, r in ra - {o, p} if 0 <= r < len(luoi) and 0 <= c < len(luoi[0]))


def mot(f):
    """[(giây, mã, dx, dy, người, khối chắn, mã map thưởng?)] món bị nhặt; nam[(dc, dr)] = giây món nằm yên ở độ lệch đó"""
    nhat = []; nam = collections.Counter(); cu = None; l2 = None; luoi = None
    for s, e in doc_ban_ghi(f):
        if e is not None:
            if e.get("sk") == "luoi_thuong": l2 = e["luoi"]
            continue
        if s["man"] != 4 or not s.get("nguoi") or s.get("xong"): cu = None; continue
        if s.get("luoi"): luoi = [s["luoi"][i:i + 15] for i in range(0, 195, 15)]
        do = {(d[0], d[1]): d[2] for d in s["do"]}; tia = {(t[0], t[1]) for t in s["tia"]}; ng = [n for n in s["nguoi"] if n["ten"] in NICK and not n["guc"] and not n["nhot"]]
        if cu and s["t"] - cu[0] < 0.2 and ng:
            for o, m in cu[1].items():
                k = sorted((math.hypot(o[0] * 40 + 20 - n["x"], o[1] * 40 + 20 - n["y"]), n["ten"], o[0] * 40 + 20 - n["x"], o[1] * 40 + 20 - n["y"], (int(n["x"] // 40), int(n["y"] // 40))) for n in ng)
                if len(k) > 1 and k[1][0] < 200: continue
                if o in tia or o in cu[2]: continue
                d, ten, dx, dy, p = k[0]
                if d < 280: nam[(abs(o[0] - p[0]), o[1] - p[1])] += s["t"] - cu[0]
                if do.get(o) != m and d < 280: L = l2 if len(s["do"]) and max(x[0] for x in s["do"]) > 14 else luoi; nhat.append((round(s["gio"], 2), m, round(dx), round(dy), ten, (o[0] - p[0], o[1] - p[1]), bool(L) and p != o and vat(L, p, o)))
        cu = (s["t"], do, tia)
    return nhat, nam


def vong(f):
    """giây các món vàng nằm yên ở từng vòng 10 px quanh người gần nhất"""
    c = collections.Counter(); t = None
    for s, e in doc_ban_ghi(f):
        if e is not None: continue
        if s["man"] != 4 or not s.get("nguoi") or s.get("xong"): t = None; continue
        ng = [n for n in s["nguoi"] if n["ten"] in NICK and not n["guc"] and not n["nhot"]]
        if t and ng and s["t"] - t < 0.2:
            for d in s["do"]:
                if d[2] >= 30 and d[2] not in (40, 41, 42): c[int(min(math.hypot(d[0] * 40 + 20 - n["x"], d[1] * 40 + 20 - n["y"]) for n in ng) // 10)] += s["t"] - t
        t = s["t"]
    return c


if __name__ == "__main__":
    N = []; T = collections.Counter()
    for f in sys.argv[1:]: n, t = mot(f); N += n; T += t; print(os.path.basename(f), len(n), "món")
    C = collections.Counter((abs(x[5][0]), x[5][1]) for x in N); print("độ lệch ô (|cột|, hàng): số món mất / giây nằm yên = món mỗi giây")
    for r in range(-5, 6): print(f"hàng {r:+d}: " + "  ".join(f"{C[(c, r)]:3d}/{T[(c, r)]:5.1f}s={C[(c, r)] / T[(c, r)] if T[(c, r)] > 0.05 else 0:4.1f}" for c in range(6)))
    d = sorted(math.hypot(x[2], x[3]) for x in N); print("khoảng cách px:", [round(d[int(len(d) * q)]) for q in (0, .1, .25, .5, .75, .9, .95)] if d else None, "lớn nhất", d and round(d[-1]))
    for ten, loc in (("phải", lambda x: x[5][1] == 0 and x[5][0] > 0), ("trái", lambda x: x[5][1] == 0 and x[5][0] < 0), ("xuống", lambda x: x[5][0] == 0 and x[5][1] > 0), ("lên", lambda x: x[5][0] == 0 and x[5][1] < 0), ("chéo", lambda x: x[5][0] and x[5][1])):
        v = sorted(math.hypot(x[2], x[3]) for x in N if loc(x)); print(f"  {ten}: {len(v)} món, trung vị {round(v[len(v) // 2]) if v else '-'}, 5 xa nhất {[round(y) for y in v[-5:]]}")
    print("mất ở ô khác ô mình, theo mã:", dict(collections.Counter(x[1] for x in N if x[5] != (0, 0)))); print("  có khối chắn giữa:", sum(x[6] for x in N), [x[:6] for x in N if x[6]][:12])
    if N:                                       # bán kính: tỉ lệ bị hút mỗi giây theo vòng 10 px, chỉ món vàng 30-35, 96, 99
        mat = collections.Counter(int(math.hypot(x[2], x[3]) // 10) for x in N if x[1] >= 30 and x[1] not in (40, 41, 42)); yen = collections.Counter()
        for f in sys.argv[1:]: yen += vong(f)
        print("bán kính px (tâm người - tâm món), món vàng: " + "  ".join(f"{10 * k}:{mat[k]}/{yen[k]:.1f}s" for k in range(0, 20)))
