"""ĐO: thước nào báo trước được chuyện MÌNH sắp dính?  python do_loi.py BAN_GHI ...     (chỉ đọc bản ghi)
Mỗi 0,2 s của trận thật: tính 3 thước; nhãn = mình bị nhốt / mất Khiên tự động trong `TOI` giây tới. In tỉ lệ dính theo từng mức và AUC."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from do_mon import nap, PHE
from nen_mon import BEN, MAI
from tinh_the import DocTinhThe
from loi_thoat import bit, lich
TOI = 1.5


def o_thoat(tt, l):
    """thước cũ (nao_pro._o_thoat): số ô sạch tới được trong 4 bước, không qua ô sát địch"""
    sat = {d.o for d in tt.dich} | {j for d in tt.dich for _, j in BEN[d.o]}; i = tt.o; thay = {i}; lop = [i]; n = i not in l
    for _ in range(4):
        moi = []
        for a in lop:
            for _, j in BEN[a]:
                if j in thay or j in sat or tt.luoi[j] != "0" or j in tt.bong: continue
                thay.add(j); moi.append(j); n += j not in l
        lop = moi
    return min(n, 12)


def mot(f):
    L, _ = nap(f); dt = DocTinhThe(PHE | {next((n["ten"] for n in L[0]["ng"] if n["minh"]), "")}, loai="may_cuc_kho" if "_pro" in f else "boss"); X = []; dinh = []; cu = None; t_cu = -9; gio = []
    for s in L:
        m = next((n for n in s["ng"] if n["minh"]), None)
        if m is None: continue
        a = s["tui"].get("autoshield")
        if cu and (m["nhot"] and not cu[0] or a is not None and cu[1] is not None and a < cu[1]): dinh.append(s["t"])
        cu = (m["nhot"], a)
        tt = dt.nhip(s["t"], s["luoi"], s["ng"], s["bong"], s["tia"], s["bay"], s["tui"], s["pw"], s["xa"], s["keo"], gio=s["gio"])
        if tt is None or s["t"] - t_cu < 0.2 or m["nhot"] or m["guc"] or m["khien"] or m["bat_tu"] or s["gio"] < 1 or s["xong"]: continue
        t_cu = s["t"]; t0 = time.perf_counter(); g, x, _ = bit(tt); gio.append(time.perf_counter() - t0); X.append((s["t"], o_thoat(tt, lich(tt)), g, x))
    ca = []
    for d in dinh:                                                     # từng lần dính: báo động sớm nhất trong 3 s trước đó mà lúc ấy VẪN CÒN lối (trễ > 0,15 s)
        z = [(round(d - t, 1), g, x) for t, n, g, x in X if 0 < d - t <= 3.0]; ca.append((os.path.basename(f)[9:23], len(z), next((a for a, g, x in z if g > 0.15 and x < 0.15), None), next((a for a, g, x in z if g <= 0.15), None)))
    return [(n, g, x, any(0 < d - t <= TOI for d in dinh)) for t, n, g, x in X], ca, gio


def auc(ds):
    """ds = [(điểm nguy, dính?)]"""
    ds = sorted(ds, key=lambda z: z[0]); n1 = sum(d for _, d in ds); n0 = len(ds) - n1; h = 0.0; i = 0
    while i < len(ds):
        j = i
        while j < len(ds) and ds[j][0] == ds[i][0]: j += 1
        h += sum(d for _, d in ds[i:j]) * (i + j + 1) / 2; i = j
    return (h - n1 * (n1 + 1) / 2) / (n1 * n0) if n1 and n0 else float("nan")


if __name__ == "__main__":
    for ten, loc in (("PRO (HLM36)", "_pro"), ("SĂN BOSS", "san_boss")):
        X = []; D = []; G = []; nf = 0
        for f in sys.argv[1:]:
            if loc not in f: continue
            try: a, b, c = mot(f)
            except Exception as e: print("bỏ", os.path.basename(f), type(e).__name__, e); continue
            X += a; D += b; G += c; nf += 1
        if not X: continue
        G.sort(); print(f"== {ten}: {nf} trận, {len(D)} lần dính, {len(X)} mẫu, {sum(x[3] for x in X)} mẫu trước lúc dính ≤ {TOI} s; bit() trung vị {G[len(G) // 2] * 1000:.2f} ms, p99 {G[int(len(G) * .99)] * 1000:.2f}")
        print("   AUC: ô thoát (cũ) %.3f | trễ %.3f | trễ khi bị chặn %.3f" % (auc([(-x[0], x[3]) for x in X]), auc([(-x[1], x[3]) for x in X]), auc([(-x[2], x[3]) for x in X])))
        c = [d for d in D if d[1]]; bd = [x for x in X if x[1] > 0.15 and x[2] < 0.15]
        print(f"   {len(c)} lần dính có mẫu 3 s trước đó: báo 'có thể bị bịt' lúc còn lối {sum(d[2] is not None for d in c)} lần (sớm {sorted(d[2] for d in c if d[2] is not None)}), chỉ thấy lúc đã hết lối {sum(d[2] is None and d[3] is not None for d in c)}, không báo gì {sum(d[2] is None and d[3] is None for d in c)} | giá: báo {len(bd)}/{len(X)} mẫu = {100 * len(bd) / len(X):.1f} % thời gian")
        for ten2, k, muc in (("ô thoát", 0, (0, 1, 3, 6, 11, 12)), ("trễ", 1, (-.5, .15, .4, .8, 1.5, 3, MAI)), ("trễ khi bị chặn", 2, (-.5, .15, .4, .8, 1.5, 3, MAI))):
            r = []; a = -MAI
            for b in muc: z = [x[3] for x in X if a < x[k] <= b]; r.append(f"≤{b if b < MAI else '∞'}: {sum(z)}/{len(z)} ({100 * sum(z) / max(1, len(z)):.1f} %)"); a = b
            print("   ", ten2, " | ".join(r))
