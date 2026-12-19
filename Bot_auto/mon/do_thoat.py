"""ĐO: bom mới hiện mà địch đang đứng trong tia của nó (và chưa nằm trong tia bom nào khác) thì sau bao lâu nó ra khỏi vùng. Chỉ đọc bản ghi.

    python do_thoat.py --ra FILE.json BAN_GHI ...     # mỗi lượt: [q, t_ra | null, theo_doi, loại, trận]; q = giờ chạy ngắn nhất để ra (chưa tính phản xạ)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nen_mon import Kip, MAI, TS, canh, kip
from do_mon import PHE, nap
from tinh_the import DocTinhThe


def mot(f, loai):
    L, _ = nap(f); dt = DocTinhThe(PHE, 0.0); ra = []; cu = set(); mo = []
    for s in L:
        moi = [i for i in s["bong"] if i not in cu]
        if moi or mo or s["t"] - getattr(dt, "t_cu", -1) > 0.02: tt = dt.nhip(s["t"], s["luoi"], s["ng"], s["bong"], s["tia"], s["bay"], s["tui"], s["pw"], s["xa"], s["keo"], gio=s["gio"]); dt.t_cu = s["t"]
        if tt is None: cu = set(s["bong"]); continue
        D = {d.id: d for d in tt.dich}
        for z in list(mo):                                          # theo dõi các lượt đang mở
            d = D.get(z["id"]); t = s["t"] - z["t"]
            if d is None or d.nhot or z["bom"] not in s["bong"] or t > 1.6: mo.remove(z); ra.append([z["q"], None, round(t, 3), loai, os.path.basename(f)[9:15], z["keo"]])
            elif d.o not in z["v"]: mo.remove(z); ra.append([z["q"], round(t, 3), round(t, 3), loai, os.path.basename(f)[9:15], z["keo"]])
        for i in moi:
            c, r = s["bong"][i]; o = r * 15 + c; pw = s["pw"].get(i, 0)
            if pw <= 0 or s["gio"] < 2: continue                  # không Radar: không biết tầm
            v = {j: tt.now + 1 for j, _ in canh(tt.luoi, o, pw)}; khac = set()
            for j, (c2, r2) in s["bong"].items():
                if j != i: khac |= {k for k, _ in canh(tt.luoi, r2 * 15 + c2, max(s["pw"].get(j, 0), 2))}
            for d in tt.dich:
                if d.o not in v or d.o == o or d.o in khac or d.nhot or d.mien > tt.now or d.thu: continue      # bóng hiện ngay ô nó = bóng của nó
                k = kip(tt, d, v, tt.now); q = 9.0 if k.loi < 0 else max(0.0, k.du + 1); mo.append(dict(id=d.id, t=s["t"], bom=i, v=set(v), q=round(q, 3), keo=d.keo))
        cu = set(s["bong"])
    return ra


if __name__ == "__main__":
    i = sys.argv.index("--ra"); R = []
    for f in sys.argv[i + 2:]:
        try: R += mot(f, "may" if f.endswith("_pro.jsonl.gz") else "boss")
        except Exception as e: print("bỏ", os.path.basename(f), type(e).__name__, e, file=sys.stderr)
    json.dump(R, open(sys.argv[i + 1], "w")); print(len(R), "lượt")
