"""VÒNG CHƠI + ĐIỂM VÀO của não chuyên nghiệp (HLM36, tên trong trận xHyo).

    python nao_pro/vong_pro.py --choi PID --so N [--giu-phong] [--cua-so] [--cho-xem]   chơi thật N trận: Thuyền Chiến 15, 4 máy Cực khó
    python nao_pro/vong_pro.py --xem FILE                                                tính lại trên bản ghi, không gửi phím
Bản ghi: do_dac/ban_ghi/<giờ>_pro.jsonl.gz. Hết trận tự chạy mo_tran.py (đòn, nguồn dính) + nao/mo_xe.py (mình dính vì sao).
"""
import argparse, hashlib, json, os, signal, subprocess, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__)); NAO = os.path.join(D, "..", "nao")
for p in (NAO, D):
    if p not in sys.path: sys.path.insert(0, p)
import choi
from choi import VongChoi, DungLai, in_log
from nao_pro import NaoPro
from vat_pham import VatPham

TEN = "xHyo"
BAN = hashlib.md5(b"".join(open(os.path.join(x, f), "rb").read() for x in (D, NAO) for f in sorted(os.listdir(x)) if f.endswith((".py", ".json")))).hexdigest()[:8]      # dấu bản code: để biết cả lô cùng 1 bản


def doc_tsp():
    with open(os.path.join(D, "thong_so_pro.json"), encoding="utf-8") as f: return json.load(f)


class NguonMauPro(choi.NguonMau):
    """luồng đọc giao mẫu xong thì ĐỢI não tính + gửi phím rồi mới nén / ghi file: hai luồng không tranh GIL (p99 mẫu -> phím). Não rảnh hoặc quá 12 ms thì không đợi"""
    def __init__(self, g):
        super().__init__(g); truoc = g.doc.doc; self.xong = threading.Event(); self.xong.set()

        def doc():
            s = truoc()
            if s is not None and self.cho_mau: self.cho_mau = False; self.xong.clear(); self.xong.wait(0.012)
            return s
        g.doc.doc = doc

    cho_mau = False
    def cho(self, t, gioi_han=1.0):
        self.cho_mau = True; self.xong.set(); s = super().cho(t, gioi_han); self.cho_mau = False; return s


class VatPhamPro(VatPham):
    """Sâm trước, rồi Radar; bị nhốt thì chờ pet ~0,12 s mới Kim"""
    nao = None
    def nhip(self, qd, ban, o_do, tui, now, soi=()):
        if ban.mau.gio < 0.1: return None                                  # đang đếm ngược: game từ chối món
        if qd.viec == "nhot":
            if not self.nao.kim_ngay(now, ban): return None
            o = super().nhip(qd, ban, o_do, tui, now, soi)
            if o: self.nao.t_kim_bam = now
            return o
        if ban.mau.gio < 4 and self.nao.tt.sam_tu is None and self.lan.get("ginseng", 0) < 4 and tui.get("ginseng", 0) > 0:
            if now - self.t_bam.get("ginseng", -9) < 0.35: return None
            self.t_bam["ginseng"] = -9.0; o = self._bam("ginseng", o_do, tui, now)
            if o: self.nao.tt.sam_bam = now; return o
        return super().nhip(qd, ban, o_do, tui, now, soi) if now - self.t_bam.get("ginseng", -9) > 0.1 else None


class VongPro(VongChoi):
    def __init__(self, dk, cs=None, ten_nguon="", su_kien=None, xem=False, tsp=None):
        super().__init__(dk, cs, ten_nguon, su_kien, xem); self.tsp = tsp or doc_tsp(); self.nao = NaoPro(self.so, self.ts, self.tsp, self._sk, xem)
        self.so_nhot = 0; self.nhot_cu = False
        if self.tsp["danh"]: self.vp = VatPhamPro(self.ts); self.vp.nao = self.nao

    def _sk(self, ten, **kw):
        self.sk(ten, **kw)
        if ten == "pro_don" and kw["kieu"] not in ("farm",): self.nhat_ky.append(f"[{kw['gio']:5.1f}] THẢ {kw['kieu']} p {kw['p']} báo trước {kw['truoc']} s")

    def xu_ly(self, s, kieu_bong=None, o_do=(), mau=None):
        self.nao.dat_do(o_do, s.get("tui") or {}); tiep = super().xu_ly(s, kieu_bong, o_do, mau); n = bool(self.ban.minh and self.ban.minh.nhot); self.so_nhot += n and not self.nhot_cu; self.nhot_cu = n
        if not self.xem:
            for mon in self.nao.bam: self.dk.mon(list(o_do).index(mon) + 1); self.sk("dung_mon", mon=mon, o=list(o_do).index(mon) + 1)
        return tiep


def choi_that(a):
    choi.TEN_NHAN_VAT = TEN; choi.VongChoi = VongPro; choi.NguonMau = NguonMauPro; PhongDo = choi.nap_phong(); os.environ["NHAN_VAT"] = a.nhan_vat
    sys.setswitchinterval(0.0005); choi.uu_tien(); ph = PhongDo(a.choi, "hlm36"); cs = choi.CuaSoNhanh() if a.cua_so else None; nd = None if a.cho_xem else choi.NguoiDung(a.choi); guc = 0; mo = []
    try:
        for i in range(a.so):
            if not ph.dung(4, "cuc_kho", moi=i == 0 and ph.trong_phong() and not a.giu_phong): in_log("dựng phòng hỏng, dừng"); return 1
            f = os.path.join(D, "..", "do_dac", "ban_ghi", time.strftime("%Y%m%d_%H%M%S") + "_pro.jsonl.gz"); in_log(f"trận {i + 1}/{a.so}, bản code {BAN}")
            v = choi.mot_tran(a.choi, ph, cs, f, nd)
            if v is None: return 1
            mo.append(f); sys.stdout.flush()
            if v.so_nhot >= 2: raise DungLai(f"mình bị nhốt {v.so_nhot} lần trong 1 trận")
            in_log(f"về phòng: {ph.cho_phong(30)}"); guc = guc + 1 if v.guc else 0
            if guc >= 2: raise DungLai("gục 2 trận liền")
        return 0
    except DungLai as e: in_log(f"DỪNG CẢ ĐỢT: {e}"); return 3
    finally:
        for f in mo: [subprocess.call(["nice", "-n", "10", sys.executable, x, f]) for x in (os.path.join(D, "mo_tran.py"), os.path.join(NAO, "mo_xe.py"))]      # mổ SAU cả lô: không tranh CPU lúc đang đánh
        if nd: nd.song = False
        if cs: cs.dong()


def xem(f, tsp=None, im=False):
    from doc import NguonPhatLai
    from giu_phim import DieuKhien
    ng = NguonPhatLai(f, 0); v = VongPro(DieuKhien(), None, "xem", lambda ten, **k: None if im else print(ten, k), xem=True, tsp=tsp)
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        v.xu_ly(ng.s, mau=m)
    ds = sorted(v.tinh); print(f"{os.path.basename(f)}: tính p50 {ds[len(ds) // 2] * 1e3:.2f} p99 {ds[int(len(ds) * .99)] * 1e3:.2f} ms") if ds else None; return v


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--choi", type=int); ap.add_argument("--xem"); ap.add_argument("--so", type=int, default=2); ap.add_argument("--giu-phong", action="store_true"); ap.add_argument("--cua-so", action="store_true"); ap.add_argument("--cho-xem", action="store_true"); ap.add_argument("--nhan-vat", default="sieu_lucy,sieu_thien_su"); a = ap.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try: sys.exit(choi_that(a) if a.choi else xem(a.xem) and 0)
    except KeyboardInterrupt: sys.exit(130)
