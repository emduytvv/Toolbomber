"""Kiểm offline việc nhận ô của mình (b2k.me) trên ảnh log/ (15/12/2026). Không gửi phím, không chụp game.

  python kiem_me.py so [THU_MUC...]      so me() mới (nền khu spawn) với băng đô cũ trên các khung đứng yên
  python kiem_me.py spawn [THU_MUC...]   ô spawn mỗi trận (khung 1,0-3,2 s) theo cách mới và cách cũ
  python kiem_me.py dong THU_MUC T1 T2   dòng thời gian từng khung: mới / cũ
  python kiem_me.py nen                  dựng lại ảnh nền khu spawn (mau_nen_spawn*.png) từ ảnh log/
THU_MUC: tên thư mục trong log/ (vd 20261215_051308), có thể dùng mẫu glob; bỏ trống = mọi thư mục.
Băng đô chỉ đúng với nick có băng đô (nick 1), nên "so" chỉ có ý nghĩa trên log 14/12 và 15/12 trước 05:00.
"""
import sys, os, glob, collections
import cv2, numpy as np
import b2k

D = os.path.dirname(os.path.abspath(__file__))
LOG = f"{D}/log"


def dirs(args):
    pats = args or ["2026*_*"]
    return sorted({d for p in pats for d in glob.glob(f"{LOG}/{p}") if os.path.isdir(d)})


def frames(d, lo, hi, step=1):
    fs = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
    return [(float(f[:-4]), f"{d}/{f}") for f in fs if lo <= float(f[:-4]) <= hi][::step]


def cell(p): return p and b2k.cell_of(p[0], p[1])


def so(args):
    """Khung mà băng đô cũ thấy cùng ô 2 lần liền (đứng yên) trong khu spawn: mới có ra cùng ô không."""
    cnt = collections.Counter(); sai = []
    for d in dirs(args):
        prev = None
        for t, f in frames(d, 1.0, 40, 3):
            a = cv2.imread(f); p = b2k.me_bang_do(a, src=True)
            old = cell(p) if p and p[2] == "bang_do" else None
            still = old is not None and old == prev; prev = old
            if not still or old[0] > 1 or old[1] > 3: continue
            new = cell(b2k.me_nen(a))
            k = "None" if new is None else "đúng" if new == old else "SAI"
            cnt[k] += 1
            if k == "SAI": sai.append(f"{os.path.basename(d)}/{os.path.basename(f)}: cũ {old} mới {new}")
    print(dict(cnt), "(None = đang nổ nước trong khu / màn khác)")
    for s in sai[:30]: print("  ", s)


def spawn(args):
    for d in dirs(args):
        nw = collections.Counter(); seen = {"bang_do": collections.Counter(), "mui_ten": collections.Counter()}
        fs = frames(d, 1.0, 3.2, 2)
        if len(fs) < 5: continue
        for t, f in fs:
            a = cv2.imread(f)
            c = cell(b2k.me_nen(a))
            if c: nw[c] += 1
            p = b2k.me_bang_do(a, src=True); c = cell(p)
            if c and c[0] <= 1 and c[1] <= 3: seen[p[2]][c] += 1
        v = seen["bang_do"] if sum(seen["bang_do"].values()) >= 5 else seen["mui_ten"]
        old = v.most_common(1)[0][0] if v and v.most_common(1)[0][1] >= 5 else None
        new = nw.most_common(1)[0][0] if nw and nw.most_common(1)[0][1] >= 5 else None
        print(f"{os.path.basename(d)}: mới {new}  cũ {old}{'' if new == old else '   <- khác'}")


def dong(args):
    d = dirs(args[:1])[0]; out = []
    for t, f in frames(d, float(args[1]), float(args[2])):
        a = cv2.imread(f); p = b2k.me_bang_do(a, src=True)
        out.append(f"{t:.2f}:{cell(b2k.me(a))}/{cell(p)}{p and p[2][0] or ''}")
    print("  ".join(out))


def nen(args):
    """Trung vị khu a[30:240, 0:140] của nhiều trận: người mỗi trận spawn một ô khác nhau nên trung vị là nền trống.
    Sáng: khung 3,0-3,2 s (hết đếm ngược, chưa đi). Tối: khung 1,2-2,4 s (đếm ngược)."""
    for lo, hi, step, name in ((3.0, 3.2, 3, "mau_nen_spawn.png"), (1.2, 2.4, 6, "mau_nen_spawn_toi.png")):
        st = [a[30:240, 0:140] for d in dirs(args) for t, f in frames(d, lo, hi, step)
              for a in [cv2.imread(f)] if a is not None and a.shape[:2] == (632, 800)]
        cv2.imwrite(f"{D}/{name}", np.median(np.stack(st), axis=0).astype(np.uint8))
        print(name, len(st), "khung")


if __name__ == "__main__":
    {"so": so, "spawn": spawn, "dong": dong, "nen": nen}[sys.argv[1]](sys.argv[2:])
