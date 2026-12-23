#!/usr/bin/env python3
"""MAT DO DI CHUYEN tu luc farm xong (san con <= 14 thung) toi het tran: dung vet + trong so giay cua thuoc di nua o (do_buoc2.doc). Khong dung game.
   PY cham/mat_do.py TRAN RA.json   (vi tri = TAM THAN (x, y + 11,5); o = o bom roi (x, y + 4))
   -> {o: giay tung o 15x13, diem: giay tung diem 4 px 150x130, trong_o: giay theo vi tri trong o 40x40, giay, tu, den, tren}"""
import json, sys
import do_buoc2 as d2
import bang_diem as bd
ten, ra = sys.argv[1:3]
vet = d2.doc(bd.file_(ten))[0]; O = [[0.] * 15 for _ in range(13)]; D = [[0.] * 150 for _ in range(130)]; T = [[0.] * 40 for _ in range(40)]; tong = tren = co = 0.; gio = []
for i, p in enumerate(vet[:-1]):
    t, g, x, y, _, thung, mv, _, (a, b, c) = p
    if thung > d2.CON_THUNG: continue
    dt = min(vet[i + 1][0] - t, d2.DT_MAX); gio.append(g); tong += dt
    O[min(max(int((y + 4) // 40), 0), 12)][min(max(int(x // 40), 0), 14)] += dt
    D[min(max(int((y + 11.5) // 4), 0), 129)][min(max(int(x // 4), 0), 149)] += dt; T[int((y + 11.5) % 40)][int(x % 40)] += dt
    if (a or b) if mv == "doc" else c if mv == "ngang" else (a or b or c): co += dt; tren += dt * bool(d2.loai(p))
json.dump(dict(ten=ten, o=O, diem=D, trong_o=T, giay=tong, tu=min(gio), den=max(gio), tren=tren, co=co), open(ra, "w"))
print(ten, "giay %.1f tu g%.1f den g%.1f nua o %.1f %%" % (tong, min(gio), max(gio), 100 * tren / co))
