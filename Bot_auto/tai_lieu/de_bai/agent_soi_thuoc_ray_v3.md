# Đề bài: SOI VÒNG 3 (vòng cuối) thước "đi theo ray" · agent Opus high soi THAY Codex

Bạn là NGƯỜI SOI, khác người viết. CHỈ ĐỌC. Khoảng 30 phút. Thư mục `/Users/duy/Toolbomber/Bot_auto`. Viết tiếng Việt có dấu.
**Luật soi, luật an toàn, dạng báo cáo: đọc và theo đúng `/Users/duy/Toolbomber/.claude/skills/codex-soi/khung_soi.txt`.**

## Phạm vi và đọc trước
`do_dac/thu_nua_o/di_ray/do_ray_nhap.py` ở commit `6db5960` (`PHIEN_BAN` "ray-nhap-20261223-sua2", tự kiểm 103 / 103; diff vòng này: `git -C /Users/duy/Toolbomber diff 46abea9 6db5960 -- Bot_auto/do_dac/thu_nua_o/di_ray/do_ray_nhap.py`). Đọc: `tai_lieu/phan_tich/20261223_thuoc_ray_soi2.md` (cả "Phán quyết Claude chính"), `…_thuoc_ray_sua2.md`, `…_luat_va_vat.md`, `CHOT.md` mục 3 khối "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" (gồm câu trả lời người dùng 23/12 ~16:00).
**Điều mới người dùng vừa chốt:** bỏ mốc "đổi hướng mỗi giây" và "đoạn chạy thẳng"; lô 28 chấm bằng **% TRÊN ĐƯỜNG NÂNG CAO là số chính**, kèm bảng món, hạ máy, dính 0, hết đường 0, nối không tụt.

## Câu hỏi (số thật + file:dòng)
1. Từng phát hiện ĐÚNG của soi vòng 2 (19, 20, 21, 23–28, ca thêm của 8): hết THẬT chưa, kèm ca chứng minh.
2. **Số chính mới.** Thước đang in nhiều số "% trên đường": theo dải cũ / theo vạch cố định; chia cho quãng có đường / cho mọi quãng; theo quãng đường / theo thời gian; gộp / dọc / ngang; và `cham/do_buoc2.py` dòng 0 (% thời gian nửa ô, nền lô 27 = 51,4 %). Với mỗi số: định nghĩa chính xác (tử, mẫu), giá trị lô 26 / lô 27 / bot ray gói 1b (bảng có sẵn: `do_dac/ban_ghi/goi1b_thuoc_sua2_h1.txt`), và nó TRẢ LỜI câu nào. Đề xuất MỘT số để báo người dùng là "% trên đường nâng cao" (người chơi pro, không phải lập trình viên; họ đã đặt đích gốc > 75 % cho "% thời gian đi nửa ô"), kèm lý do, và nói rõ số đó đối xử thế nào với: đoạn buộc đi giữa ô (kẹp, cụt, cắt góc), lúc đứng đợi, lệch 3–6 px sát vạch, pha phá thùng. Một bản não có thể đạt số đó cao mà chơi xấu không (đứng yên trên vạch, lắc trên vạch)? Cần số phụ nào để chặn.
3. Lấy ngẫu nhiên 10 khúc "không lý do" ở lô 27, 5 khúc ở lô 26, 10 khúc của bot ray gói 1b (pkl ở `/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1b/b16/`, cách đọc: `/Users/duy/Toolbomber/.claude/worktrees/di-ray/Bot_auto/do_dac/thu_nua_o/di_ray/do_goi1.py` hàm `mang`; chỉ đọc), dựng lại: khúc nào xếp SAI nhóm.
4. Bản này đã đủ để chép vào `cham/do_ray.py` làm thước của gói nối não và lô 28 chưa? Nếu chưa: việc còn thiếu theo mức.

## Nộp
Báo cáo `tai_lieu/phan_tich/20261223_thuoc_ray_soi3.md` (tối đa ~50 dòng; phát hiện đánh số, mức, cách sửa; GẠT RA NGOÀI; KẾT LUẬN A / B / C; dòng cuối `<!-- DU -->`). Tin báo lại: kết luận; số chính bạn đề xuất kèm định nghĩa một câu và ba giá trị (lô 26, lô 27, bot ray); từng phát hiện NẶNG một dòng.
