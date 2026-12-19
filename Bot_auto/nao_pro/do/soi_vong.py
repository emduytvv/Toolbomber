"""diễn tập: gốc múa không được nối thì rụng ở BƯỚC NÀO của khâu lập vòng.   python soi_vong.py moi|cu GIAY HAT ..."""
import sys, os, io, contextlib, collections, json; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, "..")]
import dien_tap, vong_pro, nao_pro as np_, vong_noi; from vong_noi import vong
kieu = sys.argv[1]; g = vong_pro.doc_tsp
def tsp(): t = g(); t["mua"]["cham_goc"] = kieu != "cu"; return t
vong_pro.doc_tsp = tsp; G = {}; st = {}; tim0 = vong.tim; N = np_.NaoPro; ke0 = N._ke_hoach; bo0 = N._bo_vong; ta0 = np_.CuaPro.duyet_tai; gh0 = N._ghi_don
def r1(x): return round(x, 1)
def ghi(self, no, buoc):
    for b in self.td.bong:
        if b[4] and abs(b[3] - no) < .1: G.setdefault((st["h"], b[0]), collections.Counter())[buoc] += 1
def tim(tt, *a, **k):
    r = tim0(tt, *a, **k)
    if not k.get("goc") and not (a and a[0]) and "self" in st:
        st["tim"] = r
        for b in st["self"].td.bong:
            if b[4] and .45 < b[3] - tt.now < 1.3: ghi(st["self"], b[3], "co_vong" if any(abs(v.no - b[3]) < .1 for v in r) else "tim_khong_ra")
    return r
vong.tim = tim
def ke(self, kq, suat):
    st["self"] = self; cu = self._cho_cham; kh0 = self.kh; r = ke0(self, kq, suat); now = self.now
    moi = self._cho_cham
    if moi and moi is not cu:
        for no in {v.no for _, v in moi[1]}: ghi(self, no, "vao_vong_trong")
    if self.kh and self.kh is not kh0: ghi(self, self.kh["no"], "lap_ke_hoach")
    if not moi and not cu:
        ly = "mon" if self.mon.kip else "het_suat" if suat <= 0 else "nhe" if self.nhe else "dang_vong_khac" if self.kh else None
        if ly:
            for b in self.td.bong:
                if b[4] and .45 < b[3] - now < 1.0 and not (self.kh and abs(self.kh["no"] - b[3]) < .1): ghi(self, b[3], "ban:" + ly)
    return r
N._ke_hoach = ke
def tai(self, o, t, ra=None): r = ta0(self, o, t, ra); st["tai"] = (o, r); st["self"] and [ghi(st["self"], v.no, "cua_tu_choi_truoc") for v in [v for _, v in (st["self"]._cho_cham or (0, []))[1]][:0]]; r < .04 and ghi(st["self"], st["self"]._tam_no(o) , "cua_tu_choi_truoc"); return r
def tam_no(self, o): v = next((v for v in st.get("tim", ()) if v.day[0] == o), None); return v.no if v else -9
N._tam_no = tam_no; np_.CuaPro.duyet_tai = tai
def bo(self, vi):
    k = self.kh
    if k and not k["k"]: ghi(self, k["no"], "bo:" + vi + ":" + (self.vi_don if self.now - self.t_vi < .3 else ""))
    return bo0(self, vi)
N._bo_vong = bo
def don(self, d, i0, x, y, du, kieu_, thung, v=0.0):
    if d is not None or kieu_ == "farm":
        for q in self.td.no_luc(i0, self.now, self.suc)[1]: G.setdefault((st["h"], q[0]), collections.Counter())["NOI"] += 1
    if kieu_ == "mua": st["mua"].append((st["h"], i0, self.now))
    return gh0(self, d, i0, x, y, du, kieu_, thung, v)
N._ghi_don = don; st["mua"] = []; xl = vong_pro.VongPro.xu_ly; B = {}
def xu_ly(self, s, *a, **k):
    for b in s["bong"]:
        if b[6]: z = B.setdefault((st["h"], b[0]), [s["t"], b[1] + 15 * b[2], s["t"]]); z[2] = s["t"]
    return xl(self, s, *a, **k)
vong_pro.VongPro.xu_ly = xu_ly
for h in sys.argv[3:]:
    st["h"] = h
    with contextlib.redirect_stdout(io.StringIO()): dien_tap.chay(float(sys.argv[2]), int(h))
C = collections.Counter(); ch = collections.Counter()
for h, o, t in st["mua"]:
    z = min(((b, i) for i, b in B.items() if i[0] == h and b[1] == o and -.02 <= b[0] - t <= .25), default=None)
    if not z: continue
    b, i = z; c = G.get(i, {})
    if b[2] - b[0] < 2.7: C["no som"] += 1; continue
    if c.get("NOI"): C["NOI"] += 1; continue
    bo_ = [k for k in c if k.startswith("bo:")]
    if bo_: k = "co ke hoach roi hong"; ch[bo_[-1]] += 1
    elif c.get("lap_ke_hoach"): k = "co ke hoach, khong ro"
    elif c.get("cua_tu_choi_truoc"): k = "cua tu choi truoc"
    elif c.get("vao_vong_trong"): k = "co ung vien nhung loi ich < nguong / goc khac hon"
    elif c.get("co_vong"): k = "co vong nhung toi khong kip (kq) / goc khac hon"
    elif c.get("tim_khong_ra"): k = "tim khong ra vong nao"
    else: k = "khong duoc xet: " + ",".join(x for x in c if x.startswith("ban")) 
    C[k] += 1
n = sum(C.values()); print(kieu, "goc mua", n); [print(f"   {k:60s} {v} {100*v//n}%") for k, v in C.most_common()]; print("   ke hoach hong vi", ch.most_common(12))
