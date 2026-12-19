"""THƯỚC ĐO MÓN dùng chung cho mọi não: chỉ nhìn TRẠNG THÁI THẬT trong bản ghi (bóng, tia, bẫy, cờ người), không dựa vào sự kiện não tự ghi. Chỉ đọc.

    python do_mon.py [--chi-tiet] BAN_GHI.jsonl.gz ...
Đòn nổ (Bóng điều khiển, Đinh): vùng = các ô tia của chính đòn (cả bom nổ theo), dựng từng khung vì tia LAN DẦN 0,033 s / ô. Với từng địch: đứng trong vùng đó lúc quả hiện (A), lúc nổ (B), và có bị nhốt
trong 0,8 s sau không (TRÚNG). "Che" = lúc nổ địch đang khiên / bất tử / bị nhốt sẵn. "Có ăn" = nhốt, hoặc làm bật khiên lúc địch đang đứng trong tia của đòn, hoặc phá thú. Có vụ nổ khác tới chỗ nó sau đòn rồi nó mới dính thì ghi NGHI, không tính trúng.
Đinh "không nổ" = còn nằm tới hết trận, hoặc mất mà không thấy tia mới (bị nổ chồng đúng lúc)."""
import collections, gzip, json, os, statistics as st, struct, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, "..", "do_dac")]
from ghi import KHOA, KHOA_MOI, TRUONG
PHE = {"MxD", "xyztt", "xHyo", "HLM36", "BLUEE"}                    # nick của mình
O, COT, HANG = 40, 15, 13


def o_(n, k=""): return int(n["x" + k] // O), int(n["y" + k] // O)
def bay_cua(s):
    """{(c, r): tên bẫy} đang nằm"""
    ra = {}
    for h in s.get("tho_bay") or ():
        b = bytes.fromhex(h); c, r = struct.unpack_from("<2i", b, 0); ra[c, r] = b[8:8 + min(b[31], 22)].decode("ascii", "replace")
    return ra


def ra_khoi(luoi, o, vung, bong):
    """số bước ngắn nhất từ ô o ra ngoài `vung` (không qua vật cản, bóng); 99 = kẹt"""
    if o not in vung: return 0
    thay = {o}; lop = [o]
    for b in range(1, 12):
        moi = []
        for c, r in lop:
            for j in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)):
                if j in thay or not (0 <= j[0] < COT and 0 <= j[1] < HANG) or luoi[j[1] * COT + j[0]] != "0" or j in bong: continue
                if j not in vung: return b
                thay.add(j); moi.append(j)
        lop = moi
    return 99


def gom(tia):
    """{ô: giây tia còn lại lớn nhất}"""
    ra = {}
    for z in tia: ra[z[0], z[1]] = max(ra.get((z[0], z[1]), 0.0), z[2])
    return ra


def doc_tho(f):
    """như ghi.doc_ban_ghi nhưng CỘNG DỒN các khoá tho_nguoi / tho_bong (bản ghi chỉ chép phần tử đổi): -> (trạng thái, sự kiện | None)"""
    s = {k: None for k in KHOA + KHOA_MOI}; s["tho_nguoi"] = {}; s["tho_bong"] = {}
    with gzip.open(f, "rt") as g:
        while True:
            try: l = g.readline()
            except EOFError: return
            if not l: return
            d = json.loads(l)
            if "phim" in d or "sk" in d: yield s, d; continue
            if "nguoi" in d: d["nguoi"] = [dict(zip(TRUONG, n)) for n in d["nguoi"]]
            if d.get("man") not in (None, 4): s = {**s, "tho_nguoi": {}, "tho_bong": {}}
            for k in ("tho_nguoi", "tho_bong"):
                if k in d: d[k] = {**s[k], **d[k]}
            s = {**s, **d}; yield s, None


def nap(f, huong=False):
    """[(mẫu gọn)] của trận chính: dừng khi giờ trận lùi về 0 (sang map thưởng)"""
    L = []; luoi = None; m = 0.0; ev = []
    for s, e in doc_tho(f):
        if e is not None:
            if "sk" in e: ev.append((s.get("gio") or 0.0, e))
            continue
        if s.get("luoi"): luoi = s["luoi"]
        if s["man"] != 4 or not s.get("nguoi") or not luoi: continue
        if m > 5 and s["gio"] < m - 3: break
        m = max(m, s["gio"]); xa = {b[0] for b in s["bong"] if s["tho_bong"].get(str(b[0]), "")[0xb8:0xba] not in ("", "00")}
        co = {n["id"]: s["tho_nguoi"].get(str(i), "") for i, n in enumerate(s["nguoi"])}; bat = lambda h, o: h[2 * o:2 * o + 2] not in ("", "00")
        L.append(dict(t=s["t"], gio=s["gio"], luoi=luoi, ng=s["nguoi"], bong={b[0]: (b[1], b[2]) for b in s["bong"]}, xa=xa, tia=gom(s["tia"]), bay=bay_cua(s), hn=s.get("huong_nhan") if huong else None, tui=s.get("tui") or {}, pw={b[0]: b[5] for b in s["bong"]}, kieu={b[0]: b[6] for b in s["bong"]}, xong=s.get("xong"),
                      keo={i for i, h in co.items() if bat(h, 0xd4)}, chuot={i for i, h in co.items() if bat(h, 0xd3)}))
    return L, ev


def don(L, k0, k1, o, kieu, ma):
    """1 đòn nổ: k0 = mẫu quả / Đinh hiện, k1 = mẫu đầu tiên không còn nó. -> dict"""
    a, z = L[k0], L[k1 - 1]; t1 = L[k1]["t"]; cum = {o: 0.0}; goc = {o}; theo = []; k = k1; moi = set()
    while k < len(L) and L[k]["t"] - t1 < 0.45:                    # tia LAN DẦN 0,033 s / ô: từng khung, thêm ô tia mới kề vùng và thẳng hàng với 1 quả đã nổ trong đòn
        for i, p in z["bong"].items():
            if p in cum and p not in goc and i not in L[k]["bong"]: goc.add(p); theo.append(p)
        t0, cu = L[k]["tia"], L[k - 1]["tia"]; con = {c for c in t0 if c not in cum and t0[c] > cu.get(c, 0.0) + 0.02}; moi |= con; con = {c for c in moi if c not in cum}; them = True      # tia mới, hoặc ô đang cháy được thắp lại
        while them:
            them = [c for c in con if any((c[0] + x, c[1] + y) in cum for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))) and any(c[0] == g[0] or c[1] == g[1] for g in goc)]
            for c in them: cum[c] = L[k]["t"] - t1; con.discard(c)
        k += 1
    if len(cum) < 2: return dict(kieu=kieu, gio=a["gio"], o=o, no=False, nam=t1 - a["t"], dich=[])
    ds = []
    nguoi0 = {n["id"]: n for n in a["ng"]}
    for n in z["ng"]:
        if n["ten"] in PHE or n["guc"]: continue
        n0 = nguoi0.get(n["id"], n); b0 = set(a["bong"].values()); q = ra_khoi(a["luoi"], o_(n0, "2"), cum, b0); tr = nghi = False; j = k1
        if not n["nhot"]:
            while j < len(L) and L[j]["t"] - t1 < 0.8:
                x = next((x for x in L[j]["ng"] if x["id"] == n["id"]), None)
                if x and x["nhot"]:
                    p = o_(x, "2"); tr = p in cum or min(abs(x["x2"] / O - c - .5) + abs(x["y2"] / O - r - .5) for c, r in cum) < 0.9
                    sau = {c for v in range(min(k, j), j + 1) for c in L[v]["tia"] if L[v]["tia"][c] > L[v - 1]["tia"].get(c, 0.0) + 0.02} - set(cum); nghi = tr and L[j]["t"] - t1 > 0.15 and any(abs(p[0] - c) + abs(p[1] - r) <= 1 for c, r in sau); tr = tr and not nghi; break      # có vụ nổ KHÁC tới chỗ nó sau đòn này
                j += 1
        ep = not n0["khien"] and n["khien"]                        # bật khiên lúc quả đang nằm: bị ép tốn khiên, không phải trúng
        kb = None
        if not n["khien"] and not n["nhot"] and not tr:            # khiên tự động bật vì tia của đòn này = cũng ăn dame
            j2 = k1
            while j2 < len(L) and L[j2]["t"] - t1 < 0.6:
                x = next((x for x in L[j2]["ng"] if x["id"] == n["id"]), None)
                if x and x["khien"]: kb = L[j2]["t"] - t1 if o_(x, "2") in L[j2]["tia"] and o_(x, "2") in cum else None; break
                j2 += 1
        mt = None
        if n["thu"]:                                             # mất thú vì tia của đòn này
            for v in range(k1, len(L)):
                if L[v]["t"] - t1 > 0.6: break
                x = next((x for x in L[v]["ng"] if x["id"] == n["id"]), None)
                if x and not x["thu"]: mt = o_(x, "2") in cum and o_(x, "2") in L[v]["tia"]; break
        ds.append(dict(id=n["id"], ep=ep, khien_bat=kb is not None, mat_thu=bool(mt), ten=n["ten"] or n["ma"], A=o_(n0, "2") in cum, B=o_(n, "2") in cum, che=bool(n["khien"] or n["bat_tu"] or n["nhot"]), che0=bool(n0["khien"] or n0["bat_tu"] or n0["nhot"]), thu=n["thu"], buoc=q, toc=n["toc"], trung=tr, nghi=nghi, sau=L[j]["t"] - t1 if tr else None,
                       cach=abs(n0["x2"] - o[0] * O - 20) / O + abs(n0["y2"] - o[1] * O - 20) / O))
    m = next((n for n in z["ng"] if n["minh"]), None)
    return dict(kieu=kieu, gio=a["gio"], o=o, no=True, nam=t1 - a["t"], vung=len(cum), theo=len(theo), dich=ds, minh_khien=bool(m and m["khien"]), minh_trong=bool(m and o_(m) in cum), ma=ma)


def cac_don(L):
    """[(kiểu, k hiện, k mất, ô)] mọi Bóng điều khiển và Đinh từng nằm trên sàn rồi mất"""
    ra = []; hien = {}; dh = {}
    for k, s in enumerate(L):
        for i in s["xa"]: hien.setdefault(i, k)
        for i in [i for i in hien if hien[i] >= 0 and i not in s["bong"]]: ra.append(("xa", hien[i], k, L[k - 1]["bong"].get(i, (0, 0)))); hien[i] = -1
        for o, ten in s["bay"].items():
            if ten == "pin": dh.setdefault(o, k)
        for o in [o for o in dh if o not in s["bay"]]: ra.append(("dinh", dh.pop(o), k, o))
    return ra


def mot(f):
    """-> (danh sách đòn nổ, danh sách Keo / Bẫy chuột, sự kiện)"""
    L, ev = nap(f); ra = []; bay = []; hien = {}; dh = {}; kh = {}
    for k, s in enumerate(L):
        for i in s["xa"]:
            if i not in hien: hien[i] = k
        for i in [i for i in hien if hien[i] >= 0 and i not in s["bong"]]: ra.append(don(L, hien[i], k, L[k - 1]["bong"].get(i, (0, 0)), "xa", i)); hien[i] = -1
        for o, ten in s["bay"].items():
            if ten == "pin" and o not in dh: dh[o] = k
            elif ten in ("glue", "net", "banana") and o not in kh: kh[o] = [ten, s["t"], s["gio"], None]
        for o in [o for o in dh if o not in s["bay"]]: ra.append(don(L, dh.pop(o), k, o, "dinh", None))
        cu = L[k - 1] if k else s
        for i in (s["keo"] - cu["keo"]) | (s["chuot"] - cu["chuot"]):
            n = next(n for n in s["ng"] if n["id"] == i); g = min(kh, key=lambda o: abs(o[0] - n["x2"] / O + .5) + abs(o[1] - n["y2"] / O + .5), default=None)
            if g: kh[g][3] = n["ten"] or n["ma"]; kh[g].append(s["t"] - kh[g][1])
        for o in [o for o in kh if o not in s["bay"]]: v = kh.pop(o); bay.append(dict(mon=v[0], gio=v[2], o=o, nam=s["t"] - v[1], ai=v[3]))
    bay += [dict(mon=v[0], gio=v[2], o=o, nam=None, ai=v[3]) for o, v in kh.items()]; ra += [dict(kieu="dinh", gio=L[k]["gio"], o=o, no=False, nam=None, dich=[]) for o, k in dh.items()]
    return ra, bay, ev


def tk(ten, ds):
    n = len(ds); no = [d for d in ds if d["no"]]; tr = [d for d in no if any(x["trung"] for x in d["dich"])]; X = [x for d in no for x in d["dich"]]; md = lambda v: f"{st.median(v):.2f}" if v else "-"
    print(f"== {ten}: {n} lần hiện, {len(no)} nổ, {len(tr)} đòn TRÚNG ({100 * len(tr) // max(1, len(no))} %), {sum(x['trung'] for x in X)} lượt địch bị nhốt, {sum(x['nghi'] for x in X)} nghi; thêm: làm bật khiên {sum(x['khien_bat'] for x in X)}, phá thú {sum(x['mat_thu'] for x in X)}, ép bật khiên trước lúc nổ {sum(x['ep'] for x in X)} -> đòn CÓ ĂN {sum(any(x['trung'] or x['khien_bat'] or x['mat_thu'] for x in d['dich']) for d in no)}")
    print(f"   hiện -> nổ trung vị {md([d['nam'] for d in no])} s | vùng {md([d['vung'] for d in no])} ô | số bom nổ theo {md([d['theo'] for d in no])} | địch còn sống lúc nổ tb {len(X) / max(1, len(no)):.1f} | địch trong vùng lúc hiện tb {sum(x['A'] for x in X) / max(1, len(no)):.2f}, lúc nổ {sum(x['B'] for x in X) / max(1, len(no)):.2f}")
    a = [x for x in X if x["A"] and not x["che"]]; print(f"   địch TRONG vùng lúc hiện, không che: {len(a)} lượt -> trúng {sum(x['trung'] for x in a)}; cần bao nhiêu bước để ra (bước: trúng/lượt):", {b: f"{sum(x['trung'] for x in a if x['buoc'] == b)}/{sum(x['buoc'] == b for x in a)}" for b in sorted({x['buoc'] for x in a})})
    b = [x for x in X if not x["A"] and not x["che"]]; print(f"   địch NGOÀI vùng lúc hiện: {len(b)} lượt -> trúng {sum(x['trung'] for x in b)} | bị che (khiên / bất tử / nhốt sẵn) lúc nổ mà ở trong vùng: {sum(x['che'] and x['B'] for x in X)}")


if __name__ == "__main__":
    ct = "--chi-tiet" in sys.argv; fs = [a for a in sys.argv[1:] if not a.startswith("--")]; T = collections.defaultdict(list); B = []
    for f in fs:
        
        try: r, b, _ = mot(f)
        except Exception as e: print("bỏ", os.path.basename(f), type(e).__name__, e); continue
        B += b
        for d in r: T[d["kieu"]].append({**d, "f": os.path.basename(f)[9:15]})
    for k, ten in (("xa", "BÓNG ĐIỀU KHIỂN"), ("dinh", "ĐINH")): tk(ten, T[k])
    if ct:
        for k in T:
            for d in T[k]: print(k, d["f"], f"{d['gio']:.1f}", d["o"], f"nằm {d['nam'] or 0:.2f}", "" if d["no"] else "KHÔNG NỔ", "vùng", d.get("vung"), "theo", d.get("theo"), [f"{x['ten']} {'A' if x['A'] else '-'}{'B' if x['B'] else '-'}{' che' if x['che'] else ''}{' thu' if x['thu'] else ''} cách {x['cach']:.1f} bước {x['buoc']}{' TRÚNG' if x['trung'] else ' nghi' if x['nghi'] else ''}{' bật khiên' if x['khien_bat'] else ''}{' mất thú' if x['mat_thu'] else ''}" for x in d["dich"]])
    for m in ("glue", "net", "banana"):
        v = [b for b in B if b["mon"] == m]; print(f"== {m}: {len(v)} cái lên sàn, dính:", dict(collections.Counter("phe mình" if b["ai"] in PHE else "địch" if b["ai"] else "không ai" for b in v)), "| nằm trung vị", f"{st.median([b['nam'] for b in v if b['nam']]):.1f} s" if any(b["nam"] for b in v) else "-")
