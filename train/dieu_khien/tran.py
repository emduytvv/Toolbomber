"""tran.py: ĐIỀU KHIỂN + GHI HÌNH trong 1 trận: chụp -> nao.NaoNe.buoc -> bấm phím (gửi thẳng vào PID game, không chiếm
bàn phím) -> ghi jpg ~7 khung/s + quyet_dinh.txt vào du_lieu/ghi/<giờ>_<tên>/. Hết trận (rời màn trận ~1,5 s) thì trả về."""
import os, re, json, time, traceback, threading, queue
from chung.json_an import dumps_an
import cv2
from chung import hang_so as hs   # thêm ../cap vào sys.path (phong)
from chung.hang_so import GHI, GHI_MOI, PHIEN_BAN
import phong
from nao.nao import NaoNe
from nao import phim_chet
M = phong.M

THONG_TIN_LO = {}   # chay.py gán trước khi chạy lô (vd. {"so_tran": 5, "lenh": "tap"}): ghi vào dòng đầu lenh.jsonl
_DEM_TRAN = {}      # tên nick -> số trận đã vào trong tiến trình này (stt trận trong lô)
PHIM_CHET = {}      # tên nick -> dict thông tin khi bộ dò (nao/phim_chet.py) kết luận "phím mũi tên chết" trong trận vừa rồi; tim.xu_ly_phim_chet lấy ra sau trận
_NGHI = {}          # tên nick -> số lần giữ vô ích còn "nghi" từ trận trước (trận sau ngưỡng giảm 1)
LOI_TOI_DA = 10     # số khung lỗi (Exception) tối đa trong 1 trận; quá thì thread né của nick dừng (ghi log)
MUI_TEN = (hs.LEN, hs.XUONG, hs.TRAI, hs.PHAI)


def kd_cua(v):
    """dòng JSON quyết định của khung (nao._ghi_khung) trong v.dong, hoặc None (mất dấu / Kính soi)"""
    kd = None
    for s in v.dong:
        if s.startswith("{") and '"toi"' in s and '"viec"' in s:
            try: kd = json.loads(s)
            except ValueError: pass
    return kd if kd is not None and kd.get("viec") != "kinh_soi" else None


def _env_cau_hinh():
    """các biến môi trường đang đặt mà chung/hang_so.py (và tool) đọc: để phát lại biết cấu hình lúc chạy"""
    ten = set()
    d = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # train/: công tắc nằm trong hang_so + tham số nhánh (di_o, kinh_soi, khai_cuoc)
    for f in ("chung/hang_so.py", "nao/di_o.py", "nao/kinh_soi.py", "nao/khai_cuoc.py", "nao/nao.py", "nao/phim_chet.py"):
        try: ten |= set(re.findall(r'(?:environ\.get|_cong\w*|_f)\("([A-Z_0-9]+)"', open(os.path.join(d, f), encoding="utf-8").read()))
        except OSError: pass
    ten |= {"SO_TRAN", "GHI_LENH", "THU_PHIM", "TU_DUY", "MO_LAI_KHO", "DOT2", "DOT2B"}
    return {k: os.environ[k] for k in sorted(ten) if k in os.environ}


class GhiLenh:
    """GHI LỆNH THẬT (GHI_LENH=0 tắt): mỗi vòng lặp 1 dòng JSON vào <thư mục trận>/lenh.jsonl, KỂ CẢ khung mất dấu / không chụp
    được / ngoài trận. Cho giả lập tầng 2 (gia_lap/THIET_KE.md): có phím thật + giờ thật để hiệu chỉnh.
    Mọi giờ là giây tính từ lúc ne() bắt đầu (perf_counter); "t" = giờ của não (từ lúc thấy trận), tv = lệch giữa 2 gốc giờ.
    Dòng đầu (loai=dau): bản, nick, lô, giờ đồng hồ, env. Dòng khung (loai=khung): tc0/tc1 = trước / sau khi chụp (giờ chụp ~ tc1),
    tb = não tính xong, tg0..tg1 = pha gửi phím (bấm 1 lần + giữ hướng + chờ), ky = [[giờ, mã phím, 1 xuống / 0 lên, h = giữ hướng |
    b = bấm 1 lần]], giu = phím hướng đang giữ SAU khung, huong = hướng não chọn, o = ô đứng, p = vị trí số thực, dich = ô kế /
    ô cuối của đường, ly_do = vì sao không giữ hướng (None nếu đang đi). Mã loai khác: anh_none, ngoai_tran, het."""
    def __init__(self, thu, t, ten, la_dh, t_goc, bat=True):
        self.bat, self.t, self.t_goc, self.n, self.giu, self.sk = bat, t, t_goc, 0, set(), []
        self.tv = None; self.dem = {"khung": 0, "mat_dau": 0, "anh_none": 0, "ngoai_tran": 0, "phim_xuong": 0}
        self.f = None; self._cu = {}
        if not bat: return
        self.f = open(os.path.join(thu, "lenh.jsonl"), "a")
        for ten_pt in ("giu", "nha"):   # bọc giu / nha của nick: ghi giờ THẬT từng lần gửi (doi_phim gọi 2 hàm này)
            self._cu[ten_pt] = (ten_pt in vars(t), getattr(t, ten_pt, None))
            if self._cu[ten_pt][1] is not None: setattr(t, ten_pt, self._boc(ten_pt, self._cu[ten_pt][1]))
        _DEM_TRAN[ten] = _DEM_TRAN.get(ten, 0) + 1
        self.viet({"loai": "dau", "v": PHIEN_BAN, "ten": ten, "la_dh": la_dh, "wall0": round(time.time(), 3), "gio": time.strftime("%H:%M:%S"),
                   "tran_stt": _DEM_TRAN[ten], "lo": dict(THONG_TIN_LO), "env": _env_cau_hinh(), "pid": getattr(t, "pid", None)})

    def ts(self): return round(time.perf_counter() - self.t_goc, 3)

    def _boc(self, ten_pt, ham):
        xuong = 1 if ten_pt == "giu" else 0
        def f(code, *a, **k):
            self.sk.append([self.ts(), code, xuong, "h"])
            (self.giu.add if xuong else self.giu.discard)(code)
            if xuong: self.dem["phim_xuong"] += 1
            return ham(code, *a, **k)
        return f

    def bam_phim(self, k, giu):
        """bấm 1 lần k, giữ giu giây (ghi giờ xuống / lên); tắt ghi thì chỉ chuyển cho nick"""
        if not self.bat: return self.t.bam_phim(k, giu)
        self.sk.append([self.ts(), k, 1, "b"]); self.dem["phim_xuong"] += 1
        try: return self.t.bam_phim(k, giu)
        finally: self.sk.append([self.ts(), k, 0, "b"])

    def viet(self, d):
        if self.f is None: return
        self.f.write(dumps_an(d, ensure_ascii=False) + "\n"); self.f.flush()

    def vao_tran(self, tv): self.tv = tv; self.viet({"loai": "vao", "ts": self.ts(), "tv": round(tv, 3)})

    def khung(self, loai, now, tc0, tc1, v=None, nao=None, tb=None, tg0=None):
        """ghi 1 vòng lặp. v / nao None (không chụp được, ngoài trận): chỉ giờ + phím"""
        if self.f is None: self.sk = []; return
        self.n += 1
        d = {"n": self.n, "loai": loai, "t": None if now is None else round(now, 3), "tc0": round(tc0 - self.t_goc, 3), "tc1": round(tc1 - self.t_goc, 3)}
        if loai in self.dem: self.dem[loai] += 1
        if v is not None:
            d["tb"] = round(tb - self.t_goc, 3); d["tg0"] = round(tg0 - self.t_goc, 3); d["tg1"] = self.ts()
            d["huong"] = v.huong; d["bam"] = [list(x) for x in v.bam]
            kd = None   # dòng JSON quyết định của khung (nao._ghi_khung / kính soi) trong v.dong
            for s in v.dong:
                if s.startswith("{") and '"toi"' in s and '"viec"' in s:
                    try: kd = json.loads(s)
                    except ValueError: pass
            ks = kd is not None and kd.get("viec") == "kinh_soi"
            d["viec"] = kd.get("viec") if kd else None
            if kd and not ks:
                p = kd["toi"]; du = kd.get("duong") or []
                d.update(p=p, o=[int(p[0]), int(p[1])], doan=kd.get("doan"), te=kd.get("te"), dich=du[0] if du else None, dich_cuoi=du[-1] if du else None)
                if kd.get("day"): d["day"] = kd["day"]   # ĐẨY THÙNG (DAY_THUNG): pha / thùng / hướng / tiến / màu thùng từng khung, cùng giờ chụp tc1 + phím thật để đo thùng dịch
            mat = kd is None
            if mat: self.dem["mat_dau"] += 1
            d["mat_dau"] = mat
            muc = getattr(nao, "muc", None)
            d["muc"] = [muc[0], list(muc[1])] if muc and muc[1] is not None and hasattr(muc[1], "__len__") else (muc[0] if muc else None)
            # lý do không giữ hướng (huong None)
            if v.huong is not None: ly = None
            elif ks: ly = "bang_v"
            elif mat: ly = "vua_bam" if v.bam and getattr(nao, "t_p", None) == now else "mat_dau"   # vua_bam = vừa bấm Kim (thấy mình, nao trả sớm); mất dấu (kể cả bấm mò) = mat_dau
            elif v.bam: ly = "bam_phim"
            elif not getattr(nao, "duong_cu", None): ly = "yen:" + str(d["viec"])
            else: ly = "tha_phim"   # có đường mà thả: căn tâm ô / đổi hướng ngược / khung đặt bóng
            d["ly_do"] = ly
            d["v"] = PHIEN_BAN
        d["ky"] = self.sk; d["giu"] = sorted(self.giu)
        self.sk = []
        self.viet(d)

    def dong(self):
        """cuối trận: dòng tổng, trả lại giu / nha cũ cho nick (nick còn dùng ở trận sau), đóng file"""
        if self.f is None: return
        self.viet({"loai": "het", "ts": self.ts(), "so_vong": self.n, "dem": self.dem, "giu": sorted(self.giu), "ky": self.sk})
        for ten_pt, (co_rieng, cu) in self._cu.items():
            if co_rieng: setattr(self.t, ten_pt, cu)
            elif ten_pt in vars(self.t): delattr(self.t, ten_pt)
        self.f.close(); self.f = None


class GhiAnh:
    """đợt 2b bước 1 (TACH_NICK): ghi ảnh (jpg / png) ở luồng riêng của từng nick, hàng đợi có giới hạn (ANH_HANG_DOI); đầy thì BỎ ảnh và đếm (anh_mat), không bao giờ làm chậm khung.
    bat=False: ghi ngay tại chỗ như tu5 (cv2.imwrite trong vòng lặp)."""
    def __init__(self, bat, dem):
        self.bat, self.dem = bat, dem; self.q = None; self.th = None
        dem.setdefault("anh_mat", 0); dem.setdefault("anh_ghi", 0)
        if bat:
            self.q = queue.Queue(maxsize=max(1, hs.ANH_HANG_DOI))
            self.th = threading.Thread(target=self._chay, daemon=True); self.th.start()

    def _chay(self):
        while True:
            x = self.q.get()
            if x is None: return
            try: cv2.imwrite(*x); self.dem["anh_ghi"] += 1
            except Exception: self.dem["anh_mat"] += 1

    def ghi(self, f, a, tham_so):
        if not self.bat: cv2.imwrite(f, a, tham_so); self.dem["anh_ghi"] += 1; return
        try: self.q.put_nowait((f, a, tham_so))
        except queue.Full: self.dem["anh_mat"] += 1

    def dong(self, cho_s=3.0):
        if not self.bat: return
        try: self.q.put(None, timeout=cho_s)
        except queue.Full: return
        self.th.join(cho_s)


def ne(t, ten, la_dh=True):
    thu = os.path.join(GHI, time.strftime("%Y%m%d_%H%M%S_") + ten + ("" if la_dh else "_boss")); os.makedirs(thu, exist_ok=True)
    fq = open(os.path.join(thu, "quyet_dinh.txt"), "a")
    nao = NaoNe(ten, la_dh)
    # THỬ PHÍM (đo giao diện trong trận, không phải né): THU_PHIM="4:9,7:9,10:59" = lúc (s) : mã phím; quanh mỗi lần bấm ghi PNG
    thu_phim = [(float(x.split(":")[0]), int(x.split(":")[1])) for x in os.environ.get("THU_PHIM", "").split(",") if ":" in x]
    da_thu = set()
    t0 = time.perf_counter(); t_ghi = -9; ngoai = 0; da_vao = False
    gl = GhiLenh(thu, t, ten, la_dh, t0, bat=hs.ghi_lenh_bat())   # t0 = gốc giờ (sau đó t0 dời khi thấy trận: gl.tv)
    ga = GhiAnh(hs.TACH_NICK, gl.dem)   # TACH_NICK: ghi ảnh ở luồng riêng (không làm chậm khung); tắt = ghi tại chỗ như tu5
    nghi_khung = hs.NGHI_KHUNG if hs.TACH_NICK else 0.02
    hs.log(f"[{ten}] {'Dark Hero' if la_dh else 'BOSS lạ'}: bắt đầu né (bản {PHIEN_BAN}), ghi vào {thu}")
    nick = getattr(t, "ten", ten)
    for k in MUI_TEN:   # đầu trận nhả cả 4 mũi tên (chỉ key-up, vô hại): xoá phím kẹt phía game / tool trận trước (16/12/2026, game nuốt mũi tên)
        try: t.nha(k)
        except Exception: pass
    pc = phim_chet.DoPhimChet(nick, _NGHI.get(nick, 0)) if hs.PHIM_CHET else None
    PHIM_CHET.pop(nick, None); n_loi = 0
    try:
      while True:   # vòng ngoài: Exception trong 1 khung chỉ ghi log traceback rồi đi tiếp (tối đa LOI_TOI_DA khung), không để thread chết im lặng (014719 HLM36)
        try:
          while True:
            tc0 = time.perf_counter(); a = t.chup(); tc1 = time.perf_counter(); now = tc1 - t0
            if a is None: gl.khung("anh_none", now, tc0, tc1); time.sleep(0.05); continue
            if not M.in_match(a):   # đầu trận Đấu trường màn tối: chưa từng thấy trong trận thì chờ (tối đa 12 s)
                ngoai += 1; gl.khung("ngoai_tran", now, tc0, tc1)
                if (da_vao and ngoai >= 15) or (not da_vao and now > 12):
                    hs.log(f"[{ten}] hết trận ({now:.0f}s)"); fq.write(f"{now:.2f} het\n"); break
                time.sleep(0.1); continue
            ngoai = 0
            if not da_vao: da_vao = True; t0 = time.perf_counter(); now = 0.0; gl.vao_tran(t0 - gl.t_goc)   # tính giờ từ lúc thấy trận
            v = nao.buoc(a, now); tb = time.perf_counter()
            for i, (tt, k) in enumerate(thu_phim):
                if tt - 0.4 <= now <= tt + 2.5: v.png = True
                if now >= tt and i not in da_thu:
                    da_thu.add(i); v.bam.append((k, 0.1)); v.log.append(f"THỬ PHÍM {k} ({now:.2f}s)")
            if now - t_ghi >= (0.05 if v.png and thu_phim else GHI_MOI):   # khung nguy hiểm (bóng >= 3, te < 1,5 s, khiên / Kim) ghi PNG: jpg q75 làm mất bóng giả (phân tích 15:02)
                if v.png: ga.ghi(os.path.join(thu, f"{now:07.2f}.png"), a, [cv2.IMWRITE_PNG_COMPRESSION, 1])
                else: ga.ghi(os.path.join(thu, f"{now:07.2f}.jpg"), a, [cv2.IMWRITE_JPEG_QUALITY, 75])
                t_ghi = now
            tg0 = time.perf_counter()   # bắt đầu pha gửi phím
            if v.huong is None: t.doi_phim(None)
            elif getattr(hs, "MOVE_LIEN", False) and any(k in MUI_TEN for k, _ in v.bam): t.doi_phim(v.huong)   # 17/12 chiều (luật 48): giữ phím (ép tường) TRƯỚC rồi mới xung mũi tên khác: nhả xung là về phím đang giữ, không lúc nào 0 phím
            for k, giu in v.bam:
                if k < 0: time.sleep(giu)   # mã âm = chờ (vd. giữa 2 lần bấm mũi tên trong bảng V)
                else: gl.bam_phim(k, giu)
            t.doi_phim(v.huong)
            gl.khung("khung", now, tc0, tc1, v, nao, tb, tg0)
            if pc is not None and pc.da is None:
                kd = kd_cua(v); gh = getattr(t, "_giu", None)
                info = pc.khung(now, kd["toi"] if kd else None, [gh] if gh is not None else [], phim_chet.o_trong_cua(nao), bool(getattr(nao, "da_nhot", False)),
                                bool(kd and kd.get("doan")), bool((kd or {}).get("day") and kd["day"].get("pha") == "giu"))
                if info is not None:
                    dong = phim_chet.mo_ta(nick, info); hs.log(dong); fq.write(f"# {now:.2f} {dong}\n"); gl.viet({"loai": "phim_chet", "ts": gl.ts(), **info}); PHIM_CHET[nick] = info
            for s in v.dong: fq.write(s + "\n")
            for s in v.log: hs.log(f"[{ten}] {s}"); fq.write(f"# {now:.2f} {s}\n")   # cham_diem đọc (Radar, Kim…)
            time.sleep(nghi_khung)
          break   # thoát vòng trong bình thường (hết trận)
        except Exception:
            n_loi += 1
            hs.log(f"[{ten}] LỖI trong thread né (khung lỗi thứ {n_loi}/{LOI_TOI_DA}, {time.perf_counter() - t0:.1f}s):\n{traceback.format_exc()}")
            try: fq.write(f"# {time.perf_counter() - t0:.2f} LỖI thread né: {traceback.format_exc().splitlines()[-1]}\n"); fq.flush()
            except Exception: pass
            if n_loi >= LOI_TOI_DA: hs.log(f"[{ten}] quá {LOI_TOI_DA} khung lỗi -> thread né dừng"); break
            try: t.doi_phim(None)
            except Exception: pass
            time.sleep(0.05)
    finally:
        if pc is not None:
            if pc.da is None and pc.nghi(): hs.log(f"[{nick}] nghi phím mũi tên chết: {pc.nghi()} lần giữ vô ích trong trận (chưa đủ kết luận; trận sau ngưỡng thấp hơn): " + "; ".join(m for _, m in pc.su_kien[-3:]))
            _NGHI[nick] = pc.nghi()
        t.doi_phim(None); ga.dong(); fq.close(); gl.dong()
