# HLM36 · Bước 0, vòng sửa 3/3 · 21/12/2026
So não 53fd1f3 → cây làm việc. Chỉ kiểm ngoại tuyến. Tôi không sửa hạ tầng 0bb6fc5 hay các thay đổi đồng thời trong dieu_phong.py, kiem_ha_tang.py và cham/.

## Phần sửa trong nao_pro
- **1 · P0 đã sửa.** `nao_pro.py` · `_nhip_tha`, `_lay_mon` ghi chuyển mạng ngay, trễ thì tính đủ. `_dat`, `_nhan_vong` chặn thả nối và nhận vòng. Giữ lịch theo giờ bấm và đòn đã tiêu món.
- **3 · Phi tiêu đã sửa.** `nao_pro.py` · `_chon`, `_xac_nhan_ra` chỉ nhận ô trú ngoài vùng. Kiểm lại sau `_thu_loi` và `_rut_chac`. Hết lối thì `quyet` gọi `_cuu_nguy`, bỏ giữ mặt. `_dat` chặn thả cả khi còn khiên.
   `mon_danh.py` · `trong_vung` xét tâm, ô trúng thân và tổng diện tích giao. `_nem`, `loi_nem` kiểm ô trú. `xoa`, `_cho_nem` quản lý nghỉ theo ô đứng và ID trước khi chọn hướng.
   `thong_so_pro.json` chỉ thêm `mon.nghi_ru_nem=0.6` và lời giải thích. Giữ `mon.du_nem=0.0`. Không sửa `cua_pro.py`.
- **2 · Nhớ khoá đã sửa.** `nao_pro.py` · `_nhan_vong`, `_rut_chac`, `_giu_khoa`, `_dau_khoa` nhớ ô và ID. Chỉ so ô gốc, đường cũ, dãy, lối ra và chỗ trú. Giữ nguyên `_khoa_that` và `_khoa_o`.
   `_ke_hoach`, `_loc_khoa` lấy đủ danh sách xếp hạng, lọc rồi cắt ba. `cam_goc` giữ tâm và hạn cũ. Riêng kế hoạch dựng cũ truyền ID thay ô vẫn đọc được khoá qua thuộc tính này ngoài lúc tìm vòng.
   `kiem_pro.py` chỉ thêm `kiem_v3` và lời gọi. Giữ nguyên mọi ca cũ, kể cả `pro_mang`. Không đổi ngoài ba mục, không commit.

## Kiểm trước → sau
Chạy lần lượt từ Bot_auto. `P=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlm36v3.Jp5mq1`. Mỗi lệnh Python dưới đây có tiền tố `do_dac/nang.sh "$P"`. Script tạm tự kiểm, chưa thẩm định. `$tag` lần lượt là `cu` và `moi`.
- `nao_pro/kiem_pro.py --ban-tay` · gốc 70/71 (sai pro_mang) → lần 1, 2, 3 đều 91/91, mã thoát 0. Tám ca vòng 2 đều đạt trước và sau.
- `-I "$D/do_v3.py" $tag tay` · ca mới 3/20 → 20/20. Chỉ ca mới cố định ngân sách khi vào _dat.
- P0 trễ 500 ms sau 0 và 5 ms tính, số lần ghi đúng nhịp lần lượt 1 → 1 và 0 → 1. Trễ 160 ms sau 3 ms, giây 13,26, Space và pro_vong_tha đều 1 → 0. Ghi pro_mang 0 → 1.
- Phi tiêu đổi về 97 sau thử lối và rút chắc → chọn lại ô sạch. Hết ô ngoài vùng, từ múa → cứu nguy có khiên. Tâm 97 thân chạm 112, thả → chặn. Bác 99 từ 97, bỏ cả 52 → vẫn rủ 52, sau 601 ms lại rủ 99.
- A bắt máy lần đầu 1 → 1. Giữ vòng 124 lệch 80 ms với 52 từ 0/15 → 15/15. Đôn hạng tư 0 → 1. Cấm T+80 ms còn 0,5 s giữ được ứng viên T+160 ms trong diện cấm 0 → 1.
- Đổi ô 0 từ quên → nhớ. Đổi 98 vẫn xét lại. Bỏ 52 còn 151 muộn 80 ms hoặc thay ID ở 52 đều từ nhớ nhầm → quên.
- `-I "$D/mau_v3.py" $tag phim` · 160507 giây 145,3–148,5, 262 nhịp. Huỷ gốc 164 đúng 1 → 1 lần, cùng giây 145,81.
- `-I "$D/loc_v3.py" $tag` · mẫu cuối trước hoặc đúng pro_mon trên 12 trận. Cửa duyệt 17/26 → 17/26. Với giu=0 và dư 0/40/120 ms, cả hai duyệt 26/24/5, lệch 0/78.

## Phi tiêu ở các mẫu sát tia
Kết quả dưới đây giống nhau trước và sau. Dựng lại cửa ném, chưa mô phỏng máy chủ. Hai mẫu 161448 giây 77,451 đều bác #150, trôi gặp nguy ở +64,6 ms.
164315 ném xuống #139 ô 191, nổ sớm +142 ms. Ba mẫu theo thứ tự giờ máy 61,38757 / 61,39431 / 61,40386.
- 56,905 bác vì không có ô trú. Hai mẫu 56,913 duyệt qua 160 tới 145, dư 15,66 và 22,71 ms.
- Lệch x −4 px duyệt 3/3, +4 px duyệt 0/3. Lệch y −4 px duyệt 1/3, +4 px duyệt 3/3.
- Tăng riêng dự đoán trôi phím từ 12 lên 20,3 / 28,6 / 36,9 ms đều duyệt 3/3. Vị trí trôi gần tâm hàng dưới hơn nhưng giờ bắt đầu tìm vẫn là +50 ms.
- `-I "$D/mau_v3.py" $tag giu` · giả lập lệnh rẽ muộn bằng cách kéo dài giữ mặt thêm 8,3 / 16,6 / 24,9 ms thì duyệt 2/3, 0/3, 0/3.

**Còn lo** ở 57,139, giao tia 161 theo x2,y2 là 397,5 px², vượt 316. Hình chỉ 21 px², không khiên, không nhốt. Dư mỏng vẫn có thể mất khi trễ phím.

## Sáu trận và thời gian tính
Thứ tự 160507, 161135, 161802, 163130, 163707, 164315. `FILE=do_dac/ban_ghi/20261220_${t}_pro.jsonl.gz` với t là giờ trận.
- `nao_pro/vong_pro.py --xem "$FILE"` · chạy hết 6/6 → 6/6, không văng. Đếm pro_rut_chac có huy bằng `grep -hE "^pro_rut_chac .*'huy': '" "$D"/${tag}16*.log | wc -l` được 111 → 113. Đòn vòng có cờ cu đều 0. Phát lại từ vị trí cũ không đo được số khoá thật bị sót.
- p99 mặc định chỉ lấy 400 nhịp cuối mỗi trận (ms). 5,94 → 6,12 | 5,47 → 6,62 | 6,37 → 6,23 | 6,65 → 6,89 | 4,91 → 4,88 | 4,56 → 4,57. Đuôi 161135 tăng 21,0%.
- `-I "$D/do_v3.py" $tag do_dac/ban_ghi/20261220_{160507,161135,161802,163130,163707,164315}_pro.jsonl.gz` gọi cùng hàm xem, giữ đủ thời gian từng nhịp thay vì cắt đuôi. Hạt 36. Sandbox báo không đặt được nice, hai bên vẫn chạy qua nang.sh.
- p99 toàn từng trận (ms) lần lượt 7,23 → 7,28 | 7,04 → 6,95 | 6,38 → 6,49 | 6,83 → 6,71 | 6,97 → 6,93 | 6,57 → 6,56. Tăng cao nhất 1,7%.
- **84.525 nhịp mỗi bản.** p50 gộp 3,030 → 3,014 ms. p99 gộp 6,875 → 6,858 ms (−0,24%). Đạt giới hạn tăng 10% khi đo đủ nhịp.
<!-- DU -->
