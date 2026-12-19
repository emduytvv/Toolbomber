"""MỔ ĐÒN 1 trận boss từ bản ghi: từng đòn bấm gì, bộ nhớ xác nhận sau bao lâu, nổ sau bao lâu, boss có dính không -> số để điền thong_so_boss.json.

    python nao_boss/mo_don.py san_boss/ban_ghi/<giờ>_MxD.jsonl.gz [...]
Chỉ đọc sự kiện "boss_*", "minh_thoat" do não ghi (giờ bấm và giờ bộ nhớ báo đều là giờ máy thật); không đụng game.
"""
import gzip, json, statistics, sys
from collections import defaultdict

BO = {"boss_mon_la"}


def mo(f):
    ds = []; so = defaultdict(list); gio = 0.0
    with gzip.open(f, "rt") as z:
        while True:
            try: l = z.readline()
            except (EOFError, OSError): break
            if not l: break
            try: d = json.loads(l)
            except ValueError: break
            gio = d.get("gio", gio) if "sk" not in d else gio
            if "sk" in d and (d["sk"].startswith("boss_") or d["sk"] == "minh_thoat"): ds.append((gio, d))
    print(f"\n=== {f}: {len(ds)} sự kiện"); t_mon = {}
    for g, d in ds:
        k = {a: b for a, b in d.items() if a not in ("t", "sk")}; t = d["t"]
        if d["sk"] == "boss_bam": t_mon[d["mon"]] = t
        if d["sk"] == "boss_khien": so["khiên: bấm -> bộ nhớ báo lên (tre_mon)"].append(d["tre"]); d.get("noi") and so["khiên nối: còn lại của khiên cũ lúc khiên mới ăn"].append(d["con_cu"])
        if d["sk"] == "boss_khien_tat": so["khiên tắt lệch so với ms đã đọc (bien_khien)"].append(d["lech"])
        if d["sk"] == "boss_don" and d.get("tu") == "dinh" and d.get("den") == "canh" and "pin" in t_mon: so["Đinh: bấm -> thấy trên sàn"].append(t - t_mon["pin"])
        if d["sk"] == "boss_don" and d.get("no") is not None: so["bóng trên Đinh: Space -> nổ (tre_dinh_no)"].append(d["no"])
        if d["sk"] == "boss_xa_dat": so["Bóng điều khiển: bấm -> hiện"].append(d["tre"])
        if d["sk"] == "boss_no" and d.get("tu_kich") is not None and d["tu_kich"] < 2: so["Bóng điều khiển: kích -> nổ (tre_kich)"].append(d["tu_kich"])
        if d["sk"] == "boss_sam": so["Sâm: bấm -> chỉ số tăng"].append(d["tre"])
        if d["sk"] == "boss_sam_het": so["Sâm kéo dài (sam_dai)"].append(d["dai"])
        if d["sk"] == "minh_thoat": so[f"mình thoát nhốt nhờ {d['nho']}"].append(d["sau"])
        if d["sk"] not in BO: print(f"  [{g:6.2f}] {d['sk']:18} " + " ".join(f"{a}={b}" for a, b in k.items()))
    print("SỐ ĐO:" if so else "không có số đo nào")
    for k, v in so.items(): print(f"  {k}: trung vị {statistics.median(v):.3f}, nhỏ nhất {min(v):.3f}, lớn nhất {max(v):.3f} s (n {len(v)})")
    dd = [d for _, d in ds if d["sk"] == "boss_dinh"]; ch = [d for _, d in ds if d["sk"] == "boss_cham"]
    print(f"boss dính {len(dd)} lần; đòn 1 mở {sum(d['sk'] == 'boss_don' and d.get('den') == 'khien' for _, d in ds)}, thả bóng {sum(d['sk'] == 'boss_don' and d.get('den') == 'bong' for _, d in ds)}, bỏ vì", [d["bo"] for _, d in ds if d.get("bo")])
    for d in ch: print(f"  tới gần lúc boss nhốt: lệch {d['px']} px, sau {d['sau']} s -> {'GỤC' if d['guc'] else 'thoát'}")


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__)
    for f in sys.argv[1:]: mo(f)
