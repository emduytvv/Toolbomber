"""Đọc BÀN + BÓNG + TIA + ĐỒ RƠI từ bộ nhớ game (CHỈ ĐỌC). Ghi chú: Bot_auto/bo_nho/BONG_BAN.md.

    bong_ban.py PID                 in bàn dạng chữ mỗi 0,5 s (Ctrl+C dừng)
    bong_ban.py PID --chu-ky 0.2    đổi chu kỳ
    bong_ban.py PID --mot-lan       in 1 lần rồi thôi
    bong_ban.py PID --json          mỗi chu kỳ 1 dòng JSON (cho tool khác đọc)

Dùng trong code:
    from bong_ban import DocBan
    d = DocBan(pid); s = d.doc()      # dict hoặc None (không trong trận / chưa dựng bàn)
    s["luoi"][hang][cot]: 0 sàn, 1 cứng, 2 thùng (phá được)
    s["bong"]: [{"o": (cot, hang), "id", "tuoi", "no_sau", "chu", "tam", "dung_tren"}]
    s["tia"]:  [{"o": (cot, hang), "con": giây còn, "loai": 0 tâm / 1 thân / 2 đầu, "huong": 0 trái / 1 lên / 2 phải / 3 xuống}]
    s["do"]:   [{"o": (cot, hang), "ma": mã món, "ten": tên (nếu đã biết), "bay": True khi đang bay}]
Ô viết (cột, hàng) như bot (p0 = cột, p1 = hàng); bàn 15 cột × 13 hàng; ô 40 px.

Mọi địa chỉ là gốc game (lệnh `anh`, dòng SacNuocOnline) + offset tĩnh trong __DATA/__bss của game 3.0.1:
không cần dò lại khi mở lại game / sang trận mới (đã kiểm 2 tiến trình, nhiều trận). Game cập nhật bản mới thì dò lại
(BONG_BAN.md mục "Dò lại").
Socket dylib phục vụ 1 khách mỗi lúc: mỗi lần đọc mở kết nối rồi đóng ngay (~ vài ms).
"""
import json, os, struct, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bo_nho import BoNho

# offset tĩnh (gốc game + ...), game 3.0.1 Mac, đo 18/12/2026
VEC_NGUOI = 0x7bb408   # vector<NguoiChoi> phần tử 0x158 (NHAN_VAT.md)
VEC_BONG = 0x7bb420    # vector<Bong>      phần tử 0x90
VEC_TIA = 0x7bb438     # vector<Tia>       phần tử 0x38
VEC_DO = 0x7bb450      # vector<DoRoi>     phần tử 0x28
LUOI = 0x7bb3f0        # vector<vector<int>> 13 hàng × 15: 0 sàn / 1 cứng / 2 thùng (server gửi "grid")
LUOI_SAN = 0x7bb638    # vector<vector<int>> 13 × 15: kiểu gạch nền (chỉ để vẽ)
DS_KHOI = 0x7bb650     # vector<Khoi> phần tử 0x2c: (hàng, cột, kiểu, 'B1'/'S1'...) = khối của map lúc dựng (không xoá khi vỡ)
GIO = 0x7bb540         # f64 giây trận (về 0 lúc trận mới)
CON_LAI = 0x7bb548     # i32 giây trận còn lại (180 -> 0)
ID_MINH = 0x7bce60     # std::string id của mình (so với +0x00 của phần tử người chơi)

SO_HANG, SO_COT = 13, 15
NO_SAU = 2.93          # bóng nằm trên bàn ~2,93 s rồi nổ (đo 140+ quả, 2,90–2,98 s; nổ dây chuyền thì sớm hơn)
# mã món (trường "kind" của đồ rơi) -> tên; đo bằng cách nhặt (chỉ số mình tăng) + log bot, xem BONG_BAN.md
# 1-3: xác nhận bằng chỉ số mình tăng khi nhặt (+0xac / +0xb0 / +0xb4); còn lại: nhìn hình trên ảnh bot ghi (18/12, Xứ Kẹo 6)
TEN_DO = {1: "bom", 2: "nuoc", 3: "giay", 4: "ultra", 5: "giay_xanh", 7: "cu", 8: "rua", 9: "dia_bay", 10: "ma",
          11: "quy_tim", 12: "quy_tim", 14: "rua", 17: "quy_xanh", 33: "tui_xanh", 34: "tui_tim"}


def _chuoi(raw):
    """std::string libc++ arm64 24 byte: chuỗi ngắn (byte 23 = độ dài)"""
    n = raw[23]
    if n & 0x80: return None
    return raw[:n].decode("utf-8", "replace")


class DocBan:
    def __init__(self, pid):
        self.pid = pid
        bn = self._ket_noi()
        try:
            self.goc = next(a for a, tr, t in bn.anh() if t.endswith("/SacNuocOnline"))
        finally:
            bn.s.close()
        self.thay_bong = {}     # id bóng -> (giờ trận lúc thấy đầu, ô, chủ, tầm)
        self.gio_cu = None
        self.da_doc = False     # lần đọc đầu: bóng nằm sẵn thì không biết tuổi (tuoi / no_sau = None)

    def _ket_noi(self):
        for k in range(100):
            try: return BoNho(self.pid)
            except (ConnectionRefusedError, FileNotFoundError): time.sleep(0.02)
        raise RuntimeError(f"không kết nối được socket dylib của PID {self.pid}")

    def _vec(self, bn, off, co):
        b, e, c = struct.unpack("<3Q", bn.doc(self.goc + off, 24))
        if e < b or (e - b) % co or e - b > 1 << 20: return None
        if e == b: return []
        raw = bn.doc(b, e - b)
        if raw is None: return None
        return [raw[i:i + co] for i in range(0, len(raw), co)]

    def _luoi(self, bn, off):
        hang = self._vec(bn, off, 24)
        if not hang or len(hang) != SO_HANG: return None
        out = []
        for h in hang:
            rb, re_, rc = struct.unpack("<3Q", h)
            if re_ - rb != SO_COT * 4: return None
            raw = bn.doc(rb, re_ - rb)
            if raw is None: return None
            out.append(list(struct.unpack(f"<{SO_COT}i", raw)))
        return out

    def _luoi_chac(self, bn):
        """server gửi "grid" thì game xoá rồi dựng lại lưới: đọc đúng lúc đó ra hàng lệch / rác -> đọc 2 lần liền
        nhau, chỉ nhận khi giống hệt và mọi ô thuộc {0, 1, 2} (thử tối đa 4 lần)"""
        for k in range(4):
            a = self._luoi(bn, LUOI); b = self._luoi(bn, LUOI)
            if a is not None and a == b and all(v in (0, 1, 2) for row in a for v in row): return a
        return None

    def doc(self):
        bn = self._ket_noi()
        try:
            gio = struct.unpack("<d", bn.doc(self.goc + GIO, 8))[0]
            con_lai = struct.unpack("<i", bn.doc(self.goc + CON_LAI, 4))[0]
            luoi = self._luoi_chac(bn)
            bong = self._vec(bn, VEC_BONG, 0x90)
            tia = self._vec(bn, VEC_TIA, 0x38)
            do = self._vec(bn, VEC_DO, 0x28)
            nguoi = self._vec(bn, VEC_NGUOI, 0x158)
            id_minh = _chuoi(bn.doc(self.goc + ID_MINH, 24))
        finally:
            bn.s.close()
        if luoi is None or bong is None or tia is None or do is None: return None
        # trận mới: đồng hồ lùi -> quên bóng cũ
        if self.gio_cu is not None and gio < self.gio_cu - 0.5:
            self.thay_bong = {}
        self.gio_cu = gio
        ng = []
        for i, e in enumerate(nguoi or []):
            x, y = struct.unpack("<2f", e[0x78:0x80])
            ng.append({"stt": i, "minh": _chuoi(e[0:24]) == id_minh, "ten": _chuoi(e[0x18:0x30]),
                       "p": (round(x / 40, 2), round(y / 40, 2)), "o": (int(x // 40), int(y // 40)),
                       "song": e[0xa2] == 1 and e[0xa3] == 0, "bi_nhot": e[0xa1] == 1,
                       "tam": struct.unpack("<i", e[0xb0:0xb4])[0]})
        ds_bong, con = [], set()
        for e in bong:
            c, r = struct.unpack("<2i", e[:8])
            bid = struct.unpack("<i", e[0x48:0x4c])[0]
            con.add(bid)
            if bid not in self.thay_bong:
                # chủ = người sống gần tâm ô nhất (< 1 ô) lúc bóng mới xuất hiện (bóng không ghi chủ)
                gan = sorted((abs(n["p"][0] - c - 0.5) + abs(n["p"][1] - r - 0.5), n["stt"]) for n in ng if n["song"])
                chu = gan[0][1] if gan and gan[0][0] < 1.0 else None
                tam = next((n["tam"] for n in ng if n["stt"] == chu and n["tam"] > 0), None)
                # bóng đã nằm sẵn ở lần đọc ĐẦU TIÊN (bắt đầu đọc giữa trận): không biết tuổi
                t0 = gio if self.da_doc else None
                self.thay_bong[bid] = (t0, (c, r), chu, tam)
            t0, _, chu, tam = self.thay_bong[bid]
            tuoi = None if t0 is None else round(gio - t0, 2)
            ds_bong.append({"o": (c, r), "id": bid, "tuoi": tuoi,
                            "no_sau": None if tuoi is None else round(max(0.0, NO_SAU - tuoi), 2),
                            "chu": chu, "tam": tam, "dung_tren": e[0x50] == 1, "bay": e[0x14] == 1})
        self.da_doc = True
        for bid in list(self.thay_bong):
            if bid not in con: del self.thay_bong[bid]
        ds_tia = []
        for e in tia:
            c, r, con_s, loai, huong = struct.unpack("<2if2i", e[:20])
            ds_tia.append({"o": (c, r), "con": round(con_s, 2), "loai": loai, "huong": huong})
        ds_do = []
        for e in do:
            c, r, ma = struct.unpack("<3i", e[:12])
            dem = struct.unpack("<i", e[0x14:0x18])[0]
            ds_do.append({"o": (c, r), "ma": ma, "ten": TEN_DO.get(ma), "bay": dem > 0})
        return {"gio": round(gio, 2), "con_lai": con_lai, "luoi": luoi, "bong": ds_bong, "tia": ds_tia,
                "do": ds_do, "nguoi": ng}


KY_DO = {"bom": "b", "nuoc": "n", "giay": "g", "ultra": "u", "giay_xanh": "k", "cu": "c", "rua": "r", "dia_bay": "d",
         "ma": "m", "quy_tim": "q", "quy_xanh": "v", "tui_xanh": "t", "tui_tim": "t"}


def ve(s):
    """bàn dạng chữ: # cứng, x thùng, . sàn, O bóng, ~ tia, chữ thường = đồ rơi (? = mã chưa biết), M mình, 1-4 máy"""
    g = [["." if v == 0 else "#" if v == 1 else "x" if v == 2 else "?" for v in row] for row in s["luoi"]]
    for d in s["do"]:
        c, r = d["o"]
        if 0 <= r < SO_HANG and 0 <= c < SO_COT: g[r][c] = KY_DO.get(d["ten"], "?")
    for t in s["tia"]:
        c, r = t["o"]
        if 0 <= r < SO_HANG and 0 <= c < SO_COT: g[r][c] = "~"
    for b in s["bong"]:
        c, r = b["o"]
        if 0 <= r < SO_HANG and 0 <= c < SO_COT: g[r][c] = "O"
    for n in s["nguoi"]:
        if not n["song"]: continue
        c, r = n["o"]
        if 0 <= r < SO_HANG and 0 <= c < SO_COT: g[r][c] = "M" if n["minh"] else str(n["stt"])
    dong = [f"giờ trận {s['gio']:.2f} s (còn {s['con_lai']} s)  thùng {sum(v == 2 for row in s['luoi'] for v in row)}"]
    dong += ["   " + "".join(f"{c % 10}" for c in range(SO_COT))]
    dong += [f"{r:2d} " + "".join(row) for r, row in enumerate(g)]
    for b in s["bong"]:
        ns = "?" if b["no_sau"] is None else f"{b['no_sau']:.2f}"
        dong.append(f"bóng {b['o']} id {b['id']} nổ sau {ns} s chủ {b['chu']} tầm {b['tam']}"
                    + (" (chủ còn đứng trên)" if b["dung_tren"] else "") + (" (đang bay)" if b["bay"] else ""))
    if s["tia"]:
        dong.append("tia: " + " ".join(f"{t['o'][0]},{t['o'][1]}:{t['con']:.2f}" for t in s["tia"]))
    if s["do"]:
        dong.append("đồ: " + " ".join(f"{d['o'][0]},{d['o'][1]}:{d['ten'] or d['ma']}" for d in s["do"]))
    return "\n".join(dong)


def main(a):
    if not a: print(__doc__); return
    pid = int(a[0])
    chu_ky = float(a[a.index("--chu-ky") + 1]) if "--chu-ky" in a else 0.5
    d = DocBan(pid)
    in_luc = 0.0
    while True:   # đọc mỗi 0,1 s (để biết lúc bóng mới xuất hiện + chủ bóng), in mỗi chu_ky
        t = time.time()
        s = d.doc()
        if t >= in_luc or "--mot-lan" in a:
            in_luc = t + chu_ky
            if "--json" in a: print(json.dumps(s, ensure_ascii=False), flush=True)
            elif s is None: print(time.strftime("%H:%M:%S"), "không đọc được bàn (ngoài trận?)", flush=True)
            else: print(time.strftime("%H:%M:%S"), ve(s), "", sep="\n", flush=True)
            if "--mot-lan" in a: return
        time.sleep(max(0.0, 0.1 - (time.time() - t)))

if __name__ == "__main__":
    try: main(sys.argv[1:])
    except KeyboardInterrupt: pass
