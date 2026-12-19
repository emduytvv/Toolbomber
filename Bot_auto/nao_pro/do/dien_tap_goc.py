"""diễn tập đo CHỖ THẢ GỐC: % gốc múa được nối, quả / phút, giây không có bom nào, hết đường, dính.   python dien_tap_goc.py moi|cu GIAY HAT ..."""
import sys, os, io, json, contextlib, collections; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, "..")]
import dien_tap, vong_pro
kieu = sys.argv[1]; g = vong_pro.doc_tsp
def tsp(): t = g(); t["mua"]["cham_goc"] = kieu != "cu"; [t[k.split(".")[0]].__setitem__(k.split(".")[1], v) for k, v in json.loads(os.environ.get("DOI", "{}")).items()]; return t      # DOI='{"vong.lech": [0.6, 1.0]}': thử thông số
vong_pro.doc_tsp = tsp; B = {}; st = {"khong": 0, "n": 0, "t": 0.0}; DON = []; xl = vong_pro.VongPro.xu_ly; TG = []
def xu_ly(self, s, *a, **k):
    r = xl(self, s, *a, **k); t = s["t"]; m = [b for b in s["bong"] if b[6]]; st["n"] += 1; st["khong"] += not m
    for b in m: z = B.setdefault((st["h"], b[0]), [t, b[1] + 15 * b[2], t]); z[2] = t
    return r
GHI = os.environ.get("GHI_GON"); M = []; EV = []      # GHI_GON=thư mục: ghi diễn tập thành bản ghi gọn để chạy loai_goc.py
if GHI:
    from duong import cs
    xl0 = xu_ly
    def xu_ly(self, s, *a, **k):
        me = next(x for x in s["nguoi"] if x["minh"]); M.append((s["t"], s["gio"] + 20, s["luoi"], (me["x"], me["y"], me["x2"], me["y2"], me["toc"], me["suc"], me["bong"], me["khien"], me["khien_ms"], me["guc"], me["nhot"]),
            tuple((x["id"], x["ten"], x["x2"], x["y2"], x["toc"] or 6, x["huong"] if x["di"] else None, x["nhot"], x["khien"], x["bat_tu"], False) for x in s["nguoi"] if not x["minh"]), tuple((b[0], cs((b[1], b[2])), b[5], b[6]) for b in s["bong"]), tuple((cs((z[0], z[1])), z[2], z[3]) for z in s["tia"]), b""))
        return xl0(self, s, *a, **k)
vong_pro.VongPro.xu_ly = xu_ly; sk_ = vong_pro.VongPro._sk
def sk(self, ten, **k):
    if ten == "pro_don": DON.append((st["h"], self.ban.mau.t, k["o"], k["kieu"], k.get("w", 0)))
    if ten == "pro_vong_tha": st["loi"] = st.get("loi", 0) + k["loi"] * (k["k"] == k["K"])
    if GHI and ten.startswith("pro_") or ten == "qd": EV.append({"t": self.ban.mau.t, "sk": ten, **k})
    return sk_(self, ten, **k)
vong_pro.VongPro._sk = sk; T = collections.Counter(); giay = float(sys.argv[2])
for h in sys.argv[3:]:
    st["h"] = h
    with contextlib.redirect_stdout(io.StringIO()): d = dien_tap.chay(giay, int(h))
    for z in ("MINH_DINH", "pro_het_duong", "noi_theo_ke"): T[z] += d[z]
    if GHI: import pickle; pickle.dump(dict(f=h, ev=EV, M=M, kb={}), open(os.path.join(GHI, f"{kieu}{h}.pkl"), "wb"), 4); M.clear(); EV.clear()
    st["t"] += giay; TG.append(d["p99_ms"])
C = collections.Counter()
for h, t, o, k, _ in DON:
    if k != "mua": C[k] += 1; continue
    z = min(((b, i) for i, b in B.items() if i[0] == h and b[1] == o and -.02 <= b[0] - t <= .25), default=None)
    if not z: continue
    b = z[0]; C["mua"] += 1; C["som"] += b[2] - b[0] < 2.7; C["noi"] += any(i[0] == h and x is not b and abs(x[2] - b[2]) < .05 and .03 < b[2] - x[0] < .9 for i, x in B.items())
p = st["t"] / 60; print(f"{kieu} {os.environ.get('DOI', '')}: goc mua {C['mua']} noi {C['noi']} = {100*C['noi']/max(C['mua'],1):.0f}% no som {C['som']} | qua/phut {len(DON)/p:.1f} qua noi/phut {T['noi_theo_ke']/p:.1f} loi ich/phut {st.get('loi',0)/p:.2f} | khong bom {100*st['khong']/st['n']:.0f}% thoi gian | het duong {T['pro_het_duong']} dinh {T['MINH_DINH']} p99 {sorted(TG)[len(TG)//2]}", flush=True)
