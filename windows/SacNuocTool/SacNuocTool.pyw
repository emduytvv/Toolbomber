"""Bảng điều khiển BOT 800 / BOT 2000 cho game "Sặc Nước Online" trên Windows (thay app SwiftUI của bản Mac).

Mở: bấm đúp SacNuocTool.bat (hoặc: pythonw SacNuocTool.pyw [--on])
  --on : mở là bật luôn (dùng kiểu treo + các tab "Phát" của lần trước)
Một công tắc: BẬT = treo các tab bật "Phát" theo kiểu đang chọn; TẮT = dừng hết, nhả phím, trả chuột, mở khoá cửa sổ game.
"""
import json, os, queue, re, subprocess, sys, threading, time
import tkinter as tk
from tkinter import ttk

GOC = os.path.dirname(os.path.abspath(__file__))
SNAC = os.path.join(GOC, "SacNuocAutoClick")
TREO = os.path.join(GOC, "BomberTool", "treo")
B2K = os.path.join(GOC, "BomberTool", "bot2000")
sys.path.insert(0, SNAC)
import win_game as W   # noqa: E402

PY = sys.executable.replace("pythonw.exe", "python.exe")
TAIKHOAN = os.path.join(TREO, "tai_khoan.json")
TRANGTHAI = os.path.join(TREO, "trang_thai.json")
NHAT_KY = os.path.join(GOC, "nhat_ky.log")              # nhật ký ra file (18/12/2026): lỗi thì gửi bằng GOM_LOI.bat
CAIDAT = os.path.join(GOC, "cai_dat.json")          # kiểu treo, tab Phát, thống kê vàng (chỉ trên máy này)
NO_WIN = 0x08000000
VANG_TRAN = {"BOT 800": 800, "BOT 2000": 2000}       # vàng mỗi trận thắng (BOTS.md; đo lại trên Windows: +800/trận BOT 800)

DIEU_KIEN = {
    "BOT 800": [
        ("Nhân vật", "Thiên Sứ (người dùng chốt 18/12/2026: nick nào cũng có)"),
        ("Chế độ / map", "Đấu trường, 1 máy level Bình thường, map Đấu loại 2 (tool tự tạo phòng, thêm máy, chọn map)"),
        ("Nhân vật (kiểm)", "Thiên Sứ: tool tự kiểm ở phòng chờ, chưa đúng thì tự chọn (lần đầu tự học mẫu tên); không chọn được thì bỏ tab đó"),
        ("Phòng kẹt", "bấm F5 mà vẫn ở phòng chờ (thiếu máy / sai map) thì tool tự sửa phòng; 3 lần liền không được thì thôi treo tab đó"),
        ("Ô vật phẩm", "1 Khoan, 2 Lò xo, 3 Đinh bẫy, 5 Nhân sâm + Khiên tự động ở một ô góc (khiên bị động) (tool tự xếp)"),
        ("Đồ", "lúc bật và mỗi 30 phút: món < 1000 thì mua 2 × 999 bằng vàng; thiếu vàng thì mua được món nào mua món đó"),
        ("Phím trong game", "mặc định: Space, số phụ 1–5, S / W"),
        ("Một vòng", "khoảng 11 s / trận (thắng ~5,8 s + tạo phòng ~5 s)"),
    ],
    "BOT 2000": [
        ("Nhân vật", "Thiên Sứ (tool tự chọn ở phòng chờ)"),
        ("Chế độ / map", "Đấu trường, 1 máy level Cực khó, map Sự kiện 2 (tool tự làm)"),
        ("Ô vật phẩm", "1 Bóng điều khiển, 2 Đinh, 3 Khiên tự động đôi, 4 Khiên tự động, 5 Khiên, 6 Khiên Plus (tool tự xếp)"),
        ("Đồ", "lúc bật: món < 500 thì mua 1 × 999 bằng vàng"),
        ("Một trận", "thắng khoảng 30–35 s; 6 lần nổ chưa thắng thì bỏ trận, tạo phòng lại"),
    ],
}
CHUNG = [("Cửa sổ game", "800×600 (tool tự đặt chế độ tương thích DPI cho BoomViet.exe), không cần để trên cùng; bị thu nhỏ thì tool tự mở lại"),
         ("Lúc bot chạy", "cửa sổ game bị khoá với chuột / bàn phím thật (để khỏi chen vào cú bấm của tool); TẮT là mở lại")]


def doc_json(f, mac_dinh):
    try:
        with open(f, encoding="utf-8-sig") as h: return json.load(h)   # -sig: chịu được file sửa tay có BOM
    except Exception: return mac_dinh


def ghi_json(f, d):
    tmp = f + ".tmp"
    with open(tmp, "w", encoding="utf-8") as h: json.dump(d, h, ensure_ascii=False, indent=1)
    os.replace(tmp, f)


def so(n): return f"{n:,}".replace(",", ".")


class App:
    def __init__(self, root, bat_ngay=False):
        self.root = root
        root.title("Sặc Nước Tool (Windows) - BOT 800 / BOT 2000")
        root.geometry("800x820")
        self.q = queue.Queue()
        self.procs = []            # (Popen, nhãn)
        self.chay = False
        self.lan_bat = 0
        cd = doc_json(CAIDAT, {})
        self.kieu = tk.StringVar(value=cd.get("kieu", "BOT 800"))
        self.phat = set(cd.get("phat_tk", []))           # tài khoản (viết thường) bật Phát
        self.phat_pid = set()                              # tab chưa gắn nick bật Phát (theo PID, chỉ trong phiên)
        self.vang = cd.get("vang", {})                     # tk -> {"co": vàng thật, "sau": vàng thắng thêm từ lần đọc, "tong", "thang", "giay"}
        self.dem_tu = {}                                   # tk -> thời điểm bắt đầu treo (tính vàng/giờ)
        self.nicks = doc_json(TAIKHOAN, [])
        self.games = []
        self._ve()
        self.lam_moi()
        root.after(200, self.doc_log)
        root.protocol("WM_DELETE_WINDOW", self.dong)
        self.kiem_dpi()
        if bat_ngay: root.after(1500, lambda: self.cong_tac.set(True) or self.bat_tat())

    # ---------- giao diện ----------
    def _ve(self):
        r = self.root
        f = ttk.Frame(r, padding=10); f.pack(fill="x")
        self.cong_tac = tk.BooleanVar(value=False)
        self.nut = tk.Button(f, text="BẬT TOOL", font=("Segoe UI", 16, "bold"), width=14, bg="#d9d9d9",
                             command=lambda: (self.cong_tac.set(not self.cong_tac.get()), self.bat_tat()))
        self.nut.pack(side="left")
        k = ttk.Frame(f); k.pack(side="left", padx=20)
        ttk.Label(k, text="Kiểu treo:").pack(anchor="w")
        for t in ("BOT 800", "BOT 2000"):
            ttk.Radiobutton(k, text=t, value=t, variable=self.kieu, command=self.doi_kieu).pack(anchor="w")
        ttk.Button(f, text="Điều kiện treo", command=self.xem_dieu_kien).pack(side="right")

        # nick
        nf = ttk.LabelFrame(r, text="Nick & tab game", padding=8); nf.pack(fill="x", padx=10)
        self.khung_nick = ttk.Frame(nf); self.khung_nick.pack(fill="x")
        hb = ttk.Frame(nf); hb.pack(fill="x", pady=(6, 0))
        ttk.Button(hb, text="＋ Thêm nick", command=self.them_nick).pack(side="left")
        ttk.Button(hb, text="Mở thêm 1 tab game", command=self.mo_tab).pack(side="left", padx=6)
        ttk.Button(hb, text="Chọn file game", command=self.chon_file_game).pack(side="left")
        ttk.Button(hb, text="Đặt lại vàng", command=self.dat_lai_vang).pack(side="right")
        self.khung_tab = ttk.Frame(nf); self.khung_tab.pack(fill="x", pady=(6, 0))

        lf = ttk.LabelFrame(r, text="Nhật ký", padding=4); lf.pack(fill="both", expand=True, padx=10, pady=8)
        self.log = tk.Text(lf, height=18, font=("Consolas", 9), wrap="none")
        sb = ttk.Scrollbar(lf, command=self.log.yview); self.log.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y"); self.log.pack(fill="both", expand=True)

    def ghi(self, s):
        self.log.insert("end", s.rstrip() + "\n")
        n = int(self.log.index("end-1c").split(".")[0])
        if n > 3000: self.log.delete("1.0", f"{n - 3000}.0")
        self.log.see("end")
        try:   # ghi thêm ra file; quá 3 MB thì đổi thành nhat_ky_cu.log
            if os.path.exists(NHAT_KY) and os.path.getsize(NHAT_KY) > 3_000_000: os.replace(NHAT_KY, NHAT_KY[:-4] + "_cu.log")
            with open(NHAT_KY, "a", encoding="utf-8") as h:
                h.write((s if s[:2].isdigit() and s[2:3] == ":" else time.strftime("%H:%M:%S ") + s).rstrip() + "\n")
        except Exception: pass

    def xem_dieu_kien(self):
        w = tk.Toplevel(self.root); w.title("Điều kiện treo " + self.kieu.get())
        t = tk.Text(w, width=90, height=16, wrap="word", font=("Segoe UI", 10)); t.pack(padx=8, pady=8)
        for a, b in DIEU_KIEN[self.kieu.get()] + CHUNG: t.insert("end", f"• {a}: {b}\n")
        t.configure(state="disabled")

    # ---------- nick / tab ----------
    def trang_thai(self): return doc_json(TRANGTHAI, {})

    def pid_cua(self, tk_, tt, pids):
        v = tt.get(tk_.lower(), {})
        return v.get("pid") if v.get("trang_thai") == "da_dang_nhap" and v.get("pid") in pids else None

    def lam_moi(self):
        try: self.games = W.ds_game()
        except Exception: self.games = []
        try: self.kiem_dpi()
        except Exception as e: self.ghi(f"kiểm cỡ game lỗi: {e}")
        self._ve_nick()
        self.root.after(2000, self.lam_moi)

    def _ve_nick(self):
        if getattr(self, "_dang_sua", False): return     # đang gõ trong ô: không vẽ lại
        for c in self.khung_nick.winfo_children(): c.destroy()
        for c in self.khung_tab.winfo_children(): c.destroy()
        tt = self.trang_thai(); pids = {p for p, _, _ in self.games}; gan = set()
        for i, n in enumerate(self.nicks):
            k = n.get("tai_khoan", ""); pid = self.pid_cua(k, tt, pids)
            if pid: gan.add(pid)
            row = ttk.Frame(self.khung_nick); row.pack(fill="x", pady=2)
            ttk.Label(row, text=f"{i + 1}. {k or '(trống)'}", width=14).pack(side="left")
            v = tt.get(k.lower(), {})
            st = (f"● đã đăng nhập · tab {pid}" if pid else
                  "… đang đăng nhập" if v.get("trang_thai") == "dang_dang_nhap" else
                  f"✖ {v.get('loi')}" if v.get("trang_thai") == "loi" else "chưa mở")
            ttk.Label(row, text=st[:30], foreground="green" if pid else "gray", width=24).pack(side="left")
            var = tk.BooleanVar(value=k.lower() in self.phat)
            ttk.Checkbutton(row, text="Phát", variable=var,
                            command=lambda k=k, var=var: self.doi_phat_tk(k, var.get())).pack(side="left")
            if pid: ttk.Button(row, text="Xem", width=5, command=lambda h=self._hwnd(pid): self.xem(h)).pack(side="left", padx=2)
            ttk.Button(row, text="Đăng nhập lại" if pid else "Đăng nhập", command=lambda n=n: self.dang_nhap(n)).pack(side="left", padx=2)
            ttk.Button(row, text="Sửa", width=5, command=lambda i=i: self.sua_nick(i)).pack(side="left")
            t = self.vang.get(k.lower())
            if t:
                gio = max(t.get("giay", 0), 1) / 3600
                co = (t.get("co") or 0) + t.get("sau", 0)
                txt = (f"   💰 {so(co) if t.get('co') is not None else '?'} vàng · Tổng +{so(t.get('tong', 0))} · "
                       f"{t.get('thang', 0)} thắng · {so(int(t.get('tong', 0) / gio)) if t.get('giay', 0) >= 60 else '—'} vàng/h")
                ttk.Label(self.khung_nick, text=txt, foreground="#555").pack(anchor="w")
        tu_do = [(p, h, t) for p, h, t in self.games if p not in gan]
        if tu_do: ttk.Label(self.khung_tab, text="Tab chưa gắn nick:").pack(anchor="w")
        for p, h, t in tu_do:
            row = ttk.Frame(self.khung_tab); row.pack(fill="x")
            cw, ch = W._client(h)
            ttk.Label(row, text=f"tab {p} ({cw}×{ch}{', thu nhỏ' if W.thu_nho(h) else ''})", width=30).pack(side="left")
            var = tk.BooleanVar(value=p in self.phat_pid)
            ttk.Checkbutton(row, text="Phát", variable=var, command=lambda p=p, var=var: self.doi_phat_pid(p, var.get())).pack(side="left")
            ttk.Button(row, text="Xem", width=5, command=lambda h=h: self.xem(h)).pack(side="left", padx=2)
        if not self.games: ttk.Label(self.khung_tab, text="Chưa mở game nào (bấm Đăng nhập ở một nick, hoặc Mở thêm 1 tab game)", foreground="gray").pack(anchor="w")

    def _hwnd(self, pid): return next((h for p, h, _ in self.games if p == pid), None)

    def xem(self, h):
        if h: W.bo_thu_nho(h); W.user32.SetForegroundWindow(h)

    def doi_phat_tk(self, k, on):
        (self.phat.add if on else self.phat.discard)(k.lower()); self.luu()

    def doi_phat_pid(self, p, on): (self.phat_pid.add if on else self.phat_pid.discard)(p)

    def them_nick(self): self.sua_nick(None)

    def sua_nick(self, i):
        n = self.nicks[i] if i is not None else {"tai_khoan": "", "mat_khau": "", "kenh": 6}
        w = tk.Toplevel(self.root); w.title("Nick"); w.grab_set(); self._dang_sua = True
        vs = {}
        for r, (nhan, key, an) in enumerate((("Tài khoản", "tai_khoan", False), ("Mật khẩu", "mat_khau", True), ("Kênh (1-6)", "kenh", False))):
            ttk.Label(w, text=nhan).grid(row=r, column=0, sticky="w", padx=6, pady=4)
            vs[key] = tk.StringVar(value=str(n.get(key, "")))
            ttk.Entry(w, textvariable=vs[key], show="•" if an else "", width=28).grid(row=r, column=1, padx=6)

        def luu():
            tk_ = vs["tai_khoan"].get().strip()
            if tk_:
                moi = {"ten": tk_, "tai_khoan": tk_, "mat_khau": vs["mat_khau"].get(), "kenh": int(vs["kenh"].get() or 6)}
                if i is None: self.nicks.append(moi)
                else: self.nicks[i] = moi
                ghi_json(TAIKHOAN, self.nicks)
            dong()

        def xoa():
            if i is not None: del self.nicks[i]; ghi_json(TAIKHOAN, self.nicks)
            dong()

        def dong(): self._dang_sua = False; w.destroy(); self._ve_nick()
        b = ttk.Frame(w); b.grid(row=3, column=0, columnspan=2, pady=6)
        ttk.Button(b, text="Lưu", command=luu).pack(side="left", padx=4)
        if i is not None: ttk.Button(b, text="Xoá nick", command=xoa).pack(side="left", padx=4)
        ttk.Button(b, text="Huỷ", command=dong).pack(side="left", padx=4)
        w.protocol("WM_DELETE_WINDOW", dong)

    # ---------- tiến trình ----------
    def chay_py(self, args, nhan, khi_xong=None, cwd=None):
        p = subprocess.Popen([PY, "-I", "-X", "utf8", *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                             encoding="utf-8", errors="replace", bufsize=1, creationflags=NO_WIN, cwd=cwd or GOC)
        self.procs.append((p, nhan))

        def doc():
            for line in p.stdout:
                if "WARN" in line and "imread" in line: continue
                self.q.put((nhan, line))
            p.wait(); self.q.put((nhan, None))
            if khi_xong: self.root.after(0, lambda: khi_xong(p.returncode))
        threading.Thread(target=doc, daemon=True).start()
        return p

    def doc_log(self):
        try:
            while True:
                nhan, line = self.q.get_nowait()
                if line is None: continue
                self.ghi(f"{nhan} {line}" if nhan else line)
                self.theo_doi(nhan, line)
        except queue.Empty: pass
        for k, t0 in list(self.dem_tu.items()):   # cộng giờ treo
            v = self.vang.setdefault(k, {}); v["giay"] = v.get("giay", 0) + (time.time() - t0); self.dem_tu[k] = time.time()
        self.root.after(300, self.doc_log)

    def ten_pid(self, pid):
        tt = self.trang_thai()
        return next((k for k, v in tt.items() if v.get("pid") == pid and v.get("trang_thai") == "da_dang_nhap"), f"tab {pid}")

    def theo_doi(self, nhan, s):
        """Đếm trận thắng / đọc vàng thật từ nhật ký."""
        k = nhan.strip("[]") if nhan else None
        m = re.search(r"PID (\d+): THẮNG", s)          # BOT 800 (macro.py chung mọi tab)
        if m: k = self.ten_pid(int(m.group(1)))
        thang = bool(m) or ("trận" in s and ": THẮNG" in s and k)
        if thang and k:
            v = self.vang.setdefault(k.lower(), {}); g = VANG_TRAN.get(self.kieu.get(), 0)
            v["thang"] = v.get("thang", 0) + 1; v["tong"] = v.get("tong", 0) + g; v["sau"] = v.get("sau", 0) + g
            self.luu()
        m = re.search(r"\[mua đồ\] vàng: ([\d,]+)", s)
        if m and k:
            v = self.vang.setdefault(k.lower(), {}); v["co"] = int(m.group(1).replace(",", "")); v["sau"] = 0; self.luu()

    def bat_tat(self):
        if self.cong_tac.get(): self.bat()
        else: self.tat()

    def tab_phat(self):
        tt = self.trang_thai(); pids = {p for p, _, _ in self.games}
        ds = [p for p in (self.pid_cua(n.get("tai_khoan", ""), tt, pids) for n in self.nicks if n.get("tai_khoan", "").lower() in self.phat) if p]
        return ds + [p for p in self.phat_pid if p in pids and p not in ds]

    def bat(self):
        self.games = W.ds_game()
        pids = self.tab_phat()
        if not pids:
            self.ghi("chưa có tab nào bật \"Phát\" (đăng nhập nick rồi tick Phát)"); self.cong_tac.set(False); return
        self.chay = True; self.lan_bat += 1; lan = self.lan_bat
        self.nut.configure(text="ĐANG CHẠY", bg="#7ed957")
        kieu = self.kieu.get()
        for p in pids: self.dem_tu[self.ten_pid(p).lower()] = time.time()
        if kieu == "BOT 2000":
            for p in pids:
                self.ghi(f"bật BOT 2000: {self.ten_pid(p)}")
                self.chay_py([os.path.join(B2K, "bot2000.py"), str(p)], f"[{self.ten_pid(p)}]", cwd=B2K)
            return
        # BOT 800: chuẩn bị từng tab (về màn quen, chọn Đấu loại 2, mua đồ, xếp ô), xong hết mới phát macro
        self.ghi(f"BOT 800: chuẩn bị {len(pids)} tab (mua đồ thiếu, xếp ô, chọn Đấu loại 2)")
        con = {"n": len(pids)}; ok = []

        def xong(p, rc):
            if lan != self.lan_bat or not self.chay: return
            if rc == 0: ok.append(p)
            else: self.ghi(f"[{self.ten_pid(p)}] chưa chuẩn bị xong: bỏ tab này khỏi BOT 800")
            con["n"] -= 1
            if con["n"] == 0:
                if not ok: self.ghi("không còn tab nào treo được"); self.cong_tac.set(False); self.tat(); return
                self.ghi("bật BOT 800: " + ", ".join(self.ten_pid(p) for p in ok))
                self.chay_py([os.path.join(SNAC, "macro.py"), "play", os.path.join(SNAC, "bot800.json"), "0", "80", "3",
                              *map(str, ok), "--spawn", "--taophong"], "", cwd=SNAC)
        for p in pids:
            self.chay_py([os.path.join(TREO, "chuan_bi.py"), str(p), "bot800"], f"[{self.ten_pid(p)}]",
                         khi_xong=lambda rc, p=p: xong(p, rc), cwd=TREO)

    def tat(self):
        self.chay = False; self.lan_bat += 1
        for p, _ in self.procs:
            if p.poll() is None:
                subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True, creationflags=NO_WIN)
        self.procs = []
        for pid, h, _ in W.ds_game():     # nhả phím đang giữ, trả chuột thật, mở khoá cửa sổ game
            try: W.nha_phim_het(h); W.tha_pid(pid)
            except Exception as e: self.ghi(f"tab {pid}: trả chuột lỗi {e}")
        self.dem_tu.clear(); self.luu()
        self.nut.configure(text="BẬT TOOL", bg="#d9d9d9")
        self.ghi("đã tắt hết")

    def doi_kieu(self):
        self.luu()
        if self.chay: self.ghi(f"đổi sang {self.kieu.get()}: chạy lại"); self.tat(); self.cong_tac.set(True); self.bat()

    def dang_nhap(self, n):
        k = n.get("tai_khoan", "")
        if not k: return
        tt = self.trang_thai(); pids = {p for p, _, _ in self.games}
        gan = {self.pid_cua(x.get("tai_khoan", ""), tt, pids) for x in self.nicks}
        tu_do = [p for p, _, _ in self.games if p not in gan]
        cu = self.pid_cua(k, tt, pids)
        if cu: muc = str(cu)                         # đăng nhập lại trên chính tab của nick
        elif tu_do: muc = ",".join(map(str, tu_do))  # tab trống đang ở màn đăng nhập
        else: muc = "moi"                            # mở tab game mới
        self.ghi(f"đăng nhập {k} ({'tab mới' if muc == 'moi' else 'tab ' + muc})")

        def xong(rc):
            if rc == 1 and muc != "moi" and not cu:   # không tab trống nào ở màn đăng nhập -> mở tab mới
                self.chay_py([os.path.join(TREO, "dang_nhap.py"), "moi", k], f"[{k}]", cwd=TREO)
        self.chay_py([os.path.join(TREO, "dang_nhap.py"), muc, k], f"[{k}]", khi_xong=xong, cwd=TREO)

    def mo_tab(self):
        """Mở thêm 1 bản game. Xoá trắng phiên đăng nhập đã lưu trước (như dang_nhap.py): không thì bản mới tự vào lại
        nick cũ và đá tab đang treo nick đó ra màn đăng nhập (thử 16/12/2026)."""
        exe = self.duong_dan_game()
        ses = os.path.join(os.environ.get("APPDATA", ""), "BoomViet", "session.txt")
        if os.path.exists(ses): open(ses, "w").close()
        self.ghi(f"mở tab game: {exe}")
        subprocess.Popen([exe], cwd=os.path.dirname(exe))

    def duong_dan_game(self):
        f = W.duong_dan_game()
        if not f:
            self.ghi("không tìm thấy BoomViet.exe: bấm \"Chọn file game\" để chỉ chỗ cài game")
            return r"D:\BoomViet.exe"
        return f

    def chon_file_game(self):
        from tkinter import filedialog
        f = filedialog.askopenfilename(title="Chọn BoomViet.exe", filetypes=[("BoomViet.exe", "*.exe")])
        if not f: return
        f = os.path.normpath(f)
        with open(W._NHO_EXE, "w", encoding="utf-8") as h: h.write(f)
        self.ghi(f"đã nhớ file game: {f}"); self.kiem_dpi()

    def kiem_dpi(self):
        """Game phải vẽ 800x600 (mẫu ảnh đo ở cỡ này). Màn 125-150% thì đặt "DPI unaware" cho đúng file BoomViet.exe
        (khoá registry theo đường dẫn: máy khác / cài chỗ khác thì tự đặt lại). Gọi lúc mở bảng và mỗi lần làm mới."""
        exes = {W.exe_cua_pid(p) for p, _, _ in self.games} - {None}
        f = W.duong_dan_game()
        if f: exes.add(f)
        if not exes and not getattr(self, "_bao_khong_game", False):
            self._bao_khong_game = True
            self.ghi("chưa tìm thấy BoomViet.exe: mở game một lần, hoặc bấm \"Chọn file game\"")
        for exe in exes:
            if W.dat_dpi_800(exe): self.ghi(f"đã đặt chế độ 800×600 cho {exe}: TẮT game đó rồi mở lại")
        da_bao = getattr(self, "_da_bao_co", set())
        for p, h, _ in self.games:
            c = W._client(h)
            if c not in ((800, 600), (0, 0)) and p not in da_bao:
                da_bao.add(p)
                self.ghi(f"tab {p}: cửa sổ game {c[0]}×{c[1]}, cần 800×600 -> tắt game này rồi mở lại")
        self._da_bao_co = da_bao

    def dat_lai_vang(self): self.vang = {}; self.luu(); self._ve_nick(); self.ghi("đã đặt lại thống kê vàng")

    def luu(self):
        ghi_json(CAIDAT, {"kieu": self.kieu.get(), "phat_tk": sorted(self.phat), "vang": self.vang})

    def dong(self):
        if self.chay: self.tat()
        self.luu(); self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    App(root, bat_ngay="--on" in sys.argv)
    root.mainloop()
