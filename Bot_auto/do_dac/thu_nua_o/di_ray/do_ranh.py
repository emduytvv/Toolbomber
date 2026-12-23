"""Chay DOC ma lech ngang (so voi giua o) <= 18 px, chay NGANG ma lech xuong <= 10,5 px: bao nhieu % GIO (thuoc chac o bom cua nao bac tha khi qua muc nay). Chi doc.
    PY -I do_ranh.py THU_MUC_PKL HAT,HAT [duoi]        bot ray tren ban gia
    PY -I do_ranh.py --that BAN_GHI ...                game that, cac luot cong cu cam phim (su kien thu_ray)"""
import sys, pickle, gzip, json, collections


def cong(C, W):
    """W = [(t, x, y)] lien mach; huong = truc than vua di giua hai mau"""
    for (t0, x0, y0), (t1, x1, y1) in zip(W, W[1:]):
        dt = t1 - t0; dx, dy = abs(x1 - x0), abs(y1 - y0)
        if not 0 < dt < .05 or max(dx, dy) < .3: continue
        if dy > dx:
            le = abs(x1 - 40 * int(x1 // 40) - 20); C["doc"] += dt; C["doc_vach"] += dt * (14.5 <= le); C["doc_ok"] += dt * (le <= 18); C["doc_vach_ok"] += dt * (14.5 <= le <= 18); C["doc", min(int(le), 20)] += dt
        else:
            r = int((y1 + 4) // 40); le = y1 - r * 40 - 20; C["ngang"] += dt; C["ngang_vach"] += dt * (6.2 <= le); C["ngang_ok"] += dt * (le <= 10.5); C["ngang_vach_ok"] += dt * (6.2 <= le <= 10.5)


def main():
    C = collections.Counter()
    if sys.argv[1] == "--that":
        for f in sys.argv[2:]:
            for l in gzip.open(f, "rt"):
                if '"thu_ray"' in l[:80]: cong(C, [tuple(d[:3]) for d in json.loads(l)["dong"]]); C["luot"] += 1
    else:
        duoi = sys.argv[3] if len(sys.argv) > 3 else ""
        for t in ("095952", "100307", "100621"):
            for h in sys.argv[2].split(","): cong(C, [(v[0], v[2], v[3]) for v in pickle.load(open("%s/r_%s_h%s%s.pkl" % (sys.argv[1], t, h, duoi), "rb"))["V"]])
    p = lambda a, b: "%.1f %%" % (100 * C[a] / C[b]) if C[b] else "-"
    print("chay doc %.1f s: lech ngang <= 18: %s moi gio chay doc | %s gio dang o gan vach (>= 14,5)" % (C["doc"], p("doc_ok", "doc"), p("doc_vach_ok", "doc_vach"))); print("chay ngang %.1f s: lech xuong <= 10,5: %s moi gio chay ngang | %s gio dang o gan vach (>= 6,2)" % (C["ngang"], p("ngang_ok", "ngang"), p("ngang_vach_ok", "ngang_vach")))
    print("phan bo lech ngang luc chay doc (px: % gio):", {k: round(100 * C["doc", k] / max(C["doc"], 1e-9), 1) for k in range(13, 21)}, C["luot"] or "")


if __name__ == "__main__": main()
