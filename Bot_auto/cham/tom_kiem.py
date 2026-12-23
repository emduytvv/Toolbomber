"""Tóm tắt kết quả cham/kiem_nhanh.sh: python cham/tom_kiem.py <KQ> [<KQ_NEN>].  Dòng cuối "XONG ma N".
Có <KQ_NEN> (thư mục kết quả của bản nền, hoặc biến môi trường KQ_NEN): thêm mục SO NỀN, mã 1 nếu TỤT so với nền (23/12/2026, sau Codex soi thiết kế ray #51:
trước đây mã 0 chỉ đòi đủ ca, không chặn tụt nối / mất ca bàn tay đã đạt / dính thêm ở bàn trễ). Người dùng chốt: nối không được tụt, dính 0, hết đường 0.
N: 0 = mọi bàn chạy ĐỦ và không thấy lỗi · 1 = có SAI / dính / hết đường / văng · 2 = THIẾU (bàn nào thoát mã khác 0, thiếu lượt / cảnh / ca, không có dòng kết quả).
Vòng 2a (soi Codex 20/12): không in "40 lượt" khi chỉ có ít hơn; đủ = hạt 1000-1039 mỗi hạt đúng 1 lần, 187 cảnh, 5 ca bàn trễ, mã hoàn tất 0 từng bàn."""
import ast, glob, os, re, sys
from collections import Counter

K = sys.argv[1]; ma = 0; ra = []; NEN = (sys.argv[2] if len(sys.argv) > 2 else os.environ.get("KQ_NEN")) or None
TUT_DIEM, TUT_LAN = 2.0, 0.05      # bàn cảnh: tụt quá 2 điểm % HOẶC số lần tụt quá 5 % so với nền thì báo TỤT (bàn chạy cố định hạt nên chênh nhỏ hơn là do đổi code, vẫn in ra)
HAT = set(range(1000, 1040)); SO_CANH = 187; CA_TRE = 5; BAN_TAY_MIN = 63      # số đủ (20/12: bàn tay 63 dòng ĐẠT, bàn trễ 5 ca)


def doc(ten, k=None):
    try: return open(os.path.join(k or K, ten + ".txt"), encoding="utf-8", errors="replace").read()
    except OSError: return None


def so_nen(k):
    """các số của MỘT thư mục kết quả, để so bản mới với nền: tên ca bàn tay đạt, tổng diễn tập, tổng bàn cảnh, dính từng ca bàn trễ"""
    s = doc("ban_tay", k) or ""; dat = {re.sub(r"(: không lao (?:vào|qua)) \S+$", r"\1", l[3:].strip()) for l in s.splitlines() if l.startswith("ĐẠT")}      # 23/12: hai ca in kem ten viec o cuoi ("cho" / "mua"), doi qua lai giua cac luot -> bo duoi khi so
    T = [0, 0, 0]
    for f in sorted(glob.glob(os.path.join(k, "dien_tap_*.txt"))):
        z = re.search(r"^XONG (\d+) (\d+) dinh (\d+) het duong (\d+) vang (\d+)$", doc(os.path.basename(f)[:-4], k) or "", re.M)
        if z: T = [a + int(b) for a, b in zip(T, z.groups()[2:])]
    C = Counter()
    for h in "ab":
        ds = [l for l in (doc("canh_" + h, k) or "").splitlines() if re.match(r"^\d{6} \{", l)]
        if len(ds) >= 2: C.update({a: b for a, b in ast.literal_eval(ds[-1][7:]).items() if isinstance(b, (int, float))})
    tre = [int(l.rsplit("dính", 1)[-1].split()[0]) for l in (doc("tre_ca", k) or "").splitlines() if re.search(r"\d+ cảnh, dính \d+", l)]
    return dat, T, C, tre


def xong(s):
    ds = re.findall(r"^MA (\d+) GIAY (\d+)$", s or "", re.M)
    return tuple(map(int, ds[0])) if len(ds) == 1 else (None, None)


def thieu(ly):
    global ma; ma = max(ma, 2); return f"KHÔNG · thiếu hoặc lỗi: {ly}"


# 1. bàn tay
s = doc("ban_tay"); m, g = xong(s)
if s is None or m is None: ra.append("bàn tay (kiem_pro --ban-tay): " + thieu("không chạy xong"))
else:
    dat = len(re.findall(r"^ĐẠT", s, re.M)); sai = [l[4:120] for l in s.splitlines() if l.startswith("SAI")]
    dong = f"bàn tay: {dat} ĐẠT, {len(sai)} SAI ({g} s, mã {m})" + "".join(f"\n    SAI {x}" for x in sai[:10])
    if m != 0 and not sai: dong += " " + thieu(f"thoát mã {m}")
    elif dat + len(sai) < BAN_TAY_MIN: dong += " " + thieu(f"chỉ {dat + len(sai)} ca, cần >= {BAN_TAY_MIN}")
    ra.append(dong); ma = max(ma, 1 if sai else 0)
# 2. diễn tập 40 lượt
T = [0, 0, 0]; gi = 0; co = Counter(); loi = []
for f in sorted(glob.glob(os.path.join(K, "dien_tap_*.txt"))):
    s = doc(os.path.basename(f)[:-4]) or ""
    m, g = xong(s)
    gi = max(gi, g or 0)
    ds = list(re.finditer(r"^XONG (\d+) (\d+) dinh (\d+) het duong (\d+) vang (\d+)$", s, re.M))
    z = ds[0] if len(ds) == 1 else None
    if m != 0 or not z: loi.append(f"{os.path.basename(f)} mã {m}{'' if z else ', không có dòng XONG'}"); continue
    if not 1000 <= int(z[1]) < int(z[2]) <= 1040:
        loi.append(f"{os.path.basename(f)} sai khoảng hạt")
        continue
    co.update(range(int(z.group(1)), int(z.group(2)))); T = [a + int(b) for a, b in zip(T, z.groups()[2:])]
du = not loi and set(co) == HAT and all(v == 1 for v in co.values())
dong = f"diễn tập: {len(co)}/{len(HAT)} lượt chạy xong: dính {T[0]}, hết đường {T[1]}, văng {T[2]} (lâu nhất {gi // 60} phút). Chỉ bắt lỗi tự gây (máy không thả bom)."
if not du: dong += " " + thieu(f"hạt thiếu {sorted(HAT - set(co))[:10]}, lặp {[k for k, v in co.items() if v > 1][:10]}, lạ {sorted(set(co) - HAT)[:5]}" + (f"; {loi}" if loi else ""))
ra.append(dong); ma = max(ma, 1 if any(T) else 0)
# 3. bàn cảnh 187
C = Counter(); loi = []
for h in "ab":
    s = doc("canh_" + h); m, _ = xong(s); ds = [l for l in (s or "").splitlines() if re.match(r"^\d{6} \{", l)]
    if m != 0 or len(ds) < 2: loi.append(f"nửa {h}: mã {m}, {len(ds)} dòng kết quả"); continue
    C.update({k: v for k, v in ast.literal_eval(ds[-1][7:]).items() if isinstance(v, (int, float))})      # dòng cuối là số cộng dồn cả nửa (như kq_buoc0_vong1/tong.py)
pc = lambda a, b: f"{C[a]}/{C[b]} = {100 * C[a] / max(C[b], 1):.1f} %"
dong = (f"bàn cảnh: {C['canh']}/{SO_CANH} cảnh, dính {C['dinh']}, hết đường {C['het_duong']} | gốc múa nối {pc('goc_noi', 'goc_mua')} | quả cuối <= 0,35 s {pc('sat_ok', 'sat_n')} | quả cuối phủ máy mới {pc('cuoi_phu_moi', 'cuoi_n')}"
        ". Bàn thường cao hơn trận thật 6-10 điểm gốc nối; 4 trận này là trận đã dùng để chỉnh.")
if loi or C["canh"] != SO_CANH: dong += " " + thieu(f"{loi or ''} {C['canh']} cảnh thay vì {SO_CANH}")
ra.append(dong); ma = max(ma, 1 if C["dinh"] or C["het_duong"] else 0)
# 4. bàn trễ (chỉ báo, nhưng phải chạy đủ)
s = doc("tre_ca"); m, _ = xong(s); ca = [l for l in (s or "").splitlines() if re.search(r"\d+ cảnh, dính \d+", l)]
dong = "bàn trễ (chỉ báo, ca 51,95 biết trước còn dính): " + "; ".join(l.split(":")[0][:40] + ":" + l.rsplit(",", 1)[-1] for l in ca)
if m != 0 or len(ca) != CA_TRE: dong += " " + thieu(f"mã {m}, {len(ca)}/{CA_TRE} ca")
ra.append(dong)
# 5. kiem_canh
s = doc("kiem_canh"); m, g = xong(s)
if s is None or m is None: ra.append("kiem_canh: " + thieu("không chạy xong"))
else:
    dat = len(re.findall(r"^ĐẠT", s, re.M)); sai = [l[:150] for l in s.splitlines() if l.startswith("SAI")]
    dong = f"kiem_canh (2 ca review lô 4): {dat} ĐẠT, {len(sai)} SAI" + "".join(f"\n    {x}" for x in sai)
    ca = re.findall(r"^(?:ĐẠT|SAI)\s+([AB])\b", s, re.M)
    if (m != 0 and not sai) or sorted(ca) != ["A", "B"] or dat + len(sai) != 2:
        dong += " " + thieu(f"mã {m}, cần A và B đúng một lần, thấy {ca}")
    ra.append(dong); ma = max(ma, 1 if sai else 0)
# 6. 30 giây đầu
s = doc("dau_tran"); m, _ = xong(s); z = re.search(r"dính (\d+) .*?hết đường (\d+)", s or "")
if m != 0 or not z: ra.append("30 giây đầu (060434, có farm, không trễ): " + thieu(f"mã {m}{'' if z else ', không có dòng kết quả'}"))
else: ra.append(f"30 giây đầu (060434, có farm, không trễ): dính {z.group(1)}, hết đường {z.group(2)}"); ma = max(ma, 1 if int(z.group(1)) or int(z.group(2)) else 0)
# 7. so với nền (chỉ khi có thư mục nền)
if NEN:
    if not os.path.isdir(NEN): ra.append("SO NỀN: " + thieu(f"không thấy thư mục nền {NEN}"))
    else:
        (d0, T0, C0, tr0), (d1, T1, C1, tr1) = so_nen(NEN), so_nen(K); tut = []
        vv = [((doc("moi_truong", k) or "VA_VAT=0").strip().split("=")[-1]) for k in (NEN, K)]
        if vv[0] != vv[1]: tut.append(f"KHAC LUAT VA VAT: nen VA_VAT={vv[0]}, ban nay VA_VAT={vv[1]} -> cac so ban canh / dien tap KHONG so duoc")
        mat = sorted(d0 - d1)
        if mat: tut.append(f"bàn tay: {len(mat)} ca nền đạt mà bản này không còn đạt" + "".join(f"\n      {x[:110]}" for x in mat[:8]))
        for ten, a, b in zip(("dính", "hết đường", "văng"), T0, T1):
            if b > a: tut.append(f"diễn tập: {ten} {a} -> {b}")
        for ten, tu, mau in (("gốc múa nối", "goc_noi", "goc_mua"), ("quả cuối <= 0,35 s", "sat_ok", "sat_n"), ("quả cuối phủ máy mới", "cuoi_phu_moi", "cuoi_n")):
            p0, p1 = 100 * C0[tu] / max(C0[mau], 1), 100 * C1[tu] / max(C1[mau], 1)
            if p1 < p0 - TUT_DIEM or C1[tu] < C0[tu] * (1 - TUT_LAN): tut.append(f"bàn cảnh: {ten} {C0[tu]}/{C0[mau]} = {p0:.1f} % -> {C1[tu]}/{C1[mau]} = {p1:.1f} %")
        for ten in ("dinh", "het_duong"):
            if C1[ten] > C0[ten]: tut.append(f"bàn cảnh: {ten} {C0[ten]} -> {C1[ten]}")
        if len(tr0) != len(tr1): tut.append(f"bàn trễ: số ca {len(tr0)} -> {len(tr1)}")
        else:
            for i, (a, b) in enumerate(zip(tr0, tr1)):
                if b > a: tut.append(f"bàn trễ: ca {i + 1} dính {a} -> {b}")
        ra.append(f"SO NỀN ({os.path.basename(os.path.normpath(NEN))}): " + ("không tụt" if not tut else "TỤT" + "".join(f"\n    {x}" for x in tut)) + f" | bàn tay {len(d0)} -> {len(d1)} ca đạt, thêm {len(d1 - d0)}")
        ma = max(ma, 1 if tut else 0)
print("\n".join(ra)); print("Đây là BỘ LỌC lỗi, không phải bằng chứng bot giỏi hơn: so bản phải bằng trận thật xen kẽ (nao_pro/danh_lo.py + cham/bang_diem.py)."); print(f"XONG ma {ma}"); sys.exit(ma)
