# Bước 2 · Gói B · sửa 1 (21/12/2026)

1. CuaPro.nho_ranh, ket_ranh và duyet_dat giữ hộp cũ. Chỉ xét nới khi bị bác liên tiếp tại ô đứng trong 1 px suốt 0,5 s hoặc duyệt riêng quả lệch. JSON chỉ thêm ket_px, ket_giay và nhip_max trong nua_o.
2. NaoPro._go_ranh không đổi hướng đã chọn. _giu_sau_ranh chỉ giữ quả qua thước, thử lại ô và đường sống khi đứng. Thử giữ 29 ms, thôi ở 30 ms, hết đường thì không giữ.
3. _lech_dau_nhip bỏ lối cũ trước khi dựng sân. _lech_cho, _huong_lech, _san_sang_lech xét thời gian tới góc, nhịp 12 ms, tốc và ô trống. Khi chờ góc luôn tính đủ. VongNoi._dat_vong bỏ gia hạn, về cửa thường ngay khi chưa chắc. nua_o.tia_trung xét cả góc (315 → 359 px²). loi_goc đi tới tâm cột chéo ở y thật.
4. CuaPro.do_bom và NaoPro._ghi_o_bom ghi pro_o_ngo theo hướng cuối. Giữ quyết định đặt cũ. Hai bản ghi có 10 và 6 sự kiện, đủ 16 dòng kết quả.
5. _bo_lech, _lech_bam, _ket_qua_bom và _lech_kq ghi vào, bỏ, lý do, ID, ô thật, giữ mấy nhịp, mất thú và khiên tự bật. Thử bỏ bom máy #4, nhận #5 của mình. Lệch 50 ms tính cùng, 50,01 ms thì không.

Ở 7aa5caf, cảnh 47 chỉ còn 83 ms mà thân cách vùng chờ hơn 30 px. Cảnh 77, 89, 140, 143 đứng được ở góc nhưng mất mục tiêu khi chờ. Không thấy lech_chua_yen trong 42 cảnh. Nay gần giờ thường, nếu chờ thêm 30 ms có thể mất mục tiêu thì bấm khi còn qua đủ cửa.

|Phép kiểm|Nền 9d87ee7|7aa5caf|Sửa 1|
|---|---|---|---|
|a. Bàn tay cũ + mới|—|99 + 0/5|99 + 5/5, mã 0|
|b. 060749 từ 62 / 104, hạt 1012|0 dính, 0 bí|dính 66,055 / bí 107,906 / bí 16,24|0 dính, 0 bí|
|c. 060749, 42 cảnh|0 dính, 0 bí, sát 20/28|1 dính, 1 bí, sát 17/26, 0 lệch|0 dính, 0 bí, sát 21/29, 1 lệch|
|c. Cả 187 cảnh|0 dính, 0 bí, sát 60/94|1 dính, 1 bí, sát 50/91|0 dính, 0 bí, sát 61/95, 6 lệch|
|d. 054445, giờ máy 178,9–186|0 Space|Space 179,097|bác 178,936 → Space 179,466 (+530 ms)|
|e. --xem 020846 / 022028|—|mã 0 / 0|mã 0 / 0|

|Cảnh|Gốc → con|Ô muốn → thật|Nổ cùng|Dính trong 1 s|
|---|---|---|---|---|
|232433 từ 35|1000001 → 1000003|7 → 7|Có, 0 ms|Không|
|060434 từ 77|154 → 1000002|39 → 39|Có, 0 ms|Không|
|060434 từ 128|1000001 → 1000003|104 → 104|Có, 0 ms|Không|
|232748 từ 83|162 → 1000001|78 → 78|Có, 0 ms|Không|
|232748 từ 134|251 → 1000006|177 → 177|Có, 0 ms|Không|
|060749 từ 77|155 → 1000002|168 → 168|Có, 0 ms|Không|

Cảnh 47 giữ hai cụm 315 và 299 ms. Tắt tha_lech, (x, y, hướng, Space) trùng nền ở 62 và 104 (603 nhịp mỗi cảnh) và hạt 1012 (7.229 nhịp). Hai ca kẹt cũ có mẫu trước đó 3,19 s. Ca lệch xuống đã tự chọn lên, chỉ ghi nhận hướng.
PY=~/SacNuocAutoClick/.venv/bin/python, D=/private/tmp/hlm36b.4WMF0S. Tiền tố `do_dac/nang.sh "$PY"`, chạy lần lượt.
- a. `nao_pro/kiem_pro.py --ban-tay`. Ghép ca mới với 7aa5caf bằng `-I "$D/ca_cu_hlm.py"`. Thử sự kiện và trễ bằng `-I "$D/do_su_kien_hlm.py"` và `-I "$D/do_tre_hlm.py"`.
- b–c. `-I "$D/do_hlm.py" all` gọi Canh.chay từ 20, bước 3, dài 5. Đặt TRAN lần lượt 232433, 060434, 232748, 060749. NAO_CU trỏ bản xuất git để so. Dùng `hat seedonly` cho diễn tập 60 s, 15 µs. Tắt bằng `DOI='{"nua_o.tha_lech":false}'` và chạy `hat 62 104`.
- Đặt DAI=7, thay all bằng các giây đầu cảnh trong bảng để kiểm trôi và hoàn tất 3 kết quả bị cắt ở giây thứ 5. Cả 6 trùng 603 nhịp đầu. Không cộng lượt chạy thêm vào 187.
- d. `-I /private/tmp/claude-501/s/756992140192/scratchpad/buoc2_goi_b/phat_lai_ket.py "$PWD" do_dac/ban_ghi/20261221_054445_luot.jsonl.gz 178.9 186 --nhip`.
- e. `nao_pro/vong_pro.py --xem do_dac/ban_ghi/20261221_${i}_pro.jsonl.gz` với i lần lượt 020846, 022028. Bản cũ dùng `-I "$D/xem_cu_hlm.py" --xem FILE`.
p99 400 nhịp cuối là 5,18 / 5,47 → 5,99 / 5,78 ms. Đo toàn trận bằng lệnh d, thay file và bỏ mốc giờ, p99 là 7,239 / 6,919 → 7,222 / 6,943 ms (9.258 / 7.811 nhịp).

Phòng giả chốt ô ngay lúc Space. Đo lại (x, y+4) ở 5 mẫu tới +33,2 ms, cả 6 vẫn đúng ô, đi tối đa 5,36 px. Còn 319–422 ms ở mẫu quyết định. Não trừ số lớn hơn giữa 12 ms và trễ đã đo + 6 ms, đòi còn 290 ms. Chưa đo trôi thật hay độ trễ bất thường sau quyết định.
Vòng chơi bỏ mẫu xong. pro_tha_lech mang chua_ro tới khi có kq cùng t_mau. t_gui lấy từ DieuKhienV.space, t_sau_gui từ lịch nhả. Mốc gửi chính xác nằm ở dòng phím [49,1] giữa hai mốc. Chưa chạy game hay bộ lọc chung.
<!-- DU -->
