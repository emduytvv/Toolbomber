# Đề bài: SOI CODE `ray.py` + `lai_ray.py` (gói 1 + 1b) trước khi nối vào não · agent Opus high soi THAY Codex

Bạn là NGƯỜI SOI, khác người viết. CHỈ ĐỌC code được soi. Khoảng 45 phút. Viết tiếng Việt có dấu.
**Luật soi, luật an toàn, dạng báo cáo: đọc và theo đúng `/Users/duy/Toolbomber/.claude/skills/codex-soi/khung_soi.txt`** (các mục LUẬT SOI, LUẬT AN TOÀN, BÁO CÁO).

## Phạm vi
Cây `/Users/duy/Toolbomber/.claude/worktrees/di-ray/Bot_auto` ở commit `27ff8c1` (chỉ đọc bằng `git -C /Users/duy/Toolbomber/.claude/worktrees/di-ray show 27ff8c1:Bot_auto/<file>`, vì một agent khác sẽ SỬA cây đó trong lúc bạn soi; đừng đọc file đang sửa dở, đừng ghi gì vào cây đó): `nao_pro/ray.py` (998 dòng: mạng đường, an toàn theo giờ, tìm đường chia nhịp, giữ tuyến, đợi), `nao_pro/lai_ray.py` (122 dòng: tuyến + vị trí → phím), và bộ chạy thử `do_dac/thu_nua_o/di_ray/mo_phong.py`, `kiem_ray.py` (ca tay). Hai file não mới này chưa được ai ngoài người viết đọc; người viết ghi "viết nhanh, dòng dài", chỉnh thông số ~16 vòng trên đúng ba trận.
## Đọc trước
`/Users/duy/Toolbomber/Bot_auto/tai_lieu/thiet_ke/di_theo_ray.md` mục B1–B6, B9; `tai_lieu/phan_tich/20261223_luat_va_vat.md` (luật va vật đo được: khung 40 × 40); `tai_lieu/ban_giao/ray_goi1_ban_giao.md`, `ray_goi1b_ban_giao.md`; `CHOT.md` mục 3 khối "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY"; `nao_pro/nua_o.py` (hàm `chong`, ngưỡng 316 / 256), `nao/duong.py` (`San.khoang`, `San.di`).

## Câu hỏi (mỗi câu có file:dòng + ca tái hiện được)
1. AN TOÀN: phép tính chồng tia theo giờ (thân 32 × 15 từ y + 4 tới y + 19, ngưỡng 316) có đúng ở MỌI điểm của tuyến không: giữa đoạn, tại giao điểm (ba ô cháy), lúc cắt qua tâm ô, lúc game kéo, lúc trôi sau khi đổi phím (p95), lúc đợi / nhích. Chỗ nào chỉ lấy mẫu mà lọt đầu đợt tia; chỗ nào dùng biên giờ sai dấu hoặc cộng trễ hai lần / quên cộng. Viết ca nhỏ chứng minh nếu nghi (script tạm ở `/private/tmp`, import bản `27ff8c1` chép ra thư mục tạm).
2. MẠNG ĐƯỜNG + VA VẬT: luật có đường / mất đường, đủ 4 ô ở giao điểm, miễn bom theo khung 40 (cả bom máy, rời hẳn thì hết miễn), bốn ca cắt qua tâm ô, cấm cắt hai lần liền, mép sân: code có đúng luật đo không; trường hợp biên nào sai (hàng dưới cùng, cột ngoài cùng, bom hiện giữa lúc cắt, bom lăn).
3. TÌM ĐƯỜNG CHIA NHỊP: bộ sinh tìm dở qua nhiều nhịp có dùng sân cũ không; điều kiện bỏ kết quả dở có đủ không (vật cản đổi, đợt tia mới, lịch xê); có vòng lặp / đệ quy nào không có trần; trạng thái nào sống sót qua trận mới.
4. LÁI: bù trôi khi rẽ, nhích sửa lệch (để sống / để bám vạch), đợi (nay không nhả hết phím), quay đầu: ca nào ra phím đi VÀO tia hoặc vào vật; ca nào rung phím; phím trả về có khi nào là None lúc đang ở chỗ nguy.
5. BA CA TAY CŨ ĐANG SAI (4.4 hai chiều, ca 2): người viết nói do luật mới đúng hơn và do chạy vòng sau khi thoát. Đúng không? Ca nào che lỗi thật?
6. DÙNG ĐƯỢC CHO GÓI NỐI NÃO CHƯA: giao diện (`Mang`, `Tuyen`, `TheoRay`, `LaiRay.nhip`) có đủ cho B7 của thiết kế không (cấp giờ tới nhiều đích, đường thoát sau khi cộng quả sắp thả trên sân THỬ, kiểm một phím cho `duyet_ray`, không giữ trạng thái ẩn giữa các sân thử); cái gì phải viết lại trước khi nối; giờ tính khi bị hỏi nhiều lượt mỗi nhịp.
7. Chỗ nào chỉnh riêng cho ba trận lô 27 (hằng số ma thuật): liệt kê, nêu rủi ro ở trận khác.

## Nộp
Báo cáo `/Users/duy/Toolbomber/Bot_auto/tai_lieu/phan_tich/20261223_ray_code_soi1.md` (tối đa ~70 dòng; mỗi phát hiện: số, file:dòng ở `27ff8c1`, mức NẶNG / VỪA / GỢI Ý, lý do + ca tái hiện, cách sửa; GẠT RA NGOÀI; KẾT LUẬN A / B / C; dòng cuối `<!-- DU -->`). Tin báo lại: kết luận, số phát hiện theo mức, từng phát hiện NẶNG một dòng.
