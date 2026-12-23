"""BAN GIA CO GIONG GAME THAT KHONG: 14 luot lai that (su kien thu_ray trong *_thu_game_ray.jsonl.gz) chay lai trong ban gia CUNG cho xuat phat, CUNG kich ban, CUNG gio doc tung nhip, CUNG ban tay lai; cham bang dung ham `cham` cua thu_game_ray.py.
    PY -I khop_that.py [--goc THU_MUC co nao_pro/ (ban tay lai dem thu)] [--hat 20] [--cu]        --cu = mo hinh phim cu (khung deu + bang TRE)"""
import sys, os, json, gzip, glob, random
D = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[sys.argv.index("--goc") + 1] if "--goc" in sys.argv else os.path.abspath(os.path.join(D, "../../..")); C = "/Users/duy/Toolbomber/Bot_auto"; HAT = int(sys.argv[sys.argv.index("--hat") + 1]) if "--hat" in sys.argv else 20
sys.path[:0] = [G + "/nao_pro", D]; sys.path += [C + "/do_dac/thu_nua_o/di_ray"]; sys.dont_write_bytecode = True
import ray, lai_ray, mo_phong as mp, thu_game_ray as tg
VEC = ray.VEC; F = sorted(glob.glob(C + "/do_dac/ban_ghi/20261223_16*_thu_game_ray.jsonl.gz"))


def doc():
    """-> [(dong that, kich ban, luoi, o co bom luc bat dau, toc)]"""
    ra = []
    for f in F:
        luoi = None; bong = []; S = []; E = []
        for l in gzip.open(f, "rt"):
            e = json.loads(l)
            if "luoi" in e: luoi = e["luoi"]
            if "bong" in e: bong = e["bong"]
            if "nguoi" in e: S.append((e["t"], luoi, {b[2] * 15 + b[1] for b in bong if isinstance(b, list) and len(b) > 2}, next((n[17] for n in e["nguoi"] if n[0]), 10)))
            if e.get("sk") == "thu_ray" and len(e["dong"]) > 10: E.append(e)
        for e in E: s = [z for z in S if z[0] <= e["dong"][0][0] + 1e-4][-1]; ra.append((e["dong"], e["kich_ban"], s[1], s[2], s[3]))
    return ra


def gia(L, hat, cu=False):
    ra = []
    for D_, K, luoi, bong, toc in L:
        rd = random.Random(hat); v = mp.TOC * max(toc, 1); B = mp.Than(D_[0][1], D_[0][2]); B.bom(bong); h0 = VEC.index(tuple(D_[0][4])) if D_[0][4] and tuple(D_[0][4]) in VEC else None; ph = mp.Phim(rd, h0, co_hen=mp.HEN); giu = h0; lai = tg.Lai(ray, lai_ray, [tuple(k) for k in K], D_[0][0]); lai.la = lai_ray.LaiRay(True) if mp.HEN else lai.la; t0 = D_[0][0]; di = [c == "0" for c in luoi]; dq = []; hl = h0; tk = t0
        for r in D_:
            t = r[0]
            if t > t0:
                if cu:
                    while tk + mp.KHUNG <= t:
                        tk += mp.KHUNG
                        while dq and dq[0][0] <= 0: hl = dq.pop(0)[1]
                        for z in dq: z[0] -= 1
                        B.bom(bong); B.di(hl, v * mp.KHUNG, luoi, bong)
                else:
                    for u in mp.cac_khung(t0, t): hl = ph.khung(u); B.bom(bong); B.di(hl, v * mp.KHUNG, luoi, bong)
            if mp.HEN: giu = ph.nhip(t, giu)
            t0 = t; m = ray.Mang(di, bong, [[] for _ in range(195)], t, v, set(ray.o_khung(B.x, B.y)) & bong, luoi); h = lai.nhip(m, B.x, B.y, giu, t, VEC[hl] if hl is not None else (0, 0))
            if lai.xong: break
            if h != giu:
                giu = h; ph.bam(h, t); k = 0; u = rd.random()
                for k, p in mp.TRE:
                    u -= p
                    if u < 0: break
                dq = [z for z in dq if z[0] < k] + [[k, h]]
            if mp.HEN and lai.la.hen: ph.hen(lai.la.hen, t)
        ra.append(lai.dong)
    return ra


def main():
    L = doc(); a = tg.cham([z[0] for z in L]); b = tg.cham([d for h in range(1, HAT + 1) for d in gia(L, h, "--cu" in sys.argv)])
    print("%-26s %-18s %s" % ("", "GAME THAT", "BAN GIA (%d hat%s)" % (HAT, ", mo hinh cu" if "--cu" in sys.argv else "")))
    for k in a: print("%-26s %-18s %s" % (k, a[k], b[k]))


if __name__ == "__main__": main()
