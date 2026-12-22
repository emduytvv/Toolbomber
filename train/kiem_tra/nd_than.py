"""nd_than.py: ĐO nhận diện THÂN (vị trí nhân vật mình) trên KHO ẢNH ĐÃ GHI (16/12/2026). Không chụp, không bấm, chỉ đọc ảnh + quyet_dinh.txt.

    .venv/bin/python train/kiem_tra/nd_than.py mat  [--n 40] [--rieng | --cap] [--tu 20261216_172000] [-v]   # MẤT DẤU mình lúc còn sống (theo chân dung), nguyên nhân, lệch ô arrow / mũ, nhảy
    .venv/bin/python train/kiem_tra/nd_than.py dau  [--tu 20261216_172000]                                    # ĐẦU TRẬN phòng riêng: lượt bot không thấy mình > 1,5 s: THAN_RIENG tắt / bật tìm lại được bao nhiêu khung, đúng chỗ không
    .venv/bin/python train/kiem_tra/nd_than.py may  [--n 40]                                                  # nhận MÁY (ke_dich) so nhãn tay kiem_tra/nd_than/may.json + so màn kia

Cách đo `mat`: mỗi khung ảnh (png / jpg) của lượt, chỉ tính khung CÒN SỐNG (chân dung mình trong danh sách người chơi không khóc: nhan_dien/chan_dung.py), giây >= 1:
  - mũi tên (nhin_ban.toi_o, SAN_TRUOC bật như trận thật) tìm thấy / không;
  - đường đủ như nao._vi_tri: mũi tên -> (mất) mũ theo vị trí cũ (toi_o_mu, gan = lần thấy trước <= 3 s) -> (mất) đoán hàng 1,5 khi lần thấy trước ở hàng < 2,4 (<= 6 s);
  - nhãn `mat`: khung còn sống mà không có vị trí nào (kể cả đoán). Phân loại theo (a) có mũ đỏ thấy được không (cac_mu + mu_cat_mep), (b) hàng lần thấy trước, (c) bọt nhốt quanh chân (bong_bong_xy > 0,3).
  - lệch ô: khung có cả mũi tên lẫn ĐÚNG 1 mũ đỏ trong 1,5 ô: |chân theo mũ - chân theo mũi tên| (ô); nhảy: vị trí đổi > 1,5 ô trong <= 0,2 s (nhanh nhất 6,5 ô/s -> 1,3 ô: không thể là đi thật).
Lượt chế độ riêng (tap1: tên có _tc15_ / _xk3_) chân dung hàng 0, chỉ 1 mũ đỏ trên bàn (không có nick bạn); lượt cũ (2 nick) hàng theo nick."""
import sys, os, re, json, time
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
os.environ.setdefault("SAN_TRUOC", "1")
if "dau" in sys.argv[1:2] or "--cap" not in sys.argv: os.environ.setdefault("PHONG_RIENG", "1")   # lượt tap1: phòng riêng (đo toi_o_vien ở chế độ riêng)
import cv2, numpy as np
from chung import hang_so  # noqa
from chung.hang_so import GHI, CD_HANG, CD_NGUONG
from nhan_dien import chan_dung
from nhan_dien.nhin_ban import toi_o, toi_o_mu, cac_mu, mu_cat_mep, bong_bong_xy
import nhin

THU_MUC = os.path.join(K, "nd_than")


def ds_anh(d, jpg=False):
    """PNG thôi (mặc định): JPG của kho nén làm điểm khớp mũi tên rơi 0,93 -> 0,91 (mất dấu GIẢ, đo 16/12)"""
    m = {}
    for f in os.listdir(os.path.join(GHI, d)):
        g = re.match(r"^(\d{4}\.\d{2})\.(png|jpg)$" if jpg else r"^(\d{4}\.\d{2})\.(png)$", f)
        if g:
            t = float(g.group(1))
            if t not in m or g.group(2) == "png": m[t] = os.path.join(GHI, d, f)
    return sorted(m.items())


def luot_chon(n, tu, rieng):
    ds = sorted(d for d in os.listdir(GHI) if os.path.isdir(os.path.join(GHI, d)) and d >= tu and ("_tc15_" in d or "_xk3_" in d or "_xk6_" in d or "_gd10_" in d) == rieng and len(d) > 15)
    if len(ds) > n: ds = [ds[int(i * len(ds) / n)] for i in range(n)]
    return ds


def hang_chan_dung(d, rieng):
    nick = "hlm36" if "hlm36" in d else "bluee"
    return (0 if rieng else CD_HANG[nick]), CD_NGUONG[nick]


def mui_ten_diem(a):
    """điểm khớp mũi tên tốt nhất (như toi_o, không ngưỡng): thấy mũi tên mờ / bị che"""
    v = a[30:560, 20:620]
    r = cv2.matchTemplate(v, nhin.MT, cv2.TM_CCORR_NORMED, mask=nhin.MT_MASK)
    return float(cv2.minMaxLoc(r)[1])


def do_luot(d, rieng, v=False):
    hang = hang_chan_dung(d, rieng)
    qd = {}
    f = os.path.join(GHI, d, "quyet_dinh.txt")
    if os.path.exists(f):
        for ln in open(f, errors="replace"):
            if ln.startswith('{"t"'):
                try: j = json.loads(ln)
                except Exception: continue
                if "t" in j and "toi" in j: qd[round(float(j["t"]), 2)] = j
    k = {"song": 0, "mt": 0, "dung": 0, "mat": 0, "doan": 0, "ghi_mat": 0, "ghi_co": 0, "lech": [], "nhay": 0, "mat_ds": [], "mu_co": 0, "mat_hang": {}, "mat_nhot": 0, "mt_diem_mat": []}
    p_cu = t_p = None; co_mu = True; p_truoc = t_truoc = None
    for t, f in ds_anh(d):
        if t < 1.0: continue
        a = cv2.imread(f)
        if a is None or a.shape[:2] != (632, 800): continue
        if chan_dung.khoc(a, *hang): continue        # đã gục: không tính
        k["song"] += 1
        j = qd.get(round(t, 2))
        if j is not None:
            if j.get("toi"): k["ghi_co"] += 1
            else: k["ghi_mat"] += 1
        pa = toi_o(a)                                # mũi tên (+ mép khi nhìn được nick bạn)
        if pa is not None: k["mt"] += 1
        p = pa
        if p is None and co_mu and p_cu is not None and t - t_p < 3.0: p = toi_o_mu(a, gan=p_cu)
        doan = False
        if p is None and p_cu is not None and p_cu[1] < 2.4 and t - t_p < 6.0: p = (p_cu[0], 1.5); doan = True
        if p is None:
            k["mat"] += 1
            mu = cac_mu(a) + mu_cat_mep(a)
            if mu: k["mu_co"] += 1
            hg = "?" if p_cu is None else ("0-1" if p_cu[1] < 2.0 else "2-3" if p_cu[1] < 4.0 else "4+")
            k["mat_hang"][hg] = k["mat_hang"].get(hg, 0) + 1
            if p_cu is not None and bong_bong_xy(a, 20 + 40 * p_cu[0], 70 + 40 * p_cu[1]) > 0.3: k["mat_nhot"] += 1
            k["mt_diem_mat"].append(round(mui_ten_diem(a), 2))
            k["mat_ds"].append(t)
        else:
            if doan: k["doan"] += 1
            else:
                k["dung"] += 1; p_cu, t_p = p, t
                if pa is not None:
                    mu = [q for q in cac_mu(a) if abs(q[0] - pa[0]) + abs(q[1] - pa[1]) <= 1.5]
                    if len(mu) == 1: k["lech"].append((mu[0][0] - pa[0], mu[0][1] - pa[1]))
                    if p_truoc is not None and t - t_truoc <= 0.2 and abs(pa[0] - p_truoc[0]) + abs(pa[1] - p_truoc[1]) > 1.5: k["nhay"] += 1
                    p_truoc, t_truoc = pa, t
    return k


def do_dau(tu):
    """lượt tap1 mà lenh.jsonl ghi bot thấy mình đầu tiên sau > 1,5 s: tính trên các khung ảnh (png + jpg: nhánh mũ không dùng mũi tên nên jpg không ảnh hưởng) trong [1 s, lúc thấy đầu - 0,2 s]:
    toi_o (THAN_RIENG tắt / bật) có vị trí không; vị trí tìm được cách vị trí bot thấy đầu tiên <= 1,5 ô là ĐÚNG (nhân vật hầu như đứng yên ở hốc hàng 0 tới lúc đó)"""
    import nhan_dien.nhin_ban as nb
    ds = sorted(d for d in os.listdir(GHI) if d >= tu and ("_tc15_" in d or "_xk3_" in d or "_xk6_" in d or "_gd10_" in d) and os.path.exists(os.path.join(GHI, d, "lenh.jsonl")))
    tong = {"luot": 0, "khung": 0, "cu": 0, "moi": 0, "dung": 0, "sai": 0, "gia": 0, "t_mat_cu": 0.0, "t_mat_moi": 0.0}
    for d in ds:
        first = p0 = None
        for ln in open(os.path.join(GHI, d, "lenh.jsonl"), errors="replace"):
            try: j = json.loads(ln)
            except Exception: continue
            if j.get("loai") == "khung" and j.get("p") is not None: first, p0 = j["t"], j["p"]; break
        if first is None or first <= 1.5: continue
        tong["luot"] += 1; n = ct = cm = ok = bad = 0
        for t, f in ds_anh(d, jpg=True):
            if t < 1.0 or t >= first - 0.2: continue
            a = cv2.imread(f)
            if a is None or a.shape[:2] != (632, 800): continue
            n += 1
            nb.THAN_RIENG = False; pc = toi_o(a); nb.THAN_RIENG = True; pm = toi_o(a)
            ct += pc is not None
            if pm is not None:
                cm += 1
                if abs(pm[0] - p0[0]) + abs(pm[1] - p0[1]) <= 1.5: ok += 1
                else: bad += 1
        tong["khung"] += n; tong["cu"] += ct; tong["moi"] += cm; tong["dung"] += ok; tong["sai"] += bad
        print(f"  {d[9:]}: thấy đầu {first:.1f} s ở {tuple(round(x, 1) for x in p0)}; {n} khung trước đó: có vị trí tắt {ct} / bật {cm} (đúng chỗ {ok}, lệch {bad})", flush=True)
    print(f"--- ĐẦU TRẬN: {tong['luot']} lượt bot không thấy mình > 1,5 s; {tong['khung']} khung ảnh trước lúc thấy: THAN_RIENG tắt có vị trí {tong['cu']} ({100 * tong['cu'] / max(1, tong['khung']):.0f} %), bật {tong['moi']} ({100 * tong['moi'] / max(1, tong['khung']):.0f} %); trong số bật: đúng chỗ {tong['dung']}, lệch > 1,5 ô {tong['sai']}")


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("mat", "may", "dau"): print(__doc__); return
    if a[0] == "dau": do_dau(a[a.index("--tu") + 1] if "--tu" in a else "20261216_172000"); return
    def opt(ten, mac): return type(mac)(a[a.index(ten) + 1]) if ten in a else mac
    if a[0] == "may":
        import nd_than_may; nd_than_may.main(a[1:]); return
    rieng = "--cap" not in a
    ds = luot_chon(opt("--n", 40), opt("--tu", "20261216_172000" if rieng else "20261216_034000"), rieng)
    tot = None; luot = 0; t0 = time.time()
    for d in ds:
        k = do_luot(d, rieng)
        if k["song"] < 30: continue
        luot += 1
        if "-v" in a: print(d, "sống", k["song"], "mất", k["mat"], f"({100 * k['mat'] / k['song']:.1f} %)", "ghi mất", k["ghi_mat"], flush=True)
        if tot is None: tot = {x: (dict(k[x]) if isinstance(k[x], dict) else list(k[x]) if isinstance(k[x], list) else k[x]) for x in k}
        else:
            for x in k:
                if isinstance(k[x], dict):
                    for y, z in k[x].items(): tot[x][y] = tot[x].get(y, 0) + z
                elif isinstance(k[x], list): tot[x] += k[x]
                else: tot[x] += k[x]
    if not tot: print("không có lượt"); return
    s = tot["song"]
    print(f"--- THÂN {'chế độ riêng (tap1)' if rieng else 'cặp 2 nick'}: {luot} lượt, {s} khung còn sống (giây >= 1), {time.time() - t0:.0f} s")
    print(f"  mũi tên thấy {100 * tot['mt'] / s:.2f} %; có vị trí thật (mũi tên / mũ gan) {100 * tot['dung'] / s:.2f} %; đoán hàng 1,5 {100 * tot['doan'] / s:.2f} %; MẤT DẤU {100 * tot['mat'] / s:.2f} % ({tot['mat']} khung)")
    print(f"  (ghi lúc chạy thật theo quyet_dinh: mất {100 * tot['ghi_mat'] / max(1, tot['ghi_mat'] + tot['ghi_co']):.2f} %)")
    if tot["mat"]:
        print(f"  mất dấu: có mũ đỏ thấy được {100 * tot['mu_co'] / tot['mat']:.0f} %; hàng lần thấy trước {tot['mat_hang']}; bọt nhốt quanh chân {100 * tot['mat_nhot'] / tot['mat']:.0f} %")
        ds_ = np.array(tot["mt_diem_mat"]); print(f"  điểm khớp mũi tên lúc mất dấu: trung vị {np.median(ds_):.2f}, p90 {np.percentile(ds_, 90):.2f} (ngưỡng nhận 0,93)")
    if tot["lech"]:
        L = np.array(tot["lech"]); d_ = np.abs(L)
        print(f"  lệch ô mũ so mũi tên ({len(L)} khung có đúng 1 mũ gần): dx TB {L[:, 0].mean():+.2f} dy TB {L[:, 1].mean():+.2f} ô; |dx| > 0,5: {100 * (d_[:, 0] > 0.5).mean():.1f} %, |dy| > 0,5: {100 * (d_[:, 1] > 0.5).mean():.1f} %, > 1 ô: {100 * ((d_[:, 0] > 1) | (d_[:, 1] > 1)).mean():.1f} %")
    print(f"  nhảy > 1,5 ô trong <= 0,2 s: {tot['nhay']} lần ({1000 * tot['nhay'] / max(1, tot['mt']):.2f} / 1000 khung)")


if __name__ == "__main__": main()
