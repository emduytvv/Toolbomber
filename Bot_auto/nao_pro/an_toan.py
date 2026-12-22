"""AN TOÀN trước / sau khi đánh trận thật (hạ tầng, không phải não). CHỈ ĐỌC bộ nhớ game; không gửi phím / chuột.

    HO_SO["hlm36"]                   hồ sơ tập DUY NHẤT được phép: nick xHyo, tệp lệnh command3.txt, kênh free6 (không đổi được bằng tham số)
    tim_pid(lenh, pid=None) -> (PID | None, lời)   đúng MỘT game có AUTOCLICK_FILE=.../<lenh>; PID nhập tay phải trùng PID đó; 2 game cùng tệp lệnh -> None
    doc_sanh(pid) / doc_sanh_g(DocGame) -> {"ten", "kenh", "ten_kenh", "man", "hop"} | None
        ten      = tên nick trong bộ nhớ (0x7bce30, TOAN_BO.md)                                  HLM36 = xHyo
        kenh     = kênh đang vào (json 0x7bca40 {"name","tab","id"}; game 3.0.2, đo 22/12/2026; bản 3.0.1 là 0x7bca38, xem TOAN_BO.md mục 17)  Tự do · Kênh 6 = "free6"
        man      = màn (0x7bc3fc: 2 sảnh, 3 phòng, 4 trong trận, 1 chọn kênh, 0 đăng nhập)
        hop      = hộp thoại đang mở (0x7bc3f0: 0 không, 7 TẠO PHÒNG, 8 nhập số phòng, 11 CÀI ĐẶT, 24 hỏi thoát trận, 32 LỰA CHỌN)
    kiem_nick_kenh(pid, ten, kenh) -> (đúng?, lời)
    KHOÁ "ĐANG ĐÁNH" = khoá hệ điều hành (flock) trên tệp KHOA, tự nhả khi tiến trình giữ nó chết:
        lô / trận thật giữ khoá ĐỘC QUYỀN (giu_khoa_lo); việc nặng (do_dac/nang.sh qua do_dac/khoa_chung.py) giữ khoá CHIA SẺ -> hai bên không chạy chồng nhau.
        Cha truyền fd khoá cho con (biến SACNUOC_KHOA_FD + pass_fds): khoá còn tới khi cả cha lẫn con đều dừng.
    CỜ NHƯỜNG QUYỀN: tệp /tmp/sacnuoc_nhuong_<pid> chặn mọi tool lô gửi tiếp. Mặc định đưa game lên xem không đặt cờ.
        Hướng lạ vẫn còn sau khi bot nhả phím thì nhường. Gỡ khi người dùng trả quyền bằng python nao_pro/an_toan.py --tra-quyen PID
"""
import fcntl, json, os, struct, subprocess, sys, threading, time

D = os.path.dirname(os.path.abspath(__file__)); DO_DAC = os.path.join(D, "..", "do_dac")
KHOA = "/tmp/sacnuoc_dang_danh"
HO_SO = {"hlm36": {"ten": "xHyo", "lenh": "command3.txt", "kenh": "free6", "nick_tab": "hlm36"}}
TEN_MAN = {0: "màn đăng nhập", 1: "màn chọn kênh", 2: "sảnh", 3: "phòng chờ", 4: "TRONG TRẬN", 7: "quảng trường", 8: "giải trí"}
TEN_HOP = {0: "không", 7: "bảng TẠO PHÒNG", 8: "bảng nhập số phòng", 11: "menu CÀI ĐẶT", 24: "hộp hỏi thoát trận", 32: "bảng LỰA CHỌN"}


def _lenh_cua(p):
    """tệp lệnh AUTOCLICK_FILE của tiến trình p (chỉ đọc biến đó, không in dòng lệnh) | None. ps lỗi -> ngoại lệ"""
    r = subprocess.run(["ps", "eww", "-o", "command=", "-p", str(p)], capture_output=True, text=True, timeout=10)
    if r.returncode not in (0, 1): raise OSError(f"ps lỗi mã {r.returncode}")
    return next((x.split("=", 1)[1] for x in r.stdout.split() if x.startswith("AUTOCLICK_FILE=")), None)


def tim_pid(lenh="command3.txt", pid=None, cmd=None):
    """-> (PID, lời) khi có ĐÚNG MỘT game dùng tệp lệnh .../<lenh> và không game nào khác dùng chung tệp đó; sai -> (None, lý do)"""
    try:
        r = subprocess.run(["pgrep", "-f", "SacNuocOnline.app/Contents/MacOS"], capture_output=True, text=True, timeout=10)
        if r.returncode not in (0, 1): return None, f"pgrep lỗi mã {r.returncode}"
        ds = {int(p): _lenh_cua(p) for p in r.stdout.split()}
    except (OSError, subprocess.TimeoutExpired, ValueError) as e: return None, f"không liệt kê được game: {e}"
    dung = [p for p, f in ds.items() if f and f.endswith("/" + lenh)]
    if len(dung) != 1: return None, f"cần đúng 1 game dùng {lenh}, thấy {len(dung)} (PID {dung})"
    p = dung[0]; trung = [q for q, f in ds.items() if q != p and f and os.path.realpath(f) == os.path.realpath(ds[p])]
    if cmd is not None and os.path.realpath(ds[p]) != os.path.realpath(cmd):
        return None, "đường dẫn tệp lệnh không khớp PID"
    if trung: return None, f"PID {p} dùng chung tệp lệnh với PID {trung}: chuột có thể đi nhầm game"
    if pid is not None and int(pid) != p: return None, f"PID nhập tay {pid} không phải game dùng {lenh} (là {p})"
    return p, f"PID {p} là game duy nhất dùng {lenh}"


HAN_DOC = 3.0
SO_DOC = 2048


class _LuotDoc:
    """Một hạn chung cho màn, kênh, phòng, các nhánh và chuỗi ở heap."""
    def __init__(self, g, het):
        self.g = g
        self.het = het
        self.con = SO_DOC
        self.nut = set()
        self.sock = getattr(g, "s", None)

    def kiem(self):
        con = self.het - time.monotonic()
        if con <= 0: raise TimeoutError("quá hạn đọc phòng")
        if self.con < 0: raise ValueError("quá số lần đọc phòng")
        return con

    def doc_nhieu(self, ds):
        self.con -= len(ds)
        con = self.kiem()
        if self.sock is not None: self.sock.settimeout(con)
        ra = self.g.doc_nhieu(ds)
        self.kiem()
        if len(ra) != len(ds) or any(not b or len(b) != n for b, (_, n) in zip(ra, ds)):
            raise ValueError("thiếu byte khi đọc phòng")
        return ra

    def chu(self, b, o=0):
        if b[o + 23] & 128:
            p, n = struct.unpack_from("<2Q", b, o)
            if not n: return ""
            return self.doc_nhieu([(p, min(n, 256))])[0].decode("utf-8", "replace")
        return self.g._chu(b, o)


def _json(g, a, d=0):
    """Duyệt theo số nút, không dựa vào số tên khoá khác nhau."""
    if not isinstance(g, _LuotDoc): g = _LuotDoc(g, time.monotonic() + HAN_DOC)
    b = g.doc_nhieu([(a, 16)])[0]
    k = b[0]; v = struct.unpack_from("<Q", b, 8)[0]
    if k == 1 and d < 4:
        _, goc, n = struct.unpack("<3Q", g.doc_nhieu([(v, 24)])[0])
        out, cho = {}, [goc]
        # Một nút cần ít nhất hai lần đọc (nút và giá trị).
        if n > g.con // 2: raise ValueError("quá số nút trong đối tượng")
        while cho:
            p = cho.pop()
            if not p: continue
            if p in g.nut or len(out) >= n: raise ValueError("địa chỉ lặp hoặc thừa nút")
            g.nut.add(p)
            e = g.doc_nhieu([(p, 0x48)])[0]
            cho.extend(struct.unpack_from("<2Q", e, 0))
            ten = g.chu(e, 0x20)
            if ten in out: raise ValueError("trùng khoá trong cây")
            out[ten] = _json(g, p + 0x38, d + 1)
        if len(out) != n: raise ValueError("thiếu nút trong cây")
        return out
    if k == 2 and d < 4:
        a0, z = struct.unpack("<2Q", g.doc_nhieu([(v, 16)])[0])
        return [_json(g, a0 + 16 * i, d + 1) for i in range(min((z - a0) // 16, 12))]
    if k == 3: return g.chu(g.doc_nhieu([(v, 24)])[0])
    if k == 4: return bool(v & 255)
    return v if k in (5, 6) else None


def doc_sanh_g(g, phong=False, het=None):
    """Dùng ngay kết nối đang đọc, trả lại hạn chờ cũ cho bộ ghi."""
    luot = _LuotDoc(g, time.monotonic() + HAN_DOC if het is None else het)
    sock = luot.sock
    cu = sock.gettimeout() if sock is not None else None
    try:
        b = luot.doc_nhieu([(g.goc + 0x7bce30, 24), (g.goc + 0x7bc3fc, 4), (g.goc + 0x7bc3f0, 4)])
        k = _json(luot, g.goc + 0x7bca40); k = k if isinstance(k, dict) else {}
        x = {"ten": luot.chu(b[0]), "kenh": k.get("id"), "ten_kenh": k.get("name"), "tab": k.get("tab"), "man": struct.unpack("<i", b[1])[0], "hop": struct.unpack("<i", b[2])[0], "t": time.perf_counter()}
        if phong: x["phong"] = _json(luot, g.goc + 0x7bca60)
        luot.kiem()
        return x
    except (struct.error, TypeError, ValueError, OSError, AttributeError, IndexError): return None
    finally:
        if sock is not None: sock.settimeout(cu)


def doc_sanh(pid, phong=False):
    """Cha chờ có hạn kể cả khi khởi tạo DocGame hoặc một lệnh đọc bị kẹt."""
    if DO_DAC not in sys.path: sys.path.append(DO_DAC)
    from doc_game import DocGame
    het = time.monotonic() + HAN_DOC
    ket_qua = []
    def doc():
        try:
            g = DocGame(int(pid), cho=HAN_DOC)
            try: ket_qua.append(doc_sanh_g(g, phong, het))
            finally: g.dong()
        except (OSError, RuntimeError, ValueError): return
    t = threading.Thread(target=doc, daemon=True)
    t.start()
    t.join(max(0., het - time.monotonic()))
    if not t.is_alive() and ket_qua and time.monotonic() < het: return ket_qua[0]
    return None


def kiem_nick_kenh(pid, ten="xHyo", kenh="free6", man_duoc=(2, 3)):
    """(True, lời) nếu game PID đúng nick `ten`, đang ở kênh `kenh`, ở màn cho phép và không có hộp thoại lạ. Sai thì KHÔNG được bấm gì."""
    x = doc_sanh(pid)
    if x is None: return False, f"không đọc được bộ nhớ game PID {pid} (game tắt, hoặc mở ngoài mo_game.sh / mo_nick.py nên không có socket đọc)"
    if x["ten"] != ten: return False, f"SAI NICK: PID {pid} là '{x['ten']}', cần '{ten}'. Có thể nhầm PID của nick cày vàng: không bấm gì"
    if x["man"] == 4: return False, f"nick {ten} đang TRONG TRẬN (có thể người dùng đang chơi): không bấm gì"
    if x["man"] not in man_duoc: return False, f"nick {ten} đang ở {TEN_MAN.get(x['man'], 'màn ' + str(x['man']))}, cần {' / '.join(TEN_MAN[m] for m in man_duoc)}"
    if x["kenh"] != kenh: return False, (f"SAI KÊNH: đang ở '{x['ten_kenh']}' ({x['kenh']}), cần Tự do · Kênh 6 ({kenh}). Ở kênh Siêu cấp nút Tạo phòng mở phòng Leo hạng. "
                                         "Không tự đổi kênh: người dùng đổi về Tự do · Kênh 6 (ở sảnh bấm ←, thẻ TỰ DO, Kênh 6; SANH.md) rồi chạy lại")
    if x["hop"] not in (0,): return False, f"đang mở {TEN_HOP.get(x['hop'], 'hộp thoại ' + str(x['hop']))}: không bấm gì, đóng hộp đó rồi chạy lại"
    return True, f"đúng nick {ten}, kênh {x['ten_kenh']} ({x['kenh']}), đang ở {TEN_MAN.get(x['man'])}"


# ---------------- khoá "đang đánh" (flock) ----------------
def giu_khoa_lo():
    """lấy khoá ĐỘC QUYỀN cho lô / trận thật -> fd (giữ mở tới khi xong; tiến trình chết là tự nhả) | None nếu đang bận (lô khác / việc nặng).
    Đã có fd thừa kế từ cha (SACNUOC_KHOA_FD) thì dùng lại fd đó (cùng khoá)."""
    s = os.environ.get("SACNUOC_KHOA_FD")
    if s:
        try:
            fd = int(s)
            if not os.path.samestat(os.fstat(fd), os.stat(KHOA)): return None
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return fd
        except (ValueError, OverflowError, OSError): return None
    fd = os.open(KHOA, os.O_RDWR | os.O_CREAT, 0o644)
    try: fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: os.close(fd); return None
    os.ftruncate(fd, 0); os.write(fd, f"{os.getpid()} {time.strftime('%H:%M:%S')}\n".encode()); return fd


def khoa_ban():
    """True nếu có ai đang giữ khoá (lô đánh hoặc việc nặng). Không giữ khoá sau khi hỏi"""
    if os.environ.get("SACNUOC_KHOA_FD"): return giu_khoa_lo() is None                    # chính lô cha của mình giữ
    fd = os.open(KHOA, os.O_RDWR | os.O_CREAT, 0o644)
    try: fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB); return False
    except OSError: return True
    finally: os.close(fd)


def ai_dang_danh():
    """tương thích cũ: PID ghi trong tệp khoá nếu khoá đang bị giữ, không thì None"""
    if not khoa_ban(): return None
    try: return int(open(KHOA).read().split()[0])
    except (OSError, ValueError, IndexError): return -1


# ---------------- cờ nhường quyền ----------------
def tep_nhuong(pid): return f"/tmp/sacnuoc_nhuong_{int(pid)}"


def nhuong(pid, ly):
    """người dùng đã cầm game: ghi cờ (mọi tiến trình lô đọc cờ này ngay trước mỗi lần gửi)"""
    try:
        with open(tep_nhuong(pid), "a") as f: f.write(f"{time.strftime('%H:%M:%S')} {ly}\n")
    except OSError: pass


def co_nhuong(pid):
    try:
        with open(tep_nhuong(pid)) as f:
            return (f.read().strip() or "có cờ nhường quyền").splitlines()[-1]
    except FileNotFoundError: return None
    except (OSError, UnicodeError): return "không đọc được cờ nhường quyền"


def tra_quyen(pid):
    try: os.remove(tep_nhuong(pid))
    except OSError: pass


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--tra-quyen": tra_quyen(sys.argv[2]); print("đã gỡ cờ nhường quyền PID", sys.argv[2]); sys.exit(0)
    hs = HO_SO["hlm36"]; pid, ly = tim_pid(hs["lenh"], int(sys.argv[1]) if len(sys.argv) > 1 else None); print(ly)
    if pid: print(json.dumps(doc_sanh(pid), ensure_ascii=False), kiem_nick_kenh(pid, hs["ten"], hs["kenh"]), "cờ nhường:", co_nhuong(pid))
    print("khoá đang đánh / việc nặng đang giữ:", khoa_ban())
