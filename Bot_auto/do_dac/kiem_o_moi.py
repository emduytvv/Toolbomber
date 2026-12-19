"""Sau lô trận: 1 lệnh chấm từng ô nhớ mới (KHOA_MOI của ghi.py) có đúng nghĩa ghi ở bo_nho/TOAN_BO.md không.

    python kiem_o_moi.py                          # mọi bản ghi trong ban_ghi/ có khoá mới
    python kiem_o_moi.py FILE.jsonl.gz ... [--chi-tiet]
Mỗi ô: ĐÚNG / SAI / CHƯA GẶP (chưa có tình huống) / XEM (số liệu không đủ rõ để máy tự kết luận), kèm số mẫu. Không đọc game, không bấm gì.
Đối chiếu với: phím đã gửi ("phim"), khoá cũ (nguoi, bong, do, goi). Bản ghi phải bắt đầu TRƯỚC trận để chấm được đếm ngược.
"""
import collections, glob, os, sys
import numpy as np
from ghi import doc_ban_ghi, KHOA_MOI
from phim import MUI_TEN, VEC_HUONG, TEN, SPACE

KQ = collections.defaultdict(list)      # ô -> [(kết luận, mô tả)]
def bao(o, kl, mo): KQ[o].append((kl, mo)); print(f"  [{kl}] {o}: {mo}")
def tk(v, h=1000, d="ms"): return f"trung vị {np.median(v) * h:.0f} (p10 {np.percentile(v, 10) * h:.0f}, p90 {np.percentile(v, 90) * h:.0f}, n {len(v)}) {d}" if len(v) else "n 0"
def ty(a, b): return f"{a}/{b}" + (f" ({100 * a / b:.0f}%)" if b else "")


class BanGhi:
    """kh = mọi trạng thái (cả ngoài trận), tr = chỉ số các mẫu trong trận, phim = [(t, mã, xuống)]"""
    def __init__(self, f):
        self.ten = os.path.basename(f)[9:15]; self.kh = []; self.phim = []
        for s, e in doc_ban_ghi(f):
            if e is None: self.kh.append(s)
            elif "phim" in e: self.phim.append((e["t"], e["phim"][0], e["phim"][1]))
        self.t = np.array([s["t"] for s in self.kh]); self.phim.sort()
        self.co = any(s.get(k) is not None for s in self.kh for k in KHOA_MOI)
        self.tr = [i for i, s in enumerate(self.kh) if s["man"] == 4 and s["nguoi"] and not s["xong"]]

    def luc(self, t): return self.kh[max(0, int(np.searchsorted(self.t, t, "right")) - 1)]
    @staticmethod
    def minh(s): return next((n for n in s["nguoi"] if n["minh"]), None)
    def trong(self): return (self.kh[i] for i in self.tr)
    def doi(self, k):
        """[(s trước, s sau)] mỗi lần khoá k đổi, trong trận"""
        ra = []; cu = None
        for s in self.trong():
            if cu is not None and s[k] != cu[k]: ra.append((cu, s))
            cu = s
        return ra


def huong_nhan(B, ct):
    giu = []; dung = collections.Counter(); dao = collections.Counter(); nuot = []; khong = collections.Counter(); hai = collections.Counter(); tre = []
    ev = [e for e in B.phim if e[1] in MUI_TEN]
    if not B.tr: return bao("huong_nhan", "CHƯA GẶP", "không có mẫu trong trận")
    dau, cuoi = B.t[B.tr[0]], B.t[B.tr[-1]]
    for (t, ma, x), sau in zip(ev, [e[0] for e in ev[1:]] + [cuoi]):
        if x: giu = [k for k in giu if k != ma] + [ma]
        else: giu = [k for k in giu if k != ma]
        if t < dau + 4 or sau - t < 0.06 or t >= cuoi: continue
        i, j = np.searchsorted(B.t, [t + 0.04, min(sau, t + 1.0)]); ks = [s for s in B.kh[i:j] if s["man"] == 4 and s["huong_nhan"] is not None and not (B.minh(s) or {}).get("nhot")]
        if not ks: continue
        v = collections.Counter(tuple(s["huong_nhan"]) for s in ks).most_common(1)[0][0]
        if not giu: khong[v] += 1; continue
        mong = VEC_HUONG[giu[-1]]
        if len(giu) > 1: hai["phím sau" if v == mong else "phím trước" if v in [VEC_HUONG[k] for k in giu] else str(v)] += 1; continue
        rev = B.minh(ks[0]).get("nguyen") == "rev"; (dao if rev else dung)[TEN[giu[-1]], v] += 1
        if v == (0, 0) and not rev: nuot.append((round(t - dau, 1), TEN[giu[-1]], round(min(sau, cuoi) - t, 2)))
        if x and v == mong:
            s = next((s for s in B.kh[np.searchsorted(B.t, t):j] if tuple(s["huong_nhan"]) == mong), None)
            if s: tre.append(s["t"] - t)
    n = sum(dung.values()); ok = sum(c for (k, v), c in dung.items() if v == VEC_HUONG[next(m for m in MUI_TEN if TEN[m] == k)]); n0 = sum(khong.values())
    kl = "CHƯA GẶP" if n < 10 else "ĐÚNG" if ok >= .95 * n and khong[0, 0] >= .9 * n0 else "SAI" if ok < .5 * n else "XEM"
    bao("huong_nhan", kl, f"giữ 1 phím: khớp {ty(ok, n)}; không giữ phím mà là (0, 0): {ty(khong[0, 0], n0)}; 2 phím: {dict(hai)}; lúc đảo phím (rev): {dict(dao)}; phím → ô đổi: {tk(tre)}")
    if nuot: print(f"      giữ phím mà ô = (0, 0) (game nuốt phím?), {len(nuot)} lần (giây, phím, giữ bao lâu): {nuot if ct else nuot[:8]}")
    if ct: print("      bảng:", dict(dung))


def gio_sv(B, ct):
    g = [(s["t"], s["gio_sv"], s["goi"]) for s in B.trong() if s["gio_sv"] is not None]; d = [g[0]] if g else []
    for x in g:
        if x[1] != d[-1][1]: d.append(x)
    if len(d) < 50: return bao("gio_sv", "CHƯA GẶP" if not g else "SAI", f"chỉ đổi {len(d)} lần trong trận")
    a = np.array(d); b = np.diff(a[:, 1]); doc = np.polyfit(a[:, 0] - a[0, 0], a[:, 1] - a[0, 1], 1); lech = (a[:, 1] - a[0, 1]) - np.polyval(doc, a[:, 0] - a[0, 0])
    dung = abs(doc[0] - 1) < .01 and (b > 0).mean() > .99
    bao("gio_sv", "ĐÚNG" if dung else "SAI", f"tăng {doc[0]:.4f} s mỗi giây máy, luôn tăng {ty(int((b > 0).sum()), len(b))}, bước giữa 2 gói {tk(b)}; lệch so với đường thẳng (độ giật lúc nhận) p10 {np.percentile(lech, 10) * 1000:.0f}, p90 {np.percentile(lech, 90) * 1000:.0f}, xa nhất {abs(lech).max() * 1000:.0f} ms")


def tre_mang(B, ct):
    v = [s["tre_mang"] for s in B.trong() if s["tre_mang"] is not None]
    if not v: return bao("tre_mang", "CHƯA GẶP", "không có số")
    do = []; cu = set()              # đối chiếu: Space -> bóng MÌNH hiện (1 vòng tới server + chờ nhịp gói)
    for s in B.trong():
        for x in s["bong"]:
            if x[0] in cu: continue
            cu.add(x[0]); k = [s["t"] - t for t, ma, xuong in B.phim if ma == SPACE and xuong and 0 < s["t"] - t < 0.4]
            if x[6] and k: do.append(k[-1])
    md, mv = (np.median(do) if do else None), np.median(v); kl = "SAI" if not 0.001 < mv < 1 else "XEM" if len(do) < 5 else "ĐÚNG" if mv - 0.015 <= md <= mv + 0.07 else "XEM"
    bao("tre_mang", kl, f"{tk(v)}; tự đo Space → bóng mình hiện: {tk(do)} (phải hơn độ trễ 0–1 nhịp gói ~33 ms)")


def so_nhot(B, ct):
    dem = collections.Counter(); cu = {}; tre = []; ten = {}; t_bat = collections.defaultdict(list); tang = collections.defaultdict(list); tr = None; dau = {}; khien = collections.Counter()
    for s in B.trong():
        for n in s["nguoi"]:
            i = n["id"]; ten[i] = n["ten"]; c = cu.get(i)
            if n["nhot"] and c is not None and not c["nhot"]: dem[i] += 1; t_bat[i].append(s["t"])
            if n["khien"] and c is not None and not c["khien"]: khien[i] += 1
            v = (s["so_nhot"] or {}).get(i, 0)
            if i not in dau: dau[i] = v
            if tr is not None and v > (tr.get(i, 0)): tang[i].append((s["t"], v - tr.get(i, 0)))
            cu[i] = n
        tr = s["so_nhot"] or {}
    cuoi = {i: sum(x for _, x in tang[i]) for i in ten}; lech = [(ten[i], dem[i], cuoi[i]) for i in ten if dem[i] != cuoi[i]]
    for i in ten: tre += [min((a - b for b, _ in tang[i]), key=abs) for a in t_bat[i] if tang[i]]
    n = sum(dem.values())
    bao("so_nhot", "CHƯA GẶP" if not n else "ĐÚNG" if not lech else "SAI" if sum(cuoi.values()) < .5 * n else "XEM", f"cờ nhốt bật {n} lần, ô tăng {sum(cuoi.values())}; người lệch (tên, cờ, ô): {lech or 'không'}; đầu trận {list(dau.values())}; lệch giờ {tk([abs(x) for x in tre])}; lần bật khiên (không tính vào ô): {sum(khien.values())}")


def bong_cho(B, ct):
    """mỗi mục mới phải đi sau phím Space, và có bóng thật ở đúng ô ngay sau đó"""
    sp = [t for t, ma, x in B.phim if ma == SPACE and x]; thay = {}; that = []; cu = set(); kieu = None
    for s in B.trong():
        for c, r, han, stt in s["bong_cho"] or []:
            thay.setdefault((c, r, stt), [s["t"], s["t"], han - s["goi"]])[1] = s["t"]
        for b in s["bong"]:
            if b[0] not in cu: cu.add(b[0]); that.append((s["t"], b[1], b[2], bool(b[6])))
    minh = [b for b in that if b[3]]
    if not sp and not minh: return bao("bong_cho", "CHƯA GẶP", "không đặt quả nào")
    co = 0; hien, som, con, sai = [], [], [], []
    for (c, r, stt), (a, z, han) in thay.items():
        k = [a - t for t in sp if -0.005 < a - t < 0.3]; hien += k[-1:]; b = next((b for b in that if b[1:3] == (c, r) and -0.02 < b[0] - a < 1), None); con.append(han / 1000)
        if b: co += 1; som.append(b[0] - a)
        else: sai.append((round(a - B.t[B.tr[0]], 1), (c, r), stt))
    phu = sum(any((c, r) == b[1:3] and -0.02 < b[0] - v[0] < 1 for (c, r, _), v in thay.items()) for b in minh)
    kl = "SAI" if minh and len(minh) >= 5 and phu < .3 * len(minh) else "ĐÚNG" if len(minh) >= 5 and phu >= .8 * len(minh) else "XEM"
    bao("bong_cho", kl, f"{len(sp)} lần Space, {len(minh)} bóng mình; bóng mình có mục chờ trước: {ty(phu, len(minh))}; mục chờ có bóng thật: {ty(co, len(thay))}; Space → mục chờ {tk(hien)}; biết sớm hơn bóng thật {tk(som)}; hạn còn {tk(con)}")
    if sai: print("      mục chờ KHÔNG thành bóng (giây, ô, số lệnh) = server từ chối?:", sai if ct else sai[:8])


def mon_nhat(B, ct):
    """mỗi món biến mất khỏi sàn khi có người ở ô đó (không bị tia) phải có 1 mục (mã, c, r) và ngược lại"""
    muc = []; da = set(); mat = []; cu = None
    for s in B.trong():
        for x in s["mon_nhat"] or []:
            if tuple(x) not in da: da.add(tuple(x)); muc.append((s["t"], *x, s["goi"]))
        if cu is not None:
            nay = {tuple(d[:3]) for d in s["do"]}; tia = {(t[0], t[1]) for t in s["tia"]}
            for d in cu["do"]:
                if tuple(d[:3]) in nay: continue
                o = (d[0], d[1]); ng = [n["ten"] for n in s["nguoi"] if n["song"] and abs(n["x2"] - o[0] * 40 - 20) < 24 and abs(n["y2"] - o[1] * 40 - 20) < 24]; mat.append((s["t"], d[2], d[0], d[1], ng, o in tia))
        cu = s
    khop = lambda m, b: m[1:4] == b[1:4] and abs(m[0] - b[0]) < 0.3
    nhat = [m for m in mat if m[4] and not m[5]]; chay = [m for m in mat if m[5] and not m[4]]; co = [m for m in nhat if any(khop(m, b) for b in muc)]; chay_co = [m for m in chay if any(khop(m, b) for b in muc)]
    mot = [m for m in co if len(m[4]) == 1]; la = [b for b in muc if not any(khop(m, b) for m in mat)]; lech = [min((b[0] - m[0] for b in muc if khop(m, b)), key=abs) for m in co]
    nuoc = [m for m in nhat if m[1] in (2, 4)]; kl = "CHƯA GẶP" if len(nhat) < 3 else "ĐÚNG" if len(co) >= .9 * len(nhat) and len(chay_co) <= .2 * max(1, len(chay)) else "SAI" if len(co) < .3 * len(nhat) else "XEM"
    bao("mon_nhat", kl, f"món mất có người ở ô: có mục {ty(len(co), len(nhat))} (Nước / Ultra {ty(sum(m in co for m in nuoc), len(nuoc))}), ra đúng 1 người {ty(len(mot), len(co))}; món bị tia cháy mà vẫn có mục {ty(len(chay_co), len(chay))}; mục không khớp món nào {len(la)}; mục hiện so với lúc món mất {tk(lech)}")
    print(f"      giờ ghi trong mục so với giờ gói: {tk([(b[5] - b[4]) / 1000 for b in muc])}")
    if ct: print("      thiếu mục:", [m for m in nhat if m not in co][:15], "\n      mục lạ:", la[:15])


def het_dem(B, ct):
    if not B.tr: return bao("het_dem", "CHƯA GẶP", "không có trận")
    dau = B.kh[B.tr[0]]; v = collections.Counter(tuple(s["het_dem"]) for s in B.trong() if s["gio"] < 8 and s["het_dem"]); gia = sorted({h for h, _ in v if h})
    if not gia: return bao("het_dem", "XEM", f"8 s đầu trận luôn 0: {dict(v)}")
    ks = [s for s in B.trong() if s["goi"]]; i = next((s for s in ks if s["goi"] >= gia[-1]), None)
    p = {n["id"]: (n["x2"], n["y2"]) for n in dau["nguoi"]}; di = next((s["t"] for s in B.trong() if any(p.get(n["id"], (n["x2"], n["y2"])) != (n["x2"], n["y2"]) for n in s["nguoi"])), None); dong_ho = next((s["t"] for s in B.trong() if s["gio"] > 0.01 and s["gio"] < 5), None)
    if i is None or di is None: return bao("het_dem", "XEM", f"giá trị {gia}, không ghép được giờ")
    t = i["t"]; ld = di - t; bao("het_dem", "ĐÚNG" if t - dau["t"] > 0.3 and (abs((dong_ho or 0) - t) < 0.2 or -0.15 < ld < 0.6) else "XEM", f"giá trị {gia}; giờ game chạm mốc lúc giây {t - dau['t']:.2f} sau khi vào màn trận; người đầu tiên di chuyển {ld * 1000:+.0f} ms so với mốc; đồng hồ trận bắt đầu chạy {'?' if dong_ho is None else f'{(dong_ho - t) * 1000:+.0f} ms'}; số đang đếm: {sorted({d for _, d in v})}")


def sua_vt(B, ct):
    """mỗi lần ô tăng: vị trí mình (x, y) có nhảy hơn 1 bước đi bình thường không"""
    ks = list(B.trong()); tang = [(a, b) for a, b in B.doi("sua_vt") if a["sua_vt"] and b["sua_vt"] and b["sua_vt"][1] > a["sua_vt"][1]]; tang0 = sum(1 for a, b in B.doi("sua_vt") if a["sua_vt"] and b["sua_vt"] and b["sua_vt"][0] != a["sua_vt"][0]); nhay = []
    for a, b in zip(ks, ks[1:]):
        m, n = B.minh(a), B.minh(b)
        if m and n:
            d = max(abs(n["x"] - m["x"]), abs(n["y"] - m["y"])); bt = 33.3 * max(m["toc"], 10) * max(b["t"] - a["t"], 0.0085) + 3
            if d > bt: nhay.append((b["t"], d))
    kem = [min((abs(t - b["t"]) for t, _ in nhay), default=9) < 0.06 for a, b in tang]; lech = [max(abs(B.minh(b)["x"] - B.minh(b)["x2"]), abs(B.minh(b)["y"] - B.minh(b)["y2"])) for a, b in tang if B.minh(b)]
    kl = "CHƯA GẶP" if not tang else "ĐÚNG" if sum(kem) >= .7 * len(kem) else "XEM"; nhot = sum(1 for a, b in tang if B.minh(b)["nhot"] or B.minh(a)["nhot"])
    bao("sua_vt", kl, f"ô [1] tăng {len(tang)} lần (lúc đang bị nhốt {nhot}), ô [0] đổi {tang0} lần; kèm vị trí mình nhảy ≤ 60 ms: {ty(sum(kem), len(kem))}; lệch mình vẽ – server lúc đó {tk(lech, 1, 'px')}; vị trí nhảy tổng cộng {len(nhay)} lần; đầu / cuối trận {ks[0]['sua_vt'] if ks else None} → {ks[-1]['sua_vt'] if ks else None}")


def hieu_ung(B, ct):
    da = {}; ten = {}; dem = collections.defaultdict(collections.Counter); bat = collections.defaultdict(list); cu = {}
    for s in B.trong():
        for n in s["nguoi"]:
            ten[n["id"]] = n["ten"]; c = cu.get(n["id"])
            if c is not None:
                for k in ("khien", "toi_da", "bat_tu", "nhot", "guc"):
                    if bool(n[k]) != bool(c[k]): bat[f"{k} {'bật' if n[k] else 'tắt'}"].append((s["t"], n["id"]))
            cu[n["id"]] = n
        for i, h, g, v in s["hieu_ung"] or []:
            if (i, h, g) not in da: da[i, h, g] = s["t"]; dem[h][ten.get(i, i)] += 1
    if not da: return bao("hieu_ung", "CHƯA GẶP", "không có mục nào")
    biet = sum(i in ten for i, _, _ in da); bao("hieu_ung", "ĐÚNG" if biet >= .95 * len(da) else "XEM", f"{len(da)} mục, id là người trong trận {ty(biet, len(da))}; hình → ai: { {h: dict(c) for h, c in dem.items()} }")
    for h in dem:
        ts = [(t, i) for (i, hh, _), t in da.items() if hh == h]; gan = {k: sum(any(i == j and abs(t - u) < 0.4 for u, j in v) for t, i in ts) for k, v in bat.items()}
        print(f"      {h} ({len(ts)}): cùng người trong ±0,4 s có", {k: v for k, v in sorted(gan.items(), key=lambda x: -x[1]) if v} or "không gì")


def main(a):
    ct = "--chi-tiet" in a; fs = [f for f in a if not f.startswith("--")] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ban_ghi", "*.jsonl.gz"))); bo = []
    for f in fs:
        B = BanGhi(f)
        if not B.co: bo.append(B.ten); continue
        print(f"== {os.path.basename(f)}: {len(B.tr)} mẫu trong trận, {len(B.phim)} phím")
        for h in (huong_nhan, gio_sv, tre_mang, so_nhot, bong_cho, mon_nhat, het_dem, sua_vt, hieu_ung):
            try: h(B, ct)
            except Exception as e: bao(h.__name__, "XEM", f"script lỗi: {type(e).__name__} {e}")
    if bo: print("bỏ qua (bản ghi cũ, không có ô mới):", ", ".join(bo))
    print("\n== TỔNG KẾT (mỗi trận 1 kết luận)")
    for o in KHOA_MOI: print(f"  {o:11}", " | ".join(k for k, _ in KQ[o]) or "không có bản ghi")


if __name__ == "__main__": main(sys.argv[1:])
