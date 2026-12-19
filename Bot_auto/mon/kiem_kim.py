"""BỘ KIỂM lớp Kim của don_no.py (không đụng game).   python kiem_kim.py [--ban-ghi FILE ...]     phát lại: mỗi lần mình bị nhốt thật, lớp Kim chọn gì và gọi đúng ai cứu không"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from don_no import Kim
HONG = []
def xem(ten, dung, *them): print(("ĐÚNG " if dung else "HỎNG ") + ten, *(() if dung else them)); HONG.append(ten) if not dung else None


def chay(k, t, ket=None, ma="", dich=(), pet=None, kim=True, hong=0):
    """bàn giả bị nhốt từ giây t, mỗi nhịp 0,02 s: pet cứu ở t + pet, Kim ăn 0,08 s sau khi bấm (hong = số lần bấm đầu không ăn) -> (giờ bấm, sự kiện)"""
    bam = []; an = None
    for i in range(80):
        now = t + i * 0.02; het = an is not None and now >= an or pet is not None and i * 0.02 >= pet
        e = k.nhip(now, not het, ma, dich, 100, 100, pet_hien=pet is not None and het)
        if e: return bam, e
        if kim and k.bam_ngay():
            k.da_bam(); bam.append(round(now - t, 2))
            if len(bam) > hong: an = now + 0.08
    return bam, None


def ban_tay():
    TL = "PET:Pet051@3"; HUT = "PET:Pet054@3"
    k = Kim(); b, e = chay(k, 10); xem("không pet: bấm Kim ngay nhịp đầu", b == [0.0] and e["nho"] == "kim", b, e)
    k = Kim(); b, e = chay(k, 10, ma=HUT); xem("pet hút vàng: không chờ", b == [0.0] and e["nho"] == "kim", b, e)
    k = Kim(); b, e = chay(k, 10, ma=TL, pet=0.1); xem("Thủy Long cứu ở 0,10 s: không tốn Kim", b == [] and e["nho"] == "pet" and k.pet == 1, b, e)
    k = Kim(); b, e = chay(k, 10, ma=TL); xem("Thủy Long không cứu: chờ 0,12 s rồi Kim", len(b) == 1 and 0.12 <= b[0] <= 0.16 and e["nho"] == "kim" and k.pet == 0, b, e)
    k = Kim(); b, e = chay(k, 10, ma=TL, dich=[(180, 100)]); xem("địch sát (80 px): không chờ pet", b == [0.0], b)
    k = Kim(); b, e = chay(k, 10, ma=TL, dich=[(400, 100)]); xem("địch xa (300 px): vẫn chờ pet", b and b[0] >= 0.12, b)
    k = Kim(dich_kip=1.0); b, e = chay(k, 10, ma=TL, dich=[(400, 100)]); xem("não ghi đè dich_kip được", b == [0.0], b)
    k = Kim(); [chay(k, 10 + 5 * i, ma=TL, pet=0.1) for i in range(2)]; b, e = chay(k, 30, ma=TL); xem("pet đã cứu 2 lần: hết chờ", k.pet == 2 and b == [0.0] and e["nho"] == "kim", k.pet, b, e)
    k = Kim(); b, e = chay(k, 10, hong=1); xem("Kim bấm hụt: 0,35 s sau bấm lại, không bấm dồn", len(b) == 2 and 0.34 <= b[1] <= 0.38 and e["nho"] == "kim", b, e)
    k = Kim(); b, e = chay(k, 10, kim=False); xem("hết Kim: bam_ngay vẫn đòi, không tự nhận là đã bấm", b == [] and e is None and k.bam_ngay())
    k = Kim(); k.nhip(1, False); xem("không bị nhốt: không bao giờ đòi Kim", not k.bam_ngay())
    k = Kim(); chay(k, 10, pet=0.1); xem("không mang pet cứu, chưa bấm mà thoát: ghi 'khac', không tính lượt pet", k.pet == 0)
    k = Kim(); k.nhip(1, True, TL); xem("chết trong bọt: không ghi là thoát, không trừ lượt pet", k.nhip(2, False, TL, guc=True) is None and k.nhip(2.1, False, TL) is None and k.pet == 0)
    k = Kim(); chay(k, 10, ma=TL, pet=0.1); k.xoa(); xem("trận mới: đếm lại từ 0", k.pet == 0 and k.tu is None)


def ban_ghi(fs):
    """phát lại: so ai cứu (ghi lúc chơi / lớp Kim) và đếm nhịp lớp Kim đòi bấm khi pet thật ra kịp cứu"""
    from do_mon import PHE, nap
    T = {}
    for f in fs:
        try: L, ev = nap(f)
        except Exception as e: print(os.path.basename(f), "bỏ:", e); continue
        if not L: continue
        cu = [e for _, e in ev if e.get("sk") in ("minh_thoat", "pro_thoat")]; bam = sorted(e["t"] for _, e in ev if e.get("mon") == "needle"); ma = " ".join(str(e.get("pet") or "") for _, e in ev if e.get("sk") in ("boss_pet", "vao")); k = Kim(); n = 0; t0 = None; doi = None
        if "PET:" not in ma and os.path.basename(f)[:15] < "20261219_100200" and "MxD" in f: ma = "Pet051 (bản ghi cũ chưa chép mã pet; BLUEE mang Thủy Long tới 10:02)"
        for s in L:
            m = next((x for x in s["ng"] if x["minh"]), None)
            if m is None: continue
            while n < len(bam) and bam[n] <= s["t"]: k.da_bam(bam[n]) if k.tu is not None else None; n += 1
            nh = bool(m["nhot"]) and not m["guc"]; e = k.nhip(s["t"], nh, ma, [(x["x2"], x["y2"]) for x in s["ng"] if not x["minh"] and not x["guc"] and not x["nhot"] and x["ten"] not in PHE], m["x2"], m["y2"], guc=bool(m["guc"]))
            if nh and t0 is None: t0 = s["t"]; doi = None
            if nh and doi is None and k.bam_ngay(): doi = round(s["t"] - t0, 3)
            if e:
                c = next((x for x in cu if abs(x["t"] - s["t"]) < 0.1), None); print(os.path.basename(f)[:19], "pet cứu" if k.ma and any(z in k.ma for z in k.c["ma_cuu"]) else "không pet cứu", "| lúc chơi:", c and (c["nho"], c["sau"]), "| lớp Kim:", e["nho"], e["sau"], "đòi bấm lúc", doi)
                z = (c["nho"] if c else None, e["nho"]); T[z] = T.get(z, 0) + 1
            if not nh: t0 = None
    print({f"{a} -> {b}": v for (a, b), v in T.items()})


if __name__ == "__main__":
    if "--ban-ghi" in sys.argv:
        ban_ghi([a for a in sys.argv if a.endswith(".gz")])
    else: ban_tay(); print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
