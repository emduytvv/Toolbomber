"""KIỂM OFFLINE não chuyên nghiệp (không đụng game, không gửi phím).

    python nao_pro/kiem_pro.py --ban-tay                  bàn dựng tay: nối gốc, nối nhiều gốc, kích bom địch, bịt lối, không tự hại; đo nối sát nhất
    python nao_pro/kiem_pro.py --giong FILE ...           danh = false: từng nhịp giống hệt não né?
    python nao_pro/kiem_pro.py --ban-ghi FILE ...         chấm đường đi bằng TIA THẬT (nao/kiem_choi.py) với não pro bật tấn công
"""
import argparse, copy, os, sys
D = os.path.dirname(os.path.abspath(__file__)); NAO = os.path.join(D, "..", "nao"); sys.path.insert(0, NAO); sys.path.insert(0, D)
import kiem_choi as kc, mo_xe
from nao_pro import NaoPro
from vong_pro import doc_tsp
from viec import BoNao
from duong import o_, cs, COT, VEC, o_cua
from kieu import SoDo
from doc import NguonPhatLai
from ban import Ban
from tam import Tam


def ban_tay(hang, dem=None, **k):
    """như kiem_choi.ban_tay nhưng não pro; dem(nao) chỉnh não trước nhịp cuối"""
    goc = kc.BoNao; nho = []
    def tao(so, ts, xem):
        n = NaoPro(so, copy.deepcopy(ts), doc_tsp(), lambda ten, **kw: nho.append((ten, kw)), xem); n.tt.goc_that = [9, 8, 10]; return n
    kc.BoNao = tao
    try: r = kc.ban_tay(hang, **k)
    finally: kc.BoNao = goc
    return (*r, nho)


def kiem_dinh_khien():
    """đòn Đinh KIỂU KHIÊN: địch chỉ vào vùng ở phút chót của lúc canh thì vẫn phải đợi Đinh hiện rồi nổ, không bỏ ngang (diễn tập hạt 70: hao Đinh, Đinh sót làm não báo hết đường giả)"""
    from types import SimpleNamespace as NS
    from mon_danh import MonDanh
    sk = []; cua = NS(dinh=set(), khien_con=lambda: 4.0, duyet_dinh=lambda x, y, i, sap=False: True, xa=frozenset()); bong = []
    n = NS(now=100.0, tsp={**doc_tsp()}, sk=lambda ten, **k: sk.append((ten, k)), cua=cua, suc=5, san=NS(bong=set(), khoang=[()] * 195), bam=[], mo_bang=False, hang=[], nho={}, ban=NS(mau=NS(gio=20.0, con=160), may=[]), con=lambda m, nhanh=False: 3, kieu_cu="")
    vao = [False]; n.td = NS(bong=[], dich=[{"id": "a", "x": 220.0, "y": 220.0}], danh_gia=lambda o, t, w, suc=2: ((1.0, 1.0, ["a"], [], {80}) if vao[0] else (0.0, 0.0, [], [], set()))); n.hang = NS(clear=lambda: None); n.nho = NS(clear=lambda: None)
    m = MonDanh(n); n.mon = m; m.buoc, m.o, m.t = "dinh", 80, n.now; t0 = n.now; no = False; t_bam = None
    while n.now - t0 < 2.0 and m.buoc and not no:
        vao[0] = n.now - t0 > 0.75; n.bam.clear(); r = m._dinh(220.0, 220.0, 80, 3, 4.0, True); no = r[0]
        if "pin" in n.bam: t_bam = n.now
        if t_bam and n.now - t_bam > 0.085: cua.dinh.add(80)
        n.now += 0.0083
    dung = no and t_bam is not None; print("ĐẠT " if dung else "SAI ", "Đinh kiểu khiên: canh tới giây 0,76 mới bấm thì vẫn đợi Đinh hiện rồi nổ, không hao", *(() if dung else (t_bam and round(t_bam - t0, 2), [k for _, k in sk][-1:]))); return dung


def kiem_goc():
    """chấm chỗ thả gốc (goc.py + _diem_goc)"""
    import contextlib, io, goc
    ok = True; B = ["..............."] * 6 + ["M.............."] + ["..............."] * 6
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
    l = "".join("1" if c % 2 and r % 2 else "0" for r in range(13) for c in range(15)); z = goc.Luoi.lay(l); p = z.lan([(6 * COT + 6, 0, 230.0, 1.0)], 2.5)
    xem("gốc: phân bố địch giữ đủ xác suất, không lọt vào khối cứng", abs(p.sum() - 1) < 1e-9 and not any(p[i] > 0 for i in range(195) if l[i] == "1"), p.sum())
    xem("gốc: thả gần chỗ địch hay tới đáng hơn thả ở góc xa", z.diem(p, 6 * COT + 8, 8) > 2 * z.diem(p, 12 * COT, 8), z.diem(p, 6 * COT + 8, 8), z.diem(p, 12 * COT, 8))
    with contextlib.redirect_stdout(io.StringIO()): n, *_ = ban_tay(B, bong=[(5, 6, 1.5, 4)], suc=4, so_bong=9, toc=10, may=[(7, 8)])
    trong, ngoai = n._diem_goc(6 * COT + 7), n._diem_goc(8 * COT + 9); xem("gốc: ô đang nằm trong vùng quả nổ trước thì không thả (sẽ bị kéo nổ sớm, mất lượt nối)", trong == 0.0 and ngoai > 0, trong, ngoai)
    return ok


def kiem_o_cu():
    """đòn lẻ nhớ ô cũ mà ô đó vừa hết đường tới: phải bỏ qua, không văng lỗi (diễn tập 19/12 đêm: ValueError ở lay_dich, trận thật là bot chết giữa trận)"""
    import contextlib, io
    from dich_pro import Don
    n, ban, tam, q, s, sk = ban_tay(kc.ve("#.#######", "M........", "#########", ".....####", ".....####", ".....####"), suc=2, so_bong=9, toc=10, may=[(9, 5)]); xa = 7 * COT + 3; n.nho = {xa: (n.now, Don(xa, n.now + 0.2, n.now + 0.6, 0.5, 0.95, "noi_1", (), (), 0), n.now + 0.2)}; n.hang.clear()
    try:
        n.luot = 2
        with contextlib.redirect_stdout(io.StringIO()): t = n._chon(n.kq, 5, None, True)
        dung = t is None or t[2] != xa; loi = t and t[1:3]
    except ValueError as e: dung, loi = False, repr(e)
    print("ĐẠT " if dung else "SAI ", "đòn nhớ ô vừa hết đường tới: bỏ qua, không văng lỗi", *(() if dung else (loi,))); return dung


def kiem_kip():
    """BOT ĐỨNG IM TỚI HẾT TRẬN (19/12 đêm, diễn tập hạt 253, 258): Bóng điều khiển nằm hàng DƯỚI, mình vào ô sạch hàng trên mà thân còn lệch xuống 10 px = vẫn chạm tia -> cửa không cho kích, não lại chỉ lắc ngang"""
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): n, ban, tam, q, s, sk = ban_tay(["..............."] * 6 + [".............M."] + ["..............."] * 6, bong=[(14, 7, 0.8, 8)], suc=8, so_bong=9, toc=10, lech=(1, 10), may=[(2, 2)])
    b = next(iter(n.ban.bong)); i0 = 6 * COT + 13; n.cua.xa = frozenset({b}); n.dang = ("ra_kip", i0); t = s["t"]; x, y, v = ban.minh.x, ban.minh.y, n.san.v; giu = None; e = lambda: {b: (t + 0.06, t + 0.2)}; truoc = n.cua.duyet_no(x, y, None, e(), 0.12); k = 0
    while k < 60 and not n.cua.duyet_no(x, y, giu, e(), 0.12): giu = n._huong0([(i0, t, t + 9)], i0, x, y, v, giu); x += VEC[giu][0] * v * 0.0083; y += VEC[giu][1] * v * 0.0083; k += 1
    dung = not truoc and k <= 10; print("ĐẠT " if dung else "SAI ", "Bóng điều khiển ở hàng dưới, thân còn lệch xuống 10 px: phải tự kéo thân lên rồi kích được ngay", *(() if dung else (truoc, k, round(x), round(y)))); return dung


def kiem_tay():
    loi = []; ô = lambda c, r: (4 + r) * COT + 3 + c
    def xem(ten, dung, *ct): print("ĐẠT " if dung else "SAI ", ten, *ct); loi.append(ten) if not dung else None
    def don(n, i, t=None): return n.td.don(i, n.now if t is None else t, n.suc)
    H = kc.ve("#.#######", "M........", "#.#######", "#.#######")
    # hành lang ngang, địch ở giữa hành lang; gốc của mình ở cột 1 còn 0,6 s; mình đứng ở ngã tư
    n, ban, tam, q, s, sk = ban_tay(H, bong=[(4, 4, 2.375, 3)], suc=7, so_bong=9, toc=10, may=[(9, 5)]); d = don(n, ô(1, 1)); xem("nối 1 gốc: quả mới nổ theo gốc, địch giữa hành lang không kịp ra", d and d.kieu in ("noi_1", "kich_dich") and 0.4 < d.w < 0.65 and d.p >= n.tsp["ke"]["p_tha"], d)
    d = n.td.no_luc(ô(1, 1), n.now, 7); xem("giờ nổ quả nối = giờ gốc", abs(d[0] - (s["t"] + 0.6)) < 0.03, round(d[0] - s["t"], 3))
    n, ban, tam, q, s, sk = ban_tay(kc.ve("#.#####.#", "M........", "#.#####.#"), bong=[(4, 4, 0.5, 3)], suc=7, so_bong=9, toc=10, may=[(8, 5)]); n.ban.minh; d = don(n, ô(1, 1)); xem("gốc còn 2,5 s, địch còn lối bên kia: chỉ là lùa, không tính là đòn", d is None or d.p < 0.3, d)
    n, ban, tam, q, s, sk = ban_tay(H, bong=[(4, 4, 2.375, 3), (7, 5, 1.0, 5)], suc=7, so_bong=9, toc=10, may=[(10, 5)]); d = don(n, ô(1, 1)); xem("nối kéo thêm quả giữa hành lang nổ sớm: noi_nhieu", d and (d.som >= 1), d)
    n, ban, tam, q, s, sk = ban_tay(kc.ve("M........", "#########"), suc=7, so_bong=9, toc=10, may=[(11, 4)]); d = don(n, ô(3, 0)); xem("địch trong ngõ cụt: 1 quả đủ giờ cũng là bịt lối", d and d.kieu == "bit_loi" and d.p > 0.3, d)
    xem("ngõ cụt của chính mình: cửa không cho thả", not n.cua.duyet_don(n.ban.minh.x, n.ban.minh.y, None, 2)[0] or any(i not in n.phu(ô(0, 0))[0] for i in n.kq.sach), n.cua.duyet_don(n.ban.minh.x, n.ban.minh.y, None, 2))
    n, ban, tam, q, s, sk = ban_tay(["..............."] * 6 + [".......M......."] + ["..............."] * 6, bong=[(7, 3, 2.3, 5)], suc=7, so_bong=9, toc=10, may=[(11, 6)]); d = don(n, 6 * COT + 7); xem("bàn trống, địch bước ngang 1 ô là thoát, còn 0,6 s: điểm thấp", d is None or d.p < 0.5, d)
    # 2 quả cùng với tới 1 thùng, giờ nổ chồng nhau: ô sau thùng phải bị báo (lỗi nao/nguy.py, dính thật 19/12)
    import nguy
    for ta, tb in ((2.45, 2.6), (2.6, 2.45)):
        n, ban, tam, q, s, sk = ban_tay(kc.ve("#M....", "#x....", "#.####", "#.####"), bong=[(4, 7, ta, 5), (7, 5, tb, 5)]); o = (4, 4); b = bool(nguy.tinh(ban, tam, n.so, s["t"]).o.get(o)); xem(f"thùng bị 2 quả với tới (tuổi {ta} / {tb}): ô sau thùng phải báo nguy", b)
    # đứng trú: khối cứng bên phải, làn dưới trống -> lệch 8 px không được ép vào khối đó
    from nao_pro import huong_dung
    n, ban, tam, q, s, sk = ban_tay(["..............."] * 4 + ["...#.#........."] + ["....M#........."] + ["..............."] * 7, lech=(0, 8)); xem("đứng trú lệch 8 px cạnh khối có làn bên trống: về tâm trước, không ép", huong_dung(n.ts, n.san, n.san.v, ban.minh.x, ban.minh.y, None) == 3, huong_dung(n.ts, n.san, n.san.v, ban.minh.x, ban.minh.y, None))
    n, ban, tam, q, s, sk = ban_tay(["..............."] * 6 + ["M.............."] + ["..............."] * 6, lech=(0, 8)); xem("đứng sát mép bàn: ép mép, không trượt", huong_dung(n.ts, n.san, n.san.v, ban.minh.x, ban.minh.y, None) == 1)
    n, ban, tam, q, s, sk = ban_tay(["xxxxxxxx.M.xxxx", "x#xxxxxxxxxxx#x", "xxxxxxxx.x.xxxx", "xxxxxxxx...xxxx"] + ["xxxxxxxxxxxxxxx"] * 9); n.o_do, n.tui = ["radar", "drill"], {"drill": 3}; xem("khoan: chọn thùng nối sang vùng trống", n._tim_khoan(9) and n._tim_khoan(9)[1] in (cs((9, 1)), cs((8, 1)), cs((10, 1))), [o_(i) for i in n._tim_khoan(9)[:2]])
    # ---- chạm địch đang bị nhốt, giãn ra sau khi nó thoát, chỗ đứng sẵn
    def tiep(n, ban, tam, s, dts, may0, giu=None):
        """chạy thêm các nhịp, đổi trường của máy 0 -> quyết định cuối"""
        q = None
        for dt in dts:
            t = s["t"] + dt; ng = [dict(x) for x in s["nguoi"]]; ng[1].update(may0); s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng}
            m = ban.mau._replace(t=t, gio=s["gio"], nguoi=tuple(x._replace(**{k: v for k, v in may0.items() if k in x._fields}) if k1 == 1 else x for k1, x in enumerate(ban.mau.nguoi))); sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); q = n.quyet(ban, tam, s, sks, giu); giu = q.huong
        return q, s
    TRONG = ["..............."] * 6 + [".......M......."] + ["..............."] * 6
    n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(9, 6)]); q, s = tiep(n, ban, tam, s, [0.01, 0.01], {"nhot": 1, "ma": "N01"}); xem("máy vừa bị nhốt cách 2 ô, đường trống: lao tới chạm", q.viec == "cham" and q.huong == 0, q.viec, q.ly_do)
    q, s2 = tiep(n, ban, tam, s, [0.4, 0.01], {"nhot": 1}); xem("nó bị nhốt đã 0,4 s, tới nơi thì gần chắc đã thoát: thôi", q.viec != "cham", q.viec)
    n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(9, 6)]); n.tsp["doi_thu"] = "nguoi"; q, s = tiep(n, ban, tam, s, [0.01, 0.01], {"nhot": 1}); xem("đấu NGƯỜI, vừa bị nhốt: không lao vào", q.viec != "cham", q.viec)
    q, s = tiep(n, ban, tam, s, [0.5, 0.49, 0.05], {"nhot": 1}); xem("đấu NGƯỜI, nhốt > 1 s chưa thoát (hết đồ cứu): lao tới chạm", q.viec == "cham", q.viec)
    n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(9, 6)], bong=[(8, 3, 2.9, 9)]); q, s = tiep(n, ban, tam, s, [0.01, 0.01], {"nhot": 1, "ma": "N01"}); xem("giữa đường có cột sắp nổ ngay: không lao qua", q.viec != "cham", q.viec)
    n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(9, 6)]); q, s = tiep(n, ban, tam, s, [0.01, 0.2], {"nhot": 1, "ma": "N01"}); q, s = tiep(n, ban, tam, s, [0.2, 0.01, 0.01, 0.01], {"nhot": 0, "bat_tu": 1}); d = abs(q.dich % COT - 9) + abs(q.dich // COT - 6); xem("máy vừa thoát nhốt (bất tử): đi ra xa (đang cách 2 ô), không bám", d >= 3 and q.viec != "cham" and n.gian, q.viec, o_(q.dich), [k for k, _ in sk if k == "pro_cham"])
    xem("có ghi lại lần tới gần lúc máy bị nhốt", any(k == "pro_cham" and v["chet"] is False for k, v in sk), [v for k, v in sk if k == "pro_cham"])
    n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(11, 6)], bong=[(7, 2, 1.6, 9)]); q, s = tiep(n, ban, tam, s, [0.01] * 12, {}); xem("gốc còn ~1,3 s: có chỗ đứng sẵn, đều là ô sạch", n.rinh and all(not n.san.khoang[k] for k in n.rinh), len(n.rinh), [(o_(k), round(v[0], 2), round(v[1] - s["t"], 2)) for k, v in sorted(n.rinh.items(), key=lambda z: -z[1][0])[:3]])
    n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(9, 6)]); xem("bảng xác suất: cần lâu hơn mới ra thì kẹt nhiều hơn, báo trước lâu hơn thì kẹt ít hơn", all(n.td.kep(q1, w) <= n.td.kep(q2, w) + 0.12 for q1, q2 in ((.1, .3), (.3, .42), (.42, 3)) for w in (.15, .25, .35, .5, .8)) and all(n.td.kep(q1, .2) > n.td.kep(q1, .35) > n.td.kep(q1, .7) for q1 in (.1, .2, .3, .42)), [round(n.td.kep(.42, w), 2) for w in (.2, .3, .4)])
    s["nguoi"][1]["ma"] = "N01"; n.tt.nguoi = {x["id"]: x for x in s["nguoi"]}; a = n.la_may(ban.may[0]); s["nguoi"][1]["ma"] = None; n.tt.nguoi = {x["id"]: x for x in s["nguoi"]}; xem("nhận máy (N01) / người (mã khác)", a and not n.la_may(ban.may[0]))
    # Bóng điều khiển của mình nằm trong tia bom máy: bị lây nổ CÙNG lúc (đo 3 / 3, agent phần chung 19/12) -> ô trong chữ thập của nó phải báo nguy từ giờ bom máy nổ, và không báo mãi tới +60 s
    n, ban, tam, q, s, sk = ban_tay(TRONG, bong=[(7, 3, 0.1, 5), (4, 3, 2.5, 5)], suc=5, so_bong=9, toc=10, may=[(11, 9)]); xa = next(i for i, z in ban.bong.items() if z.o == (7, 3)); n.cua.xa = frozenset({xa}); lich = n.cua._lich()[1]; ks = [k for k in lich.o.get((7, 5), ()) if k.nguon == xa]
    xem("Bóng điều khiển nằm trong tia bom máy: ô trong chữ thập của nó nguy từ lúc bom máy nổ (~0,48 s)", bool(ks) and 0.3 < ks[0].som - s["t"] < 0.6 and ks[0].muon - s["t"] < 2.0, [(round(k.som - s["t"], 2), round(k.muon - s["t"], 2), k.loai) for k in lich.o.get((7, 5), ())])
    n, ban, tam, q, s, sk = ban_tay(TRONG, bong=[(7, 3, 0.1, 5), (4, 9, 2.5, 5)], suc=5, so_bong=9, toc=10, may=[(11, 9)]); xa = next(i for i, z in ban.bong.items() if z.o == (7, 3)); n.cua.xa = frozenset({xa}); lich = n.cua._lich()[1]
    xem("Bóng điều khiển KHÔNG nằm trong tia nào: không tự nổ, không báo nguy", not [k for k in lich.o.get((7, 5), ()) if k.nguon == xa], lich.o.get((7, 5)))
    # nối sát nhất: giảm dần giờ còn lại của gốc tới khi cửa không cho thả; mình đứng ngã tư, đang chạy ra khỏi ô theo hướng dọc / ngang
    print("\nNỐI SÁT NHẤT cửa còn cho (giây từ lúc BẤM tới giờ nổ trung vị của gốc):")
    for toc in (6, 8, 10):
        for ten, lech, h in (("đứng giữa ô", (0, 0), None), ("nửa ô: lệch 10 px theo hướng chạy", (10, 0), 0)):
            nho = None
            for k in range(90, 10, -1):
                n, ban, tam, q, s, sk = ban_tay(["..............."] * 6 + [".......M......."] + ["..............."] * 6, bong=[(7, 4, 2.975 - k / 100, 5)], suc=7, so_bong=9, toc=toc, lech=lech); ok = n.cua.duyet_don(n.ban.minh.x, n.ban.minh.y, h, 5)
                if not ok[0]: break
                nho = k / 100
            print(f"  tốc {toc}, {ten}: {nho} s (cửa bác ở {k / 100}: {ok[1]})")
    print("\nĐẠT HẾT" if not loi else "\nCÒN SAI: " + "; ".join(loi)); return not loi


def giong(files):
    tsp = doc_tsp(); tsp["danh"] = False; ok = True
    for f in files:
        so = SoDo(); ts = mo_xe.doc_json("thong_so_choi.json"); ng = NguonPhatLai(f, 0); a = [Ban(so), Tam(so), BoNao(so, copy.deepcopy(ts), True)]; b = [Ban(so), Tam(so), NaoPro(so, copy.deepcopy(ts), tsp, None, True)]; g1 = g2 = None; n = khac = 0
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            n += 1
            if n % 2: pass
            s1 = a[0].cap_nhat(m); a[1].cap_nhat(a[0], s1); q1 = a[2].quyet(a[0], a[1], ng.s, s1, g1); g1 = q1.huong
            s2 = b[0].cap_nhat(m); b[1].cap_nhat(b[0], s2); q2 = b[2].quyet(b[0], b[1], ng.s, s2, g2); g2 = q2.huong; khac += q1 != q2
            if n >= 12000: break
        print(os.path.basename(f), n, "nhịp, khác", khac); ok &= not khac
    return ok


def cham(files):
    """chấm như nao/kiem_choi.py rồi TỰ PHÂN LOẠI từng ca sai: đang có khiên lúc tia tới / bóng nổ SỚM hơn lịch lúc quyết (do việc xảy ra sau đó: thả thêm, kích, phi tiêu) / SAI THẬT"""
    import contextlib, io, re
    tsp = doc_tsp(); nho = {}
    class Pro(NaoPro):
        def __init__(self, so, ts, xem=False): super().__init__(so, ts, tsp, None, xem)
        def quyet(self, ban, tam, s, sks, giu):
            q = super().quyet(ban, tam, s, sks, giu)
            if q.viec != "ngoai" and hasattr(self.cua, "lich"):
                g = round(s["gio"], 2); now = s["t"]; nho.setdefault(g, {i: (a - now, b - now, ban.bong[i].o if i in ban.bong else None) for i, (a, b, _) in self.cua.lich.du_bao.items()}); m = ban.minh; tay_tu[0] = (tay_tu[0] if tay_tu[0] is not None else any(0 <= now - t < 0.7 for t in tay)) if m.khien else None; m.khien and (kh if tay_tu[0] else kt).add(int(s["gio"] * 20))      # kh = khiên bấm tay, kt = khiên TỰ ĐỘNG (bản ghi dính thật ở đó)
            return q._replace(viec="farm") if q.viec in ("don", "mua", "khoan", "noi", "nem", "ra_kip", "dinh", "nhay") or q.viec == "nhat" and q.dich >= 0 and self.san.khoang[q.dich] else q      # tới nơi là thả rồi đi, không trú
    mo_xe.BoNao = Pro; kc.BoNao = Pro
    tong = 0
    for f in files:
        import gzip, json; tay = [json.loads(l)["t"] for l in gzip.open(f, "rt") if '"sk":"pro_bam"' in l and 'shield"' in l]
        nho.clear(); kh = set(); kt = set(); tay_tu = [None]; ra = io.StringIO(); dem = {"khien_tay": 0, "khien_tu_dong_vua_cuu": 0, "no_som_do_viec_sau": 0, "bong_bi_da_di": 0, "SAI_THAT": 0}; that = []
        goc = kc.print if hasattr(kc, "print") else print; ds = []
        kc.print = lambda *a, **k: ds.append(a)
        try:
            with contextlib.redirect_stdout(ra): kc.cham_ban_ghi([f])
        finally: kc.print = goc
        for a in ds:
            if len(a) < 18 or not str(a[1]).endswith(".jsonl.gz"): continue
            gio, sau, id, no = a[2], a[11], a[13], a[16]; du = nho.get(gio, {}).get(id)
            if any(int((gio + sau + e) * 20) + k in kh for e in (0.0,) for k in (-1, 0, 1)): dem["khien_tay"] += 1
            elif any(int((gio + sau) * 20) + k in kt for k in (-1, 0, 1)): dem["khien_tu_dong_vua_cuu"] += 1
            elif du and no < du[0] + 0.03: dem["no_som_do_viec_sau"] += 1
            elif du and du[2] and du[2] != a[14]: dem["bong_bi_da_di"] += 1
            else: dem["SAI_THAT"] += 1; that.append((a[1:], "lịch lúc đó", du and tuple(round(z, 2) for z in du[:2])))
        print(os.path.basename(f), [str(a[0]) for a in ds if a and "thời gian" in str(a[0])], dem)
        for z in that: print("   SAI THẬT", *z)
        tong += len(that)
    return tong


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--ban-tay", action="store_true"); ap.add_argument("--giong", nargs="*"); ap.add_argument("--ban-ghi", nargs="*"); a = ap.parse_args(); ok = True
    if not a.ban_tay and not a.giong and not a.ban_ghi: ap.error("cần --ban-tay, --giong FILE hoặc --ban-ghi FILE (không có gì để kiểm)")
    if a.ban_tay: ok &= kiem_tay()
    if a.ban_tay:
        ok &= kiem_kip()
        ok &= kiem_o_cu()
        ok &= kiem_goc()
        ok &= kiem_dinh_khien()
        import kiem_canh; hong_c = []; kiem_canh.kiem(lambda ten, dung, *ct: (print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct)), dung or hong_c.append(ten))); ok &= not hong_c      # để CUỐI: bàn cảnh thay đồng hồ của não
        from vong_pro import VongPro
        s = {"nguoi": [{"id": "toi", "minh": True}, {"id": "m1", "minh": False}], "bong": [(1, 2, 3, 0, 0, 5, "A"), (2, 4, 3, 0, 0, 5, "B"), (3, 5, 3, 0, 0, 5, "")]}; s1, _ = VongPro._mot_kieu(None, s, {"toi": "A", "m1": ""}, None); VongPro.kieu_minh = set()
        s2, _ = VongPro._mot_kieu(None, s, {"toi": "A", "m1": "B"}, None); VongPro.kieu_minh = set(); dung = [b[6] for b in s1["bong"]] == ["A", "A", ""] and [b[6] for b in s2["bong"]] == ["A", "B", ""]
        print("ĐẠT " if dung else "SAI ", "skin bóng 2 kiểu: bóng kiểu thứ hai vẫn là của mình, bóng máy và bóng người khác thì không"); ok &= dung
        import kiem_luot; hong = []; kiem_luot.kiem(lambda ten, dung, *ct: (print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct)), dung or hong.append(ten))); ok &= not hong
    if a.giong: ok &= giong(a.giong)
    if a.ban_ghi: ok &= not cham(a.ban_ghi)      # có SAI_THAT là bài kiểm THẤT BẠI
    sys.exit(0 if ok else 1)
