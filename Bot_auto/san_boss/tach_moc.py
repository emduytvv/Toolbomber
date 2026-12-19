"""In mốc từng vòng (ms tính từ lúc vào màn trận) của các bản ghi.   python tach_moc.py [N bản ghi cuối]"""
import glob, gzip, json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
for f in sorted(glob.glob(os.path.join(D, "ban_ghi", "2*.jsonl.gz")))[-2 * int(sys.argv[1] if len(sys.argv) > 1 else 3):]:
    t4 = None; r = []
    for l in gzip.open(f, "rt"):
        d = json.loads(l)
        if d.get("man") == 4: t4 = d["t"]
        if t4 and d.get("sk") == "moc": r.append(f"{d['viec']}{d.get('lan', '')}@{1000 * (d['t'] - t4):.0f}")
        if t4 and d.get("man") in (2, 3): r.append(f"MÀN{d['man']}@{1000 * (d['t'] - t4):.0f}")
    print(os.path.basename(f)[9:-9], " ".join(r))
