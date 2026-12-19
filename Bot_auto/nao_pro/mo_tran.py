"""MỔ TRẬN của não chuyên nghiệp từ BẢN GHI (không dựa lời bot khai): ai dính, do bóng AI, báo trước bao lâu, máy nào chết; + bảng đòn não đã ra.

    python nao_pro/mo_tran.py FILE.jsonl.gz [...] [--json RA.json] [--chi-tiet]
DÍNH của máy = khiên tự bật HOẶC bị nhốt (BOTS.md: mỗi lần dính máy mất 1 món, hết món là chết). Nguồn của 1 lần dính = các bóng vừa nổ có tia ở chỗ nó đứng:
  minh = chỉ bóng của mình · chung = cả mình lẫn máy · moi = bóng máy nhưng nổ SỚM vì lây từ bóng mình · may = máy tự dính nhau · khong_ro
Báo trước = từ lúc quả MỚI NHẤT nối chuỗi từ gốc tới quả đó hiện ra, tới lúc nổ (không bị kích thì ~2,97 s).
"""
import argparse, bisect, gc, gzip, json, os, sys
from collections import Counter, defaultdict
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(1, os.path.join(D, "..", "nao"))
from kieu import SoDo, COT, HANG
from doc import NguonPhatLai
from ban import Ban
from tam import Tam
from duong import cs, o_, o_cua, o_phu, tam_px
from nguy import dien_tich_chong

def mot_kieu(m):
    """skin bóng của xHyo có 2 kiểu xen kẽ (từ 19/12 15:54) mà nao/ban.py chỉ nhận 1: quy mọi bóng có kiểu về kiểu của mình. Chỉ đúng khi đấu máy (máy luôn có kiểu rỗng)"""
    toi = next((n.id for n in m.nguoi if n.minh), None); km = m.kieu_bong.get(toi)
    if not km or any(v for i, v in m.kieu_bong.items() if i != toi) or all(b.kieu in ("", km) for b in m.bong): return m
    return m._replace(bong=tuple(b._replace(kieu=km) if b.kieu else b for b in m.bong))


CUA = ((0, 0.25), (0.25, 0.5), (0.5, 0.8), (0.8, 1.2), (1.2, 2.0), (2.0, 2.8), (2.8, 9))
NGUON = ("minh", "chung", "moi", "may", "khong_ro")


def mat_auto(file):
    """giây Khiên tự động giảm trong túi = lần dính thật (khiên tay bấm cùng lúc không che được số này)"""
    cu = None; gio = 0.0; ra = []
    with gzip.open(file, "rt") as f:
        try:
            for l in f:
                if '"sk"' in l[:60] or '"gio":' not in l[:60] and '"tui":' not in l: continue
                d = json.loads(l); gio = d.get("gio", gio); a = (d.get("tui") or {}).get("autoshield")
                if a is None: continue
                if cu is not None and a == cu - 1 and 0 < gio < 178: ra.append(round(gio, 1))
                cu = a
        except (EOFError, OSError, ValueError): pass
    return ra


class MoTran:
    def __init__(self, file):
        self.toc_minh = []; self.file = file; so = SoDo(); ng = NguonPhatLai(file, 0); self.ban = b = Ban(so); self.tam = tam = Tam(so); self.dinh = []; self.chet = []; self.thoat = []; self.no = []; self.xet = []; self.don = []; self.sk = []; self.vet = []; self.t_vet = -9.0
        cu = {}; cho_gan = []; self.gio = 0.0; self.t0 = None; self.het = "mat_mau"; self.ten = {}; gc.disable(); t_nhot = {}
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            m = mot_kieu(m); sks = b.cap_nhat(m); tam.cap_nhat(b, sks)
            if any(k.loai == "tran_moi" for k in sks): cu.clear(); t_nhot.clear(); [x.clear() for x in (self.dinh, self.chet, self.thoat, self.no, self.xet, cho_gan, self.vet)]
            if not b.trong_tran or not b.minh: continue
            if b.xong:
                if self.het != "minh_guc": self.het = "xong"
                for n in b.nguoi:                                           # mạng cuối gục đúng mẫu báo xong (113057 giây 168,28 từng bị bỏ sót)
                    c = cu.get(n.id)
                    if c and not c[2] and (n.guc or not n.song): self.chet.append((round(m.gio, 1), n.id)); cu[n.id] = (c[0], c[1], True)
                continue
            self.gio = m.gio; t = m.t; me = next((n for n in ng.s["nguoi"] if n["minh"]), None)
            if me and not me.get("nguyen") and (not self.toc_minh or self.toc_minh[-1][1] != me["toc"]): self.toc_minh.append((m.gio, me["toc"] or 0))
            if t - self.t_vet > 0.03: self.t_vet = t; self.vet.append((t, {n.id: (*n.vt, bool(n.nhot or n.khien or n.bat_tu or n.guc or not n.song)) for n in b.nguoi}))
            moi = [k.du["id"] for k in sks if k.loai == "bong_mat"]
            if moi: self._no(moi, t)
            for n in b.nguoi:
                a = (bool(n.nhot), bool(n.khien), bool(n.guc) or not n.song); c = cu.get(n.id); self.ten[n.id] = n.ten; x, y = n.vt
                if c:
                    if a[0] and not c[0]: cho_gan.append((n, t, m.gio, "nhot", x, y)); t_nhot[n.id] = t
                    elif a[1] and not c[1]: cho_gan.append((n, t, m.gio, "khien", x, y))
                    if c[0] and not a[0] and not a[2]: self.thoat.append((m.gio, n.id, round(t - t_nhot.get(n.id, t), 2)))
                    if a[2] and not c[2]: self.chet.append((round(m.gio, 1), n.id)); self.het = "minh_guc" if n.minh else self.het
                cu[n.id] = a
        ng.dong(); gc.enable()
        self._sk(); tay = [d["t"] for _, d in self.sk if d["sk"] == "pro_bam" and d["mon"] in ("shield", "shieldplus", "tshield")]
        cho_gan = [x for x in cho_gan if not (x[0].minh and x[3] == "khien" and any(-0.02 <= x[1] - z <= 0.5 for z in tay))]      # khiên do mình bấm: không phải dính
        for x in cho_gan: self._them(*x)                                     # gán nguồn SAU khi có mọi lần nổ: khiên máy bật sớm hơn lúc thấy bóng nổ tới ~0,15 s
        self._cham()

    def phu(self, b):
        z = self.tam.tam_cua(b.id); t = (z.tam_uoc or z.tam_ne) if z else 2; return o_phu(b.luoi_no or self.ban.luoi, cs(b.o), min(t, 14))[0]

    def la_minh(self, id): z = self.tam.tam_cua(id); return bool(z and z.minh)

    def _no(self, ids, t):
        """1 đợt nổ cùng nhịp: tìm gốc (tự đủ giờ) + báo trước thật của từng quả"""
        ds = [self.ban.bong[i] for i in ids]; ds += [self.ban.bong[i] for g in self.no[-3:] if t - g["t"] < 0.03 for i in g["id"]]
        phu = {b.id: self.phu(b) for b in ds}; goc = [b for b in ds if t - b.t_dau > 2.85] or [min(ds, key=lambda b: b.t_dau)]; moi = {b.id: (b.t_dau if t - b.t_dau <= 2.85 else t - 2.975) for b in goc}; chu = {b.id: {self.la_minh(b.id)} for b in goc}; hang = list(goc)
        while hang:
            a = hang.pop(0)
            for b in ds:
                if b.id != a.id and cs(b.o) in phu[a.id]:
                    z = max(moi[a.id], b.t_dau)
                    if b.id not in moi or z < moi[b.id] - 1e-6: moi[b.id] = z; chu[b.id] = chu[a.id] | {self.la_minh(b.id)}; hang.append(b)
        nguoi = [(n.id, *n.vt, bool(n.nhot or n.khien or n.bat_tu or n.guc or not n.song)) for n in self.ban.nguoi]
        self.no.append({"t": t, "gio": self.gio, "id": list(ids), "phu": phu, "truoc": {i: t - moi.get(i, self.ban.bong[i].t_dau) for i in phu}, "lay": {i: len(chu.get(i, ())) > 1 and not self.la_minh(i) for i in phu}, "goc": [b.id for b in goc], "nguoi": nguoi})

    def _them(self, n, t, gio, loai, x, y):
        uv = []
        for g in self.no:
            if not (-0.35 if loai == "khien" else -0.1) <= t - g["t"] <= 1.1: continue          # khiên tự động của máy bật tới ~0,25 s TRƯỚC khi nổ
            for i in g["id"]:
                tot = max((dien_tich_chong(x, y, o_(o)) for o in g["phu"][i]), default=0); gan = min((abs(x - tam_px(o)[0]) + abs(y - tam_px(o)[1]) for o in g["phu"][i]), default=999)
                if tot > 100 or gan < 48: uv.append((tot < 250, round(abs(t - g["t"]), 1), gan, i, g))
        uv.sort(key=lambda z: z[:3]); ds = [(i, g) for a, b_, _, i, g in uv if (a, b_) == uv[0][:2]] if uv else []
        minh = [z for z in ds if self.la_minh(z[0])]; moi = [z for z in ds if z[1]["lay"].get(z[0])]
        loai_ng = "khong_ro" if not ds else "minh" if len(minh) == len(ds) else "chung" if minh else "moi" if moi else "may"
        self.dinh.append({"gio": round(gio, 2), "t": t, "ai": n.id, "minh": n.minh, "loai": loai, "nguon": loai_ng, "bong": [z[0] for z in ds], "truoc": round(min(z[1]["truoc"][z[0]] for z in (minh or moi or ds)), 2) if ds else None, "sau_no": round(t - ds[0][1]["t"], 2) if ds else None, "o": o_(o_cua(x, y))})

    def luc(self, t):
        """vị trí mọi người lúc t (mẫu gần nhất trước đó)"""
        k = bisect.bisect(self._tv, t) - 1; return self.vet[max(k, 0)][1]

    def _cham(self):
        """mỗi đợt nổ x mỗi máy đang đứng TRONG vùng lúc quả nối hiện ra (lúc biết trước) -> (báo trước, có quả mình, có dính trong 0,9 s)"""
        self._tv = [v[0] for v in self.vet]
        for g in self.no:
            for tr in sorted({round(x, 2) for x in g["truoc"].values()}):
                ids = [i for i in g["id"] if round(g["truoc"][i], 2) == tr]; vung = set().union(*[g["phu"][i] for i in ids]) if ids else ()
                if not ids: continue
                for id, (x, y, mien) in self.luc(g["t"] - tr + 0.05).items():
                    if mien or id == self.ban.minh.id or o_cua(x, y) not in vung: continue
                    self.xet.append((tr, any(self.la_minh(i) for i in ids), any(d["ai"] == id and -0.35 <= d["t"] - g["t"] <= 0.9 and set(d["bong"]) & set(ids) for d in self.dinh)))

    def _sk(self):
        with gzip.open(self.file, "rt") as f:
            gio = 0.0
            while True:
                try: l = f.readline()
                except (EOFError, OSError): break
                if not l: break
                if '"sk"' not in l[:60]:
                    k = l.find('"gio":'); gio = float(l[k + 6:k + 16].split(",")[0].rstrip("}")) if k > 0 else gio
                    continue
                try: d = json.loads(l)
                except ValueError: break
                if d["sk"].startswith("pro_"): self.sk.append((gio, d))

    def tom_tat(self):
        may = [d for d in self.dinh if not d["minh"]]; c = Counter(d["nguon"] for d in may); r = {"file": os.path.basename(self.file), "giay": round(self.gio, 1), "het": self.het}
        r["minh_dinh"] = [(d["gio"], d["loai"], d["nguon"], d["truoc"], d["o"]) for d in self.dinh if d["minh"]]; r["may_dinh"] = {k: c[k] for k in NGUON}; r["may_nhot"] = {k: sum(d["nguon"] == k and d["loai"] == "nhot" for d in may) for k in NGUON}
        r["may_chet"] = [(g, self.ten.get(i)) for g, i in self.chet if i != self.ban.minh.id]; r["bong_minh"] = sum(self.la_minh(b.id) for b in self.ban.bong.values()); r["truoc_dinh_minh"] = sorted(d["truoc"] for d in may if d["nguon"] in ("minh", "chung", "moi") and d["truoc"] is not None)
        r["may_dinh_tung_may"] = dict(Counter(self.ten[d["ai"]] for d in may)); r["thoat_nhot_s"] = sorted(z for _, i, z in self.thoat if i != self.ban.minh.id); return r


def bang_truoc(ds):
    """[(báo trước, của mình, dính)] -> dòng bảng"""
    for a, b in CUA:
        z = [x for x in ds if a <= x[0] < b]; k = [x for x in z if x[1]]
        if z: print(f"    báo trước {a:>4}–{b:<4} s: máy đứng trong vùng lúc quả hiện {len(z):4}, dính {sum(x[2] for x in z):3} | riêng bóng mình {len(k):3}, dính {sum(x[2] for x in k):3}")


def bang_don(mt):
    """ghép sự kiện não (pro_don: đòn đã ra) với sự thật trong bản ghi"""
    ds = [d for _, d in mt.sk if d["sk"] == "pro_don"]; ra = []
    for d in ds:
        b = min((b for b in mt.ban.bong.values() if mt.la_minh(b.id) and cs(b.o) == d["o"] and -0.02 <= b.t_dau - d["t"] < 0.35), key=lambda b: b.t_dau, default=None); x = {k: v for k, v in d.items() if k not in ("sk",)}; x["hien"] = b is not None
        g = next((g for g in mt.no if b is not None and b.id in g["id"]), None)
        if g:
            x["truoc_that"] = round(g["t"] - b.t_dau, 2); tr = [z for z in mt.dinh if not z["minh"] and -0.35 <= z["t"] - g["t"] <= 1.0 and set(z["bong"]) & set(g["id"])]; x["trung"] = [(mt.ten[z["ai"]], z["loai"], z["nguon"]) for z in tr]
            vung = [o for i in g["id"] for o in g["phu"][i]]; x["cach_tia"] = round(min(max(abs(px - tam_px(o)[0]), abs(py - tam_px(o)[1])) - 20 for e in (0.0, 0.1, 0.2) for px, py, _ in (mt.luc(g["t"] + e).get(mt.ban.minh.id, (999, 999, 0)),) for o in vung))
            x["thoat_boi"] = sorted({next((("khien tu bat" if z["loai"] == "khien" else f"thoat {w}s") for gi, i, w in mt.thoat if i == z["ai"] and 0 <= gi - z["gio"] < 6), "khien" if z["loai"] == "khien" else "chua thoat") for z in tr})
            x["nham_trung"] = any(z["ai"] in d.get("nham", ()) for z in tr)
        ra.append(x)
    return ra


def bang_mon(mt):
    """mỗi đòn MÓN (pro_mon): máy nào đứng trong / sát vùng nổ của nó dính quanh giờ nổ (khiên bật sớm tới 0,35 s)"""
    ra = []
    for g, d in mt.sk:
        if d["sk"] != "pro_mon": continue
        no = d["t"] + d["no"]; gan = next((z["t"] for z in mt.no if set(z["id"]) & set(d["cum"]) and -0.1 <= z["t"] - d["t"] <= 0.9), no); tam = [tam_px(i) for i in d["vung"]]
        tr = [z for z in mt.dinh if not z["minh"] and -0.35 <= z["t"] - gan <= 0.9 and min(abs(tam_px(cs(z["o"]))[0] - a) + abs(tam_px(cs(z["o"]))[1] - b) for a, b in tam) <= 48]
        ra.append({"gio": d["gio"], "kieu": d["kieu"], "p": d["p"], "v": d["v"], "cum": len(d["cum"]), "no_sau": round(gan - d["t"], 2), "nham": [mt.ten.get(i, i) for i in d["nham"]], "trung": [(mt.ten[z["ai"]], z["loai"]) for z in tr]})
    return ra


def in_ra(mt, chi_tiet=False):
    r = mt.tom_tat(); print(f"\n=== {r['file']} · {r['giay']} s · hết: {r['het']}"); print(f"  MÌNH dính {len(r['minh_dinh'])}: {r['minh_dinh']}")
    print("  Khiên tự động bị trừ lúc giây:", mat_auto(mt.file)); bo = [(round(g, 1), d["buoc"], d["vi"]) for g, d in mt.sk if d["sk"] == "pro_dinh_bo"]; dat = sum(d["sk"] == "pro_bam" and d["mon"] == "pin" for _, d in mt.sk); no = sum(d["sk"] == "pro_mon" and d["kieu"] == "dinh" for _, d in mt.sk)
    vt = [d for _, d in mt.sk if d["sk"] == "pro_vong_tha"]
    if vt: print(f"  QUẢ NỐI THEO VÒNG: {len(vt)}, phủ máy ở ô sạch {sum(d['sach'] > 0 for d in vt)} ({100 * sum(d['sach'] > 0 for d in vt) // len(vt)} %), p = 0: {sum(d['p'] < 0.03 for d in vt)}; giữ Keo: tự giẫm {sum(b[1] <= 3 < a[1] for a, b in zip(mt.toc_minh, mt.toc_minh[1:]))} lần")
    print(f"  ĐINH: đặt {dat}, có bom nổ {no}, XỊT {dat - no}; bỏ đòn: {bo}")
    print(f"  MÁY dính (khiên + nhốt) theo nguồn {r['may_dinh']}; trong đó nhốt {r['may_nhot']}; từng máy {r['may_dinh_tung_may']}"); print(f"  máy chết {r['may_chet']}; bóng mình {r['bong_minh']}; báo trước các lần dính có phần mình {r['truoc_dinh_minh']}")
    ds = bang_don(mt); r["don"] = ds
    if ds:
        print("  ĐÒN: kiểu | ra | nổ | trúng máy nhắm | trúng máy bất kỳ | báo trước dự tính → thật (trung vị) | dư của mình (nhỏ nhất)")
        for k in sorted({d["kieu"] for d in ds}):
            z = [d for d in ds if d["kieu"] == k]; n = [d for d in z if "truoc_that" in d]; g = lambda f, l: sorted(x[f] for x in l)[len(l) // 2] if l else None
            print(f"    {k:10} | {len(z):3} | {len(n):3} | {sum(d['nham_trung'] for d in n):3} | {sum(bool(d['trung']) for d in n):3} | {g('truoc', z)} → {g('truoc_that', n)} | {min(d.get('du', 99) for d in z)}")
        mu = [d for d in ds if d["kieu"] == "mua" and d.get("pha") != "farm" and "gan" in d]; r["mua_gan"] = (sum(d["gan"] <= 4 for d in mu), len(mu)); noi = [d for d in ds if d["kieu"] not in ("farm", "mua")]; r["tu_rinh"] = (sum(bool(d.get("tu_rinh")) for d in noi), len(noi))
        kh = Counter((mt.ten[z["ai"]], z["nguon"] in ("minh", "chung", "moi")) for z in mt.dinh if not z["minh"] and z["loai"] == "khien"); r["khien_bao"] = sum(v for k, v in kh.items() if k[1])
        print(f"  múa cách máy <= 4 ô sau pha farm: {r['mua_gan'][0]}/{r['mua_gan'][1]}; đòn từ chỗ đứng sẵn {r['tu_rinh'][0]}/{r['tu_rinh'][1]}; khiên máy mất do mình {r['khien_bao']}, theo máy (có phần mình?) {dict(kh)}")
        r["mon"] = bang_mon(mt)
        for k in sorted({d["kieu"] for d in r["mon"]}): z = [d for d in r["mon"] if d["kieu"] == k]; print(f"  MÓN {k}: {len(z)} đòn, trúng {sum(bool(d['trung']) for d in z)} (khiên {sum(t[1] == 'khien' for d in z for t in d['trung'])}, nhốt {sum(t[1] == 'nhot' for d in z for t in d['trung'])})", [(d["gio"], d["p"], d["v"], d["cum"], d["no_sau"], d["trung"]) for d in z])
        r["bam"] = Counter(d["mon"] for _, d in mt.sk if d["sk"] == "pro_bam"); print(f"  bấm món {dict(r['bam'])}; theo kế hoạch nối {sum(bool(d.get('ke')) for d in noi)}/{len(noi)}")
        r["cham"] = [d for _, d in mt.sk if d["sk"] == "pro_cham"]; print(f"  chạm: nhắm {sum(d['nham'] for d in r['cham'])}, chết {sum(d['chet'] for d in r['cham'])}")
        c = sorted(d["cach_tia"] for d in ds if "cach_tia" in d and d["kieu"] not in ("farm", "mua")); print(f"  mình cách mép vùng nổ lúc đòn nổ (px, {len(c)} đòn): {c}")
        for g, d in mt.sk:
            if d["sk"] not in ("pro_don", "pro_mon", "pro_bam", "pro_ke", "pro_bang", "bang_v", "pro_vong", "pro_vong_tha", "pro_muon"): print(f"  [{g:5.1f}] {d['sk']}", {a: b for a, b in d.items() if a not in ("t", "sk")})
        if chi_tiet:
            for d in ds: print("     ", {k: v for k, v in d.items() if k != "t"})
    return r


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("file", nargs="+"); ap.add_argument("--json"); ap.add_argument("--chi-tiet", action="store_true"); a = ap.parse_args(); tat = []; ra = []
    for f in a.file:
        mt = MoTran(f); ra.append(in_ra(mt, a.chi_tiet)); tat += mt.xet; sys.stdout.flush()
    print("\nGỘP: máy (không khiên / bất tử) đứng trong vùng nổ lúc quả nối hiện ra -> có dính không"); bang_truoc(tat)
    if a.json: json.dump({"tran": ra, "xet": tat}, open(a.json, "w"), ensure_ascii=False, default=str)
