"""Phân tích 1 trận boss đã ghi.   python xem_boss.py ban_ghi/<giờ>_MxD.jsonl.gz [--id ID_BOSS]
In: người trong bàn, mọi lần boss / nick đổi trạng thái (nhốt, khiên, bất tử, gục, lời nguyền…), bóng boss đặt + tầm, tốc, hiệu ứng, vùng boss khác 0, đồ rơi."""
import collections, gzip, json, os, struct, sys
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "do_dac"))
from ghi import doc_ban_ghi

f = sys.argv[1]; MINH = ("MxD", "xyztt"); kh = [s for s, e in doc_ban_ghi(f) if e is None and s["man"] == 4 and s["nguoi"]]; raw = [json.loads(l) for l in gzip.open(f, "rt")]
goc = kh[0]["t"]; la = [n for s in kh[::20] for n in s["nguoi"] if n["ten"] not in MINH][-1:]; bid = la[0]["id"] if la else None; print("boss:", {k: la[0][k] for k in ("id", "ten", "ma", "bong", "suc", "toc", "thu")} if la else None)
ten = lambda i: next((n["ten"] or "BOSS" for n in kh[100]["nguoi"] if n["id"] == i), i); cu = {}; print("== đổi trạng thái (giây trận)")
CO = ("nhot", "khien", "bat_tu", "guc", "song", "hu", "toi_da", "nguyen", "thu", "toc", "ma")
for s in kh:
    for n in s["nguoi"]:
        v = {k: n[k] for k in CO}
        if n["id"] in cu and v != cu[n["id"]]: print(f"  {s['gio']:6.2f} {'BOSS' if n['id'] == bid else n['ten']:6}", {k: f"{cu[n['id']][k]}→{v[k]}" for k in CO if v[k] != cu[n["id"]][k]}, "ô", (int(n["x2"] // 40), int(n["y2"] // 40)), "khiên ms", n["khien_ms"], "tia tại ô" if any((t[0], t[1]) == (int(n["x2"] // 40), int(n["y2"] // 40)) for t in s["tia"]) else "")
        cu[n["id"]] = v
print("== bóng theo người"); bst = {}; dem = collections.Counter(); moc = {}; chu = {}
for d in raw:
    for i, h in d.get("tho_bong", {}).items():
        b = bytes.fromhex(h)
        if int(i) not in bst: bst[int(i)] = (struct.unpack_from("<i", b, 0x88)[0], b[0x5c], b[0x30:0x30 + (b[0x47] if b[0x47] < 23 else 0)].decode("utf8", "replace"), b[0x47])
thay = {}; mat = {}
for s in kh:
    ids = {b[0] for b in s["bong"]}
    for b in s["bong"]:
        if b[0] not in thay:
            cand = sorted(((max(abs(n["x2"] - b[1] * 40 - 20), abs(n["y2"] - b[2] * 40 - 20)), n["id"]) for n in s["nguoi"] if n["song"])); thay[b[0]] = [s["gio"], b[1:3], cand[0][1] if cand else None, b[5], round(cand[0][0]) if cand else None]
            k = bst.get(b[0], (0,))[0]; uv = [i for _, i in cand if dem[i] == k - 1]; chu[b[0]] = uv[0] if uv else None
            if uv: dem[uv[0]] = k
        thay[b[0]][3] = max(thay[b[0]][3], b[5])
    for i in list(thay):
        if i not in ids and i not in mat: mat[i] = s["gio"]
for i in dem: ds = [k for k in chu if chu[k] == i]; print(f"  {'BOSS' if i == bid else ten(i)}: {len(ds)} quả, tầm {collections.Counter(thay[k][3] for k in ds)}, nằm {np.median([mat.get(k, 999) - thay[k][0] for k in ds]):.2f} s, giây đặt {[round(thay[k][0], 1) for k in ds][:40]}")
print("  không rõ chủ:", [k for k in chu if chu[k] is None], "kiểu bóng:", collections.Counter((v[2] or f"dài/rỗng {v[3]}", v[1]) for v in bst.values()))
print("== tốc boss (px/s khi chạy)"); vt = [(s["t"], *next(((n["x2"], n["y2"]) for n in s["nguoi"] if n["id"] == bid), (0, 0))) for s in kh]; v = []
for a, b in zip(vt, vt[25:]):
    dt = b[0] - a[0]; q = abs(b[1] - a[1]) + abs(b[2] - a[2])
    if 0.15 < dt < 0.3 and q > 5: v.append(q / dt)
print("  trung vị", np.median(v).round(), "p90", np.percentile(v, 90).round(), "| % thời gian di chuyển", round(100 * len(v) / max(1, len(vt))))
print("== hiệu ứng"); da = set()
for s in kh:
    for e in s.get("hieu_ung") or []:
        if tuple(e[:3]) not in da: da.add(tuple(e[:3])); print(f"  {s['gio']:6.2f}", "BOSS" if e[0] == bid else ten(e[0]), e[1])
print("== vùng boss đổi"); o = {}
for d in raw:
    if d.get("sk") == "tho_boss":
        for k, h in (d.get("tinh") or {}).items():
            b = bytes.fromhex(h)
            for i in range(0, len(b) - 3, 4):
                x = b[i:i + 4]
                if o.get((k, i), x) != x: moc.setdefault((k, i), []).append((round(d["t"] - goc, 1), struct.unpack("<i", x)[0]))
                o[k, i] = x
        if d.get("vec") or d.get("chu"): print("  ", round(d["t"] - goc, 1), d.get("chu"), {k: len(v) for k, v in (d.get("vec") or {}).items()})
for (k, i), v in moc.items(): print(f"   {k}+{i:#x}: {len(v)} lần, {v[:6]}")
print("== số lần nhốt"); x = None
for s in kh:
    if s["so_nhot"] != x: x = s["so_nhot"]; print(f"  {s['gio']:6.2f}", { ("BOSS" if i == bid else ten(i)): n for i, n in x.items()})
print("== đồ trên sàn (mã: số ô) mỗi lần tăng > 5"); n0 = 0
for s in kh:
    if len(s["do"]) > n0 + 5: n0 = len(s["do"]); print(f"  {s['gio']:6.2f}", n0, collections.Counter(d[2] for d in s["do"]))
    n0 = min(n0, len(s["do"])) if len(s["do"]) < n0 - 5 else n0
print("món dùng:", [(round(d["t"] - goc, 1), d["mon"]) for d in raw if d.get("sk") == "dung_mon"], "| hết", kh[-1]["gio"], "đồ còn", collections.Counter(d[2] for d in kh[-1]["do"]))
l = next(s["luoi"] for s in kh if s["luoi"]); print("lưới đầu:"); [print("  ", l[r * 15:r * 15 + 15]) for r in range(13)]
