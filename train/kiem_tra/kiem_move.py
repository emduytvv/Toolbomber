"""kiem_move.py (17/12/2026 chiều): BỘ KIỂM "MOVE LIÊN TỤC" (NGUOI_DUNG_CHOT 22 / 38 / 39 / 48; công tắc MOVE_LIEN; GHI_CHU "Move liên tục (17/12 chiều)").
KHÔNG cần game, KHÔNG bấm. Chạy từ ~/SacNuocAutoClick:

    .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_move.py            # mô phỏng (MOVE_LIEN=0 / 1) + phát lại 1 trận tu21, in ĐẠT / HỎNG
    .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_move.py --nhanh    # chỉ mô phỏng
    KM_SEEDS=0,1,2,3 ...                                                 # thêm hạt giống (mặc định 0,1: 5 ô xuất phát × tốc 4,5 / 5,5 / 7,5 × 2 = 30 lượt)

CHUẨN (luật 48: không bao giờ nhả hết phím hướng; né / farm không tệ đi):
  A. mô phỏng vòng kín kiem_muot.chay (MOVE_LIEN=1):
     A1 khung nhả TỰ Ý (không phải ngoại lệ an toàn "nha_buoc": mọi phím đều đưa thân vào ô nguy) = 0 %
     A2 khung không giữ phím nào (cả ngoại lệ) <= 3 %
     A3 quãng đứng >= 0,3 s CÓ nhả phím khi thân an toàn <= 0,5 / phút (đứng ép tường có chủ đích đếm riêng, không tính)
     A4 chết <= bản tắt; A5 lệnh cuối vào ô nguy khi thân an toàn <= bản tắt; A6 bóng >= 90 % bản tắt; A7 bóng rơi lệch ô (đặt khi đang đi) <= 1 / 30 lượt
  B. phát lại vòng hở 1 trận tu21 (cong_cu/do_phat_lai/do.py, MOVE_LIEN=1): khung không giữ mũi tên (trừ bảng V) <= 5 % (gồm mất dấu > MOVE_MAT_S s:
     não không biết thân ở đâu thì không đi mù); lệnh vào ô nguy khi thân an toàn <= bản tắt.
"""
import os, sys, json, subprocess
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
TRAN = os.path.join(GOC, "du_lieu/ghi/20261217_132649_hlm36_tc15_tap_boss")   # tu21 HLM36 trận 1 (168 s)


def _mo_phong_con():
    """tiến trình con: chạy kiem_muot.chay trên bộ lượt, in 1 dòng JSON gộp"""
    sys.path.insert(0, GOC); sys.path.insert(0, os.path.join(GOC, "kiem_tra"))
    import kiem_muot as K
    R = []
    for seed in tuple(int(x) for x in os.environ.get("KM_SEEDS", "0,1").split(",")):
        for v in (4.5, 5.5, 7.5):
            for i, st in enumerate(K.XUAT_PHAT):
                r = K.chay(st, v, seed=seed * 10 + i); r.pop("_theo"); R.append(r)
    T = sum(r["T"] for r in R)
    w = lambda k: round(sum(r[k] * r["T"] for r in R) / T, 2)
    s = lambda k: sum(r[k] for r in R)
    print(json.dumps({"n": len(R), "T": round(T), "k0_pct": w("k0_pct"), "k0_tu_y_pct": w("k0_tu_y_pct"), "nha_het_ph": w("nha_het_ph"),
                      "d03_nha_an_ph": w("dung03_nha_an_ph"), "d03_ep_an_ph": w("dung03_ep_an_ph"), "dung_pct": w("dung_pct"),
                      "chet": s("chet"), "dat": s("dat"), "thung": s("thung"), "lech": s("lech"), "vao": s("vao"), "an": s("an"), "nguy_ket": s("nguy_ket"), "nguy": s("nguy")}))


def _chay(env, *args):
    r = subprocess.run([PY] + list(args), env=dict(os.environ, **env), capture_output=True, text=True)
    d = [x for x in r.stdout.splitlines() if x.startswith("{")]
    if not d: print(r.stderr[-1500:]); return None
    return json.loads(d[-1])


def main():
    ok = True
    def xet(ten, dat, chi):
        nonlocal ok
        ok = ok and dat; print(f"  {'ĐẠT ' if dat else 'HỎNG'} {ten}: {chi}")
    print("A. mô phỏng vòng kín (kiem_muot.chay)")
    a0 = _chay({"MOVE_LIEN": "0"}, os.path.abspath(__file__), "--con")
    a1 = _chay({"MOVE_LIEN": "1"}, os.path.abspath(__file__), "--con")
    if a0 is None or a1 is None: print("HỎNG (mô phỏng lỗi)"); sys.exit(1)
    print("   tắt:", a0); print("   bật:", a1)
    xet("A1 nhả tự ý", a1["k0_tu_y_pct"] <= 0.0, f"{a0['k0_tu_y_pct']}% -> {a1['k0_tu_y_pct']}% khung")
    xet("A2 khung không phím", a1["k0_pct"] <= 3.0, f"{a0['k0_pct']}% -> {a1['k0_pct']}% (nhả hết {a0['nha_het_ph']} -> {a1['nha_het_ph']}/phút)")
    xet("A3 dừng >= 0,3 s có nhả, thân an toàn", a1["d03_nha_an_ph"] <= 0.5, f"{a0['d03_nha_an_ph']} -> {a1['d03_nha_an_ph']}/phút (ép tường có chủ đích {a1['d03_ep_an_ph']}/phút)")
    xet("A4 chết", a1["chet"] <= a0["chet"], f"{a0['chet']} -> {a1['chet']} / {a1['n']} lượt")
    xet("A5 vào ô nguy khi an toàn", a1["vao"] / max(1, a1["an"]) <= a0["vao"] / max(1, a0["an"]), f"{a0['vao']}/{a0['an']} -> {a1['vao']}/{a1['an']} (thân nguy hết đường {a0['nguy_ket']}/{a0['nguy']} -> {a1['nguy_ket']}/{a1['nguy']})")
    xet("A6 bóng", a1["dat"] >= 0.9 * a0["dat"], f"{a0['dat']} -> {a1['dat']} (thùng {a0['thung']} -> {a1['thung']})")
    xet("A7 bóng lệch ô", a1["lech"] <= a1["n"] / 30, f"{a1['lech']} / {a1['n']} lượt")
    if "--nhanh" not in sys.argv and os.path.isdir(TRAN):
        print(f"B. phát lại vòng hở {os.path.basename(TRAN)} (do_phat_lai/do.py)")
        do = os.path.join(GOC, "cong_cu/do_phat_lai/do.py")
        b0 = _chay({"MOVE_LIEN": "0"}, do, TRAN); b1 = _chay({"MOVE_LIEN": "1"}, do, TRAN)
        if b0 is None or b1 is None: print("HỎNG (phát lại lỗi)"); sys.exit(1)
        xet("B1 khung không mũi tên", b1["k0_pct"] <= 5.0, f"{b0['k0_pct']}% -> {b1['k0_pct']}% (bảng V {b1['k0_v_pct']}%), nhả hết {b0['nha_het_ph']} -> {b1['nha_het_ph']}/phút")
        xet("B2 vào ô nguy khi an toàn", b1["goc_vao"] / max(1, b1["goc_an"]) <= b0["goc_vao"] / max(1, b0["goc_an"]) + 0.002,
            f"{b0['goc_vao']}/{b0['goc_an']} -> {b1['goc_vao']}/{b1['goc_an']} (bóng {b0['bong']} -> {b1['bong']})")
    print("ĐẠT" if ok else "HỎNG")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    if "--con" in sys.argv: _mo_phong_con()
    else: main()
