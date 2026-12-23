"""SO CHINH cua bot ray theo THUOC CHINH THUC cham/do_ray.py (cay chinh): "% thoi gian tren duong nang cao". Doc cac file r_TRAN_hHAT<duoi>.pkl cua mo_phong.py + san_TRAN.pkl.
    PY -I so_chinh.py HAT,HAT [duoi, vd _biet] THU_MUC [THU_MUC ...]        moi thu muc mot cot; them cot "bot that" cung khoang gio, cung san"""
import sys, os, pickle, collections
sys.dont_write_bytecode = True; C = "/Users/duy/Toolbomber/Bot_auto"; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [C + "/cham", os.path.abspath(os.path.join(D, "../../../nao_pro"))]
import do_ray as th
import ray
TRAN = ("095952", "100307", "100621"); LAY = ("% thời gian trên đường", "chặn gian: % giờ", "chặn gian: số ô", "chạy song song", "3b.", "chạy dọc", "chạy ngang", "chia cho MỌI", "Ngoài đường không lý do", "Px đi được", "TỔNG ngoài")


def mang(N, diem):
    """nhu do_goi1.mang, cho Mau cua thuoc chinh thuc"""
    ra = []; cu = []; mien = set(); bc = None
    for i, x, y in diem:
        n = N[i]; bom = {b[1] for b in n["bom"]}; de = {r * 15 + c for c, r in th.o_khung(x, y) if 0 <= c < 15 and 0 <= r < 13}; mien = (mien & bom & de) | (set() if bc is None else (bom - bc) & de); bc = bom
        if not n["song"] or cu and n["t"] - cu[-1].t > th.HO:
            if len(cu) > 1: ra.append(th.MangMau(cu))
            cu = []
        if n["song"] and not (cu and n["t"] <= cu[-1].t): cu.append(th.Mau(n["t"], n["gio"], x, y, n["luoi"].count("2"), n["luoi"], frozenset(bom - mien), frozenset(n["tia"]), frozenset(mien)))
    if len(cu) > 1: ra.append(th.MangMau(cu))
    return ra


def main():
    hats = sys.argv[1].split(","); duoi = sys.argv[2] if sys.argv[2].startswith("_") else ""; ds = [a for a in sys.argv[2:] if not a.startswith("_")]; COT = []; that = []
    for k, S in enumerate(ds):
        Z = []; ca = 0
        for t in TRAN:
            N = pickle.load(open("%s/san_%s.pkl" % (S, t), "rb"))["N"]
            for h in hats:
                r = pickle.load(open("%s/r_%s_h%s%s.pkl" % (S, t, h, duoi), "rb")); Z.append(th.tinh(mang(N, [(v[4], v[2], v[3]) for v in r["V"]]), [], [])); ca += len(r["ca"])
                if not k and h == hats[0]: that.append(th.tinh(mang(N, [(v[4], N[v[4]]["x"], N[v[4]]["y"]) for v in r["V"]]), [], []))
        COT.append((os.path.basename(S.rstrip("/")), th.gop(Z), ca))
    COT.insert(0, ("bot that", th.gop(that), "-")); print("%-78s" % "" + "".join("%18s" % c[0][:16] for c in COT)); thay = collections.Counter()
    for i, (ten, _) in enumerate(COT[0][1]):
        k = next((k for k in LAY if ten.strip().startswith(k)), None)
        if k is None or thay[k] >= (2 if k == "chạy song song" else 1): continue
        thay[k] += 1; print("%-78s" % ten[:78] + "".join("%18s" % c[1][i][1][:17] for c in COT))
    print("%-78s" % ("ca chong >= 316 (%d hat x 3 tran)" % len(hats)) + "".join("%18s" % c[2] for c in COT))


if __name__ == "__main__": main()
