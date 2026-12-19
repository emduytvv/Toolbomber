"""BỘ KIỂM của vong.py.   python kiem_vong.py            # bàn dựng tay + mô phỏng mình chạy đúng giờ: không lần nào còn trong vùng lúc nổ
    python kiem_vong.py --ban-ghi FILE ...               # trong bản ghi: bao nhiêu gốc của mình có vòng khả thi, mất mấy ms"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kiem_mon import O, boss, luoi, tt_, xem, HONG
import vong
from vong import cham, cham_nem, cum, gan_dich, o_trong, tim, tim_nem


def di_thu(t, v):
    """mình đi đúng đường của vòng ở tốc t.v: từng quả thả lúc ở đúng ô, ra khỏi mọi tia trước giờ nổ ít nhất 0,17 s (biên giờ nổ + trễ server mà cửa an toàn hai não đang dùng). Hết trúng tia khi: xuống dưới 7,2 px, sang ngang 15, lên trên 29,3 (SO_DO mục 7)"""
    B = 40 / t.v; e, (a, b) = v.day[-1], v.ra; g = next(h for h, j in vong.BEN[a] if j == b); h0 = next(h for h, j in vong.BEN[e] if j == a); px = 31 + (40 if g == h0 else {0: 15, 1: 15, 2: 7.2, 3: 29.3}[g])      # 31 = lệch sẵn 9 px về phía lối ra
    return all(b - a >= max(B, 0.12) - 1e-6 for a, b in zip(v.gio, v.gio[1:])) and v.gio[-1] + 0.02 + px / t.v <= v.no - 0.17 and not v.vung >> b & 1 and all(v.vung >> i & 1 for i in v.day)


def ban_tay():
    X = dict(x=8 * 40 + 20, y=6 * 40 + 20, v=334, suc=5, suat=5); t = tt_(bong={O(5, 5): (101.4, 5, True)}, **X); ds = tim(t); dem = lambda m: bin(m).count("1")
    xem("có gốc còn 1,4 s, bàn trống: có vòng 1, 2 và 3 quả", {len(v.day) for v in ds} == {1, 2, 3}, len(ds))
    xem("mọi vòng: đi đúng giờ thì ra kịp, không đứng trong vùng", all(di_thu(t, v) for v in ds), [v for v in ds if not di_thu(t, v)][:1])
    xem("CỰC SÁT: quả cuối hiện lúc gốc còn 0,22-0,35 s, mọi quả <= 0,6 s (tốc 10)", all(0.22 <= v.no - v.gio[-1] - 0.083 <= 0.35 for v in ds) and all(v.no - g - 0.083 <= 0.6 for v in ds for g in v.gio), min(v.no - v.gio[-1] for v in ds), max(v.no - v.gio[0] for v in ds))
    xem("mỗi quả nối nằm trong tia gốc hoặc tia quả trước", all(any(vong.phu(t.luoi, a, 5) >> b & 1 for a in (O(5, 5),) + v.day[:n]) for v in ds for n, b in enumerate(v.day)))
    xem("lối ra chọn hướng ngắn nhất: xuống dưới trước, rồi ngang, rồi lên", min(v.no - v.gio[-1] for v in ds) < 0.21 + 42 / 334 and any(v.ra[1] - v.ra[0] == 15 for v in ds))
    xem("quả cuối có phần phủ riêng của nó", all(v.cuoi and v.cuoi & ~v.moi == 0 for v in ds if len(v.day) == 2))
    v3 = max(ds, key=lambda v: dem(v.moi)); xem("vòng phủ thêm nhiều ô nhất là kéo 3 quả", len(v3.day) == 3, v3.day, dem(v3.moi))
    xem("ô chờ nằm ngoài vùng gốc", all(v.cho < 0 or not cum(t)[0][1] >> v.cho & 1 for v in ds) and any(v.cho >= 0 for v in ds))
    xem("hết suất: không có vòng; 1 suất: chỉ vòng 1 quả", tim(tt_(bong=t.bong, **{**X, "suat": 0})) == [] and {len(v.day) for v in tim(tt_(bong=t.bong, **{**X, "suat": 1}))} == {1})
    xem("gốc còn 0,3 s: muộn rồi, không có vòng", tim(tt_(bong={O(5, 5): (100.3, 5, True)}, **X)) == [])
    xem("ở quá xa: không có vòng", tim(tt_(bong={O(1, 1): (100.9, 3, True)}, **{**X, "x": 580, "y": 460})) == [])
    h = luoi(*[(c, r, "1") for c in range(15) for r in (4, 6)]); xem("hành lang 1 ô kín 2 bên, vùng gốc phủ hết: không có lối ra thì không có vòng", tim(tt_(luoi=h, bong={O(7, 5): (101.2, 9, True)}, **{**X, "y": 220, "suc": 9})) == [])
    t2 = tt_(bong={O(5, 5): (101.4, 5, True), O(9, 6): (101.0, 5, True)}, **{**X, "y": 300}); xem("ô nằm trong vùng cụm nổ TRƯỚC thì không đặt quả nối của gốc sau", all(not vong.phu(t2.luoi, O(9, 6), 5) >> i & 1 for v in tim(t2) if abs(v.no - 101.4) < .01 for i in v.day))
    t3 = tt_(bong={O(5, 5): (101.4, 2, True), O(12, 8): (101.4, 5, True)}, **X); z = vong.phu(t3.luoi, O(12, 8), 5); xem("2 cụm nổ cùng giờ không dính nhau: vòng của cụm này không chạy ra vào tia cụm kia", tim(t3) and all(not z >> v.ra[-1] & 1 for v in tim(t3) if O(5, 5) == v.goc))
    yeu = tt_(bong=t.bong, x=340, y=260, v=200, suc=2, suat=2); d2 = tim(yeu); xem("ít bóng, tầm 2, tốc 6 (nick boss yếu): vẫn có vòng và vẫn ra kịp", bool(d2) and all(di_thu(yeu, v) for v in d2), len(d2))
    xem("có khiên che: thả sát hơn", min(v.no - v.gio[-1] for v in tim(tt_(bong=t.bong, het_khien=103.0, **X))) < 0.2)
    g = tim(tt_(**X), goc=[(O(8, 6), 100.0)]); xem("gốc mới giữa bàn trống: có vòng", any(len(v.day) >= 2 for v in g), len(g))
    xem("ô có Bẫy chuột / Keo: không đi, không thả", all(O(7, 5) not in v.day + v.ra for v in tim(tt_(bong=t.bong, bay={O(7, 5): "net"}, **X))))
    d = tt_(bong=t.bong, dich=[boss(7, 7)], **X); m = max(((sum(cham(d, v).values()), v) for v in tim(d)), key=lambda z: z[0]); xem("địch đứng ô sạch sát ngoài vùng gốc: vòng tốt nhất phủ đúng ô đó", m[1].vung >> O(7, 7) & 1 and m[0] > 0, m[0], m[1].day)
    n_ = tt_(bong={O(5, 5): (102.5, 5, True)}, dich=[boss(5, 7)], **{**X, "x": 340, "y": 220}); z = tim_nem(n_); xem("ném: mọi chỗ đứng thẳng hàng với bom, cách >= 2 ô, quay đúng mặt", z and all((i.dung // 15 == i.bom // 15 or i.dung % 15 == i.bom % 15) and i.d >= 2 and (i.h != 1 or i.dung > i.bom) for i in z), len(z))
    xem("ném: đứng trong tia thì phải có ô bước ngang SẠCH", all(i.tranh < 0 and not i.vung >> i.dung & 1 or i.tranh >= 0 and not i.vung >> i.tranh & 1 for i in z) and any(i.tranh >= 0 for i in z))
    m = max((sum(cham_nem(n_, i).values()) for i in z), default=0); xem("ném: địch đứng trong vùng, không kịp ra vì chỉ biết lúc tiêu bay", m > 0.3, m)
    xem("ném: bom sắp tự nổ thì thôi; thùng chắn giữa thì không ném xuyên", tim_nem(tt_(bong={O(5, 5): (100.5, 5, True)}, **X)) == [] and all(i.dung // 15 != 5 or i.dung % 15 < 7 for i in tim_nem(tt_(luoi=luoi((7, 5, "1")), bong={O(5, 5): (102.5, 5, True)}, **X))))
    xem("ném: tầm 2 (nick boss): có chỗ đứng sạch, khỏi bước ngang", any(i.tranh < 0 for i in tim_nem(tt_(bong={O(5, 5): (102.5, 2, True)}, **{**X, "v": 265, "suc": 2}))))
    q = gan_dich(d); xem("gan_dich: ô địch và 2 bước quanh nó", q >> O(7, 7) & 1 and q >> O(7, 9) & 1 and not q >> O(7, 10) & 1)
    a = min((lambda b: ([tim(t2, toi_da=2) for _ in range(8)], (time.perf_counter() - b) / 8 * 1e3)[1])(time.perf_counter()) for _ in range(8)); xem("nhanh: <= 1,5 ms với 2 cụm, kéo tối đa 2, bàn trống (nặng nhất)", a < 1.5, round(a, 2), "ms")


def ban_ghi(fs):
    from do_mon import PHE, nap
    from tinh_the import DocTinhThe
    for f in fs:
        dt = DocTinhThe(PHE, loai="may_cuc_kho" if f.endswith("_pro.jsonl.gz") else "boss"); L, _ = nap(f); pw = {}; co = {}; ms = []; cu = -9; minh = set(); thay = set()
        for s in L:
            pw.update({i: p for i, p in s["pw"].items() if p > 0}); m = next((n for n in s["ng"] if n["minh"]), None)
            if m:
                for i, o in s["bong"].items():
                    if i not in thay and abs(m["x"] - o[0] * 40 - 20) < 26 and abs(m["y"] - o[1] * 40 - 20) < 26: minh.add(i)
                    thay.add(i)
            if s["t"] - cu < 0.1: continue
            cu = s["t"]; tt = dt.nhip(s["t"], s["luoi"], s["ng"], s["bong"], s["tia"], s["bay"], s["tui"], pw, s["xa"], s["keo"], gio=s["gio"])
            if tt is None or s["gio"] < 1: continue
            tt.suat = max(0, (m["bong"] or 1) - sum(i in minh for i in s["bong"])); a = time.perf_counter(); ds = tim(tt); ms.append(time.perf_counter() - a); om = {o[1] * 15 + o[0]: i for i, o in s["bong"].items() if i in minh}
            for no, _, os_ in cum(tt):
                n = max((len(v.day) for v in ds if abs(v.no - no) < 0.05), default=0)
                for o in os_:
                    if o in om: co[om[o]] = max(co.get(om[o], 0), n)
        ms.sort(); n = len(co) or 1; print(f"  {os.path.basename(f)[:15]}: {len(co)} quả của mình; có vòng {100 * sum(v > 0 for v in co.values()) // n} %, có vòng 2+ quả {100 * sum(v > 1 for v in co.values()) // n} %; tính p50 {ms[len(ms) // 2] * 1e3:.2f} p99 {ms[int(len(ms) * .99)] * 1e3:.2f} ms")


if __name__ == "__main__":
    if "--ban-ghi" in sys.argv: ban_ghi([a for a in sys.argv if a.endswith(".gz")])
    else: ban_tay(); print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
