"""Phân tích bản ghi đo (ghi.py) -> số đo: bóng, tia, trúng tia, tầm máy, di chuyển, đặt bóng, Kính soi.

    python phan_tich.py ban_ghi/*.jsonl.gz [--muc bong,tam,trung,di,re,dat,soi]
Mỗi hàm p_* nhận danh sách bản ghi đã nạp (list dòng theo giờ) và in số (trung vị, p10, p90, n). Kết quả đã chốt: SO_DO.md.
"""
import argparse, collections, os
import numpy as np
from ghi import doc_ban_ghi
from phim import VEC_HUONG, TEN, SPACE, MUI_TEN

KE = {0: (-1, 0), 1: (0, -1), 2: (1, 0), 3: (0, 1)}       # hướng tia


def tk(ds, he=1.0, le=2):
    a = np.array([x for x in ds if x is not None], float) * he
    return "n=0" if not len(a) else f"trung vị {np.median(a):.{le}f}  p10 {np.percentile(a, 10):.{le}f}  p90 {np.percentile(a, 90):.{le}f}  (nhỏ {a.min():.{le}f}, lớn {a.max():.{le}f}, n={len(a)})"


class Tran:
    """1 bản ghi: kh = [trạng thái theo giờ], ev = [phím / ghi chú], bong = {id: thông tin}, no = [vụ nổ]"""
    def __init__(self, f):
        self.ten = os.path.basename(f); self.kh = []; self.ev = []
        for s, e in doc_ban_ghi(f):
            if e: self.ev.append(e)
            elif s["nguoi"] and s["man"] == 4 and not s["xong"] and s["luoi"]: self.kh.append(s)
        self.t = np.array([s["t"] for s in self.kh]); self._bong()

    def luc(self, t): return self.kh[max(0, int(np.searchsorted(self.t, t, "right")) - 1)]
    def minh(self, s): return next(n for n in s["nguoi"] if n["minh"])

    def _bong(self):
        self.bong = {}; self.do_mat = []; cu = None      # do_mat: (t, món, ô, người nhặt | None)
        for s in self.kh:
            ids = set()
            for b in s["bong"]:
                ids.add(b[0])
                if b[0] not in self.bong:
                    gan = sorted((max(abs(n["x"] - b[1] * 40 - 20), abs(n["y"] - b[2] * 40 - 20)), n["ten"], n["minh"], n["suc"]) for n in s["nguoi"] if n["song"])
                    g = gan[0] if gan and gan[0][0] < 32 and (len(gan) < 2 or gan[1][0] > 32) else None
                    self.bong[b[0]] = dict(id=b[0], o=(b[1], b[2]), t0=s["t"], chu=g and g[1], minh=bool(g and g[2]), suc=g and g[3], luoi=s["luoi"], pw=b[5],
                                           kieu=b[6], cu=cu is None, t1=None, sau=None, dung=b[3])
                x = self.bong[b[0]]; x["pw"] = max(x["pw"], b[5])
                if (b[1], b[2]) != x["o"] or b[4]: x["doi_cho"] = True
            if cu:
                for b in cu["bong"]:
                    if b[0] not in ids and self.bong[b[0]]["t1"] is None: self.bong[b[0]].update(t1=s["t"], truoc=cu, sau=s)
                con = {(d[0], d[1], d[2]) for d in s["do"]}; tia = {(t[0], t[1]) for t in s["tia"]}
                for d in cu["do"]:
                    if (d[0], d[1], d[2]) not in con and d[3] <= 0:
                        # nhặt = vị trí server (x2, y2) vừa vào ô món (± nửa ô + 4 px); tia cháy món thì không ai ở đó
                        ng = [n["ten"] for n in s["nguoi"] if n["song"] and not n["nhot"] and abs(n["x2"] - d[0] * 40 - 20) < 24 and abs(n["y2"] - d[1] * 40 - 20) < 24]
                        self.do_mat.append((s["t"], d[2], (d[0], d[1]), ng[0] if len(ng) == 1 else None if not ng else "?", (d[0], d[1]) in tia))
            cu = s
        for x in self.bong.values():          # kiểu bóng chỉ có ở bóng của MÌNH (pw > 0 thì không: bật Radar là bóng máy cũng có) -> chắc hơn gán người gần nhất
            ten = next(n["ten"] for n in self.kh[0]["nguoi"] if n["minh"])
            if x["kieu"]: x.update(minh=True, chu=ten)
            elif x["minh"]: x.update(minh=False, chu=None)

    def vu_no(self):
        """[(bóng, {hướng: (số ô tia, lý do dừng)})]. Mỗi tia = chuỗi ô CÙNG HƯỚNG lan ra mỗi ô ~33 ms, ô cuối là loại 2 (đầu tia).
        lý do: het_tam = có đầu tia và ô sau là sàn (có đồ / bóng cũng vậy: không chặn tia) -> n = TẦM THẬT; thung / cung / mep = bị chặn; lan = không thấy đầu (tia khác đè)"""
        ra = []
        for b in sorted((b for b in self.bong.values() if b["t1"] and not b.get("doi_cho")), key=lambda b: b["t1"]):
            i, j = np.searchsorted(self.t, [b["t1"], b["t1"] + 0.4]); ks = self.kh[i:j]
            if not any((x[0], x[1], x[3]) == (*b["o"], 0) for s in ks[:8] for x in s["tia"]): continue
            luoi = [self.luc(b["t1"] - d)["luoi"] for d in (0.01, 0.3, 0.6)]; kq = {}
            for h, (dc, dr) in KE.items():
                n = 0; cuoi = None
                while cuoi != 2:
                    q = (b["o"][0] + dc * (n + 1), b["o"][1] + dr * (n + 1))
                    l = next((x[3] for s in ks for x in s["tia"] if (x[0], x[1]) == q and x[4] == h and x[2] > 0.5 and abs(s["t"] - b["t1"] - 0.033 * n) < 0.05), None)
                    if l is None: break
                    n += 1; cuoi = l
                q = (b["o"][0] + dc * (n + 1), b["o"][1] + dr * (n + 1))
                if not (0 <= q[0] < 15 and 0 <= q[1] < 13): ly = "mep"
                else:
                    v = [l[q[1] * 15 + q[0]] for l in luoi]; ly = "cung" if v[0] == "1" else "thung" if "2" in v else "het_tam" if cuoi == 2 else "lan"
                kq[h] = (n, ly if cuoi == 2 or ly != "mep" else "lan")
            ra.append((b, kq))
        return ra


def p_bong(ds):
    print("== BÓNG / TIA")
    nam, nam_m, chuyen, doi_tia = [], [], [], []
    for T in ds:
        no = sorted((b for b in T.bong.values() if b["t1"] and not b["cu"]), key=lambda b: b["t1"])
        for b in no:
            d = b["t1"] - b["t0"]
            if d > 2.8: (nam if b["minh"] else nam_m).append(d)
        for b in no:          # dây chuyền: nổ sớm, ô bóng nằm trong tia của quả nổ trước
            if b["t1"] - b["t0"] < 2.8:
                truoc = [x for x in no if x is not b and 0 <= b["t1"] - x["t1"] < 0.4 and (x["o"][0] == b["o"][0] or x["o"][1] == b["o"][1])]
                if truoc: x = truoc[-1]; chuyen.append((b["t1"] - x["t1"], abs(x["o"][0] - b["o"][0]) + abs(x["o"][1] - b["o"][1])))
        mo = {}; tre = []
        for s in T.kh:
            nay = {(t[0], t[1]): t for t in s["tia"]}
            for o in [o for o in mo if o not in nay]: doi_tia.append((s["t"] - mo.pop(o)[0],))
            for o, t in nay.items(): mo.setdefault(o, (s["t"], t[2]))
    print("nằm tới nổ, mình (s):", tk(nam, le=3)); print("nằm tới nổ, máy  (s):", tk(nam_m, le=3))
    print("dây chuyền trễ (s):", tk([c[0] for c in chuyen], le=3)); print("tia còn trên ô (s):", tk([d[0] for d in doi_tia], le=3))
    lan = collections.defaultdict(list)
    for T in ds:
        for b, kq in T.vu_no():
            i, j = np.searchsorted(T.t, [b["t1"] - 0.02, b["t1"] + 0.5])
            for h, (n, ly) in kq.items():
                if ly == "lan": continue
                for k in range(1, n + 1):
                    q = (b["o"][0] + KE[h][0] * k, b["o"][1] + KE[h][1] * k)
                    s = next((s for s in T.kh[i:j] if any((t[0], t[1]) == q for t in s["tia"])), None)
                    if s: lan[k].append(s["t"] - b["t1"])
    for k in sorted(lan): print(f"  tia tới ô cách {k}: {tk(lan[k], 1000, 0)} ms")


TOI_DA = {"Zom Kang": 9, "Go Ril": 9, "Kong Kong": 8, "Ghost": 8}      # tầm tối đa từng máy (đo sau khi ăn Ultra)


def kq_gon(T, b): return {"trái lên phải xuống".split()[h]: v for h, v in next(k for x, k in T.vu_no() if x is b).items()}


def p_tam(ds):
    """tầm thật từng quả so với số Nước / Ultra chủ đã nhặt TRƯỚC LÚC ĐẶT (hoặc trước lúc nổ)"""
    print("== TẦM"); tong = collections.Counter()
    for T in ds:
        print(T.ten); theo = collections.defaultdict(list)
        for b, kq in T.vu_no():
            # bỏ quả nổ cùng lúc với quả khác trong tầm nhìn thẳng (dây chuyền: tia đè nhau, đo sai)
            if any(x is not b and x["t1"] and abs(x["t1"] - b["t1"]) < 0.35 and (x["o"][0] == b["o"][0] or x["o"][1] == b["o"][1] or abs(x["t1"] - b["t1"]) < 0.02) for x in T.bong.values()): continue
            if b["chu"]: theo[b["chu"]].append((b, {n for n, ly in kq.values() if ly == "het_tam"}))
        for ten, rs in theo.items():
            nhat = sorted((t, ma) for t, ma, o, ng, tia in T.do_mat if ng == ten and ma in (2, 4, 17)); dong = []; truoc = None
            for b, het in rs:
                if not het: continue
                def du(t, quy):          # mô phỏng: gốc 2, Nước +1, Ultra = tối đa, Quỷ xanh lá (17): -1 (quy=1) hoặc về 2 (quy=2)
                    x = 2
                    for tt, m in nhat:
                        if tt < t: x = min(TOI_DA.get(ten, 8), x + 1) if m == 2 else TOI_DA.get(ten, 8) if m == 4 else max(1, x - 1) if quy == 1 else 2
                    return x
                that = max(het); loai = "mình" if b["minh"] else "máy"; d1, d2 = du(b["t0"], 1), du(b["t0"], 2); tre = du(b["t1"], 1)
                co = "có quỷ 17" if any(m == 17 and t < b["t0"] for t, m in nhat) else "không quỷ"
                tong[(loai, co, f"tầm đo - dự đoán = {that - d1:+d}" + (f" (nếu quỷ về 2: {that - d2:+d})" if d1 != d2 else ""))] += 1
                if tre != d1: tong[(loai, "nhặt Nước SAU khi đặt, trước khi nổ", "bóng dài theo lúc ĐẶT" if that == d1 else "dài theo lúc NỔ" if that == tre else "khác")] += 1
                if len(het) > 1: tong[(loai, "các hướng khác nhau", "")] += 1
                if that != d1: dong.append(f"!! {b['t0'] - T.t[0]:.1f}s id {b['id']} ô {b['o']} đo {sorted(het)} dự {d1} {kq_gon(T, b)}")
                if that != truoc: dong.append(f"{b['t0'] - T.t[0]:.0f}s: {that}"); truoc = that
            print(f"  {ten}{' (mình)' if rs[0][0]['minh'] else ''}: {len(rs)} quả, đo được {sum(1 for r in rs if r[1])} | tầm:", " -> ".join(dong))
            print("       nhặt:", [(round(t - T.t[0], 1), {2: "Nước", 4: "Ultra", 17: "QUỶ XANH"}[m]) for t, m in nhat])
        print("  pw > 0:", collections.Counter("mình" if b["minh"] else "không phải mình / chưa rõ chủ" for b in T.bong.values() if b["pw"] > 0), "tổng bóng", len(T.bong), "| minh_dung lúc hiện:", collections.Counter((b["minh"], b["dung"]) for b in T.bong.values()))
    print("  TỔNG:"); [print("   ", k, v) for k, v in sorted(tong.items())]


def p_trung(ds):
    print("== TRÚNG TIA (lúc nhốt 0->1 hoặc khiên 0->1 hoặc rơi thú)"); dem = collections.Counter()
    for T in ds:
        cu = None
        for i, s in enumerate(T.kh):
            if cu:
                for a, b in zip(cu["nguoi"], s["nguoi"]):
                    loai = "nhot" if b["nhot"] and not a["nhot"] else "khien" if b["khien"] and not a["khien"] else None
                    if not loai or a["ten"] != b["ten"]: continue
                    tia = {(t[0], t[1]): t[2] for k in T.kh[max(0, i - 40):i + 1] if s["t"] - k["t"] < 0.15 for t in k["tia"]}
                    o = (int(b["x"] // 40), int(b["y"] // 40)); o2 = (int(b["x2"] // 40), int(b["y2"] // 40)); gan = []
                    dem[(loai, b["minh"], "ô vẽ trong tia" if o in tia else "ô vẽ NGOÀI tia", "ô server trong tia" if o2 in tia else "ô server NGOÀI tia")] += 1
                    for (c, r), con in tia.items():
                        dx, dy = b["x2"] - c * 40 - 20, b["y2"] - r * 40 - 20
                        if max(abs(dx), abs(dy)) < 45: gan.append((round(dx, 1), round(dy, 1), round(con, 2)))
                    print(f"  {T.ten[:15]} {s['t'] - T.t[0]:6.1f}s {b['ten'][:9]:9} {loai:5} ô {o} {'TRONG ô tia' if o in tia else 'NGOÀI ô tia'} | x2 ô {o2} {'TRONG' if o2 in tia else 'NGOÀI'} lệch tâm (theo x2) {sorted(gan, key=lambda g: abs(g[0]) + abs(g[1]))[:3]} toc {b['toc']}")
            cu = s
    print("  tổng:"); [print("   ", k, v) for k, v in dem.most_common()]
    # ngược lại: ô server nằm trong ô tia mà KHÔNG bị gì (không nhốt / khiên / bất tử / thú)
    dung = collections.Counter(); con_lai = []
    for T in ds:
        dang = {}
        for s in T.kh:
            tia = {(t[0], t[1]): t[2] for t in s["tia"]}
            for n in s["nguoi"]:
                o2 = (int(n["x2"] // 40), int(n["y2"] // 40)); k = n["ten"]; mien = n["nhot"] or n["khien"] or n["bat_tu"] or n["thu"] or not n["song"]
                if o2 in tia and not mien: dang.setdefault(k, [s["t"], tia[o2], n["x2"] % 40 - 20, n["y2"] % 40 - 20]); dang[k].append(tia[o2])
                elif k in dang:
                    d = dang.pop(k); kq = "rồi trúng" if mien and (n["nhot"] or n["khien"]) else "thoát"
                    dung[kq] += 1; con_lai.append((kq, round(s["t"] - d[0], 3), round(d[1], 2), round(d[-1], 2), round(d[2]), round(d[3])))
    print("  ô server ở trong tia:", dict(dung)); tr = [c for c in con_lai if c[0] == "rồi trúng"]; th = [c for c in con_lai if c[0] == "thoát"]
    print("   trúng: trễ từ lúc vào ô tia (ms):", tk([c[1] for c in tr], 1000, 0), "| tia còn lúc vào:", tk([c[2] for c in tr]))
    print("   thoát (ở trong ms, tia còn lúc vào, lúc ra, lệch tâm):", sorted([(round(c[1] * 1000),) + c[2:] for c in th], reverse=True)[:25])


def _doan(T):
    """[(t0, t1, tập phím giữ)] mũi tên đang giữ theo thời gian (theo lệnh đã gửi)"""
    ra = []; giu = []; t0 = None
    for e in T.ev:
        if "phim" not in e or e["phim"][0] not in MUI_TEN: continue
        k, d = e["phim"]
        if t0 is not None and e["t"] > t0: ra.append((t0, e["t"], tuple(giu)))
        if d and k not in giu: giu.append(k)
        elif not d and k in giu: giu.remove(k)
        t0 = e["t"]
    return ra


def _vet(T, t0, t1):
    i, j = np.searchsorted(T.t, [t0, t1]); ks = T.kh[max(0, i - 1):j]
    return [(s["t"], T.minh(s)) for s in ks]


def p_di(ds):
    print("== DI CHUYỂN (vị trí x, y = máy mình vẽ; x2, y2 = vị trí server báo lại)")
    v, v2, dau, tre_x, tre_dung, truot, tre_2, sau = (collections.defaultdict(list) for _ in range(8))
    for T in ds:
        D = _doan(T)
        for i, (a, b, g) in enumerate(D):
            if len(g) != 1: continue
            k = g[0]; dc, dr = VEC_HUONG[k]; vt = _vet(T, a, b)
            if len(vt) < 3 or vt[0][1]["nhot"] or vt[0][1]["thu"]: continue
            m0 = vt[0][1]; toc = m0["toc"]; tr = lambda m, d="": m["x" + d] * dc + m["y" + d] * dr
            nghi = [m for _, m in _vet(T, a - 0.08, a)]; yen = i > 0 and not D[i - 1][2] and a - D[i - 1][0] > 0.1 and all((m["x"], m["y"]) == (m0["x"], m0["y"]) for m in nghi)
            dich = [(t - a, tr(m) - tr(m0), tr(m, "2") - tr(m0, "2")) for t, m in vt]
            di = next((t for t, d, _ in dich if d > 0.3), None)
            if yen and di is not None:
                tre_x[0].append(di); x2 = next((t for t, _, d in dich if d > 0.3), None); tre_2[0].append(x2)
                d50 = [d for t, d, _ in dich if di <= t < di + 0.05]
                if b - a > di + 0.06 and d50: dau[toc].append(max(d50) / 0.05)
            # tốc: đoạn đang chạy đều (bỏ 60 ms đầu, vị trí còn đổi)
            ch = [(t, d, e) for t, d, e in dich if di is not None and t > di + 0.06 and m0["toc"] == vt[-1][1]["toc"]]
            het = max((d for _, d, _ in dich), default=0); ch = [c for c in ch if c[1] < het - 0.5]
            if len(ch) > 8 and ch[-1][0] - ch[0][0] > 0.1:
                h = np.polyfit([c[0] for c in ch], [c[1] for c in ch], 1); v[toc].append(h[0])
            if i + 1 < len(D) and not D[i + 1][2] and D[i + 1][1] - b > 0.1 and dich[-1][1] > 4 and tr(vt[-1][1]) > tr(vt[-3][1]):      # đang chạy thì nhả hết
                vs = _vet(T, b, min(D[i + 1][1], b + 0.3)); p = [tr(m) for _, m in vs]; cuoi = p[-1]
                tc = next(t for (t, m), q in zip(vs, p) if abs(q - cuoi) < 0.05); tre_dung[0].append(max(0, tc - b)); truot[toc].append(cuoi - p[0])
    print("trễ nhấn -> x đổi (ms):", tk(tre_x[0], 1000, 0)); print("trễ nhấn -> x2 (server) đổi (ms):", tk(tre_2[0], 1000, 0))
    print("trễ nhả -> dừng hẳn (ms):", tk(tre_dung[0], 1000, 0))
    for t in sorted(v): print(f"  tốc {t}: {tk(v[t], 1, 1)} px/s   50 ms đầu: {tk(dau[t], 1, 0)}   trôi sau nhả: {tk(truot[t], 1, 1)} px")


def p_re(ds):
    print("== RẼ / HAI PHÍM / ÉP")
    re_, hai, ep = [], [], collections.defaultdict(list)
    for T in ds:
        sk = [e for e in T.ev if "sk" in e]
        for e, sau in zip(sk, sk[1:]):
            if sau["sk"] not in ("xong_dt", "ep_bong") and e["sk"] != "bong": continue
            if e["sk"] == "re":
                if "phia" not in e: continue
                dc, dr = VEC_HUONG[e["ma"]]; pc, pr = VEC_HUONG[e["phia"]]; vt = _vet(T, e["t"], e["t"] + 0.4); cx, cy = e["o"][0] * 40 + 20, e["o"][1] * 40 + 20
                ls = [(t - e["t"], (m["x"] - cx) * pc + (m["y"] - cy) * pr, (m["x"] - cx) * dc + (m["y"] - cy) * dr) for t, m in vt]
                cheo = any(abs(q[1] - p[1]) > 0.3 and abs(q[2] - p[2]) > 0.3 for p, q in zip(ls, ls[1:]))     # đi chéo: vừa trượt vừa tiến trong 1 khung
                ttr = next((t for t, l, d in ls if d > 3), None)
                re_.append((e["lan_minh"], e["lan_ben"], round(ls[0][1], 1), round(ls[-1][1], 1), round(ls[-1][2], 1), ttr and round(ttr * 1000), "chéo" if cheo else "", TEN[e["ma"]]))
            if e["sk"] == "hai_phim":
                t = next((x["t"] for x in T.ev if "phim" in x and x["t"] >= e["t"] and x["phim"] == [e["moi"], 1]), None)
                tn = next((x["t"] for x in T.ev if "phim" in x and x["t"] >= e["t"] and x["phim"] == [e["cu"], 0]), None)
                if t is None or tn is None: continue
                a0, b0 = min(t, tn), max(t, tn); vt = _vet(T, a0, b0 + 0.3); h = [(x - a0, m["huong"], m["x"], m["y"]) for x, m in vt]
                doi = [h[0]] + [q for p, q in zip(h, h[1:]) if p[1] != q[1]]
                dung = 0; cu = h[0]                                  # quãng đứng yên dài nhất trong lúc đổi phím
                for q in h[1:]:
                    if q[2:] != cu[2:]: dung = max(dung, q[0] - cu[0]); cu = q
                hai.append((e["chong"], TEN[e["cu"]], TEN[e["moi"]], [(round(d[0], 3), d[1]) for d in doi[:4]], round(dung * 1000)))
            if e["sk"] == "ep":
                dc, dr = VEC_HUONG[e["ma"]]; vt = _vet(T, e["t"], sau["t"]); m1 = vt[-1][1]
                q = (int(vt[0][1]["x"] // 40) + dc, int(vt[0][1]["y"] // 40) + dr); i, j = np.searchsorted(T.t, [e["t"], sau["t"]])
                t = next((s["t"] - e["t"] for s in T.kh[i:j] if 0 <= q[0] < 15 and 0 <= q[1] < 13 and s["luoi"][q[1] * 15 + q[0]] != e["vat"] and e["vat"] == "2"), None)
                khoang = ((m1["x"] - 20) % 40 if dc else (m1["y"] - 20) % 40); khoang = khoang - 40 if khoang > 20 else khoang
                ep[(e["vat"], e["sau"] == "0" and e["vat"] == "2")].append((round(khoang * (dc + dr), 1), t and round(t, 2)))
    print("rẽ (làn mình trống, làn bên trống, lệch trước px, lệch sau 0,4 s, tiến được px, ms tới khi tiến > 3 px, chéo?, phím):"); [print("  ", r) for r in sorted(re_, key=lambda r: (r[0], r[1], r[2]))]
    print("hai phím (chồng s, cũ, mới, [(giờ, hướng)], đứng yên lâu nhất ms):"); [print("  ", r) for r in sorted(hai, key=str)]
    print("ép (vật, có chỗ đẩy) -> (quá tâm ô về phía vật px, giây tới khi thùng dịch):"); [print("  ", k, v[:40]) for k, v in ep.items()]


def p_day(ds):
    """thùng bị đẩy: 1 ô 2 -> 0 và ô kề 0 -> 2 cùng lúc; tính từ lúc người kề thùng bắt đầu giữ phím hướng đó và đã chạm (đứng yên)"""
    print("== ĐẨY THÙNG")
    for T in ds:
        cu = None; D = _doan(T)
        for s in T.kh:
            if cu is not None and s["luoi"] != cu["luoi"]:
                doi = [(i, x, y) for i, (x, y) in enumerate(zip(cu["luoi"], s["luoi"])) if x != y]; mat = [i for i, x, y in doi if (x, y) == ("2", "0")]; them = [i for i, x, y in doi if (x, y) == ("0", "2")]
                if len(them) != 1 or len(mat) > 6: cu = s; continue      # > 1 ô thêm thùng = mẫu lưới rác (đọc lúc game dựng lại)
                for t in them:
                    for m in mat:
                        dc, dr = t % 15 - m % 15, t // 15 - m // 15
                        if abs(dc) + abs(dr) != 1: continue
                        sau = (m % 15 - dc, m // 15 - dr); ng = [n for n in cu["nguoi"] if (int(n["x2"] // 40), int(n["y2"] // 40)) == sau or (int(n["x"] // 40), int(n["y"] // 40)) == sau]
                        ten = ng[0]["ten"] if ng else None; dai = None; ep = None
                        if ng and ng[0]["minh"]:
                            g = next((d for d in D if d[0] <= s["t"] <= d[1] + 0.2 and d[2] and VEC_HUONG[d[2][-1]] == (dc, dr)), None)
                            if g:
                                dai = round(s["t"] - g[0], 3); vt = _vet(T, g[0], s["t"]); cuoi = next((n["x"], n["y"]) for t0, n in reversed(vt) if t0 < s["t"] - 0.03); ep = round(s["t"] - next(t0 for t0, n in vt if (n["x"], n["y"]) == cuoi), 3)
                        print(f"  {T.ten[9:15]} {s['t'] - T.t[0]:6.1f}s thùng {(m % 15, m // 15)} -> {(t % 15, t // 15)} người {ten}, giữ phím {dai} s, ép (đứng sát) {ep} s")
            cu = s


def p_dat(ds):
    print("== ĐẶT BÓNG")
    tre = []; pha = []; doi_tam = []
    for T in ds:
        for e in T.ev:
            if e.get("phim") != [SPACE, 1]: continue
            b = next((b for b in T.bong.values() if 0 <= b["t0"] - e["t"] < 0.5 and b["pw"] > 0), None)
            if not b: continue
            m = T.minh(T.luc(e["t"])); n = T.minh(T.luc(b["t0"])); tre.append(b["t0"] - e["t"])
            o = lambda m, d="": (int(m["x" + d] // 40), int(m["y" + d] // 40))
            pha.append((b["o"] == o(m), b["o"] == o(m, "2"), b["o"] == o(n), b["o"] == o(n, "2"), round(m["x"] - b["o"][0] * 40 - 20, 1), round(m["y"] - b["o"][1] * 40 - 20, 1)))
        cu = {}
        for s in T.kh:
            for b in s["bong"]:
                if b[0] in cu and cu[b[0]][0] != b[5]: doi_tam.append((T.ten[:15], round(s["t"] - T.t[0], 1), cu[b[0]][0], b[5], T.minh(s)["suc"]))
                cu[b[0]] = (b[5],)
    print("Space -> bóng hiện (ms):", tk(tre, 1000, 0)); n = len(pha)
    for i, t in enumerate(("ô theo x,y lúc bấm", "ô theo x2,y2 lúc bấm", "ô theo x,y lúc bóng hiện", "ô theo x2,y2 lúc bóng hiện")): print(f"  bóng rơi đúng {t}: {sum(p[i] for p in pha)}/{n}")
    print("  lệch tâm ô bóng lúc bấm, trường hợp khác ô:", [p[4:] for p in pha if not p[0]][:20]); print("pw đổi trên bóng ĐÃ đặt:", doi_tam[:20])


def p_nguong(ds, ten_loai=True):
    """NGƯỠNG TRÚNG: mình (không khiên / bất tử / thú) đứng gần như yên >= 70 ms cạnh / trong ô tia còn > 0,1 s -> (dx, dy) tới tâm ô tia gần nhất; trúng hay không"""
    print("== NGƯỠNG TRÚNG (dx, dy = tâm mình - tâm ô tia, px; dy < 0 = mình ở TRÊN)"); trung, thoat = [], []
    for T in ds:
        ms = [T.minh(s) for s in T.kh]; mien = [bool(m["nhot"] or m["khien"] or m["bat_tu"] or m["thu"] or not m["song"]) for m in ms]
        for i in range(8, len(ms)):
            s, m = T.kh[i], ms[i]
            if not mien[i] and not mien[i - 1]:
                j = int(np.searchsorted(T.t, s["t"] - 0.07)); k = int(np.searchsorted(T.t, s["t"] + 0.15))
                if any(mien[j:k + 1]) or abs(ms[j]["x"] - m["x"]) + abs(ms[j]["y"] - m["y"]) + abs(m["x2"] - m["x"]) + abs(m["y2"] - m["y"]) > 3: continue
                truoc = {(t[0], t[1]) for t in T.kh[j]["tia"]}
                for c, r, con, l, h in s["tia"]:
                    d = (round(m["x"] - c * 40 - 20), round(m["y"] - r * 40 - 20))
                    if con > 0.1 and (c, r) in truoc and max(abs(d[0]), abs(d[1])) < 40: thoat.append(d)
            elif mien[i] and not mien[i - 1] and (m["nhot"] or m["khien"]):
                p = ms[i - 1]; gan = [(round(p["x"] - c * 40 - 20, 1), round(p["y"] - r * 40 - 20, 1), round(con, 2)) for c, r, con, l, h in {(t[0], t[1]): t for u in T.kh[max(0, i - 6):i + 1] for t in u["tia"]}.values()]
                gan = sorted(gan, key=lambda g: max(abs(g[0]), abs(g[1] + 8)))[:2]; trung.append((T.ten[9:15], round(s["t"] - T.t[0], 1), gan, "chạy" if abs(p["x"] - ms[i - 8]["x"]) + abs(p["y"] - ms[i - 8]["y"]) > 2 else "đứng"))
    print("  TRÚNG:"); [print("   ", t) for t in trung]
    u = collections.Counter(thoat)
    ng = sorted({d for d in u if abs(d[1]) <= 12}, key=lambda d: abs(d[0])); tr = sorted((d for d in u if abs(d[0]) <= 12 and d[1] < 0), key=lambda d: -d[1]); du = sorted((d for d in u if abs(d[0]) <= 12 and d[1] >= 0), key=lambda d: d[1])
    print("  KHÔNG trúng, ngang (|dy| <= 12), gần nhất:", ng[:12]); print("  KHÔNG trúng, mình ở TRÊN, gần nhất:", tr[:12]); print("  KHÔNG trúng, mình ở DƯỚI, gần nhất:", du[:12])


def p_soi(ds):
    print("== KÍNH SOI / ĐỒ TRONG THÙNG")
    for T in ds:
        s0 = T.kh[0]; print(T.ten, "đầu trận soi", s0["soi"], "còn hạn", s0["soi_con"])
        doi = None
        for s in T.kh:
            if s["soi"] != s0["soi"]: doi = s; break
        if not doi: print("  không đổi cả trận"); continue
        m = T.minh(doi); o = (int(m["x"] // 40), int(m["y"] // 40)); soi = {(c, r): ma for c, r, ma in doi["soi"]}
        print(f"  đổi ở {doi['t'] - T.t[0]:.2f}s, đứng {o}, {len(soi)} món, dcột {sorted({c - o[0] for c, r in soi})} dhàng {sorted({r - o[1] for c, r in soi})}:", soi)
        thay = {}; cu = None; vo = {}
        for s in T.kh:
            if s["t"] < doi["t"]: continue
            for d in s["do"]: thay.setdefault((d[0], d[1]), d[2])
            for (c, r) in soi:
                if s["luoi"][r * 15 + c] != "2" and (c, r) not in vo: vo[(c, r)] = s["t"]
        kh = [q for q in vo if thay.get(q) == soi[q]]; print(f"  thùng đã vỡ {len(vo)}: ra đúng mã {len(kh)}, khác / không thấy {[(q, soi[q], thay.get(q)) for q in vo if q not in kh]}")
        vung = [(c, r) for c in range(o[0] - 2, o[0] + 3) for r in range(o[1] - 2, o[1] + 3) if 0 <= c < 15 and 0 <= r < 13 and doi["luoi"][r * 15 + c] == "2" and (c, r) not in soi]
        print("  thùng trong 5x5 không có trong vector mà vẫn ra đồ:", [(q, thay[q]) for q in vung if q in thay])


MUC = {"di": p_di, "re": p_re, "day": p_day, "dat": p_dat, "bong": p_bong, "tam": p_tam, "trung": p_trung, "nguong": p_nguong, "soi": p_soi}


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("file", nargs="+"); a.add_argument("--muc", default=",".join(MUC))
    a = a.parse_args(); ds = [Tran(f) for f in a.file]
    for m in a.muc.split(","): MUC[m](ds)


if __name__ == "__main__": main()
