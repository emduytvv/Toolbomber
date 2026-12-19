"""KIỂM OFFLINE não săn boss (không đụng game, không gửi phím).

    python nao_boss/kiem_boss.py --giong [FILE ...]      # không có boss: quyết định phải Y HỆT não né từng nhịp
    python nao_boss/kiem_boss.py --ban-tay               # bàn dựng tay từng đòn, có cả ca hỏng (khiên không lên, Đinh không ăn, boss đổi hướng...)
    python nao_boss/kiem_boss.py --ban-ghi FILE ... --boss "Zom Kang"     # coi 1 máy là boss, lấy tia thật làm đáp án + đo thời gian
Bàn dựng tay chỉ trả lời thay bộ nhớ game cho đúng món vừa bấm; trễ món là SỐ GIẢ ĐỊNH, không chứng minh gì về boss thật.
"""
import argparse, bisect, os, random, sys, time
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(1, os.path.join(D, "..", "nao"))
import vong_boss
import mo_xe, kiem_choi
from ban import Ban
from tam import Tam
from kieu import SoDo, COT, HANG
from doc import mau_tu_s, NguonPhatLai
from duong import N, BEN, VEC, cs, o_, o_cua, tam_px, o_phu
from nguy import trung_nhieu
from nao_boss import NaoBoss
from viec import BoNao
import struct

sys.path.append(os.path.join(D, "..", "mon"))
from bam import cach_bam, giay_bam
from di_dung import diem_truot, truot as di_truot
DO = ["shield", "shieldplus", "tshield", "pin", "remote", "ginseng", "needle", "glue"]


DO_MOI = ["spring", "tshield", "shield", "glue", "remote", "pin", "dart", "needle", "radar", "ginseng", "shieldplus", "drill"]      # bộ ô người dùng chốt 19/12/2026: Radar + Sâm + Khoan ở bảng V. Chạy bài kiểm với bộ này: O_DO=moi python kiem_boss.py ...
MOI = os.environ.get("O_DO") == "moi"


class BanTruot:
    def __init__(self, luoi, bong): self.luoi, self.bong = luoi, bong


class BanTay:
    """bàn đứng yên + trả lời của 'bộ nhớ' cho món bấm. hong = tập món bấm mà không ăn; boss đi theo danh sách ô (lặp)"""
    def __init__(self, hang, boss, toc_boss=5.0, hong=(), tui=None, bong=(), tre=0.10, khien_boss=None, toc=8, chieu=0, dong_doi=None, danh=True, hut=0.0, mam=0, ma="N18", so_chet=3, cham=True, dd=None):
        self.so = SoDo(); self.ts = mo_xe.doc_json("thong_so_choi.json"); self.tsb = vong_boss.doc_tsb(); self.sk = []; self.t = 100.0; self.gio = 20.0
        self.ban, self.tam = Ban(self.so), Tam(self.so); self.nao = NaoBoss(self.so, self.ts, self.tsb, ("xyztt",) if dd else (), lambda ten, **k: self.sk.append((round(self.gio, 3), ten, k)), danh=danh); self.chieu_con = chieu; self.tu_choi = 0; self.kb_het = 0.0; self.tui_cu = set(); self.cham = cham; self.cham_chet = 0; self.ma, self.so_chet = ma, so_chet; self.sam = 0.0; self.toc0, self.suc0, self.sb = toc, 3, 4; self.sb0 = 4; self.hut = hut; self.rd = random.Random(mam); self.ban2 = dong_doi; self.hu = []; self.guc_b = False; self.t_nhot_b = 0.0; self.so_nhot_b = 0; self.do = []; self.nhat = []
        self.luoi = "".join("1" if k == "#" else "2" if k == "x" else "0" for h in hang for k in h); i = "".join(hang).index("M"); self.x, self.y = map(float, tam_px(i)); self.h = None
        self.duong = [cs(o) for o in boss]; self.k = 0; self.bx, self.by = map(float, tam_px(self.duong[0])); self.vb = toc_boss * 40; self.hb = None; self.hong, self.tre, self.toc, self.suc = set(hong), tre, toc, 3
        self.tui = {"shield": 2, "shieldplus": 3, "tshield": 1, "pin": 3, "remote": 3, "ginseng": 1, "needle": 1, "radar": 6} if tui is None else tui
        self.bong = [[n + 1, c, r, self.t - tuoi, tam, False, "may"] for n, (c, r, tuoi, tam) in enumerate(bong)]; self.id = 50; self.tia = []; self.bay = set(); self.cho = []; self.khien = 0.0; self.kb_bat = khien_boss is None; self.kb = khien_boss or (lambda g: max(0.0, self.kb_het - self.t) if self.kb_het - self.t < 2.97 else 0.0)
        self.dinh_khong_khien = 0; self.dinh_co_khien = 0; self.boss_dinh = 0; self.nhot_b = 0.0; self.het = self.t; self.bam = Counter(); self.khong_huong = 0; self.da = []; self.vt = []; self.keo_san = set(); self.keo_het = 0.0; self.so_keo = 0; self.dd, self.dd_dinh_ngay, self.dd_dinh, self.t_dd = dd, 0, 0, -9.0; self.vo = []; self.bay_hut = 0; self.mat = None; self.so_tieu = 0; self.so_nhay = 0; self.dd_vt = []; self.radar = self.t + 30.0; self.bang = None; MOI and self.tui.setdefault("radar", 6); self.kq_bang = Counter(); self.mu = 0.0; self.t_rd = -9.0; self.thu = ""; self.mien_thu = 0.0; self.so_pha_thu = 0; self.lang = None; self.s_cu = None; self.bam_lang = Counter()

    def _no(self, q):
        self.bong.remove(q)
        if q[6] == "chieu":                                           # chữ nhật xuyên vật cản, tia 0,62 s (đo 1 trận)
            for j in range(N):
                if abs(j % COT - q[1]) <= 10 and abs(j // COT - q[2]) <= 10 and self.luoi[j] != "1": self.tia.append((j, self.t, self.t + 0.62, q[6]))
        else:
            phu, thung = o_phu(self.luoi, q[2] * COT + q[1], q[4]); self.vo += thung                # thùng vỡ SAU khi cả dây nổ xong nhịp này
            for j in phu: self.tia.append((j, self.t, self.t + 0.76, q[6]))
        self.keo_san -= {j for j, a, b, _ in self.tia if a == self.t}                  # tia rửa mất keo
        for z in list(self.bong):
            if any(j == z[2] * COT + z[1] for j, a, b, _ in self.tia if a == self.t): self._no(z) if z in self.bong else None

    def _guc(self): pass

    def _ngay(self, q):
        """nổ tức khắc do mình (Đinh / kích): đồng đội trong tia thì không kịp né"""
        n = len(self.tia); self._no(q)
        if self.dd: x, y = self.dd(self.gio); self.dd_dinh_ngay += trung_nhieu(x, y, [o_(j) for j, *_ in self.tia[n:]], self.so)

    def _boss_dinh(self, t):
        if self.thu: self.thu = ""; self.mien_thu = t + 1.5; self.so_pha_thu += 1; return      # trúng nước lúc cưỡi thú: chỉ mất thú
        i = o_cua(self.bx, self.by); self.do.append((i % COT, i // COT, 35, -1)); self.tui_cu.add(i)                  # mỗi lần nhốt rơi 1 túi đỏ KHÔNG có Rương ở ô nó
        self.keo_het = 0.0; self.boss_dinh += 1; self.so_nhot_b += 1; self.t_nhot_b = t; self.nhot_b = t + (self.rd.uniform(0.30, 0.55) if self.so_nhot_b < self.so_chet else 2.8 if self.ma == "N07" else 6.0)

    def _tra_loi(self, mon, o=None):
        i = o_cua(self.x, self.y) if o is None else o; c, r = o_(i)      # bóng rơi vào ô đứng LÚC BẤM (SO_DO.md 5: 138 / 144)
        if isinstance(mon, tuple):                                                        # Phi tiêu tới nơi
            q = next((b for b in self.bong if b[0] == mon[1]), None); self._ngay(q) if q else None; return
        if mon == "nem_mat": self.mat_nem = (self.mat, i); return                          # hướng ném chốt ~13 ms sau khi bấm (đo HLM36: đổi phím trong 6-10 ms là bay sai hướng, >= 13 ms thì đúng)
        if mon == "space" and any(b[5] for b in self.bong):                 # còn bóng điều khiển: Space = kích hết, không đặt (đo lô 1, 12/12)
            for b in [b for b in self.bong if b[5]]: self._ngay(b) if b in self.bong else None
            return
        if mon == "space":
            self.id += 1; q = [self.id, c, r, self.t, self.suc, False, "toi"]; self.bong.append(q)
            if i in self.bay: self.bay.discard(i); self._ngay(q)
            return
        if mon in self.hong or self.tui.get(mon, 0) <= 0 or self.rd.random() < self.hut: return      # hut: xác suất bấm mà game không nhận
        if mon in ("shield", "shieldplus", "tshield") and self.khien > self.t: self.tu_choi += 1; return      # khiên cũ còn: game TỪ CHỐI, không mất món (3/3, trận 064603)
        if mon == "pin" and self.tui.get("pin", 0) > 0 and any(b[2] * COT + b[1] == i for b in self.bong):      # Đinh lên bom: bom đã hiện thì nổ ngay, vừa thả thì mất Đinh (6 / 9 lần)
            self.tui["pin"] -= 1; q = next(b for b in self.bong if b[2] * COT + b[1] == i); self._ngay(q) if self.t - q[3] > 0.05 else None; return
        if mon in ("pin", "glue") and (i in self.bay or i in self.keo_san): self.bay_hut += 1; return      # ô đã có bẫy: game từ chối, không mất món (6 lần)
        self.tui[mon] -= 1
        if mon == "radar": self.radar = self.t + 30.0
        elif mon in ("shield", "shieldplus"): self.khien = max(self.khien, self.t + 2.97)
        elif mon == "tshield": self.khien = max(self.khien, self.t + 4.97)
        elif mon == "pin": self.bay.add(i)
        elif mon == "dart":
            mat, j = self.mat_nem
            for k in range(1, 14):
                j = next((n for g, n in BEN[j] if g == mat), None)
                if j is None or self.luoi[j] != "0": break
                q = next((b for b in self.bong if b[2] * COT + b[1] == j), None)
                if q: self.cho.append((self.t + 0.042 * k, ("no", q[0]))); self.so_tieu += 1; break
        elif mon == "spring" and self.mat is not None:
            j = next((n for g, n in BEN[o_cua(self.x, self.y)] if g == self.mat), None); k = next((n for g, n in BEN[j] if g == self.mat), None) if j is not None else None
            if k is not None and self.luoi[k] == "0" and (self.luoi[j] == "2" or any(b[2] * COT + b[1] == j for b in self.bong)): self.x, self.y = map(float, tam_px(k)); self.vt = [(self.x, self.y)] * 11; self.het = max(self.het, self.t + 0.33); self.so_nhay += 1
        elif mon == "glue": self.keo_san.add(i)
        elif mon == "ginseng": self.sam = self.t + 14.99; self.toc, self.suc, self.sb = 10, 7, 7      # ĐO trận 064603
        elif mon == "remote": self.id += 1; self.bong.append([self.id, c, r, self.t, self.suc, True, "toi"])

    def nhip(self, dt=0.0083):
        self.t += dt; self.gio += dt; t = self.t
        dung = bool(self.lang and self.lang(self.gio))                # mạng đứng: lệnh bấm nằm chờ, hết đứng mới tới server
        for z in [z for z in self.cho if z[0] <= t and not dung]: self.cho.remove(z); self._tra_loi(z[1], z[2] if len(z) > 2 else None)
        for q in [q for q in self.bong if not q[5] and t - q[3] >= 2.97]: self._no(q) if q in self.bong else None
        self.tia = [z for z in self.tia if z[2] > t]
        if self.vo: self.luoi = "".join("0" if i in self.vo else k for i, k in enumerate(self.luoi)); self.vo = []
        if self.sam and t > self.sam: self.sam = 0.0; self.toc, self.suc, self.sb = self.toc0, self.suc0, self.sb0
        if self.h is not None:                                        # mình
            self.x, self.y = diem_truot(BanTruot(self.luoi, {b[2] * COT + b[1] for b in self.bong}), self.x, self.y, self.h, 33.3 * self.toc * dt)      # có trượt làn như game (82 / 83 lần, 70 trận)
        if t > self.nhot_b:                                           # boss đi theo danh sách ô
            q = (65.0 if self.keo_het > t else self.vb) * dt if self.vb else 0.0
            while q > 0:
                tx, ty = tam_px(self.duong[(self.k + 1) % len(self.duong)]); dx, dy = tx - self.bx, ty - self.by; s = abs(dx) + abs(dy)
                if s < 0.01:
                    self.k += 1
                    if len(set(self.duong)) == 1: break
                    continue
                self.hb = ("Right" if dx > 0 else "Left") if abs(dx) > abs(dy) else ("Down" if dy > 0 else "Up"); m = min(q, s); self.bx += dx / s * m; self.by += dy / s * m; q -= m
        ib = o_cua(self.bx, self.by)
        if ib in self.keo_san and t > self.nhot_b: self.keo_san.discard(ib); self.keo_het = t + 12.0; self.so_keo += 1      # đo lô 1
        self.vt.append((self.x, self.y)); self.vt = self.vt[-12:]; px, py = self.vt[0]; o = [o_(j) for j, *_ in self.tia]             # server thấy mình trễ ~86 ms
        if o and trung_nhieu(px, py, o, self.so) and t > self.het:
            self.het = t + 1.0
            if self.khien > t: self.dinh_co_khien += 1
            else: self.dinh_khong_khien += 1; self.da.append(round(self.gio, 2))
        if self.cham and self.so_nhot_b >= self.so_chet and t < self.nhot_b and not self.guc_b and abs(px - self.bx) <= 16 and abs(py - self.by) <= 16: self.guc_b = True; self.cham_chet = 1; self.nhot_b = t; self.t_nhot_b = 0.0; self._guc()
        if o and t > max(self.nhot_b + 1.0, self.mien_thu) and not self.guc_b and self.kb(self.gio) <= 0 and trung_nhieu(self.bx, self.by, o, self.so): self._boss_dinh(t)
        if self.nhot_b and t >= self.nhot_b and self.t_nhot_b:                    # boss thoát nhốt: ra chiêu ngay dưới chân
            self.t_nhot_b = 0.0
            if self.chieu_con > 0: self.chieu_con -= 1; self.kb_het = t + 3.03 if self.kb_bat else 0.0; self.id += 1; i = o_cua(self.bx, self.by); self.bong.append([self.id, i % COT, i // COT, t, 10, False, "chieu"]); self.hu = [["boss", "V/Game/FighterOfLegend_Skill", 0, 5, t]]
        self.hu = [h for h in self.hu if t - h[4] < 1.2]
        if self.do:
            i = o_cua(self.x, self.y)
            for d in [d for d in self.do if cs((d[0], d[1])) == i]:
                self.do.remove(d); self.nhat.append((d[2] if d[2] != 35 or i not in self.tui_cu else "35 cũ", (d[0], d[1]), round(self.gio, 2)))
        def ng(id, ten, x, y, minh, **k): return {**dict(id=id, ten=ten, minh=minh, ma="", huong="", thu="", x=x, y=y, x2=x, y2=y, di=1, nhot=0, song=1, guc=0, bat_tu=0, khien=0, bong=0, suc=0, toc=6, hu=0, toi_da=0, radar=20000, khien_ms=0, nguyen=""), **k}
        ds = [ng("toi", "MxD", self.x, self.y, True, huong=("Right", "Left", "Down", "Up")[self.mat] if self.mat is not None else "", bong=self.sb, suc=self.suc, toc=self.toc, khien=int(self.khien > t), khien_ms=int(max(0, self.khien - t) * 1000), radar=20000 if not MOI else int(max(0.0, self.radar - t) * 1000)),
              ng("boss", None, self.bx, self.by, False, ma=self.ma, thu=self.thu, song=int(not self.guc_b), guc=int(self.guc_b), huong=self.hb or "", di=int(len(set(self.duong)) > 1), nhot=int(t < self.nhot_b), khien=int(self.kb(self.gio) > 0), khien_ms=int(self.kb(self.gio) * 1000), bat_tu=int(self.nhot_b <= t < self.nhot_b + 1.0))]
        if self.dd:
            x, y = self.dd(self.gio); self.dd_vt = (self.dd_vt + [(x, y)])[-10:]; dx, dy = x - self.dd_vt[0][0], y - self.dd_vt[0][1]; di = abs(dx) + abs(dy) > 2      # bộ nhớ thật có hướng chạy của đồng đội
            ds.append(ng("ban", "xyztt", x, y, False, di=int(di), huong="" if not di else ("Right" if dx > 0 else "Left") if abs(dx) >= abs(dy) else ("Down" if dy > 0 else "Up")))
        bay = [struct.pack("<2i", j % COT, j // COT) + ten.ljust(23, b"\0") + bytes([len(ten)]) + b"\0" * 48 for ten, tap in ((b"pin", self.bay), (b"glue", self.keo_san)) for j in tap]
        tho = {"bay": bay, "bong": [b"\0" * 0x5c + (b"\x01" if b[5] else b"\0") + b"\0" * 0x33 for b in self.bong], "nguoi": [b"\0" * 0x100, b"\0" * 0xd4 + (b"\x01" if self.keo_het > t else b"\0")]}
        s = dict(t=t, gio=self.gio, con=100, man=4, xong=0, luoi=self.luoi, nguoi=ds, bong=[(b[0], b[1], b[2], 0, 0, b[4] if not MOI or b[6] == "toi" or self.radar > t else 0, "B" if b[6] == "toi" else "Bomb079") for b in self.bong],
                 tia=[(j % COT, j // COT, z - t - 0.12, 1, 0) for j, a, z, _ in self.tia], do=[tuple(d) for d in self.do], hieu_ung=[tuple(h[:4]) for h in self.hu], so_nhot={"boss": self.so_nhot_b}, soi=[], tho=tho, tui=dict(self.tui))
        s["goi"] = int(t * 30); s["tre_mang"] = 0.5 if dung else 0.04
        if dung and self.s_cu: s = {**self.s_cu, "t": t, "gio": self.gio, "tre_mang": 0.5, "nguoi": [{**n, "x": self.x, "y": self.y} if n["minh"] else n for n in self.s_cu["nguoi"]]}
        else: self.s_cu = s
        self.nao.mo_bang = self.bang is not None; self.nao.dat_do(DO_MOI if MOI else ["dart", "spring", "shield", "tshield", "pin", "remote", "glue", "needle", "ginseng"] if s["tui"].get("dart") or s["tui"].get("spring") else DO, s["tui"]); m = mau_tu_s(s, 1, {"toi": "B", "boss": "", "ban": ""}); sks = self.ban.cap_nhat(m); self.tam.cap_nhat(self.ban, sks); q = self.nao.quyet(self.ban, self.tam, s, sks, self.h)
        if MOI: self._bang_v(q, t); q = q if self.bang is None else q._replace(huong=None, space=False)
        self.mat = q.huong if q.huong is not None else self.mat; self.h = q.huong; self.khong_huong += q.huong is None
        if q.space: self.cho.append((t + 0.09, "space", o_cua(self.x, self.y))); self.bam["space"] += 1
        if dung: self.bam_lang.update(self.nao.bam); self.bam_lang["space"] += bool(q.space)
        for mon in self.nao.bam if not MOI else [z for z in self.nao.bam if self.nao.don.o_nhanh(z)]: self.cho.append((t + self.tre, mon, o_cua(self.x, self.y))); self.bam[mon] += 1; mon == "dart" and self.cho.append((t + 0.012, "nem_mat", o_cua(self.x, self.y)))      # món rơi vào ô đứng LÚC BẤM (9/9 keo lô 1)
        return q

    def _bang_v(self, q, t):
        """mô hình bảng V: mở thì đứng im đủ thời gian bấm thật, nguy thì đóng (chưa tốn món)"""
        if self.radar <= t and self.gio > 0.1: self.mu += 0.0083
        if self.bang is not None:
            het, mon = self.bang
            if q.muc or q.viec == "cuu_nguy": self.bang = None; self.kq_bang["huy"] += 1; self.nao.don.t_mon.pop(mon, None); self.t_rd = -9.0
            elif t >= het: self.bang = None; self.kq_bang[mon] += 1; self.bam[mon] += 1; self.cho.append((t + self.tre, mon, o_cua(self.x, self.y)))
            return
        mon = next((z for z in self.nao.bam if not self.nao.don.o_nhanh(z)), None)
        if mon is None and self.nao.xong_sam and self.radar - t < 3.0 and t - self.t_rd > 0.9 and self.tui.get("radar", 0) > 0 and self.nao.yen_de_mo_bang(): mon = "radar"; self.t_rd = t
        if mon: self.bang = (t + giay_bam(cach_bam(mon, DO_MOI)), mon)

    def chay(self, giay, dung=None):
        n = int(giay / 0.0083)
        for _ in range(n):
            self.nhip()
            if dung and dung(self): break
        return self

    def co(self, ten, **kv): return any(e[1] == ten and all(e[2].get(k) == v for k, v in kv.items()) for e in self.sk)
    def luc(self, ten, **kv): return next((e[0] for e in self.sk if e[1] == ten and all(e[2].get(k) == v for k, v in kv.items())), None)


RONG = ["###############"] * 2 + ["##...........##"] * 9 + ["###############"] * 2


def dat_m(hang, c, r): h = [list(x) for x in hang]; h[r][c] = "M"; return ["".join(x) for x in h]


def ban_tay():
    loi = []
    def xem(ten, dung, *ct): print(("ĐẠT " if dung else "SAI ") + ten, *ct); loi.append(ten) if not dung else None
    cot = [l if i % 2 else "".join("#" if 2 < c < 12 and c % 2 and 2 < i < 10 and k == "." else k for c, k in enumerate(l)) for i, l in enumerate(RONG)]      # sân có cột như bia mộ
    qua_lai = [(c, 6) for c in range(3, 12)] + [(c, 6) for c in range(10, 3, -1)]; yen = [(8, 6)]
    b = BanTay(dat_m(RONG, 4, 6), yen).chay(12)
    thu = [e for e in b.sk if e[1] in ("boss_bam", "boss_don")]
    i1, i2, i3 = b.luc("boss_don", den="khien"), b.luc("boss_bam", mon="pin"), b.luc("boss_don", den="bong")
    xem("boss đứng yên: đủ đòn 1 đúng thứ tự khiên -> Đinh -> bóng", i1 is not None and i2 is not None and i3 is not None and i1 < i2 < i3, i1, i2, i3)
    xem("  boss dính, mình không dính lúc không có khiên", b.boss_dinh >= 1 and b.dinh_khong_khien == 0, "boss dính", b.boss_dinh, "mình dính có khiên", b.dinh_co_khien, "không khiên", b.dinh_khong_khien, b.da, dict(b.bam))
    kh = [e[0] for e in b.sk if e[1] == "boss_don" and e[2]["den"] == "dinh"]; len_ = [e[0] for e in b.sk if e[1] == "boss_khien" and e[2]["con"] > 0]
    xem("  Đinh chỉ bấm SAU khi bộ nhớ báo khiên lên", bool(kh) and bool(len_) and len_[0] <= i2, "khiên lên", len_[:2], "bấm Đinh", i2)
    b = BanTay(dat_m(RONG, 4, 6), yen, hong=("shield", "shieldplus", "tshield")).chay(8)
    xem("khiên KHÔNG lên (mọi loại): không bao giờ thả bóng lên Đinh, không bấm Đinh", not b.co("boss_don", den="bong") and b.bam["pin"] == 0 and b.dinh_khong_khien == 0, dict(b.bam), "dính", b.dinh_khong_khien)
    b = BanTay(dat_m(RONG, 4, 6), yen, hong=("shield",), tui={"shield": 2, "shieldplus": 3, "tshield": 1, "pin": 3}, so_chet=9, ma="N07").chay(12)
    xem("khiên thường hỏng: chuyển sang loại khác rồi vẫn ra đòn", b.bam["shield"] <= 3 and b.co("boss_don", den="bong") and b.dinh_khong_khien == 0, dict(b.bam))
    b = BanTay(dat_m(RONG, 4, 6), yen, hong=("pin",), tui={"shield": 2, "shieldplus": 3, "pin": 3}).chay(10)
    xem("Đinh KHÔNG ăn: bỏ đòn, không tự nổ, không dính", b.co("boss_don", bo="dinh_khong_an") and not b.co("boss_don", den="bong") and b.dinh_khong_khien == 0, dict(b.bam))
    b = BanTay(dat_m(RONG, 4, 6), [(8, 6)] * 1 + [(8, r) for r in (5, 4, 3, 2, 3, 4, 5)], toc_boss=5).chay(15)
    xem("boss chạy dọc, chỉ cắt ngang hàng: có đánh, không dính", b.dinh_khong_khien == 0, "boss dính", b.boss_dinh, dict(b.bam), b.da)
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, toc_boss=6).chay(20)
    xem("boss chạy qua lại nhanh (đổi hướng liên tục): không dính khi không khiên", b.dinh_khong_khien == 0, "boss dính", b.boss_dinh, dict(b.bam), b.da)
    b = BanTay(dat_m(cot, 3, 2), [(3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4), (10, 5), (10, 6), (9, 6), (8, 6), (7, 6), (6, 6), (5, 6), (4, 6), (4, 5), (4, 4)][1:], toc_boss=5.5).chay(25)
    xem("sân có cột, boss đi vòng: không dính khi không khiên", b.dinh_khong_khien == 0, "boss dính", b.boss_dinh, dict(b.bam), b.da)
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, tui={"remote": 3}, toc_boss=5, ma="N07", so_chet=9, cham=False); b.tsb["cho_lau"] = [0, 30]; b.chay(25)      # [0: coi như đã lâu không nhốt được nên cho dùng không khiên
    ki = [e for e in b.sk if e[1] == "boss_kich"]
    xem("đòn 2, chỉ có Bóng điều khiển: đặt, rời ra, kích lúc boss trong tia", len(ki) >= 1 and b.boss_dinh >= 1 and b.dinh_khong_khien == 0, "đặt", sum(e[1] == "boss_xa_dat" for e in b.sk), "kích", len(ki), "boss dính", b.boss_dinh, b.da)
    b = BanTay(dat_m(RONG, 4, 6), yen, khien_boss=lambda g: 3.0).chay(8)
    xem("boss đang khiên suốt: không phí khiên / Đinh (Sâm vẫn dùng ngay đầu trận)", b.bam["pin"] == 0 and b.bam["shield"] + b.bam["shieldplus"] + b.bam["tshield"] == 0, dict(b.bam), "dính", b.dinh_khong_khien)
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, tui={}, toc_boss=5, ma="N07", so_chet=9).chay(20)
    xem("hết sạch đồ: vẫn nối bóng thường, không dính", b.bam["space"] >= 4 and b.dinh_khong_khien == 0 and b.khong_huong < 120, dict(b.bam), "boss dính", b.boss_dinh, b.da, "nhịp thả phím", b.khong_huong)      # thả phím < 1 s / 20 s: lúc né nửa ô thì cố ý đứng im (trước đây đòi 0)
    b = BanTay(dat_m(RONG, 4, 6), yen).chay(12, lambda b: b.boss_dinh >= 1).chay(0.6)
    t = next((e[0] for e in b.sk if e[1] == "boss_dinh"), None); kc = [e[0] for e in b.sk if e[1] == "boss_bam" and e[2]["mon"] in ("shield", "shieldplus", "tshield")]
    xem("boss vừa dính: mình đang có khiên hoặc bù khiên trong 0,5 s", t is not None and (b.khien > b.t or any(t <= k <= t + 0.5 for k in kc)), "boss dính lúc", t, "bấm khiên", kc, "khiên còn", round(b.khien - b.t, 2))
    chay_di = [cs((8, r)) for r in (6, 5, 4, 3, 2)] + [cs((c, 2)) for c in (9, 10, 11, 12, 11, 10, 9)] + [cs((8, 2))]      # (bài cũ "huỷ đòn sau khi đã bấm Đinh" chỉ đạt nhờ Don.o_hut rò giữa các bàn; luật người dùng 19/12: đã đặt Đinh là phải nổ)
    ct = []                                                                # lúc canh não được ĐI THEO boss rồi đánh ở ô khác (130421): chỉ sai khi Đinh nổ mà không nhốt được nó. Trước đây bài này đòi "không bấm Đinh" nên báo sai một cú đánh TRÚNG (theo từ (5, 6) sang (8, 6), nhốt ở (8, 2))
    for vb in (200, 260, 320, 400):
        b = BanTay(dat_m(RONG, 4, 6), yen, so_chet=99, ma="N07", cham=False)
        for _ in range(800):
            b.nhip()
            if b.nao.don.buoc == "khien": break
        b.duong = chay_di; b.k = 0; b.vb = vb; n0 = b.boss_dinh
        for _ in range(130): b.nhip()
        ct.append((vb, b.bam["pin"], b.boss_dinh - n0, b.nao.don.dinh_dat - b.nao.don.dinh_no, b.dinh_khong_khien))
    xem("boss bỏ chạy khỏi hàng lúc khiên vừa bấm (CHƯA đặt Đinh): không nổ phí (thôi, hoặc theo kịp rồi nhốt được)", all(p <= nh and not x and not d for _, p, nh, x, d in ct), "(tốc boss, Đinh, nhốt, xịt, dính)", ct)
    b = BanTay(dat_m(RONG, 4, 6), yen)
    for _ in range(800):
        b.nhip()
        if b.nao.don.buoc == "dinh": break
    b.duong = chay_di; b.k = 0; b.vb = 260
    for _ in range(130): b.nhip()
    xem("  ĐÃ bấm Đinh rồi boss mới chạy: vẫn thả bom cho nổ, không xịt (người dùng 19/12)", b.co("boss_don", den="bong") and b.nao.don.dinh_dat == b.nao.don.dinh_no == 1 and not b.bay and b.dinh_khong_khien == 0, b.nao.don.dinh_dat, b.nao.don.dinh_no)
    b = BanTay(dat_m(RONG, 4, 6), [(11, 2)], bong=[(4, 9, 0.1, 0)], tui={}); b.nhip(); xem("bóng của đồng đội / boss không đọc được tầm: coi tầm dài, hàng đó bị cấm", bool(b.nao.cua.san.khoang[cs((11, 9))]))
    b = BanTay(dat_m(RONG, 4, 6), yen, tui={"needleplus": 2, "shield": 1, "pin": 1}); DO2 = DO + ["needleplus"]; b.nao.dat_do(["needleplus"] + DO[:7], b.tui); xem("Kim Plus: không bao giờ tính, không bấm", b.nao.don.con("needleplus") == 0 and not b.chay(6).bam["needleplus"])
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, toc_boss=5, hong=("ginseng",)); b.gio = -0.5; b.chay(1.2); cham = [e[0] for e in b.sk if e[1] == "boss_bam" and e[2]["mon"] == "ginseng"]
    xem("Sâm: không bấm lúc đếm ngược, bấm ngay khi trận chạy, hụt thì bấm lại", bool(cham) and 0.1 <= cham[0] <= 0.15 and len(cham) >= 2, cham)      # bộ ô mới (Sâm ở bảng V) cũng phải bấm ngay nhịp đầu
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, toc_boss=5); b.gio = -0.2; b.chay(20); xem("Sâm ăn: xác nhận bằng chỉ số, đánh trong 15 s đó, hết Sâm không dính", b.co("boss_sam") and b.luc("boss_dinh") is not None and b.dinh_khong_khien == 0, [e for e in b.sk if e[1].startswith("boss_sam")], "dính đầu", b.luc("boss_dinh"), b.da)
    viec = []; b = BanTay(dat_m(RONG, 4, 6), yen); lay = b.nao.quyet; b.nao.quyet = lambda *a: (lambda q: (viec.append((b.so_nhot_b, q.viec)), q)[1])(lay(*a)); b.chay(25, lambda b: b.guc_b)
    xem("nhốt lần 1-2 của Super Fighter: KHÔNG lao tới chạm, lo đòn kế", b.so_nhot_b >= 2 and not any(v == "cham" for n, v in viec if n < 3), Counter(v for n, v in viec if n < 3))
    xem("lần nhốt thứ 3 (chết được): lao tới chạm tâm nó, gục nhanh hơn nằm chờ", b.cham_chet == 1 and b.boss_dinh == 3 and b.dinh_khong_khien == 0, "nhốt lúc", b.luc("boss_dinh"), [e for e in b.sk if e[1] == "boss_cham"])
    # bóng điều khiển: Space = kích, không bao giờ là đặt bóng thường khi còn quả trên sàn
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, tui={"remote": 3}, toc_boss=5, ma="N07", so_chet=9, cham=False); b.tsb["cho_lau"] = [0, 30]; sai = 0
    for _ in range(int(25 / 0.0083)):
        co = {z[0] for z in b.bong if z[5]}; n0 = sum(e[1] == "boss_kich" for e in b.sk); q = b.nhip(); sai += bool(q.space and co and sum(e[1] == "boss_kich" for e in b.sk) == n0)
    xem("còn bóng điều khiển trên sàn: mọi Space đều là lệnh kích có chủ ý", sai == 0 and b.dinh_khong_khien == 0 and b.bam["remote"] >= 1, "Space nhầm", sai, "đặt", b.bam["remote"], "kích", sum(e[1] == "boss_kich" for e in b.sk))
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, toc_boss=8, tui={"glue": 3, "needle": 2}, ma="N07", so_chet=9).chay(40); kg = [e[0] for e in b.sk if e[1] == "boss_keo"]
    xem("KEO: thả trên đường boss, ăn được, không xả dồn (cách >= 12 s)", b.so_keo >= 1 and all(z - a > 11.9 for a, z in zip(kg, kg[1:])), "thả lúc", kg, "ăn", b.so_keo)
    b = BanTay(dat_m(RONG, 4, 6), yen, dd=lambda g: (6 * 40 + 20.0, 6 * 40 + 20.0), ma="N07", so_chet=9, cham=False, tui={"shield": 3, "pin": 3, "remote": 3}).chay(12)
    xem("đồng đội đứng trong tia: không đòn Đinh / kích nào nổ trúng nó", b.dd_dinh_ngay == 0, "trúng đồng đội", b.dd_dinh_ngay, dict(b.bam))
    b = BanTay(dat_m(RONG, 2, 2), [(12, 10)], so_chet=9, tui={}, toc=6).chay(0.1); b._boss_dinh(b.t); q = None
    for _ in range(8): q = b.nhip()
    xem("boss nhốt ở xa, không tới kịp trước khi nó thoát: không lao theo", q.viec != "cham", q.viec)
    n = BanTay(dat_m(RONG, 4, 6), [(11, 9)], ma="N07").chay(0.1).nao; n.co_pet = True; bn = n.ban; t0 = n.now; n.t_minh_nhot = t0; xa = n.bam_kim(t0 + 0.05, bn); tre = n.bam_kim(t0 + 0.13, bn); n.pet = 2; het = n.bam_kim(t0 + 0.05, bn); n.pet = 0
    m0 = bn.minh; bn.may = tuple(z._replace(x2=m0.x + 60, y2=m0.y) for z in bn.may); gan = n.bam_kim(t0 + 0.05, bn); n.co_pet = False; kp = n.bam_kim(t0 + 0.01, bn)
    xem("bị nhốt: chờ pet 0,12 s rồi Kim; địch sát / pet hết lượt / không có pet thì Kim ngay", (xa, tre, het, gan, kp) == (False, True, True, True, True), (xa, tre, het, gan, kp))
    # pet: chỉ đúng Pet051 mới được trông vào
    from giu_phim import DieuKhien
    def vb(pet, trong=None, danh=True):
        v = vong_boss.VongBoss(DieuKhien(), xem=True, danh=danh, pet=pet); v.pet_phong = v.pet_phong
        return v._pet_cuu(trong or "")
    xem("pet: chỉ Pet051 mới tính là cứu được (đọc ở phòng hoặc trong trận); không rõ thì KHÔNG", (vb(["PET:Pet051@3"]), vb((), "Pet051@3"), vb(["PET:Pet023@3"]), vb(["PET:Pet077@3"]), vb(()), vb("PET:Pet051@3", danh=False)) == (True, True, False, False, False, True))
    n = BanTay(dat_m(RONG, 4, 6), [(11, 9)], ma="N07", tui={"needle": 1}).chay(0.1).nao; t0 = n.now; n.t_minh_nhot = t0; kim = n.bam_kim(t0 + 0.005, n.ban); cuu0 = n._cuu_con(); n.co_pet = True; cuu1 = n._cuu_con(); n.co_pet = False
    n.tt.minh["toi_da"] = 1; n._theo_minh({"hieu_ung": ()}, n.ban, t0); sup = n.sup_tu
    xem("  pet khác: bị nhốt là Kim ngay, không cộng lượt cứu của pet, không có nhánh Superman", kim and cuu0 == 1 and cuu1 == 1.6 and sup is None, kim, cuu0, cuu1, sup)
    # chia túi đỏ: 2 tiến trình (mỗi nick tự coi mình là "mình") phải ra 2 túi KHÁC nhau, mỗi người túi gần
    from types import SimpleNamespace as NS; from nhat_vang import NhatVang; from kieu import Do
    def chia(a, b_, tui, mid, tuoi=0.0):
        n = {k: NS(id=k, x=o[0] * 40 + 20.0, y=o[1] * 40 + 20.0, vt=(o[0] * 40 + 20.0, o[1] * 40 + 20.0), song=1, guc=0, nhot=0) for k, o in (("p1", a), ("p2", b_))}
        nv = NhatVang(vong_boss.doc_tsb()["vang"], lambda *a, **k: None); nv.dong_doi = {"p1", "p2"} - {mid}; nv.tui_guc = {cs(z) for z in tui}; luoi = "".join("1" if k == "#" else "0" for h in RONG for k in h)
        bn = NS(minh=n[mid], may=[n[k] for k in n if k != mid], mau=NS(do=[Do(c, r, 35, -1) for c, r in tui])); nv.t_chet = 1.0; r = nv.tui_cua_minh(bn, NS(luoi=luoi, bong=set()), mid == "p1", 1.0 + tuoi); return (None if r is None else o_(r)), [o_(i) for i in nv.lo]
    ca = [((3, 3), (11, 9), [(4, 3), (10, 9)]), ((3, 3), (4, 3), [(5, 3), (11, 9)]), ((6, 6), (8, 6), [(7, 6)]), ((6, 6), (6, 6), [(3, 3), (9, 9), (12, 2)])]
    kq = [(chia(a, b_, t, "p1"), chia(a, b_, t, "p2")) for a, b_, t in ca]; xem("2 nick chia túi đỏ: không bao giờ chung túi; 1 túi thì nick đánh đi", all(not set(x[1]) & set(y[1]) for x, y in kq) and kq[2][0][0] == (7, 6) and kq[2][1][0] is None and all(y[0] for n, (x, y) in enumerate(kq) if n != 2), kq)
    q7 = chia((6, 6), (12, 2), [(7, 6), (9, 6), (11, 6), (11, 8), (4, 9), (2, 2), (12, 3)], "p1"); xem("7 túi rải: nick đánh đi lộ trình nhiều túi trong 5 s", len(q7[1]) >= 5, q7)
    b = BanTay(dat_m(RONG, 4, 6), yen).chay(3); goc_mau = b.duong; n = b.nao; s_mon = {"g": None}; lay = n.quyet

    def chet(ban, tam, s, sks, giu):
        for z in s["nguoi"]:
            if not z["minh"]: z.update(song=0, guc=1)
        return lay(ban, tam, s, sks, giu)
    n.quyet = chet; b.nhip(); from kieu import Do
    cu = b.ban.cap_nhat; b.ban.cap_nhat = lambda m: cu(m._replace(do=(Do(11, 9, 31, -1),))); den = None
    for k in range(700):
        q = b.nhip()
        if o_cua(b.x, b.y) == cs((11, 9)): den = round(k * 0.0083, 2); break
    xem("boss chết: né tới hết tia rồi nhặt vàng, thôi ra đòn", den is not None and b.dinh_khong_khien == 0 and n.boss is None and b.co("boss_chet"), "tới ô vàng sau", den, "s")
    # khiên trong cửa: tia tắt sau giờ hết khiên thì vẫn cấm
    from cua_boss import CuaBoss
    b = BanTay(dat_m(RONG, 4, 6), [(11, 2)], bong=[(6, 6, 2.0, 9)], tui={}); b.khien = b.t + 1.5; b.nhip(); n = b.nao; san = n.cua.san; i = cs((8, 6)); t0 = b.t
    ks = [(round(a - t0, 2), round(z - t0, 2)) for a, z in san.khoang[i]]; xem("khiên còn 1,5 s, bóng nổ sau ~1 s, tia kéo quá giờ khiên: phần sau giờ khiên vẫn nguy", len(ks) == 1 and 1.3 < ks[0][0] < 1.45, ks)
    b = BanTay(dat_m(RONG, 4, 6), [(11, 2)], bong=[(6, 6, 2.8, 9)], tui={}); b.khien = b.t + 2.5; b.nhip(); td = next(iter(b.ban.bong.values())); td.a = td.t_dau = b.t - 2.8; b.nhip(); xem("khiên còn 2,5 s, bóng nổ sau ~0,2 s: hàng đó đi được", not b.nao.cua.san.khoang[i], [(round(a - b.t, 2), round(z - b.t, 2)) for a, z in b.nao.cua.san.khoang[i]])
    b = BanTay(dat_m(RONG, 4, 6), [(11, 2)], bong=[(6, 6, 2.8, 9)], tui={}); b.hong = set(); b.cho.append((b.t + 0.05, "shield")); b.nhip(); xem("bấm khiên mà bộ nhớ CHƯA báo: coi như chưa có khiên", bool(b.nao.cua.san.khoang[i]) and b.nao.cua.khien_con() == 0)
    # 19/12 ~10:15: giữ suất, nối sát gốc, hết xịt
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, tui={}, toc_boss=8, ma="N07", so_chet=99, cham=False); can = 0; goc = 0; sk0 = 0
    while b.gio < 45:
        q = b.nhip(); noi = any(e[1] == "boss_noi" for e in b.sk[sk0:]); sk0 = len(b.sk)
        if q.space: goc += not noi; can += not noi and q.suat <= 1 and abs(b.x - b.bx) + abs(b.y - b.by) < 260
    xem("GIỮ SUẤT: bóng thường không bao giờ dùng suất cuối (chừa để nối)", can == 0 and goc >= 5, "dùng suất cuối", can, "gốc", goc, "nối", sum(e[1] == "boss_noi" for e in b.sk), b.da)
    hl = ["###############"] * 5 + ["#......#.......", "#.............#", "#......#......#"] + ["###############"] * 5; hl[5] = "#......#......#"
    b = BanTay(dat_m(hl, 4, 6), [(8, 6)], tui={"needle": 1}, ma="N07", so_chet=99, cham=False, toc=8, bong=[(5, 7, 1.4, 4), (6, 6, 1.4, 4)]); b.nhip()
    for z in b.ban.bong.values(): z.a = z.t_dau = b.t - 1.4083
    b.chay(1.75); nn = [e for e in b.sk if e[1] == "boss_noi"]; xem("NỐI SÁT: gốc sắp nổ, boss ở chỗ hẹp: thả nối khi còn <= 0,85 s hoặc đứng ngoài, không bao giờ dính", b.dinh_khong_khien == 0 and all(e[2]["w"] <= 0.85 or e[2]["kieu"] == "bit_loi" for e in nn), [(e[0], e[2]["p"], e[2]["w"], e[2]["kieu"]) for e in nn], "boss dính", b.boss_dinh)
    du = doc_tran_sf(os.path.join(D, "..", "san_boss", "ban_ghi", "20261219_082902_MxD.jsonl.gz"), "N07", 0.0); nn = []; da = []
    for mam in (20, 21, 22, 23):
        b = BossNe(du, 0.0, o_([i for i in range(N) if du[0][i] == "0"][(mam - 20) * 37 + 11]), mam=mam, ma="N07", chieu=0, so_chet=99, cham=False, tui={"ginseng": 1, "needle": 1, "shield": 2, "tshield": 1})
        while b.gio < 40: b.nhip()
        nn += [e[2] for e in b.sk if e[1] == "boss_noi"]; da += b.da
    xem("NỐI SÁT trên bàn thật, boss biết né: có nối, lúc boss còn thấy <= 0,85 s, không dính", len(nn) >= 2 and all(e["w"] <= 0.85 or e["kieu"] == "bit_loi" for e in nn) and not da, [(e["p"], e["w"], e["kieu"]) for e in nn], da)
    b = BanTay(dat_m(RONG, 4, 6), yen, ma="N07", so_chet=99, cham=False); [(setattr(b, "keo_san", set(range(N)) - {cs((8, 6))}), b.nhip()) for _ in range(700)]; xem("HẾT XỊT: ô đã có bẫy thì không bấm Đinh / Keo, không phí khiên", b.bam["pin"] == 0 and b.bam["glue"] == 0 and b.bay_hut == 0 and not any(e[1] == "boss_don" for e in b.sk), dict(b.bam))
    b = BanTay(dat_m(RONG, 4, 6), qua_lai, toc_boss=8, ma="N07", so_chet=99, cham=False, hong=("glue",), tui={"glue": 3, "needle": 2}).chay(40); o = [(e[0], e[2]["o"]) for e in b.sk if e[1] == "boss_keo"]; xem("  món bấm mà không lên: lần sau đổi ô", all(x[1] != y[1] or y[0] - x[0] > 4 for x, y in zip(o, o[1:])) and any(e[1] == "boss_bay_hut" for e in b.sk), o)
    cua = lambda g: (8 * 40 + 20.0, max(6 * 40 + 20.0, 9 * 40 + 20.0 - 200 * max(0.0, (g * 1.0) % 1.5)))      # cứ 1,5 s lại chạy từ hàng 9 lên hàng 6
    b = BanTay(dat_m(RONG, 4, 6), yen, dd=cua, ma="N07", so_chet=99, cham=False, tui={"shield": 2, "tshield": 1, "pin": 3, "remote": 3}).chay(25)
    xem("đồng đội chạy ra chạy vào tia: không vụ nổ tức khắc nào trúng nó", b.dd_dinh_ngay == 0, "trúng", b.dd_dinh_ngay, dict(b.bam))
    b = BanTay(dat_m(RONG, 4, 8), [(8, 6)], tui={}, ma="N07", so_chet=99, cham=False, bong=[(8, 4, 1.6, 10)]); b.nhip()
    for z in b.ban.bong.values(): z.a = z.t_dau = b.t - 1.6083
    sai = 0
    while b.gio < 21.3:
        q = b.nhip(); i = q.dich; sai += q.viec == "rinh" and i % COT != 8 and i in b.nao.cua.o_noi_no()
    xem("boss đứng ở chỗ sắp nổ: không rình ở ô mà nó thả 1 quả là cháy lây", sai == 0 and b.dinh_khong_khien == 0, "nhịp sai", sai, b.da)
    # kẹt ở ranh 2 ô (112007 giây 82,6)
    b = BanTay(dat_m(RONG, 10, 5), [(11, 4)], ma="N07", so_chet=5, tui={"needle": 1}, toc=7); b.x, b.y = 439.5, 205.0; b.vt = [(439.5, 205.0)] * 11; b.bong = [[77, 10, 4, b.t - 0.2, 8, False, "toi"]]; b.nhip(); td = next(iter(b.ban.bong.values())); td.a = td.t_dau = b.t - 0.2083; b.x, b.y = 439.5, 205.0; b.so_nhot_b = 4; b._boss_dinh(b.t); b.h = 3; vt = []
    while b.gio < 21.5: b.nhip(); vt.append((b.x, b.y))
    dung_ = max((sum(1 for q in vt[i:i + 60] if abs(q[0] - vt[i][0]) + abs(q[1] - vt[i][1]) < 1) for i in range(0, 60, 5)), default=0); xem("sát ranh 2 ô, ô trên là bóng của mình, boss nhốt ở chéo: không đứng im, tới chạm được", dung_ * 0.0083 < 0.3 and b.cham_chet == 1 and b.dinh_khong_khien == 0, "đứng im", round(dung_ * 0.0083, 2), "s", b.da)
    # Đinh: đặt là phải nổ (người dùng 19/12/2026)
    dat = no = 0; da = []; du = doc_tran_sf(os.path.join(D, "..", "san_boss", "ban_ghi", "20261219_082902_MxD.jsonl.gz"), "N07", 0.0)
    for mam in (20, 21, 22, 23, 24):
        b = BossNe(du, 0.0, o_([i for i in range(N) if du[0][i] == "0"][(mam - 20) * 37 + 11]), mam=mam, ma="N07", chieu=0, so_chet=5, cham=False, tui={"ginseng": 1, "needle": 1, "shield": 2, "tshield": 1, "pin": 3})
        while b.gio < 30 and b.so_nhot_b < 5: b.nhip()
        dat += 3 - b.tui["pin"]; no += 3 - b.tui["pin"] - len(b.bay); da += b.da
    xem("ĐINH: đặt bao nhiêu nổ bấy nhiêu trên bàn thật có boss biết né", dat >= 5 and dat - no <= 1 and not da, "đặt", dat, "nổ", no, da)
    # Phi tiêu: bom của mình thẳng hàng, boss sát mép đang đi vào tia
    b = BanTay(dat_m(RONG, 4, 6), [(9, r) for r in (3, 4, 5, 4)], toc_boss=5, ma="N07", so_chet=99, cham=False, toc=8, tui={"dart": 3, "needle": 1}); b.bong = [[70, 8, 6, b.t - 0.4, 4, False, "toi"]]; b.sb = b.sb0 = 1; b.nhip()
    for z in b.ban.bong.values(): z.a = z.t_dau = b.t - 0.4083
    b.chay(1.9); tb = [e for e in b.sk if e[1].startswith("boss_tieu")]; xem("PHI TIÊU: bắn bom mình cho nổ sớm lúc boss sắp bước vào tia, mình ở ngoài", b.so_tieu >= 1 and b.dinh_khong_khien == 0, tb[:3], "boss dính", b.boss_dinh)
    # Phi tiêu từ TRONG tia quả bom (tầm 8, muốn thẳng hàng thì luôn ở trong tia): ném rồi bước ngang ra (bản 1ceffab7 từ chối 234 / 234 lần)
    b = BanTay(dat_m(RONG, 4, 6), [(9, 6)], toc_boss=0, ma="N07", so_chet=99, cham=False, toc=7, tui={"dart": 3, "needle": 1}); b.suc = 8; b.bong = [[70, 8, 6, b.t - 0.4, 8, False, "toi"]]; b.sb = b.sb0 = 1; b.nhip()
    for z in b.ban.bong.values(): z.a = z.t_dau = b.t - 0.4083
    b.chay(2.2); tb = [e for e in b.sk if e[1].startswith("boss_tieu")]; xem("PHI TIÊU: đứng trong tia bom mình vẫn ném được, bước ngang ra kịp, không dính", b.so_tieu >= 1 and b.boss_dinh >= 1 and b.dinh_khong_khien == 0, tb[:3], "boss dính", b.boss_dinh, b.da)
    # ném từ chỗ né nửa ô: lỗi là _khong_truot ép phím ngược kéo mình về giữa làn + việc nối / rình vẫn tính giờ nổ cũ. Trận thật 225304 giây 5,71 (thả lại từ nhiều mốc; bản 48d21383 dính 5 / 11)
    global LUI; cu = LUI, list(DO); LUI = (1, 0.8, 0.6, 0.5, 0.4, 0.35, 0.3, 0.25, 0.22, 0.2, 0.18); DO.append("dart")
    try: kq = ca_dinh([os.path.join(D, "..", "san_boss", "ban_ghi", "20261219_225304_MxD.jsonl.gz")], toi=10.0)
    finally: LUI = cu[0]; DO[:] = cu[1]
    xem("PHI TIÊU: ném từ chỗ né nửa ô thì không chạy về giữa làn sắp cháy (225304)", kq["lan thu"] == 11 and kq["dinh lai"] == 0, dict(kq))
    # Đinh lên bom dưới chân: chỉ khi đang có khiên, bom đã hiện, đứng giữa ô
    for ten, khien, tuoi, lech, mong in (("đang khiên, bom đã hiện", 2.8, 0.4, 0, True), ("không khiên", 0.0, 0.4, 0, False), ("lệch tâm 14 px", 2.8, 0.4, 14, False)):
        b = BanTay(dat_m(RONG, 8, 6), [(10, 6)], toc_boss=0, ma="N07", so_chet=99, cham=False, tui={"pin": 2}, toc=0); b.x += lech; b.vt = [(b.x, b.y)] * 11; b.suc = 5; b.bong = [[71, 8, 6, b.t - tuoi, 5, False, "boss"]]; b.sb = b.sb0 = 0; b.khien = b.t + khien if khien else 0.0; b.nhip()
        for z in b.ban.bong.values(): z.a = z.t_dau = b.t - tuoi
        b.chay(0.6); ln = b.luc("boss_len_bom"); xem(f"ĐINH LÊN BOM, {ten}: {'bấm, quả đó nổ và nhốt boss' if mong else 'không bấm'}", (ln is not None and b.boss_dinh == 1 and b.nao.don.dinh_dat == b.nao.don.dinh_no == 1) if mong else ln is None and b.bam["pin"] == 0, ln, "boss dính", b.boss_dinh, dict(b.bam))
    # boss cưỡi thú lâu: phá thú bằng món chứ không đợi bom thường (131718: cưỡi 69 s, 3 Đinh + 2 bóng điều khiển + 3 Phi tiêu nằm im)
    du = doc_tran_sf(os.path.join(D, "..", "san_boss", "ban_ghi", "20261219_082902_MxD.jsonl.gz"), "N07", 0.0); lau = []; da = []
    for mam in (20, 21, 22):
        b = BossNe(du, 0.0, o_([i for i in range(N) if du[0][i] == "0"][(mam - 20) * 37 + 11]), mam=mam, ma="N07", chieu=0, so_chet=99, cham=False, tui={"needle": 1, "shield": 2, "tshield": 1, "pin": 3, "remote": 3, "dart": 3}); b.thu = "owl"; g0 = b.gio
        while b.gio < g0 + 25 and b.thu: b.nhip()
        lau.append(round(b.gio - g0, 1)); da += b.da
    xem("BOSS CƯỠI THÚ: phá xong trong 25 s ở cả 3 ván, không dính", max(lau) < 25 and not da, "giây", lau, da)
    # ---- lô 9 (review Codex 20261219_boss_lo9.md) ----
    # 131718 giây 43,9: đứng cạnh tường, bom ngay trên đầu, hàng dưới sắp cháy -> không được ép phím làm game trượt mình xuống làn dưới
    ht = ["###############"] * 4 + ["#.#############", "#M#############", "#.............#"] + ["###############"] * 6; ep = 0; troi = 0.0
    for lech in (1.5, 3.0, 5.0):
        b = BanTay(ht, [(12, 6)], tui={}, ma="N07", so_chet=99, cham=False, bong=[(1, 4, 0.3, 10), (9, 6, 2.6, 12)], toc=6); b.y += lech; b.nhip()
        for z in b.ban.bong.values(): z.a = z.t_dau = b.t - (0.3083 if z.r == 4 else 2.6083)
        while b.gio < 21.1:
            q = b.nhip(); ep += q.huong is not None and di_truot(BanTruot(b.luoi, {z[2] * COT + z[1] for z in b.bong}), b.x, b.y, q.huong) is not None; troi = max(troi, b.y - 220 - lech)
        ep += 99 * b.dinh_khong_khien
    xem("TRƯỢT TƯỜNG: đứng chờ cạnh tường không bấm phím nào làm game tự trượt sang làn sắp cháy", ep == 0 and troi < 2.0, "nhịp ép trượt", ep, "trôi thêm", round(troi, 1))
    # Bóng điều khiển của mình nằm trong tia bom khác: nổ THEO (3 / 3 lần thật, 0 ca ngược lại) -> cửa an toàn phải coi tia của nó là nguy đúng giờ đó
    b = BanTay(dat_m(RONG, 9, 6), [(11, 10)], tui={}, ma="N07", so_chet=99, cham=False, bong=[(6, 3, 2.4, 10)], toc=6); b.suc = 5; b.bong.append([71, 6, 6, b.t - 0.5, 5, True, "toi"]); b.nhip()
    for z in b.ban.bong.values(): z.a = z.t_dau = b.t - (2.4083 if z.r == 3 else 0.5083)
    b.nhip(); ks = b.nao.cua.san.khoang[cs((9, 6))]; som = ks[0][0] - b.t if ks else 99.0; b.chay(1.6)
    xem("BÓNG ĐIỀU KHIỂN bị bom khác lây nổ: tia của nó là nguy từ lúc quả kia nổ, đứng trong hàng thì phải tránh", 0.2 < som < 0.7 and b.dinh_khong_khien == 0, "nguy sau", round(som, 2), b.da)
    # boss vừa lên thú: chỉ còn 1 Đinh thì không đem Đinh ra phá ngay; còn 3 Đinh thì quá 2,5 s là phá
    kq = []
    for pin in (1, 3):
        b = BanTay(dat_m(RONG, 4, 6), yen, ma="N07", so_chet=99, cham=False, tui={"shield": 2, "tshield": 1, "pin": pin}); b.thu = "owl"; b.chay(6.0, lambda b: not b.thu); kq.append((b.bam["pin"], b.so_pha_thu, sum(b.bam[m] for m in ("shield", "tshield"))))
    xem("CƯỠI THÚ: 1 Đinh thì giữ lại (không tốn khiên), 3 Đinh thì dùng để phá thú", kq[0][0] == 0 and kq[0][2] == 0 and kq[1][1] >= 1, kq)
    # NỐI CỰC SÁT: gốc của mình sắp nổ, boss đứng ở ô sạch ngay ngoài vùng gốc -> quả nối phủ ô nó, hiện ra lúc gốc còn < 0,5 s, mình không dính
    con = []; da = []; nh = 0
    for toc in (6, 10):
        b = BanTay(dat_m(RONG, 8, 8), [(8, 4)], toc_boss=0, tui={}, ma="N07", so_chet=99, cham=False, toc=toc); b.suc = 3; b.sb = b.sb0 = 2; b.bong = [[70, 6, 6, b.t - 1.0, 3, False, "toi"]]; b.nhip(); thay = {70}
        for z in b.ban.bong.values(): z.a = z.t_dau = b.t - 1.0083
        while b.gio < 22.3:
            b.nhip(); goc = next((z for z in b.bong if z[0] == 70), None)
            for z in b.bong:
                if z[0] not in thay: thay.add(z[0]); goc and con.append(round(2.97 - (b.t - goc[3]), 2))
        da += b.da; nh += b.boss_dinh
    xem("NỐI CỰC SÁT: quả nối phủ ô boss đứng (sạch, ngoài vùng gốc), hiện lúc gốc còn 0,2-0,45 s ở cả tốc 6 và 10, không dính", len(con) == 2 and 0.2 <= min(con) and max(con) < 0.45 and nh >= 2 and not da, "gốc còn", con, "boss dính", nh, da)
    # hốc mà lối ra duy nhất có Keo của mình: không chui vào
    hk = ["###############"] * 5 + ["#.............#", "#.....M.......#", "#.............#"] + ["###############"] * 5; hk[5] = "###.###########"; b = BanTay(hk, [(12, 7)], ma="N07", so_chet=99, cham=False, tui={"needle": 1}); b.keo_san = {cs((3, 6))}; vao = 0
    while b.gio < 26: b.nhip(); vao += bool(b.keo_san) and o_cua(b.x, b.y) in (cs((3, 5)), cs((3, 6)))
    xem("KEO MÌNH: không giẫm, không chui vào hốc mà Keo chặn lối ra", vao == 0 and b.dinh_khong_khien == 0, vao, b.da)
    # Lò xo: kẹt giữa bóng và tường
    hl = ["###############"] * 6 + ["###M...########"] + ["###############"] * 6
    b = BanTay(hl, [(13, 1)], tui={"spring": 2}, ma="N07", so_chet=99, cham=False, toc=6, bong=[(4, 6, 1.2, 1)]); b.luoi = b.luoi[:13 + 15] + "0" + b.luoi[14 + 15:]; b.nhip()
    for z in b.ban.bong.values(): z.a = z.t_dau = b.t - 1.2083
    b.chay(2.5); xem("LÒ XO: bị bóng bịt trong ngõ cụt thì nhảy qua, không dính", b.so_nhay >= 1 and b.dinh_khong_khien == 0, "nhảy", b.so_nhay, b.da, [e for e in b.sk if e[1] == "boss_nhay"][:2])
    # mạng giật (trận 091523)
    b = BanTay(dat_m(RONG, 4, 6), yen, ma="N07", so_chet=9, cham=False); b.lang = lambda g: 22.0 < g < 23.2 or 23.5 < g < 24.5; b.chay(1.9); b.khien = b.t + 2.0; kh = []
    while b.gio < 24.9: b.nhip(); kh.append((round(b.gio, 2), round(b.nao.cua.khien_con(), 2)))
    giua = [k for g, k in kh if 22.4 < g < 24.4]; mon = {k: v for k, v in b.bam_lang.items() if k in ("pin", "glue", "remote", "space") and v}
    xem("mạng đứng: không bấm Đinh / Keo / bóng nào (trừ 0,15 s đầu chưa kịp biết)", sum(mon.values()) <= 1 and b.dinh_khong_khien == 0, mon, b.da)
    xem("  số ms khiên đứng yên: khiên vẫn được tính là đang cạn dần", giua[0] > giua[-1] and giua[-1] == 0, kh[::30])
    # chiêu rơi ngay sau một vụ nổ: không được tưởng nó nổ liền mà phí khiên (091358)
    b = BanTay(dat_m(RONG, 2, 2), [(12, 8)], tui={"shield": 2}, toc=6, chieu=2, bong=[(10, 8, 2.80, 7)]); b.nhip(); td = next(iter(b.ban.bong.values())); td.a = td.t_dau = b.t - 2.8083; b.chay(0.09); b._boss_dinh(b.t); b.nhot_b = b.t + 0.45; t0 = b.gio; b.chay(5.0)
    kb = [e[0] for e in b.sk if e[1] == "boss_bam" and e[2]["mon"] == "shield"]; xem("chiêu rơi ngay sau một vụ nổ: khiên chờ tới sát giờ chiêu nổ mới bật, sống qua chiêu", b.dinh_khong_khien == 0 and all(k > t0 + 1.4 for k in kb[:1]), "boss nhốt lúc", round(t0, 2), "bấm khiên", kb, b.da)
    print(f"\n{'ĐẠT HẾT' if not loi else 'CÒN SAI: ' + '; '.join(loi)}"); return not loi


# ===================== trận Super Fighter thật (19/12/2026 05:38) =====================
TRAN_SF = os.path.join(D, "..", "san_boss", "ban_ghi", "20261219_053810_MxD.jsonl.gz")


def doc_tran_sf(f=TRAN_SF, ma="N18", luoi_luc=0.0):
    """-> (lưới 13 hàng, đường boss [(giây, x, y)], bóng thường của boss [(giây, cột, hàng, tầm)], đồ rơi)"""
    ng = NguonPhatLai(f, 0); luoi = None; d = []; bong = []; thay = set(); do = []; ban = []
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        if m.man != 4 or not m.nguoi or not m.luoi: continue
        luoi = m.luoi if luoi is None or m.gio <= luoi_luc else luoi; b = next((n for n in ng.s["nguoi"] if n["ma"] == ma), None)
        if b and (not d or m.gio - d[-1][0] > 0.03): d.append((m.gio, b["x2"], b["y2"])); z = next((n for n in ng.s["nguoi"] if n["ten"] == "xyztt" and not n["minh"]), None); ban.append((z["x2"], z["y2"]) if z and not z["guc"] else (-99.0, -99.0))
        for x in m.bong:
            if x.id not in thay: thay.add(x.id); x.kieu in ("Bomb079", "Bomb045") and bong.append((m.gio, x.c, x.r, x.pw))
        if len(m.do) > 20 and not do: do = [(x.c, x.r, x.ma, -1) for x in m.do]
    return luoi, d, bong, do, ban


class TranSF(BanTay):
    """bàn THẬT + boss chạy + đặt bóng thường đúng như trận thật kể từ giây g0 (mình ở ô khác trận thật nên đây KHÔNG phải trận thật: boss không phản ứng theo mình).
    Boss dính -> đứng 0,55 s -> chiêu; dính lần 3 -> nằm 6 s -> gục, rơi đúng 76 món của trận thật."""
    def __init__(self, du, g0, o, **k):
        luoi, self.dg, self.bg, self.mon, self.ban_dg = du; k.setdefault("dd", lambda g: self.ban_dg[self.kb_i]); h = [list("".join({"0": ".", "1": "#", "2": "x"}[z] for z in luoi[r * 15:r * 15 + 15])) for r in range(13)]; h[o[1]][o[0]] = "M"
        k = {"chieu": 2, **k}; self.kb_i = 0; super().__init__(["".join(x) for x in h], [(7, 6)], toc=6, **k); self.suc = self.suc0 = 2; self.sb = self.sb0 = 2; self.g0 = g0; self.tg = 0.0; self.gio = 0.5; self.t_guc = None; self._vt()

    def _guc(self): self.t_guc = self.gio; self.do += [d for d in self.mon if not (d[2] == 35 and (d[0], d[1]) == (13, 9)) and cs((d[0], d[1])) not in self.tui_cu]      # (13, 9): túi rơi lúc nhốt của trận đó

    def _vt(self):
        g = self.g0 + self.tg
        while self.kb_i + 1 < len(self.dg) and self.dg[self.kb_i + 1][0] <= g: self.kb_i += 1
        _, x, y = self.dg[self.kb_i]; cu = (self.bx, self.by); self.bx, self.by = x, y; dx, dy = x - cu[0], y - cu[1]
        if abs(dx) + abs(dy) > 0.3: self.hb = ("Right" if dx > 0 else "Left") if abs(dx) > abs(dy) else ("Down" if dy > 0 else "Up")

    def nhip(self, dt=0.0083):
        if self.t > self.nhot_b and not self.guc_b:
            for g, c, r, tam in self.bg:
                if self.g0 + self.tg < g <= self.g0 + self.tg + dt and g < 121:
                    self.id += 1; q = [self.id, c, r, self.t + dt, tam, False, "may"]; self.bong.append(q)
                    if r * COT + c in self.bay: self.bay.discard(r * COT + c); self._no(q)      # boss thả lên Đinh của mình: nổ tức khắc (071332 giây 37,0)
            self.tg += dt * (0.21 if self.keo_het > self.t else 1.0); self._vt()
        self.vb = 0.0
        if self.so_nhot_b >= self.so_chet and not self.guc_b and self.t >= self.nhot_b: self.guc_b = True; self._guc()
        return super().nhip(dt)


class BossNe(TranSF):
    """bàn thật + boss BIẾT NÉ kiểu đã đo (33 trận): thấy bóng ~0,1 s sau thì rời mọi tia bằng đường gần nhất, hiếm khi bước nhầm vào tia đang cháy, đi loanh quanh, cứ 2,4 s thả 1-3 quả tầm 10.
    Mô hình THÔ, chỉ để tìm lỗi và so hai bản code; không chứng minh gì về boss thật."""
    def __init__(self, du, g0, o, **k): self.ai_dich = None; self.ai_t = 0.0; self.ai_bom = 1.0; super().__init__(du, g0, o, **k); self.bg = []; _, x, y = self.dg[0]; self.bx, self.by = map(float, tam_px(o_cua(x, y)))

    def _vt(self):
        if self.tg <= 0: super()._vt()

    def nhip(self, dt=0.0083):
        if self.t > self.nhot_b and not self.guc_b: self._ai(dt)
        self.tg = 1e-9; q = BanTay.nhip(self, dt); return q

    def _ai(self, dt):
        t = self.t; rd = self.rd; i = o_cua(self.bx, self.by); o_bong = {b[2] * COT + b[1] for b in self.bong}; nguy = set()
        for b in self.bong:
            if t - b[3] > 0.1 and b[6] != "chieu": nguy |= o_phu(self.luoi, b[2] * COT + b[1], b[4])[0]
        if rd.random() > 0.004: nguy |= {j for j, *_ in self.tia}      # phần lớn tránh tia đang cháy, thỉnh thoảng bước nhầm (boss thật hay dính kiểu này)
        qua = lambda j: self.luoi[j] == "0" and j not in o_bong; v = (65.0 if self.keo_het > t else 300.0) * dt
        def gan(dk):
            thay = {i: None}; lop = [i]
            for a in lop:
                if dk(a) and a != i:
                    while thay[a] != i and thay[a] is not None: a = thay[a]
                    return a
                ke = list(BEN[a]); rd.shuffle(ke)
                for _, j in ke:
                    if j not in thay and qua(j): thay[j] = a; lop.append(j)
            return None
        cx, cy = tam_px(i); giua = abs(self.bx - cx) + abs(self.by - cy) < v + 0.1
        if self.ai_dich is None or giua or (i in nguy and self.ai_dich in nguy):
            if i in nguy: self.ai_dich = gan(lambda a: a not in nguy)
            else:
                ke = [j for _, j in BEN[i] if qua(j) and j not in nguy]; cu = getattr(self, "ai_truoc", None); th = [j for j in ke if cu is not None and j - i == i - cu]
                self.ai_dich = th[0] if th and rd.random() < 0.8 else rd.choice(ke) if ke else None
            self.ai_truoc = i
        if self.ai_dich is not None:
            x, y = tam_px(self.ai_dich); dx, dy = x - self.bx, y - self.by
            if abs(dx) > 0.5 and abs(dy) > 0.5: dx, dy = (cx - self.bx, 0) if x == cx else (0, cy - self.by)
            self.hb = ("Right" if dx > 0 else "Left") if abs(dx) > abs(dy) else ("Down" if dy > 0 else "Up"); self.bx += max(-v, min(v, dx)); self.by += max(-v, min(v, dy))
        if t - self.ai_t > self.ai_bom:
            self.ai_t = t; self.ai_bom = rd.uniform(0.4, 3.6); j = o_cua(self.bx, self.by)
            sap = any(t - b[3] > 2.37 and not b[5] and j in o_phu(self.luoi, b[2] * COT + b[1], b[4])[0] for b in self.bong)      # boss thật hiếm khi thả vào chỗ sắp nổ: 24/1958 quả (58 trận)
            if j not in o_bong and sum(b[6] == "may" for b in self.bong) < 5 and (not sap or rd.random() < 0.05):
                self.id += 1; q = [self.id, j % COT, j // COT, t, 10, False, "may"]; self.bong.append(q)
                if j in self.bay: self.bay.discard(j); self._no(q)


def boss_ne(files, so_lan=8, giay=60.0):
    """so bản code trên boss biết né: số lần nhốt / phút, do đòn gì, mình dính, suất lúc có cơ hội"""
    tong = Counter()
    for f in files:
        ng = NguonPhatLai(f, 0); ma = None
        while ma is None and not ng.het: ng.lay(); ma = next((n["ma"] for n in (ng.s or {}).get("nguoi") or () if n["ma"] in ("N18", "N07")), None)
        du = doc_tran_sf(f, ma, 0.0); san = [i for i in range(N) if du[0][i] == "0"]; c = Counter()
        for n in range(so_lan):
            b = BossNe(du, 0.0, o_(san[(n * 37 + 11) % len(san)]), mam=n, ma=ma, chieu=0, so_chet=99, cham=False, tui={"shield": 2, "tshield": 1, "pin": 3, "remote": 3, "ginseng": 1, "needle": 1, "glue": 3})
            while b.gio < giay: b.nhip()
            c["tran"] += 1; c["nhot_boss"] += b.boss_dinh; c["dinh"] += b.dinh_khong_khien; c["dinh_co_khien"] += b.dinh_co_khien; c["space"] += b.bam["space"]; c["noi"] += sum(e[1] == "boss_noi" for e in b.sk); c["keo_an"] += b.so_keo; c["bay_hut"] += b.bay_hut; c["kich"] += sum(e[1] == "boss_kich" for e in b.sk); c["dinh_no"] += sum(e[1] == "boss_don" and e[2].get("no") is not None for e in b.sk)
            for e in b.sk:
                if e[1] == "boss_dinh":
                    g = e[0]; tr = [x for x in b.sk if g - 1.0 < x[0] <= g + 0.02]
                    c["nhot: " + ("Dinh" if any(x[1] == "boss_don" and (x[2].get("no") is not None or x[2]["den"] == "bong") for x in tr) else "dieu khien" if any(x[1] == "boss_kich" for x in tr) else "noi" if any(x[1] == "boss_noi" for x in tr) else "bong khac")] += 1
        print(os.path.basename(f)[9:15], ma, dict(c), flush=True); tong.update(c)
    print("TỔNG", dict(tong), "| nhốt / phút", round(tong["nhot_boss"] / tong["tran"] / giay * 60, 2))


class CaDinh(BanTay):
    """dựng lại ĐÚNG trạng thái trận thật lúc T - lui giây rồi thả não hiện tại chơi tiếp: bóng / boss / đồng đội của trận thật vẫn chạy đúng như cũ"""
    def __init__(self, kho, t0, **k):
        self.kho = kho; s = next(z for z in kho["s"] if z["gio"] >= t0); m = next(n for n in s["nguoi"] if n["minh"]); self.g0 = s["gio"]; self.kb_i = 0
        h = [list("".join({"0": ".", "1": "#", "2": "x"}[z] for z in s["luoi"][r * 15:r * 15 + 15])) for r in range(13)]; c, r = int(m["x"] // 40), int(m["y"] // 40); h[r][c] = "M"
        super().__init__(["".join(x) for x in h], [(7, 6)], toc=m["toc"] or 6, tui={a: b for a, b in (s["tui"] or {}).items() if a in DO}, dd=self._dd, so_chet=99, cham=False, **k); self.vb = 0.0
        self.x, self.y = m["x"], m["y"]; self.gio = s["gio"]; self.suc = self.suc0 = m["suc"] or 2; self.sb = self.sb0 = m["bong"] or 2; self.toc0 = self.toc; self.khien = self.t + (m["khien_ms"] or 0) / 1000 if m["khien"] else 0.0; self.sam = 0.0
        self.h = {"Right": 0, "Left": 1, "Down": 2, "Up": 3}.get(m["huong"]) if m["di"] else None; self.vt = [(m["x2"], m["y2"])] * 11; self.bay = {cs(o) for o in s["dinh"]}; self.nao.don.sam = self.t; self.nao.don.sam_bam = 8
        for b in s["bong"] or ():
            for i, t1, o, tam, cua, xa in kho["bong"]:
                if i == b[0]: self.bong.append([i, *o, self.t - (self.g0 - t1), tam or 2, xa and cua, "toi" if cua else "chieu" if i in kho["chieu"] else "may"])
        self.id = 5000; self.cho_bong = [z for z in kho["bong"] if z[1] > self.g0 and not z[4]]; self.no_dinh = [z for z in kho["no_dinh"] if z[0] > self.g0]; self._dat_boss()

    def _s(self):
        ds = self.kho["s"]
        while self.kb_i + 1 < len(ds) and ds[self.kb_i + 1]["gio"] <= self.gio: self.kb_i += 1
        return ds[self.kb_i]

    def _dd(self, g): z = next((n for n in self._s()["nguoi"] if not n["minh"] and n["ma"] not in ("N07", "N18")), None); return (z["x2"], z["y2"]) if z and not z["guc"] else (-99.0, -99.0)

    def _dat_boss(self):
        b = next((n for n in self._s()["nguoi"] if n["ma"] in ("N07", "N18")), None)
        if b: self.ma = b["ma"]; self.bx, self.by, self.hb = b["x2"], b["y2"], b["huong"]; self.kb = lambda g: (b["khien_ms"] or 0) / 1000 if b["khien"] else 0.0

    def nhip(self, dt=0.0083):
        while self.cho_bong and self.cho_bong[0][1] <= self.gio:
            i, t1, o, tam, _, _ = self.cho_bong.pop(0); q = [i, *o, self.t, tam or 2, False, "chieu" if i in self.kho["chieu"] else "may"]; self.bong.append(q)
            if q[6] == "chieu": self.hu = [[next((n["id"] for n in self._s()["nguoi"] if n["ma"] in ("N07", "N18")), "boss"), "V/Game/FighterOfLegend_Skill", 0, 5, self.t]]; self.hu[0][0] = "boss"
            if cs(o) in self.bay: self.bay.discard(cs(o)); self._no(q)
        while self.no_dinh and self.no_dinh[0][0] <= self.gio: _, o, tam = self.no_dinh.pop(0); self.id += 1; q = [self.id, *o, self.t, tam, False, "may"]; self.bong.append(q); self.bay.discard(cs(o)); self._no(q)
        self._dat_boss(); self.hu = [h for h in self.hu if self.t - h[4] < 1.2]
        if not self.ban.bong:                                         # nhịp đầu: não thật đã thấy các quả này từ lúc hiện, trả lại đúng tuổi của chúng
            goc = self.nao.quyet; self.nao.quyet = lambda ban, *a: (self._tra_tuoi(ban), goc(ban, *a))[1]; q = super().nhip(dt); self.nao.quyet = goc; return q
        return super().nhip(dt)

    def _tra_tuoi(self, ban):
        for b in self.bong:
            z = ban.bong.get(b[0])
            if z is not None: z.a = z.t_dau = b[3]


LUI = tuple(map(float, os.environ.get("LUI", "3,2.5,2,1.5,1").split(",")))                      # thả lại trước lúc dính bao nhiêu giây


def ca_dinh(files, toi=1e9):
    """mỗi lần nick của bản ghi bị nhốt thật: thả não hiện tại từ T-3 / -2,5 / -2 / -1,5 / -1 s, xem có dính lại không (tới T + 1,5 s)"""
    sys.path.insert(0, os.path.join(D, "..", "do_dac")); from ghi import doc_ban_ghi; from doc_boss import DocBoss
    tong = Counter()
    for f in files:
        bot_ne = "xyztt" in os.path.basename(f); kho = {"s": [], "bong": [], "no_dinh": [], "chieu": set()}; thay = {}; db = DocBoss(vong_boss.doc_tsb(), ()); dinh = []; nh = 0; dc = set(); cua_ = (lambda k: k == "") if bot_ne else (lambda k: k.startswith("BombDeco/"))      # kiểu bom theo nhân vật: Bomb271 tới 17:15 19/12, Bomb648 từ 17:34
        for s, ev in doc_ban_ghi(f):
            if ev is not None or not s.get("nguoi") or not s.get("gio") or not s.get("luoi") or len(s["luoi"]) != N: continue
            db._bay_bong(s); m = next((n for n in s["nguoi"] if n["minh"]), None)
            if m is None: continue
            for b in s["bong"] or ():
                if b[0] not in thay: thay[b[0]] = z = [b[0], s["gio"], (b[1], b[2]), b[5] or (m["suc"] if cua_(b[6]) else 7), cua_(b[6]), False]; kho["bong"].append(z)
                thay[b[0]][5] |= b[0] in db.xa
            bo = next((n for n in s["nguoi"] if n["ma"] == "N18"), None)
            if bo and any(h and h[0] == bo["id"] and "Skill" in (h[1] or "") for h in s.get("hieu_ung") or ()): kho["chieu"] |= {i for i, z in thay.items() if s["gio"] - z[1] < 0.12 and z[6:] == [] and not z[4] and abs(z[2][0] - bo["x2"] / 40 + 0.5) + abs(z[2][1] - bo["y2"] / 40 + 0.5) < 1.1}
            co = {(x[0], x[1]) for x in s["tia"] or () if x[3] == 0}; moi = {o_(i) for i in db.dinh}
            for o in dc - moi:
                if o in co: kho["no_dinh"].append((s["gio"], o, 7))                    # Đinh biến mất đúng lúc có tâm nổ ở đó: ai đó thả bóng lên Đinh
            dc = moi
            if not kho["s"] or s["gio"] - kho["s"][-1]["gio"] > 0.012: kho["s"].append({"gio": s["gio"], "nguoi": [dict(n) for n in s["nguoi"]], "luoi": s["luoi"], "bong": list(s["bong"] or ()), "tui": dict(s["tui"] or {}), "dinh": list(dc)})
            if m["nhot"] and not nh: dinh.append(s["gio"])
            nh = m["nhot"]
        if not bot_ne: kho["no_dinh"] = [z for z in kho["no_dinh"] if any(n["ma"] in ("N07", "N18") and abs(n["x2"] / 40 - 0.5 - z[1][0]) + abs(n["y2"] / 40 - 0.5 - z[1][1]) < 0.6 for n in min(kho["s"], key=lambda q: abs(q["gio"] - z[0]))["nguoi"])]      # của mình thì não tự quyết; chỉ giữ lần boss tự giẫm
        print("==", os.path.basename(f)[:21])
        for T in (z for z in dinh if z < toi):
            kq = []
            for lui in LUI:
                b = CaDinh(kho, T - lui, danh=not bot_ne)
                while b.gio < T + 1.5: b.nhip()
                kq.append((b.dinh_khong_khien, b.dinh_co_khien, b.da, b.dd_dinh_ngay)); tong["lan thu"] += 1; tong["dinh lai"] += b.dinh_khong_khien > 0; tong["trung dong doi"] += b.dd_dinh_ngay > 0
            print(f"  dính thật giây {T:.2f}: thả lại từ T-{'/-'.join(map(str, LUI))} s ->", " | ".join(("DÍNH " + str(d) if a else "tránh" + (f" (khiên {c})" if c else "")) + (" TRÚNG ĐỒNG ĐỘI" if e else "") for a, c, d, e in kq), flush=True)
    print("TỔNG", dict(tong)); return tong


def tran_that(so_lan=24, ten="đủ đồ", du=None, **k):
    """nhiều điểm xuất phát trên trận thật. In: dính không khiên, có khiên che chiêu không, giờ tới lần dính đầu / gục, túi đỏ"""
    du = du or doc_tran_sf(); luoi = du[0]; san = [i for i in range(N) if luoi[i] == "0"]; kq = Counter(); dau = []; guc = []; hong = []
    print(f"\n== {ten}: bàn {luoi.count('0')} ô sàn, {len(du[2])} bóng thường boss, rơi {len(du[3])} món")
    for n in range(so_lan):
        o = o_(san[(n * 37 + 11) % len(san)]); g0 = (n * 9.3) % max(8.0, min(100.0, du[1][-1][0] - 30))
        if abs(o[0] * 40 - du[1][int(g0 * 10) if int(g0 * 10) < len(du[1]) else 0][1]) < 60: o = o_(san[(n * 37 + 60) % len(san)])
        k = {"tui": {"shield": 2, "tshield": 1, "pin": 3, "remote": 3, "ginseng": 1, "needle": 1, "glue": 3, **({"spring": 3, "dart": 5} if MOI else {})}, **k}      # Khiên Plus = 0 trong phòng Đại chiến
        b = TranSF(du, g0, o, mam=n, **{a: (dict(v) if isinstance(v, dict) else v) for a, v in k.items()})
        b.radar = 0.0                                                    # vào trận chưa có Radar: bộ ô mới phải tự mở bảng V bấm
        for _ in range(int(45 / 0.0083)):
            b.nhip()
            if b.t_guc and b.gio - b.t_guc > 5.0: break
        d1 = b.luc("boss_dinh"); kq["tran"] += 1; kq["dinh_khong_khien"] += b.dinh_khong_khien; kq["dinh_co_khien"] += b.dinh_co_khien; kq["chieu"] += 2 - b.chieu_con; kq["boss_guc"] += b.guc_b; kq["chet_vi_cham"] += b.cham_chet; kq["tui_ruong"] += any(m == 35 for m, *_ in b.nhat); kq["tong_tui_ruong"] += sum(m == 35 for m, *_ in b.nhat); kq["khien_bi_tu_choi"] += b.tu_choi; kq["kich_xa"] += sum(e[1] == "boss_kich" for e in b.sk); kq["keo_an"] += b.so_keo; kq["trung_dong_doi"] += b.dd_dinh_ngay; b.dd_dinh_ngay and print("  lan", n, "trung dong doi"); kq["mo_bang_V"] += sum(b.kq_bang.values()); kq["bang_bi_huy"] += b.kq_bang["huy"]; kq["giay_mu_x10"] += round(b.mu * 10); kq["giay_choi"] += round(b.gio - 0); kq["dinh_boss"] += b.boss_dinh; kq["mon_nhat"] += len(b.nhat)
        if d1: dau.append(d1 - 0.5)
        if b.t_guc: guc.append(b.t_guc - 0.5)
        if b.dinh_khong_khien: hong.append((n, o, round(g0, 1), b.da))
        if b.dinh_khong_khien or os.environ.get("CHI_TIET"): print(f"  lần {n}: từ {o}, giây thật {g0:.0f} | dính đầu {d1 and round(d1 - 0.5, 1)} s, gục {b.t_guc and round(b.t_guc - 0.5, 1)} s | mình dính không khiên {b.dinh_khong_khien} {b.da} | món {dict(b.bam)} | nhặt {Counter(m for m, *_ in b.nhat)}", flush=True)
    dau.sort(); guc.sort(); print("TỔNG", dict(kq)); print("giờ tới lần dính đầu p50", dau and round(dau[len(dau) // 2], 1), "| giờ tới lúc gục p50", guc and round(guc[len(guc) // 2], 1)); print("ca dính:", hong, flush=True); return not hong


def do_doan():
    """đo độ đúng của dự đoán đường đi trên 3 trận boss THẬT: khi não nói "boss nằm trong tia với xác suất p" thì thật ra trúng bao nhiêu"""
    from mo_hinh_boss import MoHinhBoss
    from doc_boss import Boss
    tsb = vong_boss.doc_tsb(); R = os.path.join(D, "..", "san_boss", "ban_ghi")
    for f, ma in (("20261219_053810", "N18"), ("20261219_054643", "N07"), ("20261219_054950", "N07")):
        ng = NguonPhatLai(os.path.join(R, f + "_MxD.jsonl.gz"), 0); ds = []
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            if m.man != 4 or not m.luoi: continue
            n = next((n for n in ng.s["nguoi"] if n["ma"] == ma), None)
            if n and (not ds or m.t - ds[-1][0] > 0.008): ds.append((m.t, n["x2"], n["y2"], {"Right": 0, "Left": 1, "Down": 2, "Up": 3}.get(n["huong"]), bool(n["di"]), n["nhot"], m.luoi, {b.r * COT + b.c for b in m.bong}))
        T = [d[0] for d in ds]; mh = MoHinhBoss(tsb); rd = random.Random(1); dem = {t: Counter() for t in (0.15, 0.41, 1.0)}
        for k, d in enumerate(ds):
            mh.cap_nhat(Boss("b", "b", d[1], d[2], d[3], d[4], bool(d[5]), 0.0, False, True, "nguoi"), d[0])
            if k % 12 or d[5]: continue
            class S: luoi, bong = d[6], d[7]
            mh.dung(S); i = o_cua(d[1], d[2])
            for _ in range(3):
                c, r = i % COT + rd.randint(-3, 3), i // COT + rd.randint(-3, 3)
                if not (0 <= c < COT and 0 <= r < HANG) or d[6][r * COT + c] != "0": continue
                phu = o_phu(d[6], r * COT + c, rd.choice((2, 5, 9)))[0]
                for tau in dem:
                    p = mh.p_trung(phu, tau); z = ds[min(len(ds) - 1, bisect.bisect(T, d[0] + tau))]; z2 = ds[min(len(ds) - 1, bisect.bisect(T, d[0] + tau + 0.25))]
                    g = "<.2" if p < .2 else ".2-.55" if p < .55 else ".55-.8" if p < .8 else ">=.8"; dem[tau][(g, o_cua(z[1], z[2]) in phu or o_cua(z2[1], z2[2]) in phu)] += 1
        print(f, ma, "tốc đo", round(mh.v), "px/s |", " | ".join(f"sau {t} s: " + ", ".join(f"p {g} -> trúng {c[(g, True)]}/{c[(g, True)] + c[(g, False)]} ({100 * c[(g, True)] / max(1, c[(g, True)] + c[(g, False)]):.0f}%)" for g in ("<.2", ".2-.55", ".55-.8", ">=.8")) for t, c in dem.items()), flush=True)


# ===================== bản ghi =====================
def giong(files):
    so = SoDo(); ts = mo_xe.doc_json("thong_so_choi.json"); tsb = vong_boss.doc_tsb(); tong = lech = 0
    for f in files:
        ng = NguonPhatLai(f, 0); b1, t1, n1 = Ban(so), Tam(so), BoNao(so, ts); b2, t2, n2 = Ban(so), Tam(so), NaoBoss(so, ts, tsb); g = None; n = k = 0
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            s1 = b1.cap_nhat(m); t1.cap_nhat(b1, s1); q1 = n1.quyet(b1, t1, ng.s, s1, g); s2 = b2.cap_nhat(m); t2.cap_nhat(b2, s2); n2.dat_do(DO, {x: 3 for x in DO}); q2 = n2.quyet(b2, t2, ng.s, s2, g); g = q1.huong; n += 1; k += q1 != q2 or bool(n2.bam)
        tong += n; lech += k; print(os.path.basename(f), n, "nhịp, khác nhau", k, flush=True)
    print("TỔNG", tong, "khác", lech); return lech == 0


def ban_ghi(files, boss):
    tsb = vong_boss.doc_tsb(); kho = []; khien = []; goc_trung = mo_xe.BanGhi.trung_that

    def trung(self, x, y, t):
        k = bisect.bisect_left(khien, t - 0.2); return None if k < len(khien) and khien[k] <= t + 0.2 else goc_trung(self, x, y, t)

    class N(NaoBoss):
        def __init__(self, so, ts, xem=False): super().__init__(so, ts, tsb, (), None, xem, coi_la_boss=boss)
        def quyet(self, *a):
            self.dat_do(DO, {x: 3 for x in DO}); self.don.hut.clear()      # luôn "còn đồ" nhưng bản ghi không bao giờ báo khiên lên: não phải tự coi như chưa có khiên
            m = next((n for n in a[2]["nguoi"] if n["minh"]), None)
            if m and m["khien"]: khien.append(a[2]["t"])                    # khiên THẬT trong bản ghi: dính lúc này không tính
            t = time.perf_counter(); q = super().quyet(*a)
            if q.viec != "ngoai": kho.append(time.perf_counter() - t)
            return q
    goc = mo_xe.BoNao; mo_xe.BoNao = N; mo_xe.BanGhi.trung_that = trung
    try:
        for f in files: khien.clear(); kiem_choi.cham_ban_ghi([f])
    finally: mo_xe.BoNao = goc; mo_xe.BanGhi.trung_that = goc_trung
    kho.sort(); print(f"\nNÃO BOSS 1 nhịp: p50 {kho[len(kho) // 2] * 1e3:.2f} p90 {kho[int(len(kho) * .9)] * 1e3:.2f} p99 {kho[int(len(kho) * .99)] * 1e3:.2f} max {kho[-1] * 1e3:.1f} ms (n {len(kho)})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--giong", nargs="*"); ap.add_argument("--ban-tay", action="store_true"); ap.add_argument("--ban-ghi", nargs="*"); ap.add_argument("--tran-that", type=int, nargs="?", const=24); ap.add_argument("--do-doan", action="store_true", help="độ đúng dự đoán đường đi của boss trên trận thật"); ap.add_argument("--tep", nargs="*", help="với --tran-that: dùng bàn + đường boss của các bản ghi này (đủ đồ)"); ap.add_argument("--boss-ne", nargs="*", help="boss biết né (mô hình thô) trên bàn của các bản ghi này: so bản code"); ap.add_argument("--ca-dinh", nargs="*", help="bản ghi boss: thả não hiện tại vào ngay trước từng lần dính thật"); ap.add_argument("--kieu", type=int, help="chỉ chạy 1 kiểu 0-6"); ap.add_argument("--boss", default="Zom Kang"); a = ap.parse_args()
    if a.ban_tay: ban_tay()
    if a.do_doan: do_doan()
    if a.tran_that and a.tep:
        for f in a.tep:
            ng = NguonPhatLai(f, 0); ma = None
            while ma is None and not ng.het: ng.lay(); ma = next((n["ma"] for n in (ng.s or {}).get("nguoi") or () if n["ma"] in ("N18", "N07")), None)
            dh = ma == "N07"; tran_that(a.tran_that, os.path.basename(f)[:15] + " " + str(ma), du=doc_tran_sf(f, ma, 0.0), **({"ma": ma, "chieu": 0, "so_chet": 5} if dh else {}))
    elif a.tran_that:
        KIEU = [("đủ đồ, KHÔNG tính chạm là chết", {"cham": False}), ("đủ đồ", {}), ("món trễ 0,25 s", {"tre": 0.25}), ("25% lần bấm món không ăn", {"hut": 0.25}), ("HẾT KHIÊN: phải chạy khỏi chiêu", {"tui": {"pin": 3, "remote": 3, "needle": 1}}), ("nick CHỈ NÉ (xyztt): 2 khiên, 1 Kim", {"tui": {"shield": 2, "needle": 1}, "danh": False})]
        DH = os.path.join(D, "..", "san_boss", "ban_ghi", "20261219_054643_MxD.jsonl.gz"); KIEU.append(("DARK HERO (N07, không chiêu, giả định chết sau 5 lần dính)", {"ma": "N07", "chieu": 0, "so_chet": 5}))
        for n, (ten, k) in enumerate(KIEU):
            if n == 6 and a.kieu in (None, 6): k["du"] = doc_tran_sf(DH, "N07", 45.0)
            if a.kieu is None or a.kieu == n: tran_that(a.tran_that, ten, **k)
    if a.boss_ne: boss_ne(a.boss_ne)
    if a.ca_dinh: ca_dinh(a.ca_dinh)
    if a.giong: giong(a.giong)
    if a.ban_ghi: ban_ghi(a.ban_ghi, a.boss)
