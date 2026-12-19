"""CHẤM OFFLINE phần tự chơi trước khi vào game (không đụng game, không gửi phím).

    python nao/kiem_choi.py --ban-ghi [FILE ...]      # trên bản ghi thật: lấy TIA THẬT làm đáp án cho từng lệnh đã duyệt
    python nao/kiem_choi.py --ban-tay                 # bàn dựng tay: hốc kín, dây chuyền, bóng chặn lối, 2 đợt nối nhau, qua kịp / không kịp...
Chấm bản ghi: mỗi nhịp lấy đường bot chọn từ chỗ đứng thật, đặt người lên đường đó theo giờ rồi so với tia đã nổ thật (server thấy mình trễ 86 ms).
  sai gần = dính trong 0,25 s kế (trước khi kịp đổi lệnh); sai xa = đi hết đường rồi trú tới 3,3 s thì dính, tách: do bóng ĐÃ thấy lúc quyết / bóng hiện SAU.
"""
import argparse, glob, json, os, sys, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kieu import SoDo, Mau, Nguoi, Bong, Do, COT, HANG
from ban import Ban
from tam import Tam
from viec import BoNao
from duong import MAI, N, BEN, VEC, cs, o_, o_cua, tam_px
import mo_xe

D = os.path.dirname(os.path.abspath(__file__))


def diem_duong(x, y, t0, duong, v):
    """[(giờ, x, y)] các mốc khi đi theo đường đã tính (qua tâm từng ô), chờ đúng giờ rời"""
    ra = [(t0, x, y)]; t = t0
    for k, (i, den, roi) in enumerate(duong):
        px, py = tam_px(i); t = max(t + (abs(px - ra[-1][1]) + abs(py - ra[-1][2])) / v, t); ra.append((t, px, py))
        if roi < MAI and roi > t: t = roi; ra.append((t, px, py))
    return ra


def vi_tri(ds, t):
    a = ds[0]
    for b in ds[1:]:
        if t <= b[0]:
            if b[0] <= a[0]: return b[1], b[2]
            f = (t - a[0]) / (b[0] - a[0]); q = abs(b[1] - a[1]) + abs(b[2] - a[2]); d = f * q; dx = b[1] - a[1]; dy = b[2] - a[2]
            if abs(dx) < abs(dy): u = min(d, abs(dx)); w = d - u
            else: w = min(d, abs(dy)); u = d - w
            return a[1] + (u if dx > 0 else -u), a[2] + (w if dy > 0 else -w)
        a = b
    return a[1], a[2]


def cham_ban_ghi(files, buoc=4):
    tong = Counter(); ca = []; tg = []; ket = []; du_qua = []
    for f in files:
        ds = []; mo = []; dem = [0]

        def cb(bg, m, q):
            nao = bg.nao; dem[0] += 1
            if q.viec == "nhot": return
            kq = nao.kq; duong = kq.duong(q.dich) if q.muc < 2 and q.dich in kq.sach else None
            if dem[0] % buoc == 0: ds.append((m.t, m.gio, bg.ban.minh.x, bg.ban.minh.y, q, duong, nao.san.v, q.dich in kq.o_qua, nao.san.sach_tu[q.dich] < m.t + 60 if q.dich >= 0 else False))
            if dem[0] % 25 == 0 and q.muc == 0 and any(nao.san.khoang):
                a = nao.san.tim(bg.ban.minh.x, bg.ban.minh.y); b = nao.san.tim(bg.ban.minh.x, bg.ban.minh.y, qua=True); han = m.t + 2.0
                fa = {i for i in a.sach if nao.so_thung(i)[0] and a.sach[i] < han}; fb = {k >> 4 for k, v in b.nut.items() if v[0] < han and nao.so_thung(k >> 4)[0]}
                mo.append((sum(t < han for t in a.sach.values()), len({k >> 4 for k, v in b.nut.items() if v[0] < han}), len(fa), len(fa | fb)))

        bg = None
        t_do = []; goc = BoNao.quyet

        def quyet(self, *a):
            t = time.perf_counter(); r = goc(self, *a)
            if r.viec != "ngoai": t_do.append(time.perf_counter() - t)
            return r
        BoNao.quyet = quyet
        try: bg = mo_xe.BanGhi(f, cb)
        finally: BoNao.quyet = goc
        tg += t_do; c = Counter(); cuoi = bg.nhip[-1][0] if bg.nhip else 0
        for t, gio, x, y, q, duong, v, qua, _ in ds:
            c["nhip"] += 1; c["khong_huong"] += q.huong is None
            if duong is None: c["het_duong"] += 1; continue
            c["duyet"] += 1; c["qua_o_chua_no"] += qua
            if qua: du_qua.append(q.du)
            moc = diem_duong(x, y, t, duong, v); xong = moc[-1][0]; dat_them = q.viec == "farm" and not bg.nao.san.o_sach(q.dich, t) and len(duong) and duong[-1][2] == MAI
            for k in range(1, 110):
                dt = k * 0.03
                if t + dt > cuoi or (q.viec == "farm" and t + dt > xong + 0.1): break      # farm: tới nơi là đặt bóng rồi đi tiếp, không trú ở đó
                px, py = vi_tri(moc, t + dt - mo_xe.TRE) if dt > mo_xe.TRE else (x, y)
                if dt <= mo_xe.TRE: continue                                             # vị trí server lúc này là của quá khứ, lệnh mới chưa đổi được
                o = bg.trung_that(px, py, t + dt)
                if o is None: continue
                ng = bg.nguon_tia(o, t + dt); biet = bool(ng) and ng[0][4] <= t; loai = ("gan" if dt <= 0.25 else "xa") + ("_bong_da_thay" if biet else "_bong_hien_sau" if ng else "_khong_ro"); c[loai] += 1
                if biet: ca.append((os.path.basename(f), round(gio, 2), loai, (round(x), round(y)), q.viec, q.muc, [o_(p[0]) for p in duong][:8], "tia", o_(o), "sau", round(dt, 2), "bong", ng[0][1], ng[0][3], "no luc", round(ng[0][5] - t, 2), "du", round(min(q.du, 99), 2)))
                break
        dong = {"file": os.path.basename(f), **c}; r = mo_xe.mo(f, bg); dong["dinh"] = [(d["gio"], d["loi"], d["con_duong_lan_cuoi_truoc_s"]) for d in r["dinh"]]; ket.append(dong); tong += c
        if mo: s = [sum(z) for z in zip(*mo)]; dong["mo_them"] = f"ô đi được trong 2 s {s[0]}→{s[1]} (+{100 * (s[1] - s[0]) / max(s[0], 1):.0f}%), chỗ farm {s[2]}→{s[3]} (+{100 * (s[3] - s[2]) / max(s[2], 1):.0f}%)"; tong["o_sach"] += s[0]; tong["o_qua"] += s[1]; tong["farm_sach"] += s[2]; tong["farm_qua"] += s[3]
        print(json.dumps(dong, ensure_ascii=False), flush=True)
    tg.sort(); print("\nTỔNG", dict(tong))
    if tg: print(f"thời gian quyết 1 nhịp: p50 {tg[len(tg) // 2] * 1e3:.2f} p90 {tg[int(len(tg) * .9)] * 1e3:.2f} p99 {tg[int(len(tg) * .99)] * 1e3:.2f} max {tg[-1] * 1e3:.1f} ms (n {len(tg)})")
    if du_qua: du_qua.sort(); print("giờ dư khi đi qua ô chưa nổ: nhỏ nhất", round(du_qua[0], 3), "p10", round(du_qua[len(du_qua) // 10], 3), "p50", round(du_qua[len(du_qua) // 2], 3))
    print(f"\nca duyệt sai với bóng ĐÃ thấy: {len(ca)}"); cu = None
    for x in ca:
        if cu and x[0] == cu[0] and x[1] - cu[1] < 0.5 and x[12] == cu[12]: cu = x; continue
        print(" ", *x); cu = x


# ===================== bàn dựng tay =====================
def ban_tay(hang, bong=(), toc=6, suc=2, so_bong=2, lech=(0, 0), may=(), do=(), xem=True):
    """hang: 13 chuỗi 15 ký tự (# cứng, x thùng, . sàn, M mình). bong = [(c, r, tuổi, tầm)]. -> (nao, ban, tam, quyết định, s)"""
    so = SoDo(); ts = mo_xe.doc_json("thong_so_choi.json"); ban, tam, nao = Ban(so), Tam(so), BoNao(so, ts, xem); luoi = "".join("1" if k == "#" else "2" if k == "x" else "0" for h in hang for k in h)
    i = "".join(hang).index("M"); mx, my = tam_px(i); mx += lech[0]; my += lech[1]
    def ng(id, x, y, minh): return dict(id=id, ten=id, minh=minh, ma="", huong="", thu="", x=x, y=y, x2=x, y2=y, di=0, nhot=0, song=1, guc=0, bat_tu=0, khien=0, bong=so_bong if minh else 0, suc=suc if minh else 0, toc=toc if minh else 6, hu=0, toi_da=0, radar=20000, khien_ms=0, nguyen="")
    ds = [ng("toi", mx, my, True)] + [ng(f"may{k}", *tam_px(cs(o)), False) for k, o in enumerate(may)]; qd = None; t0 = 100.0; moc = sorted({0.0, 3.2, *[round(3.2 - b[2], 3) for b in bong]})
    for k, dt in enumerate([m + e for m in moc for e in (-0.01, 0.0)]):
        if dt < 0 or dt > 3.2: continue
        b = tuple(Bong(n + 1, c, r, 0, 0, tam_, "") for n, (c, r, tuoi, tam_) in enumerate(bong) if 3.2 - tuoi <= dt + 1e-6)
        s = dict(t=t0 + dt, gio=10.0 + dt, nguoi=ds, luoi=luoi); m = Mau(k, t0 + dt, 10.0 + dt, 100, 4, 0, luoi, tuple(Nguoi(n["id"], n["ten"], n["minh"], n["x"], n["y"], n["x2"], n["y2"], 1, 0, 0, 0, 0, n["bong"], n["suc"], n["toc"], "", 20000) for n in ds), b, (), tuple(Do(c, r, ma, -1) for c, r, ma in do), (), {"toi": "B"})
        ban.so.khoang_mat_tin_cay = 9; sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); qd = nao.quyet(ban, tam, s, sks, None)
    return nao, ban, tam, qd, s


TRONG = ["###############"] * 13


def ve(*dong):
    """đặt các dòng vào giữa bàn toàn tường, bắt đầu hàng 4 cột 3"""
    h = [list(x) for x in TRONG]
    for r, d in enumerate(dong):
        for c, k in enumerate(d): h[4 + r][3 + c] = k
    return ["".join(x) for x in h]


def kiem_ban_tay():
    loi = []
    def xem(ten, dung, *chi_tiet): print(("ĐẠT " if dung else "SAI ") + ten, *chi_tiet); loi.append(ten) if not dung else None
    def dat(n, q=None): return n.cua.duyet_dat(n.ban.minh.x, n.ban.minh.y, None, 2)[:2]
    ô = lambda c, r: (4 + r) * COT + 3 + c
    n, *_, q, s = ban_tay(ve("xM..x")); xem("hốc thẳng 3 ô, tầm 2: không có ô trú -> cấm đặt", dat(n) == (False, "khong_co_o_tru"), dat(n))
    n, *_, q, s = ban_tay(ve("xM..x", "###.#")); xem("hốc có 1 ô ngoặt: 1 ô trú là đủ -> cho đặt", dat(n)[0], dat(n))
    n, *_, q, s = ban_tay(ve("xM.....", "#.#####"), bong=[(5, 4, 2.0, 2)]); xem("bóng bên cạnh nổ sau 1 s lây quả sắp đặt: đường ra vẫn kịp hay không phải tính theo 1 s", n.cua._lich([(ô(1, 0), s["t"], 2)])[1].du_bao[-10][0] - s["t"] < 1.1, round(n.cua._lich([(ô(1, 0), s["t"], 2)])[1].du_bao[-10][0] - s["t"], 2))
    n, *_, q, s = ban_tay(ve("xM...", "####."), bong=[(7, 4, 2.4, 4)]); xem("dây chuyền + đường ra dài: quả bên cạnh còn 0,5 s -> cấm đặt thêm", not dat(n)[0], dat(n))
    n, *_, q, s = ban_tay(ve("M....", "####.", "####."), bong=[(4, 4, 1.0, 2)]); xem("bóng chặn lối ra duy nhất (không có ô trú): phải báo hết đường / cứu nguy, không duyệt bừa", q.muc == 2 or q.viec == "cuu_nguy", q.viec, q.ly_do)
    n, *_, q, s = ban_tay(ve("M......", "######."), bong=[(6, 4, 1.0, 9)]); xem("bóng ngay cạnh chặn hành lang, sau lưng là ngõ cụt: hết đường", q.muc == 2, q.viec)
    n, *_, q, s = ban_tay(ve(".....", "##M##", ".....",), bong=[(3, 4, 2.0, 9), (3, 6, 1.4, 9)]); xem("giữa 2 hàng sắp nổ (2 đợt): trú ở ô giữa, chỉ rời sau khi tia tan", q.duong[0] == ô(2, 1) and q.muc == 0 and (q.dich == ô(2, 1) or n.kq.sach[q.dich] - s["t"] > 1.8), q.viec, o_(q.dich), q.muc)
    # đi qua ô chưa nổ: hành lang dọc cắt qua hàng sắp nổ. Mình ở trên, muốn sang dưới (món Ultra)
    def qua(tuoi, toc=6):
        n, *_, q, s = ban_tay(ve("..M..", ".....", ".....", "xx.xx"), bong=[(3, 6, tuoi, 9)], do=[(5, 7, 4)], toc=toc); return n, q, s
    n, q, s = qua(1.0); xem("đi qua hàng còn ~2 s mới nổ: qua kịp -> đi", q.viec == "nhat" and len(q.duong) > 1 and n.kq.sach.get(ô(2, 3), MAI) - s["t"] < 1.2, q.viec, round(n.kq.sach.get(ô(2, 3), MAI) - s["t"], 2), "dư", round(q.du, 2))
    n, q, s = qua(2.65); a = n.kq.sach.get(ô(2, 3), MAI) - s["t"]; xem("hàng còn ~0,3 s: không kịp -> phải chờ tan tia", a > 0.9, round(a, 2))
    han = None
    for k in range(100, 290):
        n, q, s = qua(k / 100)
        if n.kq.sach.get(ô(2, 3), MAI) - s["t"] > 0.9: han = k / 100; break
    so = SoDo(); n, q, s = qua(han - 0.01); tre = n.san.khoang[ô(2, 2)][0][0] - s["t"]; xem("sát biên: lần cuối còn cho qua thì dư >= du_qua", n.kq.du(ô(2, 3)) >= n.ts["du_qua"] - 1e-6, f"tuổi bóng {han - 0.01:.2f}, dư {n.kq.du(ô(2, 3)):.3f} s")
    n, *_, q, s = ban_tay(ve("..M..", ".....", ".....", "xx.xx"), bong=[(3, 6, 1.0, 9), (7, 6, 2.65, 9)], do=[(5, 7, 4)]); a = n.kq.sach.get(ô(2, 3), MAI) - s["t"]; xem("quả kế bên nổ lây làm hàng nổ sớm: không được qua dù quả mình nhìn còn 2 s", a > 0.9, round(a, 2))
    n, *_, q, s = ban_tay(ve("..M..", ".....", ".....", "xx.xx"), bong=[(3, 6, 2.9, 1), (4, 6, 2.9, 1), (5, 4 + 8, 0.2, 9)], do=[(5, 7, 4)]); ks = n.san.khoang[ô(2, 2)]; a = n.kq.sach.get(ô(2, 3), MAI) - s["t"]; xem("đợt 1 tan rồi mới qua (không qua lúc đang cháy)", ks and a * 1 > ks[0][1] - s["t"] - 0.3, round(a, 2), [(round(p - s["t"], 2), round(z - s["t"], 2)) for p, z in ks])
    # giữa 2 đợt: đợt 1 nổ sau ~0,1 s, đợt 2 sau ~2,9 s trên cùng ô; hành lang dọc kín nên chỉ qua được trong khe
    n, *_, q, s = ban_tay(ve("##M##", "##.##", ".....", "##.##", "##.##"), bong=[(3, 6, 2.85, 9)], do=[(5, 8, 4)]); n.cua.da_bam_space(ô(0, 2), s["t"] - 0.01, 9); san = n.cua.moi_nhip(n.ban, n.tam, s["t"]); kq = san.tim2(n.ban.minh.x, n.ban.minh.y)
    ks = san.khoang[ô(2, 2)]; xem("hai quả cùng chỗ / cùng hàng: lịch gộp đúng đợt", len(ks) >= 1, [(round(p - s["t"], 2), round(z - s["t"], 2)) for p, z in ks])
    from duong import San
    san.khoang[ô(2, 2)] = [[s["t"] + 0.1, s["t"] + 1.0], [s["t"] + 2.4, s["t"] + 3.3]]; san.sach_tu[ô(2, 2)] = s["t"] + 3.3; kq = san.tim2(n.ban.minh.x, n.ban.minh.y); a = kq.sach.get(ô(2, 4), MAI) - s["t"]; xem("khe giữa 2 đợt rộng 1,4 s: qua trong khe", 1.0 < a < 2.4, round(a, 2))
    san.khoang[ô(2, 2)] = [[s["t"] + 0.1, s["t"] + 1.0], [s["t"] + 1.2, s["t"] + 2.1]]; san.sach_tu[ô(2, 2)] = s["t"] + 2.1; kq = san.tim2(n.ban.minh.x, n.ban.minh.y); a = kq.sach.get(ô(2, 4), MAI) - s["t"]; xem("khe giữa 2 đợt hẹp 0,2 s (thân cần 0,20 s + biên 0,03): không qua, chờ hết đợt 2", a > 2.1, round(a, 2))
    n, *_, q, s = ban_tay(ve("..M..", ".....", ".....", "xx.xx"), bong=[(3, 6, 1.0, 9)], do=[(5, 7, 4)]); b = next(iter(n.ban.bong.values())); b.a = None; san = n.cua.moi_nhip(n.ban, n.tam, s["t"]); kq = san.tim2(n.ban.minh.x, n.ban.minh.y); xem("bóng không rõ giờ đặt: không được đi qua tia của nó", kq.sach.get(ô(2, 3), MAI) - s["t"] > 1.5, round(kq.sach.get(ô(2, 3), MAI) - s["t"], 2))
    n, *_, q, s = ban_tay(ve("M.....", "......"), lech=(0, 12), bong=[(8, 5, 2.95, 9)]); xem("thân lệch xuống 12 px ngay trên hàng sắp nổ: phải đi lên / ra, không coi là sạch", not n.san.sach_diem(*[n.ban.minh.x, n.ban.minh.y], s["t"]) and q.huong == 3, "hướng", q.huong)
    n, *_, q, s = ban_tay(ve("xM.", "#.."), do=[(5, 4, 11)]); xem("món hại không làm kẹt: không đi vào khi còn lối khác", ô(2, 0) not in q.duong, [o_(i) for i in q.duong])
    xem("mọi ca đều giữ >= 1 hướng", all(ban_tay(ve(*h))[3].huong is not None for h in (("M",), ("M.",), ("xMx",), ("x", "M", "x"), ("...", ".M.", "..."))))
    # đi theo phím trên bàn đứng yên: chỉ chuyển động của chính mình (tốc, trễ phím, chặn tường), không có máy
    loi_di = 0
    for toc in (6, 8, 10):
        n, ban, tam, q, s = ban_tay(ve("M....", "#x#x.", ".....", ".x#x.", "....."), do=[(3, 8, 4)], toc=toc); h = None; x, y = ban.minh.x, ban.minh.y; den = None; dem0 = 0; cho = []
        for k in range(700):
            t = s["t"] + 0.0083; s = {**s, "t": t, "gio": s["gio"] + 0.0083}; s["nguoi"] = [{**s["nguoi"][0], "x": x, "y": y, "x2": x, "y2": y}]; m = ban.mau._replace(t=t, gio=s["gio"], nguoi=(ban.mau.nguoi[0]._replace(x=x, y=y, x2=x, y2=y),)); sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); q = n.quyet(ban, tam, s, sks, h)
            dem0 += q.huong is None; cho.append(q.huong); h = q.huong; an = cho[-2] if len(cho) > 1 else None
            if an is not None:
                i = o_cua(x, y); cx, cy = tam_px(i); dc, dr = VEC[an]; d = 33.3 * toc * 0.0083; e = (x - cx) * dc + (y - cy) * dr; j = next((j for g, j in BEN[i] if g == an), None)
                if j is None or ban.luoi[j] != "0": d = min(d, max(0.0, -e))
                x += dc * d; y += dr * d
            if o_cua(x, y) == 8 * COT + 3: den = k * 0.0083; break
        ly = 4 * 40 * 3 / (33.3 * toc); xem(f"đi theo phím tốc {toc}: tới món (12 ô)", den is not None and den < ly * 1.35 + 0.15 and not dem0, f"{den} s, lý thuyết {ly:.2f}")
    for e in (8.2, -8.2, 0.0, 15.0):                # hốc 3 ô kín, chỉ còn cách đẩy thùng; đang ép tường trên, lệch tâm (trận 3 ngày 18/12 kẹt 29 s)
        n, ban, tam, q, s = ban_tay(["xxxxxxxx.M.xxxx", "x#xxxxxxxxxxx#x", "xxxxxxxx.x.xxxx"] + ["xxxxxxxxxxxxxxx"] * 10, lech=(e, 0)); h = 3; x, y = ban.minh.x, ban.minh.y; xuong = None
        for k in range(150):
            t = s["t"] + 0.0083; s = {**s, "t": t, "gio": s["gio"] + 0.0083}; s["nguoi"] = [{**s["nguoi"][0], "x": x, "y": y, "x2": x, "y2": y}]; m = ban.mau._replace(t=t, gio=s["gio"], nguoi=(ban.mau.nguoi[0]._replace(x=x, y=y, x2=x, y2=y),)); sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); q = n.quyet(ban, tam, s, sks, h); h = q.huong; i = o_cua(x, y); cx, cy = tam_px(i)
            if h == 2 and abs(x - cx) <= 9: xuong = k * 0.0083; break
            if h < 2: x += VEC[h][0] * 1.7
        xem(f"hốc kín, lệch {e}: ép thùng xuống trong 0,8 s", xuong is not None and xuong < 0.8, q.viec, q.ly_do, xuong)
    # rung phím: 2 nhịp tính / 1 khung hình (như game thật), đứng trú 1 ô có lối 2 bên + rẽ góc: không được bấm quá dày
    for ten, hang, bong in (("trú trong ô hai bên trống", ve("xxxxx", "..M..", "xxxxx"), [(3, 4, 0.5, 1)]), ("bàn trống, rảnh việc", ve(".....", ".....", "..M..", "....."), [])):
        for toc in (6, 10):
            n, ban, tam, q, s = ban_tay(hang, bong=bong, toc=toc); h = None; x, y = ban.minh.x, ban.minh.y; bam = 0; qd = 0; hs = []
            for k in range(720):
                if k % 2 == 0 and h is not None:
                    i = o_cua(x, y); cx, cy = tam_px(i); dc, dr = VEC[h]; d = 33.3 * toc * 0.0083; e = (x - cx) * dc + (y - cy) * dr; j = next((j for g, j in BEN[i] if g == h), None)
                    if j is None or ban.luoi[j] != "0": d = min(d, max(0.0, -e))
                    x += dc * d; y += dr * d
                t = s["t"] + 0.00415; s = {**s, "t": t, "gio": s["gio"] + 0.00415}; s["nguoi"] = [{**s["nguoi"][0], "x": x, "y": y, "x2": x, "y2": y}]; m = ban.mau._replace(t=t, gio=s["gio"], bong=(), nguoi=(ban.mau.nguoi[0]._replace(x=x, y=y, x2=x, y2=y),)); sks = ban.cap_nhat(m); tam.cap_nhat(ban, sks); q = n.quyet(ban, tam, s, sks, h)
                bam += q.huong != h; h = q.huong
            xem(f"{ten}, tốc {toc}: <= 22 lần bấm / giây", bam / 3 <= 22, f"{bam / 3:.0f} / giây")
    print(f"\n{'ĐẠT HẾT' if not loi else 'CÒN SAI: ' + '; '.join(loi)}"); return not loi


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--ban-ghi", nargs="*"); ap.add_argument("--ban-tay", action="store_true"); a = ap.parse_args()
    if a.ban_tay: kiem_ban_tay()
    if a.ban_ghi is not None: cham_ban_ghi(a.ban_ghi or sorted(glob.glob(os.path.join(D, "..", "do_dac", "ban_ghi", "*.jsonl.gz"))))
