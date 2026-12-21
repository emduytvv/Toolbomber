"""ĐÁNH 1 LÔ XEN KẼ bản CŨ / bản MỚI (người dùng chốt 20/12/2026 ~14:45: 6 trận, cũ / mới / cũ / mới / cũ / mới, cùng buổi, phòng khoá, 4 máy Cực khó).
Vòng 3 (soi Codex 20/12, tai_lieu/phan_tich/20261220_soi_ha_tang.md mục 1): MỘT trình điều khiển phòng cho cả hai bản.

    python nao_pro/danh_lo.py --cu d6f8b83 [--moi cay | COMMIT] [--so 6] [--ten lo8]          đánh thật (chạy rời qua do_dac/chay_roi.py)
    python nao_pro/danh_lo.py --cu d6f8b83 --thu-kho [--thu-xem FILE]                          THỬ KHÔ: không bấm gì; mã = mã của kiểm máy (khác 0 = chưa sẵn sàng)

Các bước (cha = tiến trình này):
 1. Giữ khoá "đang đánh" (flock, an_toan.giu_khoa_lo) TRƯỚC mọi việc; bận -> mã 10. Fd khoá truyền cho con: khoá còn tới khi cả cha lẫn con dừng.
 2. PID: đúng 1 game dùng command3.txt (hồ sơ cố định hlm36); cờ nhường quyền còn -> mã 7. Kiểm máy nao_pro/truoc_tran.py; không đạt -> mã 1.
 3. Xuất bản cũ (và mới nếu là commit) ra do_dac/ban_ghi/ban_lo/<commit>/ (git archive nao_pro + nao + mon), không đụng cây làm việc.
 4. Cha DỰNG + XÁC MINH phòng bằng code mới (dieu_phong: cổng kiểm nick / kênh / màn / cờ nhường trước MỖI cú bấm). Ghi mã phòng.
 5. Mỗi trận: con nao_pro/choi_lo.py --goc <bản> chỉ được chơi trong ĐÚNG phòng đó (xác minh lại: khoá, chủ, 4 máy Cực khó, không người lạ); mất phòng -> con thoát mã 8.
    Nhốt ≥2, có người lạ, thiếu bản ghi hoặc sai dấu -> dừng. Trận đầu lô KHÔNG SẠCH -> dừng lô (cả hai bản); trận sau không sạch -> bù đúng bản đó, tối đa danh_bu_toi_da cả lô; gục 2 trận liền -> dừng; con mã khác 0 -> dừng.
 6. Dọn (mọi đường thoát, kể cả SIGTERM ở bất kỳ bước nào): dừng con và CHỜ con, rồi rời ĐÚNG phòng của lô (đang trận thì chờ hết trận), XÁC NHẬN bằng bộ nhớ
    là ở sảnh + không hộp thoại. Không xác nhận được -> mã 9. Cổng khoá (đổi nick / kênh / người cầm game) -> không bấm gì, mã 7.
Mã thoát: 0 đủ trận sạch · 1 máy chưa sạch · 2 lỗi chuẩn bị · 3 dừng giữa lô · 7 cần người · 8 mất phòng · 9 dọn không xác nhận · 10 bận · 11 phòng có thể đang mở không khoá · 143 SIGTERM.
"""
import argparse, json, os, signal, subprocess, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__)); BA = os.path.abspath(os.path.join(D, "..")); KHO = os.path.abspath(os.path.join(BA, "..")); BG = os.path.join(BA, "do_dac", "ban_ghi")
sys.path.insert(0, D); sys.path.insert(0, os.path.join(BA, "cham"))
import an_toan, sach_mang, dieu_phong
PY = sys.executable
NAO = ("nao_pro", "nao", "mon")


def log(s): print(f"{time.strftime('%H:%M:%S')} [lô] {s}", flush=True)


def git(*a): return subprocess.run(["git", "-C", KHO, *a], capture_output=True, text=True, check=True).stdout.strip()


def dong_bang(ma):
    """commit -> thư mục gốc kho giả: <goc>/Bot_auto/{nao_pro,nao,mon} lấy từ commit, mọi thứ khác liên kết về kho thật. "cay" -> kho thật"""
    if ma in ("cay", "", None): return KHO, "cây làm việc"
    full = git("rev-parse", "--verify", ma + "^{commit}"); goc = os.path.join(BG, "ban_lo", full[:10]); xong = os.path.join(goc, ".xong")
    if not os.path.exists(xong) or open(xong).read().strip() != full:
        if os.path.isdir(goc): subprocess.run(["rm", "-rf", goc], check=True)      # dựng dở lần trước: dựng lại (thư mục do chính script này tạo)
        os.makedirs(os.path.join(goc, "Bot_auto"))
        for x in os.listdir(KHO):
            if x not in ("Bot_auto", ".git"): os.symlink(os.path.join(KHO, x), os.path.join(goc, x))
        for x in os.listdir(BA):
            if x not in NAO: os.symlink(os.path.join(BA, x), os.path.join(goc, "Bot_auto", x))
        a = subprocess.run(["git", "-C", KHO, "archive", full, *("Bot_auto/" + n for n in NAO)], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", goc], input=a, check=True)
        open(xong, "w").write(full + "\n")
    return goc, full[:10]


HAN_TRAN = 330
HAN_DUNG = 8


def kiem_ban_ghi(f, kq):
    """Đối chiếu độc lập KQ_TRAN sau khi đã kiểm được toàn bộ gzip."""
    nhot = 0
    truoc = xong = False
    for s, ev in sach_mang.doc(f):
        if ev is not None:
            if ev.get("sk") == "vao_tran" and (
                    ev.get("ban") != kq.get("ban") or ev.get("dau_nao") != kq.get("dau_nao")):
                return "khác dấu bản"
            continue
        if xong or s.get("man") != 4 or not s.get("nguoi"): continue
        xong = s["xong"]
        minh = [n for n in s["nguoi"] if n["minh"]]
        if (len(minh) != 1 or minh[0]["ten"] != an_toan.HO_SO["hlm36"]["ten"]
                or len(s["nguoi"]) != 5 or any(not n["minh"] and not (n["ma"] or "").startswith("N")
                                               for n in s["nguoi"])):
            return "sai nick, người lạ hoặc thiếu máy"
        nhot += bool(minh[0]["nhot"] and not truoc)
        truoc = minh[0]["nhot"]
        if nhot >= 2: return "bản ghi có ít nhất 2 nhốt"
    return None


class Lo:
    def __init__(self, a):
        self.a = a; self.con = None; self.dung = False; self.cong = None; self.fd = None
        signal.signal(signal.SIGTERM, self._sigterm)

    def _sigterm(self, *_):
        if self.cong:
            if self.dung or self.cong.don: self.cong.hong = "TERM khi đang dừng"
            self.cong.dung = True
        self.dung = True

    def cho_con(self, c):
        """Luôn có hạn chờ dù con im lặng hoặc giữ ống log mở."""
        het = time.monotonic() + HAN_TRAN
        da_bao = False
        while True:
            if not da_bao and (self.dung or self.cong.hong or an_toan.co_nhuong(self.a.pid)
                               or time.monotonic() >= het):
                if not self.dung:
                    self.cong.hong = self.cong.hong or "nhường quyền hoặc quá hạn chờ con"
                c.terminate()
                da_bao = True
                het = time.monotonic() + HAN_DUNG
            try:
                return c.wait(timeout=.2)
            except subprocess.TimeoutExpired:
                if da_bao and time.monotonic() >= het:
                    self.cong.hong = "con treo, không xác nhận được đã nhả phím"
                    c.kill()
                    return c.wait(timeout=3)

    def mot_tran(self, goc, ban, ma_phong):
        """1 trận bằng choi_lo.py với não ở `goc` -> (mã, kq dict | None)"""
        lenh = [PY, "-I", "-u", os.path.join(D, "choi_lo.py"), "--goc", goc, "--pid", str(self.a.pid), "--ma-phong", str(ma_phong), "--so", "1"]
        log(f"trận bản {ban}: choi_lo.py --goc {os.path.relpath(goc, KHO) if goc != KHO else '.'}")
        env = {**os.environ, "SACNUOC_KHOA_FD": str(self.fd)}
        self.con = subprocess.Popen(lenh, cwd=BA, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1, pass_fds=(self.fd,), env=env)
        c = self.con
        ket_qua = []
        def doc_log():
            with c.stdout:
                for l in c.stdout:
                    if l.startswith("KQ_TRAN "):
                        try: ket_qua.append(json.loads(l[8:]))
                        except ValueError: ket_qua.append(None)
                    print("    " + l, end="", flush=True)
        doc = threading.Thread(target=doc_log, daemon=True)
        doc.start()
        ma = self.cho_con(c)
        if ma == dieu_phong.MA_CAN_NGUOI: self.cong.hong = "con khoá cổng"
        doc.join(2)
        if doc.is_alive(): self.cong.hong = "chưa đọc xong log con"
        self.con = None
        return ma, ket_qua[0] if len(ket_qua) == 1 else None

    def chay(self):
        a = self.a; qt = sach_mang.quy_tac(); so_bu = qt["danh_lo"]["danh_bu_toi_da"]; hs = an_toan.HO_SO["hlm36"]
        if not a.thu_kho:
            self.fd = an_toan.giu_khoa_lo()
            if self.fd is None: log("BẬN: lô khác hoặc việc nặng đang giữ khoá 'đang đánh'. Không đánh"); return dieu_phong.MA_BAN
        try:
            return self._chay(a, qt, so_bu, hs)
        finally:
            if self.fd is not None: os.close(self.fd)

    def _chay(self, a, qt, so_bu, hs):
        if a.so <= 0: return 2
        pid, ly = an_toan.tim_pid(hs["lenh"], a.pid); log(ly)
        if pid is None: return dieu_phong.MA_CAN_NGUOI
        a.pid = pid
        if an_toan.co_nhuong(pid): log(f"cờ nhường quyền còn ({an_toan.co_nhuong(pid)}): không đánh. Người dùng trả quyền: python nao_pro/an_toan.py --tra-quyen {pid}"); return dieu_phong.MA_CAN_NGUOI
        try: goc_cu, ma_cu = dong_bang(a.cu); goc_moi, ma_moi = dong_bang(a.moi)
        except subprocess.CalledProcessError as e: log(f"không xuất được bản code: {e}"); return 2
        log(f"bản CŨ {ma_cu} ở {goc_cu}; bản MỚI {ma_moi} ở {goc_moi}")
        if a.thu_xem:
            for g, b in ((goc_cu, "cũ"), (goc_moi, "mới")):
                r = subprocess.run([PY, os.path.join(g, "Bot_auto", "nao_pro", "vong_pro.py"), "--xem", a.thu_xem], cwd=os.path.join(g, "Bot_auto"), capture_output=True, text=True, timeout=330)
                log(f"THỬ phát lại bản {b} (không gửi phím): mã {r.returncode}; dòng cuối: {(r.stdout.strip().splitlines() or ['(trống)'])[-1][:200]} {r.stderr.strip()[-300:]}")
        r = subprocess.run([PY, os.path.join(D, "truoc_tran.py"), "--pid", str(pid)], capture_output=True, text=True, timeout=90, pass_fds=(self.fd,) if self.fd is not None else (), env={**os.environ, **({"SACNUOC_KHOA_FD": str(self.fd)} if self.fd is not None else {})}); print(r.stdout, end="", flush=True)      # khoá do chính lô giữ: truoc_tran không coi là bận
        if a.thu_kho:
            log(f"THỬ KHÔ: thứ tự {((['moi', 'cu'] if a.dao else ['cu', 'moi']) * a.so)[:a.so]}; kiểm máy mã {r.returncode}. Không bấm gì"); return r.returncode
        if r.returncode != 0 and not a.bo_kiem_may: log("MÁY / GAME CHƯA SẴN SÀNG: không đánh. Báo người dùng các dòng KHÔNG ở trên"); return 1
        self.mo_bang()
        lo = {"ten": a.ten, "bat_dau": time.strftime("%Y-%m-%d %H:%M:%S"), "cu": ma_cu, "moi": ma_moi,
              "pid": pid, "tran": [], "bo_kiem_may": a.bo_kiem_may, "thu_xem": bool(a.thu_xem), "ma_ra": None}
        return self.danh(lo, {"cu": goc_cu, "moi": goc_moi}, so_bu)

    @staticmethod
    def mo_bang():
        """Mở cửa sổ theo dõi cạnh game (đã mở thì nó tự thoát). BANG_THEO_DOI=0 là không mở. Không mở được cũng đánh như thường."""
        if os.environ.get("BANG_THEO_DOI") == "0": return
        try: subprocess.Popen([PY, os.path.join(D, "bang_theo_doi.py")], cwd=BA, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        except OSError as e: log(f"không mở được bảng theo dõi: {e}")

    def danh(self, lo, goc, so_bu):
        self.cong = cong = dieu_phong.Cong(lo["pid"], "hlm36", log)
        ph = canh = None
        ma = 3
        try:
            if self.dung: raise SystemExit(143)
            canh = dieu_phong.CanhNguoi(cong.pid, cong)
            cong.co()
            ph = dieu_phong.tao_ph(cong)
            lo["ma_phong"] = dieu_phong.dung_phong(ph, cong, log)
            self.luu(lo)
            ma = self.lich(lo, goc, so_bu)
        except dieu_phong.CanNguoi as e:
            cong.hong = str(e)
            ma = dieu_phong.MA_CAN_NGUOI
        except dieu_phong.Hong as e: log(f"PHÒNG HỎNG: {e}")
        except SystemExit as e: ma = e.code if isinstance(e.code, int) else 143
        except KeyboardInterrupt: ma = 130
        except Exception as e: log(f"LỖI LÔ: {e!r}")
        finally:
            try: don = self.don(ph, cong)
            except Exception as e:
                log(f"LỖI DỌN: {e!r}")
                don = "hong"
            finally:
                if canh: canh.dung()
        if cong.hong:
            log(f"CẦN NGƯỜI CAN THIỆP: {cong.hong}")
            don = "can_nguoi"
        if don not in ("ok", "chua_dung"):
            ma = dieu_phong.MA_CAN_NGUOI if don == "can_nguoi" else dieu_phong.MA_DON_HONG
        elif self.dung: ma = 143
        if cong.phong_mo:
            cong.bao_phong_mo()
            lo["phong_co_the_mo"] = cong.phong_mo
            ma = dieu_phong.MA_PHONG_MO
        lo.update(xong=time.strftime("%Y-%m-%d %H:%M:%S"), don=don, ma_ra=ma, ma_phong=cong.phong_lo)
        self.luu(lo)
        s = [t for t in lo["tran"] if t["sach"]]
        log(f"HẾT LÔ: {len(lo['tran'])} trận đã đánh, sạch {len(s)} (cũ {sum(t['ban'] == 'cu' for t in s)}, mới {sum(t['ban'] == 'moi' for t in s)}); dọn: {don}, mã {ma}. Chấm: {PY} cham/bang_diem.py --lo {os.path.relpath(self.file_lo(), BA)}")
        return ma

    def lich(self, lo, goc, so_bu):
        a, cong = self.a, self.cong
        thu_tu = ((["moi", "cu"] if a.dao else ["cu", "moi"]) * a.so)[:a.so]
        k = bu = guc = 0
        lan_bu = False
        while k < len(thu_tu):
            cong.co()
            ban = thu_tu[k]
            t0 = os.getloadavg()[0]
            ma, kq = self.mot_tran(goc[ban], ban, lo["ma_phong"])
            if ma == dieu_phong.MA_CAN_NGUOI:
                cong.hong = "con đã khoá cổng (mã 7)"
            t1 = os.getloadavg()[0]
            if not isinstance(kq, dict): kq = {}
            ten = kq.get("file")
            f = os.path.join(BG, ten) if ten and os.path.basename(ten) == ten else None
            sm = sach_mang.mot(f) if not cong.hong and f and os.path.isfile(f) else None
            lo["tran"].append({**(kq or {}), "ban": ban, "dau_ban": (kq or {}).get("ban"), "commit": lo[ban], "ma": ma, "tai_dau": round(t0, 1), "tai_cuoi": round(t1, 1),
                               "sach": bool(sm and sm["sach"]), "mang": sm and {x: sm[x] for x in ("tre_p50", "tre_p95", "lech_p95", "im_goi", "dut_60")}, "danh_bu": lan_bu})
            self.luu(lo)
            if sm: log(f"trận {k + 1}/{len(thu_tu)} bản {ban}: mạng {sach_mang.chu(sm)}; tải máy {t0:.0f} -> {t1:.0f}")
            cong.co()
            if ma != 0:
                log(f"con trả mã {ma}: DỪNG LÔ")
                return ma if ma in (dieu_phong.MA_CAN_NGUOI, dieu_phong.MA_MAT_PHONG) else 3
            if not sm or not sm["du"]:
                log(f"bản ghi thiếu hoặc cụt ({f}): DỪNG LÔ")
                return 3
            if (kq.get("nguoi_that") != [] or type(kq.get("so_nhot")) is not int
                    or kq["so_nhot"] >= 2):
                log("người lạ, thiếu thông tin hoặc bị nhốt ≥ 2 lần: DỪNG LÔ")
                return 3
            if not sm["sach"] and len(lo["tran"]) == 1:
                log("TRẬN ĐẦU LÔ KHÔNG SẠCH: dừng lô, đợi máy / mạng ổn")
                return 3
            if not kq.get("ban") or kq.get("ma") != 0 or not kq.get("dau_nao"):
                log("thiếu kết quả hoặc sai dấu bản: DỪNG LÔ")
                return 3
            ly = kiem_ban_ghi(f, kq)
            if ly:
                log(f"{ly}: DỪNG LÔ")
                return 3
            guc = guc + 1 if kq["guc"] else 0
            if guc >= 2: log("gục 2 trận liền: DỪNG LÔ"); return 3
            if not sm["sach"]:
                bu += 1
                if bu > so_bu: log(f"đã đánh bù {so_bu} trận mà vẫn có trận không sạch: DỪNG LÔ, báo người dùng"); return 3
                log(f"trận không sạch: đánh bù bản {ban} (bù {bu}/{so_bu})"); lan_bu = True; continue
            k += 1; lan_bu = False
        return 0

    def don(self, ph, cong):
        c = self.con
        if c is not None:
            cong.hong = "chưa thu đủ kết quả con"
            self.cho_con(c)
        if cong.hong or an_toan.co_nhuong(cong.pid):
            log(f"KHÔNG dọn: {cong.hong or 'đã nhường quyền'}")
            return "can_nguoi"
        if ph is None:
            # Không gửi bất kỳ lệnh nào trước khi dựng được PhongDo.
            return "chua_dung"
        ok = dieu_phong.don(ph, cong, log, cong.phong_lo)
        return "ok" if ok else "hong"

    def file_lo(self): return os.path.join(BG, f"lo_{self.a.ten}.json")

    def luu(self, lo):
        f = self.file_lo()
        if not getattr(self, "_da_luu", False) and os.path.exists(f): self.a.ten += time.strftime("_%H%M%S"); f = self.file_lo(); log(f"tên lô đã có: ghi sang {f}")
        self._da_luu = True
        lo["ten"] = self.a.ten
        with open(f + ".tam", "w", encoding="utf-8") as g: json.dump(lo, g, ensure_ascii=False, indent=1)
        os.replace(f + ".tam", f)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cu", required=True, help="commit bản cũ (đóng băng)"); ap.add_argument("--moi", default="cay", help="'cay' = cây làm việc, hoặc commit"); ap.add_argument("--pid", type=int)
    ap.add_argument("--so", type=int, default=6); ap.add_argument("--ten", default=time.strftime("%Y%m%d_%H%M")); ap.add_argument("--thu-kho", action="store_true"); ap.add_argument("--dao", action="store_true", help="đảo thứ tự: bản MỚI đánh trước (lô bổ sung, cham/quy_tac.json)"); ap.add_argument("--thu-xem", help="bản ghi để thử phát lại cả 2 bản (không gửi phím)")
    ap.add_argument("--bo-kiem-may", action="store_true", help="đánh dù truoc_tran báo KHÔNG (chỉ khi người dùng đồng ý)"); a = ap.parse_args()
    sys.exit(Lo(a).chay())
