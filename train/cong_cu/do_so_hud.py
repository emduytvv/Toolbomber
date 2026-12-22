"""do_so_hud.py (16/12/2026): đo độ đọc SỐ xN thanh vật phẩm (ô 1–6) của `nhan_dien/nhin_hud.so_o` / `doc_so_khien` trên ảnh PNG kho `du_lieu/ghi`.
Chỉ ĐỌC ảnh, không bấm gì. JPG bỏ qua (nén làm nhoè số).
  nice .venv/bin/python train/cong_cu/do_so_hud.py [--tu 20261216_1303] [--buoc 3] [--luot 4] [--json ra.json] [--kiem N]
Mỗi lượt: chỉ lấy khung PNG 800x632 có thanh vật phẩm kiểu mới (ô 5 icon xanh lá = Khiên tự động); mỗi ô đọc `so_o`.
Chỉ số: % đọc được (khác None); % 'nhiễu' = khung mà số khác cả trung vị 2 khung kề trước và 2 khung kề sau (số thật chỉ đổi 1 lần, đơn điệu giảm);
% đơn điệu = khung không tăng so với khung đọc được trước; ô 5/6: số lần giảm (= khiên tự bật) mỗi lượt.
--kiem N: ghi ảnh ghép N cụm cắt ngẫu nhiên (ô + số đọc) ra thư mục tạm để người xem tự kiểm."""
import os, sys, glob, json, argparse, random
import numpy as np
import cv2
cv2.setNumThreads(1)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from nhan_dien import nhin_hud as H
from multiprocessing import Pool

GHI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "du_lieu", "ghi")


def kieu_moi(a):
    """ô 5 có icon xanh lá (Khiên tự động) -> bố cục mới."""
    v = a[590:615, 405:435].astype(np.int16)
    return int(((v[..., 1] > v[..., 2] + 30) & (v[..., 1] > v[..., 0] + 30)).sum()) > 40


def xu_ly(args):
    run, buoc = args
    d = os.path.join(GHI, run)
    try:
        fs = sorted(glob.glob(d + "/0*.png"))[::buoc]
    except OSError:
        return run, None
    out = []
    for f in fs:
        try:
            a = cv2.imread(f)
        except Exception:
            a = None
        if a is None or a.shape[:2] != (632, 800): continue
        if not kieu_moi(a): continue
        out.append((float(os.path.basename(f)[:-4]), [H.so_o(a, i) for i in range(1, 7)]))
    return run, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tu", default="20261216_1303"); ap.add_argument("--buoc", type=int, default=3)
    ap.add_argument("--luot", type=int, default=4); ap.add_argument("--json"); ap.add_argument("--kiem", type=int, default=0)
    ar = ap.parse_args()
    runs = sorted(r for r in os.listdir(GHI) if r >= ar.tu and "tap_boss" in r)
    res = {}
    with Pool(min(4, ar.luot)) as p:
        for run, out in p.imap_unordered(xu_ly, [(r, ar.buoc) for r in runs]):
            if out: res[run] = out
            print(run, "bo qua (loi I/O)" if out is None else len(out), flush=True)
    if ar.json: json.dump(res, open(ar.json, "w"))
    tong(res)
    if ar.kiem: kiem(res, ar.kiem)


def tong(res):
    N = [0] * 6; DOC = [0] * 6; NHIEU = [0] * 6; TANG = [0] * 6; CAN = [0] * 6
    roi = {5: [], 6: []}
    for run, seq in res.items():
        for i in range(6):
            v = [s[i] for _, s in seq]
            last = None
            for k, x in enumerate(v):
                N[i] += 1
                if x is None: continue
                DOC[i] += 1
                if last is not None and x > last: TANG[i] += 1
                last = x
                nb = [y for y in v[max(0, k - 2):k] + v[k + 1:k + 3] if y is not None]
                if len(nb) >= 3:
                    CAN[i] += 1
                    if x != sorted(nb)[len(nb) // 2]: NHIEU[i] += 1
            # lần giảm ổn định: số đổi sau khi lọc trung vị 5 khung
            m = [x for x in v if x is not None]
            if i in (4, 5) and len(m) >= 5:
                f = [sorted(m[max(0, k - 2):k + 3])[len(m[max(0, k - 2):k + 3]) // 2] for k in range(len(m))]
                roi[i + 1].append(sum(1 for a, b in zip(f, f[1:]) if b < a))
    print("\nlượt:", len(res), " khung:", N[0])
    for i in range(6):
        print(f"ô {i+1}: đọc được {100*DOC[i]/max(1,N[i]):.1f}% ({DOC[i]}/{N[i]}), nhiễu {100*NHIEU[i]/max(1,CAN[i]):.2f}% ({NHIEU[i]}/{CAN[i]}), tăng bất thường {100*TANG[i]/max(1,DOC[i]):.2f}% ({TANG[i]})")
    for o, l in roi.items():
        if l: print(f"ô {o}: số lần giảm/lượt (sau lọc trung vị): trung bình {np.mean(l):.2f}, phân bố {np.bincount(l).tolist()}")


def kiem(res, n):
    random.seed(7)
    cand = [(r, t, s) for r, seq in res.items() for t, s in seq]
    pick = random.sample(cand, min(n, len(cand)))
    tiles = []
    for r, t, s in pick:
        f = os.path.join(GHI, r, f"{t:07.2f}.png")
        a = cv2.imread(f)
        if a is None: continue
        v = cv2.resize(a[585:632, 230:490], None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST)
        v = cv2.copyMakeBorder(v, 0, 18, 0, 0, cv2.BORDER_CONSTANT, value=(40, 40, 40))
        cv2.putText(v, " ".join("-" if x is None else str(x) for x in s) + f"  {r[9:15]} {t:.0f}s", (4, v.shape[0] - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
        tiles.append(v)
    out = os.environ.get("KIEM_RA", "/tmp/kiem_so_hud")
    os.makedirs(out, exist_ok=True)
    for k in range(0, len(tiles), 10):
        cv2.imwrite(f"{out}/kiem_{k//10}.png", np.vstack(tiles[k:k + 10]))
    print("ảnh kiểm:", out, len(tiles))


if __name__ == "__main__":
    main()
