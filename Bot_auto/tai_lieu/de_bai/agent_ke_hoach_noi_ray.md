# Đề bài: GÓI NỐI NÃO, BƯỚC 0 = KẾ HOẠCH DỰNG (chưa viết code) · agent Opus high

Bạn sẽ là người DỰNG gói "nối ray vào não" của bot HLM36 (game "Sặc Nước Online"). Bước 0 này CHỈ đọc và viết kế hoạch; Claude chính duyệt kế hoạch rồi mới nhắn bạn code. Khoảng 45 phút. Viết tiếng Việt có dấu.

## Bối cảnh
- Người dùng đã chốt bot phải "đi theo ray" trên các đường nâng cao; hai mô-đun mới `nao_pro/ray.py` (tìm đường) và `nao_pro/lai_ray.py` (lái) đã chạy thử NGOÀI não ở cây `/Users/duy/Toolbomber/.claude/worktrees/di-ray` (nhánh `di-ray`, commit `27ff8c1`; một agent khác đang sửa tiếp hai file đó và một agent khác đang soi code: bạn chỉ đọc bản `27ff8c1` bằng `git show`).
- Người dùng vừa trả lời (CHOT.md mục 3, dòng "NGƯỜI DÙNG TRẢ LỜI SLIDE GOM"): làm xong cả phần đi lẫn phần NỐI BOM trên ray rồi mới đánh lô 28; lô 28 chấm bằng % trên đường nâng cao + bảng món + hạ máy; dính 0, hết đường 0, nối không tụt.
- Bản thiết kế: `/Users/duy/Toolbomber/Bot_auto/tai_lieu/thiet_ke/di_theo_ray.md` (936 dòng; phần B7–B11 là đặc tả nối não; đã qua hai vòng soi, đang soi vòng 3). Người sửa thiết kế ước lượng: sửa khoảng 40 hàm, thêm khoảng 11, và đề xuất cắm ray ở lớp sân.
- NỀN để dựng: nhánh `bot-auto` (cây chính `/Users/duy/Toolbomber/Bot_auto` đang ở nhánh này; bàn tay nền 347 ca đạt). Tắt công tắc `nua_o.ray` phải ra y hệt nền.

## Đọc
`/Users/duy/Toolbomber/CLAUDE.md`; `Bot_auto/CHOT.md` mục 3 (khối ray) và mục 5; bản thiết kế (đọc hết phần B); `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi2.md` + `…_sua2.md`; `tai_lieu/ban_giao/ray_goi1b_ban_giao.md`; code nền: `nao_pro/nao_pro.py`, `nao_pro/cua_pro.py`, `nao_pro/vong_noi.py`, `nao_pro/vong_pro.py`, `nao_pro/nua_o.py`, `nao/viec.py`, `nao/cua.py`, `nao/duong.py`, `nao/choi.py`, `mon/di_dung.py`; bộ lọc: `nao_pro/kiem_pro.py` (cách viết ca bàn tay), `cham/kiem_nhanh.sh`, `cham/tom_kiem.py` (nay có SO NỀN qua biến `KQ_NEN`).

## Việc: viết `tai_lieu/thiet_ke/ke_hoach_noi_ray.md`
1. **Kiến trúc cắm**: chọn MỘT cách (ví dụ cắm ở lớp sân như thiết kế đề xuất, hoặc cách khác bạn thấy chắc hơn sau khi đọc code) và nói rõ vì sao; vẽ luồng một nhịp khi bật ray: ai gọi ai, dữ liệu gì, ai giữ trạng thái. Nêu chỗ nào thiết kế nói mà code nền không cho làm như vậy.
2. **Các bước dựng**, nhỏ nhất có thể, theo thứ tự; mỗi bước: file : hàm đổi / thêm (dòng ở nền), khoá con nào bật, ca bàn tay phải thêm (tên + ý), lệnh tự kiểm, điều kiện "xong", ước lượng dòng code và rủi ro. Bước đầu phải là bước an toàn nhất mà chạy được trọn vẹn (ví dụ: chỉ lái "đi tới đích" cho né / múa khi không có việc đặc biệt), bước cuối là nối hai quả.
3. **Giữ nguyên gì**: danh sách cửa an toàn / nhánh đặc biệt KHÔNG đụng ở bản đầu (lướt Đinh, món lệch, đẩy thùng, khoan, cứu nguy cũ làm lưới cuối...) và cách chúng giao / nhận quyền phím với ray.
4. **Ray phải có gì trước khi nối** (yêu cầu gửi cho người sửa `ray.py`): hàm, chữ ký, giờ tính cho phép khi bị hỏi nhiều lượt một nhịp, hành vi trên sân THỬ.
5. **Câu hỏi còn phải hỏi** Claude chính trước khi code (đánh số, mỗi câu kèm phương án bạn đề xuất).
6. **Cái gì cắt khỏi bản đầu** mà lô 28 vẫn có nghĩa (người dùng muốn xem: bot chạy trên đường, nối bom trên đường, không dính, nối không tụt).

## Ràng buộc
Không viết code não ở bước này (được viết script tạm để đọc / đếm). Không đụng game, không commit, không sửa file có sẵn. Không đọc file đang sửa dở ở cây `di-ray` (chỉ `git show 27ff8c1:…`). Lệnh nặng qua `do_dac/nang.sh`.

## Nộp
File kế hoạch (tối đa ~200 dòng, đủ để chính bạn code theo từng bước) và tin báo lại: kiến trúc chọn (3 dòng), số bước + ước lượng tổng, 5 rủi ro lớn nhất, các câu hỏi ở mục 5.
