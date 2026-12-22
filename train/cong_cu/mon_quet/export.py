import os, sys, glob, shutil, pickle
import cv2, numpy as np
GHI = os.path.expanduser("~/BomberTool/train/du_lieu/ghi")
MAU = os.path.expanduser("~/BomberTool/train/mau")
OUT = os.path.expanduser("~/BomberTool/train/du_lieu/mon_chua_ro/nhom_tho")  # nhom tho (tu dong); phan_loai.py dat ten thanh loai/
MIN = int(sys.argv[1]) if len(sys.argv) > 1 else 3
d = pickle.load(open(os.path.expanduser("~/BomberTool/train/du_lieu/mon_trich/nhom.pkl"), "rb"))
ung, G = d["ung"], d["nhom"]
KN = {}
for k in ("bom", "nuoc", "giay"):
    t = cv2.imread(f"{MAU}/do_{k}.png"); m = cv2.imread(f"{MAU}/do_{k}_m.png", 0)
    if t is not None and m is not None: KN[k] = (t, m)
def khop(a):
    o = {}
    for k, (t, m) in KN.items():
        r = np.nan_to_num(cv2.matchTemplate(a, t, cv2.TM_CCOEFF_NORMED, mask=m), nan=0, posinf=0, neginf=0)
        o[k] = round(float(r.max()), 2)
    return o
def khung(nm, t):
    for ext in ("png", "jpg"):
        p = f"{GHI}/{nm}/{t:07.2f}.{ext}"
        if os.path.exists(p): return p
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
top = ["# Nhóm vật thể chưa nhận ra (sau khi thùng vỡ)", "",
       "Mỗi nhóm = các ảnh cắt giống nhau (tương quan >= %.2f, căn theo tâm vật) ở ô thùng vừa vỡ, lấy 2 s sau khi vỡ, vật nằm yên (cùng hình ở 0,9 s và 2 s). "
       "Ảnh cắt = ô + vùng phía trên ô (vật nổi cao hơn ô). Nhóm gồm cả thứ KHÔNG phải món (bóng đã đặt, nước, người, thú, hiệu ứng): ghi `khong_phai_mon` nếu vậy. "
       "`Khớp mẫu cũ` = điểm do_bom / do_nuoc / do_giay (>= 0,8 là món đã có mẫu).\n" % d["th"],
       "| nhóm | số lần | số lượt | ví dụ (trận / giây / ô cột,hàng) | khớp mẫu cũ |", "|---|---|---|---|---|"]
n = 0
for g in G:
    if len(g) < MIN: break
    n += 1; dd = f"{OUT}/nhom_{n}"; os.makedirs(dd)
    step = max(1, len(g) // 8); pick = [g[i] for i in range(0, len(g), step)][:8]
    ims = [cv2.resize(ung[i]["img"], None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST) for i in pick]
    ims += [np.zeros_like(ims[0])] * (8 - len(ims))
    cv2.imwrite(f"{dd}/mau_phong_to.png", np.vstack([np.hstack(ims[:4]), np.hstack(ims[4:8])]))
    u = ung[g[0]]; c, r = u["o"]; kf = khung(u["run"], u["t2"])
    if kf:
        a = cv2.imread(kf); x, y = 20 + 40 * c, 70 + 40 * r
        cv2.rectangle(a, (x - 2, y - 2), (x + 42, y + 42), (0, 0, 255), 2)
        cv2.imwrite(f"{dd}/khung_{u['run']}_{u['t2']:.2f}_o{c}_{r}.jpg", a, [cv2.IMWRITE_JPEG_QUALITY, 88])
    kn = {}
    for i in g[:6]:
        for k, v in khop(ung[i]["img"]).items(): kn[k] = max(kn.get(k, 0), v)
    kn_s = ", ".join(f"{k} {v}" for k, v in kn.items()); runs = len({ung[i]["run"] for i in g})
    vd = [f"{ung[i]['run']} / vỡ {ung[i]['tb']:.2f} s (ảnh {ung[i]['t2']:.2f} s) / ({ung[i]['o'][0]},{ung[i]['o'][1]})" for i in g[:8]]
    top.append(f"| {n} | {len(g)} | {runs} | {vd[0]} | {kn_s} |")
    open(f"{dd}/danh_sach.md", "w").write(f"# nhóm {n}\n\nSố lần gặp: {len(g)} trong {runs} lượt.\nKhớp mẫu cũ: {kn_s}\nẢnh: `mau_phong_to.png` (8 ví dụ, phóng 4x, 2 hàng x 4), `khung_*.jpg` (toàn khung ví dụ 1, ô đỏ).\n\nVí dụ:\n" + "\n".join("- " + x for x in vd) + "\n")
open(f"{OUT}/danh_sach.md", "w").write("\n".join(top) + f"\n\nTổng nhóm >= {MIN}: {n}. Ca lẻ (nhóm < {MIN}): {sum(len(g) for g in G if len(g) < MIN)}. Tổng ứng viên: {len(ung)}.\n")
print("xuat", n)
