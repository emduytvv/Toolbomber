# Gửi VIDEO cho Codex check trận (thử 17/12/2026, lô tu18)

Người dùng dặn (NGUOI_DUNG_CHOT 46): thử gửi video thay vì ảnh cắt rời. Kết quả A/B dưới đây.

## Cách dựng video

Script: `train/cong_cu/video_ca.py` (chạy bằng `~/SacNuocAutoClick/.venv/bin/python -I`, cần ffmpeg ở `/opt/homebrew/bin`):

```
video_ca.py <thư_mục_trận_trong_du_lieu/ghi> <giây_đầu> <giây_cuối> [--toc 1.0] [--rong 800] [--ra file.mp4] [--fps 6]
```

- Khung ghi (tên = giây trong trận, ~6 khung/s, thưa hơn thì giữ khung trước) → 1 video constant-fps 6, đúng tốc thật
  (`--toc 0.5` chậm, `--toc 2` tua nhanh, giây_cuối = -1 là hết trận). Ghi chữ `t=<giây trong trận>` góc dưới trái mỗi
  khung để Codex đối được video ↔ quyet_dinh.
- **Lưu ý: file `.png` trong du_lieu/ghi có khi thực ra là JPEG** (ffmpeg ghép thẳng thì lỗi "Invalid PNG signature"): script đọc bằng cv2 (nhận theo nội dung) rồi đẩy khung thô vào ffmpeg.
- Cỡ: đoạn 12 s ở 800 px ~1,1 MB (0,5x ~1,3 MB); cả trận 79 s tua 2x ở 640 px ~1,8 MB. Nhỏ, không cần nén thêm.
- Dựng cả bộ ca: `scratchpad/mk_video_tu18.sh <ca> <trận> <nick> <t0> <t1>` (đoạn mốc -6 s tới +6 s, 1x + 0,5x + cả trận 2x; chép
  quyet_dinh / lenh / ca.md vào `du_lieu/phan_tich_tu18_video/<ca>/`, ca.md sửa dòng "Ảnh" thành mô tả video).

## Codex xem video thế nào

`codex exec` chỉ có cờ `-i` gắn ẢNH, **không xem trực tiếp được mp4**. Cả 3 ca, Codex tự chạy ffmpeg trích khung vào bộ nhớ /
file tạm (`ffmpeg -i ca.mp4 -vf 'scale=480:-2,tile=3x3' ...` ghép 3x3, 2x6 hoặc 2x2 nhiều khung thành 1 ảnh) rồi xem ảnh; xem
cả `ca.mp4` (43-74 khung), `ca_cham_0.5x.mp4` (40-54 khung) và vài chục khung của `tran_2x.mp4`. Tức "video" thực chất = Codex tự cắt
ảnh lại, nhưng tự chọn đoạn / cỡ / ghép khung theo nhu cầu. Phải cho phép ghi khung tạm vào thư mục ca (workspace-write) và dặn xoá sau.

## A/B 3 ca (cùng BLUEE xk6 trận 100700; ẢNH = 12 ảnh 6 s trước → 1 s sau mốc; VIDEO = chỉ video + quyet_dinh)

| ca | mốc | kết luận ẢNH | kết luận VIDEO | token ảnh / video | thời gian ảnh / video |
|---|---|---|---|---|---|
| bluee_0584 (Kim) | 58,4 s | THAT 58,19 s (tia ngang từ (9,6)); chon_dich_sai, ne_muon | THAT 58,19 s, cùng nguyên nhân; thêm vao_o_nguy | 60,4k / 95,6k | 131 s / 261 s |
| bluee_dau (đầu trận) | 0,0 s | NHAM: vệt sáng pet, không vòng răng cưa | NHAM: cùng; thêm đối chiếu với khiên thật 18,86 s (từ tran_2x) | 65,6k / 67,9k | 168 s / 136 s |
| bluee_0654 (GUC) | 65,4 s | THAT; bo_sot_bong_bi_che, vao_o_nguy_do_lenh, chon_dich_sai | THAT, nhãn y hệt; thêm lúc gục thật (bọt tới 68,86 s, "SẶC NƯỚC" 69,2 s) | 65,7k / 100,0k | 115 s / 197 s |

(Thời gian ảnh đo lúc chạy 10 lệnh song song, video lúc chạy 3 lệnh + 1 lệnh tổng hợp: so thô.)

**Kết luận A/B:** đúng / sai mốc thật-nhầm: **giống hệt 3/3**; nhãn lỗi và giây chính giống nhau (sai khác < 0,1 s). Video hơn ở chỗ có thể xem
**ngữ cảnh ngoài cửa sổ cắt** (cả trận 2x): đối chiếu khiên thật ở 18,86 s để phân biệt hiệu ứng nhầm, thấy lúc gục thật. Nhưng tốn **thêm ~0-60 % token**
và thường lâu hơn, Codex vẫn phải tự trích ảnh. Với 3 ca chưa thấy chất lượng nguyên nhân khá hơn rõ ràng.

## Khuyên dùng

- Ca đơn lẻ (xác nhận mốc, nguyên nhân 1 lần trúng): **ảnh cắt như cũ** (rẻ hơn, nhanh hơn, cùng kết quả).
- Cho **video** khi cần ngữ cảnh dài: trận hoà / sống lâu mà bộ chấm báo gục, kiểu hiệu ứng lạ (so với lần khiên thật khác trong trận), hành vi cả trận (farm, đứng im, mất dấu).
  Cách gọn: ảnh cắt + thêm `tran_2x.mp4` (1-2 MB) trong thư mục ca, ghi "xem thêm tran_2x.mp4 nếu cần".
- Dựng video cũng nên cho phép Codex ghi khung tạm trong thư mục ca và dặn xoá sau (giữa chừng 1 ca có ~37 file png tạm, Codex xoá khi xong).

**17/12 ~14h người dùng chốt: KHÔNG dùng video nữa, quay về cắt sẵn khung ảnh (NGUOI_DUNG_CHOT 46 sửa).**
