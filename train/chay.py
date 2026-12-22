"""chay.py: LỆNH CHẠY DUY NHẤT của tool train né (thay dh.py cũ; giữ cú pháp cũ). Đọc train/DANG_LAM.md trước.
Cấu trúc: chung/ (hằng số) · nhan_dien/ (NHÌN) · nao/ (CHỌN VIỆC, thuần) · dieu_khien/ (bấm + ghi hình + dựng phòng) ·
cong_cu/ (phát lại, chấm điểm, đo cơ chế) · kiem_tra/ (bộ ảnh có đáp án) · tai_lieu/ · du_lieu/ (ghi/, log/; ngoài git).

    cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/train/chay.py PID TEN [--mot]       # 1 nick phòng riêng tìm Dark Hero
    .venv/bin/python ~/BomberTool/train/chay.py cap PHU_PID CHINH_PID [--mot]  # 2 nick chung phòng Đại chiến (phụ = chủ, F5)
    .venv/bin/python ~/BomberTool/train/chay.py tap PHU_PID CHINH_PID [--mot | --so N]  # tập né với máy: tự dựng phòng Đấu trường + Thuyền chiến 15 + 4 máy Siêu khó (HLM36 chủ ở sảnh), hết trận ở lại phòng.
        # Số trận: mặc định LÔ 5 (người dùng chốt 15/12/2026); --mot = 1; --so N = N (--so 0 = chạy liên tục); hoặc env SO_TRAN=N. Ưu tiên: --mot > --so > SO_TRAN > 5. Dừng sau trận cuối.
    .venv/bin/python ~/BomberTool/train/chay.py tap1 PID [--mot | --so N] [--map tc15|xk6|xk3|gd10] [--giu_phong]   # MỚI 16/12 (mục 34): 1 nick TỰ DỰNG PHÒNG RIÊNG (chủ, Đấu trường + map + 4 máy Cực khó (mục 43, 17/12)), không mời ai, não chỉ dùng màn nick đó. 2 nick = 2 lệnh chạy song song (mỗi lệnh 1 log + 1 tóm tắt riêng): GHI_CHU.md mục "tap1".
    .venv/bin/python ~/BomberTool/train/chay.py debug ANH...          # đọc ảnh 800x632 (KHÔNG bấm)

Ô vật phẩm (bộ "darkhero", treo/xep_do.py): 1 Radar, 2 Khiên Plus, 3 Khiên, 4 Kim (thường; Kim Plus KHÔNG dùng được),
5 Đinh, 6 Bóng điều khiển, 7 Khiên đội, 8 Nhân sâm; Khiên tự động + Khiên tự động đôi ở ô góc.
Log: train/du_lieu/log/chay_YYYYMMDD.txt; hình trận: train/du_lieu/ghi/<giờ>_<TEN>/ (jpg ~7 khung/s + quyet_dinh.txt
+ lenh.jsonl: giờ chụp / gửi / nhả phím, phím đang giữ, ô đích, lý do chờ, phiên bản; GHI_LENH=0 tắt: dieu_khien/tran.py GhiLenh).
"""
import sys, os, signal, time, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # gốc train/ (import chung, nhan_dien, nao, dieu_khien)
class _TenPid(dict):
    """PID đổi khi mở lại game -> nick theo AUTOCLICK_FILE của tiến trình game (mo_game.sh: command.txt = hlm36, command2.txt = bluee); không đọc được thì bảng cứng"""
    def get(self, pid, mac=None):
        try:
            o = subprocess.run(["ps", "eww", "-o", "command=", "-p", str(pid)], capture_output=True, text=True).stdout
            if "AUTOCLICK_FILE=" in o:
                f = o.split("AUTOCLICK_FILE=")[1].split(" ")[0]
                return "bluee" if f.endswith("command2.txt") else "hlm36" if f.endswith("command.txt") else dict.get(self, pid, mac)
        except Exception: pass
        return dict.get(self, pid, mac)
TEN_PID = _TenPid({9565: "bluee", 81576: "hlm36"})   # PID đổi khi mở lại game: `ps -axo pid,comm | grep SacNuocOnline`
MAP_MAC_DINH = {"hlm36": "tc15", "bluee": "xk6"}   # chế độ tap1 (NGUOI_DUNG_CHOT mục 35 + 42, 17/12): map mặc định theo nick, HLM36 Thuyền Chiến 15, BLUEE Xứ Kẹo 6 (trước 17/12: Xứ Kẹo 3); --map ghi đè
MAP_TAP1 = ("tc15", "xk6", "xk3", "gd10")   # = dieu_khien/dung_phong.MAPS


def map_tap1(a):
    """map của lệnh `tap1 PID ...` (a = argv[1:]): --map X > mặc định theo nick"""
    try: mp = MAP_MAC_DINH.get(TEN_PID.get(int(a[1])), "tc15")
    except (IndexError, ValueError): mp = "tc15"
    for i, x in enumerate(a):
        if x == "--map" and i + 1 < len(a): mp = a[i + 1]
        elif x.startswith("--map="): mp = x[6:]
    return mp


if sys.argv[1:2] == ["tap1"] and map_tap1(sys.argv[1:]) != "tc15":
    # NÃO gán cứng Thuyền chiến 15 (bố cục gốc 138 khối nao/dia_hinh.py, DAY_THUNG dựa trên đó): map khác thì TẮT SAN_TRUOC (về đọc khối theo màu như nhin7)
    # TRƯỚC khi import hang_so (công tắc đọc lúc import). Người dùng đặt SAN_TRUOC=1 tay thì giữ.
    os.environ.setdefault("SAN_TRUOC", "0")
import cv2
from chung import hang_so   # noqa: thêm ../cap vào sys.path
from nhan_dien.nhin_ban import toi_o, hop, bong_va_nuoc, co_dark_hero, dark_hero
from nao.nguy_hiem import Ban


SO_TRAN_MAC_DINH = hang_so.SO_TRAN_MAC_DINH   # lô: mỗi lần chạy `tap` đánh 5 trận (người dùng chốt 15/12/2026; hằng số trong chung/hang_so.py)


def so_tran_tap(a, env=None):
    """số trận của lệnh `tap`: --mot = 1 > --so N > env SO_TRAN > 5. 0 = chạy liên tục (chay_tap: so_tran=0). Sai cú pháp thì ValueError"""
    env = os.environ if env is None else env
    if "--mot" in a: return 1
    v = None
    for i, x in enumerate(a):
        if x == "--so":
            if i + 1 >= len(a): raise ValueError("--so cần số trận (--so 5)")
            v = a[i + 1]
        elif x.startswith("--so="): v = x[5:]
    if v is None: v = env.get("SO_TRAN", "").strip() or None
    if v is None: return SO_TRAN_MAC_DINH
    n = int(v)
    if n < 0: raise ValueError(f"số trận phải >= 0: {n}")
    return n


def tom_tat_lo(t_lo, nick=None, map=None):
    """sau mỗi lô: chạy `cong_cu/cham_diem.py --tom_tat` cho các thư mục trận tạo từ lúc t_lo (YYYYMMDD_HHMMSS). Chỉ đọc file đã ghi, không đụng game;
    lỗi chỉ ghi log. Kết quả: tai_lieu/tom_tat/<giờ đầu>_<giờ cuối>.md; đầu ra chép vào du_lieu/log/tom_tat_<t_lo>.txt.
    nick (chế độ tap1, mỗi nick 1 tiến trình): chỉ lấy thư mục `*_<nick>_tap_boss`, chấm kiểu RIÊNG (`--rieng`: không ghép lượt 2 nick, điểm lô = TB mọi lượt),
    tóm tắt ghi `<giờ đầu>_<giờ cuối>_<nick>_<map>.md` (2 nick chạy song song không đè file nhau), log `tom_tat_<t_lo>_<nick>.txt`"""
    try:
        ds = [d for d in sorted(glob.glob(os.path.join(hang_so.GHI, "*"))) if os.path.basename(d)[:15] >= t_lo and os.path.exists(os.path.join(d, "quyet_dinh.txt"))
              and (nick is None or f"_{nick}_" in os.path.basename(d))]
        if not ds: hang_so.log("tóm tắt lô: không có trận nào để chấm"); return
        ra = os.path.join(hang_so.LOG_DIR, f"tom_tat_{t_lo}" + (f"_{nick}" if nick else "") + ".txt"); os.makedirs(hang_so.LOG_DIR, exist_ok=True)
        cl = [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "cong_cu", "cham_diem.py"), "--tom_tat"] + (["--rieng", "--nick", nick + (f"_{map}" if map else "")] if nick else []) + ds
        r = subprocess.run(cl, capture_output=True, text=True, timeout=900)
        open(ra, "w").write(r.stdout + ("\n[stderr]\n" + r.stderr if r.stderr else ""))
        hang_so.log(f"tóm tắt lô ({len(ds)} thư mục nick) xong, mã {r.returncode}: tai_lieu/tom_tat/ + {ra}")
    except Exception as e:
        hang_so.log(f"tóm tắt lô lỗi (bỏ qua): {e!r}")


def debug(files):
    import cap
    for f in files:
        a = cv2.imread(f)
        p = toi_o(a); h = hop(a); b, nu = bong_va_nuoc(a)
        ban = Ban(); ban.hop = h; ban.cap_nhat(b, 0.0)
        toi = (int(p[0]), int(p[1])) if p else None
        print(os.path.basename(f), "| DH bảng:", co_dark_hero(a), "| golem:", cap.la_golem(a), "| mình:", p and (round(p[0], 2), round(p[1], 2)),
              "| DH ô:", dark_hero(a), "| hộp:", len(h), "| bóng:", b, "| ô nước:", len(nu),
              "| đường:", toi and ban.tim_cho(toi, 0.0, dark_hero(a), nu))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == "debug": debug(a[1:]); sys.exit(0)
    if os.path.islink(hang_so.GHI) and not os.path.isdir(hang_so.GHI):   # du_lieu/ghi -> ổ Samsung T5 (16/12/2026); ổ rút ra thì symlink gãy
        print("DỪNG: du_lieu/ghi trỏ sang ổ Samsung T5 nhưng ổ chưa cắm. Cắm ổ Samsung T5 (/Volumes/Samsung_T5) rồi chạy lại.", file=sys.stderr); sys.exit(3)
    from dieu_khien import tim
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    if a[0] == "cap": tim.chay_cap(int(a[1]), int(a[2]), mot="--mot" in a); sys.exit(0)
    if a[0] == "tap1":   # 1 nick, phòng riêng (mục 34); chạy 2 lệnh song song cho 2 nick
        from dieu_khien import tran
        pid = int(a[1]); ten = TEN_PID.get(pid, str(pid))
        try: so = so_tran_tap(a[2:])
        except ValueError as e: print("lỗi:", e); sys.exit(2)
        hang_so.PHONG_RIENG = True
        mp = map_tap1(a)
        if mp not in MAP_TAP1: print("lỗi: --map phải là " + ", ".join(MAP_TAP1)); sys.exit(2)
        tran.THONG_TIN_LO = {"lenh": "tap1", "so_tran": so, "nick": ten, "map": mp}   # lenh.jsonl ghi lô; cham_diem nhận chế độ riêng từ đây
        t_lo = time.strftime("%Y%m%d_%H%M%S")
        try: tim.chay_tap1(pid, ten, so_tran=so, giu_phong="--giu_phong" in a, map=mp)
        finally: tom_tat_lo(t_lo, nick=ten, map=mp)
        sys.exit(0)
    if a[0] == "tap":
        from dieu_khien import tran
        p1, p2 = int(a[1]), int(a[2])
        try: so = so_tran_tap(a[3:])
        except ValueError as e: print("lỗi:", e); sys.exit(2)
        tran.THONG_TIN_LO = {"lenh": "tap", "so_tran": so}   # lenh.jsonl ghi lô
        hang_so.log(f"lô {so} trận" if so else "chạy liên tục (không giới hạn trận)")
        t_lo = time.strftime("%Y%m%d_%H%M%S")
        try: tim.chay_tap(p1, p2, TEN_PID.get(p1, str(p1)), TEN_PID.get(p2, str(p2)), so_tran=so)
        finally: tom_tat_lo(t_lo)   # xong lô (hoặc bị dừng): chấm điểm + viết tóm tắt cho Codex (cong_cu/cham_diem.py --tom_tat)
        sys.exit(0)
    tim.chay(int(a[0]), a[1] if len(a) > 1 else str(a[0]), mot="--mot" in a)
