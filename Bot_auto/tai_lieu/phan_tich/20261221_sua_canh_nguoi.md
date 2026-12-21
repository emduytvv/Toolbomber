# Canh người khi xem HLM36 · 21/12/2026

- `nao_pro/dieu_phong.py` · `CanhNguoi.kiem` mặc định cho xem, không khoá, không ghi cờ nhường, không dừng canh. Khi không đọc được cửa sổ thì giữ trạng thái trước.
- `__init__` và `kiem` dùng chung khoá khi đọc. Chỉ cha ghi một dòng khi game lên trước hoặc hết ở trước. Đặt `KHOA_KHI_GAME_TRUOC = True` để phục hồi cả hai chốt cũ.
- Cập nhật chú thích `an_toan.py` và bàn giao `hlm36.md`. Giữ các chốt phòng, cờ nhường đã có, mã 7/10/11 và cách gửi phím, chuột.
- `VongPro.xu_ly` gọi `VongChoi.xu_ly`, mỗi nhịp gọi `_phim_la` độc lập với CanhNguoi. Hướng (0, 0) xoá bộ đếm lệch. Khi bot giữ hướng, mất quá 60 ms thì thử nhấn lại nếu cách lần thử trước hơn 120 ms.
- Hướng khác quá 1 s thì bot nhả hết. Sau 0,4 s nếu game vẫn nhận hướng, `DungLai` dẫn tới nhường quyền qua `choi_lo.mot`.
- Lô gọi `choi.mot_tran` với `nd=None`, không chạy nhánh dừng theo cửa sổ của vòng cũ. Không cần sửa `vong_pro.py`.

## Một giây cuối trước khi bản ghi dừng
- Lô 17 trận 4, 160747, khoá 16:10:17. Có 1/71 mẫu (0, 0) tại giây 146,381, sau khi nhả Xuống 38,28 ms. Không có mẫu mất hướng lúc còn giữ.
- Lô 17b, 161828, khoá 16:20:16. Gzip sai CRC. Phần đầu 10.771.322 byte giải nén khớp độ dài và CRC ở đuôi. Có 0/81 mẫu (0, 0) đến giây 104,242, hướng cuối (1, 0).
- Nếu tính cả 8 dòng thừa chưa xác thực (6.555 byte) thì 0/84 mẫu, đến giây 104,292, hướng cuối (-1, 0). Chỉ đọc trong RAM. Cả hai trận có 0 lần `pro_phim_lai` và 0 lần `pro_phim_thu`.
- Không biết chính xác lúc click hay thời gian mất phím thật. Ca giả chưa nhấn lại ở 50 ms, nhấn lại ở 70 ms. Phím thật ngắn, cùng hướng hoặc phím món có thể tác động trước khi bot phát hiện. Chỉ xem, tránh gõ.

## Kiểm ngoại tuyến
- Đổi `test_game_truoc` vì xem từ đầu vẫn phải dựng và dọn. `test_do_nhuong` đổi lý do cờ giả sang giữ hướng, vẫn đòi mã 7 và không dọn.
- Thêm 7 ca trong `kiem_ha_tang.py` · xem giữa lô 6 trận, đổi tiêu điểm xen lần đọc lỗi, con không ghi trùng, bật chốt cũ với game trước và với cửa sổ không rõ, mất hướng, giữ hướng lạ.
- Trước sửa 83/91 (6 ca bị chặn, 2 ca thiếu công tắc). Sau sửa 91/91 với `PY=~/SacNuocAutoClick/.venv/bin/python` và `do_dac/nang.sh "$PY" nao_pro/kiem_ha_tang.py`.
- Đạt 3/3 với `PYTHONPYCACHEPREFIX=/private/tmp/canhhlm.pkpaRWes/cache do_dac/nang.sh "$PY" -m py_compile nao_pro/dieu_phong.py nao_pro/an_toan.py nao_pro/kiem_ha_tang.py`. Không ghi được cache mặc định. Hệ thống từ chối hạ ưu tiên nice.
<!-- DU -->
