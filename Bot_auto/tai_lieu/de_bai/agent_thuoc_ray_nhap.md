# Đề bài: GÓI 0, bản NHÁP thước "đi theo đường" (Claude chính sẽ duyệt rồi mới đưa vào cham/) · 23/12/2026 ~16:00

Mục tiêu: một script CHỈ ĐỌC bản ghi trận (không gọi não, không phát lại não) ra các số người dùng đã duyệt để chấm việc "chạy theo đường nâng cao". Ra `do_dac/thu_nua_o/di_ray/do_ray_nhap.py`. Thư mục `/Users/duy/Toolbomber/Bot_auto`. KHÔNG sửa `cham/`.

## Đọc trước
- `CHOT.md` mục 3: dòng "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" và mọi dòng con (ba số thước mới; bốn lý do được rời đường; mỗi ô 3 đường).
- `cham/do_buoc2.py` (thước cũ, cách đọc bản ghi `doc()`, pha đánh = còn <= 14 thùng), `cham/bang_diem.py` (`file_`, `mau`, sự kiện não `sk`).
- Bản nháp có sẵn: `do_dac/thu_nua_o/ly_do_ngoai_khe/doan.py` (đoạn thẳng, bậc thang), `lydo_bac.py` (cần phát lại não: thước mới KHÔNG được cần).
- `tai_lieu/thiet_ke/di_theo_ray.md` mục B1, B10; `do_dac/SO_DO.md` mục L (hình học, quy ước 3 đường).

## Số phải ra (từng trận và gộp lô; chỉ pha đánh, lúc mình sống, không bị nhốt)
1. ĐỔI HƯỚNG mỗi giây; 2. ĐOẠN CHẠY THẲNG: mức giữa (px), % đoạn >= 1 ô, % quãng đường nằm trong đoạn >= 2 ô.
3. % QUÃNG ĐƯỜNG CHẠY TRÊN ĐƯỜNG, tách dọc / ngang, hai cách tính in cạnh nhau: (a) theo dải của thước cũ (|lệch ngang| >= 15; 6,2 <= lệch xuống < 16) để so được với 51,4 %; (b) sát đường cố định (đường trái / phải: lệch ngang 17 ± 2,5 px; đường dưới: lệch xuống 8,5 ± 2,3 px). Chỉ tính đường của trục đang chạy; đường phải tồn tại (ô bên phía đó đi được).
4. LẦN RỜI ĐƯỜNG: mỗi lần đang chạy trên đường mà ra ngoài rồi chạy tiếp, xếp vào đúng MỘT nhóm, đếm từng nhóm và mỗi phút: (i) hai bên đều bị chặn ở đúng đoạn đó; (ii) nhặt món (có món ở ô đó / ô kế và nó được nhặt); (iii) chạm máy bị nhốt hoặc dùng Đinh (lấy từ sự kiện não trong bản ghi, khớp theo giờ); (iv) cắt ở giao điểm thiếu đúng một ô, đi ngoài đường không quá một ô; (v) rời quá một ô ở giao điểm thiếu ô; (vi) KHÔNG CÓ LÝ DO. Nhóm (vi) là số chính. Chạy ngang nhích sang đường của ô bên kia đường kẻ cột không phải là rời. Rẽ đúng ở giao điểm không phải là rời.
5. Giây đứng trong cùng một ô quá 0,3 s (tổng và % giờ).
Số nền để đối chiếu (đo bằng bản nháp cũ, lô 27, 371 s): đổi hướng 18,4 / s; đoạn thẳng mức giữa 8,6 px; rời đường không lý do 149 lần (cách đếm cũ dùng nhãn não, số của bạn được phép khác, nhưng phải giải thích vì sao khác).

## Phải làm
- Chạy trên lô 26 (040054 040409 040723 041037) và lô 27 (095952 100307 100621); in bảng.
- Tự kiểm bằng vệt GIẢ dựng tay (ít nhất 6 ca: chạy thẳng trên đường; bậc thang; rời vì hai bên chặn; cắt một ô ở giao điểm thiếu ô; rời quá một ô; nhích sang đường ô bên): mỗi ca ra đúng nhóm. In kết quả tự kiểm.
- Mở 5 lần "không có lý do" bất kỳ ở lô 27 (in trận, giây, toạ độ, ô quanh) để người duyệt soi tay.
- Đầu file ghi "CHƯA THẨM ĐỊNH" và luật đếm từng số bằng lời.

## Giới hạn
Chỉ tạo file trong `do_dac/thu_nua_o/di_ray/` (tên bắt đầu `do_ray_`) và thư mục tạm `/private/tmp/claude-501/s/072625228524/scratchpad/ray_thuoc/`. CẤM sửa `cham/`, `nao/`, `nao_pro/`, `mon/`, CLAUDE.md, CHOT.md, NOI_TIEP.md, thiết kế. Không commit, không .bak, không mở / chụp / chạm game. Python `~/SacNuocAutoClick/.venv/bin/python`; script có `if __name__ == "__main__":`; bỏ thư mục scratchpad khỏi `sys.path`; lệnh trong zsh tránh ký tự đại diện trần. Lệnh nặng qua `do_dac/nang.sh`, tối đa 2 tiến trình, mỗi lệnh ~1–2 phút. Ngân sách ~60 phút, tối đa 80.

## Báo lại (ngắn)
Bảng số lô 26 / 27; kết quả tự kiểm; 5 ca "không lý do" đã in; luật đếm nào bạn phải tự quyết (và vì sao); số nào khác bản nháp cũ và lý do; điều còn ngờ.
