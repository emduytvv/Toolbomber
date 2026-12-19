"""THƯỚC ĐO: Bóng điều khiển của mình có bị bom KHÁC lây nổ không (chỉ đọc bản ghi).

    python do_lay.py FILE.jsonl.gz ...        # bản ghi boss (sự kiện boss_xa_dat) và pro (pro_kip_bam)
Mỗi quả điều khiển R, mỗi quả khác X nổ lúc R còn nằm mà R ở trong chữ thập của X (cùng hàng / cột, giữa không có khối, cách <= tầm X đọc được từ bộ nhớ):
  lây      = R mất trong 0,35 s sau khi X nổ, mình KHÔNG bấm Space trong 0,3 s trước lúc R mất
  kích     = R mất nhưng có Space của mình sát đó: chính R do mình kích rồi kéo X nổ theo, không nói được gì về lây (chỉ in số)
  không nổ = R vẫn nằm sau 0,35 s
Tầm X = 0 (không Radar, không biết tầm) thì bỏ, đếm riêng."""
import gzip, json, os, sys
LAN = 0.35


def nap(f):
    mau = []; sp = []; xa = []; kip = []; s = {"bong": [], "tia": [], "luoi": None, "gio": 0.0}
    try:
        with gzip.open(f, "rt") as h:
            for l in h:
                try: d = json.loads(l)
                except ValueError: continue
                if "phim" in d:
                    if d["phim"] == [49, 1]: sp.append(d["t"])
                    continue
                k = d.get("sk")
                if k:
                    if k == "boss_xa_dat": xa.append(d["id"])
                    elif k == "pro_kip_bam": kip.append((d["t"], d["o"]))
                    continue
                for a in ("bong", "tia", "luoi", "gio"):
                    if d.get(a) is not None: s[a] = d[a]
                if "t" in d: mau.append((d["t"], s["gio"], {b[0]: (b[1], b[2], b[5]) for b in s["bong"]}, {(z[0], z[1]) for z in s["tia"]}, s["luoi"]))
    except (EOFError, OSError): pass
    return mau, sp, xa, kip


def trong_tam(luoi, x, r):
    """R (c, r) trong chữ thập của X (c, r, tầm): cách mấy ô, None nếu không"""
    (xc, xr, pw), (c, q) = x, r
    if (xc != c) == (xr != q): return None
    d = abs(xc - c) + abs(xr - q); bc, br = (c > xc) - (c < xc), (q > xr) - (q < xr)
    if luoi and any(luoi[(xr + br * k) * 15 + xc + bc * k] != "0" for k in range(1, d)): return None
    return d


def mot(f):
    mau, sp, xa, kip = nap(f); ra = []; hien = {}; mat = {}; cu = {}
    for k, (t, gio, bong, tia, luoi) in enumerate(mau):
        for i in bong:
            if i not in cu: hien[i] = k
        for i in cu:
            if i not in bong: mat[i] = k
        cu = bong
    xa = set(xa)
    for tb, o in kip:                                                  # pro: quả mới hiện ở ô o trong 0,25 s sau khi bấm
        i = next((i for i, k in hien.items() if tb - 0.02 <= mau[k][0] <= tb + 0.25 and mau[k][2][i][:2] == (o % 15, o // 15)), None)
        if i is not None: xa.add(i)
    no = []                                                            # (k, id) quả thường nổ thật: mất và ô nó có tia trong 0,12 s
    for i, k in mat.items():
        c, r, pw = mau[k - 1][2][i]
        if any((c, r) in mau[j][3] for j in range(k, min(k + 12, len(mau))) if mau[j][0] - mau[k][0] <= 0.12): no.append((k, i))
    for R in xa:
        if R not in hien: continue
        ka, kd = hien[R], mat.get(R, len(mau) - 1); c, r, _ = mau[ka][2][R]
        for k, X in no:
            if X == R or X in xa or not ka < k <= kd: continue
            x = mau[k - 1][2][X]; d = trong_tam(mau[k][4], x, (c, r))
            if d is None: continue
            tx = mau[k][0]; con = any(R in m[2] for m in mau[k:] if m[0] - tx > LAN) or (kd == len(mau) - 1 and R not in mat)
            if x[2] <= 0: ra.append(("khong_biet_tam", f, mau[k][1], R, X, d, x[2])); continue
            if d > x[2]: continue
            if con: ra.append(("khong_no", f, mau[k][1], R, X, d, x[2])); continue
            td = mau[mat[R]][0]
            ra.append(("kich" if any(td - 0.3 <= z <= td + 0.02 for z in sp) else "lay", f, mau[k][1], R, X, d, x[2], round(td - tx, 3)))
    return ra, len([R for R in xa if R in hien])


if __name__ == "__main__":
    T = {}; n = 0
    for f in sys.argv[1:]:
        ra, so = mot(f); n += so
        for z in ra: T.setdefault(z[0], []).append(z)
    print(f"{len(sys.argv) - 1} bản ghi, {n} Bóng điều khiển của mình")
    for k in ("lay", "khong_no", "kich", "khong_biet_tam"):
        v = T.get(k, []); print(f"{k}: {len(v)}")
        for z in v[:12] if k != "kich" else (): print("   ", os.path.basename(z[1])[9:19], f"giây {z[2]:.2f} ĐK #{z[3]} trong tia của #{z[4]}, cách {z[5]} ô, tầm {z[6]}" + (f", mất sau {z[7]} s" if len(z) > 7 else ""))
