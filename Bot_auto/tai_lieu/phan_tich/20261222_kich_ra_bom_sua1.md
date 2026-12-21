# Lô 20 · Space kích Bóng điều khiển ra bom thường

## Đếm trước sửa
Đọc 76/78 tệp `do_dac/ban_ghi/2026122*_pro.jsonl.gz`. Bỏ 20261220_154443 (thiếu đuôi) và 20261221_161828 (gzip hỏng).
Ghép `pro_mon` kíp với phím xuống Space thật. Đo từ phím đặt và mẫu đầu có byte 0x5c của kíp. Bom mình có kiểu khác rỗng trong phòng máy. Đếm ID thường mới trước Space kế, kiểm ô gần chân. Suất = sức chứa trừ số bóng mình còn hiện, kể cả kíp.
Có 10/237 lần sinh bom thường gần chân. Lần đầu 9/222, bấm lại 1/15. Cả 10 đang chạy (10/234 chạy, 0/3 đứng), còn suất (10/233, hết suất 0/4). Cùng ô kíp 3/19, khác ô 7/218. Giờ trận xấp xỉ. Các khoảng tính bằng ms.

|Ngày_giờ · giây|ID kíp → thường|Hiện → kích|Đặt → kích|Ô kíp / chân (y+4) / bom|Suất còn|Kích → bom|
|---|---|---:|---:|---|---:|---:|
|20_160507 · 31,12|65 → 66|7,4|57,1|12 / 12 / 11|6|58,3|
|20_161802 · 51,42|117 → 118|7,3|76,4|176 / 176 / 177|4|71,3|
|20_163130 · 18,80|42 → 43|4,1|84,5|12 / 12 / 27|2|99,3|
|20_164629 · 30,61|85 → 86|8,5|77,0|137 / 136 / 136|3|53,4|
|21_120257 · 36,54|94 → 95|6,2|87,0|156 / 171 / 171|7|49,0|
|21_134422 · 35,57|70 → 71|72,6|138,0|69 / 70 / 70|4|61,5|
|21_171132 · 37,32|82 → 83|73,9|129,6|113 / 114 / 114|4|58,6|
|21_171132 · 37,68 (lại)|82 → 84|432,6|488,3|113 / 100 / 100|3|60,0|
|21_194922 · 69,27|140 → 141|77,4|132,4|117 / 116 / 131|5|56,6|
|22_013149 · 29,76|87 → 88|167,8|231,1|62 / 46 / 46|2|65,4|

9 lần kíp vẫn nằm khi bom thường hiện. Riêng #82 mất 26,6 ms sau lần hai, trước khi #84 hiện. Chưa thể kết luận Space đó có kích kíp hay kíp nổ lây.
Kích đầu dưới 120 ms từ đặt có 5/34, từ 120 ms có 4/188. Từ hiện dưới 10 ms có 5/29, 10–<100 ms có 3/68, từ 100 ms có 1/125. Bấm sớm có rủi ro cao hơn. Khác ô không phải điều kiện cần hay đủ. Mẫu đứng và hết suất quá ít.
Từ khi kíp hiện tới Space, nếu giờ gói server gần nhất chưa đổi thì 5/32, đã đổi vẫn có 5/205. Cả 237 lần đều thấy `bong_cho` rỗng. Không có xác nhận riêng từ máy chủ. Tin cao về thứ tự ID và phím, chưa rõ nguyên nhân phía máy chủ. Không đủ căn cứ thêm chốt chờ.

## Phần sửa so với b0b6c33
- `nao_pro/cua_pro.py` · `_san_thu_kich`, `duyet_no`, `_duyet_no_san`, `duyet_kich_lech`. Thử lịch kích, rồi lịch bom thường dưới chân (x, y+4) và các ô có thể rơi khi còn trôi. 4/10 quả sang ô kề. Tính nổ lây riêng, gộp các khoảng tia để kiểm còn lối chung cho tới khi biết kết quả. Dùng lại cửa đi, cửa đứng và biên cũ. `san_no` tách phép tính `_het_tia` dùng chung. `da_bam_space` chỉ đổi chú thích.
- `nao_pro/mon_danh.py` · `nhip`, `_kich_lech`. Kích thường, lệch và bấm lại đều phải qua cửa. Bỏ ngoại lệ kích bất chấp cửa khi còn khiên. Sân thử vẫn tính thời hạn khiên.
- `xoa`, `_theo_kich`, `gio_gui`, `doc`, `_nhan_bom_kich`. Nhớ ID có sẵn, ô chân và giờ gửi nếu đọc được. Trước khi dựng lịch, đối chiếu ID thường mới của mình gần chân. Khi khớp thì bỏ dự báo kích của kíp còn nằm, giữ nguy cơ nổ lây, thôi đứng lệch, nhận ô thật và ghi `pro_kich_ra_bom` một lần. Bom hiện trễ dùng giờ bấm theo luật cũ.
- `nao_pro/kiem_pro.py` · Chỉ thêm `kiem_kich_ra_bom` và gọi trong bàn tay. Không đổi ngoài đề. Giữ mốc 120 ms, thông số, cách đặt, P, tìm đường, làn và nối.

## Tự kiểm
Từ `Bot_auto`, `P=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlmspace.IB3WaOgD`.
- `do_dac/nang.sh "$P" -I "$D/dem_hlm_kip.py"` cho bảng trên. Đủ 237/237 phím kích khớp sự kiện. Đã đối chiếu ngược mọi Space khi kíp mình còn hiện.
- `do_dac/nang.sh "$P" -I "$D/nen_hlm_kip.py"` nạp hai tệp não từ b0b6c33. `do_dac/nang.sh "$P" -I "$D/kiem_hlm_kip.py"` dùng bản sửa. Ba ca mới 0/3 → 3/3. Ca 013149 cố định lần Space trước ở 29,39. Ca hàng dưới thử cả khiên và đứng lệch. Ca nhận ID có bom máy chen trước.
- `do_dac/nang.sh "$P" nao_pro/kiem_pro.py --ban-tay` từ 213 đạt, 0 sai theo đề → 216 đạt, 0 sai, mã 0. `git diff --check b0b6c33 -- nao_pro` sạch.
- `F=do_dac/ban_ghi/20261222_013149_pro.jsonl.gz`. `do_dac/nang.sh "$P" -I "$D/nen_hlm_kip.py" --xem "$F"` → `do_dac/nang.sh "$P" nao_pro/vong_pro.py --xem "$F"`. Mã 0 → 0, p50/p99 3,28/6,23 → 3,47/5,84 ms. Máy có chạy kiểm khác. Chỉ kiểm không văng ở đây vì luồng `--xem` không ghép lại byte kíp cho `MonDanh.doc`.
- `do_dac/nang.sh "$P" -I "$D/doichieu_hlm_kip.py"` dựng mẫu sát phím, giữ hướng đang chạy, thử cửa thường với dư 0,12 s. Ô thật nằm trong tập thử 10/10. Chỉ xét kích cho 10/10. Cửa mới cho 7/10, bác 160507, 194922 và 013149. Ép lại 10 lần bấm lịch sử trong bộ nhớ để kiểm riêng phần nhận. Đúng cả 10 ID và ô ngay mẫu đầu.
- `do_dac/nang.sh "$P" -I "$D/nhan_hlm_kip.py"` khôi phục byte kíp, ghép theo giờ gửi thay vì thứ tự dòng. Thử phần nhận trên 237 lần kích thật. Ghi đúng 10/10 cặp ID và ô, không ghi nhầm ở 227 lần còn lại.
- 013149 tại (65,5 / 152,1), kích thì trú ở 46, ra bom thì cần chạy qua 61. Không có lối chung nên hoãn Space. Mẫu (55,1 / 140) khi #88 hiện, giữ lịch kích cũ thì 0 ô sạch. Bỏ lịch sai thì có lối 61 → 76 → 75 → 90 dư 0,79 s.

## Còn lo
Chưa biết lý do game đổi tác dụng Space. Đòi lối chung có thể hoãn cả cú kích thành công. Khi nhiều ID cùng khớp hoặc trùng lệnh đặt thường cùng ô, não bỏ ghi sự kiện. Tất cả bóng thật vẫn vào lịch của bàn.
Đã làm đủ 5 việc. Việc 3 không thêm chờ vì chưa có ngưỡng đáng tin. Chưa kiểm trận thật, bàn cảnh, diễn tập, trễ hay bộ lọc chung theo phân công.
<!-- DU -->
