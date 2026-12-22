"""do.py (16/12/2026, tu11): phát lại VÒNG HỞ 1 trận: NaoNe trên ảnh ghi, đếm lệnh não gửi (thân không đi theo lệnh: chỉ để so 2 cấu hình).
    ~/SacNuocAutoClick/.venv/bin/python do.py <thư mục trận> [giây tối đa]   -> 1 dòng JSON: lệnh đứng %, nhả-bấm / phút, bóng / phút, quả đầu, lắc %, đứng vì
"""
import os, sys, glob, json, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))   # gốc train/
import cv2
from nao.nao import NaoNe
from nao import cua_goc
MUI = {123, 124, 125, 126}
thu = sys.argv[1].rstrip('/'); tmax = float(sys.argv[2]) if len(sys.argv) > 2 else 9e9
nao = NaoNe(os.path.basename(thu), False)
anh = sorted(glob.glob(thu + '/*.jpg') + glob.glob(thu + '/*.png'), key=lambda x: os.path.basename(x)[:-4])
n = 0; nd = 0; dat = []; t_nha = None; giu = False; nb = 0; t0 = None; t1 = None; ld = {}; tdk = None; lac = 0; lacn = 0
prev = None; tg = 0.0
kn = k0 = k0v = nhh = 0; k_truoc = None   # 17/12 chiều: khung không giữ mũi tên
g = {"an": 0, "vao": 0, "nguy": 0, "nguy_ket": 0, "doi": 0, "nguy_moi_som": 0}   # tu13: khung thân an toàn / lệnh cuối đưa thân vào ô nguy hiểm; thân trong vùng nguy / lệnh cuối hết đường ra; số khung cửa an toàn đổi lệnh
for p in anh:
    try: now = float(os.path.basename(p)[:-4])
    except ValueError: continue
    if now > tmax: break
    a = cv2.imread(p)
    if a is None: continue
    q = time.perf_counter(); v = nao.buoc(a, now); tg += time.perf_counter() - q
    for s in v.dong:
        if isinstance(s, str) and ' dat_bong ' in s: dat.append(now)
    if nao.t_dk is not None and not getattr(nao, 'chet', False) and now >= 1.0:   # 17/12 chiều (luật 48): khung KHÔNG giữ mũi tên nào (kể cả khung mất dấu / Kim), trừ bảng V
        kv = any(isinstance(s, str) and 'kinh_soi' in s for s in v.dong) or (nao.ks is not None and nao.ks.dang_mo())
        kn += 1; k0 += (v.huong is None and not kv); k0v += (v.huong is None and kv)
        if v.huong is None and k_truoc is not None and not kv: nhh += 1
        k_truoc = v.huong
    if nao.t_dk is None or nao.p_hien is None or getattr(nao, 'chet', False): prev = now; continue
    if any(isinstance(s, str) and 'kinh_soi' in s for s in v.dong): prev = now; continue
    r = cua_goc.kiem_lenh(nao, now, v.huong, v.bam) if getattr(nao, "_goc_ctx", None) else None
    if r is not None:
        if r["an"]: g["an"] += 1; g["vao"] += r["vao"]
        else: g["nguy"] += 1; g["nguy_ket"] += r["vao"]; g["nguy_moi_som"] += bool(r.get("moi_som"))   # 17/12: thân nguy mà lệnh bước vào ô nguy MỚI không muộn hơn ô thân (GOC_MOI)
    if getattr(nao, "goc_ghi", None) and not str(nao.goc_ghi.get("ly", "")).endswith("_giu"): g["doi"] += 1
    if tdk is None: tdk = now
    dt = 0.0 if prev is None else min(now - prev, 0.5); prev = now
    xung = any(k in MUI for k, *_ in v.bam) if v.bam else False
    co = v.huong is not None or xung
    n += dt
    l = (nao.lenh_dio.ly_do if nao.lenh_dio is not None else '') or ''
    vc = '?'
    for s in v.dong:
        if isinstance(s, str) and s.startswith('{') and '"viec"' in s:
            try: vc = json.loads(s).get('viec') or '-'
            except ValueError: pass
    l = f"{vc}|{l}" 
    if 'lac_an' in l: lac += dt
    if 'lac_nhe' in l: lacn += dt
    if not co:
        nd += dt; ld[l or '-'] = ld.get(l or '-', 0) + dt
        if giu: t_nha = now
        giu = False
    else:
        if not giu and t_nha is not None and now - t_nha < 0.5: nb += 1
        giu = True
    t1 = now
ph = max(n, 1e-6) / 60
r = {"tran": os.path.basename(thu)[:22], "T": round(n, 1), "dung_lenh": round(100 * nd / max(n, 1e-6), 1), "nha_bam_ph": round(nb / ph, 1),
     "bong": len(dat), "bong_ph": round(len(dat) / ph, 2), "qua_dau": round(dat[0] - (tdk or 0), 1) if dat else None,
     "lac_an_pct": round(100 * lac / max(n, 1e-6), 1), "lac_nhe_pct": round(100 * lacn / max(n, 1e-6), 1),
     "dung_vi": {k: round(100 * x / max(n, 1e-6), 1) for k, x in sorted(ld.items(), key=lambda z: -z[1])[:6]}, "ms": round(1000 * tg / max(1, len(anh)), 1), "k0_pct": round(100 * k0 / max(1, kn), 2), "k0_v_pct": round(100 * k0v / max(1, kn), 2), "nha_het_ph": round(nhh / ph, 1), **{"goc_" + k: x for k, x in g.items()}}
print(json.dumps(r, ensure_ascii=False))
