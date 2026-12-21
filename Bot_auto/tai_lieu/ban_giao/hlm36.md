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

## 10. Sửa theo review Codex lô 5 (20/12/2026 06:40–; người dùng duyệt ~06:40; KHÔNG chiêu video nào)
Thước offline: **bàn cảnh lô 4 + lô 5** (`nao_pro/do/canh.py 232433 060434` + `232748 060749`, bước 3 s, cảnh 5 s, tắt đồ cứu, máy theo bản ghi) = 187 cảnh. Mới thêm số: `sat` (quả nối cuối thật của cụm hiện lúc gốc còn ≤ 0,35 s), `goc_som` (gốc múa tuổi < 2,7 s), `cum` (mỗi cụm có gốc múa tính 1 lần), lý do bỏ vòng. Bàn cao hơn trận thật ~10 điểm gốc nối (bản lô 4 `9bab793c`: bàn 52 %, thật 42 %; `be1344bc`: bàn 31 %, thật 25 %).
- **1. Lịch quả hai (`vong_noi._lich_hai`, `cua_pro.duyet_tai(truoc=...)`):** hỏi cửa cả 2 giờ TRƯỚC khi bấm quả đầu; không qua thì dời sớm 10 / 20 / 30 ms (cách 2 lệnh ≥ 0,12 s, quả đầu vẫn tới kịp); vẫn không qua thì bỏ dãy (vòng 1 quả khác được chọn). Biên 0,04 s giữ nguyên. Mỗi nhịp chỉ hỏi cửa 1 lần (làm 1 lượt cả 8 lần thì p99 nhịp 18–21 ms). 23 ca `cua_khong_cho_qua_ke` lô 5 trên bàn: đủ dãy 2 → 9, dãy đứt 14 → 4, quả cuối ≤ 0,35 s 3/17 → 8/13, phủ mới 7 → 13, dính 0. Ngưỡng chờ 75 ms (`du_sat`) KHÔNG đổi: 5 cú dư 62–70 ms là tới ô đã muộn, không phải chờ thiếu.
- **2. Rút (`nao_pro._rut_chac`, `_khoa_that`):** đổi đường mà KHÔNG huỷ vòng, chỉ huỷ khi máy ≤ 150 px, gốc còn ≥ 0,75 s và máy tới trong 0,2 s ô trên đường cũ / ô vòng / lối ra, hoặc ô trong vùng sắp nổ mà tia quét chỗ trú (`thong_so_pro.json["rut"]`). Log `pro_rut_chac` thêm đường cũ, `huy` (mã máy), gốc, máy gần. Vòng chưa thả quả nào mà quá giờ bấm thì bỏ (`lo_gio`, trước chỉ bỏ khi đã thả quả 1). Giữ hướng rút nhịp trước nếu không kém hơn (kiem_pro thấy rút đổi trái / phải liên tục). 93 lượt rút lô 5 trên bàn (cộng lỗi 1): rút 104 → 44, đủ dãy 18 → 19, hết đường 1 → 0. Ca A / B kiem_canh: dính 0 / 0 (B hết đường 10 / 25 lượt, bản cũ 5: báo động 1 nhịp lúc #216 hiện, không dính).
- **3. Gốc bị kéo nổ sớm (`_diem_goc`):** thử chấm cả gốc nổ cùng cụm có sẵn (đủ ≥ 1 s, máy xa ≥ 240 px). Bàn lô 4+5: gốc nối 57 % có so với 58 % không, phủ mới 88 / 89, và bản đầu (máy ≥ 160 px) gây 1 cảnh dính mới (130312 giây 122,26: thả vào cụm sắp nổ, máy thả ngay sau). **ĐÃ GỠ**, giữ như cũ.
- **4. Cuối trận:** gốc không kịp nổ trước giây 180 chấm 0 (cả vòng nối của gốc đó); còn 1 máy và < 30 s thì điểm nhặt × 0,4 và trừ 3 / giây đi (`ep_cuoi`). Bàn 060434 từ 162,69: thả sau giây 177: 2 → 0, cú phủ mới đầu tiên 176,45 → 171,69.
- **5. Phi tiêu (`mon/vong.giay_du_than`, `p_kip_ra_than`, thêm ở cuối file):** tia tới TỪNG ô theo khoảng cách tới quả bị ném, thân ra khỏi ô khi đi qua tâm 15 px (ngang), 6 px (xuống), 29 px (lên), xét mọi nhánh rẽ, tổng nhiều máy kẹp ≤ 1. 8 cú lô 5 + lô 4 giờ đều 0,20–0,48 (< 0,6 = không ném); cả 65 cú cũ: ≥ 0,6 còn 19 cú (37 % có máy nhốt) so với 46 cú (28 %). Log `pro_mon` nem thêm `muc` (`nhot`), `may_vung`, `p_may`. Không tắt Phi tiêu.
- **Nguyên nhân CHÍNH nối lùi không nằm trong 5 lỗi:** ngưỡng `vong.loi_min` 0,08 (vòng phải có "lợi ích" mới làm, từ bản 71ec01ad) bỏ 130 vòng / 187 cảnh vì `khong_muc_tieu` (bản lô 4: 44 / 187), cộng giá dãy 2 quả nhân 0,5. Đặt `loi_min` 0 (vòng vẫn xếp theo lợi ích, chỉ bỏ khi lợi ích âm) và `du_day` 1,0 (lỗi 1 đã làm dãy 2 không đứt nửa chừng).
- **Điều kiện đạt cố định cho lô trận thật:** `nao_pro/dat_lo.py TRAN ...` (ngưỡng `thong_so_pro.json["dat"]`: gốc nối ≥ 41,5 %, quả cuối ≤ 0,35 s ≥ 60 %, dính 0). Lô 4 đạt 54/129 + 62 %; lô 5 SAI 36/145 + 24 %.
- **Sau khi gộp đủ, kiem_pro thấy 2 lỗi mới, đã sửa:** vòng chưa thả quả nào được giữ quá giờ bấm (chặn múa); rút đổi hướng trái / phải liên tục. Rồi đo lại toàn bộ.
- **Bản `96fdad45` (chưa commit, chưa đánh thật), bàn lô 4+5, 187 cảnh:**

  | | `9bab793c` (lô 4) | `be1344bc` (lô 5) | `96fdad45` |
  |---|---|---|---|
  | dính / hết đường | 3 / 10 | 1 / 2 | 1 / 1 |
  | gốc múa được nối | 122/233 = 52 % | 71/226 = 31 % | 115/206 = 56 % |
  | quả cuối ≤ 0,35 s | 118/178 = 66 % | 36/111 = 32 % | 141/193 = 73 % |
  | quả nối / phủ máy mới | 270 / 79 | 140 / 57 | 318 / 82 |

  Cảnh dính của `96fdad45` (060749 giây 156,3, đang lao tới chạm Ghost) là do bàn: thân lệch 11 px, ấn xuống vào ô có bom thì game TRƯỢT sang làn bên, bàn không mô phỏng trượt nên đứng kẹt tới lúc bom nổ.
  Diễn tập tất định hạt 1000–1159: 160 lượt, dính 0, hết đường 2 (1063, 1091: mỗi lần 1 nhịp, không dính). kiem_canh A / B dính 0 / 0. kiem_pro: tay 44 đạt; 4 bản ghi SAI_THAT 0; não né y hệt (12.000 nhịp, khác 0). Bộ kiểm `mon/`: 8 / 8 đúng. Nhịp p99 8,45 ms, `be1344bc` đo cùng lúc 8,05 ms.

## 11. Bản `96fdad45`: đạt offline, CHƯA đánh thật. Lệnh để đánh lô 6 (3 trận) và chấm
Đã sửa (chi tiết số ở mục 10):
1. Lịch quả hai: `vong_noi._lich_hai` + `cua_pro.duyet_tai(truoc=...)`: hỏi cửa cả 2 giờ trước quả đầu, dời sớm 10–30 ms, mỗi nhịp 1 lần hỏi.
2. Rút: `nao_pro._rut_chac` / `_khoa_that`: đổi đường không huỷ vòng trừ khi máy khoá thật (`thong_so_pro.json["rut"]`); giữ hướng rút; vòng quá giờ bấm thì bỏ (`vong_noi._ke_hoach`, `lo_gio`).
3. Gốc nổ cùng cụm có sẵn (`_diem_goc`): thử rồi GỠ (không ăn thêm, 1 cảnh dính mới).
4. Cuối trận: `_diem_goc` + `_ke_hoach` bỏ gốc / vòng không kịp nổ trước giây 180; `_ep_cuoi` hạ điểm nhặt khi còn 1 máy và < 30 s.
5. Phi tiêu: `mon/vong.giay_du_than`, `p_kip_ra_than` (cuối file); `mon_danh._nem` dùng nó, kẹp ≤ 1, log `muc`, `may_vung`, `p_may`.
Thêm: `vong.loi_min` 0,08 → 0, `vong.du_day` 0,5 → 1,0 (nguyên nhân chính nối lùi). Offline: bàn lô 4+5 187 cảnh, diễn tập 160 lượt (mục 10).

**(a) Kiểm game HLM36** (chạy từ `Bot_auto/`, python = `~/SacNuocAutoClick/.venv/bin/python`):
- `for p in $(pgrep -f SacNuocOnline.app/Contents/MacOS); do ps eww -o command= -p $p | tr ' ' '\n' | grep AUTOCLICK_FILE | sed "s/^/$p /"; done`: HLM36 là bản có `command3.txt` (20/12 là PID 59892). 3 bản `command.txt`, `command2.txt`, `command4.txt` là 3 nick cày vàng: KHÔNG đụng.
- Không còn thì mở lại bằng bản đang trống, vd: `cd san_boss && python mo_nick.py 3 HLM36` (in PID cuối; mã 0 = đã vào sảnh).
- Nhân vật Siêu Thiên Sứ, 8 ô: 1 Lò xo, 2 Khiên đội, 3 Khiên, 4 Keo, 5 Bóng điều khiển, 6 Đinh, 7 Phi tiêu, 8 Sâm. Xem không kéo: `cd san_boss && ANH_BOSS=/tmp/anh36 python xep_boss.py PID doi 1 2 thu` rồi mở ảnh `/tmp/anh36/doi_truoc.png`. Log trận đầu in `ô đồ 1-8 [...]` để đối chiếu.
- Phòng KHOÁ: `vong_pro.py` tự tạo phòng Đấu trường có mật khẩu, kiểm `locked = true` trong bộ nhớ, không khoá được thì không đánh; log có dòng `phòng khoá, 4 máy, không có người lạ`.

**(b) Đánh 3 trận** (đừng chạy việc nặng nào lúc đang đánh; game để mở sau khi xong):
`python3 do_dac/chay_roi.py do_dac/ban_ghi/lo6_pro.log ~/SacNuocAutoClick/.venv/bin/python -u nao_pro/vong_pro.py --choi PID --so 3`
Bản ghi: `do_dac/ban_ghi/<ngày>_<giờ>_pro.jsonl.gz`, tên trận = `<giờ>` (6 số); log in `bản code a54fd192` (= não `96fdad45`; dấu bản tính cả `nao_pro/dat_lo.py` mới thêm).

**(c) Chấm lô** (chỉ đọc bản ghi): `python nao_pro/dat_lo.py GIO1 GIO2 GIO3`. In từng trận: thắng (giây), máy chết, dính, hết đường, Phi tiêu ăn / ném, số lần rút (bỏ vòng) + số rút huỷ vòng vì máy khoá; rồi cả lô: quả cuối phủ máy mới, gốc múa được nối, quả cuối ≤ 0,35 s + trung vị, dính. Mã thoát 1 nếu không đạt. Chi tiết thêm: `python nao_pro/mo_tran.py FILE` (đòn, nguồn dính), `python nao_pro/dem_sat.py FILE...`, `python nao_pro/dem_phu.py FILE...`, `cd nao_pro/do && python loai_goc.py GIO...` (gốc bỏ trống vì sao; cần `gon.py` trước, `dat_lo.py` tự chạy).
Lô 5 cho ra đúng số đã báo: 060434 không thắng, 3 máy chết; 060749 thắng giây 157,3; dính 0, hết đường 0, Phi tiêu 0/6, rút 94, phủ mới 22/41, gốc nối 36/145, quả cuối ≤ 0,35 s 24 % (trung vị 0,40 s).

**Điều kiện đạt lô 6:**
- dính 0;
- gốc múa được nối ≥ 41,5 % (lô 4 54/129);
- quả cuối ≤ 0,35 s ≥ 60 % (lô 4 62 %);
- quả cuối phủ máy mới không dưới 22/41 về tỉ lệ (54 %; lô 4 19/58);
- hết đường ≤ 2 cả lô;
- Phi tiêu: ném ít hơn lô 5 hoặc có ăn.

Không đạt thì đừng đánh tiếp, gửi Codex soi.

## 12. Sửa theo review Codex lô 6 = bước 0, vòng sửa 1/3 (20/12/2026 ~10:00–14:00; CHƯA đánh thật; chỉ sửa lỗi, không chiêu / tư duy mới)
Đề bài + bảng "số phải đạt": [../thiet_ke/de_bai_buoc0_vong1.md](../thiet_ke/de_bai_buoc0_vong1.md). Review: [../phan_tich/20261220_pro_lo6.md](../phan_tich/20261220_pro_lo6.md). Không sửa `nao/`, `mon/` (mọi thứ nằm ở `nao_pro/`). Dấu bản code lúc bàn giao: `f7212b51` (dấu tính cả `mon/so_dich*` đang được soi ở việc khác: các file đó đổi thì dấu đổi theo).

**Đã sửa (file : hàm)**
1. **Thông số về mốc cũ** `thong_so_pro.json`: `vong.loi_min` 0,08, `vong.du_day` 0,5. **Thiếu suất cho dãy 2 quả** (`vong_noi._ke_hoach`, `_dat_vong`: lý do `thieu_suat`): vòng là dãy 2 mà suất còn ít hơn số quả thì BỎ dãy ngay (không bấm quả đầu bằng điểm cả dãy), lượt sau bộ tìm vòng (đã biết suất) chấm lại vòng 1 quả.
2. **Lịch dãy 2 quả: đã duyệt = được dùng** (`vong_noi._lich_hai`, `_nhan_vong`, `_lich_da_duyet`, `_dau_ban`): bỏ phép trừ lần hai; dời sớm thì dời CẢ dãy (giữ khoảng cách 2 lệnh); lịch đã duyệt nhớ kèm "dấu bàn" (bóng đang nằm + lệnh chờ hiện + lưới), bàn đổi thì duyệt lại cả hai giờ.
3. **Bảo vệ khi dữ liệu cũ / mạng trễ** (ngưỡng `thong_so_pro.json["cu"]`; mạng sạch thì không đổi gì):
   - `nao_pro.TinPro._mang`: 3 dấu hiệu = trễ khứ hồi game tự đo (`s["tre_mang"]` ≥ 0,15 s), gói server cuối cũ ≥ 0,25 s, hình và vị trí báo về lệch ≥ 80 px → `cu` (giữ 0,8 s), `tre_cu` (giây phải ra khỏi tia sớm hơn), `ngung_noi` (cu, hoặc dấu hiệu nhẹ 0,1 s / 0,1 s / 50 px trong 0,5 s). Sự kiện mới trong bản ghi: `pro_mang`, `pro_bong_tre`; `pro_don` có thêm `cu` lúc mạng trễ.
   - `cua_pro._doi_chieu` + `BanPro.du_bao_goc`: lệnh Space chưa hiện bóng được GIỮ (tối đa 4 s) khi từ lúc bấm có dấu hiệu trễ, hoặc ô còn Đinh; bóng hiện đúng ô sau lệnh mà trễ > 0,15 s thì lịch nổ tính theo GIỜ BẤM (`gio_bam`), không theo lúc thấy. Mạng sạch: vẫn quên sau 0,25 s như cũ.
   - `cua_pro._san` (+ `moi_nhip`): lúc cũ, đầu mọi đợt nguy dời sớm `tre_cu` giây (máy chủ chấm ở chỗ nó còn thấy mình), khiên cũng coi hết sớm chừng ấy. Dời vậy mà hết sạch đường thì nhịp đó tính theo giờ thấy được để chạy ra (`tre_bo`), không thả gì.
   - Lúc `ngung_noi`: không nối theo vòng (bỏ vòng đang dở, lý do `du_lieu_cu`), không đòn lẻ, không mở món (Bóng điều khiển, Phi tiêu, Đinh khiên, Đinh lướt; Đinh lướt chưa đặt Đinh thì bỏ). Lúc `cu`: thêm không thả gốc múa (farm vẫn làm), không băng qua vùng sắp nổ, không nhặt món trong vùng sắp nổ, đang đứng trong vùng sẽ nổ thì chỉ chọn ô sạch tới sớm nhất (`_chon`).
4. **`nao_pro/dat_lo.py` viết lại:** dính = bị nhốt + mất khiên tự động, đếm từ bộ nhớ trong bản ghi (khiên lên mà không khiên tay nào trong túi bị trừ = tự động; đối chiếu số Khiên tự động bị trừ; khiên bật rồi 0,5 s sau vẫn nhốt = một vụ); đủ 6 điều kiện mục 11 (thêm hết đường ≤ 2, quả cuối phủ máy mới ≥ 54 %, Phi tiêu); ít hơn 10 mẫu ghép được thì in THIẾU MẪU (mã thoát 2); in MẠNG của từng trận (trễ khứ hồi p50 / p95, lệch vị trí p95, im gói dài nhất, số lần máy chủ sửa vị trí, % giờ bị coi là dữ liệu cũ → SẠCH / KHÔNG SẠCH); trận trễ thì cửa ghép lệnh với bóng nới thành trễ p95 + 0,35 s. `dem_sat.py`, `dem_phu.py`, `do/loai_goc.py` nhận cửa ghép (`CUA_GHEP`).
5. **Xác nhận món riêng** (`nao_pro.quyet`, `_xn_thoat`, `_xn_nhay`, `_xong_nhay`): hiệu ứng Pet lấy từ `s["hieu_ung"]` (trước truyền nhầm "bảng V đang mở"); Kim = túi Kim thật sự bị trừ (đợi tới 0,6 s), lớp chung đoán "pet" mà túi bị trừ thì sửa thành kim, trả lượt pet; Lò xo = túi Lò xo bị trừ (lúc mạng trễ giữ hướng chờ thêm `tre_cu`, túi trừ thì không tính hụt); Đinh = Space trên Đinh được giữ tới khi Đinh mất khỏi bộ nhớ. **Huỷ vòng khi máy khoá** (`_khoa_that`): giữ log; thêm nhánh rẽ / ô giữa (máy tới được ô trên đường hay ô quét chỗ trú trong 0,2 s qua đường bất kỳ) thì huỷ như cách cũ, log `huy = re:<mã máy>` (công tắc `rut.re`). Farm: cửa gốc cho mà cửa bổ sung từ chối thì ghi `pro_cua_trai_y` và không thả.
6. **Phép kiểm offline mới** `nao_pro/do/tre.py` (+ tham số mới của `do/canh.py`, mặc định tắt nên bàn 187 cảnh chạy như trước): `ca` (các ca dính của 091251, bóng nổ đúng lúc bản ghi mất ID, lệnh Space thật nạp vào cửa, có mô hình trễ), `tran` (CẢ TRẬN từ giây 0 có pha farm, máy thả bom theo bản ghi, chèn hồ sơ trễ + bật vị trí của 091251 lặp lại), `mo` (phát lại mở: đúng mẫu + hướng game nhận + lệnh thật), `khoa` (6 ca khoá thật của lô 5). `kiem_pro.py --cu`: 19 ca dựng tay cho mọi điểm trên (đã gộp vào `--ban-tay`).
   Mô hình trễ = mô hình XẤU NHẤT: máy chủ chấm trúng ở chỗ nó còn thấy mình (hình của `rtt` giây trước), bóng mình hiện muộn `rtt`, thế giới chỉ mới lại khi có gói. Với bản cũ nó dựng lại đúng chỗ + đúng giây 2 lần dính thật (5,96 ở (2,6); 44,38 ở (0,4)). Chưa giải thích được: giây 51,6 vị trí báo về đứng trong tia 0,1 s mà không dính; 3 lần nhốt thật đều là hình "bật về" chỗ máy chủ thấy rồi mới nhốt.

**Số (bảng "số phải đạt"; bàn chạy với `PYTHONHASHSEED=0`)**
| Việc | Số thật | |
|---|---|---|
| `dat_lo.py 091251` | dính 5 (nhốt 44,38 / 49,31 / 51,95 + khiên tự động 6,05 / 9,27), hết đường 3, THIẾU MẪU cả nối (1/3) / sát (0/1) / phủ (0/1), trễ 488 / 761 ms, lệch p95 153 px | đạt |
| `dat_lo.py 060434 060749` | dính 0, hết đường 0, 36/145, 10/41 = 24 %, 22/41 | đạt |
| Ca 21,33 (#40), phát lại mở | bản 89570e1 bấm đúng giây 21,33 (K 2, lợi 0,08); bản mới bỏ vòng `thieu_suat` lúc 21,28, không bấm (kể cả khi để lại 0 / 1,0 và tắt phần dữ liệu cũ) | đạt |
| Ca 5,96 (#4) | bản 89570e1 dính 4/4 đúng (2,6) giây 5,95–5,96 (có mô hình trễ 3/4); bản mới 0/4 và 0/4 | đạt |
| Ca 44,38 | bản 89570e1 và be1344bc dính 4/4 đúng (0,4) giây 44,36–44,41; bản mới 0/4 | đạt |
| Ca 51,95 | bản cũ dính 7/7; bản mới 5/7: thoát khi bắt đầu từ 50,3 và 50,6; từ 50,75 trở đi KHÔNG tránh được trong mô hình (lúc đó đang đứng trong cột nổ của #113 / #114, theo đồng hồ đã dời chỉ còn ~0,13 s, lối ra gần nhất mất 0,16–0,47 s; bản ghi thật lúc ấy còn đang bất tử) | không đạt trọn |
| 187 cảnh lô 4 + 5 (0,08 / 0,5) | dính 0, hết đường 0 (be1344bc 1 / 2); gốc múa nối 73/225 = **32,4 %** (cần ≥ 41,5); quả cuối ≤ 0,35 s 60/97 = 61,9 %; quả cuối phủ máy mới 62/105 = 59,0 % | gốc nối KHÔNG đạt, còn lại đạt |
| Diễn tập 160 lượt (hạt 1000–1159) | dính 0, hết đường 0, văng 0 (bản 96fdad45 cùng hạt: hết đường 2) | đạt |
| 2 trận lô 5 từ giây 0, chèn trễ | 060434: dính 0 (không trễ 0), 060749: 0 (0); nối / đòn lúc dữ liệu cũ 0 / 0. Cùng bàn, bản 89570e1 có trễ: dính 38 và 38 | đạt |
| Thời gian tính p99 | 060434: mới 8,91 / 9,27 / 10,19 / 9,33 ms, cũ 9,21 / 9,22; 060749: mới 7,94 / 7,81 / 7,74 / 7,91, cũ 7,69 / 7,67 → trung vị +1 % và +2 % (1 lần đo +10,6 % lúc tải máy 13) | đạt |

2 × 2 thông số trên cùng 187 cảnh (đều dính 0): 0,08 / 0,5 → nối 32,4 %, sát 61,9 %, phủ cuối 59,0 %, 147 quả nối · 0,08 / 1,0 → 35,0 / 54,4 / 47,4 %, 161 quả · 0 / 0,5 → 51,5 / 73,9 / 27,8 %, 276 quả, hết đường 1 · 0 / 1,0 → 55,9 / 77,0 / 27,7 %, 310 quả. **Không tổ hợp nào đạt cùng lúc gốc nối ≥ 41,5 % và phủ cuối ≥ 54 %**: ngưỡng lợi ích đổi số lượng nối lấy chất lượng. Tắt nhánh rẽ (`rut.re` false): nối 34,1 %, vòng huỷ vì máy khoá 92 thay vì 127, dính 0.
Khác: `kiem_pro --ban-tay` đạt hết (63 dòng, kiem_canh A / B dính 0 / 0, Đinh lướt 1.080 ca hao 0); `--giong` 232748 khác 0; `--ban-ghi` SAI_THAT 0 / 0 / 1 / 0 (ca 060434 giây 45,73 là bom Đinh lướt của trận ghi, bản 89570e1 cũng báo đúng ca đó); 6 ca khoá lô 5 × 10 lượt: dính 0, hết đường 0; `dat_lo` đếm dính khớp 9 trận cũ (4 trận chỉ mất 1 khiên tự động: 132145, 132359, 144738, 150751 → 1 = cờ khiên = túi trừ = bot khai; 5 trận 0), lô 4 ra đúng ca "đủ nối, trượt phủ" (54/129, 37/59, phủ 19/59 SAI); phát lại mở 091251: 2 lần thoát giờ ghi `kim` (`kim_tru` 1), giây 30–54 không mở Đinh lướt, không nối.

Kết quả thô của mọi lần chạy: `do_dac/ban_ghi/kq_buoc0_vong1/` (`tong.py F0 L8D1 L0D5 L0D1 RE0` cộng lại bàn 187 cảnh). Chạy lại (từ `nao_pro/do/`, từng cái một qua `do_dac/nang.sh`, `PYTHONHASHSEED=0`): `canh.py 232433 060434 --buoc 3 --dai 5` + `canh.py 232748 060749 --buoc 3 --dai 5` (thêm `DOI='{"vong.loi_min": 0.0, "vong.du_day": 1.0}'` để đổi thông số, `NAO_CU=<bản đóng băng>` để chạy bản cũ); `tre.py ca`; `tre.py tran 060434` / `--khong-tre`; `tre.py mo 091251 --tu 20 --den 22.5`; `tre.py khoa`; `dien_tap_dinh.py 1000 1160` (~100 phút); `../kiem_pro.py --ban-tay`.

**Biết trước khi đánh**
- Mạng sạch thì bản này = bản 89570e1 + (1) (2) + huỷ vòng rộng hơn: nối sẽ ÍT như lô 5 (bàn 32 %), dễ trượt điều kiện gốc nối ≥ 41,5 %. Đó là hệ quả của mốc 0,08 / 0,5 được giao, không phải lỗi mới.
- Mạng hơi giật (dấu hiệu nhẹ) là ngừng nối 0,5 s: trận kiểu 232433 (12 % giờ bị coi là cũ) sẽ nối ít hơn nữa.
- Chưa làm (P2 của review): Phi tiêu chọn chỗ và bấm dùng chung một phép tính; ép cuối trận tính riêng phần đi vòng; gốc nổ lây. Chưa làm "bật khiên trước khi máy chủ kéo mình vào tia".
- Bàn `tre.py tran`: thùng / món / chỉ số của mình theo bản ghi (bom mình không phá thùng), máy không phản ứng, tắt đồ nên không thử được Đinh lướt (ca đó kiểm ở `kiem_pro --cu`).
- Thư mục scratch chung có file trùng tên module (`ghi.py` cũ): chạy script từ đó với bản đóng băng thì nó bị nạp nhầm. Script đo để thư mục riêng, chạy `python -I`.

**Lệnh đánh lô 7 (3 trận) và chấm** (từ `Bot_auto/`; kiểm game + ô đồ như mục 11 a)
- Đánh: `python3 do_dac/chay_roi.py do_dac/ban_ghi/lo7_pro.log ~/SacNuocAutoClick/.venv/bin/python -u nao_pro/vong_pro.py --choi PID --so 3`. Log in `bản code <dấu>` và sau MỖI trận một dòng `MẠNG SẠCH / KHÔNG SẠCH: trễ khứ hồi p50 / p95 ..., não coi là dữ liệu cũ x %`. Trận đầu KHÔNG SẠCH thì dừng (SIGTERM), đợi mạng ổn rồi đánh lại.
- Chấm: `~/SacNuocAutoClick/.venv/bin/python nao_pro/dat_lo.py GIO1 GIO2 GIO3` (mã thoát 0 đạt, 1 có số sai, 2 thiếu mẫu). Trận nào in `MẠNG KHÔNG SẠCH` (trễ p95 ≥ 100 ms, hoặc lệch p95 ≥ 50 px, hoặc ≥ 5 % giờ bị coi là cũ) thì không tính để xếp hạng bản code. Soi thêm: `grep -c '"sk":"pro_mang"' FILE`, `python nao_pro/mo_tran.py FILE`.

## 13. Lệnh đánh lô + chấm MỚI (20/12/2026 ~15:00; THAY lệnh đánh / chấm ở mục 11 b–c và cuối mục 12)
Hạ tầng làm theo báo cáo soát quy trình (không đổi não). Chi tiết 1 trang: [../../cham/README.md](../../cham/README.md). Mẫu đề bài agent: [../thiet_ke/mau_de_bai.md](../thiet_ke/mau_de_bai.md).
Từ `Bot_auto/`, `PY` = `~/SacNuocAutoClick/.venv/bin/python`:
1. Kiểm máy: `PY nao_pro/truoc_tran.py` (chỉ đọc; tự tìm PID HLM36 qua `command3.txt`; mã 1 = báo người dùng tắt bớt).
2. Đánh 6 trận xen kẽ: `python3 do_dac/chay_roi.py do_dac/ban_ghi/lo8.log PY -u nao_pro/danh_lo.py --cu <commit cũ> --moi cay --ten lo8` (tự kiểm máy, khoá "đang đánh",
   dựng phòng khoá an toàn, cũ / mới xen kẽ, dừng khi trận đầu không sạch, bù tối đa 2; dừng êm bằng SIGTERM).
3. Chấm: `PY cham/bang_diem.py --lo do_dac/ban_ghi/lo_lo8.json` (nhiều thông số + món, cũ / mới cạnh nhau, kết luận theo `cham/quy_tac.json`). `dat_lo.py` giữ để so.
4. Lọc offline (~15 phút, không phải số phải đạt): `python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> 4`.
**Vòng 2a (20/12 ~15:30, sau soi Codex [../phan_tich/20261220_soi_ha_tang.md](../phan_tich/20261220_soi_ha_tang.md)):** mọi đường đánh (`danh_lo`, `vong_pro --choi`, `phong_lo`) dùng CHUNG
`nao_pro/dieu_phong.py` (cổng kiểm nick / kênh / màn / cờ nhường ngay trước từng cú bấm / phím; dựng 1 lần, chỉ chơi trong đúng phòng đã xác minh; dọn có xác nhận) + `nao_pro/choi_lo.py`
(con chơi bản não bất kỳ, không bao giờ dựng phòng) + khoá flock. `vong_pro.py` bỏ `--ten / --kenh / --o-lai / --ke-ban`; `--giu-phong / --cua-so / --dung-khi-bam` không còn tác dụng.
Từ 21/12/2026, có thể đưa game lên trước để xem. Tool chỉ ghi khi game lên trước hoặc hết ở trước. Không đọc được tiêu điểm thì vẫn chạy.
Tránh gõ phím khi xem. Nếu game nhận hướng lạ quá 1 giây, bot nhả phím và chờ 0,4 giây. Nếu vẫn có hướng thì nhường quyền. Để khôi phục cách khoá cũ, đặt `KHOA_KHI_GAME_TRUOC = True` trong `nao_pro/dieu_phong.py`.
HLM36 cỡ 800 soát Thuyền Chiến 15 khi dựng và trước từng F5 bằng `room.olabel` hoặc `room.omap`. Thiếu cả hai mới xét ảnh tên trong phòng, kể cả mẫu `nao_pro/mau/ten_map_leo9_phong_800.png`. Bộ nhớ mâu thuẫn thì chặn.
Mã và lệnh thử từng chốt: [../../cham/README.md](../../cham/README.md) mục 2. Đoạn dưới là bản trước vòng 2a.
An toàn mới trong `vong_pro.py` (cũng dùng khi gọi thẳng): đọc bộ nhớ đúng nick + đúng kênh (`free6`, json 0x7bca38) TRƯỚC cú bấm đầu, sai thì mã 5 không bấm gì; `phong_khoa`
kiểm lại trước nút TẠO PHÒNG; dựng / khoá hỏng thì rời phòng về sảnh; `finally` rời phòng / đóng bảng (trừ khi đang trong trận hoặc người dùng cầm game; `--o-lai` để ở lại phòng);
trận đầu mạng không sạch (`cham/sach_mang.py`) thì dừng (mã 6, `--ke-ban` để bỏ qua); khoá `/tmp/sacnuoc_dang_danh`. Thêm file vào `nao_pro/` làm dấu bản `BAN` của cây làm việc đổi.

## 14. Đo nửa ô gói A (21/12/2026, công cụ đo vòng 6)
Đề bài: [../thiet_ke/de_bai_buoc2_goi_a.md](../thiet_ke/de_bai_buoc2_goi_a.md). Code: `do_dac/do_dinh_luot.py` (kiểu mới `hang cot nemn nemd dk dkl datl noi`, nghĩa từng kiểu ở đầu file), kế hoạch 3 đợt
`do_dac/ke_hoach_do_nua_o.json` (sửa được, không cần sửa code), đọc kết quả `do_dac/doc_do_luot.py`. Từ `Bot_auto/`, `PY` = `~/SacNuocAutoClick/.venv/bin/python`:
- Thử không bấm: `PY do_dac/do_dinh_luot.py --kho [--dot N]` (in kế hoạch, điều kiện, phím + giờ; không nối game, không nạp não). Tự thử: `PY do_dac/do_dinh_luot.py --tu-thu` (game giả + 3 bản ghi `_luot` 19/12; phải ra `SAI 0`).
- Lấy mẫu một lần trước khi đo Rất dễ. Dùng HLM36 ở sảnh Tự do – Kênh 6. Chạy `~/SacNuocAutoClick/.venv/bin/python do_dac/do_dinh_luot.py <PID> --lay-mau-cap`. Công cụ dựng phòng khoá hai máy, chụp sáu cặp ảnh, in bảng điểm rồi dọn về sảnh. Không F5.
- Mở `do_dac/ban_ghi/mau_cap/<ngày_giờ>/`. Đọc chữ vàng trong từng ảnh `*_cua_so.png` để duyệt ảnh `*_bieu_tuong.png` cùng tên của cả hai ô. Tên mốc chỉ là cấp dự kiến. Nếu chữ không rõ hoặc sai cấp, chưa dùng ảnh đó.
- Chép ba biểu tượng 20×20 đã duyệt vào `nao_pro/mau/`, đổi tên thành `level_thuong.png`, `level_de.png`, `level_rat_de.png`. Xem bảng điểm rồi kiểm ngưỡng và biên trong `nao_pro/nguong_cap_may.json`. Thiếu mẫu thì dừng và dọn.
- Khuyên dùng **1 máy Cực khó** vì máy yếu tự chết sớm. Cả năm trận Rất dễ hoặc Thường trên bản 27403e7 đều kết thúc trước giây 70. Trận Cực khó 060913 đủ 180 s.
- Khi chạy thật, dùng HLM36 ở sảnh Tự do – Kênh 6, phòng khoá, qua `vong_pro.choi_that` và cổng như đánh lô. Kiểm trước bằng `PY nao_pro/truoc_tran.py`. Đặt `PY=~/SacNuocAutoClick/.venv/bin/python` và `PID` là PID game HLM36. Chạy từng đợt riêng.
  - Đợt 1 tiếp phần dở bằng `python3 do_dac/chay_roi.py do_dac/ban_ghi/do_nua_o_1e.log "$PY" -u do_dac/do_dinh_luot.py "$PID" 4 1 --dot 1 cuc_kho --da "do_dac/ban_ghi/20261221_*_luot.jsonl.gz"`
  - Đợt 2 dùng `python3 do_dac/chay_roi.py do_dac/ban_ghi/do_nua_o_2.log "$PY" -u do_dac/do_dinh_luot.py "$PID" 4 1 --dot 2 cuc_kho`
  - Đợt 3 dùng `python3 do_dac/chay_roi.py do_dac/ban_ghi/do_nua_o_3.log "$PY" -u do_dac/do_dinh_luot.py "$PID" 4 1 --dot 3 cuc_kho`
  - `--dot` chỉ nhận `rat_de` (mặc định) hoặc `cuc_kho`. `--da` trừ lượt xong theo kiểu và số kể cả khi chạy tay. Chọn mẫu tên đúng đợt vì có mức trùng giữa các đợt. Thứ tự có thể đổi, đừng nối bằng `--tu K`. Lặp cả đợt bằng `--lap L`.
    Dừng êm bằng SIGTERM. Kế hoạch tay như `<PID> 1 1 "nemn:12,hang:8" cuc_kho`. Nếu có `dkl` hoặc `noi` dưới 0,20 s thì chỉ chạy khi thêm `--bo-bac` để xác nhận bỏ kiểm bậc. Cờ này không bỏ điều kiện của `--dot`.
- Đọc: `PY do_dac/doc_do_luot.py do_dac/ban_ghi/<giờ>_luot.jsonl.gz ... [--chi-tiet]` → mỗi phép 1 bảng theo mức + 1 dòng KẾT LUẬN.
- Nếu đứng yên lệch làn ít nhất 1 giây và mọi chốt khác đều đạt, công cụ tự căn trước khi đo. Thiếu đường 6 giây thì thử kiểu khác đủ điều kiện, giữ lượt cũ và thứ tự bậc.
- Bom, tia hoặc máy phá lượt thì đưa lượt về cuối hàng, không cộng lỗi. Lần sau ưu tiên kiểu khác mở được ngay, nhất là `dat` và `datl`. Vẫn giữ điều kiện bậc.
- Khi mở và giữa lượt, chặn bom phủ vùng đo, kể cả nổ dây chuyền. Tầm bằng `min(14, max(tầm né, tầm ước) + 1)`, thiếu ước dùng 14. Xét tường, thùng, lịch nổ của não và cả hai vị trí thân. Vẫn chặn bom cách thân một ô kể cả chéo.
- `bom_la_bo_qua` đếm theo ID. `bom_la_gan` đánh dấu bom cùng hàng hoặc cột nhưng không chạm theo ước tầm. Lượt dính có cờ này ghi NHIỄU, bị loại khỏi bảng, kết luận và `--da`. Dùng `--chi-tiet` để xem từng lượt.
- Dòng `[đo] cuối trận` ghi số mở / xong / bỏ và ba lý do chờ thường gặp nhất. Lượt dở khi hết trận tính vào số bỏ. Số lần chờ tính theo sự kiện ghi được, có gộp lý do lặp trong 5 giây.
- **Mỗi trận chỉ mang 3 Phi tiêu, 3 Bóng điều khiển, 3 Đinh, 2 Khiên tự động**, và 2 món đầu phải nằm ở ô 1–8 (công cụ bấm phím số, không mở bảng V). N6 có 11 cú ném, cần ít nhất 4 trận. Lặp 3 lượt mỗi mức cần ít nhất 11 trận.
  N7 = 3 quả / trận (30 lần `dk` = 10 trận); `hang cot noi dat datl` không tốn món (ước 8–15 lượt / trận loại chờ bom 3 s, ~20 lượt / trận loại `dat`: trận 155115 làm 22). Hết món thì lượt cần món tự lùi, lượt khác làm trước.
- Đã bỏ các lượt đối chứng chắc dính khỏi đợt 1 và 2. Khi đo `noi`, nếu lối rút bị chặn sau Space thứ hai, công cụ đổi lối còn kịp hoặc nhả ngay cho não né.
- **Chỗ kiểu cũ không đúng tên phép đo:** `bang` (bom dưới chân) và `dai` đều có tia ở CẢ HAI ô mình vắt nên chắc dính; "tia ngang chỉ ở hàng mình" (N2) và "tia dọc chỉ ở một cột" (N1) đo bằng `hang` / `cot` (bom cách 3 ô, tự nổ).
- Chốt chặn: chỉ mở lượt khi còn Khiên tự động, đủ ô trống, không bom / tia / máy trong vùng, não không gấp; giữa lượt có gì lạ thì bỏ, nhả phím, trả quyền (`do_luot_bo`); lượt kiểu mới quá 9 s thì bỏ; ném 1 s chưa nổ = ghi hụt rồi trả quyền;
  Bóng điều khiển còn nằm lại (bỏ dở / rơi sai ô) thì công cụ tự Space cho nổ khi mình đã cách hàng và cột của nó ≥ 60 px (`do_luot_don_dk`). Không bao giờ bấm khiên tay, Kim, Lò xo.
  Một lượt hỏng 2 lần SAU khi đã bấm món, hoặc 4 lần vì chính cách làm (không quay được mặt, không tới được chỗ…), thì bị bỏ qua trong trận đó (`do_luot_bo_qua`); quả đích bị đá lăn đi thì bỏ lượt (`bom_bi_day`).
- **Công cụ KHÔNG đo được:** N1 phần "hai cột kề CÙNG nổ bằng 2 tia dọc" (chỉ có đối chứng `dai:20`); N4 (chạy trên ranh), N5 (giữ chỗ lệch); Phi tiêu ném vào bom MÁY, bom đang lăn, cự ly khác 3 ô (có tham số thứ ba `nemn:D:GIU:K`, chưa đưa vào kế hoạch);
  phản ứng của địch; mọi mốc giờ chỉ chính xác tới 1 nhịp mẫu (8–17 ms): xem số THẬT trong kết quả (`giu_that`, `hien_truoc`, `lech`), đừng xem số nhắm. Đường bay Phi tiêu (0x7bd448) có thể không bắt được → "trúng" tính theo tuổi quả đích lúc nổ < 2,85 s.
  Quay mặt trước khi ném dựa vào trường `huong`: nếu thấy nhiều `khong_quay_mat` trong log thì trường đó không đổi khi nhích 1 khung, phải sửa cách quay. Game giả của `--tu-thu` chỉ lọc lỗi phím / chọn ô, KHÔNG phải số đo.
- So kiểu cũ với bản trước (`git show HEAD:Bot_auto/do_dac/do_dinh_luot.py`): chạy cả hai lớp `DoLuot` trong cùng game giả (`chay_gia(ke, lop=...)`), 3 kế hoạch kiểu cũ × 7 tình huống: 21 / 21 cặp chuỗi phím + sự kiện giống hệt.
