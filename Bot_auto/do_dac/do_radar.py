"""Đo RADAR trong trận thật (4 máy Cực khó): vừa sống bằng chay_do.Do.lai vừa bật Radar theo kịch bản; phân tích bằng phan_tich_radar.py.

    python do_radar.py PID --kieu ngat|noi|don [--giu-phong]
ngat: bật lần đầu khi đã có bóng máy nằm sẵn, để HẾT HẲN, chờ có bóng máy nằm sẵn rồi bật lại (đo trễ, hết thì pw về 0)
noi:  bấm cái nối tiếp khi còn <= --con giây (đo phủ liền, giới hạn mỗi trận)
don:  bấm liên tiếp mỗi 1,5 s tới khi hết / bị từ chối (đo cộng dồn hay đặt lại), sau đó như noi
Bấm không chặn vòng lái (giữ 60 ms), xen kẽ phím 1 hàng số (18) và phím 1 bàn số (83); sau 0,4 s mà ms Radar không tăng = hụt.
"""
import argparse, os, signal, sys, time
import chay_do
from chay_do import Do, HetTran, Nguy, D
from lai import minh, o_cua
from phim import VEC_HUONG

MA_O = {1: (18, 83), 2: (19, 84), 3: (20, 85), 4: (21, 86), 5: (23, 87), 6: (22, 88)}


class DoRadar(Do):
    def __init__(self, pid, file, a):
        super().__init__(pid, file, a); self.dang = None; self.lan = self.an = self.hut = 0; self.hut_lien = 0; self.t_bam = 0; self.can_tu = None; self.giu_den = 0; self.so_day = 0; self.t_day = 0

    def may_nam_san(self): return sum(1 for b in self.s["bong"] if not b[6] and not b[4])

    def muon_bat(self, m, now):
        con = m["radar"]; k = self.a.kieu
        if self.hut_lien >= 4 or now - self.t_bam < 1.5: return False
        if k == "don" and self.an < self.a.don: return True
        if k == "ngat": return con <= 0 and self.may_nam_san() >= 2
        return con <= self.a.con * 1000

    def yen_thang(self, m, k, giay=1.3):
        """đi thẳng hướng k thêm 2 ô vẫn không gặp tia trong `giay` giây"""
        b = self.ban(); o = o_cua(m); dc, dr = VEC_HUONG[k]
        return not m["nhot"] and all(b.di_duoc((o[0] + dc * i, o[1] + dr * i)) and b.an((o[0] + dc * i, o[1] + dr * i), 0, giay) for i in (1, 2)) and b.an(o, 0, giay)

    def thu_day(self, m):
        """kề thùng có ô trống phía sau: ép 0,45 s xem có đẩy được không (đối chiếu Box_Movable); chỉ khi ô đứng yên toàn"""
        now = time.perf_counter(); o = o_cua(m); b = self.ban()
        if self.so_day >= 10 or now - self.t_day < 4 or m["nhot"] or m["thu"] or not b.an(o, 0, 2.5): return
        for k, (dc, dr) in VEC_HUONG.items():
            q = (o[0] + dc, o[1] + dr); sau = (q[0] + dc, q[1] + dr)
            if b.o(*q) != "2" or b.o(*sau) != "0" or sau in b.bong: continue
            self.t_day = now; self.so_day += 1; khoi = next((e.hex() for e in self.g.khoi if (int.from_bytes(e[4:8], "little"), int.from_bytes(e[0:4], "little")) == q), None)
            try:
                if not self._toi_px(o, sai=3, han=0.5): return
                self.g.su_kien("day", ma=k, o=o, thung=q, khoi=khoi); self.p.huong(k); self.ngu(0.45, 1.2)
            except Nguy: pass
            self.g.su_kien("day_xong", dich=self.s["luoi"][q[1] * 15 + q[0]] == "0"); self.keh = None; return

    def nhip_radar(self, m):
        """1 nhịp, không chặn: nhả phím khi đủ 60 ms, chấm kết quả sau 0,4 s, hoặc bấm mới (ưu tiên lúc đang chạy thẳng)"""
        now = time.perf_counter()
        if self.dang:
            ma, t, con, n = self.dang
            if ma in self.p.giu and now - t >= 0.06: self.p.len(ma)
            if m["radar"] > con + 500:
                self.an += 1; self.hut_lien = 0; self.g.su_kien("radar_an", ma=ma, tre=round(now - t, 4), truoc=con, sau=m["radar"], tui=self.s["tui"].get("radar"), lan=n)
                print(f"  Radar ăn lần {self.an}: phím {ma}, trễ {1000 * (now - t):.0f} ms, {con} -> {m['radar']} ms, túi {self.s['tui'].get('radar')}, giây trận {self.s['gio']:.1f}", flush=True)
                if ma in self.p.giu: self.p.len(ma)
                self.dang = None
            elif now - t > 0.4:
                self.hut += 1; self.hut_lien += 1; self.g.su_kien("radar_hut", ma=ma, truoc=con, tui=self.s["tui"].get("radar"), lan=n)
                print(f"  Radar HỤT: phím {ma}, còn {con} ms, túi {self.s['tui'].get('radar')}, giây trận {self.s['gio']:.1f}", flush=True); self.dang = None; self.t_bam = now - 1.2
            return
        if "radar" not in self.o_do[:6] or m["nhot"] or not self.muon_bat(m, now): self.can_tu = None; return
        self.can_tu = self.can_tu or now; giu = [k for k in self.p.giu if k in VEC_HUONG]; di = len(giu) == 1 and self.yen_thang(m, giu[0])
        if not di and now - self.can_tu < 1.35: return
        o = self.o_do.index("radar") + 1; ma = MA_O[o][self.lan % 2]; self.lan += 1
        self.g.su_kien("radar_bam", ma=ma, giu=giu, di=di, con=m["radar"], bong=[(b[0], b[5]) for b in self.s["bong"]], lan=self.lan)
        if di: self.giu_den = now + 0.3          # giữ thẳng 0,3 s để đo có khựng không
        self.dang = (ma, self.p.xuong(ma), m["radar"], self.lan); self.t_bam = now

    def tran(self):
        try:
            while True:
                m = self.con_tran(); self.nhip_radar(m)
                if time.perf_counter() >= self.giu_den or m["nhot"]:
                    if not self.dang: self.thu_day(m)
                    self.lai()
                time.sleep(0.006)
        except HetTran: pass
        finally: self.p.nha_het(); [self.p.len(k) for k in (18, 83)]
        s = self.s; m = minh(s); self.g.su_kien("het_tran")
        print(f"hết trận: giây {s['gio']:.1f}, còn {s['con']}, màn {s['man']}, gục {m and m['guc']}; Radar bấm {self.lan}, ăn {self.an}, hụt {self.hut}, túi {s['tui'].get('radar')}; đọc {self.g.so}, hỏng {self.g.hong}", flush=True)


def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q.add_argument("pid", type=int)
    q.add_argument("--kieu", choices=("ngat", "noi", "don"), default="noi"); q.add_argument("--con", type=float, default=3.0); q.add_argument("--don", type=int, default=3)
    q.add_argument("--giu-phong", action="store_true"); a = q.parse_args(); signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    from phong_do import PhongDo
    ph = PhongDo(a.pid)
    if not ph.dung(4, "cuc_kho", moi=ph.trong_phong() and not a.giu_phong): print("dựng phòng hỏng"); return 1
    f = os.path.join(D, "ban_ghi", time.strftime("%Y%m%d_%H%M%S_") + "radar_" + a.kieu + ".jsonl.gz"); d = DoRadar(a.pid, f, a); d.man_hinh = ph.t
    try:
        if not ph.vao_tran(d.p): print("không vào được trận (nhân vật / F5)"); return 1
        print("bản ghi", f, flush=True)
        if d.vao(): d.tran()
        else: print("không thấy trận bắt đầu")
        time.sleep(1.5)
    finally: d.dong()
    print("về phòng:", ph.cho_phong(40), flush=True); return 0


if __name__ == "__main__": sys.exit(main())
