# Vòng 4 · Công cụ đo nửa ô

## Chẩn đoán 054445 trên bản 0e130b3
- Từ giây 40, cả 4.330 mẫu trong trận đều ở ô (10,6), hình và vị trí báo về cùng (420,0 px, 246,2 px). Lệch ngang 0 px, lệch lên 13,8 px, tốc 10.
- `qd` cuối ở giây 33,301 ghi `farm`, đích 100 là chính ô đứng, đường [100], hướng trái, mức 0, bác đặt vì `sat_ranh`. Game nhận trái, ô (9,6) có thùng. Không có lệnh kéo xuống tâm làn.
- `cot` chặn khi lệch quá 13 px. Có 26 sự kiện chờ lệch làn và 0 lượt mở. Chưa có dấu hiệu công cụ giữ nhầm quyền.
- Đủ đường cho `cot` lên (10,3), có (11,3) và (11,4) trống. Khối (10–11, 6–7) trống cho cả `dat` và `datl`.

## Sửa trong do_dac/do_dinh_luot.py
- `_mo`, `_kiem_mo`, `_ngay_lan` và `_kiem_can` cho tự căn sau CHO_CAN_LAN = 1 s đứng yên nếu chỉ lệch làn. Chỉ nhận quyền khi có mẫu túi mới. Kiểm lại hai vị trí trước khi đo.
- Căn trong hạn 9 s của lượt. Vẫn kiểm nguy cơ mỗi nhịp. Bom lạ, tia, máy tới, dính, mất khiên và quá hạn đều trả quyền ngay trong thử giả.
- `_duong`, `_mo` và `_day_len` thử kiểu khác sau CHO_DIA_HINH = 6 s thiếu đường. Ưu tiên lượt mở ngay. Giữ lượt cũ, tên phép, số lần hỏng và điều kiện bậc. Bom hoặc bẫy chặn tạm không tính là thiếu đường.
- `tom_tat` và `VongDo` in một dòng khi đóng điều khiển mỗi trận. Bỏ gồm cả lượt dở. Ba lý do chờ tính theo sự kiện, có gộp lặp trong 5 s. Cập nhật `--kho` và hlm36.md mục 14.

## Kiểm ngoại tuyến
- Dựng lại lưới và tư thế thật, bản cũ mở 0 lượt trong 20 s giả. Bản mới mở `cot:17` sau 1,008 s nếu có túi mới mỗi nhịp.
- Giả giữ trái và đọc túi cách hơn 0,3 s như lúc ghi. Mở ở 1,208 s, Space ở 1,458 s khi cả hai vị trí lệch tâm 0,075 px, xong ở 5,483 s, dính 0.
- `--tu-thu` đạt 3.891/3.891. `--kho` đủ 41 + 19 + 44 lượt. `kiem_ha_tang.py` đạt 84/84. `kiem_pro.py --ban-tay` đạt 91/91. Máy từ chối hạ ưu tiên nice, các lệnh qua nang.sh vẫn hoàn tất.
- Chưa chạy thật bản sửa. Chưa biết năng suất thực tế. Hai trận 054240 và 054335 kết thúc sớm vẫn giới hạn thời gian đo. Không đổi não, ngưỡng an toàn, số máy hay cấp mặc định.
<!-- DU -->
