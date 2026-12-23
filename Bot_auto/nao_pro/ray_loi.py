"""CẦU NỐI ray.py <-> ray_loi.c (lõi tìm đường viết bằng C, cho kết quả y hệt bản Python trong ray.py, nhanh hơn ~10 lần).
Tự dịch bằng `cc` lần đầu nạp (dưới 1 giây), để ở __pycache__ (không vào git), tên theo mã băm của ray_loi.c + cờ dịch nên sửa C là tự dịch lại, không bao giờ nạp nhầm bản cũ. Không có `cc` / dịch hỏng / luật va vật khác mặc định thì trả None: ray.py dùng bản Python như cũ.
Tắt: ray.LOI_C = None, hoặc biến môi trường RAY_LOI_C=0. So hai bản: kiem_api.py R18."""
import ctypes as ct, hashlib, itertools, os, platform, subprocess, tempfile

I, DB, VP = ct.c_int, ct.c_double, ct.c_void_p; LY_DO = ""; BAM = ""        # LY_DO = vì sao không dùng được bản C; BAM = mã băm của bản C đang dùng


def _i(L): return (I * max(len(L), 1))(*L)
def _d(L): return (DB * max(len(L), 1))(*L)


CO_DICH = ("-O2", "-ffp-contract=off", "-shared")       # KHÔNG -ffast-math, không gộp nhân-cộng: số thực phải ra đúng từng bit như Python


def _dich():
    D = os.path.dirname(os.path.abspath(__file__)); c = os.path.join(D, "ray_loi.c"); ma = open(c, "rb").read(); kho = os.path.join(D, "__pycache__"); os.makedirs(kho, exist_ok=True)
    f = os.path.join(kho, "ray_loi_%s_%s.dylib" % (hashlib.sha1(ma + " ".join(CO_DICH).encode()).hexdigest()[:12], platform.machine()))
    if not os.path.exists(f):
        fd, t = tempfile.mkstemp(suffix=".dylib", dir=kho); os.close(fd)
        try: subprocess.run(["cc", *CO_DICH, "-arch", platform.machine(), "-o", t, c], check=True, capture_output=True, timeout=60); os.replace(t, f)
        finally: os.path.exists(t) and os.unlink(t)
    return f


def nap(ray):
    """nạp thư viện + bảng cố định của ray.py -> thư viện | None"""
    global LY_DO, BAM
    if os.environ.get("RAY_LOI_C") == "0": LY_DO = "tat bang RAY_LOI_C=0"; return None
    assert ray.TONG <= 2048 and ray.LOI == 25.0
    try: tep = _dich(); L = ct.CDLL(tep)
    except Exception as e: LY_DO = "khong dich / nap duoc: %r" % e; return None
    for ten, ra, vao in (("san_moi", VP, [VP] * 6 + [DB] * 4 + [VP]), ("san_bo", None, [VP]), ("san_loi", None, [VP, VP, VP]), ("tim_moi", VP, [VP, I, I, I, I, I] + [DB] * 7 + [I, I, VP, VP, VP, VP, I, VP, VP, VP, I, VP]), ("tim_bo", None, [VP]), ("tim_buoc", I, [VP]), ("can_trong", I, [VP, VP]), ("dat_trong", None, [VP, VP]),
                         ("lay_trong", VP, [VP]), ("nut_da_mo", I, [VP]), ("chuoi", I, [VP, VP, VP]), ("gio_toi", None, [VP, VP]), ("nap_nut", None, [I] * 4 + [VP] * 9), ("nap_canh", None, [VP] * 6), ("nap_khuon", None, [I] * 6 + [VP] * 2), ("nap_luat", None, [VP] * 8 + [I])): f = getattr(L, ten); f.restype = ra; f.argtypes = vao
    T = ray.TONG; LOAI = {"O": 0, "D0": 1, "D1": 2, "N": 3, "G0": 4, "G1": 5}; N = [ray._ten_nut(n) for n in range(T)]; pad = lambda z, k, x=0: list(z) + [x] * (k - len(z))
    L.nap_nut(T, ray._D, ray._N, ray._G, _d([q for p in ray.VT for q in p]), _i(ray.XEP), _i([LOAI[z[0]] for z in N]), _i([z[1] for z in N]), _i([z[2] for z in N]), _i([q for o in ray.O4 for q in pad(o, 4)]), _i([q for o in ray._DAY for q in pad(o, 16, -1)]),
              _i([q for z in ray._RA_O for q in pad([a for a, _ in z], 4, -1)]), _d([float(q) for z in ray._RA_O for q in pad([b for _, b in z], 4)]))
    ma = {k: i for i, k in enumerate(ray._KHUON)}; ke = []; kd = []; ca = []; cd = []
    for n in range(T):
        for z in pad(ray.KE[n], 4, None): ke += [z[0], z[1], ma[z[3]], *z[4]] if z else [0] * 5; kd.append(z[2] if z else 0.0)
        for z in pad(ray.CAT[n], 4, None): ca += [z[0], ma[z[3]], *z[4], z[5], z[6], z[7]] if z else [0] * 7; cd += [*(q for p in z[1] for q in p), z[2]] if z else [0.0] * 7
    L.nap_canh(_i([len(z) for z in ray.KE]), _i(ke), _d(kd), _i([len(z) for z in ray.CAT]), _i(ca), _d(cd))
    def khuon(kieu, a, b, c, d, L_): L.nap_khuon(kieu, a, b, c, d, len(L_), _i([q for bo, *_ in L_ for q in pad([len(bo), *(w for o in bo for w in o)], 9)]), _d([float(q) for w in L_ for q in pad(w[1:], 2)]))
    for k, i in ma.items(): khuon(0, i, 0, 0, 0, ray._KHUON[k][0]); khuon(0, i, 1, 0, 0, ray._KHUON[k][1])
    for k, z in ray._KHUON_NUT.items(): khuon(1, LOAI[k], 0, 0, 0, [(b,) for b in z[0]]); khuon(1, LOAI[k], 1, 0, 0, [(b,) for b in z[1]])
    for (k, h, b, h2), z in ray._KHUON_TROI.items(): khuon(2, LOAI[k], h, b, h2, [(q,) for q in z])
    Q = [ray._QUA_G[(p, *o)] for p in (0, 1) for o in itertools.product(range(6), repeat=4)]
    H = [ray.DOI_KE, ray.T_TROI, ray.KEO, ray.YEN_TRUOC, ray.GIA["re"], ray.GIA["o"], ray.GIA["thang"], ray.GIA["quay_dau"], ray.GIA["doi_huong_dau"], ray.GIA_DOI, ray.DOI_RE, ray.CHO_NGAN, ray.TRAN_THOAT, ray.MO_LUOT]
    L.nap_luat(_i([ray._CO_D[p, a, b] for p in (0, 1) for a in range(6) for b in range(6)]), _i([ray._CO_N[a, b] for a in range(6) for b in range(6)]), _i([z[0] for z in Q]), _i([sum(1 << q for q in z[1]) for z in Q]), _d([float(q) for z in ray.BAC for q in z]), _d(ray.LO), _d([q for z in ray.TROI for q in z]), _d([float(q) for q in H]), len(H))
    BAM = os.path.basename(tep).split("_")[2]; return L


class SanC:
    """bản sao một Mang ở phía C; tự trả bộ nhớ khi Mang bị bỏ"""
    __slots__ = ("p", "L")
    def __init__(self, L, m, INF, LO):
        kh = []; bd = [0]
        for k in m.khoang:
            for z in k: kh += z
            bd.append(len(kh) // 2)
        mi = bytearray(195); bo = bytearray(195); vo = [INF] * 195
        for i in m.mien: mi[i] = 1
        for i in m._bom: bo[i] = 1
        for i, g in m._de_vo: vo[i] = g
        self.L = L; self.p = L.san_moi(_i(m.vat), bytes(mi), bytes(bo), _i(bd), _d(kh), _d(vo), m.now, m.v, m.tre_doi, m.tre_dung, _d([round(q * m.v, 2) for q in LO]))
        if m._lm:                                            # khuc cat di xuyen loi qua dang mien: danh dau de loi C bo, nhu ban Python bo trong _ke
            import sys; R = sys.modules[type(m).__module__]; cx = bytearray(4 * R.TONG)
            for X, Y in m._lb:
                for k in R.cat_xuyen(int(Y // 40) * 15 + int(X // 40)): cx[k] = 1
            L.san_loi(self.p, bytes(m._lm), bytes(cx))
    def __del__(self): self.L.san_bo(self.p)


def tim(ray, m, dich, x, y, giu, tu, bac, quay, can_sach, re_, toi_da, tran, cat, luc, moi_nut, han, loc, khan):
    """bộ sinh như Mang._tim_py: `yield` ở đúng những chỗ ấy, trả đúng kết quả ấy; "loi" = bộ nhớ tạm không đủ, nơi gọi tính lại bằng Python"""
    L = ray.LOI_C; INF = ray.INF; now = m.now if luc is None else luc; hop = None; dn = []
    if dich is not None:
        dn = sorted(set(dich))
        if not dn: return None
        X = [ray.VT[n][0] for n in dn]; Y = [ray.VT[n][1] for n in dn]; hop = _d([min(X), max(X), min(Y), max(Y)]); XA = m._xa(frozenset([ray.XEP[n] for n in dn]))
        if XA[ray.XEP[tu[0]] if tu is not None else ray._o_xep(x, y)] == 99: return None
    else: XA = m._xa(loc) if loc is not None else m._xa_ke()
    BD = [] if tu is not None else m._cac_bd(x, y, giu, quay, khan); g = lambda h: -1 if h is None else h; cu = m.phim_cu or (None, 0.0)
    if m._sc is None: m._sc = SanC(L, m, INF, ray.LO)
    sc = m._sc; lo = None                                    # sc: giữ sân phía C sống tới khi lần tìm này xong
    if loc is not None: lo = bytearray(195); [lo.__setitem__(i, 1) for i in loc]; lo = bytes(lo)
    q = L.tim_moi(sc.p, bac, can_sach, tran, g(giu), g(cu[0]), cu[1], re_, toi_da, now, han, x or 0.0, y or 0.0, cat, len(dn) if dich is not None else -1, _i(dn), lo, _i(XA), hop, len(BD), _i([w for z in BD for w in (z[0], z[2], bool(z[4]), len(z[1]))]), _d([w for z in BD for w in [c for p in z[1] for c in p] + [0.0] * (6 - 2 * len(z[1]))]), _d([z[3] for z in BD]),
                  moi_nut is not None, None if tu is None else _d([float(tu[0]), tu[1], float(tu[2]), float(tu[3] if len(tu) > 3 else 0)]))
    try:
        while True:
            r = L.tim_buoc(q); m.nut += L.nut_da_mo(q)
            if r == 0: yield
            elif r == 5: t = _d([0.0] * 4); L.can_trong(q, t); L.dat_trong(q, L.tim_moi(sc.p, bac, 1, ray.TRAN_THOAT, -1, g(cu[0]), cu[1], ray.GIA["re"], 4.0, m.now, INF, 0.0, 0.0, 0, -1, _i([]), None, _i(m._xa_ke()), None, 0, _i([]), _d([]), _d([]), 0, t))
            else: break
        if r == 4: return "loi"
        if moi_nut is not None:
            T = _d([0.0] * ray.TONG); L.gio_toi(q, T)
            for n in dn:
                if T[n] == T[n]: moi_nut[n] = T[n]
        if r != 1: return None if r == 2 else ray.DO
        a = _tuyen(ray, m, L, q, BD, bac); t = L.lay_trong(q)
        if t: z = _tuyen(ray, m, L, t, [], bac); a.d[-1].roi = z.d[0].roi; a.d += z.d[1:]
        return a
    finally: L.tim_bo(q)


_RA, _RT = (I * 1600)(), (DB * 800)()


def _tuyen(ray, m, L, q, BD, bac):
    n = L.chuoi(q, _RA, _RT); S = {}; K = [(_RA[4 * i], i, _RA[4 * i + 1], 0) for i in range(n)]
    for i, k in enumerate(K): b, c = _RA[4 * i + 2], _RA[4 * i + 3]; S[k] = _RT[2 * i], 0.0, K[i + 1] if i + 1 < n else None, _RT[2 * i + 1], BD[b][1] if b >= 0 else ray.CAT[c // 4][c % 4][1] if c >= 0 else None
    return m._dung(S, K[0], None, bac)
