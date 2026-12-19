"""Phân tích bản ghi do_radar.py: Radar có lộ tầm bóng máy không, đúng không, kéo dài bao lâu, bấm có khựng không.

    python phan_tich_radar.py ban_ghi/*radar*.jsonl.gz [--chi-tiet]
Bóng của mình nhận theo KIỂU bóng (trận Radar thì bóng máy cũng có pw > 0, không dùng pw để nhận chủ được).
"""
import collections, sys
import numpy as np
import phan_tich as pt
from phan_tich import Tran, KE, tk
from phim import MUI_TEN, VEC_HUONG


class TranR(Tran):
    """thêm cho mỗi bóng: pw_ls = [(t, pw)] mỗi lần đổi, rad0 = ms Radar lúc bóng hiện"""
    def _bong(self):
        super()._bong(); ls = {}
        for s in self.kh:
            rad = self.minh(s)["radar"]
            for b in s["bong"]:
                l = ls.setdefault(b[0], [])
                if not l or l[-1][1] != b[5]: l.append((s["t"], b[5], rad))
        ten = next(n["ten"] for n in self.kh[0]["nguoi"] if n["minh"])
        for i, x in self.bong.items():
            x["pw_ls"] = ls[i]; x["minh"] = bool(x["kieu"])
            if x["minh"]: x["chu"] = ten
            elif x["chu"] == ten: x["chu"] = None


def radar_bat(T):
    """[(t0, t1)] các đoạn ms Radar > 0"""
    ra = []; dang = None
    for s in T.kh:
        r = T.minh(s)["radar"]
        if r > 0 and dang is None: dang = s["t"]
        if r <= 0 and dang is not None: ra.append((dang, s["t"], True)); dang = None
    if dang is not None: ra.append((dang, T.t[-1], False))
    return ra


def a_tre(ds):
    print("== a. LÚC BẬT: pw bóng máy"); tre_rad, tre_san, tre_moi, khong = [], [], [], 0; sang = collections.Counter()
    for T in ds:
        for e in (e for e in T.ev if e.get("sk") == "radar_bam" and e["con"] <= 0):
            cho = next((x for x in T.ev if x.get("sk") in ("radar_an", "radar_hut") and x["lan"] == e["lan"]), None)
            if not cho or cho["sk"] == "radar_hut": continue
            i = int(np.searchsorted(T.t, e["t"])); t_rad = next((s["t"] for s in T.kh[i:i + 200] if T.minh(s)["radar"] > 0), None); tre_rad.append(t_rad - e["t"])
            san = [b for b in T.bong.values() if not b["minh"] and b["t0"] < e["t"] - 0.15 and (b["t1"] or 1e9) > t_rad + 0.3]; kq = []
            for b in san:
                t = next((t for t, p, _ in b["pw_ls"] if p > 0), None); kq.append(None if t is None else round(1000 * (t - e["t"])))
                sang["có pw" if t else "KHÔNG có pw"] += 1
                if t: tre_san.append(t - t_rad)
            print(f"  {T.ten[9:15]} giây {T.kh[i]['gio']:.1f}: Radar lên sau {1000 * (t_rad - e['t']):.0f} ms; {len(san)} bóng máy nằm sẵn, pw hiện sau (ms từ lúc bấm): {kq}")
        for b in T.bong.values():
            if not b["minh"] and b["pw_ls"][0][2] > 100:
                t = next((t for t, p, _ in b["pw_ls"] if p > 0), None)
                if t is None: khong += 1
                else: tre_moi.append(t - b["t0"])
    print("  bấm -> ms Radar lên:", tk(tre_rad, 1000, 0)); print("  bóng nằm sẵn:", dict(sang), "| trễ so với lúc ms Radar lên:", tk(tre_san, 1000, 0))
    print(f"  bóng máy hiện lúc Radar đang bật: {len(tre_moi)} có pw, {khong} không; trễ so với lúc bóng hiện:", tk(tre_moi, 1000, 0))
    n = collections.Counter(); doi = []
    for T in ds:
        for b in T.bong.values():
            if b["minh"]: continue
            n["có" if any(p > 0 for _, p, r in b["pw_ls"]) else "không", "Radar có lúc bật khi bóng nằm" if any(r > 0 for *_, r in b["pw_ls"]) else "Radar tắt lúc hiện"] += 1
            v = [p for _, p, _ in b["pw_ls"] if p > 0]
            if len(set(v)) > 1: doi.append((T.ten[9:15], b["id"], v))
    print("  bóng máy, pw > 0 lúc nào đó:", dict(n)); print("  pw đổi giữa chừng (khác 0):", doi or "không quả nào")
    s2 = collections.Counter(n["suc"] for T in ds for s in T.kh[::50] if T.minh(s)["radar"] > 0 for n in s["nguoi"] if not n["minh"]); print("  +0xb0 (sức) của máy khi Radar bật:", dict(s2))


def b_khop(ds, chi_tiet):
    print("== b. pw SO VỚI TIA THẬT"); nhanh, qua = collections.Counter(), collections.Counter(); tung = collections.Counter(); theo = collections.Counter()
    for T in ds:
        for b, kq in T.vu_no():
            loai = "mình" if b["minh"] else "máy"; pw = b["pw_ls"][-1][1]
            if pw <= 0: qua[loai, "bỏ: không có pw lúc nổ"] += 1; continue
            # tia quả khác nổ gần cùng lúc, cùng hàng / cột, đè lên: không tách được
            de = any(x is not b and x["t1"] and abs(x["t1"] - b["t1"]) < 0.35 and (x["o"][0] == b["o"][0] or x["o"][1] == b["o"][1] or abs(x["t1"] - b["t1"]) < 0.02) for x in T.bong.values())
            nhom = "dây chuyền / đè" if de else "riêng lẻ"; xau = False; co = False
            for h, (n, ly) in kq.items():
                if ly == "lan": k = "không đọc được"
                elif ly == "het_tam": k = "KHỚP" if n == pw else "tia DÀI hơn pw" if n > pw else "tia NGẮN hơn pw"; co = True
                else: k = "bị chặn, n <= pw (hợp lý)" if n <= pw else "bị chặn mà n > pw (SAI)"
                nhanh[loai, nhom, "bị " + ly if ly in ("mep", "cung", "thung") else "mở", k] += 1; xau |= "hơn" in k or "SAI" in k
                if ly == "het_tam" and not de: tung[loai, pw, n] += 1
            qua[loai, nhom, "LỆCH" if xau else "khớp (≥ 1 nhánh mở)" if co else "chỉ có nhánh chặn, không trái"] += 1
            if not b["minh"] and co and not de: theo[b["chu"] or "?", pw, "lệch" if xau else "khớp"] += 1
            if xau and (chi_tiet or not de): print(f"  !! {T.ten[9:15]} giây {T.luc(b['t1'])['gio']:.1f} {loai} {b['chu']} ô {b['o']} pw {pw} ({nhom}) tia {kq}")
    print("  từng NHÁNH:"); [print("   ", *k, v) for k, v in sorted(nhanh.items())]
    print("  từng QUẢ:"); [print("   ", *k, v) for k, v in sorted(qua.items())]
    print("  (chủ, pw, kết quả) quả riêng lẻ có nhánh mở:"); [print("   ", *k, v) for k, v in sorted(theo.items(), key=str)]


def c_lau(ds):
    print("== c. THỜI GIAN, NỐI TIẾP")
    for T in ds:
        tong = T.t[-1] - T.t[0]; d = radar_bat(T); co = sum(b - a for a, b, _ in d)
        print(f"  {T.ten[9:24]} dài {tong:.1f} s (giây trận {T.kh[0]['gio']:.1f}-{T.kh[-1]['gio']:.1f}); Radar phủ {co:.1f} s = {100 * co / tong:.0f}%; đoạn liền: {[(round(a - T.t[0], 1), round(b - a, 2), 'hết' if h else 'còn bật lúc xong') for a, b, h in d]}")
        tui = []; cu = None
        for s in T.kh:
            if s["tui"] and s["tui"].get("radar") != cu: cu = s["tui"].get("radar"); tui.append((round(s["gio"], 1), cu))
        print("   túi Radar:", tui); print("   ăn (giây trận, ms trước -> sau):", [(round(T.luc(e["t"])["gio"], 1), e["truoc"], e["sau"]) for e in T.ev if e.get("sk") == "radar_an"])
        for a, b, h in d:
            if not h: continue
            i = int(np.searchsorted(T.t, b)); con = {x[0] for x in T.kh[i - 1]["bong"] if not x[6]}; mat = []
            for q in con:
                l = T.bong[q]["pw_ls"]; t = next((t for t, p, _ in l if p == 0 and t > b - 0.5), None); mat.append(None if t is None else round(1000 * (t - b)))
            print(f"   hết ở {b - T.t[0]:.1f} s: {len(con)} bóng máy đang nằm, pw về 0 sau (ms): {mat}")
        # nhịp giảm của +0xd8
        r = [(s["t"], T.minh(s)["radar"]) for s in T.kh if T.minh(s)["radar"] > 0]
        if len(r) > 100: dt = [(x[1] - y[1]) / (y[0] - x[0]) for x, y in zip(r, r[100:]) if y[1] < x[1] and y[0] > x[0]]; print("   ms Radar giảm mỗi giây thật:", tk(dt, 1, 0))


def d_bam(ds):
    print("== d. BẤM"); dem = collections.Counter(); tre = collections.defaultdict(list); khung = []; nen = []
    for T in ds:
        for e in T.ev:
            if e.get("sk") in ("radar_an", "radar_hut"): dem[e["sk"], e["ma"]] += 1
            if e.get("sk") == "radar_an": tre[e["ma"]].append(e["tre"])
        for e in (e for e in T.ev if e.get("sk") == "radar_bam"):
            mui = sorted((x["t"], x["phim"]) for x in T.ev if "phim" in x and x["phim"][0] in MUI_TEN)
            if any(abs(t - e["t"]) < 0.001 for t, _ in []) or len(e["giu"]) != 1: dem["bấm lúc không giữ đúng 1 hướng"] += 1; continue
            doi = [t for t, _ in mui if e["t"] - 0.1 < t < e["t"] + 0.25]
            if doi: dem["bấm lúc giữ hướng nhưng có đổi hướng ±"] += 1; continue
            v = lambda a, b: _toc(T, a, b, e["giu"][0]); tr, sa = v(e["t"] - 0.1, e["t"]), v(e["t"], e["t"] + 0.25); dung = _dung(T, e["t"], e["t"] + 0.25, e["giu"][0])
            khung.append((T.ten[9:15], round(e["t"] - T.t[0], 1), round(tr), round(sa), T.minh(T.luc(e["t"]))["toc"] * 33.3, round(1000 * dung)))
    print(" ", dict(dem)); [print(f"  phím {k}: trễ", tk(v, 1000, 0)) for k, v in tre.items()]
    print("  giữ hướng không đổi quanh lúc bấm (trận, giây, px/s 100 ms trước, 250 ms sau, tốc lý thuyết, ms đứng im dài nhất):"); [print("   ", k) for k in khung]


def _toc(T, a, b, ma):
    x0, x1 = T.minh(T.luc(a)), T.minh(T.luc(b)); dc, dr = VEC_HUONG[ma]; return ((x1["x"] - x0["x"]) * dc + (x1["y"] - x0["y"]) * dr) / (b - a)


def _dung(T, a, b, ma):
    i, j = np.searchsorted(T.t, [a, b]); dc, dr = VEC_HUONG[ma]; vt = None; tu = a; dai = 0
    for s in T.kh[max(0, i - 1):j]:
        m = T.minh(s); p = m["x"] * dc + m["y"] * dr
        if vt is None or p > vt + 0.5: dai = max(dai, s["t"] - tu) if vt is not None else 0; vt = p; tu = s["t"]
    return max(dai, b - tu)


if __name__ == "__main__":
    ds = [TranR(f) for f in sys.argv[1:] if not f.startswith("--")]
    a_tre(ds); b_khop(ds, "--chi-tiet" in sys.argv); c_lau(ds); d_bam(ds)
