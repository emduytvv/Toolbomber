"""KIỂM TRƯỚC KHI ĐÁNH trận thật (CHỈ ĐỌC: không gửi phím / chuột, chỉ đọc bộ nhớ game của nick tập). Ngưỡng: cham/quy_tac.json["truoc_tran"] (Claude chính giữ).

    python nao_pro/truoc_tran.py [--pid PID] [--nhanh]
In từng dòng `ĐẠT` / `KHÔNG` / `LƯU Ý` + lý do bằng lời thường. Mã thoát 0 = nên đánh; 1 = KHÔNG nên đánh (đọc các dòng KHÔNG, báo người dùng tắt bớt); 2 = lỗi.
CHƯA BIẾT = KHÔNG ĐÁNH (vòng 2a, soi Codex 20/12): lệnh ps / lsof / ping lỗi hoặc ra rỗng, không xác định được máy chủ game, mất cả 10 ping -> KHÔNG.
--nhanh: bỏ ping.
Kiểm: tải máy; game / ứng dụng khác (League of Legends, Riot: tên tiến trình CHÍNH XÁC, cộng CPU theo tên; chỉ in TÊN); ping máy chủ game; game HLM36: đúng 1 game
dùng command3.txt + đúng nick + đúng kênh + ở sảnh + không hộp thoại + không cờ nhường; không việc nặng / bàn kiểm; không ai giữ khoá "đang đánh"; ô đồ, code (chỉ in).
"""
import argparse, json, os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import an_toan

KQ = []
APP_CAM = {"LeagueofLegends", "League of Legends", "LeagueClient", "LeagueClientUx", "LeagueClientUx Helper", "LeagueClientUx Helper (GPU)", "LeagueClientUx Helper (Renderer)",
           "LeagueClientUx Helper (Plugin)", "RiotClientServices", "RiotClientCrashHandler", "Riot Client", "RiotClientUx", "RiotClientUxRender"}      # tên tiến trình (ps comm) ĐO 20/12 14:45
CONG_GAME = (9760,)                                                         # cổng máy chủ game HLM36 thấy qua lsof 20/12 14:35 (103.154.63.143:9760); 1 lần đo
BAN_KIEM = {"dien_tap.py", "dien_tap_dinh.py", "canh.py", "tre.py", "kiem_pro.py", "kiem_canh.py", "kiem_nhanh.sh", "kiem_vong.py", "tom_kiem.py"}


def dong(muc, ok, chu):
    """muc: tên dòng; ok: True ĐẠT / False KHÔNG / None LƯU Ý"""
    KQ.append(ok); print(f"{'ĐẠT ' if ok else 'KHÔNG' if ok is False else 'LƯU Ý'} | {muc}: {chu}", flush=True)


def chay(lenh, gioi_han=15):
    """-> stdout, hoặc None nếu lệnh lỗi (mã khác 0) / quá giờ"""
    try: r = subprocess.run(lenh, capture_output=True, text=True, timeout=gioi_han)
    except (OSError, subprocess.TimeoutExpired): return None
    return r.stdout if r.returncode == 0 else None


def app_cpu():
    """{tên tiến trình: tổng %CPU} | None nếu ps lỗi / rỗng. Chỉ lấy TÊN (comm), không lấy tham số dòng lệnh"""
    out = chay(["ps", "-axo", "pcpu=,comm="])
    if not out: return None
    tong = {}
    for l in out.splitlines():
        p = l.strip().split(None, 1)
        if len(p) == 2:
            try: tong[os.path.basename(p[1])] = tong.get(os.path.basename(p[1]), 0.0) + float(p[0])
            except ValueError: pass
    return tong or None


def kiem_may(c):
    t1, t5, _ = os.getloadavg(); n = os.cpu_count()
    dong("tải máy", t1 < c["tai_1_phut_toi_da"], f"tải 1 phút {t1:.1f}, 5 phút {t5:.1f} (máy {n} nhân, ngưỡng < {c['tai_1_phut_toi_da']:g})")
    ds = app_cpu()
    if ds is None: dong("game khác (League of Legends / Riot)", False, "không đọc được danh sách tiến trình (ps lỗi / rỗng): chưa biết = không đánh"); return
    cam_qt = {x.lower().replace(" ", "") for x in c.get("ten_app_cam", ())}
    cam = {k: v for k, v in ds.items() if k in APP_CAM or k.lower().replace(" ", "") in cam_qt}
    dong("game khác (League of Legends / Riot)", not cam, "không có" if not cam else "ĐANG MỞ: " + ", ".join(f"{k} {v:.0f} % CPU" for k, v in sorted(cam.items(), key=lambda z: -z[1])) + " -> nhờ người dùng tắt")
    nang = {k: v for k, v in ds.items() if k not in cam and not k.startswith("SacNuocOnline") and v >= c["cpu_app_khac_toi_da_pt"]}
    if nang: dong("ứng dụng khác ăn CPU (cộng theo tên)", None, ", ".join(f"{k} {v:.0f} %" for k, v in sorted(nang.items(), key=lambda z: -z[1])))
    sn = sum(v for k, v in ds.items() if k.startswith("SacNuocOnline")); dong("game Sặc Nước đang mở", None, f"tổng {sn:.0f} % CPU (nick cày vàng cũng tính vào đây)")


def may_chu(pid):
    """-> (ip, cổng) máy chủ game | (None, lý do)"""
    out = chay(["lsof", "-a", "-p", str(pid), "-i", "TCP", "-n", "-P"])
    if out is None: return None, "lsof lỗi"
    ds = sorted({(m.group(1).strip("[]"), int(m.group(2))) for m in re.finditer(r"->(\[?[\da-fA-F:.]+\]?):(\d+) \(ESTABLISHED\)", out)})
    ds = [x for x in ds if not x[0].startswith(("127.", "::1"))]
    if not ds: return None, "không thấy kết nối của game tới máy chủ"
    ds = [x for x in ds if x[1] in CONG_GAME]
    if not ds: return None, "không thấy cổng máy chủ game đã biết"
    if len({x[0] for x in ds}) != 1: return None, f"nhiều kết nối, không xác định được máy chủ game: {ds}"
    return ds[0], ""


def kiem_ping(c, pid):
    d, ly = may_chu(pid)
    if d is None: dong("mạng (ping máy chủ game)", False, ly + ": chưa biết = không đánh"); return
    ip, cong = d; lenh = ["ping6" if ":" in ip else "ping", "-c", str(c["ping_lan"]), "-i", "0.2", ip]
    try: r = subprocess.run(lenh, capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.TimeoutExpired): r = ""
    ms = sorted(float(x) for x in re.findall(r"time=([\d.]+) ms", r)); mat = c["ping_lan"] - len(ms)
    if not ms: dong("mạng (ping máy chủ game)", False, f"máy chủ {ip}:{cong}: mất cả {c['ping_lan']} gói ping (chặn ping hoặc mạng hỏng): chưa biết = không đánh"); return
    p95 = ms[min(int(len(ms) * .95), len(ms) - 1)]
    dong("mạng (ping máy chủ game)", p95 < c["ping_p95_ms_toi_da"] and mat <= c["ping_mat_goi_toi_da"], f"{ip}:{cong}: {len(ms)}/{c['ping_lan']} gói về, trung vị {ms[len(ms) // 2]:.0f} ms, p95 {p95:.0f} ms (ngưỡng < {c['ping_p95_ms_toi_da']} ms, mất tối đa {c['ping_mat_goi_toi_da']} gói)")


def kiem_game(c, pid_tay):
    hs = an_toan.HO_SO["hlm36"]; pid, ly = an_toan.tim_pid(hs["lenh"], pid_tay)
    if pid is None: dong("game HLM36", False, f"{ly} (mở lại: cd san_boss && python mo_nick.py 3 HLM36)"); return None
    ok, ly = an_toan.kiem_nick_kenh(pid, hs["ten"], hs["kenh"], (2,)); dong(f"game HLM36 (PID {pid})", ok, ly)
    cn = an_toan.co_nhuong(pid); dong("cờ nhường quyền (người dùng cầm game)", not cn, "không" if not cn else f"CÒN: {cn}. Người dùng trả quyền: python nao_pro/an_toan.py --tra-quyen {pid}")
    if not ok: return None
    sys.path.append(an_toan.DO_DAC)
    from doc_game import DocGame
    import struct
    try:
        g = DocGame(pid, cho=3.0)
        try: tre = struct.unpack("<d", g.doc_nhieu([(g.goc + 0x7b58c8, 8)])[0])[0]; o = g.o_do()
        finally: g.dong()
    except (OSError, RuntimeError, struct.error, TypeError): dong("đọc thêm bộ nhớ", None, "không đọc được trễ / ô đồ"); return pid
    dong("trễ mạng game tự đo (chỉ xem, không chặn)", None, f"{tre * 1e3:.0f} ms. Ở sảnh số này đứng yên từ trận trước; chặn bằng ping")
    dong("ô đồ 1-8 (chỉ xem)", None, ", ".join(x or "trống" for x in o[:8]))
    return pid


def kiem_viec():
    hang = []; d = "/tmp/sacnuoc_nang"
    for i in sorted(os.listdir(d)) if os.path.isdir(d) else ():
        try: p = int(open(os.path.join(d, i, "pid")).read().split()[0]); os.kill(p, 0); hang.append(p)
        except (OSError, ValueError, IndexError): pass
    out = chay(["ps", "-axo", "pid=,args="])
    if out is None: dong("việc nặng / bàn kiểm đang chạy", False, "ps lỗi: chưa biết = không đánh"); return
    bk = set(); toi = {os.getpid(), os.getppid()}
    for l in out.splitlines():
        p = l.strip().split()
        if not p or not p[0].isdigit() or int(p[0]) in toi: continue
        bk |= {os.path.basename(x) for x in p[1:4] if os.path.basename(x) in BAN_KIEM}      # tên tệp script ở 3 chữ đầu dòng lệnh (python X.py / bash X.sh)
    dong("việc nặng / bàn kiểm đang chạy", not hang and not bk, "không có" if not hang and not bk else f"{len(hang)} chỗ nang.sh đang dùng (PID {hang}); bàn kiểm: {sorted(bk) or 'không'} -> đợi xong hoặc dừng")
    b = an_toan.khoa_ban()
    dong("khoá 'đang đánh' (lô khác / việc nặng)", not b, "không ai giữ" if not b else "đang bị giữ: có lô khác hoặc việc nặng đang chạy" if not os.environ.get("SACNUOC_KHOA_FD") else "")


def kiem_code():
    try: r = subprocess.run(["git", "status", "--short", "--", "nao_pro", "nao", "mon", "cham"], cwd=os.path.join(D, ".."), capture_output=True, text=True, timeout=10).stdout.rstrip().splitlines()
    except (OSError, subprocess.TimeoutExpired): r = ["(không chạy được git)"]
    dong("code não có sửa dở chưa commit (chỉ xem)", None, "không" if not r else f"{len(r)} file: " + ", ".join(x[3:] for x in r[:8]) + (" …" if len(r) > 8 else ""))


NAP_TRE_DUOC = {"vong_pro.py", "dieu_phong.py"}                             # vong_pro nạp choi / doc / giu_phim trong hàm TRƯỚC nap_phong; dieu_phong.tao_ph chạy ở tiến trình cha (hạ tầng). Đều đã chạy qua nhiều lô


def kiem_nap_tre():
    """lô 21 (22/12/2026): khi chơi thật choi.nap_phong gỡ nao/ khỏi sys.path + sys.modules; não nạp module của nao/ BÊN TRONG hàm sẽ ModuleNotFoundError giữa trận.
    Bàn kiểm không gỡ nên không bắt. Soát tĩnh: dòng thụt lề `from X import` / `import X` với X là module của nao/, trong nao_pro/*.py (trừ bộ kiểm / đo) -> KHÔNG."""
    ba = os.path.join(D, ".."); ten = {f[:-3] for f in os.listdir(os.path.join(ba, "nao")) if f.endswith(".py")}
    mau = re.compile(r"^\s+(?:from\s+(\w+)\s+import|import\s+(\w+))")
    sai = []
    for f in sorted(os.listdir(D)):
        if not f.endswith(".py") or f in NAP_TRE_DUOC or f.startswith(("kiem_", "dem_", "do_")) or f in ("truoc_tran.py", "dien_tap.py", "dat_lo.py"): continue
        for i, l in enumerate(open(os.path.join(D, f), encoding="utf-8"), 1):
            m = mau.match(l)
            if m and (m.group(1) or m.group(2)) in ten: sai.append(f"{f}:{i}")
    dong("não nạp module nao/ trong hàm (hỏng khi chơi thật)", not sai, "không" if not sai else "có ở " + ", ".join(sai[:6]) + ": chuyển lệnh nạp lên đầu file")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--pid", type=int); ap.add_argument("--nhanh", action="store_true"); a = ap.parse_args()
    with open(os.path.join(D, "..", "cham", "quy_tac.json"), encoding="utf-8") as f: c = json.load(f)["truoc_tran"]
    kiem_may(c); pid_ok = kiem_game(c, a.pid)
    if pid_ok and not a.nhanh: kiem_ping(c, pid_ok)
    kiem_viec(); kiem_nap_tre(); kiem_code()
    xau = sum(x is False for x in KQ)
    print(f"KẾT LUẬN: {'NÊN ĐÁNH' if not xau else f'KHÔNG NÊN ĐÁNH ({xau} dòng KHÔNG): báo người dùng tắt bớt / sửa rồi kiểm lại'}", flush=True)
    return 1 if xau else 0


if __name__ == "__main__":
    try: sys.exit(main())
    except Exception as e: print(f"LỖI kiểm: {e!r}"); sys.exit(2)
