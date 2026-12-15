"""cham_diem.py: CHẤM ĐIỂM trận từ quyet_dinh.txt (trận thật) hoặc phat_lai.txt (chạy lại). Không cần game.

    .venv/bin/python darkhero/cham_diem.py                 # chấm mọi trận trong ghi/, viết lại BANG_DIEM.md
    .venv/bin/python darkhero/cham_diem.py ghi/<thư mục>|FILE.txt ...   # chấm vài trận, in ra

Chỉ số mỗi trận:
  song   giây sống (tới lúc "chet" = mất dấu > 3 s; không chết = hết trận)    het: trận dài bao lâu
  ket    giây đang trong vùng nổ (te có) mà KHÔNG có đường (duong null)      -> phần né thiếu chỗ chạy
  dung   giây có đường đi mà 1 s không nhích nổi 0,25 ô                      -> kẹt vật cản / học chặn sai
  nguy   giây đứng ở ô nổ trong < 0,5 s                                      -> né muộn
  mu     giây vị trí đoán (vùng mù hàng 0–1) + số bước mù
  khien / kim / radar / chan: số lần dùng / học chặn
  chet_vi: đoán lý do (khung cuối trước khi mất dấu): "nổ" (te < 0,6), "nhốt" (Kim / nhốt ≤ 3 s trước), "mù", "?"
Điểm (để so bản): song / het × 100, trừ 2 điểm mỗi khiên (khiên là "cứu nguy", né giỏi thì ít khiên)."""
import sys, os, glob, json, re

D = os.path.dirname(os.path.abspath(__file__))


def doc(file):
    rec, su_kien = [], []   # rec: dict khung; su_kien: (t, loại, chi tiết)
    for s in open(file, errors="replace"):
        s = s.strip()
        if not s: continue
        if s.startswith("{"):
            try: d = json.loads(s)
            except ValueError: continue
            if "toi" in d: rec.append(d)
            elif d.get("chet"): su_kien.append((d["t"], "chet", ""))
            elif "mu" in d: su_kien.append((d["t"], "mu", d["mu"]))
        elif s.startswith("#"):
            m = re.match(r"#\s+([\d.]+)\s+(.*)", s)
            if m:
                t, msg = float(m.group(1)), m.group(2)
                if "Radar" in msg: su_kien.append((t, "radar", msg))
        else:
            p = s.split(None, 2)
            try: t = float(p[0])
            except (ValueError, IndexError): continue
            su_kien.append((t, p[1] if len(p) > 1 else "?", p[2] if len(p) > 2 else ""))
    return rec, su_kien


def cham(file):
    rec, sk = doc(file)
    if not rec: return None
    thu = os.path.dirname(file); jpg = []
    for p in glob.glob(os.path.join(thu, "*.jpg")):
        try: jpg.append(float(os.path.basename(p)[:-4]))
        except ValueError: pass
    het = max([r["t"] for r in rec] + [t for t, *_ in sk] + jpg)   # trận dài tới ảnh ghi cuối
    t_chet = min([t for t, k, _ in sk if k == "chet"], default=None)
    t_thay = rec[-1]["t"]   # lần cuối biết vị trí (kể cả đoán)
    if t_chet is not None: song = t_chet - 3.0   # "chet" ghi sau 3 s mất dấu
    elif het - t_thay > 3.0: song = t_thay; t_chet = t_thay + 3.0   # bản cũ chưa ghi "chet": mất dấu tới hết trận = chết
    else: song = het
    ban = sorted({r.get("v", "cu") for r in rec})
    ket = dung = nguy = mu = 0.0
    ds = [r for r in rec if r["t"] <= song]
    for a, b in zip(ds, ds[1:]):
        dt = min(b["t"] - a["t"], 0.5)
        if a.get("te") is not None and a.get("duong") is None: ket += dt
        if a.get("te") is not None and a["te"] < 0.5: nguy += dt
        if a.get("doan"): mu += dt
    # "dung": có đường mà 1 s không nhích 0,25 ô
    j = 0
    for i, r in enumerate(ds):
        if not r.get("duong") or r.get("doan"): continue
        while j < len(ds) and ds[j]["t"] < r["t"] + 1.0: j += 1
        if j >= len(ds): break
        q = ds[j]
        if abs(q["toi"][0] - r["toi"][0]) + abs(q["toi"][1] - r["toi"][1]) < 0.25 and q.get("duong"):
            dung += min((ds[i + 1]["t"] - r["t"]) if i + 1 < len(ds) else 0, 0.5)
    dem = lambda k: sum(1 for t, kk, _ in sk if kk == k and t <= song + 0.5)
    chet_vi = ""
    if t_chet is not None:
        cuoi = [r for r in rec if r["t"] <= song]
        lc = cuoi[-1] if cuoi else None
        if any(k in ("kim",) and song - 3 <= t <= song + 0.5 for t, k, _ in sk) or \
           any(r.get("bb", 0) > 0.30 for r in cuoi[-15:]): chet_vi = "nhốt"
        elif lc and lc.get("te") is not None and lc["te"] < 0.6: chet_vi = "nổ"
        elif lc and lc.get("doan"): chet_vi = "mù"
        else: chet_vi = "?"
    kq = {"song": round(song, 1), "het": round(het, 1), "ket": round(ket, 1), "dung": round(dung, 1), "nguy": round(nguy, 1),
          "mu": round(mu, 1), "buoc_mu": dem("mu"), "khien": dem("khien"), "kim": dem("kim"), "radar": dem("radar"),
          "chan": dem("chan"), "chet_vi": chet_vi, "ban": ",".join(ban)}
    kq["diem"] = round(100 * kq["song"] / max(kq["het"], 1) - 2 * kq["khien"], 1)
    return kq


COT = ["diem", "song", "het", "chet_vi", "ket", "dung", "nguy", "mu", "khien", "kim", "radar", "chan", "ban"]


def bang(ds):
    s = "| trận | " + " | ".join(COT) + " |\n|" + "---|" * (len(COT) + 1) + "\n"
    for ten, kq in ds: s += f"| {ten} | " + " | ".join(str(kq[c]) for c in COT) + " |\n"
    return s


if __name__ == "__main__":
    a = sys.argv[1:]
    if a:
        ds = []
        for x in a:
            f = os.path.join(x, "quyet_dinh.txt") if os.path.isdir(x) else x
            kq = cham(f)
            if kq: ds.append((os.path.basename(x.rstrip("/")), kq))
            else: print(f"{x}: không có dữ liệu")
        print(bang(ds)); sys.exit(0)
    ds = []
    for thu in sorted(glob.glob(os.path.join(D, "ghi", "*"))):
        f = os.path.join(thu, "quyet_dinh.txt")
        kq = cham(f) if os.path.exists(f) else None
        if kq: ds.append((os.path.basename(thu), kq))
    tb = {}
    for _, kq in ds: tb.setdefault(kq["ban"], []).append(kq)
    s = "# Bảng điểm né (tự sinh bởi cham_diem.py – đừng sửa tay)\n\nCột: xem đầu cham_diem.py. Điểm = % thời gian sống − 2/khiên.\n\n"
    s += "## Trung bình theo bản code\n\n| bản | số trận | điểm | sống (s) | kẹt (s) | đứng (s) | khiên |\n|---|---|---|---|---|---|---|\n"
    for b, l in tb.items():
        n = len(l); f = lambda k: round(sum(x[k] for x in l) / n, 1)
        s += f"| {b} | {n} | {f('diem')} | {f('song')} | {f('ket')} | {f('dung')} | {f('khien')} |\n"
    s += "\n## Từng trận (quyet_dinh.txt thật)\n\n" + bang(ds)
    open(os.path.join(D, "BANG_DIEM.md"), "w").write(s)
    print(s)
