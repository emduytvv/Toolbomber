"""THỬ KHÔ: chạy đúng vòng Nick.choi trên bản ghi boss cũ, KHÔNG gửi phím, không đụng game.   python thu_kho.py ban_ghi/<giờ>_MxD.jsonl.gz TEN [O_DO,...]"""
import collections, queue, sys, time, tempfile, os
f, ten = sys.argv[1], sys.argv[2]; o_do = (sys.argv[3] if len(sys.argv) > 3 else "radar,shieldplus,pin,needle,ginseng,remote,tshield,shield").split(",")
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", x) for x in ("nao", "do_dac")]
from doc import NguonPhatLai                      # trước nick: nick cất module của não khỏi bảng tên
import nick as N
N.so_luot, N.them_luot, N.da_het = (lambda t: 0), (lambda *a: 1), (lambda t: False)                 # không đụng sổ lượt thật
N.DONG_DOI = tuple(os.environ.get("NHOM", "MxD,xyztt").split(","))      # NHOM=MxD,xyztt,xHyo: thử vòng chơi của nhóm 3 nick
N.gui = lambda **d: print("  TIN", d, file=sys.stderr)
ng0 = NguonPhatLai(f, 0); sk = collections.Counter(); loi = []


def s_gio(): return round(G.s["gio"], 2) if G.s else None


class G:
    s = None; doc_o = o_do; kieu_bong = {}
    def cho(self, dk, han): return self.s
    def su_kien(self, t, **k):
        sk[t] += 1
        if t in ("sam_guc", "dung_mon", "vao_danh", "nao_loi", "boss_chet", "xong", "do_roi"): print("  SK", t, str(k)[:200], "giây", s_gio(), file=sys.stderr)


class Ng:      # t = cửa sổ giả ở dưới
    mang = staticmethod(lambda: None); vung = None; phong = {"players": [{"name": ten, "deco": [os.environ.get("PET", "PET:Pet054@3")]}]}; trung = staticmethod(N.NguonMauBoss.trung)
    def cho(self, t):
        while True:
            m = ng0.lay()
            if m is None and ng0.het: return {**G.s, "man": 2, "t": G.s["t"] + 1}
            if m is not None and ng0.s["man"] == 4 and ng0.s["nguoi"]:
                s = dict(ng0.s); s["tui"] = s.get("tui") or {}; G.s = s; g.kieu_bong = ng0.kieu_bong; return s


g = G(); n = N.Nick.__new__(N.Nick); n.ten = ten; n.t = type("Tab", (), {"chup": lambda s: None})(); n.g = g; n.ng = Ng(); n.dk = N.DieuKhien(); n.q = queue.Queue(); G.s = n.ng.cho(0); tm = tempfile.mkdtemp(); t0 = time.time(); GIO = []; xl = N.VongSan.xu_ly
def do_gio(v, *a): t = time.process_time(); r = xl(v, *a); GIO.append((bool(n.da_vao), time.process_time() - t)); return r
N.VongSan.xu_ly = do_gio; kq = n.choi(anh=tm, vao=float(os.environ["VAO"]) if os.environ.get("VAO") else None, giu_sam=bool(os.environ.get("GIU_SAM")), danh_chinh=bool(os.environ.get("DANH_CHINH")), sam_tre=float(os.environ.get("SAM_TRE") or 0))      # VAO=30: nick phụ vào đánh lúc còn 30 s
for k in (False, True):
    L = sorted(t for c, t in GIO if c == k)
    if L: print("đánh chung" if k else "như thường", len(L), "nhịp, p50 %.1f p99 %.1f max %.1f ms" % (L[len(L) // 2] * 1e3, L[int(len(L) * .99)] * 1e3, L[-1] * 1e3), file=sys.stderr)
print(kq, file=sys.stderr); print("sự kiện:", dict(sk), "| cờ NHANH còn:", os.path.exists(tm + "/NHANH"), f"| {time.time() - t0:.0f} s", file=sys.stderr)
# map thưởng: khung hình giả từ du_lieu/bonusdark01.json
import json
J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "du_lieu", "bonusdark01.json"))); mau = {**G.s, "man": 4, "xong": 0}; k = [0]


class Ng2(Ng):
    vung = {"chu": {"ma_map": "BonusDark01"}}; luoi_to = J["luoi"]
    def cho(self, t):
        k[0] += 1; s = {**mau, "t": t + 0.01, "gio": k[0] * 0.01, "do": [tuple(d) + (-1,) for d in J["do"]][k[0] // 10:], "nguoi": [{**n, "x": 180.0, "y": 740.0} for n in mau["nguoi"]], "man": 4 if k[0] < 800 else 3}; G.s = s; return s


class P:
    def huong(self, h): sk["huong"] += 1
    def __getattr__(self, x): return lambda *a, **q: None


n.ng = Ng2(); G.s = n.ng.cho(0); n.dk.p = P(); print("THƯỞNG", n.choi(), sk["huong"], file=sys.stderr)
N.da_het = lambda t: True; k[0] = 0; n.ng = Ng2(); G.s = n.ng.cho(0); n.thoat = lambda: {"ok": True, "gia": 1}; print("HẾT LƯỢT", n.choi(), file=sys.stderr)
