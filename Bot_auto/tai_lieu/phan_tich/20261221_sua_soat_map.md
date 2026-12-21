# Soát bản đồ HLM36 · 21/12/2026

- `nao_pro/dieu_phong.py` · `gan` gắn phép soát vào `phong_dung` cho HLM36 cỡ 800, map tc15. Cả lúc mới tạo và sau XÁC NHẬN đều dùng cùng phép kiểm. Giữ cách chọn, đường 1200 và nick khác.
- `_map_800`, `xac_minh`, `kiem_anh`, `gac_phim` dùng phòng đã kiểm qua cổng. Mỗi F5 lấy phòng mới sau ảnh qua bộ ghi. Vẫn kiểm máy, cấp, mã phòng, chủ, khoá, người và bảng đã đóng.
- Ưu tiên `room.olabel = Thuyền Chiến 15` hoặc `room.omap = Patrit14` vì tên trên ảnh có thể đổi. Có cả hai thì phải đúng cả hai. `room.map` nếu có phải là `warship`. Nhóm này không đủ nhận TC15.
- Thiếu hoặc trống cả hai khoá riêng mới dùng điểm ảnh. Bộ nhớ báo khác thì ảnh không ghi đè. Không đọc được phòng thì chặn.
- `do_dac/phong_do.py` · `Dung800.chon/ten_dung/ck` lưu bước và điểm. `PhongDo.dung` ghi một dòng qua log cổng khi trả False, gồm điểm nếu bước đó có so mẫu.

## Ba ảnh 800×632 trong chan_doan_phong_20261221
Điểm cao nhất hai mẫu cũ (> 0,65) → mẫu bổ sung (≥ 0,95). Không hạ ngưỡng cũ.

| Ảnh | Cũ | Mới | Kết quả khi thiếu hai khoá |
|---|---:|---:|---|
| Làng ngẫu nhiên | 0,4780 | 0,5802 | Chọn lại |
| Bảng chọn | 0,4290 | 0,5119 | Chặn cả vì bảng mở |
| Leo hạng 9 | 0,6391 | 1,0000 | Đạt |

- `nao_pro/mau/ten_map_leo9_phong_800.png` cắt 72×18 tại (672,378) từ ảnh sau chọn. `mau/kiem_map/` giữ ba vùng tên 140×30. Ảnh đúng cũng là nguồn mẫu nên cần kiểm thêm trên phòng thật. Chưa rõ vì sao điểm đổi sau 16:18.
- `PY=~/SacNuocAutoClick/.venv/bin/python`. Trước sửa 4 ca mới sai. Sau sửa `do_dac/nang.sh "$PY" nao_pro/kiem_ha_tang.py` đạt 102/102. Thêm 11 ca gồm chọn giả đúng một lần, mâu thuẫn, F5 đổi map, bước lỗi và tương thích.
- `do_dac/nang.sh "$PY" -I -B nao_pro/kiem_xac_minh_map.py` đạt 2/2. `PYTHONPYCACHEPREFIX=/private/tmp/soatmap.WyeAccyq/cache "$PY" -m py_compile do_dac/phong_do.py nao_pro/dieu_phong.py nao_pro/kiem_ha_tang.py` đạt 3/3. Hệ thống từ chối hạ ưu tiên nice. Chỉ thử ngoại tuyến.
<!-- DU -->
