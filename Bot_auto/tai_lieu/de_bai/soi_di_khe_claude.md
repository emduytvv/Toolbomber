# Đề soi LÕI ĐI NỬA Ô `di_khe` (agent Opus soi thay Codex hết lượt, 23/12/2026 ~07:05)
Bạn là NGƯỜI SOI độc lập, không phải người viết. CHỈ ĐỌC, ~40 phút. Báo cáo và ghi chú nằm ở /Users/duy/Toolbomber/Bot_auto (cây chính).
Code soi: `git diff 4ce5876 4a0ebf0 -- Bot_auto/nao_pro` (nhánh `di-khe-loi-moi`). Cây có sẵn, công tắc `nua_o.di_khe` BẬT: `/private/tmp/claude-501/s/072625228524/scratchpad/wt_noi3/Bot_auto` (4e249f0; đang chạy bộ lọc, CẤM sửa). Người viết đang sửa tiếp trong cây của họ; bạn soi đúng bản 4a0ebf0.
Đọc: đề `tai_lieu/de_bai/agent_di_khe_loi_moi.md`; bàn giao: `git show 4a0ebf0:Bot_auto/tai_lieu/ban_giao/di_khe_ban_giao.md`; CHOT.md mục 4; do_dac/SO_DO.md mục L; `tai_lieu/thiet_ke/tu_duy_nua_o_TONG_HOP.md`; `cham/do_buoc2.py` dòng 0 (thước nửa ô).
Câu hỏi (số thật + file:dòng):
1. Lõi có đúng tư duy người dùng chốt không: khe là mặc định; giữ đường ngắn nhất; một bên chặn thì sang bên kia; kẹt hai bên mới đi giữa đúng đoạn đó; vẫn lắc nhanh; farm không chậm?
2. "Giữ độ lệch đang có" khi dư mỏng: có thế nào giữ độ lệch lại dính hoặc vướng cạnh tường / thùng / bom mà về giữa thì không? Trận giả không có trượt làn: tìm trong bản ghi thật xem khi lệch 15–25 px sát ranh ô thì thân thật bị kẹt / trượt / đổi ô ra sao, và lõi có tính tới không.
3. Bom có rơi SAI Ô khi bấm lúc thân đang ở khe (ngang ~17 px, khe hàng 8,5–10 px), kể cả đang trôi và trễ mạng (máy này rtt ~11 ms, máy cũ ~40)?
4. 58 % có phải lợi thật theo thước `do_buoc2.py` dòng 0 không, hay mẫu số / nhãn bị lệch cho bản mới? Tự đo lại một phần nhỏ trên trận máy mới (013159 014018 040409 041037).
5. Nối tụt ở mốc +2,05 s (vòng 2 quả 34 → 24, lỡ giờ 22 → 29): do lõi (đường căn khe ăn giờ, bấm trễ) hay nhiễu? Lần vết ít nhất 4 vòng mất.
6. Lúc BẬT bàn tay có 47 ca SAI; người viết chưa lần vết từng ca. Phân loại TỪNG CA: luật cũ có chủ ý thay / báo nguy thật (dính, hết đường, bom sai ô, mất đòn). Kết quả đủ: `do_dac/ban_ghi/kiem_nhanh/20261223_0705_dikhe/ban_tay.txt` (có sau ~20 phút; chưa có thì làm câu khác trước). Riêng 4 ca mất đòn "thả lệch": vì sao mất?
7. Tắt công tắc = y hệt 4ce5876 không?
8. Có lỗi NẶNG nào chặn đánh lô TẬP không? CÓ / KHÔNG. Hai việc đã biết, đang sửa, khỏi báo lại: nhánh chạm Ghost chạy vào ô đang cháy; cửa đặt quả múa cạnh ô sắp nổ.
Luật soi, luật an toàn: như `tai_lieu/de_bai/soi_dinh_goc_claude.md` (nghi ngờ mặc định, đánh số, mức, không sửa, không đụng game, không commit, 1 tiến trình qua nang.sh, mỗi lệnh < 5 phút). Script tạm: `/private/tmp/claude-501/s/072625228524/scratchpad/soi_di_khe/`.
Báo cáo: `tai_lieu/phan_tich/20261223_di_khe_soi1.md` (cây chính), tối đa ~40 dòng, viết sớm. Cuối: GẠT RA NGOÀI, KẾT LUẬN A / B / C, dòng cuối `<!-- DU -->`.
