"""nao.py: CHỌN VIỆC mỗi khung ảnh (né; sau thêm nhặt đồ, gây dame). Thuần: nhận (ảnh, giây từ lúc vào trận), trả Viec
(hướng giữ, phím bấm 1 lần, dòng ghi quyet_dinh.txt, dòng log). Không chụp, không bấm -> chạy lại được trên ảnh đã ghi
(phat_lai.py) để kiểm / chấm điểm. Điều khiển thật: tran.py."""
import json
import numpy as np
from hang_so import *
from nhin_ban import toi_o, toi_o_mu, bong_va_nuoc, lan_radar, ke_dich, bong_bong_xy, hop
from nguy_hiem import Ban

PHIEN_BAN = "nhin2"   # đổi mỗi lần sửa thuật toán: bảng điểm (cham_diem.py) xếp theo bản


class Viec:
    __slots__ = ("huong", "bam", "dong", "log")
    def __init__(self): self.huong = None; self.bam = []; self.dong = []; self.log = []


class NaoNe:
    """né bằng Radar (làn chấm) + bóng tự thấy (nổ sau 3 s), khiên khi kẹt, Kim khi bị nhốt. la_dh=False (map lạ: Đấu
    trường, Super Fighter): không dùng tường đo sẵn của map Dark Hero, tầm nổ 5 ô, học chặn khi đi."""

    def __init__(self, ten, la_dh=True):
        self.ten, self.la_dh = ten, la_dh
        self.ban = Ban()
        if not la_dh: self.ban.tuong_chan, self.ban.tuong_di, self.ban.tam = set(), set(), 5
        self.khien_con = [KHIEN_PLUS] * 3 + [KHIEN] * 2 + [KHIEN_DOI]; self.t_khien = -99
        self.kim_con = 1; self.t_kim = -9; self.nhot = 0
        self.t_hop = -1
        self.p_cu = None; self.t_p = -9; self.t_mu = -9; self.n_mu = 0
        self.co_mu = False; self.chet = False; self.t_dk = None
        self.dich_cu = self.p_dung = None; self.t_dung = 0; self.dich_truoc = None; self.lan_ket = {}
        self.lr_ds = []; self.nen = None; self.nen_ds = []
        self.radar = {"lan": 0, "bam": -99, "co": -99, "thu": 0}

    def buoc(self, a, now):
        v = Viec(); ban = self.ban; ten = self.ten
        if now < 3.3 and len(self.nen_ds) < 15: self.nen_ds.append(a[70:590, 20:620].astype(np.int16).mean(-1))   # nền Radar
        # ---- vị trí mình: mũi tên, không thấy thì mũ đỏ, không thì đoán (vùng mù hàng 0–1) ----
        p = toi_o(a); doan = False
        if p is None and self.co_mu and self.p_cu is not None and now - self.t_p < 3.0:
            p = toi_o_mu(a, gan=self.p_cu)   # mũ đỏ (thấy cả ở hàng 0–1), chỉ mũ gần chỗ cũ: nick bạn cũng đội mũ
        if p is not None: self.p_cu, self.t_p = p, now; self.chet = False
        if p is not None and not self.co_mu and now < 6:
            q = toi_o_mu(a, gan=p, xa=0.6)
            if q is not None: self.co_mu = True; v.log.append("nhận ra mũ đỏ của mình")
        elif self.p_cu is not None and self.p_cu[1] < 2.6 and now - self.t_p < 6.0:
            p = (self.p_cu[0], 1.5); doan = True   # mất mũi tên ở mép trên = đang ở hàng 0–1 (thanh trên che), cột cũ
        if p is None:
            # chưa từng thấy / vừa ở 2 hàng trên mà mất mũi tên: bước mù xuống (bị chặn thì trái / phải)
            if self.p_cu is not None and now - self.t_p > 3.0 and not self.chet:   # mất dấu > 3 s: coi như chết
                self.chet = True; v.dong.append(json.dumps({"t": round(now, 2), "chet": True}))
                v.log.append(f"mất dấu > 3 s – coi như đã gục ({now:.0f}s)")
            if not self.chet and (self.p_cu is None or self.p_cu[1] < 2.6) and now > 1.0 and now - self.t_mu > 0.45:
                k = (XUONG, XUONG, TRAI, XUONG, XUONG, PHAI)[self.n_mu % 6]; self.n_mu += 1; self.t_mu = now
                v.bam.append((k, 0.22)); v.dong.append(json.dumps({"t": round(now, 2), "mu": k}))
            return v
        if self.t_dk is None: self.t_dk = now; v.log.append(f"điều khiển được ({now:.1f}s)")
        # ---- Radar ----
        if now >= 3.3 and self.nen is None and len(self.nen_ds) >= 5: self.nen = np.median(np.stack(self.nen_ds), axis=0)
        self.lr_ds = (self.lr_ds + [lan_radar(a, self.nen)])[-3:]; lr = np.logical_or.reduce(self.lr_ds)   # 3 khung: làn không nhấp nháy
        rd = self.radar
        if lr.sum() >= 3: rd["co"] = now
        # bấm 1 lần khi có nền (sau đếm ngược), rồi 30 s / lần. Lần đầu 5 s chưa thấy làn mà có bóng: bấm lại 1 lần.
        if self.nen is not None and rd["lan"] == 0 or now - rd["bam"] > 30.0 and rd["lan"] > 0 or \
           (rd["lan"] == 1 and rd["co"] < 0 and now - rd["bam"] > 5.0 and ban.thay and not rd["thu"]):
            if rd["lan"] == 1 and rd["co"] < 0 and now - rd["bam"] <= 30.0: rd["thu"] = 1
            if rd["lan"] < 6:
                v.bam.append((RADAR, 0.06)); rd["bam"] = now; rd["lan"] += 1; v.log.append(f"bấm Radar lần {rd['lan']} ({now:.1f}s)")
            else: rd["bam"] = now
        # Nhân sâm: người dùng – chỉ ~10 s, tạm chưa dùng
        if now - self.t_hop > 1.0:
            if self.la_dh: ban.hop = hop(a)   # map lạ: không đoán vật cản theo màu -> học khi đi
            self.t_hop = now
        toi = (int(p[0]), int(p[1]))
        # ---- bị nhốt -> Kim ----
        bb = bong_bong_xy(a, 20 + 40 * p[0], 70 + 40 * p[1])   # nhốt ~0,41; thường 0,13–0,19
        self.nhot = self.nhot + 1 if bb > 0.30 and now > 2.5 else 0
        if self.nhot >= 2 and self.kim_con and now - self.t_kim > 1.5:   # máy chạm vỡ ~0,5 s sau khi nhốt: bấm sớm
            v.bam.append((KIM, 0.06)); self.kim_con -= 1; self.t_kim = now; self.nhot = 0
            v.log.append(f"bị nhốt -> Kim ({now:.1f}s)"); v.dong.append(f"{now:.2f} kim"); return v
        # ---- nguy hiểm + đường né ----
        bong, nuoc = bong_va_nuoc(a, toi, bo_toi=bb > 0.30, p=p)
        ban.cap_nhat(bong, now, nuoc)
        ban.radar = {(int(c), int(r)) for r, c in zip(*np.nonzero(lr))}
        dh = [d for d in ke_dich(a, p) if abs(d[0] - toi[0]) + abs(d[1] - toi[1]) > 1]   # bỏ đồ đỏ của chính mình
        ban.hoc = {o: th for o, th in ban.hoc.items() if now - th < 3.0}
        duong, te = ban.tim_cho(toi, now, dh, nuoc, self.dich_truoc)
        if duong is None and ban.hoc:   # không có đường: thử lại bỏ qua các ô đã học
            ban.bo_hoc = True; duong, te = ban.tim_cho(toi, now, dh, nuoc, self.dich_truoc); ban.bo_hoc = False
        self.dich_truoc = duong[-1] if duong else None
        # ---- khiên ----
        gap_ = te is not None and te - now < 0.45 and (duong is None or len(duong) * BUOC > te - now and len(self.khien_con) > 2)
        if gap_ and bb <= 0.30 and now - self.t_khien > 3.0 and self.khien_con:   # đang bị nhốt: game không cho dùng khiên
            k = self.khien_con.pop(0); v.bam.append((k, 0.06)); self.t_khien = now
            v.log.append(f"khiên {k} ({now:.1f}s, nổ sau {te - now:.2f}s)"); v.dong.append(f"{now:.2f} khien {k}")
        # ---- hướng đi ----
        huong = None
        if duong:
            n = duong[0]; dc, dr = n[0] - toi[0], n[1] - toi[1]
            lech_x, lech_y = p[0] - (toi[0] + 0.5), p[1] - (toi[1] + 0.5)
            if doan: huong = HUONG[(dc, dr)]   # vị trí đoán: không căn hàng / cột
            elif dc and abs(lech_y) > 0.28: huong = XUONG if lech_y < 0 else LEN
            elif dr and abs(lech_x) > 0.28: huong = PHAI if lech_x < 0 else TRAI
            else: huong = HUONG[(dc, dr)]
        # ---- học vật cản: giữ hướng tới ô kế 0,4 s mà tiến < 0,2 ô, 2 lần -> ô đó chặn (quên sau 3 s) ----
        if duong and huong is not None and not doan:
            hd = (duong[0][0] - toi[0], duong[0][1] - toi[1])
            if self.dich_cu != duong[0] or self.p_dung is None: self.dich_cu, self.p_dung, self.t_dung = duong[0], p, now
            elif now - self.t_dung > 0.4:
                tien = (p[0] - self.p_dung[0]) * hd[0] + (p[1] - self.p_dung[1]) * hd[1]
                if tien < 0.2 and now > 3.5:
                    self.lan_ket[duong[0]] = self.lan_ket.get(duong[0], 0) + 1
                    if self.lan_ket[duong[0]] >= 2:
                        ban.hoc[duong[0]] = now; self.lan_ket[duong[0]] = 0; v.dong.append(f"{now:.2f} chan {duong[0]}")
                self.dich_cu = self.p_dung = None
        else: self.dich_cu = self.p_dung = None
        v.huong = huong
        v.dong.append(json.dumps({"t": round(now, 2), "toi": [round(p[0], 2), round(p[1], 2)], "bong": bong, "dh": dh,
                                  "radar": len(ban.radar), "hoc": len(ban.hoc), "doan": doan, "duong": duong,
                                  "te": None if te is None else round(te - now, 2), "nuoc": len(nuoc), "bb": round(bb, 2), "v": PHIEN_BAN}))
        return v
