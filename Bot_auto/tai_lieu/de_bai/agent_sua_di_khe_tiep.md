# Làm tiếp bản SỬA lõi đi nửa ô `di_khe` (agent Opus thay Codex hết lượt, 23/12/2026 ~08:30)
Đề gốc của việc sửa, giữ nguyên mọi luật, danh sách việc 1–7 và file được sửa: `~/BomberTool/Bot_auto/tai_lieu/de_bai/codex_sua_di_khe.txt`. ĐỌC HẾT TRƯỚC (cả báo cáo soi + phán quyết nêu trong đó).
Codex đã viết code cho cả 7 việc rồi hết lượt trước khi đo xong. Báo cáo dở: `~/BomberTool/Bot_auto/tai_lieu/phan_tich/20261223_di_khe_sua1.md`.
Cây làm việc: `/private/tmp/claude-501/s/072625228524/scratchpad/wt_sua_khe/Bot_auto`, nhánh `di-khe-sua`, commit WIP ở đầu nhánh (`git diff ccc1803 HEAD` = phần Codex viết). Script đo của Codex: `~/BomberTool/Bot_auto/do_dac/thu_nua_o/di_khe_sua/` (`hlm36_luoi.py` lưới 6k, `hlm36_bat.py` bàn tay lúc bật, `hlm36_canh.py` 22 cảnh máy mới, `hlm36_ghim.py`, `hlm36_xem.py`).

Coi code Codex là CHƯA KIỂM: đọc, hiểu, rồi đo. Chỗ rườm rà hoặc sai thì viết lại cho gọn.
Tình trạng lúc dừng: B59 vẫn chưa rõ đã giữ được đòn thả lệch chưa; bàn tay lúc bật còn ca SAI mới (1a / 1d chạy dọc 4 ô không vào khe; 1a đứng chờ chỉ lệch 10–13 px; DỌC 4 ô việc múa; NGANG hàng 6 giữ 11,0 px thay vì 6,2–10,8). Mấy ca này có thể là phanh / `_can` mới làm lõi KHÔNG vào khe nữa: nửa ô tụt là hỏng mục đích, phải xem đầu tiên.

Thứ tự: (1) nửa ô còn ≥ 50 % trên 22 cảnh máy mới không; (2) lưới 6k; (3) B59 / B66; (4) các việc vừa; (5) bàn tay tắt + bật; (6) commit.
Số phải nộp, so cờ tắt trên cùng bàn: nửa ô (hàm của `cham/do_buoc2.py`), dính, hết đường, vòng đủ 2 quả, lưới 6k (số mốc dính lúc bật mà tắt không dính: phải 0), bàn tay tắt (0 SAI) và bật (từng ca còn SAI + vì sao), p99 nhịp.
Sửa một chỗ mà nửa ô xuống dưới 50 % thì nói rõ chỗ nào ăn mất, đừng nới cửa an toàn để bù.
Lệnh nặng qua `do_dac/nang.sh`, tối đa 2 tiến trình (trần CPU 50 %). Mỗi lượt đo chia nhỏ để xong trong vài phút. Không chạy `cham/kiem_nhanh.sh` (Claude chính chạy). Không push, không đụng game, không gọi Codex, không mở thêm agent. Được commit trong nhánh `di-khe-sua`.
Trần ~60 phút; quá thì nộp phần đã xong. Viết tiếp vào chính báo cáo `20261223_di_khe_sua1.md` ở cây chính (mục "Opus làm tiếp"), dòng cuối `<!-- DU -->`.
