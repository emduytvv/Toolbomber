"""THU TAY LAI RAY (lai_ray.LaiRay + ray.TheoRay) trong TRAN TAP that, do do bam vach. Khong sua nao, khong viet cach gui phim moi: muon duong dung phong khoa + vong tran cua nao_pro/vong_pro.choi_that(lop=...), y nhu do_dac/do_dinh_luot.py.
Nao van tinh moi nhip; luc du dieu kien thi cong cu GIU PHIM cua nao lai (dk.do_luot + dk.thu), lai <= GIAY_MAX giay, roi tra. Bat thuong (tia, bom de doa, may trong 3,5 o, nao bao nguy, bi nhot / khien) la tra NGAY nhip do.

    PY thu_game_ray.py --hoc                                   8 cho sinh cua ban Thuyen Chien 15: hoc co duong nang cao nao khong (khong dung game)
    PY thu_game_ray.py --thu-file BAN_GHI.jsonl.gz ... [--ra CUA.json]     THU KHONG BAM tren ban ghi: luc nao mo duoc, kich ban, phim dau. Ghi cac canh ra file cho --ban-gia
    PY thu_game_ray.py --thu PID [--giay 60]                   THU KHONG BAM tren game that dang trong tran: in kich ban se chay, khong tao bo gui phim
    PY thu_game_ray.py --ban-gia CUA.json [--hat 5]            chay kich ban trong BAN GIA (Than + phan bo tre cua mo_phong.py cung commit), cham cung thuoc
    PY thu_game_ray.py --choi PID --so N --luc dau|giua [--da-duyet] [--may 2 --cap rat_de]       TRAN TAP THAT. dau = truoc qua bom dau tien; giua = giua tran luc yen (can --da-duyet: Claude chinh duyet truoc)
    PY thu_game_ray.py --cham BAN_GHI_thu_game_ray.jsonl.gz ...            cham tran that
Moi che do them --commit SHA: lay ray.py + lai_ray.py + mo_phong.py cua commit do o nhanh di-ray (mac dinh 27ff8c1), chep ra thu muc tam roi nap; khong ghi gi vao cay di-ray."""
import argparse, collections, json, os, random, subprocess, sys, tempfile, time, traceback
D = os.path.dirname(os.path.abspath(__file__)); BA = os.path.abspath(os.path.join(D, "../../..")); DO_DAC = os.path.join(BA, "do_dac"); CAY = os.path.join(BA, "..", ".claude", "worktrees", "di-ray")
sys.dont_write_bytecode = True
COT, HANG = 15, 13
GIAY_MAX, GIAY_NGHI = 6.0, 4.0                              # s: mot luot lai toi da | nghi giua hai luot
MAY_GAN = 140.0                                            # px: may toi gan hon (3,5 o) thi khong mo / tra phim
YEN = GIAY_MAX + 0.5                                       # s: moi o trong vung phai khong co lich tia nao; them bom moi thi dang chay cung tra
SAI_DOC, SAI_NGANG = 2.5, 2.3                              # px: "tren duong" theo de bai
MA_PHIM = (124, 123, 125, 126)                             # phai trai xuong len: ban chep nao/giu_phim.py, so lai luc chay that
TEN_H = ("phai", "trai", "xuong", "len")
SAN_DAU = "222200020002222" "212022202220212" "220202020202022" "202022222220202" "202222222222202" "202022222220202" "202222111222202" "220202222202022" "222022222220222" "222202020202222" "220220222022022" "210222000222012" "200222222222002"      # luoi luc vao tran, 67 / 70 tran gan nhat (23/12, game 3.0.2)
CHO_SINH = {(2, 12): 12, (4, 7): 12, (10, 7): 11, (5, 0): 11, (12, 12): 7, (13, 5): 6, (1, 5): 6, (9, 0): 5}      # o sinh: so tran trong 70 tran gan nhat


def log(s): print(f"{time.strftime('%H:%M:%S')} {s}", flush=True)


def nap(commit):
    """-> (ray, lai_ray, mo_phong) dung commit, nap tu thu muc tam"""
    sha = subprocess.run(["git", "-C", CAY, "rev-parse", "--short", commit], capture_output=True, text=True, check=True).stdout.strip()
    t = tempfile.mkdtemp(prefix=f"ray_{sha}_")
    for f, g in (("ray.py", "nao_pro/ray.py"), ("lai_ray.py", "nao_pro/lai_ray.py"), ("mo_phong.py", "do_dac/thu_nua_o/di_ray/mo_phong.py")):
        with open(os.path.join(t, f), "wb") as o: o.write(subprocess.run(["git", "-C", CAY, "show", f"{sha}:Bot_auto/{g}"], capture_output=True, check=True).stdout)
    sys.path.insert(0, t); import ray, lai_ray, mo_phong
    for m in (ray, lai_ray, mo_phong): assert os.path.realpath(m.__file__).startswith(os.path.realpath(t)), f"nap nham {m.__file__}"
    log(f"tay lai commit {sha}"); return ray, lai_ray, mo_phong, sha


# ---------------------------------------------------------------- KICH BAN (khong gan cung toa do)
def vung(m, o0, cam=(), xa=4):
    """cac o di toi duoc tu o0 trong `xa` o, khong bom, khong lich tia, khong nam trong cam"""
    ok = lambda i: m.mo[i] and not m.khoang[i] and i not in cam
    if not ok(o0): return set()
    V = {o0}; q = [o0]
    while q:
        i = q.pop(); c, r = i % COT, i // COT
        for a, b in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)):
            j = b * COT + a
            if 0 <= a < COT and 0 <= b < HANG and j not in V and ok(j) and abs(a - o0 % COT) <= xa and abs(b - o0 // COT) <= xa: V.add(j); q.append(j)
    return V


def duong_thang(ray, m, V):
    """cac duong nang cao lien mach nam tron trong V -> [(so o, truc 'doc' | 'ngang', [o dau, ..., o cuoi])], dai truoc"""
    ra = []; duoc = lambda n: m.co(n) == 1 and all(i in V for i in ray.O4[n])
    for p in (0, 1):
        for c in range(COT - 1):
            d = []
            for r in range(HANG + 1):
                if r < HANG and duoc(ray.nut_d(c, r, p)) and (not d or duoc(ray.nut_g(c, r - 1, p))): d.append(r * COT + c + p); continue
                if d: ra.append((len(d), "doc", d))
                d = [r * COT + c + p] if r < HANG and duoc(ray.nut_d(c, r, p)) else []
    for r in range(HANG - 1):
        d = []
        for c in range(COT + 1):
            if c < COT and duoc(ray.nut_n(c, r)) and (not d or all(duoc(ray.nut_g(c - 1, r, p)) for p in (0, 1))): d.append(r * COT + c); continue
            if d: ra.append((len(d), "ngang", d))
            d = [r * COT + c] if c < COT and duoc(ray.nut_n(c, r)) else []
    return sorted(ra, key=lambda z: -z[0])


def lap(ray, m, o0, cam=()):
    """-> (kich ban [(loai, o dich)], loi). a = chay thang toi lui, b = re o giao diem du 4 o, c = re o goc thieu o cheo"""
    V = vung(m, o0, cam); L = duong_thang(ray, m, V); doc = next((z for z in L if z[1] == "doc" and z[0] >= 2), None); ngang = next((z for z in L if z[1] == "ngang" and z[0] >= 2), None); K = []
    if doc: K += [("a", doc[2][0]), ("a", doc[2][-1]), ("a", doc[2][0])]
    if ngang: K += [("b" if doc else "a", ngang[2][0]), ("a", ngang[2][-1]), ("a", ngang[2][0])]
    for q in V:                                            # goc thieu o cheo: P - Q - R vuong goc, o cheo chan
        c, r = q % COT, q // COT; g = next(((r * COT + c + a, (r + b) * COT + c) for a in (1, -1) for b in (1, -1) if 0 <= c + a < COT and 0 <= r + b < HANG and r * COT + c + a in V and (r + b) * COT + c in V and not m.mo[(r + b) * COT + c + a]), None)
        if g and m.nut_dich(g[0]) and m.nut_dich(g[1]): K += [("c", g[0]), ("c", g[1])]; break
    if not doc and not ngang: return [], f"khong duong nang cao nao dai tu 2 o ({len(V)} o trong vung)"
    return K, f"{len(V)} o; doc {doc[0] if doc else 0} o, ngang {ngang[0] if ngang else 0} o"


class Lai:
    """mot luot: TheoRay + LaiRay chay lan luot toi tung o dich cua kich ban. Khong gui phim: tra ve huong"""
    def __init__(self, ray, lai_ray, K, t): self.ray = ray; self.th = ray.TheoRay(); self.la = lai_ray.LaiRay(); self.K = K; self.i = 0; self.t0 = t; self.dong = []; self.xong = False; self.t_dich = t; self.bo = 0
    def nhip(self, m, x, y, giu, now, hn=None):
        while self.i < len(self.K):
            N = m.nut_dich(self.K[self.i][1])
            if N and min(abs(self.ray.VT[n][0] - x) + abs(self.ray.VT[n][1] - y) for n in N) > 8.0 and now - self.t_dich < 2.5: break
            self.bo += now - self.t_dich >= 2.5; self.i += 1; self.t_dich = now
        if self.i >= len(self.K) or now - self.t0 > GIAY_MAX: self.xong = True; return None
        t = self.th.nhip(m, x, y, giu, self.K[self.i][1]); a = self.la.n_nhich, self.la.n_song; h = self.la.nhip(t, x, y, giu, now, m.v); p = t.d[min(t.k, len(t.d) - 1)] if t and t.d else None
        self.dong.append([round(now, 5), round(x, 2), round(y, 2), h, hn, p.n if p else None, round(p.x, 1) if p else None, round(p.y, 1) if p else None, p.h if p else None, self.th.ly, int((self.la.n_nhich, self.la.n_song) != a), self.i])
        return h


# ---------------------------------------------------------------- THUOC (chung cho tran that va ban gia)
def _q(L, p): L = sorted(L); return round(L[min(int(len(L) * p), len(L) - 1)], 1) if L else None


def cham(luot, v_cua=None):
    """luot = [[dong]] -> dict so do. Lech do theo HUONG GAME DANG NHAN (khong co thi huong than vua di)"""
    lech = {"doc": [], "ngang": []}; on = {"doc": [], "ngang": []}; re_ = []; keo = []; nhich = []; tre = []
    for D_ in luot:
        cu = None; di = 0.0; t_re = None; cho = None
        for a, b in zip(D_, D_[1:]):
            dx, dy = b[1] - a[1], b[2] - a[2]; dt = b[0] - a[0]
            if dt <= 0 or dt > 0.05: cu = cho = None; continue
            h = tuple(b[4]) if b[4] else ((1 if dx > 0 else -1, 0) if abs(dx) > abs(dy) else (0, 1 if dy > 0 else -1) if dy else None)
            if h is None or h == (0, 0): continue
            tr = "ngang" if h[0] else "doc"; le = abs((b[2] - 28.5 + 20) % 40 - 20) if h[0] else abs(abs(b[1] - 40 * round(b[1] / 40)) - 3)
            if tr != cu: cu = tr; di = 0.0; t_re = b[0]
            di += abs(dx) + abs(dy)
            if b[5] is not None and b[5] >= 195 and b[8] is not None and (b[8] < 2) == bool(h[0]) and le < 12:      # chang nay nam tren duong (khong phai khuc cat qua giua o)
                lech[tr].append(le)
                if di > 40: on[tr].append(le)
                if t_re is not None and b[0] - t_re >= 0.03: re_.append(le); t_re = None
            ngang_ = abs(dy) if h[0] else abs(dx); doc_ = abs(dx) if h[0] else abs(dy)      # game keo: than di vuong goc voi phim dang nhan
            if ngang_ > 0.4 and doc_ < 0.4: keo.append([b[0], dt, ngang_]) if not keo or b[0] - keo[-1][0] > 0.03 else keo.__setitem__(-1, [b[0], keo[-1][1] + dt, keo[-1][2] + ngang_])
        for i in range(1, len(D_)):
            a, b = D_[i - 1], D_[i]
            if b[3] is not None and a[3] is not None and b[3] != a[3]:                   # doi phim -> mau dau tien than di theo phim moi
                vx, vy = ((1, 0), (-1, 0), (0, 1), (0, -1))[b[3]]
                for c, d in zip(D_[i:i + 12], D_[i + 1:i + 13]):
                    if (d[1] - c[1]) * vx + (d[2] - c[2]) * vy > 0.8: tre.append(1000 * (d[0] - b[0])); break
            if b[10] and i + 6 < len(D_): z = D_[i + 6]; ng = b[3] < 2 if b[3] is not None else False; nhich.append(abs(z[1] - b[1]) if ng else abs(z[2] - b[2]))
    trong = lambda L, s: round(100 * sum(x <= s for x in L) / len(L), 1) if L else None
    return {"mau_doc": len(lech["doc"]), "mau_ngang": len(lech["ngang"]), "tren_doc_%": trong(lech["doc"], SAI_DOC), "tren_ngang_%": trong(lech["ngang"], SAI_NGANG), "tren_doc_sau_1_o_%": trong(on["doc"], SAI_DOC), "tren_ngang_sau_1_o_%": trong(on["ngang"], SAI_NGANG),
            "lech_doc_p50_p90": (_q(lech["doc"], .5), _q(lech["doc"], .9)), "lech_ngang_p50_p90": (_q(lech["ngang"], .5), _q(lech["ngang"], .9)), "re": len(re_), "sau_re_p50_p90": (_q(re_, .5), _q(re_, .9)),
            "keo": len([k for k in keo if k[2] > 2]), "keo_ms_p50": _q([1000 * k[1] for k in keo if k[2] > 2], .5), "keo_px_p50": _q([k[2] for k in keo if k[2] > 2], .5), "nhich": len(nhich), "nhich_px_p50": _q(nhich, .5), "doi_phim": len(tre), "tre_ms_p50_p90": (_q(tre, .5), _q(tre, .9))}


def in_cham(ten, k):
    print(f"--- {ten}")
    for a, b in k.items(): print(f"   {a:24} {b}")


# ---------------------------------------------------------------- CHEN VAO VONG TRAN
class Do:
    """giu quyen phim cua mot vong tran (nhu DoLuot cua do_dinh_luot.py). xem = khong gui gi, chi in + ghi canh"""
    def __init__(self, v, R, luc, xem=False):
        self.v = v; self.ray, self.lai_ray = R[0], R[1]; self.luc = luc; self.xem = xem; self.giu = None; self.lai = None; self.t_xong = -9.0; self.canh = []; self.vi = collections.Counter(); self.so = 0; self.co_bom = False; self.phim_do = set(); v.dk.do_luot = False

    def _huong(self, ma):
        if ma == self.giu: return
        if ma is not None: self.phim_do.add(ma)
        self.v.dk.p.huong(ma)
        if self.giu is not None and self.giu != ma: self.phim_do.discard(self.giu)
        self.giu = ma

    def tra(self, ly=None):
        """nha phim cua minh, tra quyen cho nao. Goi bao nhieu lan cung duoc"""
        dk = self.v.dk; l = self.lai; self.lai = None
        if self.xem or not getattr(dk, "do_luot", False) and not self.phim_do: return
        loi = None
        for ma in list(self.phim_do & dk.p.giu):
            try: dk.p.len(ma)
            except Exception as e: loi = loi or e
        self.phim_do &= dk.p.giu; self.giu = None; dk.do_luot = False; dk.thu = bool(getattr(dk, "thu_nguoi", False) or getattr(self.v, "t_thu", None) is not None)
        if l is not None: self.t_xong = l.dong[-1][0] if l.dong else l.t0; self.v.sk("thu_ray", ly=ly or "vong tra", kich_ban=l.K, toi=l.i, bo=l.bo, nhich=l.la.n_nhich, song=l.la.n_song, dong=l.dong); log(f"  [ray] tra phim: {ly}; {len(l.dong)} nhip, xong {l.i} / {len(l.K)} dich")
        if loi: raise loi

    def _chan(self, s, m, q, san, o0):
        """ly do khong duoc lai luc nay | None"""
        if m["nhot"] or m["khien"] or m["bat_tu"] or m["guc"] or m["thu"]: return "dang_che"
        if m.get("nguyen"): return "bi_nguyen"
        if q is None or q.muc or q.viec in ("nhot", "ngoai", "cuu_nguy"): return "nao_bao_nguy"
        if any(not n["minh"] and not n["guc"] and max(abs(n["x2"] - m["x"]), abs(n["y2"] - m["y"])) < MAY_GAN for n in s["nguoi"]): return "may_gan"
        if san is None: return "chua_co_san"
        if any(abs(z[0] * 40 + 20 - m["x"]) < 140 and abs(z[1] * 40 + 20 - m["y"]) < 140 for z in s["tia"]): return "co_tia"
        if san.khoang[o0]: return "o_dang_dung_sap_no"
        return None

    def nhip(self, s, q):
        v = self.v; dk = v.dk; now = s["t"]; self.co_bom = self.co_bom or bool(s.get("bong")); m = next((n for n in s.get("nguoi") or () if n["minh"]), None); san = getattr(v.nao, "san", None)
        if self.luc == "tat": return                          # da co loi trong tran nay: khong giu phim nua
        if s["man"] != 4 or s["xong"] or m is None: return self.tra("het_tran")
        if getattr(dk, "thu_nguoi", False) or getattr(v, "t_thu", None) is not None: return self.tra("nguoi_dung_bam")
        x, y = m["x"], m["y"]; o0 = int((y + 4) // 40) * COT + int(x // 40)
        ly = "ngoai_ban" if not (0 <= x < 600 and 0 <= y < 520) else self._chan(s, m, q, san, o0)
        if self.lai is None:
            gio = s["gio"]
            if self.luc == "dau" and (self.co_bom or gio > 6): ly = "da_co_bom"
            elif self.luc == "giua" and not 14 < gio < 160: ly = "ngoai_gio"
            elif gio < 0.02: ly = "dang_dem_nguoc"
            elif now - self.t_xong < GIAY_NGHI: ly = "nghi"
            elif not self.xem and (v.bm.ban or dk.khoa or getattr(dk, "t_len", ()) or now - getattr(dk, "t_space", -9.0) < 0.3): ly = "ban_phim"
            if ly: self.vi[ly] += 1; return
            M = self.ray.Mang.tu_san(san, (), x, y); K, loi = lap(self.ray, M, o0)
            if not K: self.vi[loi.split(" (")[0]] += 1; return
            self.lai = Lai(self.ray, self.lai_ray, K, now); self.so += 1
            log(f"  [ray] giay {gio:.1f} o C{o0 % COT}H{o0 // COT} toc {m['toc']}: {loi}; kich ban " + " ".join(f"{a}:C{i % COT}H{i // COT}" for a, i in K))
            if self.xem:
                h = self.lai.nhip(M, x, y, dk.giu, now); log(f"        THU, khong gui: phim dau se la {TEN_H[h] if h is not None else None}")
                self.canh.append(dict(gio=round(gio, 2), x=x, y=y, toc=m["toc"], giu=dk.giu, luoi=s["luoi"], bong=sorted(san.bong), di=[int(bool(d)) for d in san.di], t=now, het=None)); self.t_mo = now; return
            self.giu = MA_PHIM[dk.phim] if dk.phim is not None else None; self.phim_do = {self.giu} - {None}; dk.phim = dk.giu = None; dk.do_luot = dk.thu = True
        elif self.xem:                                       # chi do cua so yen dai bao lau
            if ly or now - self.t_mo > GIAY_MAX: self.canh[-1]["het"] = round(now - self.t_mo, 2); self.canh[-1]["vi"] = ly or "du_gio"; self.lai = None; self.t_xong = now
            return
        if ly: return self.tra(ly)
        M = self.ray.Mang.tu_san(san, (), x, y); g = MA_PHIM.index(self.giu) if self.giu in MA_PHIM else None; h = self.lai.nhip(M, x, y, g, now, s.get("huong_nhan"))
        if self.lai.xong: return self.tra("xong_kich_ban")
        if h is None: return self.tra("tay_lai_khong_co_phim")
        self._huong(MA_PHIM[h])


def lop_vong(R, luc, xem=False):
    for p in (os.path.join(BA, "nao_pro"),):
        if p not in sys.path: sys.path.insert(0, p)
    import vong_pro, giu_phim
    assert tuple(giu_phim.MA_PHIM) == MA_PHIM, "nao/giu_phim.py doi MA_PHIM"

    class VongThu(vong_pro.VongPro):
        dang_thu = None
        def __init__(self, dk, *a, **k):
            super().__init__(dk, *a, **k); self.do = Do(self, R, luc, xem or self.xem); VongThu.dang_thu = self.do
            nha = dk.nha_het
            def nha_het():
                try: self.do.tra("nha_het")
                finally: nha()
            dk.nha_het = nha_het
        def xu_ly(self, s, *a, **k):
            try:
                tiep = super().xu_ly(s, *a, **k)
                if not tiep: self.do.tra("het_tran"); return tiep
                try: self.do.nhip(s, self.q)
                except Exception as e:
                    log(f"  [ray] LOI {e!r} o {traceback.extract_tb(e.__traceback__)[-1][:3]}: tra phim cho nao, thoi thu tran nay"); self.sk("thu_ray_loi", loi=repr(e)); self.do.tra("loi"); self.do.luc = "tat"
                    if self.do.phim_do: raise
                return tiep
            except BaseException: self.do.tra("dung"); raise
    return vong_pro, VongThu


# ---------------------------------------------------------------- CAC CHE DO
def hoc(R):
    ray = R[0]; tong = sum(CHO_SINH.values())
    for (c, r), n in CHO_SINH.items():
        m = ray.Mang([z == "0" for z in SAN_DAU], set(), [[] for _ in range(195)], 0.0, 200.0, luoi=SAN_DAU); V = vung(m, r * COT + c, xa=9); L = duong_thang(ray, m, V); K, ly = lap(ray, m, r * COT + c)
        g = sum(m.co(q) == 1 and all(i in V for i in ray.O4[q]) for q in range(ray._G, ray.TONG))
        print(f"C{c}H{r}: {n} / {tong} tran, hoc {len(V)} o {sorted((i % COT, i // COT) for i in V)}, duong dai nhat {L[0][0] if L else 0} o, giao diem du 4 o: {g} -> {'KICH BAN ' + str(K) if K else 'KHONG LAI DUOC: ' + ly}")


def thu_file(R, ds, luc, ra):
    vp, L = lop_vong(R, luc, True); from doc import NguonPhatLai; from giu_phim import DieuKhien
    tat = []
    for f in ds:
        v = L(DieuKhien(), None, "xem", lambda *a, **k: None, xem=True); ng = NguonPhatLai(f, 0); log(os.path.basename(f)); cu = None
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            v.xu_ly(ng.s, mau=m)
        d = v.do
        if d.canh and d.canh[-1]["het"] is None: d.canh[-1]["het"] = 0.0
        for z in d.canh: z["tran"] = os.path.basename(f)[:15]
        tat += d.canh; log(f"  mo duoc {len(d.canh)} lan; nhip bi chan vi: {d.vi.most_common(7)}")
    H = [z["het"] for z in tat]; log(f"TONG {len(ds)} tran, {len(tat)} lan mo; yen lien p50 {_q(H, .5)} s, >= 1,5 s: {sum(h >= 1.5 for h in H)}, >= 3 s: {sum(h >= 3 for h in H)}")
    if ra: json.dump(tat, open(ra, "w"))


def thu_game(R, pid, giay, luc):
    sys.path.insert(0, os.path.join(BA, "nao_pro")); import an_toan
    x = an_toan.doc_sanh(pid)
    if x is None: log("khong doc duoc game"); return 1
    log(f"game: nick {x['ten']}, kenh {x['kenh']}, man {x['man']} ({an_toan.TEN_MAN.get(x['man'])}), hop {x['hop']}")
    if x["man"] != 4: log("khong o trong tran: khong co san de lap kich ban. Khong gui gi."); return 0
    vp, L = lop_vong(R, luc, True); from giu_phim import DieuKhien; sys.path.insert(1, DO_DAC); from ghi import BoGhi
    g = BoGhi(pid); v = L(DieuKhien(), None, "xem", lambda *a, **k: None, xem=True); t = 0.0; het = time.monotonic() + giay
    try:
        while g.chay and time.monotonic() < het:
            s = g.cho(lambda s: s["t"] > t, 1.0)
            if s is None: continue
            if s["man"] != 4: break
            t = s["t"]; v.xu_ly(s, g.kieu_bong, g.doc_o)
    finally: g.dong()
    log(f"xong, khong gui gi; mo duoc {len(v.do.canh)} lan; chan vi {v.do.vi.most_common(6)}"); return 0


def ban_gia(R, tep, hat):
    """dong bang san cua tung canh (khong tia, khong bom moi): chi do TAY LAI, khong do song chet"""
    ray, lr, mp, _ = R; luot = []; toi = tong = 0
    for z in json.load(open(tep)):
        for h_ in range(1, hat + 1):
            rd = random.Random(h_); di = [bool(d) for d in z["di"]]; bong = set(z["bong"]); v = mp.TOC * z["toc"]; B = mp.Than(z["x"], z["y"]); B.bom(bong); hl = giu = z["giu"]; doi = []; now = 100.0; lai = None
            while True:
                now += mp.KHUNG
                while doi and doi[0][0] <= 0: hl = doi.pop(0)[1]
                for q in doi: q[0] -= 1
                B.bom(bong); B.di(hl, v * mp.KHUNG, z["luoi"], bong); m = ray.Mang(di, bong, [[] for _ in range(195)], now, v, set(ray.o_khung(B.x, B.y)) & bong)
                if lai is None:
                    K, _l = lap(ray, m, int((B.y + 4) // 40) * COT + int(B.x // 40))
                    if not K: break
                    lai = Lai(ray, lr, K, now)
                h = lai.nhip(m, B.x, B.y, giu, now, ((1, 0), (-1, 0), (0, 1), (0, -1))[hl] if hl is not None else (0, 0))
                if lai.xong or h is None: break
                if h != giu:
                    giu = h; u = rd.random(); k = 0
                    for k, p in mp.TRE:
                        u -= p
                        if u < 0: break
                    doi = [q for q in doi if q[0] < k]; doi.append([k, h])
            if lai: luot.append(lai.dong); toi += lai.i - lai.bo; tong += len(lai.K)
    in_cham(f"BAN GIA: {len(luot)} luot, toi dich {toi} / {tong}", cham(luot)); return luot


def doc_that(ds):
    import gzip
    ra = []
    for f in ds:
        for l in gzip.open(f, "rt"):
            if '"thu_ray"' in l[:80]:
                e = json.loads(l); ra.append(e["dong"]); print(os.path.basename(f), "|", e["ly"], "|", len(e["dong"]), "nhip | dich", e["toi"], "/", len(e["kich_ban"]))
    return ra


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--hoc", action="store_true"); g.add_argument("--thu-file", nargs="+"); g.add_argument("--thu", type=int); g.add_argument("--ban-gia"); g.add_argument("--choi", type=int); g.add_argument("--cham", nargs="+")
    ap.add_argument("--commit", default="27ff8c1"); ap.add_argument("--so", type=int, default=1); ap.add_argument("--luc", choices=("dau", "giua")); ap.add_argument("--da-duyet", action="store_true"); ap.add_argument("--may", type=int, default=4); ap.add_argument("--cap", default="cuc_kho", choices=("cuc_kho", "thuong", "rat_de")); ap.add_argument("--ra"); ap.add_argument("--hat", type=int, default=5); ap.add_argument("--giay", type=float, default=60); a = ap.parse_args()
    if a.cham: in_cham(f"TRAN THAT {len(a.cham)} tran", cham(doc_that(a.cham))); return 0
    if a.choi and not a.luc: ap.error("--choi can --luc dau | giua")
    if a.choi and a.luc == "giua" and not a.da_duyet: ap.error("lai thu GIUA TRAN chua nam trong de bai 23/12: Claude chinh duyet roi moi them --da-duyet")
    R = nap(a.commit)
    if a.hoc: hoc(R); return 0
    if a.thu_file: thu_file(R, a.thu_file, a.luc or "giua", a.ra); return 0
    if a.thu: return thu_game(R, a.thu, a.giay, a.luc or "giua")
    if a.ban_gia: ban_gia(R, a.ban_gia, a.hat); return 0
    import signal
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    vp, L = lop_vong(R, a.luc); log(f"tran TAP that, phong khoa, {a.so} tran, lai luc: {a.luc}")
    return vp.choi_that(argparse.Namespace(choi=a.choi, so=a.so, khong_mo=True), lop=L, so_may=a.may, level=a.cap, duoi="_thu_game_ray", mo_xe=False)


if __name__ == "__main__":
    try: sys.exit(main())
    except KeyboardInterrupt: sys.exit(130)
