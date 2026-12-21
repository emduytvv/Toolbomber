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
`kiem_pro.py` · `kiem_cum` chỉ thêm 10 ca trước bộ lọc 1805. Cả 10 sai trên cây 3B nhận đầu phiên. Hai ca sau cùng kiểm số ô thoát khi đặt kíp và mất ID trước khi thấy tâm.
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
Trận 171132 theo người điều phối, p50/p99 nền 2,82/6,43 ms, bản sửa 2,72/6,07 ms. Đạt.

## Nối phiên (sau bộ lọc 1805)
1. `cua_pro.py` · `_doi_chieu` dùng `tt.bong_minh` khi chưa có tầm. `xoa` bỏ tầm trận trước. Thêm `kiem_pro.py · kiem_cum.doi_chieu_som` kiểm trước nhịp đầu, sau xoá và khi trùng ID khác trận.
2. `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` đạt 168/168. Chạy lại lệnh hạt 1002 ở trên, dính 0, hết đường 0, văng 0.
3. Từ `nao_pro/do`, `../../do_dac/nang.sh PY tre.py ca` hết văng. Trận 091251, số dính 0/4, 0/4, 0/3, 0/4, 5/7 lần lượt tại 5,96 s không trễ và có trễ, 9,06 s, 44,38 s, 51,95 s. Bằng bản đầu.
4. Cùng thư mục, `../../do_dac/nang.sh PY canh.py 060434 --buoc 3 --dai 5 --in` đếm 51 cảnh, dính 0, hết đường 1. Số 100 trong canh_a.txt gồm cả 49 cảnh trận 232433. Chỉ cảnh từ 65 s báo bí, lúc 65,593 s.
5. Từ Bot_auto, `E=/private/tmp/noi3b.uyPo0Ud3`. `do_dac/nang.sh PY -I $E/tach_canh_hlm.py 65 m o k r d ok okrd` dùng lại từng hàm cũ trong bộ nhớ. Số hết đường 1/1/1/0/1/1/0. m giữ nguyên, o tắt duyệt hai ô, k tắt khớp ô kề, r tắt giữ rút, d tắt sửa _du. Không lần nào dính. Bàn tắt món nên _du không được gọi.
6. Chuyển cả bốn nhóm về mã cũ từ 65,05 s (`tach_canh_hlm.py 65 m okrd:65.05`) vẫn bí 65,593. Ô 47 còn 187 đích, nhưng `duyet_di` bác cả bốn hướng vì `het_duong_lui`. Lúc 65,5853 chỉ đi lên được. Lúc 65,602 chỉ đi trái được.
7. **Trận rẽ nhánh, giữ nguyên luật rút.** Lúc 65,0286 cùng rút về 60. Bản cũ đi nhịp nhẹ giữ trái, bản sửa tính lại và đi xuống để về làn. Lúc 65,0432 đã bỏ lối 60, chọn 81 dư 334,6 ms (mốc đổi 98 ms). Space ô 62 từ 65,4019 sang 65,4263.
8. Kiểm độc lập bằng `do_dac/nang.sh PY -I $E/nhanh_rut_hlm.py`, rồi cùng lệnh với `NAO_CU=$D/nen` và `NAO_CU=$D/dau`. Hai bản cũ chạy thường đều 0 bí. Chỉ cho tính đủ ba nhịp 65,0286 / 65,0369 / 65,0432 bằng cách xoá cờ hoãn trong bộ nhớ. Không ép hướng, đích hay Space. Cả hai khớp bản sửa 603/603 nhịp về vị trí, toàn bộ quyết định và món. Đều bí đúng một nhịp, dính 0.
9. `do_dac/nang.sh PY -I $E/thu_tam_hlm.py` xác nhận ca mới văng AttributeError trên cây trước nối và đạt sau sửa. Lần nối chỉ sửa cửa, thêm ca và cập nhật báo cáo. Không đổi thông số. Còn 5 cảnh dính ở 51,95 s và 1 lần bí nêu trên. Chưa chạy lại bộ lọc chung.
## Cấm Phi tiêu vào bom địch
Theo chốt 21/12, `mon.nem_bom_dich=false`, `cum.tieu_cum=false`, `cum.boi=false`. Không đổi ngưỡng hay cách xét Đinh và Bóng điều khiển.
`mon_danh.py` · `_qua_nem` dừng tại quả đầu, chỉ nhận `b[4] is True` trong `td.bong`. `_nem_xet` và `lap_don.py · _p_nhe` dùng chung. `_cho_nem` lọc cả chỗ ném đã nhớ. `LapDon.nem_dich` dừng ngay.
`_nl_mo, _nl_nhip` kiểm đích khi vào và lúc chỉnh tư thế. `_nem_re, _nl_nem` chuyển ô, hướng, ID, khoảng cách cho `_bam`. Kiểm lần cuối quả đầu trên dự báo và bàn hiện tại trước khi xếp phím. Không lọc bom nổ lây.
Lượt vẫn tăng ở đầu `nhip`. Không có quả hợp lệ thì về đúng nhánh P thấp. Ca xoay kiểm thứ tự Phi tiêu → Đinh → Bóng điều khiển.
Phát lại vòng hở với ô đồ thật, cùng hạt và đồng hồ 25 µs. `T=/private/tmp/tieu3b.n8NdEpp9`. `PYTHONHASHSEED=0 do_dac/nang.sh PY -I $T/dem_tieu_hlm.py TAG HHMMSS` với `cu` và `moi`. Đếm lệnh dart trong nao.bam, đối chiếu pro_mon loại nem. Dịp đạt P đếm theo ID quả tại _nem_xet, trước cửa an toàn.
|Trận|Nhịp|Định ném trước (mình/địch)|Sau (mình/địch)|Bom mình đạt P trước → sau|
|---|---:|---:|---:|---:|
|132426|14.204|0/2|0/0|0 → 0|
|133057|13.992|0/1|0/0|0 → 0|
|134115|13.696|0/2|0/0|1 → 1|
|134737|14.530|0/2|0/0|0 → 0|
|170501|14.234|0/1|0/0|0 → 0|
|171132|14.704|0/0|0/0|0 → 0|
|Tổng|85.360|0/8|0/0|1 → 1|
Trận 134115 (`lydo`), bom mình #91 ô 144 đạt P 0,928 và 0,925 ở 32,151 và 32,191 s. Cửa báo `qua_ranh_het_duong`, lối lệch báo `khoi`. Cả sáu trận không còn cú ném nào. Không nới an toàn.
Trận 132426, bật quyền ném trong bộ nhớ. So cả QuyetDinh và danh sách món từng nhịp. Cùng bật tieu_cum (`cu` / `bat`) khác 0/14.204, cùng tắt (`cu1` / `bat1`) khác 0/14.204. Chỉ bật quyền ném và giữ tieu_cum tắt thì khác bản đầu bật tieu_cum 1.119 nhịp, từ 2 lệnh xuống 1.
Chốt ngay trước xếp phím theo mẫu mới nhất. Không thể biết quả mới hiện sau mẫu này khi tiêu đang bay. Không chạy game hay bộ lọc chung.
Ca cũ chỉ thêm dòng bật quyền ném bom địch tại hàm dựng. `kiem_goi_c.ban` cho các bàn Phi tiêu nhắm (10,6), (14,6), (7,9). `kiem_v2.nem` cho 3 ca lối rẽ. `kiem_cum.ban` khi dựng ca nem_dich với tieu_cum bật. Không sửa điều kiểm.
`do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` đạt 176/176. Thêm 8 ca gồm bom địch P cao, bom mình P đạt, không rõ chủ, chen trước bấm, xoay món, chỗ ném cũ và so P, chen khi chỉnh lệch, nổ lây. Thử cùng 8 ca trên mã cũ bằng `do_dac/nang.sh PY -I $T/thu_tieu_hlm.py cu kiem_cum`, 6 ca sai, 2 ca ném bom mình vẫn đạt.
<!-- DU -->
