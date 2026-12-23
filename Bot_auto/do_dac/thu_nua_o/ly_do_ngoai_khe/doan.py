"""vet that -> cac DOAN thang (mot huong); dem bac thang, roi khe, do lech khi chay. Chi pha danh (<= 14 thung)"""
import sys, json, collections, statistics as tk
sys.path = [p for p in sys.path if 'scratchpad' not in p]; sys.path.insert(0, '/Users/duy/Toolbomber/Bot_auto/cham')
import do_buoc2 as d2, bang_diem as bd
LO = {'26': '040054 040409 040723 041037'.split(), '27': '095952 100307 100621'.split()}

def doan(vet):
    """-> [(t0, t1, truc 'x'|'y', dau, dai px, (x0, y0), (x1, y1))]"""
    R = []; cur = None
    for a, b in zip(vet, vet[1:]):
        if a[5] > 14: cur = None; continue
        if b[0] - a[0] > .1: cur = None; continue
        dx, dy = b[2] - a[2], b[3] - a[3]
        if abs(dx) < .5 and abs(dy) < .5:
            if cur and b[0] - cur[1] > .06: cur = None
            continue
        if abs(dx) > 12 or abs(dy) > 12: cur = None; continue          # nhay / bi day
        truc = 'x' if abs(dx) >= abs(dy) else 'y'; dau = 1 if (dx if truc == 'x' else dy) > 0 else -1
        if cur and cur[2] == truc and cur[3] == dau:
            cur[1] = b[0]; cur[4] += abs(dx if truc == 'x' else dy); cur[6] = (b[2], b[3])
        else:
            cur = [a[0], b[0], truc, dau, abs(dx if truc == 'x' else dy), (a[2], a[3]), (b[2], b[3]), cur is not None]
            R.append(cur)
    return R

def tren(x, y, truc):
    """dang chay theo truc nay thi co o tren duong nang cao cua truc do khong"""
    _, _, dx, dy = d2.vi_tri(x, y)
    return abs(dx) >= 15.0 if truc == 'y' else 6.2 <= dy < 16.0

for lo, ds in LO.items():
    T = 0.; n = 0; dai = []; px = 0.; bac = collections.Counter(); dao = 0; toc = []; H = collections.Counter(); Hn = collections.Counter(); tdoc = tng = 0.
    line = []      # quang lien tuc tren cung mot duong
    for t in ds:
        vet = d2.doc(bd.file_(t))[0]; vet = [p for p in vet]
        D = doan(vet)
        for a, b in zip(vet, vet[1:]):
            if a[5] > 14 or b[0] - a[0] > .1: continue
            dt = b[0] - a[0]; T += dt
            _, _, dx, dy = d2.vi_tri(a[2], a[3])
            if a[6] == 'doc': H[min(int(abs(dx) // 3), 6)] += dt; tdoc += dt
            elif a[6] == 'ngang': Hn[max(min(int((dy + 20) // 4), 9), 0)] += dt; tng += dt
        for d in D:
            n += 1; dai.append(d[4]); px += d[4]
            if d[1] - d[0] > .05: toc.append(d[4] / (d[1] - d[0]))
        for a, b, c in zip(D, D[1:], D[2:]):
            if not (b[7] and c[7]): continue
            if a[2] == c[2] and a[3] == c[3] and b[2] != a[2] and b[4] < 24 and a[4] >= 6 and c[4] >= 6:      # BAC THANG: chay - nhich ngang - chay tiep cung huong
                tr, s = tren(*a[6], a[2]), tren(*b[6], a[2])
                bac[('tren' if tr else 'ngoai') + '->' + ('tren' if s else 'ngoai')] += 1
            if a[2] == b[2] and a[3] == -b[3] and b[4] < 24 and b[1] - b[0] < .12: dao += 1                      # dao nguoc ngan
    dai.sort(); ph = T / 60
    print('LO', lo, 'gio pha danh %.0f s' % T, '| toc giua %.0f px/s' % tk.median(toc), '| di %.0f px = %.0f o' % (px, px / 40))
    print('  so doan thang %d = %.1f /s | dai giua %.1f px, p25 %.1f, p75 %.1f | doan < 12 px: %.0f%% | >= 40 px (1 o): %.0f%% | >= 80 px: %.0f%%' % (n, n / T, dai[n // 2], dai[n // 4], dai[3 * n // 4], 100 * sum(x < 12 for x in dai) / n, 100 * sum(x >= 40 for x in dai) / n, 100 * sum(x >= 80 for x in dai) / n))
    print('  quang duong nam trong doan >= 80 px: %.0f%% | trong doan < 20 px: %.0f%%' % (100 * sum(x for x in dai if x >= 80) / px, 100 * sum(x for x in dai if x < 20) / px))
    tb = sum(bac.values()); print('  bac thang %d = %.1f /phut' % (tb, tb / ph), dict(bac), '| dao nguoc ngan %d = %.1f /phut' % (dao, dao / ph))
    print('  chay DOC, |lech ngang| (px) 0-3,3-6,..,15-18,18-20:', ' '.join('%.0f%%' % (100 * H[k] / tdoc) for k in range(7)))
    print('  chay NGANG, lech doc tu -20, moi 4 px:', ' '.join('%.0f%%' % (100 * Hn[k] / tng) for k in range(10)))
