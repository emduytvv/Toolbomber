"""KIỂM TRÊN BÀN CẢNH (do/canh.py): ca hết đường / suýt dính thật của review, tắt mọi đồ cứu, bom máy hiện sớm / đúng / muộn 1 nhịp, nhiều mốc bắt đầu. Không đụng game.   python kiem_canh.py [--in]"""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "do"))
from canh import Canh, GOC
CA = [("A 232433 giây 165,13: máy thả #308 khoá sau lưng", "232433", 308, (164.2, 164.4, 164.6, 164.75, 164.9), 2.0), ("B 232748 giây 115,17: #216 bịt ô mình đang rẽ vào", "232748", 216, (114.2, 114.5, 114.7, 114.9, 115.0), 2.0)]


def kiem(xem, ke=False):
    for ten, f, id_, moc, dai in CA:
        c = Canh(os.path.join(GOC, "do_dac", "ban_ghi", f"20261219_{f}_pro.jsonl.gz")); sai = []; hd = n = 0
        for g in moc:
            for l in (-0.0167, -0.0083, 0.0, 0.0083, 0.0167):
                r = c.chay(g, dai, them={id_: l})
                if r is None: continue
                n += 1; hd += bool(r.het_duong)
                if r.dinh: sai.append((g, l, r.dinh))
                if ke: print(f, g, l, r.dinh, r.het_duong, [(round(z[0], 2), *z[1:3]) for z in r.su])
        xem(f"{ten}: {n} lượt, tắt đồ cứu, dính {len(sai)}, hết đường {hd}", n >= 20 and not sai, sai[:5])


if __name__ == "__main__":
    loi = []
    def xem(ten, dung, *ct): print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct)); loi.append(ten) if not dung else None
    kiem(xem, "--in" in sys.argv); sys.exit(bool(loi))
