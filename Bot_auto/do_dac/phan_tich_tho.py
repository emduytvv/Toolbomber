"""Phân tích BYTE THÔ trong bản ghi mới (ghi.py từ 18/12/2026 22:1x): chủ bóng theo bst, tầm máy theo đồ nhặt, đá / đấm bóng, thùng đẩy được, hiệu ứng.

    python phan_tich_tho.py ban_ghi/*.jsonl.gz [--chi-tiet]      # bản ghi cũ (không có byte thô) chỉ chấm được mục tầm, theo người gần nhất
"""
import collections, gzip, json, struct, sys
import numpy as np
from phan_tich import tk, TOI_DA
from phan_tich_radar import TranR

i32 = lambda b, o: struct.unpack_from("<i", b, o)[0]
chu_ = lambda b, o: "~dài" if b[o + 23] & 0x80 else b[o:o + b[o + 23]].decode("utf8", "replace")


class TranT(TranR):
    """+ tho["nguoi"|"bong"|"khoi"] = {khoá: [(t, bytes)]}, ten_khoi, goi = [(t, ms)]; bóng có thêm: bst, chu_bst, cach (duy_nhat | gan | khong), xa"""
    def __init__(self, f):
        super().__init__(f); self.tho = collections.defaultdict(lambda: collections.defaultdict(list)); self.ten_khoi = []; self.goi = []; self.bay = []
        for l in gzip.open(f, "rt"):
            d = json.loads(l)
            for k in ("nguoi", "bong", "khoi"):
                for i, h in d.get("tho_" + k, {}).items(): self.tho[k][int(i)].append((d["t"], bytes.fromhex(h)))
            if "ten_khoi" in d: self.ten_khoi = d["ten_khoi"]
            if "goi" in d and self.t[0] <= d["t"] <= self.t[-1]: self.goi.append((d["t"], d["goi"]))
            if d.get("tho_bay"): self.bay.append(d["t"])
        self.may = [n["ten"] for n in self.kh[0]["nguoi"] if not n["minh"]]; self._chu()

    def xa(self, b):
        """{máy: khoảng cách px (trục lớn hơn, theo x2, y2) tới tâm ô bóng lúc bóng hiện}"""
        return {n["ten"]: max(abs(n["x2"] - b["o"][0] * 40 - 20), abs(n["y2"] - b["o"][1] * 40 - 20)) for n in self.luc(b["t0"])["nguoi"] if not n["minh"] and n["song"]}

    def _chu(self):
        """bst = số thứ tự bóng CỦA TỪNG NGƯỜI: chủ = máy đã đặt đúng bst - 1 quả; nhiều máy cùng số thì lấy máy gần nhất"""
        dem = collections.Counter()
        for b in sorted((b for b in self.bong.values() if not b["minh"]), key=lambda b: (b["t0"], b["id"])):
            xa = self.xa(b); gan = sorted(xa, key=xa.get); b["xa"] = xa; b["gan"] = gan[0] if gan else None
            b["gan_nhi"] = xa[gan[1]] if len(gan) > 1 else 999
            if b["id"] not in self.tho["bong"]: b.update(bst=None, chu_bst=None, cach="không có byte thô"); continue
            b["bst"] = i32(self.tho["bong"][b["id"]][0][1], 0x88); uv = [m for m in gan if dem[m] == b["bst"] - 1]
            b["cach"] = "duy_nhat" if len(uv) == 1 else "gan" if uv else "khong"; b["chu_bst"] = uv[0] if uv else b["gan"]
            # gán nhầm lúc 2 máy cùng số đếm đứng chung 1 ô: quả sau "duy nhất" mà chủ ở xa, còn máy vừa được gán nhầm đứng ngay đó -> đổi lại
            if b["cach"] == "duy_nhat" and xa[uv[0]] > 45 and xa[gan[0]] < 32:
                cu = next((x for x in self.bong.values() if x.get("chu_bst") == gan[0] and x.get("bst") == b["bst"] and x["cach"] == "gan" and x["xa"].get(uv[0], 999) < 40), None)
                if cu: cu["chu_bst"], b["chu_bst"] = uv[0], gan[0]; cu["cach"] = b["cach"] = "sua"
            if b["chu_bst"]: dem[b["chu_bst"]] = b["bst"]
            if b["cach"] == "sua": dem[uv[0]] = b["bst"]


def p_chu(ds):
    print("== CHỦ BÓNG (bst)"); tong = collections.Counter(); xa = []
    for T in ds:
        if not T.tho["bong"]: continue
        bs = [b for b in T.bong.values() if not b["minh"]]; c = collections.Counter(b["cach"] for b in bs)
        minh = [i32(T.tho["bong"][b["id"]][0][1], 0x88) for b in sorted((b for b in T.bong.values() if b["minh"]), key=lambda b: b["id"])]
        print(f"  {T.ten[9:15]}: {len(bs)} bóng máy, ứng viên theo bst: {dict(c)}; bst bóng MÌNH liền mạch 1..n: {minh == list(range(1, len(minh) + 1))} (n={len(minh)})")
        for m in T.may:
            v = [b["bst"] for b in sorted((b for b in bs if b["chu_bst"] == m), key=lambda b: b["id"])]; print(f"    {m}: {len(v)} quả, liền mạch {v == list(range(1, len(v) + 1))}")
        for b in bs:
            tong["bóng"] += 1; tong["bst = máy gần nhất"] += b["chu_bst"] == b["gan"]; dong = b["gan_nhi"] < 32; tong["≥ 2 máy trong 32 px"] += dong
            tong["≥ 2 máy trong 32 px, bst chọn ra 1 máy duy nhất"] += dong and b["cach"] == "duy_nhat"; tong["≥ 2 máy trong 32 px, bst ≠ gần nhất"] += dong and b["chu_bst"] != b["gan"]
            xa.append(b["xa"].get(b["chu_bst"], 999))
            if b["chu_bst"] != b["gan"]: print(f"    !! {b['t0'] - T.t[0]:.1f}s bóng {b['id']} ô {b['o']} bst {b['bst']} → {b['chu_bst']} ({b['cach']}), gần nhất {b['gan']}, pw {b['pw_ls'][-1][1]}, xa { {k: round(v) for k, v in b['xa'].items()} }")
    print("  TỔNG:", dict(tong)); print("  khoảng cách chủ theo bst tới tâm ô bóng (px):", tk(xa, 1, 0))


def p_tam2(ds, chi_tiet):
    """tầm dự đoán (2, Nước +1, Ultra tối đa, Quỷ xanh lá -1) theo chủ, chấm bằng pw (Radar) và tia thật"""
    print("== TẦM = đồ nhặt, chấm bằng pw"); tong = collections.Counter(); tia_that = collections.Counter()
    for T in ds:
        het = {b["id"]: {n for n, ly in kq.values() if ly == "het_tam"} for b, kq in T.vu_no()}
        for cach in ("chu_bst", "gan"):
            if cach == "chu_bst" and not T.tho["bong"]: continue
            loi = collections.defaultdict(list)
            for b in sorted((b for b in T.bong.values() if not b["minh"]), key=lambda b: b["id"]):
                pw = max(p for _, p, _ in b["pw_ls"]); m = b[cach]
                if pw <= 0 or not m: continue
                x = 2
                for t, ma, o, ng, tia in T.do_mat:
                    if ng == m and t < b["t0"]: x = min(TOI_DA.get(m, 8), x + 1) if ma == 2 else TOI_DA.get(m, 8) if ma == 4 else max(1, x - 1) if ma == 17 else x
                k = "đúng" if x == pw else "THIẾU (dự < thật)" if x < pw else "THỪA (dự > thật)"; tong[cach, k] += 1
                if x != pw: loi[m].append((round(b["t0"] - T.t[0], 1), f"dự {x} thật {pw}"))
                if cach == "chu_bst" and len(het.get(b["id"], ())) == 1: tia_that["pw = tia" if het[b["id"]] == {pw} else "pw ≠ tia"] += 1
            if chi_tiet or cach == "chu_bst":
                for m, v in loi.items(): print(f"  {T.ten[9:15]} {cach} {m}: lệch {len(v)}: {v[:6]}")
        if chi_tiet:
            for m in T.may: print("    nhặt", m, [(round(t - T.t[0], 1), ma, o) for t, ma, o, ng, tia in T.do_mat if ng == m and ma in (2, 4, 17)])
            print("    nhặt không rõ ai ('?'):", [(round(t - T.t[0], 1), ma, o) for t, ma, o, ng, tia in T.do_mat if ng == "?" and ma in (2, 4, 17)])
    print("  TỔNG:", dict(tong)); print("  tia thật (mọi bóng, kể cả dây chuyền):", dict(tia_that))


def p_thung(ds):
    print("== THÙNG ĐẨY"); dich = collections.Counter(); ep = collections.Counter()
    for T in ds:
        dau = {}; ds_day = []
        for i, v in T.tho["khoi"].items(): dau[(i32(v[0][1], 4), i32(v[0][1], 0))] = i32(v[0][1], 8)
        ten = lambda k: T.ten_khoi[k] if k is not None and 0 <= k < len(T.ten_khoi) else "?"
        if dau: print(f"  {T.ten[9:15]} {len(dau)} khối theo hình:", {ten(k): n for k, n in collections.Counter(dau.values()).items()})
        cu = None; noi = dict(dau)
        for s in T.kh:
            if cu and s["luoi"] != cu["luoi"]:
                a = [(q % 15, q // 15) for q in range(195) if cu["luoi"][q] == "2" and s["luoi"][q] == "0"]; b = [(q % 15, q // 15) for q in range(195) if cu["luoi"][q] == "0" and s["luoi"][q] == "2"]
                for q in (b if len(b) <= 3 else ()):           # > 3 ô mới = lưới dựng lại lúc vào trận / đọc trúng rác
                    g = [p for p in a if abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1]; p = g[0] if g else None; loai = ten(noi.get(p)) if dau else "không rõ"
                    noi[q] = noi.get(p); dich[loai] += 1; ai = [(n["ten"], n["huong"]) for n in s["nguoi"] if p and max(abs(n["x2"] - p[0] * 40 - 20), abs(n["y2"] - p[1] * 40 - 20)) < 50]
                    ds_day.append((round(s["t"] - T.t[0], 1), p, q, loai, ai))
            cu = s
        print(f"  {T.ten[9:15]} thùng dời chỗ trên lưới: {len(ds_day)}:", ds_day); ev = [e for e in T.ev if e.get("sk") in ("day", "day_xong")]
        print("    khối 0x7bb650 đổi (hàng, cột, hình):", [(round(t - T.t[0], 1), struct.unpack_from("<3i", h)) for v in T.tho["khoi"].values() for t, h in v[1:]])
        for e, x in zip(ev, ev[1:]):
            if e["sk"] == "day" and x["sk"] == "day_xong" and e["khoi"]:
                k = ten(i32(bytes.fromhex(e["khoi"]), 8)); q = tuple(e["thung"]); doi = any(d[1] == q and 0 <= d[0] + T.t[0] - e["t"] < 0.7 for d in ds_day); ep[k, "dời" if doi else "không dời", round(x["t"] - e["t"], 1) >= 0.4] += 1
    print("  TỔNG thùng dời (mọi người) theo hình:", dict(dich)); print("  mình ép (hình, kết quả, ép đủ ≥ 0,4 s):", dict(ep))


def p_hieu_ung(ds):
    print("== TRƯỜNG THÔ NGƯỜI"); co = {"kick+a4": (0xa4, 1), "punch+a5": (0xa5, 1), "gh+d0": (0xd0, 1), "dev+d1": (0xd1, 1), "hid+d2": (0xd2, 1), "root+d3": (0xd3, 1), "slw+d4": (0xd4, 1), "gin+d5": (0xd5, 1), "co_rad+d6": (0xd6, 1), "sup+d7": (0xd7, 1),
            "slip+e0": (0xe0, 4), "slip+e4": (0xe4, 4), "nhay+88": (0x88, 4), "s2hp+134": (0x134, 4)}
    for T in ds:
        if not T.tho["nguoi"]: continue
        ten = {i: chu_(v[0][1], 0x18) for i, v in T.tho["nguoi"].items()}; print(" ", T.ten[9:15])
        for i, v in T.tho["nguoi"].items():
            for k, (o, n) in co.items():
                ra = []; cu = None
                for t, b in v:
                    g = b[o] if n == 1 else i32(b, o)
                    if g != cu: ra.append((round(t - T.t[0], 1), g)); cu = g
                if len(ra) > 1 or ra[0][1] not in (0, -1): print(f"    {ten[i]} {k}: {ra[:14]}{' …' if len(ra) > 14 else ''}")
            ra = []; cu = None
            for t, b in v:
                g = chu_(b, 0xb8)
                if g != cu: ra.append((round(t - T.t[0], 1), g)); cu = g
            if len(ra) > 1 or ra[0][1]: print(f"    {ten[i]} cur+b8: {ra}")
        print("    bẫy:", len(T.bay), "lần đổi;", "bóng bay / đổi ô:", [b["id"] for b in T.bong.values() if b.get("doi_cho")], "; bóng có thú (hb):", collections.Counter(chu_(v[0][1], 0x60) for v in T.tho["bong"].values()))
        g = np.diff([t for t, _ in T.goi]) if len(T.goi) > 2 else []; print("    cách giữa 2 gói server (ms):", tk(g, 1000, 0), "| > 100 ms:", int(sum(x > 0.1 for x in g)), "| > 200 ms:", int(sum(x > 0.2 for x in g)))


if __name__ == "__main__":
    ds = [TranT(f) for f in sys.argv[1:] if not f.startswith("--")]; ct = "--chi-tiet" in sys.argv
    p_chu(ds); p_tam2(ds, ct); p_thung(ds); p_hieu_ung(ds)
