"""do_ban_do.py: bố cục Thuyền chiến 15 lúc đầu trận (khoi() khung 1,4–2,6 s, bỏ ô quanh người, bỏ phiếu qua các trận). Chỉ đọc ảnh ghi. Ghi vote.npy / n.npy ở thư mục hiện tại."""
import sys, os, glob, json
sys.path.insert(0, "/Users/mai.ngx/BomberTool/train")
import numpy as np, cv2
from chung import hang_so
from nhan_dien.nhin_ban import khoi, cac_mu, ke_dich, toi_o
G = "/Users/mai.ngx/BomberTool/train/du_lieu/ghi"
bad = {"113341", "114428", "114550", "114644", "114914"}
vote = np.zeros((13, 15)); n = np.zeros((13, 15)); loai = np.zeros((13, 15, 2))
for d in sorted(glob.glob(G + "/*_tap_boss")):
    if any(b in d for b in bad): continue
    anh = sorted(glob.glob(d + "/*.jpg") + glob.glob(d + "/*.png"))
    for p in anh:
        t = float(os.path.basename(p)[:-4])
        if not (1.4 <= t <= 2.6): continue
        a = cv2.imread(p); k = khoi(a)
        ng = [q for q in cac_mu(a)] + [(c + .5, r + .5) for c, r in ke_dich(a)]
        q = toi_o(a)
        if q: ng.append(q)
        m = a[70:590, 20:620].astype(np.float32).reshape(13, 40, 15, 40, 3)[:, 30:37, :, 4:14].mean(axis=(1, 3))
        for r in range(13):
            for c in range(15):
                if any(abs(c + .5 - x) < 1.3 and -1.6 < r + .5 - y < 1.3 for x, y in ng): continue
                vote[r, c] += k[r, c]; n[r, c] += 1
                if k[r, c]:
                    R = m[r, c, 2]; loai[r, c, 0 if R >= 115 else 1] += 1
f = vote / np.maximum(n, 1)
for r in range(13): print(" ".join(f"{f[r,c]:.1f}" if n[r,c] else " -- " for c in range(15)))
print()
for r in range(13): print("".join(("?" if n[r,c]==0 else ("V" if loai[r,c,0]>=loai[r,c,1] else "X") if f[r,c]>0.5 else ".") for c in range(15)))
np.save("vote.npy", f); np.save("n.npy", n)
