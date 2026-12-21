# Space kích ra bom thường · sửa vòng 2

Phạm vi #3, #4, #5, #6 của báo cáo soi. Giữ mốc 120 ms. Không ép hướng theo lối chung (#2 để sau). Không khôi phục kích bất chấp cửa khi còn khiên.

## Phép so
Dùng 6 vết 191851, 192205, 192520, 012645, 012959, 013149. Cố định phần đi ở e403f2a để tách phần đang sửa song song. Đo riêng cửa sát phím và quyết định trên vị trí thật.

## Sửa so với e403f2a
- #3 · `nao_pro/cua_pro.py` · `_san_thu_kich` bỏ hẳn sân gộp. Thử riêng kíp nổ và từng ô có thể sinh bom thường. Giữ ô chân (x, y+4), quãng trôi, ô phụ, nổ lây và biên cũ. Cả kích thường, lệch, bấm lại đều qua cửa.
- #4 · `nao_pro/mon_danh.py` · `xoa`, `_theo_kich`, `gio_gui` nhớ từng lần bấm đang chờ. `_nhan_bom_kich` kiểm hai chiều trước khi cửa ghép lệnh thường. Một ID thường mới của mình chỉ được khớp một lần kích, không tranh với lệnh thường cùng ô hay ô kề. Mơ hồ thì giữ dự báo kích lẫn bom thật và ghi `pro_kich_mo_ho` theo lần bấm. Không ghép lại ở mẫu sau. `_xac_nhan_bom_kich` không xoá dự báo lần sau khi nhận bom trễ của lần trước.
- #5 · `cua_pro.py` · `xoa_mon`, `moi_nhip`, `_san_mot_kha_nang`, `san_no`. Dùng lại sân thử cùng lịch và cùng ô rơi trong nhịp. Xoá bộ nhớ đầu nhịp, vẫn thử lại đường theo vị trí và hướng.
- #6 · `nao_pro/kiem_pro.py` chỉ trong `kiem_kich_ra_bom`. Bổ sung nhánh nhận #88 và kiểm thoát tới 90 nếu bấm ở 46. Đổi tên ca cho đúng hai kết quả được phép. Thêm bàn kíp 79 và năm ca tranh ID, gồm cả bấm lại trùng ô và khác ô.
- Không đổi thông số, cách đi, P, chỗ đặt hay nối bom. Các thay đổi ngoài hàm trên trong `kiem_pro.py` thuộc phần làm song song.

## 18 kíp · ms từ đặt tới nhịp quyết định kích
Giờ đặt suy từ Space thật trừ `dat_kich` như phiên soi. Dấu — là chưa bấm khi ID mất trên đường cũ. Hai số cùng dòng là kích đầu và bấm lại.

|Trận|ID|b0b6c33|e403f2a|Vòng 2|
|---|---:|---:|---:|---:|
|191851|22|127|—|161|
|191851|93|157|—|157|
|191851|114|176|176|176|
|192205|9|155|155|155|
|192205|31|129|129|129|
|192205|82|170|—|170|
|192520|69|126|126|126|
|192520|118|166|166|166|
|192520|138|153|189|153|
|012645|98|148|148|148|
|012645|105|121|169|121|
|012645|133|162|—|162|
|012959|23|465|465|465|
|012959|46|176|176|176|
|012959|80|168|—|168|
|013149|22|140|—|140|
|013149|67|210|—|210|
|013149|87|215 / 1031|—|215 / —|

- Quyết định lần đầu so với nền. Vòng 1 đúng nhịp 8, chậm 2 (36 và 48 ms), chưa kích 8. Vòng 2 đúng nhịp 17, chậm 1 (34 ms), chưa kích 0.
- Cửa tại mẫu sát 19 phím thật cho ngay 19 → 8 → 17. Vòng 1 mở lại sau 35 và 49 ms, 9 phím chưa mở. Vòng 2 ở 191851 giây 13,774 nếu ra bom ô 61 chỉ dư 101,5 ms, thiếu biên 120 ms. Mở lại sau 33 ms. Lần hai của #87 giây 30,583 không mở lại vì ô 75 và 90 đều bí nếu ra bom.
- 013149 giây 29,758 cho kích. Sau 65,4 ms nhận đúng #88 ở 46, bỏ dự báo kích #87. Kíp vẫn có thể nổ lây sau 1,281 s. Thoát 61 → 76 → 75 → 90 dư 0,79 s.

## Thời gian trên 476 nhịp thấy kíp
Đo xen kẽ ba bản, đổi thứ tự theo nhịp. Đồng hồ logic cố định. Đo thời gian thật bằng `perf_counter_ns`. Cột cuối chỉ tính lúc gọi cửa kích.

|Bản|p50 quyết định (ms)|p99 (ms)|Số nhịp >12 ms|Lượt xét kích|p99 cửa (ms)|
|---|---:|---:|---:|---:|---:|
|b0b6c33|3,541|7,849|0|131|3,060|
|e403f2a|4,927|13,843|21|269|9,113|
|Vòng 2|3,556|11,510|4|147|7,699|

Lượt đo từng cặp cùng cách của soi cũng giảm. Nền 3,444/7,639 so vòng 1 4,722/12,836. Nền 3,571/8,289 so vòng 2 3,552/11,900. p99 còn cao hơn nền do vẫn phải thử thêm bom thường.

## Lệnh và kết quả
Từ `Bot_auto`, đặt `P=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlm_kich2.HBUgsiOR`, `T=(191851 192205 192520 012645 012959 013149)`.
- `do_dac/nang.sh "$P" -I "$D/ba476_hlm.py" v2 "${T[@]}"` cho bảng ba bản. Đo cặp bằng `tinh476_hlm.py`, cửa sát phím bằng `cua19_hlm.py`, mỗi lệnh lần lượt dùng v1 và v2. Hai script theo `p993xkip.py` và `hdxkipin.py` của phiên soi. Khôi phục byte 0x5c.
- `do_dac/nang.sh "$P" -I "$D/vet2_hlm.py" v2 "${T[@]}"` nạp cả lệnh đặt thường thật, chỉ khớp #88. `do_dac/nang.sh "$P" -I "$D/lap_san_hlm.py"` dựng 2 sân, hỏi lặp thêm 0, đổi ô thêm 1, nhịp mới dựng lại 2.
- `do_dac/nang.sh "$P" -I "$D/tay2_hlm.py" v2 kiem_kich_ra_bom kiem_kip kiem_goi_c` trên cây làm việc đạt 9/9, 1/1 và 18/18. Sáu ca mới đều sai khi nạp lại cửa và món e403f2a bằng `v1 kiem_kich_ra_bom`.
- `do_dac/nang.sh "$P" nao_pro/kiem_pro.py --ban-tay` toàn cây lúc kiểm đạt 236, sai 0, mã 0. Có cả ca đang làm song song. `git diff --check` sạch trên ba tệp đã sửa.
- `do_dac/nang.sh "$P" nao_pro/vong_pro.py --xem do_dac/ban_ghi/20261222_013149_pro.jsonl.gz` không văng, mã 0. p50/p99 toàn trận 3,45/6,27 ms. Dùng lệnh này để kiểm không văng, dùng script khôi phục byte kíp để đo hành vi.

## Điều còn lo
Vết cũ dừng khi kíp mất. Chưa biết khi nào #87 sẽ được kích lại nếu đi tiếp. #2 giữ hướng qua ranh chưa làm theo phân công. Không tự chấm bàn cảnh, trận thật hay chạy bộ lọc chung.
<!-- DU -->
