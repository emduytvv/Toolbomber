# Chép dữ liệu quanh MỌI mốc trúng (kể cả NGHI) + lúc gục của lô tu18 (17/12 10:07-10:10) về train/du_lieu/phan_tich_tu18/
import json, os, re, shutil, glob as g
B = os.path.expanduser('~/BomberTool/train')
GHI = B + '/du_lieu/ghi'
TT = B + '/tai_lieu/tom_tat'
RA = B + '/du_lieu/phan_tich_tu18'
TOMTAT = {('hlm36', 'tc15'): TT + '/20261217_100701_20261217_101017_hlm36_tc15.md',
          ('bluee', 'xk6'): TT + '/20261217_100700_20261217_100824_bluee_xk6.md'}
# mốc bổ sung: lúc bộ chấm báo "sống" (gục) mà không có trong danh sách trúng
THEM = {('20261217_100701', 'hlm36'): [(24.8, 'MOC_BO_CHAM_GUC_24.8 (bộ chấm báo sống 24,8/191,4 s; nghi sai: trận thật là HÒA)', True)],
        ('20261217_101017', 'hlm36'): [(82.1, 'MOC_SONG_82.1 (bộ chấm báo sống 82,1/91,3 s, có thể là lúc gục)', True)]}
if os.path.isdir(RA):
    shutil.rmtree(RA)
os.makedirs(RA)

def doc_trung(f):
    kq = {}; cur = None; dong = {}
    for ln in open(f, encoding='utf-8'):
        m = re.match(r'\| (2026\d{4}_\d{6}) \| (\w+) \| tu', ln)
        if m: dong[m.group(1)] = ln.strip()
        m = re.match(r'### (2026\d{4}_\d{6}) (\w+)', ln)
        if m:
            cur = m.group(1); kq[cur] = dict(trung=[], chet=ln.strip('# \n'))
        elif ln.startswith('- Trúng theo thời gian:') and cur:
            for p in ln.split(':', 1)[1].split(';'):
                mm = re.match(r'([\d.]+)s (.*)', p.strip())
                if mm:
                    nghi = '(NGHI)' in mm.group(2)
                    kq[cur]['trung'].append((float(mm.group(1)), mm.group(2).replace('(NGHI)', '').strip(), nghi))
    for k in kq: kq[k]['dong'] = dong.get(k, '')
    return kq

def t_dong(ln):
    ln = ln.strip()
    if ln.startswith('{'):
        try: return json.loads(ln).get('t')
        except Exception: return None
    m = re.match(r'#?\s*([\d.]+)\s', ln)
    return float(m.group(1)) if m else None

tong = []
for (nick, mp), f in TOMTAT.items():
    for tran, v in doc_trung(f).items():
        c = g.glob(f'{GHI}/{tran}_{nick}_*')
        if not c: print('khong thay', tran, nick); continue
        d = c[0]
        anh = sorted((float(a[:-4]), a) for a in os.listdir(d) if a.endswith(('.png', '.jpg')))
        cas = [(t, l, n, 'trung') for (t, l, n) in v['trung']]
        cas += [(t, l, n, 'trung') for (t, l, n) in THEM.get((tran, nick), [])]
        cas.append((0.0, 'DAU_TRAN: xem hiệu ứng xuất phát 0-4 s (không phải mốc trúng)', False, 'dau'))
        for (t, loai, nghi, kind) in cas:
            if kind == 'dau':
                ten = f"{tran}_{nick}_dau"; lo, hi = 0.0, 4.0; qlo, qhi = 0.0, 5.0
            else:
                ten = f"{tran}_{nick}_{int(round(t * 10)):04d}"; lo, hi = t - 6.0, t + 1.0; qlo, qhi = t - 8, t + 0.6
            if os.path.isdir(f'{RA}/{ten}'): continue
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
                    if tq is not None and qlo <= tq <= qhi:
                        w.write(ln); nl += 1
            if nl == 0: os.remove(f'{o}/lenh.jsonl')
            if kind == 'dau':
                mo = "- Đây là ca ĐẦU TRẬN (không phải mốc trúng): xem 0-4 s đầu trận có HIỆU ỨNG XUẤT PHÁT (vòng sáng / khiên quanh thân lúc vào trận) mà bộ chấm có thể nhầm thành 'khiên vòng răng cưa' hay trúng không; ghi lại hiệu ứng trông thế nào, kéo dài tới giây nào, vị trí so với thân."
            else:
                mo = f"- Mốc cần xác nhận: **{t} s**, loại bộ chấm ghi: **{loai}**{' (NGHI, chưa chắc)' if nghi else ''}. Bộ chấm ở mốc này đang SAI nên mốc có thể là báo nhầm. Bóng gây trúng (nếu thật) đặt ~3-3,5 s trước ({t-3.5:.1f}-{t-3.0:.1f} s)."
            with open(f'{o}/ca.md', 'w') as w:
                w.write(f"# Ca {ten}\n\n- Trận: `{tran}` nick **{nick.upper()}**, map {mp}, bản tu18, game 3.0.0, máy CỰC KHÓ.\n{mo}\n- Ảnh: {len(gan)} khung từ {lo:.1f} s tới {hi:.1f} s (tên file = giây trong trận, vd 0059.39.jpg).\n- quyet_dinh.txt: {len(qd)} dòng từ {qlo:.1f} tới {qhi:.1f} s (dòng JSON = khung não; dòng `giây tên {{...}}` + dòng `#` = sự kiện / nhật ký). lenh.jsonl: {nl} dòng.\n\n## Tóm tắt lô ghi về trận này\n\n{v['chet']}\n\n`{v['dong'][:1500]}`\n\n## Mọi mốc trúng của trận (tóm tắt tự sinh, bộ chấm có thể sai)\n\n" + '; '.join(f"{a}s {b}{' (NGHI)' if c else ''}" for a, b, c in v['trung']) + '\n')
            tong.append((ten, nick, t, loai, nghi, len(gan), len(qd), nl))
            print(ten, loai[:40], 'NGHI' if nghi else '', len(gan), 'anh', len(qd), 'qd', nl, 'lenh')
open(f'{RA}/danh_sach.md', 'w').write('| ca | nick | giây | loại | nghi | ảnh | qd | lenh |\n|---|---|---|---|---|---|---|---|\n' + ''.join(f'| {a} | {b} | {c} | {d} | {e} | {f} | {g_} | {h} |\n' for a, b, c, d, e, f, g_, h in tong))
print('TONG', len(tong))
