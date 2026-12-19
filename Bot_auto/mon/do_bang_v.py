"""THƯỚC ĐO bảng V (chỉ đọc bản ghi, phím giả, không đụng game).

    python do_bang_v.py dem FILE...                              # bản ghi thật: lệnh đặt không có Space, giờ khoá bảng, món bấm mà túi không vơi, Radar / Sâm / Kính ăn lúc nào
    python do_bang_v.py phat boss|pro FILE --nao DIR [--noi] [--don] [--gom] [--doi ginseng:9,scanner:13] [--tu 0 --den 60]
        phát lại ĐÚNG GIỜ THẬT với phím giả (bảng V mở thật 0,2-0,35 s ở luồng riêng). DIR = thư mục não (nao_boss_moi, nao_pro hoặc bản đóng băng); mon/ luôn lấy bản đang nằm cạnh file này.
        --noi: gọi bang_v.noi_vong (bản sửa); --don: đưa thêm cờ "đang dở đòn" của não; --gom: Sâm + Radar + Kính bấm liền 1 lần khoá, boss chết thì thôi Radar (như san_boss/nick.py);
        --doi: coi như món đã đổi sang ô đó (thử cách xếp ô khác). In: lệnh đặt, Space bị nuốt (phải = 0), sổ não lệch với phím thật, số ô Kính nhận được, p50 / p99 nhịp
Chạy qua do_dac/nang.sh; mỗi lệnh phat nên <= 60 s trận."""
import gzip, json, os, sys, time
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(D, ".."))
THU_DONG = ("radar", "scanner", "ginseng")


def doc(f):
    try:
        with gzip.open(f, "rt") as h:
            for l in h:
                try: yield json.loads(l)
                except ValueError: continue
    except (EOFError, OSError): return


def dem(fs):
    T = dict(dat=0, mat=0, mat_v=0, v=0, v_s=0.0, bam=0, hut=0); print("trận | đặt / mất Space (trong bảng V) | bảng V lần / s | món thụ động bấm / không ăn | Sâm ăn, Radar có, Kính có ô (giây) | lệnh mất")
    for f in fs:
        gio = 0.0; t = 0.0; dat = []; sp = []; v = []; bam = []; tui = {}; voi = []; moc = {}; toc0 = None; chet = None; man = None; nguoi = ()
        for d in doc(f):
            if "phim" in d:
                if d["phim"] == [49, 1]: sp.append(d["t"])
                continue
            k = d.get("sk")
            if k:
                if k == "dat": dat.append((d["t"], gio, d["o"]))
                elif k == "bang_v": v.append((d["t"] - d["dai"], d["t"], d["mon"], d["xong"]))
                elif k in ("dung_mon", "pro_bam") and d.get("mon") in THU_DONG: bam.append((d["t"], gio, d["mon"], d.get("cach")))
                elif k in ("boss_chet", "boss_het") and chet is None: chet = gio
                continue
            if d.get("gio") is not None: gio = d["gio"]; t = d["t"]
            man = d.get("man", man); nguoi = d.get("nguoi", nguoi)                             # bản ghi chỉ ghi trường ĐỔI
            if d.get("tui"):
                for m in THU_DONG:
                    if d["tui"].get(m, 0) < tui.get(m, 0): voi.append((t, m))
                tui = d["tui"]
            m = next((n for n in nguoi or () if n[0]), None)
            if m and man == 4 and 0 < gio < 30:
                toc0 = m[17] if toc0 is None else toc0
                if "sam" not in moc and m[17] is not None and toc0 is not None and m[17] > toc0: moc["sam"] = gio
                if "radar" not in moc and (m[20] or 0) > 0: moc["radar"] = gio
            if "kinh" not in moc and d.get("soi") and man == 4 and gio > 0.1: moc["kinh"] = gio
        mat = [(round(g, 2), o % 15, o // 15, next((m for a, b, m, _ in v if a - 0.01 <= tt <= b + 0.01), "-")) for tt, g, o in dat if not any(abs(tt - x) <= 0.03 for x in sp)]
        hut = [(round(g, 2), m, c) for tt, g, m, c in bam if not any(m == m2 and -0.05 <= t2 - tt <= 1.0 for t2, m2 in voi)]
        T["dat"] += len(dat); T["mat"] += len(mat); T["mat_v"] += sum(x[3] != "-" for x in mat); T["v"] += len(v); T["v_s"] += sum(b - a for a, b, *_ in v); T["bam"] += len(bam); T["hut"] += len(hut)
        print(os.path.basename(f)[9:19], f"| {len(dat)} / {len(mat)} ({sum(x[3] != '-' for x in mat)}) | {len(v)} / {sum(b - a for a, b, *_ in v):.2f} | {len(bam)} / {len(hut)} |", " ".join(f"{k} {moc[k]:.2f}" for k in ("sam", "radar", "kinh") if k in moc), "|", mat[:6], ("| không ăn: " + str(hut[:5]) + (f" ... (boss gục giây {chet:.1f})" if chet else "")) if hut else "")
    print(f"TỔNG {len(fs)} trận: đặt {T['dat']}, mất Space {T['mat']} (trong bảng V {T['mat_v']}); bảng V {T['v']} lần {T['v_s']:.1f} s; món thụ động bấm {T['bam']}, không ăn {T['hut']}")


class PhimGia:
    """nhớ giờ Space xuống; bam() ngủ đúng số giây như phím thật"""
    def __init__(self): self.sp = []; self.v = 0
    def bam(self, ma, giu=0): self.v += ma == 9; time.sleep(giu)
    def huong(self, ma): pass
    def xuong(self, ma): self.sp.append(time.perf_counter()) if ma == 49 else None
    def len(self, ma): pass
    def nha_het(self): pass
    def dong(self): pass


def phat(a):
    N = os.path.abspath(a.nao); sys.path[:0] = [os.path.join(R, "nao"), os.path.join(R, "do_dac"), N, D]      # mon/ đang nằm đây thắng mon/ đóng băng cạnh não
    import bang_v
    from doc import NguonPhatLai
    from giu_phim import DieuKhien
    dk = DieuKhien(); p = dk.p = PhimGia(); sk = []; od = next((d["o_do"] for d in doc(a.file) if d.get("sk") == "vao_tran"), None); gh = [0.0]; ghi = lambda t, **k: sk.append((time.perf_counter(), t, {**k, "_gio": gh[0]}))
    if a.kieu == "boss":
        from vong_boss import VongBoss
        v = VongBoss(dk, None, "", ghi, dong_doi=("xyztt",), danh=True); don = lambda: bool(v.nao.don.buoc or v.nao.cua.xa_minh)
    else:
        from vong_pro import VongPro
        v = VongPro(dk, None, "", ghi); don = lambda: bool(v.nao.mon.buoc or v.nao.mon.kip or v.nao.cua.xa)
    for x in (a.doi or "").split(","):
        if x: m, k = x.split(":"); i, j = od.index(m), int(k) - 1; od[i], od[j] = od[j], od[i]
    if a.noi: bang_v.noi_vong(v, don if a.don else None, **(dict(ngung=lambda: getattr(v.nao, "t_chet", None) is not None, gom=("ginseng", "radar", "scanner")) if a.gom else {}))
    ng = NguonPhatLai(a.file, 0); t0 = w0 = None; ms = []; lech = 0; kinh = (0, 0.0); kinh_cuoi = 0.0; tu_choi = 0; bam0 = v.bm.bam
    def bam(mon, o_do, ctrl=None):
        nonlocal tu_choi
        r = bam0(mon, o_do, ctrl); tu_choi += r is None and mon in list(o_do)[8:] and ctrl != mon; return r
    v.bm.bam = bam
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        s = dict(ng.s); g = gh[0] = s.get("gio") or 0
        if s["man"] != 4 or g < a.tu or not s.get("nguoi"): continue
        if g > a.den: break
        if t0 is None: t0 = s["t"]; w0 = time.perf_counter()
        cho = w0 + s["t"] - t0 - time.perf_counter()
        if cho > 0: time.sleep(cho)
        s["t"] = x = time.perf_counter(); n = len(p.sp); v.xu_ly(s, mau=m._replace(t=x), o_do=od); ms.append(time.perf_counter() - x)
        if v.q is not None and v.q.space != (len(p.sp) > n): lech += 1                         # não ghi "đã bấm Space" mà phím không đi (hoặc ngược lại)
        k = len(v.nao.soi or {})
        if k > kinh[0]: kinh = (k, g)
        if k: kinh_cuoi = g
    time.sleep(0.4); dat = [t for t, n, k in sk if n == "dat"]; mat = [t for t in dat if not any(abs(t - x) < 0.03 for x in p.sp)]; ms.sort(); bv = [(k["mon"], k["dai"], "xong" if k["xong"] else "huỷ") for t, n, k in sk if n == "bang_v"]; luc = " ".join(f"{k['mon']} {k['_gio']:.2f}" for t, n, k in sk if n == "bang_v" and k["mon"] in THU_DONG and k["xong"] and k["_gio"] < 6)
    print(os.path.basename(a.file)[9:19], a.kieu, os.path.basename(N), "CÓ NỐI" + (" + cờ đòn" if a.don else "") + (" + gom" if a.gom else "") if a.noi else "như cũ", f"| giây {a.tu:g}-{a.den:g}, {len(ms)} nhịp p50 {ms[len(ms) // 2] * 1e3:.1f} p99 {ms[int(len(ms) * .99)] * 1e3:.1f} ms | đặt {len(dat)}, không có Space {len(mat)}, Space bị nuốt {getattr(dk, 'nuot_space', '?')}, sổ lệch phím {lech} nhịp"
          f" | bảng V {len(bv)} lần {sum(x[1] for x in bv):.2f} s {[x[0] for x in bv]}, bị khoan {tu_choi} lượt, đầu trận xong lúc (giây trận): {luc} | Kính: nhiều nhất {kinh[0]} ô lúc {kinh[1]:.1f}, còn ô tới giây {kinh_cuoi:.1f} (thùng vỡ thì hết)")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest="lenh", required=True)
    x = sub.add_parser("dem"); x.add_argument("file", nargs="+")
    x = sub.add_parser("phat"); x.add_argument("kieu", choices=("boss", "pro")); x.add_argument("file"); x.add_argument("--nao", required=True); x.add_argument("--noi", action="store_true"); x.add_argument("--don", action="store_true"); x.add_argument("--gom", action="store_true"); x.add_argument("--doi"); x.add_argument("--tu", type=float, default=0.0); x.add_argument("--den", type=float, default=60.0)
    a = ap.parse_args(); dem(a.file) if a.lenh == "dem" else phat(a)
