"""Chạy trận ĐO thật (gửi phím vào PID game): dựng phòng, vào trận, vừa sống vừa làm động tác đo; bản ghi phân tích bằng phan_tich.py.

    python chay_do.py PID --kieu di  --may 1 --level rat_de     # di chuyển / phím / đặt bóng (động tác ngẫu nhiên)
    python chay_do.py PID --kieu may --may 4 --level cuc_kho    # 4 máy: tầm bóng, tia, trúng, Radar (--radar), Kính soi (--kinh GIAY)
    thêm: --tran N (số trận), --chi-doc (không gửi phím trong trận)
Bản ghi: ban_ghi/<ngày_giờ>_<kiểu>.jsonl.gz. Dừng: Ctrl+C / SIGTERM, luôn nhả hết phím.
"""
import argparse, os, random, signal, sys, time
import cv2
from ghi import BoGhi
from phim import Phim, TRAI, PHAI, XUONG, LEN, SPACE, CTRL, VEC_HUONG
from lai import BanDo, NhoBong, minh, o_cua, phim_toi

D = os.path.dirname(os.path.abspath(__file__))
MON_TOT = {1, 2, 3, 4}                     # Bóng, Nước, Giày, Ultra
PHIM_SO = {1: 83, 2: 84, 3: 85, 4: 86, 5: 87, 6: 88, 7: 89, 8: 91}
VUONG = {TRAI: (LEN, XUONG), PHAI: (LEN, XUONG), LEN: (TRAI, PHAI), XUONG: (TRAI, PHAI)}


class Nguy(Exception): pass
class HetTran(Exception): pass


class Do:
    def __init__(self, pid, file, a):
        self.a = a; self.nho = NhoBong()
        self.g = BoGhi(pid, file, moi=self.nho.cap_nhat); self.p = Phim(pid, ghi=self.g.phim)
        self.cua = set(); self.t_dat = 0; self.keh = None; self.t_keh = 0; self.t_mon = {}; self.so_nua = 0; self.duoi = [3.0, 17.0]      # dy phía dưới tia: [đã trúng, đã thoát]

    def dong(self):
        try: self.p.dong()
        finally: self.g.dong()

    # ---- trạng thái ----
    @property
    def s(self): return self.g.s
    def ban(self, **k):
        m = minh(self.s); return BanDo(self.s, self.nho, 30 * m["toc"], **k)     # 30 px/s mỗi nấc: hơi chậm hơn thật cho chắc

    def con_tran(self):
        if not self.g.chay: raise RuntimeError(f"bộ ghi dừng: {self.g.loi}")
        s = self.s; m = minh(s)
        if s["man"] != 4 or s["xong"] or m is None or m["guc"]: raise HetTran
        return m

    def ngu(self, dt, nguong=1.1):
        """chờ dt giây; ô đang đứng (và ô thân lấn sang) sắp có tia trong `nguong` giây thì bỏ động tác"""
        het = time.perf_counter() + dt
        while True:
            m = self.con_tran(); b = self.ban()
            for dx, dy in ((0, 0), (14, 0), (-14, 0), (0, 14), (0, -14)):
                q = (int((m["x"] + dx) // 40), int((m["y"] + dy) // 40))
                if not b.an(q, 0, nguong): raise Nguy
            con = het - time.perf_counter()
            if con <= 0: return
            time.sleep(min(con, 0.01))

    # ---- sống + mở thùng ----
    def lai(self, muc=True):
        """1 nhịp lái: né > nhặt món > phá thùng; trả True nếu đang yên (an toàn, không còn việc)"""
        m = self.con_tran(); o = o_cua(m); b = self.ban(); now = self.s["t"]
        if m["nhot"]: self.p.huong(None); self.thoat_nhot(); return False
        dat = [x for x in self.s["bong"] if x[0] in self.cua]; moi = [x for x in self.s["bong"] if x[0] not in self.cua]
        for x in moi:
            if now - self.t_dat < 0.6 and abs(x[1] - o[0]) + abs(x[2] - o[1]) <= 1 and x[0] not in self.cua: self.cua.add(x[0]); dat.append(x)
        duong = None; yen = False
        if not b.an(o, 0, 99): duong = b.duong(o); self.keh = None
        elif muc:
            if self.keh is None or now - self.t_keh > 0.25: self.keh = self._ke_hoach(b, o, m, len(dat)); self.t_keh = now
            if self.keh:
                viec, dich = self.keh
                duong = b.duong(o, lambda q: q == dich)
                if viec == "dat" and o == dich:
                    if now - self.t_dat > 0.45 and self.ban(them=(*o, m["suc"])).duong(o): self.p.bam(SPACE, 0.05); self.t_dat = time.perf_counter()
                    self.keh = None
            else: yen = True
        else: yen = True
        q = duong[1] if duong and len(duong) > 1 else o
        self.p.huong(phim_toi(m, q)); return yen

    def _ke_hoach(self, b, o, m, so_dat):
        mon = {(d[0], d[1]) for d in self.s["do"] if d[2] in MON_TOT and d[3] <= 0}
        xau = {(d[0], d[1]) for d in self.s["do"] if d[2] not in MON_TOT}
        b.bong.update({q: (99, 0) for q in xau})              # né ô món lạ (thú, quỷ)
        if mon:
            d = b.duong(o, lambda q: q in mon)
            if d: return "nhat", d[-1]
        if so_dat < max(1, m["bong"]):
            for can in (3, 2, 1):
                d = b.duong(o, lambda q: b.so_thung(q, m["suc"]) >= can and q not in b.bong and self._thoat(b, q, m["suc"]))
                if d: return "dat", d[-1]
        return None

    def _thoat(self, b, q, suc):
        b2 = BanDo(self.s, self.nho, b.v, them=(*q, suc)); b2.bong.update({k: v for k, v in b.bong.items() if v[1] == 0})
        return b2.duong(q) is not None

    # ---- động tác đo (mọi phím đều vào bản ghi) ----
    def trong(self, o, ma, b=None):
        """số ô sàn liền nhau từ ô o theo hướng phím ma"""
        b = b or self.ban(); dc, dr = VEC_HUONG[ma]; n = 0
        while b.di_duoc((o[0] + dc * (n + 1), o[1] + dr * (n + 1))): n += 1
        return n

    def dt_di(self):
        o = o_cua(self.con_tran()); ds = [k for k in VEC_HUONG if self.trong(o, k) >= 1]
        if not ds: return
        k = max(ds, key=lambda k: self.trong(o, k) + random.random() * 3); t = random.choice([0.03, 0.06, 0.1, 0.2, 0.4, 0.8, 1.4])
        self.g.su_kien("di", ma=k, giu=t); self.p.xuong(k); self.ngu(t); self.p.len(k); self.ngu(0.3)

    def dt_re(self):
        """đứng lệch tâm một khoảng CHỌN TRƯỚC dọc hành lang rồi bấm hướng vuông góc; ghi ô trước mặt của làn mình + làn phía lệch"""
        m = self.con_tran(); o = o_cua(m); b = self.ban(); ds = []
        for k, (dc, dr) in VEC_HUONG.items():            # k = phía lệch, v = phím bấm
            for v in VUONG[k]:
                ec, er = VEC_HUONG[v]; minh_ = b.di_duoc((o[0] + ec, o[1] + er)); ben = b.di_duoc((o[0] + dc, o[1] + dr)); ben_truoc = ben and b.di_duoc((o[0] + dc + ec, o[1] + dr + er))
                if ben and (minh_ or ben_truoc): ds.append((k, v, minh_, ben_truoc))
        if not ds: return self.dt_di()
        hiem = [d for d in ds if d[2] != d[3]]; k, v, lm, lb = random.choice(hiem or ds); lech = random.choice([2, 4, 6, 8, 10, 12, 14, 16, 18, 19]); dc, dr = VEC_HUONG[k]
        if not self._toi_px(o, dc * lech, dr * lech, sai=1.2): return
        self.ngu(0.15); m = self.con_tran()
        self.g.su_kien("re", ma=v, phia=k, lech=lech, lan_minh=lm, lan_ben=lb, o=o, x=m["x"], y=m["y"]); self.p.xuong(v); self.ngu(0.4); self.p.len(v); self.ngu(0.15)

    def dt_hai_phim(self):
        """đang giữ k, bấm thêm v (vuông góc hoặc ngược) rồi mới nhả k sau `chong` giây; chong < 0: nhả trước, bấm sau"""
        o = o_cua(self.con_tran()); ds = [k for k in VEC_HUONG if self.trong(o, k) >= 2]
        if not ds: return
        k = random.choice(ds); v = random.choice(VUONG[k] + ({TRAI: PHAI, PHAI: TRAI, LEN: XUONG, XUONG: LEN}[k],))
        chong = random.choice([0.0, 0.03, 0.15, 0.35, -0.03, -0.1]); self.p.xuong(k); self.ngu(random.uniform(0.12, 0.4))
        self.g.su_kien("hai_phim", cu=k, moi=v, chong=chong)
        if chong >= 0: self.p.xuong(v); self.ngu(chong) if chong else None; self.p.len(k)
        else: self.p.len(k); self.ngu(-chong); self.p.xuong(v)
        self.ngu(0.35); self.p.len(v); self.ngu(0.2)

    def dt_ep(self):
        """ép vào vật cản kề (tường / thùng / mép bàn); thùng có ô trống phía sau thì ép lâu xem có đẩy được không"""
        o = o_cua(self.con_tran()); b = self.ban(); ds = []
        for k, (dc, dr) in VEC_HUONG.items():
            q = (o[0] + dc, o[1] + dr)
            if not b.di_duoc(q): ds.append((k, b.o(*q), b.o(q[0] + dc, q[1] + dr)))
        if not ds: return self.dt_di()
        dd = [d for d in ds if d[1] == "2" and d[2] == "0"]; k, v, sau = random.choice(dd if dd and random.random() < 0.8 else ds); day = v == "2" and sau == "0"
        self.g.su_kien("ep", ma=k, vat=v, sau=sau); self.p.xuong(k); self.ngu(1.6 if day else 0.4); self.p.len(k); self.ngu(0.15)

    def dt_bong(self):
        """đang chạy thì bấm Space ở pha ngẫu nhiên, rồi (hoặc không) quay lại ép vào bóng"""
        m = self.con_tran(); o = o_cua(m); b = self.ban(); ds = [k for k in VEC_HUONG if self.trong(o, k) >= 2 and self._thoat(b, o, m["suc"])]
        if not ds: return self.dt_di()
        k = random.choice(ds); n = {TRAI: PHAI, PHAI: TRAI, LEN: XUONG, XUONG: LEN}[k]
        self.p.xuong(k); self.ngu(random.uniform(0.08, 0.3)); self.g.su_kien("bong", ma=k); self.p.bam(SPACE, 0.05); self.t_dat = time.perf_counter()
        self.ngu(random.uniform(0.15, 0.4)); self.p.len(k)
        if random.random() < 0.5: self.ngu(0.1); self.g.su_kien("ep_bong", ma=n); self.p.xuong(n); self.ngu(0.5); self.p.len(n)

    def _toi_px(self, q, dx=0.0, dy=0.0, sai=1.6, han=1.6):
        """đưa người tới (tâm ô q + (dx, dy)) bằng phím ngắn có phản hồi; True nếu tới trong `han` giây. Không tự né."""
        het = time.perf_counter() + han
        while time.perf_counter() < het:
            m = self.con_tran()
            if m["nhot"]: return False
            ex, ey = q[0] * 40 + 20 + dx - m["x"], q[1] * 40 + 20 + dy - m["y"]
            if abs(ex) <= sai and abs(ey) <= sai: self.p.huong(None); return True
            k = (PHAI if ex > 0 else TRAI) if abs(ex) > sai and (abs(ex) >= abs(ey) or abs(ey) <= sai) else (XUONG if ey > 0 else LEN)
            e = max(abs(ex), abs(ey)); self.p.huong(k)
            if e < 14: time.sleep(max(0.004, (e - 1) / (33.3 * m["toc"]))); self.p.huong(None); time.sleep(0.03)     # gần đích: nhấp đúng quãng
            else: time.sleep(0.006)
        self.p.huong(None); return False

    def dt_nua_o(self):
        """THỬ TRÚNG TIA: đặt bóng của mình ở A, đứng ở ô P cạnh 1 ô Q có tia, lệch ranh P|Q một khoảng định trước
        (lech > 0: tâm người đã LẤN vào ô tia chừng đó px; < 0: còn ở ngoài), đứng yên tới khi tia tan. Chỉ khi vắng và còn khiên tự động."""
        m = self.con_tran(); o = o_cua(m); b = self.ban(); tui = self.s["tui"]
        if tui.get("autoshield", 0) + tui.get("needle", 0) < 1 or self.so_nua >= 14 or not b.an(o, 0, 99): return
        if any(abs(n["x"] - m["x"]) + abs(n["y"] - m["y"]) < 120 for n in self.s["nguoi"] if not n["minh"] and n["song"]): return
        ds = []
        for k, (dc, dr) in VEC_HUONG.items():
            q = (o[0] + dc, o[1] + dr)
            if not b.di_duoc(q): continue
            for v in VUONG[k]:
                ec, er = VEC_HUONG[v]; p = (q[0] + ec, q[1] + er)
                if b.di_duoc(p) and b.an(p, 0, 99) and b.an(q, 0, 99) and (v == XUONG or not self.a.nua_duoi): ds.append((k, q, v, p))
        if not ds: return
        k, q, v, p = random.choice(ds); # ngưỡng khác nhau mỗi phía (SO_DO.md mục 7): đứng TRÊN tia trúng cả khi còn ngoài ô tia
        lech = random.choice([-14, -12, -11, -10, -9, -8, -6] if v == LEN else [0, 2, 4, 6, 8, 10] if v == XUONG else [2, 4, 5, 6, 7, 8])
        if v == XUONG: lech = 20 - (self.duoi[0] + self.duoi[1]) / 2         # chia đôi giữa dy đã trúng và dy đã thoát
        ec, er = VEC_HUONG[v]
        if not self._toi_px(o, sai=4): return
        self.p.bam(SPACE, 0.05); self.t_dat = time.perf_counter(); co = self.g.cho(lambda s: any((x[1], x[2]) == o for x in s["bong"]), 0.5)
        if not co: return
        self.so_nua += 1; t_no = time.perf_counter() + 2.9
        self._toi_px(q, sai=5); ok = self._toi_px(p, sai=4) and self._toi_px(p, -ec * (20 + lech), -er * (20 + lech), sai=1.2, han=1.0)
        m = self.con_tran(); self.g.su_kien("nua_o", bong=o, q=q, p=p, lech=lech, ok=ok, x=m["x"], y=m["y"], ma=v)
        while time.perf_counter() < t_no + 1.0 and not self.con_tran()["nhot"]: time.sleep(0.01)
        n = self.con_tran(); trung = n["nhot"] or n["khien"]; self.g.su_kien("nua_o_xong", nhot=n["nhot"], khien=n["khien"])
        if v == XUONG and ok and not m["khien"]:
            dy = m["y"] - q[1] * 40 - 20; self.duoi[0 if trung else 1] = dy; print(f"đứng dưới tia dy={dy:.1f}: {'TRÚNG' if trung else 'thoát'} -> khoảng {self.duoi}", flush=True)

    def thoat_nhot(self):
        """đang bị nhốt: bấm Kim (ô số)"""
        if time.perf_counter() - self.t_mon.get("needle", -9) > 1.0: self.dung_mon("needle")

    def dung_mon(self, ten):
        """bấm phím ô 1-8 đang chứa món (đọc từ bộ nhớ, không gán cứng); False nếu không có / hết"""
        o = self.o_do
        if ten not in o[:8] or self.s["tui"].get(ten, 0) <= 0: return False
        self.g.su_kien("dung_mon", mon=ten, o=o.index(ten) + 1); self.p.bam(PHIM_SO[o.index(ten) + 1], 0.06); self.t_mon[ten] = time.perf_counter(); return True

    def dung_kinh(self):
        """Kính soi nằm ô góc: mở bảng V, đưa con trỏ tới ô Kính (nhìn ảnh, ngoài bộ nhớ), Space. Đứng yên ~1-1,5 s."""
        from nao import kinh_soi as ks
        self.t_mon["scanner"] = time.perf_counter(); t = self.man_hinh
        if self.s["tui"].get("scanner", 0) <= 0 or "scanner" not in self.o_do: return False
        self.p.huong(None); m = self.con_tran(); self.g.su_kien("kinh_mo_bang", o=o_cua(m), soi=self.s["soi"]); self.p.bam(9, 0.08)
        goc = None; dich = None; het = time.perf_counter() + 4
        try:
            while time.perf_counter() < het:
                time.sleep(0.12); self.con_tran(); a = t.chup(); goc = ks.tim_bang(a) if a is not None else None
                if os.environ.get("ANH_V") and a is not None: cv2.imwrite(os.path.join(os.environ["ANH_V"], f"v_{time.time():.2f}.png"), a)
                if goc is None: continue
                dich = ks.tim_kinh_soi(a, goc) or (1, 4); ct = ks.con_tro(a, goc)
                if ct is None: continue
                if ct == dich:
                    self.g.su_kien("kinh_dung", o=o_cua(self.con_tran())); self.p.bam(SPACE, 0.08)
                    if self.g.cho(lambda s: s["tui"].get("scanner", 0) == 0, 0.8): return True
                    continue
                dx, dy = dich[0] - ct[0], dich[1] - ct[1]
                self.p.bam((PHAI if dx > 0 else TRAI) if dx else (XUONG if dy > 0 else LEN), 0.06)
        finally:
            time.sleep(0.15); a = t.chup()
            if a is not None and ks.tim_bang(a) is not None: self.p.bam(9, 0.08)
            print("kính: ô bảng", dich, "còn", self.s["tui"].get("scanner"), "soi", self.s["soi"], "ô đứng", o_cua(minh(self.s)), flush=True)
        return False

    # ---- vòng trận ----
    def vao(self):
        if self.g.cho(lambda s: s["man"] == 4 and s["nguoi"] and not s["xong"] and s["gio"] > 0.2 and s["luoi"], 20) is None: return False
        self.o_do = self.g.doc_o; self.g.su_kien("vao_tran", o_do=self.o_do, kieu_bong=self.g.kieu_bong, tui=self.s["tui"])
        s = self.s; print("ô đồ", self.o_do, "\ntúi", s["tui"], "\nkiểu bóng", self.g.kieu_bong)
        print("\n".join(s["luoi"][r * 15:(r + 1) * 15] for r in range(13)))
        for n in s["nguoi"]: print(n["ten"], o_cua(n), {k: n[k] for k in ("minh", "bong", "suc", "toc", "id")}, flush=True)
        print("soi", s["soi"], "còn", s["soi_con"]); return True

    def tran(self):
        a = self.a; t0 = time.perf_counter(); nghi_toi = 0; dong_tac = [self.dt_di, self.dt_re, self.dt_re, self.dt_re, self.dt_hai_phim, self.dt_hai_phim, self.dt_ep, self.dt_ep, self.dt_bong] + [self.dt_nua_o] * a.nua
        if a.nua_duoi: dong_tac = [self.dt_nua_o, self.dt_nua_o, self.dt_di, self.dt_ep]
        try:
            while True:
                if a.chi_doc: self.con_tran(); time.sleep(0.05); continue
                m = self.con_tran(); now = time.perf_counter()
                if a.radar and m["radar"] < 300 and now - self.t_mon.get("radar", -9) > 1.5: self.dung_mon("radar")
                if a.kinh is not None and now - t0 > a.kinh and "scanner" not in self.t_mon: self.dung_kinh()
                yen = self.lai()
                if a.kieu == "di" and (yen or now - t0 > a.mo) and now > nghi_toi and not m["nhot"] and not m["thu"]:
                    try: self.ngu(0, 2.2)             # bắt đầu khi còn yên >= 2,2 s (bỏ động tác khi < 1,1 s): khỏi vào / bỏ liên tục
                    except Nguy: nghi_toi = now + 0.1
                    else:
                        self.p.huong(None)
                        try: self.ngu(0.12); random.choice(dong_tac)(); self.g.su_kien("xong_dt"); nghi_toi = time.perf_counter() + random.uniform(0.2, 1.0)
                        except Nguy: self.g.su_kien("bo_dt"); nghi_toi = time.perf_counter() + 0.5
                        finally: self.p.huong(None); self.keh = None
                time.sleep(0.008)
        except HetTran: pass
        finally: self.p.nha_het()
        s = self.s; m = minh(s); self.g.su_kien("het_tran")
        print(f"hết trận: giờ {s['gio']:.1f}, màn {s['man']}, xong {s['xong']}, gục {m and m['guc']}, số lần đọc {self.g.so}, hỏng {self.g.hong}", flush=True)


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q.add_argument("pid", type=int)
    q.add_argument("--kieu", choices=("di", "may"), default="di"); q.add_argument("--may", type=int, default=1); q.add_argument("--level", default="rat_de")
    q.add_argument("--tran", type=int, default=1); q.add_argument("--chi-doc", action="store_true"); q.add_argument("--radar", action="store_true")
    q.add_argument("--nua", type=int, default=0, help="trọng số động tác thử đứng lệch ranh ô tia (tốn khiên tự động)")
    q.add_argument("--nua-duoi", action="store_true", help="chỉ thử phía DƯỚI tia")
    q.add_argument("--kinh", type=float, default=None); q.add_argument("--mo", type=float, default=30, help="giây đầu trận dành cho mở thùng (kiểu di)")
    q.add_argument("--giu-phong", action="store_true", help="dùng luôn phòng đang ở (đúng số máy + level)")
    a = q.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    from phong_do import PhongDo
    ph = PhongDo(a.pid)
    for i in range(a.tran):
        if not ph.dung(a.may, a.level, moi=i == 0 and ph.trong_phong() and not a.giu_phong): print("dựng phòng hỏng"); return 1
        f = os.path.join(D, "ban_ghi", time.strftime("%Y%m%d_%H%M%S_") + a.kieu + ".jsonl.gz"); d = Do(a.pid, f, a); d.man_hinh = ph.t
        try:
            if not ph.vao_tran(d.p): print("không vào được trận (nhân vật / F5)"); return 1
            print("bản ghi", f, flush=True)
            if d.vao(): d.tran()
            time.sleep(1.5)
        finally: d.dong()
        print("về phòng:", ph.cho_phong(30), flush=True)
    return 0


if __name__ == "__main__": sys.exit(main())
