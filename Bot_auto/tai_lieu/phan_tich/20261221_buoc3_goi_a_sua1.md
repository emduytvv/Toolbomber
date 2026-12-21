CÓ ĐỔI CODE LẦN NỐI
# Bước 3 gói A sau lô 15 và 16
Nền `0abbb53`. Giữ `chi_ghi = ["remote"]` và mọi thông số. Cần chạy lại bộ lọc vì đã sửa nhãn trong `mon_danh.py`.
1. `TinhTrung._du, _cham, tinh` cộng diện tích thân trên các ô cùng có tia. Xét giờ lan, tia đang cháy và tia quả khác.
2. `_nhanh` chia lại theo tổng còn lại. Cách này giữ tỉ lệ các hướng đã chọn. Ca 88 px từ tâm ô 97 chạy phải có tổng 0,80045 → 1. Ca 414 px² đã hết báo ngoài.
3. `MonDanh._kq_mo, _tia_song, _tia_don, _kq_nhip` theo ID và tâm mới (Đinh không cần ID), hướng tia và tâm nổ lây. Chỉ nhận chuyển cờ khi x2,y2 chồng đủ 316 px². Ghi `nguon, trong_vung, cung_mau`. Khiên có trước nổ là gap_khien.
   Lần nối sửa `_kq_mo, _kq_nhip`. `dang_nhot` chỉ dùng khi nhốt sẵn lúc bấm. Máy mới bị nhốt trước nổ nhận `nhot_truoc_no`. Không thấy nổ thì ghi `nhot_khong_ro`. Cả ba đều không tính trúng.
4. `canh_luot, _dinh, _bam` ghi `pro_dinh_dat` với P ngay lúc đặt ở cả hai lối. Giữ nguyên quyết định.
5. `_ghi_xet, _xa_xet` thêm ly_do_cao, tong_cao, luc_dinh. Giữ lý do cuối và P lúc bấm.
6. `_cho_kich_p` tính quãng ra mép tia theo px thân, tính cả khiên, chờ ít nhất 120 ms rồi cộng kích muộn 190 ms. Chỉ dùng cho P đặt. Giữ _ra và cửa kích.
7. Không nâng tieu_muon. Vượt mốc ở 2/3/4/5/6/7/8 ô lần lượt 0/6, 1/25, 0/18, 0/9, 0/4, 0/2, 0/1. Ba ô có 0/21 mẫu + 1/4 mới = 4%.
ĐK đặt → nổ trên 17 cú, trung vị dự báo 660 → 394 ms, thật 368. Sai số tuyệt đối trung bình 277 → 35 ms. Dự trễ 17 → 13. Riêng 132426 giây 14,93 dự 720 → 360, thật 327 ms. Trong 117 ĐK bộ mẫu ghép được 115 mốc đặt. Dự 620 → 358 ms, thật 344. Sai số tuyệt đối trung bình 250 → 72 ms. Dự trễ 112 → 85.
135408 giây 12,41 bảng điểm đúng. Tâm 106 kéo 91 và 31. Máy bị nhốt ngoài cụm, sau nổ 139 ms, gần bom máy 19. `bang_diem.py` còn ghép bào sớm 350 ms, giao điều phối xử lý.
## b. Brier càng thấp càng tốt. Mỗi ô ghi phép cũ / 0abbb53 / sửa
|Tập|Chung khi bấm|Đinh|Phi tiêu|ĐK kích|ĐK đặt riêng|
|---|---|---|---|---|---|
|Mẫu 277/289 có nhãn|0,226/0,170/0,161|0,092/0,077/0,078|0,240/0,213/0,209|0,351/0,240/0,218|0,296/0,334/0,258|
|Kiểm lô 5–11, 194|0,208/0,177/0,162|0,099/0,081/0,082|0,239/0,183/0,175|0,294/0,264/0,230|0,313/0,387/0,283|
|Bảng điểm lô 15–16, 40|0,234/0,274/0,280|0,177/0,244/0,252|0,176/0,142/0,156|0,312/0,356/0,358|0,182/0,392/0,077|
|Cùng 40, nhãn sửa|0,277/0,296/0,304|0,177/0,244/0,252|0,284/0,453/0,476|0,367/0,280/0,282|0,497/0,305/0,507|
|Cả 42, nhãn sửa|0,287/0,303/0,310|0,213/0,266/0,273|0,284/0,453/0,476|0,367/0,280/0,282|0,497/0,305/0,507|
P sửa hơn phép cũ cả ba món trên mẫu và tập kiểm. ĐK đặt có 108 và 76 nhãn. Trên 40 theo bảng điểm chỉ tiêu và ĐK đặt hơn. Đổi nhãn thì chỉ ĐK kích hơn ở cả 40 và 42.
Ghép đủ 289. Giữ nhãn bộ mẫu. Sáu trận khớp P ghi ở cả 42 lần bấm và 17 lần đặt ĐK. Cắt p cũ ở 1. Nhãn sửa nhận 12/18 Đinh, 3/7 tiêu, 4/17 ĐK.
Có 9/42 cú đổi cờ cùng mẫu nổ. Chỉ nhận khi chồng đủ diện tích, ghi `cung_mau` vì không biết thứ tự trong mẫu. 132426 giây 14,93 gặp khiên có trước.
Kiểm từ Bot_auto với `PY=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlm3a.U6lyy9gA`. Lệnh dưới đều qua `do_dac/nang.sh "$PY"`.
a. `nao_pro/kiem_pro.py --ban-tay` từ 142 đạt, 1 sai lên 144/144. Ca cũ `ghi_lai` thiếu tia. Thêm tâm 97 và tia tới 99 sau 33 ms, chồng 480 px². Giữ kiểm gộp và nhốt, trung = 1. Thêm ca phân biệt ba mốc nhốt.
Đối chiếu `-I "$D/nhan_hlm.py"` và `-I "/private/tmp/hlm3a_noi.gsZI1tKG/doi_tam_dinh_hlm.py" "$D"`. 18/18 Đinh `no=True`, mỗi trận 3/3. Tâm đúng ô sau 55,5–100,9 ms, trung vị 78,2. Bỏ sót 0. Giữ cách bắt nổ.
b. `-I "$D/tay_hlm.py" cu` cho 10/10 ca mới sai trên nền. `-I "$D/brier_hlm.py"` dùng ảnh chụp gói A và ảnh dựng từ bản ghi. Dùng thêm moc_hlm.py, san_hlm.py, tre_hlm.py cùng cách gọi.
c. Đúng 25 mốc đặt Đinh / ném, 0 đổi ngưỡng. Dựng lại khớp 17/18 Đinh và 7/7 tiêu, riêng 134737 giây 39,60 cả hai bản đều bác dù trận thật bấm.
Phát vòng hở ghép cùng món, ô, gần nhất ±0,6 s. Đinh 11 → 11, bỏ 0 thêm 0. Tiêu 8 → 7, bỏ 1 thêm 0. So thẳng sau sửa với bấm thật thì thiếu 7/18 Đinh, 3/7 tiêu và thêm 3 tiêu. Không quy hết cho P.
Lệnh `-I "$D/chup_hlm.py" --goc "$PWD" --ra "$D/b$f.pkl" do_dac/ban_ghi/20261221_${f}_pro.jsonl.gz` và `-I "$D/bam_hlm.py"`. Nền dùng $D/goc và tiền tố a. Cố định đồng hồ ngân sách.
d. `nao_pro/vong_pro.py --xem FILE` chạy 3 cặp mỗi trận, tất cả mã 0. Trung vị p99 nền → sửa ở 134115 là 6,58 → 6,29 ms (−4,4%), 135408 là 6,09 → 5,84 ms (−4,1%). Có 1/6 cặp vượt 10%, lượt đầu 135408 từ 5,91 lên 7,57 ms (+28,1%).
e. `nao_pro/do/dien_tap_dinh.py 1000 1001 25` đạt 1/1. Dính 0, hết đường 0, văng 0.
Chưa đủ cơ sở bật P cho ĐK. Nhãn mẫu và nhãn sửa khác cách ghép. Chỉ có 7 cú tiêu mới.
<!-- DU -->
