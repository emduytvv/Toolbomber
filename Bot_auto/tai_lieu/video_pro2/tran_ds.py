# Danh sach tran (tim bang feat.py + seg.py roi duyet bang mat). Giay = giay trong video goc.
# cd0/cd1: bat dau / het man toi dem nguoc 3-2-1 ("DAU!!" hien ngay sau cd1); ov: luc chu THANG!! / SAC NUOC!! hien (het van);
# r0/r1: bang ket qua hien / tat. kq = ket qua cua nguoi quay (nguoi pro): thang / thua / ?.
# thieu = ghi chu dau / duoi bi thieu.
V = {
    'v1': '11.49.27', 'v2': '11.58.25', 'v3': '12.03.34', 'v4': '12.12.01', 'v5': '12.22.10',
}
FILE = {
    'v1': 'Screen Recording 2026-12-19 at 11.49.27.mov', 'v2': 'Screen Recording 2026-12-19 at 11.58.25.mov',
    'v3': 'Screen Recording 2026-12-19 at 12.03.34.mov', 'v4': 'Screen Recording 2026-12-19 at 12.12.01.mov',
    'v5': 'Screen Recording 2026-12-19 at 12.22.10.mov',
}
DUR = {'v1': 533.4, 'v2': 304.0, 'v3': 498.4, 'v4': 577.0, 'v5': 1336.6}

def T(v, cd0, cd1, ov, r0, r1, kq, thieu='', clip0=None, clip1=None):
    return dict(v=v, cd0=cd0, cd1=cd1, ov=ov, r0=r0, r1=r1, kq=kq, thieu=thieu, clip0=clip0, clip1=clip1)

DS = [
    # ---- video 1 (11.49.27)
    T('v1', None, None, 116.6, 120.1, 124.7, 'thang', 'thieu dau (video bat dau giua tran)'),
    T('v1', 128.3, 130.4, 215.8, 219.2, 223.8, 'thang'),
    T('v1', 226.4, 228.6, 313.4, 316.8, 321.4, 'thang'),
    T('v1', 332.5, 334.8, 378.3, 381.7, 386.6, 'thang'),
    T('v1', 387.6, 389.6, 465.3, 468.4, 473.1, 'thang'),
    T('v1', 474.4, 476.4, 523.1, 526.2, 531.0, 'thang'),
    # ---- video 2 (11.58.25)
    T('v2', None, 0.0, 32.0, 35.1, 40.0, 'thang', 'dau: video bat dau luc chu DAU!! (thieu man dem nguoc)'),
    T('v2', 42.0, 44.1, 99.7, 102.6, 107.3, 'thua'),
    T('v2', 109.1, 111.4, 286.4, None, None, 'thua', 'duoi: cua so game bi doi cho ~289 s, khong thay bang ket qua', clip1=289.0),
    # ---- video 3 (12.03.34)
    T('v3', None, None, 25.1, 28.2, 33.1, 'thang', 'thieu dau (video bat dau giua tran; 0-4 s la cua so khac)', clip0=4.0),
    T('v3', 38.4, 40.8, 42.0, 45.1, 49.8, 'thang', 'doi thu roi ngay (van 1-3 s)'),
    T('v3', 51.8, 54.1, None, None, None, '?', 'khong co chu THANG/SAC: nguoi quay thoat ra phong cho ~124 s', clip1=124.4),
    T('v3', 144.5, 146.8, 185.0, 188.3, 193.0, 'thang'),
    T('v3', 198.4, 200.4, 247.8, 250.9, 255.8, 'thua'),
    T('v3', 256.9, 259.2, 409.6, 412.7, 417.3, 'thang'),
    T('v3', 418.6, 420.7, None, None, None, '?', 'thieu duoi (video het luc 498 s, chua xong tran)'),
    # ---- video 4 (12.12.01)
    T('v4', None, None, 21.9, 25.3, 29.9, 'thang', 'thieu dau (video bat dau giua tran)'),
    T('v4', 31.2, 33.3, 103.2, 106.5, 111.1, 'thang'),
    T('v4', 112.4, 114.8, 171.0, 174.1, 179.0, 'thang'),
    T('v4', 180.0, 182.3, 194.6, 197.7, 202.4, 'thua'),
    T('v4', 205.8, 207.9, 241.8, 245.2, 249.9, 'thang'),
    T('v4', 250.6, 253.0, 313.5, 316.6, 321.3, 'thang'),
    T('v4', 322.6, 324.7, 362.5, 365.8, 370.6, 'thang'),
    T('v4', 377.8, 380.1, None, None, None, '?', 'thieu duoi (hinh game het ~410 s, sau do la trang dang nhap TikTok)', clip1=410.0),
    # ---- video 5 (12.22.10)
    T('v5', None, None, 28.2, None, None, 'thang', 'thieu dau (video bat dau giua tran); khong thay bang ket qua (bi popup che)', clip1=33.0),
    T('v5', 42.8, 45.0, 104.1, 107.3, 112.1, 'thang'),
    T('v5', 114.6, 116.9, 152.0, 155.3, 160.1, 'thang'),
    T('v5', 160.8, 162.8, 241.8, 245.1, 249.8, 'thang', 'giua tran (186-192 s) man hinh doi sang trinh duyet ~6 s'),
    T('v5', 251.6, 253.8, 277.9, 281.2, 286.0, 'thang'),
    T('v5', 286.5, 288.7, 323.8, 327.0, 331.8, 'thang'),
    T('v5', 332.3, 334.6, 378.3, 381.6, 386.3, 'thang'),
    T('v5', 389.8, 392.1, 476.9, 480.1, 484.7, 'thang'),
    T('v5', 485.7, 488.0, 549.1, 552.4, 557.2, 'thang'),
    T('v5', 558.4, 560.7, 666.2, 669.4, 674.2, 'thang'),
    T('v5', 678.7, 680.9, 738.3, 741.6, 746.4, 'thang'),
    T('v5', 750.9, 753.1, 813.6, 816.6, 821.4, 'thua'),
    T('v5', 821.9, 824.2, 919.6, 922.9, 927.6, 'thang'),
    T('v5', 928.4, 930.6, 1047.6, 1050.9, 1055.7, 'thang'),
    T('v5', 1061.0, 1063.2, 1100.1, 1105.4, 1108.1, 'thang'),
    T('v5', 1108.9, 1111.2, 1138.5, None, None, 'thang', 'bang ket qua khong duoc template nhan (xem tay)'),
    T('v5', 1149.8, 1152.0, 1199.0, 1202.3, 1207.1, 'thang'),
    T('v5', 1208.3, 1210.6, 1251.4, None, None, 'thang', 'bang ket qua khong duoc template nhan (xem tay)'),
    T('v5', 1260.8, 1263.0, 1296.6, None, None, 'thang', 'bang ket qua khong duoc template nhan (xem tay)'),
    T('v5', 1305.2, 1307.5, None, None, None, '?', 'thieu duoi (video het luc 1336 s, chua xong tran)'),
]
for i, d in enumerate(DS):
    d['id'] = 'tran_%02d' % (i + 1)
BY_ID = {d['id']: d for d in DS}

def khoang_clip(d):
    """doan video xuat ra: tu 1 s truoc man dem nguoc (hoac dau video) toi het bang ket qua + 0,5 s"""
    c0 = d['clip0'] if d['clip0'] is not None else (max(0.0, d['cd0'] - 1.0) if d['cd0'] else (0.0 if d['cd1'] is None else 0.0))
    if d['clip1'] is not None: c1 = d['clip1']
    elif d['r1']: c1 = d['r1'] + 0.5
    elif d['ov']: c1 = d['ov'] + 6.0
    else: c1 = DUR[d['v']]
    return c0, min(c1, DUR[d['v']])
