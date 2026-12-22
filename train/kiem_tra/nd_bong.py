"""nd_bong.py: BỘ CHUẨN nhận diện BÓNG (ca khó) cho nhan_dien/nhin_ban.bong_va_nuoc (16/12/2026). Chạy sau mỗi lần sửa phần bóng / tia.

    .venv/bin/python train/kiem_tra/nd_bong.py              # chấm, in bảng theo loại ca + so mốc (nd_bong/moc.json)
    .venv/bin/python train/kiem_tra/nd_bong.py -v           # in thêm từng ca sai
    .venv/bin/python train/kiem_tra/nd_bong.py --luu-moc    # lưu kết quả hiện tại làm mốc
    .venv/bin/python train/kiem_tra/nd_bong.py --tao KHUNG.json [--n 8]   # DỰNG LẠI bộ ảnh từ nhãn khung (nd_bong_kho.py do --khung)

Nhãn KHÔNG ghi tay: dựng từ "sự thật" hai màn + vụ nổ (kiem_tra/nd_bong_do.py): bong = bóng thật đang sống có điểm xanh / lego ở ô,
bong_an = bóng thật bị che kín (< 40 điểm xanh: không tính sót, chỉ đếm), mo = không chắc (không tính thừa). the = ô của ca khó:
  sot:<tiêu chí>:<che>  bóng thật mà bản cũ (trước 16/12 chiều) bỏ sót ở khung này (tiêu chí trượt: R_cao, trang, it_diem, e5, lego_yeu, loc_khac)
  lego / mep / gan_nuoc / che_thay:<che>  bóng thật bản cũ thấy (giữ: không được mất)
  thua  ô bản cũ báo bóng mà không phải bóng · khong_do_vat  ô có >= 100 điểm xanh (đồ rơi, cờ, tia...) mà không phải bóng (không được báo)
Ảnh: nd_bong/anh/*.png (khung gốc 800x632 PNG, không JPG). toi / bb lấy từ quyet_dinh lúc ghi (như nao gọi bong_va_nuoc)."""
import sys, os, json, shutil, random
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
import cv2, numpy as np
from chung import hang_so  # noqa
from chung.hang_so import GHI
TH = os.path.join(K, "nd_bong")


def tao(f, n):
    import nd_bong_kho as kho
    kh = json.load(open(f))
    nhom = {}
    for x in kh:
        for o, v in x["the"].items():
            g = v.split(":")[0] + (":" + v.split(":")[1] if v.startswith(("sot", "che_thay")) else "")
            nhom.setdefault(g, []).append(x)
    rd = random.Random(16); chon = {}
    for g, ds in sorted(nhom.items()):
        rd.shuffle(ds); lay = 0; dung = set()
        for x in ds:
            k = (x["d"], int(x["t"] // 5))   # mỗi trận × 5 s một khung, tránh khung gần trùng
            if k in dung or (x["d"], x["t"]) in chon: continue
            dung.add(k); chon[(x["d"], x["t"])] = x; lay += 1
            if lay >= n: break
    os.makedirs(os.path.join(TH, "anh"), exist_ok=True)
    nhan = {"_cach_ghi": __doc__.split("Nhãn", 1)[1].split("Ảnh:")[0].strip()}
    for (d, t), x in sorted(chon.items()):
        src = os.path.join(GHI, d, f"{t:07.2f}.png")
        if not os.path.exists(src): continue
        qd = kho.doc_qd(os.path.join(GHI, d)).get(round(t, 2)) or {}
        ten = f"{d[:15]}_{d.split('_')[2]}_{t:07.2f}.png"
        shutil.copyfile(src, os.path.join(TH, "anh", ten))
        nhan[ten] = {"bong": x["bong"], "bong_an": x["bong_an"], "mo": x["mo"], "the": x["the"],
                     "toi": qd.get("toi"), "bb": qd.get("bb", 0), "nguon": f"{d}/{t:07.2f}.png"}
    json.dump(nhan, open(os.path.join(TH, "nhan.json"), "w"), ensure_ascii=False, indent=0)
    print(f"bộ chuẩn: {len(nhan) - 1} khung -> {TH}")


def cham(v=False):
    from nhan_dien.nhin_ban import bong_va_nuoc
    nhan = json.load(open(os.path.join(TH, "nhan.json")))
    tong = {}
    def dem(k, ok): tong.setdefault(k, [0, 0]); tong[k][0 if ok else 1] += 1
    for ten, x in nhan.items():
        if ten.startswith("_"): continue
        a = cv2.imread(os.path.join(TH, "anh", ten))
        if a is None: print("thiếu", ten); continue
        p = tuple(x["toi"]) if x.get("toi") else None
        toi = (int(p[0]), int(p[1])) if p else None
        b, w = bong_va_nuoc(a, toi, bo_toi=(x.get("bb") or 0) > 0.30, p=p)
        B = set(map(tuple, b)); nghi = set(map(tuple, getattr(b, "nghi", ())))
        that = set(map(tuple, x["bong"])); an = set(map(tuple, x["bong_an"])); mo = set(map(tuple, x["mo"]))
        loi = []
        for o in that:
            dem("bong (mọi bóng thật thấy được)", o in B)
            if o not in B: loi.append(f"sót {o}"); dem("bóng sót mà có đánh dấu .nghi", o in nghi)
        thua = B - that - an - mo
        tong.setdefault("thừa (ô báo bóng sai)", [0, 0]); tong["thừa (ô báo bóng sai)"][1] += len(thua)
        if thua: loi.append(f"thừa {sorted(thua)}")
        tong.setdefault("bong_an (che kín, chỉ đếm)", [0, 0]); tong["bong_an (che kín, chỉ đếm)"][0] += len(an)
        for k, the in x["the"].items():
            o = tuple(map(int, k.split(",")))
            g = the.split(":")[0] + (":" + the.split(":")[1] if the.startswith(("sot", "che_thay")) else "")
            if g in ("thua", "khong_do_vat"): dem(g + " (không được báo)", o not in B)
            else: dem(g, o in B)
        if v and loi: print(f"{ten}: " + "; ".join(loi))
    return tong


def in_bang(tong, moc):
    print("| loại ca | đúng | sai | tỉ lệ đúng | so mốc |\n|---|---|---|---|---|")
    for k in sorted(tong):
        d, s = tong[k]; m = moc.get(k) if moc else None
        so = "" if m is None else ("=" if [d, s] == m else ("TỆ ĐI" if s > m[1] or d < m[0] else "tốt lên")) + f" ({m[0]}/{m[1]})"
        print(f"| {k} | {d} | {s} | {d / max(1, d + s):.0%} | {so} |")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--tao" in a:
        tao(a[a.index("--tao") + 1], int(a[a.index("--n") + 1]) if "--n" in a else 8); sys.exit()
    tong = cham("-v" in a)
    f = os.path.join(TH, "moc.json")
    moc = json.load(open(f)) if os.path.exists(f) else None
    in_bang(tong, moc)
    if "--luu-moc" in a: json.dump(tong, open(f, "w"), ensure_ascii=False); print("đã lưu mốc", f)
