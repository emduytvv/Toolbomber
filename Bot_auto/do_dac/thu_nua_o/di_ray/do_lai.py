"""DO RIENG TAY LAI (khong tia, khong bom moi): san ngau nhien co tuong / thung, dich doi moi 0,3-1,2 s, toc 10; % GIO than o sat vach cua duong co that cung truc dang chay (dai 2,5 / 2,3 px nhu cham/do_ray.py). Nhanh, nhe: dung de chinh tay lai.
    [HEN=1] PY do_lai.py [so canh] [toc]"""
import sys, os, random, collections
D = os.path.dirname(os.path.abspath(__file__)); G = os.environ.get("GOC", os.path.abspath(os.path.join(D, "../../.."))); sys.path[:0] = [G + "/nao_pro", D]; sys.dont_write_bytecode = True
import ray, lai_ray, mo_phong as mp
from ray import NO, COT, HANG, VEC


def main():
    KW = dict(dat=True) if os.environ.get("DAT") == "1" else {}; O_ = collections.Counter(); n = int(sys.argv[1]) if len(sys.argv) > 1 else 40; v = mp.TOC * float(sys.argv[2] if len(sys.argv) > 2 else 10); C = collections.Counter(); re_ = {0: [], 1: []}; nh = 0
    for s in range(n):
        rd = random.Random(s); p = rd.choice((0., .05, .12, .2)); luoi = "".join(rd.choice("12") if rd.random() < p else "0" for _ in range(NO)); tr = [i for i in range(NO) if luoi[i] == "0"]; o = rd.choice(tr); B = mp.Than(o % COT * 40 + 20., o // COT * 40 + 20.); th = ray.TheoRay(); la = lai_ray.LaiRay(True) if mp.HEN else lai_ray.LaiRay(); PH = mp.Phim(random.Random(s + 5), co_hen=mp.HEN); t = 0.; so = 0; hen = 0.; giu = None; B.bom(set()); di = [c == "0" for c in luoi]; truc = None; t_re = -9.
        while t < 8.:
            t += mp.KHUNG; h0 = PH.khung(t); a, b = B.x, B.y; B.di(h0, v * mp.KHUNG, luoi, set())
            if t > .5 and h0 is not None:
                dk = th.t.d[th.t.k] if th.t and th.t.k < len(th.t.d) else None; tren = dk is not None and (dk.n >= ray._G or ray._N <= dk.n < ray._G and dk.h is not None and dk.h < 2 or NO <= dk.n < ray._N and dk.h is not None and dk.h > 1)
                if dk is None or dk.h is None: loai = "khac"
                elif not tren: loai = "cat / len"
                elif h0 // 2 != dk.h // 2: loai = "nhich, re"
                else:
                    q = dk.h // 2; le = abs(abs(B.x - 40 * round(B.x / 40)) - 3) if q else abs((B.y - 28.5 + 20) % 40 - 20); loai = ("doc " if q else "ngang ") + ("sat" if le <= (2.5 if q else 2.3) else "lech")
                    if truc is not None and truc != q: t_re = t
                    if t_re > 0 and t - t_re > .02: re_[q].append(le); t_re = -9.
                    truc = q
                C[loai] += 1
            so -= 1
            if so > 0: continue
            if mp.HEN: giu = PH.nhip(t, giu)
            u = rd.random(); so = 1 if u < .65 else 2 if u < .93 else 3
            if t > hen: hen = t + rd.uniform(.3, 1.2); dich = rd.choice(tr)
            if t > .5 and int((B.y + 4) // 40) * COT + int(B.x // 40) == dich:                   # nhip dang o trong o dich (= o tha neu DAT=1)
                ex, py = abs(B.x % 40 - 20), (B.y + 4) % 40; O_["nhip"] += 1; O_["cot"] += ex <= 18; O_["hang"] += 2 <= py <= 38; O_["ca hai"] += ex <= 18 and 2 <= py <= 38; O_["trong dai thuoc doc"] += 14.5 <= ex; O_["doc va cot"] += 14.5 <= ex <= 18
            m = ray.Mang(di, (), [()] * NO, t, v, luoi=luoi); z = th.nhip(m, B.x, B.y, giu, dich, **KW); h = la.nhip(z, B.x, B.y, giu, t, v)
            if h != giu: giu = h; PH.bam(h, t)
            if mp.HEN and la.hen: PH.hen(la.hen, t)
        nh += la.n_nhich
    T = sum(C.values()); f = lambda L: (len(L), [round(sorted(L)[int(len(L) * p)], 1) for p in (.5, .9)], "trong dai %.0f %%" % (100 * sum(x <= 2.4 for x in L) / len(L)))
    print("HEN" if mp.HEN else "NGAY", "| sat vach %.1f %% gio |" % (100 * (C["doc sat"] + C["ngang sat"]) / T), {k: round(100 * v / T, 1) for k, v in C.most_common()}, "| sau re: ngang", f(re_[0]), "doc", f(re_[1]), "| nhich moi giay %.2f" % (nh / n / 8)); print("   o dich: %d nhip | diem bom cach ranh cot >= 2 px: %.1f %% | cach ranh hang >= 2: %.1f %% | ca hai: %.1f %% | rieng luc dang tren vach doc: %.1f %%" % (O_["nhip"], *(100 * O_[k] / O_["nhip"] for k in ("cot", "hang", "ca hai")), 100 * O_["doc va cot"] / max(O_["trong dai thuoc doc"], 1)))


if __name__ == "__main__": main()
