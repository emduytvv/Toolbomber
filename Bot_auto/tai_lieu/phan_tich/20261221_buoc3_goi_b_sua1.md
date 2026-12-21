# HLM36 · Sửa 3B lần 1
Giữ phần 3B đang có. Nền so sánh là edcf153.
1. `mon_danh.py` · `hut_chac` đọc cờ trực tiếp, không lưu sổ Kim trước khi cập nhật.
2. `lap_don.py` · `giu` xét cụm ngay lúc này để thấy cả quả còn 125 ms.
Tại mốc vừa sửa 1–2, tắt năm công tắc. So toàn bộ QuyetDinh và danh sách món từng nhịp với edcf153. Khác 0/14.234 (170501), 0/14.283 (170815), 0/14.704 (171132).
3. `cua_pro.py` · `_doi_chieu` ưu tiên đúng ô, rồi khớp một lệnh với một ID mới của mình ở ô kề. `duyet_dat, duyet_don` dựng lịch riêng từng ô có thể rơi. `nao_pro.py` · `_duyet_sau` kiểm lại cửa sau thả cho từng lịch.
4. `nao_pro.py` · `_rut_chac` nhớ dãy ô đến ô sạch đầu tiên. Dựng lại đường mỗi nhịp, bỏ ngay nếu bị chặn hoặc không đủ dư. Đảo hướng khi dư đủ một nhịp cộng trễ. `xoa` đặt lại bộ nhớ, `quyet` không đi nhịp nhẹ khi còn rút.
5. `tinh_trung.py` · `_du, _du_doan` chia đoạn tại mép ô và lúc tia bật/tắt. Cộng diện tích thân trên hợp ô đang sáng. Hai ca 97→98→99 (200 px/s) với tia khác tới 98 lúc 90/300 ms đổi từ +25 ms/hết lối sang −184,67/+25,33 ms.
6. `mon_danh.py` · `_kq_mo, _tia_don, _kq_nhip, hut_chac` yêu cầu tâm mới. Tách tia theo hướng, giờ và nguồn. Chỉ nhận `thoat` khi đủ bằng chứng hụt. Còn khiên, còn chạm, thiếu tâm hoặc tranh nguồn thì không bồi. `lap_don.py` · `soat_hut` kiểm lại máy trước khi bồi.
Phát lại nhãn trận 132741 bằng `do_dac/nang.sh PY -I $D/nhan_cum_hlm.py cuoi 132741`. Cú Đinh 32,37 s, N04 từ `mat_khien` sang `khong_ro`, có trong `tranh_nguon`. Cờ bất tử cũng đang bật khi khiên lên tại +182 ms.
`kiem_pro.py` · `kiem_cum` chỉ thêm 8 ca, cả 8 sai trên cây 3B nhận đầu phiên. `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` đạt 165/165 lần đầu.
Thông số giữ nguyên. `kip_cum, tieu_cum` bật. `chon_p, keo_kich, boi` tắt. Không sửa #2, #6, #7 trong báo cáo soi 3B.
Hạt 1002 · `cd nao_pro/do && PYTHONHASHSEED=0 ../../do_dac/nang.sh PY dien_tap_dinh.py 1002 1003` (so nền và cây đầu bằng NAO_CU). Dính/hết đường/văng lần lượt 0/0/0 ở edcf153, 0/1/0 ở cây đầu, 0/0/0 sau sửa.
## Phép đối chiếu
`PY=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlm3b.daZ8KlnQ` (tạm). `nen` là edcf153, `dau` là cây 3B nhận đầu phiên, `ghi` là cây sau 1–2, `cuoi` là bản sửa.
`do_dac/nang.sh PY -I $D/o_ke_hlm.py dau` rồi `cuoi`. Dựng lại lệnh ô 25 lúc 84,883 trận 171132 trên mẫu thật qua _mot_kieu. Bóng mình #168 ở 26 lúc 84,968. Số lệnh chờ còn 1 → 0.
`PYTHONHASHSEED=0 do_dac/nang.sh PY -I $D/so_nhip_hlm.py TAG HHMMSS` cho từng bản và trận. Đọc ô đồ từ bản ghi, cố định đồng hồ tính ngân sách tăng 25 µs mỗi lần đọc, tắt cả năm cờ trong bộ nhớ.
|Trận|Nhịp|Khác edcf153 gốc sau 1–2|Khác edcf153 gốc bản cuối|Khác nền cùng sửa 3–5 bản cuối|
|---|---:|---:|---:|---:|
|170501|14.234|0|815|0|
|170815|14.283|0|1.243|0|
|171132|14.704|0|387|0|
**Chưa đạt khớp tuyệt đối với edcf153 gốc ở cây cuối**. Trong 2.445 nhịp khác có 813 nhịp khác hướng, Space hoặc món. Giữ sửa nền ngay cả khi tắt cụm để không bỏ cửa hai ô, lối rút và phép tính thân. `nen_sua` chỉ lấy cua_pro.py, nao_pro.py và tinh_trung.py bản cuối đặt trên edcf153. Bản tắt khớp nền đó cả 43.221 nhịp.
Đang đo lại hiệu năng.
<!-- DU -->
