"""BẢNG SO 2 NÃO trên cùng 1 thước (chỉ đọc).   python bang_ab.py TU [DEN]      # TU / DEN dạng 20261219_113800: mọi trận boss trong khoảng, gộp theo trường "nao" của nhat_ky.jsonl
Giờ hạ = giây boss gục (không phải giờ hết trận). Phủ = boss đánh được và đang đứng trong tia sắp nổ / đang cháy của BLUEE; hở = boss đánh được mà sân không có quả nào của BLUEE."""
import collections, json, os, statistics as st, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, "..", "mon")]
from do_mon import mot, nap
from nen_mon import canh
CO = ("pin", "glue", "remote", "shield", "tshield", "dart", "needle", "spring", "hbomb")


def tran(luc, nao, kq):
    f = os.path.join(D, "ban_ghi", f"{luc}_MxD.jsonl.gz"); L, ev = nap(f); r = collections.Counter(); nhot = []; chet = None; cu = None; guc = None; dinh = [0, 0]; pw = {}; tui = {}; dau = {}; loai = "?"; k0 = {}
    for k, s in enumerate(L):
        b = next((n for n in s["ng"] if n["ma"] in ("N07", "N18")), None); m = next(n for n in s["ng"] if n["minh"]); x = next((n for n in s["ng"] if n["ten"] == "xyztt"), None); pw.update({i: p for i, p in s["pw"].items() if p > 0}); dt = s["gio"] - L[k - 1]["gio"] if k else 0
        if s["tui"]: tui = s["tui"]; dau = dau or (tui if s["gio"] > 0.5 else {})
        if b: loai = {"N07": "DH", "N18": "SF"}[b["ma"]]
        if b and b["guc"] and chet is None: chet = s["gio"]
        if b and k0.get("b") is not None and b["nhot"] and not k0["b"]: nhot.append(s["gio"])
        for j, n in ((0, m), (1, x)):
            if n and k0.get(j) is not None and n["nhot"] and not k0[j]: dinh[j] += 1
            if n: k0[j] = n["nhot"]
        if m["guc"] and guc is None and chet is None: guc = round(s["gio"], 1)
        if b: k0["b"] = b["nhot"]
        if b and chet is None and not m["guc"] and 0 < dt < 0.3 and not (b["khien"] or b["bat_tu"] or b["nhot"]):
            minh = [i for i in s["bong"] if s["kieu"][i].endswith("Bomb271")]; o = int(b["y2"] // 40) * 15 + int(b["x2"] // 40); r["danh_duoc"] += dt
            if not minh: r["ho"] += dt
            elif any(o == j for i in minh for j, _ in canh(s["luoi"], s["bong"][i][1] * 15 + s["bong"][i][0], pw.get(i, m["suc"] or 2))): r["phu"] += dt
    don, bay, _ = mot(f); dinh_ = [z for z in don if z["kieu"] == "dinh"]; xa = [z for z in don if z["kieu"] == "xa"]; an = lambda v: sum(any(q["trung"] for q in z["dich"]) for z in v); bam = collections.Counter(e.get("mon") for _, e in ev if e.get("sk") == "dung_mon"); v = any(e.get("sk") == "dong_bang_v" for _, e in ev)
    return dict(luc=luc[9:], nao=nao, loai=loai, ha=chet and round(chet, 1), nhot=[round(z, 1) for z in nhot], guc=guc, dinh=dinh, phu=r["phu"], ho=r["ho"], danh=r["danh_duoc"], pin=(bam["pin"], len(dinh_), sum(z["no"] and z["nam"] < .4 for z in dinh_), an(dinh_)), xa=(len(xa), an(xa)), keo=(sum(z["mon"] == "glue" for z in bay), sum(z["mon"] == "glue" and z["ai"] not in (None, "MxD", "xyztt") for z in bay)), keo_minh=sum(z["mon"] == "glue" and z["ai"] in ("MxD", "xyztt") for z in bay), thua={c: tui.get(c) for c in CO if tui.get(c)}, p99=kq and kq[0].get("p99_ms"), v=v)


if __name__ == "__main__":
    tu, den = sys.argv[1], (sys.argv[2:] or ["9"])[0]; R = []
    for l in open(os.path.join(D, "nhat_ky.jsonl")):
        d = json.loads(l)
        if d["loai"] == "boss" and tu <= d["luc"] <= den and not any(k.get("bo_do") for k in d.get("kq") or ()): R.append(tran(d["luc"], (d.get("nao") or "?").split("/")[-1], d.get("kq")))
    for r in R: print(r["luc"], r["nao"][:12], r["loai"], "hạ", r["ha"], "| nhốt", r["nhot"], "| BLUEE gục", r["guc"], "dính", r["dinh"], f"| phủ {r['phu']:.0f} hở {r['ho']:.0f} / {r['danh']:.0f} s | Đinh bấm/lên/nổ ngay/nhốt {r['pin']} ĐK nổ/nhốt {r['xa']} Keo lên/dính {r['keo']} mình giẫm {r['keo_minh']} | thừa {r['thua']} | p99 {r['p99']}", "| TỪNG ĐÓNG BẢNG V" if r["v"] else "")
    md = lambda v: f"{st.median(v):.1f}" if v else "-"
    for n in sorted({r["nao"] for r in R}):
        v = [r for r in R if r["nao"] == n]; print(f"\n=== {n}: {len(v)} trận, BLUEE gục {sum(r['guc'] is not None for r in v)}, dính {sum(r['dinh'][0] for r in v)} (xyztt {sum(r['dinh'][1] for r in v)})")
        for l in ("DH", "SF"): w = [r for r in v if r["loai"] == l]; h = [r["ha"] for r in w if r["ha"]]; print(f"  {l}: hạ {len(h)}/{len(w)}, trung vị {md(h)} s {sorted(h)} | tới lần nhốt thứ 3: {md([r['nhot'][2] for r in w if len(r['nhot']) > 2])} s")
        t = lambda k, i=None: sum(r[k] if i is None else r[k][i] for r in v); print(f"  boss đánh được {t('danh'):.0f} s: phủ {100 * t('phu') / t('danh'):.0f} %, hở {100 * t('ho') / t('danh'):.0f} % | Đinh bấm {t('pin', 0)}, lên {t('pin', 1)}, nổ ngay {t('pin', 2)}, nhốt {t('pin', 3)} | ĐK {t('xa', 0)} nổ, {t('xa', 1)} nhốt | Keo {t('keo', 0)} lên, {t('keo', 1)} dính, mình giẫm {t('keo_minh')} | món thừa cuối trận:", dict(sum((collections.Counter(r["thua"]) for r in v), collections.Counter())))
