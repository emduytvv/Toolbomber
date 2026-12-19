"""BỘ KIỂM lớp TinhDon chung (noi_bom.py).   python kiem_tinh_don.py      # luật dựng tay + so HÌNH HỌC bằng nhau tuyệt đối với 2 bản cũ (nếu còn file) trên bàn ngẫu nhiên"""
import importlib.util, os, random, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from types import SimpleNamespace as NS
from kiem_mon import HONG, O, luoi, xem
from noi_bom import TinhDon
from nen_mon import TS
P = {"tre_hien": 0.08, "no": 2.975, "quen_vi_tri": 0.9, "phan_xa": 0.08, "mem": 0.12, "p_toi_da": 0.95, "kem_min": 0.0, "w_mep": 0.6, "p_mep_vao": 0.28, "p_mep": 0.12, "p_du": [[-0.1, 0.92], [1.8, 0.0]], "he_v": 0.3, "kep": {"q": [0.0, 3.0], "w": [0.0, 0.8], "p": [[0.9, 0.04], [1.0, 0.68]]}}


def ban(l, bom, tia=()): return NS(luoi=l, bong={k: NS(id=k, mat=False, o=(i % 15, i // 15), t_dau=t) for k, (i, t, _) in enumerate(bom, 1)}, tia=[NS(c=i % 15, r=i // 15, con=z) for i, z in tia]), NS(tam_cua=lambda k: NS(tam_uoc=bom[k - 1][2], tam_ne=3))
def dung(cls, l, bom, dich, now=100.0, minh=(), tia=(), **k): td = cls(P, **k); b, t = ban(l, bom, tia); td.moi_nhip(b, t, None, now, dich, set(minh)); td.lan_can = {}; return td
def dk(c, r, h=None, v=265.0, mien=0.0, mat=None, i="b"): return {"id": i, "x": c * 40 + 20.0, "y": r * 40 + 20.0, "v": v, "h": h, "mien": mien, "mat": mat}


R = "0" * 195; G = lambda g, o, s=6: (o, 100 + g - 2.975, s)                  # gốc nổ sau g giây
td = dung(TinhDon, R, [G(0.4, O(5, 8)), G(2.0, O(5, 3)), G(2.5, O(9, 3), 6), G(2.8, O(9, 9), 6)], [], loai="boss"); xem("dây chuyền 4 quả đặt xuôi ngược đều về giờ quả sớm nhất", all(abs(b[3] - 100.4) < 1e-6 for b in td.bong), [b[3] for b in td.bong])
p = [getattr(dung(TinhDon, R, [G(g, O(5, 8))], [dk(7, 6)], loai="boss").don(O(5, 6), 100.0, 3), "p", 0.0) for g in (0.25, 0.45, 0.8)]; xem("gốc càng sát giờ nổ càng ăn", p[0] > p[1] > p[2], p)
xem("quả nằm đủ giờ không phải là đòn (bỏ kiểu bịt lối)", dung(TinhDon, luoi(*[(c, r, "1") for c in range(4, 9) for r in (4, 6)], (8, 5, "1")), [], [dk(7, 5)], loai="boss").don(O(5, 5), 100.0, 5) is None)
a = [dung(TinhDon, R, [G(0.35, O(5, 8), 3)], [dk(6, 4, mat=m)], loai=l).don(O(5, 6), 100.0, 2) for l in ("boss", "may_cuc_kho") for m in (1, 0)]; a = [x and round(x.p, 2) for x in a]; xem("sát mép: boss quay mặt vào 0,28 / quay chỗ khác 0,11; máy 0,09 / 0,08", a == [0.28, 0.11, 0.09, 0.08], a)
xem("địch đang khiên tới sau giờ nổ thì bỏ qua", dung(TinhDon, R, [G(0.3, O(5, 8))], [dk(7, 6, mien=101.0)], loai="boss").don(O(5, 6), 100.0, 3) is None)
xem("địch kẹt sẵn vì gốc: không tính công cho quả nối", dung(TinhDon, R, [G(0.3, O(5, 6), 9)], [dk(5, 8)], loai="boss").don(O(6, 6), 100.0, 2) is None)

rd = random.Random(7); ds = []
for ten, f in (("dich_pro", "../nao_pro/dich_pro.py"), ("tinh_don", "../nao_boss_moi/tinh_don.py")):
    if not os.path.exists(os.path.join(D, f)): print("  (không còn", f, ": bỏ phần so)"); continue
    sp = importlib.util.spec_from_file_location("cu_" + ten, os.path.join(D, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); lech = []
    for k in range(400):
        l = "".join(rd.choice("0000001" if rd.random() < .9 else "2") for _ in range(195)); tr = [i for i in range(195) if l[i] == "0"]; bom = [(i, 100 + rd.uniform(-2.9, 0), rd.randint(2, 9)) for i in rd.sample(tr, rd.randint(1, 7))]; dich = [dk(i % 15, i // 15, rd.choice((None, 0, 1, 2, 3)), rd.choice((65., 200., 265., 334.)), i=str(j)) for j, i in enumerate(rd.sample(tr, 3))]; tia = [(i, rd.uniform(0, .7)) for i in rd.sample(tr, 8)]; minh = rd.sample(range(1, len(bom) + 1), len(bom) // 2)
        A = dung(TinhDon, l, bom, dich, minh=minh, tia=tia, loai="boss"); B = dung(m.TinhDon, l, bom, dich, minh=minh, tia=tia); i = rd.choice([j for j in tr if j not in A.o_bong]); t = 100 + rd.uniform(0, 1)
        z = lambda q: ([b[:5] for b in q.bong], q.cum(), q.no_luc(i, t, 4)[0], [g[:5] for g in q.no_luc(i, t, 4)[1]], q.no_luc(i, t, 4)[2:], q.vung_no([i, bom[0][0]], t, 4), [q.cho_dich(d, .4) for d in dich], [q.gio_thoat(d["x"], d["y"], d["v"], i, q.vung_no([i], t, 4)[0], set()) for d in dich])
        if repr(z(A)) != repr(z(B)): lech.append(k)
    xem(f"hình học + giờ nổ + đường thoát y hệt {f} trên 400 bàn ngẫu nhiên", not lech, len(lech), lech[:5])
print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
