"""Đọc NHANH trạng thái trận từ bộ nhớ game (CHỈ ĐỌC): 1 kết nối socket giữ suốt, gộp nhiều lệnh đọc vào 1 lượt gửi.

    from doc_game import DocGame
    g = DocGame(pid); s = g.doc()      # dict (None nếu đọc trúng lúc game đang dựng lại dữ liệu)
    python doc_game.py PID             # đo nhịp đọc 3 s + in trạng thái 1 lần

s = {"t": giờ máy (perf_counter) lúc đọc xong, "gio": giây trận, "con": giây trận còn lại,
     "luoi": chuỗi 195 ký tự '0' sàn / '1' cứng / '2' thùng (ô (c, r) = luoi[r*15 + c]) hoặc None nếu đọc trúng lúc dựng lại,
     "xong": cờ trận đã xong, "man": màn hình (2 sảnh / 3 phòng / 4 trong trận), "soi_con": ms Kính soi còn (âm = hết),
     "nguoi": [dict ...], "bong": [(id, c, r, minh_dung, bay, pw, kiểu, x, y)], "tia": [(c, r, con, loai, huong)],
     "do": [(c, r, ma, dem_bay)], "soi": [(a, b, ma)],        # soi = vector 0x7bd418 (xem SO_DO.md mục 9)
     "goi": giờ game (ms) lúc nhận gói server gần nhất, "tho": {"nguoi" | "bong" | "tia" | "do" | "bay": [byte thô từng phần tử]},   # bay = bẫy
     Ô nhớ thêm 18/12/2026 (nghĩa theo bo_nho/TOAN_BO.md, CHƯA KIỂM: chạy kiem_o_moi.py; con trỏ rỗng / lạ -> [] / {} / None, không làm hỏng mẫu):
     "huong_nhan": (dx, dy) hướng game đang nhận, "gio_sv": giờ server (s), "tre_mang": độ trễ khứ hồi (s), "so_nhot": {id người: số lần bị nhốt},
     "bong_cho": [(c, r, hạn, số thứ tự lệnh)] bóng mình vừa bấm chưa xác nhận, "mon_nhat": [(mã, c, r, giờ)] món vừa bị nhặt,
     "het_dem": (giờ hết đếm ngược, số đang đếm), "sua_vt": (số gói sửa, số lần server sửa vị trí mình), "hieu_ung": [(id, tên hình, giờ, vòng)]}
     Giờ = giờ game ms, cùng đồng hồ với "goi".
Địa chỉ + ý nghĩa trường: ../bo_nho/NHAN_VAT.md, ../bo_nho/BONG_BAN.md, ../bo_nho/DO_THEM.md (pw = tầm, chỉ > 0 khi Radar?). Ô 40 px, bàn 15 cột x 13 hàng.
Socket dylib phục vụ 1 khách mỗi lúc: mỗi game chỉ 1 tiến trình được giữ DocGame.
"""
import math, socket, struct, sys, time

DAU_TINH, CO_TINH = 0x7bb3f0, 0x7bb568 - 0x7bb3f0      # gộp: lưới, người, bóng, tia, đồ, giờ trận, map số lần nhốt (1 lần đọc)
O_LUOI, O_NGUOI, O_BONG, O_TIA, O_DO, O_BAY = 0x00, 0x18, 0x30, 0x48, 0x60, 0x78
TEN_KHOI, KHOI, CO_KHOI = 0x7bb620, 0x7bb650, 0x2c           # tên hình khối (vector<string>), khối của map (hàng, cột, kiểu hình ...)
O_GIO, O_CON = 0x150, 0x158 - 0x00
VEC_SOI, ID_MINH = 0x7bd418, 0x7bce60
MON_NHAT, HIEU_UNG, BONG_CHO = 0x7bd238, 0x7bd310, 0x7bd6d0      # 3 vector, đọc gộp với VEC_SOI
HUONG_NHAN, HET_DEM, SUA_VT, TRE_MANG, SO_NHOT = 0x7bc418, 0x7bc4bc, 0x7bc4d8, 0x7b58c8, 0x7bb550
MAN, GIO_GOI, SOI_HET = 0x7bc3fc, 0x7bc4a0, 0x7bc4c8
TUI_CON, VEC_O, MAP_BONG = 0x7bcb30, 0x7bd430, 0x7bb498     # món còn lại (json), món ở từng ô, kiểu bóng từng người
CO_NGUOI, CO_BONG, CO_TIA, CO_DO, CO_SOI, CO_BAY = 0x158, 0x90, 0x38, 0x28, 12, 0x50
COT, HANG = 15, 13


def chuoi(b, o):
    """std::string ngắn libc++ arm64 (byte 23 = độ dài); chuỗi dài nằm ở heap -> None"""
    n = b[o + 23]
    return None if n & 0x80 else b[o:o + n].decode("utf-8", "replace")


def giai_nguoi(e, id_minh):
    x, y, x2, y2 = struct.unpack_from("<4f", e, 0x78)
    bong, suc, toc = struct.unpack_from("<3i", e, 0xac)
    return {"minh": chuoi(e, 0) == id_minh, "ten": chuoi(e, 0x18), "ma": chuoi(e, 0x30), "huong": chuoi(e, 0x48), "thu": chuoi(e, 0x60),
            "x": x, "y": y, "x2": x2, "y2": y2, "di": e[0xa0], "nhot": e[0xa1], "song": e[0xa2], "guc": e[0xa3],
            "bat_tu": e[0xa6], "khien": e[0xa7], "bong": bong, "suc": suc, "toc": toc, "hu": e[0xd0], "toi_da": e[0xd7],
            "radar": struct.unpack_from("<i", e, 0xd8)[0], "khien_ms": struct.unpack_from("<i", e, 0xdc)[0], "nguyen": chuoi(e, 0xb8), "id": chuoi(e, 0)}


class DocGame:
    def __init__(self, pid, cho=5.0):
        self.pid = int(pid)
        self.s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM); self.s.settimeout(cho)
        self.s.connect(f"/tmp/sacnuoc_bonho_{pid}.sock")
        self.f = self.s.makefile("rb", buffering=1 << 16)
        self.s.sendall(b"anh\n"); self.goc = None
        while True:
            d = self.f.readline().decode(errors="replace").rstrip("\n")
            if d in ("het", ""): break
            a, _, ten = d.split(" ", 2)
            if ten.endswith("/SacNuocOnline"): self.goc = int(a, 16)
        if self.goc is None: raise RuntimeError("không thấy gốc game SacNuocOnline")
        self.id_minh = None
        self.luoi_truoc = None  # lưới thô lượt trước: chỉ nhận lưới khi 2 lượt đọc liền giống hệt (game xoá rồi dựng lại lưới, đọc giữa chừng ra rác)
        self.nut = (b"", [])  # (tiêu đề map số lần nhốt, địa chỉ các nút) của lượt trước: nút map không dời chỗ nên đọc gộp được
        self.nhot, self.t_nhot = {}, -1.0      # số lần nhốt: đọc mỗi 30 ms là đủ
        self.chu_dai = {}     # byte thô hiệu ứng -> tên hình dài (nằm ở heap)
        self.hang = None      # con trỏ 13 hàng lưới của lượt trước (đọc cùng lượt với bóng)

    def dong(self):
        try: self.f.close(); self.s.close()
        except OSError: pass

    def doc_nhieu(self, ds):
        """[(địa chỉ, n)] -> [bytes | None], gửi 1 lượt"""
        self.s.sendall(b"".join(b"doc %x %d\n" % (a, n) for a, n in ds))
        out = []
        for _ in ds:
            k = struct.unpack("<q", self.f.read(8))[0]
            out.append(self.f.read(k) if k > 0 else None)
        return out

    @staticmethod
    def _vec(b, o, co, toi_da):
        dau, cuoi = struct.unpack_from("<2Q", b, o)
        n, du = divmod(cuoi - dau, co) if cuoi >= dau else (-1, 0)
        return (dau, n) if not du and 0 <= n <= toi_da else (0, -1)

    @staticmethod
    def _vec_them(b, o, co, toi_da):
        """như _vec nhưng con trỏ rỗng / lạ / quá dài -> không có phần tử"""
        dau, cuoi = struct.unpack_from("<2Q", b, o); n, du = divmod(cuoi - dau, co) if cuoi >= dau > 0x10000 else (0, 0)
        return (dau, n) if not du and 0 < n <= toi_da else (0, 0)

    def _nut_nhot(self, dau):
        """địa chỉ các nút của map<id, i32> số lần nhốt; dau = 24 byte (nút đầu, gốc, số nút). Chỉ đi lại cây khi tiêu đề đổi."""
        if dau != self.nut[0]:
            _, goc, n = struct.unpack("<3Q", dau); ds = []; cho = [goc] if 0 < n <= 16 else []
            while cho and len(ds) <= 16:
                cho = [p for p in cho if p > 0x10000 and not p & 7]; r = self.doc_nhieu([(p, 16) for p in cho]) if cho else []
                ds += [p for p, b in zip(cho, r) if b]; cho = [q for b in r if b for q in struct.unpack("<2Q", b) if q]
            self.nut = (dau, ds if len(ds) == n else [])
        return self.nut[1]

    def _them(self, m, mang, v):
        """giải các ô nhớ thêm; m = vùng MAN.., mang = 16 byte TRE_MANG, v = byte thô 3 vector đã đọc (None nếu hỏng)"""
        so = lambda x: x if math.isfinite(x) else None; hu = []
        for i in range(len(v["hieu_ung"] or b"") // 0x38):
            e = v["hieu_ung"][i * 0x38:(i + 1) * 0x38]; hinh = chuoi(e, 0x18)
            if hinh is None:
                hinh = self.chu_dai.get(e)
                if hinh is None:
                    p, n = struct.unpack_from("<2Q", e, 0x18); d = self.doc_nhieu([(p, n)])[0] if p > 0x10000 and 0 < n <= 200 else None
                    if len(self.chu_dai) > 300: self.chu_dai.clear()
                    hinh = self.chu_dai[e] = d.decode("utf-8", "replace") if d else "?"
            hu.append((chuoi(e, 0) or "?", hinh) + struct.unpack_from("<Ii", e, 0x30))
        tre, gio = struct.unpack("<2d", mang) if mang else (math.nan, math.nan)
        return {"huong_nhan": struct.unpack_from("<2i", m, HUONG_NHAN - MAN), "gio_sv": so(gio), "tre_mang": so(tre), "so_nhot": self.nhot,
                "bong_cho": [tuple(x) for x in struct.iter_unpack("<2iI4xq", v["bong_cho"] or b"")], "mon_nhat": [tuple(x) for x in struct.iter_unpack("<3iI", v["mon_nhat"] or b"")],
                "het_dem": struct.unpack_from("<Ii", m, HET_DEM - MAN), "sua_vt": struct.unpack_from("<2i", m, SUA_VT - MAN), "hieu_ung": hu}

    def doc(self):
        dau_lenh = [(self.goc + DAU_TINH, CO_TINH), (self.goc + MON_NHAT, BONG_CHO + 16 - MON_NHAT), (self.goc + MAN, SUA_VT + 8 - MAN), (self.goc + TRE_MANG, 16)]
        if self.id_minh is None: dau_lenh.append((self.goc + ID_MINH, 24))
        r = self.doc_nhieu(dau_lenh); tinh, bs = r[0], r[1]
        vung_man, mang = r[2], r[3]
        if len(r) > 4: self.id_minh = chuoi(r[4], 0)
        man, = struct.unpack_from("<i", r[2], 0); goi, = struct.unpack_from("<I", r[2], GIO_GOI - MAN); het, = struct.unpack_from("<I", r[2], SOI_HET - MAN)
        v = {"nguoi": self._vec(tinh, O_NGUOI, CO_NGUOI, 16), "bong": self._vec(tinh, O_BONG, CO_BONG, 120),
             "tia": self._vec(tinh, O_TIA, CO_TIA, 600), "do": self._vec(tinh, O_DO, CO_DO, 600), "soi": self._vec(bs, VEC_SOI - MON_NHAT, CO_SOI, 195), "bay": self._vec(tinh, O_BAY, CO_BAY, 195)}
        co = {"nguoi": CO_NGUOI, "bong": CO_BONG, "tia": CO_TIA, "do": CO_DO, "soi": CO_SOI, "bay": CO_BAY}
        if any(n < 0 for _, n in v.values()): return None
        lenh = [(a, n * co[k]) for k, (a, n) in v.items() if n]
        vl, nl = self._vec(tinh, O_LUOI, 24, HANG)
        if nl == HANG: lenh.append((vl, HANG * 24))
        if self.hang: lenh += [(a, COT * 4) for a in self.hang]
        vt = {"mon_nhat": self._vec_them(bs, 0, 0x10, 200), "bong_cho": self._vec_them(bs, BONG_CHO - MON_NHAT, 0x18, 32), "hieu_ung": self._vec_them(bs, HIEU_UNG - MON_NHAT, 0x38, 100)}
        n_cu = len(lenh); toi = time.perf_counter() - self.t_nhot > 0.03; nut = self._nut_nhot(tinh[SO_NHOT - DAU_TINH:SO_NHOT - DAU_TINH + 24]) if toi else []
        them = [(a, n * c) for (a, n), c in zip(vt.values(), (0x10, 0x18, 0x38)) if n] + [(p, 0x40) for p in nut]; lenh += them
        lenh.append((self.goc + DAU_TINH, 0x90))     # đọc lại tiêu đề: vector đổi giữa chừng thì bỏ mẫu này
        r = self.doc_nhieu(lenh); t = time.perf_counter()
        if r[-1] is None or r[-1] != tinh[:0x90]: return None
        rt = r[n_cu:n_cu + len(them)]; r = r[:n_cu]; vt = {k: rt.pop(0) if n else None for k, (a, n) in vt.items()}
        d = {}; i = 0
        for k, (a, n) in v.items():
            if n:
                if r[i] is None: return None
                c = co[k]; d[k] = [r[i][j * c:(j + 1) * c] for j in range(n)]; i += 1
            else: d[k] = []
        if toi: self.nhot = {chuoi(e, 0x20) or "?": struct.unpack_from("<i", e, 0x38)[0] for e in rt if e}; self.t_nhot = t
        luoi = None
        if nl == HANG and r[i] is not None:
            hang = [struct.unpack_from("<2Q", r[i], 24 * h) for h in range(HANG)]; i += 1
            moi = [a for a, b in hang] if all(b - a == COT * 4 for a, b in hang) else None
            if moi and moi == self.hang and all(x is not None for x in r[i:i + HANG]):
                o = struct.unpack(f"<{HANG * COT}i", b"".join(r[i:i + HANG]))
                if o == self.luoi_truoc and all(x in (0, 1, 2) for x in o): luoi = "".join(map(str, o))
                self.luoi_truoc = o
            self.hang = moi
        return {"t": t, "gio": struct.unpack_from("<d", tinh, O_GIO)[0], "con": struct.unpack_from("<i", tinh, O_CON)[0], "luoi": luoi,
                "xong": tinh[0x7bb54c - DAU_TINH], "man": man, "soi_con": (het - goi + (1 << 31)) % (1 << 32) - (1 << 31),
                "nguoi": [giai_nguoi(e, self.id_minh) for e in d["nguoi"]],
                "bong": [(struct.unpack_from("<i", e, 0x48)[0],) + struct.unpack_from("<2i", e, 0) + (e[0x50], e[0x14], struct.unpack_from("<i", e, 0x78)[0], chuoi(e, 0x30))
                         + struct.unpack_from("<2f", e, 0x0c) for e in d["bong"]],
                "tia": [struct.unpack_from("<2if2i", e, 0) for e in d["tia"]],
                "do": [struct.unpack_from("<3i", e, 0) + (struct.unpack_from("<i", e, 0x14)[0],) for e in d["do"]],
                "soi": [struct.unpack("<3i", e) for e in d["soi"]], "goi": goi, "tho": {k: d[k] for k in ("nguoi", "bong", "tia", "do", "bay")},
                **self._them(vung_man, mang, vt)}


    # ---- đọc thưa (mỗi ~0,3 s hoặc 1 lần đầu trận) ----
    def _chu(self, b, o=0):
        if not b[o + 23] & 0x80: return chuoi(b, o)
        p, n = struct.unpack_from("<2Q", b, o); d = self.doc_nhieu([(p, min(n, 256))])[0] if n else b""
        return (d or b"?").decode("utf-8", "replace")

    def _cay(self, dia_chi):
        """std::map<string, X> -> {khoá: 24 byte giá trị}"""
        _, goc, n = struct.unpack("<3Q", self.doc_nhieu([(dia_chi, 24)])[0]); out, cho = {}, [goc]
        while cho and len(out) < min(n, 200):
            p = cho.pop(); b = self.doc_nhieu([(p, 0x50)])[0] if p else None
            if b is None: continue
            cho += struct.unpack_from("<2Q", b, 0); out[self._chu(b, 0x20)] = b[0x38:0x50]
        return out

    def tui(self):
        """{tên món: số còn lại} trong trận"""
        b = self.doc_nhieu([(self.goc + TUI_CON, 16)])[0]
        if b[0] != 1: return {}
        return {k: struct.unpack_from("<q", v, 8)[0] for k, v in self._cay(struct.unpack_from("<Q", b, 8)[0]).items() if v[0] in (5, 6)}

    def o_do(self):
        """[tên món ở từng ô] (ô 1-8 rồi 4 cụm góc)"""
        dau, n = self._vec(self.doc_nhieu([(self.goc + VEC_O, 16)])[0], 0, 24, 64)
        b = self.doc_nhieu([(dau, n * 24)])[0] if n > 0 else b""
        return [self._chu(b, 24 * i) for i in range(len(b) // 24)]

    ten_mon = None
    def o_ctrl(self):
        """tên món đang ở ô Ctrl | None. 0x7b5804: 2 số i32 = chỉ số vào bảng 39 tên món ở 0x7b5b18; dùng số thứ HAI, âm thì số thứ nhất (SO_DO.md mục H; chuyển từ nao_pro/vong_pro.py). CHỈ ĐỌC"""
        if self.ten_mon is None:
            q = self.doc_nhieu([(self.goc + 0x7b5b18, 39 * 8)])[0]
            if not q: return None
            t = []
            for a in struct.unpack("<39Q", q): b = self.doc_nhieu([(a, 24)])[0] if a > 0x10000 else None; t.append(b.split(b"\0")[0].decode("ascii", "replace") if b else "?")
            self.ten_mon = t
        b = self.doc_nhieu([(self.goc + 0x7b5804, 8)])[0]
        if not b: return None
        x, y = struct.unpack("<2i", b); k = y if y >= 0 else x; return self.ten_mon[k] if 0 <= k < len(self.ten_mon) else None

    def khoi_tho(self):
        """(số tên, [byte thô 0x2c của từng khối]): i32 hàng, cột, kiểu hình ở +0, +4, +8 (chỉ số vào ten_khoi)"""
        a, b = self.doc_nhieu([(self.goc + TEN_KHOI, 16), (self.goc + KHOI, 16)]); dau, n = self._vec(b, 0, CO_KHOI, 400)
        d = self.doc_nhieu([(dau, n * CO_KHOI)])[0] if n > 0 else b""
        return self._vec(a, 0, 24, 400)[1], [d[i:i + CO_KHOI] for i in range(0, len(d or b""), CO_KHOI)]

    def ten_khoi(self):
        dau, n = self._vec(self.doc_nhieu([(self.goc + TEN_KHOI, 16)])[0], 0, 24, 400); b = self.doc_nhieu([(dau, n * 24)])[0] if n > 0 else b""
        return [self._chu(b, 24 * i) for i in range(len(b) // 24)]

    def kieu_bong(self):
        """{id người: kiểu bóng}"""
        return {k: self._chu(v) for k, v in self._cay(self.goc + MAP_BONG).items()}


def main(a):
    g = DocGame(int(a[0])); ds = []; hong = 0; s = None
    t0 = time.perf_counter()
    while time.perf_counter() - t0 < 3:
        t = time.perf_counter(); x = g.doc(); ds.append(time.perf_counter() - t)
        if x is None: hong += 1
        else: s = x
    ds.sort(); n = len(ds)
    print(f"{n / 3:.0f} lần/s, trung vị {ds[n // 2] * 1000:.2f} ms, p90 {ds[int(n * .9)] * 1000:.2f} ms, lớn nhất {ds[-1] * 1000:.1f} ms, hỏng {hong}")
    if s:
        for k, v in s.items():
            if k == "luoi" and v: print("\n".join(v[r * COT:(r + 1) * COT] for r in range(HANG)))
            else: print(k, v)
    print("túi", g.tui(), "\nô", g.o_do(), "\nkiểu bóng", g.kieu_bong())


if __name__ == "__main__": main(sys.argv[1:])
