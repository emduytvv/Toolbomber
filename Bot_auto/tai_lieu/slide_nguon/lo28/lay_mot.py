"""Doc MOT tran (duong dan day du) -> du lieu gon nhu lay.py + cac su kien ray_*. PY lay_mot.py TRAN.jsonl.gz TEN RA.pkl    (chi doc)"""
import sys, pickle, hashlib
sys.dont_write_bytecode = True
import lay
from pathlib import Path
tep, ten, ra = sys.argv[1:4]; mang, sk, _ = lay.d.doc(Path(tep)); S = []; nt = {}; dau = {}
for s, dd in lay.bd.mau(Path(tep), hashlib.sha256()):
    if "sk" in dd or "phim" in dd: continue
    for k, raw in dd.get("tho_tia", {}).items(): nt[tuple(map(int, k.split(",")))] = bytes.fromhex(raw)[0x31]
    if s.get("man") != 4 or not s.get("nguoi") or not s.get("luoi"): continue
    for b in s.get("bong") or (): dau.setdefault(b[0], s["gio"])
    S.append(dict(t=s["t"], gio=s["gio"], luoi=s["luoi"], nguoi=[(n["minh"], n["ten"], n["x"], n["y"], n["nhot"], n["guc"], n["song"], n["huong"]) for n in s["nguoi"]], bom=[(b[0], b[1], b[2], bool(b[6]), dau[b[0]]) for b in s.get("bong") or ()], tia=sorted({i for i, _, _ in lay.bd.tia_song(s.get("tia") or (), nt)})))
pickle.dump({ten: [lay.nhan(m) for m in mang], "S" + ten: S, "SK": [e for e in sk if str(e.get("sk", "")).startswith("ray_")]}, open(ra, "wb")); print(ten, len(S))
