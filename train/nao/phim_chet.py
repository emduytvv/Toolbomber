"""phim_chet.py: PHÁT HIỆN "PHÍM MŨI TÊN CHẾT" (16/12/2026): game nhận Space / numpad / Kim nhưng NUỐT mũi tên -> nhân vật đứng 1 ô
cả trận mà tool không biết (HLM36 01:47–02:32: 6 trận vô ích). Bằng chứng: tai_lieu/phan_tich/20261216_phim_hlm36.md.

Lớp thuần (không đụng game, không đọc file): mỗi khung gọi `DoPhimChet.khung(now, p, giu, trong, ...)`; trả dict thông tin ở ĐÚNG
khung đầu tiên đủ bằng chứng, các khung sau trả None. Dùng cả trong trận thật (dieu_khien/tran.py ne) lẫn kiểm offline
(kiem_tra/kiem_phim_chet.py chạy lại lenh.jsonl đã ghi).

Hai kiểu bằng chứng:
  A. NHIỀU LẦN GIỮ VÔ ÍCH: một đoạn giữ cùng 1 phím hướng >= PC_GIU_S giây (cho phép nhả <= 0,4 s giữa chừng) mà thân tiến theo hướng
     đó < PC_TIEN ô, KHÔNG nhốt trong bóng nước, VÀ (ô kề theo hướng đó là sàn trống theo nhận diện `trong(c, r)` HOẶC đang đẩy thùng
     có sàn sau thùng: nao.day_ghi pha "giu" — thùng đẩy được thì thân phải dịch). >= PC_SO_LAN lần trong <= PC_CUA_SO giây = chết.
     Trận trước đã "nghi" (có >= 1 lần VÀ chỉ đi <= PC_NGHI_O ô) thì trận sau chỉ cần PC_SO_LAN - 1 lần.
     SIẾT 16/12 (lô tu6 043930: 2 nick bị báo nhầm khi đi bình thường 59–79 ô): kết luận A còn đòi (1) <= PC_O_TOI_DA (2) ô khác nhau
     trong PC_O_CUA_SO (30) s gần nhất VÀ (2) >= PC_TI_LE (60 %) các lần giữ >= 0,7 s trong PC_CUA_SO giây là vô ích. Thật hỏng đứng 1 ô.
  B. ĐỨNG MỘT CHỖ (SIẾT 16/12 lô tu10 114458: HLM36 nhốt hốc 2 ô (2,2)-(3,2) bởi thùng 65 s, lắc qua lại 112 lần = phím còn ăn, bị báo nhầm;
     kiểu B nay KHÔNG báo nếu đã có >= PC_SONG đoạn giữ phím mà thân tiến >= PC_SONG_TIEN ô theo hướng giữ): đã thấy mình >= PC_DUNG_S giây (cộng dồn các khung thấy mũi tên / mũ) mà chỉ đứng <= 2 ô, trong khi tổng thời gian giữ
     phím hướng >= PC_HOLD_C giây (có lệnh đi mà không đi).
Số đo (lenh.jsonl 16/12): 7 trận HLM36 hỏng đứng 1–2 ô cả trận; trận bình thường >= 29 ô, thân tiến sau 1 s giữ phím >= 1 ô.
Nhiễu vị trí p ~0,13 ô nên ngưỡng tiến là 0,25 (không phải 0,1)."""
import os
from chung.hang_so import COT, HANG, TUONG_THUYEN, THAN_TAU, LEN, XUONG, TRAI, PHAI, PHIM_CHET   # noqa: PHIM_CHET = công tắc (hang_so.py)

VEC = {LEN: (0, -1), XUONG: (0, 1), TRAI: (-1, 0), PHAI: (1, 0)}
PC_GIU_S = float(os.environ.get("PC_GIU_S", "1.0"))            # s: giữ 1 hướng chừng này mà thân không tiến = 1 lần giữ vô ích
PC_TIEN = float(os.environ.get("PC_TIEN", "0.25"))             # ô: tiến theo hướng giữ < chừng này = không tiến (p nhiễu ~0,13)
PC_SO_LAN = int(os.environ.get("PC_SO_LAN", "3"))              # số lần giữ vô ích ...
PC_CUA_SO = float(os.environ.get("PC_CUA_SO", "20"))           # ... trong chừng này giây thì kết luận chết
PC_DUNG_S = float(os.environ.get("PC_DUNG_S", "30"))           # s thấy mình mà chỉ đứng <= 2 ô (kiểu B)
PC_HOLD_C = float(os.environ.get("PC_HOLD_C", "1.0"))          # s tổng giữ phím hướng (kiểu B: "có lệnh đi mà không đi")
PC_O_TOI_DA = int(os.environ.get("PC_O_TOI_DA", "2"))          # kiểu A: số ô khác nhau đã đi trong PC_O_CUA_SO s gần nhất phải <= chừng này
PC_O_CUA_SO = float(os.environ.get("PC_O_CUA_SO", "30"))       # s
PC_TI_LE = float(os.environ.get("PC_TI_LE", "0.6"))            # kiểu A: tỉ lệ lần giữ >= PC_GIU_TOT s (trong PC_CUA_SO) là vô ích tối thiểu
PC_GIU_TOT = 0.7                                                # s: lần giữ >= chừng này mà thân tiến được >= PC_TIEN = lần giữ "có ích" (mẫu số của tỉ lệ)
PC_NGHI_O = int(os.environ.get("PC_NGHI_O", "3"))              # trận trước chỉ tính "nghi" khi đi <= chừng này ô
PC_SONG = int(os.environ.get("PC_SONG", "3"))                 # kiểu B: đã có >= chừng này đoạn giữ phím mà thân tiến >= PC_SONG_TIEN ô theo hướng giữ = phím còn sống (nhốt hốc 2 ô lắc qua lại) -> không báo. 0 = như cũ
PC_SONG_TIEN = 0.3                                              # ô: tiến theo hướng giữ >= chừng này (nhiễu vị trí ~0,13; vị trí đoán đã loại; hốc 2 ô tu10: mỗi lần nhấn chỉ dịch 0,33 ô, p 2,55 <-> 3,05) = phím còn ăn
PC_NOI = 0.4                                                    # s: nhả phím / mất khung <= chừng này vẫn coi là cùng 1 đoạn giữ


def o_trong_cua(nao):
    """hàm trong(c, r) cho DoPhimChet từ não đang chạy: ô là SÀN TRỐNG (không thùng / tường / thân tàu / bóng / người). Đọc nao.ban.hop,
    nao.dia.la_san (Thuyền chiến), nao.ban.thay (bóng), nao.nguoi_o. KHÔNG dùng ban.vinh (có cả ô chặn tạm do húc: sẽ tự đúng nhầm)."""
    ban, dia = nao.ban, getattr(nao, "dia", None)
    def trong(c, r):
        o = (c, r)
        if not (0 <= c < COT and 0 <= r < HANG): return False
        if o in ban.tuong_di or o in ban.hop or o in ban.thay or o in TUONG_THUYEN or o in THAN_TAU or o in getattr(nao, "nguoi_o", ()): return False
        return dia is None or dia.la_san(o)
    return trong


class DoPhimChet:
    def __init__(self, ten="", nghi_cu=0, giu_s=None, tien=None, so_lan=None, cua_so=None, dung_s=None, hold_c=None):
        self.ten = ten
        self.giu_s = PC_GIU_S if giu_s is None else giu_s
        self.tien = PC_TIEN if tien is None else tien
        self.so_lan = PC_SO_LAN if so_lan is None else so_lan
        self.cua_so = PC_CUA_SO if cua_so is None else cua_so
        self.dung_s = PC_DUNG_S if dung_s is None else dung_s
        self.hold_c = PC_HOLD_C if hold_c is None else hold_c
        self.o_cua_so, self.o_toi_da, self.ti_le = PC_O_CUA_SO, PC_O_TOI_DA, PC_TI_LE
        self.nghi_cu = nghi_cu          # >= 1: trận trước đã nghi -> ngưỡng số lần giảm 1
        self.da = None                  # dict thông tin khi đã kết luận (chỉ 1 lần)
        self.su_kien = []               # [(giờ, mô tả)] mỗi lần giữ vô ích
        self.seg = None; self.t_cuoi = None
        self.t_thay = 0.0; self.hold = 0.0; self.o_da_dung = set()
        self.o_gan = []                 # [(giờ, ô)] khung thấy mình thật (không đoán), để đếm ô khác nhau trong PC_O_CUA_SO s
        self.song = 0                   # số đoạn giữ phím mà thân tiến >= PC_SONG_TIEN ô theo hướng giữ (phím còn ăn, kiểu B không báo)
        self.tot = []                   # giờ các lần giữ >= PC_GIU_TOT s mà thân tiến được (có ích)

    def _ket_luan(self, loai, now, **kw):
        self.da = {"loai": loai, "t": round(now, 2), "su_kien": [(round(t, 2), m) for t, m in self.su_kien], "o_da_dung": len(self.o_da_dung),
                   "t_thay": round(self.t_thay, 1), "giu_tong": round(self.hold, 1), **kw}
        return self.da

    def khung(self, now, p, giu, trong=None, nhot=False, doan=False, day=False):
        """now: giây; p: (x, y) số thực của thân hoặc None (mất dấu); giu: các mã phím hướng đang giữ SAU khung (1 phím = đang đi);
        trong(c, r) -> bool: ô sàn trống (None = không biết); nhot: đang trong bóng nước; doan: p chỉ là đoán; day: đang đẩy thùng
        (sau thùng là sàn). Trả dict ở khung đầu tiên đủ bằng chứng, còn lại None."""
        if self.da is not None: return None
        if p is None:   # mất dấu: đoạn giữ đang mở tự đóng nếu quá PC_NOI không có khung
            self.t_cuoi = None; return None
        dt = 0.0 if self.t_cuoi is None else max(0.0, min(now - self.t_cuoi, PC_NOI)); self.t_cuoi = now
        if not doan:   # doan = vị trí chỉ là ĐOÁN (hàng 0–1 mất mũi tên, p nhảy 0,5 / 1,5): không tính vào thấy mình / ô đã đứng / tiến, nhưng KHÔNG cắt đoạn giữ phím
            self.t_thay += dt; o = (int(p[0]), int(p[1])); self.o_da_dung.add(o)
            self.o_gan.append((now, o))
            while self.o_gan and now - self.o_gan[0][0] > self.o_cua_so: self.o_gan.pop(0)
        ks = [k for k in giu if k in VEC]
        if len(ks) == 1:
            k = ks[0]; v = VEC[k]; s = self.seg
            if s is None or s["k"] != k or now - s["t1"] > PC_NOI:
                s = self.seg = {"k": k, "t0": now, "t1": now, "p0": None, "mx": 0.0, "hold": 0.0, "san": 0, "n": 0, "nhot": False, "day": False, "dem": False, "tot": False, "song": False, "o": None}
            else:
                s["hold"] += max(0.0, min(now - s["t1"], PC_NOI)); self.hold += max(0.0, min(now - s["t1"], PC_NOI)); s["t1"] = now
            if not doan:
                if s["p0"] is None: s["p0"] = (p[0], p[1]); s["o"] = o
                else: s["mx"] = max(s["mx"], (p[0] - s["p0"][0]) * v[0] + (p[1] - s["p0"][1]) * v[1])
                if not s["song"] and s["mx"] >= PC_SONG_TIEN: s["song"] = True; self.song += 1
                s["n"] += 1; s["san"] += 1 if (trong is not None and trong(o[0] + v[0], o[1] + v[1])) else 0
            s["nhot"] = s["nhot"] or bool(nhot); s["day"] = s["day"] or bool(day)
            if not s["tot"] and s["hold"] >= PC_GIU_TOT and s["mx"] >= self.tien: s["tot"] = True; self.tot.append(now)
            if (not s["dem"] and s["t1"] - s["t0"] >= self.giu_s and s["hold"] >= 0.6 * self.giu_s and s["mx"] < self.tien and not s["nhot"]
                    and (s["day"] or (s["n"] >= 3 and s["san"] >= 0.8 * s["n"]))):
                s["dem"] = True
                self.su_kien.append((now, f"giữ {k} {s['t1'] - s['t0']:.1f} s tại ô {s['o']} tiến {s['mx']:.2f} ({'đẩy thùng' if s['day'] else 'ô kề trống'})"))
                gan = [t for t, _ in self.su_kien if now - t <= self.cua_so]
                can = max(1, self.so_lan - (1 if self.nghi_cu else 0))
                tot = sum(1 for t in self.tot if now - t <= self.cua_so)
                o_khac = len({o_ for _, o_ in self.o_gan})
                if len(gan) >= can and o_khac <= self.o_toi_da and len(gan) >= self.ti_le * (len(gan) + tot):
                    return self._ket_luan("lap_vo_ich", now, so_lan=len(gan), cua_so=self.cua_so, o_khac=o_khac, tot=tot)
        if self.t_thay >= self.dung_s and len(self.o_da_dung) <= 2 and self.hold >= self.hold_c and (PC_SONG <= 0 or self.song < PC_SONG):
            return self._ket_luan("dung_mot_cho", now)
        return None

    def nghi(self):
        """cuối trận: còn nghi (có >= 1 lần giữ vô ích mà chưa đủ kết luận, VÀ cả trận chỉ đi <= PC_NGHI_O ô) -> số lần, trận sau dùng làm nghi_cu.
        Đi nhiều ô = nhân vật đi được = không nghi (lô tu6: nghi 1 lần ở trận đi 59–79 ô làm trận sau bị báo nhầm)."""
        if self.da is not None or len(self.o_da_dung) > PC_NGHI_O: return 0
        return len(self.su_kien)


def chay_lai(khungs, ten="", nghi_cu=0, **kw):
    """HÀM THUẦN để kiểm offline: khungs = iterable (now, p, giu, trong, nhot, doan, day) cùng thứ tự khung thật. Trả (DoPhimChet, thông tin hoặc None)."""
    d = DoPhimChet(ten, nghi_cu, **kw); kq = None
    for k in khungs:
        r = d.khung(*k)
        if r is not None and kq is None: kq = r
    return d, kq


def mo_ta(nick, info):
    """dòng log '[nick] PHÍM MŨI TÊN CHẾT ...' từ dict của khung kết luận"""
    if info["loai"] == "lap_vo_ich":
        return (f"[{nick}] PHÍM MŨI TÊN CHẾT ({info['t']:.1f}s): {info['so_lan']} lần giữ hướng >= {PC_GIU_S:g} s mà thân không tiến trong {info['cua_so']:g} s "
                f"(ô kề là sàn trống / đẩy thùng; chỉ đi {info.get('o_khac', '?')} ô trong {PC_O_CUA_SO:g} s): {'; '.join(m for _, m in info['su_kien'][-3:])}")
    return (f"[{nick}] PHÍM MŨI TÊN CHẾT ({info['t']:.1f}s): thấy mình {info['t_thay']:.0f} s mà chỉ đứng {info['o_da_dung']} ô, giữ phím hướng tổng "
            f"{info['giu_tong']:.1f} s (có lệnh đi mà không đi)")
