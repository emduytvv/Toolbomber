# Đề bài: slide PDF ngắn "ba câu hỏi sau khi Codex soi thiết kế đi theo ray" (agent Opus high, 23/12)

Thư mục làm việc: `/Users/duy/Toolbomber/Bot_auto`. Trả lời / viết tiếng Việt có dấu. Khoảng 30–40 phút.

## Người đọc
Người dùng: người chơi pro của game, KHÔNG phải lập trình viên. Họ vừa duyệt slide `tai_lieu/di_theo_ray_duyet.pdf` (10 trang) và thích kiểu đó: hình trận thật, chữ ít, câu đơn giản. Họ đã dặn: điều gì phức tạp thì phải có hình ảnh game / trận thật làm ví dụ; không giải thích bằng toạ độ, px, tên hàm. Mỗi trang: một hình lớn + tối đa 4 dòng chữ + các lựa chọn A / B.

## Việc
Làm MỘT file PDF 3–4 trang: `tai_lieu/di_theo_ray_hoi_sau_soi.pdf` (kèm PNG từng trang ở `tai_lieu/di_ray/hoi_sau_soi_trang_N.png` để Claude chính mở kiểm). Mỗi trang là một câu hỏi tôi sắp hỏi người dùng:

1. **"Đường cụt".** Bot đang chạy trên đường nâng cao, tới một ô mà đường hai bên đều không chạy thông được: một bên bị tường / thùng / bom chặn; bên kia ô trống nên có vạch, nhưng góc bị chặn nên vạch đó không nối tiếp được (cụt). Hỏi: (A, đề xuất) cho đi thẳng qua giữa ô đó, tính là "hai bên bị chặn"; (B) bắt lách sang vạch cụt rồi lách về.
   Ca thật gọn: trận 040723 giây 43,43 (do agent thước tìm ra; kiểm lại bằng `do_dac/thu_nua_o/di_ray/do_ray_nhap.py`, nhóm "đường cụt", định nghĩa ở `tai_lieu/thiet_ke/di_theo_ray.md` B1 đoạn "Đi thẳng qua giữa ô"). Vẽ sân thật lúc đó, vệt thật của bot, và hai cách A / B đè lên; ghi mỗi cách dài bao nhiêu ô, mất bao nhiêu giây, mấy lần đổi hướng. Lô 27 có 6 lần, lô 26 có 3 lần: ghi số này để người dùng biết nó hiếm.
2. **Việc mà game bắt đứng giữa ô.** Bốn lý do rời đường người dùng đã chốt: hai bên bị chặn, nhặt món, chạm máy bị nhốt / dùng Đinh, cắt một ô ở giao điểm thiếu ô. Còn vài việc game tự bắt vào giữa ô: đẩy thùng (phải đứng giữa làn mới đẩy được), khoan, Lò xo (game tự lái). Hỏi: (A, đề xuất) cho phép, đếm riêng; (B) tính là lỗi.
   Tìm một ví dụ thật trong bản ghi lô 26 / 27 hoặc các bản ghi 22–23/12 ở `do_dac/ban_ghi/` (sự kiện não trong `sk`: tìm việc `day`, khoan, Lò xo; cách đọc bản ghi xem các script `ray_*.py` cùng thư mục). Có thì vẽ; không có ca nào trong pha đánh thì nói thẳng "lô 27 không có lần nào" và vẽ sơ đồ đơn giản.
3. **Lô thật đầu tiên đánh khi nào.** Kế hoạch cũ: gói 2 cho bot chạy ray khi múa / né / nhặt, còn NỐI bom vẫn cách cũ, rồi đánh lô. Vấn đề Codex đo ra: nối kiểu cũ đòi đứng gần giữa ô, ray thì đứng lệch 17 px; mỗi lần chuyển sang nối bot phải kéo về giữa ô, mất 51–59 ms, và 79 / 139 lần chuyển việc ở lô 27 xảy ra lúc đang ở ngoài hộp giữa ô. Hỏi: (A, đề xuất) làm xong cả nối trên ray rồi mới đánh lô (lô tới muộn hơn một gói nhưng bạn xem được đúng bản ray thật); (B) như cũ, đánh sớm, chấp nhận bot vẫn vào giữa ô mỗi lần nối và nối có thể trễ.
   Ví dụ thật: trận 095952 giây 47,333 (đang múa chuyển sang nối tại hình (407,6; 318)); vẽ sân, chỗ bot đang đứng trên / gần đường, và chỗ nối kiểu cũ đòi nó phải tới.
4. (Nếu còn giờ) **Cắt một ô cần thử trong game thật.** Bảng cắt người dùng chọn (cách A) chỉ dư 1 px so với ô bị chặn, trong khi bot trôi 4–6 px mỗi lần rẽ; lúc đó thân đè lên ô chặn và game sẽ tự kéo. Chưa có lần nào bot bấm trọn bài này trong game. Không phải câu hỏi lựa chọn: chỉ là hình giải thích vì sao tôi xin mượn game ~5 phút để thử ở ô xuất phát. Hình: thân nhân vật ở góc, phần đè lên ô chặn tô đỏ (kiểu `tai_lieu/di_ray/than_cham_bom.png`).

## Quy ước vẽ (bắt buộc, người dùng đã duyệt)
Đọc `do_dac/SO_DO.md` mục L đoạn "QUY ƯỚC VẼ ĐƯỜNG NÂNG CAO" và xem hình mẫu `tai_lieu/di_ray/ba_phia_cua_o.png`: vẽ theo điểm xếp ô (x, y + 4); mỗi ô đi được có 3 vạch mảnh: trái / phải cách đường kẻ cột 3 px, dưới cách đường kẻ hàng 7,5 px; KHÔNG vẽ vạch phía dưới đường kẻ hàng (mép trên của ô không có đường). Vạch chỉ có khi ô bên kia cũng đi được. Dùng lại code: `do_dac/thu_nua_o/di_ray/ve_slide.py` (đúng quy ước mới), `ve_ba_phia.py`, `ve_than_cham_bom.py`; nguồn slide cũ `tai_lieu/slide_nguon/di_ray_viet.py` (cách in PDF: xem script đó và `/private/tmp/claude-501/s/072625228524/scratchpad/ray_slide/in.sh` nếu còn). KHÔNG dùng `ve.py`, `tuyen.py`, `ly_do_ngoai_khe/video.py` (kiểu vẽ cũ, sai).

## Ràng buộc
- Python: `~/SacNuocAutoClick/.venv/bin/python` (không có Pillow; có numpy, cv2, Quartz / CoreText). Lệnh nặng qua `do_dac/nang.sh`. zsh không tách chữ, tránh ký tự đại diện trần: dùng `bash -c`.
- Chữ trên slide tiếng Việt có dấu, cỡ đủ to để đọc trên màn hình laptop; gọi hàng / cột kiểu "H10C6" như slide trước; gọi "đường nâng cao", "giao điểm", "giữa ô"; không dùng chữ D / N / G / O, không tên hàm.
- Số trên slide phải tính ra từ bản ghi thật bằng script (để script trong `do_dac/thu_nua_o/di_ray/`, tên `hoi_*.py`); số nào không đo được thì không viết.
- KHÔNG mở / đụng game, không gửi phím / chuột, không sửa file não (`nao/`, `nao_pro/`, `mon/`, `cham/`), không đụng `.claude/worktrees/`, không đụng `tai_lieu/thiet_ke/di_theo_ray.md` và `do_ray_nhap.py` (hai phiên Codex đang sửa; chỉ đọc), không commit git, không tạo `.bak`.
- Tự mở từng trang PNG kiểm: vạch đúng quy ước, chữ không đè hình, không tràn lề, số khớp script.

## Nộp
Báo lại: đường dẫn PDF + PNG; mỗi trang một dòng nói hình là ca nào (trận, giây) và các con số trên trang; chỗ nào không tìm được ca thật; script đã viết.
