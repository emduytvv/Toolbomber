# Thấy bóng đúng giờ mà vẫn trúng: vì sao (tu3–tu6, 16/12/2026)

Đo offline (không bấm, không chạy game). Script + cache: `/private/tmp/claude-501/s/446732646528/scratchpad/do_ne/` (`trich2.py` phát lại não tu6 lấy `thay` / `hop` / nước từng khung; `hits.py` lập ca; `mo_phong.py` + `analyze.py` mô hình thoát theo thời gian; `frames.py` mức khung; `bao_cao.py`, `fr_bao.py`, `fr2.py`, `vd.py` ra bảng). Bản não để phát lại: bản chụp tu6 (`do_ne/train`); quyết định / phím / vị trí LÀ CỦA TRẬN THẬT (quyet_dinh.txt + lenh.jsonl).

## 0. Cách đo và giới hạn (đọc trước)
- Ca = lần trúng chắc (cham_diem) mà `kiem_phu_bong_hit` xếp `thay_dung_gio` (Ban nhận bóng, t0 cách tia 2,4–3,9 s): **121 / 221 lần trúng** của 25 trận × 2 nick (tu3 28, tu4 24, tu5 22, tu6 47), trúng đầu **15 / 47**. (Lô tu3–tu5 riêng: 74/129 như GHI_CHU.)
- "Có đường thoát" = tìm kiếm theo thời gian (bước 0,05 s) trên bàn thật: tường + thùng (`hop` lúc đó) + bóng đã nhận làm vật cản; tia = mọi vệt nước quan sát (kể cả tia xuất hiện SAU lúc nhận bóng, tức biết trước tương lai), lấp chỗ nhân vật che nước, thân p ± 0,3 ô, trễ phản ứng 0,1 s. Biến thể: A = mọi tia, K = chỉ tia của bóng có trước lúc nhận, E0 = chỉ tia của 1 quả gây.
- **Tốc độ: 5 ô/s (BLUEE), 6,5 ô/s (HLM36)** theo CO_CHE.md (0,2 / 0,15 s/ô, đo lại 15/12), KHÔNG phải 0,5 s/ô như đề bài (số cũ đã đính chính). Tốc thật đo trong cửa sổ: trung vị 5,3–5,4 ô/s, p90 6,9–7,5 (khớp).
- Ngày giờ: nhận bóng `Trec` (khung đầu Ban có bóng, = t0 + trễ nhận), tia nổ `tex` (khung đầu có nước ở ô bóng), lúc trúng `t_hit` (thân chạm nước). Nhãn "tia" là suy ngược từ ảnh, không phải đáp án game. **22 / 121 ca (18 %) "P4": thân lúc trúng cách tia của quả đã chọn ≥ 1 ô → quả gây thật có thể là quả khác, ca không quy được** (HLM36 nhiều: 18, BLUEE 4).

## 1. Phễu (tu3–tu6, 221 lần trúng chắc)
thấy đúng giờ 121 (trúng đầu 15) · thấy nhưng t0 muộn 10 · thô thấy Ban bỏ 36 (đầu 10) · bị che 28 (đầu 10) · không rõ 12 (đầu 5) · khối xanh 6 (đầu 5) · không nước 8 (đầu 2). Cảnh báo (nhận bóng → tia tới) trung bình **2,15 s**, chỉ 8 ca < 1,5 s; trễ nhận (t0 → nhận) TB 0,79 s, 31 ca > 0,8 s, 20 ca > 1,2 s.

## 2. Phân loại 121 ca (lớp loại trừ nhau)
| Lớp | Nghĩa | Số ca | % tất cả | Trúng đầu (/15) |
|---|---|---|---|---|
| B1 | Kẹt từ trước: không còn đường lúc nhận bóng (ngõ cụt 4, bị 2+ bóng / thùng kẹp 2) | 6 | 5 % | 2 |
| B2 | Có đường lúc nhận, bị chặn sau (bóng mới / máy) | 1 | 1 % | 0 |
| **P1a** | Đứng TRONG tia suốt cảnh báo, não báo **KẸT** (≥ 40 % khung `ket`) dù thật còn đường | **28** | **23 %** | 2 |
| P1b | Trong tia suốt cảnh báo, có kế hoạch né (`ne`) mà không ra được (không nhích / đổi đích / chậm) | 16 | 13 % | 3 |
| P1c | Trong tia suốt cảnh báo, chưa né (việc khác: tuần, đặt…) | 4 | 3 % | 2 |
| **P2 né** | Ra khỏi tia rồi **quay lại vào** lúc đang `ne` (lắc, đường né đi xuyên tia) | **17** | **14 %** | 1 |
| P2 khác | Ra rồi quay lại lúc farm / tuần / `ket` | 2 | 2 % | 0 |
| **P3 né** | Đứng ngoài tia rồi **bước vào** lúc đang `ne` | **19** | **16 %** | 3 |
| P3 khác | Đứng ngoài rồi bước vào lúc farm / tuần / `ket` | 6 | 5 % | 0 |
| P4 | Không quy được quả gây (đo lệch) | 22 | 18 % | 2 |
Theo nick: BLUEE 53 ca (P1a 13, P2né 11, P3né 6, P1b 7, P4 4) · HLM36 68 ca (P1a 15, P3né 13, P1b 9, P2né 6, P4 18).

Số liệu mức khung (1706 khung trong cửa sổ cảnh báo, 119 ca):
- Khung não báo `ket` 426: **thật còn đường 285 (67 %) với biên chỉ 0,05 s + trễ 0,1 s; 230 (54 %) khi cộng biên 0,25 s; 174 (41 %) khi cộng 0,5 s** (não dùng `BIEN_NO` 0,6 + `TIA_LAU` 0,6). 53 / 119 ca có ≥ 1 khung `ket` mà còn đường với biên 0,25 s.
- Khung `ne` có kế hoạch phải ĐI (ô khác ô đang đứng) 909: **340 (37 %) không nhích ≥ 0,15 ô trong 0,3 s sau**, trong đó 281 lúc thật còn đường. Chia: 141 khung KHÔNG có lệnh phím (`tha_phim`: nhả phím giữa lúc né, 243 khung `tha_phim` tổng), 199 có lệnh phím mà vẫn đứng (63 là `bam_phim` tap, 136 là giữ phím; `xung_tam` 63, `thoat_o_cam` 44, `can_tam_bo` 22).
- Đảo chiều chuyển động ≥ 2 lần trong cửa sổ: 57 / 121 ca. Từ khung `ne` đầu tới lần ra khỏi tia đầu tiên: trung vị 1,24 s (đủ để đi 6 ô).

## 3. Ba ca điển hình mỗi lớp (trận, giây, ô). Trận = `du_lieu/ghi/20261216_<giờ>_<nick>_tap_boss`
- **B1** · 034857 HLM36: bóng (5,1) thấy 25,7 s (t0 24,0: nhận trễ 1,7 s), tia 27,9 s, đứng ô (6,0) hàng 0, 10 khung `ket` · 035117 BLUEE: bóng (5,2) thấy 75,8 s, tia 77,7 s, đứng (8,2), 7 `ket` · 030524 BLUEE: bóng (4,5) thấy 116,1 s, đứng (8,5), 3 bóng máy (13,4) (9,5) (4,5) nhận 115,2–116,1 s (t0 114,5–115,5): bị 2+ bóng máy kẹp, cửa đóng ~1 s trước khi nhận kịp.
- **B2** · 035117 BLUEE: bóng (6,3) thấy 68,6 s, tia 71,3 s (còn đường lúc nhận, bị chặn sau).
- **P1a** · 035117 HLM36: bóng (0,2) thấy 34,2 s, tia 37,2 s, đứng (0,3) cả 3 s, 14 khung `ket` (12 trong đó thật còn đường), 0 khung `ne` · 044220 HLM36: bóng (14,6) thấy 41,6 s, tia 44,0 s, 12 `ket` (10 còn đường) · 030738 HLM36: bóng (9,11) 52,8 s.
- **P1b** · 031053 BLUEE: bóng (8,3) 80,1 s, tia 82,9 s, đứng (9,3), 19/20 khung `ne`, đổi đích 7 lần, đảo chiều 3 · 045055 BLUEE: bóng (2,11) 108,3 s, tia 110,6 s, 19/20 `ne`, đổi đích 7 lần · 024058 BLUEE: bóng (4,10) 78,6 s.
- **P1c** · 031407 HLM36: bóng (3,10) 25,1 s, tia 27,2 s, 0/16 khung `ne` (đang làm việc khác) · 023744 BLUEE: bóng (9,5) 89,8 s · 024413 BLUEE: bóng (12,11) 25,1 s.
- **P2 né (lắc)** · **023440 BLUEE (3,8): bóng của chính nó** đặt 46,6 s (Space), nhận 47,1 s, tia 49,9 s, cảnh báo 2,83 s. Đứng (2,8) sát bóng; 47,1–48,2 s chỉ tap trái `xung_tam` 0,04 s mỗi 0,19 s, x kẹt 2,9, không nhích 1,1 s; 48,5 s ra (2,9) rồi 49,27 s đích đổi lên (2,7), 49,56 s đích đổi xuống (2,9), 49,93 s bị tia (y 8,62 vừa quay lại hàng 8). Hai lối lên / xuống đối xứng, mỗi khung đổi một lần · 031407 BLUEE: bóng (12,5) 46,0 s, tia 49,0 s, đảo chiều 5 lần · 024413 BLUEE: bóng (0,3) 99,8 s, tia 102,7 s, đổi đích 8 lần.
- **P3 né** · 043335 HLM36: bóng (3,11) 65,4 s, tia 67,7 s, bước vào tia lúc `ne` 67,71 s · 044351 HLM36: bóng (5,5) 68,1 s, tia 70,5 s, vào tia 70,69 s lúc `ne` (đích đổi 7 lần) · 045055 HLM36: bóng (12,0) 35,7 s, vào tia 39,18 s lúc `ne`.
- **P3 / P2 khác** · 035117 BLUEE: bóng (9,5) 84,8 s, vào tia 88,23 s lúc `tuan` · 031053 BLUEE: bóng (10,4) 112,2 s, vào tia 114,16 s lúc `tuan` · 030738 BLUEE: bóng (3,3) 156,3 s, vào tia 157,04 s lúc `ket`.

## 4. Trả lời ba câu hỏi
(a) **Lúc thấy bóng có đường thoát không?** Có ở 114 / 121 ca (94 %) (B1 + B2 chỉ 7 ca, 6 %; trúng đầu 2 / 15). B1 điển hình: máy đặt 3–4 quả trong ~1 s, Ban nhận bóng trễ 0,6–1,7 s (t0 sớm hơn nhận) nên cửa thoát đóng trước khi não thấy; 4 ca ngõ cụt hình học (hàng 0, góc). Với 114 ca còn đường: não chọn / làm sai ở 3 chỗ: (1) báo kẹt giả (P1a 23 %), (2) có kế hoạch mà không rời tia được hoặc quay lại / bước vào tia lúc đang né (P1b + P2né + P3né = 52 ca, 43 %), (3) trễ quyết định không phải vấn đề lớn: khung `ne` đầu trung vị cùng lúc t0 (0,0 s), p90 1,0 s.
(b) **Thực hiện:** 37 % khung `ne`-có-kế-hoạch không nhích trong 0,3 s; 141 khung không có lệnh phím (nhả phím), 199 có lệnh mà vẫn đứng (`xung_tam` tap 0,04 s mỗi khung 0,14–0,19 s không đủ đẩy, 023440 BLUEE đứng 1,1 s). Tốc thật khớp 5–6,5 ô/s nên không phải do giả định tốc. Chưa đo trượt ô / quãng trôi riêng (cần giữ phím có kiểm soát trong game).
(c) **Dự báo giờ nổ sai** (t0 + 2,85 s so với tia nổ thật): nổ SỚM hơn dự báo > 0,3 s ở 12 / 121 ca (10 %), > 0,45 s 4 ca, > 0,6 s 3 ca (BIEN_NO 0,6 che gần hết); nổ MUỘN hơn dự báo > 0,3 s ở 23 ca (an toàn phía dự báo). Dây chuyền nghi ngờ (bóng cùng hàng / cột nổ ~ lúc tia nổ, khác giờ tự nhiên) 9 ca. → không phải nguyên nhân chính.

## 5. Ba thay đổi thuật toán có tác dụng lớn nhất (ước theo lớp, mọi số phải kiểm bằng phát lại / trận thật)
1. **Cam kết đường né + không bước / quay lại vào tia lúc đang né** (P2né + P3né = 36 ca = 30 %; trúng đầu 4 / 15). Giữ đích đã chọn tới khi tới nơi (hysteresis ≥ 0,6 s, không đổi sang đích đối xứng), cấm bước vào ô trong tia của quả đã nhận kể cả khi đường "ngắn hơn"; khi 2 lối bằng nhau chọn lối xa tia hơn / tránh lối ngược hướng đang đi. Ước cứu được 18–25 ca (15–20 %).
2. **Hết `ket` giả: tìm đường theo bậc biên** (P1a = 28 ca = 23 %; 26 ca có ≥ 1 khung thật còn đường với biên 0,05 s, 20 ca với biên 0,25 s). Thay vì báo `ket` khi không có đường với `BIEN_NO` 0,6, thử lần lượt 0,6 → 0,35 → 0,15 và chọn đường có biên lớn nhất (tim_thoat hiện chỉ chạy khi te < `KET_TE_MAX`); ngay khi nhận bóng còn ≥ 2 s thì rời hàng / cột bóng trước (vì thân đứng trong tia suốt cảnh báo ở 48 / 121 ca). Ước cứu 12–18 ca (10–15 %).
3. **Thực hiện: không nhả phím / không tap `xung_tam` khi đang né, phát hiện "lệnh phím mà không nhích" sau 0,25 s → đổi ô / hướng ngay** (P1b + P1c = 20 ca = 17 %; trúng đầu 5 / 15; 37 % khung `ne` đứng). Khi te < 1,5 s: giữ phím liên tục tới giữa ô đích, tắt `xung_tam` / `can_tam_bo` / `phanh_tam` (chỉ phanh lúc tới đích). Ước cứu 10–14 ca (8–12 %).
Thêm (nhỏ): nhận bóng sớm hơn / tránh ngõ cụt khi có ≥ 2 bóng máy trong 1 s (B1 + B2 7 ca, 31 ca nhận trễ > 0,8 s, giữ ≥ 2 lối thoát khi máy gần) ≈ 3–5 ca; farm / tuần bước vào tia quả đã nhận (P2 / P3 khác 8 ca) cần chốt chặn trước mọi bước đi. Ba thay đổi trên phủ tối đa 84 / 121 ca (69 %); ước thực tế 40–57 ca (33–47 %) cứu được; với trúng đầu 15 ca: lớp 1 + 2 + 3 = 4 + 2 + 5 = 11 / 15 ca, ước cứu 5–8.

## 6. Việc tiếp cho agent sửa code (không làm ở đây)
- Chạy lại `do_ne/analyze.py` + `bao_cao.py` trên lô tu7 (cần `trich2.py` cho trận mới) để so TRƯỚC / SAU cùng 6 lớp; điểm mốc: P1a 28, P2né + P3né 36, P1b + P1c 20, khung `ket` thật còn đường 67 %, khung `ne` không nhích 37 %.
- Cần đo thêm trong game (người dùng cho phép): `xung_tam` tap 0,04 s có dịch ô không, trễ phím → nhúc nhích, quãng trôi.
