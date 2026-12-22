"""kiem.py: chấm phần NHÌN (nhan_dien/nhin_ban.py + nhin_hud.py) trên bộ ảnh có đáp án kiem_tra/anh + nhan.json. Chạy sau MỖI lần sửa nhan_dien/.

    .venv/bin/python train/kiem_tra/kiem.py            # in bảng + so với mốc (moc.json): tốt lên / tệ đi
    .venv/bin/python train/kiem_tra/kiem.py -v         # in thêm lỗi từng ảnh
    .venv/bin/python train/kiem_tra/kiem.py --luu-moc  # lưu kết quả hiện tại làm mốc mới (khi đã chắc tốt hơn)

Đếm: dung (đúng), thua (báo thừa), sot (bỏ sót). bong: đúng ô. nuoc: ô chắc chắn (*_mo không tính). dich: lệch ≤ 1 ô.
toi: ô mũi tên đúng (đáp án null / khuất thì không thấy cũng là đúng). mu: dò mũ không được bắt nhầm người khác.
nhin4 (15/12/2026 tối): ảnh không có khoá "toi" / "dich" thì bỏ qua mục đó; "bong_mo" / "nuoc_mo" = "*" thì không tính
thừa (đáp án chỉ ghi một phần). Mục mới: hop (khối Thuyền chiến 15: "hop" phải thấy, "khong_hop" không được thấy),
thanh (số xN ô vật phẩm 1–6 + "kim_o" ô có Kim), bom_an (Radar chữ thập quanh ô bị che; cần "nen" = nền Radar .npy).
KIEM_CU=1: chấm như trước khi có hop / thanh / bom_an (để lấy mốc "trước khi sửa")."""
import sys, os, json
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))   # gốc train/
import cv2, numpy as np
from chung import hang_so  # noqa: thêm ../cap vào sys.path
from nhan_dien.nhin_ban import toi_o, toi_o_mu, bong_va_nuoc, ke_dich, bong_bong_xy, lan_radar
CU = os.environ.get("KIEM_CU") == "1"
if not CU:
    from nhan_dien.nhin_ban import khoi
    from nhan_dien.nhin_hud import so_o, con_o, thanh_vat_pham
    from nao.nguy_hiem import Ban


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


def bom_an_anh(a, n, r):
    """bom ẩn suy từ 1 ảnh (như nguy_hiem.Ban.gio_no; bóng thấy coi như đã nhận)"""
    nen = np.load(os.path.join(K, "anh", n["nen"]))
    lr = lan_radar(a, nen); p = toi_o(a)
    if p is None: return set()
    toi = r["toi"]; ban = Ban(); ban.tam = 4
    ban.thay = {b: 0.0 for b in r["bong"]}
    ban.che_than = {(int(p[0] + dx), int(p[1] + dy)) for dx in (-0.3, 0.3) for dy in (-0.3, 0.3)}
    ban.che_o = {(toi[0] + dc, toi[1] + dr) for dc, dr in ((0, 1), (0, -1), (1, 0), (-1, 0))}
    ban.cap_radar({(int(c), int(rr)) for rr, c in zip(*np.nonzero(lr))}, 0.0)
    ban.gio_no(0.0)
    return set(ban.bom_an)


def cham(nhan, verbose=False):
    tong = {k: [0, 0, 0] for k in ("toi", "mu", "nhot", "bong", "nuoc", "dich", "hop", "thanh", "bom_an")}
    for ten, n in nhan.items():
        if ten.startswith("_"): continue
        a = cv2.imread(os.path.join(K, "anh", ten))
        if a is None: print("thiếu ảnh", ten); continue
        r = nhin(a); loi = []
        dap = tuple(n["toi"]) if n.get("toi") else None
        co_toi = "toi" in n
        # vị trí mình
        if dap is None or n.get("khuat"):
            ok = r["toi"] is None or r["toi"] == dap
        else: ok = r["toi"] == dap
        if co_toi:
            tong["toi"][0 if ok else 1] += 1
            if not ok: loi.append(f"toi {r['toi']} ≠ {dap}")
        m = toi_o_mu(a, gan=(dap[0] + 0.5, dap[1] + 0.5)) if dap else None   # như nao: chỉ mũ gần chỗ cũ
        mo = (int(m[0]), int(m[1])) if m else None
        ok = (mo is None) if dap is None else (mo is None or abs(mo[0] - dap[0]) + abs(mo[1] - dap[1]) <= 1)
        if co_toi: tong["mu"][0 if ok else 1] += 1
        if not ok: loi.append(f"mũ bắt nhầm {mo}")
        if dap and r["toi"] == dap:
            ok = (r["bb"] > 0.30) == bool(n.get("nhot"))
            tong["nhot"][0 if ok else 1] += 1
            if not ok: loi.append(f"nhốt {r['bb']:.2f} (đáp án {bool(n.get('nhot'))})")
        # bóng
        B = mo_rong(n.get("bong")); Bm = set() if n.get("bong_mo") == "*" else mo_rong(n.get("bong_mo"))
        d, th, so = r["bong"] & B, (set() if n.get("bong_mo") == "*" else r["bong"] - B - Bm), B - r["bong"]
        for i, x in enumerate((d, th, so)): tong["bong"][i] += len(x)
        if th: loi.append(f"bóng thừa {sorted(th)}")
        if so: loi.append(f"bóng sót {sorted(so)}")
        # nước
        W = mo_rong(n.get("nuoc")); Wm = set() if n.get("nuoc_mo") == "*" else mo_rong(n.get("nuoc_mo"))
        d, th, so = r["nuoc"] & W, (set() if n.get("nuoc_mo") == "*" else r["nuoc"] - W - Wm - B - Bm), W - r["nuoc"]
        for i, x in enumerate((d, th, so)): tong["nuoc"][i] += len(x)
        if th: loi.append(f"nước thừa {sorted(th)}")
        if so: loi.append(f"nước sót {sorted(so)}")
        # nhin4: khối, thanh vật phẩm, bom ẩn
        if "hop" in n or "khong_hop" in n:
            Hc, Hk = mo_rong(n.get("hop")), mo_rong(n.get("khong_hop"))
            k = set() if CU else {(c, rr) for rr, c in zip(*np.nonzero(khoi(a)))}
            d, th, so = k & Hc, k & Hk, Hc - k
            for i, x in enumerate((d, th, so)): tong["hop"][i] += len(x)
            if th: loi.append(f"khối thừa {sorted(th)}")
            if so: loi.append(f"khối sót {sorted(so)}")
        if "thanh" in n:
            for i, so_ in n["thanh"].items():
                i = int(i); ok = not CU and so_o(a, i) == so_ and con_o(a, i) == (so_ > 0)
                tong["thanh"][0 if ok else 2] += 1
                if not ok and not CU: loi.append(f"ô {i}: đọc x{so_o(a, i)} (còn {con_o(a, i)}), đáp án x{so_}")
            if "kim_o" in n:
                o = None if CU else thanh_vat_pham(a).get("kim")
                ok = o is not None and o[0] == n["kim_o"]
                tong["thanh"][0 if ok else 2] += 1
                if not ok and not CU: loi.append(f"Kim ở ô {o}, đáp án {n['kim_o']}")
        if "bom_an" in n and r["toi"] is not None:
            A = mo_rong(n["bom_an"]); k = set() if CU else bom_an_anh(a, n, r)
            d, th, so = k & A, k - A - mo_rong(n.get("bom_an_mo")), A - k
            for i, x in enumerate((d, th, so)): tong["bom_an"][i] += len(x)
            if th: loi.append(f"bom ẩn thừa {sorted(th)}")
            if so: loi.append(f"bom ẩn sót {sorted(so)}")
        # máy
        if "dich" not in n:
            if verbose and loi: print(f"{ten}: " + "; ".join(loi))
            continue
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
    if os.path.exists(os.path.join(K, "nd_bong", "nhan.json")) and "--khong-nd-bong" not in sys.argv:   # 16/12: bộ chuẩn bóng ca khó (nd_bong.py, mốc riêng nd_bong/moc.json)
        import nd_bong
        print("\nBộ chuẩn bóng ca khó (kiem_tra/nd_bong.py; --luu-moc ở đó):")
        f2 = os.path.join(K, "nd_bong", "moc.json")
        nd_bong.in_bang(nd_bong.cham(), json.load(open(f2)) if os.path.exists(f2) else None)
