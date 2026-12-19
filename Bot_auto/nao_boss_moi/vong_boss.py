"""VÒNG CHƠI cho trận boss, dùng y như VongChoi của nao/choi.py (san_boss/ gọi cho BLUEE).

    from vong_boss import VongBoss, NguonMauBoss
    ng = NguonMauBoss(g)                      # g = BoGhi đang mở (1 kết nối duy nhất); đọc thêm vùng boss, CHỈ ĐỌC
    v = VongBoss(dk, cs, "ĐANG CHƠI", g.su_kien, dong_doi=("tên nick bạn trong trận",));  v.xu_ly(s, g.kieu_bong, g.doc_o)
Nick chỉ né (xyztt): thêm danh=False. Boss gục thì cả hai tự chuyển sang lấy túi đỏ + nhặt vàng; người gọi ĐỪNG dừng vì cờ xong, chờ rời màn trận (v.dang_nhat).
Không thấy boss thì chơi y như não né. v.nao.boss = Boss | None; v.nao.db.da_thay.

    python vong_boss.py --xem FILE|PID [--boss TEN] [--dong-doi TEN] [--toc 1] [--cua-so]     tính, KHÔNG gửi phím
"""
import argparse, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); NAO = os.path.join(D, "..", "nao")
for p in (D, NAO):
    if p not in sys.path: sys.path.insert(0, p)
if os.path.join(D, "..", "mon") not in sys.path: sys.path.append(os.path.join(D, "..", "mon"))      # phần dùng món chung 2 não (chỉ dùng, không sửa)
import choi
from choi import VongChoi, NguonMau
from doc_boss import VUNG_BOSS, CO_VUNG
from nao_boss import NaoBoss
from vat_pham import VatPham
from bang_v import BamMon                                      # mon/bang_v.py: bản DUY NHẤT của 2 não


def doc_tsb():
    with open(os.path.join(D, "thong_so_boss.json"), encoding="utf-8") as f: return json.load(f)


PET = 0x7bd040                                                # map id -> pet của từng người (TOAN_BO.md, đọc từ mã, CHƯA KIỂM): chỉ ghi lại


class NguonMauBoss(NguonMau):
    """NguonMau + byte thô vùng boss 0x7bb308 (CHỈ ĐỌC, cùng kết nối). Chỉ đọc thêm khi đang trong trận"""
    def __init__(self, g):
        super().__init__(g); truoc = g.doc.doc; pet = [0, {}]

        def doc():
            s = truoc()
            if s is not None and s["man"] == 4 and self.s is not None:
                try: b = g.doc.doc_nhieu([(g.doc.goc + VUNG_BOSS, CO_VUNG)])[0]
                except (OSError, ValueError): raise
                if pet[0] < 3 and s["gio"] > 1.0 + pet[0] and s["nguoi"]:               # đọc thưa 3 lần đầu trận
                    pet[0] += 1
                    try: pet[1] = {k: g.doc._chu(v) for k, v in g.doc._cay(g.doc.goc + PET).items()} or pet[1]
                    except Exception: pass                              # chưa kiểm cấu trúc: sai thì bỏ, không ảnh hưởng trận
                elif s["gio"] < 0.5: pet[0] = 0
                self.s = {**self.s, "boss_tho": b, "pet": pet[1]}
            return s
        g.doc.doc = doc


class VatPhamBoss(VatPham):
    kim = staticmethod(lambda now, ban: True); da_kim = staticmethod(lambda now: None)
    bam_ten = staticmethod(lambda mon: False)                 # bấm món không nằm ô 1-8 (ô Ctrl / bảng V); trả True nếu đã bấm
    def _bam(self, mon, o_do, tui, now):
        if mon in o_do[8:] and mon not in o_do[:8]:
            if tui.get(mon, 0) > 0 and now - self.t_bam.get(mon, -9) >= self.ts["nghi_radar" if mon == "radar" else "nghi_mon"] and self.bam_ten(mon): self.t_bam[mon] = now; self.lan[mon] = self.lan.get(mon, 0) + 1
            return None
        return super()._bam(mon, o_do, tui, now)

    tsv = {}; ctrl = None
    cho = staticmethod(lambda: True)                          # True khi tới lượt Radar / Kính (Sâm bấm trước)
    def nhip(self, qd, ban, *a):
        """bấm món lúc đang đếm ngược bị game từ chối (BOSS.md): đợi trận chạy"""
        if ban.mau.gio < 0.1: return None
        self.ts = {**self.ts0, **self.tsv} if "radar" in a[0][8:] and self.ctrl != "radar" else self.ts0      # Radar ở bảng V: nối sớm, bấm xong chờ đủ cả thời gian mở bảng mới coi là hụt
        if qd.viec == "nhot":
            if not self.kim(a[2], ban): return None                     # chờ pet cứu trước (nao_boss.bam_kim)
            o = super().nhip(qd, ban, *a)
            if o: self.da_kim(a[2])
            return o
        return super().nhip(qd, ban, *a) if self.cho() else None


class VongBoss(VongChoi):
    def __init__(self, dk, cs=None, ten_nguon="", su_kien=None, xem=False, dong_doi=(), coi_la_boss=None, danh=True, pet=()):
        """pet = chuỗi pet của nick này đọc từ json phòng trước trận (vd ["PET:Pet051@3"]); không đưa thì coi như pet KHÔNG cứu"""
        super().__init__(dk, cs, ten_nguon, su_kien, xem); self.tsb = doc_tsb(); self.nao = NaoBoss(self.so, self.ts, self.tsb, dong_doi, self._su_kien, xem, coi_la_boss, danh); self.bm = BamMon(dk, self._su_kien); self.o_do = (); self.vp = VatPhamBoss(self.ts); self.vp.ts0 = self.ts; self.vp.tsv = {k: self.tsb["bang_v"][k] for k in ("radar_con_ms", "nghi_radar")}; self.huy_mon = []; self.vp.bam_ten = self._bam_ten; self.vp.cho = lambda: self.nao.xong_sam; self.vp.kim = self.nao.bam_kim; self.vp.da_kim = lambda now: self.nao.don.t_mon.__setitem__("needle", now)
        self.pet = None; self.pet_phong = " ".join([pet] if isinstance(pet, str) else pet or ()); self.nao.co_pet = self._pet_cuu("")

    def _pet_cuu(self, chu):
        """chỉ pet trong thong_so_boss.json["pet"]["ma_cuu"] mới cứu / bật Superman; từ 19/12/2026 10:02 nick săn boss mang pet hút vàng"""
        return any(m in self.pet_phong or m in chu for m in self.tsb["pet"]["ma_cuu"])

    @property
    def dang_nhat(self): return self.nao.t_chet is not None

    def _su_kien(self, ten, **kw):
        self.sk(ten, **kw)
        if ten == "bang_v" and not kw["xong"]: self.huy_mon.append(kw["mon"])      # gọi từ luồng bấm: chỉ ghi lại, nhịp sau mới xử lý
        if ten != "boss_khien" and self.ban.mau is not None: self.nhat_ky.append(f"[{self.ban.mau.gio:5.1f}] {ten} " + " ".join(f"{k}={v}" for k, v in kw.items()))

    def _gui(self, mon):
        c = self.bm.bam(mon, self.o_do, self.nao.ctrl)
        if c: self.sk("dung_mon", mon=mon, o=self.o_do.index(mon) + 1, cach=c)
        return bool(c)

    def _bam_ten(self, mon):
        """Radar / Kính / Kim nằm ngoài ô 1-8: ô Ctrl thì bấm ngay, bảng V thì chỉ lúc đứng chỗ yên (bị nhốt thì lúc nào cũng được)"""
        if self.nao.ctrl != mon and self.q.viec != "nhot" and not self.nao.yen_de_mo_bang(): return False
        return self._gui(mon)

    def xu_ly(self, s, kieu_bong=None, o_do=(), mau=None):
        if s.get("pet") and s["pet"] != self.pet: self.pet = s["pet"]; self.sk("boss_pet", pet=self.pet)
        mn = next((n["id"] for n in s.get("nguoi") or () if n["minh"]), None); self.nao.co_pet = self._pet_cuu(str((s.get("pet") or {}).get(mn) or ""))
        self.o_do = list(o_do); self.nao.ctrl = self.vp.ctrl = s.get("ctrl")
        while self.huy_mon:                                        # mở bảng bị huỷ giữa chừng: chưa tốn món, lúc yên thì bấm lại ngay
            mon = self.huy_mon.pop(); self.vp.t_bam.pop(mon, None); self.nao.don.t_mon.pop(mon, None); self.nao.tieu = None if mon == "dart" else self.nao.tieu
        self.nao.mo_bang = self.bm.ban; self.nao.dat_do(o_do, s.get("tui") or {}); tiep = super().xu_ly(s, kieu_bong, o_do, mau)
        if self.bm.ban and (self.q.muc or self.q.viec == "cuu_nguy"): self.bm.huy()                    # đang mở bảng mà nguy: đóng ngay
        if not self.xem:
            for mon in self.nao.bam: self._gui(mon)
        return tiep


def xem(a):
    from doc import NguonPhatLai
    from giu_phim import DieuKhien
    cs = choi.CuaSoNhanh() if a.cua_so else None; dd = tuple(a.dong_doi or ()); k = None; n = 0
    v = VongBoss(DieuKhien(), cs, "BOSS · chỉ xem", xem=True, dong_doi=dd, coi_la_boss=a.boss)
    try:
        if a.xem.isdigit():
            from ghi import BoGhi
            g = BoGhi(int(a.xem)); ng = NguonMauBoss(g); t = 0.0
            try:
                while g.chay:
                    s = ng.cho(t)
                    if s is None: continue
                    t = s["t"]; v.xu_ly(s, g.kieu_bong, g.doc_o); n += 1
                    if v.nhat_ky and v.nhat_ky[-1] != k: k = v.nhat_ky[-1]; print(k, flush=True)
            finally: g.dong()
        else:
            ng = NguonPhatLai(a.xem, a.toc)
            while True:
                m = ng.lay()
                if m is None:
                    if ng.het: break
                    continue
                v.xu_ly(ng.s, mau=m, o_do=a.do or ()); n += 1
                if v.nhat_ky and v.nhat_ky[-1] != k: k = v.nhat_ky[-1]; print(k, flush=True)
    finally:
        if cs: cs.dong()
    print(f"xong {n} mẫu, thấy boss: {v.nao.db.da_thay}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--xem", required=True, metavar="FILE|PID"); ap.add_argument("--boss", help="coi người tên này là boss (chỉ để phát lại)")
    ap.add_argument("--dong-doi", nargs="*"); ap.add_argument("--toc", type=float, default=0.0); ap.add_argument("--cua-so", action="store_true"); ap.add_argument("--do", nargs="*", help="món ở ô 1-8 (giả định, khi phát lại)"); xem(ap.parse_args())
