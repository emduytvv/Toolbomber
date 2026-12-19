"""Dò thêm: TẦM BÓNG (khi Radar) + ĐỒ TRONG THÙNG (khi Kính soi) + vài biến khác. CHỈ ĐỌC. Ghi chú: DO_THEM.md.

    do_them.py PID                     in 1 lần: màn, trận, Radar, Kính soi, bóng (tầm pw), người, túi đồ, boss, bẫy
    do_them.py PID --theo-doi          đọc mỗi 0,1 s, chỉ in khi có ĐỔI: Kính soi bật / món trong thùng, Radar bật,
                                       tầm pw của từng bóng, màn hình đổi, số đồ mang theo đổi (Ctrl+C dừng)
    do_them.py PID --theo-doi --giay N dừng sau N giây

Script KHÔNG bấm phím / chuột, không dùng món: người (hoặc bot) tự dùng Kính soi / Radar trong lúc --theo-doi.
Offset = gốc game + ..., bản 3.0.1 Mac arm64, lấy từ mã máy (phân tích tĩnh 18/12/2026), CHƯA kiểm trên game đang chạy.
"""
import argparse, os, struct, sys, time

VEC_SOI = 0x7bd418      # vector<(cột, hàng, mã món)> 12 byte: gói "scan"; KHÔNG tự xoá khi hết giờ / sang trận
SOI_HET = 0x7bc4c8      # u32 giờ game (ms) lúc Kính soi hết hiệu lực
GIO_GOI = 0x7bc4a0      # u32 giờ game (ms) lúc nhận gói "state" gần nhất
MAN = 0x7bc3fc          # i32 màn hình
HET_TRAN = 0x7bb54c     # u8 trận đã xong (đồng hồ ngừng)
GIO, CON_LAI = 0x7bb540, 0x7bb548
CHE_DO, MA_MAP, ID_MINH = 0x7bb3d8, 0x7bb698, 0x7bce60
LUOI, VEC_NGUOI, VEC_BONG, VEC_BAY = 0x7bb3f0, 0x7bb408, 0x7bb420, 0x7bb468
BOSS = 0x7bb308         # struct boss; vector quái ở 0x7bb3b8 (phần tử 0x40)
VEC_QUAI = 0x7bb3b8
MAP_BONG = 0x7bb498     # map<id người, kiểu bóng> (gói match_start, khoá players[].bomb)
TUI_CON = 0x7bcb30      # json {"radar": 5, ...}: số món còn lại
VEC_O = 0x7bd430        # vector<string>: món ở từng ô ("slots")

TEN_MAN = {0: "đăng nhập?", 1: "chọn kênh?", 2: "sảnh", 3: "phòng", 4: "TRONG TRẬN", 7: "quảng trường", 8: "giải trí?"}
# mã món -> tên hình trong game (bảng ở 0x100791198, 0x100791360, 0x1007913a0 của file chương trình)
TEN_MON = {1: "ItemBomb", 2: "ItemFire", 3: "ItemRoller", 4: "ItemMaxPower", 5: "ItemShoe", 6: "ItemPunch",
           7: "ItemOwl", 8: "ItemTurtle", 9: "ItemAirship", 10: "Hollow", 11: "Skeleton0", 12: "Skeleton1",
           13: "RedDevil", 14: "Turtle1", 15: "AirshipBroken", 16: "SuperMan", 17: "GreenDevil", 18: "Tank",
           19: "Shark", 20: "Larva", 21: "MoonWalk", 22: "Mask", 23: "Octopus0", 24: "Octopus1", 25: "Skate",
           26: "Swimming", 27: "ItemWildGinseng", 28: "Can", 40: "Dart", 41: "Niddle (Kim)", 42: "Bond",
           43: "Scanner (Kính soi)", 44: "Spring", 45: "Shield", 46: "Oxygen", 47: "Trap", 48: "Banana00",
           49: "Drill", 50: "Pushpin", 51: "RadioBomb", 52: "HollowBomb", 54: "Sensor (Radar)"}


class Doc:
    """1 kết nối ngắn (socket dylib phục vụ 1 khách mỗi lúc): with Doc(pid, goc) as d"""
    def __init__(self, pid, goc=None):
        from bo_nho import BoNho
        for k in range(100):
            try: self.bn = BoNho(pid); break
            except (ConnectionRefusedError, FileNotFoundError): time.sleep(0.02)
        else: raise SystemExit(f"không có socket dylib của PID {pid} (mở game bằng dylib/mo_game.sh)")
        self.goc = goc or next(a for a, _, t in self.bn.anh() if t.endswith("/SacNuocOnline"))

    def __enter__(self): return self
    def __exit__(self, *a): self.bn.s.close()

    def tho(self, dia_chi, n): return self.bn.doc(dia_chi, n)

    def so(self, off, kieu):
        b = self.tho(self.goc + off, struct.calcsize("<" + kieu))
        return struct.unpack("<" + kieu, b)[0]

    def chu(self, b, o=0):
        """std::string libc++ arm64 24 byte"""
        n = b[o + 23]
        if not n & 0x80: return b[o:o + n].decode("utf-8", "replace")
        p, sz = struct.unpack_from("<QQ", b, o)
        d = self.tho(p, min(sz, 256)) if sz else b""
        return (d or b"?").decode("utf-8", "replace")

    def chu_tinh(self, off): return self.chu(self.tho(self.goc + off, 24))

    def vec(self, off, co):
        b, e = struct.unpack("<2Q", self.tho(self.goc + off, 16))
        if e < b or (e - b) % co or e - b > 1 << 20: return []
        raw = self.tho(b, e - b) if e > b else b""
        return [raw[i:i + co] for i in range(0, len(raw or b""), co)]

    def cay(self, dia_chi_map):
        """std::map<string, X> -> {khoá: 24 byte giá trị}; nút: trái +0, phải +8, khoá +0x20, giá trị +0x38"""
        _, goc, n = struct.unpack("<3Q", self.tho(dia_chi_map, 24))
        out, cho = {}, [goc]
        while cho and len(out) < min(n, 500):
            p = cho.pop()
            if not p: continue
            b = self.tho(p, 0x50)
            if b is None: break
            cho += struct.unpack("<2Q", b[:16])
            out[self.chu(b, 0x20)] = b[0x38:0x50]
        return out

    def json_so(self, off):
        """json object phẳng {tên: số} của nlohmann (loại ở +0: 1 = object, 5 / 6 = số nguyên)"""
        b = self.tho(self.goc + off, 16)
        if b[0] != 1: return {}
        return {k: struct.unpack_from("<q", v, 8)[0]
                for k, v in self.cay(struct.unpack_from("<Q", b, 8)[0]).items() if v[0] in (5, 6)}


def chup(pid, goc=None):
    with Doc(pid, goc) as d:
        s = {"goc": d.goc, "man": d.so(MAN, "i"), "het_tran": d.so(HET_TRAN, "B"), "gio": d.so(GIO, "d"),
             "con_lai": d.so(CON_LAI, "i"), "che_do": d.chu_tinh(CHE_DO), "map": d.chu_tinh(MA_MAP)}
        minh = d.chu_tinh(ID_MINH)
        luoi = []
        for h in d.vec(LUOI, 24):
            b, e = struct.unpack("<2Q", h[:16])
            raw = d.tho(b, e - b) if 0 < e - b <= 4096 else None
            luoi.append(struct.unpack(f"<{len(raw) // 4}i", raw) if raw else ())
        s["luoi"] = luoi
        s["soi"] = [struct.unpack("<3i", x) for x in d.vec(VEC_SOI, 12)]
        s["soi_con_ms"] = struct.unpack("<i", struct.pack("<I", (d.so(SOI_HET, "I") - d.so(GIO_GOI, "I")) & 0xffffffff))[0]
        s["kieu_bong"] = {k: d.chu(v) for k, v in d.cay(d.goc + MAP_BONG).items()}
        s["nguoi"] = []
        for e in d.vec(VEC_NGUOI, 0x158):
            i = lambda o: struct.unpack_from("<i", e, o)[0]
            f = lambda o: struct.unpack_from("<f", e, o)[0]
            pid_ng = d.chu(e, 0)
            s["nguoi"].append({"id": pid_ng, "ten": d.chu(e, 0x18), "minh": pid_ng == minh, "bong": i(0xac), "tam": i(0xb0),
                               "toc": i(0xb4), "da_bong": e[0xa4], "dam": e[0xa5], "nguyen": d.chu(e, 0xb8),
                               "nhot_s": round(f(0x94), 2), "radar_ms": i(0xd8), "khien_ms": i(0xdc), "s2hp": i(0x134)})
        s["bong"] = []
        for e in d.vec(VEC_BONG, 0x90):
            c, r = struct.unpack_from("<2i", e, 0)
            s["bong"].append({"o": (c, r), "id": struct.unpack_from("<q", e, 0x48)[0], "pw": struct.unpack_from("<i", e, 0x78)[0],
                              "minh_dung": e[0x50], "dieu_khien": e[0x5c], "kieu": d.chu(e, 0x30), "hb": d.chu(e, 0x60)})
        s["o_do"] = [d.chu(x) for x in d.vec(VEC_O, 24)]
        s["tui"] = d.json_so(TUI_CON)
        s["bay"] = [(*struct.unpack_from("<2i", e, 0), d.chu(e, 8), d.chu(e, 0x20), d.chu(e, 0x38)) for e in d.vec(VEC_BAY, 0x50)]
        b = d.tho(d.goc + BOSS, 0xb0)
        s["boss"] = None if not b[0] else {
            "loai": d.chu(b, 0x08), "ten": d.chu(b, 0x20), "trang_thai": d.chu(b, 0x38), "huong": d.chu(b, 0x50),
            "xy": struct.unpack_from("<2f", b, 0x68), "hp": struct.unpack_from("<2i", b, 0x7c),
            "bat_tu": b[0x88], "gian": b[0x89], "so_quai": len(d.vec(VEC_QUAI, 0x40))}
        return s


def o_luoi(s, c, r):
    return s["luoi"][r][c] if 0 <= r < len(s["luoi"]) and 0 <= c < len(s["luoi"][r]) else None


def dong_soi(s):
    return " ".join(f"({c},{r})={k}:{TEN_MON.get(k, '?')}" + ("" if o_luoi(s, c, r) == 2 else "[không còn thùng]")
                    for c, r, k in s["soi"]) or "(rỗng)"


def in_het(s):
    print(f"gốc {s['goc']:x}  màn {s['man']} ({TEN_MAN.get(s['man'], '?')})  chế độ {s['che_do']!r} map {s['map']!r}  "
          f"giờ {s['gio']:.1f} còn {s['con_lai']}  hết trận={s['het_tran']}")
    print(f"KÍNH SOI 0x7bd418: {len(s['soi'])} món, còn {s['soi_con_ms']} ms (âm = đã hết, dữ liệu cũ): {dong_soi(s)}")
    print("NGƯỜI:")
    for n in s["nguoi"]: print("  ", "*" if n["minh"] else " ", {k: v for k, v in n.items() if k != "minh"},
                               "kiểu bóng", s["kieu_bong"].get(n["id"]))
    print("BÓNG (pw = tầm, dự đoán > 0 khi mình đang bật Radar):")
    for b in s["bong"]: print("  ", b)
    print("Ô ĐỒ:", s["o_do"], "\nCÒN LẠI:", s["tui"], "\nBẪY:", s["bay"], "\nBOSS:", s["boss"])


def theo_doi(pid, giay):
    s = chup(pid); goc = s["goc"]; in_het(s)
    cu, pw_cu, t0 = {}, {}, time.time()
    while giay is None or time.time() - t0 < giay:
        s = chup(pid, goc)
        radar = next((n["radar_ms"] for n in s["nguoi"] if n["minh"]), 0)
        moi = {"màn": TEN_MAN.get(s["man"], s["man"]), "kính soi": (tuple(s["soi"]), s["soi_con_ms"] > 0),
               "radar": radar > 0, "còn lại": s["tui"], "hết trận": s["het_tran"]}
        for k, v in moi.items():
            if k in cu and cu[k] != v:
                chu = (f"còn {s['soi_con_ms']} ms: {dong_soi(s)}" if k == "kính soi" else f"{radar} ms" if k == "radar" else v)
                print(time.strftime("%H:%M:%S"), f"giờ {s['gio']:.1f} ĐỔI {k}: {chu}", flush=True)
        cu = moi
        for b in s["bong"]:
            if pw_cu.get(b["id"]) != b["pw"]:
                print(time.strftime("%H:%M:%S"), f"giờ {s['gio']:.1f} bóng {b['id']} ô {b['o']} pw={b['pw']} radar={radar} ms "
                      f"kiểu={b['kieu']!r} hb={b['hb']!r} mình đứng={b['minh_dung']}", flush=True)
        pw_cu = {b["id"]: b["pw"] for b in s["bong"]}
        time.sleep(0.1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pid", type=int, help="PID game (mở bằng dylib/mo_game.sh)")
    p.add_argument("--theo-doi", action="store_true", help="đọc liên tục, chỉ in khi có đổi")
    p.add_argument("--giay", type=float, default=None, help="dừng --theo-doi sau N giây")
    a = p.parse_args()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    if a.theo_doi: theo_doi(a.pid, a.giay)
    else: in_het(chup(a.pid))


if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: pass
