"""Đọc trạng thái MỌI người chơi trong trận từ bộ nhớ game (CHỈ ĐỌC; Bot_auto/bo_nho/NHAN_VAT.md).

    python Bot_auto/bo_nho/nhan_vat.py PID [--nhip 0.5] [--lan N] [--so-sanh]   in bảng mỗi 0,5 s
      --so-sanh: in kèm p (ô, số thực) mà bot ghi ở lenh.jsonl mới nhất để kiểm (p ≈ x/40, y/40)
    from nhan_vat import doc_nguoi_choi; ds = doc_nguoi_choi(4196)   -> list dict (rỗng nếu chưa vào trận)

Cấu trúc (game 3.0.1 Mac, đo 18/12/2026): std::vector<NguoiChoi> TĨNH ở gốc game + 0x7bb408 (begin, end, cap),
mỗi phần tử 0x158 byte, nằm liền nhau (mình + 4 máy = 5 phần tử). Id của mình: std::string tĩnh ở gốc + 0x7bce60.
Mỗi lần đọc: mở socket, đọc, đóng ngay (socket dylib phục vụ 1 khách mỗi lúc).
"""
import os, socket, struct, sys, time, json, glob

GOC_VEC = 0x7bb408      # begin / end / cap của vector người chơi (tĩnh, __DATA)
GOC_ID_MINH = 0x7bce60  # std::string id của mình ("p1716585")
GOC_TEN_MINH = 0x7bce30  # std::string tên nhân vật của mình ("MxD")
CO = 0x158              # cỡ 1 phần tử
O = 40.0                # điểm ảnh mỗi ô
HUONG = {"Left": "trái", "Right": "phải", "Up": "lên", "Down": "xuống"}
_goc = {}


class _Ket:
    """kết nối ngắn tới socket dylib"""
    def __init__(self, pid, cho=3.0):
        self.s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.s.settimeout(cho)
        self.s.connect(f"/tmp/sacnuoc_bonho_{pid}.sock")
        self.f = self.s.makefile("rb")

    def dong(self):
        try: self.f.close(); self.s.close()
        except OSError: pass

    def anh(self):
        self.s.sendall(b"anh\n"); out = []
        while True:
            d = self.f.readline().decode(errors="replace").rstrip("\n")
            if d in ("het", ""): return out
            a, tr, ten = d.split(" ", 2); out.append((int(a, 16), ten))

    def doc(self, a, n):
        self.s.sendall(f"doc {a:x} {n}\n".encode())
        k = struct.unpack("<q", self.f.read(8))[0]
        return self.f.read(k) if k > 0 else None


def goc_game(pid, ket=None):
    if pid not in _goc:
        k = ket or _Ket(pid)
        try: _goc[pid] = next(a for a, t in k.anh() if t.endswith("/SacNuocOnline"))
        finally:
            if ket is None: k.dong()
    return _goc[pid]


def chuoi(b, o, ket=None):
    """std::string libc++ arm64 (kiểu 'alternate'): ngắn = 23 byte chữ + byte 23 là cỡ; dài = bit 0x80 ở byte 23,
    con trỏ ở +0, cỡ ở +8 (cần ket để đọc chữ ở heap)."""
    n = b[o + 23]
    if n & 0x80:
        if ket is None: return "?"
        p, sz = struct.unpack_from("<QQ", b, o)
        d = ket.doc(p, min(sz, 256)); return d.decode(errors="replace") if d else "?"
    return b[o:o + n].decode(errors="replace")


def giai(e, ket=None):
    """1 phần tử 0x158 byte -> dict (bảng trường: NHAN_VAT.md)"""
    x, y, x2, y2 = struct.unpack_from("<4f", e, 0x78)
    doi, bong, suc, toc = struct.unpack_from("<4i", e, 0xa8)
    return {
        "id": chuoi(e, 0x00, ket), "ten": chuoi(e, 0x18, ket), "ma": chuoi(e, 0x30, ket),
        "huong": chuoi(e, 0x48, ket),             # Left / Right / Up / Down
        "thu": chuoi(e, 0x60, ket),               # thú đang cưỡi ("ufobroken", "turtle", "owl"...), "" = đi bộ
        "x": x, "y": y,                           # điểm ảnh trên bàn (chân nhân vật), ô = 40 px
        "x_mang": x2, "y_mang": y2,               # vị trí thứ 2 (gói mạng / đích nội suy)
        "o": (int(x // O), int(y // O)), "p": (round(x / O, 2), round(y / O, 2)),
        "dang_di": e[0xa0], "bi_nhot": e[0xa1], "song": e[0xa2], "guc": e[0xa3],
        "a4": e[0xa4], "a5": e[0xa5],             # chưa rõ (bật giữa trận, giữ tới hết trận)
        "bat_tu": e[0xa6],                        # ~0,9 s sau khi thoát bóng / rơi khỏi thú
        "khien": e[0xa7], "khien_ms": struct.unpack_from("<i", e, 0xdc)[0],   # khiên đang bật + ms còn lại (từ 3000)
        "doi": doi, "bong": bong, "suc": suc, "toc": toc,   # bóng / sức (tầm) chỉ có ở MÌNH; máy = 0. tốc có ở mọi người
        "toi_da": e[0xd7],                        # đang được đẩy chỉ số lên tối đa tạm (thấy 9/8/10 ~6 s)
        "hieu_ung": e[0xd0], "t_hieu_ung": struct.unpack_from("<i", e, 0xf4)[0],   # hiệu ứng ~15 s (chưa rõ món), giờ game ms
        "vua_roi_thu": e[0xfc], "thu_cu": chuoi(e, 0x118, ket), "t_thu_cu": struct.unpack_from("<i", e, 0x130)[0],
        "giay_guc": struct.unpack_from("<f", e, 0x98)[0],    # số giây từ lúc gục (0 khi sống)
        "f90": struct.unpack_from("<f", e, 0x90)[0],
    }


def doc_tho(pid, giai_luon=False):
    """(id mình, [bytes phần tử]) — đọc thô 1 lần; [] nếu vector rỗng / chưa vào trận.
    giai_luon=True: trả [dict] (giải ngay khi còn kết nối, để đọc được tên dài > 22 byte nằm ở heap)"""
    k = _Ket(pid)
    try:
        g = goc_game(pid, k)
        for _ in range(3):  # header đổi giữa 2 lần đọc (game đang dựng lại vector) -> đọc lại
            h = k.doc(g + GOC_VEC, 24)
            dau, cuoi, _ = struct.unpack("<QQQ", h)
            n, du = divmod(cuoi - dau, CO)
            if du or not 0 < n <= 16: return "", []
            b = k.doc(dau, n * CO)
            if b is not None and len(b) == n * CO and k.doc(g + GOC_VEC, 24) == h: break
        else: return "", []
        idb = k.doc(g + GOC_ID_MINH, 24)
        id_minh = chuoi(idb, 0, k)
        ds = [b[i * CO:(i + 1) * CO] for i in range(n)]
        if giai_luon:
            out = []
            for i, e in enumerate(ds):
                d = giai(e, k); d["stt"] = i; d["minh"] = d["id"] == id_minh; out.append(d)
            return id_minh, out
        return id_minh, ds
    finally:
        k.dong()


def doc_nguoi_choi(pid):
    """list dict mọi người chơi (mình có "minh": True); [] nếu không đọc được vector"""
    return doc_tho(pid, giai_luon=True)[1]


def _p_bot():
    """p mới nhất trong lenh.jsonl của trận mới nhất (kiểm)"""
    ghi = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "train", "du_lieu", "ghi")
    ds = sorted(glob.glob(os.path.join(ghi, "*", "lenh.jsonl")), key=os.path.getmtime)
    if not ds or time.time() - os.path.getmtime(ds[-1]) > 3: return None
    with open(ds[-1], "rb") as f:
        f.seek(max(0, os.path.getsize(ds[-1]) - 4000)); dong = f.read().decode(errors="replace").splitlines()
    for s in reversed(dong):
        try: d = json.loads(s)
        except ValueError: continue
        if d.get("loai") == "khung" and d.get("p"): return d["p"]
    return None


def main(a):
    if not a: print(__doc__); return
    pid = int(a[0])
    nhip = float(a[a.index("--nhip") + 1]) if "--nhip" in a else 0.5
    lan = int(a[a.index("--lan") + 1]) if "--lan" in a else 10 ** 9
    for _ in range(lan):
        t = time.time()
        try: ds = doc_nguoi_choi(pid)
        except (OSError, socket.timeout) as e:
            print(time.strftime("%H:%M:%S"), "không đọc được:", e, flush=True); time.sleep(1); continue
        dong = [time.strftime("%H:%M:%S") + f"  {len(ds)} người"]
        if "--so-sanh" in a:
            p = _p_bot(); dong[0] += f"   bot p = {p}" if p else "   (bot không ghi)"
        for d in ds:
            dong.append(f"  {'*' if d['minh'] else ' '}{d['stt']} {d['ten'][:10]:10} {d['ma']:4} ô({d['o'][0]:2},{d['o'][1]:2})"
                        f" p({d['p'][0]:5.2f},{d['p'][1]:5.2f}) {HUONG.get(d['huong'], d['huong']):6} đi={d['dang_di']}"
                        f" đội={d['doi']} bóng={d['bong']} sức={d['suc']} tốc={d['toc']} thú={d['thu'] or '-'}"
                        + (" GỤC" if d['guc'] else "") + (" BỊ NHỐT" if d['bi_nhot'] else "")
                        + (" bất tử" if d['bat_tu'] else "") + (f" KHIÊN {d['khien_ms']}ms" if d['khien'] else "")
                        + (" TỐI ĐA" if d['toi_da'] else ""))
        print("\n".join(dong), flush=True)
        time.sleep(max(0, nhip - (time.time() - t)))


if __name__ == "__main__":
    main(sys.argv[1:])
