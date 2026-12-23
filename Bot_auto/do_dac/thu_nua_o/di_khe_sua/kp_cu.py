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


def kiem_nua_o():
    """BƯỚC 2 GÓI B (21/12/2026): thước nửa ô, gỡ kẹt sát ranh (054445), quả nối cuối THẢ LỆCH từ góc dưới ô. Bàn dựng tay + chạy khép kín vài giây, không đụng game.
    Bộ số: tai_lieu/phan_tich/20261221_so_nua_o_tu_ban_ghi.md. Ca nào cũng phải SAI trên bản trước gói B (không có nua_o / không có sự kiện pro_tha_lech, pro_go_ranh)"""
    import contextlib, io
    import nguy
    from duong import o_phu, tam_px
    from kieu import Bong
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO())
    def xem(ten, ham):
        nonlocal ok
        try: dung, *ct = ham()
        except Exception as e: dung, ct = False, [repr(e)]
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
    # ---- 1. thước (a): bom rơi ô nào. Ô (7, 6): tâm (300, 260)
    def thuoc_a():
        import nua_o
        i = 6 * COT + 7; a = nua_o.bom_roi(312.0, 273.7); b = nua_o.bom_roi(313.2, 279.8); c = nua_o.bom_roi(300.0, 246.2); d = nua_o.bom_roi(315.5, 274.1, 334.0, 0.0); e = nua_o.bom_roi(315.0, 260.0, -334.0, 0.0, gx=334.0, gy=0.0); f = nua_o.bom_roi(305.0, 260.0, 334.0, 0.0)
        return (a == (i, True) and b[0] == i + COT and c == (i, True) and not d[1] and not e[1] and f == (i, True)), a, b, c, d, e, f
    xem("thước (a): đứng yên lệch (12 ; 13,7) và lệch lên 13,8 -> chắc ô đang đứng; lệch xuống 19,8 -> hàng dưới; đang chạy ra ranh ở +15,5 hoặc vừa đảo chiều ở +15 -> không chắc; chạy ở +5 -> chắc", thuoc_a)
    # ---- 2. thước (b): luật một phần ba, cộng mọi ô có tia
    def thuoc_b():
        import nua_o
        hang = [(c, 6) for c in range(5, 10)]; thap = hang + [(7, r) for r in (4, 5, 7, 8)]
        a = nua_o.dinh(300.0, 270.0, hang); b = nua_o.dinh(300.0, 263.0, hang); c = nua_o.dinh(319.0, 290.0, [(7, 7), (8, 7)]); d = nua_o.dinh(326.0, 273.5, thap); e = nua_o.dinh(316.0, 274.7, thap); f = nua_o.chong(319.0, 290.0, [(7, 7)]), nua_o.chong(319.0, 290.0, [(8, 7)])
        return (not a and b and c and f[0] < 316 and f[1] < 316 and not d and e), a, b, c, d, e, f
    xem("thước (b): tia ngang ở hàng mình, lệch xuống 10 px không dính, 3 px dính; vắt 2 ô cùng có tia (mỗi ô < 316, tổng 480) dính; chữ thập tại ô mình: góc dưới (26 ; 13,5) không dính, (16 ; 14,7) sát ngưỡng thì thước báo dính", thuoc_b)
    # ---- 3. kẹt sát ranh như 054445: việc farm tại chính ô đứng, thùng bên trái, giữ phím trái, thân lệch tâm -> trong 1 s phải có Space hoặc lệnh nhích
    def ket(lech):
        with im(): n, ban, tam, q, s, sk = ban_tay(kc.ve("#...", "xM..", "#.##", "#..#"), suc=2, so_bong=2, toc=10, lech=lech)      # ô chéo trên là tường: ép thùng không bị game trượt làn (054445 đứng yên 140 s)
        qs = [q]; xong = lambda: any(k in ("pro_don", "pro_go_ranh") for k, _ in sk)      # nhịp dựng bàn (chưa giữ phím nào) cũng tính
        with im():
            for k in range(120):                                             # 1 s, thân không nhúc nhích (ép thùng), phím đang giữ = trái như trận thật
                if xong(): break
                t = s["t"] + 0.0083; s = {**s, "t": t, "gio": s["gio"] + 0.0083}; m = ban.mau._replace(t=t, gio=s["gio"]); sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); q = n.quyet(ban, tam, s, sks, 1); qs.append(q)
        return n, qs, sk
    def ket_len():
        n, qs, sk = ket((0, -13.8)); d = [v for k, v in sk if k == "pro_don"]; g = [v for k, v in sk if k == "pro_go_ranh"]
        return bool(d) and all(z["kieu"] == "farm" and z["lech"] == (0, -14) for z in d) and len(qs) <= 3 and len(g) == len(d) and all(z["kieu"] == "dat" for z in g), len(qs), d, g, qs[-1].bac      # bàn dựng (chế độ xem, bom không hiện thật) có thể bấm 2 lần cách nhau 3,2 s: đều phải là quả farm tại chỗ lệch đó
    xem("kẹt sát ranh 054445 (farm tại ô đứng, lệch LÊN 13,8 px, ép phím vào thùng): thước chắc ô -> đặt ngay, không đứng im", ket_len)
    def ket_xuong():
        n, qs, sk = ket((0, 17.5)); q = qs[-1]
        return not q.space and q.huong == 3 and len(qs) <= 3 and any(k == "pro_go_ranh" and v["kieu"] == "nhich" for k, v in sk), len(qs), q.viec, q.huong, q.space, q.bac, [k for k, _ in sk][-3:]
    xem("kẹt sát ranh, lệch XUỐNG 17,5 px (thước không chắc ô): không đặt, nhích LÊN ngay về điểm đặt được, có ghi pro_go_ranh", ket_xuong)
    def giu_cho():
        with im(): n, ban, tam, q, s, sk = ban_tay(["..............."] * 6 + [".......M......."] + ["..............."] * 6, suc=5, so_bong=9, toc=10, lech=(15, 0))
        i0 = 6 * COT + 7; n.giu_ranh = (n.now, i0); n.cua.giu = None; ra = n._giu_sau_ranh(ban, q._replace(huong=0, bac="")); n.giu_ranh = (n.now, i0); vao = n._giu_sau_ranh(ban, q._replace(huong=1, bac=""))
        n.giu_ranh = (n.now - 0.2, i0); het = n._giu_sau_ranh(ban, q._replace(huong=0, bac=""))
        return ra.huong is None and ra.bac == "giu_cho_bom" and vao.huong == 1 and het.huong == 0 and n.giu_ranh is None, ra.huong, ra.bac, vao.huong, het.huong
    xem("vừa Space sát ranh (lệch ngang +15): nhịp sau muốn chạy RA phía ranh thì đứng yên chờ game chốt ô bom; chạy vào trong thì cứ đi; quá 0,2 s thì thôi giữ", giu_cho)
    # ---- 4. quả nối cuối THẢ LỆCH: bàn trống, gốc của mình ở (7, 3) còn ~1,4 s, máy đứng (11, 7); chạy khép kín tới 1 s sau lúc gốc nổ
    def chay(hang=None, toc=10, tat=False, doi_toc=None, dai=2.45):
        """-> {bam: [(giây trước giờ gốc nổ, ô, (lệch ngang, lệch dọc))], dinh: thân có >= 316 px² trên ô có tia lúc tia cháy, o_bom: ô bom thật của các lần bấm, sk}. Phím ăn trễ 1 nhịp; bom hiện sau 0,08 s ở ô chứa (x, y + 4) lúc bấm"""
        H = hang or (["..............."] * 6 + [".......M......."] + ["..............."] * 6)
        import random, time as _time, vong_noi; np_ = sys.modules["nao_pro"]
        class DongHo:                                                        # như bàn cảnh (do/canh.py): ngân sách giờ của não tất định, máy bận hay rảnh đều ra y hệt
            n = 0
            def perf_counter(self): DongHo.n += 1; return 1e6 + DongHo.n * 25e-6
            def __getattr__(self, k): return getattr(_time, k)
        cu_np, cu_vn = np_.time, vong_noi.time; np_.time = vong_noi.time = DongHo(); random.seed(2112)
        try: return _chay(H, toc, tat, doi_toc, dai, DongHo)
        finally: np_.time, vong_noi.time = cu_np, cu_vn
    def _chay(H, toc, tat, doi_toc, dai, DongHo):
        with im(): n, ban, tam, q, s, sk = ban_tay(H, bong=[(7, 3, 1.6, 5)], suc=5, so_bong=9, toc=toc, may=[(11, 7)], xem=False)
        if tat: n.cua.nl["tha_lech"] = False
        x, y = ban.minh.x, ban.minh.y; giu = None; t0 = s["t"]; bong = list(ban.mau.bong); cho = []; ma = 100; dt = 0.0083; goc = bong[0]; t_no = t0 + 2.975 - 1.6; no = False; tia = set(); dinh = False; bam = []; o_bom = []
        with im():
            while s["t"] - t0 < dai:
                t = s["t"] + dt; DongHo.n = 0
                if doi_toc and t_no - t < doi_toc[0]: toc = doi_toc[1]
                for z in list(cho):
                    if t >= z[0]: cho.remove(z); ma += 1; bong.append(Bong(ma, z[1] % COT, z[1] // COT, 0, 0, 5, "B")); o_bom.append(z[1])
                if not no and t >= t_no:
                    no = True; tia = set(o_phu(ban.luoi, goc.r * COT + goc.c, goc.pw)[0]); con = []
                    for b in bong:                                           # nổ lây 1 lớp
                        if b.r * COT + b.c in tia: tia |= set(o_phu(ban.luoi, b.r * COT + b.c, 5)[0])
                        else: con.append(b)
                    bong = con
                ng = [dict(z) for z in s["nguoi"]]; ng[0].update(x=x, y=y, x2=x, y2=y, toc=toc); s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng}; cu = ban.mau
                m = cu._replace(t=t, gio=s["gio"], nguoi=tuple(z._replace(x=x, y=y, x2=x, y2=y, toc=toc) if k == 0 else z for k, z in enumerate(cu.nguoi)), bong=tuple(bong)); sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); q = n.quyet(ban, tam, s, sks, giu)
                if no and t <= t_no + 0.45 and nguy.trung_hop(x, y, [(i % COT, i // COT) for i in tia], n.so): dinh = True      # chỉ chấm 0,45 s đầu: bàn này không dựng tia thật vào mẫu, não chỉ tự nhớ vùng nổ 0,5 s
                if q.space: i = o_cua(x, y); bam.append((round(t_no - t, 3), i, (round(x - tam_px(i)[0], 1), round(y - tam_px(i)[1], 1)))); cho.append((t + 0.08, int((y + 4) // 40) * COT + int(x // 40)))
                cu_, giu = giu, q.huong
                if cu_ is not None: x += VEC[cu_][0] * 33.3 * toc * dt; y += VEC[cu_][1] * 33.3 * toc * dt
        return dict(bam=bam, dinh=dinh, o_bom=o_bom, sk=sk, lech=[v for k, v in sk if k == "pro_tha_lech"], kq=[v for k, v in sk if k == "pro_tha_lech_kq"], noi=[z for z in bam if any(k == "pro_don" and v["kieu"].startswith("vong") and v["o"] == z[1] and abs(v["truoc"] + 0.09 - z[0]) < 0.01 for k, v in sk)])      # noi = các lần bấm là quả của vòng nối
    nho = {}
    def lay(ten, **k):
        if ten not in nho: nho[ten] = chay(**k)
        return nho[ten]
    def du_dk():
        a = lay("bat"); b = lay("tat", tat=True); l = a["lech"]; kq = a["kq"]
        dung = len(l) == 1 and len(a["noi"]) == 1 and len(b["noi"]) == 1 and not b["lech"] and a["noi"][0][0] <= b["noi"][0][0] - 0.03 and l[0]["hien_truoc"] >= 0.2 and l[0]["huong"] is None and l[0]["px"][1] >= 9 and a["o_bom"][a["bam"].index(a["noi"][0])] == l[0]["o"] and not a["dinh"] and not b["dinh"] \
            and len(kq) == 1 and kq[0]["dung_o"] and kq[0]["no_cung"] and not kq[0]["dinh"] and not any(k == "pro_het_duong" for k, _ in a["sk"])
        return dung, a["noi"], b["noi"], l, kq, a["dinh"], a["bam"], a["o_bom"]
    xem("thả lệch đủ điều kiện: đứng yên ở góc dưới ô nối, bấm MUỘN hơn cửa cũ >= 0,03 s (quả vẫn hiện trước nổ >= 0,20 s), bom đúng ô, nổ cùng gốc, lúc tia cháy thân không dính, không báo hết đường; có pro_tha_lech + pro_tha_lech_kq", du_dk)
    def thieu_o():
        a = lay("bat"); c = lay("thieu", hang=["..............."] * 6 + [".......M......."] + ["..............."] + ["......#.#......"] + ["..............."] * 4); b = lay("tat", tat=True)
        return len(a["lech"]) == 1 and not c["lech"] and not c["dinh"] and all(z[0] >= b["noi"][0][0] - 0.02 for z in c["noi"]) and not any(k == "pro_het_duong" for k, _ in c["sk"]), c["noi"], b["noi"], c["lech"], c["dinh"]
    xem("thiếu ô đáp (hai ô chéo dưới ô nối là tường): không thả lệch, quả nối (nếu thả) không muộn hơn cửa cũ, không dính, không hết đường", thieu_o)
    def toc_thap():
        a = lay("bat"); c = lay("toc6", toc=6); d = lay("doi_toc", doi_toc=(0.8, 9))
        return len(a["lech"]) == 1 and not c["lech"] and not d["lech"] and not c["dinh"] and not d["dinh"], c["noi"], d["noi"], c["lech"], d["lech"], c["dinh"], d["dinh"]
    xem("tốc thấp (tốc 6) / tốc vừa đổi 0,5 s trước lúc bấm (10 -> 9, kiểu Sâm hết): không thả lệch, không dính", toc_thap)

    def trong(lech):
        with im():
            return ban_tay(["..............."] * 6 + [".......M......."] + ["..............."] * 6,
                           suc=5, so_bong=9, toc=10, lech=lech)

    def co_huong():
        n, b, _, q, _, sk = trong((13.6, -5))
        n.cua.ket = (97, n.now-0.6, b.minh.x, b.minh.y)
        q = q._replace(viec="mua", dich=97, bac="sat_ranh", huong=0, space=False)
        ra = n._go_ranh(b, q)
        return ra == q and not any(k == "pro_go_ranh" for k, _ in sk), ra
    xem("đang múa có hướng phải thì không nhích hay nhả dù đứng sát ranh", co_huong)

    def hop_cu():
        n, b, _, q, _, _ = trong((13.6, -5))
        x, y = b.minh.x, b.minh.y
        c = n.cua; c.giu = None
        a = c.duyet_dat(x, y, None, 2)[:2]
        c.ket = (97, n.now-0.49, x, y)
        b1 = c.duyet_dat(x, y, None, 2)[:2]
        c.ket = (97, n.now-0.51, x, y)
        b2 = c.duyet_dat(x+1.1, y, None, 2)[:2]
        d = c.duyet_dat(x, y, None, 2)[:2]
        return a == b1 == b2 == (False, "sat_ranh") and d[0], a, b1, b2, d
    xem("quả thường dùng hộp cũ, chỉ nới sau 0,5 s kẹt trong 1 px", hop_cu)

    def han_thuong():
        from types import SimpleNamespace
        n, b, _, _, _, sk = trong((10, 12))
        t = n.now; no = t+0.34
        n.kh = dict(o=97, no=no, tha=t-0.099, p=1., k=0, day=(97,), v=None, x=1., moi=0)
        n.lech = dict(t_bam=None, s=1, o=97, no=no, thay=t, D=113)
        n.td.no_luc = lambda *a: (no, [(1, 0, 0, 0, True)], {}, 0)
        n._doan_dich = lambda s: SimpleNamespace(loi_ich=lambda *a: 1., phu=lambda *a: 1.)
        n.cua.duyet_don = lambda *a, **kw: (True, "", 0.06)
        n._lech_goc = lambda: True
        n._duyet_sau = lambda *a: ""
        r = n._dat_vong(b.minh.x, b.minh.y, 1, 97, 2, 0)
        return r and r[1] and not any(k == "pro_tha_lech" for k, _ in sk), r
    xem("tới hạn cửa thường, thân còn chạy thì đặt thường ngay nhịp này", han_thuong)

    def nhip_dai(dt_mau=0.035, dt_tinh=None):
        from unittest.mock import patch
        cu = NaoPro._lech_cho
        def cham(n, i):
            n.dt_mau = dt_mau
            if dt_tinh is not None: n.dt_tinh = dt_tinh
            return cu(n, i)
        with patch.object(NaoPro, "_lech_cho", cham): a = chay()
        return not a["lech"] and a["noi"] == lay("tat", tat=True)["noi"], a["noi"], a["lech"]
    xem("nhịp 35 ms (máy bận) không vào góc, không thả lệch, giữ quả thường", nhip_dai)      # trước việc thêm 21/12 ca này dùng 13 ms (ngưỡng chung nhip_max 12 ms); nay ngưỡng mẫu là nua_o.nhip_dai 30 ms
    def nhip_tach():
        from unittest.mock import patch
        cu = NaoPro._lech_cho
        def lo_khung(n, i): n.dt_mau = 0.017; return cu(n, i)
        with patch.object(NaoPro, "_lech_cho", lo_khung): a = chay()
        b = nhip_dai(0.008, 0.015); c = nhip_dai(0.035)
        return len(a["lech"]) == 1 and not a["dinh"] and b[0] and c[0], a["lech"], a["noi"], b, c
    xem("chốt máy bận tách hai ngưỡng (việc thêm sau lô 11): hai mẫu cách 17 ms (lỡ một khung hình) thì VẪN thả lệch, không dính; cách 35 ms hoặc não tính 15 ms thì bỏ, giữ quả thường", nhip_tach)

    def goc_cheo():
        import nua_o
        z = nua_o.tia_trung(319, 276, [82, 96, 97, 98, 112], 334)
        return z[0] and z[1] == 359, z
    xem("sai số góc chữ thập (+19,+16) ở tốc 334 phải tính cả (-4,-4)", goc_cheo)
    return ok


def kiem_goi_c():
    """BƯỚC 2 GÓI C (21/12/2026): Phi tiêu / Bóng điều khiển từ tư thế ĐỨNG LỆCH, giữ hướng sau ném, kích chờ đủ 120 ms. Bàn dựng tay + chạy khép kín (phím ăn trễ 1 nhịp), không đụng game.
    Ca nào cũng phải SAI trên bản trước gói C (e4ed044: không có lối lệch, không có sự kiện pro_nem_lech_* / pro_nem_kq / pro_kip_kq, kích ngay khi cửa cho, giữ mặt chỉ khi duyet_di cho)"""
    import contextlib, io, random, time as _time
    import nguy, nua_o, vong_noi
    from duong import o_phu, tam_px
    from kieu import Bong
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); TRONG = ["..............."] * 6 + [".......M......."] + ["..............."] * 6; i0 = 6 * COT + 7; np_ = sys.modules["nao_pro"]
    def xem(ten, ham):
        nonlocal ok
        try: dung, *ct = ham()
        except Exception as e:
            import traceback; dung, ct = False, [repr(e), traceback.format_exc()[-600:]]
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
    class DongHo:                                                            # ngân sách giờ của não tất định (như bàn cảnh): máy bận hay rảnh đều ra y hệt
        n = 0
        def perf_counter(self): DongHo.n += 1; return 1e6 + DongHo.n * 25e-6
        def __getattr__(self, k): return getattr(_time, k)
    def ban(bong, may, lech=(0, 0), hang=None, doi=None, toc=10):
        with im(): n, b, tam, q, s, sk = ban_tay(hang or TRONG, bong=bong, suc=7, so_bong=9, toc=toc, may=may, lech=lech)
        n.o_do, n.tui = ["dart", "remote"], {"dart": 3, "remote": 3}; n.mon.khi.nem = lambda dg: True      # chỉ thử phần AN TOÀN + cách bấm: phần chấm "đáng ném không" coi như đạt
        if bong and bong[0][:2] in ((10, 6), (14, 6), (7, 9)): n.mon.ts["nem_bom_dich"] = True  # bàn Phi tiêu cũ dùng bom máy
        for k, v in (doi or {}).items(): n.tsp["mon"][k] = v
        del sk[:]; n.bam = []; return n, b, tam, q, s, sk
    def chay(n, b, tam, s, giu, dai, no=None, toc=10, dat_kip=False):
        """đi đúng phím não trả, phím ăn trễ 1 nhịp. no = (id bóng, giây sau lần bấm món đầu tiên thì nó nổ). dat_kip: 'remote' được bấm thì 0,07 s sau Bóng điều khiển hiện ở ô chứa (x, y + 4), Space kích thì 0,15 s sau nó nổ.
        -> nhật ký [(t, x, y, hướng, Space, món bấm, việc, bác)], dính (thân >= 316 px² trên ô có tia trong 0,45 s sau lúc nổ), giờ bấm món đầu, giờ nổ"""
        cu_np, cu_vn = np_.time, vong_noi.time; np_.time = vong_noi.time = DongHo(); random.seed(2112)
        try:
            x, y = b.minh.x, b.minh.y; bong = list(b.mau.bong); dt = 0.0083; nk = []; t_bam = None; t_no = None; tia = set(); dinh = False; hien = None; kip = None; t_kich = None
            with im():
                for _ in range(int(dai / dt)):
                    t = s["t"] + dt; DongHo.n = 0
                    if hien and t >= hien[0]: kip = 900; bong.append(Bong(kip, hien[1] % COT, hien[1] // COT, 0, 0, 7, "B")); hien = None
                    z = (no[0], t_bam + no[1]) if no and t_bam is not None else (kip, t_kich + 0.15) if kip and t_kich is not None else None
                    if z and t_no is None and t >= z[1]: q_ = next(q for q in bong if q.id == z[0]); t_no = t; tia = set(o_phu(b.luoi, q_.r * COT + q_.c, q_.pw)[0]); bong = [q for q in bong if q.id != z[0]]
                    ng = [dict(q) for q in s["nguoi"]]; ng[0].update(x=x, y=y, x2=x, y2=y)
                    s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng, "bong": [tuple(q[:7]) for q in bong], "tho": {"bong": [bytes(0x5c) + (b"\x01" if q.id == kip else b"\x00") for q in bong]}}; cu = b.mau
                    m = cu._replace(t=t, gio=s["gio"], nguoi=tuple(q._replace(x=x, y=y, x2=x, y2=y) if j == 0 else q for j, q in enumerate(cu.nguoi)), bong=tuple(bong)); sks = b.cap_nhat(m); tam.cap_nhat(b, sks); q = n.quyet(b, tam, s, sks, giu)
                    if n.bam and t_bam is None: t_bam = t
                    if dat_kip and "remote" in n.bam: hien = (t + 0.07, int((y + 4) // 40) * COT + int(x // 40))
                    if q.space and kip and t_kich is None: t_kich = t
                    if t_no is not None and t <= t_no + 0.45 and nguy.trung_hop(x, y, [(i % COT, i // COT) for i in tia], n.so): dinh = True
                    nk.append((t, x, y, q.huong, q.space, list(n.bam), q.viec, q.bac)); cu_, giu = giu, q.huong
                    if cu_ is not None: x += VEC[cu_][0] * 33.3 * toc * dt; y += VEC[cu_][1] * 33.3 * toc * dt
            return dict(nk=nk, dinh=dinh, t_bam=t_bam, t_no=t_no, t_kich=t_kich, s=s)
        finally: np_.time, vong_noi.time = cu_np, cu_vn
    ten = lambda sk, k: [v for a, v in sk if a == k]
    # ---- 1. ném NGANG: bom máy cách 3 ô cùng hàng, mình giữa ô trong tầm nó (bản trước: cửa bác, KHÔNG ném). Bản mới: xuống điểm lệch, quay mặt, đứng yên, ném, đứng tiếp tới khi tia tắt
    nho = {}
    def ngang(doi=None):
        k = repr(doi)
        if k not in nho:
            n, b, tam, q, s, sk = ban([(10, 6, 1.2, 9)], [(11, 6)], doi=doi); n.giu_h = 0; bom = next(i for i, z in b.bong.items() if z.o == (10, 6))
            with im(): r = n.mon._nem(b.minh.x, b.minh.y, 0, i0)
            nho[k] = (n, sk, r, chay(n, b, tam, s, 0, 1.9, no=(bom, 0.24)), list(n.bam))
        return nho[k]
    def nem_ngang():
        n, sk, r, a, bam0 = ngang(); nk = a["nk"]; mon = [v for v in ten(sk, "pro_mon") if v["kieu"] == "nem"]; kq = ten(sk, "pro_nem_kq"); sau = [z for z in nk if a["t_bam"] is not None and a["t_bam"] <= z[0] <= (a["t_no"] or 0) + 0.45]
        dung = r == (False, "nem_lech_vao") and len(ten(sk, "pro_nem_lech_vao")) == 1 and sum("dart" in z[5] for z in nk) == 1 and len(mon) == 1 and mon[0]["loi"] == "lech" and 9.2 <= mon[0]["px"][1] <= 14.0 and mon[0]["chong"] < 316 \
            and a["t_no"] is not None and sau and all(z[3] is None and not z[4] for z in sau) and max(abs(z[1] - sau[0][1]) + abs(z[2] - sau[0][2]) for z in sau) < 0.01 and not a["dinh"] and not ten(sk, "pro_het_duong") \
            and len(kq) == 1 and kq[0]["loi"] == "lech" and kq[0]["trung"] and not kq[0]["dinh"] and (kq[0]["huong_sau"] is None or kq[0]["huong_sau"] >= 0.5) and kq[0]["du"] and a["t_bam"] - nk[0][0] <= 0.3      # huong_sau: phím hướng kế tiếp chỉ có SAU khi tia tắt
        return dung, r, mon, kq, a["dinh"], a["t_bam"] and round(a["t_bam"] - nk[0][0], 3), [(round(z[1] - 300, 1), round(z[2] - 260, 1), z[3], z[5]) for z in nk[:16]], [k for k, _ in sk]
    xem("ném NGANG từ điểm lệch xuống (bom máy cách 3 ô, mình trong tầm nó): ra điểm lệch 9,2-14 px, quay mặt, đứng yên rồi ném; quả nổ, không dính, KHÔNG rẽ (không phím hướng nào tới khi tia tắt); có pro_mon loi = lech + pro_nem_kq", nem_ngang)
    # ---- 2. ném DỌC: bom cách 3 ô phía dưới cùng cột, thân đã lệch ngang 19,4 px về phía cột sạch (bản trước: lệch làn > 12 px là không ném)
    def nem_doc():
        n, b, tam, q, s, sk = ban([(7, 9, 1.2, 9)], [(7, 10)], lech=(19.4, 0)); n.giu_h = 2; bom = next(i for i, z in b.bong.items() if z.o == (7, 9))
        with im(): r = n.mon._nem_xet(b.minh.x, b.minh.y, 2, i0); mo = r is not None and n.mon._nl_mo(b.minh.x, b.minh.y, 2, i0, *r[:4])
        a = chay(n, b, tam, s, 2, 1.9, no=(bom, 0.24)); nk = a["nk"]; mon = [v for v in ten(sk, "pro_mon") if v["kieu"] == "nem"]; kq = ten(sk, "pro_nem_kq"); sau = [z for z in nk if a["t_bam"] is not None and a["t_bam"] <= z[0] <= (a["t_no"] or 0) + 0.45]
        dung = mo and len(mon) == 1 and mon[0]["loi"] == "lech" and 18.9 <= mon[0]["px"][0] < 20 and mon[0]["huong"] == 2 and sau and all(z[3] is None for z in sau) and not a["dinh"] and len(kq) == 1 and kq[0]["trung"] and not kq[0]["dinh"] and not ten(sk, "pro_het_duong")
        return dung, mo, mon, kq, a["dinh"], [(round(z[1] - 300, 1), round(z[2] - 260, 1), z[3], z[5]) for z in nk[:10]], [k for k, _ in sk]
    xem("ném DỌC từ điểm lệch ngang 19,4 px (bom cách 3 ô phía dưới cùng cột): quay mặt xuống, đứng yên, ném; quả nổ, không dính, không rẽ", nem_doc)
    # ---- 3. hàng dưới có tia trong quãng đó: không dùng lối lệch (bom thứ hai ở hàng dưới sắp nổ, tia nó quét ô ngay dưới chân)
    def hang_duoi():
        n, b, tam, q, s, sk = ban([(10, 6, 1.2, 9), (4, 7, 2.5, 5)], [(11, 6)]); n.giu_h = 0
        with im(): r = n.mon._nem(b.minh.x, b.minh.y, 0, i0)
        kh = ten(sk, "pro_nem_lech_khong")
        return n.mon.nl is None and not ten(sk, "pro_nem_lech_vao") and len(kh) == 1 and kh[0]["vi"] == "tia_ben" and r != (False, "nem_lech_vao") and len(ngang()[1]) > 0 and ngang()[2] == (False, "nem_lech_vao"), r, kh, list(n.bam)
    xem("hàng dưới có tia trong quãng quả đích nổ (bom khác ở hàng dưới sắp nổ): KHÔNG dùng lối lệch (pro_nem_lech_khong vi = tia_ben), cùng bàn không có quả đó thì dùng", hang_duoi)
    # ---- 4. giữ hướng sau ném: (a) hành lang kín, không có điểm lệch, giữ mặt 50 ms xong hết đường -> KHÔNG ném; (b) cú ném lối rẽ đã được cửa duyệt -> 50 ms sau phím tiêu không đổi phím hướng dù duyet_di bác (cú #128 lô 10)
    def giu_huong():
        n, b, tam, q, s, sk = ban([(10, 6, 0.05, 9)], [(11, 6)], hang=kc.ve("############", "....M......#", "############")); n.giu_h = 0      # ve() đặt M ở cột 7 hàng 5
        o = o_cua(b.minh.x, b.minh.y)
        with im(): ra = n.mon._nem(b.minh.x, b.minh.y, 0, o)
        a_ok = ra is None and not n.bam and n.mon.nl is None
        n, b, tam, q, s, sk = ban([(14, 6, 0.05, 9)], [(13, 6)], doi={"nem_lech": False}); n.giu_h = 0
        with im(): rb = n.mon._nem(b.minh.x, b.minh.y, 0, i0)
        gm = n.giu_mat; goc = n.cua.duyet_di; n.cua.duyet_di = lambda x, y, h, san=None, qua=False: (False, "het_duong_lui") if h == 0 else goc(x, y, h, san, qua)      # dựng lại đúng ca #128: nhịp sau duyet_di bác hướng đang giữ
        a = chay(n, b, tam, s, 0, 0.12); nk = a["nk"]; t0 = nk[0][0] - 0.0083; trong = [z for z in nk if z[0] < t0 + 0.05]; sau = [z for z in nk if z[0] >= t0 + 0.05]
        b_ok = rb == (False, "nem") and len(gm) == 3 and trong and all(z[3] == 0 for z in trong) and any(z[7] == "giu_mat_chac" for z in trong) and any(z[3] != 0 for z in sau)
        n2, b2, tam2, q2, s2, sk2 = ban([(14, 6, 0.05, 9)], [(13, 6)], doi={"nem_lech": False}); n2.giu_h = 0
        with im(): n2.mon._nem(b2.minh.x, b2.minh.y, 0, i0)
        moi = n2._giu_mat_chac(b2, (n2.giu_mat[0], 0, frozenset()), n2.now)      # có bóng mới từ lúc ném: thôi ép giữ
        return a_ok and b_ok and not moi, ra, rb, len(gm), [(round(z[0] - t0, 3), z[3], z[7]) for z in nk[:9]], moi
    xem("giữ hướng sau ném: hành lang kín (không điểm lệch, giữ 50 ms xong hết đường) thì KHÔNG ném; cú ném lối rẽ đã duyệt thì 50 ms đầu không đổi phím hướng dù duyet_di bác (giu_mat_chac), hết 50 ms mới rẽ; có bóng mới thì thôi ép giữ", giu_huong)
    # ---- 5. Bóng điều khiển: Space kích không sớm hơn 120 ms sau phím ĐẶT (cách cũ cũng vậy)
    def kich_120():
        n, b, tam, q, s, sk = ban([(7, 3, 0.3, 2)], [(7, 2)]); id_ = next(iter(b.bong)); now = n.now; x, y = b.minh.x, b.minh.y
        def thu(tre):
            n.cua.xa = frozenset({id_}); n.mon.kip = {"o": 3 * COT + 7, "t": now - tre, "id": id_, "hien": now - 0.01, "dg": None, "bam": now - tre}; n.mon.t_kich = -9.0; n.mon.theo = []; n.cua.dang_no = {}; n.cua.kich_space = False
            with im(): return n.mon.nhip(x, y, None, i0, 5, 0)
        som, du = thu(0.08), thu(0.125); n.tsp["mon"]["kich_sau_dat"] = 0.0; cu = thu(0.08)
        return som == (False, "con_bong_dieu_khien") and du == (True, "kich") and cu == (True, "kich"), som, du, cu
    xem("kích Bóng điều khiển: mới 80 ms sau phím đặt thì CHƯA Space (dù cửa cho), đủ 125 ms thì kích; kich_sau_dat = 0 thì kích ngay như bản trước", kich_120)
    # ---- 5b. Bóng điều khiển kiểu lệch, chạy khép kín: đặt giữa ô, lướt ra góc dưới ô bên, đủ 120 ms + thước cho thì kích, đứng yên, không dính; tắt công tắc thì kích muộn hơn (chạy hết ô)
    def kip(doi=None):
        k = "kip" + repr(doi)
        if k not in nho:
            cu_np, cu_vn = np_.time, vong_noi.time; np_.time = vong_noi.time = DongHo()      # lượt 3 nới luật 22/12 (Claude chính duyệt, chỉ cách chạy): nhịp DỰNG BÀN cũng theo đồng hồ tất định (trước: đồng hồ thật -> hoãn / nhịp nhẹ tuỳ tải máy)
            doi = dict(doi or {}); cd = doi.pop("ca_duong", None)      # Claude chính 22/12 (nới luật): "cách cũ" của ca kip_lech = kip_lech tắt VÀ ca_duong tắt (như các ca "luon tắt"); kỳ vọng không đổi
            try: n, b, tam, q, s, sk = ban([], [(9, 6)], doi=doi)
            finally: np_.time, vong_noi.time = cu_np, cu_vn
            if cd is not None and n.dno: n.dno["ca_duong"] = cd
            n.mon.khi.duoc = lambda *a, **kw: True; n.mon.luot = 2      # nhịp tới xét Bóng điều khiển (loại 0)
            nho[k] = (n, sk, chay(n, b, tam, s, None, 1.6, dat_kip=True))
        return nho[k]
    def kip_lech():
        n, sk, a = kip({"kip_lech": True}); n2, sk2, a2 = kip({"kip_lech": False, "ca_duong": False}); kq = ten(sk, "pro_kip_kq"); mon = [v for v in ten(sk, "pro_mon") if v["kieu"] == "kip"]; mon2 = [v for v in ten(sk2, "pro_mon") if v["kieu"] == "kip"]
        dung = len(ten(sk, "pro_kip_lech_vao")) == 1 and len(mon) == 1 and mon[0]["loi"] == "lech" and mon[0]["dat_kich"] >= 0.12 and not a["dinh"] and a["t_no"] is not None and len(kq) == 1 and not kq[0]["dinh"] and kq[0]["bam_lai"] == 0 and kq[0]["dat_kich"] >= 0.12 \
            and not ten(sk, "pro_het_duong") and not ten(sk2, "pro_kip_lech_vao") and len(mon2) == 1 and mon2[0]["loi"] == "thuong" and mon2[0]["dat_kich"] >= 0.12 and not a2["dinh"] and mon[0]["dat_kich"] <= mon2[0]["dat_kich"]
        return dung, mon, mon2, kq, a["dinh"], a2["dinh"], [k_ for k_, _ in sk], [(round(z[1] - 300, 1), round(z[2] - 260, 1), z[3], z[4], z[5]) for z in a["nk"][:26]]
    xem("Bóng điều khiển kiểu lệch (bàn trống, máy cách 2 ô): đặt, lướt ra góc dưới ô bên, đủ 120 ms + thước cho thì kích tại chỗ rồi đứng yên, không dính, không bấm lại, không muộn hơn cách cũ; có pro_kip_kq; tắt kip_lech thì cách cũ (vẫn chờ đủ 120 ms)", kip_lech)
    # ---- 6. tắt công tắc: như bản trước gói C (bàn ca 1: cửa cũ bác, không ném, không có sự kiện nào của lối lệch)
    def tat():
        n, b, tam, q, s, sk = ban([(10, 6, 1.2, 9)], [(11, 6)], doi={"nem_lech": False, "kip_lech": False, "giu_mat_chac": False, "kich_sau_dat": 0.0}); n.giu_h = 0; bat = ngang()
        with im(): r = n.mon._nem(b.minh.x, b.minh.y, 0, i0)
        return r is None and not n.bam and [k for k, _ in sk] == ["pro_nem_khong"] and n.mon.nl is None and n.mon.dung is None and bat[2] == (False, "nem_lech_vao"), r, list(n.bam), [k for k, _ in sk]
    xem("tắt công tắc (nem_lech, kip_lech, giu_mat_chac = false, kich_sau_dat = 0): bàn của ca 1 lại như bản trước (cửa cũ bác, không ném, không sự kiện lối lệch); bật thì ném lệch", tat)

    # Sau lô 12–13. Mọi phím dưới đây đều là dữ liệu dựng trong bộ nhớ.
    from types import SimpleNamespace
    from unittest.mock import patch
    def goc_98(dy):
        n, b, tam, q, s, sk = ban([(7, 6, 0.3, 7)], [(8, 6)], lech=(40, dy))
        i = next(iter(b.bong)); n.cua.xa = frozenset({i})
        n.mon.kip = dict(o=97, t=n.now, bam=n.now, id=i, hien=n.now)
        san, den = n.cua.san_no({i: tuple(n.now + dt for dt in n.mon.ts["kich"])})
        return n, b.minh.x, b.minh.y, san, den, sk

    def may_98():
        ds = []
        for dy in (18.9, 19.0):
            n, x, y, san, den, sk = goc_98(dy)
            ds.append(n.cua.duyet_dung(x, y, san, den, may=[(98, 2)])[:2])
        return ds == [(False, "may_tha")] * 2, ds
    xem("C sửa 1 · ĐK 97, máy tầm 2 vừa tới 98, +18,9 và +19,0 px đều bác may_tha", may_98)

    def ngoai_bi():
        n, x, y, san, den, sk = goc_98(19.0)
        with patch.object(san, "tim2", return_value=SimpleNamespace(sach={})):
            r = n.cua.duyet_dung(x, y, san, den)
        return r[:2] == (False, "het_duong_sau"), r
    xem("C sửa 1 · Ngoài tia vẫn phải còn đường sau tia", ngoai_bi)

    def cho_98():
        n, x, y, san, den, sk = goc_98(19.0)
        n.mon.kl = dict(P=97, s=1, t0=n.now, vt=(x, y))
        r = n.mon.nhip_lech(x, y, None, 98)
        vi = [z["vi"] for z in ten(sk, "pro_kip_lech_bo")]
        return r is None and not n.mon.kl and vi == ["cho:may_tha"], r, vi
    xem("C sửa 1 · Máy áp sát lúc chờ 120 ms, bỏ góc ngay", cho_98)

    def cho_no_98():
        n, x, y, san, den, sk = goc_98(19.0)
        n.cua.san = n.san = san
        n.mon.dung = dict(kieu="kip", t=n.now, x=x, y=y, lan=None, xau=0, o=97)
        n.mon.t_kich = n.now
        r = n.mon.nhip_lech(x, y, None, 98)
        vi = [z["vi"] for z in ten(sk, "pro_dung_lech")]
        return r is None and not n.mon.dung and vi == ["may_tha"], r, vi
    xem("C sửa 1 · Máy áp sát sau khi kích, không đứng chờ nổ", cho_no_98)

    def tra_quyen():
        n, b, tam, q, s, sk = ban([(7, 6, 0.3, 7)], [(8, 6)], lech=(40, 19))
        n.mon.dung = dict(kieu="nem", t=n.now, x=b.minh.x, y=b.minh.y, lan=None, xau=0, o=98)
        n.cua.dang_no[next(iter(b.bong))] = (n.now + 0.1, n.now + 0.2)
        n.hoan = n.can_thu = True
        with patch.object(n, "_nhip_tha", return_value=q) as nhe:
            a = chay(n, b, tam, s, None, 0.009)
        vi = [z["vi"] for z in ten(sk, "pro_dung_lech")]
        return vi == ["may_tha"] and not nhe.called and a["nk"][0][7] != "mon_lech", vi, nhe.called, a["nk"]
    xem("C sửa 1 · Bỏ tư thế sau ném thì tính đủ ngay cùng nhịp dù đang hẹn nhịp nhẹ", tra_quyen)

    def gui_gia(n, ma, t):
        # Chỉ dựng lịch nhả của ô số. Không có bộ gửi phím.
        n.sk.__self__ = SimpleNamespace(dk=SimpleNamespace(p=True, t_len=[(t + 0.06, ma)]))

    def gio_dat():
        n, b, tam, q, s, sk = ban([(7, 3, 0.3, 2)], [(7, 2)])
        t = n.now; i = next(iter(b.bong)); gui_gia(n, 84, t + 0.006)
        n.mon._bam("remote", t)
        n.mon.kip = dict(o=52, t=t, bam=t, id=None, hien=t)
        chay(n, b, tam, s, None, 0.009)
        n.cua.xa = frozenset({i}); n.mon.kip["id"] = i
        def kich(dt):
            n.now = n.cua.now = t + dt
            return n.mon.nhip(b.minh.x, b.minh.y, None, i0, 5, 0)
        a, b1 = kich(0.12504), kich(0.127)
        return a == (False, "con_bong_dieu_khien") and b1 == (True, "kich"), a, b1
    xem("C sửa 1 · Từ lúc gửi đặt ĐK, 119,04 ms chưa kích, 121 ms được kích", gio_dat)

    def gio_nem():
        n, b, tam, q, s, sk = ban([(14, 6, 0.05, 9)], [(13, 6)], doi={"nem_lech": False})
        n.giu_h = 0; t = n.now + 0.00819; gui_gia(n, 83, t)
        with im(): r = n.mon._nem(b.minh.x, b.minh.y, 0, i0)
        nk = chay(n, b, tam, s, 0, 0.09)["nk"]
        trong = [z[3] for z in nk if z[0] < t + 0.05]
        return r == (False, "nem") and abs(n.giu_mat[0] - t - 0.05) < 1e-7 and trong == [0] * 7, r, trong, n.giu_mat[0]-t
    xem("C sửa 1 · Từ lúc gửi Phi tiêu, 49,91 ms vẫn giữ mặt", gio_nem)

    def truot_bi():
        hang = list(TRONG); hang[6] = ".......M#......"
        n, b, tam, q, s, sk = ban([], [], hang=hang, lech=(0, 15))
        t = n.san.now
        with patch.object(n.san, "tim2", return_value=SimpleNamespace(sach={})) as tim:
            ep = n._giu_mat_chac(b, (t + 0.03, 0, frozenset()), t)
        return not ep and tim.called and tim.call_args.args[1] > b.minh.y and n.san.now == t, ep, tim.call_args
    xem("C sửa 1 · Ép phải bị trượt xuống, cuối quãng hết đường thì không ép giữ", truot_bi)

    def doc_qua_nem():
        n, b, tam, q, s, sk = ban([(7, 9, 1.2, 9)], [(7, 10)], lech=(19.4, 0))
        n.giu_h = 2; bom = next(iter(b.bong))
        with im(): r = n.mon._nem(b.minh.x, b.minh.y, 2, i0)
        a = chay(n, b, tam, s, 2, 1.9, no=(bom, 0.24))
        kq = ten(sk, "pro_nem_kq")
        return (r == (False, "nem_lech_vao") and sum("dart" in z[5] for z in a["nk"]) == 1
                and len(kq) == 1 and kq[0]["loi"] == "lech" and kq[0]["huong"] == 2
                and kq[0]["trung"] and not kq[0]["dinh"] and not a["dinh"]), r, kq
    xem("C sửa 1 · Ném dọc từ 19,4 px qua _nem thật, trúng và không dính", doc_qua_nem)

    def ly_do_vong():
        n, b, tam, q, s, sk = ban([], [])
        kh = dict(goc=52, id_goc=35, k=0, o=i0, day=(i0,), no=n.now + 0.28, tao=n.now, p=0.5, x=0.5)
        n.kh = kh.copy()
        for _ in range(3): n._lech_cho(i0)
        n.kh["k"] = 1; n._bo_vong("xong")
        n.kh = dict(kh, day=(i0, i0+1), tao=n.now + 1, k=1)
        n._bo_vong("rut")
        n.kh = dict(kh, tao=n.now + 2)
        with patch.object(n, "_lech_chon", return_value=1): n._lech_cho(i0)
        n._bo_vong("rut")
        ds = [(z["id_goc"], z["vi"]) for z in ten(sk, "pro_tha_lech_khong")]
        return ds == [(35, "thieu_gio"), (35, "hai_tha_mot")], ds
    xem("C sửa 1 · Ba nhịp thiếu giờ chỉ ghi một lần, vòng hai thả một có lý do riêng", ly_do_vong)

    def doi_goc():
        n, b, tam, q, s, sk = ban([(7, 3, 0.3, 7), (4, 6, 0.3, 7)], [])
        n.kh = None
        for goc in (52, 94, 52):
            v = SimpleNamespace(goc=goc, day=(i0,), no=n.now+0.8, gio=(n.now+0.4,),
                                ra=(98,), cho=0, moi=0, cuoi=0)
            n._nhan_vong((0.5, v, 0.5))
        som = len(ten(sk, "pro_tha_lech_khong"))
        n._bo_vong("lo_gio")
        ds = sorted((z["goc"], z["ket"]) for z in ten(sk, "pro_tha_lech_khong"))
        return not som and ds == [(52, "lo_gio"), (94, "doi_goc")], som, ds
    xem("C sửa 1 · Cùng vòng đổi gốc 52 → 94 → 52, chỉ chốt một lần mỗi gốc", doi_goc)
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


def kiem_cu():
    """BẢO VỆ KHI DỮ LIỆU CŨ / MẠNG TRỄ + các sửa theo review lô 6 (lịch dãy 2 quả, thiếu suất, Kim / pet). Bàn dựng tay, không đụng game"""
    import contextlib, io, vong_noi
    from kieu import Mau, Nguoi, Bong
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO())
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
    def buoc(n, ban, tam, s, dt, minh=None, them=None, bong=None, giu=None, **truong):
        """thêm 1 nhịp: đổi trường của mình (minh), thêm trường thô (truong: tre_mang, goi...), bong = [(id, c, r, tầm)] thay danh sách bóng"""
        t = s["t"] + dt; ng = [dict(x) for x in s["nguoi"]]; ng[0].update(minh or {}); s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng, **truong}; cu = ban.mau
        m = cu._replace(t=t, gio=s["gio"], nguoi=tuple(x._replace(**{k: v for k, v in (minh or {}).items() if k in x._fields}) if x.minh else x for x in cu.nguoi), bong=cu.bong if bong is None else tuple(Bong(i, c, r, 0, 0, tm, "B") for i, c, r, tm in bong))
        sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); q = n.quyet(ban, tam, s, sks, giu); return q, s
    TRONG = ["..............."] * 6 + [".......M......."] + ["..............."] * 6; i0 = 6 * COT + 7
    # ---- 1. nhận ra dữ liệu cũ + cửa dời giờ nổ sớm lên
    with im(): n, ban, tam, q, s, sk = ban_tay(TRONG, bong=[(7, 3, 1.0, 5)], suc=7, so_bong=9, toc=10, may=[(12, 10)])
    a0 = n.san.khoang[i0][0][0] - s["t"]; xem("mạng sạch: không coi là dữ liệu cũ, cửa không dời gì", not n.tt.cu and n.tt.tre_cu == 0 and n.cua.tre_dung == 0, n.tt.cu, n.tt.tre_cu)
    with im(): q, s = buoc(n, ban, tam, s, 0.01, tre_mang=0.5)
    a1 = n.san.khoang[i0][0][0] - s["t"]; xem("trễ khứ hồi 500 ms: coi là dữ liệu cũ, đợt nguy ở ô mình bắt đầu sớm lên ~0,45 s", n.tt.cu and 0.44 < n.tt.tre_cu < 0.47 and 0.42 < (a0 - 0.01) - a1 < 0.48, n.tt.cu, round(n.tt.tre_cu, 3), round(a0, 3), round(a1, 3))
    xem("có ghi sự kiện pro_mang lúc chuyển sang dữ liệu cũ", any(k == "pro_mang" and v["cu"] for k, v in sk), [k for k, _ in sk][-5:])
    with im(): n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(12, 10)]); q, s = buoc(n, ban, tam, s, 0.01, minh={"x2": s["nguoi"][0]["x"] - 120.0})
    xem("hình và vị trí máy chủ báo về lệch 120 px: coi là dữ liệu cũ", n.tt.cu and n.tt.tre_cu > 0.2, n.tt.cu, round(n.tt.tre_cu, 3))
    with im():
        n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(12, 10)])
        for k in range(5): q, s = buoc(n, ban, tam, s, 0.03, goi=1000 + k)
        truoc = n.tt.cu
        for k in range(12): q, s = buoc(n, ban, tam, s, 0.03, goi=1004)
    xem("gói server đứng im 0,36 s: coi là dữ liệu cũ (gói đều 30 ms thì không)", n.tt.cu and not truoc, truoc, n.tt.cu, [round(z, 3) for z in n.tt.mang])
    # ---- 2. lệnh bom chưa hiện: giữ theo giờ bấm
    with im(): n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(12, 10)]); o = 6 * COT + 9; t_bam = s["t"]; n.cua.da_bam_space(o, t_bam, 7); q, s = buoc(n, ban, tam, s, 0.1); co = bool(n.cua.cho); q, s = buoc(n, ban, tam, s, 0.2)
    xem("mạng sạch: lệnh bom 0,3 s chưa hiện thì quên (như cũ)", co and not n.cua.cho, co, n.cua.cho)
    with im():
        n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(12, 10)]); t_bam = s["t"]; n.cua.da_bam_space(o, t_bam, 7); q, s = buoc(n, ban, tam, s, 0.1, tre_mang=0.11)
        for k in range(6): q, s = buoc(n, ban, tam, s, 0.05, tre_mang=0.04)
    giu = bool(n.cua.cho); nguy = bool(n.san.khoang[6 * COT + 11]); xem("mạng có dấu hiệu trễ sau lúc bấm: 0,4 s chưa hiện vẫn giữ lệnh, vùng nổ của nó vẫn tính", giu and nguy, n.cua.cho, nguy)
    with im(): q, s = buoc(n, ban, tam, s, 0.01, bong=[(77, 9, 6, 7)], tre_mang=0.04); q, s = buoc(n, ban, tam, s, 0.01, tre_mang=0.04)
    db = n.cua.lich.du_bao.get(77); xem("bóng hiện trễ 0,41 s: đối chiếu đúng ô, lịch nổ tính theo GIỜ BẤM (sớm nhất = bấm + 2,87 s)", 77 in n.cua.gio_bam and not n.cua.cho and db and abs(db[0] - (t_bam + n.so.no_sau_min - n.so.bien_no)) < 0.02, n.cua.gio_bam, n.cua.cho, db and round(db[0] - t_bam, 3))
    xem("có ghi pro_bong_tre", any(k == "pro_bong_tre" for k, _ in sk))
    with im():
        n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(12, 10)]); n.cua.da_bam_space(o, s["t"], 7); q, s = buoc(n, ban, tam, s, 0.1, tre_mang=0.11)
        for k in range(42): q, s = buoc(n, ban, tam, s, 0.1, tre_mang=0.04)
    xem("lệnh không bao giờ hiện: quá cho_toi_da (4 s) thì bỏ", not n.cua.cho, n.cua.cho)
    # ---- 3. dữ liệu cũ: dừng nối, bỏ vòng đang dở; thiếu suất thì bỏ dãy 2 quả
    H = kc.ve("#.#######", "M........", "#.#######", "#.#######"); ô = lambda c, r: (4 + r) * COT + 3 + c
    def co_vong(cu, suat):
        with im(): n, ban, tam, q, s, sk = ban_tay(H, bong=[(4, 4, 1.9, 3)], suc=7, so_bong=9, toc=10, may=[(9, 5)])
        no = n.td.bong[0][3]; n.kh = {"no": no, "day": (ô(1, 1), ô(2, 1)), "gio": (no - 0.6, no - 0.45), "k": 0, "ra": (ô(3, 1),), "o": ô(1, 1), "tha": no - 0.6, "cho": -1, "moi": 0, "cuoi": 0, "v": None, "buoc": {}, "p": 0.2, "x": 1.0, "goc": 1, "tao": n.now}
        n.tt.cu = n.tt.ngung_noi = cu; del sk[:]
        with im(): n._ke_hoach(n.kq, suat)
        return n.kh, [v["vi"] for k, v in sk if k == "pro_vong"]
    kh, vi = co_vong(True, 5); xem("dữ liệu cũ: vòng nối đang dở bị bỏ (du_lieu_cu)", kh is None and vi == ["du_lieu_cu"], kh, vi)
    kh, vi = co_vong(False, 1); xem("còn 1 suất mà vòng là dãy 2 quả: bỏ dãy (thieu_suat), không bấm quả đầu bằng điểm cả dãy", kh is None and vi == ["thieu_suat"], kh, vi)
    with im(): n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(9, 6)]); n.tt.cu = n.tt.ngung_noi = True; r = n.mon.nhip(ban.minh.x, ban.minh.y, None, i0, 5, 0)
    xem("dữ liệu cũ: không MỞ đòn món nào (Bóng điều khiển, Phi tiêu, Đinh lướt, Đinh khiên)", r is None and not n.bam and not n.mon.dl.dang and not n.mon.buoc, r, n.bam)
    # ---- 4. lịch dãy 2 quả: đã duyệt = được dùng
    with im(): n, ban, tam, q, s, sk = ban_tay(H, bong=[(4, 4, 1.9, 3)], suc=7, so_bong=9, toc=10, may=[(9, 5)])
    no = n.td.bong[0][3]; V = vong_noi.vong.Vong; v = V(1, no, (ô(1, 1), ô(2, 1)), (no - 0.6, no - 0.45), -1, (ô(3, 1),), 0, 0, 0.3, 0.4); g = (no - 0.62, no - 0.47)
    n.kh = None; n._nhan_vong((1.0, v._replace(gio=g), 0.2), g); a = n.kh["gio"][:2]; n._nhan_vong((1.0, v, 0.2)); b = n.kh["gio"][:2]
    xem("dãy 2 quả: lịch vừa duyệt (dời sớm 20 ms) được dùng nguyên, chọn lại vòng cũ vẫn đúng lịch đó (không trừ lần hai)", a == g and b == g, [round(z - no, 3) for z in a], [round(z - no, 3) for z in b])
    n.cua.cho.append((ô(5, 1), n.now, 7)); xem("bàn đổi (có lệnh bom mới): lịch cũ hết hiệu lực, phải duyệt lại", n._lich_da_duyet(v) is None)
    # ---- 5. Kim / pet: xác nhận riêng
    def thoat(bam_kim, tru, bang, hu=()):
        with im():
            n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(2, 2)]); n.tsp["pet"]["ma"] = "Pet051"; n.kim.ma = "Pet051"; n.tui = {"needle": 2}; n.mo_bang = bang
            q, s = buoc(n, ban, tam, s, 0.01, minh={"nhot": 1}); q, s = buoc(n, ban, tam, s, 0.05, minh={"nhot": 1})
            if bam_kim: n.kim.da_bam(s["t"])
            q, s = buoc(n, ban, tam, s, 0.1, minh={"nhot": 1}); n.tui = {"needle": 2 - tru}; q, s = buoc(n, ban, tam, s, 0.05, minh={"nhot": 0}, hieu_ung=list(hu))
            for k in range(8): q, s = buoc(n, ban, tam, s, 0.1, minh={"nhot": 0})
        return next((v for k, v in sk if k == "pro_thoat"), None), n.kim.pet
    e, pet = thoat(True, 1, True); xem("thoát nhờ Kim (túi trừ 1) dù bảng V đang mở: ghi là kim, không mất lượt pet (091251: 2 lần bị ghi nhầm là pet)", e and e["nho"] == "kim" and e["kim_tru"] == 1 and pet == 0, e, pet)
    e, pet = thoat(False, 0, False, [("toi", "V/Pet/Pet051_Skill", 1, 1)]); xem("thoát có hiệu ứng Pet trong bộ nhớ, Kim không bị trừ: ghi là pet", e and e["nho"] == "pet" and e["kim_tru"] == 0 and pet == 1, e, pet)
    e, pet = thoat(False, 1, False); xem("lớp chung đoán pet (chưa bấm Kim) nhưng túi Kim bị trừ, không có hiệu ứng Pet: sửa thành kim", e and e["nho"] == "kim" and pet == 0, e, pet)
    # ---- 6. Space trên Đinh: giữ tới khi Đinh mất
    with im():
        n, ban, tam, q, s, sk = ban_tay(TRONG, suc=7, so_bong=9, toc=10, may=[(12, 10)]); n.cua.dinh = {o}; n.cua.da_bam_space(o, s["t"], 7); goc_lay = n.cua.lay_mon; n.cua.lay_mon = None
        for k in range(6): q, s = buoc(n, ban, tam, s, 0.1)
    xem("Space trên Đinh mà 0,6 s sau Đinh còn đó (mạng trễ): lệnh vẫn được giữ, hàng / cột Đinh vẫn là vùng sắp nổ (091251 giây 47,81)", bool(n.cua.cho) and bool(n.san.khoang[6 * COT + 11]), n.cua.cho)
    return ok


def kiem_v2():
    """BƯỚC 0 VÒNG 2 (soi lô 8 + lô 9, tai_lieu/phan_tich/20261220_pro_lo8.md mục 5 dòng 4 và 5). Bàn dựng tay, không đụng game.
    LỖI B: tự ném Phi tiêu kích bom máy rồi bí (161448 giây 77,45).  LỖI A: huỷ vòng lặp lại vì máy khoá trên cùng một gốc (160507 giây 145,87-146,16)"""
    import contextlib, io
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); TRONG = ["..............."] * 6 + [".......M......."] + ["..............."] * 6; i0 = 6 * COT + 7
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
    def buoc(n, ban, tam, s, dt, giu=None, minh=None, may=None):
        """thêm 1 nhịp; minh / may = (x, y) chỗ mới của mình / của máy 0"""
        t = s["t"] + dt; ng = [dict(z) for z in s["nguoi"]]; doi = {0: minh, 1: may}
        for k, p in doi.items():
            if p: ng[k].update(x=p[0], y=p[1], x2=p[0], y2=p[1])
        s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng}; cu = ban.mau
        m = cu._replace(t=t, gio=s["gio"], nguoi=tuple(z._replace(x=doi[k][0], y=doi[k][1], x2=doi[k][0], y2=doi[k][1]) if doi.get(k) else z for k, z in enumerate(cu.nguoi)))
        sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); return n.quyet(ban, tam, s, sks, giu), s
    # ---- LỖI B1: cửa ném. Đứng giữa ô, bom máy vừa hiện cách 2 ô cùng hàng, mình nằm trong tầm nó, không khiên: ném là nó nổ sau ~0,11-0,31 s, còn phải giữ mặt 0,05 s rồi mới chạy
    def nem(cot, toc, lech=(0, 0)):
        with im(): n, ban, tam, q, s, sk = ban_tay(TRONG, bong=[(cot, 6, 0.05, 9)], suc=7, so_bong=9, toc=toc, may=[(cot + 1, 6)], lech=lech)
        n.o_do, n.tui = ["dart"], {"dart": 3}; n.mon.khi.nem = lambda dg: True; del sk[:]; n.bam = []      # chỉ thử CỬA an toàn: phần chấm "đáng ném không" coi như đạt
        n.tsp["mon"]["nem_lech"] = False                                    # gói C (21/12): 3 ca này thử riêng cửa của LỐI RẼ; bàn trống thì lối đứng lệch mới sẽ nhận 2 ca đầu (xem kiem_goi_c ca 1)
        n.mon.ts["nem_bom_dich"] = True  # giữ phép thử cửa cũ với bom máy
        with im(): r = n.mon._nem(ban.minh.x, ban.minh.y, 0, i0)
        return r, list(n.bam), [k for k, _ in sk]
    r, bam, ten = nem(9, 8, (0, 4)); xem("Phi tiêu: bom máy cách 2 ô, mình trong tầm nó (thân lệch xuống 4 px: cửa cũ cho, dư 0,048 s), không khiên (161448 giây 77,45): KHÔNG ném, có ghi pro_nem_khong", r is None and not bam and "pro_nem_khong" in ten, r, bam, ten)
    r, bam, ten = nem(10, 8); xem("Phi tiêu: bom cách 3 ô, đứng giữa ô trong tầm nó (cửa cũ cho, dư 0,078 s; giữ mặt 0,05 s xong thì hết đường): KHÔNG ném", r is None and not bam, r, bam, ten)
    r, bam, ten = nem(14, 10); xem("Phi tiêu: bom cách 7 ô ở chỗ thoáng (đủ giờ bước ngang ra sau khi giữ mặt): vẫn ném", r == (False, "nem") and bam == ["dart"], r, bam, ten)
    # ---- LỖI B2: ném xong (quả cách 2 ô chưa nổ) mà đang có vòng nối ngay ô mình đứng trong vùng quả đó: phải bỏ việc nối, đi thẳng ra ngoài vùng, không thả gì
    with im(): n, ban, tam, q, s, sk = ban_tay(TRONG, bong=[(7, 3, 1.9, 5), (12, 6, 0.05, 9)], suc=7, so_bong=9, toc=8, may=[(11, 9)])
    now = s["t"]; b9 = next(i for i, z in ban.bong.items() if z.o == (12, 6)); no = next(b[3] for b in n.td.bong if b[1] == 3 * COT + 7); vung = frozenset(n.td.vung_no([6 * COT + 12], now + 0.1, 5)[0]); t1, t2 = n.mon.gio_nem(5)
    n.cua.dang_no[b9] = (now + t1, now + t2); n.mon.cho_nem = {"id": b9, "t": now, "d": 5, "tn": now + 2.9, "vung": vung, "muon": now + t2, "ra": None}      # trạng thái ngay sau cú ném quả cách 5 ô (nổ sau 0,21-0,48 s)
    n.kh = {"no": no, "day": (i0,), "gio": (now + 0.14,), "k": 0, "ra": (i0 - 1,), "o": i0, "tha": now + 0.14, "cho": -1, "moi": 0, "cuoi": 0, "v": None, "buoc": {}, "p": 0.5, "x": 1.5, "goc": 1, "tao": now}
    x, y = ban.minh.x, ban.minh.y; giu = None; vs = []; sp = 0; doi = 0
    with im():
        for k in range(18):                                                  # 0,15 s: đi theo đúng hướng não chọn
            q, s = buoc(n, ban, tam, s, 0.0083, giu, (x, y)); vs.append((q.viec, q.dich)); sp += q.space; doi += q.huong != giu and k > 0; giu = q.huong
            if giu is not None: x += VEC[giu][0] * n.san.v * 0.0083; y += VEC[giu][1] * n.san.v * 0.0083
    xem("ném Phi tiêu xong, quả chưa nổ: không nhận việc NỐI / chờ / múa trong vùng quả đó, không thả gì, sau 0,15 s thân đã ra khỏi vùng, không đổi hướng qua lại", all(d not in vung for _, d in vs) and not sp and o_cua(x, y) not in vung and doi <= 1 and i0 in vung, vs[:3], vs[-1], sp, o_(o_cua(x, y)), doi)
    # ---- LỖI A: rút vì máy khoá -> huỷ vòng MỘT lần, rồi nhớ gốc đó tới khi nguy cơ đổi (không dựng lại rồi huỷ lại)
    with im(): n, ban, tam, q, s, sk = ban_tay(TRONG, bong=[(7, 3, 1.7, 5)], suc=7, so_bong=9, toc=8, may=[(9, 6)])
    now = s["t"]; no = next(b[3] for b in n.td.bong if b[1] == 3 * COT + 7); dich = 6 * COT + 10
    def vong(): n.kh = {"no": no, "day": (i0 + 1,), "gio": (no - 0.4,), "k": 0, "ra": (i0 + 2,), "o": i0 + 1, "tha": no - 0.4, "cho": -1, "moi": 0, "cuoi": 0, "v": None, "buoc": {}, "p": 0.5, "x": 1.5, "goc": 1, "tao": n.now}
    vong(); del sk[:]
    with im(): t = n._rut_chac((1.0, "cho", dich, "", None), n.kq)
    huy = [v.get("huy") for k, v in sk if k == "pro_rut_chac"]; cam = n.cam_goc
    xem("máy đứng trên đường định đi, gốc còn ~1,3 s: rút đường chắc + huỷ vòng (ca khoá thật vẫn bắt được)", t[3] == "rút đường chắc" and huy == ["may0"] and n.kh is None, t[1:4], huy, n.kh)
    xem("vừa huỷ vì máy khoá: gốc đó bị cấm dựng vòng lại (160507 giây 145,87-146,16 dựng lại rồi huỷ lại 3 lần trong 0,3 s)", abs(cam[0] - no) < 0.09 and cam[1] > n.now, [round(z - now, 3) for z in cam], round(no - now, 3))
    with im():
        con = []
        for k in range(24): q, s = buoc(n, ban, tam, s, 0.0083); con.append(abs(n.cam_goc[0] - no) < 0.09 and n.cam_goc[1] > n.now and n.kh is None)      # 0,2 s máy vẫn đứng đó
    xem("máy còn đứng chặn 0,2 s: lệnh cấm được giữ suốt, không có vòng nào của gốc đó", all(con), con.count(False), [k for k, v in sk if k in ("pro_vong", "pro_khoa_het")])
    with im():
        for k in range(6): q, s = buoc(n, ban, tam, s, 0.0083, may=(60.0, 500.0))
        con = n.cam_goc[1] > n.now and not [v for k, v in sk if k == "pro_khoa_het"]      # máy vừa đi khỏi 0,05 s: chưa quên vội (rut.nho_s)
        for k in range(52): q, s = buoc(n, ban, tam, s, 0.0083, may=(60.0, 500.0))
    het = [v["vi"] for k, v in sk if k == "pro_khoa_het"]; xem("máy đó đi khỏi: 0,05 s sau còn nhớ; tới khi gốc còn < 0,75 s (hoặc máy đi đủ 0,5 s) thì thôi nhớ, có ghi pro_khoa_het, lệnh cấm hết", con and het in (["goc_gan"], ["het_khoa"]) and not n.cam_goc[1] > n.now, con, het, round(n.cam_goc[1] - n.now, 3), round(no - n.now, 3))
    return ok


def kiem_v3():
    """Bước 0 vòng 3. Cố định ngân sách khi vào _dat, không phụ thuộc tải máy."""
    from types import SimpleNamespace
    from unittest.mock import patch
    import nao_pro, vong_noi
    ok = True
    def xem(ten, dung, *ct):
        nonlocal ok
        ok &= bool(dung)
        print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))

    trong = ["." * 15] * 6 + [".......M......."] + ["." * 15] * 6
    def ban_moi(bong, may, toc=10):
        return ban_tay(trong, bong=bong, may=may, suc=7, so_bong=9, toc=toc)

    def buoc(n, s, dt, tre):
        s = {**s, "t": s["t"] + dt, "gio": s["gio"] + dt, "tre_mang": tre}
        sks = n.ban.cap_nhat(n.ban.mau._replace(t=s["t"], gio=s["gio"]))
        n.tam.cap_nhat(n.ban, sks)
        return n.quyet(n.ban, n.tam, s, sks, None), s

    dat = NaoPro._dat
    def dat_sau(n, *a):
        n.t_dau_nhip = dong_ho.perf_counter() - da_tinh
        return dat(n, *a)

    dong_ho = SimpleNamespace(perf_counter=lambda: 100.0)
    with patch.object(nao_pro, "time", dong_ho), patch.object(vong_noi, "time", dong_ho), patch.object(NaoPro, "_dat", dat_sau):
        for da_tinh in (0.0, 0.005):
            n, _, _, q, s, sk = ban_moi([(7, 3, 1.0, 5)], [(12, 10)])
            hoan = bool(n.hoan and n.cho_tha)
            sk.clear()
            q, s = buoc(n, s, 0.01, 0.5)
            doi = [z["gio"] for k, z in sk if k == "pro_mang" and z["cu"]]
            xem(f"trễ 500 ms sau {da_tinh * 1000:g} ms tính: pro_mang đúng một lần ngay nhịp chuyển", hoan == bool(da_tinh) and doi == [round(s["gio"], 2)] and not n.nhe, hoan, doi, n.nhe)

        da_tinh = 0.0
        n, ban, _, q, s, sk = ban_moi([(7, 3, 2.425, 5)], [(c, 6) for c in range(10, 14)])
        n.t_space = -9.0      # bàn dựng không thực hiện lệnh thả ở nhịp khởi tạo
        v = next(v for v in vong_noi.vong.tim(n._tt_chung(9)) if v.day == (97,))
        n._nhan_vong((1.0, v, 0.5))
        da_tinh = 0.003
        q, s = buoc(n, s, 0.047, 0.0)
        hoan = q.bac == "hoan_nhip_sau" and n.hoan and bool(n.cho_tha)
        sk.clear()
        q, s = buoc(n, s, 0.011, 0.160)
        tha = [k for k, _ in sk if k == "pro_vong_tha"]
        doi = [z["gio"] for k, z in sk if k == "pro_mang" and z["cu"]]
        xem("trễ 160 ms sau hoãn 3 ms: bỏ nối 97, tính đủ, chạy ra", hoan and doi == [13.26] and n.tt.ngung_noi and not n.nhe and not q.space and not tha and n.kh is None and q.dich != 97, hoan, q, tha, doi)
        n.t_space = -9.0
        with patch.object(n, "_dat_vong", return_value=(0, True, "")) as dat_vong:
            r = n._dat(300, 260, 1, 97, "cho", 96, None, 9, 0)
        xem("ngừng nối: chặn riêng ngay trước _dat_vong", not dat_vong.called and not r[1], r)
        n._nhan_vong((1.0, v, 0.5))
        xem("ngừng nối: không nhận vòng mới", n.kh is None)

        da_tinh = 0.0
        n, ban, _, _, _, sk = ban_moi([(7, 3, 1.7, 5), (4, 8, 1.62, 2)], [(9, 6)], toc=8)
        no = n.td.bong[0][3]
        v = vong_noi.vong.Vong(52, no, (98,), (no - 0.4,), -1, (99,), 0, 0, 0.3, 0.4)
        n._nhan_vong((1.0, v, 0.5))
        cam = n.cam_goc = (no + 0.08, n.now + 0.5)
        sk.clear()
        n._rut_chac((1.0, "cho", 100, "", None), n.kq)
        huy = [z["huy"] for k, z in sk if k == "pro_rut_chac"]
        xem("khoá thật gốc 52 không dời tâm hay hạn cam_goc T + 80 ms", huy == ["may0"] and n.cam_goc == cam, huy, cam, n.cam_goc)
        v_cam = v._replace(goc=124, no=no + 0.16, day=(96,))
        n.luot, n.t_ke, n._cho_cham, n._cho_duyet = 1, -9.0, None, None
        with patch.object(vong_noi.vong, "tim", return_value=[v_cam]):
            n._ke_hoach(n.kq, 9)
        xem("cam_goc T + 80 ms vẫn chặn ứng viên T + 160 ms", n._cho_cham is None and n.cam_goc == cam)
        n.cam_goc = (-9.0, -9.0)
        ds = [(0, w) for w in vong_noi.vong.tim(n._tt_chung(9), toi_da=2) if w.goc == 124]
        n._cho_cham = (n.now, [(1, v)] + ds)
        n._loc_khoa()
        con = n._cho_cham[1] if n._cho_cham else []
        xem("khoá 52, giữ 15 vòng 124 lệch 80 ms", len(ds) == 15 and con == ds, len(ds), len(con))

        n.luot, n.t_ke, n._cho_cham, n._cho_duyet = 1, -9.0, None, None
        v4 = v._replace(goc=124, no=no + 0.08, day=(96,))
        with patch.object(vong_noi.vong, "tim", return_value=[v] * 3 + [v4]), patch.object(n, "_doan_dich", return_value=SimpleNamespace(so_bo=lambda w: int(w.goc == 52))):
            n._ke_hoach(n.kq, 9)
        xem("ba vòng 52 bị khoá: đôn vòng 124 hạng tư", n._cho_cham and [w for _, w in n._cho_cham[1]] == [v4], n._cho_cham)

        luu = list(n._khoa_nho)
        ds_bong = n.td.bong
        n.td.bong = ds_bong[:1]
        n._giu_khoa()
        xem("chỉ còn gốc 52: nhớ riêng, không tạo lệnh cam_goc", bool(n._khoa_nho) and n.cam_goc == (-9.0, -9.0))
        n.td.bong = ds_bong
        ban.luoi = "1" + ban.luoi[1:]
        n._giu_khoa()
        xem("đổi riêng ô 0 ở xa: vẫn nhớ 52", bool(n._khoa_nho))
        ban.luoi = "0" * 98 + "2" + ban.luoi[99:]
        n._giu_khoa()
        xem("đổi ô 98 trên đường cũ: xét lại khoá", not n._khoa_nho and any(k == "pro_khoa_het" and z["vi"] == "ban_doi" for k, z in sk))
        ban.luoi = "0" * 195
        n._khoa_nho = luu
        sk.clear()
        n.td.bong = [[9, 151, (), no + 0.08, False, 5]]
        n._giu_khoa()
        xem("52 mất, 151 nổ muộn 80 ms: quên 52 vì gốc mất", not n._khoa_nho and [z["vi"] for k, z in sk if k == "pro_khoa_het"] == ["goc_no"])
        n._khoa_nho = luu
        n.td.bong[0][1] = 52
        n._giu_khoa()
        xem("quả khác cùng ô 52: không cấm nhầm ID mới", bool(luu) and not n._khoa_nho)

        n, ban, _, _, s, sk = ban_moi([(14, 6, 0.05, 9)], [(11, 9)])
        n.mon.cho_nem = {"id": 1, "t": n.now, "d": 7, "tn": n.now + 2.9, "vung": frozenset(range(90, 105)), "muon": n.now + 0.55, "ra": 112}
        n.cua.dang_no[1] = tuple(n.now + t for t in n.mon.gio_nem(7))
        sai = (1.0, "cho", 97, "đổi vào vùng", None)
        with patch.object(n, "_thu_loi", return_value=sai), patch.object(n, "_rut_chac", return_value=sai) as rut:
            q, s = buoc(n, s, 0.01, 0)
        vung = n.mon.cho_nem["vung"]
        xem("Phi tiêu: kiểm lại lối ra sau cả thử lối và rút chắc", rut.call_args.args[0][2] not in vung and q.viec == "cho" and q.dich in n.kq.sach and q.dich not in vung and not q.space, q)
        n.mon.cho_nem["vung"] = frozenset(range(195))
        n.o_do, n.tui = ["shield"], {"shield": 1}
        q, s = buoc(n, s, 0.01, 0)
        xem("Phi tiêu: hết chỗ trú ngoài vùng thì cứu nguy, bật khiên khi tia sắp tới", q.viec == "cuu_nguy" and not q.space and "shield" in n.bam, q, n.bam)
        n.mon.cho_nem["vung"] = {112}
        with patch.object(n.mon, "nhip", return_value=(True, "thả")):
            r = n._dat(300, 276, 2, 97, "cho", 82, None, 5, 0)
        xem("Phi tiêu: tâm ở 97, thân còn chạm 112 thì không thả", n.san.o_trung(300, 276) == 112 and not r[1], r)
        n.cua.het_khien = n.now + 3.0
        with patch.object(n, "_dat_vong", return_value=(0, True, "")):
            r = n._dat(300, 276, 2, 97, "cho", 82, None, 5, 0)
        xem("Phi tiêu: có khiên vẫn không thả khi thân còn trong vùng", r[1:] == (False, "cho_nem_no"), r)

        n, ban, _, _, _, sk = ban_moi([(9, 6, 0.05, 9), (7, 3, 0.05, 9)], [(10, 6)])
        n.o_do, n.tui = ["dart"], {"dart": 3}
        n.mon.khi.nem = lambda dg: True
        for b in n.td.bong: b[4] = True
        n._tt = None
        n.luot = 2
        n.nhe = n.hoan = False      # lượt 3 nới luật 22/12 (Claude chính duyệt, chỉ cách chạy): nhịp dựng bàn trước có thể hoãn (_thu_loi) -> nhịp này "nhẹ", _cho_nem bỏ qua; ca kiểm luật bác / rủ ném, không kiểm nhịp nhẹ
        with patch.object(n.cua, "duyet_no", return_value=False):
            n.mon._nem(300, 260, 0, 97)
        a, b = [SimpleNamespace(dung=97, bom=i, h=h, toi=n.now, bay=0.1, som=2.0) for i, h in ((99, 0), (52, 3))]
        ds = []
        with patch.object(vong_noi.vong, "tim_nem", return_value=[a, b]), patch.object(vong_noi.vong, "cham_nem_du", side_effect=lambda tt, v: {"may0": 1.0 if v is a else 0.9}):
            n.mon._cho_nem(n.kq, {}, ds)
        xem("Phi tiêu: vừa bác 99 từ 97 vẫn rủ ném 52 từ 97", ds and n.mon.huong_nem(97) == 3, ds)
        n.now += 0.601
        n.luot = 3
        ds = []
        n.mon._cho_nem(n.kq, {}, ds)
        xem("Phi tiêu: hết nghỉ 0,6 s lại được rủ đúng quả 99", ds and n.mon.huong_nem(97) == 0, ds)
    return ok


def kiem_chen():
    """BƯỚC 2 VIỆC 0 (đề bài de_bai_buoc2_duong_nang_cao.md; soi 3B vòng cuối mục 4): 192205 giây 153,16. Đang nối gốc 101 (của mình, tầm 8) ở ô 104 lại thả CHEN đòn lẻ ở 102;
    cửa đòn lẻ thấy lối 117 -> 116 -> 115 nhưng bot đuổi tiếp 104 (nhánh "noi" không kiểm lại lối ra, _rut_chac không thấy máy gần), đảo ở 103, hết đường 153,37, phải bật khiên.
    Bàn dựng lại: lưới Thuyền Chiến 15 lúc đó, 7 quả đúng ô / tuổi / tầm (bản ghi 20261221_192205_pro), 4 máy, mình ở 102 lệch xuống 12,2 px đang đi lên (giây 153,133), tốc 10, sức 8.
    Thân đi theo đúng hướng não chọn (không va chạm), quả chen hiện sau 68 ms như trận thật; đồng hồ máy cố định để không phụ thuộc tải."""
    import contextlib, io, random
    from types import SimpleNamespace
    from unittest.mock import patch
    import nao_pro, vong_noi
    from kieu import Bong
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO())
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
    H = ["..............."] * 13; H[1] = H[11] = ".#...........#."; H[6] = "......###...M.."
    BONG = [(11, 6, 2.263, 8), (12, 2, 2.069, 3), (13, 3, 1.688, 3), (14, 4, 1.310, 3), (14, 8, 1.201, 3), (13, 9, 0.578, 3), (12, 10, 0.054, 3)]
    def canh(giu_vong=None, dai=0.6, may_gia=None):
        """may_gia = ô: từ lúc bấm quả chen, _rut_chac (hỏi _may_tai_cho với tầm mặc định 170 px) được báo có máy tầm 8 đứng ở ô đó"""
        random.seed(5)
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")):      # dựng bàn: chưa cho thả gì
            n, ban, tam, q, s, sk = ban_tay(H, bong=BONG, suc=8, so_bong=9, toc=10, may=[(14, 0), (12, 10), (14, 12), (12, 10)], lech=(0, 12.2), xem=False)
        goc = next(i for i, z in ban.bong.items() if z.o == (11, 6)); n.tt.bong_minh.add(goc); n.t_space = -9.0; n._tt = None
        v = next(v for v in vong_noi.vong.tim(n._tt_chung(8)) if v.day == (104,)); n._nhan_vong((4.01, v, 0.35)); no = n.kh["no"]
        sk.clear(); x, y = ban.minh.x, ban.minh.y; giu = 3; t_bam = None; ds = []; t0 = s["t"]
        if may_gia is not None:
            may_that = n._may_tai_cho; n._may_tai_cho = lambda px, py, xa=170, so=2: [[(may_gia, 8)]] if xa == 170 and t_bam else may_that(px, py, xa, so)
        while s["t"] - t0 < dai:
            t = s["t"] + 0.0083
            if giu is not None: x += VEC[giu][0] * n.san.v * 0.0083; y += VEC[giu][1] * n.san.v * 0.0083
            bs = tuple(ban.mau.bong)
            if t_bam and t - t_bam[0] >= 0.068 and not any((b.c, b.r) == (t_bam[1] % COT, t_bam[1] // COT) for b in bs): bs += (Bong(100, t_bam[1] % COT, t_bam[1] // COT, 0, 0, 8, ""),)
            ng = [dict(z) for z in s["nguoi"]]; ng[0].update(x=x, y=y, x2=x, y2=y); s = {**s, "t": t, "gio": s["gio"] + 0.0083, "nguoi": ng}; cu = ban.mau
            sks = ban.cap_nhat(cu._replace(t=t, gio=s["gio"], bong=bs, nguoi=(cu.nguoi[0]._replace(x=x, y=y, x2=x, y2=y),) + cu.nguoi[1:])); tam.cap_nhat(ban, sks)
            if 100 in ban.bong: n.tt.bong_minh.add(100)
            with im():
                if giu_vong is None: q = n.quyet(ban, tam, s, sks, giu)
                else:
                    with patch.object(n.cua, "duyet_tai", return_value=giu_vong): q = n.quyet(ban, tam, s, sks, giu)
            ds.append((t - t0, o_cua(x, y), q, n.kh is not None))
            if q.space and t_bam is None: t_bam = (t, o_cua(x, y))
            giu = q.huong
            if giu_vong is not None and t_bam and t - t_bam[0] > 0.02: break
        return n, ds, sk, t_bam, no - t0
    dong_ho = SimpleNamespace(perf_counter=lambda: 100.0)
    with patch.object(nao_pro, "time", dong_ho), patch.object(vong_noi, "time", dong_ho):
        n, ds, sk, t_bam, no = canh()
        chen = [z for k, z in sk if k == "pro_don" and z["o"] == 102]
        k_bam = next((k for k, z in enumerate(ds) if z[2].space), None); sau = ds[k_bam + 1:] if k_bam is not None else []
        duoi_vong = [round(z[0], 3) for z in sau if z[2].dich == 104]
        het = [k for k, _ in sk if k == "pro_het_duong"] + [z[2].viec for z in sau if z[2].viec == "cuu_nguy"]
        den = next((z for z in sau if z[1] == 115), None)                     # tới ô trú 115 (ngoài mọi tia) trước khi gốc nổ
        du = [z[2].du for z in sau if den is None or z[0] <= den[0]]
        vi = [z["vi"] for k, z in sk if k == "pro_vong"]
        nhan = [z for k, z in sk if k == "pro_chen"]; lac = [(round(z[0], 3), z[1]) for z in (sau if den is None else [q for q in sau if q[0] <= den[0]]) if z[1] not in (102, 117, 116, 115)]      # trên đường ra không được lạc sang ô khác (103 = đảo hướng như trận thật)
        xem("chen giây 153,16: thả chen ở 102 lúc đang nối 104 thì bỏ vòng (pro_vong chen), không nhịp nào còn nhắm 104, đi đúng lối 117 -> 116 -> 115 cửa vừa thấy (pro_chen giu_loi), dư nhỏ nhất >= du_don, không hết đường",
            chen and not duoi_vong and vi[:1] == ["chen"] and not het and den is not None and den[0] < no and min(du) >= n.tsp["du_don"] and not lac and nhan[:1] and nhan[0]["giu_loi"] and nhan[0]["ra"] == 115 and not nhan[0]["giu_vong"],
            "chen", bool(chen), "nhắm 104 sau chen ở giây", duoi_vong[:4], "pro_vong", vi, "hết đường", het, "tới ô trú", den and (round(den[0], 3), den[1]), "gốc nổ sau", round(no, 3), "dư nhỏ nhất", round(min(du), 3) if du else None, "lạc", lac[:4], nhan[:1])
        n, ds, sk, t_bam, no = canh(giu_vong=0.5)
        nhan = [z for k, z in sk if k == "pro_chen"]
        xem("chen mà vòng vẫn làm được (GIẢ cửa duyệt ô nối: dư 0,5 s): giữ vòng như cũ, không ghi lối giữ, có ghi pro_chen giu_vong",
            t_bam and ds[-1][3] and not n._loi_rut and getattr(n, "_loi_chen", None) is None and not [z for k, z in sk if k == "pro_vong"] and len(nhan) == 1 and nhan[0]["tha"] and nhan[0]["giu_vong"] and nhan[0]["du_vong"] == 0.5 and not nhan[0]["giu_loi"], t_bam, ds[-1][3], n._loi_rut, nhan)
        n, ds, sk, t_bam, no = canh(dai=0.3, may_gia=116)
        k_bam = next((k for k, z in enumerate(ds) if z[2].space), None); sau = ds[k_bam + 1:k_bam + 11] if k_bam is not None else []
        rut = [z for k, z in sk if k == "pro_rut_chac" and tuple(z["bo"]) == ("cho", 115)]
        xem("chen giây 153,16 + GIẢ có máy đứng ở 116 trên lối giữ: _rut_chac vẫn xét máy thả bom (không bỏ qua cửa đó), đổi sang lối không qua 116 và giữ lối mới, không hết đường",
            sau and rut and rut[0]["toi"] != 115 and all(116 not in z[2].duong and z[2].dich == rut[0]["toi"] and z[2].ly_do == "rút đường chắc" for z in sau) and not [z for z in ds if z[2].viec == "cuu_nguy"],
            rut[:1], [(round(z[0], 3), z[1], z[2].viec, z[2].dich, z[2].ly_do) for z in sau[:4]])
        # Cùng bàn, chỉ thay đề xuất khi lối sau quả chen đang được giữ.
        rut_goc = NaoPro._rut_chac
        du_thap = []
        def de_xuat_70(n, tot, kq):
            if not du_thap and n._loi_chen == 115 and 70 in kq.sach and 115 in kq.sach:
                moc = max(n.dt_mau, n.cua.nl["nhip_max"]) + n.ts["tre_server"] + n.cua.tre_dung
                if kq.du(70) < moc:
                    du_thap.append((kq.du(70), moc, kq.du(115)))
                    tot = (tot[0], "cho", 70, "đề xuất dư thấp", None)
            return rut_goc(n, tot, kq)
        with patch.object(NaoPro, "_rut_chac", de_xuat_70):
            n, ds, sk, _, _ = canh(dai=0.3, may_gia=116)
        sau = ds[next(k for k, z in enumerate(ds) if z[2].space) + 1:]
        xem("Rút sau chen · Đề xuất 70 dư thấp vẫn thử máy thả ở 116 trước khi giữ 115",
            du_thap and sau and sau[0][2].dich == 85 and 116 not in sau[0][2].duong
            and any(k == "pro_rut_chac" and tuple(z["bo"]) == ("cho", 115) for k, z in sk),
            du_thap, [(z[2].dich, z[2].duong) for z in sau[:2]])
        # CỬA THẬT (không giả duyet_tai): cảnh lúc vòng 104 VỪA DỰNG (192205 t 157,171 = 1,06 s trước quả chen thật): mới có 5 quả, chưa có 2 quả máy (13,9) (12,10) chặn lối ra 103 -> 118. Gọi thẳng _chen_duoc
        def moi_dung(c, r):
            B = list(H); B[6] = "......###......"; h = list(B[r]); h[c] = "M"; B[r] = "".join(h)
            with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")):
                n, ban, tam, q, s, sk = ban_tay(B, bong=[(11, 6, 1.201, 8), (12, 2, 1.007, 3), (13, 3, 0.626, 3), (14, 4, 0.248, 3), (14, 8, 0.139, 3)], suc=8, so_bong=9, toc=10, may=[(14, 0), (12, 10), (14, 12), (12, 10)], xem=False)
            goc = next(i for i, z in ban.bong.items() if z.o == (11, 6)); n.tt.bong_minh.add(goc); n._tt = None
            v = next(v for v in vong_noi.vong.tim(n._tt_chung(8)) if v.day == (104,)); n._nhan_vong((4.01, v, 0.35)); sk.clear(); m = ban.minh
            r = n._chen_duoc(o_cua(m.x, m.y), m.x, m.y, None, "don") if hasattr(n, "_chen_duoc") else None
            return n, r, [z for k, z in sk if k == "pro_chen"], [z["vi"] for k, z in sk if k == "pro_vong"]
        n, r, z, vi = moi_dung(12, 6)
        xem("chen cửa thật: thả ở 102 lúc vòng 104 vừa dựng (lối ra 103 -> 118 còn nguyên) thì cửa vẫn cho ô nối (dư >= du_don): giữ vòng, không ghi lối",
            r is True and n.kh is not None and not vi and not n._loi_rut and len(z) == 1 and z[0]["giu_vong"] and z[0]["du_vong"] is not None and z[0]["du_vong"] >= n.tsp["du_don"], r, z, vi)
        n, r, z, vi = moi_dung(10, 7)
        xem("chen cửa thật: thả ở 115 (hàng 7, tia cắt lối ra 118 của vòng) thì bỏ vòng; quả chen còn lâu mới nổ (không nổ lây theo gốc) nên KHÔNG ép lối, đi tiếp như quả múa / farm thường",
            r is True and n.kh is None and vi == ["chen"] and not n._loi_rut and n._loi_chen is None and len(z) == 1 and z[0]["tha"] and not z[0]["giu_vong"] and z[0]["du_vong"] < n.tsp["du_don"] and z[0]["du"] > 1.3 and not z[0]["giu_loi"], r, z, vi, n._loi_rut)
    with im(): n, ban, tam, q, s, sk = ban_tay(kc.ve("xM..x"), suc=2, so_bong=2, toc=10)
    m = n.ban.minh; o = o_cua(m.x, m.y); n.kh = {"no": n.now + 2.0, "day": (o,), "gio": (n.now + 1.5,), "k": 0, "ra": (o + 1,), "o": o, "tha": n.now + 1.5, "p": 0.5, "x": 1.0, "goc": 0, "tao": n.now}; sk.clear()      # vòng giả đặt ngay ô mình: quả chen làm vòng hết làm được -> tới chốt "còn lối không"
    r = n._chen_duoc(o, m.x, m.y, None, "don") if hasattr(n, "_chen_duoc") else None; z = [v for k, v in sk if k == "pro_chen"]
    xem("chen mà thả xong không còn ô dư >= du_don (hốc thẳng 3 ô, tầm 2): không thả, giữ vòng", r is False and n.kh is not None and z and z[0]["tha"] is False and z[0]["giu_vong"] and not n._loi_rut, r, z)
    return ok


def kiem_duong_nc():
    """BƯỚC 2 VIỆC 1 · ĐƯỜNG MOVE NÂNG CAO (đề bài de_bai_buoc2_duong_nang_cao.md; luật: duong_nc.py; não: NaoPro._huong_nc). Phép kiểm tự viết, CHƯA THẨM ĐỊNH.
    Bàn trống 15 x 13, cho sẵn một đường theo ô; mỗi nhịp hỏi NaoPro._huong rồi cho THÂN ĐI THEO hướng đó (8,3 ms mỗi nhịp, tốc 10, không va chạm, phím ăn ngay nhịp sau).
    Đếm theo đúng luật của thước cham/do_buoc2.py: nhịp chạy DỌC có |dx| >= 15; nhịp chạy NGANG có 6,2 <= dy < 16 (dy theo ô bom (y + 4) // 40)."""
    import contextlib, io, json
    from unittest.mock import patch
    from duong import tam_px
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
    def ban(mx, my, them=()):
        H = [["."] * COT for _ in range(13)]; H[my][mx] = "M"
        for c, r, k in them: H[r][c] = k
        return ["".join(r) for r in H]
    def nao(H, bong=(), lech=(0, 0), tat=False):
        tsp = doc_tsp()
        if tat: tsp["nua_o"]["duong_nang_cao"] = False
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, ban_, tam, q, s, sk = ban_tay(H, bong=bong, suc=8, so_bong=9, toc=10, may=[(14, 12)], lech=lech, xem=False)
        sk.clear(); return n, sk
    def chay(n, o, viec="mua", giu=None, them=0, toi_da=400):
        """-> vết [(ô, lệch ngang, lệch dọc so với tâm ô đang đứng, phím đang giữ, hướng não trả, đã tới đích)]"""
        m = n.ban.minh; x, y = m.x, m.y; v = n.san.v; vet = []; n.dang = (viec, o[-1]); xong = 0
        for _ in range(toi_da):
            if giu is not None: x += VEC[giu][0] * v * 0.0083; y += VEC[giu][1] * v * 0.0083
            i0 = o_cua(x, y); cx, cy = tam_px(i0)
            if i0 not in o: vet.append((i0, x - cx, y - cy, giu, "LAC", False)); break
            con = o[o.index(i0) + 1:]; h = n._huong([(j, 0.0, 0.0) for j in con] if con else [(i0, 0.0, 9.0)], i0, x, y, v, giu)
            vet.append((i0, x - cx, y - cy, giu, h, not con)); giu = h; xong += not con
            if xong > them: break
        return vet
    def so(vet):
        di = [z for z in vet if not z[5]]; doc = [z for z in di if z[3] in (2, 3)]; ngang = [z for z in di if z[3] in (0, 1)]; dy = lambda z: z[2] if z[2] < 16 else z[2] - 40
        return sum(abs(z[1]) >= 15 for z in doc), len(doc), sum(6.2 <= dy(z) < 16 for z in ngang), len(ngang), len(di)
    Z = [ô(3, 2), ô(4, 2), ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6), ô(6, 6), ô(7, 6)]
    # 1a + "không đi vòng": việc không thong thả (múa) chỉ vào đường khi không tốn thêm px nào
    n, sk = nao(ban(3, 2)); a = so(chay(n, Z, giu=0)); n, _ = nao(ban(3, 2), tat=True); b = so(chay(n, Z, giu=0))
    vao = [(z["loai"], z["phia"]) for k, z in sk if k == "pro_duong_vao"]
    xem("đường nâng cao 1a: chạy ngang 2 ô, DỌC 4 ô, rẽ phải (việc múa): >= 85 % nhịp chạy dọc ở trên đường cột, vào làn ngay chỗ rẽ, không chậm hơn bản tắt quá 1 nhịp, có ghi pro_duong_vao cot",
        a[1] and a[0] >= 0.85 * a[1] and a[4] <= b[4] + 8 and b[0] == 0 and ("cot", -1) in vao, "bật", a, "tắt", b, vao)
    xem("đường nâng cao TẮT (nua_o.duong_nang_cao = false): não không có bảng số (dnc None), không nhịp nào chạy dọc trên đường cột, cửa không bật tren_duong", n.dnc is None and b[0] == 0 and not n.cua.tren_duong, n.dnc, b)
    with patch.object(NaoPro, "_huong_nc", side_effect=AssertionError("tắt mà vẫn gọi _huong_nc")):
        n, _ = nao(ban(3, 2), tat=True); c = so(chay(n, Z, giu=0))
    xem("đường nâng cao TẮT: _huong_nc không bao giờ được gọi, vết y hệt lần chạy tắt trước", c == b, c, b)
    n, sk = nao(ban(3, 2)); n.kh = {"tao": 1.0}
    if n.dno: n.dno["co_vong"] = False; n.dno["vong_mem"] = False      # nới luật 22/12 (vong_mem: có vòng vẫn đổi làn khi kịp giờ) -> ca này kiểm luật CŨ nên tắt vong_mem. Claude chính 22/12: ca này kiểm luật CŨ"có vòng thì không đổi làn"; từ bước 2 vòng 2 mặc định dno.co_vong = true (đi nửa ô tới ô nối, có ca riêng trong kiem_diem_nua_o)
    c = so(chay(n, Z, giu=0)); kv = [z["vi"] for k, z in sk if k == "pro_duong_khong"]
    xem("đường nâng cao 1f: đang có vòng nối (dnc.co_vong = false): không đổi làn, vết y hệt bản tắt, ghi pro_duong_khong co_vong đúng 1 lần cho vòng đó", c == b and kv == ["co_vong"], c, b, kv)
    # 1a ngang: từ dưới đi lên rồi chạy ngang 5 ô, rẽ xuống ở cuối -> đường hàng không tốn px
    N5 = [ô(3, 8), ô(3, 7), ô(3, 6), ô(4, 6), ô(5, 6), ô(6, 6), ô(7, 6), ô(8, 6), ô(8, 7)]
    n, sk = nao(ban(3, 8)); vet = chay(n, N5, giu=3); h6 = [z[2] for z in vet if z[3] in (0, 1) and z[0] // COT == 6]; ng = [z[2] for z in vet if z[3] in (0, 1) and z[0] in (ô(5, 6), ô(6, 6), ô(7, 6))]
    xem("đường nâng cao 1a / 1e: đi lên rồi chạy NGANG 5 ô ở hàng 6: >= 85 % nhịp chạy ngang của hàng đó ở trên đường hàng (6,2 <= dy < 16); từ ô thứ ba trở đi lệch xuống giữ trong 6,2-10,8 px (vùng né cả hai hàng)",
        h6 and sum(6.2 <= e < 16 for e in h6) >= 0.85 * len(h6) and ng and min(ng) >= 6.2 and max(ng) <= 10.8, len(h6), sum(6.2 <= e < 16 for e in h6), ng and (round(min(ng), 1), round(max(ng), 1)))
    # thong thả (việc cho, sân thoáng, chỗ sạch): được tốn tới tra_thong_tha px để vào đường; đứng giữa ô rồi chạy dọc 4 ô
    D4 = [ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6)]
    n, _ = nao(ban(5, 2)); a = so(chay(n, D4, viec="cho")); n, _ = nao(ban(5, 2)); m = so(chay(n, D4, viec="mua"))
    xem("đường nâng cao 1a / 1d: đứng giữa ô rồi chạy dọc 4 ô tới đích: việc cho (thong thả) lệch ra đường rồi chạy (>= 85 % nhịp dọc trên đường); việc múa không chịu tốn 17 px nên đi giữa làn như cũ",
        a[0] >= 0.85 * a[1] and m[0] >= 0.7 * m[1], "cho", a, "múa", m)      # nới luật 22/12 (ca_duong, điều 1: bỏ giới hạn px mọi việc ngoài farm): múa cũng lệch ra đường (cũ: m[0] == 0)
    # 1c: cột bên bị chặn giữa quãng -> cả đoạn còn ô chặn phía trước đi giữa làn
    n, sk = nao(ban(3, 2, [(4, 4, "x"), (6, 4, "x")])); vet = chay(n, Z[:-1], giu=0); hep = [abs(z[1]) for z in vet if z[0] in (ô(5, 2), ô(5, 3), ô(5, 4)) and z[3] in (2, 3)]
    xem("đường nâng cao 1c: thùng ở (4,4) và (6,4) chặn cả hai làn bên giữa quãng dọc: từ lúc rẽ tới hết hàng 4 không nhịp nào lệch quá 11 px (đi giữa làn như cũ), có ghi pro_duong_khong het_lan",
        hep and max(hep) <= 11 and any(k == "pro_duong_khong" and z["vi"] == "het_lan" for k, z in sk), hep and round(max(hep), 1), [(k, z.get("vi")) for k, z in sk][:6])
    # 1b: lịch nổ chọn phía
    n, sk = nao(ban(3, 2), bong=[(4, 9, 2.0, 8), (5, 10, 2.0, 8)]); vb = chay(n, Z[:-1], giu=0); a = so(vb); giua2 = [round(z[1], 1) for z in vb if z[3] in (2, 3) and z[1] <= -15]
    # nới luật 22/12 (ca_duong + mot_cot): cũ "không nhịp nào ở trên đường"; nay làn PHẢI (cột 5 + 6) chỉ chạm một cột có tia nên được đi; vẫn cấm đường giữa hai cột cùng sắp nổ (làn trái)
    xem("đường nâng cao 1b: cột 4 và cột 5 CÙNG sắp nổ (bom (4,9) (5,10) tầm 8): chạy dọc cột 5 không nhịp nào ở đường TRÁI (giữa hai cột sắp nổ)", a[1] and not giua2, a, giua2[:5])
    n, sk = nao(ban(3, 2), bong=[(4, 9, 2.0, 8)]); vet = chay(n, Z[:-1], giu=0); a = so(vet); ph = [z[1] for z in vet if z[3] in (2, 3) and abs(z[1]) >= 15]
    xem("đường nâng cao 1b: chỉ cột 4 sắp nổ, chạy dọc cột 5: chọn đường phía cột 6 (lệch dương), không đi sát cột có tia", a[0] >= 0.8 * a[1] and ph and min(ph) > 0, a, ph[:3])
    # đứng chờ trên đường cột: lắc dọc, lệch ngang giữ nguyên, luôn có phím
    n, sk = nao(ban(5, 2)); vet = chay(n, D4, viec="cho", them=120); dg = [z for z in vet if z[5]][25:]
    xem("đường nâng cao 1a: tới đích rồi ĐỨNG CHỜ (việc cho): >= 90 % nhịp đứng có |dx| trong 15-20, lệch dọc trong -17..+1 (thân không vắt xuống hàng dưới), luôn giữ một phím dọc",
        dg and sum(15 <= abs(z[1]) < 20 for z in dg) >= 0.9 * len(dg) and all(-17 <= z[2] <= 1 and z[4] in (2, 3) for z in dg), dg and (round(min(abs(z[1]) for z in dg), 1), round(max(abs(z[1]) for z in dg), 1), round(min(z[2] for z in dg), 1), round(max(z[2] for z in dg), 1)))
    n, sk = nao(ban(5, 6), bong=[(4, 9, 2.0, 8), (6, 9, 2.0, 8)]); vet = chay(n, [ô(5, 6)], viec="cho", them=60)
    xem("đường nâng cao 1b: đứng chờ ở cột 5 mà cột 4 và cột 6 đều sắp nổ: được đứng lệch về một phía (một cột bên riêng lẻ không đủ dính) hoặc đứng giữa, nhưng thước nua_o ở chỗ đứng phải báo không dính với mọi đợt đó",
        all(not nua_o_dinh(n, tam_px(ô(5, 6))[0] + z[1], tam_px(ô(5, 6))[1] + z[2]) for z in vet), [(round(z[1], 1), round(z[2], 1)) for z in vet[-3:]])
    # thoát thẳng theo đường: đang chạy dọc trên đường thì cột mình có bom mới (chỗ đứng hết sạch)
    L3 = [ô(5, 5), ô(5, 4), ô(5, 3), ô(5, 2)]
    n, sk = nao(ban(5, 5), bong=[(5, 11, 2.0, 8)], lech=(-17, 0)); sach0 = n.san.sach_diem(n.ban.minh.x, n.ban.minh.y, n.now); vet = chay(n, L3, viec="cho", giu=3); trong = [z for z in vet if z[0] in L3[:3]]
    xem("đường nâng cao (thoát): đang chạy dọc trên đường cột thì cột mình sắp nổ (bom (5,11) tầm 8, cột bên sạch): chạy thẳng theo đường ra ô sạch (5,2), không nhịp nào bấm ngang về giữa làn",
        not sach0 and trong and all(z[4] in (3, 1) and z[1] <= -15 for z in trong) and vet[-1][5], sach0, [(z[0], round(z[1], 1), z[4]) for z in vet[:6]], vet[-1][5])      # nới luật 22/12 (mot_cot): được nhích RA (phím 1, xa cột có tia, có biên 19,5) nhưng không bao giờ về giữa (cũ: chỉ phím 3)
    n, sk = nao(ban(5, 5), bong=[(5, 11, 2.0, 8), (4, 11, 2.0, 8)], lech=(-17, 0)); vet = chay(n, L3, viec="cho", giu=3); trong = [z for z in vet if z[0] in L3[:3]]
    xem("đường nâng cao (thoát): cùng cảnh nhưng cột bên (4) cũng sắp nổ: KHÔNG chạy thẳng trên đường giữa hai cột, bấm về giữa làn như cũ rồi mới chạy", trong and trong[0][4] == 0 and sum(z[1] <= -15 for z in trong[8:]) == 0, [(z[0], round(z[1], 1), z[4]) for z in vet[:8]])      # nới luật 22/12 (mot_cot): cũ cấm mọi nhịp |dx| >= 15 sau đó; nay làn PHẢI (cột 5 + 6) chỉ chạm một cột có tia nên được, làn TRÁI (giữa cột 4 và 5) vẫn cấm
    # 1f: bom trên đường phải rơi đúng ô: cửa chỉ cho khi thước bom_chac báo chắc
    n, sk = nao(ban(5, 6), lech=(17, 0)); m = n.ban.minh; cua = n.cua
    with im():
        cua.tren_duong = False; r0 = cua.duyet_dat(m.x, m.y, 2, 5)[:2]; cua.tren_duong = True; r1 = cua.duyet_dat(m.x, m.y, 2, 5)[:2]; r2 = cua.duyet_dat(m.x + 2.5, m.y, 2, 5)[:2]; r3 = cua.duyet_dat(m.x, m.y, 0, 5)[:2]
    xem("đường nâng cao 1f: đứng lệch ngang 17 px đang chạy dọc: không báo trên đường thì cửa bác sat_ranh như cũ; báo trên đường thì cửa cho (thước chắc ô); lệch 19,5 px hoặc đang bấm ngang ra phía ranh thì vẫn bác",
        r0 == (False, "sat_ranh") and r1[0] and r2 == (False, "sat_ranh") and r3 == (False, "sat_ranh"), r0, r1, r2, r3)

    import nua_o
    from nao_pro import di_dung
    doc = [112, 127, 142, 143]
    ngang = [98, 99, 100, 115]
    def mau(dx, dy, tia=()):
        n, _ = nao(ban(7, 6), lech=(dx, dy))
        n.kh = None; n._dnc_tt = None; n.dt_mau = 0.0083
        n._toc_cu = (n.san.v, n.now - 1)
        for j, bat in tia:
            n.san.khoang[j] = [(n.now + bat, n.now + bat + 0.45)]
            n.san.sach_tu[j] = n.now + bat + 0.45
        return n

    def buoc(n, ds, giu, rieng=False):
        n.dang = ("cho", ds[-1])
        m = n.ban.minh
        duong = [(j, n.now, n.now) for j in ds]
        return (n._huong_nc if rieng else n._huong)(duong, 97, m.x, m.y, n.san.v, giu)

    n = mau(10.8, 0, [(98, 0.53)])
    h = buoc(n, doc, 0)
    on = mau(17, 0, [(98, 0.53)])
    h2 = buoc(on, doc, 2)
    xem("Làn · Chạy phải về phía 98 sắp nổ thì bỏ căn, đã dọc ổn định +17 vẫn giữ",
        h in (1, 2) and h2 == 2 and on.cua.tren_duong and not n.cua.tren_duong, h, h2)      # nới luật 22/12 (ca_duong): bỏ căn = không bấm tiếp về phía 98 (cũ: chỉ đảo trái 1; nay dừng căn rồi chạy dọc 2 cũng là bỏ căn)

    n = mau(17, -1); n.san.bong.add(82)
    h = buoc(n, [97], 3)
    xem("Làn · Đứng chờ lệch 17, ô trên bị chặn thì không ép lên trượt sang 98",
        di_dung.truot(n.san, 317, 259, 3, n.now) == 0 and h != 3
        and di_dung.truot(n.san, 317, 259, h, n.now) is None and not n.cua.tren_duong, h)

    n = mau(17, 0); a = buoc(n, doc, 2)
    n.san.bong.add(112); n.now += 0.0083; b = buoc(n, doc, 2)
    t = mau(0, 8.5); c = buoc(t, ngang, 0)
    t.san.bong.add(98); t.now += 0.0083; d = buoc(t, ngang, 0)
    xem("Làn · Bom mới chặn ngay trước giữa bước dọc hoặc ngang, về tâm thay vì trượt",
        (a, b, c, d) == (2, 1, 0, 3) and not n.cua.tren_duong, a, b, c, d)

    n = mau(17, 0, [(97, 0.72)]); n.san.bong.add(128)
    h = buoc(n, doc, 2)
    xem("Làn · Đang thoát có ô chéo thứ ba bị bịt thì về tâm", h == 1 and not n.cua.tren_duong, h)

    n = mau(17, 0, [(97, 0.72), (127, 0.21)])
    h = buoc(n, doc, 2)
    xem("Làn · Thoát dọc qua 112 sạch nhưng gặp tia 127 giữa quãng: 127 cùng cột mình (chỉ một cột có tia) nên giữ đường, nhích RA (phím 0), không về giữa",
        h == 0 and not n.cua.tren_duong, h)      # nới luật 22/12 (mot_cot, SỬA ĐIỀU 3 "được move ở đường đó"): cũ h == 1 (bỏ làn về giữa)

    n = mau(17, -1); n.san.bong.add(83)
    h = buoc(n, [97], 3)
    xem("Làn · Đứng chờ có ô chéo trên bên lệch bị chặn thì bỏ lắc", h != 3 and not n.cua.tren_duong, h)

    for ly in ("toc_doi", "may_ban"):
        n = mau(10.8, 0)
        if ly == "toc_doi": n._toc_cu = (n.san.v, n.now - 0.02)
        else: n.dt_mau = 0.031
        h = buoc(n, doc, 0)
        xem("Làn · Không vào đường cột khi " + ly, h == 1 and n._dnc_tt is None, h)

    n = mau(16.14, 8.5, [(98, 0.31), (113, 0.53)])
    n.san.v = 320.0
    h = buoc(n, doc, 0)
    dt = [nua_o.chong(316.14 + 9.1, 268.5, [j]) for j in (98, 113)]
    xem("Làn · Hai hàng kề nổ lệch 220 ms, trôi phải 9,1 px chồng cả hai nên bỏ làn",
        max(dt) < 316 <= sum(dt) and h == 1 and not n.cua.tren_duong, dt, h)

    n = mau(0, 9.61, [(97, 0.53)])
    n._dnc_tt = ("hang", 11.5, n.now)
    h = buoc(n, ngang, 0, True)
    xem("Làn · Giữ đường hàng phải thử y thật 9,61 thay vì chỉ thử đích 11,5",
        nua_o.dinh(300, 269.61, [97], n.san.v, n.cua.nl) and h is None, h)

    n = mau(17, 0)
    n.hoan = True; n._dnc_dc = False; n.cho_tha = (97,); n._loi_rut = ()
    n.cua.tren_duong = True
    doc_co = []
    def doc_nhe(*args):
        doc_co.append(n.cua.tren_duong)
        return n.q_cu
    with im(), patch.object(n, "_nhip_tha", doc_nhe):
        n.quyet(n.ban, n.tam, dict(n.s_tho, t=n.now + 0.0083), [], 2)
    xem("Làn · Nhịp nhẹ không còn cờ trên đường của nhịp trước", doc_co == [False], doc_co)
    return ok


def kiem_diem_nua_o():
    """ĐIỂM NỬA Ô (người dùng 22/12/2026 ~06:10: "đi nửa ô chỉ khác điểm đứng của ô thôi"; não: NaoPro._huong_diem; số: duong_nc.DNO). Phép kiểm tự viết, CHƯA THẨM ĐỊNH.
    Cùng cách chạy với kiem_duong_nc: bàn trống, đường theo ô cho sẵn, thân đi theo hướng não trả 8,3 ms mỗi nhịp, tốc 10, không va chạm. 'cu' = nua_o.diem_nua_o false (= lớp _huong_nc của bản trước)."""
    import contextlib, io
    from unittest.mock import patch
    from duong import tam_px
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "điểm nửa ô ·", ten, *(() if dung else ct))
    def ban(mx, my, them=()):
        H = [["."] * COT for _ in range(13)]; H[my][mx] = "M"
        for c, r, k in them: H[r][c] = k
        return ["".join(r) for r in H]
    def nao(H, bong=(), lech=(0, 0), cu=False, dno=None):
        tsp = doc_tsp()
        if cu: tsp["nua_o"]["diem_nua_o"] = False
        for k, v in (dno or {}).items(): tsp["nua_o"].setdefault("dno", {})[k] = v
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, ban_, tam, q, s, sk = ban_tay(H, bong=bong, suc=8, so_bong=9, toc=10, may=[(14, 12)], lech=lech, xem=False)
        sk.clear(); return n, sk
    def chay(n, o, viec="mua", giu=None, them=0, toi_da=400, kh=None):
        m = n.ban.minh; x, y = m.x, m.y; v = n.san.v; vet = []; xong = 0
        for _ in range(toi_da):
            n.dang = (viec, o[-1]); n.kh = kh
            if giu is not None: x += VEC[giu][0] * v * 0.0083; y += VEC[giu][1] * v * 0.0083
            i0 = o_cua(x, y); cx, cy = tam_px(i0)
            if i0 not in o: vet.append((i0, x - cx, y - cy, giu, "LAC", False)); break
            con = o[o.index(i0) + 1:]; h = n._huong([(j, 0.0, 0.0) for j in con] if con else [(i0, 0.0, 9.0)], i0, x, y, v, giu)
            vet.append((i0, x - cx, y - cy, giu, h, not con)); giu = h; xong += not con
            if xong > them: break
        return vet
    def so(vet):
        di = [z for z in vet if not z[5]]; doc = [z for z in di if z[3] in (2, 3)]; ngang = [z for z in di if z[3] in (0, 1)]; dy = lambda z: z[2] if z[2] < 16 else z[2] - 40
        return sum(abs(z[1]) >= 15 for z in doc), len(doc), sum(6.2 <= dy(z) < 16 for z in ngang), len(ngang), len(di)
    Z = [ô(3, 2), ô(4, 2), ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6), ô(6, 6), ô(7, 6)]
    # 1. đi dọc nhắm 17 px: rẽ ở toạ độ lệch, không chậm hơn
    n, sk = nao(ban(3, 2), dno={"luon": False, "ca_duong": False}); a = so(chay(n, Z, giu=0)); n, _ = nao(ban(3, 2), cu=True); b = so(chay(n, Z, giu=0)); n, _ = nao(ban(3, 2)); l = so(chay(n, Z, giu=0))      # nới luật 22/12: ca kiểm "luon tắt" nên tắt cả ca_duong (điều 1 cho múa tốn px)
    xem("đi ngang 2 ô rồi DỌC 4 ô (việc múa): >= 85 % nhịp chạy dọc ở lệch ngang >= 15 px; luon tắt: không chậm hơn cách giữa ô quá 1 nhịp; luon bật (vòng 2): cũng >= 85 %, chậm hơn không quá 8 nhịp (~67 ms, lệch 17 px giữa quãng)",
        a[1] and a[0] >= 0.85 * a[1] and a[4] <= b[4] + 1 and l[1] and l[0] >= 0.85 * l[1] and l[4] <= b[4] + 8, "luon tắt", a, "cũ", b, "luon", l)
    D4 = [ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6)]
    n, _ = nao(ban(5, 2), dno={"luon_viec": None}); m = so(chay(n, D4, viec="mua")); n, _ = nao(ban(5, 2), dno={"luon": False, "ca_duong": False}); m0 = so(chay(n, D4, viec="mua")); n, _ = nao(ban(5, 2)); md = so(chay(n, D4, viec="mua"))
    F = ban(5, 2, [(c, 12, "x") for c in range(15)]); n, _ = nao(F, dno={"luon_viec": None}); f = so(chay(n, D4, viec="mua"))
    xem("VÒNG 2 luon: đứng giữa ô rồi chạy dọc 4 ô (việc múa): luon_viec = mọi việc thì lệch ra điểm nửa ô (>= 70 % nhịp dọc trên đường); luon tắt, pha farm (15 thùng), hay mặc định (luon_viec chỉ cho / nhặt) thì múa đi giữa như cũ",
        m[1] and m[0] >= 0.7 * m[1] and m0[0] == 0 and f[0] == 0 and md[0] >= 0.7 * md[1], "luon mọi việc", m, "tắt", m0, "farm", f, "mặc định", md)      # nới luật 22/12 (ca_duong): mặc định múa nay cũng lệch (cũ: md[0] == 0); "tắt" = luon + ca_duong tắt
    # 2. đi ngang nhắm 8,5 px; hàng dưới có lịch tia ở XA (2,5 s) thì vẫn đi đường hàng ở dy_san (cũ: bỏ cả quãng)
    N5 = [ô(3, 8), ô(3, 7), ô(3, 6), ô(4, 6), ô(5, 6), ô(6, 6), ô(7, 6), ô(8, 6), ô(8, 7)]
    def ngang6(vet): return [z[2] for z in vet if z[3] in (0, 1) and z[0] in (ô(5, 6), ô(6, 6), ô(7, 6))]
    n, _ = nao(ban(3, 8)); g = ngang6(chay(n, N5, giu=3))
    xem("đi lên rồi NGANG ở hàng 6, hai hàng sạch: lệch xuống giữ trong 6,2-10,8 px từ ô thứ ba", g and 6.2 <= min(g) and max(g) <= 10.8, g and (round(min(g), 1), round(max(g), 1)))
    B = [(10, 7, 0.4, 3)]                                                    # bom ở (10,7) tuổi 0,4 s (nổ sau ~2,6 s): tia ngang hàng 7 (hàng DƯỚI hàng 6) tới cột 7; thân qua hàng 6 trước đó nhiều
    n, sk = nao(ban(3, 8), bong=B); g = ngang6(chay(n, N5, giu=3)); n, sk2 = nao(ban(3, 8), bong=B, cu=True); g2 = ngang6(chay(n, N5, giu=3))
    ln = lambda sk: sum(k == "pro_duong_khong" and z["vi"] == "lich_no" for k, z in sk); vao = [z["phia"] for k, z in sk if k == "pro_duong_vao" and z["loai"] == "hang"]
    xem("hàng dưới có đợt tia ở xa (~2,6 s): mới vẫn vào đường hàng ở lệch 6,2-9 px (dy_san, San còn coi thân ở ô mình), không báo lich_no; cũ bác cả quãng (lich_no; lệch 8,4 chỉ là tình cờ lúc rẽ)",
        g and min(g) >= 6.2 and max(g) <= 9.0 and ln(sk) == 0 and ln(sk2) > 0 and vao, g and (round(min(g), 1), round(max(g), 1)), ln(sk), ln(sk2), vao)
    # 3. ô bên bị chặn xa phía trước: còn đi đường ở đoạn đầu, tới gần thì trục ngang về tâm, không bao giờ ép vào chỗ game kéo / trượt
    D7 = [ô(5, 1), ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6), ô(5, 7), ô(5, 8)]
    n, sk = nao(ban(5, 1, [(4, 7, "x"), (6, 7, "x")]), lech=(17, 0)); vet = chay(n, D7, viec="cho", giu=2)
    dau = [abs(z[1]) for z in vet if z[0] in (ô(5, 2), ô(5, 3))]; gan = [abs(z[1]) for z in vet if z[0] in (ô(5, 6), ô(5, 7))]
    xem("thùng chặn hai làn bên ở hàng 7, chạy dọc cột 5 từ hàng 1: hàng 2-3 vẫn trên đường (cũ: cả quãng giữa làn), hàng 6-7 trục ngang về giữa làn như cũ (<= 11 px, như ca 1c)",
        dau and min(dau) >= 15 and gan and max(gan) <= 11, dau and round(min(dau), 1), gan and round(max(gan), 1))
    # 4. cột bên sắp nổ: chọn phía kia (hoặc tâm), thước nua_o không báo dính ở mọi nhịp trên đường
    n, sk = nao(ban(3, 2), bong=[(4, 9, 2.0, 8)]); vet = chay(n, Z[:-1], giu=0); ph = [z[1] for z in vet if z[3] in (2, 3) and abs(z[1]) >= 15]
    xem("cột 4 sắp nổ, chạy dọc cột 5: chỉ lệch về phía cột 6", ph and min(ph) > 0, ph[:3])
    # 5. farm (còn > 14 thùng ở hàng 12): không chậm hơn cách cũ quá 1 nhịp
    F = ban(3, 2, [(c, 12, "x") for c in range(15)])
    n, _ = nao(F); a = so(chay(n, Z, viec="farm", giu=0)); n, _ = nao(F, cu=True); b = so(chay(n, Z, viec="farm", giu=0))
    xem("pha farm (15 thùng): cùng đường theo ô, số nhịp tới đích không hơn cách cũ quá 1", a[4] <= b[4] + 1 and a[1], "mới", a, "cũ", b)
    # 6. vòng nối đang chạy, đi TỚI ô nối (kh.o khác ô đang đứng): co_vong bật thì nhắm điểm nửa ô; tắt thì như cũ; đang ở chính ô nối thì như cũ
    kh = {"tao": 1.0, "o": Z[-1]}
    n, _ = nao(ban(3, 2), dno={"co_vong": True}); a = so(chay(n, Z, giu=0, kh=kh)); n, _ = nao(ban(3, 2), dno={"co_vong": False, "vong_mem": False}); b = so(chay(n, Z, giu=0, kh=kh)); n, _ = nao(ban(3, 2), cu=True); c = so(chay(n, Z, giu=0, kh=kh))      # nới luật 22/12: "tắt" = co_vong + vong_mem tắt (vong_mem: có vòng vẫn đổi làn khi kịp giờ)
    xem("đi tới ô nối: dno.co_vong bật thì >= 85 % nhịp dọc trên đường; tắt thì vết y hệt cách cũ (không đổi làn)", a[1] and a[0] >= 0.85 * a[1] and b == c and c[0] == 0, a, b, c)
    n, _ = nao(ban(5, 2))
    n.dang = ("noi", ô(5, 2)); n.kh = {"tao": 1.0, "o": ô(5, 2)}; m = n.ban.minh; r = n._huong_diem([(ô(5, 3), 0.0, 0.0), (ô(5, 4), 0.0, 0.0)], ô(5, 2), m.x, m.y, n.san.v, 2)
    xem("đang ở chính ô nối (canh bấm): _huong_diem trả None (đi như cũ)", r is None, r)
    n, _ = nao(ban(3, 2), dno={"co_vong": True}); kx = {"tao": 1.0, "o": Z[-1], "tha": n.now + 0.25}; a = so(chay(n, Z, giu=0, kh=kx)); n, _ = nao(ban(3, 2), cu=True); c = so(chay(n, Z, giu=0, kh=kx))
    xem("VÒNG 2 · đi tới ô nối mà còn < dno.ve_noi (0,4 s) tới giờ bấm: về cách đi cũ (vết y hệt cũ)", a == c, a, c)
    # 7. tắt công tắc = y hệt: _huong_diem không bao giờ được gọi
    with patch.object(NaoPro, "_huong_diem", side_effect=AssertionError("tắt mà vẫn gọi _huong_diem")):
        n, _ = nao(ban(3, 2), cu=True); c = so(chay(n, Z, giu=0))
    n, _ = nao(ban(3, 2), cu=True); b = so(chay(n, Z, giu=0))
    xem("TẮT (nua_o.diem_nua_o = false): dno None, _huong_diem không được gọi, vết như lớp _huong_nc", n.dno is None and c == b, c, b)
    # 8. CHỖ TRÚ NỬA Ô (dno.tru): bom (8,6) tầm 4 sắp nổ -> tia ngang hàng 6 qua (5,6); thân đứng giữa (5,6)
    import nua_o
    def tru(mx, my, bong):
        n, _ = nao(ban(mx, my), bong=bong, dno={"tru": True}); m = n.ban.minh; kq = n.san.tim2(m.x, m.y); return n, kq
    i = ô(5, 6); P = (tam_px(i)[0], tam_px(i)[1] + 12.0)
    n, kq = tru(5, 6, [(8, 6, 2.6, 4)]); k = kq.khoa_sach.get(i); tg = kq.sach.get(i, 9) - n.now; td = kq.sach.get(ô(5, 7), 9) - n.now
    n.dang = ("cho", i); h = n._huong0(kq.duong(i), i, n.ban.minh.x, n.ban.minh.y, n.san.v, None) if i in kq.sach else None
    o_tia = [q for q in nua_o.o_than(*P, 4.0) if n.san.khoang[q]]
    xem("(a) tia NGANG hàng mình sắp tới, ô dưới sạch: ô đang đứng thành chỗ trú ở lệch xuống 12 px (tới sớm hơn ô dưới), lái xuống, thước nua_o ở điểm đó không dính",
        k == i * 16 + 15 and tg < td and h == 2 and o_tia == [i] and not nua_o.dinh(*P, o_tia, 0.0, n.cua.nl), k, round(tg, 3), round(td, 3), h, o_tia)
    n, kq = tru(5, 6, [(8, 6, 2.6, 4), (2, 7, 2.6, 4)])
    xem("(b) như (a) nhưng hàng dưới cũng sắp có tia (bom (2,7)): KHÔNG trú ở điểm lệch của (5,6)", kq.khoa_sach.get(i) != i * 16 + 15, kq.khoa_sach.get(i))
    n, kq = tru(5, 6, [(5, 3, 2.6, 5)])
    xem("(c) tia DỌC cột mình chạy qua cả ô dưới (bom (5,3) tầm 5): không có chỗ trú nửa ô ở (5,6), cũng không ở lệch ngang", kq.khoa_sach.get(i) != i * 16 + 15, kq.khoa_sach.get(i))
    def tia_gia(bat):                                                         # tia ở ô (5,6) bắt đầu sau `bat` giây (âm = đang cháy), không bom nào khác
        n, _ = nao(ban(5, 6), dno={"tru": True}); n.san.khoang[i] = [(n.now + bat, n.now + bat + 0.7)]; n.san.sach_tu[i] = n.now + bat + 0.7
        m = n.ban.minh; return n.san.tim2(m.x, m.y).khoa_sach.get(i) == i * 16 + 15
    khong = not tia_gia(-0.01) and tia_gia(0.2)
    n4, kq4 = tru(5, 5, [(8, 6, 2.6, 4)]); khong2 = kq4.khoa_sach.get(i) != i * 16 + 15
    xem("(d) tia ở ô mình ĐANG cháy (thân giữa ô đã dính): tới điểm trú không kịp, không chọn; tia sau 0,2 s: chọn; đứng (5,5) đã sạch: không thêm chỗ trú ở ô kề (chỉ thêm khi sớm hơn mọi ô sạch)", khong and khong2, khong, khong2)
    n3, _ = nao(ban(5, 6), bong=[(8, 6, 2.6, 4)], dno={"tru": False}); m3 = n3.ban.minh; kq3 = n3.san.tim2(m3.x, m3.y)
    xem("(e) dno.tru tắt: không có khoá chỗ trú, lớp San như cũ ((5,6) chỉ sạch SAU đợt tia)", kq3.khoa_sach.get(i) != i * 16 + 15 and "Tru" not in type(n3.san).__name__ and kq3.sach.get(i, 9) - n3.now > 0.5, type(n3.san).__name__, kq3.sach.get(i))
    # Ô 97. Tách chỗ bịt xa khỏi nguy cơ trượt ngay ở bước 97 → 112.
    import di_dung
    def sat_cot(chan, tia):
        n, _ = nao(ban(7, 6, [(8, 9, "x")] if chan else []), lech=(17, -4))
        n.dang = ("cho", 157)
        s = n.san
        # Đã đi làn phải từ nhịp trước. Nếu chưa chọn làn, luon có thể chọn luôn bên trái.
        n._huong(s.tim2(317, 252).duong(157), 97, 317, 252, s.v, 2)
        s.khoang[tia] = [(n.now - 0.01, n.now + 0.49)]
        s.sach_tu[tia] = n.now + 0.49
        h = n._huong(s.tim2(317, 256).duong(157), 97, 317, 256, s.v, 2)
        return n, h
    n, h = sat_cot(True, 158)
    xem("cột bên có tia ở cuối quãng, ô 143 bịt từ ô thứ tư: về tâm ngay", h == 1, h)
    for chan in (True, False):
        n, h = sat_cot(chan, 98)
        # Nếu tiếp tục xuống, sau 12,5 ms thân ở (317,260). Bom mới xuất hiện ngay lúc đổi phím.
        s = n.san
        s.bong.add(112)
        p = di_dung.diem_truot(s, 317, 260, 2, s.v * n.dnc["tre_p95"], n.now + 0.0125)
        dt = nua_o.chong(*p, [98])
        xem(f"tia 98, bom bịt 112 giữa bước (chặn 143 = {chan}): phím xuống cũ trượt 331,66 px², phải rời làn trước",
            abs(dt - 331.66) < 0.01 and h == 1, p, dt, h)
    # Nếu bom đã hiện và đường mới đi lên, hướng xuống cũ vẫn có thể trượt phải.
    n.now += 0.0125
    s.now = n.cua.now = n.now
    n.dang = ("cho", 52)
    doi = s.tim2(317, 260).duong(52)
    h = n._huong_diem(doi, 97, 317, 260, s.v, 2)
    xem("bom 112 đã hiện, tìm lại qua 82: không chọn làn khi phím xuống cũ còn trượt vào tia 98",
        doi[0][0] == 82 and h is None, doi, h)
    # Ở mép phải 97, thân chỉ chạm một phần tia 112. Đứng ở +8 thì qua thước, trôi khi phanh thì dính.
    n, _ = nao(ban(7, 6), lech=(14, 6.2))
    n.dang = ("cho", 100)
    n.san.khoang[112] = [(n.now + 0.02, n.now + 0.47)]
    n.san.sach_tu[112] = n.now + 0.47
    def hang(dy):
        return n._huong_diem([(j, 0, 0) for j in (98, 99, 100)], 97, 314, 260 + dy, n.san.v, 0)
    ha, hb = hang(6.2), hang(6.8)
    phanh = 268 + n.san.v * n.dnc["tre_p95"]
    xem("tia 112 tới khi phanh: +6,2 phải xét quãng phanh, +6,8 đã trong dải giữ thì đi ngang",
        nua_o.chong(314, phanh, [112]) >= 316 and ha is None and hb == 0, ha, hb)
    n, _ = nao(ban(7, 6))
    def dung(viec):
        n.dang = (viec, 97)
        return n._huong_diem([(97, n.now, n.now + 1)], 97, 300, 260, n.san.v, 2)
    cho, nhat, farm = map(dung, ("cho", "nhat", "farm"))
    n.dang = ("nhat", 143)
    di = n._huong_diem([(j, 0, 0) for j in (112, 127, 142, 143)], 97, 300, 260, n.san.v, 2)
    xem("luon bật: chỉ chờ đứng lệch, nhặt vẫn đi lệch trên đường tới chỗ rẽ",
        cho is not None and nhat is None and farm is None and di in (0, 1), cho, nhat, farm, di)

    # Thử hướng trả về thật, kể cả khi lớp chọn làn trả None. Tách bom mới
    # bịt bước tới khỏi vật cản xa ở ô 143 của ca dọc.
    def bit_buoc(x, y, dich, giu, bom, tia, dt, tre, doi_toc=False, dai=False, du_phong=False):
        n, _ = nao(ban(7, 6, [(6, 6, "x")]), lech=(x - 300, y - 260))
        san = n.san; v = san.v
        n.dang = ("cho", dich); n.cua.giu = giu
        n.dt_mau = 0.036 if dai else dt
        if doi_toc: n._toc_cu = (v, n.now - 0.010)
        if du_phong: n.kh = {"tao": n.now, "o": 52, "tha": n.now + 0.25}
        san.khoang[tia] = [(n.now - 0.01, n.now + 0.49)]
        san.sach_tu[tia] = n.now + 0.49
        d = san.tim2(x, y).duong(dich)
        h = n._huong(d, 97, x, y, v, giu)
        qua = len(d) > 1 or dich != 97
        duyet = all(n.cua.duyet_di(x, y, g, san, qua)[0] for g in (giu, h))
        a, b = di_dung.diem_truot(san, x, y, giu, v * dt, n.now)
        san.bong.add(bom)
        def troi(t):
            return di_dung.diem_truot(san, a, b, giu, v * t, n.now + dt)
        # Đổi từ nhịp trước: lúc bom hiện chỉ còn trôi p95 - dt.
        p = troi(n.dnc["tre_p95"] - dt)
        q = di_dung.diem_truot(san, *p, h, v * dt, n.now + n.dnc["tre_p95"])
        return h, duyet, *(round(nua_o.chong(*z, [tia]), 2) for z in (troi(tre), p, q))
    for toc, dai in ((False, False), (True, False), (False, True)):
        r = bit_buoc(317, 260, 97, 3, 82, 98, 0.0125, 0.0285, toc, dai)
        xem(f"chờ 97, bom bịt 82 sau 12,5 ms, tia 98: đổi trái sớm (đổi tốc={toc}, mẫu dài={dai})",
            r[:3] == (1, True, 331.66) and max(r[3:]) < 316, r)
    for dp in (False, True):
        r = bit_buoc(311.5, 268, 100, 0, 98, 112, 0.00833, 0.025, du_phong=dp)
        xem(f"97 → 100, bom bịt 98 sau 8,33 ms, tia 112: đổi lên sớm (dự phòng={dp})",
            r[:3] == (3, True, 327.38) and max(r[3:]) < 316, r)

    # Tách ca 18 cũ. Cùng hướng xuống và tia 98, chỉ còn bom mới ở 112,
    # không có chặn xa và không có quãng dọc để lan_doc_diem bác thay.
    r = bit_buoc(317, 254, 97, 2, 112, 98, 1 / 60, 0.0285)
    xem("lắc xuống tại 97, chỉ bịt 112, không chặn 143: phanh trước khi trượt vào 98",
        r[0] == 1 and r[1] and r[2] >= 316 and max(r[3:]) < 316, r)

    # Đang ở mép trên của dải giữ. Khi tia còn xa phải phân biệt 8,8 và 9,1.
    # Khi tia tới trong lúc phím còn trôi, ngay cả ở 8,8 cũng phải đổi lên.
    n, _ = nao(ban(7, 6), lech=(14, 8.8))
    n.dang = ("cho", 100); n.cua.giu = 0
    def mep(dy, bat):
        n.san.khoang[112] = [(n.now + bat, n.now + bat + 0.5)]
        n.san.sach_tu[112] = n.now + bat + 0.5
        return n._huong([(j, 0, 0) for j in (98, 99, 100)], 97, 314, 260 + dy, n.san.v, 0)
    tren = mep(8.8, 1.5), mep(9.1, 1.5), mep(8.8, 0.020)
    xem("mép trên dải 8,9 px: giữ 8,8, căn lại 9,1, phanh sớm khi tia 112 tới sau 20 ms", tren == (0, 3, 3), tren)

    n, _ = nao(ban(7, 6))
    n.dt_mau = 0.0125
    def cho_lech(viec, dx, dy, giu):
        n.dang = (viec, 97); n.cua.giu = giu
        return n._huong([(97, n.now, n.now + 1)], 97, 300 + dx, 260 + dy, n.san.v, giu)
    dung_lech = cho_lech("cho", 12, 0, 0), cho_lech("farm", 17, 0, 3)
    xem("cắt phím căn phải khi không đủ biên, đổi sang farm ở +17 px vẫn đi về tâm", dung_lech == (1, 1), dung_lech)
    xem("chờ lệch +17 px, đang lên gần ranh trên: đảo xuống trước quãng trôi", cho_lech("cho", 17, -10, 3) == 2)

    # Một vòng có giờ hẹn. Tách mốc 0,4 s khỏi chốt đã ở ô nối.
    n, _ = nao(ban(5, 2), lech=(17, 0))
    s = n.san; t0 = n.now; hen = t0 + 0.401
    n.kh = {"tao": t0, "o": 65, "tha": hen, "k": 0, "day": [65, 66]}
    n.dang = ("noi", 65); n.dno["vong_mem"] = False      # nới luật 22/12: ca kiểm cơ chế co_vong / ve_noi cũ nên tắt vong_mem (mặc định mới đổi làn khi kịp giờ)
    def vao_lan():
        return n._huong_diem([(50, 0, 0), (65, 0, 0)], 35, 237, 100, s.v, 2)
    mac_dinh = vao_lan()
    n.dno["co_vong"] = True
    con_401 = vao_lan()
    n.kh["o"] = 35
    tai_o = vao_lan()
    n.kh["o"] = 65
    n.now = s.now = n.cua.now = t0 + 0.002
    con_399 = vao_lan()
    x, y = 237, 100 + s.v * 0.002
    # Trễ hai nhịp 12,5 ms. Duyệt đặt ở nhịp đầu tiên tới hẹn hoặc sau đó.
    phim = [2, 2]; giu = 2; dat = None
    for _ in range(42):
        i = o_cua(x, y)
        n.dt_mau = 0.0125; n.cua.giu = giu
        n.ban.minh = n.ban.minh._replace(x=x, y=y, x2=x, y2=y)
        h = n._huong(s.tim2(x, y).duong(65), i, x, y, s.v, giu)
        if n.now >= hen and i == 65 and n.cua.duyet_dat(x, y, h, 5)[0]:
            dat = n.now - hen
            break
        phim.append(h); giu = h
        x, y = di_dung.diem_truot(s, x, y, phim.pop(0), s.v * n.dt_mau, n.now)
        n.now = s.now = n.cua.now = n.now + n.dt_mau
    moc = mac_dinh, con_401, tai_o, con_399
    xem("35 → 65 lệch +17, mặc định tắt, bật thì phân biệt 401 / 399 ms và chính ô nối, trôi 25 ms vẫn kịp cửa đặt",
        moc == (None, 2, None, None) and dat is not None and dat <= n.tsp["vong"]["tre_nhat"], moc, dat)

    # Căn sang trái có thể không tốn thêm px cho cả đường, nhưng trễ ngay ô đầu.
    n, _ = nao(ban(9, 9), lech=(6.26, -5.67), dno={"co_vong": True})
    n.kh = {"tao": n.now, "o": 160, "tha": n.now + 1.413}
    n.dang = ("cho", 171)
    duong = [(j, n.now + 0.144 + k * 40 / n.san.v, n.now + 0.144 + k * 40 / n.san.v)
             for k, j in enumerate((159, 158, 157, 156, 171))]
    h = n._huong(duong, 144, 386.26, 374.33, n.san.v, 1)
    xem("đang có vòng, rẽ xuống 159 ngay khi đủ lệch để kịp mốc 144 ms", h == 2, h)
    n, _ = nao(ban(8, 12), lech=(6.05, -5.02), dno={"co_vong": True})
    n.kh = {"tao": n.now, "o": 156, "tha": n.now + 1.609}
    n.dang = ("mua", 170)
    duong = [(j, n.now + 0.110 + k * 40 / n.san.v, n.now + 0.110 + k * 40 / n.san.v)
             for k, j in enumerate((173, 172, 171, 170))]
    h = n._huong(duong, 188, 346.05, 494.98, n.san.v, 1)
    xem("188 → 173 rồi rẽ trái: đi lên ngay, căn qua tâm sẽ trễ bước đầu 110 ms", h == 3, h)

    # Đồng hồ cho 33/34. Phím trái cũ còn chạy một nhịp. Đo lúc thân
    # thực sự sang ô đầu, không dùng giờ dự báo của San.
    def do_re(i, x, y, ds, viec, noi, han):
        cx, cy = tam_px(i)
        n, _ = nao(ban(i % COT, i // COT), lech=(x - cx, y - cy), dno={"co_vong": True})
        s = n.san; t0 = n.now; v = s.v; dt = 0.0125
        n.dang = (viec, ds[-1]); n.kh = {"tao": t0, "o": noi, "tha": t0 + 1.4}
        d = [(j, t0 + han + k * 40 / v, t0 + han + k * 40 / v) for k, j in enumerate(ds)]
        giu = 1; vao = None
        for k in range(1, 16):
            n.dt_mau = dt; n.cua.giu = giu
            h = n._huong(d, i, x, y, v, giu)
            x, y = di_dung.diem_truot(s, x, y, giu, v * dt, n.now)
            giu = h; n.now = s.now = n.cua.now = t0 + k * dt
            if o_cua(x, y) == ds[0]:
                vao = k * dt
                break
        return vao
    a = do_re(144, 386.26, 374.33, (159, 158, 157, 156, 171), "cho", 160, 0.144)
    b = do_re(188, 346.05, 494.98, (173, 172, 171, 170), "mua", 156, 0.110)

    # Bịt 112 sau 2 ms. Mẫu kế ở 25 ms, lệnh ăn sau 28,5 ms.
    # Cùng thước cho cả cột cháy. Đo tới lúc thân vào ô vòng tránh 96.
    def bit_som(cu):
        n, _ = nao(ban(7, 6), lech=(10, 0), cu=cu)
        n.dang = ("cho", 157); n.dt_mau = 0.025; n.cua.giu = 2
        # Đang có hẹn, co_vong tắt. Hướng xuống đến từ nhánh dự phòng.
        n.kh = {"tao": n.now, "o": 157, "tha": n.now + 0.9}
        s = n.san; v = s.v; t0 = n.now; tia = (83, 98, 113)
        for j in tia:
            s.khoang[j] = [(t0 - 0.01, t0 + 0.49)]; s.sach_tu[j] = t0 + 0.49
        h = n._huong(s.tim2(310, 260).duong(157), 97, 310, 260, v, 2)
        duyet = n.cua.duyet_di(310, 260, h, s, True)[0]
        x, y = di_dung.diem_truot(s, 310, 260, 2, v * 0.002, t0)
        s.bong.add(112)
        x, y = di_dung.diem_truot(s, x, y, 2, v * 0.023, t0 + 0.002)
        dt1 = nua_o.chong(x, y, tia)
        # Sau bịt, tính lại đường tới cùng đích. Phím có hiệu lực sau 1 mẫu + 3,5 ms.
        den = None; dinh = dt1; giu = h
        p = di_dung.diem_truot(s, x, y, 2, v * 0.0035, t0 + 0.025)
        for k in range(1, 13):
            n.now = s.now = n.cua.now = t0 + k * 0.025
            n.cua.giu = giu
            n.ban.minh = n.ban.minh._replace(x=x, y=y, x2=x, y2=y)
            duong = s.tim2(x, y).duong(157)
            if not duong: break
            moi = n._huong(duong, o_cua(x, y), x, y, v, giu)
            # Tính từ cùng điểm bắt đầu giữ phím tới mẫu và tới lúc đổi.
            x, y = di_dung.diem_truot(s, *p, giu, v * 0.0215, n.now + 0.0035)
            q = di_dung.diem_truot(s, *p, giu, v * 0.025, n.now + 0.0035)
            dinh = max(dinh, nua_o.chong(*p, tia), nua_o.chong(x, y, tia), nua_o.chong(*q, tia))
            p, giu = q, moi
            if o_cua(x, y) == 96:
                den = (k + 1) * 0.025
                break
        return h, duyet, round(dt1, 2), round(dinh, 2), den
    cu, moi = bit_som(True), bit_som(False)
    xem("97 → 157 bịt 112 sau 2 ms, mẫu 25 ms: bẻ trái ngay, tổng chồng dưới 316, tới 96 trước bản tắt",
        cu[3] >= 316 and moi[0] == 1 and moi[1] and max(moi[2:4]) < 316 and moi[4] and (cu[4] is None or moi[4] < cu[4]), cu, moi)
    xem("đo giờ vào 159 / 173 với phím cũ và giờ vòng tránh qua 96 sau khi bịt 112",
        a and a <= 0.144 and b and b <= 0.110 and moi[4] and moi[4] <= 0.175, a, b, moi)

    # Ghim riêng hình học hai lối lui. Dư lấy từ nút trên vết diễn tập.
    def loi_lui(i, x, y, giu, du):
        cx, cy = tam_px(i)
        n, _ = nao(ban(i % COT, i // COT), lech=(x - cx, y - cy))
        s = n.san; dich = i - COT + 1; n.dang = ("cho", dich)
        n.cua.cho = [(i, n.now - 0.0083, 8)]; n.cua.giu = giu
        s.bong.add(i); s.khoang[i] = [(n.now + 0.22, n.now + 0.97)]
        s.sach_tu[i] = n.now + 0.97
        n.kq = s.tim2(x, y)
        d = [(i - COT, n.now + 0.15, n.now + 0.15), (dich, n.now + 0.275, n.now + 9)]
        with patch.object(n.kq, "du", return_value=du):
            return n._huong(d, i, x, y, s.v, giu)
    lui = loi_lui(69, 374.93, 187.83, 3, 0.005), loi_lui(56, 455.08, 148.29, 0, 0.01186)
    xem("vừa thả ở 69 / 56, lên rồi phải, dư ít hơn quãng lệch trái: căn phải trước", lui == (0, 0), lui)

    n, _ = nao(ban(6, 2), lech=(-9.44, 6.83))
    n.dang = ("cho", 36); n.dt_mau = 0.0083; n.cua.giu = 1
    h = n._huong([(36, n.now, n.now + 9)], 36, 250.56, 106.83, n.san.v, 1)
    xem("phanh tại 36 khi còn trong hộp đặt: căn lên, không đảo ngang và cửa đặt còn mở",
        h == 3 and n._dnc_dc and n.cua.duyet_dat(250.56, 106.83, h, 5)[0], h)
    return ok


def kiem_tru_nua_o():
    """CHỖ TRÚ NỬA Ô, vòng sửa 22/12 theo soi 20261222_diem_nua_o_soi1.md #9, #10 (não: NaoPro._tim_tru / _them_tru / _chon_tru / _huong_tru). Phép kiểm tự viết, CHƯA THẨM ĐỊNH.
    Trận dựng: bàn trống, lịch tia BƠM thẳng vào sân chính mỗi nhịp (giờ đúng, không biên), _dat tắt; thân đi theo phím não trả với TRỄ PHÍM tre (mặc định 28,5 ms = dnc.tre_p95: phím mới ăn sau ngần ấy,
    trong lúc đó thân đi theo phím cũ), tốc 10 thật (333,8 px/s), nhịp 8,3 ms; DÍNH = luật game: tổng chồng >= 316 px² trên các ô đang có tia.
    Mỗi ca (a)-(e) SAI trên bản trước vòng sửa (HEAD b868251 bật tru), ĐẠT trên bản này."""
    import contextlib, io
    from unittest.mock import patch
    from duong import tam_px, MAI
    import nua_o
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "chỗ trú nửa ô ·", ten, *(() if dung else ct))
    def ban(mx, my): H = [["."] * COT for _ in range(13)]; H[my][mx] = "M"; return ["".join(r) for r in H]
    import nao_pro, vong_noi
    from types import SimpleNamespace
    dong_ho = SimpleNamespace(perf_counter=lambda: 100.0)                     # đồng hồ máy cố định (như kiem_v3): ngân sách giờ của não không cắt theo tải máy -> kết quả lặp lại được
    def tao(tru, mx=5, my=6, lech=(0, 0), lich=None, may=((14, 12),)):
        tsp = doc_tsp(); tsp["nua_o"].setdefault("dno", {})["tru"] = tru
        with im(), patch(__name__ + ".doc_tsp", lambda: tsp), patch.object(nao_pro, "time", dong_ho), patch.object(vong_noi, "time", dong_ho):
            n, ban_, tam, q, s, sk = ban_tay(ban(mx, my), suc=8, so_bong=0, toc=10, may=list(may), lech=lech, xem=False)      # không còn bom trong tay: việc chỉ là NÉ
        sk.clear(); t0 = n.now
        if lich is not None:                                                  # {ô: [(a, b)]} giây tương đối so với t0: bơm vào sân CHÍNH mỗi nhịp (sân dựng khác thì không)
            goc_moi = n.cua.moi_nhip
            def moi(b, t, now):
                san = goc_moi(b, t, now)
                for i, ks in lich.items():
                    kk = [[t0 + a, t0 + c] for a, c in ks if t0 + c > now]; san.khoang[i] = kk; san.sach_tu[i] = kk[-1][1] if kk else -MAI
                return san
            n.cua.moi_nhip = moi
            with im(), patch.object(nao_pro, "time", dong_ho), patch.object(vong_noi, "time", dong_ho): q, s = buoc(n, ban_, tam, s, 0.0001, None)
        return n, ban_, tam, s, sk, t0
    def buoc(n, ban_, tam, s, dt, giu, xy=None):
        t = s["t"] + dt; ng = [dict(z) for z in s["nguoi"]]; minh = {} if xy is None else {"x": xy[0], "y": xy[1], "x2": xy[0], "y2": xy[1]}; ng[0].update(minh); s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng}; cu = ban_.mau
        m = cu._replace(t=t, gio=s["gio"], nguoi=tuple(z._replace(**{k: v for k, v in minh.items() if k in z._fields}) if z.minh else z for z in cu.nguoi))
        sks = ban_.cap_nhat(m); tam.cap_nhat(ban_, sks); return n.quyet(ban_, tam, s, sks, giu), s
    def chay(n, ban_, tam, s, t0, lich, giay, giu=None, tre=0.0285, dt=0.0083):
        """-> vết [(t tương đối, ô, lệch x, lệch y, hướng não, việc, đích, px² chồng tia lúc đó)]"""
        x, y = n.ban.minh.x, n.ban.minh.y; v = 333.8; dang = giu; cho = []; vet = []; h = giu
        with patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), im(), patch.object(nao_pro, "time", dong_ho), patch.object(vong_noi, "time", dong_ho):
            while s["t"] - t0 < giay:
                if dang is not None:
                    nx, ny = x + VEC[dang][0] * v * dt, y + VEC[dang][1] * v * dt
                    if 16 <= nx <= COT * 40 - 16 and 0 <= ny <= 13 * 40 - 20: x, y = nx, ny
                q, s = buoc(n, ban_, tam, s, dt, h, (x, y)); t = s["t"] - t0
                if q.huong != h: cho.append((s["t"] + tre, q.huong)); h = q.huong
                while cho and cho[0][0] <= s["t"] + 1e-9: dang = cho.pop(0)[1]
                song = [i for i, ks in lich.items() if any(a <= t <= c for a, c in ks)]; i0 = o_cua(x, y); cx, cy = tam_px(i0)
                vet.append((round(t, 3), i0, round(x - cx, 1), round(y - cy, 1), q.huong, q.viec, q.dich, round(nua_o.chong(x, y, song), 1)))
        return vet
    i = ô(5, 6); d = ô(5, 7); HANG6 = {ô(c, 6): [(0.25, 0.95)] for c in range(1, 10)}
    # (a) tia NGANG hàng 6 tới sau 0,25 s, cháy 0,7 s; ô dưới (5,7) sạch; thân giữa (5,6)
    n, b, tam, s, sk, t0 = tao(True, lich=HANG6); vet = chay(n, b, tam, s, t0, HANG6, 1.1)
    tru = [z for k, z in sk if k == "pro_tru"]; trong = [z for z in vet if 0.25 <= z[0] <= 0.95]
    xau = max(z[7] for z in vet); h6 = [z for z in trong if z[1] // COT == 6]
    xem("(a) tia ngang hàng mình, ô dưới sạch: chọn chỗ trú ô (5,6) lệch xuống 12 px, không dính (chồng < 316 mọi nhịp); lúc tia cháy, còn ở hàng 6 thì chỉ ở (5,6) và lệch xuống >= 10 px",
        tru and tru[0]["o"] == i and xau < 316 and all(z[1] == i and z[3] >= 10 for z in h6), len(tru), round(xau, 1), [z for z in vet if z[7] >= 316][:3], [z for z in h6 if z[1] != i or z[3] < 10][:3])
    # (b) như (a) + ô CHÉO dưới-trái (4,7) cũng có tia cùng lúc: vùng đứng (trôi + sai số) chạm nó -> không trú ở (5,6)
    L = {**HANG6, ô(4, 7): [(0.25, 0.95)]}; n, b, tam, s, sk, t0 = tao(True, lich=L); m = n.ban.minh; kq = n.san.tim2(m.x, m.y)
    xem("(b) hàng dưới cũng sắp có tia (ô chéo (4,7)): không có chỗ trú ở (5,6)", kq.khoa_sach.get(i) != i * 16 + 15 and i not in n._tru_o, kq.khoa_sach.get(i))
    # (c) thân ĐANG ở lệch xuống 12 px, tia hàng 6 đang cháy, phím đang giữ LÊN: còn trôi lên ~9 px -> chồng 448 px² -> không coi là chỗ trú
    L = {ô(c, 6): [(-0.05, 0.65)] for c in range(1, 10)}; n, b, tam, s, sk, t0 = tao(True, lech=(0, 12), lich=L); m = n.ban.minh
    n.cua.giu = 3; k3 = n.san.tim2(m.x, m.y).khoa_sach.get(i); tim = getattr(n, "_tim_tru", None); k2 = tim and [r["o"] for r in tim(n.san, m.x, m.y, n.now, 2)]
    xem("(c) đứng ở lệch xuống 12 px giữa lúc tia hàng mình cháy: đang giữ LÊN (trôi vào tia) thì không chọn chỗ trú; đang giữ XUỐNG thì (5,6) vẫn là chỗ trú hợp lệ", k3 != i * 16 + 15 and k2 and i in k2, k3, k2)
    # (d) cửa thả không đổi: bom (8,6) còn ~0,4 s, thả ở (5,6) sẽ nổ lây cùng lúc; duyet_dat / duyet_don với tru bật phải y hệt tắt
    def cua(tru):
        tsp = doc_tsp(); tsp["nua_o"].setdefault("dno", {})["tru"] = tru
        with im(), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, *_ = ban_tay(ban(5, 6), bong=[(8, 6, 2.6, 4)], suc=8, so_bong=9, toc=10, may=[(14, 12)], xem=False)
        m = n.ban.minh; a = n.cua.duyet_dat(m.x, m.y, None, 2); c = n.cua.duyet_don(m.x, m.y, None, 2)
        return a[:2], (c[0], c[1], round(c[2], 4)), [k for k in n.cua._san(*n.cua._lich([(i, n.now, 8)])).tim2(m.x, m.y).khoa_sach.values() if k % 16 == 15]
    c1, c0 = cua(True), cua(False)
    xem("(d) có quả nối định thả ở ô đang đứng (bom (8,6) còn ~0,4 s): tru bật không đổi duyet_dat / duyet_don (dư) so với tắt, sân thử thả không có nút trú", c1 == c0 and not c1[2], c1, c0)
    # (e) thân đã ở điểm trú (lệch xuống 12 px, đang giữ XUỐNG), tia hàng 6 ĐANG cháy (tới 0,65 s): mọi nhịp thân còn ở (5,6) đều giữ đích chỗ trú (không đổi qua lại, không lắc lên vào tia), không dính
    L = {ô(c, 6): [(-0.05, 0.65)] for c in range(1, 10)}; n, b, tam, s, sk, t0 = tao(True, lech=(0, 12), lich=L); vet = chay(n, b, tam, s, t0, L, 0.8, giu=2)
    o_i = [z for z in vet if z[1] == i]; xau = max(z[7] for z in vet)
    xem("(e) đứng ở điểm trú lúc tia hàng mình đang cháy: mọi nhịp thân còn ở (5,6) đích là chỗ trú (5,6), không dính", o_i and all(z[5] == "cho" and z[6] == i for z in o_i) and xau < 316,
        round(xau, 1), [(z[0], z[3], z[4], z[5], z[6], z[7]) for z in vet[:14]])
    # tắt: y hệt (không đổi lớp sân, không bọc cửa)
    n, *_ = tao(False); xem("tắt (dno.tru = false): sân chính lớp như cũ, cửa duyet_di / moi_nhip không bị bọc", "Tru" not in type(n.san).__name__ and "duyet_di" not in vars(n.cua) and "moi_nhip" not in vars(n.cua), type(n.san).__name__)

    # Ép thân tại P để mọi nhịp đang cháy đều phải duyệt lại nút trú.
    # Đưa máy tới sát P bằng mẫu mới, không sửa danh sách máy của não.
    def mau_may(b, s, r):
        m = dict(x=220 + r, x2=220 + r, y=272, y2=272)
        b.mau = b.mau._replace(nguoi=(b.mau.nguoi[0], b.mau.nguoi[1]._replace(**m)))
        s["nguoi"][1].update(m)

    def ep_tru(bat):
        lich = {j: [(bat, bat + 0.7)] for j in range(91, 100)}
        n, b, tam, s, _, t0 = tao(True, lech=(0, 0 if bat > 0 else 12), lich=lich)
        dem = 0; giu = True; lai = False; khoa = i * 16 + 15
        with im(), patch.object(nao_pro, "time", dong_ho), patch.object(vong_noi, "time", dong_ho):
            while s["t"] - t0 < bat + 0.7 - 0.025:
                mau_may(b, s, 121)
                q, s = buoc(n, b, tam, s, 0.0125, 2, (220, 272))
                if n.now < t0 + bat: continue
                dem += 1
                if dem == 1 and n._tru_chon:
                    bac = (False, "het_duong_lui")
                    lai = (n._duyet_di_tru(220, 272, 3, n.san, bac) == bac
                           and n._duyet_di_tru(220, 272, 2, n.san, bac)[0])
                giu &= (q.dich == n._tru_dang == i and q.huong == 2 and n.kq.khoa_sach.get(i) == khoa
                        and n._la_tru(n.kq.duong(i)) and nua_o.chong(b.minh.x, b.minh.y, lich) < 316)
            # Rút nút trước lúc chọn việc. Đường thường tới cùng ô phải tách được.
            n._cat_tru(n.kq)
            thuong = n.kq.duong(i)
            rut = khoa not in n.kq.nut and n.kq.khoa_sach.get(i) != khoa and (not thuong or not n._la_tru(thuong))
            mau_may(b, s, 116)
            q, s = buoc(n, b, tam, s, 0.0125, 2, (220, 272))
            doi = q.dich != i and n._tru_dang is None and i not in n._tru_o and khoa not in n.kq.nut
        return dem, giu, rut, lai, doi
    for ten, bat in (("a", 0.25), ("e", -0.05)):
        k = ep_tru(bat)
        xem(f"({ten}) ép giữ trú suốt tia, rút đúng khoá, duyệt lại hướng, máy 121 → 116 px đổi đích ngay",
            k[0] >= 48 and all(k[1:]), k)

    # Soi 3 #2. Cùng lịch trên hai sân, kể cả khi phải chuyển sang sân gấp.
    # Đo tới 20 ms sau lúc cháy. Tách thêm máy vừa vào ngưỡng ở đúng nhịp xét trú.
    def gap_tru(tru, ap):
        n, b, tam, s, _, t0 = tao(tru, lech=(7, -8))
        goc = n.cua.moi_nhip
        def moi(ban_, tam_, now):
            san = goc(ban_, tam_, now)
            for u in (san, n.cua.san_gap):
                for j in range(91, 100):
                    u.khoang[j] = [(t0 + 0.085, t0 + 0.785)]; u.sach_tu[j] = t0 + 0.785
            return san
        n.cua.moi_nhip = moi
        x, y = 227, 252; dang = giu = 0; cho = []; t = 0; dinh = 0; vet = []
        with im(), patch.object(nao_pro, "time", dong_ho), patch.object(vong_noi, "time", dong_ho):
            for k in range(10):
                den = min(0.105, 0.0002 + 0.0125 * k)
                while cho and cho[0][0] < den:
                    tt, h = cho.pop(0)
                    x += VEC[dang][0] * 333.8 * (tt - t); y += VEC[dang][1] * 333.8 * (tt - t)
                    t, dang = tt, h
                x += VEC[dang][0] * 333.8 * (den - t); y += VEC[dang][1] * 333.8 * (den - t)
                t = den
                if ap: mau_may(b, s, 121 if k < 2 else 116)
                q, s = buoc(n, b, tam, s, t0 + t - s["t"], giu, (x, y))
                if q.huong != giu:
                    giu = q.huong; cho.append((t + 0.0285, giu))
                vet.append((n._tru_dang, n.san.gap_bien))
                if t >= 0.085: dinh = max(dinh, nua_o.chong(x, y, range(91, 100)))
        return vet, round(dinh, 2)
    vet, bat = gap_tru(True, False); _, tat = gap_tru(False, False); gan, _ = gap_tru(True, True)
    xem("95 (+7, −8), tia 91–99 sau 85 ms: mất trú chuyển sân gấp, không tăng chồng so với tắt, máy vừa áp thì loại 95",
        vet[2][0] == 95 and vet[4] == (None, True) and bat <= tat and gan[2][0] != 95, vet, bat, tat, gan)
    return ok


def kiem_noi_luat_nua_o():
    """NỚI LUẬT NỬA Ô sau lô 21 (người dùng 22/12/2026 ~09:15 + ~10:35 chọn (A) + ~10:45 sửa điều 3, CHOT mục 4; số: duong_nc.DNO ca_duong / vong_mem / mot_cot). Phép kiểm tự viết, CHƯA THẨM ĐỊNH.
    Cùng cách chạy với kiem_diem_nua_o: bàn trống, đường theo ô cho sẵn (có giờ tới theo tốc), thân đi theo hướng não trả 8,3 ms mỗi nhịp, tốc 10, không va chạm, đồng hồ não đứng yên.
    Mỗi điều có ít nhất một ca SAI trên 69a8198 (bản đó không biết công tắc mới)."""
    import contextlib, io
    from unittest.mock import patch
    from duong import tam_px
    import nua_o
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "nới luật nửa ô ·", ten, *(() if dung else ct))
    def ban(mx, my, them=()):
        H = [["."] * COT for _ in range(13)]; H[my][mx] = "M"
        for c, r, k in them: H[r][c] = k
        return ["".join(r) for r in H]
    TAT = {"ca_duong": False, "vong_mem": False, "mot_cot": False}
    def nao(H, bong=(), lech=(0, 0), dno=None):
        tsp = doc_tsp()
        for k, v in (dno or {}).items(): tsp["nua_o"].setdefault("dno", {})[k] = v
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, ban_, tam, q, s, sk = ban_tay(H, bong=bong, suc=8, so_bong=9, toc=10, may=[(14, 12)], lech=lech, xem=False)
        sk.clear(); return n, sk
    def chay(n, o, viec="mua", giu=None, toi_da=400, kh=None, dung=0):
        """đi theo đường o (ô đầu = ô đang đứng); giờ tới ô thứ k = now + k x 40 / v (đồng hồ não không chạy). dung = số nhịp đứng ở đích sau khi tới"""
        m = n.ban.minh; x, y = m.x, m.y; v = n.san.v; vet = []; xong = 0
        for _ in range(toi_da):
            n.dang = (viec, o[-1]); n.kh = kh
            if giu is not None: x += VEC[giu][0] * v * 0.0083; y += VEC[giu][1] * v * 0.0083
            i0 = o_cua(x, y); cx, cy = tam_px(i0)
            if i0 not in o: vet.append((i0, x - cx, y - cy, giu, "LAC", False)); break
            con = o[o.index(i0) + 1:]
            d = [(j, n.now + (k + 1) * 40.0 / v, n.now + (k + 1) * 40.0 / v) for k, j in enumerate(con)] if con else [(i0, n.now, n.now + 9.0)]
            h = n._huong(d, i0, x, y, v, giu)
            vet.append((i0, x - cx, y - cy, giu, h, not con)); giu = h; xong += not con
            if xong > dung: break
        return vet
    def so(vet):
        di = [z for z in vet if not z[5]]; doc = [z for z in di if z[3] in (2, 3)]
        return sum(abs(z[1]) >= 15 for z in doc), len(doc), len(di)
    vi = lambda sk, ly: sum(k == "pro_duong_khong" and z["vi"] == ly for k, z in sk)
    D4 = [ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6)]
    # ---- ĐIỀU 1 (A): chọn làn theo cả đường
    n, sk = nao(ban(5, 2)); a = so(chay(n, D4)); n, _ = nao(ban(5, 2), dno={"ca_duong": False}); b = so(chay(n, D4))
    xem("ĐIỀU 1 · múa, đứng giữa ô rồi chạy dọc 4 ô tới đích (cả đường tốn 17 px): ca_duong bật vẫn vào đường nửa ô (>= 70 % nhịp dọc lệch >= 15 px, ngoài farm còn tốn vẫn đi); tắt: múa đi giữa như cũ",
        a[1] and a[0] >= 0.7 * a[1] and b[0] == 0, "bật", a, "tắt", b)
    R = [ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(6, 5), ô(7, 5)]
    n, sk = nao(ban(5, 2)); vr = chay(n, R); ph = [z[1] for z in vr if z[3] in (2, 3) and abs(z[1]) >= 15 and z[0] in R[:4]]; ar = so(vr); n, _ = nao(ban(5, 2), dno=TAT); br = so(chay(n, R))      # ph: chỉ quãng DỌC (ô 35-80); ở ô 81 nhịp bấm xuống là căn vào đường hàng
    xem("ĐIỀU 1 · múa, dọc 3 ô rồi rẽ PHẢI: chọn làn phải (phía lối ra: phần ngang không tốn thêm; chỉ đường hàng lệch xuống 8,5 khi rẽ từ trên xuống là tốn), chậm hơn đi giữa ô không quá 8 nhịp",
        ph and min(ph) > 0 and ar[0] >= 0.7 * ar[1] and ar[2] <= br[2] + 8, ph[:3], "bật", ar, "tắt", br)
    L = [ô(3, 2), ô(4, 2), ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5)]
    n, sk = nao(ban(3, 2)); vl = chay(n, L, giu=0); pl = [z[1] for z in vl if z[3] in (2, 3) and z[0] in (ô(5, 3), ô(5, 4))]; al = so(vl); n, _ = nao(ban(3, 2), dno=TAT); bl = so(chay(n, L, giu=0))
    xem("ĐIỀU 1 · múa, đi ngang 2 ô rồi rẽ xuống: dừng phần ngang ở làn TRÁI của cột (phía mình tới, không đi tới tâm cột), không chậm hơn đi giữa ô",
        pl and max(pl) <= -15 and al[2] <= bl[2], pl[:3], "bật", al, "tắt", bl)
    n, sk = nao(ban(5, 2), lech=(17, 0)); vd = chay(n, [ô(5, 2)], dung=40); dd = [abs(z[1]) for z in vd]; n, _ = nao(ban(5, 2), lech=(17, 0), dno=TAT); vd0 = chay(n, [ô(5, 2)], dung=40); dd0 = [abs(z[1]) for z in vd0]
    xem("ĐIỀU 1 · đang ở làn +17, đứng ở đích việc múa (không phải chờ) 40 nhịp: ca_duong bật thì đứng yên trên làn (lắc dọc, lệch luôn >= 15 px, không về tâm giữa hai việc); tắt: kéo về gần tâm như cũ",
        dd and min(dd) >= 15 and min(dd0) < 12, [round(z, 1) for z in dd[-5:]], [round(z, 1) for z in dd0[-5:]])
    F = ban(5, 2, [(c, 12, "x") for c in range(15)]); n, _ = nao(F); f = so(chay(n, D4)); n, _ = nao(F); fv = so(chay(n, R))
    xem("ĐIỀU 4 · pha farm (15 thùng): chỉ nửa ô khi cả đường không tốn: dọc 4 ô tới đích (tốn 17) đi giữa; dọc rồi rẽ phải (không tốn) vẫn vào làn", f[0] == 0 and fv[0] > 0, f, fv)
    n, sk = nao(ban(5, 2)); chay(n, R); px = [z for k, z in sk if k == "pro_duong_px"]
    xem("ĐIỀU 1 · đo: mỗi chuyến tới đích ghi pro_duong_px (giua, di, them, ke = px não tính lúc chọn làn; ở đây <= 2)", px and px[0]["viec"] == "mua" and px[0]["ke"] is not None and px[0]["ke"] <= 2.0, px)
    # ---- ĐIỀU 2: vòng nối mềm
    Z = [ô(3, 2), ô(4, 2), ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6), ô(6, 6), ô(7, 6)]
    n, sk = nao(ban(3, 2)); kh = {"tao": 1.0, "o": Z[-1], "tha": n.now + 3.0}; a = so(chay(n, Z, giu=0, kh=kh)); n, _ = nao(ban(3, 2), dno={"vong_mem": False}); kh2 = dict(kh, tha=n.now + 3.0); b = so(chay(n, Z, giu=0, kh=kh2))
    xem("ĐIỀU 2 · có vòng nối, còn 3 s tới giờ bấm (dư nhiều): vong_mem bật thì đi tới ô nối trên đường nửa ô (>= 85 % nhịp dọc); tắt: như cũ (không đổi làn)",
        a[1] and a[0] >= 0.85 * a[1] and b[0] == 0, a, b)
    D8 = [ô(5, 1), ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6), ô(5, 7), ô(5, 8), ô(5, 9)]
    n, sk = nao(ban(5, 1)); kh = {"tao": 1.0, "o": D8[-1], "tha": n.now + 0.9}; vt = chay(n, D8, kh=kh); dau = [abs(z[1]) for z in vt if z[3] in (2, 3)][:20]
    n, sk0 = nao(ban(5, 1)); kh = {"tao": 1.0, "o": D8[-1], "tha": n.now + 3.0}; vt0 = chay(n, D8, kh=kh); dau0 = [abs(z[1]) for z in vt0 if z[3] in (2, 3)]
    xem("ĐIỀU 2 · ô nối cách 8 ô (~1 s), giờ bấm sau 0,9 s (đi lệch 17 px sẽ trễ): đi giữa như cũ, ghi noi_giua; giờ bấm sau 3 s: vào đường",
        dau and max(dau) < 6 and vi(sk, "noi_giua") > 0 and dau0 and max(dau0) >= 15, dau[:5], vi(sk, "noi_giua"), dau0[-3:])
    # ---- ĐIỀU 3 (sửa ~10:45): chỉ cột / hàng mình có tia: thân ở đường phía sạch là an toàn, được đứng / đi dọc tiếp, không về tâm, không dịch về phía tia
    def mot(them_tia, dno=None, bat=0.6, lech=(17, 0), o=D4, giu=2):
        n, sk = nao(ban(5, 2), lech=lech, dno=dno)
        for q in them_tia: n.san.khoang[q] = [(n.now + bat, n.now + bat + 0.6)]; n.san.sach_tu[q] = n.now + bat + 0.6
        vet = chay(n, o, viec="cho", giu=giu); return n, sk, vet
    tia = [ô(5, 4), ô(5, 5)]
    n, sk, vet = mot(tia); ex = [z[1] for z in vet if z[3] in (2, 3) and not z[5]]; chong = max(nua_o.chong(tam_px(z[0])[0] + z[1], tam_px(z[0])[1] + z[2], tia) for z in vet)
    n0, sk0, vet0 = mot(tia, {"mot_cot": False}); ex0 = [z[1] for z in vet0 if z[3] in (2, 3) and not z[5]]
    xem("ĐIỀU 3 · đang trên đường cột (+17), chỉ cột mình (ô 64, 79) sắp có tia: mot_cot bật thì giữ đường, nhích ra 19-20 px (có biên; không về giữa), thân chồng tia < 316 mọi nhịp, ghi pro_duong_mot_cot; tắt: không có biên 19-20",
        ex and min(ex) >= 15 and max(ex) < 20 and sum(z >= 18.9 for z in ex) >= 0.7 * len(ex) and chong < 316 and any(k == "pro_duong_mot_cot" for k, _ in sk) and ex0 and max(abs(z) for z in ex0) < 18.9,
        [round(z, 1) for z in ex[:6]], round(chong, 1), [round(z, 1) for z in ex0[:6]])
    n, sk, vet = mot([ô(5, 2), ô(5, 3), ô(5, 4)], bat=-0.01); ex = [z[1] for z in vet if z[3] in (2, 3) and not z[5]]
    xem("ĐIỀU 3 · tia cột mình ĐANG cháy ở ô đang đứng, thân ở +17 (285 px² < 316): vẫn đi dọc tiếp trên đường, không dịch về phía tia (lệch không bao giờ < 17)",
        ex and min(ex) >= 16.9 and any(k == "pro_duong_mot_cot" for k, _ in sk), [round(z, 1) for z in ex[:6]])
    n, sk, vet = mot(tia + [ô(6, 4), ô(6, 5)])
    xem("ĐIỀU 3 · cột bên (ô 65, 80) cũng có tia (hai cột): lúc còn ở hàng 2-3 không giữ đường kiểu một cột (không ghi pro_duong_mot_cot ở ô 35, 50)",
        not any(k == "pro_duong_mot_cot" and z["o"] in (ô(5, 2), ô(5, 3)) for k, z in sk), [z for k, z in sk if k == "pro_duong_mot_cot"][:3])
    H5 = [ô(5, 2), ô(6, 2), ô(7, 2), ô(8, 2), ô(9, 2)]
    n, sk, vet = mot([ô(6, 2), ô(7, 2), ô(8, 2)], bat=-0.01, lech=(0, 8.5), o=H5, giu=0); ey = [z[2] for z in vet if z[3] in (0, 1) and not z[5]]
    n0, sk0, vet0 = mot([ô(6, 2), ô(7, 2), ô(8, 2)], bat=-0.01, lech=(0, 8.5), o=H5, giu=0, dno={"mot_cot": False}); ey0 = [z[2] for z in vet0 if z[3] in (0, 1) and not z[5]]
    xem("ĐIỀU 3 · đường HÀNG (+8,5), chỉ hàng mình đang có tia: đi ngang tiếp trên đường, không lên phía tia (lệch xuống >= 8,4, nhích về 11,5), ghi pro_duong_mot_cot; tắt: không nhích xuống",
        ey and min(ey) >= 8.4 and max(ey) >= 11 and any(k == "pro_duong_mot_cot" for k, _ in sk) and ey0 and max(ey0) < 11, [round(z, 1) for z in ey[:6]], [round(z, 1) for z in ey0[:6]])
    # ---- SỬA SAU SOI 1 #1 (tai_lieu/phan_tich/20261222_noi_luat_nua_o_soi1.md): chờ ở 97 nhận dải lắc cũ, phanh cắt căn ngang rồi giữ XUỐNG hết nhịp + trôi vào tia ô 112
    import nao_pro as _np, vong_noi as _vn
    from types import SimpleNamespace
    from duong import MAI
    dh = SimpleNamespace(perf_counter=lambda: 100.0)
    LICH = {ô(7, 7): [(-0.1, 0.4)], ô(7, 5): [(0.02, 0.52)], ô(6, 6): [(0.02, 0.52)], ô(8, 6): [(1.09, 1.59)]}
    def sau_phanh(nhip, dno=None):
        """dựng qua quyet như kiem_tru_nua_o (không ép đích): sân trống, máy (14, 12), hết bom, tốc 10; nhịp +nhip tại (307, 255) đang XUỐNG -> (hướng, px² lớn nhất khi
        phím đó giữ hết nhịp + trôi 28,5 ms ở tốc thật 333,8; đổi phím thì phím cũ trôi 28,5 ms trước)"""
        tsp = doc_tsp()
        for k, v in (dno or {}).items(): tsp["nua_o"].setdefault("dno", {})[k] = v
        with im(), patch(__name__ + ".doc_tsp", lambda: tsp), patch.object(_np, "time", dh), patch.object(_vn, "time", dh):
            n, ban_, tam, q, s, sk = ban_tay(ban(7, 6), suc=8, so_bong=0, toc=10, may=[(14, 12)], lech=(7, -5), xem=False)
        t0 = n.now; goc_moi = n.cua.moi_nhip
        def moi(b, t, now):
            san = goc_moi(b, t, now)
            for i, ks in LICH.items():
                kk = [[t0 + a, t0 + c] for a, c in ks if t0 + c > now]; san.khoang[i] = kk; san.sach_tu[i] = kk[-1][1] if kk else -MAI
            return san
        n.cua.moi_nhip = moi; s = dict(s)
        def buoc(dt, giu, xy=None):
            nonlocal s
            t = s["t"] + dt; ng = [dict(z) for z in s["nguoi"]]; minh = {} if xy is None else {"x": xy[0], "y": xy[1], "x2": xy[0], "y2": xy[1]}; ng[0].update(minh); s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng}; cu = ban_.mau
            m = cu._replace(t=t, gio=s["gio"], nguoi=tuple(z._replace(**{k: v for k, v in minh.items() if k in z._fields}) if z.minh else z for z in cu.nguoi))
            sks = ban_.cap_nhat(m); tam.cap_nhat(ban_, sks); return n.quyet(ban_, tam, s, sks, giu)
        with im(), patch.object(_np, "time", dh), patch.object(_vn, "time", dh):
            buoc(0.0001, None); h = buoc(nhip, 2, (307.0, 255.0)).huong
        x, y, v = 307.0, 255.0, 333.8; vet = [(x, y)]
        if h != 2: vet += [(x, y + v * 0.0285 * k / 20) for k in range(1, 21)]; x, y = vet[-1]
        if h is not None: vet += [(x + VEC[h][0] * v * (nhip + 0.0285) * k / 40, y + VEC[h][1] * v * (nhip + 0.0285) * k / 40) for k in range(1, 41)]
        return h, round(max(nua_o.chong(a, b, [ô(7, 7)]) for a, b in vet), 2)
    kq = {ms: sau_phanh(ms / 1000) for ms in (12.5, 20, 22, 25.1)}; kq0 = sau_phanh(0.0251, {"mot_cot": False})
    xem("ĐIỀU 3 · sửa sau soi 1 #1: chờ ở 97, tia ô 112 đang cháy, nhịp 12,5 / 20 / 22 / 25,1 ms tại (307, 255) đang xuống: phím cuối giữ hết nhịp + trôi không vào tia (chồng < 316 mọi nhịp; 7b79daa: 25,1 ms ra 345)",
        all(z[1] < 316 for z in kq.values()) and kq0[1] < 316, kq, "tắt mot_cot", kq0)
    return ok


def kiem_sua_soi2():
    """SỬA SAU SOI 2 gói nới luật (tai_lieu/phan_tich/20261222_noi_luat_nua_o_soi2.md, 22/12/2026, agent Opus nối việc Codex). Chỉ THÊM ca, không sửa ca cũ.
    Chấm bằng CHỒNG TIA THẬT của cả họ vết: phím cũ nhả ở mọi mốc 0 -> 28,5 ms (trôi 0 -> 9,5 px), phím mới giữ hết nhịp + trôi 28,5 ms, tốc 333,8 px/s (tốc cao nhất, soi 2),
    với MỌI ô có tia trong cửa sổ (không chỉ ô 112). Ca #1 SAI trên 6e999b3 (HEAD trước sửa)."""
    import contextlib, io
    from unittest.mock import patch
    from types import SimpleNamespace
    from duong import tam_px, MAI
    from kieu import Khoang, O_PX
    import nua_o, nao_pro as _np, vong_noi as _vn
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "sửa soi 2 ·", ten, *(() if dung else ct))
    V, TRE = 333.8, 0.0285
    def ho_vet(x, y, giu, h, nhip, tia):
        """px² lớn nhất trên cả họ vết (bàn trống, không trượt)"""
        lon = 0.0
        for k in range(21):
            d = V * TRE * k / 20 if giu is not None and h != giu else 0.0
            a, b = x + VEC[giu][0] * d if giu is not None else x, y + VEC[giu][1] * d if giu is not None else y
            if h is None: lon = max(lon, nua_o.chong(a, b, tia)); continue
            L = V * (max(nhip, 0.03) + TRE)
            lon = max(lon, max(nua_o.chong(a + VEC[h][0] * L * j / 40, b + VEC[h][1] * L * j / 40, tia) for j in range(41)))
        return round(lon, 2)
    def ban(mx, my, them=()):
        H = [["."] * COT for _ in range(13)]; H[my][mx] = "M"
        for c, r, k in them: H[r][c] = k
        return ["".join(r) for r in H]
    dh = SimpleNamespace(perf_counter=lambda: 100.0)
    LICH = {ô(7, 7): [(-0.1, 0.4)], ô(7, 5): [(0.02, 0.52)], ô(6, 6): [(0.02, 0.52)], ô(8, 6): [(1.09, 1.59)]}
    def mot_nhip(giu_cu, xy, nhip, dno=None):
        """cảnh soi 2 #1 (như kiem_noi_luat_nua_o.sau_phanh): chờ ở ô 97, tia ô 112 đang cháy, ô 82 / 96 cháy sau 20 ms; nhịp +nhip tại xy, phím đang giữ giu_cu -> (hướng, px² họ vết)"""
        tsp = doc_tsp()
        for k, v in (dno or {}).items(): tsp["nua_o"].setdefault("dno", {})[k] = v
        with im(), patch(__name__ + ".doc_tsp", lambda: tsp), patch.object(_np, "time", dh), patch.object(_vn, "time", dh):
            n, ban_, tam, q, s, sk = ban_tay(ban(7, 6), suc=8, so_bong=0, toc=10, may=[(14, 12)], lech=(7, -5), xem=False)
        t0 = n.now; goc_moi = n.cua.moi_nhip
        def moi(b, t, now):
            san = goc_moi(b, t, now)
            for i, ks in LICH.items():
                kk = [[t0 + a, t0 + c] for a, c in ks if t0 + c > now]; san.khoang[i] = kk; san.sach_tu[i] = kk[-1][1] if kk else -MAI
            return san
        n.cua.moi_nhip = moi; s = dict(s)
        def buoc(dt, giu, xy=None):
            nonlocal s
            t = s["t"] + dt; ng = [dict(z) for z in s["nguoi"]]; minh = {} if xy is None else {"x": xy[0], "y": xy[1], "x2": xy[0], "y2": xy[1]}; ng[0].update(minh); s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng}; cu = ban_.mau
            m = cu._replace(t=t, gio=s["gio"], nguoi=tuple(z._replace(**{k: v for k, v in minh.items() if k in z._fields}) if z.minh else z for z in cu.nguoi))
            sks = ban_.cap_nhat(m); tam.cap_nhat(ban_, sks); return n.quyet(ban_, tam, s, sks, giu)
        with im(), patch.object(_np, "time", dh), patch.object(_vn, "time", dh):
            buoc(0.0001, None); h = buoc(nhip, giu_cu, xy).huong
        song = [i for i, ks in LICH.items() if any(a < 0.0001 + nhip + 0.03 + 2 * TRE and c > 0.0001 for a, c in ks)]      # ô có tia trong cửa sổ quét (giờ tính từ t0)
        return h, ho_vet(xy[0], xy[1], giu_cu, h, nhip, song)
    # ---- #1 NẶNG: phím cũ PHẢI, nhả ngay rồi xuống 25 ms + trôi 28,5 ms -> 343,89 px² trên 6e999b3 (soi 2 dựng); kiểm cả các nhịp khác
    kq = {ms: mot_nhip(0, (307.0, 255.0), ms / 1000) for ms in (12.5, 20, 25, 29, 31)}
    xem("#1 · chờ ở 97 (307, 255), phím cũ PHẢI, tia ô 112 đang cháy, 82 / 96 cháy sau 20 ms: phím cuối mọi nhịp 12,5-31 ms, nhả phím phải ở mọi mốc, tốc 333,8: chồng tia thật < 316 (6e999b3: 25 ms đi xuống ra 343,89)",
        all(z[1] < 316 for z in kq.values()), kq)
    kq = {ms: mot_nhip(2, (308.5, 255.0), ms / 1000, {"mot_cot": False}) for ms in (12.5, 25, 31)}
    kq.update({("bat", ms): mot_nhip(2, (308.5, 255.0), ms / 1000) for ms in (25, 31)})
    xem("#1 · làn thường (tắt mot_cot) ở (308,5, 255) đang XUỐNG, cùng lịch tia: phím cuối nhịp 12,5 / 25 / 31 ms (và khi bật mot_cot) chồng tia thật < 316 (soi 2: 25 / 31 ms ra 326 / 381)",
        all(z[1] < 316 for z in kq.values()), kq)
    # ---- #7 NẶNG: cứu nguy, đã tới điểm kẽ dưới ô (cy + 8,5), đang đi LÊN, tia ô dưới (190) đang cháy: không đảo xuống vào tia (125856 giây 146,25: dự phóng 12 ms lên rồi trả xuống, chồng 320)
    def cuu(xy, giu, dt_mau=0.0125):
        H = ban(10, 11, [(9, 11, "#"), (11, 11, "#"), (10, 10, "#")])
        with im(), patch.object(_np, "time", dh), patch.object(_vn, "time", dh):
            n, ban_, tam, q, s, sk = ban_tay(H, suc=8, so_bong=0, toc=10, may=[(1, 1)], xem=False)
        now = n.now; L = n.cua.lich
        L.o[(10, 12)] = [Khoang(now - 0.1, now + 0.4, -1, "tia_that", True)]; L.o[(10, 11)] = [Khoang(now + 0.45, now + 1.2, -1, "tia_that", True)]
        n.cua._gap = None; n.dt_mau = dt_mau
        with im(), patch.object(_np, "time", dh): z = n._cuu_nguy(xy[0], xy[1], giu, 1, n.san.v)
        return z.huong, ho_vet(xy[0], xy[1], giu, z.huong, dt_mau, [ô(10, 12)]), z.viec
    kq = {(y, g): cuu((420.0, y), g) for y, g in ((468.3, 3), (466.0, 3), (468.5, None))}      # đang đi XUỐNG ở 468,6 thì trôi phím cũ đã vào tia ở mọi lựa chọn: không đưa vào ca
    xem("#7 · hết đường ở ô 175 (trái / phải / trên là tường), điểm cứu kẽ dưới (420, 468,5), tia ô 190 đang cháy: đã tới điểm thì không đảo vào tia (chồng họ vết < 316)",
        all(z[1] < 316 and z[2] == "cuu_nguy" for z in kq.values()), kq)
    # ---- #3 VỪA: vong_mem + ca_duong, HẠN BẤM THẬT: thân đi theo hướng não, nhịp 12,5 ms, MỌI lần đổi phím phím cũ còn đi thêm 28,5 ms (như soi 2 dựng), đồng hồ chạy
    def toi_hop(o, hen, dno=None, nhip=0.0125, toi_da=240):
        """-> giây tới khi thân vào hộp bấm (cách tâm ô nối <= 20 - bien_space mỗi trục) | None, số lần đổi phím"""
        tsp = doc_tsp()
        for k, v in (dno or {}).items(): tsp["nua_o"].setdefault("dno", {})[k] = v
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, ban_, tam, q, s, sk = ban_tay(ban(o[0] % COT, o[0] // COT), bong=(), suc=8, so_bong=9, toc=10, may=[(14, 12)], xem=False)
        m = n.ban.minh; x, y = m.x, m.y; v = n.san.v; t = 0.0; phim = None; cu = None; t_doi = -9.0; doi = 0; bk = O_PX / 2 - n.tsp["bien_space"]; ox, oy = tam_px(o[-1])
        for _ in range(toi_da):
            i0 = o_cua(x, y); cx, cy = tam_px(i0)
            if abs(x - ox) <= bk and abs(y - oy) <= bk: return round(t, 4), doi
            if i0 in o: con = o[o.index(i0) + 1:]
            else:                                                            # trôi lọt sang ô kề đường (bàn trống): đi lại về ô kề trên đường, như não tìm lại đường
                ke = [k for k, j in enumerate(o) if abs(j % COT - i0 % COT) + abs(j // COT - i0 // COT) == 1]
                if not ke: return None, doi
                con = o[max(ke):]
            d = [(j, n.now + (k + 1) * 40.0 / v, n.now + (k + 1) * 40.0 / v) for k, j in enumerate(con)] if con else [(i0, n.now, n.now + 9.0)]
            n.dang = ("mua", o[-1]); n.kh = {"tao": 1.0, "o": o[-1], "tha": n.now + hen - t}; n.dt_mau = nhip
            h = n._huong(d, i0, x, y, v, phim)
            if h != phim: cu, t_doi, doi = phim, t, doi + 1; phim = h
            for j in range(25):                                              # 0,5 ms một bước
                tj = t + j * nhip / 25; k = cu if tj < t_doi + TRE and cu is not None else phim
                if k is not None: x += VEC[k][0] * v * nhip / 25; y += VEC[k][1] * v * nhip / 25
            t += nhip
        return None, doi
    O67 = [ô(7, 4), ô(7, 5), ô(7, 6), ô(7, 7), ô(7, 8), ô(7, 9), ô(7, 10), ô(8, 10)]
    Z = [ô(3, 2), ô(4, 2), ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6), ô(6, 6), ô(7, 6)]
    TAT = {"ca_duong": False, "vong_mem": False, "mot_cot": False}
    kq = {(ten, hen): (toi_hop(o, hen), toi_hop(o, hen, TAT)) for ten, o in (("67-158", O67), ("chu_Z", Z)) for hen in (0.9, 1.036, 1.2, 1.5, 3.0)}
    xem("#3 · vòng nối ô 67 -> 158 (soi 2) và đường chữ Z, mọi lần đổi phím trôi 28,5 ms: mỗi khi tắt nới luật vào hộp bấm trước hẹn - noi_du (0,1 s) thì bật cũng vào hộp trước HẸN (6e999b3: 67-158 hẹn 1,036 tới 1,05; chữ Z hẹn 0,9 tới 1,2)",
        all(b[0] is None or b[0] > hen - 0.1 or a[0] is not None and a[0] <= hen for (_, hen), (a, b) in kq.items()), kq)
    # ---- #4: ca Làn 98 / 127 của kiem_duong_nc (chỉ chấm phím + cờ) chạy NHIỀU NHỊP, đồng hồ chạy, trôi phím cũ 0 / 8,5 / 28,5 ms mỗi lần đổi phím: chấm CHỒNG TIA THẬT < 316 mọi lúc
    def lan_tia(dx, dy, tia, giu, tre, T=1.1, nhip=0.0083, ds=(112, 127, 142, 143)):
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")):
            n, ban_, tam, q, s, sk = ban_tay(ban(7, 6), suc=8, so_bong=9, toc=10, may=[(14, 12)], lech=(dx, dy), xem=False)
        n.kh = None; n._dnc_tt = None; n.dt_mau = nhip; n._toc_cu = (n.san.v, n.now - 1); t0 = n.now
        for j, bat in tia: n.san.khoang[j] = [(t0 + bat, t0 + bat + 0.45)]; n.san.sach_tu[j] = t0 + bat + 0.45
        m = n.ban.minh; x, y = m.x, m.y; v = n.san.v; phim = giu; cu = None; t_doi = -9.0; lon = 0.0; o = (97,) + tuple(ds); t = 0.0
        while t < T:
            i0 = o_cua(x, y)
            con = list(o[o.index(i0) + 1:]) if i0 in o else list(o[max(k for k, j in enumerate(o) if abs(j % COT - i0 % COT) + abs(j // COT - i0 // COT) <= 1):]) if any(abs(j % COT - i0 % COT) + abs(j // COT - i0 // COT) <= 1 for j in o) else None
            if con is None: return "LAC", round(lon, 1)
            n.now = n.cua.now = n.san.now = t0 + t; n.dang = ("cho", o[-1])
            d = [(j, n.now + (k + 1) * 40.0 / v, n.now + (k + 1) * 40.0 / v) for k, j in enumerate(con)] if con else [(i0, n.now, n.now + 9.0)]
            with im(): h = n._huong(d, i0, x, y, v, phim)
            if h != phim: cu, t_doi = phim, t; phim = h
            for j in range(10):
                tj = t + j * nhip / 10; k = cu if tj < t_doi + tre and cu is not None else phim
                if k is not None: x += VEC[k][0] * v * nhip / 10; y += VEC[k][1] * v * nhip / 10
                cay = [q for q, ks in enumerate(n.san.khoang) if any(a <= t0 + tj <= b for a, b in ks)]
                if cay: lon = max(lon, nua_o.chong(x, y, cay))
            t += nhip
        return o_cua(x, y), round(lon, 1)
    kq = {(ten, tre): lan_tia(*a, tre=tre) for ten, a in (("98", (10.8, 0, [(98, 0.53)], 0)), ("98_tren", (17, 0, [(98, 0.53)], 2)), ("127", (17, 0, [(97, 0.72), (127, 0.21)], 2)))
          for tre in (0.0, 0.0085, 0.0285)}
    xem("#4 · ca Làn 98 (chạy phải về phía 98 sắp nổ; đã trên đường +17) và 127 (thoát dọc gặp tia 127), chạy 1,1 s nhiều nhịp, trôi phím cũ 0 / 8,5 / 28,5 ms: chồng tia thật < 316 mọi lúc",
        all(z[0] != "LAC" and z[1] < 316 for z in kq.values()), kq)
    return ok


def kiem_sua_loc1430():
    """SỬA HẾT ĐƯỜNG BỘ LỌC 1430 (22/12/2026, tai_lieu/phan_tich/20261222_noi_luat_nua_o_sua1.md). Chỉ THÊM ca. Hai ca SAI trên 2e1dd45.
    1. _diem_chot_huong: quét phím cuối chạm tia thì ĐỨNG trước, không đảo (060434 giây 23,9-25,1 đảo trái / phải mỗi 70 ms suốt 1,1 s; giây 150,99 đảo lên).
    2. _tra_vong: thân ĐÃ ở trên làn của quãng đầu thì không tính lần vào làn (232433 giây 92,69: ở +19 vẫn bị tính -> noi_giua)."""
    import contextlib, io
    from unittest.mock import patch
    from types import SimpleNamespace
    from duong import tam_px, MAI
    from kieu import O_PX
    import nua_o, nao_pro as _np, vong_noi as _vn
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO())
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "sửa lọc 1430 ·", ten, *(() if dung else ct))
    dh = SimpleNamespace(perf_counter=lambda: 100.0)
    def ban(mx, my):
        H = [["."] * COT for _ in range(13)]; H[my][mx] = "M"; return ["".join(r) for r in H]
    def nao(lech):
        with im(), patch.object(_np, "time", dh), patch.object(_vn, "time", dh):
            n, ban_, tam, q, s, sk = ban_tay(ban(7, 6), suc=8, so_bong=0, toc=10, may=[(14, 12)], lech=lech, xem=False)
        return n
    # ---- 1: chạy PHẢI ở +6 / +8 trong ô 97, ô 98 đang cháy 0,4 s, đường đi tiếp sang 98 -> 99: phím phải chạm tia (quét) -> đứng (None), không đảo trái
    kq = {}
    for dx, giu in ((6, 0), (8, 0), (6, None)):
        n = nao((dx, 0)); now = n.now; v = n.san.v; m = n.ban.minh
        n.san.khoang[98] = [(now - 0.1, now + 0.4)]; n.san.sach_tu[98] = now + 0.4; n.dang = ("nhat", 99); n.kh = None; n.dt_mau = 0.0083
        d = [(98, now + 0.45, now + 0.45), (99, now + 0.6, now + 0.6)]
        with im(): h = n._diem_chot_huong(d, 97, m.x, m.y, v, giu, 0)
        L = v * (max(n.dt_mau, n.dnc["nhip_dai"]) + n.dnc["tre_p95"]); tr = v * n.dnc["tre_p95"] if giu is not None else 0.0
        kq[(dx, giu)] = (h, round(nua_o.chong(m.x + tr, m.y, [98]), 1), round(nua_o.chong(m.x + tr + L, m.y, [98]), 1))
    xem("#1 · chạy phải ở +6 / +8 (và đứng ở +6), ô bên phải đang cháy, đường sang phải: quét chạm thì ĐỨNG (None), không đảo trái (2e1dd45: đảo trái -> đẩy qua lại)",
        all(z[0] is None and z[1] < 316 for z in kq.values()), kq)
    # ---- 2: _tra_vong, vòng nối ô 127 (dọc) / 99 (ngang), hẹn sát: đã trên làn -> được px; chưa trên làn (giữa ô) -> None như cũ
    kq = {}
    for ten, lech, d_o, o_noi in (("doc_tren", (19, 0), (112, 127), 127), ("doc_giua", (0, 0), (112, 127), 127), ("ngang_tren", (0, 8.5), (98, 99), 99), ("ngang_giua", (0, 0), (98, 99), 99)):
        n = nao(lech); now = n.now; v = max(n.san.v, 60.0); m = n.ban.minh; c = n.dnc
        d = [(j, now + (k + 1) * O_PX / v, now + (k + 1) * O_PX / v) for k, j in enumerate(d_o)]
        toi1 = max(now, d[-1][1] - (O_PX / 2 - n.tsp["bien_space"]) / v) + 1 * 2 * c["tre_p95"]      # 1 lần đổi trục (ra làn)
        n.kh = {"tao": 1.0, "o": o_noi, "tha": toi1 + n.dno["noi_du"] + 0.03}; n.dang = ("mua", o_noi)
        kq[ten] = n._tra_vong(d, 97, m.x, m.y, n.san.v, 40.0, None)
    xem("#3 · _tra_vong hẹn sát (dư 30 ms sau 1 lần đổi trục): thân đã trên làn (dọc +19 / ngang +8,5) -> được px; giữa ô -> None (2e1dd45: trên làn cũng None)",
        kq["doc_tren"] is not None and kq["ngang_tren"] is not None and kq["doc_giua"] is None and kq["ngang_giua"] is None, kq)
    return ok


def kiem_vong3():
    """VÒNG 3 nới luật nửa ô (22/12/2026, đề tai_lieu/de_bai/agent_noi_luat_vong3.md). Chỉ THÊM ca. Phép kiểm tự viết, CHƯA THẨM ĐỊNH.
    Ô (5, 2), việc múa, đường dọc cột 5 xuống (5, 6); hỏi _huong_diem một nhịp (đồng hồ não đứng yên).
    1. tia_that: thân đang trên làn trái (-17); cột mình (5, 5) cháy NGAY 0-0,15 s (thân chưa tới được hàng 5), cột bên (4, 3) cháy 0,9-1,2 s (một cột bên riêng: 195 px²):
       không có lúc nào hai cột cùng cháy ở chỗ thân có thể ở -> vào làn (trả hướng). Tắt tia_that (= 3e840e1): luật cửa sổ bác hai_tia -> None.
    2. an toàn: hàng 4 cháy ngang cột 4-6 lúc 0,2-0,6 s (thân tới hàng 4 trong lúc đó): bật hay tắt đều KHÔNG vào làn.
    3. het_gan (mặc định TẮT, ca bật trong ca): thùng ở (4, 4) và (6, 4) (làn bên bị chặn ở ô thứ 3 của quãng): bật -> vào làn (đi nửa ô tới ô trước chỗ hẹp); tắt (nhìn 3) -> het_lan, None.
       Chạy hết quãng (thân theo hướng não, không va chạm): ở ô (5, 4) thân lệch <= 8,5 px (về giữa như cách cũ chon_huong trước chỗ hẹp; phần còn lại game trượt)."""
    import contextlib, io
    from unittest.mock import patch
    from duong import tam_px
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "vòng 3 ·", ten, *(() if dung else ct))
    def ban(mx, my, them=()):
        H = [["."] * COT for _ in range(13)]; H[my][mx] = "M"
        for c, r, k in them: H[r][c] = k
        return ["".join(r) for r in H]
    def nao(H, dno=None, lech=(0, 0)):
        tsp = doc_tsp()
        for k, v in (dno or {}).items(): tsp["nua_o"].setdefault("dno", {})[k] = v
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, ban_, tam, q, s, sk = ban_tay(H, suc=8, so_bong=9, toc=10, may=[(14, 12)], lech=lech, xem=False)
        return n
    O = [ô(5, 2), ô(5, 3), ô(5, 4), ô(5, 5), ô(5, 6)]
    def mot(n, tia):
        now = n.now; v = n.san.v; m = n.ban.minh
        for j, a, b in tia: n.san.khoang[j] = [(now + a, now + b)]; n.san.sach_tu[j] = now + b
        n.dang = ("mua", O[-1]); n.kh = None; n.dt_mau = 0.0083
        d = [(j, now + (k + 1) * 40.0 / v, now + (k + 1) * 40.0 / v) for k, j in enumerate(O[1:])]
        with im(): return n._huong_diem(d, O[0], m.x, m.y, v, None)
    T1 = [(ô(5, 5), -0.05, 0.15), (ô(4, 3), 0.9, 1.2)]
    a = mot(nao(ban(5, 2), lech=(-17, 0)), T1); b = mot(nao(ban(5, 2), {"tia_that": False}, lech=(-17, 0)), T1)
    xem("#3 tia_that · cột mình cháy ngay ở chỗ thân chưa tới, cột bên cháy sau (không cùng lúc): bật vào làn, tắt (3e840e1) đi giữa", a is not None and b is None, a, b)
    T2 = [(ô(4, 4), 0.2, 0.6), (ô(5, 4), 0.2, 0.6), (ô(6, 4), 0.2, 0.6)]
    a = mot(nao(ban(5, 2)), T2); b = mot(nao(ban(5, 2), {"tia_that": False}), T2)
    xem("#3 tia_that · an toàn: hàng 4 cháy ngang 3 cột đúng lúc thân tới: bật hay tắt đều không vào làn", a is None and b is None, a, b)
    TH = [(4, 4, "x"), (6, 4, "x")]
    n = nao(ban(5, 2, TH), {"het_gan": True}); a = mot(n, []); b = mot(nao(ban(5, 2, TH), {"het_gan": False}), [])
    vet = []; m = n.ban.minh; x, y = m.x, m.y; v = n.san.v; giu = None
    for _ in range(200):
        if giu is not None: x += VEC[giu][0] * v * 0.0083; y += VEC[giu][1] * v * 0.0083
        i0 = o_cua(x, y)
        if i0 not in O: break
        con = O[O.index(i0) + 1:]
        if not con: break
        d = [(j, n.now + (k + 1) * 40.0 / v, n.now + (k + 1) * 40.0 / v) for k, j in enumerate(con)]
        n.dang = ("mua", O[-1]); n.kh = None
        with im(): h = n._huong(d, i0, x, y, v, giu)
        vet.append((i0, round(x - tam_px(i0)[0], 1), round(y - tam_px(i0)[1], 1), h)); giu = h
    o4 = [z for z in vet if z[0] == ô(5, 4)]; tren = [z for z in vet if z[0] in (ô(5, 2), ô(5, 3)) and abs(z[1]) >= 15]
    xem("#4 het_gan · làn bên bị thùng chặn ở ô thứ 3: bật vào làn, có nhịp trên đường ở ô 2-3, về giữa trước ô chặn (ô (5, 4): |lệch| <= 8,5 như cách cũ); tắt (nhìn 3) đi giữa",
        a is not None and b is None and tren and o4 and all(abs(z[1]) <= 8.5 for z in o4), a, b, tren[:2], o4[:3])
    return ok


def kiem_goi1_nua_o():
    """GÓI 1 TƯ DUY NỬA Ô (22/12/2026 tối, đề tai_lieu/de_bai/agent_nua_o_goi1.md + soi 20261222_tu_duy_nua_o_soi1.md). Chỉ THÊM ca; ca nào cũng tự đặt bốn công tắc nên không phụ thuộc mặc định. CHƯA THẨM ĐỊNH.
    An toàn chấm bằng CHỒNG TIA THẬT < 316 ở mọi 0,83 ms, đồng hồ chạy, mỗi lần đổi phím phím cũ còn đi 0 / 8,5 / 28,5 ms; sáu ca bàn tay cũ kiểu cửa sổ giây được dựng lại kiểu này (ca cũ giữ nguyên cho lúc tắt)."""
    import contextlib, io
    from unittest.mock import patch
    from duong import tam_px
    import nua_o, duong_nc
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "gói 1 nửa ô ·", ten, *(() if dung else ct))
    BON = ("gio_than", "hen_khi_noi", "khe_hang_11", "duong_co_khe")
    def nao(o, bat=(), lech=(0, 0), them=(), dno=None):
        H = [["."] * COT for _ in range(13)]; H[o // COT][o % COT] = "M"
        for q in them: H[q // COT][q % COT] = "x"
        tsp = doc_tsp(); tsp["nua_o"]["dno"].update({k: k in bat for k in BON}, **(dno or {}))
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, *_, sk = ban_tay(["".join(r) for r in H], suc=8, so_bong=9, toc=10, may=[(14, 12)], lech=lech, xem=False)
        sk.clear(); n.kh = None; n._dnc_tt = None; n.dt_mau = 0.0083; n._toc_cu = (n.san.v, n.now - 1); return n, sk
    def tia_(n, ds):
        for q, a, b in ds: n.san.khoang[q] = [(n.now + a, n.now + b)]; n.san.sach_tu[q] = n.now + b
    def duong_(n, o, t=None): v = n.san.v; t = n.now if t is None else t; return [(j, t + (k + 1) * 40.0 / v, t + (k + 1) * 40.0 / v) for k, j in enumerate(o)]
    def chay(o, tia, bat, lech=(0, 0), giu=None, tre=0.0285, T=1.1, viec="cho", them=(), kh=None):
        """-> (px² lớn nhất, tới đích, tỉ lệ nhịp ở khe đúng trục, lý do bỏ)"""
        n, sk = nao(o[0], bat, lech, them); tia_(n, tia); t0 = n.now; m = n.ban.minh; x, y = m.x, m.y; v = n.san.v; phim = giu; cu = None; td = -9.0; lon = 0.0; t = 0.0; khe = tong = 0
        while t < T:
            i0 = o_cua(x, y); ke = [k for k, j in enumerate(o) if abs(j % COT - i0 % COT) + abs(j // COT - i0 // COT) <= 1]
            if not ke: return "LAC", False, 0.0, []
            con = o[o.index(i0) + 1:] if i0 in o else o[max(ke):]
            n.now = n.cua.now = n.san.now = t0 + t; n.dang = (viec, o[-1]); n.kh = kh(n, t0) if kh else None
            with im(): h = n._huong(duong_(n, con) if con else [(i0, n.now, n.now + 9.0)], i0, x, y, v, phim)
            if con: tong += 1; khe += abs(x - tam_px(i0)[0]) >= 15 and h in (2, 3) or 6.2 <= y - tam_px(i0)[1] < 16 and h in (0, 1)
            if h != phim: cu, td = phim, t; phim = h
            for j in range(10):
                tj = t + j * 0.00083; k = cu if tj < td + tre and cu is not None else phim
                if k is not None: x += VEC[k][0] * v * 0.00083; y += VEC[k][1] * v * 0.00083
                cay = [q for q, ks in enumerate(n.san.khoang) if any(a <= t0 + tj <= b for a, b in ks)]
                if cay: lon = max(lon, nua_o.chong(x, y, cay))
            t += 0.0083
        return round(lon, 1), o_cua(x, y) == o[-1], khe / max(tong, 1), sorted({z["vi"] for k, z in sk if k == "pro_duong_khong"})
    GH = ("gio_than", "hen_khi_noi"); CA = GH + ("khe_hang_11", "duong_co_khe"); D = [97, 112, 127, 142]; TRE = (0.0, 0.0085, 0.0285)
    # ---- 1. sáu ca cũ kiểu cửa sổ + hai cột cùng sắp nổ, chạy nhiều nhịp, đồng hồ thật
    CANH = {"98 / 113 lệch 220 ms": (D, [(98, .31, .76), (113, .53, .98)], (16.14, 8.5), 0, ()), "chạy phải về 98": (D, [(98, .53, .98)], (10.8, 0), 0, ()),
            "cột mình 112 / 127 sau 0,6 s": (D, [(112, .6, 1.1), (127, .6, 1.1)], (17, 0), 2, ()), "thùng hai bên hàng 8": (D, [], (0, 0), None, (126, 128)),
            "ô chéo thứ ba bịt, 97 sắp cháy": (D, [(97, .72, 1.2)], (17, 0), 2, (128,)), "thùng hai bên hàng 9": (D, [], (17, 0), 2, (141, 143)),
            "hai cột cùng cháy sau 0,9 s": (D, [(q, .9, 1.4) for q in (111, 112, 126, 127)], (-17, 0), 2, ()), "hai cột cháy đúng lúc tới": (D, [(q, .15, .6) for q in (111, 112, 113)], (17, 0), 2, ()),
            "cột mình ĐANG cháy phía trước": (D, [(112, -.1, .3)], (17, 0), 2, ()), "ngang, hàng dưới cháy giữa chừng": ([92, 93, 94, 95, 96], [(q, .2, .7) for q in range(105, 115)], (0, 0), None, ()),
            "ngang, hàng mình cháy sau khi qua": ([92, 93, 94, 95, 96], [(q, .55, 1.0) for q in range(92, 95)], (0, 0), None, ())}
    kq = {(ten, tre, len(bat)): chay(o, tia, bat, lech, giu, tre, them=them) for ten, (o, tia, lech, giu, them) in CANH.items() for tre in TRE for bat in (GH, CA)}
    cu = {(ten, tre): chay(o, tia, (), lech, giu, tre, them=them) for ten, (o, tia, lech, giu, them) in CANH.items() for tre in TRE}
    xau = {k: (z[:2], cu[k[:2]][:2]) for k, z in kq.items() if z[0] == "LAC" or z[0] >= 316 and not (cu[k[:2]][0] != "LAC" and cu[k[:2]][0] >= 316)}
    xem("an toàn: 11 cảnh (sáu ca cửa sổ cũ, hai cột cùng cháy, hàng dưới cháy) x trôi phím 0 / 8,5 / 28,5 ms x (luật 2-5 | đủ bốn): không cảnh nào chồng tia >= 316 mà bản tắt thì không", not xau, xau)
    a = kq["hai cột cùng cháy sau 0,9 s", .0085, 2]; b = cu["hai cột cùng cháy sau 0,9 s", .0085]
    xem("luật 2: hai cột cùng cháy sau 0,9 s, thân qua xong trong ~0,4 s: giữ khe suốt; bản tắt bỏ khe", a[2] >= 0.85 and b[2] < a[2], a, b)
    # ---- 2. biên px không bỏ: đứng khe 17 mà cột mình sẽ cháy lúc thân ở đó -> chỉ nhận lệch 19,5
    n, _ = nao(97, GH, (17, 0)); tia_(n, [(112, .05, .5), (127, .05, .5)]); c = n.dnc; r = duong_nc.lan_doc_diem(n.san, c, n.cua.nl, 317, 260, n.san.v, D, None, n.now, giu=2, mot=n.dno, px_f=lambda X: 0.0, tg=n.dno, gt=n.dno)
    xem("biên px: cột mình cháy đúng lúc thân ở đó thì không nhận khe 17 (lệch 3 px là 330), nhắm 19,5", r[2] == "mot_cot" and abs(r[0] - 319.5) < 0.01, r)
    # ---- 3. luật 3: dư mỏng thì không căn vào khe
    def du(bat, d):
        n, sk = nao(97, bat); tia_(n, [(97, .5, 1.0)]); n.dang = ("cho", 142); n.kq = n.san.tim2(300, 260); n._khe_t = None
        with im(), patch.object(n.kq, "du", return_value=d): h = n._huong_diem(duong_(n, D[1:]), 97, 300, 260, n.san.v, 2)
        return h, [z["vi"] for k, z in sk if k == "pro_duong_khong"]
    a, b = du(GH, .3), du(GH, .6); xem("luật 3: ô đang đứng sắp nổ, dư 0,30 s: chạy thẳng giữa ô (không căn); dư 0,60 s: căn vào khe", a[0] is None and b[0] in (0, 1), a, b)
    n, sk = nao(97, GH, (17, 0)); tia_(n, [(97, -.01, .6), (112, -.01, .6)]); n.dang = ("cho", 142); n.kq = n.san.tim2(317, 260)
    with im(), patch.object(n.kq, "du", return_value=.1): h = n._huong_diem(duong_(n, D[1:]), 97, 317, 260, n.san.v, 2)
    xem("luật 3 không cấm nhích RA: đang ở khe +17, cột mình ĐANG cháy, dư 0,10 s: bấm ra xa tia (phím 0) hoặc chạy dọc tiếp, không bỏ khe về giữa", h in (0, 2) and any(k == "pro_duong_mot_cot" for k, _ in sk), h, sk[-2:])
    # ---- 4. luật 5: khi nào hẹn được lái thân
    def hen(o_noi, con, viec="mua", dich=142, k=0):
        n, _ = nao(97, GH); n.dang = (viec, dich); n.kh = {"tao": 1.0, "o": o_noi, "tha": n.now + con, "k": k, "buoc": {142: 3, 187: 6}}; return n._hen_lai(duong_(n, D[1:]), 97, 300, 260, n.san.v, None)
    kq = {"xa": hen(145, 3.0), "di noi": hen(145, 3.0, "noi"), "dich la o noi": hen(142, 3.0), "da bam qua 1": hen(145, 3.0, k=1), "sap han": hen(145, 1.1), "chac lo": hen(4, 0.2)}
    xem("luật 5: hẹn xa hay chắc lỡ thì không lái; đang đi nối / đích là ô nối / đã bấm quả 1 / sắp đến hạn thì lái", kq == {"xa": False, "di noi": True, "dich la o noi": True, "da bam qua 1": True, "sap han": True, "chac lo": False}, kq)
    # ---- 5. khe hàng 11: chỉ khi hàng dưới sạch lúc thân ở đó
    def hang(tia):
        n, _ = nao(92, ("gio_than", "khe_hang_11"), (0, 11)); tia_(n, tia); c = {**n.dnc, "dy": [11.0]}
        return duong_nc.lan_ngang_diem(n.san, c, n.dno, n.cua.nl, 100, 271, n.san.v, [92, 93, 94, 95], None, n.now, giu=0, px_f=lambda X: 0.0, tg=n.dno, nhin=2, gt=n.dno)[0]
    a, b, d = hang([]), hang([(q, .1, .6) for q in range(107, 112)]), hang([(q, .1, .6) for q in range(92, 96)])
    xem("khe hàng 11: hai hàng sạch và hàng mình cháy thì nhận; hàng dưới cháy lúc thân ở đó (320 px²) thì bác", a == 271 and d == 271 and b is None, a, b, d)
    # ---- 6. luật 6: hình đã duyệt H2C3 -> H4C5, thùng H1C4 + H3C4
    n, _ = nao(ô(2, 1), them=(ô(3, 0), ô(3, 2))); P = [ô(3, 1), ô(4, 1), ô(4, 2), ô(4, 3)]
    r = duong_nc.duong_co_khe(n.san, set(), duong_(n, P), ô(2, 1), 0, n.now); moi = [z[0] for z in r[0]] if r else None
    w = duong_(n, P); w[1] = (w[1][0], w[1][1], w[1][1] + .3); cho = duong_nc.duong_co_khe(n.san, set(), w, ô(2, 1), 0, n.now)
    tia_(n, [(ô(2, 2), .1, .6)]); chay_ = duong_nc.duong_co_khe(n.san, set(), duong_(n, P), ô(2, 1), 0, n.now)
    xem("luật 6: đổi sang đường xuống trước (cùng 4 bước, hết bước hẹp); đường có chỗ chờ tia tắt hay ô mới sắp cháy thì giữ nguyên", moi and moi[0] == ô(2, 2) and moi[-1] == P[-1] and len(moi) == 4 and r[2] < r[1] and cho is None and chay_ is None, r, cho, chay_)
    return ok


def kiem_goi2_nua_o():
    """GÓI 2 TƯ DUY NỬA Ô: thả bom + nối (23/12/2026, đề tai_lieu/de_bai/agent_nua_o_goi2.md). Chỉ THÊM ca; ca nào cũng tự đặt bốn công tắc của khối vong nên không phụ thuộc mặc định. CHƯA THẨM ĐỊNH."""
    import contextlib, io
    from unittest.mock import patch
    from duong import San, tam_px
    import cua_pro, nua_o
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "gói 2 nửa ô ·", ten, *(() if dung else ct))
    if not hasattr(cua_pro, "SanDiem"): xem("có chỗ trú theo điểm (cua_pro.SanDiem)", False); return False
    BON = ("tha_khe", "tron_diem", "ra_chac", "hen_chac", "bang_chac")
    def nao(bat=(), lech=(0, 0), con=0.33, may=((14, 12),), them=(), o=(7, 6), goc=(2, 6)):
        """bàn trống, mình ở ô o, một gốc cùng hàng còn `con` giây"""
        H = [["."] * COT for _ in range(13)]; H[o[1]][o[0]] = "M"
        for c, r in them: H[r][c] = "#"
        tsp = doc_tsp(); tsp["vong"].update({k: k in bat for k in BON})
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, *_, sk = ban_tay(["".join(r) for r in H], bong=[(*goc, 2.975 - con, 8)] if goc else [], suc=8, so_bong=9, toc=10, may=list(may), lech=lech, xem=False)
        sk.clear(); n.cua.giu = None; return n, sk
    def cua_(n, h=None): m = n.ban.minh; return n._cua_diem(n.cua.duyet_don, m.x, m.y, h, 3)
    # ---- 1. cùng chỗ đứng, cùng giờ: cửa chỉ biết ô thì bác, cửa biết điểm thì cho; công tắc tắt thì sân thử vẫn là lớp cũ
    n0, _ = nao((), (15, 8), 0.30); a = cua_(n0); n1, _ = nao(("tron_diem",), (15, 8), 0.30); b = cua_(n1); r = getattr(n1.cua.san_thu, "tru", None)
    xem("đứng góc (15 ; 8), gốc còn 0,30 s: cửa theo ô bác, cửa theo điểm cho với dư >= 0,04", not a[0] and b[0] and b[2] >= 0.04 and r is not None, a, b, r)
    xem("tắt tron_diem: sân thử của cửa vẫn là San gốc, cờ diem_bat không sót lại", type(n0.cua.san_thu) is San and not n0.cua.diem_bat and not n1.cua.diem_bat, type(n0.cua.san_thu))
    # ---- 2. mọi vùng đứng được nhận đều < 316 px² ở mọi điểm, kể cả xê 3-4 px; nhận từ nhiều chỗ đứng và nhiều hình vật cản
    xau = []; so = 0
    for them in ((), ((8, 5),), ((6, 7),), ((8, 7),), ((7, 5), (8, 5))):
        for lech in ((0, 0), (15, 8), (-15, 8), (12, -6), (0, 12)):
            n, _ = nao(("tron_diem",), lech, 0.45, them=them); cua_(n); san = n.cua.san_thu; r = getattr(san, "tru", None)
            if r is None: continue
            so += 1; x0, x1, y0, y1 = r["vung"]; cay = [q for q, ks in enumerate(san.khoang) if any(u < r["het"] for u, _ in ks)] if r["loai"] != "o_ben" else [q for q, ks in enumerate(san.khoang) if any(u < san.now + 0.6 for u, _ in ks)]
            e = 4.0; lon = max(nua_o.chong(x0 + (x1 - x0) * i / 8 + dx, y0 + (y1 - y0) * j / 8 + dy, cay) for i in range(9) for j in range(9) for dx in (-e, 0, e) for dy in (-e, 0, e))
            if lon >= 316: xau.append((them, lech, r["loai"], r["s"], round(lon)))
    xem("điểm trú: cả vùng đứng (lắc + trôi, xê thêm 4 px) không chỗ nào chồng tia >= 316 px²", so >= 12 and not xau, so, xau)
    # ---- 3. chỗ trú phải sạch tới khi tia tắt HẲN: hàng dưới + hai cột bên còn đợt nổ 0,5 s sau thì không được trú ở đó
    n, _ = nao(("tron_diem",), (0, 10), 0.33); san = n.cua._san(*n.cua._lich([(ô(7, 6), n.now, 8)])); san.now = n.now
    for q in range(195):
        if q // COT == 7: san.khoang[q] = [(n.now + 0.8, n.now + 1.6)]; san.sach_tu[q] = n.now + 1.6
    m = n.ban.minh; r = n.cua.diem_tru(san, m.x, m.y); xem("hàng dưới cháy ngay sau (0,8 s): không trú kiểu lệch xuống ở hàng đó", r is None or r["loai"] != "duoi" or r["o"] // COT != 6, r)
    # ---- 4. thả từ khe: bấm được khi bom chắc rơi đúng ô, vẫn bác khi đang chạy qua ranh
    n, _ = nao(("tha_khe", "tron_diem"), (17, 0), 0.4); n.cua.giu = 2; n.cua.tren_duong = True; a = cua_(n, 2); n.cua.tren_duong = False; b = cua_(n, 2); n.cua.tren_duong = True; n.cua.giu = 0; d = cua_(n, 0)
    xem("khe cột lệch 17, đang chạy dọc: cho bấm (không cờ khe thì sat_ranh); đang chạy NGANG ra ranh thì vẫn sat_ranh", a[0] and b[1] == "sat_ranh" and d[1] == "sat_ranh", a, b, d)
    def the(o, ngay, ra, bat=("tha_khe",), lech=(0, 0), k=0, con=0.6, them=()):
        n, _ = nao(bat, lech, con, them=them); n.kh = {"day": ngay, "ra": ra, "k": k, "o": ngay[k], "no": n.now + con, "tha": n.now + 0.3}; x, y = tam_px(o); z = n.diem_cho_tha(o); return z and (z[0] - x, z[1] - y)
    o = ô(7, 6)
    xem("thế bấm quả cuối: lối ra sang phải rồi xuống -> góc phải dưới; lối ra xuống rồi trái -> khe trái; bên phải là tường -> không lệch phải; tắt công tắc -> lệch 9 px như cũ",
        the(o, (o,), (ô(8, 6), ô(8, 7))) == (15.5, 8.5) and the(o, (o,), (ô(7, 7), ô(6, 7))) == (-15.5, 9) and the(o, (o,), (ô(7, 7), ô(8, 7)), them=((8, 6),))[0] <= 0 and the(o, (o,), (ô(8, 6), ô(8, 7)), bat=()) == (9, 0),
        the(o, (o,), (ô(8, 6), ô(8, 7))), the(o, (o,), (ô(7, 7), ô(6, 7))), the(o, (o,), (ô(7, 7), ô(8, 7)), them=((8, 6),)), the(o, (o,), (ô(8, 6), ô(8, 7)), bat=()))
    n, _ = nao(("tha_khe",), (12, 0)); n.kh = {"day": (o, ô(7, 7)), "ra": (ô(7, 8), ô(8, 8)), "k": 1, "o": ô(7, 7), "no": n.now + 0.5, "tha": n.now + 0.15}; n.dang = ("noi", ô(7, 7)); m = n.ban.minh; a = n._thang_noi(o, m.x, m.y); n.tsp["vong"]["tha_khe"] = False; b = n._thang_noi(o, m.x, m.y)
    xem("đã bấm quả 1, ô quả 2 ngay dưới, đang lệch 12 px: chạy thẳng xuống, không căn về giữa; tắt thì không xen vào", a == 2 and b is None, a, b)
    # ---- 5. giờ bấm: quả cuối hết hạn theo đồng hồ, không theo lịch lối ra xa
    n, _ = nao(("tron_diem",)); kh = {"day": (o,), "k": 0, "no": n.now + 0.5, "tha": n.now + 0.05}; a = n._han_bam(kh, 0.08) - n.now; n.tsp["vong"]["tron_diem"] = False; b = n._han_bam(kh, 0.08) - n.now
    xem("hạn bấm quả cuối: bật = tới khi gốc còn 0,295 s; tắt = giờ lịch + 0,08", abs(a - 0.205) < 1e-6 and abs(b - 0.13) < 1e-6, a, b)
    mang = {}
    for r in (0.0, 0.011, 0.036): n.tt.mang = (r, 0.0, 0.0); mang[r] = n._bam_con()
    xem("giờ bấm quả cuối theo trễ mạng đang đo: khứ hồi 11 ms bấm khi gốc còn 0,345 s, 36 ms 0,37 s, không đo được 0,38 s; không bao giờ dưới muon_nhat 0,28 s", abs(mang[0.011][0] - 0.345) < 1e-6 and abs(mang[0.036][0] - 0.37) < 1e-6 and abs(mang[0.0][0] - 0.38) < 1e-6 and min(z[1] for z in mang.values()) >= 0.28, mang)
    # ---- 6. không thả khi lối ra mỏng mà máy gần kịp bịt
    def khoa(may, lech=(15, 8), con=0.25):
        n, _ = nao(("tron_diem", "ra_chac"), lech, con, may=may); r = cua_(n)
        if not r[0]: return None, r
        n._nhin_dich(); m = n.ban.minh; return n._cua_diem(n._ra_bi_khoa, m.x, m.y, con), r
    # ---- 7. sửa sau soi 1 + bộ lọc 0425 (23/12)
    from types import SimpleNamespace as NS
    n, _ = nao(("tron_diem",)); a = n._g2("tron_diem"); n.san.luoi = "2" * 15 + n.san.luoi[15:]; b = n._g2("tron_diem")
    xem("chỉ có hiệu lực ngoài pha farm: sân trống thì bật, còn 15 thùng thì như tắt", a and not b, a, b)
    n, _ = nao(("bang_chac",), may=((10, 8),)); i = ô(3, 3); gia = lambda ds, sach: NS(i0=ô(7, 6), sach=sach, du=lambda q: 1.06, moi_nut=lambda: iter(ds)); n.san.khoang[ô(7, 6)] = [(n.now + 1.2, n.now + 2.0)]; n._nhin_dich()
    z = gia([(i * 16, (n.now + 0.4, None, n.now, 0.05, None)), (i * 16 + 1, (n.now + 1.6, None, n.now, 1.06, None))], {i: n.now + 1.6}); a = n._bang_xet(z), n._bang_mong(z, i, "don"), n._bang_mong(z, i, "mua"); n.san.khoang[ô(7, 6)] = [(n.now + 0.3, n.now + 1.0)]; b = n._bang_xet(z)
    xem("bang_chac: đang đứng yên được 1,2 s mà đòn lẻ đi đường sớm nhất dư 0,05 s thì không nhận, dù có đường vòng dư 1,06 s; đích ô sạch xét đúng đường của nó; ô mình sắp nổ thì không chặn (phải chạy)", a == (True, True, False) and not b, a, b)
    kq = {}
    for g in (None, 1): n, _ = nao(("tron_diem",), (12, 8), 0.36); n.cua.giu = g; kq[g] = cua_(n)[2]
    xem("cửa thả tính quãng trôi của phím ĐANG giữ: đang giữ TRÁI mà lối ra bên phải thì dư nhỏ hơn lúc không giữ phím", kq[1] < kq[None] - 0.01, kq)
    a, b = khoa(((14, 12),)), khoa(((9, 7),)); xem("ra_chac: không máy nào gần thì thả được; máy kề lối ra mà dư mỏng thì không thả", a[0] is False and b[0] is True, a, b)
    return ok


def nua_o_dinh(n, x, y):
    """thước nua_o: đứng yên ở (x, y) có dính với MỌI đợt tia sẽ tới trong 1 s trên các ô thân chạm không (dùng cho kiem_duong_nc)"""
    import nua_o
    san = n.san; tia = [q for q in nua_o.o_than(x, y, 4.0) if any(b > n.now and a < n.now + 1.0 for a, b in san.khoang[q])]
    return bool(tia) and nua_o.dinh(x, y, tia, 0.0, n.cua.nl)


def kiem_di_khe():
    """LÕI ĐI NỬA Ô viết lại (23/12/2026, nao_pro/di_khe.py, công tắc nua_o.di_khe). Chỉ THÊM ca, tự đặt công tắc. CHƯA THẨM ĐỊNH.
    Thân đi theo hướng não trả (8,3 ms / nhịp), mỗi lần đổi phím phím cũ còn đi 0 / 8,5 / 28,5 ms; tia chấm bằng chồng thật < 316 mỗi 0,83 ms."""
    import contextlib, io, random
    from unittest.mock import patch
    from duong import tam_px
    import di_khe, nua_o
    DO = (0.0, 0.0, 0.003, 0.006, 0.0085, 0.0085, 0.0085, 0.011, 0.016, 0.023, 0.0285)      # phân bố trễ nhả phím đo được: giữa 2,7 px, p90 7,3, p95 9,1 (duong_nc.MAC_DINH tre)
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO())
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "đi khe ·", ten, *(() if dung else ct))
    def nao(o, lech=(0, 0), them=(), bat=True):
        H = [["."] * COT for _ in range(13)]; H[o // COT][o % COT] = "M"
        for q in them: H[q // COT][q % COT] = "x"
        tsp = doc_tsp(); tsp["nua_o"]["di_khe"] = bat
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")), patch(__name__ + ".doc_tsp", lambda: tsp):
            n, *_, sk = ban_tay(["".join(r) for r in H], suc=8, so_bong=9, toc=10, may=[(14, 12)], lech=lech, xem=False)
        sk.clear(); n.kh = None; n._dnc_tt = None; n.dt_mau = 0.0083; n._toc_cu = (n.san.v, n.now - 1); return n, sk
    def hoi(n, o, x, y, giu, du=9.0, viec="cho"):
        """một nhịp: đường o (ô kế ... đích), dư `du` giây -> hướng"""
        v = n.san.v; i0 = o_cua(x, y); n.dang = (viec, o[-1]); n.kq = n.san.tim2(x, y); n.kq.sach.setdefault(o[-1], n.now + 0.1 * len(o))
        d = [(j, n.now + (k + 1) * 40 / v, n.now + (k + 1) * 40 / v) for k, j in enumerate(o)] if o[0] != i0 else [(i0, n.now, n.now + 9)]
        with im(), patch.object(n.kq, "du", lambda i: du): return n._huong(d, i0, x, y, v, giu)
    def chay(o, tia=(), lech=(0, 0), giu=None, tre=0.0085, T=1.1, them=()):
        """-> (px² lớn nhất, giờ tới, tỉ lệ nhịp ở khe, vết)"""
        n, sk = nao(o[0], lech, them); t0 = n.now; m = n.ban.minh; x, y = m.x, m.y; v = n.san.v; phim = giu; cu = None; td = -9.0; tr = 0.0; lon = t = 0.0; khe = tong = 0; toi = None; vet = []
        for q, a, b in tia: n.san.khoang[q] = [(t0 + a, t0 + b)]; n.san.sach_tu[q] = t0 + b
        while t < T:
            i0 = o_cua(x, y); ke = [k for k, j in enumerate(o) if abs(j % COT - i0 % COT) + abs(j // COT - i0 // COT) <= 1]
            if not ke: return 999.0, None, 0.0, vet
            if i0 == o[-1] and toi is None: toi = t
            con = o[o.index(i0) + 1:] if i0 in o else o[max(ke):]; n.now = n.cua.now = n.san.now = t0 + t; h = hoi(n, con or [i0], x, y, phim)
            ex, ey = x - tam_px(i0)[0], y - tam_px(i0)[1]; tong += 1; khe += abs(ex) >= 15 and h in (2, 3) or 6.2 <= ey < 16 and h in (0, 1); vet.append((i0, round(ex, 1), round(ey, 1), h))
            if h != phim: cu, td = phim, t; phim = h; tr = tre.choice(DO) if isinstance(tre, random.Random) else tre
            for j in range(10):
                tj = t + j * 0.00083; k = cu if tj < td + tr and cu is not None else phim
                if k is not None: x += VEC[k][0] * v * 0.00083; y += VEC[k][1] * v * 0.00083
                cay = [q for q, ks in enumerate(n.san.khoang) if any(a <= t0 + tj <= b for a, b in ks)]
                if cay: lon = max(lon, nua_o.chong(x, y, cay))
            t += 0.0083
        return round(lon, 1), toi, khe / tong, vet
    DUONG = {"dọc": [97, 112, 127, 142], "dọc lên": [142, 127, 112, 97], "ngang": [92, 93, 94, 95, 96], "xuống rồi phải": [97, 112, 127, 128, 129, 130], "phải rồi xuống": [97, 98, 99, 114, 129, 144],
             "lên rồi trái": [127, 112, 97, 96, 95], "bậc thang": [97, 98, 113, 114, 129, 130, 145]}
    kq = {(t, tre): chay(o, tre=tre) for t, o in DUONG.items() for tre in (0.0, 0.0085, 0.0285)}
    xem("bàn trống, 7 kiểu đường, trôi phím 0 / 8,5 ms: >= 90 % số nhịp ở khe đúng trục", all(z[2] >= 0.9 for (t, tre), z in kq.items() if tre < 0.02), {k: round(z[2], 2) for k, z in kq.items()})
    xem("cũng 7 đường đó, MỌI lần đổi phím đều trễ mức p95 28,5 ms: vẫn tới nơi trong 1,1 s (thân lọt qua lại ranh hai ô nhưng không đứng khựng)", all(z[1] is not None for z in kq.values()), {k: z[1] for k, z in kq.items()})
    kq = {(t, h): chay(o, tre=random.Random(h)) for t, o in DUONG.items() for h in range(6)}
    xem("cũng 7 đường đó x 6 hạt, trễ phím ngẫu nhiên theo phân bố đo được: trung bình >= 80 % ở khe, chậm hơn đường qua tâm không quá 0,15 s", sum(z[2] for z in kq.values()) >= 0.8 * len(kq) and all(z[1] is not None and z[1] <= (len(DUONG[t]) - 1) * 40 / 319.0 + 0.15 for (t, _), z in kq.items()), {k: (z[1], round(z[2], 2)) for k, z in kq.items()})
    D = DUONG["dọc"]; a = chay(D, them=(113, 128)); xem("một bên có thùng: sang khe bên kia", a[2] >= 0.9 and all(e[1] <= 0 for e in a[3]), a[:3])
    a = chay(D, them=(126, 128)); giua = [e for e in a[3] if e[0] == 127]; sau = [e for e in a[3] if e[0] == 142]
    xem("kẹt cả hai bên ở một ô: về giữa (±6 px) đúng ô đó rồi ra khe ngay", giua and min(abs(e[1]) for e in giua) <= 6.5 and any(abs(e[1]) >= 15 for e in sau), a[:3])
    n, _ = nao(97, (10, 0)); xem("dư mỏng 0,2 s, đang lệch 10 px: chạy thẳng, không căn vào khe cũng không về tâm; dư 0,6 s thì căn ra khe", hoi(n, D[1:], 310, 260, 2, 0.2) == 2 and hoi(n, D[1:], 310, 260, 2, 0.6) == 0)
    a = chay([142, 127, 112, 113, 114, 115, 116]); xem("đi từ dưới lên rồi chạy ngang: lệch xuống giữ trong 6,2-10,8 px (riêng hàng nào cháy cũng không dính)", all(6.2 <= e[2] <= 10.8 for e in a[3] if e[0] in (114, 115)), [e for e in a[3] if e[0] in (114, 115)][:3])
    n, _ = nao(97, (10, 0)); n.dt_mau = 0.05; a = hoi(n, D[1:], 310, 260, 2); n.dt_mau = 0.0083; n._toc_cu = (n.san.v, n.now - 0.1); xem("nhịp đọc dài 50 ms / tốc vừa đổi 0,1 s: không căn, giữ độ lệch chạy thẳng", a == 2 and hoi(n, D[1:], 310, 260, 2) == 2)
    n, _ = nao(97, (0, 0)); vc = n.san.v; n.san.v = 65.0; a = hoi(n, D[1:], 300, 260, 2, 0.9); n.san.v = vc; xem("đang bị chậm (65 px/s), dư 0,9 s: căn 17 px mất 0,26 s thì không căn, chạy thẳng; tốc thường thì căn", a == 2 and hoi(n, D[1:], 300, 260, 2, 0.9) in (0, 1), a)
    n, _ = nao(97, (10, 0)); n.kh = {"tao": 1.0}; xem("hẹn nối thiếu khoá: không văng", hoi(n, D[1:], 310, 260, 2) is not None)
    N = DUONG["ngang"]; duoi = [(q, .2, .7) for q in range(105, 115)]
    kq = {(t, tre): chay(o, tia, l, g, tre)[0] for t, o, tia, l, g in (("hàng dưới sắp cháy", N, duoi, (0, 0), None), ("hàng dưới sắp cháy, đang thấp 8,5", N, duoi, (0, 8.5), 0), ("cột bên cháy, đang ở khe", D, [(q, .05, .8) for q in (98, 113, 128)], (17, 0), 2),
          ("cột bên ĐANG cháy, đang ở giữa", D, [(q, -.1, .8) for q in (98, 113, 128)], (0, 0), 2), ("cột mình cháy sau khi qua", D, [(q, .6, 1.1) for q in (97, 112)], (0, 0), 2)) for tre in (0.0, 0.0085, 0.0285)}
    xem("tia: 5 cảnh x trôi phím 0 / 8,5 / 28,5 ms, không cảnh nào chồng tia tới 316", all(z < 316 for z in kq.values()), kq)
    n, _ = nao(97, (17, 0)); n.do_can = {112}; xem("ô kế có món phải nhặt: về tâm", hoi(n, D[1:], 317, 260, 2) == 1)
    n, _ = nao(97, bat=False)
    with patch.object(di_khe, "huong", side_effect=AssertionError): xem("công tắc tắt: không gọi lõi mới", hoi(n, D[1:], 300, 260, 2) is not None)
    n, _ = nao(97, them=range(15))
    with patch.object(di_khe, "huong", side_effect=AssertionError): xem("pha farm (15 thùng): không gọi lõi mới", hoi(n, D[1:], 300, 260, 2) is not None)
    return ok


def kiem_cham_duong():
    """CHẠM MÁY NHỐT THEO ĐƯỜNG THẬT (23/12/2026, cham.duyet_duong; 060749 giây 156,4 + nợ soi lô 25 mục 2-2.4). Chỉ THÊM ca, tự đặt công tắc. CHƯA THẨM ĐỊNH."""
    import contextlib, io
    from unittest.mock import patch
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO())
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "chạm theo đường ·", ten, *(() if dung else ct))
    def hoi(bat, tia=(), cho=0.0, lech=(0, 0), khien=0.0, them=(), luat=False):
        """mình ở (7, 7), máy nhốt ở (7, 6) ngay trên; tia = [(ô, từ, tới)]; cho = giây đường bảo đứng đợi ở ô mình -> hướng não trả"""
        H = [["."] * COT for _ in range(13)]; H[7][7] = "M"
        for q in them: H[q // COT][q % COT] = "x"
        with im(), patch.object(NaoPro, "_dat", lambda self, *a: (0, False, "dung")): n, *_ = ban_tay(["".join(r) for r in H], suc=8, so_bong=9, toc=10, may=[(14, 12)], lech=lech, xem=False)
        n.tsp["cham"] = {**n.tsp["cham"], "duyet_duong": bat}; n.kh = None; now = n.now; v = n.san.v; m = n.ban.minh
        for q, a, b in tia: n.san.khoang[q] = [(now + a, now + b)]; n.san.sach_tu[q] = now + b
        n.cua.khien_con = lambda: khien; n.dang = ("cham", 97); n.nham_cham = (97, 300, 260); n.kq = n.san.tim2(m.x, m.y); n.kq.sach.setdefault(97, now + 0.2); d = [(97, now + cho + 0.13, 1e18)]
        if luat: return n._cham_duoc(m.x, m.y, v, None, 300, 260)
        with im(): return n._huong0([(112, now, now + cho)] + d if cho else d, 112, m.x, m.y, v, None)
    CHAY = [(97, -.1, .5)]
    xem("ô máy nhốt ĐANG cháy, đường bảo đợi 0,5 s: không giữ phím lao vào (công tắc tắt thì lao)", hoi(True, CHAY, 0.5, (0, -8)) != 3 and hoi(False, CHAY, 0.5, (0, -8)) == 3, hoi(True, CHAY, 0.5, (0, -8)), hoi(False, CHAY, 0.5, (0, -8)))
    xem("ô đó cháy sau 0,05 s, thân chưa kịp chạm: không lao vào", hoi(True, [(97, .05, .6)], 0.6) != 3)
    xem("ô đó sạch: vẫn nhắm thẳng máy nhốt như cũ", hoi(True) == 3 == hoi(False))
    xem("ô đó 1 s nữa mới cháy, chạm xong còn lối ra: VẪN chạm (không mất cú an toàn)", hoi(True, [(97, 1.0, 1.6)]) == 3)
    xem("chạm được nhưng chỗ đó là ngõ cụt sắp cháy, tới rồi hết lối ra: luật không cho; cùng chỗ mà không tia thì cho", *(lambda k: (not hoi(True, [(q, .3, .9) for q in (97, 112, 127, 142)], **k) and hoi(True, **k),))(dict(luat=True, them=(82, 96, 98, 111, 113, 126, 128, 141, 143, 157))))
    xem("đang có khiên che đủ lâu: băng qua tia như cũ", hoi(True, CHAY, 0.0, (0, -8), 2.0) == 3)
    return ok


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


def kiem_trung():
    """BƯỚC 3 GÓI A (21/12/2026): PHÉP TÍNH TRÚNG dùng chung cho Đinh / Phi tiêu / Bóng điều khiển (tinh_trung.py + MonDanh._xet), chỉ bấm khi P đạt ngưỡng, ghi pro_xet_mon / pro_mon_kq.
    Ca nào cũng phải SAI trên bản gốc ee8f5d7 (không có MonDanh.tr / _xet, không có hai sự kiện đó, khiên địch chỉ tính theo mốc 2,97 s kể từ lúc thấy bật)"""
    import contextlib, io, importlib
    from duong import tam_px
    try: ttm = importlib.import_module("tinh_trung")
    except ImportError: ttm = None                                           # bản gốc chưa có module này: để từng ca tự báo SAI
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); TRONG = ["..............."] * 6 + [".......M......."] + ["..............."] * 6; i0 = 6 * COT + 7; T = "###############"
    NGO = [T] * 3 + ["#......########", "#......########", "#.....M.....###", "#......########", "#......########"] + [T] * 5; KHE = NGO[:6] + ["#......###.####"] + NGO[7:]; ig = 5 * COT + 6      # NGO: hành lang cụt bên phải mình; KHE: thêm một lối xuống ở cột 10
    def xem(ten, ham):
        nonlocal ok
        try: dung, *ct = ham()
        except Exception as e:
            import traceback; dung, ct = False, [repr(e), traceback.format_exc()[-700:]]
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
    def ban(may, hang=None, bong=(), bat=True, ma="N01"):
        with im(): n, b, tam, q, s, sk = ban_tay(hang or TRONG, bong=bong, suc=5, so_bong=9, toc=10, may=may)
        n.o_do, n.tui = ["dart", "remote", "pin"], {"dart": 3, "remote": 3, "pin": 3}; n.mon.tr.bat = bat; n.mon.tr.c["chi_ghi"] = []      # các ca dưới thử CƠ CHẾ cửa P bằng Bóng điều khiển (JSON đang để món này chỉ ghi: ca chi_ghi thử riêng)
        if may: q, s = tiep(n, b, tam, s, [0.01], {"ma": ma, "toc": 10})
        del sk[:]; n.bam = []; return n, b, tam, q, s, sk
    def tiep(n, ban_, tam, s, dts, may0, giu=None):
        q = None
        for dt in dts:
            t = s["t"] + dt; ng = [dict(x) for x in s["nguoi"]]; ng[1].update(may0); s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng}
            m = ban_.mau._replace(t=t, gio=s["gio"], nguoi=tuple(x._replace(**{k: v for k, v in may0.items() if k in x._fields}) if k1 == 1 else x for k1, x in enumerate(ban_.mau.nguoi)))
            with im(): sks = ban_.cap_nhat(m); tam.cap_nhat(ban_, sks); q = n.quyet(ban_, tam, s, sks, giu)
            giu = q.huong
        return q, s
    def kip_dat(n, i): now = n.now; return n.mon._xet("remote", [i], now + 0.5, now + 0.4, now + 0.05, n.suc, (i,))      # Bóng điều khiển sắp ĐẶT ở ô i: hộp hiện sau 0,05 s, nổ muộn nhất sau 0,5 s
    def thu_kip(n, b, i):
        """1 nhịp xét ĐẶT Bóng điều khiển tại ô i, các cửa an toàn của mình coi như cho (cửa có ca riêng) -> đã bấm món chưa"""
        n.cua.duyet_no = lambda *a, **k: True; n.cua.duyet_don = lambda *a, **k: (True, "", 0.1); n._con_thoat = lambda *a, **k: True; n.bam = []; n.mon.luot = 2; n.mon.t_mon = {}; n.mon.kip = None
        with im(): n.mon.nhip(b.minh.x, b.minh.y, None, i, 5, 0)
        return "remote" in n.bam
    ten = lambda sk, t: [k for a, k in sk if a == t]

    def khien():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO); id_ = s["nguoi"][1]["id"]; kq0 = kip_dat(n, ig); bam0 = thu_kip(n, b, ig)
        n, b, tam, q, s, sk = ban([(9, 5)], NGO); q, s = tiep(n, b, tam, s, [0.01], {"khien": 1, "khien_ms": 1500}); n.dich_tt[id_]["kt"] = n.now - 0.1; n.mon._dd = None      # Khiên đội: bật đã quá 2,97 s, đồng hồ trong bộ nhớ còn 1,5 s
        kq1 = kip_dat(n, ig); bam1 = thu_kip(n, b, ig); n.mon._xa_xet(None, n.now + 1.0); x = ten(sk, "pro_xet_mon")
        return kq0.P.get(id_, 0) >= 0.8 and bam0 and not kq1.P and kq1.vi.get(id_) == "khien" and kq1.ly_do == "dich_khien" and not bam1 and x and x[-1]["ly_do"] == "dich_khien" and not x[-1]["bam"], kq0, bam0, kq1, bam1, x
    xem("trúng: địch đang khiên (đồng hồ khiên trong bộ nhớ còn 1,5 s) -> P = 0, lý do dich_khien, KHÔNG bấm Bóng điều khiển; không khiên thì P >= 0,8 và bấm", khien)

    def nhot_san():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO); id_ = s["nguoi"][1]["id"]; q, s = tiep(n, b, tam, s, [0.01], {"nhot": 1}); n.mon._dd = None; kq = kip_dat(n, ig)
        return not kq.P and kq.vi.get(id_) == "dang_nhot" and not kq.dat, kq
    xem("trúng: địch đang bị nhốt sẵn trong vùng -> P = 0 (dang_nhot), không kích thêm vào bọc", nhot_san)

    def ngo_cut():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO); id_ = s["nguoi"][1]["id"]; now = n.now; kip = kip_dat(n, ig); dinh = n.mon._xet_dinh(ig, 0.3)
        n2, b2, tam2, q2, s2, sk2 = ban([(9, 5)], NGO, bong=[(6, 5, 1.0, 5)]); now = n2.now; tieu = n2.mon._xet("dart", [ig], now + 0.25, now + 0.12, now + 0.02)
        ps = [z.P.get(id_, 0.0) for z in (kip, dinh, tieu)]; return min(ps) >= 0.85 and all(z.dat for z in (kip, dinh, tieu)) and kip.nhanh[4] <= -1.0, ps, kip, dinh, tieu
    xem("trúng: địch trong ngõ cụt (lối ra duy nhất bị chính quả nổ chặn) -> P >= 0,85 cho cả Bóng điều khiển, Đinh, Phi tiêu; đạt ngưỡng bấm", ngo_cut)

    def vuong_goc():
        n, b, tam, q, s, sk = ban([(9, 6)]); id_ = s["nguoi"][1]["id"]; dung = n.mon._xet_dinh(i0, 0.065); cx, cy = tam_px(6 * COT + 9)
        q, s = tiep(n, b, tam, s, [0.01], {"y": cy + 3.0, "y2": cy + 3.0, "di": 1, "huong": "Down"}); n.mon._dd = None; chay = n.mon._xet_dinh(i0, 0.065)
        q, s = tiep(n, b, tam, s, [0.01], {"y": cy, "y2": cy, "x": cx - 6.0, "x2": cx - 6.0, "di": 1, "huong": "Right"}); n.mon._dd = None; doc = n.mon._xet_dinh(i0, 0.065)      # chạy DỌC theo tia: quán tính không cứu
        return dung.P.get(id_, 0) >= 0.45 and chay.P.get(id_, 0.0) <= 0.15 and not chay.dat and doc.P.get(id_, 0) >= 0.45, dung, chay, doc
    xem("trúng: Đinh, địch đang chạy VUÔNG GÓC ra sát mép vùng -> P <= 0,15 (quán tính đưa ra trước khi tia tới), không bấm; đứng yên / chạy dọc theo tia thì P >= 0,45", vuong_goc)

    def hop_hien():
        n, b, tam, q, s, sk = ban([(8, 5)], KHE, bong=[(6, 5, 0.3, 5)]); id_ = s["nguoi"][1]["id"]; ib = next(i for i, z in n.ban.bong.items() if z.o == (6, 5)); n.mon.kip = {"hien": n.now - 0.02}; moi = n.mon._xet_kich([ib])
        n.mon.kip = {"hien": n.now - 0.6}; cu = n.mon._xet_kich([ib]); n.mon.kip = None
        return moi.P.get(id_, 0) >= 0.7 and cu.P.get(id_, 0) <= 0.45, moi, cu
    xem("trúng: Bóng điều khiển tính từ lúc HỘP HIỆN: địch cách lối ra 86 px, hộp vừa hiện 0,02 s thì P >= 0,7; hộp đã hiện 0,6 s (họ đã thấy, né ngay) thì P <= 0,45", hop_hien)

    def phan_xa():
        n, b, tam, q, s, sk = ban([(9, 5)], KHE, bong=[(6, 5, 0.3, 5)]); id_ = s["nguoi"][1]["id"]; tr = n.mon.tr; now = n.now; ps = []
        for px in (0.0, 0.15, 0.3): ps.append(tr.tinh(n.td, "remote", [ig], now + 0.19, now + 0.08, now, 5, px={id_: px}).P.get(id_, 0.0))
        tr.c["phan_xa"]["rieng"] = {"Pro A": 0.02, "Pro B": 0.9}
        return ps[0] < ps[1] <= ps[2] and ps[2] - ps[0] >= 0.3 and tr.phan_xa("Pro A", False) == 0.08 and tr.phan_xa("Pro B", False) == 0.35 and tr.phan_xa("ai do", False) == 0.15 and tr.phan_xa("may", True) == tr.c["phan_xa"]["may"], ps
    xem("trúng: phản xạ là THÔNG SỐ: phản xạ càng chậm P càng cao; số riêng theo tên đối thủ kẹp trong khung 0,08-0,35, không có thì lấy số chung (người 0,15)", phan_xa)

    def nhanh():
        n, b, tam, q, s, sk = ban([(9, 5)], KHE); tr = n.mon.tr; luoi = n.td.luoi; tu_do = lambda j: luoi[j] == "0"; cx, cy = tam_px(5 * COT + 9); d = {"x": cx - 10.0, "y": cy, "h": 0, "v": 334.0}
        a = tr._nhanh(d, 8.0, set(), tu_do); c = tr._nhanh(d, 60.0, set(), tu_do); o = lambda z: (int(z[1] // 40), int(z[2] // 40)); xuong = sum(p for p, x, y, h in c if h == 2); len_ = sum(p for p, x, y, h in c if h == 3)
        e = tr._nhanh(d, 60.0, {5 * COT + 10, 5 * COT + 11}, tu_do); thang = lambda ds: sum(z[0] for z in ds if z[3] == 0)      # ô trước mặt họ thấy sắp nổ: gần như không đi thẳng nữa
        return (len(a) == 1 and a[0][3] == 0 and abs(a[0][1] - (cx - 2.0)) < 0.01 and len_ == 0 and xuong > 0 and all(abs(x - (cx + 40.0)) < 0.01 for p, x, y, h in c if h == 2) and all(tu_do(o_cua(x, y)) for p, x, y, h in c)
                and abs(sum(z[0] for z in c) - 1.0) < 0.1 and thang(e) < 0.3 * thang(c)), a, c, e
    xem("trúng: dự đoán hướng: chưa tới tâm ô thì chưa rẽ (1 nhánh), hướng bị tường chặn = 0 (chỉ rẽ xuống được ở đúng tâm ô có lối), hướng dẫn vào ô họ thấy sắp nổ gần như 0", nhanh)

    def cong_tac():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO, bat=False); cu = []; goc = n.mon.khi.duoc; thap = ttm.KQ("remote", {}, 0.0, False, "p_thap", {}, None); cao = thap._replace(P={"may0": 0.95}, tong=0.95, dat=True, ly_do="")
        def nghe(mon, dg, luot=False): cu.append(dg[0] + n.mon.ts["he_v"] * min(dg[1], 1.5) >= n.mon.khi.nguong(mon, luot)); return goc(mon, dg, luot)
        n.mon.khi.duoc = nghe; n.mon.tr.tinh = lambda *a, **k: thap; tat_thap = thu_kip(n, b, ig); n.mon.tr.bat = True; bat_thap = thu_kip(n, b, ig)
        n2, b2, tam2, q2, s2, sk2 = ban([(13, 11)], NGO[:11] + ["#############.#", T], bat=False); cu2 = []; goc2 = n2.mon.khi.duoc      # máy ở xa, cách cũ không bấm
        def nghe2(mon, dg, luot=False): cu2.append(dg[0] + n2.mon.ts["he_v"] * min(dg[1], 1.5) >= n2.mon.khi.nguong(mon, luot)); return goc2(mon, dg, luot)
        n2.mon.khi.duoc = nghe2; n2.mon.tr.tinh = lambda *a, **k: cao; tat_cao = thu_kip(n2, b2, ig); n2.mon.tr.bat = True; bat_cao = thu_kip(n2, b2, ig); k = n.mon.khi; k.P = None; dg = (0.7, 0.2, ["a"], [], set())
        cu_ = k.nem(dg) == (dg[0] >= k.ts["p_nem"] and dg[0] + k.ts["he_v"] * dg[1] >= k.nguong("dart")) and k.dinh(dg) == (dg[0] >= k.ts["p_dinh"] and dg[0] + k.ts["he_v"] * dg[1] >= k.nguong("pin"))
        return cu[:1] == [True] and tat_thap and not bat_thap and cu2[:1] == [False] and not tat_cao and bat_cao and cu_, cu, tat_thap, bat_thap, cu2, tat_cao, bat_cao, cu_
    xem("trúng: CÔNG TẮC trung.bat: tắt thì bấm / không bấm đúng như công thức cũ nói (dù P nói ngược lại); bật thì theo P", cong_tac)

    def boc():
        n, b, tam, q, s, sk = ban([(9, 6)]); k = n.mon.khi; dat = ttm.KQ("pin", {"may0": 0.9}, 0.9, True, "", {}, None); thap = dat._replace(P={}, tong=0.0, dat=False, ly_do="p_thap"); manh = (2.5, 1.0, ["a", "b"], [], set()); yeu = (0.55, 0.0, ["a"], [], set())
        def hoi(P, dg, ham=None): k.P = P; r = (ham or k.dinh)(dg); k.P = None; return r
        cu = (hoi(None, manh), hoi(None, yeu)); a = (hoi(dat, manh), hoi(dat, yeu), hoi(thap, manh), hoi(thap, yeu)); n.mon.tr.c["boc"] = []; c = (hoi(dat, yeu), hoi(thap, manh)); n.mon.tr.c["boc"] = ["pin"]
        d = (hoi(dat, yeu, k.nem), hoi(thap, (0.9, 1.0, ["a"], [], set()), k.nem))      # Phi tiêu không nằm trong boc: P thay hẳn
        n.mon.tr.c["chi_ghi"] = ["pin"]; e = (hoi(thap, manh), hoi(dat, yeu)); n.mon.tr.c["chi_ghi"] = []      # chỉ ghi: quyết định y như cách cũ dù P nói gì
        n2, b2, tam2, q2, s2, sk2 = ban([(9, 5)], NGO); q2, s2 = tiep(n2, b2, tam2, s2, [0.01], {"khien": 1, "khien_ms": 1500}); n2.dich_tt[s2["nguoi"][1]["id"]]["kt"] = n2.now - 0.1; n2.mon._dd = None; n2.mon.tr.c["chi_ghi"] = ["remote"]
        n2.mon.khi.duoc = lambda *a_, **k_: True; ghi = thu_kip(n2, b2, ig); x = ten(sk2, "pro_kip_bam")      # Bóng điều khiển chỉ ghi: cách cũ chịu thì vẫn đặt dù P = 0 (địch đang khiên), và P vẫn được ghi
        return cu == (True, False) and a == (True, False, False, False) and c == (True, False) and d == (True, False) and e == (True, False) and ghi and x and x[-1]["P"] == 0.0, cu, a, c, d, e, ghi, x
    xem("trúng: Đinh nằm trong trung.boc: phải qua CẢ P lẫn công thức cũ; bỏ khỏi boc, hoặc Phi tiêu, thì theo P; món nằm trong trung.chi_ghi: quyết định y như cách cũ, P chỉ được ghi", boc)

    def khoa_vi():
        """40 / 40 lượt diễn tập của bản đầu gói 3A văng: pro_xet_mon mang khoá "vi" = None, dien_tap.py nối chuỗi với k["vi"]"""
        n, b, tam, q, s, sk = ban([(9, 5)], NGO); q, s = tiep(n, b, tam, s, [0.01], {"khien": 1, "khien_ms": 1500}); n.mon._dd = None; thu_kip(n, b, ig)      # xét Bóng điều khiển: địch khiên (có lý do từng địch)
        n2, b2, tam2, q2, s2, sk2 = ban([(9, 5)], NGO); thu_kip(n2, b2, ig); n2.mon.kq_nem = kip_dat(n2, ig); n2.mon._ghi_xet("dart", ig, n2.mon.kq_nem, "cua_bac", False, 0.5)      # xét có P, không có lý do từng địch
        with im(): n2.mon.t_thu_luot = -9.0; n2.mon.mo_luot(ig, 5); n2.mon.ghi(n2.now, "dinh", (1.0, 0.5, [], [], set()), ig, n2.now + 0.065)
        q2, s2 = tiep(n2, b2, tam2, s2, [0.05, 0.1, 0.2, 0.2, 0.1], {"nhot": 1})
        for m in (n, n2): m.mon._xa_xet(None, m.now + 1.0)
        tat = sk + sk2; ten_co = {a for a, k in tat}; sai = [(a, k["vi"]) for a, k in tat if a.startswith("pro_") and "vi" in k and not isinstance(k["vi"], str)]
        for a, k in tat:                                                      # đúng biểu thức đếm của dien_tap.py dòng 107: không được văng
            if a.startswith("pro_"): a + (":" + k["kieu"] if a == "pro_mon" else ":" + k["vi"] if "vi" in k else "")
        x = ten(tat, "pro_xet_mon"); mo = ten(tat, "pro_mon")
        return not sai and {"pro_xet_mon", "pro_mon", "pro_mon_kq"} <= ten_co and all(isinstance(z["P_vi"], dict) and isinstance(z["ly_do"], str) for z in x) and any(z["P_vi"] for z in x) and all(isinstance(z["P_vi"], dict) for z in mo), sai, sorted(ten_co)
    xem("trúng: mọi sự kiện pro_* của phần xét món: khoá \"vi\" (nếu có) là CHUỖI, lý do từng địch nằm ở P_vi (dict); biểu thức đếm của dien_tap.py không văng", khoa_vi)

    def ghi_lai():
        from kieu import Tia
        n, b, tam, q, s, sk = ban([(9, 6)]); id_ = s["nguoi"][1]["id"]; kq = ttm.KQ("remote", {id_: 0.4}, 0.4, False, "p_thap", {}, (id_, 0.7, 99, None, 0.03)); n.mon.tr.tinh = lambda *a, **k: kq      # chỉ thử phần GHI: P cố định 0,4 (dưới ngưỡng)
        for _ in range(3): bam = thu_kip(n, b, i0); n.now += 0.025
        n.mon._xa_xet(None, n.now + 1.0); x = ten(sk, "pro_xet_mon"); n.mon._kq_mo("dinh", s["t"], i0, (), kq)
        # Tâm Đinh 97 nổ trước. Tia sang phải tới 99 sau 33 ms, chồng thân máy 480 px².
        b.mau = b.mau._replace(tia=(Tia(7, 6, 0.48, 0, 0), Tia(8, 6, 0.64, 1, 2)))
        q, s = tiep(n, b, tam, s, [0.08], {"nhot": 0})
        b.mau = b.mau._replace(tia=b.mau.tia + (Tia(9, 6, 0.64, 1, 2),))
        q, s = tiep(n, b, tam, s, [0.033, 0.1, 0.2, 0.2], {"nhot": 1}); r = ten(sk, "pro_mon_kq")
        return (not bam and len(x) == 1 and x[0]["n"] == 3 and x[0]["mon"] == "remote" and not x[0]["bam"] and x[0]["ly_do"] == "p_thap" and id_ in x[0]["P"] and x[0]["nhanh"] and len(r) == 1 and r[0]["kq"].get(id_) == "nhot" and r[0]["trung"] == 1 and id_ in r[0]["P"]), bam, x, r
    xem("trúng: 3 nhịp xét liên tiếp cùng đòn (không bấm vì P thấp) gộp MỘT dòng pro_xet_mon có P + nhánh lớn nhất + lý do; cú đã bấm thì sau lúc nổ ghi pro_mon_kq kết quả thật từng địch", ghi_lai)

    # Sau lô 15–16. Dùng tâm và thân tia thật trong mẫu, độc lập với P dự báo.
    import nua_o
    from kieu import Tia
    def cong_tia():
        tr = ttm.TinhTrung(doc_tsp()); tia = {97: 1.0, 112: 1.0, 113: 1.0}
        def thu(lich, chay=None, cam=None):
            return tr._du(315, 270, 333, 0.9, lich, lambda j: True, chay or {}, cam or set())
        dt = nua_o.chong(315, 270, tia); d = thu(tia); a = {97: 1.0, 113: 1.0}
        return (dt == 414 and d is not None and d < 0.1 and thu(a) is None
                and thu(a, {112: 1.2}) is not None and thu(a, {112: 1.1}) is None
                and thu(a, cam={112: [1.03]}) is not None and thu(a, cam={112: [2.0]}) is None
                and thu({96: 1.0, 98: 1.066}, {97: 1.15, 112: 1.15, 113: 1.15}) is not None), dt, d
    xem("3A sửa · Thân (315,270) trên 97/112/113 chồng 414 px², xét cả giờ cháy và giờ tắt", cong_tia)

    def tong_nhanh():
        tr = ttm.TinhTrung(doc_tsp())
        ds = tr._nhanh(dict(x=300, y=260, h=0), 88, set(), lambda j: True)
        p = sum(z[0] for z in ds)
        return abs(p - 1.0) < 1e-12 and len(ds) > 1 and all(z[0] > 0 for z in ds), p
    xem("3A sửa · Tâm 97 chạy phải 88 px, tổng nhánh bằng một", tong_nhanh)

    def nhan_dinh(x2, y2, bien_co, som=False, lay=False):
        n, b, tam, q, s, sk = ban([(8, 6)])
        i = b.may[0].id; t = n.now
        n.mon._kq_mo("dinh", t, i0, (), ttm.KQ("pin", {i: 0.8}, 0.8, True, "", {}, None))
        for dt in (0.04, 0.08, 0.13, 0.55):
            # Hình vẫn ở 98. Máy chủ có thể ở chỗ khác.
            b.may = (b.may[0]._replace(x2=x2, y2=y2, **{bien_co: int(som or dt >= 0.13)}),)
            if dt >= 0.08:
                b.tia = (Tia(7, 6, 0.48, 0, 0), Tia(8, 6, 0.64, 1, 2), Tia(4, 1, 0.48, 0, 0))
                if lay: b.tia += (Tia(8, 6, 0.48, 0, 0), Tia(8, 7, 0.64, 1, 3))
            n.mon._kq_nhip(t + dt)
        z = ten(sk, "pro_mon_kq")[0]
        return z["kq"].get(i), z["trung"], z["no_sau"], z.get("nguon"), i in z.get("trong_vung", ())

    def khien_som():
        a = nhan_dinh(340, 260, "khien", True); b = nhan_dinh(340, 260, "khien")
        return a[:3] == ("gap_khien", 0, 0.08) and b[:3] == ("mat_khien", 1, 0.08), a, b
    xem("3A sửa · Khiên bật trước nổ là gap_khien, sau nổ trên tia mới là mat_khien", khien_som)

    def nhot_khac():
        a = nhan_dinh(180, 60, "nhot"); b = nhan_dinh(340, 260, "nhot", True)
        return a[1] == b[1] == 0 and not a[4] and a[3] == [97], a, b
    xem("3A sửa · Không nhận nhốt do bom ô 19 hay nhốt trước lúc nổ dù hình máy nằm ở 98", nhot_khac)

    def nhot_lay():
        a = nhan_dinh(340, 300, "nhot", lay=True)
        return a == ("nhot", 1, 0.08, [97, 98], True), a
    xem("3A sửa · Nhận nhốt ở ô 113 do đúng tâm 98 nổ lây, bỏ tâm 19", nhot_lay)

    def khong_tam():
        n, b, tam, q, s, sk = ban([(9, 6)])
        i = b.may[0].id
        n.mon._kq_mo("dinh", n.now, i0, (), ttm.KQ("pin", {i: 0.4}, 0.4, False, "p_thap", {}, None))
        tiep(n, b, tam, s, [0.05, 0.1, 0.2, 0.2, 0.1], {"nhot": 1})
        z = ten(sk, "pro_mon_kq")
        return len(z) == 1 and not z[0]["no"] and not z[0]["trung"] and i in z[0]["P"], z
    xem("3A sửa · Không thấy tâm Đinh thì không lấy nhốt sau 50 ms làm nhãn trúng", khong_tam)

    def moc_nhot():
        def thu(san):
            n, b, tam, q, s, sk = ban([(8, 6)])
            i = b.may[0].id
            if san: q, s = tiep(n, b, tam, s, [0.01], {"nhot": 1})
            n.mon._kq_mo("dinh", n.now, i0, (), ttm.KQ("pin", {i: 0.8}, 0.8, True, "", {}, None))
            tiep(n, b, tam, s, [0.05, 0.2, 0.2], {"nhot": 1})
            z = ten(sk, "pro_mon_kq")[0]
            return z["kq"][i], z["trung"]
        a, b, c = thu(True), thu(False), nhan_dinh(340, 260, "nhot", True)[:2]
        return (a, b, c) == (("dang_nhot", 0), ("nhot_khong_ro", 0), ("nhot_truoc_no", 0)), a, b, c
    xem("3A sửa · Tách nhốt sẵn, nhốt sau bấm thiếu tâm và nhốt trước nổ", moc_nhot)

    def ghi_cao():
        n, b, tam, q, s, sk = ban([(8, 6)])
        for p, ly_do in ((0.91, "cua_bac"), (0.2, "p_thap")):
            n.mon._ghi_xet("dart", 97, ttm.KQ("dart", {}, p, p >= 0.7, "", {}, None), ly_do)
            n.now += 0.02
        n.mon._xa_xet("dart"); z = ten(sk, "pro_xet_mon")
        return len(z) == 1 and z[0]["ly_do"] == "p_thap" and z[0].get("ly_do_cao") == "cua_bac", z
    xem("3A sửa · Giữ lý do cuối và lý do tại đỉnh P của nhóm", ghi_cao)

    def dat_pin():
        n, b, tam, q, s, sk = ban([(8, 6)])
        n.mon.buoc = "dinh"; n.mon.t = n.now; n.mon.o = i0
        n.mon.khi.dat_dinh = lambda dg: True; n.cua.duyet_dinh = lambda *a: True
        n.mon._dinh(300, 260, i0, 3, 3.0, True)
        z = ten(sk, "pro_dinh_dat")
        return n.bam == ["pin"] and len(z) == 1 and "tong" in z[0] and not ten(sk, "pro_mon"), n.bam, z
    xem("3A sửa · Đặt Đinh đã ghi P dù chưa Space", dat_pin)

    def cho_ra():
        n, b, tam, q, s, sk = ban([(8, 6)])
        vung = n.td.vung_no([i0], n.now + 0.3, n.suc)[0]
        ra = n.mon._ra(i0, vung, 300, 260)
        n.mon.khi.duoc = lambda *a: True
        xet = n.mon._xet; moc = []
        def do(mon, o, t_no, *a):
            moc.append(t_no - n.now - n.mon.tr.c["tre"]["kich_muon"])
            return xet(mon, o, t_no, *a)
        n.mon._xet = do
        bam = thu_kip(n, b, i0)
        return bam and moc and n.mon.ts["kich_sau_dat"] <= moc[0] < ra and abs(moc[0] * n.san.v - 46.2) < 0.01, ra, moc
    xem("3A sửa · Giờ kích dùng cho P tính tới mép thân và tôn trọng mốc 120 ms", cho_ra)
    return ok


def kiem_cum():
    """BƯỚC 3 GÓI B (21/12/2026): bộ lập đòn "cụm + kíp" (lap_don.py: kíp vào cụm đang nằm + giữ lúc kích, chọn món theo P, ném cụm có bom địch, hụt chắc thì bồi).
    Ca nào cũng phải SAI trên bản gốc cf33657 (chưa có MonDanh.ld / lap_don.py)"""
    import contextlib, io, importlib
    ttm = importlib.import_module("tinh_trung"); ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); T = "###############"; CT = ("kip_cum", "chon_p", "tieu_cum", "keo_kich", "boi")
    NGO = [T] * 3 + ["#......########", "#......########", "#.....M.....###", "#......########", "#......########"] + [T] * 5; ig = 5 * COT + 6      # phòng 6 x 5 bên trái, hành lang cụt hàng 5 bên phải; mình ở cửa hành lang (6, 5)
    NGO2 = NGO[:4] + ["#....M.########", "#...........###"] + NGO[6:]; i2 = 4 * COT + 5      # mình ở (5, 4): ngoài mọi tia của cụm cột 6 + hàng 5
    CUM = [(6, 3, 0.5, 5), (6, 7, 0.5, 5)]                                    # 2 quả thường trên cột 6, còn ~2,4 s: một quả nổ ở (6, 5) kéo cả hai
    ten = lambda sk, t: [k for a, k in sk if a == t]
    def xem(ten_, ham):
        nonlocal ok
        try: dung, *ct = ham()
        except Exception as e:
            import traceback; dung, ct = False, [repr(e), traceback.format_exc()[-700:]]
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten_, *(() if dung else ct))
    def tiep(n, ban_, tam, s, dts, may0):
        q = None
        for dt in dts:
            t = s["t"] + dt; ng = [dict(x) for x in s["nguoi"]]; ng[1].update(may0); s = {**s, "t": t, "gio": s["gio"] + dt, "nguoi": ng}
            m = ban_.mau._replace(t=t, gio=s["gio"], nguoi=tuple(x._replace(**{k: v for k, v in may0.items() if k in x._fields}) if k1 == 1 else x for k1, x in enumerate(ban_.mau.nguoi)))
            with im(): sks = ban_.cap_nhat(m); tam.cap_nhat(ban_, sks); q = n.quyet(ban_, tam, s, sks, None)
        return q, s
    def ban(may, hang, bong=(), may0=None, **cum):
        with im(): n, b, tam, q, s, sk = ban_tay(hang, bong=bong, suc=5, so_bong=9, toc=10, may=may)
        n.o_do, n.tui = ["dart", "remote", "pin"], {"dart": 3, "remote": 3, "pin": 3}; ld = n.mon.ld; ld.c.update({k: False for k in CT}); ld.c.update(cum_bom_dich=True, giu_kich=0.45); ld.c.update(cum); ld.bat = any(ld.c[k] for k in CT)      # ca viết trước 21/12 19:00 kiểm luật cũ (tính bom địch, có giữ); ca của luật mới tự truyền False / 0
        if cum.get("tieu_cum"): n.mon.ts["nem_bom_dich"] = True  # riêng ca nem_dich cũ
        q, s = tiep(n, b, tam, s, [0.01], {"ma": "N01", "toc": 10, **(may0 or {})}); n.mon._dd = None; del sk[:]; n.bam = []; return n, b, tam, q, s, sk
    def thu(n, b, i, luot=2):
        """1 nhịp mở đòn tại ô i (lượt xoay của Bóng điều khiển), các cửa an toàn của mình coi như cho"""
        n.cua.duyet_no = lambda *a, **k: True; n.cua.duyet_don = lambda *a, **k: (True, "", 0.1); n._con_thoat = lambda *a, **k: True; n.bam = []; n.mon.luot = luot; n.mon.t_mon = {}; n.mon.kip = None
        with im(): return n.mon.nhip(b.minh.x, b.minh.y, None, i, 5, 0)

    def dat_cum():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO, CUM, kip_cum=True); id_ = s["nguoi"][1]["id"]; n.mon.khi.duoc = lambda *a, **k: False      # công thức cũ KHÔNG chịu đặt
        r = thu(n, b, ig); z = ten(sk, "pro_cum_kip"); kip = n.mon.kip; bam = list(n.bam)
        n2, b2, tam2, q2, s2, sk2 = ban([(9, 5)], NGO, CUM); n2.mon.khi.duoc = lambda *a, **k: False; r2 = thu(n2, b2, ig)      # tắt công tắc: cách cũ không đặt
        return (r == (False, "bam_kip") and bam == ["remote"] and len(z) == 1 and z[0]["n_cum"] == 2 and z[0]["kho_ra"].get(id_, 0) >= 2 and z[0]["P_may"].get(id_, 0) >= 0.7 and kip and kip["lap"] == "cum" and kip["cum"] == 2
                and r2 is None and not n2.bam), r, bam, z, kip, r2
    xem("cụm: 2 quả thường + địch trong hành lang cụt + có Bóng điều khiển -> ĐẶT kíp vào cụm theo luật cụm dù công thức cũ không chịu (pro_cum_kip: 2 quả, địch cần >= 2 ô mới ra); tắt kip_cum thì không đặt", dat_cum)

    def dat_khong():
        n, b, tam, q, s, sk = ban([(3, 5)], NGO, CUM, kip_cum=True); n.mon.khi.duoc = lambda *a, **k: False; r1 = thu(n, b, ig); b1 = list(n.bam)      # địch ở giữa phòng: bước 1 ô lên / xuống là ra khỏi tia hàng 5
        n2, b2, tam2, q2, s2, sk2 = ban([(9, 5)], NGO, CUM, {"khien": 1, "khien_ms": 2500}, kip_cum=True); n2.mon.khi.duoc = lambda *a, **k: False; r2 = thu(n2, b2, ig); b2_ = list(n2.bam)      # địch trong hốc nhưng đang khiên: P đặt = 0
        n3, b3, tam3, q3, s3, sk3 = ban([(9, 5)], NGO, (), kip_cum=True); n3.mon.khi.duoc = lambda *a, **k: False; r3 = thu(n3, b3, ig); b3_ = list(n3.bam)      # không có cụm: quả lẻ theo cách cũ (cũ nói không)
        n4, b4, tam4, q4, s4, sk4 = ban([(9, 5)], NGO, (), kip_cum=True); n4.mon.khi.duoc = lambda *a, **k: True; r4 = thu(n4, b4, ig); k4 = n4.mon.kip      # quả lẻ, cách cũ chịu: đặt như cũ, đánh dấu "le"
        return (not b1 and not b2_ and not b3_ and not (ten(sk, "pro_cum_kip") + ten(sk2, "pro_cum_kip") + ten(sk3, "pro_cum_kip") + ten(sk4, "pro_cum_kip"))
                and r4 == (False, "bam_kip") and k4["lap"] == "le" and not k4.get("cum")), r1, r2, r3, r4, k4
    xem("cụm: địch ở chỗ thoáng (1 ô là ra) / địch đang khiên (P đặt = 0) -> KHÔNG đặt theo luật cụm; không có cụm thì quả lẻ quyết định y như cách cũ và được đánh dấu \"le\"", dat_khong)

    def kich(day, co_cum=True, bong=CUM, may=(3, 4), **cum):
        """quả điều khiển (giả) đang nằm ở (6, 5), mình đứng ngoài tia ở (5, 4), cửa kích cho; máy mặc định ở (3, 4) NGOÀI vùng nổ; day = [(giây trôi thêm, P lúc kích: 1 = đạt, 0 = 0,2, số khác = P đó chưa đạt)] -> kết quả từng nhịp"""
        n, b, tam, q, s, sk = ban([may], NGO2, list(bong) + [(6, 5, 0.1, 5)], **cum); id_ = s["nguoi"][1]["id"]; ib = next(i for i, z in n.ban.bong.items() if z.o == (6, 5)); n.cua.xa = frozenset([ib]); n.cua.duyet_no = lambda *a, **k: True
        n.mon.kip = {"o": ig, "t": n.now - 0.3, "id": ib, "hien": n.now - 0.25, "bam": n.now - 0.3, "dg": None, "lap": "cum" if co_cum else "le", "P_luc_dat": 0.9, **({"cum": 2} if co_cum else {})}
        cao = ttm.KQ("remote", {id_: 0.9}, 0.9, True, "", {}, None); thap = cao._replace(P={id_: 0.2}, tong=0.2, dat=False, ly_do="p_thap"); ra = []
        for dt, p in day:
            n.now += dt; n.td.now = n.now; n.mon._xet_kich = lambda ids, kq=(cao if p == 1 else thap._replace(P={id_: p or 0.2}, tong=p or 0.2)): kq
            with im(): ra.append(n.mon.nhip(b.minh.x, b.minh.y, None, i2, 5, 0))
        return ra, ten(sk, "pro_cum_giu"), ten(sk, "pro_mon"), n.mon.kip
    G, K = (False, "giu_kip"), (True, "kich")
    def kich_dat():
        ra, g, mo, kip = kich([(0, 1)], kip_cum=True)
        return ra == [K] and not g and len(mo) == 1 and mo[0]["lap"] == "cum" and mo[0]["n_cum"] == 2 and mo[0]["giu"] == 0.0 and mo[0]["P_luc_dat"] == 0.9 and mo[0]["P_tong"] == 0.9, ra, g, mo
    xem("cụm: tới lúc kích mà P kích đạt -> kích NGAY cả cụm; pro_mon ghi lap = cum, số quả, P lúc đặt, P lúc kích, quãng giữ 0", kich_dat)

    def kich_giu():
        ra, g, mo, kip = kich([(0, 0), (0.2, 0), (0.3, 0)], kip_cum=True); ra2, g2, mo2, kip2 = kich([(0, 0), (0.2, 1)], kip_cum=True)
        return (ra == [G, G, K] and len(g) == 1 and g[0]["kq_giu"] == "het_gio" and abs(g[0]["giu"] - 0.5) < 0.01 and abs(mo[0]["giu"] - 0.5) < 0.01 and mo[0]["P_tong"] == 0.2
                and ra2 == [G, K] and g2[0]["kq_giu"] == "dat" and abs(mo2[0]["giu"] - 0.2) < 0.01 and mo2[0]["P_tong"] == 0.9), ra, g, mo, ra2, g2, mo2
    xem("cụm: P lúc kích tụt -> GIỮ quả; hết quãng giữ 0,45 s thì kích như cũ (không kẹt Space); đang giữ mà P đạt thì kích ngay", kich_giu)

    def kich_khong_giu():
        ra, g, mo, kip = kich([(0, 0)], co_cum=False, kip_cum=True)                      # quả lẻ: như cũ
        ra2, g2, mo2, kip2 = kich([(0, 0)], bong=[(6, 3, 2.6, 5), (6, 7, 2.6, 5)], kip_cum=True)      # cụm còn ~0,37 s là tự nổ: không còn giờ để giữ
        ra3, g3, mo3, kip3 = kich([(0, 0)], may=(9, 5), kip_cum=True, giu_trong=True); ra4 = kich([(0, 0)], may=(9, 5), kip_cum=True, giu_trong=False)[0]      # máy không khiên đang đứng TRÊN vùng: giữ chỉ làm nó thoát chắc -> kích ngay
        ra5, g5, mo5, kip5 = kich([(0, 0.5)], kip_cum=True, giu_duoi=0.3); ra6 = kich([(0, 0.5)], kip_cum=True, giu_duoi=None)[0]      # giu_duoi 0,3: P kích 0,5 (chưa đạt ngưỡng bấm) vẫn kích ngay; chỉ giữ khi P < 0,3
        return (ra == [K] and mo[0]["lap"] == "le" and ra2 == [K] and kip2["giu_xong"] == "cum_sap_no" and not g and not g2 and ra3 == [K] and kip3["giu_xong"] == "dich_tren_vung" and ra4 == [G]
                and ra5 == [K] and kip5["giu_xong"] == "dat" and ra6 == [G]), ra, mo, ra2, kip2, ra3, kip3, ra4, ra5, ra6
    xem("cụm: KHÔNG giữ khi: quả lẻ không có cụm / cụm sắp tự nổ (< 0,45 s) / có máy không khiên đang đứng trên vùng (giu_trong) / P kích từ giu_duoi trở lên; các trường hợp đó kích ngay như cũ", kich_khong_giu)

    def chon(p_pin, giet=False, luot_duoc=True, **cum):
        n, b, tam, q, s, sk = ban([(9, 5)], NGO, (), **cum); id_ = s["nguoi"][1]["id"]; n.mon.tr.c["chi_ghi"] = []
        if giet: n.dich_tt[id_]["cuu"] = 9; n.mon._dd = None
        kqr = ttm.KQ("remote", {id_: 0.75}, 0.75, True, "", {}, None); kqp = ttm.KQ("pin", {id_: p_pin}, p_pin, True, "", {}, None)
        n.mon.tr.tinh = lambda *a, **k: kqr; n.mon.ld._p_nhe = lambda mon: kqp if mon == "pin" else None; n.mon.mo_luot = lambda i0, suat: luot_duoc; n._sat_noi = lambda: False
        r = thu(n, b, ig); return r, list(n.bam), ten(sk, "pro_cum_chon")
    def chon_p():
        L, R = (False, "mo_dinh_luot"), (False, "bam_kip")
        B = dict(chon_p=True, he_p_dat=1.0); a = chon(0.9, **B); c = chon(0.5, **B); d = chon(0.8, **B); e = chon(0.8, True, **B); f = chon(0.9, luot_duoc=False, **B); g = chon(0.9, he_p_dat=1.0)
        hs = chon(0.65, chon_p=True, he_p_dat=0.7)                           # P lúc đặt của Bóng điều khiển bị nhân 0,7 khi so: 0,75 x 0,7 = 0,525 < 0,65 - 0,1 -> Đinh trước
        n, b, tam, q, s, sk = ban([(9, 5)], NGO, (), chon_p=True); n._sat_noi = lambda: False; n.mon.ld.a = (b.minh.x, b.minh.y, None, ig, 5, 0.0, True); that = n.mon.ld._p_nhe("pin"); tieu = n.mon.ld._p_nhe("dart")      # P thật của món khác
        return (a[0] == L and a[1] == [] and a[2] and a[2][0]["hon"] == "pin" and a[2][0]["mon"] == "remote" and a[2][0]["bam"] and c[0] == R and c[1] == ["remote"] and not c[2] and d[0] == R and e[0] == L and e[2][0]["giet"]
                and f[0] == R and f[1] == ["remote"] and f[2] and not f[2][0]["bam"] and g[0] == R and not g[2] and hs[0] == L and that is not None and that.dat and tieu is None), a, c, d, e, f, g, hs, that, tieu
    xem("chọn món: Bóng điều khiển tới lượt (P 0,75) mà Đinh P 0,9 -> mở Đinh trước; Đinh P thấp hơn thì bấm Bóng điều khiển; ngang nhau: đòn giết lấy Đinh, đòn bào giữ món tới lượt; Đinh bị cửa bác thì vẫn bấm Bóng điều khiển; tắt chon_p: như cũ", chon_p)

    def boi(p_tui, chay=True, nhan=None, khien=False, trong=False, **cum):
        """vừa ném Phi tiêu vào ô (8, 5) 0,15 s trước, máy trong hành lang (được nhắm P 0,8) không dính; tia còn cháy ở (7, 5) nên túi của nó là 4 ô; mới đánh 0,3 s trước (chưa đủ cach_don)"""
        n, b, tam, q, s, sk = ban([(9, 5)], NGO, (), {"khien": 1, "khien_ms": 2500} if khien else None, **cum); id_ = s["nguoi"][1]["id"]; n.mon.tr.c["chi_ghi"] = []; now = n.now
        n.mon._kq_mo("nem", now - 0.3, 5 * COT + 8, (), ttm.KQ("dart", {id_: 0.8}, 0.8, True, "", {}, None)); z = n.mon.cho_kq[-1]; z["t_no"] = now - 0.15; z["nguon"] = {5 * COT + 8}; z["kq"].pop(id_, None)
        if nhan: z["kq"][id_] = nhan
        if trong: z["trong"].add(id_)
        if chay: n.td.chay[5 * COT + 7] = now + 0.6
        n.mon.t_danh = now - 0.3; hc = n.mon.hut_chac(z, 0.5, bool(n.mon.ld.c.get("boi_chat")))
        if n.mon.ld.c["boi"]: n.mon.ld.soat_hut(now)
        kq = ttm.KQ("remote", {"khac": 0.9, id_: p_tui}, 0.95, True, "", {}, None); n.mon.tr.tinh = lambda *a, **k: kq
        r = thu(n, b, ig); return r, list(n.bam), ten(sk, "pro_boi_mo"), ten(sk, "pro_boi"), hc, id_
    def boi_bam():
        r, bam, mo, bo, hc, id_ = boi(0.9, boi=True, boi_chat=False); r0, bam0, mo0, bo0, hc0, _ = boi(0.9, boi_chat=False)
        r1, bam1, mo1, bo1, hc1, _ = boi(0.9, trong=True, boi=True, boi_chat=True); r2, bam2, mo2, bo2, hc2, _ = boi(0.9, boi=True, boi_chat=True)      # luật chặt: chỉ máy từng nằm trên tia sống của đòn
        return (r == (False, "bam_kip") and bam == ["remote"] and len(mo) == 1 and mo[0]["tui"] == {id_: 4} and mo[0]["kieu"] == "nem" and len(bo) == 1 and bo[0]["mon"] == "remote" and abs(bo[0]["sau"] - 0.15) < 0.01 and hc == [id_]
                and r0 is None and not bam0 and not mo0 and bam1 == ["remote"] and mo1 and mo1[0]["trong_vung"] == [id_] and not bam2 and not mo2 and hc2 == []), r, bam, mo, bo, hc, r0, bam0, bam1, mo1, bam2, mo2
    xem("bồi: đòn HỤT CHẮC, máy hụt ở túi 4 ô cạnh tia còn cháy, Bóng điều khiển P 0,9 cho chính máy đó -> bấm ngay dù mới đánh 0,3 s trước (chưa đủ cach_don 3 s); tắt boi thì không bấm; boi_chat: chỉ nhận máy từng nằm trên tia sống của đòn", boi_bam)

    def boi_khong():
        L = dict(boi=True, boi_chat=False); a = boi(0.2, **L); c = boi(0.9, chay=False, **L); d = boi(0.9, nhan="gap_khien", **L); e = boi(0.9, khien=True, **L); f = boi(0.9, nhan="nhot_truoc_no", **L)
        return (a[0] is None and not a[1] and a[2] and not a[3] and not c[1] and not c[2] and not d[1] and not d[2] and d[4] == [] and not e[1] and not e[2] and e[4] == [] and not f[2] and f[4] == []), a[:4], c[:4], d[:5], e[:5], f[:5]
    xem("bồi: P bồi của máy hụt thấp (0,2, dù tổng P đạt nhờ máy khác) -> KHÔNG bấm; túi rộng hơn 4 ô / nhãn gap_khien / nhot_truoc_no / máy đang khiên -> không mở cửa sổ bồi (không phải hụt chắc)", boi_khong)

    def nem_dich():
        vg = importlib.import_module("vong")
        n, b, tam, q, s, sk = ban([(10, 5)], NGO, [(8, 5, 0.5, 5)], tieu_cum=True); ib = next(i for i, z in n.ban.bong.items() if z.o == (8, 5)); o = 5 * COT + 8; uv = {}
        n.mon.ld.nem_dich(None, [vg.Nem(ig, 0, o, 2, n.now + 0.05, 0.25, 0, -1, 2.0)], {o: ib}, uv); z = ten(sk, "pro_cum_nem")
        n2, b2, tam2, q2, s2, sk2 = ban([(3, 3)], NGO, [(8, 5, 0.5, 5)], tieu_cum=True); uv2 = {}; n2.mon.ld.nem_dich(None, [vg.Nem(ig, 0, o, 2, n2.now + 0.05, 0.25, 0, -1, 2.0)], {o: ib}, uv2)      # máy ở phòng bên, ngoài tia
        return (ig, ib) in uv and uv[ig, ib][0] >= 0.7 and uv[ig, ib][1] == 0 and len(z) == 1 and z[0]["d"] == 2 and not uv2, uv, z, uv2
    xem("ném cụm bom ĐỊCH: quả của địch cách 2 ô chặn luôn cửa hành lang cụt nó đang đứng -> chỗ ném được nhận vì P trúng đạt (pro_cum_nem); máy ngoài tia thì không", nem_dich)

    def ban_tieu(chu):
        trong = ["." * 15] * 6 + [".......M......."] + ["." * 15] * 6
        n, b, _, _, _, sk = ban([(13, 6)], trong, [(14, 6, 0.05, 9)])
        n.giu_h = 0
        n.s_tho["huong_nhan"] = VEC[0]
        n.td.bong[0][4] = chu
        n.mon._xet = lambda *a, **k: ttm.KQ("dart", {b.may[0].id: 0.95}, 0.95, True, "", {}, None)
        return n, b, sk

    def nem_chu(chu):
        n, b, sk = ban_tieu(chu)
        with im(): r = n.mon._nem(b.minh.x, b.minh.y, 0, 97)
        ok = (r == (False, "nem") and n.bam == ["dart"] and n.mon.cho_nem["id"] == n.td.bong[0][0]) if chu is True else (
            r is None and not n.bam and not n.mon.nl and not n.mon.cho_nem and not n.mon.cho_gui and not ten(sk, "pro_mon"))
        return ok, r, n.bam
    xem("Phi tiêu · P 0,95 nhưng bom địch thì không ném", lambda: nem_chu(False))
    xem("Phi tiêu · Đúng bom mình, P 0,95 và cửa cho thì ném", lambda: nem_chu(True))
    xem("Phi tiêu · Không rõ chủ thì không ném", lambda: nem_chu(None))

    def chen_qua():
        n, b, sk = ban_tieu(True)
        duyet = n.cua.duyet_no
        chen = []
        def sau_duyet(*a, **k):
            ok = duyet(*a, **k)
            if ok:
                chen.append(99)
                n.td.bong.append([321, 99, {99}, n.now + 2, False, 2])
            return ok
        n.cua.duyet_no = sau_duyet
        with im(): r = n.mon._nem(b.minh.x, b.minh.y, 0, 97)
        return (chen == [99] and r is None and not n.bam and not n.mon.cho_gui and not n.mon.cho_nem
                and "dart" not in n.mon.t_mon and "dart" not in n.mon.da_dung and not ten(sk, "pro_mon")), chen, r, n.bam
    xem("Phi tiêu · Đã duyệt bom mình 104, địch chen 99 trước lúc bấm thì huỷ và không tiêu món", chen_qua)

    def tieu_xoay():
        n, b, _ = ban_tieu(False)
        m = n.mon
        m.luot = 0
        mo = m._mo
        ds = []
        def thu_mo(loai, *a):
            ds.append(loai)
            if loai == 1: return mo(loai, *a)
        m._mo = thu_mo
        with im():
            for _ in range(3):
                n.now += 0.01
                m.nhip(b.minh.x, b.minh.y, 0, 97, 4, 0)
        return ds == [1, 2, 0] and not n.bam and not m.cho_nem, ds, n.bam
    xem("Phi tiêu · Cấm ném không giữ lượt, nhịp sau tới Đinh rồi Bóng điều khiển", tieu_xoay)

    def tieu_nho():
        n, b, _ = ban_tieu(False)
        m = n.mon
        m.ld.c["tieu_cum"] = True
        m.ld.a = (300, 260, 0, 97, 5, 0, True)
        ma = n.td.bong[0][0]
        n.luot = 3
        m._nem_uv = {(97, ma): (0.95, 0, n.now + 2)}
        ds = []
        m._cho_nem(n.kq, {}, ds)
        p = m.ld._p_nhe("dart")
        return not ds and m.huong_nem(97) is None and p is None, ds, p
    xem("Phi tiêu · Không đi theo chỗ ném cũ hay so P của bom địch dù bật tieu_cum", tieu_nho)

    def tieu_lech_chen():
        n, b, _ = ban_tieu(True)
        m = n.mon
        m.nl = dict(o=97, h=0, id=n.td.bong[0][0], t0=n.now, d=7, lx=0, ly=1, vt=None, mat=False, nhich=0)
        m._lech_duoc = lambda: True
        n.td.bong.append([321, 99, {99}, n.now + 2, False, 2])
        r = m._nl_nhip(300, 260, 0, 97)
        return m.nl is None and not n.bam and r is None, r
    xem("Phi tiêu · Đang chỉnh tư thế lệch thì địch chen vào, bỏ ngay", tieu_lech_chen)

    def tieu_lay():
        n, b, _ = ban_tieu(True)
        n.td.bong.append([322, 89, {88, 89}, n.now + 2, False, 1])
        with im(): r = n.mon._nem(b.minh.x, b.minh.y, 0, 97)
        z = n.mon.cho_nem
        return bool(r and z and z["id"] == n.td.bong[0][0] and 88 in z["vung"]), r, z
    xem("Phi tiêu · Cho ném bom mình 104 kéo nổ bom địch 89 ở hàng bên", tieu_lay)

    KEO = [T] * 4 + ["#.######.######", "#.....M......##"] + [T] * 7; ik = 5 * COT + 6      # hành lang 1 ô hàng 5 (cột 1-12), hai hốc trú ở (1, 4) và (8, 4); mình ở (6, 5) đang chạy sang phải, máy tốc 6 ở (3, 5) phía sau
    KEOJ = KEO[:5] + ["#......M.....##"] + KEO[6:]                            # như trên nhưng mình đã tới ô kế (7, 5)
    def keo_mo(hang=KEO, le_du=False, cua_ke=1.0, **cum):
        n, b, tam, q, s, sk = ban([(3, 5)], hang, (), {"toc": 6}, **cum); id_ = s["nguoi"][1]["id"]; cao = ttm.KQ("remote", {id_: 0.9}, 0.9, True, "", {}, None); thap = cao._replace(P={id_: 0.2}, tong=0.2, dat=False, ly_do="p_thap")
        n.mon.tr.tinh = lambda td, mon, cac_o, *a, **k: cao if len(cac_o) == 2 or le_du else thap      # cụm 2 quả thì P đạt; kíp một mình thì chưa (trừ khi le_du)
        n.cua.duyet_no = lambda *a, **k: True; n.cua.duyet_don = lambda *a, **k: (True, "", 0.1); n._con_thoat = lambda *a, **k: True; n._duyet_sau = lambda *a, **k: ""; n.cua.duyet_tai = lambda *a, **k: cua_ke
        n.bam = []; n.mon.luot = 2; n.mon.t_mon = {}; n.mon.kip = None; n.giu_h = 0
        with im(): r = n.mon.nhip(b.minh.x, b.minh.y, 0, ik, 5, 0)
        return r, list(n.bam), ten(sk, "pro_keo_mo"), n.mon.ld.keo, id_
    def keo_day():
        B = dict(kip_cum=True, keo_kich=True); r, bam, mo, keo, id_ = keo_mo(**B); r1 = keo_mo(KEO[:4] + ["#.#############"] + KEO[5:], **B)      # bỏ hốc (8, 4): lối ra của mình chỉ còn phía sau, qua chính ô vừa thả
        r2 = keo_mo(le_du=True, **B); r3 = keo_mo(cua_ke=-1.0, **B); r4 = keo_mo(kip_cum=True)      # kíp một mình đã đủ / cửa không duyệt quả kế / tắt keo_kich
        return (r == (True, "keo_kich") and not bam and len(mo) == 1 and mo[0]["o"] == ik and mo[0]["o_ke"] == ik + 1 and mo[0]["kho_ra"].get(id_, 0) >= 2 and keo and keo["j"] == ik + 1
                and all(z[0] != (True, "keo_kich") and not z[2] and z[3] is None for z in (r1, r2, r3, r4))), r, bam, mo, r1[:3], r2[:3], r3[:3], r4[:3]
    xem("kéo rồi kích: cụm 2 quả (quả thường ở ô đang đứng + kíp ở ô kế) phủ máy khó ra, P đạt, kíp một mình chưa đạt, lối ra phía trước -> thả quả đầu (pro_keo_mo); lối ra chỉ còn sau lưng (bị chính dãy bịt) / kíp một mình đã đủ / cửa không duyệt quả kế / tắt keo_kich -> KHÔNG mở", keo_day)

    def keo_chot(p, may=(3, 5), **cum):
        """đã thả quả đầu ở (6, 5), mình tới ô kế (7, 5): xét lại trước quả chót"""
        n, b, tam, q, s, sk = ban([may], KEOJ, [(6, 5, 0.1, 5)], {"toc": 6}, **cum); id_ = s["nguoi"][1]["id"]; kq = ttm.KQ("remote", {id_: p}, p, p >= 0.7, "" if p >= 0.7 else "p_thap", {}, None); n.mon.tr.tinh = lambda *a, **k: kq
        n.mon.ld.keo = {"o": ik, "j": ik + 1, "t": n.now - 0.12, "han": n.now + 0.4, "bo": False}; n.mon.khi.duoc = lambda *a, **k: True      # công thức cũ thì chịu đặt
        r = thu(n, b, ik + 1); return r, list(n.bam), ten(sk, "pro_cum_kip"), ten(sk, "pro_keo_bo"), n.mon.ld.keo
    def keo_bo():
        B = dict(kip_cum=True, keo_kich=True); a = keo_chot(0.9, **B); c = keo_chot(0.2, **B); d = keo_chot(0.9, (1, 4), **B)      # P còn đạt / P tụt (địch đổi nhánh) / địch đã ra hốc trú ngoài vùng
        return (a[0] == (False, "bam_kip") and a[1] == ["remote"] and a[2] and a[2][0]["keo"] and a[4] is None and not a[3] and c[0] is None and not c[1] and len(c[3]) == 1 and c[3][0]["ly_do"] == "p_thap"
                and d[0] is None and not d[1] and len(d[3]) == 1 and d[3][0]["ly_do"] == "dich_ra"), a[:4], c[:4], d[:4]
    xem("kéo rồi kích: tới ô kế mà P còn đạt -> đặt kíp (pro_cum_kip keo = true); địch đổi nhánh (P tụt) hoặc đã ra khỏi vùng -> BỎ quả chót, KHÔNG tiêu món dù công thức cũ chịu đặt (pro_keo_bo)", keo_bo)

    def tat_het():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO, CUM); n.mon.khi.duoc = lambda *a, **k: False; r1 = thu(n, b, ig); a = (r1, list(n.bam))      # cụm + hốc: cách cũ nói không -> không đặt
        ra, g, mo, kip = kich([(0, 0)])                                       # P kích thấp: kích ngay, không giữ, pro_mon không có khoá mới
        c = chon(0.9); d = boi(0.9)                                           # Đinh P cao hơn: vẫn bấm món tới lượt; hụt chắc: không bồi
        return (not n.mon.ld.bat and a == (None, []) and ra == [K] and not g and "lap" not in mo[0] and c[0] == (False, "bam_kip") and c[1] == ["remote"] and not c[2] and d[0] is None and not d[1] and not d[2]
                and not [x for x, _ in sk if x.startswith(("pro_cum", "pro_boi"))]), a, ra, mo, c, d[:4]
    xem("gói B: TẮT HẾT công tắc khối cum -> quyết định như bản gốc ở cả 4 cảnh (không đặt theo luật cụm, không giữ quả, không đổi món, không bồi), không sự kiện pro_cum* / pro_boi*", tat_het)

    def so_kim():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO)
        i = b.may[0].id
        n.dich_tt[i].update(nhot=n.now - 0.2, cuu=2)
        n.mon._kq_mo("dinh", n.now - 0.3, ig, (), ttm.KQ("pin", {i: 0.8}, 0.8, True, "", {}, None))
        z = n.mon.cho_kq[-1]
        z.update(t_no=n.now - 0.2, nguon={ig})
        n.mon.hut_chac(z)
        n._dich()
        giet = i in n.mon._doc_dich()[2]
        return giet and n.mon.tr.nguong("dart", giet) <= 0.653, giet, n.dich_tt[i]["cuu"]
    xem("3B sửa · Tắt hết, ghi hụt rồi thấy máy tự cứu lần 3 cùng nhịp vẫn qua ngưỡng 0,653", so_kim)

    def cum_som():
        ds = []
        for som in (0.125, 0.245, 0.8):
            n, b, tam, q, s, sk = ban([(3, 4)], NGO2, [(6, 5, 0.1, 5)], kip_cum=True)
            i = next(iter(b.bong))
            n.td.bong = [[i, 81, {36, 81, 126}, n.now + 60, True, 5],
                         [-2, 36, {36}, n.now + som, False, 2], [-3, 126, {126}, n.now + 2.675, False, 2]]
            n.mon.kip = {"cum": 2}
            n.mon._xet_kich = lambda ids: ttm.KQ("remote", {}, 0.2, False, "p_thap", {}, None)
            ds.append((n.mon.ld.giu([i]), n.mon.kip.get("giu_xong")))
        return ds == [(False, "cum_sap_no"), (False, "cum_sap_no"), (True, None)], ds
    xem("3B sửa · Kíp 81 kéo 36 và 126, kích ở 125 và 245 ms, vẫn giữ khi còn 800 ms", cum_som)

    def bong_ke():
        from types import SimpleNamespace
        n, b, tam, q, s, sk = ban([(9, 5)], NGO)
        def thu(cho, moi, minh, tre=0.085):
            c = n.cua; c.xoa_mon(); c.cho = [(o, n.now - 0.085, 5) for o in cho]
            c.tt.bong_minh = set(minh)
            ds = {j: SimpleNamespace(c=o % COT, r=o // COT, t_dau=n.now - 0.085 + tre, mat=False, id=j)
                  for j, o in enumerate(moi, 168)}
            c._doi_chieu(SimpleNamespace(bong=ds), n.now)
            return len(c.cho)
        ds = [thu([25], [26], [168]), thu([25], [26], []), thu([25], [26], [168], -0.01),
              thu([25, 27], [26], [168]), thu([25], [26, 24], [168, 169]), thu([25], [25, 26], [168, 169])]
        return ds == [0, 1, 1, 2, 1, 0], ds
    xem("3B sửa · Lệnh 25 khớp riêng bóng mình #168 ở 26, không lấy bóng máy, bóng cũ hoặc khớp mơ hồ", bong_ke)

    def doi_chieu_som():
        from types import SimpleNamespace
        n, _, _, _, _, _ = ban([(9, 5)], NGO)
        c = type(n.cua)(n.cua.so, n.cua.ts, n.cua.tsp, n.cua.tt)
        b = SimpleNamespace(id=168, c=11, r=1, t_dau=n.now, mat=False)
        def thu(minh):
            c.tt.bong_minh = {b.id} if minh else set()
            c.da_bam_space(25, n.now - 0.085, 5)
            c._doi_chieu(SimpleNamespace(bong={b.id: b}), n.now)
            return len(c.cho)
        dau = thu(False)
        c.xoa()
        co_chu = thu(True)
        # Trận mới trùng ID. Không được mượn tầm của trận cũ để nhận chủ.
        c.tam = SimpleNamespace(tam_cua=lambda i: SimpleNamespace(minh=True))
        c.xoa()
        doi_tran = thu(False)
        return (dau, co_chu, doi_tran) == (1, 0, 1), dau, co_chu, doi_tran
    xem("3B nối · Đối chiếu trước nhịp đầu và sau xoá chỉ nhận bóng kề đã biết chủ", doi_chieu_som)

    def hai_o():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO)
        c = n.cua; c.do_bom = lambda *a: (82, False)
        san = c._san; lich = c._lich; ds = []
        def theo(them, *a):
            ds.append(them[0][0])
            return lich(them, *a)
        def dung(*a):
            z = san(*a)
            if ds[-1] == 82: z.tim2 = lambda x, y: type("Bi", (), {"sach": {}})()
            return z
        c._lich, c._san = theo, dung
        ok, vi, _ = c.duyet_don(260, 220, None, 3)
        return not ok and ds == [81, 82] and vi == "o_ke_het_loi", ok, vi, ds
    xem("3B sửa · Thước ngờ ô 82, ô 81 sống nhưng 82 bí thì bác trước Space", hai_o)

    def hai_o_kip():
        n, b, _, _, _, _ = ban([(9, 5)], NGO)
        c = n.cua
        chinh, ke = object(), object()
        c.san_thu, c.thu_ke = chinh, [(82, ke, None)]
        n.td.dich = [{"x": 340, "y": 220}]
        n._o_thoat = lambda i, san, buoc, can: can if san is chinh else 0
        a = n._con_thoat(ig, 2)
        c.thu_ke = ()
        b = n._con_thoat(ig, 2)
        return not a and b, a, b
    xem("3B sửa · Kíp hỏi thẳng số ô thoát cũng phải xét cả ô kề", hai_o_kip)

    def rut_tiep():
        n, b, tam, q, s, sk = ban([(9, 5)], NGO)
        n._may_tai_cho = lambda *a: []
        n.san.khoang[ig] = [(n.now + 0.2, n.now + 1)]
        n.san.sach_tu[ig] = n.now + 1
        def thu(du, chan):
            n._loi_rut = (ig, 80)
            k = n.san.tim(260, 220, cam={80} if chan else ())
            k.du = lambda j: du if j == 82 else 0.05
            return n._rut_chac((1, "noi", 82, "", None), k)[2]
        ds = [thu(0.016, False), thu(0.016, True), thu(0.25, False)]
        return ds == [80, 82, 82], ds
    xem("3B sửa · Giữ lối rút nếu đảo chỉ dư 16 ms, đổi nếu bị chặn hoặc đường mới dư 250 ms", rut_tiep)

    def khoa_kieu():
        tat = []
        for z in (dat_cum, kich_giu, chon_p, boi_bam, nem_dich):
            for v in z()[1:]:
                for x in (v if isinstance(v, (list, tuple)) else ()):
                    if isinstance(x, dict) and ("gio" in x or "kq_giu" in x): tat.append(x)
        sai = [k for x in tat for k, v in x.items() if k == "vi" and not isinstance(v, str) or k in ("o", "n_cum", "d") and not isinstance(v, int) or k in ("gio", "sau", "giu", "P_tong", "P_luc_dat") and not isinstance(v, (int, float)) or k in ("P_may", "tui", "kho_ra") and not isinstance(v, dict)]
        return len(tat) >= 5 and not sai, len(tat), sai

    def du_tung_doan():
        tr = ttm.TinhTrung(doc_tsp())
        def thu(tia, khac):
            return tr._du(300, 260, 200, 0.0, tia, lambda j: j in (98, 99), {}, {98: [khac]})
        a = thu({97: 0.1, 98: 0.32}, 0.09)
        b = thu({97: 0.13}, 0.3)
        return a < 0 and b > 0, a, b
    xem("3B sửa · Qua 97→98→99, tia 98 tới 90 ms thì dính, tới 300 ms thì ra kịp", du_tung_doan)

    def nhan_cum(tam_dinh, nguon_khac):
        from kieu import Tia
        n, b, _, _, _, sk = ban([(7, 5)], NGO)
        i = b.may[0].id
        n.mon._kq_mo("dinh", n.now, ig, (), ttm.KQ("pin", {i: 0.8}, 0.8, True, "", {}, None))
        if tam_dinh: b.tia = (Tia(6, 5, 0.48, 0, 0), Tia(7, 5, 0.64, 1, 2))
        n.mon._kq_nhip(n.now + 0.08)
        if nguon_khac:
            b.tia += (Tia(7, 4, 0.48, 0, 0), Tia(7, 5, 0.64, 1, 3))
            b.may = (b.may[0]._replace(khien=1),)
        n.mon._kq_nhip(n.now + 0.18)
        b.tia = ()
        n.mon._kq_nhip(n.now + 0.55)
        z = ten(sk, "pro_mon_kq")[0]
        return z["no"], z["kq"][i], z["trung"], i in z.get("tranh_nguon", ()), i in z["hut_chac"]

    def khong_ro():
        a, b = nhan_cum(False, False), nhan_cum(True, False)
        return a == (False, "khong_ro", 0, False, False) and b == (True, "thoat", 0, False, True), a, b
    xem("3B sửa · Thiếu tâm Đinh không được ghi thoát, có tâm và đã ra mới nhận hụt", khong_ro)

    def tranh_nguon():
        a = nhan_cum(True, True)
        return a == (True, "khong_ro", 0, True, False), a
    xem("3B sửa · Hai tia độc lập cùng phủ đủ, không nhận bào khiên hay hụt chắc", tranh_nguon)

    def mat_id():
        from kieu import Tia
        def thu(tam):
            n, b, _, _, _, sk = ban([(9, 5)], NGO, [(8, 5, 0.5, 5)])
            i = b.may[0].id
            z = next(iter(b.bong.values()))
            n.mon._kq_mo("nem", n.now, 83, (z.id,), ttm.KQ("dart", {i: 0.8}, 0.8, True, "", {}, None))
            z.mat, z.t_mat = True, n.now + 0.08
            n.mon._kq_nhip(z.t_mat)
            if tam: b.tia = (Tia(8, 5, 0.48, 0, 0),)
            n.mon._kq_nhip(n.now + 0.09)
            b.tia = ()
            n.mon._kq_nhip(n.now + 1.25)
            q = ten(sk, "pro_mon_kq")[0]
            return q["no"], q["kq"][i], q["no_sau"]
        a, b = thu(False), thu(True)
        return a == (False, "khong_ro", None) and b == (True, "thoat", 0.09), a, b
    xem("3B sửa · Mất ID chưa đủ, có tâm sau 10 ms thì ghi theo giờ thấy tâm", mat_id)

    def kip_ngay():
        n, b, _, _, _, sk = ban([(3, 4)], NGO2, CUM + [(6, 5, 0.1, 5)], kip_cum=True, giu_kich=0, cum_bom_dich=False)
        for qua in n.td.bong: qua[4] = True
        ib = next(i for i, z in b.bong.items() if z.o == (6, 5))
        n.cua.xa = frozenset([ib])
        n.mon.kip = dict(o=ig, t=n.now, id=ib, hien=n.now, bam=n.now, dg=None, lap="cum", cum=2)
        n.mon._xet_kich = lambda ids: ttm.KQ("remote", {}, 0.0, False, "p_thap", {}, None)
        ra = []
        for dt, duyet in ((0.119, True), (0.125, False), (0.14, True)):
            n.now = n.td.now = n.mon.kip["bam"] + dt
            n.cua.duyet_no = lambda *a, **k: duyet
            with im(): ra.append(n.mon.nhip(b.minh.x, b.minh.y, None, i2, 5, 0))
        mo = ten(sk, "pro_mon")
        return (ra == [(False, "con_bong_dieu_khien")] * 2 + [K] and len(mo) == 1 and mo[0]["P_tong"] == 0
                and mo[0]["giu"] == 0 and mo[0]["dat_kich"] == 0.14 and not ten(sk, "pro_cum_giu")), ra, mo
    xem("Kíp · 119 ms chưa đủ, 125 ms cửa bác, 140 ms cửa cho thì kích ngay dù P = 0 và vẫn ghi P", kip_ngay)

    def kip_chu(chu, cu=False):
        n, b, _, _, _, sk = ban([(9, 5)], NGO, CUM, kip_cum=True, cum_bom_dich=False, giu_kich=0)
        for qua, minh in zip(n.td.bong, chu): qua[4] = minh
        n.mon.khi.duoc = lambda *a, **k: cu
        r = thu(n, b, ig)
        z = ten(sk, "pro_cum_kip")
        dem = sum(x is True for x in chu)
        if dem:
            dung = (r == (False, "bam_kip") and len(z) == 1 and z[0]["n_cum"] == dem and z[0]["cum_dich"] == 0
                    and ten(sk, "pro_kip_bam")[0]["cum"] == dem and n.mon.kip["cum"] == dem
                    and set(n.mon.kip["dg"][3]) == {qua[0] for qua in n.td.bong})
        elif cu:
            dung = r == (False, "bam_kip") and not z and n.mon.kip["lap"] == "le" and not n.mon.kip.get("cum")
        else:
            dung = r is None and not n.bam and not z
        return dung, r, z
    xem("Kíp · Chỉ có bom địch, cửa đặt lẻ bác thì không mở cụm", lambda: kip_chu((False, False)))
    xem("Kíp · Một bom mình và một bom địch chỉ đếm một, vẫn tính cả hai khi nổ lây", lambda: kip_chu((True, False)))
    xem("Kíp · Chưa rõ chủ không tính vào cụm", lambda: kip_chu((None, None)))
    xem("Kíp · Chỉ có bom địch, cửa đặt lẻ cho thì đặt lẻ", lambda: kip_chu((False, False), True))

    xem("gói B: sự kiện mới không dùng khoá \"vi\" / \"P\" / \"P_dat\" / \"cum\" / \"toi\" / \"dung\" khác kiểu với sự kiện cũ (P từng máy ở P_may, P lúc đặt ở P_luc_dat)", khoa_kieu)
    return ok


def kiem_kich_ra_bom():
    """Lô 20. Dựng từ ô và tuổi bóng, không cần bản ghi hay bộ gửi phím."""
    from kieu import Bong
    import contextlib, io

    def cap_nhat(n, dt, ds, kip, x, y):
        b, tam, s = n.ban, n.tam, n.s_tho
        nguoi = b.minh._replace(x=x, y=y, x2=x, y2=y)
        m = b.mau._replace(stt=b.mau.stt+1, t=b.mau.t+dt, gio=b.mau.gio+dt, bong=ds, nguoi=(nguoi,))
        sks = b.cap_nhat(m); tam.cap_nhat(b, sks)
        s["nguoi"][0].update(x=x, y=y, x2=x, y2=y)
        s.update(t=m.t, gio=m.gio, bong=ds, tho={"bong": [bytes(0x5c) + bytes([z.id == kip]) for z in ds]})
        n.now = m.t; n.tt.cap_nhat(s, b, sks, tam)
        n.san = n.cua.moi_nhip(b, tam, m.t)

    def bi_o_46():
        # 013149 giây 29,758. ID 77..87 lần lượt là 1..11 trên bàn tay.
        hang = ["xxx............", "x#..xx.......#.", "x..x...........", ".M...xx........",
                "x..xxxx........", ".....x.........", "....xx###......", "...............",
                ".....x.........", "...............", "...............", ".#...........#.", "..............."]
        ds = [(38, 2.335, 8), (151, 2.135, 2), (22, 2.077, 8), (36, 1.878, 8), (107, 1.508, 3),
              (123, 1.011, 3), (79, .585, 8), (139, .553, 3), (78, .427, 8), (77, .319, 8), (62, .159, 8)]
        n, b, _, _, _, sk = ban_tay(hang, bong=[(*o_(o), tuoi, suc) for o, tuoi, suc in ds],
                                    suc=8, so_bong=9, toc=9, lech=(5.5, 12.1))
        c = n.cua; t = n.now; x, y = b.minh.x, b.minh.y
        c.xa = frozenset({11}); c.giu = n.giu_h = 3
        n.t_space = t - .366  # Space đặt #86 lúc 29,39. Bỏ giờ Space do bàn dựng tự chọn.
        n.mon.kip = dict(id=11, o=62, t=t-.223, hien=t-.159, bam=t-.223, dg=None)
        kich = {11: (t+.06, t+.2)}
        chi_kich = c.duyet_no(x, y, 3, kich, .12)
        # Mẫu sau khi #88 đã hiện. Lịch cũ vẫn coi #87 sắp nổ.
        c.now = t + .073
        try:
            bi = not c._san(*c._lich([(46, t, 8)], kich)).tim2(55.1, 140).sach
            ra = c._san(*c._lich([(46, t, 8)])).tim2(55.1, 140).duong(90)
        finally: c.now = t
        bam = n.mon.nhip(x, y, 3, 46, 2, 0)[0]
        if bam:
            # Vòng 2 cho kích khi từng nhánh còn lối. Nhận #88 phải cứu ngay mẫu đầu.
            n.tam.tam_cua(11).minh = True
            cap_nhat(n, .073, b.mau.bong + (Bong(12, 1, 3, 1, 0, 8, "B"),), 11, 55.1, 140)
            loi = n.san.tim2(55.1, 140).duong(90)
            nhan = [v["id_bom"] for k, v in sk if k == "pro_kich_ra_bom"]
            return bool(chi_kich and bi and ra and loi and nhan == [12] and 11 in c.xa
                        and 11 not in c.dang_no and 12 in c.lich.du_bao), loi, nhan, c.dang_no
        return chi_kich and bi and ra and not bam and not c.dang_no, chi_kich, bi, bool(ra), bam

    def loi_rieng():
        # Sàn 63–65, 79, 80. Kích kíp 79 thì trú ở 63. Bom thường ở 63 thì phải rời chỗ.
        n, *_ = ban_tay(kc.ve("M..", "#.."), suc=4, so_bong=6, toc=9)
        kip = Bong(87, 4, 5, 0, 0, 4, "B")
        cap_nhat(n, .01, (kip,), 87, 140, 180)
        n.mon.kip["bam"] = n.now - .25; n.t_space = n.now - 2
        n.cua.giu = n.giu_h = 1
        kq = n.mon.nhip(140, 180, 1, 63, 5, 0)
        return kq == (True, "kich") and 87 in n.cua.dang_no, kq, n.cua.vi_no

    def tranh_id(ca):
        hang = ["..............."] * 6 + [".......M......."] + ["..............."] * 6
        n, b, _, _, _, sk = ban_tay(hang, suc=4, so_bong=6, toc=9)
        c = n.cua; kip = Bong(87, 3, 3, 0, 0, 4, "B")
        cap_nhat(n, .01, (kip,), 87, 300, 260)
        n.mon.kip["bam"] = n.now - .25; n.t_space = n.now - 2
        if ca in ("ke", "trung"): c.da_bam_space(82 if ca == "ke" else 97, n.now - .415, 4)
        if not n.mon.nhip(300, 260, None, 97, 5, 0)[0]: return False, "chưa kích"
        n.tt.t_nhay = n.now
        x = 420 if ca == "khac_o" else 300
        if ca in ("bam_lai", "khac_o"):
            cap_nhat(n, .36, (kip,), 87, x, 260)
            if not n.mon.nhip(x, 260, None, o_cua(x, 260), 5, 0)[0]: return False, "chưa kích lại"
        lich = c.dang_no[87]
        ds = (kip, Bong(88, 7, 6, 1, 0, 4, "B"))
        if ca == "hai_bom": ds += (Bong(89, 8, 6, 0, 0, 4, "B"),)
        cap_nhat(n, .065, ds, 87, x, 260)
        cap_nhat(n, .01, ds[:2], 87, x, 260)
        mo = [v["lan"] for k, v in sk if k == "pro_kich_mo_ho"]
        chac = [v["lan"] for k, v in sk if k == "pro_kich_ra_bom"]
        dung = c.dang_no.get(87) == lich and 88 in c.lich.du_bao and 97 in n.san.bong
        if ca == "khac_o": dung &= chac == [1] and not mo
        else: dung &= not chac and mo == ([1, 2] if ca == "bam_lai" else [1])
        return dung, ca, mo, chac, c.dang_no

    def chan_duoi():
        # Hình ở 63, y+4 đã sang 78. Bom ở 63 còn lối rẽ. Bom tại 78 bịt cửa duy nhất.
        n, b, *_ = ban_tay(kc.ve("M##", "..#", "###", "..#"), bong=[(4, 7, 1.4, 3)],
                          suc=4, toc=9, so_bong=6, lech=(0, 17))
        c = n.cua; t = n.now; x, y = b.minh.x, b.minh.y
        c.xa = frozenset({1}); c.het_khien = t + 1.4
        n.t_space = t - 2
        n.mon.kip = dict(o=109, id=1, t=t-1.5, hien=t-1.4, bam=t-1.5, dg=None)
        def con_loi(o): return bool(c._san(*c._lich([(o, t, 4)])).tim2(x, y).sach)
        tren, duoi = con_loi(63), con_loi(78)
        thuong = n.mon.nhip(x, y, None, 63, 5, 0)[0]
        lech = n.mon._kich_lech(x, y, 63, None)
        return tren and not duoi and not thuong and lech is None, tren, duoi, thuong, lech

    def nhan_bom():
        hang = ["..............."] * 6 + [".......M......."] + ["..............."] * 6
        n, b, tam, _, s, sk = ban_tay(hang, suc=4, so_bong=6, toc=9)
        def mau(dt, ds):
            m = b.mau._replace(stt=b.mau.stt+1, t=b.mau.t+dt, gio=b.mau.gio+dt, bong=ds)
            sks = b.cap_nhat(m); tam.cap_nhat(b, sks)
            s.update(t=m.t, gio=m.gio, bong=ds, tho={"bong": [bytes(0x5c) + bytes([z.id == 87]) for z in ds]})
            n.s_tho = s; n.now = m.t; n.tt.cap_nhat(s, b, sks, tam)
            n.san = n.cua.moi_nhip(b, tam, m.t)
        kip = Bong(87, 3, 3, 0, 0, 4, "B")
        mau(.01, (kip,)); mau(.2, (kip,))
        n.t_space = n.now - 1
        n.mon.kip["bam"] = n.now - .26
        bam = n.mon.nhip(300, 260, None, 97, 5, 0)[0]
        may = Bong(89, 8, 6, 0, 0, 3, "")
        mau(.03, (kip, may))
        dung = 87 in n.cua.dang_no and not any(k == "pro_kich_ra_bom" for k, z in sk)
        ds = (kip, may, Bong(88, 7, 6, 1, 0, 4, "B"))
        mau(.035, ds)
        dung &= (87 in n.cua.xa and 87 not in n.cua.dang_no and 97 in n.san.bong
                 and 88 in n.cua.lich.du_bao and bool(n.san.tim2(300, 260).sach))
        mau(.01, ds)
        kq = [(v["id_kip"], v["id_bom"], v["o_bom"]) for k, v in sk if k == "pro_kich_ra_bom"]
        return bam and dung and kq == [(87, 88, 97)], bam, dung, kq

    ok = True
    for ten, ham in (("013149 · Không tự chặn ở 46, nếu kích ra #88 phải nhận ngay và thoát tới 90", bi_o_46),
                     ("Space kích · Kíp 79, hai khả năng có lối riêng thì kích ngay ở 63", loi_rieng),
                     ("Space kích · Lệnh thường trễ 480 ms ở ô kề tranh ID", lambda: tranh_id("ke")),
                     ("Space kích · Lệnh thường trùng ô tranh ID", lambda: tranh_id("trung")),
                     ("Space kích · Hai bom cùng khớp, một quả mất vẫn không được nhận nhầm", lambda: tranh_id("hai_bom")),
                     ("Space kích · Hai lần bấm cùng khớp một ID, giữ dự báo kích", lambda: tranh_id("bam_lai")),
                     ("Space kích · Bom lần đầu hiện sau lần hai ở ô khác, giữ dự báo lần hai", lambda: tranh_id("khac_o")),
                     ("Space kích · Y + 4 sang hàng dưới, bom chặn lối sau khiên, bác cả kích thường và kích lệch", chan_duoi),
                     ("Space kích · Bỏ qua bom máy, nhận bom mình ngay, kíp còn nằm, ghi đúng một lần", nhan_bom)):
        with contextlib.redirect_stdout(io.StringIO()): dung, *ct = ham()
        print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct))
        ok &= bool(dung)
    return ok


def kiem_dinh_sot():
    """ĐINH NẰM SÀN (22/12/2026, lô 23 trận 125856: Đinh lướt bỏ dở ở 56,83, Đinh nằm tới hết trận; hàng + cột của nó thành nguy giả theo sức MÌNH -> hết đường 58,14 / 108,14 / 146,15 + dính 146,28).
    Công tắc mon.dinh_ke_may / dinh_doi_huong / dinh_don. Mọi ca SAI trên 2e1dd45 (HEAD trước sửa). Chỉ THÊM ca."""
    import contextlib, io, struct, traceback
    from duong import tam_px
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); ô = lambda c, r: r * COT + c
    def xem(ten, ham):
        nonlocal ok
        try:
            dung, *ct = ham()
        except Exception as e: dung, ct = False, [repr(e), traceback.format_exc(limit=-2)]
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "Đinh sót ·", ten, *(() if dung else ct))
    def ghim(c, r):                                                          # 1 bản ghi bẫy "pin" trong bộ nhớ (như MonDanh.doc đọc)
        b = bytearray(0x20); struct.pack_into("<2i", b, 0, c, r); b[8:11] = b"pin"; b[31] = 3; return bytes(b)
    def nap(n, *ghims):
        dinh, xa, ke = n.mon.doc({"tho": {"bay": list(ghims), "bong": []}}, n.now); n.cua.dat_mon(n.now, dinh, xa, ke); n._tt = None; return n.cua._lich()[1]      # _tt: tình thế nhớ trong nhịp, dựng lại theo bẫy vừa đọc
    def dk(lich, c, r): return [(round(k.som - lich_now[0], 3), round(k.muon - lich_now[0], 3)) for k in lich.o.get((c, r), ()) if k.loai == "dinh_ke"]
    lich_now = [0.0]
    B = ["..............."] * 13
    def ban_(mc, mr): b = [list(x) for x in B]; b[mr][mc] = "M"; return ["".join(x) for x in b]
    # ---- A: thước dinh_ke theo máy (dinh_ke_may)
    def ca_a(may_o, chac=True, mon=None, pw=None):
        with im(): n, ban, tam, q, s, sk = ban_tay(ban_(2, 6), suc=8, so_bong=9, toc=10, may=[may_o], xem=False)
        n.tsp["mon"].update(mon if mon is not None else {"dinh_ke_bo": False, "dinh_radar": False})      # ca A = thước lượt 1 (dinh_ke_may); lượt 2 tắt thước mặc định
        h = n.tam.may["may0"]
        if chac: h.ly_do = None; h.nuoc_nhat = h.ultra_nhat = 0             # hồ sơ chắc: tầm luật = 2
        if pw is not None:                                                   # 1 quả của máy này đã thấy qua Radar (pw = tầm thật lúc đặt)
            from tam import TamBong
            n.tam.bong[9001] = TamBong(9001, ("may0",), pw, "pw", True, pw, None, False)
        lich_now[0] = n.now; return n, nap(n, ghim(7, 6))
    def a1():
        n, l = ca_a((8, 6)); return not dk(l, 2, 6) and bool(dk(l, 6, 6)) and not dk(l, 4, 6), "ô mình (2,6):", dk(l, 2, 6), "(6,6):", dk(l, 6, 6), "(4,6):", dk(l, 4, 6)
    xem("A1 · Đinh (7,6), máy tầm 2 (hồ sơ chắc) đứng sát (8,6), mình cách 5 ô cùng hàng (sức 8): ô mình KHÔNG thành nguy giả; ô trong tầm máy (6,6) vẫn nguy, (4,6) ngoài tầm thì không", a1)
    def a2():
        n, l = ca_a((8, 6)); a = dk(l, 6, 6); n2, l2 = ca_a((7, 6)); b = dk(l2, 6, 6)
        return bool(a) and bool(b) and 0.05 <= a[0][0] <= 0.12 and b[0][0] == 0.0 and abs(a[0][1] - a[0][0] - 0.95) < 1e-6, "máy cách 1 ô:", a, "máy trên Đinh:", b
    xem("A2 · máy cách Đinh 1 ô (tốc 200 px/s): nguy bắt đầu khi nó kịp bước vào ô Đinh (16 px / 200 = 0,08 s); máy đứng TRÊN Đinh: bắt đầu ngay; dài 0,95 s như cũ", a2)
    def a3():
        n, l = ca_a((8, 6), chac=False); return bool(dk(l, 2, 6)) and bool(dk(l, 13, 6)), "ô mình:", dk(l, 2, 6), "(13,6):", dk(l, 13, 6)
    xem("A3 · hồ sơ tầm máy KHÔNG chắc: tầm dài tới vật cản (tam_may_dai, như né bom máy): ô mình cách 5 ô vẫn nguy (không nới)", a3)
    # ---- B: đã bấm Đinh lướt, máy thả bom vào ô bên (hướng chạy) -> đổi hướng (dinh_doi_huong)
    def b1():
        with im(): n, ban, tam, q, s, sk = ban_tay(ban_(7, 6), bong=[(6, 6, 0.3, 1)], suc=8, so_bong=9, toc=10, may=[(13, 0)], lech=(-8.0, 13.5), xem=False)
        nap(n, ghim(7, 6)); m = n.mon; tt = m._tt_luot(8); m.dl.mo_luot(tt, 1); m.dl.t_pin = n.now - 0.2
        r = m.duyet_luot(tt, ô(7, 6), 1); return r[0] and m.dl.h == 0 and m.dl.dang == "luot_vao", r, "h =", m.dl.h
    xem("B1 · Đinh lướt chạy TRÁI đã bấm Đinh (Đinh nằm (7,6)), máy vừa thả bom vào ô trái (6,6): cửa bác hướng trái thì đổi sang phải (ô phải + 2 ô dưới trống), không đứng chờ 1,3 s rồi bỏ Đinh trên sàn", b1)
    # ---- C: Đinh MÌNH sót trên sàn, thân đi qua ô đó, đường lướt sống -> lướt dọn (dinh_don)
    def ca_c(tuong=False):
        B2 = ban_(7, 6)
        if tuong: B2[6] = B2[6][:6] + "#M#" + B2[6][9:]
        with im(): n, ban, tam, q, s, sk = ban_tay(B2, suc=8, so_bong=9, toc=10, may=[(13, 0)], xem=False)
        m = n.mon; m.dl.dang = "luot_vao"; m.dl.o = ô(7, 6); m.dl.h = 1; m.dl.t0 = n.now - 1.6; m.dl.t_pin = n.now - 1.5; m.dl.bo("qua_lau")      # đòn cũ bỏ dở sau khi Đinh đã bấm
        nap(n, ghim(7, 6)); x, y = n.ban.minh.x, n.ban.minh.y; m.t_thu_luot = -9.0
        with im(): r = m.nhip(x, y, None, ô(7, 6), 9, 0)
        return n, m, r
    def c1():
        n, m, r = ca_c(); return r == (False, "mo_don_dinh") and m.dl.dang == "luot_vao" and m.dl.t_pin == n.now, r, m.dl.dang, m.dl.t_pin, n.now
    xem("C1 · Đinh mình bấm rồi bỏ dở (qua_lau) còn nằm (7,6), máy ở xa, thân đứng trên ô đó, hai bên trống: mở lướt DỌN (Space lên Đinh khi đường lướt sống), không để Đinh nằm sàn", c1)
    def c2():
        n, m, r = ca_c(True); return r != (False, "mo_don_dinh") and not m.dl.dang and ô(7, 6) in getattr(m, "dinh_sot", {}), r, m.dl.dang
    xem("C2 · cùng Đinh sót nhưng hai bên là tường (không có lối lướt): không dọn (không liều), vẫn nhớ ô để dọn sau", c2)
    # ---- LƯỢT 2 (người dùng 22/12 ~15:20, CHOT.md mục 8 "ĐINH NẰM SÀN")
    def d1():
        n, l = ca_a((8, 6), chac=False, mon={}); return not any(k.loai == "dinh_ke" for ks in l.o.values() for k in ks), "ô mình:", dk(l, 2, 6), "(6,6):", dk(l, 6, 6), "(7,5):", dk(l, 7, 5)
    xem("D1 · Đinh nằm sàn (7,6), máy đứng sát, mặc định: KHÔNG ô nào thành nguy vì Đinh ('nổ mới coi là nguy hiểm'); nguy chỉ đến khi có tia thật", d1)
    def f1():
        n, l = ca_a((8, 6), chac=False, mon={"dinh_ke_bo": False}, pw=3); return not dk(l, 2, 6) and bool(dk(l, 5, 6)) and not dk(l, 3, 6), "ô mình:", dk(l, 2, 6), "(5,6):", dk(l, 5, 6), "(3,6):", dk(l, 3, 6), n.mon.tam_may("may0") if hasattr(n.mon, "tam_may") else None
    xem("F1 · Radar cả trận: hồ sơ máy 'không chắc' nhưng đã thấy quả của nó pw 3 -> tầm máy = 3, không mặc định 14 (thước dinh_ke khi bật lại): ô mình cách 5 ô không nguy, (5,6) trong tầm vẫn nguy", f1)
    def ca_e(phai_tuong, may_o):
        B2 = ban_(7, 6)
        if phai_tuong: B2[6] = B2[6][:8] + "#" + B2[6][9:]
        with im(): n, ban, tam, q, s, sk = ban_tay(B2, suc=8, so_bong=9, toc=10, may=[may_o], lech=(2.0, 13.5), xem=False)
        m = n.mon; n.tui = {**n.tui, "pin": 3}; nap(n); tt = m._tt_luot(8); m.dl.mo_luot(tt, 1); m._hoi = lambda *a, **k: True      # sàn chưa có Đinh (chưa bấm); P trúng coi như đạt: ca chỉ xét lối
        m.duyet_luot(tt, ô(7, 6), 1)
        with im(): r = m.canh_luot(ô(7, 6))
        return r, [k for k, _ in sk if "loi" in k]
    def e1():
        r, ev = ca_e(True, (5, 6)); return r is False, r, ev
    xem("E1 · TRƯỚC khi bấm Đinh lướt chạy TRÁI, phải (8,6) là tường (không có lối dự phòng), máy đứng (5,6) cách ô bên 1 ô (kịp thả bom chắn như 125856 g56,79): CHƯA bấm Đinh", e1)
    def e2():
        r, ev = ca_e(False, (5, 6)); return r is True, r, ev
    xem("E2 · cùng máy đứng (5,6) nhưng bên phải trống (lối dự phòng, đổi hướng được): bấm Đinh", e2)
    def e3():
        r, ev = ca_e(True, (13, 0)); return r is True, r, ev
    xem("E3 · chỉ 1 lối nhưng máy ở xa (không kịp chắn trong 0,4 s): bấm Đinh", e3)
    return ok


def kiem_dinh_khong_khien():
    """KHÔNG BẬT KHIÊN ĐỂ ĐỨNG CHỊU TIA ĐINH (người dùng 22/12/2026, CHOT.md mục 8; công tắc mon.dinh_khong_khien). Chỉ THÊM ca. P trúng coi như đạt (m._hoi): ca chỉ xét kiểu đánh"""
    import contextlib, io, traceback
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); o = 6 * COT + 7
    def xem(ten, ham):
        nonlocal ok
        try: dung, *ct = ham()
        except Exception as e: dung, ct = False, [repr(e), traceback.format_exc(limit=-2)]
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "Đinh không khiên ·", ten, *(() if dung else ct))
    def ca(bat, khien=0.0, tuong=True, loai=2, sat=False):
        """thân đứng giữa ô (7,6); tuong: hai bên là tường = không có lối lướt; khien: giây khiên đang bật sẵn -> (não, món, kết quả nhip, các món đã bấm)"""
        B = [list("...............") for _ in range(13)]; B[6][7] = "M"
        if tuong: B[6][6] = B[6][8] = "#"
        with im(): n, ban, tam, q, s, sk = ban_tay(["".join(x) for x in B], suc=8, so_bong=9, toc=10, may=[(7, 2)], xem=False)
        m = n.mon; m.xoa(); n.tsp["mon"]["dinh_khong_khien"] = bat; m._hoi = lambda *a, **k: True; n.bam.clear(); n.tt.ngung_noi = False
        n.o_do = ["spring", "tshield", "shield", "glue", "remote", "pin", "dart", "ginseng"]; n.tui = {**n.tui, "tshield": 1, "shield": 2, "pin": 3, "remote": 3, "dart": 0}
        n.cua.khien_con = lambda: khien; n._sat_noi = lambda: sat; m.luot = loai - 1; x, y = n.ban.minh.x, n.ban.minh.y      # nhip tự cộng 1 -> lượt xoay đúng món `loai`
        with im(): r = m.nhip(x, y, None, o, 9, 0)
        return n, m, r, [k for k in n.bam if k in ("shield", "tshield", "shieldplus")]
    def k1():
        n, m, r, kh = ca(True); n2, m2, r2, kh2 = ca(False); ds = []; m.ung_vien(None, {}, ds)
        return not kh and m.buoc is None and not m.dl.dang and r != (False, "mo_don_dinh") and not ds and r2 == (False, "mo_don_dinh") and len(kh2) == 1, "bật:", r, kh, m.buoc, ds, "tắt:", r2, kh2
    xem("K1 · địch trong tia, hai bên tường (không lối lướt), không khiên: KHÔNG bấm khiên, không mở đòn, không giữ việc `dinh`; tắt công tắc thì bấm khiên + mở đòn như cũ", k1)
    def k2():
        n, m, r, kh = ca(True, khien=4.0); return r == (False, "mo_don_dinh") and m.buoc == "khien" and not kh, r, m.buoc, kh
    xem("K2 · cùng bàn nhưng khiên ĐANG bật sẵn còn 4 s: vẫn mở đòn Đinh, không bấm thêm khiên", k2)
    def k3():
        n, m, r, kh = ca(True, khien=1.0); return r != (False, "mo_don_dinh") and m.buoc is None and not kh, r, m.buoc, kh
    xem("K3 · khiên sẵn chỉ còn 1,0 s (không đủ che tia): không mở, không bấm khiên nối", k3)
    def k4():
        n, m, r, kh = ca(True, tuong=False); return r == (False, "mo_dinh_luot") and m.dl.dang == "luot_vao" and not kh, r, m.dl.dang, m.vi_luot, kh
    xem("K4 · hai bên trống: Đinh LƯỚT vẫn mở như thường, không khiên", k4)
    def k5():
        n, m, r, kh = ca(True, tuong=False, loai=0); return m.kip is not None and "remote" in n.bam and not kh, r, n.bam
    xem("K5 · còn đủ 3 Đinh chưa dùng: tới lượt Bóng điều khiển thì món đó vẫn được bấm (Đinh không giữ chỗ)", k5)
    def k6():
        a = []
        for bat in (True, False):
            n, m, r, kh = ca(bat, sat=True, loai=1); m.xoa(); x, y = n.ban.minh.x, n.ban.minh.y; m.ld.a = (x, y, None, o, 9, 0.0, True); m.khien_tay = -99.0; a.append(m.ld._p_nhe("pin"))
        return a[0] is None and a[1] is not None, a
    xem("K6 · bộ chọn món theo P (lap_don): Đinh chỉ còn đường bấm khiên thì KHÔNG được đem ra tranh chỗ món khác; tắt công tắc thì như cũ", k6)
    return ok


def kiem_luot_doi_nhip():
    """ĐINH LƯỚT GẶP NHỊP THÔ THÌ ĐỢI (22/12/2026; mon/don_no.Dinh.doi_nhip, công tắc mon.luot_doi_nhip). Chạy trên bàn vật lý của kiem_luot với nhịp KHÔNG ĐỀU như bản ghi (xen ~5 và ~20-26 ms). Chỉ THÊM ca"""
    import traceback, kiem_luot as kl
    ok = True; D_ = kl.don_no.Dinh; han = tuple(doc_tsp()["mon"]["luot_doi_nhip_han"])
    class Nhip:                                                              # dt thay đổi theo mẫu; mỗi lần cộng vào đồng hồ là sang nhịp kế
        def __init__(self, mau): self.mau = mau; self.i = -1
        def __radd__(self, t): self.i += 1; return t + self.mau[self.i % len(self.mau)]
        def __rmul__(self, v): return v * self.mau[self.i % len(self.mau)]
    def xem(ten, ham):
        nonlocal ok
        try: dung, *ct = ham()
        except Exception as e: dung, ct = False, [repr(e), traceback.format_exc(limit=-2)]
        finally: D_.doi_nhip = None
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "Lướt đợi nhịp ·", ten, *(() if dung else ct))
    def ca(doi, mau, toc=9.6, h=0, dx=0.0, dy=0.0, tre=0.065, chot=lambda t: True):
        D_.doi_nhip = doi; tt = kl.tt_(dx=dx, dy=dy, v=33.3 * toc); P = tt.o; r = kl.choi(tt, h, tre, 1, dt=Nhip(mau), chot=chot); D_.doi_nhip = None
        return r, tt.tui["pin"], "dinh" if r[1] else "an" if r[0] == "an" and r[2] == P else "hao" if tt.tui["pin"] < 2 else "bo"
    LAC = [0.005, 0.024, 0.006, 0.005, 0.021]
    def quet(doi):
        c = {}
        for toc in (6, 7.7, 8.6, 9.6, 10):
            for h in (0, 1):
                for dx, dy in ((0, 0), (8, 0), (-12, 0), (0, -12), (0, 9), (14, 0)):
                    for tre in (0.039, 0.065, 0.12):
                        for k in range(len(LAC)):
                            z = ca(doi, LAC[k:] + LAC[:k], toc, h, dx, dy, tre)[2]; c[z] = c.get(z, 0) + 1
        return c
    def l1():
        a, b = quet(None), quet(han); print("   bỏ ngay:", a, "đợi:", b); return not b.get("dinh") and b.get("hao", 0) <= a.get("hao", 0) and b["an"] > a["an"], "bỏ ngay:", a, "đợi:", b
    xem("L1 · 900 ca nhịp lắc 5-24 ms, mọi tốc / hướng / chỗ đứng / trễ nổ: đợi thì nổ đúng nhiều hơn, KHÔNG dính, không hao Đinh thêm", l1)
    def l2():
        m = D_(); m.doi_nhip = han; tt = kl.tt_(dy=13.5); m.mo_luot(tt, 0); ra = []; t0 = tt.now
        while m.dang and len(ra) < 20: tt.now += 0.026; m.t_y = -9.0; ra.append(m.nhip(tt, True))
        return ra[-1].xong == "xit:nhip_tho" and 2 <= len(ra) <= han[0] + 1 and not any(z.bam or z.space for z in ra), len(ra), round(tt.now - t0, 3), ra
    xem("L2 · nhịp thô LIÊN TỤC 26 ms: đợi hết hạn thì vẫn bỏ, chưa tốn Đinh (không nới điều kiện nhịp)", l2)
    def l3():
        m = D_(); m.doi_nhip = han; tt = kl.tt_(dy=13.5); m.mo_luot(tt, 0); tt.now += 0.03; m.t_y = -9.0; a = m.nhip(tt, True); tt.now += 0.005; b = m.nhip(tt, False); tt.now += 0.005; c = m.nhip(tt, True)
        return a.bam is None and a.xong is None and b.bam is None and c.bam == "pin", a, b, c
    xem("L3 · đang đợi mà não bác (cửa đường / địch đi mất): KHÔNG bấm Đinh; não cho lại + nhịp hết thô mới bấm", l3)
    def l4():
        m = D_(); tt = kl.tt_(dy=13.5); m.mo_luot(tt, 0); tt.now += 0.03; return m.doi_nhip is None and m.nhip(tt, True).xong == "xit:nhip_tho", m.doi_nhip
    xem("L4 · mặc định (não boss, không đặt doi_nhip): bỏ ngay như cũ", l4)
    return ok


def kiem_luot_khoa_rieng():
    """Đòn lướt bỏ dở mà CHƯA bấm Đinh thì chỉ khoá Đinh 0,6 s (22/12/2026, công tắc mon.luot_khoa_rieng). Chỉ THÊM ca"""
    import contextlib, io, traceback
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO()); o = 6 * COT + 7
    def xem(ten, ham):
        nonlocal ok
        try: dung, *ct = ham()
        except Exception as e: dung, ct = False, [repr(e), traceback.format_exc(limit=-2)]
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "Lướt khoá riêng ·", ten, *(() if dung else ct))
    def ca(bat, da_bam=False):
        B = [list("...............") for _ in range(13)]; B[6][7] = "M"
        with im(): n, ban, tam, q, s, sk = ban_tay(["".join(x) for x in B], suc=8, so_bong=9, toc=10, may=[(7, 2)], xem=False)
        m = n.mon; m.xoa(); n.tsp["mon"]["luot_khoa_rieng"] = bat; m._hoi = lambda *a, **k: True; n.o_do = ["spring", "tshield", "shield", "glue", "remote", "pin", "dart", "ginseng"]; n.tui = {**n.tui, "pin": 3, "remote": 3, "dart": 0, "shield": 2}
        m.dl.mo_luot(m._tt_luot(8), 1); m.dl.t_pin = n.now if da_bam else None; m.duyet_luot = lambda *a: (False, "duong_ra")      # cửa bác lối chạy
        with im():
            if da_bam: m.dl.bo("duong_ra")
            r = n._nhip_luot(ban, tam, s, (), None)
        n.bam.clear(); n._sat_noi = lambda: False; n.cua.khien_con = lambda: 0.0; ds = []; t0 = n.now
        def mo(loai, dt):
            n.now = t0 + dt; m.luot = loai - 1; m.t_thu_luot = -9.0; m._dd = None
            with im(): return m.nhip(n.ban.minh.x, n.ban.minh.y, None, o, 9, 0)
        return n, m, r, mo
    def r1():
        n, m, r, mo = ca(True); a = mo(2, 0.1); b = mo(0, 0.1); return r is None and a is None and not m.dl.dang and b == (False, "bam_kip") and "remote" in n.bam, r, a, b, n.bam
    xem("R1 · bỏ dở khi chưa bấm Đinh, 0,1 s sau: Đinh còn khoá, Bóng điều khiển bấm được ngay", r1)
    def r2():
        n, m, r, mo = ca(True); x = m.con("pin"); n.now += 0.61; y = m.con("pin"); return x == 0 and y == 3, x, y
    xem("R2 · hết 0,6 s: Đinh dùng lại được đủ số", r2)
    def r3():
        n, m, r, mo = ca(False); b = mo(0, 0.1); return b is None and m.con("pin") == 3 and "remote" not in n.bam, b, n.bam
    xem("R3 · tắt công tắc: khoá mọi món 0,6 s như cũ", r3)
    def r4():
        n, m, r, mo = ca(True, da_bam=True); b = mo(0, 0.1); return m.khoa_dinh < 0 and b is None and "remote" not in n.bam, m.khoa_dinh, b, n.bam
    xem("R4 · ĐÃ bấm Đinh rồi mới bỏ: vẫn khoá mọi món như cũ (Đinh có thể đang nằm dưới chân)", r4)
    return ok


def _choi_mang(m, dx, dy, v, h, gio_mau, hien, no, pha=0.0, tre_phim=0.004, tre_o=0.004, bit=None):
    """1 đòn Đinh lướt trên đồng hồ THẬT của máy mới (23/12/2026): game vẽ 120 khung/s, bot chỉ thấy vị trí ở các giờ mẫu gio_mau (ms, lấy từ bản ghi; hết thì mỗi 8,3 ms), phím ăn sau tre_phim, ô bom chốt tre_o sau Space.
    hien = ms phím Đinh -> Đinh hiện; no = ms Space -> nổ (số ĐO của đúng cú đó); bit = (ms sau Space, ô bị bom chặn) -> dict(kq, dinh, no_dung, space, dx, dy lúc bấm, hao)"""
    import kiem_luot as kl
    from nguy import trung_nhieu
    tt = kl.tt_(c=5, r=5, dx=dx, dy=dy, v=v); P = tt.o; m.mo_luot(tt, h); gx, gy = tt.x, tt.y; t0 = 100.0; mau = [t0 + z / 1000 for z in gio_mau]; tk = mau[0] + pha; phim = None; hen = []; viec = []; ra = dict(kq=None, dinh=False, no_dung=False, space=None, dx=None, dy=None, hao=False); t_no = o_bom = None; tia = []; s = 1 if h == 0 else -1; ts = mau.pop(0)
    while ts < t0 + 2.6:
        if tk <= ts:
            t = tk; tk += 1 / 120
            for z in [z for z in hen if z[0] <= t]: phim = z[1]; hen.remove(z)
            if phim is not None: gx += kl.VEC[phim][0] * v / 120; gy += kl.VEC[phim][1] * v / 120
            for z in [z for z in viec if z[0] <= t]:
                viec.remove(z); o = int((gy + 4) // 40) * 15 + int(gx // 40)
                if z[1] == "pin": tt.bay[z[2]] = "pin"; tt.tui["pin"] -= 1
                elif z[1] == "o": o_bom = o
                elif z[1] == "bit": tt.bong[z[2]] = (t + 2.9, 4, False)
                elif z[1] == "no" and tt.bay.pop(o_bom, None): t_no = t; tia = [kl.o_(i) for i, _ in kl.nen.canh(tt.luoi, o_bom, 8)]; ra["no_dung"] = o_bom == P
            if t_no and t - t_no < 0.76 and trung_nhieu(gx, gy, tia, kl.so): ra["dinh"] = True
            continue
        tt.now = ts; tt.x, tt.y = gx, gy
        if m.dang:
            l = m.nhip(tt, True); ra["kq"] = l.xong or ra["kq"]; hh = None if l.xong else l.h
            if hh != tt.h: hen.append((ts + tre_phim, hh)); tt.h = hh
            if l.bam == "pin": viec.append((ts + hien / 1000, "pin", int((gy + 4) // 40) * 15 + int(gx // 40)))
            if l.space:
                ra.update(space=round((ts - t0) * 1e3), dx=round((gx - P % 15 * 40 - 20) * s, 1), dy=round(gy - P // 15 * 40 - 20, 1)); viec += [(ts + tre_o, "o"), (ts + no / 1000, "no")]
                if bit: viec.append((ts + bit[0] / 1000, "bit", bit[1]))
        ts = mau.pop(0) if mau else ts + 0.0083
    ra["hao"] = tt.tui["pin"] < 2 and not ra["no_dung"]; return ra


def kiem_dinh_mang_nhanh():
    """ĐINH GÓC trên MẠNG NHANH (23/12/2026, lô 25: 4 / 4 lần dính là Đinh lướt; đề agent_dinh_mang_nhanh.md). 4 ca đầu dựng từ 4 cú dính THẬT (giờ mẫu, tốc, chỗ đứng, giờ nổ của bản ghi). Chỉ THÊM ca"""
    import contextlib, io, traceback, kiem_luot as kl
    ok = True; im = lambda: contextlib.redirect_stdout(io.StringIO())
    def xem(ten, ham):
        nonlocal ok
        try: dung, *ct = ham()
        except Exception as e: dung, ct = False, [repr(e), traceback.format_exc(limit=-2)]
        ok &= bool(dung); print("ĐẠT " if dung else "SAI ", "Đinh mạng nhanh ·", ten, *(() if dung else ct))
    def may(goc=True):
        m = kl.don_no.Dinh()
        if goc: m.goc = kl.don_no.GOC
        return m
    THAT = [("013827 giây 35,33", 0.3, 13.0, 320.0, 0, [-29, -19, -12, -5, 22, 30, 53, 60, 77, 80, 96], 22, 22, 0.0), ("014633 giây 60,03", 8.1, 12.8, 320.0, 1, [-27, -7, -3, 4, 27, 31, 38, 63, 80], 31, 12, 0.0),
            ("015302 giây 36,99", -2.0, 12.9, 288.0, 0, [-28, -22, -18, -12, -3, 26, 29, 49, 73, 94, 98, 114], 29, 19, 0.0), ("015302 giây 53,15 (phím vừa đảo)", -5.3, 14.3, 288.0, 0, [-27, -7, 1, 7, 14, 24, 47, 51, 69, 91, 115, 139, 147, 151, 168, 190], 38, 17, 0.0)]
    for ten, dx, dy, v, h, gio, hien, no, pha in THAT:
        def ca(dx=dx, dy=dy, v=v, h=h, gio=gio, hien=hien, no=no, pha=pha):
            x = dx if h == 0 else -dx; cu = [_choi_mang(may(False), x, dy, v, h, gio, hien, no, pha + k * 0.0014) for k in range(6)]; moi = [_choi_mang(may(), x, dy, v, h, gio, hien, no, pha + k * 0.0014) for k in range(6)]
            return any(z["dinh"] for z in cu) and all(z["kq"] == "an" and z["no_dung"] and not z["dinh"] for z in moi), "cũ:", cu, "mới:", moi
        xem(f"cú dính thật {ten}: lướt cũ dính trên cùng giờ mẫu + giờ nổ, Đinh góc nổ đúng ô mà không dính (6 pha khung hình)", ca)
    NO = [12, 17, 21, 25, 30, 37, 51, 75]; NHIP = [5, 20, 6, 24, 7, 8, 21, 5]
    def quet(goc, bit=None):
        c = dict(dinh=0, no=0, hao=0, bo=0); xau = []
        for v in (200.0, 256.0, 288.0, 320.0, 333.0):
            for h in (0, 1):
                for dx, dy in ((0, 0), (9, -12), (-15, 6), (14, 12)):
                    for k, no in enumerate(NO):
                        g = [-30]; [g.append(g[-1] + NHIP[(k + q) % 8]) for q in range(80)]
                        for tre_o in (0.002, min(0.02, (no - 6) / 1000)):
                            z = _choi_mang(may(goc), dx, dy, v, h, g, 22 + 7 * k, no, 0.001 * k, 0.002 + 0.001 * k, tre_o, bit); x = "dinh" if z["dinh"] else "no" if z["no_dung"] else "hao" if z["hao"] else "bo"; c[x] += 1
                            if x in ("dinh", "hao"): xau.append((v, h, dx, dy, no, tre_o, z))
        return c, xau
    def l1():
        a, _ = quet(False); b, xau = quet(True); print("   lướt cũ:", a, "Đinh góc:", b); return b["dinh"] == 0 and b["hao"] == 0 and b["no"] >= a["no"] and a["dinh"] > 0, a, b, xau[:3]
    xem("lưới 640 ca giờ nổ 12-75 ms (bảng đo máy mới), nhịp lắc 5-24 ms, ô bom chốt 2-20 ms sau Space: 0 dính, 0 hao Đinh, nổ đúng không ít hơn lướt cũ", l1)
    def l2():
        b, xau = quet(True, (4.0, 5 * 15 + 6)); return b["dinh"] == 0 and b["hao"] == 0, b, xau[:3]
    xem("ô bên PHẢI bị bom chặn ngay sau Space: đứng yên ở góc đợi tia tan, không dính", l2)
    def l3():
        m = may(); return m.o_goc(18.2, 14.7) and not m.o_goc(17.4, 13.0) and not m.o_goc(16.5, 12.8) and not m.o_goc(15.7, 12.9) and not m.o_goc(11.8, 14.3) and not m.o_goc(19.8, 14.0) and not m.o_goc(18.0, 16.1), "o_goc"
    xem("thước góc: 4 chỗ đứng của 4 cú dính thật đều bị bác; quá ranh cột (19,8) / ranh hàng (16,1) cũng bác", l3)
    def l4():
        m = may(); tt = kl.tt_(dx=18.2, dy=14.7); m.mo_luot(tt, 0); a = m.nhip(tt, True); tt.now += 0.03; b = m.nhip(tt, False); tt.now += 0.008; c = m.nhip(tt, True); tt.bay[tt.o] = "pin"; tt.x += 2.7; tt.now += 0.008; d = m.nhip(tt, True)
        return a.bam is None and b.bam is None and c.bam == "pin" and not d.space, a, b, c, d
    xem("chưa đứng yên đủ / não bác / thân vừa nhúc nhích thì không bấm Đinh, không Space", l4)
    def l5():
        out = []
        for bat in (True, False):
            B = [list("...............") for _ in range(13)]; B[6][7] = "M"
            with im(): n, ban, tam, q, s, sk = ban_tay(["".join(x) for x in B], suc=8, so_bong=9, toc=10, may=[(13, 0)], xem=False)
            n.tsp["mon"]["luot_goc"] = bat; n.mon.xoa(); n.tui = {**n.tui, "pin": 3}; tt = n.mon._tt_luot(8); out.append((n.mon.dl.goc is not None, n.mon.duyet_luot(tt, 6 * COT + 7, 0)))
        return out[0] == (True, (True, "")) and out[1] == (False, (True, "")) and kl.don_no.Dinh().goc is None, out
    xem("công tắc mon.luot_goc: bật thì não pro dùng Đinh góc + cửa duyet_goc, tắt thì lướt cũ; Dinh() mặc định (não boss) luôn là lướt cũ", l5)
    return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--trung", action="store_true", help="chỉ các ca phép tính trúng (bước 3 gói A)"); ap.add_argument("--ban-tay", action="store_true"); ap.add_argument("--giong", nargs="*"); ap.add_argument("--ban-ghi", nargs="*"); ap.add_argument("--cu", action="store_true", help="chỉ các ca dữ liệu cũ / review lô 6"); ap.add_argument("--nua-o", action="store_true", help="chỉ các ca nửa ô (bước 2 gói B)"); ap.add_argument("--goi-c", action="store_true", help="chỉ các ca món từ tư thế lệch (bước 2 gói C)"); a = ap.parse_args(); ok = True
    if not a.ban_tay and not a.giong and not a.ban_ghi and not a.cu and not a.nua_o and not a.goi_c and not a.trung: ap.error("cần --ban-tay, --giong FILE hoặc --ban-ghi FILE (không có gì để kiểm)")
    if a.ban_tay: ok &= kiem_tay()
    if a.cu or a.ban_tay: ok &= kiem_cu()
    if a.nua_o or a.ban_tay: ok &= kiem_nua_o()
    if a.goi_c or a.ban_tay: ok &= kiem_goi_c()
    if a.trung or a.ban_tay: ok &= kiem_trung()
    if a.ban_tay: ok &= kiem_cum()
    if a.ban_tay:
        ok &= kiem_v2()
        ok &= kiem_v3()
        ok &= kiem_chen()
        ok &= kiem_duong_nc()
        ok &= kiem_diem_nua_o()
        ok &= kiem_tru_nua_o()
        ok &= kiem_noi_luat_nua_o()
        ok &= kiem_sua_soi2()
        ok &= kiem_sua_loc1430()
        ok &= kiem_vong3()
        ok &= kiem_goi1_nua_o()
        ok &= kiem_di_khe()
        ok &= kiem_cham_duong()
        ok &= kiem_goi2_nua_o()
        ok &= kiem_kip()
        ok &= kiem_kich_ra_bom()
        ok &= kiem_o_cu()
        ok &= kiem_goc()
        ok &= kiem_dinh_khien()
        ok &= kiem_dinh_sot()
        ok &= kiem_dinh_khong_khien()
        ok &= kiem_luot_doi_nhip()
        ok &= kiem_luot_khoa_rieng()
        ok &= kiem_dinh_mang_nhanh()
        import kiem_canh; hong_c = []; kiem_canh.kiem(lambda ten, dung, *ct: (print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct)), dung or hong_c.append(ten))); ok &= not hong_c      # để CUỐI: bàn cảnh thay đồng hồ của não
        from vong_pro import VongPro
        s = {"nguoi": [{"id": "toi", "minh": True}, {"id": "m1", "minh": False}], "bong": [(1, 2, 3, 0, 0, 5, "A"), (2, 4, 3, 0, 0, 5, "B"), (3, 5, 3, 0, 0, 5, "")]}; s1, _ = VongPro._mot_kieu(None, s, {"toi": "A", "m1": ""}, None); VongPro.kieu_minh = set()
        s2, _ = VongPro._mot_kieu(None, s, {"toi": "A", "m1": "B"}, None); VongPro.kieu_minh = set(); dung = [b[6] for b in s1["bong"]] == ["A", "A", ""] and [b[6] for b in s2["bong"]] == ["A", "B", ""]
        print("ĐẠT " if dung else "SAI ", "skin bóng 2 kiểu: bóng kiểu thứ hai vẫn là của mình, bóng máy và bóng người khác thì không"); ok &= dung
        import kiem_luot; hong = []; kiem_luot.kiem(lambda ten, dung, *ct: (print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct)), dung or hong.append(ten))); ok &= not hong
    if a.giong: ok &= giong(a.giong)
    if a.ban_ghi: ok &= not cham(a.ban_ghi)      # có SAI_THAT là bài kiểm THẤT BẠI
    sys.exit(0 if ok else 1)
