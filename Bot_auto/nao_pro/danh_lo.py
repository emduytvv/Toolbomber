"""ĐÁNH 1 LÔ XEN KẼ bản CŨ / bản MỚI (người dùng chốt 20/12/2026 ~14:45: 6 trận, cũ / mới / cũ / mới / cũ / mới, cùng buổi, phòng khoá, 4 máy Cực khó).
Vòng 2a (soi Codex 20/12, tai_lieu/phan_tich/20261220_soi_ha_tang.md mục 1): MỘT trình điều khiển phòng cho cả hai bản.

    python nao_pro/danh_lo.py --cu d6f8b83 [--moi cay | COMMIT] [--so 6] [--ten lo8]          đánh thật (chạy rời qua do_dac/chay_roi.py)
    python nao_pro/danh_lo.py --cu d6f8b83 --thu-kho [--thu-xem FILE]                          THỬ KHÔ: không bấm gì; mã = mã của kiểm máy (khác 0 = chưa sẵn sàng)

Các bước (cha = tiến trình này):
 1. Giữ khoá "đang đánh" (flock, an_toan.giu_khoa_lo) TRƯỚC mọi việc; bận -> mã 10. Fd khoá truyền cho con: khoá còn tới khi cả cha lẫn con dừng.
 2. PID: đúng 1 game dùng command3.txt (hồ sơ cố định hlm36); cờ nhường quyền còn -> mã 7. Kiểm máy nao_pro/truoc_tran.py; không đạt -> mã 1.
 3. Xuất bản cũ (và mới nếu là commit) ra do_dac/ban_ghi/ban_lo/<commit>/ (git archive nao_pro + nao + mon), không đụng cây làm việc.
 4. Cha DỰNG + XÁC MINH phòng bằng code mới (dieu_phong: cổng kiểm nick / kênh / màn / cờ nhường trước MỖI cú bấm). Ghi mã phòng.
 5. Mỗi trận: con nao_pro/choi_lo.py --goc <bản> chỉ được chơi trong ĐÚNG phòng đó (xác minh lại: khoá, chủ, 4 máy Cực khó, không người lạ); mất phòng -> con thoát mã 8.
    Cha: trận đầu lô KHÔNG SẠCH -> dừng lô (cả hai bản); trận sau không sạch -> bù đúng bản đó, tối đa danh_bu_toi_da cả lô; gục 2 trận liền -> dừng; con mã khác 0 -> dừng.
 6. Dọn (mọi đường thoát, kể cả SIGTERM ở bất kỳ bước nào): dừng con và CHỜ con, rồi rời ĐÚNG phòng của lô (đang trận thì chờ hết trận), XÁC NHẬN bằng bộ nhớ
    là ở sảnh + không hộp thoại. Không xác nhận được -> mã 9. Cổng khoá (đổi nick / kênh / người cầm game) -> không bấm gì, mã 7.
Mã thoát: 0 đủ trận sạch · 1 máy chưa sạch · 2 lỗi chuẩn bị · 3 dừng giữa lô · 7 cần người · 8 mất phòng · 9 dọn không xác nhận · 10 bận · 143 SIGTERM.
"""
import argparse, json, os, re, signal, subprocess, sys, time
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


class Lo:
    def __init__(self, a):
        self.a = a; self.con = None; self.dung = False; self.cong = None; self.fd = None
        signal.signal(signal.SIGTERM, self._sigterm)

    def _sigterm(self, *_):
        self.dung = True
        if self.cong: self.cong.dung = True                                    # cổng chặn mọi cú bấm dựng tiếp (dọn vẫn được)
        log("nhận SIGTERM: dừng êm (dừng con, rời phòng, xác nhận, nhả khoá)")
        if self.con and self.con.poll() is None: self.con.send_signal(signal.SIGTERM)

    def mot_tran(self, goc, ban, ma_phong):
        """1 trận bằng choi_lo.py với não ở `goc` -> (mã, kq dict | None)"""
        lenh = [PY, "-u", os.path.join(D, "choi_lo.py"), "--goc", goc, "--pid", str(self.a.pid), "--ma-phong", str(ma_phong), "--so", "1"]
        log(f"trận bản {ban}: choi_lo.py --goc {os.path.relpath(goc, KHO) if goc != KHO else '.'}")
        env = {**os.environ, "SACNUOC_KHOA_FD": str(self.fd)}
        self.con = subprocess.Popen(lenh, cwd=BA, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1, pass_fds=(self.fd,), env=env)
        if self.dung: self.con.send_signal(signal.SIGTERM)                     # TERM tới đúng lúc vừa khởi chạy
        kq = None
        for l in self.con.stdout:
            if l.startswith("KQ_TRAN "):
                try: kq = json.loads(l[8:])
                except ValueError: pass
            sys.stdout.write("    " + l); sys.stdout.flush()
        ma = self.con.wait(); self.con = None; return ma, kq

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
        pid, ly = an_toan.tim_pid(hs["lenh"], a.pid); log(ly)
        if pid is None: return dieu_phong.MA_CAN_NGUOI
        a.pid = pid
        if an_toan.co_nhuong(pid): log(f"cờ nhường quyền còn ({an_toan.co_nhuong(pid)}): không đánh. Người dùng trả quyền: python nao_pro/an_toan.py --tra-quyen {pid}"); return dieu_phong.MA_CAN_NGUOI
        try: goc_cu, ma_cu = dong_bang(a.cu); goc_moi, ma_moi = dong_bang(a.moi)
        except subprocess.CalledProcessError as e: log(f"không xuất được bản code: {e}"); return 2
        log(f"bản CŨ {ma_cu} ở {goc_cu}; bản MỚI {ma_moi} ở {goc_moi}")
        if a.thu_xem:
            for g, b in ((goc_cu, "cũ"), (goc_moi, "mới")):
                r = subprocess.run([PY, os.path.join(g, "Bot_auto", "nao_pro", "vong_pro.py"), "--xem", a.thu_xem], cwd=os.path.join(g, "Bot_auto"), capture_output=True, text=True)
                log(f"THỬ phát lại bản {b} (không gửi phím): mã {r.returncode}; dòng cuối: {(r.stdout.strip().splitlines() or ['(trống)'])[-1][:200]} {r.stderr.strip()[-300:]}")
        r = subprocess.run([PY, os.path.join(D, "truoc_tran.py"), "--pid", str(pid)], capture_output=True, text=True, env={**os.environ, **({"SACNUOC_KHOA_FD": str(self.fd)} if self.fd is not None else {})}); print(r.stdout, end="", flush=True)      # khoá do chính lô giữ: truoc_tran không coi là bận
        if a.thu_kho:
            log(f"THỬ KHÔ: thứ tự {(['cu', 'moi'] * a.so)[:a.so]}; kiểm máy mã {r.returncode}. Không bấm gì"); return r.returncode
        if r.returncode != 0 and not a.bo_kiem_may: log("MÁY / GAME CHƯA SẴN SÀNG: không đánh. Báo người dùng các dòng KHÔNG ở trên"); return 1
        thu_tu = (["cu", "moi"] * a.so)[:a.so]; k = 0; bu = 0; lan_bu = False; guc = 0; ph = None; ma_phong = None; canh = None; ma_ra = 3
        lo = {"ten": a.ten, "bat_dau": time.strftime("%Y-%m-%d %H:%M:%S"), "cu": ma_cu, "moi": ma_moi, "pid": pid, "tran": []}
        self.cong = cong = dieu_phong.Cong(pid, "hlm36", log)
        try:
            if self.dung: return 143
            canh = dieu_phong.CanhNguoi(pid); ph = dieu_phong.tao_ph(cong); ma_phong = dieu_phong.dung_phong(ph, cong, log); canh.dung(); canh = None; lo["ma_phong"] = ma_phong
            while k < len(thu_tu):
                if self.dung: return 143
                ban = thu_tu[k]; t0 = os.getloadavg()[0]; ma, kq = self.mot_tran(goc_cu if ban == "cu" else goc_moi, ban, ma_phong); t1 = os.getloadavg()[0]
                f = os.path.join(BG, kq["file"]) if kq and kq.get("file") else None; sm = sach_mang.mot(f) if f and os.path.exists(f) else None
                lo["tran"].append({**(kq or {}), "ban": ban, "commit": ma_cu if ban == "cu" else ma_moi, "ma": ma, "tai_dau": round(t0, 1), "tai_cuoi": round(t1, 1),
                                   "sach": bool(sm and sm["sach"]), "mang": sm and {x: sm[x] for x in ("tre_p50", "tre_p95", "lech_p95", "im_goi", "dut_60")}, "danh_bu": lan_bu})
                self.luu(lo)
                if sm: log(f"trận {k + 1}/{len(thu_tu)} bản {ban}: mạng {sach_mang.chu(sm)}; tải máy {t0:.0f} -> {t1:.0f}")
                if self.dung: return 143
                if ma != 0: log(f"con trả mã {ma}: DỪNG LÔ"); ma_ra = ma if ma in (dieu_phong.MA_CAN_NGUOI, dieu_phong.MA_MAT_PHONG) else 3; return ma_ra
                if sm is None: log(f"không có bản ghi trận ({f}): DỪNG LÔ"); return 3
                guc = guc + 1 if (kq or {}).get("guc") else 0
                if guc >= 2: log("gục 2 trận liền: DỪNG LÔ"); return 3
                if not sm["sach"]:
                    if len(lo["tran"]) == 1: log("TRẬN ĐẦU LÔ KHÔNG SẠCH: dừng lô, đợi máy / mạng ổn (báo người dùng)"); return 3
                    bu += 1
                    if bu > so_bu: log(f"đã đánh bù {so_bu} trận mà vẫn có trận không sạch: DỪNG LÔ, báo người dùng"); return 3
                    log(f"trận không sạch: đánh bù bản {ban} (bù {bu}/{so_bu})"); lan_bu = True; continue
                k += 1; lan_bu = False
            ma_ra = 0; return 0
        except dieu_phong.CanNguoi as e: log(f"CẦN NGƯỜI CAN THIỆP: {e}"); ma_ra = dieu_phong.MA_CAN_NGUOI; return ma_ra
        except dieu_phong.Hong as e: log(f"PHÒNG HỎNG: {e}"); ma_ra = 3; return 3
        except SystemExit as e: ma_ra = e.code if isinstance(e.code, int) else 143; return ma_ra
        finally:
            ma_don = self.don(ph, cong, ma_phong, canh)
            lo["xong"] = time.strftime("%Y-%m-%d %H:%M:%S"); lo["don"] = ma_don; self.luu(lo)
            s = [t for t in lo["tran"] if t["sach"]]
            log(f"HẾT LÔ: {len(lo['tran'])} trận đã đánh, sạch {len(s)} (cũ {sum(t['ban'] == 'cu' for t in s)}, mới {sum(t['ban'] == 'moi' for t in s)}); dọn: {ma_don}. Chấm: {PY} cham/bang_diem.py --lo {os.path.relpath(self.file_lo(), BA)}")
            if ma_don != "ok": sys.exit(dieu_phong.MA_CAN_NGUOI if ma_don == "can_nguoi" else dieu_phong.MA_DON_HONG)

    def don(self, ph, cong, ma_phong, canh):
        """dừng con + CHỜ con; rời đúng phòng của lô; xác nhận bằng bộ nhớ. -> 'ok' | 'can_nguoi' | 'hong'"""
        c = self.con
        if c is not None and c.poll() is None:
            c.send_signal(signal.SIGTERM)
            try: c.wait(240)                                                  # con đang trận: SIGTERM -> nhả phím, thoát ngay; trận trong game tự hết
            except subprocess.TimeoutExpired: c.kill(); c.wait()
        if canh: canh.dung()
        if ph is None:
            if cong is None or cong.hong: return "can_nguoi" if cong and cong.hong else "ok"
            x = an_toan.doc_sanh(cong.pid)                                     # chưa tạo được PhongDo: chỉ kiểm, không bấm
            return "ok" if x and x["man"] == 2 and x["hop"] == 0 else "hong"
        if cong.hong: log(f"KHÔNG dọn: {cong.hong}"); return "can_nguoi"
        canh = dieu_phong.CanhNguoi(cong.pid)
        try: ok = dieu_phong.don(ph, cong, log, ma_phong, mo_bang=True)
        finally: canh.dung()
        return "ok" if ok else ("can_nguoi" if cong.hong or an_toan.co_nhuong(cong.pid) else "hong")

    def file_lo(self): return os.path.join(BG, f"lo_{self.a.ten}.json")

    def luu(self, lo):
        f = self.file_lo()
        if not getattr(self, "_da_luu", False) and os.path.exists(f): self.a.ten += time.strftime("_%H%M%S"); f = self.file_lo(); log(f"tên lô đã có: ghi sang {f}")
        self._da_luu = True
        with open(f + ".tam", "w", encoding="utf-8") as g: json.dump(lo, g, ensure_ascii=False, indent=1)
        os.replace(f + ".tam", f)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cu", required=True, help="commit bản cũ (đóng băng)"); ap.add_argument("--moi", default="cay", help="'cay' = cây làm việc, hoặc commit"); ap.add_argument("--pid", type=int)
    ap.add_argument("--so", type=int, default=6); ap.add_argument("--ten", default=time.strftime("%Y%m%d_%H%M")); ap.add_argument("--thu-kho", action="store_true"); ap.add_argument("--thu-xem", help="bản ghi để thử phát lại cả 2 bản (không gửi phím)")
    ap.add_argument("--bo-kiem-may", action="store_true", help="đánh dù truoc_tran báo KHÔNG (chỉ khi người dùng đồng ý)"); a = ap.parse_args()
    sys.exit(Lo(a).chay())
