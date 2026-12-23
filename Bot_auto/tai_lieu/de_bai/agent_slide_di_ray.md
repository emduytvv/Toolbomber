# Đề bài: SLIDE PDF có hình "đi theo ray" + câu hỏi "rẽ ở giao điểm bị chặn" · 23/12/2026 ~14:20 · Claude chính giao

Mục tiêu: một file PDF để người dùng (người chơi pro, KHÔNG đọc code, hiểu bằng hình) duyệt hướng "đi theo ray" và trả lời MỘT câu hỏi cách chơi. Ra: `tai_lieu/di_theo_ray_duyet.pdf`. Thư mục làm việc `/Users/duy/Toolbomber/Bot_auto`.
Người dùng vừa dặn (23/12): "cái nào giải thích phức tạp thì mô tả bằng cả hình ảnh game ví dụ tôi mới dễ hiểu" và muốn câu hỏi về giao điểm được hỏi BẰNG SLIDE CÓ HÌNH. Trước đó họ đã rối vì giải thích hộp thân, px bằng chữ. Vậy: mỗi trang một ý, hình là chính, chữ ít.

## Đọc trước
- `tai_lieu/thiet_ke/di_theo_ray.md`: mấy dòng "Trạng thái" đầu file, PHẦN A, và trong PHẦN B các mục nói về giao điểm thiếu một ô (vì sao game không cho rẽ gọn ở đó, 17 % chuyến gặp, hai cách đi A / B).
- `CHOT.md` mục 3 dòng "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" và các dòng con (điều người dùng đã chốt hôm nay).
- `do_dac/SO_DO.md` mục L (dòng "VẼ / XEM HÌNH thì vẽ theo THÂN").
- Cách in PDF: `tai_lieu/slide_nguon/in_pdf.md`. Slide mẫu trước: `tai_lieu/lo27_nua_o_muc1.pdf`, nguồn `tai_lieu/slide_nguon/lo27_viet.py`.
- Hình và script có sẵn: `tai_lieu/di_ray/doan2_ray.png`, `doan3_ray.png` (trái vệt thật, phải tuyến ray), `tai_lieu/di_ray/hai_duong_doc_mot_duong_ngang.png` (script `do_dac/thu_nua_o/di_ray/ve_hai_duong.py`), `do_dac/thu_nua_o/di_ray/ve.py`, `tuyen.py`, `dich.py`, `ray_*.py`.

## Các trang (7–9 trang, 1920 × 1080)
1. Tên + 4–5 gạch đầu dòng điều ĐÃ CHỐT hôm nay (lời thường): đi trên đường cố định như ray; chỉ rẽ ở giao điểm; chỉ rời đường vì hai bên chặn / nhặt món / chạm máy bị nhốt + Đinh; tia không bao giờ là lý do vào giữa ô; thả bom ngay trên đường.
2. "Nửa ô đi được 3 phía của ô": hình ba phía (trái, phải, dưới) và vì sao phía trên không được (bom rơi theo mép trên của thân). Người dùng vừa tự test trong game và xác nhận 3 phía: nói rõ điều đó. Dùng lại hoặc vẽ lại đẹp hơn hình `hai_duong_doc_mot_duong_ngang.png`.
3. Đoạn 2: bot đã đi và nếu đi theo ray (hình có sẵn), ba số trái / phải.
4. Đoạn 3: như trên. Ghi một dòng: bên phải là tuyến minh hoạ, đẹp hơn thực tế.
5. "Giao điểm là gì": một hình sân thật (vẽ lại từ bản ghi lô 27) tô các giao điểm: đủ 4 ô trống (78 %), thiếu đúng 1 ô (18 %). Số lấy từ thiết kế, ghi nguồn.
6. "Vì sao giao điểm thiếu một ô thì không rẽ gọn được": hình phóng to MỘT ca thật ở lô 27 (tìm trong bản ghi một lúc bot rẽ ở giao điểm có một ô là thùng / bom / tường và bị game kéo; ghi trận, giây). Vẽ thân, ô bị chặn, hướng bị kéo. Không tìm được ca thật thì nói rõ và vẽ sơ đồ theo luật trong thiết kế, ghi "sơ đồ".
7. "Hai cách đi qua": CÙNG ca thật đó, hai khung cạnh nhau: (A) cắt qua giữa ô bên cạnh đúng một ô rồi lên đường ngay; (B) không cắt, chạy tới giao điểm trống gần nhất mới rẽ. Dưới mỗi khung: quãng đường (ô), thời gian thêm (giây), số ô không nằm trên đường. Số phải TÍNH từ hình học / tốc 333 px/s, không bịa.
8. "Câu hỏi cho bạn": A / B / C (C = tuỳ lúc: đang đi nối hoặc gấp thì cắt, thư thả thì đi vòng). Mỗi đáp án một dòng được / mất. Đề xuất của thiết kế là A: ghi rõ.
9. (nếu còn chỗ) "Làm theo thứ tự nào": các gói của thiết kế, mỗi gói một dòng lời thường; gói đầu cho xem video trận giả trước khi đánh trận thật.

## Luật vẽ và viết (người dùng đã bắt lỗi, phải đúng)
- Vẽ theo TÂM THÂN (x, y + 11,5). Đủ đường nâng cao DỌC và NGANG, nằm đúng trên đường kẻ ô. Tường, thùng, bom vẽ rõ, khác màu nhau.
- KHÔNG có ảnh chụp game của các trận này và KHÔNG được mở, chụp hay chạm vào game (người dùng đang dùng game). "Ví dụ game" = vẽ lại từ bản ghi trận thật; ghi dưới hình "vẽ lại từ trận thật <trận>, giây <...>".
- Chữ tiếng Việt có dấu, cỡ lớn, câu ngắn. Không tên hàm, không nhãn nội bộ (du_mong, keo_px, San...), không "collider" / "hộp thân" mà không có hình ngay cạnh; nói "thân nhân vật". Không gạch ngang dài, không mũi tên trong câu chữ.
- Số nào cũng phải có nguồn (thiết kế, CHOT, script). Số đoán thì ghi "ước". Không khẳng định bot mới sẽ chạy đúng như hình.
- In xong MỞ TỪNG TRANG PDF ra xem (đọc file) rồi mới báo: chữ có đè nhau không, hình có bị cắt không, đường ngang có trùng đường kẻ ô không.

## Giới hạn
Được tạo: `tai_lieu/di_theo_ray_duyet.pdf`, nguồn trong `tai_lieu/slide_nguon/` (tên mới, ví dụ `di_ray_viet.py`), hình mới trong `tai_lieu/di_ray/`, script trong `do_dac/thu_nua_o/di_ray/`, thư mục tạm `/private/tmp/claude-501/s/072625228524/scratchpad/ray_slide/`.
CẤM sửa: `nao/`, `nao_pro/`, `mon/`, `cham/`, `CLAUDE.md`, `CHOT.md`, `CHOT_BOSS.md`, `TIEN_DO.md`, `NOI_TIEP.md`, `tai_lieu/thiet_ke/di_theo_ray.md`, hình và slide cũ. Không commit git, không tạo .bak, không mở / chạy / chụp game, không gửi phím / chuột, không gửi gì ra ngoài máy, không đăng lên web (slide là file PDF trong máy).
Python: `~/SacNuocAutoClick/.venv/bin/python` (không có Pillow; numpy + cv2 + CoreText như `ve.py`). Lệnh trong zsh: viết script bash, tránh ký tự đại diện trần. Lệnh nặng qua `do_dac/nang.sh`, tối đa 2 tiến trình. Ngân sách ~50 phút, tối đa 75 phút.

## Báo lại (ngắn)
Đường dẫn PDF, số trang; ca thật đã dùng ở trang 6–7 (trận, giây) hoặc lý do phải dùng sơ đồ; ba số của hai cách A / B; chỗ nào trong thiết kế bạn thấy sai hoặc không vẽ được như lời; điều còn ngờ.
