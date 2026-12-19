# Bàn giao não chuyên nghiệp HLM36 (19/12/2026, viết từ trí nhớ sau khi phiên bị reset 15:16)

Nhãn: **[ĐO]** có số từ bản ghi · **[ĐOÁN]** chưa chứng minh. Mọi lô chỉ 1–2 trận: tỉ lệ chưa chắc.

## 0. Các bản đã đánh thật (1 đấu 4 máy Cực khó, phòng khoá) [ĐO]
| Bản | Trận | Máy chết | Thắng | Mình dính | Quả cuối hiện ≤ 0,35 s |
|---|---|---|---|---|---|
| `620f66c3` vòng nối | 130044, 130312 | 6 | 1 | 0 | chưa đo |
| `0ca4d951` + tránh bẫy, nối có mục tiêu | 131158 | 4 | 1 | 0 | 28 % |
| `cf952d71` + chốt mạng từ lần nhốt thứ 4 | 132145, 132359 | 7 | 1 (giây 120) | 2 | 19 / 28 % |
| `6e01ea43` + rút đúng lúc | 144738, 145019 | 7 | 1 | 1 | 8 / 12 % |
| `3a635f4c` + CỰC SÁT (kéo tối đa 2) | 150437, 150751 | 6 | 1 (giây 149) | 1 | 61 / 26 % |

`3a635f4c` là bản cuối đã đánh. Từ `cf952d71` máy tự cất bản ở `do_dac/ban_ghi/nao_dong_bang/pro_<mã>/` (git bỏ qua). Bản `620f66c3_dung_lai` và `0ca4d951` cất tay, mã băm KHÔNG khớp.

## 1. Lúc bị ngắt
Đang kiểm gói sửa SAU `3a635f4c`. **Đã ghi đĩa, chưa đánh thật.** `kiem_pro.py --ban-tay` đạt 2 / 2; `--giong`, `--ban-ghi`, diễn tập CHƯA chạy xong (lệnh bị ngắt, mã 144):
- `nao_pro.py` `_chon`: trừ điểm mượt khi đường đi chỉ còn dư < 0,14 s và có máy trong 4 ô (thông số `mong`). Số 0,14 / −5 là [ĐOÁN].
- `vong_noi.py` `_dat_vong`: máy cách < 36 px thì không thả quả nối (`may_ke_sat`).
- `mon_danh.py` `_cho_nem`: chỗ đứng ném Phi tiêu lấy từ `mon/vong.tim_nem` + `cham_nem` ("ném cho nổ"). Chưa có trận nào dùng.
- Kim: thay phần riêng bằng lớp chung `mon/don_no.Kim` (`nao.kim`, `vong_pro._chon`, `pet.ma` = Pet051). Chưa thử lại đường bấm Kim sau khi thay.
- `dem_sat.py`: đổi nấc 0,05 s (chỉ là thước đo, đã chạy được).

Mới nghĩ, CHƯA viết: nối `TinhDon` chung từ `mon/noi_bom.py` (đổi cách chấm điểm, để một lô riêng); dùng `mon/loi_thoat.py` `bit()` cho mọi đường đi; chọn chỗ rút sao cho có đường tới chạm ngay khi tia tan;
Lò xo / khiên để nối sát 0,1–0,2 s ở đòn đáng.

## 2. Mổ 150437 + 150751
- [ĐO] Mọi quả nối: trung vị 0,41 s (trước 0,51). Quả cuối: trung vị 0,37 s, ≤ 0,35 s ở 45 % số vòng (5 trận trước 19 %). Đích của main: ≥ 50 % và trung vị ≤ 0,38.
- [ĐO] Dính 1 lần ở 150751 giây **~96,6**: hết đường từ 95,66, đúng lúc bom máy hiện ở (14,9).
- **"Mất khiên giây 114,7" KHÔNG phải do Vỏ chuối** (tôi đoán sai): số Khiên tự động trong túi cập nhật TRỄ (~18 s ca này, ~5 s ở 144738). Giờ dính thật xem sự kiện `dinh`, đừng lấy `pro_mat_auto`.
- [ĐO] Hết đường 2 và 5 lần. 5 ca soi ở 150751 (23,66 / 77,04 / 79,86 / 85,98 / 95,66): cả 5 có bom máy hiện đúng lúc đó (lệch ≤ 0,02 s), đa số khi mình chỉ còn dư 0,05–0,15 s. Hành động trước đó: farm, múa, chờ, nối lẫn lộn.
- [ĐO] 5 bản gần đây: chỉ ~3,5 % số vòng kết thúc bằng hết đường trong 0,45 s. Theo máy gần nhất: 0 ô 2 / 7, 1–5 ô 2–5 %, ≥ 6 ô 0 / 108 (1 ca). → Nối không phải nguồn chính.
- Phủ máy ở ô sạch tụt 88 % → 75 / 71 %, lệnh có p ~0: 9 / 49 và 12 / 39. **CHƯA soi vì sao.** [ĐOÁN] điểm giờ chấm theo phần riêng của quả cuối (`cuoi`), còn điều kiện "có mục tiêu" chấp nhận cả ô cách địch
  1 bước (`_cho`) nên lọt vòng không phủ ai.
- Phi tiêu 0 / 3 ở 150437, 1 / 1 ở 150751 (vẫn là cách tìm chỗ ném cũ).

## 3. Đã thử mà hỏng, đừng thử lại
- Chờ quả kế thêm tới 0,1 s quá giờ: 2 lần dính (132145 giây ~78, 132359 giây ~85). Phải rút.
- Dãy 3 quả: hai quả đầu hiện lúc gốc còn 0,43–0,56 s, máy thoát (máy rời vùng sau trung vị 0,23 s).
- Đứng chờ TRONG vùng gốc: 120700 giây 138, cụm nổ sớm ~0,5 s, dính. Chờ ở ô sạch.
- Nối để "giữ nhịp" không cần mục tiêu: 84 / 142 quả không phủ máy nào, nhốt 6 / 142 (review Codex).
- Bẫy chuột: 0 / 3 bắt máy, 1 lần tự nhốt mình và Khiên tự động không cứu. Đã tắt.
- Ném Phi tiêu vì "phủ nhiều ô": 12 lần có 4 lần xác suất ~0, trúng ít. Giờ cần p ≥ 0,6.
- Đổi phím hướng < ~10 ms sau khi bấm ném: 2 / 2 bom không nổ. Đã giữ hướng 0,05 s.
- Tính quãng về ô nối theo đường chim bay: 63–83 gốc có kế hoạch mà 3–8 lần tới đúng giờ.
- Chạy phát lại nặng lúc đang đánh: 123628 đứt mẫu 100–112 ms, p99 25 ms, dính. Việc nặng qua `do_dac/nang.sh`, tốt nhất là không chạy gì.

## 4. Bẫy trong code, thông số nhạy
- `kq.sach[ô]` có thể nghĩa là "nổ xong mới quay lại". Cần tới TRƯỚC giờ nổ thì `kq.lay_dich(ô)`. Giờ trong `kq` là lúc tới TÂM ô; thả được từ mép, sớm ~14 px.
- `du_sat` 0,075 (đợi tới khi dư chừng này mới bấm quả cuối), cửa an toàn đòi 0,04, `du_rut` 0,05. Đặt ngưỡng kéo gần `du_sat` là vòng đứt hết; `du_keo` chỉ áp cho quả KHÔNG phải cuối.
- Quả cuối cực sát thì chỉ còn 1 cửa dư là bình thường: dùng `_bi_bit_cuoi`, đừng dùng `_het_cua`.
- `cua.kq_thu` / `cua.san_thu` là của lần duyệt GẦN NHẤT: đổi thứ tự gọi là sai. `td.bong` = [id, ô, vùng, giờ nổ, của mình?, tầm].
- `nao/` khoá, cờ tránh bẫy ở đó tắt: HLM36 tránh bẫy nhờ `TinPro.o_cam`, chỉ cho giẫm ở sân mức gấp.
- Ngân sách tính theo đồng hồ (`tran_*`) nên phát lại không tất định, số ca kiểm phụ thuộc tải máy. Nhịp "nhẹ" giữ quyết định cũ: sự kiện mới phải ép tính lại.
- Mã bản băm cả `nao_pro` + `nao` + `mon`: ai sửa `mon/` cũng đổi mã.
- Vị trí máy dùng x2, y2, của mình dùng x, y. Ép ngang lệch xuống ≥ 0,5 px là trượt làn (`mon/di_dung.py`).
- Máy chỉ tự thoát nhốt nhanh 3 lần đầu [ĐO 293 lần: 0–2 lần chết 1 / 193, ≥ 3 lần 39 / 100] → `cham.het_kim` = 3. Không áp cho người.
- Script tạm của tôi (dinh, truochd, vetcuoi, nhotlau, dt3v…) ở scratchpad `/private/tmp/claude-501/s/756992140192/scratchpad/`, có thể đã mất.

## 5. Việc kế, theo thứ tự nên làm
1. Kiểm nốt gói ở mục 1 (`--giong`, `--ban-ghi`, diễn tập), rồi đánh 2 trận. Nếu dính hoặc hết đường tăng thì gỡ từng phần, so với `3a635f4c`.
2. Soi vì sao phủ địch tụt và lọt lệnh p ~0 (mục 2), siết điều kiện mục tiêu theo quả CUỐI.
3. Hết đường do máy bịt lối: xét trường hợp xấu nhất cho MỌI đường đi khi dư mỏng, không riêng vòng nối.
4. Phi tiêu "ném cho nổ": cần trận thật để biết ăn hay không. Cả HLM36 lẫn boss đang chờ số này.
5. Kim: người dùng nói bị nhốt thì Ctrl tự hiện Kim. Lần nhốt duy nhất đo được dài 0,11 s, ô Ctrl trong bộ nhớ chưa đổi sang Kim → CHƯA kết luận, giữ đường dự phòng bảng V.

Chỉ trận thật mới trả lời được: hiệu quả Phi tiêu kiểu mới, Kim bằng Ctrl, tác dụng của `mong` / `may_ke_sat`. Bóng tàng hình đã hết, ô đó trống.

## 6. Phiên Opus 19/12 22:00 (làm tiếp, cập nhật dần)
- **Gói ở mục 1 đã kiểm xong, đạt:** `--ban-tay` 25 / 25, `--giong` 150751 12.000 nhịp khác 0, `--ban-ghi` 150751 + 150437 SAI_THAT 0 (p99 7,2 / 7,5 ms lúc máy bận), diễn tập 60 s không tự dính. Chưa đánh thật.
- `do_dac/nang.sh`: khe 2, 3 bị khoá mồ côi từ 15:55 (lệnh bị ngắt giữa lúc xoá pid và rmdir) nên cả máy chỉ chạy 1 việc; đã `rmdir` 2 thư mục rỗng. Gặp lại (thư mục không có file `pid`, cũ) thì làm y vậy.
- **ĐINH LƯỚT [ĐO]: 10 / 10 lượt nổ đúng ô, KHÔNG dính, không khiên** (9 lượt tốc 10: 220634, 220947, 221300, 221612; 1 lượt tốc 6: 155450). Lệch xuống 12,6–15 px, Space lúc lệch ngang 9,4–14,6 px, nổ sau 0,045–0,098 s lúc lệch 26,7–41 px. 1 lượt hụt (221612 giây 28) do HẾT SUẤT bóng, không phải do kiểu lướt: đã chặn.
  Code: lớp `Dinh` của `mon/don_no.py` (`xet_luot`, `mo_luot`, `Lenh.luot / h`), duyệt sống `cua_pro.duyet_luot`, giữ phím `nao_pro._nhip_luot`, mở đòn `mon_danh.mo_luot` (ưu tiên trước kiểu khiên). Kiểm: `nao_pro/kiem_luot.py` 648 / 648 lượt mô phỏng không dính.
- **Lỗi review 1 (lối ra):** `nao_pro._duyet_sau` = cửa chung cho vòng nối, đòn lẻ, múa, farm. Đo lại 557 quả nối của 9 trận: `_bi_bit_cuoi` bác 15 %, bắt 7 / 23 lần hết đường, 2 / 3 vụ dính; `_bit_sau_tha` bắt 0 / 23 (bỏ cho quả nối). Máy đứng chặn đường độc đạo: `_bit_duong`.
- **Lỗi 2 (chốt mạng):** tách tự thoát / được bạn cứu, `_han_cuu` (giờ máy khác chạy tới), `_tinh_ve` (chờ / múa / nhặt ở phía chạm được máy hết kim), không tốn khiên lao khi bạn nó tới trước.
- **Lỗi 3 (mục tiêu thật):** `_dich_that` chấm theo phần CHỈ quả cuối phủ thêm; không bấm khi gốc còn < 0,28 s.
- Bẫy mới: `du_sat` < 0,075 thì lỡ cửa sổ bấm; `_het_cua` cho quả cuối thì vòng nào cũng đứt; nhớ câu bác "sát ranh" 12 ms làm đứt oan cả vòng (đã bỏ nhớ).
- **Lô 4a, bản `86491910` (224349, 224704): 0 thắng, 5 máy chết, 0 dính.** Nhưng chạy với lỗi skin bóng dưới đây nên KHÔNG dùng để kết luận cách đánh.
- **SKIN BÓNG 2 KIỂU [ĐO]:** từ 15:54 bóng của xHyo xen kẽ `Bomb654` / `Bomb685` (trước chỉ `Bomb126`); `nao/ban.py` nhận bóng mình theo đúng 1 kiểu nên 79 / 158 bóng bị coi là của máy → sai suất, Bóng điều khiển không kích (2 / 3 quả ở 224704). Sửa ở `vong_pro._mot_kieu` + `mo_tran.mot_kieu` (158 / 158 đúng). BLUEE, xyztt mỗi nick 1 kiểu: không bị.
- Đinh lướt tốc 6 (224349 giây 23,35) bấm ở 16,6 px → bom rơi sang ô bên. Sửa: `dx_max(v)`, chạy chậm thì đứng thấp hơn (`dy_cham`).
- Bom rơi lệch ô theo hướng chạy: 4 / 1.982 quả (11 trận); dải 13–16 px ở tốc 10: 1 / 32.
- Rút khỏi vòng rồi thì 0,8 s không lập vòng mới cho chính gốc đó (`cam_goc`); đang đợi sát mà máy đứng ngay cửa ra thì đi luôn (`may_canh_cua`).
- **CHƯA RÕ GỐC:** diễn tập 2 / ~45 lượt kẹt tới hết trận (1 lượt thấy rõ: Bóng điều khiển hiện rồi không bao giờ kích, mọi Space bị giữ). Đã có lưới đỡ theo thời gian nằm + sự kiện `pro_kip_ket` để lần sau thấy ngay.
- **Lô 4b, bản `9bab793c` (232433, 232748), đã sửa skin: 1 thắng (giây 165,2), 6 máy chết, 0 dính, 2 lần hết đường.** Quả cuối trung vị 0,32 s, ≤ 0,35 s 59 / 65 % (bản `3a635f4c` 61 / 26 %, trung vị 0,37). Đinh lướt 4 / 4 nổ, Bóng điều khiển 6 / 6 kích được, Phi tiêu 0 / 2 trúng.
- **LỖI 3 CHƯA ĐẠT:** phủ THẬT của quả cuối (thước review, `nao_pro/dem_phu.py`) 19 / 58 = 33 %, bản cũ 23 / 64 = 36 %: KHÔNG tăng. Não tự khai "có mục tiêu" 34 / 38 vì `_dich_that` chỉ trừ vùng gốc, chưa trừ vùng bom KHÁC đang nằm, và tính cả địch đứng sát (0,3). Việc kế: trừ mọi bom đang nằm rồi đo lại bằng `dem_phu.py`, đừng tin số não khai.
- Gốc bị bỏ trống còn nhiều (diễn tập 46 % → ~33 % gốc được nối). Lý do đứt nhiều nhất ở 232433: `khong_co_o_tru` (24 vòng: 14 chưa thả quả nào, 10 sau quả đầu), `het_gio` 11, `khong_muc_tieu` 16.
- ĐỦ 2 LÔ, DỪNG: đợi main cho Codex review.

## 7. Lượt offline 19/12 23:40 (không đánh trận)
- Công cụ tạm ở scratchpad `hlm/`: `gon.py` (bản ghi → pickle gọn), `chung.py`, `loai.py` (phân loại quả cuối hụt), `ban_cham.py` (phát lại lúc quyết định).
- **Phân loại 122 quả cuối của 150437, 150751, 232433, 232748 [ĐO]:** đạt 42; hụt 80 = không có địch trong 2 bước 25 · địch chỉ ở sát cạnh 15 · không phủ thêm ô mới 14 · ô địch đứng vốn trong vùng bom khác 13 · địch rời ô lúc mình đi đặt 7 · đoán hướng sai 4 · địch đang che 2. Kéo thẳng theo đuôi (chồng lên các loại trên) 18. Không nổ cùng gốc: 1 / 122.
- **"Phủ thật" KHÔNG dự báo máy dính [ĐO 401 quả cuối, 13 trận]:** quả phủ thật 24 % có máy dính, quả hụt 22 %. Cái dự báo được là **giây dư để địch chạy ra khỏi cả cụm** (gốc + quả nối, bóng chặn đường) tính lúc quả hiện: < 0 s dính ~60–100 %, 0–0,1 s ~45 %, > 0,1 s ~18 %, đứng ngoài 5 % (đúng cả trên trận không dùng để lập bảng).
- **Cách chấm mới "lợi ích" = tăng bao nhiêu xác suất dính so với không thả** (mô hình máy rẽ theo xác suất + bảng trên). Bàn chấm phát lại lúc quyết định, 22 trận KHÔNG dùng để chỉnh: phủ thật 41 → 59 %, máy dính kỳ vọng 177 → 217 (+22 %), số quả 1028 → 684. 4 trận main nêu: 39 → 57 %.
- Đã đưa "lợi ích" vào code: `mon/vong.py` (`phan_bo`, `giay_du`, `Doan`), `vong_noi.py` (`_ke_hoach`, `_dat_vong` xem lại địch ngay lúc bấm quả đầu + quả cuối), thông số `vong.loi_min` 0,08. Khớp bản thử, p95 ~1,2 ms.
- **BOT ĐỨNG IM: ĐÃ RÕ GỐC + SỬA.** Bóng điều khiển nằm hàng dưới, mình vào ô sạch hàng trên nhưng thân còn lệch xuống ≥ 9 px = vẫn chạm tia → cửa không cho kích; não chỉ lắc ngang nên kẹt mãi, mọi Space bị giữ. Sửa ở `nao_pro._huong0` (kéo thân về giữa ô), ca kiểm `kiem_pro.kiem_kip` (code cũ SAI, mới ĐẠT). Dựng lại được ở diễn tập hạt 253, 258.
- **Chốt mạng [ĐO 41 trận, 590 lần thoát nhốt]:** tự thoát = có bất tử (453), được bạn cứu = có bạn sát, không bất tử (137), không ca nào không giải thích được. Máy có đúng 3 kim: tự thoát < 3 lần chết 0–1 %, đủ 3 lần chết 46 %. Với máy hết kim: mình tới trước bạn nó 68 / 98 chết, chậm ≤ 0,3 s 5 / 20, chậm hơn 9 / 60. Hệ số `_ban_cuu` đổi 1 / 0,7 / 0,4 → 1 / 0,4 / 0,2. Phần "đứng chờ phía chạm được" (`_tinh_ve`) KHÔNG đo được offline.
- **Cửa bác chung [ĐO 672 quả, 13 trận]:** `_bi_bit_cuoi` bác 13 %, bắt 7 / 27 lần hết đường, 3 / 6 lần dính. Thử "chỉ bác khi không còn lối khác": bác 2 % nhưng chỉ bắt 1 → KHÔNG nới được. Lý do đứt thật ở lô 4b: vòng chọn ô mà cửa an toàn không bao giờ cho thả (11 / 86). Sửa: hỏi cửa trước khi đi (`cua_pro.duyet_tai`). Diễn tập 6 hạt: 43 → 53 gốc được nối, 53 → 76 quả, không nới cửa nào.
- **Lỗi văng (đã sửa + ca kiểm `kiem_o_cu`):** đòn lẻ nhớ ô cũ 0,1 s, ô vừa hết đường tới thì `lay_dich` văng ValueError: trận thật là bot chết giữa trận.
- **Kiểm cuối lượt offline:** `--ban-tay` đạt hết, `--giong` 232748 12.000 nhịp khác 0, `--ban-ghi` 4 trận SAI_THAT 0, p99 6,1–7,6 ms; `mon/` đạt (`kiem_bang_v` hỏng 2 ca lúc máy bận, chạy lại 3 / 3 đạt). Diễn tập lưới đỡ TẮT: không còn lượt kẹt nào.
- **Gốc được nối KHÔNG phục hồi về 46 %:** diễn tập 6 hạt ~22 % (tắt đòi mục tiêu + cửa bác chung: 40 %). Cố ý: quả không làm ai khó chạy ra hơn thì không thả. Máy diễn tập chỉ đi lang thang nên tỉ lệ này thấp hơn trận thật; phải đánh mới biết.
- Bàn chấm offline đã cất vào `nao_pro/do/` (README trong đó), bản ghi gọn ở `do_dac/ban_ghi/gon_hlm36/`.
- **Việc kế:** đánh 2 trận sau khi Codex review xong lô 4; xem `dem_phu.py`, số máy dính / quả nối, gốc bỏ trống. Muốn nối nhiều gốc hơn thì phải sửa chỗ THẢ GỐC (`_gia_vong` đang đếm ô, chưa tính lợi ích), không nới cửa.

## 8. CHỖ THẢ GỐC (20/12/2026, offline)
- **Gốc múa bị bỏ trống, trận thật [ĐO, `nao_pro/do/loai_goc.py`]:** 11 trận 130044–224704: 710 gốc múa, được nối 54 %; còn lại: có vòng đáng làm mà không làm 14 %, địch đã đi 14 %, nổ sớm 6 %, không kịp quay lại 6 %, bận 5 %, cửa chặn 1 %. Lô 4b: 129 gốc, nối 42 %, có vòng mà không làm 22 %, nổ sớm 12 %, địch đi 12 %, bận 6 %, cửa 4 %, không kịp 2 %. Gốc farm tách riêng.
  (22 % ở diễn tập lượt trước là gộp cả gốc farm, và máy diễn tập đi lang thang.)
- 47 / 58 gốc nổ sớm là thả vào ô ĐANG nằm trong vùng quả nổ trước (33 của máy, 14 của mình) → cấm. Gốc cách gốc khác < 0,6 s chỉ nối 43 %, ≥ 1,2 s nối 65 %.
- **Cách chấm cũ không mang thông tin:** ô bot chọn đáng 0,231, chọn bừa 0,244, biết trước tương lai 0,93 (1.678 lúc múa, 19 trận chỉnh). Cách mới `nao_pro/goc.py` (phân bố địch sau 2,5 s x bảng kẹt) 0,365.
- **Đã sửa:** (1) chấm ô gốc bằng `goc.py` (công tắc `mua.cham_goc`, false = cách cũ); (2) cấm ô nằm trong vùng quả nổ trước; (3) giãn giờ các gốc `vong.lech` 0,3–0,8 → 0,8–1,2 s; (4) phạt đường đi nhẹ hơn (`goc_q`).
- **Trận giữ lại (22 trận, 1.796 lúc múa, code thật):** giá trị 1 gốc 0,202 → 0,283 (+40 %), gốc có vòng đáng nối 57 → 69 %. Chọn bừa 0,207.
- **Diễn tập 27 hạt không dùng để chọn thông số (cũ → mới):** gốc múa được nối 29 → 35 %, quả nối / phút 10,9 → 12,3, lợi ích / phút 1,36 → 1,58, tổng quả / phút 62 → 58, không có bom nào 8 → 5 % thời gian. Dính / hết đường: 1 ca mỗi loại trong ~165 lượt bản mới (chạy lại 120 lượt không tái hiện, chưa rõ gốc), bản cũ 0 / 36 lượt cùng đợt.
- Thử mà không ăn: trừ điểm khi quả nối kéo nổ gốc kế; vào ô nối sớm hơn (0,25 s).
- p99 4 trận: 6,5 / 5,7 / 6,7 / 6,0 ms (trước 7,6 / 6,1 / 6,7 / 7,2): tách `duyet_tai` sang nhịp riêng, nhớ kết quả `_bit_duong` trong nhịp.
- **Còn:** trong diễn tập khoảng 1/3 gốc có vòng mà vẫn rụng ở khâu quay lại (`soi_vong.py`): địch đi mất 13 %, gốc khác giành 13 %, sát ranh 5 %, không chỗ trú 4–6 %. Phải đánh thật mới biết tỉ lệ ở trận.

## 9. Sửa theo review Codex lô 4 (20/12/2026 từ 03:15; người dùng ngủ, 3 nick cày vàng 43297 / 26282 / 43484 KHÔNG đụng, HLM36 mở bằng `san_boss/mo_nick.py 3 HLM36`)
- **Bàn cảnh `nao_pro/do/canh.py`:** chạy khép kín từ lúc có thật trong bản ghi, máy + bom máy theo đúng bản ghi, mình do não điều khiển, tắt hết đồ cứu, không nhìn trước, tất định. Ca kiểm `nao_pro/kiem_canh.py`.
- **1. Khoá sau lưng:** gốc không phải bom máy CHẶN đường mà là nó nổ lây, tia quét lối ra. Giờ mỗi quả (và mỗi vòng mới, mỗi quả kế) hỏi "máy gần thả ngay ô đang đứng / ô sắp tới thì mình còn sống không" (`cua_pro.song_neu_may_tha`, `duyet_tai`), đang trong vùng thì rút theo đường không cho máy chen (`nao_pro._rut_chac`). Ca A (#308 sớm / muộn 2 nhịp, 5 mốc): bản 89d8ada2 dính 16 / 25, mới 0 / 25. Ca B 0 / 25 (còn 5 lượt báo hết đường GIẢ: bản khoá coi bom nổ lây có thể không nổ nên kéo vùng nguy tới 3 s).
  Lỗi thứ hai tìm ra: mọi hướng bị cửa bác mà đang đứng ô sạch thì `nao/viec.py` vẫn đi hướng vừa bị bác → `_khong_di_bua`.
- **2. Đinh lướt:** đứng đúng chỗ + hết trớn rồi mới bấm Đinh; nhịp thô quá thì bỏ trước; ô chéo bị bịt sau Space thì dừng ở góc dưới ô bên. Đủ 1.080 ca: nổ đúng 1.008, bỏ trước 72, HAO 0, sai ô 0, DÍNH 0; bịt ô chéo 36 ca không dính. SAI_THAT giờ làm `kiem_pro` thất bại.
- **3.** dãy 2 quả = nửa giá cả dãy + nửa giá chỉ quả đầu; quả sau chỉ tính phần tăng thêm (`_da_nam`); hỏi cửa trước khi bước sang quả kế; chỗ thả gốc tính cả giây đi tới, tốc riêng từng máy.
- **4. Phi tiêu** chấm theo giây dư tới lúc tia tới thân (`vong.p_kip_ra`). 59 cú cũ: chỉ 16 máy còn trong vùng lúc nổ; cách mới xếp hạng đúng chiều hơn nhưng CHƯA chứng minh ăn hơn.
- **5.** múa được cộng điểm về chốt; khiên lao xét hết mọi máy rồi mới tiêu, máy phải nhốt ≥ 0,3 s.
- **Gốc của các lần "hết đường / kẹt" ở diễn tập (máy ở đó không bao giờ thả bom, nên toàn do mình) — diễn tập TẤT ĐỊNH `nao_pro/do/dien_tap_dinh.py HAT HAT+1` dựng lại được từng ca, đã sửa hết:**
  - hạt 70: đòn Đinh KIỂU KHIÊN đếm giờ từ đầu bước chứ không từ lúc bấm → bỏ đòn 0,05 s sau khi bấm Đinh, HAO Đinh, Đinh sót trên sàn làm não báo bí mỗi khi máy đi sát nó (ca kiểm `kiem_dinh_khien`).
  - hạt 295: vừa Space xong, bóng chưa hiện, não còn đứng ~0,09 s định ra đòn ở CHÍNH ô đó (mất 1/3 giờ thoát).
  - hạt 253: cửa đã báo không còn chỗ trú mà vẫn nán trong ô nối (`cua_dong`).
  - hạt 340: kích Bóng điều khiển lúc thân sắp qua ranh ô; và thả Bóng điều khiển không tính chính nó bị cụm bên cạnh kéo nổ.
- Bàn cảnh, trước khi tin phải biết: bom hiện < 0,15 s trước cụm nổ thì không nổ cùng; lưới thùng lấy ~35 ms trước lúc nổ; cảnh bắt đầu sát lúc bị khoá là thế chết có sẵn của bản cũ (131158 giây 68,0: bản mới tự lo từ trước ≥ 0,2 s thì 0 / 25 dính).
- **Kiểm bản cuối `be1344bc`:** diễn tập tất định hạt 600–759: 160 lượt, 0 dính, 2 lần hết đường (676, 694: đều 1 nhịp, đi ra vừa kịp trước tia khoảng 0,01–0,1 s). Bàn cảnh 482 cảnh so với `89d8ada2`: dính 1 (131158 giây 68,0, thế chết có sẵn) / 2, hết đường 9 / 15, quả nối 329 / 480, phủ mới 139 / 161, trúng 385 / 406, gốc múa nối 194/579 / 199/551. `kiem_pro` + 8 bộ kiểm `mon/` đạt, SAI_THAT 0.
- **2 trận thật (06:04 và 06:07, phòng khoá, 4 máy Cực khó, bản ghi `20261220_060434`, `20261220_060749`):** dính 0, hết đường 0. Trận 1 HẾT 180 s, chết 3 / 4 máy (Ghost còn): không thắng. Trận 2 thắng giây 157,3, chết 4 / 4. Đinh lướt 3 / 3 nổ đúng, hao 0. Phi tiêu 6 cú, 0 máy dính trong 1,2 s.
- **LÙI so với lô 4 (2 trận `232433`, `232748`, cùng thước đo):** gốc múa được nối 36 / 145 (25 %) so với 54 / 129 (42 %); quả cuối hiện lúc gốc còn ≤ 0,35 s: 24 % so với 62 %, trung vị 0,40–0,42 s so với 0,32 s; quả nối 48 so với 72 (quả phủ máy mới 22 so với 20).
  Nghi nhiều nhất (CHƯA chứng minh): phép thử "máy thả bom khoá lưng" quá tay: 93 / 233 vòng bị bỏ vì `rut` / `may_khoa_lung`, thêm 23 vòng dừng vì `cua_khong_cho_qua_ke`. Bàn cảnh KHÔNG báo trước mức lùi này (36 % → 34 %), nên đừng lấy riêng nó làm bằng chứng gốc vẫn được nối.
