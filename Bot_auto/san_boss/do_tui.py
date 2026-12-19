"""ĐO THẬT: 3 túi đỏ rơi lúc boss gục, nick nào ăn mấy cái, bỏ lại mấy cái (bỏ lại gần như luôn là 1 Rương Hero). Chỉ đọc bản ghi.
    python do_tui.py ban_ghi/20261219_183027_MxD.jsonl.gz ...        # mốc trước khi sửa (ChiaTui, 19/12 22:45): 151 trận bỏ lại túi ở 76"""
import collections, math, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, "..", x) for x in ("nao", "do_dac")]
from doc import NguonPhatLai
NICK = ("MxD", "xyztt")


def mot(f):
    ng = NguonPhatLai(f, 0); tc = None; truoc = set(); tui = {}; an = collections.Counter(); n = 0
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        s = ng.s
        if s["man"] != 4 or not s["nguoi"]: continue
        if s["xong"] or s["do"] and max(d[0] for d in s["do"]) > 14: break
        b = next((n for n in s["nguoi"] if n["ma"] in ("N18", "N07")), None); do = {(d[0], d[1]) for d in s["do"] if d[2] == 35}
        if tc is None:
            if not (b and b["guc"]): truoc = do; continue
            tc = s["gio"]
        if s["gio"] < tc + 0.3:
            for o in do - truoc - set(tui): tui[o] = 1; n += 1
        for o in [o for o in tui if o not in do]:
            g = min((math.hypot(o[0] * 40 + 20 - k["x"], o[1] * 40 + 20 - k["y"]), k["ten"]) for k in s["nguoi"] if k["ten"] in NICK); tui.pop(o); an[g[1]] += 1
    return None if tc is None else (n, an["MxD"], an["xyztt"], len(tui))


if __name__ == "__main__":
    T = collections.Counter()
    for f in sys.argv[1:]:
        r = mot(f)
        if r: T[r[1:]] += 1; print(os.path.basename(f)[9:15], f"túi lúc gục {r[0]}: MxD ăn {r[1]}, xyztt ăn {r[2]}, bỏ lại {r[3]}", flush=True)
    print(f"TỔNG {sum(T.values())} trận, bỏ lại túi ở {sum(v for k, v in T.items() if k[2])} trận | (MxD, xyztt, bỏ lại):", dict(T.most_common()))
