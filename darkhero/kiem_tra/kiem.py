"""kiem.py: chấm phần NHÌN (nhin_ban.py) trên bộ ảnh có đáp án kiem_tra/anh + nhan.json. Chạy sau MỖI lần sửa nhin_ban.

    .venv/bin/python darkhero/kiem_tra/kiem.py            # in bảng + so với mốc (moc.json): tốt lên / tệ đi
    .venv/bin/python darkhero/kiem_tra/kiem.py -v         # in thêm lỗi từng ảnh
    .venv/bin/python darkhero/kiem_tra/kiem.py --luu-moc  # lưu kết quả hiện tại làm mốc mới (khi đã chắc tốt hơn)

Đếm: dung (đúng), thua (báo thừa), sot (bỏ sót). bong: đúng ô. nuoc: ô chắc chắn (*_mo không tính). dich: lệch ≤ 1 ô.
toi: ô mũi tên đúng (đáp án null / khuất thì không thấy cũng là đúng). mu: dò mũ không được bắt nhầm người khác."""
import sys, os, json
import cv2
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
import hang_so  # noqa
from nhin_ban import toi_o, toi_o_mu, bong_va_nuoc, ke_dich, bong_bong_xy


def mo_rong(ds):
    s = set()
    for x in ds or []:
        if isinstance(x, str):
            k, rest = x.split(":"); a, b = map(int, rest.split("-"))
            for i in range(a, b + 1): s.add((i, int(k[1:])) if k[0] == "r" else (int(k[1:]), i))
        else: s.add(tuple(x))
    return s


def nhin(a):
    """giống nao.NaoNe.buoc (không có lịch sử khung trước)"""
    p = toi_o(a)
    toi = (int(p[0]), int(p[1])) if p else None
    bb = bong_bong_xy(a, 20 + 40 * p[0], 70 + 40 * p[1]) if p else 0.0
    bong, nuoc = bong_va_nuoc(a, toi, bo_toi=bb > 0.30, p=p)
    dich = [d for d in ke_dich(a, p) if toi is None or abs(d[0] - toi[0]) + abs(d[1] - toi[1]) > 1]
    return {"toi": toi, "mu": None, "bb": bb, "bong": set(bong), "nuoc": set(nuoc), "dich": dich}


def cham(nhan, verbose=False):
    tong = {k: [0, 0, 0] for k in ("toi", "mu", "nhot", "bong", "nuoc", "dich")}
    for ten, n in nhan.items():
        if ten.startswith("_"): continue
        a = cv2.imread(os.path.join(K, "anh", ten))
        if a is None: print("thiếu ảnh", ten); continue
        r = nhin(a); loi = []
        dap = tuple(n["toi"]) if n.get("toi") else None
        # vị trí mình
        if dap is None or n.get("khuat"):
            ok = r["toi"] is None or r["toi"] == dap
        else: ok = r["toi"] == dap
        tong["toi"][0 if ok else 1] += 1
        if not ok: loi.append(f"toi {r['toi']} ≠ {dap}")
        m = toi_o_mu(a, gan=(dap[0] + 0.5, dap[1] + 0.5)) if dap else None   # như nao: chỉ mũ gần chỗ cũ
        mo = (int(m[0]), int(m[1])) if m else None
        ok = (mo is None) if dap is None else (mo is None or abs(mo[0] - dap[0]) + abs(mo[1] - dap[1]) <= 1)
        tong["mu"][0 if ok else 1] += 1
        if not ok: loi.append(f"mũ bắt nhầm {mo}")
        if dap and r["toi"] == dap:
            ok = (r["bb"] > 0.30) == bool(n.get("nhot"))
            tong["nhot"][0 if ok else 1] += 1
            if not ok: loi.append(f"nhốt {r['bb']:.2f} (đáp án {bool(n.get('nhot'))})")
        # bóng
        B, Bm = mo_rong(n.get("bong")), mo_rong(n.get("bong_mo"))
        d, th, so = r["bong"] & B, r["bong"] - B - Bm, B - r["bong"]
        for i, x in enumerate((d, th, so)): tong["bong"][i] += len(x)
        if th: loi.append(f"bóng thừa {sorted(th)}")
        if so: loi.append(f"bóng sót {sorted(so)}")
        # nước
        W, Wm = mo_rong(n.get("nuoc")), mo_rong(n.get("nuoc_mo"))
        d, th, so = r["nuoc"] & W, r["nuoc"] - W - Wm - B - Bm, W - r["nuoc"]
        for i, x in enumerate((d, th, so)): tong["nuoc"][i] += len(x)
        if th: loi.append(f"nước thừa {sorted(th)}")
        if so: loi.append(f"nước sót {sorted(so)}")
        # máy
        E, Em = list(mo_rong(n.get("dich"))), mo_rong(n.get("dich_mo"))
        gan = lambda o, q: abs(o[0] - q[0]) <= 1 and abs(o[1] - q[1]) <= 1
        dung = [e for e in E if any(gan(e, q) for q in r["dich"])]
        thua = [q for q in r["dich"] if not any(gan(e, q) for e in E) and not any(gan(e, q) for e in Em)]
        tong["dich"][0] += len(dung); tong["dich"][1] += len(thua); tong["dich"][2] += len(E) - len(dung)
        if thua: loi.append(f"máy thừa {thua}")
        if len(E) > len(dung): loi.append(f"máy sót {[e for e in E if e not in dung]}")
        if verbose and loi: print(f"{ten}: " + "; ".join(loi))
    return tong


def in_bang(tong, moc=None):
    print("| mục | đúng | thừa | sót | chính xác | đủ | so mốc |\n|---|---|---|---|---|---|---|")
    for k, (d, th, so) in tong.items():
        cx = d / max(1, d + th); du = d / max(1, d + so)
        s = ""
        if moc and k in moc:
            d0, th0, so0 = moc[k]
            s = ("TỆ ĐI" if th > th0 or so > so0 or d < d0 else ("tốt lên" if (d, th, so) != (d0, th0, so0) else "=")) + \
                f" ({d0}/{th0}/{so0})"
        print(f"| {k} | {d} | {th} | {so} | {cx:.0%} | {du:.0%} | {s} |")


if __name__ == "__main__":
    nhan = json.load(open(os.path.join(K, "nhan.json")))
    tong = cham(nhan, "-v" in sys.argv)
    f = os.path.join(K, "moc.json")
    moc = json.load(open(f)) if os.path.exists(f) else None
    in_bang(tong, moc)
    if "--luu-moc" in sys.argv: json.dump(tong, open(f, "w")); print("đã lưu mốc", f)
