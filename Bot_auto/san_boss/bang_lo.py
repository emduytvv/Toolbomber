"""Bảng tổng kết các trận boss của 1 lô, chỉ đọc bản ghi.   python bang_lo.py [--ban MÃ_BẢN] [FILE_GỐC ...]   (mặc định: mọi trận boss của bản code mới nhất trong nhat_ky.jsonl)
Mỗi trận: kết quả, từng lần boss nhốt do bóng ai, 2 nick bị nhốt lúc nào vì gì (so_nhot của game), món dùng, túi đỏ lúc gục, Keo -> tốc boss, Bóng điều khiển kích, chiêu nổ sớm."""
import collections, gzip, json, os, statistics as st, struct, sys
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "do_dac"))
from ghi import doc_ban_ghi
BOSS = {"N18": "Super Fighter", "N07": "Dark Hero"}; KB = {"BombDeco/Bomb271": "MxD", "": "xyztt"}; NICK = ("MxD", "xyztt")


def nap(goc, ten):
    """chỉ trận boss: cắt ở lúc giờ trận lùi về 0 (sang map thưởng)"""
    ra = []; m = 0
    for s, e in doc_ban_ghi(os.path.join(D, "ban_ghi", f"{goc}_{ten}.jsonl.gz")):
        if s.get("man") == 4 and s.get("gio") is not None:
            if m > 5 and s["gio"] < m - 3: break
            m = max(m, s["gio"]) if s["nguoi"] and len(s["nguoi"]) > 2 else m
        ra.append((s, e))
    return ra


def n_(mat, i): return mat.get(i, 1e9)


def tia_cua(b, luoi, tam):
    """ô chữ thập của bóng"""
    ra = {b}
    for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for k in range(1, tam + 1):
            c, r = b[0] + dc * k, b[1] + dr * k
            if not (0 <= c < 15 and 0 <= r < 13) or luoi[r * 15 + c] != "0": break
            ra.add((c, r))
    return ra


def mot(goc):
    L = nap(goc, "MxD"); kh = [s for s, e in L if e is None and s["man"] == 4 and s["nguoi"]]; ev = [(s, e) for s, e in L if e]; X = [(s, e) for s, e in nap(goc, "xyztt") if e]
    boss = next((n for s in kh for n in s["nguoi"] if n["ma"] in BOSS), None); bid = boss and boss["id"]; ten = {n["id"]: n["ten"] for n in kh[50]["nguoi"]}; ten[bid] = "BOSS"
    bong = {}; mat = {}; chieu = {e["id"] for s, e in ev if e.get("sk") == "boss_chieu"}; xa = set()
    for s in kh:
        ids = set()
        for b in s["bong"]: ids.add(b[0]); v = bong.setdefault(b[0], [s["gio"], tuple(b[1:3]), 0, KB.get(b[6], "BOSS"), s["luoi"]]); v[2] = max(v[2], b[5]); v[4] = s["luoi"]
        for i in bong:
            if i not in ids and i not in mat: mat[i] = s["gio"]
    for s, e in ev:
        if e.get("sk") == "boss_xa_dat": xa.add(e["id"])
    def do_ai(gio, o):
        """bóng vừa nổ phủ ô o (±1 ô vì vùng trúng lấn), mới nhất trước"""
        ra = []
        for i, t in sorted(mat.items(), key=lambda x: -x[1]):
            if not gio - 0.85 < t <= gio + 0.03: continue
            c, r = bong[i][1]; phu = {(a, b) for a in range(c - 10, c + 11) for b in range(13)} if i in chieu else tia_cua(bong[i][1], bong[i][4], bong[i][2] or 10)
            gan = min(abs(a - o[0]) + abs(b - o[1]) for a, b in phu)
            if gan <= 1: ra.append((gan, f"{bong[i][3]}{' CHIÊU' if i in chieu else ' Bóng ĐK' if i in xa else ''} {bong[i][1]}"))
        return ", ".join(dict.fromkeys(x for _, x in sorted(ra, key=lambda x: x[0])[:3]))
    print(f"\n=== {goc}  {BOSS.get(boss and boss['ma'], '?')}  ({kh[-1]['gio']:.1f} s)"); cu = {}; so = collections.Counter(); dinh = [(s["gio"], e.get("o")) for s, e in ev if e.get("sk") == "boss_don" and e.get("no") is not None]
    for s in kh:
        for n in s["nguoi"]:
            c = cu.get(n["id"])
            if c and n["nhot"] and not c["nhot"]:
                so[ten.get(n["id"])] += 1; o = (int(n["x2"] // 40), int(n["y2"] // 40)); ai = do_ai(s["gio"], o)
                if not ai:                                       # bóng nổ ngay trên Đinh có thể không kịp hiện: lấy tâm tia đang cháy
                    tam = [tuple(t[:2]) for t in s["tia"] if t[3] == 0]; ai = f"không thấy bóng; tâm tia {tam[:4]}" + (" = đòn Đinh của MxD" if any(e.get("sk") == "boss_don" and e.get("den") == "bong" and abs(x["gio"] - s["gio"]) < 0.5 for x, e in ev) else "")
                print(f"  {s['gio']:6.2f} {ten.get(n['id']):6} NHỐT ở {o}: {ai}" + (f" | khiên còn {n['khien_ms']}" if n["khien"] else ""))
            if c and not n["nhot"] and c["nhot"]: print(f"  {s['gio']:6.2f} {ten.get(n['id']):6} {'GỤC' if n['guc'] else 'thoát'}")
            elif c and n["guc"] and not c["guc"]: print(f"  {s['gio']:6.2f} {ten.get(n['id']):6} GỤC")
            cu[n["id"]] = n
    chet = next((s["gio"] for s in kh for n in s["nguoi"] if n["id"] == bid and n["guc"]), None); print("  KẾT QUẢ:", f"HẠ ở giây {chet:.2f}" if chet else "KHÔNG hạ", "| số lần nhốt theo game:", {ten.get(i, i): v for i, v in (kh[-1].get("so_nhot") or {}).items()})
    for nick, E in (("MxD", ev), ("xyztt", X)): print(f"  món {nick}:", dict(collections.Counter(e["mon"] for s, e in E if e.get("sk") == "dung_mon" and s["gio"] and s["gio"] > 0.05)), "| túi mã 35 nhặt:", [(round(s["gio"], 1), tuple(e["o"])) for s, e in E if e.get("sk") == "boss_nhat" and e["ma"] == 35], "co_tui:", sum(e.get("sk") == "boss_co_tui" for s, e in E), "nao_loi:", sum(e.get("sk") == "nao_loi" for s, e in E))
    t35 = lambda g: {tuple(d[:2]) for s in kh if abs(s["gio"] - g) < 0.03 for d in s["do"] if d[2] == 35}
    if chet: print("  túi đỏ mới hiện lúc gục:", t35(chet + 0.06) - t35(chet - 0.1))
    # tốc boss theo cờ chậm (+0xd4) và bẫy keo
    raw = {}; bt = []; keo = []
    for s, e in L: pass
    vt = [(s["gio"], *next(((n["x2"], n["y2"], n["nhot"], n["thu"], n["toc"]) for n in s["nguoi"] if n["id"] == bid), (0, 0, 1, "", 0))) for s in kh]; gio = np.array([v[0] for v in vt])
    def toc(a, b):
        i, j = np.searchsorted(gio, [a, b]); v = [(abs(q[1] - p[1]) + abs(q[2] - p[2])) / (q[0] - p[0]) for p, q in zip(vt[i:j], vt[i + 20:j]) if 0.12 < q[0] - p[0] < 0.3 and not p[3] and not q[3]]; v = [x for x in v if x > 20]; return round(st.median(v)) if len(v) > 10 else None
    g = 0; slw = []; cham = None
    for l in gzip.open(os.path.join(D, "ban_ghi", f"{goc}_MxD.jsonl.gz"), "rt"):
        d = json.loads(l); g = d.get("gio", g)
        for i, h in d.get("tho_nguoi", {}).items():
            b = bytes.fromhex(h)
            if b[0:b[23]].decode("utf8", "replace") == bid:
                x = (b[0xd3], b[0xd4])
                if x != cham: slw.append((round(g, 2), x)); cham = x
        for h in d.get("tho_bay") or (): b = bytes.fromhex(h); k = (b[8:8 + b[31]].decode("utf8", "replace"), struct.unpack_from("<2i", b, 0)); k not in keo and keo.append(k)
    print("  bẫy từng có trên sàn:", keo, "| boss +0xd3/+0xd4 (dính bẫy / dính keo):", slw[:12])
    doan = [(a, (slw[i + 1][0] if i + 1 < len(slw) else gio[-1])) for i, (a, x) in enumerate(slw) if x[1]]; print("  tốc boss px/s: cả trận", toc(0, gio[-1]), "|", [(a, b, "trước", toc(a - 2, a), "lúc dính keo", toc(a, b), "sau", toc(b, b + 2)) for a, b in doan])
    for i in xa: k = [s["gio"] for s, e in ev if e.get("sk") == "boss_kich" and s["gio"] <= mat.get(i, 999) + 0.05]; print(f"  Bóng ĐK {i}: đặt {bong[i][0]:.2f} ở {bong[i][1]}, nổ {mat.get(i, -1):.2f}; kích {[round(x, 2) for x in k][-1:] or 'không (nổ lây / tự nổ)'}") if i in bong else None
    for i in chieu:
        if i in bong: print(f"  CHIÊU {i}: đặt {bong[i][0]:.2f} ở {bong[i][1]}, nổ sau {mat.get(i, 0) - bong[i][0]:.2f} s" + ("  <-- NỔ SỚM" if mat.get(i, 99) - bong[i][0] < 2.85 else ""), "| nổ cùng lúc:", [(bong[j][3], bong[j][1]) for j in mat if j != i and abs(mat[j] - mat.get(i, 0)) < 0.04])
    print("  -- Bóng điều khiển (mọi quả, theo cờ +0x5c):"); spc = [s["gio"] for s, e in ev if e.get("phim") == [49, 1]]; rm = set()
    for l in gzip.open(os.path.join(D, "ban_ghi", f"{goc}_MxD.jsonl.gz"), "rt"):
        for i, h in json.loads(l).get("tho_bong", {}).items(): (bytes.fromhex(h)[0x5c] == 1) and rm.add(int(i))
    for i in sorted((rm | xa) & set(bong)):
        if bong[i][3] != "MxD": continue
        n = mat.get(i); k = [s["gio"] for s, e in ev if e.get("sk") == "boss_kich" and (i in e["id"] if isinstance(e.get("id"), list) else e.get("id") == i)]; sp = [x for x in spc if n_(mat, i) - 0.45 < x < n_(mat, i)]
        if n is None: print(f"     {i}: đặt {bong[i][0]:.2f}, chưa nổ lúc hết trận"); continue
        s = min(kh, key=lambda s: abs(s["gio"] - n)); phu = tia_cua(bong[i][1], bong[i][4], bong[i][2] or 7); tr = next((x for x in s["nguoi"] if x["minh"]), None); dt = lambda q, n: (int(q[n[0]] // 40), int(q[n[1]] // 40))
        dinh_b = [x for x in kh if n - 0.02 <= x["gio"] <= n + 0.8 and any(y["id"] == bid and y["nhot"] for y in x["nguoi"])]; dinh_m = [x for x in kh if n - 0.02 <= x["gio"] <= n + 0.8 and any(y["minh"] and y["nhot"] for y in x["nguoi"])]
        tr_b = any(y["id"] == bid and y["nhot"] for y in s["nguoi"]); tr_m = bool(tr and tr["nhot"])
        kich = f"kích {k[-1]:.2f}" if k else "não KHÔNG kích" + (f" (Space {n - sp[-1]:.2f} s trước nổ)" if sp else " (nổ lây)"); tre = f", kích→nổ {n - k[-1]:.2f}" if k else ""; kh_ = f", khiên {tr['khien_ms']}" if tr and tr["khien"] else ""; trong = "CÓ" if tr and dt(tr, ("x", "y")) in phu else "không"
        print(f"     {i}: đặt {bong[i][0]:.2f} ở {bong[i][1]} → {kich} → nổ {n:.2f} (nằm {n - bong[i][0]:.2f} s{tre}) | boss dính: {'có' if dinh_b and not tr_b else 'không'} | mình trong tia: {trong}, mình dính: {'CÓ' if dinh_m and not tr_m else 'không'}{kh_}")
    for a, b in doan:                                           # boss dính keo: bao nhiêu giây ô nó nằm trong tia của bóng BLUEE đang nằm
        ks = [s for s in kh if a <= s["gio"] <= b]; phu = 0.0
        for p, q in zip(ks, ks[1:]):
            x = next((n for n in p["nguoi"] if n["id"] == bid), None)
            if x and any(KB.get(z[6]) == "MxD" and (int(x["x2"] // 40), int(x["y2"] // 40)) in tia_cua(tuple(z[1:3]), p["luoi"], z[5] or 7) for z in p["bong"]): phu += q["gio"] - p["gio"]
        print(f"  KEO {a:.2f}–{b:.2f}: chậm {b - a:.1f} s, có bóng BLUEE phủ tới {phu:.1f} s, nhốt ngay sau đó: {'có' if any(s['gio'] <= b + 0.1 and s['gio'] >= b - 0.1 and any(n['id'] == bid and n['nhot'] for n in s['nguoi']) for s in kh) else 'không'}")
    g = next((s for s in kh if any(n["minh"] and n["guc"] for n in s["nguoi"])), None)
    if g: print("  BLUEE GỤC lúc", round(g["gio"], 1), "còn món:", {k: v for k, v in (g["tui"] or {}).items() if v and k in ("shield", "tshield", "needle", "cneedle", "pin", "remote", "glue", "ginseng", "radar", "drill", "spring", "dart", "potion")}, "| bóng trên sàn", [(KB.get(b[6], "BOSS"), tuple(b[1:3])) for b in g["bong"]])
    return {"goc": goc, "chet": chet, "nhot": dict(so)}


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; ban = a.pop(0) if "--ban" in sys.argv else None
    if not a:
        N = [json.loads(l) for l in open(os.path.join(D, "nhat_ky.jsonl"))]; ban = ban or next(r["ban"] for r in reversed(N) if r.get("ban")); a = [r["file"] for r in N if r.get("ban") == ban and r.get("file")]
    for g in a:
        try: mot(g)
        except Exception as e: print(g, "LỖI", type(e).__name__, e)
