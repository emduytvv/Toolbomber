# Thu vien chung cho video_pro2: doc khung da cat (960x720 = cua so game 800x600 x 1.2), dong ho GIOI HAN, thanh mon.
# Khung toa do 960x720: ban 15 cot x 13 hang, o 48 px, goc ban (24, 49); thanh mon y 668-720; dong ho x 860-930, y 90-110.
import cv2, numpy as np, os, json

DIR = os.path.dirname(os.path.abspath(__file__))
CROP = '/private/tmp/claude-501/s/756992140192/scratchpad/pro5/crop'   # video da cat khung (tam, khong vao git)
BX, BY, CELL = 24, 49, 48

def mo(video):
    return cv2.VideoCapture('%s/%s.mp4' % (CROP, video))

def doc_khung(cap, t):
    cap.set(0, t * 1000); ok, f = cap.read()
    return (f if ok else None), cap.get(0) / 1000

def ban(f):
    return f[BY:BY + 13 * CELL, BX:BX + 15 * CELL]

# ---------------- dong ho GIOI HAN mm:ss ----------------
_TM = None
CELLS = {'B': 876, 'C': 898, 'D': 914}

def _patch(f, x):
    r = f[90:110, x - 3:x + 17].astype(int)
    return ((r[..., 2] > 160) & (r[..., 0] < 160) & (r[..., 2] - r[..., 0] > 60)).astype(np.float32)

def _tm():
    global _TM
    if _TM is None:
        d = np.load(os.path.join(DIR, 'mau/timer_tp.npz')); _TM = {int(k): d[k] for k in d.files}
    return _TM

def doc_dong_ho(f):
    """tra (so giay con lai, do tin) hoac (None, 0)"""
    out = []; cf = 1
    for c in 'BCD':
        p = _patch(f, CELLS[c])
        if p.sum() < 8: return None, 0
        best = (-1, None)
        for k, t in _tm().items():
            r = cv2.matchTemplate(p, t[:, 3:17], cv2.TM_CCOEFF_NORMED).max()
            if r > best[0]: best = (r, k)
        out.append(best[1]); cf = min(cf, best[0])
    return out[0] * 60 + out[1] * 10 + out[2], cf

def chuoi_dong_ho(video, t0, t1):
    """doc dong ho moi khung trong [t0, t1] -> mang (t, so giay con lai, tin)"""
    cap = mo(video); cap.set(0, t0 * 1000); R = []
    while True:
        ok, f = cap.read(); t = cap.get(0) / 1000
        if not ok or t > t1: break
        v, cf = doc_dong_ho(f)
        R.append((t, -1 if v is None else v, cf))
    return np.array(R)

def khop_gio(R, tin=0.55):
    """Tu chuoi dong ho: giay trong video luc dong ho cham moi giay -> t = a + s*e (e = 180 - con lai).
    tra dict: a (giay video luc e=0), s (giay video / giay game), sai (do lech chuan), n, e_dau, e_cuoi"""
    ok = (R[:, 1] >= 0) & (R[:, 1] <= 180) & (R[:, 2] >= tin)
    t = R[ok, 0]; v = R[ok, 1]
    if len(t) < 5: return None
    # loc median 7 khung roi bat don dieu (con lai chi giam)
    k = 7; vm = np.array([np.median(v[max(0, i - k // 2):i + k // 2 + 1]) for i in range(len(v))])
    for i in range(1, len(vm)): vm[i] = min(vm[i], vm[i - 1])
    # thoi diem dau tien thay moi gia tri
    first = {}
    for ti, vi in zip(t, vm):
        if vi not in first: first[vi] = ti
    E = np.array([180 - k for k in first]); T = np.array([first[k] for k in first])
    # bo gia tri dau (co the da dang do giua chung) : giu E >= E.min()+1
    o = np.argsort(E); E = E[o]; T = T[o]
    if len(E) < 4: return None
    E1, T1 = E[1:], T[1:]            # bo gia tri dau tien (khong biet luc chuyen)
    sl = []
    for i in range(len(E1)):
        for j in range(i + 1, len(E1)):
            if E1[j] - E1[i] >= 3: sl.append((T1[j] - T1[i]) / (E1[j] - E1[i]))
    s = float(np.median(sl)) if sl else 1.0
    a = float(np.median(T1 - s * E1))
    res = T1 - (a + s * E1)
    # loai diem lech > 0.35 s roi khop lai
    g = np.abs(res) < 0.35
    if g.sum() >= 4:
        A = np.vstack([np.ones(g.sum()), E1[g]]).T; a, s = np.linalg.lstsq(A, T1[g], rcond=None)[0]
        res = T1 - (a + s * E1)
    return dict(a=float(a), s=float(s), sai=float(np.std(res[np.abs(res) < 0.5])) if (np.abs(res) < 0.5).sum() > 2 else None,
                n=int(len(E1)), e_dau=int(E.min()), e_cuoi=int(E.max()), t_dau=float(T.min()), t_cuoi=float(T.max()))
