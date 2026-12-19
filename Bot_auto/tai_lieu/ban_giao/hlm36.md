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
