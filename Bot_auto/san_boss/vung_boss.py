"""Đọc THÔ (CHỈ ĐỌC) các vùng boss / chế độ chơi + nhận loại bàn. Offset: bo_nho/TOAN_BO.md mục 3-4.

    v = VungBoss(doc_game); d = v.doc()        # {"tinh": {tên: bytes}, "vec": {tên: [bytes]}, "chu": {...}}
    ten_che_do(d), nhan_ban(s, d, dong_doi)     # -> ("thuong" | "boss" | "chua_ro", lý do)
    python vung_boss.py PID                    # in 1 lần (chiếm socket vài ms)
"""
import os, struct, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "do_dac"))

TINH = {"boss": (0x7bb308, 0xb0), "sf_hiep": (0x7bb568, 0xb0), "ncap": (0x7be640, 0x60), "seal": (0x7bfaa8, 0xa0), "vng": (0x7c14c0, 0x100), "phan": (0x7bc4a8, 16)}
VEC = {"mobs": (0x7bb3b8, 0x40, 64), "quai": (0x7c1520, 0xc8, 64), "xoay": (0x7bd358, 0x10, 64), "lua_s2": (0x7bd3a0, 0x10, 64)}     # 2 cái cuối: cỡ phần tử chưa biết, chỉ lấy để xem có gì
CHU = {"mode": 0x7bb3d8, "nhan_map": 0x7bb668, "nhac": 0x7bb680, "ma_map": 0x7bb698, "ma_phong": 0x7bd100}
TEN_BOSS = ("dark", "hero", "fighter", "chiến binh", "truyền thuyết", "võ sĩ", "huyền thoại", "boss")


class VungBoss:
    def __init__(self, g): self.g = g
    def doc(self):
        g = self.g; ten = list(TINH) + list(VEC) + list(CHU)
        r = dict(zip(ten, g.doc_nhieu([(g.goc + a, n) for a, n in TINH.values()] + [(g.goc + a, 16) for a, *_ in VEC.values()] + [(g.goc + a, 24) for a in CHU.values()])))
        vec = {}; hoi = []
        for k, (_, co, td) in VEC.items():
            dau, n = g._vec_them(r[k], 0, co, td) if r[k] else (0, 0); vec[k] = []
            if n: hoi.append((k, dau, n * co, co))
        for (k, _, _, co), b in zip(hoi, g.doc_nhieu([(a, n) for _, a, n, _ in hoi]) if hoi else ()): vec[k] = [b[i:i + co] for i in range(0, len(b), co)] if b else []
        return {"tinh": {k: r[k] or b"" for k in TINH}, "vec": vec, "chu": {k: g._chu(r[k]) if r[k] else "" for k in CHU}}


def doc_json(g, dia_chi, sau=0):
    """json nlohmann (16 byte: loại +0, giá trị / con trỏ +8) -> đối tượng Python; hỏng / quá sâu -> None"""
    return _json(g, g.doc_nhieu([(dia_chi, 16)])[0], sau)


def _json(g, b, sau):
    if not b or sau > 6: return None
    loai, v = b[0], b[8:16]; p = struct.unpack("<Q", v)[0]
    if loai in (4, 5, 6, 7): return bool(v[0]) if loai == 4 else struct.unpack({5: "<q", 6: "<Q", 7: "<d"}[loai], v)[0]
    if loai not in (1, 2, 3) or p < 0x10000: return None
    if loai == 1: return {k: _json(g, x, sau + 1) for k, x in g._cay(p).items()}
    b = g.doc_nhieu([(p, 24)])[0]
    if not b: return None
    if loai == 3: return g._chu(b)
    dau, n = g._vec_them(b, 0, 16, 200); d = g.doc_nhieu([(dau, n * 16)])[0] if n else b""
    return [_json(g, d[i:i + 16], sau + 1) for i in range(0, len(d or b""), 16)]


def doc_phong(g):
    """phòng đang ở (0x7bca58) -> {"room": {...}, "players": [...]} hoặc None"""
    try: p = doc_json(g, g.goc + 0x7bca58)
    except (struct.error, TypeError, UnicodeDecodeError): return None
    r = (p or {}).get("room"); n = (p or {}).get("players")            # đọc trúng lúc game đang thay gói phòng -> thiếu khoá: bỏ
    du = isinstance(r, dict) and all(isinstance(r.get(k), str) for k in ("code", "mode", "state")) and isinstance(n, list) and all(isinstance(x, dict) and isinstance(x.get("name"), str) and "ready" in x and "team" in x and "cid" in x for x in n)
    return p if du else None


def chuoi(b, o):
    n = b[o + 23]; return "~" if n & 0x80 else b[o:o + n].decode("utf-8", "replace")


def in_boss(b):
    """vùng boss chung 0x7bb308 (DO_THEM.md)"""
    x, y = struct.unpack_from("<2f", b, 0x68); hp, hm, san = struct.unpack_from("<3i", b, 0x7c)
    return {"co": b[0], "kind": chuoi(b, 8), "ten": chuoi(b, 0x20), "st": chuoi(b, 0x38), "huong": chuoi(b, 0x50), "x": round(x, 1), "y": round(y, 1), "hp": hp, "max": hm, "inv": b[0x88], "gian": b[0x89]}


def nhan_ban(s, d, dong_doi):
    """loại bàn theo bộ nhớ. dong_doi = tên các nick của mình. Chỉ kết luận "thuong" khi MỌI dấu đều sạch; còn lại "chua_ro" (ở lại)."""
    ngoai = [n["ten"] for n in s["nguoi"] if n["ten"] not in dong_doi and str(n.get("ma") or "").startswith("C")]      # mã C.. = nhân vật của NGƯỜI CHƠI khác lọt vào phòng (20/12 01:58: chupedan2), boss là N..
    la = [n["ten"] for n in s["nguoi"] if n["ten"] not in dong_doi and n["ten"] not in ngoai]; dau = []
    if la: dau.append(f"có người lạ trong danh sách: {la}")
    for k in ("boss", "ncap", "seal", "vng"):
        if d["tinh"][k][:1] not in (b"\0", b""): dau.append(f"vùng {k} bật")
    for k in ("mobs", "quai"):
        if d["vec"][k]: dau.append(f"{len(d['vec'][k])} con trong {k}")
    chu = " ".join(d["chu"][k] for k in ("mode", "nhan_map", "ma_map")).lower()
    if any(t in chu for t in TEN_BOSS) or "mons2" in chu: dau.append("tên map / chế độ: " + chu)
    if dau: return "boss", "; ".join(dau)
    sach = not d["chu"]["nhan_map"] and not d["chu"]["ma_map"] and d["chu"]["mode"] == "FFA" and d["tinh"]["phan"][:4] == b"\0" * 4
    if sach and ngoai and all(t in [n["ten"] for n in s["nguoi"]] for t in dong_doi): return "thuong", f"bàn thường, có người chơi lạ lọt vào phòng: {ngoai}"      # ra, tạo phòng khác
    if sach and sorted(n["ten"] for n in s["nguoi"]) == sorted(dong_doi): return "thuong", f"chỉ {len(dong_doi)} nick mình, chế độ FFA, nhãn map + mã map rỗng, mọi vùng boss tắt"      # chữ ký đo 19/12/2026 05:31
    return "chua_ro", f"{len(s['nguoi'])} người, {d['chu']}"


if __name__ == "__main__":
    from doc_game import DocGame
    g = DocGame(int(sys.argv[1]))
    try:
        s = g.doc(); d = VungBoss(g).doc(); print("màn", s and s["man"], "chữ", d["chu"]); print("người", [(n["ten"], n["ma"], n["bong"], n["suc"], n["toc"]) for n in s["nguoi"]] if s else None)
        for k, b in d["tinh"].items(): print(k, b[:0x60].hex(" ", 8))
        print("boss", in_boss(d["tinh"]["boss"])); print({k: len(v) for k, v in d["vec"].items()}); print(nhan_ban(s, d, ("MxD", "xyztt")))
    finally: g.dong()
