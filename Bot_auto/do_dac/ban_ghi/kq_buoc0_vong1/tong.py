import sys, ast, re, collections
K = "/Users/mai.ngx/BomberTool/Bot_auto/do_dac/ban_ghi/kq_buoc0_vong1/"
for ten in sys.argv[1:]:
    T = collections.Counter(); LY = collections.Counter(); ok = True
    for h in "ab":
        try: L = open(K + f"canh_{ten}_{h}.txt", encoding="utf-8").read().split("\n")
        except OSError: ok = False; continue
        ds = [l for l in L if re.match(r"^\d{6} \{", l)]
        if len(ds) < 2: ok = False; continue
        T.update(ast.literal_eval(ds[-1][7:])); ly = [l for l in L if l.startswith("LY_DO_VONG")]
        if ly: LY.update(ast.literal_eval(ly[-1][11:]))
    if not ok: print(ten, "CHUA XONG"); continue
    pc = lambda a, b: f"{T[a]}/{T[b]} = {100 * T[a] / max(T[b], 1):.1f} %"
    print(f"{ten}: cảnh {T['canh']}, dính {T['dinh']}, hết đường {T['het_duong']} | gốc múa nối {pc('goc_noi', 'goc_mua')} | quả cuối <= 0,35 s {pc('sat_ok', 'sat_n')} | quả cuối phủ máy mới {pc('cuoi_phu_moi', 'cuoi_n')} | quả nối {T['noi']} (phủ mới {T['noi_phu_moi']}) | trúng {T['trung']} | theo cụm {pc('cum_noi', 'cum')} | dãy đứt vì cửa {T['het_dong_qua']} | "
          f"vòng bỏ: không mục tiêu {sum(v for k, v in LY.items() if k.startswith('khong_muc_tieu'))}, máy khoá {sum(v for k, v in LY.items() if 'may_khoa_lung' in k and k.startswith('rut'))}, thiếu suất {sum(v for k, v in LY.items() if k.startswith('thieu_suat'))}, dữ liệu cũ {sum(v for k, v in LY.items() if k.startswith('du_lieu_cu'))}; đủ dãy 2 {sum(v for k, v in LY.items() if k.startswith('xong') and k.endswith(':2'))}")
