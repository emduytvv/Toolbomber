"""do_co_che.py: ĐO cơ chế game từ các trận đã ghi (du_lieu/ghi/*/*.jpg + quyet_dinh.txt), không cần vào game.
    .venv/bin/python train/cong_cu/do_co_che.py [thư mục ghi ...]
- nổ sau: từ lúc THẤY bóng tới lúc ô đó thành nước (bóng thấy ngay lúc đặt -> gần đúng thời gian nổ; thấy muộn -> ngắn hơn)
- nước lâu: ô có nước liên tục bao lâu (từ khung đầu tới khung cuối)
- tầm: mỗi vụ nổ, tia dài bao nhiêu ô mỗi phía (bị tường / hộp chặn thì ngắn hơn: lấy số lớn)
- tốc độ đi: từ quyet_dinh.txt (vị trí ~20 lần/s), quãng đi thẳng 1 hướng >= 0,6 s -> ô/s
Ảnh ghi ~7 khung/s nên sai số thời gian ~0,15 s."""
import sys, os, glob, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # gốc train/ (chạy riêng file này)
import numpy as np, cv2
from chung import hang_so  # noqa: thêm ../cap vào sys.path
from chung.hang_so import GHI
from nhan_dien.nhin_ban import bong_va_nuoc, toi_o


def mot_tran(thu):
    anh = sorted(glob.glob(os.path.join(thu, "*.jpg")))
    bong = {}; nuoc = {}; no_sau = []; nuoc_lau = []; tam = []
    truoc_n = set()
    for p in anh:
        try: t = float(os.path.basename(p)[:-4])
        except ValueError: continue
        a = cv2.imread(p)
        if a is None: continue
        pp = toi_o(a); toi = (int(pp[0]), int(pp[1])) if pp else None
        b, n = bong_va_nuoc(a, toi, p=pp)
        for o in b:
            if o not in bong: bong[o] = [t, t]
            else: bong[o][1] = t
        for o in list(bong):
            if o in n:   # nổ
                t0, t1 = bong.pop(o)
                if t0 > 1.0: no_sau.append((t - t0, t1 - t0))
                # tầm: đếm ô nước liền theo 4 hướng
                d = []
                for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    k = 0
                    while (o[0] + dc * (k + 1), o[1] + dr * (k + 1)) in n: k += 1
                    d.append(k)
                tam.append(max(d))
            elif t - bong[o][1] > 0.5: bong.pop(o)
        for o in n:
            if o not in nuoc: nuoc[o] = [t, t]
            else: nuoc[o][1] = t
        for o in list(nuoc):
            if o not in n and t - nuoc[o][1] > 0.2:
                t0, t1 = nuoc.pop(o); nuoc_lau.append(t1 - t0)
    return no_sau, nuoc_lau, tam


def toc_do(thu):
    f = os.path.join(thu, "quyet_dinh.txt")
    if not os.path.exists(f): return []
    rec = [json.loads(s) for s in open(f) if s.startswith("{") and '"toi"' in s]
    rec = [r for r in rec if not r.get("doan")]
    v = []
    i = 0
    while i < len(rec):   # đoạn liên tục mà vị trí đi đều 1 trục
        j = i
        while j + 1 < len(rec) and rec[j + 1]["t"] - rec[j]["t"] < 0.15: j += 1
        for k in range(i, j + 1):
            for l in range(k + 1, j + 1):
                dt = rec[l]["t"] - rec[k]["t"]
                if dt < 0.6: continue
                if dt > 0.9: break
                dx = rec[l]["toi"][0] - rec[k]["toi"][0]; dy = rec[l]["toi"][1] - rec[k]["toi"][1]
                if min(abs(dx), abs(dy)) < 0.1 and max(abs(dx), abs(dy)) > 0.8: v.append(max(abs(dx), abs(dy)) / dt)
                break
        i = j + 1
    return v


if __name__ == "__main__":
    ds = sys.argv[1:] or sorted(glob.glob(os.path.join(GHI, "*")))
    NS, NL, TA, V = [], [], [], []
    for thu in ds:
        a, b, c = mot_tran(thu); NS += a; NL += b; TA += c; V += toc_do(thu)
    pc = lambda x, q: np.percentile(x, q).round(2) if len(x) else "-"
    ns = [x[0] for x in NS]
    print(f"nổ sau (thấy -> nước), {len(ns)} bóng: 50% {pc(ns, 50)}  90% {pc(ns, 90)}  99% {pc(ns, 99)}  max {max(ns) if ns else '-'}")
    print(f"nước lâu, {len(NL)} ô: 10% {pc(NL, 10)}  50% {pc(NL, 50)}  90% {pc(NL, 90)}  max {max(NL) if NL else '-'}")
    import collections
    print(f"tầm (ô dài nhất / vụ nổ), {len(TA)} vụ:", sorted(collections.Counter(TA).items()))
    print(f"tốc độ đi (ô/s), {len(V)} đoạn: 10% {pc(V, 10)}  50% {pc(V, 50)}  90% {pc(V, 90)}  -> 1 ô ~ {1 / np.median(V):.2f} s" if V else "tốc độ: chưa có")
