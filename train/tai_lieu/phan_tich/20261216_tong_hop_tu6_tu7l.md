# Trúng đầu từ tu6 đến tu7l · 16/12/2026

**35 trận, 70/70 lượt hợp lệ. Bóng máy gây 51 lượt trúng đầu (72,9%), trong đó 40 lượt kẹt hoặc né muộn.** Ưu tiên giữ cửa rút và phát hiện bóng bị che. Riêng đầu trận, **4/5 lượt trúng trước 15 s do bóng mình**, gồm cả 3 lượt tự trúng của BLUEE ở tu7l.

## 1. Nguồn và loại trúng đầu theo bản

Mỗi nick mỗi trận tính một lượt, kể cả được cứu. Đếm **một nguồn và một loại** theo mốc ảnh trong 7 bảng lô. Giữ điểm mới tự chấm (trung bình điểm nick thấp hơn từng trận), chưa tính lại theo ảnh.

| Bản · lô | Điểm mới | Lượt | Máy | Mình | Nick kia | Dây chuyền | Kẹt | Né muộn | Bước vào tia | Đứng vô ích | Khác |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tu6 · [04:33](20261216_lo_043335_tu6.md) · [04:48](20261216_lo_044802_tu6.md) | 23,3 | 20 | 15 | 3 | 1 | 1 | 10 | 5 | 4 | 1 | 0 |
| tu6_2b0 · [05:03](20261216_lo_050331_tu6_2b0.md) · [05:17](20261216_lo_051713_tu6_2b0.md) | 28,0 | 20 | 17 | 0 | 0 | 3 | 7 | 7 | 3 | 1 | 2 |
| tu7 · [05:31](20261216_lo_053126_tu7.md) · [05:45](20261216_lo_054547_tu7.md) | 26,1 | 20 | 12 | 3 | 3 | 2 | 7 | 5 | 4 | 3 | 1 |
| tu7l · [06:00](20261216_lo_060049_tu7l.md) | 16,6 | 10 | 7 | 3 | 0 | 0 | 3 | 3 | 3 | 1 | 0 |
| **Tổng** | | **70** | **51** | **9** | **4** | **6** | **27** | **20** | **14** | **6** | **3** |

Nguồn máy có cả ca tâm bị che. Dây chuyền tính riêng, kể cả ca nghi, dù biết chủ bóng. HLM36 052706 và BLUEE 052707 cùng một trận, cùng chuỗi (4,9) → (2,9) → (2,7), mỗi chặng 2 ô. “Khác” gồm 2 lệch ô đặt và 1 sót bóng nick kia. “Bước vào tia” gồm cả vào trục ngay trước nổ.

## 2. Năm mẫu lỗi lặp nhiều nhất

Đếm lại `quyet_dinh.txt` trên **1.007 khung trong 2 s cuối** đến hết mốc ảnh. Riêng 061236 BLUEE dùng mốc 7,57 s từ màn HLM36, khung BLUEE cuối trước mốc là 7,44 s. Mỗi mẫu tính một lần mỗi lượt, các mẫu có thể trùng nhau. B = BLUEE, H = HLM36. Ô (cột,hàng) từ 0.

| Mẫu và cách đếm | tu6 | tu6_2b0 | tu7 | tu7l | Tổng | Ví dụ |
|---|---:|---:|---:|---:|---:|---|
| Mất đường rút ít nhất một khung `ket` | 15 | 13 | 13 | 6 | **47/70** | 043640 H trú (12,7), máy khóa (12,8), kẹt từ 25,20 đến 28,07 s. |
| Cảnh báo tại thân trống hoặc còn dư giờ ở khung cuối | 13 | 13 | 13 | 6 | **45/70** | 051403 B qua (12,6), tia tới 32,65 s khi `te` còn 2,07 s. Tới 32,83 s vẫn báo 1,89 s. |
| Nhấp căn tâm `xung_tam` ≥2 lần | 9 | 11 | 12 | 8 | **40/70** | 060921 B nhấp lên 8 lần trong 39,42–40,75 s, chân vẫn ở hàng 12, chưa qua (7,11). |
| Phải dùng đường thoát gấp `lan2=thoat` | 6 | 13 | 6 | 4 | **29/70** | 051713 B từ (4,6) quay lại (5,6) lúc 51,88 s, đúng cột nổ lúc 52,78 s. |
| Vẫn làm việc thường khi `te` trống trong 1 s cuối, như nhặt, đi đặt, tuần, lắc hoặc đứng | 8 | 7 | 8 | 4 | **27/70** | 044220 B nhắm đặt tại chính ô bóng (4,7) lúc 24,41 s, thấy khiên lúc 24,66 s. |

Chỉ **27/47** lượt báo kẹt có kẹt là lỗi chính. **25/29** lượt thoát gấp cũng báo kẹt. Trong 45 lượt cảnh báo lệch, `te` (giây tới nổ ở thân) trống 18, dương 27. Khi vòng khiên hiện, hạn cũ có thể đã mất hoặc đồng hồ đã chuyển sang quả khác.

## 3. Năm sửa đổi theo tác dụng dự kiến

Đối chiếu [công tắc tu8](../../chung/hang_so.py) và [số đo](../../GHI_CHU.md). **Đã nhắm** nghĩa là có xử lý trong tu8, hiệu quả còn phải đo trên lô thật.

| Ưu tiên | Việc cần làm | Tu8 đã nhắm | Phần còn thiếu |
|---|---|---|---|
| 1 | Giữ cửa rút trước khi vào hốc hoặc đặt bóng (47 lượt mất đường) | NE3 · `NE_BIEN_BAC` thử biên 0,60 → 0,35 → 0,15 → 0,05 s khi đang nguy, chỉ lấy đường tới ô sạch. | Thử trước tình huống máy bịt cửa trong 1 s. Hai ô trú chung cửa chỉ tính một lối. Dạt sớm khi còn đường. `CANH_CUA` và `DAT_TRANH_BONG` đang tắt. |
| 2 | Giữ dấu bóng khuất và ưu tiên nước thật (45 lượt cảnh báo lệch) | Đã có `BONG_LE`, `BONG_DOI`, `LICH_TIA`, `BONG_LEGO`. `LEGO_T0` lùi 0,9 s cho lego không ghép được với lần đặt. | Ghép tâm, giờ, tầm từ cả hai màn. Chặn tạm tâm nghi trên đường, tính lại chuỗi khi thùng vỡ. 055113 H nhắm (8,3) lúc 48,84 s dù B thấy bóng từ 47,36 s. |
| 3 | Thoát khỏi trục trước khi căn tâm (40 lượt nhấp lặp, 31 lượt lặp ngay khi né) | NE3 · `NE_GIU_PHIM` bỏ xung giữa đường né, đổi lối nếu giữ 0,4 s mà tiến <0,1 ô. | Đo đoạn trôi sau đổi hướng, xử lý xung lặp cả lúc đi đặt. 053333 B nhấp 10 lần ở (2,8) từ 33,89 đến 35,58 s. |
| 4 | Tránh quay lại trục nổ khi thoát gấp hoặc trở lại farm (29 và 27 lượt) | NE3 · `NE_CAM_KET` ưu tiên đường tránh tia sắp nổ, giữ đích còn an toàn trong 0,6 s đầu trừ khi có đường tốt hơn rõ rệt. | Kiểm cả thân, bước chờ, lắc và mọi đợt tia ở `tim_thoat`. Nếu bộ phanh bác bước đầu, tìm hướng khác ngay. |
| 5 | Chặn tự nhốt và quay vào đuôi tia (9 lượt tự trúng, B chiếm 7) | `LEGO_T0` lấy giờ gốc bóng mình = bấm + 0,4 s. `TAM_MINH` **3 → 2 ô mỗi phía cho cả hai nick**, +1 mỗi bình Nước. | Nếu sau 0,5 s vẫn trôi, hủy đặt hoặc thử cả ô kề. Kiểm tâm thật và đợi hai ảnh sạch trước khi mở lại ô. `TIA_DAI` đang tắt. |

**Cả 3 ca tự trúng tu7l đều cách tâm 1 ô**, trong tầm thật 2 ô. B 060049 mất đường sau đặt (12,11). B 060635 và 061236 trôi vào (2,12) cạnh bóng (1,12). Nước còn sau lệnh đặt 3,75 và 3,68 s, quá mốc cũ 3,55 s. [Đo riêng 29 quả](../../../CO_CHE.md) thấy 24 quả còn tia sau mốc này.

## 4. Theo dõi lô tu8

- **Kết quả** · Ghi riêng từng lô 5 trận và từng nick. So sau ≥10 trận cùng cấu hình với tu7 (26,1) và tu6_2b0 (28,0). Hai lô tu7 lệch 10 điểm, tu7l mới có 5 trận. Theo dõi điểm mới, số trận cả hai sạch (đích 10/10), lượt trúng trước 15 s (5/70) và trước 30 s (17/70). Bỏ cặp có điểm NA khỏi trung bình, báo số cặp còn lại.
- **Né** · Đếm lại 5 mẫu trên theo tỷ lệ mỗi lượt trúng đầu. Tách từng bậc biên, số lần ra khỏi trục trước nổ, số lần đổi đích ≥2 lần trong 2 s (20/70 lượt cũ), giữ 0,4 s không tiến và trượt quá chỗ rẽ >0,35 ô. Đối chiếu cả số trúng trên tổng lượt để tránh kết luận từ riêng các ca còn lỗi.
- **Nhìn và tính giờ** · Ghi tâm lệch ≥1 ô, sai số giờ nổ dự báo so với tia đầu, tỷ lệ còn nước sau khi mở ô và số lượt tự trúng mỗi nick. So ảnh hai màn khi `te` trống hoặc dương, giữ riêng mốc tự chấm và mốc ảnh. Ví dụ 060921 H trúng lúc 62,43 s, máy chấm 100,9 s.
- **Di chuyển và farm** · Theo dõi giây húc, % đứng vô ích, giây tới quả đầu, bóng/phút và bóng trong 30 s đầu. Kiểm xem giảm tự trúng có đi kèm giảm đặt bóng hay không.
