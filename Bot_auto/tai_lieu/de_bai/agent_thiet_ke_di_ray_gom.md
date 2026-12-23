# Đề bài: GOM các điều người dùng chốt 23/12 vào bản thiết kế "đi theo ray", để Codex soi · 23/12/2026 ~16:00 · Claude chính giao

Mục tiêu: sửa TẠI CHỖ `tai_lieu/thiet_ke/di_theo_ray.md` cho khớp mọi điều người dùng đã chốt sau khi bản này được viết, thành một bản nhất quán để Codex soi rồi giao code. KHÔNG code não. Thư mục `/Users/duy/Toolbomber/Bot_auto`.

## Đọc trước
- `tai_lieu/thiet_ke/di_theo_ray.md` (cả hai phần; mấy dòng "Trạng thái" đầu file là ghi chú vội của Claude chính, gom xong thì viết lại gọn).
- `CHOT.md` mục 3: dòng "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" và MỌI dòng con của nó (đây là nguồn đúng nhất; thiết kế trái chỗ nào thì sửa thiết kế).
- `do_dac/SO_DO.md` mục L dòng "QUY ƯỚC VẼ ĐƯỜNG NÂNG CAO".
- Slide người dùng đã duyệt: `tai_lieu/di_theo_ray_duyet.pdf` (nguồn `tai_lieu/slide_nguon/di_ray_viet.py`); báo cáo của agent slide ghi ở `NOI_TIEP.md` mục 23/12 ~14:25 (dòng "SLIDE ĐÃ CÓ").

## Phải sửa
1. GIỮ ĐÍCH: người dùng KHÔNG cho thêm luật giữ đích ("kể cả đổi thì do đoạn thuật toán move chứ 9,2 làn/s kh liên quan"). Chuyển A7 / B4 thành phụ lục "TẠM GÁC, chỉ theo dõi số"; trong thuật toán move chỉ giữ: đích đổi thì chạy tới giao điểm kế rồi mới rẽ theo đích mới, không quay đầu giữa đoạn trừ khi đoạn trước mặt hết an toàn hoặc bị chặn. Sửa theo đó B5, B6, B8, B9 (bỏ "khoá đích ở đầu `_chon`"), B10 (dòng "Giữ đích" thành số theo dõi, không có đích), B11 (gói 2 không còn khoá đích).
2. GIAO ĐIỂM THIẾU MỘT Ô: người dùng chọn A = cắt qua giữa ô bên cạnh ĐÚNG MỘT Ô rồi lên lại đường ngay; là lý do THỨ TƯ được rời đường, đếm riêng, rời quá một ô là lỗi. Viết luật này thành hình học chính xác ở B1 / B6 (rời đường ở điểm nào, đi tới điểm nào, lên lại đường nào, cấm gì), dùng ca thật trận 100307 giây 42,58–42,98 làm ví dụ. Ghi cả số của cách B bị bác: xa thêm 1,6–2 ô (0,19–0,24 s) và ở ca thật đó với tốc thật ~290 px/s thì đi vòng dính 336 px².
3. MỖI Ô CÓ 3 ĐƯỜNG CỐ ĐỊNH (trái, phải, dưới), mép trên không có: dùng đúng cách gọi này ở cả hai phần; đường là vạch cố định, không phải dải; bot nhắm đúng toạ độ. Bỏ mọi chỗ còn nói "dải", "mép", "ranh" gây hiểu là ô dưới cũng có đường ngang.
4. LỖI ĐÃ BIẾT của bản tìm đường mẫu (`do_dac/thu_nua_o/di_ray/tuyen.py`, `ray_thu_ray.py`): không kiểm đủ 4 ô khi rẽ, nên hình đoạn 2 cũ có 3 chỗ rẽ sát bom là không đi được. Ghi rõ ở B1 / B3 điều kiện rẽ đúng, và số nào trong thiết kế bị ảnh hưởng (48 / 6 lần không thấy chỗ an toàn, 239 → 232 lượt kịp giờ nối, CPU...) phải đo lại sau khi sửa mẫu; KHÔNG tự chạy lại nếu quá 10 phút, chỉ đánh dấu "phải đo lại".
5. A8: câu 1 đã trả lời (A); câu 2 lấy B làm mặc định (đúng với điểm 1); câu 3, 4 chuyển xuống "hỏi ở gói 3–4". Phần A viết lại cho khớp, vẫn <= 60 dòng, lời thường, không tên hàm.
6. Thước: ba số mới + lần cắt ở giao điểm đếm riêng; nêu rõ từng số tính thế nào từ bản ghi (không cần phát lại não) để gói 0 viết được.
7. Cuối file thêm mục "Thay đổi 23/12 chiều": 8–12 dòng liệt kê đã sửa gì so với bản sáng.

## Giới hạn
Chỉ sửa `tai_lieu/thiet_ke/di_theo_ray.md`. CẤM sửa mọi file khác (code não, `cham/`, CLAUDE.md, CHOT.md, NOI_TIEP.md, slide, hình). Không commit, không tạo .bak, không mở / chụp / chạm game. Sửa file bằng công cụ sửa file, không dùng heredoc. Hai agent khác đang chạy song song (gói 0 thước nháp, gói 1 chạy thử ray): không đụng file của họ ở `do_dac/thu_nua_o/di_ray/` và nhánh `di-ray`. Ngân sách ~35 phút, tối đa 50.

## Báo lại (ngắn)
Danh sách chỗ đã sửa (mục : ý); chỗ nào trong thiết kế bạn thấy còn mâu thuẫn hoặc chưa đủ rõ để code; số nào phải đo lại; điều còn lo.
