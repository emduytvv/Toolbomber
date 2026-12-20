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

## Vòng 5
- Đối chiếu 060913 theo từng cặp mở và bỏ. Cả 9 bom vẫn phải chặn, 5 cùng hàng và 4 cùng cột. Bom (14,7) thuộc lượt P(9,7). Lượt P(8,4) → S(8,1) là cot:17 đã xong.
- Phát lại cot:24 lúc 06:10:49, P(7,10) → S(7,7), hai vị trí thân đều x=322,4 và y=301,0 px. Bom (8,12) cùng cột với ô lệch (8,7) nên vẫn bỏ dù xa.
- `do_dinh_luot.py` · `_bom_la` kiểm mỗi nhịp theo hàng/cột toàn vùng, một ô quanh cả hai vị trí và lịch có nguồn. Giữ chốt mở và lối rút noi. `doc_do_luot.py` hiện số bom xa bỏ qua, đếm theo ID trong lượt.
- `doc_lenh` cho --dot dùng rat_de (mặc định) hoặc cuc_kho, chặn thuong. --da nhận kế hoạch tay theo kiểu và số. Riêng 060913 trừ đúng một cot:17. Khuyên 1 máy Cực khó vì máy yếu tự chết sớm.
- Đặt `PY=~/SacNuocAutoClick/.venv/bin/python` và PID của HLM36. Chạy riêng từng đợt từ Bot_auto sau kiểm tra trước trận. Mẫu --da dưới đây dành cho phần dở đợt 1 ngày 21/12.
- Đợt 1 dùng `python3 do_dac/chay_roi.py do_dac/ban_ghi/do_nua_o_1e.log "$PY" -u do_dac/do_dinh_luot.py "$PID" 4 1 --dot 1 cuc_kho --da "do_dac/ban_ghi/20261221_*_luot.jsonl.gz"`
- Đợt 2 dùng `python3 do_dac/chay_roi.py do_dac/ban_ghi/do_nua_o_2.log "$PY" -u do_dac/do_dinh_luot.py "$PID" 4 1 --dot 2 cuc_kho`
- Đợt 3 dùng `python3 do_dac/chay_roi.py do_dac/ban_ghi/do_nua_o_3.log "$PY" -u do_dac/do_dinh_luot.py "$PID" 4 1 --dot 3 cuc_kho`
- Đạt --tu-thu 3.922/3.922, --kho đủ 41 + 19 + 44 lượt, kiem_ha_tang 84/84, --ban-tay 91/91. Máy từ chối hạ ưu tiên nice. Chỉ thử giả, chưa có bằng chứng tăng năng suất trên 060913.

## Vòng 6
- `do_dinh_luot.py` · `bo`, `_chuyen`, `_mo` đưa lượt bị bom, tia hoặc máy phá về cuối. Giữ tên, số lỗi và bậc. Ưu tiên kiểu khác mở được ngay, nhất là dat/datl. Thử giả cot:24 → datl → cot:24 đạt.
- `_vung_bom_la` dùng `tam_cua`, `tam_ne`, `phu_nho` và lịch nổ khi mở và giữa lượt. Xét tường, thùng, dây chuyền và hai vị trí thân. Tầm min(14, max(né, ước) + 1), thiếu ước dùng 14.
- `_ghi_nhieu` đếm bom bỏ qua theo ID. Cùng hàng/cột nhưng không chạm thì cảnh báo. Nếu dính, ghi NHIỄU, loại khỏi bảng và tổng dính trong `doc_do_luot.py`, khỏi `--da` và xét bậc. Lượt noi bị phá vẫn rút rồi bỏ.
- Phát 060913 từ đầu, lấy mẫu có đúng bom cách thời điểm bỏ tối đa 4,3 ms. Cả 9 đều có tầm né 14, ước 9, dùng 14. Bảng ghi bom → một ô trúng theo thứ tự bỏ.

| Lượt 1–3 | Lượt 4–6 | Lượt 7–9 |
|---|---|---|
| 1. (14,7) → (9,7) | 4. (9,11) → (9,6) | 7. (12,7) → (5,7) |
| 2. (8,12) → (8,7) | 5. (5,8) → (9,8) | 8. (10,12) → (10,6) |
| 3. (14,9) → (5,9) | 6. (3,9) → (3,6) | 9. (11,8) → (5,8) |

- **Vẫn bỏ 9, chạy tiếp 0.** Chưa đo năng suất thật sau xoay hàng. Đạt `--tu-thu` 3.979/3.979, `--kho` 41 + 19 + 44, hạ tầng 84/84, `--ban-tay` 91/91. Hệ thống từ chối hạ ưu tiên bằng nice.
<!-- DU -->
