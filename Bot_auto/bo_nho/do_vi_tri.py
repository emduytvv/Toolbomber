"""Dò chỗ nhớ khớp với vị trí nhân vật mình (CHỈ ĐỌC). Chạy SONG SONG với bot đang đánh (train/chay.py tap1): bot ghi vị trí
nhìn từ ảnh (p = [a, b] số thực theo ô) vào du_lieu/ghi/<trận>/lenh.jsonl; script này lấy mẫu bộ nhớ, rồi tìm chỗ có giá trị
tương quan ~1 với p[0] / p[1] (kiểu i32, f32, i16).

    Bot_auto/bo_nho/do_vi_tri.py PID [--mau 40] [--ten vi_tri]
Kết quả: in bảng + lưu Bot_auto/bo_nho/do/<ten>_mau.npz (địa chỉ, giá trị từng mẫu, giờ, vị trí).
"""
import glob, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bo_nho import BoNho, doc_lai, THU_MUC

GHI = os.path.expanduser("~/BomberTool/train/du_lieu/ghi")


def log(*a): print(time.strftime("%H:%M:%S"), *a, flush=True)


def tran_moi(t_bat_dau):
    """thư mục trận mới nhất tạo sau t_bat_dau có dòng khung"""
    for d in sorted(glob.glob(os.path.join(GHI, "*")), key=os.path.getmtime, reverse=True)[:5]:
        f = os.path.join(d, "lenh.jsonl")
        if os.path.exists(f) and os.path.getctime(d) > t_bat_dau - 5 and os.path.getsize(f) > 2000: return f
    return None


def doc_khung(f):
    """[(giờ wall, p0, p1)] từ lenh.jsonl"""
    out, wall0 = [], None
    for s in open(f):
        try: d = json.loads(s)
        except ValueError: continue
        if d.get("loai") == "dau": wall0 = d["wall0"]
        elif d.get("loai") == "khung" and d.get("p") and wall0 and not d.get("mat_dau"):
            out.append((wall0 + d["tc1"], d["p"][0], d["p"][1]))
    return np.array(out) if out else np.zeros((0, 3))


def chup_tat_ca(bn):
    """{địa chỉ khối: mảng uint32} của mọi vùng ghi được"""
    kq = {}
    for a, n, p in bn.vung(chi_ghi=True):
        for x, b in bn.doc_vung(a, n):
            m = len(b) // 4 * 4
            kq[x] = np.frombuffer(b[:m], dtype=np.uint32).copy()
    return kq


def main(a):
    pid = int(a[0])
    so_mau = int(a[a.index("--mau") + 1]) if "--mau" in a else 40
    ten = a[a.index("--ten") + 1] if "--ten" in a else "vi_tri"
    bn = BoNho(pid)
    t0 = time.time()
    log("chờ trận mới (bot ghi lenh.jsonl)...")
    f = None
    while f is None:
        f = tran_moi(t0); time.sleep(1)
    log("trận:", f)
    time.sleep(1.0)
    s0 = chup_tat_ca(bn); log(f"chụp 0: {sum(len(v) for v in s0.values()) * 4 / 1e6:.0f} MB")
    time.sleep(1.5)
    s1 = chup_tat_ca(bn)
    ds = []
    for x, v0 in s0.items():
        v1 = s1.get(x)
        if v1 is None or len(v1) != len(v0): continue
        idx = np.nonzero(v0 != v1)[0]
        if len(idx): ds.append(np.uint64(x) + idx.astype(np.uint64) * np.uint64(4))
    dc = np.concatenate(ds) if ds else np.zeros(0, np.uint64)
    del s0, s1
    log(f"chỗ đổi sau 1,5 s: {len(dc)}")
    gio, gt = [], []
    for k in range(so_mau):
        t = time.time()
        v, ok = doc_lai(bn, dc, "u32")
        v[~ok] = 0
        gio.append((t + time.time()) / 2); gt.append(v)
        if k % 5 == 0: log(f"mẫu {k + 1}/{so_mau} ({time.time() - t:.2f} s)")
        time.sleep(max(0, 0.8 - (time.time() - t)))
    gt = np.stack(gt)  # mẫu × chỗ
    gio = np.array(gio)
    kh = doc_khung(f)
    if len(kh) < 10: log("lenh.jsonl quá ít khung"); return
    # vị trí lúc lấy mẫu: khung gần nhất (bỏ mẫu cách khung > 0,3 s)
    j = np.clip(np.searchsorted(kh[:, 0], gio), 1, len(kh) - 1)
    j = np.where(np.abs(kh[j - 1, 0] - gio) < np.abs(kh[j, 0] - gio), j - 1, j)
    hop = np.abs(kh[j, 0] - gio) < 0.3
    P = kh[j][:, 1:3]
    os.makedirs(THU_MUC, exist_ok=True)
    np.savez_compressed(os.path.join(THU_MUC, f"{ten}_mau.npz"), dc=dc, gt=gt, gio=gio, P=P, hop=hop)
    log(f"mẫu hợp lệ {int(hop.sum())}/{len(gio)}; vị trí p0 {P[hop, 0].min():.1f}..{P[hop, 0].max():.1f}, p1 {P[hop, 1].min():.1f}..{P[hop, 1].max():.1f}")
    phan_tich(dc, gt[hop], P[hop])


def phan_tich(dc, gt, P):
    for kieu, X in (("i32", gt.view(np.int32).astype(np.float64)), ("f32", gt.view(np.float32).astype(np.float64)),
                    ("i16lo", (gt & 0xFFFF).astype(np.int16).astype(np.float64))):
        X = np.where(np.isfinite(X), X, 0); X = np.where(np.abs(X) < 1e7, X, 0)
        Xc = X - X.mean(0); sx = np.sqrt((Xc ** 2).sum(0))
        for truc in (0, 1):
            y = P[:, truc] - P[:, truc].mean(); sy = np.sqrt((y ** 2).sum())
            if sy == 0: continue
            r = (Xc * y[:, None]).sum(0) / np.where(sx > 0, sx * sy, np.inf)
            top = np.argsort(-np.abs(r))[:12]
            print(f"--- {kieu} ~ p{truc}")
            for i in top:
                if abs(r[i]) < 0.9: break
                k, b = np.polyfit(P[:, truc], X[:, i], 1)
                print(f"  {int(dc[i]):x}  r={r[i]:+.4f}  giá trị ≈ {k:.3f}·p{truc} + {b:.2f}  (mẫu: {X[:4, i].round(2).tolist()})")


if __name__ == "__main__":
    main(sys.argv[1:])
