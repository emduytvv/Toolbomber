# Đề bài: SOI VÒNG 3 (vòng cuối) bản thiết kế "đi theo ray" · agent Opus high soi THAY Codex (Codex hết lượt 23/12 15:00)

Bạn là NGƯỜI SOI, khác người viết. CHỈ ĐỌC. Khoảng 40 phút. Thư mục `/Users/duy/Toolbomber/Bot_auto`. Viết tiếng Việt có dấu, câu đủ nghĩa.
**Luật soi, luật an toàn, dạng báo cáo: đọc và theo đúng `/Users/duy/Toolbomber/.claude/skills/codex-soi/khung_soi.txt`** (các mục LUẬT SOI, LUẬT AN TOÀN, BÁO CÁO; bạn chỉ được ghi đúng MỘT file báo cáo).

## Đọc trước
`CHOT.md` mục 3 khối "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" và mọi dòng con (gồm ba câu trả lời người dùng 23/12 ~16:00 vừa thêm: gộp nối trên ray rồi mới đánh lô 28; đợi tia dưới 0,1 giây thì đứng, lâu hơn nhích dài; bỏ mốc đổi hướng và đoạn thẳng, số chính là % trên đường nâng cao + bảng món + hạ máy); `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi2.md` (cả mục "Phán quyết Claude chính"); `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_sua2.md` (báo cáo của người sửa vòng 2); `tai_lieu/phan_tich/20261223_luat_va_vat.md`; `tai_lieu/ban_giao/ray_goi1_ban_giao.md` và `ray_goi1b_ban_giao.md`.
## Phạm vi
`tai_lieu/thiet_ke/di_theo_ray.md` ở HEAD (936 dòng; diff vòng này: `git -C /Users/duy/Toolbomber diff 5dab785 e4d2845 -- Bot_auto/tai_lieu/thiet_ke/di_theo_ray.md`). NỀN để dựng là nhánh `bot-auto` (cây chính đang ở nhánh này: đọc thẳng `nao_pro/`, `nao/`, `mon/`). Không đọc, không đụng cây `/Users/duy/Toolbomber/.claude/worktrees/` (đang có agent sửa).

## Câu hỏi (mỗi câu có số thật + file:dòng)
1. Từng phát hiện ĐÚNG của soi vòng 2 (các dòng CÒN / SỬA SAI ở câu 1, và 31–53): đã hết THẬT trong văn bản chưa? Một dòng mỗi phát hiện: hết / còn / sửa sai, kèm dòng của bản mới. "Chép lời phát hiện vào mà người dựng vẫn chưa biết code gì" tính là CÒN.
2. Kiểm ngẫu nhiên ít nhất 40 dẫn chiếu file:dòng của B7–B9 trên NỀN: hàm có thật không, dòng có đúng thân hàm được nói tới không, mô tả hành vi của hàm có đúng với code không. Liệt kê mọi chỗ sai.
3. Đọc như người sẽ DỰNG gói nối não: còn câu nào phải hỏi mới dựng được? Hai yêu cầu nào còn chọi nhau? Đề xuất "cắm ray ở lớp sân để 20 nơi hỏi đường tự chuyển" có khả thi trên code nền không: nêu nơi nào trong 20 nơi đó KHÔNG chuyển được theo cách ấy và vì sao.
4. Ba câu trả lời 23/12 ~16:00 của người dùng chưa có trong bản thiết kế: liệt kê MỌI chỗ (mục, dòng) phải đổi theo, nhất là B6 (sửa lệch: nay được nhích thoải mái để bám vạch), B5–B6 (đợi), B10 (thước: bỏ mốc đổi hướng / đoạn thẳng; số chính % trên đường), B11 (chỉ còn phương án gộp).
5. Số gói 1b (`ray_goi1b_ban_giao.md`) chưa điền: các chỗ "CHỜ SỐ GÓI 1b" điền số nào; số nào của gói 1b cho thấy một giả định của thiết kế sai (ví dụ: đợi thật 68 / 370 giây không giảm, chạy vòng thay đợi chỉ khả thi 6 / 268 lần, giờ tính lớn nhất 11,9 ms).
6. Thứ tự dựng tối thiểu: chia gói nối não thành các bước nhỏ nhất mà mỗi bước tự lọc được trên bàn giả (lệnh cụ thể); bước nào rủi ro nhất; bước nào có thể bỏ khỏi bản đầu mà lô 28 vẫn có nghĩa.

## Nộp
Báo cáo `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi3.md` (tối đa ~70 dòng, mỗi phát hiện đánh số, mức NẶNG / VỪA / GỢI Ý, cách sửa đề xuất; mục GẠT RA NGOÀI; KẾT LUẬN A / B / C; dòng cuối `<!-- DU -->`). Tin báo lại: kết luận, số phát hiện theo mức, 5 phát hiện nặng nhất mỗi cái một dòng.
