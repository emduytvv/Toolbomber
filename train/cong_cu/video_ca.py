#!/usr/bin/env python3
"""Dựng video mp4 từ khung ghi của 1 trận (đúng tốc thật theo tên khung = giây trong trận).
Dùng: video_ca.py <thư_mục_trận> <giây_đầu> <giây_cuối> [--toc 1.0] [--rong 800] [--ra file.mp4] [--fps 6]
  --toc 0.5 = chậm một nửa; --toc 2 = tua 2x (cả trận). Giây_cuối = -1 là tới hết.
Cần ffmpeg (/opt/homebrew/bin/ffmpeg) + cv2: chạy bằng ~/SacNuocAutoClick/.venv/bin/python. Không đụng game. Khung thiếu (ghi thưa) thì giữ khung trước tới khung sau.
Ghi giây trong trận (t=...) ở góc dưới trái mỗi khung. Video constant-fps (mặc định 6) để mọi trình xem / ffmpeg trích khung đều đúng giây: video_giây = (giây_trong_trận - giây_đầu) / toc.
"""
import os, sys, subprocess, argparse, shutil
import cv2

FF = shutil.which('ffmpeg') or '/opt/homebrew/bin/ffmpeg'

def khung(d):
    ds = []
    for a in os.listdir(d):
        if a.endswith(('.jpg', '.png')):
            try: ds.append((float(a[:-4]), a))
            except ValueError: pass
    return sorted(ds)

def dung(d, t0, t1, toc=1.0, rong=800, ra=None, fps=6):
    ds = khung(d)
    if t1 < 0: t1 = ds[-1][0]
    # khung đại diện cho mỗi nhịp 1/fps của đoạn [t0, t1]: khung gần nhất không sau nhịp đó
    n = int((t1 - t0) * fps / toc) + 1
    j = 0; chon = []
    for i in range(n):
        t = t0 + i * toc / fps
        while j + 1 < len(ds) and ds[j + 1][0] <= t: j += 1
        chon.append(ds[j][1])
    ra = ra or f"{d.rstrip('/')}_{t0:g}_{t1:g}.mp4"
    # Khung .png trong dữ liệu ghi thực ra có thể là JPEG (và ngược lại): đọc bằng cv2 (nhận theo nội dung), đẩy thô vào ffmpeg.
    im0 = cv2.imread(os.path.join(d, chon[0]))
    h0, w0 = im0.shape[:2]
    rr, hh = rong, int(round(rong * h0 / w0 / 2)) * 2
    cmd = [FF, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{rr}x{hh}', '-r', str(fps),
           '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '28', '-pix_fmt', 'yuv420p', '-an', ra]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    cache = {}
    for a in chon:
        if a not in cache:
            im = cv2.imread(os.path.join(d, a))
            im = cv2.resize(im, (rr, hh), interpolation=cv2.INTER_AREA)
            cv2.putText(im, f"t={float(a[:-4]):.2f}s", (6, hh - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 3)
            cv2.putText(im, f"t={float(a[:-4]):.2f}s", (6, hh - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
            cache = {a: im}
        pr.stdin.write(cache[a].tobytes())
    pr.stdin.close(); pr.wait()
    return ra, n, os.path.getsize(ra)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('thu_muc'); p.add_argument('t0', type=float); p.add_argument('t1', type=float)
    p.add_argument('--toc', type=float, default=1.0); p.add_argument('--rong', type=int, default=800)
    p.add_argument('--ra'); p.add_argument('--fps', type=int, default=6)
    a = p.parse_args()
    ra, n, kb = dung(a.thu_muc, a.t0, a.t1, a.toc, a.rong, a.ra, a.fps)
    print(f"{ra}: {n} khung, {kb/1e6:.2f} MB, dài {n/a.fps:.1f} s video (= {a.t0:g}..{a.t1:g} s trận, tốc {a.toc:g}x)")
