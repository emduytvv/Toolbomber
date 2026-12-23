"""SO TAT = NEN: chay CUNG canh va CUNG luot dien tap qua hai cay code, so tung quyet dinh, tung phim / Space / mon gui ra va tung dong log. Khong dung game. Khac 0 dong thi ma 0, khac thi ma 1, khong du mau thi ma 2.

    do_dac/nang.sh PY do_dac/thu_nua_o/di_ray/so_tat.py --nen /duong/dan/cay_nen/Bot_auto [--moi /duong/dan/cay_moi/Bot_auto] [--tran 232433 100307] [--moc 20 60 100 140] [--dai 5] [--hat 1000 1001] [--giay 60] [--bat-moi] [--ra THU_MUC]
      --moi      mac dinh = cay chua script nay        --bat-moi  bat khoa nua_o.ray.bat o cay MOI (buoc 0: khung rong nen van phai 0 dong khac)
Moi cay chay trong tien trinh rieng, dung ban canh / dien tap CUA CHINH no. PYTHONHASHSEED = 0; bien VA_VAT (neu dat) ap cho ca hai cay."""
import argparse, itertools, json, os, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__))


def ghi(a):
    """tien trinh con: chay o cay a.ghi, in moi thu ra tep a.tep"""
    cay = a.ghi; sys.path[:0] = [os.path.join(cay, "nao_pro", "do"), os.path.join(cay, "nao_pro"), os.path.join(cay, "nao")]; sys.dont_write_bytecode = True
    import vong_pro
    if a.bat_moi: import ray_nao; vong_pro.doc_tsp = ray_nao.bat_khoa(vong_pro.doc_tsp)
    f = open(a.tep, "w", encoding="utf-8"); V = vong_pro.VongPro; xl, kh = V.xu_ly, V.__init__; n = [0]
    ra = lambda *z: print(json.dumps(z, ensure_ascii=False, default=lambda o: sorted(map(str, o)) if isinstance(o, (set, frozenset)) else str(o)), file=f)
    def khoi(self, dk, cs=None, ten_nguon="", su_kien=None, *b, **k):
        def sk(ten, **kw): ra("LOG", ten, kw); return su_kien(ten, **kw) if su_kien else None
        kh(self, dk, cs, ten_nguon, sk, *b, **k); ra("NAO", [c.__name__ for c in type(self.nao).__mro__ if c.__name__ != "NaoRay"][0])
    def xu_ly(self, s, *b, **k):
        r = xl(self, s, *b, **k); m = self.ban.minh; n[0] += 1
        ra("NHIP", round(s["t"], 4), m and (round(m.x, 3), round(m.y, 3)), self.q and tuple(self.q), self.dk.giu, getattr(self.dk, "sp", None), list(getattr(self.dk, "ms", ())), list(self.nao.bam), r); return r
    V.__init__, V.xu_ly = khoi, xu_ly
    import canh, glob
    for t in a.tran:
        c = canh.Canh(sorted(glob.glob(os.path.join(cay, "do_dac", "ban_ghi", f"2026*_{t}_pro.jsonl.gz")))[0])
        for g in a.moc: ra("CANH", t, g); r = c.chay(g, a.dai); ra("KQ", r and (r.dinh, r.het_duong, r.goc, r.sat, r.phu_cuoi, round(r.x, 3), round(r.y, 3)))
    if a.hat:
        sys.argv = ["dien_tap_dinh.py", "0", "0"]; import dien_tap, dien_tap_dinh as dd, contextlib, io
        for h in a.hat:
            ra("DIEN_TAP", h); dd.DH.n = 0; dd.DH.buoc = (15e-6, 40e-6, 90e-6, 200e-6)[h % 4]
            with contextlib.redirect_stdout(io.StringIO()): d = dien_tap.chay(a.giay, h, True)
            d.pop("p99_ms", None); ra("KQ", dict(sorted(d.items())))
    ra("HET", n[0]); f.close()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--nen"); ap.add_argument("--moi", default=os.path.abspath(os.path.join(D, "..", "..", ".."))); ap.add_argument("--tran", nargs="*", default=["232433", "100307"]); ap.add_argument("--moc", nargs="*", type=float, default=[20.0, 60.0, 100.0, 140.0])
    ap.add_argument("--dai", type=float, default=5.0); ap.add_argument("--hat", nargs="*", type=int, default=[1000]); ap.add_argument("--giay", type=float, default=60.0); ap.add_argument("--bat-moi", action="store_true"); ap.add_argument("--ra"); ap.add_argument("--ghi", help=argparse.SUPPRESS); ap.add_argument("--tep", help=argparse.SUPPRESS); a = ap.parse_args()
    if a.ghi: return ghi(a)
    if not a.nen: ap.error("thieu --nen")
    k = a.ra or tempfile.mkdtemp(prefix="so_tat_"); os.makedirs(k, exist_ok=True); ps = []; tep = []
    for ten, cay in (("nen", a.nen), ("moi", a.moi)):
        cay = os.path.abspath(cay); p = os.path.join(k, ten + ".jsonl"); tep.append(p); g = lambda *z: subprocess.run(["git", "-C", cay, *z], capture_output=True, text=True).stdout.strip()
        print(ten, cay, g("rev-parse", "--short", "HEAD"), "sua chua commit:", len(g("status", "--short", "--", "nao_pro", "nao", "mon").splitlines()), flush=True)
        lenh = [sys.executable, os.path.abspath(__file__), "--ghi", cay, "--tep", p, "--dai", str(a.dai), "--giay", str(a.giay), "--tran", *a.tran, "--moc", *map(str, a.moc), "--hat", *map(str, a.hat)] + (["--bat-moi"] if a.bat_moi and ten == "moi" else [])
        ps.append(subprocess.Popen(lenh, env={**os.environ, "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1"}))
    ma = [p.wait() for p in ps]
    if any(ma): print("KHONG CHAY XONG, ma", ma); return 2
    A, B = (open(p, encoding="utf-8").read().splitlines() for p in tep); khac = [(n, x, y) for n, (x, y) in enumerate(itertools.zip_longest(A, B), 1) if x != y]; dem = lambda ten: sum(l.startswith(f'["{ten}"') for l in A)
    nh = dem("NHIP"); print(f"nen {len(A)} dong, moi {len(B)} dong: {nh} nhip, {dem('LOG')} dong log, {dem('CANH')} canh, {dem('DIEN_TAP')} luot dien tap | KHAC {len(khac)} dong | {k}")
    for n, x, y in khac[:3]: print(f"  dong {n}\n    nen {str(x)[:400]}\n    moi {str(y)[:400]}")
    return 1 if khac else 0 if nh else 2


if __name__ == "__main__": sys.exit(main())
