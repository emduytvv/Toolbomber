"""BUOC 0 cua goi 1 "di theo ray": phat lai mot tran lo 27 qua DUNG ban nao da danh, luu SAN (lich tia du bao, bom, o di duoc) + vi tri that + tia THAT tung nhip, tu luc con <= 14 thung.
Chi doc ban ghi, khong dung game. mo_phong.py doc file .pkl nay (khong phai chay lai nao moi lan thu).
    PY -I mo_phong_san.py CAY_NAO(Bot_auto cua 76d4c56) TRAN RA.pkl"""
import sys, os, glob, pickle
sys.path = [p for p in sys.path if p not in ("", ".") and "scratchpad" not in p]; sys.dont_write_bytecode = True
R = "/Users/duy/Toolbomber/Bot_auto"


def main():
    G, T, ra = sys.argv[1:4]
    os.chdir(G + "/nao_pro/do"); sys.path[:0] = [G + "/nao_pro/do"]
    import canh, vong_pro
    from duong import VEC
    C = canh.Canh(glob.glob(R + "/do_dac/ban_ghi/20261223_%s_pro.jsonl.gz" % T)[0]); dk = canh.Phim(); N = []; L = C.lenh; kl = 0
    v = vong_pro.VongPro(dk, None, "canh", lambda ten, **k: None, xem=True, tsp=vong_pro.doc_tsp()); nao = v.nao; nho = {}
    chung = lambda z: nho.setdefault(z, z)                                   # dung chung cac bo giong nhau cho file nho
    for s in C.S:
        hn = s.get("huong_nhan"); hn = tuple(hn) if hn else None; dk.giu = dk.phim = next((h for h, a in enumerate(VEC) if a == hn), None)
        while kl < len(L) and L[kl][0] <= s["t"]:
            try: nao.cua.da_bam_space(L[kl][1], L[kl][0], 8)
            except Exception: pass
            kl += 1
        try: v.xu_ly(s, C.kb, ())
        except Exception:
            if N: raise
        san = getattr(nao, "san", None); m = next((n for n in s["nguoi"] if n["minh"]), None)
        if san is None or m is None or s["luoi"].count("2") > 14: continue
        q = v.q; cua = nao.cua
        N.append(dict(t=s["t"], gio=s["gio"], now=san.now, v=san.v, toc=m["toc"], luoi=chung(s["luoi"]), di=chung(tuple(san.di)), khoang=chung(tuple(tuple(map(tuple, k)) for k in san.khoang)),
                      bong=chung(tuple(sorted(san.bong))), cho=chung(tuple(sorted({z[0] for z in cua.cho}))), tia=chung(tuple(sorted({z[1] * 15 + z[0] for z in s["tia"]}))),      # tia THAT dang hien (o nao co tia)
                      bom=tuple((b[0], b[2] * 15 + b[1], s["t"] - C.hien[b[0]], b[0] in C.minh) for b in s["bong"]), x=m["x"], y=m["y"], giu=dk.giu, song=bool(m["song"] and not m["nhot"] and not m["guc"]), khien=bool(m["khien"] or m["bat_tu"]),
                      viec=q and q.viec, dich=q and q.dich, may=tuple((n["x2"], n["y2"], bool(n["nhot"]), bool(n["guc"] or not n["song"])) for n in s["nguoi"] if not n["minh"])))
    pickle.dump(dict(tran=T, N=N, lenh=C.lenh, minh=C.minh), open(ra, "wb")); print(T, len(N), N[0]["gio"], N[-1]["gio"], len(nho))


if __name__ == "__main__": main()
