# Lam du lieu cho 1 tran:  lam_tran.py tran_02 [quet] [giay] [clip] [mon] [nhot] [anh]   (khong ghi doi so = lam het)
# Chay qua do_dac/nang.sh. Doc video da cat khung (lib.CROP), ghi vao tran_XX/. File nang (.mp4, anh, .npz) khong vao git.
import sys, os, json, csv, subprocess, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib, tran_ds
from cyan2 import candidatos

DIR = lib.DIR
FT = '/private/tmp/claude-501/s/756992140192/scratchpad/pro5/ft'    # dac trung tung khung (tam)
os.makedirs(FT, exist_ok=True)
CX = [314, 362, 410, 458, 505.5, 554]

def thu_muc(d):
    p = os.path.join(DIR, d['id']); os.makedirs(os.path.join(p, 'anh'), exist_ok=True); return p

def cell(f, i):
    cx = int(round(CX[i])); return f[699:715, cx + 6:cx + 18]

# ------------------------------------------------------------------ quet: 1 luot doc khung
def quet(d):
    c0, c1 = tran_ds.khoang_clip(d)
    cap = lib.mo(tran_ds.V[d['v']]); cap.set(0, c0 * 1000)
    T = []; TM = []; F = []; P = []; V = []
    while True:
        ok, f = cap.read(); t = cap.get(0) / 1000
        if not ok or t > c1: break
        T.append(t)
        v, cf = lib.doc_dong_ho(f); TM.append((-1 if v is None else v, cf))
        b = lib.ban(f); h = cv2.cvtColor(b, cv2.COLOR_BGR2HSV)
        m = ((h[..., 0] >= 90) & (h[..., 0] <= 106) & (h[..., 1] >= 70) & (h[..., 2] >= 170)).astype(np.float32)
        F.append(m.reshape(13, 48, 15, 48).mean((1, 3)).astype(np.float16))
        P.append(np.array([cv2.cvtColor(cell(f, i), cv2.COLOR_BGR2GRAY) for i in range(6)], np.float16))
        V.append(float(cv2.cvtColor(b[::6, ::6], cv2.COLOR_BGR2HSV)[..., 2].mean()))
    np.savez_compressed('%s/%s.npz' % (FT, d['id']), T=np.array(T), TM=np.array(TM), F=np.array(F), P=np.array(P), V=np.array(V))
    return len(T)

def nap(d):
    return np.load('%s/%s.npz' % (FT, d['id']))

# ------------------------------------------------------------------ giay: dong ho -> giay tran
def giay(d):
    z = nap(d); T = z['T']; TM = z['TM']
    R = np.column_stack([T, TM[:, 0], TM[:, 1]])
    # chi dung doan dang choi: tu cd1 (hoac dau) toi ov (hoac cuoi)
    a = d['cd1'] if d['cd1'] is not None else T[0]
    b = d['ov'] if d['ov'] is not None else T[-1]
    sel = (R[:, 0] >= a - 0.3) & (R[:, 0] <= b + 0.5)
    kh = lib.khop_gio(R[sel])
    out = dict(id=d['id'], video=tran_ds.FILE[d['v']], cd0=d['cd0'], cd1=d['cd1'], ov=d['ov'], r0=d['r0'], r1=d['r1'], kq=d['kq'], ghi_chu=d['thieu'])
    c0, c1 = tran_ds.khoang_clip(d); out['clip0'] = c0; out['clip1'] = c1
    if kh:
        out['dong_ho'] = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in kh.items()}
        out['t0'] = round(kh['a'], 2)                 # giay video luc giay tran = 0 (dong ho 03:00 -> 02:59)
        out['toc_do'] = round(kh['s'], 4)             # giay video / giay game
        out['thieu_dau_s'] = round(max(0.0, kh['e_dau'] if d['cd1'] is None else 0.0), 1) if d['cd1'] is None else 0.0
        if d['cd1'] is None:
            out['thieu_dau_s'] = round(float(kh['e_dau']), 0)
        if d['ov'] is not None: out['giay_ket'] = round(d['ov'] - kh['a'], 2)
        if d['r0'] is not None: out['giay_bang_kq'] = round(d['r0'] - kh['a'], 2)
    else:
        out['dong_ho'] = None
        if d['cd1'] is not None:                                   # khong doc duoc dong ho: uoc t0 = cd1 + 0,75 (cac tran khac 0,7-0,8), sai ~0,1 s
            out['t0'] = round(d['cd1'] + 0.75, 2); out['toc_do'] = 1.0; out['thieu_dau_s'] = 0.0; out['t0_uoc'] = True
            if d['ov'] is not None: out['giay_ket'] = round(d['ov'] - out['t0'], 2)
    p = thu_muc(d); json.dump(out, open(p + '/thoi_gian.json', 'w'), ensure_ascii=False, indent=1)
    return out

# ------------------------------------------------------------------ clip
def clip(d):
    p = thu_muc(d); c0, c1 = tran_ds.khoang_clip(d)
    src = '%s/%s.mp4' % (lib.CROP, tran_ds.V[d['v']])
    out = p + '/tran.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-hwaccel', 'videotoolbox', '-ss', '%.3f' % c0, '-t', '%.3f' % (c1 - c0), '-i', src,
                    '-fps_mode', 'passthrough', '-c:v', 'h264_videotoolbox', '-b:v', '4M', '-pix_fmt', 'yuv420p', '-an', out], check=True)
    return out

# ------------------------------------------------------------------ mon
def _lib_so():
    f = DIR + '/mau/so_mon.npz'
    if not os.path.exists(f): return []
    z = np.load(f); return [(int(s), int(dg), p) for s, dg, p in zip(z['slot'], z['digit'], z['P'])]

def _norm(p): p = p.astype(np.float32); return (p - p.mean()) / (p.std() + 1e-3)

def doc_so(p, thu_vien, slot):
    """p: mang gray 16x12 da lam min. tra (so, khoang cach)"""
    best = {}
    for s, dg, q in thu_vien:
        dist = float(((_norm(p) - _norm(q)) ** 2).mean()) * (1.0 if s == slot else 1.35)
        if dist < best.get(dg, 9): best[dg] = dist
    if not best: return None, 9.0
    k = min(best, key=best.get); return k, best[k]

def mon(d, ngay=None):
    z = nap(d); T = z['T']; P = z['P'].astype(np.float32); n = len(T)
    g = giay_hien(d); lib_so = _lib_so()
    a = d['cd1'] if d['cd1'] is not None else T[0]
    b = (d['r0'] - 0.2) if d['r0'] else (d['ov'] + 6.0 if d['ov'] else T[-1])
    def med(i, x, y):
        sel = (T >= T[i] + x) & (T <= T[i] + y)
        return np.median(P[sel], axis=0) if sel.any() else P[i]
    ev = []
    for s in range(6):
        d_s = np.zeros(n)
        for i in range(n):
            if T[i] < a or T[i] > b or T[i] - 0.3 < T[0] or T[i] + 0.3 > T[-1]: continue
            d_s[i] = np.abs(med(i, -0.45, -0.15)[s] - med(i, 0.15, 0.45)[s]).mean()
        i = 0
        while i < n:
            if d_s[i] > 5.0:
                j = i
                while j + 1 < n and d_s[j + 1] > 5.0: j += 1
                k = i + int(np.argmax(d_s[i:j + 1])); ev.append((float(T[k]), s, float(d_s[k]))); i = j + 1
            else: i += 1
    ev.sort()
    # trang thai dau: doc o ~1,5 s sau khi het dem nguoc
    i0 = int(np.argmin(np.abs(T - (a + 1.5)))); dau = []
    for s in range(6):
        dg, dist = doc_so(med(i0, -0.1, 0.1)[s], lib_so, s); dau.append((dg, dist))
    cur = [x[0] for x in dau]; rows = []
    for t, s, dd in ev:
        if t < a + 1.0: continue          # nhieu luc het dem nguoc
        i = int(np.argmin(np.abs(T - t)))
        pb = med(i, 0.2, 0.5)[s]
        lib_ = lib_so
        fr, dfr = doc_so(pb, lib_, s)      # doc tu do (khong rang buoc)
        cu = cur[s]
        if fr is not None and dfr < 0.35 and cu is not None and fr == cu: continue    # chi la nhieu hinh, so khong doi
        if fr is not None and dfr < 0.35 and (cu is None or fr < cu):
            mo, dist = fr, dfr
        else:
            best = (9, None)
            for dg in range(0, (cu if cu is not None else 4)):
                dist_ = min([float(((_norm(pb) - _norm(q)) ** 2).mean()) * (1.0 if sl == s else 1.35) for sl, dgg, q in lib_ if dgg == dg] or [9])
                if dist_ < best[0]: best = (dist_, dg)
            mo, dist = best[1], max(best[0], 0.36)
        rows.append(dict(t=t, slot=s + 1, d=dd, cu=cu, moi=mo, dmoi=dist, dcu=dau[s][1]))
        if mo is not None: cur[s] = mo
    return rows, g, dau

def anh_bar(f, x4=4):
    return cv2.resize(f[668:720, 190:600], None, fx=x4, fy=x4, interpolation=cv2.INTER_CUBIC)

def giay_hien(d):
    f = '%s/%s/thoi_gian.json' % (DIR, d['id'])
    return json.load(open(f)) if os.path.exists(f) else None

def ghi_mon(d, rows, g, dau):
    p = thu_muc(d); t0 = g['t0'] if g and g.get('t0') is not None else None
    bm = {}
    f = p + '/bo_mon.json'
    if os.path.exists(f): bm = json.load(open(f))
    json.dump(dict(so_dau=[x[0] for x in dau], khoang_cach=[round(x[1], 2) for x in dau]), open(p + '/mon_dau.json', 'w'))
    with open(p + '/mon.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['giay_tran', 'giay_video', 'giay_clip', 'o', 'mon', 'so_cu', 'so_moi', 'do_chac', 'ghi_chu'])
        for r in rows:
            gt = '' if t0 is None else '%.2f' % (r['t'] - t0)
            ok = r['cu'] is not None and r['moi'] is not None and r['dcu'] < 0.5 and r['dmoi'] < 0.5 and r['cu'] > r['moi']
            w.writerow([gt, '%.2f' % r['t'], '%.2f' % (r['t'] - g['clip0']), r['slot'], bm.get(str(r['slot']), '?'),
                        '?' if r['cu'] is None else r['cu'], '?' if r['moi'] is None else r['moi'], 'cao' if ok else 'thap',
                        '' if ok else 'so khong chac / can xem tay (cung la su kien doi o %d)' % r['slot']])

# ------------------------------------------------------------------ nhot (ung vien tu bong xanh dung yen)
def nhot(d):
    z = nap(d); g = giay_hien(d); T = z['T']; F = z['F'].astype(np.float32)
    a = d['cd1'] if d['cd1'] is not None else T[0]
    ov = d['ov']
    C = candidatos(F, T, ov=(ov - 0.3 if ov else None))
    C = [c for c in C if c[0] >= a]
    p = thu_muc(d); t0 = g['t0'] if g and g.get('t0') is not None else None
    with open(p + '/nhot_ungvien.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(['giay_tran_tu', 'giay_tran_den', 'giay_video_tu', 'giay_video_den', 'cot', 'hang', 'do_phu'])
        for t0_, t1_, c, r, m in C:
            w.writerow(['' if t0 is None else '%.2f' % (t0_ - t0), '' if t0 is None else '%.2f' % (t1_ - t0), '%.2f' % t0_, '%.2f' % t1_, c, r, '%.2f' % m])
    return C

# ------------------------------------------------------------------ anh: tam anh ghep
def _nhan(im, txt):
    cv2.putText(im, txt, (4, 17), 0, .55, (0, 0, 0), 3); cv2.putText(im, txt, (4, 17), 0, .55, (0, 255, 255), 1)

def tam_anh(video, times, t0, out, cols=4, cw=480, tieude=None):
    """times: giay video; ghi nhan = giay tran (t - t0). Ban 15x13 o, cat khoi cua so; luoi o khong ve (de khong che hinh)."""
    cap = lib.mo(video); ch = int(round(cw * 624 / 720)); R = []
    for t in times:
        f, tt = lib.doc_khung(cap, t)
        if f is None: im = np.zeros((ch, cw, 3), np.uint8)
        else:
            im = cv2.resize(lib.ban(f), (cw, ch), interpolation=cv2.INTER_AREA)
            _nhan(im, ('t=%+.2f' % (tt - t0)) if t0 is not None else ('v%.2f' % tt))
        R.append(im)
    while len(R) % cols: R.append(np.zeros((ch, cw, 3), np.uint8))
    sheet = np.vstack([np.hstack(R[i:i + cols]) for i in range(0, len(R), cols)])
    if tieude: cv2.rectangle(sheet, (0, 0), (sheet.shape[1] - 1, sheet.shape[0] - 1), (0, 0, 0), 1)
    cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])

def anh_dau(d, g):
    t0 = g['t0']; v = tran_ds.V[d['v']]; p = thu_muc(d) + '/anh'
    ts = [t0 + k / 3.0 for k in range(0, 61)][:60]        # 0-20 s, 3 hinh/s
    for i in range(0, 60, 12):
        tam_anh(v, ts[i:i + 12], t0, '%s/dau_%02d-%02ds.jpg' % (p, int(round((ts[i] - t0))), int(round(ts[min(i + 11, 59)] - t0) + 1)))

def anh_tong_quan(d, g):
    t0 = g['t0']; v = tran_ds.V[d['v']]; p = thu_muc(d) + '/anh'
    a = max(t0, d['cd1'] or t0); b = (d['r0'] - 0.3) if d['r0'] else (d['ov'] + 3 if d['ov'] else t0 + 60)
    ts = list(np.arange(a, b, 1.0)); k = 0
    for i in range(0, len(ts), 24):
        tam_anh(v, ts[i:i + 24], t0, '%s/tong_quan_%d.jpg' % (p, k), cols=6, cw=320); k += 1

def anh_nhot(d, g, ca):
    """ca: list (giay_video_bat_dau) cua ca nhot"""
    t0 = g['t0']; v = tran_ds.V[d['v']]; p = thu_muc(d) + '/anh'
    for n, tc in enumerate(ca, 1):
        ts = [tc - 4.0 + k / 8.0 for k in range(0, 45)]
        for j in range(0, 45, 12):
            tam_anh(v, ts[j:j + 12], t0, '%s/nhot%d_%d.jpg' % (p, n, j // 12 + 1))

def anh_mon(d, g, rows):
    t0 = g['t0']; v = tran_ds.V[d['v']]; p = thu_muc(d) + '/anh'
    # gop cac su kien cach nhau < 2,5 s thanh 1 cua so
    W = []
    for r in rows:
        if W and r['t'] - W[-1][1] < 2.5: W[-1][1] = r['t']; W[-1][2].append(r)
        else: W.append([r['t'], r['t'], [r]])
    for k, (a, b, rs) in enumerate(W, 1):
        ts = [a - 1.0 + j / 8.0 for j in range(0, int((b - a + 2.5) * 8) + 1)]
        for j in range(0, len(ts), 12):
            tam_anh(v, ts[j:j + 12], t0, '%s/mon%02d_o%s_%d.jpg' % (p, k, '-'.join(sorted({str(r['slot']) for r in rs})), j // 12 + 1))

def anh_kiem_mon(d, g, rows):
    """tam kiem so xN: moi su kien 1 hang: o nho truoc / sau (phong 6 lan)"""
    cap = lib.mo(tran_ds.V[d['v']]); R = []
    for r in rows:
        row = []
        for dt in (-0.5, 0.5):
            f, tt = lib.doc_khung(cap, r['t'] + dt)
            if f is None: continue
            c = cv2.resize(cell(f, r['slot'] - 1), None, fx=6, fy=6, interpolation=cv2.INTER_CUBIC); row.append(c)
        im = np.hstack(row); im = cv2.copyMakeBorder(im, 0, 0, 0, 300, cv2.BORDER_CONSTANT, value=(255, 255, 255))
        cv2.putText(im, 'o%d t=%.2f %s->%s' % (r['slot'], r['t'] - g['t0'], r['cu'], r['moi']), (150, 60), 0, .8, (0, 0, 0), 2); R.append(im)
    if R: cv2.imwrite(thu_muc(d) + '/anh/kiem_mon.jpg', np.vstack(R)[:, :1000])

def anh_thanh_mon(d, g):
    cap = lib.mo(tran_ds.V[d['v']]); p = thu_muc(d) + '/anh'
    f, _ = lib.doc_khung(cap, g['t0'] + 1.5); cv2.imwrite(p + '/thanh_mon_dau.png', anh_bar(f))
    ov = d['ov'] or g['clip1'] - 2
    f, _ = lib.doc_khung(cap, ov - 0.3); cv2.imwrite(p + '/thanh_mon_cuoi.png', anh_bar(f))


if __name__ == '__main__':
    ids = [sys.argv[1]]; st = sys.argv[2:] or ['quet', 'giay', 'clip', 'mon', 'nhot']
    d = tran_ds.BY_ID[ids[0]]
    if 'quet' in st: print('quet', quet(d), 'khung')
    if 'giay' in st: print('giay', json.dumps(giay(d), ensure_ascii=False))
    if 'clip' in st: print('clip', clip(d))
    if 'mon' in st:
        rows, g, dau = mon(d); ghi_mon(d, rows, g, dau)
        print('mon dau', dau)
        for r in rows: print('mon %.2f o%d %s->%s (%.2f %.2f)' % (r['t'], r['slot'], r['cu'], r['moi'], r['dcu'], r['dmoi']))
    g = giay_hien(d)
    if 'anh' in st:
        anh_thanh_mon(d, g); anh_dau(d, g)
        rows, g, dau = mon(d); anh_kiem_mon(d, g, rows); anh_mon(d, g, rows); anh_tong_quan(d, g)
        f = thu_muc(d) + '/nhot.csv'
        if os.path.exists(f):
            ca = [float(r['giay_video_bat_dau']) for r in csv.DictReader(open(f))]
            anh_nhot(d, g, ca)
    if 'nhot' in st:
        for c in nhot(d): print('nhot', [round(x, 2) for x in c])

