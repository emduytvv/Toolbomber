"""ĐIỂM VÀO của phần tự chơi.

    python nao/choi.py --xem-quyet-dinh FILE.jsonl.gz | PID   tính quyết định, KHÔNG tạo bộ gửi phím (bản ghi hoặc game đang mở, chỉ đọc)
        --toc 1 (phát lại theo giờ thật; 0 = nhanh nhất)   --khong-cua-so
    python nao/choi.py --choi PID --so N                     CHƠI THẬT N trận: dựng phòng Thuyền Chiến 15 (4 máy Cực khó), kiểm Siêu Lucy, chơi, ghi, mổ xẻ
        --giu-phong (dùng luôn phòng đang ở)   --khong-cua-so
Dừng sạch: Ctrl+C / SIGTERM (luôn nhả hết phím). Mỗi game 1 kết nối đọc bộ nhớ DUY NHẤT: bộ ghi (do_dac/ghi.py) đọc, não + cửa sổ dùng chung.
Vòng lặp: bộ ghi có mẫu mới -> bàn -> tầm -> quyết (cửa an toàn) -> gửi phím -> (rảnh) cửa sổ. Bản ghi + phím: do_dac/ban_ghi/<giờ>_choi.jsonl.gz.
"""
import argparse, ctypes, gc, json, os, signal, struct, subprocess, sys, threading, time
from collections import deque
D = os.path.dirname(os.path.abspath(__file__)); DO_DAC = os.path.join(D, "..", "do_dac"); sys.path.insert(0, D); sys.path.insert(1, DO_DAC)
from kieu import SoDo
from doc import NguonPhatLai, mau_tu_s
from ban import Ban
from tam import Tam
from duong import MAI, VEC, BEN, o_, o_cua, tam_px
from viec import BoNao, TEN_VIEC
from giu_phim import DieuKhien, MA_PHIM
from vat_pham import VatPham
import chay, cua_so

TEN_NHAN_VAT = "MxD"                     # tên BLUEE trong trận; khác tên này thì dừng (nhầm nick)
TEN_HUONG = ("phải", "trái", "xuống", "lên")


def uu_tien():
    """luồng đang gọi được máy xếp vào loại phản hồi nhanh (QoS user-interactive): khỏi bị đẩy sang nhân tiết kiệm điện giữa 2 khung hình"""
    try: ctypes.CDLL(None).pthread_set_qos_class_self_np(0x21, 0)
    except Exception: pass


def in_log(s): print(f"{time.strftime('%H:%M:%S')} {s}", flush=True)


class CuaSoNhanh:
    """đẩy khung MỚI NHẤT sang cửa sổ não ở luồng riêng: ống nghẽn thì bỏ khung cũ, không bao giờ chặn vòng chơi"""
    def __init__(self): self.c = chay.CuaSo(); self.k = None; self.ev = threading.Event(); self.song = True; threading.Thread(target=self._vong, daemon=True).start()

    def _vong(self):
        while self.song:
            self.ev.wait(0.5); self.ev.clear(); k, self.k = self.k, None
            if k: self.c.gui(k)

    def gui(self, k): self.k = k; self.ev.set()
    def dong(self): self.song = False; self.ev.set(); time.sleep(0.1); self.c.dong()


class DungLai(Exception): """lý do phải nhả phím và dừng cả đợt"""


class NguonMau:
    """lấy mẫu ngay khi bộ ghi vừa đọc xong (trước lúc nó nén + ghi file), cùng 1 kết nối; bỏ nhịp trùng khung hình"""
    def __init__(self, g):
        self.g, self.s, self.luoi = g, None, None; self.nhanh = False; goc = g.doc.doc

        def doc():
            if not self.nhanh: self.nhanh = True; uu_tien()
            s = goc()
            if s is not None:
                self.luoi = s["luoi"] or self.luoi; y = {**s, "luoi": self.luoi, "tui": (g.s or {}).get("tui") or {}, "khoi": g.khoi, "ten_khoi": g.ten_khoi}
                self.s = y
            return s
        g.doc.doc = doc

    def cho(self, t, gioi_han=1.0):
        """hỏi lại mỗi 0,2 ms thay vì ngủ chờ báo: ngủ giữa 2 khung hình làm nhân CPU nguội, p99 quyết định chậm thêm ~1,5 ms (đo 19/12)"""
        het = time.perf_counter() + gioi_han
        while time.perf_counter() < het:
            s = self.s
            if s is not None and s["t"] > t: return s
            time.sleep(0.0002)
        return None

    @staticmethod
    def trung(a, b): return a is not None and all(a[k] == b[k] for k in ("gio", "nguoi", "bong", "tia", "do", "man", "xong", "luoi"))


class NguoiDung:
    """người dùng bấm vào cửa sổ game (game vừa lên trước cùng): cờ `co` -> bot nhả phím, dừng. Chỉ nhìn thứ tự cửa sổ, không đụng gì."""
    def __init__(self, pid): self.pid, self.co, self.song = pid, False, True; threading.Thread(target=self._vong, daemon=True).start()

    def _truoc(self):
        import Quartz
        for w in Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly | Quartz.kCGWindowListExcludeDesktopElements, 0) or ():
            if w.get("kCGWindowLayer") == 0 and w.get("kCGWindowOwnerPID") != os.getpid(): return w.get("kCGWindowOwnerPID")

    def _vong(self):
        cu = self._truoc()
        while self.song:
            time.sleep(1.0); x = self._truoc()
            if x == self.pid and cu is not None and cu != self.pid: self.co = True
            cu = x


class VongChoi:
    """1 trận: xu_ly(s) nhận trạng thái thô, trả False khi hết trận. dk.p = None thì không gửi gì."""
    def __init__(self, dk, cs=None, ten_nguon="", su_kien=None, xem=False):
        self.so = SoDo(); self.ts = json.load(open(os.path.join(D, "thong_so_choi.json"), encoding="utf-8")); self.ban, self.tam, self.nao = Ban(self.so), Tam(self.so), BoNao(self.so, self.ts, xem)
        self.vp = VatPham(self.ts); self.dk, self.cs, self.ten_nguon, self.sk, self.xem = dk, cs, ten_nguon, su_kien or (lambda *a, **k: None), xem
        self.stt = 0; self.nhat_ky = deque(maxlen=60); self.cu = None; self.t_log = self.t_ve = 0.0; self.dinh = 0; self.tt_cu = (0, 0); self.tre = []; self.tinh = deque(maxlen=400); self.ket = (0.0, 0.0, 0.0); self.nuot = 0; self.h_cu = None; self.q = None; self.t_lech = None; self.guc = False

    def xu_ly(self, s, kieu_bong=None, o_do=(), mau=None):
        t0 = time.perf_counter(); self.stt += 1; ban, dk, nao = self.ban, self.dk, self.nao
        if mau is None:
            tho = (s.get("tho") or {}).get("bong") or (); bst = {b[0]: struct.unpack_from("<i", e, 0x88)[0] for b, e in zip(s["bong"], tho)}
            mau = mau_tu_s(s, self.stt, kieu_bong, bst=bst)
        sks = ban.cap_nhat(mau); self.tam.cap_nhat(ban, sks); q = self.q = nao.quyet(ban, self.tam, s, sks, dk.giu); now = s["t"]
        self.guc = self.guc or bool(ban.minh and ban.minh.guc); self._phim_la(s, now)
        if q.viec == "ngoai": dk.nha_het(); return not (ban.trong_tran and ban.minh and (ban.minh.guc or ban.xong))
        dk.huong(q.huong, nao.tt.dao_phim())
        if q.space: dk.space()
        nao.tt.kiem_dao(now, dk.phim); tui = s.get("tui") or {}
        o = self.vp.nhip(q, ban, list(o_do), tui, now, s.get("soi") or ()) if not self.xem else None
        if o: dk.mon(o); self.sk("dung_mon", mon=o_do[o - 1], o=o)
        nao.soi = self.vp.mon_thung(s.get("soi") or (), ban.luoi, nao.soi, now); dk.nhip(); self._nuot_phim(now, q); t1 = time.perf_counter(); self.tinh.append(t1 - t0)
        if not self.xem: self.tre.append(t1 - now)
        self._ghi(mau, q, sks, now); return True

    def _phim_la(self, s, now):
        """hướng GAME đang nhận (0x7bc418, đã kiểm ĐÚNG 4 trận) khác phím bot giữ > 1 s: kẹt phím hoặc người dùng đang bấm -> dừng"""
        hn = s.get("huong_nhan"); ph = self.dk.phim
        if hn is None or ph is None or self.dk.p is None or s["gio"] < 0.5 or tuple(hn) == VEC[ph] or self.ban.minh is None or self.ban.minh.nhot: self.t_lech = None; return
        self.t_lech = self.t_lech or now
        if now - self.t_lech > 1.0: raise DungLai(f"game nhận hướng {tuple(hn)} khác phím bot giữ {VEC[ph]} quá 1 s (kẹt phím / người dùng bấm)")

    def _nuot_phim(self, now, q):
        """giữ hướng mà 0,3 s không nhúc nhích dù ô trước trống: bấm lại phím đó"""
        m = self.ban.minh; h = q.huong; t, x, y = self.ket
        if abs(m.x - x) + abs(m.y - y) > 1 or h is None or h != self.h_cu or q.viec == "nhot": self.ket, self.h_cu = (now, m.x, m.y), h; return
        j = next((j for d, j in BEN[o_cua(m.x, m.y)] if d == h), None)
        if now - t > 0.3 and j is not None and self.nao.san.luoi[j] == "0" and j not in self.nao.san.bong and m.x and self.ban.mau.gio > 4:
            self.ket = (now, m.x, m.y); self.nuot += 1; self.sk("nuot_phim", huong=h)
            if self.dk.p and self.dk.phim is not None:
                if self.nuot % 2 == 0: self.dk.p.len(MA_PHIM[self.dk.phim])          # lần lẻ: nhấn lại, không nhả; lần chẵn: nhả rồi nhấn
                self.dk.p.xuong(MA_PHIM[self.dk.phim])

    def _ghi(self, mau, q, sks, now):
        ban = self.ban; m = ban.minh; g = f"[{mau.gio:5.1f}] "
        if (m.nhot and not self.tt_cu[0]) or (m.khien and not self.tt_cu[1]): self.dinh += 1; s = g + f"DÍNH #{self.dinh}: " + ("bị nhốt" if m.nhot else "khiên tự động bật") + f" ở {o_(o_cua(m.x, m.y))}"; self.nhat_ky.append(s); in_log(s); self.sk("dinh", so=self.dinh)
        self.tt_cu = (m.nhot, m.khien)
        if q.space: self.nhat_ky.append(g + f"ĐẶT BÓNG ở {o_(o_cua(m.x, m.y))}: {q.so_thung} thùng, còn {q.suat - 1} suất"); self.sk("dat", o=o_cua(m.x, m.y), thung=q.so_thung)
        k = (q.viec, q.dich, q.muc)
        if k != self.cu and (now - self.t_log > 0.15 or q.muc != (self.cu or k)[2]):
            self.cu, self.t_log = k, now; self.nhat_ky.append(g + f"{TEN_VIEC[q.viec]} → {o_(q.dich) if q.dich >= 0 else ''}: {q.ly_do}" + (f" (cửa bác: {q.bac})" if q.bac.startswith("di:") else ""))
            self.sk("qd", viec=q.viec, dich=q.dich, huong=q.huong, muc=q.muc, du=round(min(q.du, 99), 2), duong=q.duong[:10], bac=q.bac)
        if self.cs and now - self.t_ve > 0.1: self.t_ve = now; self.cs.gui(self.khung(mau))

    def khung(self, mau):
        q = self.q; ds = sorted(self.tinh); ve = lambda d: " → ".join(str(o_(i)) for i in d[:9])
        giu = [MA_PHIM[self.dk.giu]] if self.dk.giu is not None else []
        return cua_so.tao_khung(mau._replace(phim_giu=tuple(giu)), self.ban, self.tam, self.nao.cua.lich, self.ten_nguon, self.nhat_ky, self.dinh, (ds[len(ds) // 2] * 1e3, ds[int(len(ds) * .99)] * 1e3),
                                viec=f"{TEN_VIEC[q.viec]}: {q.ly_do}" + (f" · dư {q.du:.2f} s" if q.du < MAI else "") + (" · THU BIÊN" if q.muc == 1 else ""), duong=ve(q.duong), duong_lui=ve(q.lui))


def xem(a):
    cs = None if a.khong_cua_so else CuaSoNhanh(); n = 0; t_in = 0
    try:
        if a.xem_quyet_dinh.isdigit():
            from ghi import BoGhi
            g = BoGhi(int(a.xem_quyet_dinh)); v = VongChoi(DieuKhien(), cs, "TRỰC TIẾP · chỉ xem", xem=True); t = 0.0
            try:
                while g.chay:
                    s = g.cho(lambda s: s["t"] > t, 1.0)
                    if s is None: continue
                    t = s["t"]; s["khoi"], s["ten_khoi"] = g.khoi, g.ten_khoi; v.xu_ly(s, g.kieu_bong, g.doc_o); n += 1
            finally: g.dong()
        else:
            ng = NguonPhatLai(a.xem_quyet_dinh, a.toc); v = VongChoi(DieuKhien(), cs, f"PHÁT LẠI x{a.toc:g} · chỉ xem", xem=True); k = 0
            while True:
                m = ng.lay()
                if m is None:
                    if ng.het: break
                    continue
                v.xu_ly(ng.s, mau=m); n += 1
                if v.nhat_ky and v.nhat_ky[-1] != k: k = v.nhat_ky[-1]; print(k, flush=True)
    finally:
        if cs: cs.dong()
    ds = sorted(v.tinh); in_log(f"xong: {n} mẫu, tính 400 nhịp cuối p50 {ds[len(ds) // 2] * 1e3:.2f} ms, p99 {ds[int(len(ds) * .99)] * 1e3:.2f} ms" if ds else "không có mẫu trong trận")


def mot_tran(pid, ph, cs, file, nd=None):
    """vào trận + chơi tới hết -> VongChoi; None nếu không vào được; DungLai nếu phải dừng cả đợt"""
    from ghi import BoGhi
    g = BoGhi(pid, file); ng = NguonMau(g); dk = None
    try:
        dk = DieuKhien(pid, ghi=g.phim); v = VongChoi(dk, cs, "ĐANG CHƠI", g.su_kien)
        if not ph.vao_tran(dk.p): in_log("không vào được trận (nhân vật không đúng Siêu Lucy / F5 không ăn)"); return None
        s = g.cho(lambda s: s["man"] == 4 and s["nguoi"] and not s["xong"] and s["luoi"] and g.doc_o and g.kieu_bong, 20)
        if s is None: in_log("quá 20 s chưa thấy trận trong bộ nhớ"); return None
        g.su_kien("vao_tran", o_do=g.doc_o, kieu_bong=g.kieu_bong, tui=s["tui"]); minh = next((n for n in s["nguoi"] if n["minh"]), None)
        if minh is None or minh["ten"] != TEN_NHAN_VAT: in_log(f"sai nick trong trận: {minh and minh['ten']} (cần {TEN_NHAN_VAT}): không chơi"); return None
        in_log(f"vào trận, bản ghi {os.path.basename(file)}; ô đồ 1-8 {g.doc_o[:8]}, Radar {s['tui'].get('radar', 0)}, Kính {s['tui'].get('scanner', 0)}"); t = 0.0; gc.collect(); gc.freeze(); gc.disable()
        try:
            cu = None; bo = im = 0
            while True:
                s = ng.cho(t)
                if nd and nd.co: raise DungLai("người dùng bấm vào cửa sổ game")
                if s is None:
                    dk.nha_het(); im += 1; in_log("1 s không có mẫu mới")
                    if im >= 10: raise DungLai("10 s không đọc được game (treo?)")
                    continue
                t = s["t"]; im = 0
                if s["man"] != 4 or s["xong"]: break
                if bo < 3 and ng.trung(cu, s): bo += 1; dk.nhip(); continue
                cu = s; bo = 0
                if not v.xu_ly(s, g.kieu_bong, g.doc_o): break
        except DungLai as e: g.su_kien("dung_lai", ly_do=str(e)); raise
        finally: dk.nha_het(); gc.enable(); gc.unfreeze()
        n = len(v.tre); ds = sorted(v.tre); ht = sorted(v.tinh); g.su_kien("het_tran", dinh=v.dinh, nuot=v.nuot)
        in_log(f"hết trận giờ {s['gio']:.1f}: dính {v.dinh}, nuốt phím {v.nuot}, {n} nhịp" + (f", mẫu→phím p50 {ds[n // 2] * 1e3:.1f} p99 {ds[int(n * .99)] * 1e3:.1f} lớn nhất {ds[-1] * 1e3:.0f} ms, tính p50 {ht[len(ht) // 2] * 1e3:.1f} ms" if n else "") + (f"; món ở ô góc chưa dùng được: {sorted(v.vp.thieu)}" if v.vp.thieu else ""))
        v.guc = v.guc or any(n["minh"] and n["guc"] for n in s["nguoi"]); time.sleep(1.5); return v
    finally:
        if dk: dk.dong()
        g.dong()


def nap_phong():
    """nạp công cụ dựng phòng (train / treo / cap có file trùng tên với nao/, ví dụ cua_so): cất module của não khỏi bảng tên rồi mới nạp"""
    from ghi import BoGhi; from phim import Phim      # noqa: F401  nạp trước, dùng chung
    for k, m in list(sys.modules.items()):
        if os.path.dirname(os.path.abspath(getattr(m, "__file__", None) or "/")) == D and k != "__main__": del sys.modules[k]
    sys.path[:] = [x for x in sys.path if os.path.abspath(x or ".") != D]
    from phong_do import PhongDo
    return PhongDo


def choi(a):
    PhongDo = nap_phong()
    sys.setswitchinterval(0.0005); uu_tien(); ph = PhongDo(a.choi); cs = None if a.khong_cua_so else CuaSoNhanh(); mo = []; nd = None if a.cho_xem else NguoiDung(a.choi); guc = 0
    try:
        for i in range(a.so):
            if not ph.dung(4, "cuc_kho", moi=i == 0 and ph.trong_phong() and not a.giu_phong): in_log("dựng phòng hỏng, dừng"); return 1
            f = os.path.join(DO_DAC, "ban_ghi", time.strftime("%Y%m%d_%H%M%S") + "_choi.jsonl.gz"); in_log(f"trận {i + 1}/{a.so}")
            v = mot_tran(a.choi, ph, cs, f, nd)
            if v is None: return 1
            mo.append(subprocess.Popen(["nice", "-n", "10", sys.executable, os.path.join(D, "mo_xe.py"), f]))      # mổ xẻ ở tiến trình riêng, không làm chậm trận sau
            in_log(f"về phòng: {ph.cho_phong(30)}"); guc = guc + 1 if v.guc else 0
            if guc >= 2: raise DungLai("gục 2 trận liền")
        for p in mo: p.wait()
        return 0
    except DungLai as e: in_log(f"DỪNG CẢ ĐỢT: {e}"); return 3
    finally:
        if nd: nd.song = False
        if cs: cs.dong()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); nhom = ap.add_mutually_exclusive_group(required=True)
    nhom.add_argument("--xem-quyet-dinh", metavar="FILE|PID"); nhom.add_argument("--choi", type=int, metavar="PID")
    ap.add_argument("--so", type=int, default=2); ap.add_argument("--toc", type=float, default=0.0); ap.add_argument("--khong-cua-so", action="store_true"); ap.add_argument("--giu-phong", action="store_true")
    ap.add_argument("--cho-xem", action="store_true", help="người dùng mở cửa sổ game lên xem thì không dừng (bấm phím hướng > 1 s vẫn dừng)"); a = ap.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try: sys.exit(choi(a) if a.choi else xem(a))
    except KeyboardInterrupt: sys.exit(130)
