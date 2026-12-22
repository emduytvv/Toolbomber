# Chép dữ liệu quanh mọi lần dính CHẮC (không NGHI) + lúc gục của lô tu19 (10:36-10:40) và tu20 (11:10-11:14) về train/du_lieu/phan_tich_tu19_20/
import json, os, re, shutil, glob as g
B = os.path.expanduser('~/BomberTool/train')
GHI = B + '/du_lieu/ghi'
TT = B + '/tai_lieu/tom_tat'
RA = B + '/du_lieu/phan_tich_tu19_20'
TOMTAT = [('hlm36', 'tc15', 'tu19', '20261217_103626_20261217_103845_hlm36_tc15.md'),
          ('bluee', 'xk6', 'tu19', '20261217_103627_20261217_103805_bluee_xk6.md'),
          ('hlm36', 'tc15', 'tu20', '20261217_111007_20261217_111214_hlm36_tc15.md'),
          ('bluee', 'xk6', 'tu20', '20261217_111005_20261217_111123_bluee_xk6.md')]
TOI_DA = 6
if os.path.isdir(RA): shutil.rmtree(RA)
os.makedirs(RA)

def doc(f):
    kq = {}; cur = None
    for ln in open(f, encoding='utf-8'):
        m = re.match(r'### (2026\d{4}_\d{6}) (\w+)\s+\(.*sống ([\d.]+)/([\d.]+) s', ln)
        if m:
            cur = m.group(1); kq[cur] = dict(song=float(m.group(3)), T=float(m.group(4)), tieu_de=ln.strip('# \n'), trung=[])
        elif ln.startswith('- Trúng theo thời gian:') and cur:
            for p in ln.split(':', 1)[1].split(';'):
                mm = re.match(r'([\d.]+)s (.*)', p.strip())
                if mm and '(NGHI)' not in mm.group(2):
                    kq[cur]['trung'].append((float(mm.group(1)), mm.group(2).strip()))
    return kq

def t_dong(ln):
    ln = ln.strip()
    if ln.startswith('{'):
        try: return json.loads(ln).get('t')
        except Exception: return None
    m = re.match(r'#?\s*([\d.]+)\s', ln)
    return float(m.group(1)) if m else None

def chon(ds, song):
    ds = sorted(ds)
    if not any(l.startswith('GUC') for _, l in ds) and not any(abs(t - song) < 1.5 for t, _ in ds):
        ds.append((song, 'GUC (suy từ "sống" của bộ chấm; chưa chắc là giây chạm cuối)'))
    ds = sorted(ds)
    if len(ds) <= TOI_DA: return ds
    giu = {0, len(ds) - 1}
    gua = [i for i, (_, l) in enumerate(ds) if l.startswith('GUC')]
    giu.update(gua)
    mid = [i for i in range(len(ds)) if i not in giu]
    con = TOI_DA - len(giu)
    for j in range(con): giu.add(mid[round(j * (len(mid) - 1) / max(con - 1, 1))] if con > 1 else mid[len(mid) // 2])
    return [ds[i] for i in sorted(giu)]

tong = []
for (nick, mp, ban, f) in TOMTAT:
    for tran, v in doc(f'{TT}/{f}').items():
        c = g.glob(f'{GHI}/{tran}_{nick}_*')
        if not c: print('khong thay', tran, nick); continue
        d = c[0]
        anh = sorted((float(a[:-4]), a) for a in os.listdir(d) if a.endswith(('.png', '.jpg')))
        cas = chon(v['trung'], v['song'])
        chac = '; '.join(f'{a}s {b}' for a, b in sorted(v['trung']))
        for (t, loai) in cas:
            ten = f"{tran}_{nick}_{int(round(t * 10)):04d}"
            lo, hi = t - 6.0, t + 1.0; qlo, qhi = t - 8, t + 0.6
            o = f'{RA}/{ten}'; os.makedirs(o)
            gan = [a for (s, a) in anh if lo <= s <= hi]
            if len(gan) > 12: gan = [gan[round(j * (len(gan) - 1) / 11)] for j in range(12)]
            for a in gan: shutil.copy2(f'{d}/{a}', o)
            qd = []
            for ln in open(f'{d}/quyet_dinh.txt', encoding='utf-8', errors='replace'):
                tq = t_dong(ln)
                if tq is not None and qlo <= tq <= qhi: qd.append(ln)
            open(f'{o}/quyet_dinh.txt', 'w').writelines(qd)
            nl = 0
            with open(f'{d}/lenh.jsonl', encoding='utf-8', errors='replace') as r, open(f'{o}/lenh.jsonl', 'w') as w:
                for ln in r:
                    try: j = json.loads(ln)
                    except Exception: continue
                    tq = j.get('t', j.get('ts'))
                    if tq is not None and qlo <= tq <= qhi: w.write(ln); nl += 1
            if nl == 0: os.remove(f'{o}/lenh.jsonl')
            with open(f'{o}/ca.md', 'w') as w:
                w.write(f"""# Ca {ten}

- Trận: `{tran}` nick **{nick.upper()}**, map {mp}, bản {ban}, game 3.0.0, máy CỰC KHÓ. Bộ chấm mới (luật 45) báo lần dính CHẮC (khiên vòng răng cưa / Khiên tự động tụt, pet cứu, Kim, rơi thú, gục) ít nhầm hơn tu18 nhưng VẪN CÓ THỂ NHẦM: hãy xác nhận THẬT / NHẦM.
- Mốc cần xác nhận: **{t} s**, loại bộ chấm ghi: **{loai}**. Bóng gây trúng (nếu thật) đặt ~3-3,5 s trước ({t-3.5:.1f}-{t-3.0:.1f} s).
- Ảnh cắt: {len(gan)} khung từ {lo:.1f} s tới {hi:.1f} s (tên file = giây trong trận, vd 0059.39.jpg; có file .png thực ra là JPEG).
- VIDEO bổ sung: `tran_2x.mp4` = CẢ TRẬN tua 2x (640 px), mỗi khung có chữ t=<giây trong trận> ở góc dưới trái; video_giây = giây_trận / 2. Xem thêm khi cần ngữ cảnh ngoài cửa sổ ảnh (khiên thật khác trong trận, hành vi cả trận, thấy lúc gục thật).
- quyet_dinh.txt: {len(qd)} dòng từ {qlo:.1f} tới {qhi:.1f} s (dòng JSON = khung não; dòng `giây tên {{...}}` + dòng `#` = sự kiện / nhật ký). lenh.jsonl: {nl} dòng.

## Tóm tắt lô ghi về trận này

{v['tieu_de']}

## Mọi lần dính CHẮC của trận (tóm tắt tự sinh, bộ chấm có thể sai; không kể mốc NGHI)

{chac}
""")
            tong.append((ten, nick, ban, t, loai, len(gan), len(qd), nl))
            print(ten, loai[:40], len(gan), 'anh', len(qd), 'qd', nl, 'lenh')
open(f'{RA}/danh_sach.md', 'w').write('| ca | nick | bản | giây | loại | ảnh | qd | lenh |\n|---|---|---|---|---|---|---|---|\n' + ''.join('| ' + ' | '.join(str(x) for x in r) + ' |\n' for r in tong))
print('TONG', len(tong))
