"""ĐO "ĐINH LƯỚT" trong trận thật (19/12/2026): đứng ở DẢI GIỮA 2 CỘT / 2 HÀNG lúc cả 2 ô có tia thì có dính không; Đinh + bom lúc đứng ở dải đó có nổ đúng ô, có dính không.
CHỈ ĐỌC bộ nhớ; phím gửi thẳng vào PID. Phòng KHOÁ của HLM36, máy Rất dễ. Não né + farm (nao_pro, danh = false) tự mở chỗ; lúc yên thì công cụ GIỮ PHÍM của não lại (dk.thu), tự làm 1 lượt thử rồi trả.

    python do_dac/do_dinh_luot.py PID [số trận = 1] [số máy = 2] [kế hoạch | -] [level = rat_de | thuong | cuc_kho]
kế hoạch = "kiểu:số[:số],..." (mặc định KE). P = ô đang đứng, N = ô kề cùng hàng. Kiểu:
  goc:DX:DY      bom thường ở P; đứng yên ở GÓC DƯỚI ô P: lệch ngang DX px về phía N (15 <= DX < 20), lệch xuống DY px (6 < DY < 20). Cần khối 2 x 2 trống (P, N, 2 ô dưới)
  gocdinh:DX:DY  Đinh ở P (đặt lúc đứng giữa ô) -> ra góc dưới như trên -> Space (nổ ~0,07 s), đứng yên, KHÔNG khiên
  dat:DX:DY      đứng yên lệch (DX, DY) so với tâm P rồi Space: chỉ xem bom rơi vào Ô NÀO, xong trả phím cho não chạy (không chờ nổ)
  luot:DY[:TOC]  (TOC = chỉ làm khi chỉ số tốc >= TOC) Đinh ở P -> lệch xuống DY px -> CHẠY NGANG qua góc về phía N, tới ngưỡng thì Space, chạy tiếp tới giữa cột N rồi rẽ xuống ô chéo: kiểu "đi 1/2 rồi giẫm ở góc, move nhanh"
  dai:D    bom thường; đứng cách tâm ô P đúng D px về phía ô kề N (cùng hàng, dy = 0). 15 < D < 25 = dải giữa 2 cột; cả P và N đều có tia
  bang:D   bom thường ở P; đứng lệch XUỐNG D px (6 < D < 11 = dải giữa hàng P và hàng dưới, cả 2 ô có tia)
  dinh:D   như dai nhưng D < 20: đứng yên ở dải -> bấm Đinh -> Đinh hiện -> Space (nổ ~0,07 s), KHÔNG khiên
Mỗi lượt chỉ làm khi còn Khiên tự động (sai thì khiên đỡ), không bom / tia / máy gần. Kết quả: sự kiện "do_luot" trong bản ghi do_dac/ban_ghi/<giờ>_luot.jsonl.gz + in ra log.
"""
import argparse, os, struct, sys, time
D = os.path.dirname(os.path.abspath(__file__)); PRO = os.path.join(D, "..", "nao_pro"); sys.path.insert(0, PRO)
import vong_pro
from vong_pro import VongPro, doc_tsp
from choi import in_log
from giu_phim import PHIM_O

PHAI, TRAI, XUONG, LEN, SPACE = 124, 123, 125, 126, 49
KE = [("luot", 13.5), ("goc", 18.6, 14.6), ("luot", 13.5), ("luot", 13.5), ("goc", 19.0, 15.0), ("goc", 17.5, 12.0), ("goc", 18.6, 14.6), ("goc", 18.0, 15.0)]
# Công thức của client (nao/nguy.py dien_tich_chong, mã game 0x1001b69e0): hộp thân [x-16, x+16] x [y+4, y+19] chồng lên MỌI ô tia tổng >= 316 px2 thì dính. Bom ở P nổ chữ thập, đứng ở góc dưới ô P lệch (dx, dy):
# phần hộp nằm trên ô chéo (không tia) = (dx - 4) x (dy - 1), phải > 164. Bom rơi vào ô P chỉ khi dy < 16 (đo 19/12: 15 / 15 lần dy <= 15,2 vào P, 14 / 14 lần dy ~17 rơi xuống ô DƯỚI: ô bom theo (y + 4) // 40)
# -> đứng yên chỉ còn vùng rất hẹp quanh (18,6 / 14,6); kiểu chạy ngang (luot) rộng hơn. goc 17.5:12 = ca ĐỐI CHỨNG, công thức báo dính (331 px2).


def bay_cua(s):
    ra = {}
    for b in (s.get("tho") or {}).get("bay") or ():
        if len(b) >= 0x20: c, r = struct.unpack_from("<2i", b, 0); ra[c, r] = b[8:8 + min(b[31], 22)].decode("ascii", "replace")
    return ra


def cac_buoc(kieu, so, sgn):
    """kế hoạch 1 lượt -> [bước]. ("x" | "y", lệch so với tâm P, sai số) = đi tới rồi ĐỨNG YÊN; "pin" = bấm Đinh, chờ hiện; "space"; "cho_bom" = chờ bom hiện; "chay" = chạy ngang qua góc, tới ngưỡng thì Space; "cho_no" = chờ tia"""
    if kieu == "dai": return [("x", sgn * so[0], 1.5), ("space",), ("cho_bom",), ("cho_no", 3.7)]
    if kieu == "bang": return [("y", so[0], 1.3), ("space",), ("cho_bom",), ("cho_no", 3.7)]
    if kieu == "dinh": return [("x", sgn * so[0], 1.5), ("pin",), ("space",), ("cho_no", 0.6)]
    if kieu == "goc": return [("x", sgn * so[0], 1.5), ("y", so[1], 1.5), ("space",), ("cho_bom",), ("cho_no", 3.7)]
    if kieu == "gocdinh": return [("x", 0.0, 1.5), ("pin",), ("x", sgn * so[0], 1.5), ("y", so[1], 1.5), ("space",), ("cho_no", 0.6)]
    if kieu == "dat": return [("x", sgn * so[0], 1.5), ("y", so[1], 1.5), ("space",), ("cho_dat",)]      # chỉ xem bom rơi vào ô nào rồi trả phím cho não chạy
    if kieu == "luot": return [("x", 0.0, 1.5), ("pin",), ("y", so[0], 1.6), ("chay",), ("cho_no", 0.6)]
    raise ValueError(kieu)


class DoLuot:
    ke = list(KE); vt = 0; kq = []                                      # dùng chung cho cả đợt (nhiều trận)

    def __init__(self, v): self.v = v; self.tt = None; self.t_xong = -9.0; self.nha = []; self.giu = None; self.ly_do = ""; self.t_ly_do = 0.0; self.so_dinh = 0; self.che_cu = False; self.auto0 = 0

    # ---- phím (đi thẳng qua Phim, não đang bị giữ lại) ----
    def _bam(self, ma, giu=0.05): p = self.v.dk.p; p.xuong(ma); self.nha.append((time.perf_counter() + giu, ma))

    def _huong(self, ma):
        if ma != self.giu: self.v.dk.p.huong(ma); self.giu = ma

    def _nhip_phim(self):
        now = time.perf_counter(); con = []
        for t, ma in self.nha:
            if now >= t: self.v.dk.p.len(ma)
            else: con.append((t, ma))
        self.nha = con

    def _tra(self, now):
        """trả phím cho não"""
        self._huong(None); self.tt = None; self.t_xong = now; self.v.dk.thu = False

    def bo(self, now, vi, **kw):
        tt = self.tt; in_log(f"  [đo] bỏ lượt {tt['kieu']}:{tt['so']} ở bước {tt['i']} {tt['ds'][tt['i']][0]}: {vi} {kw or ''}"); self.v.sk("do_luot_bo", kieu=tt["kieu"], so=tt["so"], buoc=tt["ds"][tt["i"]][0], vi=vi, **kw); self._tra(now)

    def _sang(self, now):
        tt = self.tt; tt["i"] += 1; tt["t"] = now; tt["moi"] = True; tt["yen"] = None; tt.pop("t_tha", None)

    # ---- 1 nhịp, gọi sau khi não đã tính xong ----
    def nhip(self, s, q, o_do):
        self._nhip_phim()
        if s.get("man") != 4 or not s.get("nguoi") or not s.get("luoi"): return
        m = next((n for n in s["nguoi"] if n["minh"]), None)
        if m is None: return
        now = s["t"]; x, y = m["x"], m["y"]; B = {(b[1], b[2]) for b in s["bong"]}; T = {(z[0], z[1]) for z in s["tia"]}; tui = s.get("tui") or {}
        che = bool(m["nhot"] or m["khien"])
        if che and not self.che_cu: self.so_dinh += 1                        # túi chỉ trừ Khiên tự động sau 5-20 s (đo 7 / 7 lần) nên tự đếm số lần dính; công cụ này không bao giờ bấm khiên tay
        self.che_cu = che
        if self.tt is None:
            if self.vt < len(self.ke): self._mo(s, m, q, o_do, now, x, y, B, T, tui)
            return
        tt = self.tt; P, N = tt["P"], tt["N"]; cx, cy = P[0] * 40 + 20, P[1] * 40 + 20; v = m["toc"] * 33.3; buoc = tt["ds"][tt["i"]]; ten = buoc[0]; moi = tt["moi"]; tt["moi"] = False
        if m["guc"] or s["gio"] > 176: return self.bo(now, "het_tran")
        if not tt.get("t_no"):
            if che: return self.bo(now, "dinh_truoc_khi_no", nhot=m["nhot"], khien=m["khien"])
            la = [b for b in B if b not in (P, N) and ten != "cho_dat" and (b[1] in (P[1], P[1] + 1) and abs(b[0] - P[0]) <= 9 or b[0] in (P[0], N[0]) and abs(b[1] - P[1]) <= 9)]
            gan = [n["ten"] for n in s["nguoi"] if not n["minh"] and not n["guc"] and abs(n["x2"] - x) + abs(n["y2"] - y) < 70]
            if la or gan: return self.bo(now, "co_bom_la" if la else "may_toi_gan", bom=la[:3], may=gan)
            if T & {P, N} and ten != "cho_no": return self.bo(now, "tia_la")
        if ten in ("x", "y"):
            doc = ten == "y"; pos, khac = (y, x) if doc else (x, y)
            if moi: tt["dich"] = (cy if doc else cx) + buoc[1]; tt["sai"] = buoc[2]; tt["phim"] = (LEN, XUONG) if doc else (TRAI, PHAI); tt["khac"] = khac; tt["nhich"] = False
            if abs(khac - tt["khac"]) > 3.5: return self.bo(now, "lech_truc", lech=round(khac - tt["khac"], 1), vt=(round(x - cx, 1), round(y - cy, 1)))
            if now - tt["t"] > 1.8: return self.bo(now, "khong_toi_duoc", vt=(round(x - cx, 1), round(y - cy, 1)))
            if self._toi(pos, v, now): self._sang(now)
            return
        if ten == "pin":
            if moi: self._bam(PHIM_O[list(o_do).index("pin") + 1], 0.06)
            if bay_cua(s).get(P) == "pin": tt["dinh_len"] = round(now - tt["t"], 3); self._sang(now)
            elif now - tt["t"] > 0.5: self.bo(now, "dinh_khong_len", bay=str(bay_cua(s)))
            return
        if ten == "space":
            self._bam(SPACE); tt["bam"] = (round(x - cx, 1), round(y - cy, 1)); tt["t_bam_space"] = now; self._sang(now); return
        if ten == "cho_bom":
            if B & {P, N}: tt["o_bom"] = next(iter(B & {P, N})); tt["bom_len"] = round(now - tt["t"], 3); self._sang(now)
            elif now - tt["t"] > 0.4: self.bo(now, "bom_khong_len")
            return
        if ten == "cho_dat":
            moi_ = sorted(B - tt["B0"])
            if moi_:
                e = dict(kieu="dat", so=tt["so"], P=P, toc=m["toc"], bam=tt["bam"], o_bom=moi_[0], lech_o=(moi_[0][0] - P[0], moi_[0][1] - P[1]), bom_len=round(now - tt["t"], 3), gio=round(s["gio"], 2))
                DoLuot.kq.append(e); self.v.sk("do_luot", **e); DoLuot.vt += 1; in_log(f"  [đo] dat:{tt['so']} giây {s['gio']:.1f} P{P} tốc {m['toc']}: bấm ở lệch {tt['bam']} -> bom vào ô lệch {e['lech_o']}"); self._tra(now)
            elif now - tt["t"] > 0.4: self.bo(now, "bom_khong_len")
            return
        if ten == "chay":                                                    # chạy NGANG qua góc dưới ô P (đang lệch xuống): tới ngưỡng thì Space, chạy tiếp
            if moi: tt["y_chay"] = y; self._huong(PHAI if N[0] > P[0] else TRAI); tt["nguong"] = min(17.0, max(3.0, 6.0 + 164.0 / max(y - cy - 1.0, 1.0) - 0.03 * v))      # lúc nổ sớm nhất (0,03 s sau Space) phải có (dx - 4)(dy - 1) > 164, dư 2 px
            if abs(y - tt["y_chay"]) > 3.5: return self.bo(now, "lech_truc", lech=round(y - tt["y_chay"], 1), vt=(round(x - cx, 1), round(y - cy, 1)))
            if abs(x - cx) >= tt["nguong"]:
                if abs(x - cx) > 19.5: return self.bo(now, "qua_nguong", vt=(round(x - cx, 1), round(y - cy, 1)))
                self._bam(SPACE); tt["bam"] = (round(x - cx, 1), round(y - cy, 1)); tt["t_bam_space"] = now; self._sang(now)
            elif now - tt["t"] > 0.4: self.bo(now, "khong_chay_duoc", vt=(round(x - cx, 1), round(y - cy, 1)))
            return
        if tt["kieu"] == "luot": self._ra(x, y, v, N)                          # đang chạy ra: tới giữa cột N thì rẽ xuống ô chéo, tới tâm ô đó thì dừng
        if not tt.get("t_no"):                                               # cho_no
            if T & {P, N}:
                tt["t_no"] = now; tt["no_sau"] = round(now - tt["t_bam_space"], 3); tt["luc_no"] = (round(x - cx, 1), round(y - cy, 1), round(m["x2"] - cx, 1), round(m["y2"] - cy, 1)); tt["tia"] = sorted(T & {P, N, (P[0], P[1] + 1), (P[0], P[1] - 1), (N[0], N[1] + 1)})
                tt["vet"] = [tt["luc_no"][:2]]; tt["dinh"] = None; tt["het_tia"] = None; tt["dinh_con"] = bay_cua(s).get(P) == "pin"
            elif now - tt["t"] > buoc[1]: self.bo(now, "khong_no", bay=str(bay_cua(s).get(P)), bom=sorted(B & {P, N}))
            return
        # ---- đang có tia: ghi vết, xem có dính không ----
        vt = (round(x - cx, 1), round(y - cy, 1))
        if vt != tt["vet"][-1] and len(tt["vet"]) < 60: tt["vet"].append(vt)
        if che and tt["dinh"] is None: tt["dinh"] = dict(sau=round(now - tt["t_no"], 3), nhot=m["nhot"], khien=m["khien"], vt=vt)
        quanh = any(abs(a - x / 40 + 0.5) < 2.2 and abs(b - y / 40 + 0.5) < 2.2 for a, b in T)
        if not quanh: tt["het_tia"] = tt["het_tia"] or now
        if (tt["het_tia"] and now - tt["het_tia"] > 0.2) or now - tt["t_no"] > 1.6:
            e = dict(kieu=tt["kieu"], so=tt["so"], P=P, N=N, toc=m["toc"], bam=tt.get("bam"), luc_no=tt["luc_no"], no_sau=tt["no_sau"], tia=tt["tia"], o_bom=tt.get("o_bom", P), dinh=tt["dinh"], dinh_len=tt.get("dinh_len"), dinh_con=tt["dinh_con"], vet=tt["vet"], gio=round(s["gio"], 2), mat=round(tt["t_no"] - tt["t0"], 3))
            DoLuot.kq.append(e); self.v.sk("do_luot", **e); DoLuot.vt += 1
            in_log(f"  [đo] {tt['kieu']}:{tt['so']} giây {s['gio']:.1f} P{P} N{N} tốc {m['toc']}: bấm ở {tt.get('bam')}, lúc nổ lệch {tt['luc_no'][:2]} (server {tt['luc_no'][2:]}), nổ sau {tt['no_sau']} s, tia {tt['tia']} -> " + ("DÍNH " + str(tt["dinh"]) if tt["dinh"] else "KHÔNG dính"))
            self._tra(now)

    def _ra(self, x, y, v, N):
        tt = self.tt; nx, ny = N[0] * 40 + 20, (N[1] + 1) * 40 + 20
        if tt.get("ra") is None: tt["ra"] = "ngang"
        if tt["ra"] == "ngang" and abs(x - nx) <= v / 120 + 1.0: self._huong(XUONG); tt["ra"] = "xuong"
        elif tt["ra"] == "xuong" and y >= ny - v / 120 - 0.5: self._huong(None); tt["ra"] = "dung"

    def _toi(self, pos, v, now):
        """đưa toạ độ `pos` (trục đang chỉnh) tới tt["dich"] trong sai số; True khi đã ĐỨNG YÊN đúng chỗ >= 0,06 s. Giữ phím tới khi còn ~1 khung hình thì nhả; lệch ít thì nhích từng khung (nhả ngay khi thấy nhúc nhích)"""
        tt = self.tt; e = tt["dich"] - pos; ph = tt["phim"][e > 0]; sai = max(tt["sai"], v / 240 + 0.25)
        if abs(e) <= sai:
            self._huong(None)
            if tt.get("yen") is None or abs(pos - tt["yen"][1]) > 0.05: tt["yen"] = (now, pos)
            return now - tt["yen"][0] >= 0.06
        tt["yen"] = None
        if self.giu is not None:
            if self.giu != ph or abs(e) <= v / 120 + 0.3 or (tt["nhich"] and abs(pos - tt["p_bam"]) > 0.3) or now - tt["t_bam"] > 0.5: self._huong(None); tt["t_tha"] = now
        elif now - tt.get("t_tha", -9.0) >= 0.05: self._huong(ph); tt["t_bam"] = now; tt["p_bam"] = pos; tt["nhich"] = abs(e) <= v / 50
        return False

    def _mo(self, s, m, q, o_do, now, x, y, B, T, tui):
        if tui.get("pin", 0) < 1 or "pin" not in list(o_do)[:8]:              # hết Đinh: đẩy lượt không cần Đinh lên trước
            k = next((k for k in range(self.vt, len(self.ke)) if self.ke[k][0] not in ("dinh", "gocdinh", "luot")), None)
            if k is None: return
            self.ke.insert(self.vt, self.ke.pop(k))
        kieu, *so = self.ke[self.vt]; gio = s["gio"]; v = self.v; c, r = int(x // 40), int(y // 40); cx, cy = c * 40 + 20, r * 40 + 20; L = s["luoi"]; bay = bay_cua(s)
        def vi(k):
            if k != self.ly_do or now - self.t_ly_do > 5: self.ly_do = k; self.t_ly_do = now; v.sk("do_luot_cho", kieu=kieu, vi=k, gio=round(gio, 1))
        def trong(a, b): return 0 <= a < 15 and 0 <= b < 13 and L[b * 15 + a] == "0" and (a, b) not in B and (a, b) not in bay
        if not 14 < gio < 166 or now - self.t_xong < 2.0: return
        self.auto0 = max(self.auto0, tui.get("autoshield", 0))                 # số đầu trận (túi trừ trễ)
        if self.so_dinh >= self.auto0: return vi("het_khien_tu_dong")
        if m["nhot"] or m["khien"] or m["bat_tu"] or m["guc"] or m["thu"]: return vi("dang_che")
        if q is None or q.muc or q.viec in ("nhot", "ngoai", "cuu_nguy"): return vi("nao_dang_gap")
        if q.suat <= 0: return vi("het_suat")                                  # 221612 giây 28,3: 3 bóng đang nằm / chỉ số 3 -> Space không ra gì, phí 1 Đinh
        if time.perf_counter() - getattr(v.dk, "t_space", -9.0) < 0.3 or v.bm.ban or v.dk.khoa: return vi("vua_space")
        if T: return vi("co_tia")
        if any(not n["minh"] and not n["guc"] and abs(n["x2"] - x) + abs(n["y2"] - y) < (150 if kieu in ("luot", "gocdinh", "dinh") else 190) for n in s["nguoi"]): return vi("may_gan")
        if (c, r) in B or (c, r) in bay: return vi("o_co_bom")
        doc = kieu == "bang"; vuong = kieu in ("goc", "gocdinh", "luot", "dat")
        if doc: ung = [(c, r + 1)] if trong(c, r + 1) else []
        else: ung = [(a, r) for a in (c + 1, c - 1) if trong(a, r) and (not vuong or trong(c, r + 1) and trong(a, r + 1))]      # góc: cả khối 2 x 2 (P, ô kề, 2 ô dưới) phải trống
        if not ung: return vi("khong_co_o_ke")
        N = ung[0]
        if any(b[1] in (r, r + 1) or b[0] in (c, N[0]) for b in B): return vi("bom_cung_hang_cot")
        san = v.nao.san
        if san is None or any(san.khoang[b * 15 + a] for a, b in ((c, r), N, (c, r + 1), (N[0], r + 1)) if b < 13): return vi("o_sap_no")
        if abs((x - cx) if doc else (y - cy)) > 1.0 or abs((y - cy) if doc else (x - cx)) > 13: return vi("chua_ngay_lan")
        if kieu in ("dinh", "gocdinh", "luot") and (tui.get("pin", 0) < 1 or "pin" not in list(o_do)[:8]): return vi("khong_co_dinh")
        if kieu == "luot" and len(so) > 1 and m["toc"] < so[1]: return vi("toc_con_thap")
        sgn = 1 if N[0] > c or doc else -1
        self.tt = dict(kieu=kieu, so=so, P=(c, r), N=N, ds=cac_buoc(kieu, so, sgn), i=0, t=now, t0=now, moi=True, yen=None, B0=set(B))
        v.dk.thu = True; self.giu = "?"; self._huong(None); v.sk("do_luot_mo", kieu=kieu, so=so, P=(c, r), N=N, gio=round(gio, 2), toc=m["toc"])


class VongDo(VongPro):
    def __init__(self, dk, cs=None, ten_nguon="", su_kien=None, xem=False, tsp=None):
        tsp = tsp or doc_tsp(); tsp["danh"] = False; super().__init__(dk, cs, ten_nguon, su_kien, xem, tsp); self.do = DoLuot(self)

    def xu_ly(self, s, kieu_bong=None, o_do=(), mau=None):
        tiep = super().xu_ly(s, kieu_bong, o_do, mau)
        try: self.do.nhip(s, self.q, o_do)
        except Exception as e:
            in_log(f"  [đo] LỖI {e!r}: trả phím cho não"); self.sk("do_luot_loi", loi=repr(e))
            try: self.do._tra(s["t"])
            except Exception: self.dk.thu = False
        if not tiep and self.dk.p: self.do._huong(None)
        return tiep


if __name__ == "__main__":
    pid = int(sys.argv[1]); so = int(sys.argv[2]) if len(sys.argv) > 2 else 1; may = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    if len(sys.argv) > 4 and sys.argv[4] != "-": DoLuot.ke = [(a.split(":")[0], *map(float, a.split(":")[1:])) for a in sys.argv[4].split(",")]
    level = sys.argv[5] if len(sys.argv) > 5 else "rat_de"
    a = argparse.Namespace(choi=pid, so=so, giu_phong=False, cua_so=False, dung_khi_bam=False, nhan_vat="sieu_lucy,sieu_thien_su")
    try: ma = vong_pro.choi_that(a, lop=VongDo, so_may=may, level=level, duoi="_luot", mo_xe=False)
    finally:
        in_log(f"[đo] xong {DoLuot.vt} / {len(DoLuot.ke)} lượt")
        for e in DoLuot.kq: print("   ", e["kieu"], e["so"], "toc", e["toc"], "bam", e["bam"], *(("bom vao o lech", e["lech_o"]) if e["kieu"] == "dat" else ("luc_no", e["luc_no"], "no_sau", e["no_sau"], "DINH" if e["dinh"] else "khong", e["dinh"] or "")), flush=True)
    sys.exit(ma)
