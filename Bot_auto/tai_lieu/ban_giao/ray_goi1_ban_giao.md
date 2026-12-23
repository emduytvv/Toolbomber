# Bàn giao GÓI 1 "đi theo ray" · 23/12/2026 ~14:30 · agent Opus high

Đề: `tai_lieu/de_bai/agent_ray_goi1.md`. Code ở cây `di-ray` (`/Users/duy/Toolbomber/.claude/worktrees/di-ray/Bot_auto`), CHƯA commit, CHƯA import vào file não nào, chưa Codex soi. Không sửa file có sẵn.

## File
| File | Là gì |
|---|---|
| `nao_pro/ray.py` | `Mang` (mạng đường, an toàn theo giờ, `tim`, `kiem`, `cuu`), `Tuyen`, `TheoRay` (giữ tuyến, đổi đích ở giao điểm kế, vòng quanh khi tới sớm) |
| `nao_pro/lai_ray.py` | `LaiRay.nhip(tuyen, x, y, giu, now, v)` → phím |
| `do_dac/thu_nua_o/di_ray/mo_phong_san.py` | phát lại trận qua não lô 27, lưu sân từng nhịp → `san_TRAN.pkl` (~1 phút / trận) |
| `.../mo_phong.py` | bot ray trên sân thật. `--hat N`, `--ngay` (phím ăn ngay), `--biet` (biết trước 0,4 s tia do CHÍNH bot thật bấm) |
| `.../mo_phong_soi.py`, `do_goi1.py`, `kiem_ray.py`, `video_ray.py` | soi từng ca ≥ 316; bảng số (dùng thước gói 0 `do_ray_nhap.py` ở cây chính); ca tay; video |

Dữ liệu tạm + script chạy: `/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/` (`chay_mp.sh HAT [--biet|--ngay]`, `chot.sh`, `lam_video.sh`, `bang_h1.txt`, `chot_*.txt`). Thước gói 0 còn đang được sửa: bản đã dùng lúc ~14:11 chép ở `thuoc_1411.py` cùng thư mục, bảng cuối chạy bằng bản ở cây chính lúc 14:24.

## Số (hạt 1, 371 s pha đánh, bot thật → bot ray)
| | 095952 | 100307 | 100621 | gộp |
|---|---|---|---|---|
| đổi hướng / giây | 17,1 → 6,6 | 19,1 → 6,5 | 19,2 → 6,7 | 18,3 → 6,6 |
| đoạn thẳng mức giữa (px) | 8,9 → 30,6 | 8,4 → 30,6 | 8,6 → 27,8 | 8,6 → 30,6 |
| % đoạn ≥ 1 ô | 11,7 → 34,9 | 8,7 → 35,4 | 8,0 → 29,3 | 9,6 → 33,7 |
| % quãng đường sát đường (±2,5 / 2,3 px) | 47,3 → 75,9 | 45,7 → 75,1 | 42,8 → 74,4 | 45,7 → 75,3 |
| – chạy dọc / ngang | 59,0 / 31,2 → 81,1 / 69,1 | 57,1 / 31,5 → 80,0 / 69,0 | 56,2 / 24,2 → 80,4 / 66,9 | 57,7 / 29,7 → 80,5 / 68,6 |
| rời "không lý do" theo thước gói 0 (/ phút) | 73,4 → 23,6 | 70,0 → 33,5 | 73,0 → 26,7 | 72,0 → 28,0 |
| cắt quá một ô theo thước gói 0 (lần) | 2 → 5 | 2 → 4 | 1 → 2 | 5 → 11 |
| cặp quay đầu liền nhau (A → B → A) | 654 → 104 | 859 → 95 | 424 → 76 | 1.937 → 275 |
| ở liền một ô > 0,3 s (% giờ) | 13,8 → 17,8 | 20,6 → 15,0 | 20,1 → 24,4 | 17,8 → 18,3 |
| không có tuyến tới đích (nhịp) | 50 / 12.745 | 11 / 12.173 | 0 / 7.581 | |
| giờ tính mỗi nhịp p50 / p99 (ms) | 0,28 / 13 | 0,27 / 13 | 0,25 / 13 | lớn nhất ~80 |
| việc bỏ qua (chạm, món tự lái) | 0,9 s | 3,4 s | 6,5 s | 10,8 s |

Rời đường theo TUYẾN của chính bot ray (hạt 1): cắt một ô 116 lần; đi thẳng qua giữa ô 138 lần (30 bị kẹp cả hai bên, **108 là "ô bên trống nhưng đường cụt"**); lên đường từ chỗ đang đứng 93 lần. Kiểm lại từng lần đi thẳng bằng lưới + bom: 136 / 136 đúng điều kiện B1.
Thước gói 0 vẫn xếp 173 lần là "không lý do": 72 là đi thẳng giữa ô, 37 cắt một ô, 32 lên đường, 32 ở trên đường mà lệch 3–6 px. Tức hai bên đang hiểu khác nhau về khúc rời ghép (cắt rồi đi thẳng, quay đầu giữa hành lang) → **phải thống nhất trước khi lấy số này làm mốc**.

## Chồng tia ≥ 316 px²: CHƯA BẰNG 0
Hạt 1: 3 ca. 5 hạt × 3 trận: 13 ca.
| Ca (hạt 1) | px², số khung | Vì sao |
|---|---|---|
| 095952 giây 48,97 | 420, 4 | bot THẬT bấm Đinh, tia ra ngay, lịch không báo trước; chính bot thật lúc đó chồng 305 |
| 100307 giây 48,49 | 480, 5 | như trên (`pro_dinh_dat` −0,13 s), báo trước 0,04 s |
| 100307 giây 72,42 | 317, 1 | như trên (Đinh), báo trước 0,01 s |
- Các hạt 2–5: 9 / 10 ca cùng loại (Đinh của bot thật: 36,96 · 48,97 · 52,97 · 79,66 · 48,49; một ca 74,39 lúc bot thật đang bất tử). **1 ca là lỗi thật của ray: hạt 5, 095952 giây 38,29, 336 px² một khung**, trôi quá tay lúc rẽ sát cột cháy ở bậc an toàn 1.
- Chạy `--biet` (bot ray biết trước tia do chính mình bấm, như khi nó tự đánh): hạt 1–3 × 3 trận = 9 lượt, **1 ca**: hạt 2, 095952 giây 173,73, 480 px²: đi vào H10C10 rồi bốn phía bị bom bịt. Hạt 1: 0 ca, chồng lớn nhất 282 / 285 / 307.
- `--ngay` hạt 1: 2 ca, cùng hai lần Đinh 48,97 và 48,49.
Các con số này có sau nhiều vòng sửa trên ĐÚNG ba trận này, nên chưa phải bằng chứng cho trận khác.

## Ca tay: 18 ĐẠT, 0 SAI (`kiem_ray.py san_100307.pkl`)
Ca 2 và 3b cho phép tối đa 2 / 40 hạt lệch luật rời đường, thực tế 1 / 40 mỗi ca (phím trễ 5 khung, thân lọt hẳn sang ô dưới, lên lại đường khác); chồng tia thì không tha hạt nào.

## Phát hiện Codex đã xử lý
- **#5**: an toàn tính theo từng bộ ô cùng cháy, mỗi 1 px (đoạn xuất phát 2 px), giờ liên tục chứ không lấy mẫu giờ. Ba ô cháy quanh giao điểm = nguy (ca 8: nhỏ nhất 337,5).
- **#3, #4**: dữ liệu thật cho thấy game kéo ngay ở TÂM ô. Mô phỏng kéo như vậy; ray.py dùng O = (cx, cy) cho CẢ bốn ca cắt, không dùng cy − 20. Hệ quả: ca 2, 4 ngoài đường **48,5 px** chứ không phải 28,5, nên thước "khúc rời ≤ 40 px" sẽ báo nhầm là lỗi.
- **#2, #14**: 5 hạt: 587 lần cắt, 326 lần bị kéo, mỗi lần giữa 17 ms, dài nhất 42 ms (11 px), chồng tia lớn nhất lúc cắt 296. Ngắn hơn game thật (25–78 ms) vì mô phỏng kéo đúng tốc chạy; khi kiểm tia đã chừa thêm 27 ms. Chưa đếm riêng "thân chạm ô chéo".
- **#15**: ca tay 9, 40 hạt: lớn nhất 238 px². Mỗi nhịp kiểm lại cả tuyến; đổi phím tính trễ 28,5 ms.
- **#16**, còn lại tới 316 khi cộng trôi p95: dọc cột xa cháy 121 → 55; dọc cột gần cháy 31 → −35; ngang một hàng cháy 76 → −103; giao điểm hai ô bên gần 31 → −35, bên xa 121 → 55, hai ô dưới 76 → −103. Vì vậy bậc 0 cấm đứng bên gần cột cháy và cấm rẽ về phía đang cháy.
- **#13**: đã đo ở bảng trên.
- Không làm: #6–#12, #18–#23 (việc của gói 2 trở đi); #17 chỉ mới có phần "không chờ ở O".

## Chỗ khác thiết kế, cần Claude chính / người dùng quyết
1. **Sửa lệch**: B6 bảo không sửa vì "chưa đúng số", CHOT bảo nhắm ĐÚNG toạ độ. Tôi theo CHOT: lệch > 2,4 px và còn chạy thẳng ≥ 36 px thì nhích một nhịp, tối đa một lần mỗi ô. Mỗi lần nhích tốn 2 lần đổi hướng.
2. **Đợi tia**: đợi < 0,2 s thì đứng trước nút 16 px (nhả phím, trái "luôn giữ ≥ 1 phím"); lâu hơn thì chạy lùi nửa quãng rồi quay lại, có lúc quá 0,3 s. Đợi tổng 72 s / 371 s.
3. Tới đích mà đích chưa đổi: chạy vòng khối 2 × 2 ô. Đây là phần của gói 4, tôi chọn tạm.
4. "Đường cụt" (108 lần) đang coi là lý do 1.

## Mô phỏng khác game thật
- Đích sinh ra cho CHỖ ĐỨNG của bot thật. Ở 254 lần bot thật thả bom, bot ray có mặt đúng ô trong ±0,15 s chỉ 49 lần (19 %). Video cho thấy CÁCH ĐI, không cho thấy có nối kịp hay không.
- Bot ray không thả bom; bom của bot thật có thể bịt đường nó. Máy không phản ứng với nó.
- Trễ phím lấy độc lập từng lần theo phân bố đo được; game kéo làn là luật rút từ số đo, không phải mã game.
- Lúc bot thật có khiên / bất tử, lịch tia tự tính lại từ bom (tầm 8), không phải lịch của não.

## Còn nợ
- **p99 ~13 ms, lớn nhất ~80 ms, vượt mức 2 ms**: lúc không có tuyến thì tìm hết sân nhiều lượt. Cần cắt sang nhịp sau trước gói 2.
- Bảng "SỐ PHẢI ĐO LẠI" ở B3 (kịp nối, sớm / muộn so với `San`) chưa đo.
- Một ca trôi 38,29 và một ca bị bịt 173,73.
- `ray.py` viết nhanh, dòng dài; nên soi trước khi nối.
