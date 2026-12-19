"""ĐO THẬT từng trận: mỗi nick ăn mấy túi đỏ rơi lúc boss gục, và nick nào CÓ RƯƠNG HERO. Chỉ đọc bản ghi + ảnh.
    python do_tui.py ban_ghi/20261220_015106_MxD.jsonl.gz ...       # tên nick tự lấy từ các bản ghi cùng giờ (nick đánh trước: biến CHINH, mặc định MxD)
    python do_tui.py TU [DEN]                                       # mọi trận boss trong khoảng giờ, vd 20261220_015000
Bằng chứng có Rương: dòng chat "HỆ THỐNG : Bạn nhận 1 Rương Hero từ ..." trên ảnh của chính nick đó, ~5-9 s sau khi boss gục (mau/nhan_ruong.png; khớp 0,73-1,0 tuỳ nền, ảnh khác <= 0,61). Trận không còn ảnh thì suy từ số túi: "?" = chưa chắc.
Mốc: 2 nick trước khi có ChiaTui (19/12 22:45) bỏ lại túi ở 76 / 151 trận."""
import collections, glob, json, math, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, "..", x) for x in ("nao", "do_dac")]; GHI = os.path.join(D, "ban_ghi")
from doc import NguonPhatLai


CHINH = os.environ.get("CHINH", "MxD")                       # nick đánh: xếp đầu


def nhom(luc):
    """tên các nick của mình trong trận: mỗi nick 1 bản ghi cùng giờ"""
    ds = sorted(os.path.basename(f)[16:-9] for f in glob.glob(os.path.join(GHI, luc + "_*.jsonl.gz"))); return sorted(ds, key=lambda t: (t != CHINH, t))


def mot(luc, NICK):
    """-> (số túi rơi lúc gục, {nick: số túi ăn}, số túi bỏ lại, giờ máy lúc gục, giây hạ) hoặc None nếu không hạ boss"""
    f = os.path.join(GHI, f"{luc}_{NICK[0]}.jsonl.gz"); ng = NguonPhatLai(f, 0); tc = tg = None; truoc = set(); tui = set(); roi = 0; an = collections.Counter()
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        s = ng.s
        if s["man"] != 4 or not s["nguoi"]: continue
        if s["xong"] and tc is None: continue                # đuôi của trận trước còn dính ở đầu bản ghi
        if s["xong"] or s["do"] and max(d[0] for d in s["do"]) > 14: break
        b = next((n for n in s["nguoi"] if n["ma"] in ("N18", "N07")), None); do = {(d[0], d[1]) for d in s["do"] if d[2] == 35}
        if tc is None:
            if not (b and b["guc"]): truoc = do; continue
            tc = s["gio"]; tg = s["t"]
        if s["gio"] < tc + 0.3: moi = do - truoc - tui; tui |= moi; roi += len(moi)
        for o in tui - do:
            g = min((math.hypot(o[0] * 40 + 20 - k["x"], o[1] * 40 + 20 - k["y"]), k["ten"]) for k in s["nguoi"] if k["ten"] in NICK); tui.discard(o); an[g[1]] += 1
    return None if tc is None else (roi, {t: an[t] for t in NICK}, len(tui), tg, round(tc, 1))


def anh_ruong(luc, t, tg):
    """True / False theo ảnh; None = không có ảnh đúng lúc đó"""
    import gzip, cv2
    w = None
    for l in gzip.open(os.path.join(GHI, f"{luc}_{t}.jsonl.gz"), "rt"):
        if '"gio_may"' in l: d = json.loads(l); w = d["wall"] - d["t"]; break
    if w is None or tg is None: return None
    m = cv2.imread(os.path.join(D, "mau", "nhan_ruong.png")); ds = [f for f in glob.glob(os.path.join(GHI, luc + "_anh", t + "_*.jpg")) if 4 < float(os.path.basename(f)[len(t) + 1:-4]) - w - tg < 11]
    if len(ds) < 8: return None
    return any(float(cv2.matchTemplate(a[380:600, 15:470], m, cv2.TM_CCOEFF_NORMED).max()) > 0.67 for f in sorted(ds) if (a := cv2.imread(f)) is not None)


def suy(roi, an, con, t):
    """không có ảnh: số Rương = số nick (2 nick 3 túi, 3 nick 4 túi)"""
    if not an[t]: return False
    return True if an[t] > max(0, roi - len(an)) or not con and all(an.values()) else None


if __name__ == "__main__":
    A = sys.argv[1:]
    if A and not A[0].endswith(".gz"):
        tu, den = A[0], (A[1:] or ["9"])[0]; L = [d["luc"] for l in open(os.path.join(D, "nhat_ky.jsonl")) for d in (json.loads(l),) if d["loai"] == "boss" and tu <= d["luc"] <= den]
    else: L = list(dict.fromkeys(os.path.basename(f)[:15] for f in A))
    T = collections.defaultdict(collections.Counter); C = collections.Counter(); G = collections.defaultdict(list); kho = 0
    for l in L:
        N = nhom(l); r = N and mot(l, N)
        if not r: kho += 1; print(l[9:], "không hạ boss (hoặc thiếu bản ghi)", flush=True); continue
        roi, an, con, tg, ha = r; co = {}
        for t in N:
            x = anh_ruong(l, t, tg); co[t] = x if x is not None else suy(roi, an, con, t); T[len(N), t]["có" if co[t] else "không" if co[t] is False else "chưa rõ"] += 1
        C[len(N), roi, con] += 1; G[len(N)].append(ha)
        print(l[9:], f"hạ giây {ha}, túi lúc gục {roi}, bỏ lại {con} |", ", ".join(f"{t}: ăn {an[t]}, {'CÓ rương' if co[t] else 'KHÔNG rương' if co[t] is False else 'rương ?'}" for t in N), flush=True)
    print(f"TỔNG {len(L)} trận, {kho} trận không tính. (số nick, túi rơi, túi bỏ lại) -> số trận:", dict(C))
    for (n, t), c in sorted(T.items()): print(f"  nhóm {n} nick, {t}: có Rương {c['có']} / {sum(c.values())} trận" + (f", chưa rõ {c['chưa rõ']}" if c["chưa rõ"] else ""))
