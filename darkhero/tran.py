"""tran.py: ĐIỀU KHIỂN + GHI HÌNH trong 1 trận: chụp -> nao.NaoNe.buoc -> bấm phím (gửi thẳng vào PID game, không chiếm
bàn phím) -> ghi jpg ~7 khung/s + quyet_dinh.txt vào ghi/<giờ>_<tên>/. Hết trận (rời màn trận ~1,5 s) thì trả về."""
import os, time
import cv2
import hang_so as hs
from hang_so import D, GHI_MOI
import phong
from nao import NaoNe, PHIEN_BAN
M = phong.M


def ne(t, ten, la_dh=True):
    thu = os.path.join(D, "ghi", time.strftime("%Y%m%d_%H%M%S_") + ten + ("" if la_dh else "_boss")); os.makedirs(thu, exist_ok=True)
    fq = open(os.path.join(thu, "quyet_dinh.txt"), "a")
    nao = NaoNe(ten, la_dh)
    t0 = time.perf_counter(); t_ghi = -9; ngoai = 0; da_vao = False
    hs.log(f"[{ten}] {'Dark Hero' if la_dh else 'BOSS lạ'}: bắt đầu né (bản {PHIEN_BAN}), ghi vào {thu}")
    try:
        while True:
            a = t.chup(); now = time.perf_counter() - t0
            if a is None: time.sleep(0.05); continue
            if not M.in_match(a):   # đầu trận Đấu trường màn tối: chưa từng thấy trong trận thì chờ (tối đa 12 s)
                ngoai += 1
                if (da_vao and ngoai >= 15) or (not da_vao and now > 12):
                    hs.log(f"[{ten}] hết trận ({now:.0f}s)"); fq.write(f"{now:.2f} het\n"); break
                time.sleep(0.1); continue
            ngoai = 0
            if not da_vao: da_vao = True; t0 = time.perf_counter(); now = 0.0   # tính giờ từ lúc thấy trận
            if now - t_ghi >= GHI_MOI:
                cv2.imwrite(os.path.join(thu, f"{now:07.2f}.jpg"), a, [cv2.IMWRITE_JPEG_QUALITY, 75]); t_ghi = now
            v = nao.buoc(a, now)
            if v.huong is None: t.doi_phim(None)
            for k, giu in v.bam: t.bam_phim(k, giu)
            t.doi_phim(v.huong)
            for s in v.dong: fq.write(s + "\n")
            for s in v.log: hs.log(f"[{ten}] {s}"); fq.write(f"# {now:.2f} {s}\n")   # cham_diem đọc (Radar, Kim…)
            time.sleep(0.02)
    finally:
        t.doi_phim(None); fq.close()
