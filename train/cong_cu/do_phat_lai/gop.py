"""gop.py: gộp các ra/<cấu hình>.jsonl của chay.sh (trung bình theo thời gian). python3 gop.py ra/A.jsonl ra/B.jsonl"""
import json, sys
for f in sys.argv[1:]:
    r = [json.loads(s) for s in open(f) if s.startswith('{')]
    r = {x['tran']: x for x in r}.values()
    T = sum(x['T'] for x in r)
    if not T: print(f, 'rỗng'); continue
    w = lambda k: sum(x[k] * x['T'] for x in r) / T
    b = sum(x['bong'] for x in r); qd = [x['qua_dau'] for x in r if x['qua_dau'] is not None]
    vi = {}
    for x in r:
        for k, v in x['dung_vi'].items(): vi[k] = vi.get(k, 0) + v * x['T'] / T
    print(f"{f.split('/')[-1]}: {len(r)} lượt {T:.0f}s | lệnh đứng {w('dung_lenh'):.1f}% | nhả-bấm {w('nha_bam_ph'):.1f}/ph | lắc an {w('lac_an_pct'):.1f}% nhẹ {w('lac_nhe_pct'):.1f}% | bóng {b} = {b/(T/60):.2f}/ph | quả đầu TB {sum(qd)/max(1,len(qd)):.1f}s (n={len(qd)}/{len(r)}, trung vị {sorted(qd)[len(qd)//2] if qd else None})")
    if all('goc_an' in x for x in r):
        sg = lambda k: sum(x['goc_' + k] for x in r)
        print(f"   cửa an toàn: lệnh vào ô nguy {sg('vao')}/{sg('an')} khung thân an toàn ({100 * sg('vao') / max(1, sg('an')):.2f}%) | vùng nguy hết đường {sg('nguy_ket')}/{sg('nguy')} | cửa đổi lệnh {sg('doi')}" + (f" | thân nguy vào ô nguy mới sớm {sg('nguy_moi_som')}/{sg('nguy')}" if all('goc_nguy_moi_som' in x for x in r) else ""))
    if all('k0_pct' in x for x in r): print(f"   giữ phím (luật 48): khung không mũi tên {w('k0_pct'):.2f}% (+ bảng V {w('k0_v_pct'):.2f}%), nhả hết {w('nha_het_ph'):.1f}/ph")
    print('   đứng vì:', {k: round(v, 1) for k, v in sorted(vi.items(), key=lambda z: -z[1])[:8]})
