"""BỘ KIỂM của mon/ (không đụng game, không gửi phím).

    python kiem_mon.py                                   # bàn dựng tay: từng luật, từng ca hỏng
    python kiem_mon.py --ban-ghi FILE ... [--phan-xa S]  # phát lại: đoán "địch kịp ra không" so với chuyện thật ở từng đòn Đinh / Bóng điều khiển
    python kiem_mon.py --bay FILE ...                    # phát lại mọi lần bấm Keo / Đinh / Bẫy thật: nhận lên / xịt, và có chặn trước được lần xịt không"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nen_mon import *
from bam import cach_bam, giay_bam, LEN, TRAI
from dat_san import Bay, LoXo
from don_no import BongDieuKhien, Dinh, Khien, PhiTieu
RONG = "0" * 195; HONG = []
def O(c, r): return r * 15 + c


def xem(ten, dung, *them):
    print(("ĐÚNG " if dung else "HỎNG ") + ten, *(() if dung else them)); HONG.append(ten) if not dung else None


def luoi(*dat):
    l = list(RONG)
    for c, r, k in dat: l[O(c, r)] = k
    return "".join(l)


def tt_(c=5, r=5, dx=0, dy=0, **k): d = dict(now=100.0, luoi=RONG, x=c * 40 + 20 + dx, y=r * 40 + 20 + dy, v=200.0, suc=3, tui={"pin": 2, "shield": 2, "remote": 2, "dart": 2, "glue": 2, "trap": 1, "spring": 2}); d.update(k); return TinhThe(**d)
def boss(c, r, dx=0, dy=0, **k): d = dict(id="b", x=c * 40 + 20 + dx, y=r * 40 + 20 + dy, v=265.0, phan_xa=0.15); d.update(k); return Dich(**d)


class Game:
    """bàn giả: trả lời thay bộ nhớ sau đúng độ trễ đo được; hong = các món bấm không ăn"""
    def __init__(self, tt, hong=(), chay=None): self.tt = tt; self.hong = hong; self.viec = []; self.bam = []; self.no = []; self.chay = chay
    def buoc(self, l, dt=0.01):
        tt = self.tt; n = tt.now
        if l.bam:
            self.bam.append(l.bam)
            if l.bam not in self.hong: self.viec.append((n + 0.08, l.bam, tt.o))
        if l.space:
            if tt.xa_minh: self.viec.append((n + 0.145, "kich", next(iter(tt.xa_minh))))
            elif tt.bay.get(tt.o) == "pin": self.viec.append((n + 0.07, "no_dinh", tt.o))
        tt.now = n + dt
        for v in [v for v in self.viec if v[0] <= tt.now]:
            self.viec.remove(v); _, k, o = v
            if k in ("shield", "shieldplus", "tshield"): tt.het_khien = tt.now + TS["khien"][k]; tt.tui[k] -= 1
            elif k == "pin" and o in tt.bong: tt.tui[k] -= 1; self.viec.append((tt.now + 0.06, "no_bom", o))
            elif k == "no_bom": tt.bong.pop(o, None); self.no.append((tt.now, o))
            elif k == "pin": tt.bay[o] = "pin"; tt.tui[k] -= 1
            elif k == "remote": tt.bong[o] = (None, tt.suc, True); tt.xa_minh = frozenset({o}); tt.tui[k] -= 1
            elif k == "kich": tt.bong.pop(o, None); tt.xa_minh = frozenset(); self.no.append((tt.now, o))
            elif k == "no_dinh": tt.bay.pop(o, None); self.no.append((tt.now, o))
        if tt.het_khien and tt.now >= tt.het_khien: tt.het_khien = 0.0
        if self.chay: self.chay(tt)


def choi(m, g, giay=3.0, chot=lambda tt: True):
    ra = None; het = g.tt.now + giay
    while m.dang and g.tt.now < het: l = m.nhip(g.tt, chot(g.tt)); ra = l.xong or ra; g.buoc(l)
    return ra


def ban_tay():
    from tinh_the import DocTinhThe      # 19/12: chèn trường mới vào giữa TinhThe làm DocTinhThe truyền lệch chỗ, mọi bộ phát lại hỏng mà bàn tay vẫn đúng
    ng = [dict(minh=1, ten="MxD", id="m", x=220, y=220, x2=220, y2=220, guc=0, khien=0, bat_tu=0, toc=6, huong="Right", di=1, suc=3, nhot=0, thu=""), dict(minh=0, ten="B", id="b", x=300, y=220, x2=300, y2=220, guc=0, khien=0, bat_tu=0, toc=8, huong="Left", di=0, suc=3, nhot=0, thu="")]
    z = DocTinhThe({"MxD"}).nhip(5.0, RONG, ng, {"q": (2, 3)}, {(1, 1): 0.5}, {(4, 4): "pin"}, {"pin": 2}, {"q": 4}, gio=3.0); xem("DocTinhThe: trường nào vào đúng chỗ nấy", z.bong == {O(2, 3): (5.0 + TS["no_thuong"], 4, None)} and z.hien == {O(2, 3): 5.0} and z.bay == {O(4, 4): "pin"} and z.tia == {O(1, 1): 5.5} and z.tui == {"pin": 2} and len(z.dich) == 1 and z.vao_game and z.h == 0 and z.xa_minh == frozenset() and z.het_khien == 0.0, z)
    v, theo = vung(tt_(bong={O(8, 5): (101.0, 2, True), O(8, 7): (102.0, 4, True)}), O(5, 5), 3, 100.0)
    xem("vùng: kéo bom nằm trong tia nổ theo, cả dây", set(theo) == {O(8, 5), O(8, 7)} and O(12, 7) in v and abs(v[O(8, 5)] - 100.066) < 1e-6, theo)
    xem("vùng: thùng chặn tia", O(7, 5) not in vung(tt_(luoi=luoi((7, 5, "2"))), O(5, 5), 3, 0)[0])
    xem("vùng: Bóng điều khiển nằm trong tia thì nổ theo", vung(tt_(bong={O(7, 5): (None, 3, True)}), O(5, 5), 3, 0)[1] == [O(7, 5)])
    t = tt_(); v = vung(t, O(5, 5), 3, 100.07)[0]; b = boss(6, 5)
    xem("kịp: báo trước 0,07 s thì địch cách 1 bước vẫn dính", kip(t, b, v, 100.0).dinh); v = vung(t, O(5, 5), 3, 100.6)[0]
    xem("kịp: báo trước 0,6 s thì ra kịp", not kip(t, b, v, 100.0).dinh)
    xem("kịp: địch dính Keo thì 0,4 s không ra nổi", kip(t, boss(6, 5, v=65.0), vung(t, O(5, 5), 3, 100.4)[0], 100.0).dinh)
    hop = luoi(*[(c, r, "1") for c in range(5, 10) for r in (4, 6)], (9, 5, "1"), (4, 4, "1"), (4, 6, "1")); t = tt_(luoi=hop, bong={O(5, 5): (102, 5, True)}); v = vung(t, O(5, 5), 5, 102)[0]
    xem("kịp: ngõ cụt, bom chặn lối thì dính dù báo trước 2 s", kip(t, boss(8, 5), v, 100.0).loi == -1)
    xem("Đinh: ô đã có bẫy thì không", Dinh().xet(tt_(bay={O(5, 5): "glue"})).ly_do == "o_co_bay")
    xem("Đinh: còn Bóng điều khiển thì không (Space = kích)", Dinh().xet(tt_(xa_minh=frozenset({3}))).ly_do == "con_bong_dieu_khien")
    xem("Đinh: đang trớn ra khỏi ô thì không bật khiên", Dinh().xet(tt_(dx=18, h=0)).ly_do == "dang_truot" and Dinh().xet(tt_(dx=12, h=0)).duoc)
    xem("Đinh: khiên cũ sắp hết thì đợi", Dinh().xet(tt_(het_khien=101.0)).ly_do == "khien_cu_sap_het")
    xem("Đinh: địch đang khiên thì không tính là trúng", Dinh().xet(tt_(dich=[boss(6, 5, mien=103.0)])).du == {})
    xem("Đinh: báo nick mình đứng trong tia", Dinh().xet(tt_(ban=[(7 * 40 + 20, 5 * 40 + 20)])).ban)
    g = Game(tt_(dich=[boss(6, 5)])); m = Dinh(); m.mo(g.tt); kq = choi(m, g); xem("Đinh: trọn đòn khiên -> Đinh -> Space -> nổ", kq == "an" and g.bam == ["shield", "pin"] and len(g.no) == 1 and g.no[0][0] - 100 < 0.35, kq, g.bam, g.no)
    g = Game(tt_(), hong=("pin",)); m = Dinh(); m.mo(g.tt); kq = choi(m, g); xem("Đinh: không lên sàn thì báo xịt, nhớ ô để đổi chỗ, chỉ bấm 1 lần", kq == "xit:dinh_khong_len" and g.bam.count("pin") == 1 and m.xet(g.tt).ly_do == "o_vua_hut", kq, g.bam)
    g = Game(tt_(tui={"pin": 1, "shield": 1, "tshield": 1}), hong=("shield", "tshield")); m = Dinh(); m.mo(g.tt); xem("Đinh: khiên không lên thì bỏ, không phí Đinh", choi(m, g) == "xit:khien_khong_len" and "pin" not in g.bam, g.bam)
    g = Game(tt_(dich=[boss(6, 5)])); m = Dinh(); m.mo(g.tt); kq = choi(m, g, chot=lambda tt: False); xem("Đinh: não không chốt thì giữ lại Đinh", kq == "xit:dich_di_mat" and "pin" not in g.bam, kq, g.bam)
    def truot(tt):
        if tt.bay: tt.x = 6 * 40 + 20
    g = Game(tt_(), chay=truot); m = Dinh(); m.mo(g.tt); xem("Đinh: đã đặt mà rời ô thì bỏ", choi(m, g, chot=lambda tt: not tt.bay) == "xit:roi_o")
    xem("Đinh: vừa Space mà bom chưa hiện thì ô không trống", Dinh().xet(tt_(cho_space=frozenset({O(5, 5)}))).ly_do == "cho_bom_hien")
    LB = dict(bong={O(5, 5): (102.0, 4, True), O(8, 5): (102.4, 3, False)}, hien={O(5, 5): 99.0}, het_khien=102.8); lb = lambda **k: Dinh().xet_len_bom(tt_(**{**LB, **k}))
    x = lb(dich=[boss(6, 5)]); xem("Đinh lên bom: tầm của quả đang nằm, kéo dây chuyền, không cần suất, kiểu B", x.duoc and x.kieu == "B" and x.theo == (O(8, 5),) and O(9, 5) in x.vung and x.p["b"] > 0.6 and lb(suat=0).duoc, x)
    xem("Đinh lên bom: bom người khác là kiểu C", lb(bong={O(5, 5): (102.0, 4, False)}).kieu == "C")
    xem("Đinh lên bom: các ca phải chặn", [lb(**k).ly_do for k in (dict(hien={O(5, 5): 99.96}), dict(hien={}), dict(dx=13), dict(het_khien=0.0), dict(het_khien=101.0), dict(bong={O(5, 5): (100.2, 4, True)}), dict(bong={}), dict(bong={O(5, 5): (None, 4, True)}), dict(tui={"pin": 0}), dict(dx=9, h=0, v=800.0))] == ["bom_vua_hien", "bom_vua_hien", "lech_tam", "khien_chua_du", "khien_chua_du", "bom_sap_tu_no", "o_khong_co_bom", "la_bong_dieu_khien", "het_dinh", "dang_truot"], [lb(**k).ly_do for k in (dict(hien={O(5, 5): 99.96}), dict(dx=13), dict(dx=9, h=0, v=800.0))])
    g = Game(tt_(**{k: dict(z) if isinstance(z, dict) else z for k, z in LB.items()})); m = Dinh(); g.buoc(m.mo_len_bom(g.tt)); kq = choi(m, g); xem("Đinh lên bom: bấm 1 lần, bom nổ thì ăn", kq == "an" and g.bam == ["pin"] and O(5, 5) not in g.tt.bong, kq, g.bam)
    g = Game(tt_(**{k: dict(z) if isinstance(z, dict) else z for k, z in LB.items()}), hong=("pin",)); m = Dinh(); g.buoc(m.mo_len_bom(g.tt)); kq = choi(m, g); xem("Đinh lên bom: không nổ thì xịt, không bấm lại ở ô đó", kq == "xit:len_bom_khong_no" and g.bam == ["pin"] and m.xet_len_bom(g.tt).ly_do == "o_vua_hut", kq, m.xet_len_bom(g.tt).ly_do)
    k = Khien(); t = tt_(tui={"shield": 2, "tshield": 1}); a = k.bam(t); b2 = k.bam(t); t.now += 0.4; c = k.bam(t); xem("Khiên: chờ xác nhận, hụt thì đổi loại", (a, b2, c) == ("shield", None, "tshield"), a, b2, c)
    xem("Khiên: khiên cũ còn thì không bấm", Khien().bam(tt_(het_khien=100.2)) is None)
    def ra(tt):
        if g.bam: tt.y += 2.0; tt.h = 2
    x = BongDieuKhien().xet(tt_(suc=2, luoi=luoi((4, 5, "1"), (6, 5, "1")), dich=[boss(5, 3)])); xem("Bóng ĐK: tính cả giờ mình chạy ra vào lúc báo trước", x.duoc and x.w > 0.3, x)
    x = BongDieuKhien().xet(tt_(dich=[boss(6, 5)])); xem("Bóng ĐK: địch đứng trong tia mà có lối ra thì đoán là RA KỊP", x.duoc and not x.dinh, x.w, x.du)
    xem("Bóng ĐK: ô có Đinh thì không", BongDieuKhien().xet(tt_(bay={O(5, 5): "pin"})).ly_do == "o_co_bay")
    xem("Bóng ĐK: ô sắp bị bom khác nổ tới thì không", BongDieuKhien().xet(tt_(bong={O(5, 7): (100.3, 3, False)})).ly_do == "sap_bi_no_lay")
    g = Game(tt_(suc=2), chay=ra); m = BongDieuKhien(); g.buoc(m.mo(g.tt)); kq = choi(m, g); o = o_cua(g.tt.x, g.tt.y); xem("Bóng ĐK: thả -> ra khỏi tia -> kích 1 lần -> nổ", kq == "an" and len(g.no) == 1 and o not in vung(g.tt, O(5, 5), 2, 0)[0], kq, g.no, o)
    g = Game(tt_(), hong=("remote",)); m = BongDieuKhien(); g.buoc(m.mo(g.tt)); xem("Bóng ĐK: không lên thì xịt", choi(m, g) == "xit:khong_len")
    x = PhiTieu().xet(tt_(h=0, bong={O(10, 5): (102.0, 3, True)})); xem("Phi tiêu: nhắm bom đầu tiên trên đường, giờ bay theo số đo", x.duoc and x.theo[0] == O(10, 5) and abs(x.w - 0.29) < 1e-6, x)
    xem("Phi tiêu: cách 1 ô / vướng thùng / bom sắp nổ thì không", [PhiTieu().xet(tt_(h=0, bong={O(6, 5): (102.0, 3, True)})).ly_do, PhiTieu().xet(tt_(h=0, luoi=luoi((7, 5, "2")), bong={O(10, 5): (102.0, 3, True)})).ly_do, PhiTieu().xet(tt_(h=0, bong={O(10, 5): (100.4, 3, True)})).ly_do] == ["qua_gan", "khong_co_bom_thang_hang", "bom_sap_tu_no"])
    xem("Phi tiêu: mình đứng trong vùng nổ mà không kịp ra thì không", PhiTieu().xet(tt_(h=0, luoi=luoi(*[(c, r, "1") for c in range(0, 12) for r in (4, 6)]), bong={O(8, 5): (102.0, 5, True)})).ly_do == "minh_trong_vung")
    t = tt_(); b = Bay(); xem("Keo: ô trống thì được, ô có bẫy / bom thì không; đang có tia vẫn được", [b.xet("glue", t)[0], b.xet("glue", tt_(bay={O(5, 5): "pin"}))[1], b.xet("glue", tt_(tia={O(5, 5): 100.3}))[0], b.xet("glue", tt_(bong={O(5, 5): (101, 2, True)}))[1]] == [True, "o_co_bay", True, "o_khong_trong"])
    b.da_bam("glue", t); t.now += 0.4; e = b.nhip(t); xem("Keo: 0,35 s không lên thì xịt và tránh ô đó", e == [("xit", "glue", O(5, 5), None)] and b.xet("glue", t)[1] == "o_vua_hut", e)
    t = tt_(); b = Bay(); b.da_bam("glue", t, 0.3); b.huy(); t.now += 1; xem("Keo: não tự huỷ bảng V thì không tính xịt, không cấm ô", b.nhip(t) == [] and b.xet("glue", t)[0])
    t = tt_(); b = Bay(); b.da_bam("glue", t); t.bay[O(5, 5)] = "glue"; e = b.nhip(t, keo=[("me", O(5, 5), True)]); xem("Keo: lên sàn; nick mình giẫm thì báo riêng; ô Keo là ô tránh", [z[0] for z in e] == ["len", "dinh_minh"] and b.o_tranh(t) == {O(5, 5)}, e)
    xem("ra_khoi: không chạy qua Keo", ra_khoi(tt_(luoi=luoi((4, 5, "1"), (5, 4, "1"), (5, 6, "1")), bay={O(6, 5): "glue"}), {O(5, 5): 0}) == (9.0, -1))
    xem("Bẫy chuột: phải kẹp giữa 2 thùng đối diện", [Bay().xet("trap", tt_(luoi=luoi(*d)))[0] for d in (((4, 5, "2"), (6, 5, "2")), ((5, 4, "2"), (5, 6, "2")), ((4, 5, "2"), (5, 6, "2")), ((4, 5, "1"), (6, 5, "1")))] == [True, True, False, False])
    xem("Lò xo: nhảy qua bom / thùng, ô đáp phải trống, sạch tia, không có Keo", [LoXo.xet(tt_(**k), 0)[:2] for k in (dict(bong={O(6, 5): (101, 2, True)}), dict(luoi=luoi((6, 5, "2"))), dict(), dict(luoi=luoi((6, 5, "2"), (7, 5, "2"))), dict(luoi=luoi((6, 5, "2")), tia={O(7, 5): 101.0}), dict(luoi=luoi((6, 5, "2")), bay={O(7, 5): "glue"}))] == [(True, ""), (True, ""), (False, "khong_co_vat_can"), (False, "o_dap_bi_chan"), (False, "o_dap_con_tia"), (False, "o_dap_co_bay")])
    xem("đang đếm ngược thì món nào cũng không", not any([Dinh().xet(tt_(vao_game=False)).duoc, BongDieuKhien().xet(tt_(vao_game=False)).duoc, Bay().xet("glue", tt_(vao_game=False))[0]]))
    od = ["spring", "shieldplus", "shield", "needle", "dart", "remote", "pin", "", "", "", "", "drill", "", "glue", "", "trap"]; xem("đường bấm: ô số / Ctrl / bảng V / không mang", [cach_bam("pin", od), cach_bam("glue", od, "glue"), cach_bam("drill", od), cach_bam("can", od)] == [("so", 7), ("ctrl",), ("bang", [TRAI, TRAI, LEN, LEN]), None] and giay_bam(cach_bam("trap", od)) < 0.36, cach_bam("drill", od))
    p = [round(BongDieuKhien().xet(tt_(suc=3, het_khien=k, dich=[boss(6, 5, v=v)])).p["b"], 2) for k, v in ((0.0, 265), (0.0, 65), (102.0, 265))]; xem("Bóng ĐK: điểm tăng khi địch dính Keo, và khi mình có khiên đứng kích liền", p[0] < 0.15 < p[1] and p[2] > 0.45, p)
    p = [Dinh().xet(tt_(het_khien=102.0, dich=[boss(6, 5, phan_xa=x)])).p["b"] for x in (0.15, 0.23)]; xem("Đinh: điểm cao với cả boss lẫn máy, chỉ đổi tham số", min(p) > 0.6, p)


def ban_ghi(fs, phan_xa):
    """đoán lúc quả / Đinh vừa hiện so với chuyện thật"""
    from do_mon import PHE, cac_don, don, nap
    from tinh_the import DocTinhThe
    T = {}
    for f in fs:
        try: L, _ = nap(f)
        except Exception as e: print("bỏ", f, e); continue
        dt = DocTinhThe(PHE, phan_xa); n = 0; tt = None
        for kieu, k0, k1, o in sorted(cac_don(L), key=lambda z: z[1]):
            while n <= k0: s = L[n]; tt = dt.nhip(s["t"], s["luoi"], s["ng"], s["bong"], s["tia"], s["bay"], s["tui"], s["pw"], s["xa"], s["keo"], gio=s["gio"]); n += 1      # nuôi liên tục để có giờ bom, hướng chạy
            d = don(L, k0, k1, o, kieu, None)
            if not d["no"] or d["nam"] > 1.0 or tt is None: continue
            luc = tt.now + d["nam"]; v, _ = vung(tt, O(*o), tt.suc, luc); X = {x["id"]: x for x in d["dich"]}
            for e in tt.dich:
                x = X.get(e.id)
                if x is None or x["che"] or x["che0"] or e.nhot or e.mien > luc: continue
                q = kip(tt, e, v, tt.now); loai = "trong, đoán KHÔNG kịp" if q.dinh and e.o in v else "trong, đoán kịp" if e.o in v else "ngoài vùng"; a = T.setdefault((kieu, loai), [0, 0]); a[0] += 1; a[1] += bool(x["trung"] or x["khien_bat"] or x["mat_thu"])
    for k in sorted(T): print(f"   {k[0]:5} {k[1]:24} {T[k][0]:4} lượt, ăn {T[k][1]:3} ({100 * T[k][1] / T[k][0]:.0f} %)")
    return T


def bay_that(fs):
    """phát lại mọi lần bot THẬT bấm Keo / Đinh / Bẫy: lớp Bay nhận lên / xịt có khớp sàn không; xet() có chặn trước được những lần xịt không"""
    from do_mon import PHE, nap
    from tinh_the import DocTinhThe
    T = {"len": 0, "xit": 0, "xit_da_chan": 0, "len_bi_chan_oan": 0}; ly = {}
    for f in fs:
        try: L, ev = nap(f)
        except Exception: continue
        bam = sorted([(e["t"], e.get("mon"), 0.4 if e["sk"] == "pro_bay" else 0.0) for _, e in ev if e.get("sk") == "boss_bam" and e.get("mon") in ("glue", "pin") or e.get("sk") == "pro_bay" and e.get("mon") in ("glue", "trap", "banana")]); dt = DocTinhThe(PHE); b = Bay(); n = 0
        for s in L:
            tt = dt.nhip(s["t"], s["luoi"], s["ng"], s["bong"], s["tia"], s["bay"], s["tui"], s["pw"], s["xa"], s["keo"], gio=s["gio"])
            if tt is None: continue
            for z in b.nhip(tt):
                if z[0] in ("len", "xit") and cho: T[z[0]] += 1; T["xit_da_chan"] += z[0] == "xit" and not cho[0]; T["len_bi_chan_oan"] += z[0] == "len" and not cho[0]; k = (z[0], cho[1]); ly[k] = ly.get(k, 0) + 1
            while n < len(bam) and bam[n][0] <= s["t"]:
                _, mon, tre = bam[n]; n += 1; tt.tui = {**tt.tui, mon: max(1, tt.tui.get(mon, 0))}
                if b.cho: continue
                cho = b.xet(mon, tt); b.da_bam(mon, tt, tre)
    print(T, ly)


if __name__ == "__main__":
    if "--ban-ghi" in sys.argv: ban_ghi([a for a in sys.argv if a.endswith(".gz")], float(sys.argv[sys.argv.index("--phan-xa") + 1]) if "--phan-xa" in sys.argv else 0.15)
    elif "--bay" in sys.argv: bay_that([a for a in sys.argv if a.endswith(".gz")])
    else: ban_tay(); print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
