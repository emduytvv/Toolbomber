"""phat_lai.py: chạy lại NÃO (nao.NaoNe) trên ảnh 1 trận đã ghi (ghi/<thư mục>/*.jpg, tên = giây). Không chụp, không bấm.
Ảnh ghi ~7 khung/s (thật ~20 khung/s) nên không giống hệt trận thật, nhưng đủ để thấy bản sửa có làm hỏng gì không.

    .venv/bin/python darkhero/phat_lai.py ghi/<thư mục> [--map-dh] [--ra FILE]   # mặc định ghi <thư mục>/phat_lai.txt
In: số khung, thời gian chạy mỗi khung; file ra cùng dạng quyet_dinh.txt (chấm bằng cham_diem.py)."""
import sys, os, glob, time
import cv2
import hang_so   # noqa
from nao import NaoNe, PHIEN_BAN


def phat_lai(thu, la_dh=None, ra=None):
    anh = sorted(glob.glob(os.path.join(thu, "*.jpg")))
    if la_dh is None: la_dh = not thu.rstrip("/").endswith("_boss")
    nao = NaoNe(os.path.basename(thu.rstrip("/")), la_dh)
    ra = ra or os.path.join(thu, "phat_lai.txt")
    tg = []
    with open(ra, "w") as f:
        for p in anh:
            try: now = float(os.path.basename(p)[:-4])
            except ValueError: continue
            a = cv2.imread(p)
            if a is None: continue
            t1 = time.perf_counter(); v = nao.buoc(a, now); tg.append(time.perf_counter() - t1)
            for s in v.dong: f.write(s + "\n")
            for s in v.log: f.write(f"# {now:.2f} {s}\n")
        if anh: f.write(f"{now:.2f} het\n")
    tg.sort()
    return {"khung": len(tg), "ms_tb": 1000 * sum(tg) / max(1, len(tg)), "ms_max": 1000 * (tg[-1] if tg else 0), "ra": ra, "ban": PHIEN_BAN}


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    ra = a[a.index("--ra") + 1] if "--ra" in a else None
    kq = phat_lai(a[0], True if "--map-dh" in a else None, ra)
    print(f"{kq['khung']} khung, não {kq['ms_tb']:.0f} ms/khung (chậm nhất {kq['ms_max']:.0f} ms), bản {kq['ban']} -> {kq['ra']}")
