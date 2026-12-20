"""TRẬN SẠCH HAY KHÔNG (điều kiện mạng / máy), chỉ đọc BẢN GHI, chỉ dùng số BỘ NHỚ (không dùng ngưỡng của não). Ngưỡng: cham/quy_tac.json["sach"].

    python cham/sach_mang.py FILE.jsonl.gz ...       in 1 dòng / trận; mã thoát 0 nếu mọi trận sạch, 1 nếu có trận không sạch
    mot(f) -> {"sach", "tre_p50", "tre_p95", "lech_p95", "im_goi", "sua_vt", "dut_60", "dut_max", "ly_do": [...]}

tre       = s["tre_mang"]: độ trễ khứ hồi game tự đo (0x7b58c8), lấy mọi mẫu trong trận (0,5 s < giờ < 179 s)
lech      = |x - x2| + |y - y2| của mình (hình vẽ và vị trí máy chủ báo về), bỏ lúc bị nhốt / gục
im_goi    = khoảng lâu nhất không có gói mới từ máy chủ (s["goi"] đứng yên)
dut       = khoảng giữa 2 mẫu bản ghi > 60 ms (máy / game nghẽn): chỉ để biết, không vào điều kiện sạch
"""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); DO_DAC = os.path.join(D, "..", "do_dac")


def quy_tac():
    with open(os.path.join(D, "quy_tac.json"), encoding="utf-8") as f: return json.load(f)


def pt(a, p): a = sorted(a); return a[min(int(len(a) * p), len(a) - 1)] if a else 0.0


def doc(f):
    """phát lại thô bản ghi -> (trạng thái đầy đủ, dòng sự kiện | None); dùng do_dac/ghi.doc_ban_ghi (hạ tầng chung, không phải não)"""
    if DO_DAC not in sys.path: sys.path.insert(0, DO_DAC)
    from ghi import doc_ban_ghi
    return doc_ban_ghi(f)


def mot(f, qt=None):
    c = (qt or quy_tac())["sach"]; tre = []; lech = []; goi = t_goi = None; so_goi = 0; im = 0.0; sua0 = sua1 = None; t_cu = None; dut = []
    try:
        for s, ev in doc(f):
            if ev is not None or s.get("man") != 4 or not s.get("nguoi") or s.get("xong") or not 0.5 < (s.get("gio") or 0) < 179: continue
            t = s["t"]; me = next((n for n in s["nguoi"] if n["minh"]), None)
            if t_cu is not None and t - t_cu > 0.06: dut.append(t - t_cu)
            t_cu = t
            if s.get("tre_mang") is not None: tre.append(s["tre_mang"])
            if me and not me["nhot"] and not me["guc"]: lech.append(abs(me["x"] - me["x2"]) + abs(me["y"] - me["y2"]))
            if s.get("goi") != goi:
                if t_goi is not None and so_goi >= 2: im = max(im, t - t_goi)
                goi = s.get("goi"); t_goi = t; so_goi += 1
            z = (s.get("sua_vt") or [0, 0])[1]; sua0 = z if sua0 is None else sua0; sua1 = z
    except (OSError, EOFError, ValueError): pass
    r = {"tre_p50": pt(tre, .5), "tre_p95": pt(tre, .95), "lech_p95": pt(lech, .95), "im_goi": im, "sua_vt": (sua1 or 0) - (sua0 or 0), "dut_60": len(dut), "dut_max": max(dut, default=0.0), "n": len(tre)}
    ly = []
    if not tre: ly.append("bản ghi không có số trễ mạng (bản ghi cũ / hỏng)")
    if r["tre_p95"] >= c["tre_p95_s"]: ly.append(f"trễ p95 {r['tre_p95'] * 1e3:.0f} ms >= {c['tre_p95_s'] * 1e3:.0f}")
    if r["lech_p95"] >= c["lech_p95_px"]: ly.append(f"lệch vị trí p95 {r['lech_p95']:.0f} px >= {c['lech_p95_px']}")
    if r["im_goi"] >= c["im_goi_max_s"]: ly.append(f"im gói {r['im_goi']:.2f} s >= {c['im_goi_max_s']}")
    r["ly_do"] = ly; r["sach"] = not ly; return r


def chu(r):
    return (("SẠCH" if r["sach"] else "KHÔNG SẠCH (" + "; ".join(r["ly_do"]) + ")") + f": trễ p50 / p95 {r['tre_p50'] * 1e3:.0f} / {r['tre_p95'] * 1e3:.0f} ms, lệch p95 {r['lech_p95']:.0f} px, "
            f"im gói lâu nhất {r['im_goi']:.2f} s, máy chủ sửa vị trí {r['sua_vt']} lần, đứt mẫu > 60 ms {r['dut_60']} lần (lâu nhất {r['dut_max'] * 1e3:.0f} ms)")


if __name__ == "__main__":
    xau = 0
    for f in sys.argv[1:]:
        r = mot(f); xau += not r["sach"]; print(os.path.basename(f), chu(r), flush=True)
    sys.exit(1 if xau else 0)
