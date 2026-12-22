# Bot né trúng lần đầu thế nào? · Thuyền chiến 15 · Tối 16/12/2026

**Hay gặp nhất là đang né nhưng kẹt đường, trúng bóng máy — 76/219 lần (34,7%).** Trong 76 ca này, 65 có cả nhãn né muộn, 38 có chuỗi kẹt → né → kẹt, 36 có cả hai dấu hiệu. Riêng 30–60 s có 39 ca, trong đó 32 ca kèm né muộn.

## 1. Đếm theo lần trúng đầu

Chỉ đọc chữ trong 44 tóm tắt lô và 44 tệp `_bo_lo.md`, 220 lượt riêng phòng. HLM36 214706 ghi “không trúng”, còn 219 lần tính điểm (203 khiên, 13 Kim, 3 pet). Bỏ các mốc NGHI. Mỗi lượt chỉ tính một lần theo thứ tự **kẹt → né muộn → trượt → khác**. Nếu đếm cả nhãn đi kèm thì có 134 né muộn (93 kèm kẹt) và 8 trượt. “Khác” là dấu `-` ở cột lỗi.

| Loại | Nguồn | Lần | 0–30 s | 30–60 s | 60–90 s | >90 s | Việc lúc trúng |
|---|---|---:|---:|---:|---:|---:|---|
| Kẹt | Máy | 76 | 22 | 39 | 12 | 3 | 76 né |
| Kẹt | Mình | 24 | 12 | 10 | 2 | 0 | 24 né |
| Kẹt | Không rõ | 12 | 3 | 5 | 3 | 1 | 11 né, 1 đứng |
| Kẹt | Dây chuyền | 7 | 3 | 3 | 1 | 0 | 7 né |
| Né muộn | Máy | 20 | 9 | 5 | 4 | 2 | 19 né, 1 farm |
| Né muộn | Mình | 7 | 6 | 1 | 0 | 0 | 7 né |
| Né muộn | Không rõ | 14 | 10 | 2 | 2 | 0 | 12 né, 2 đứng |
| Trượt | Máy | 2 | 0 | 1 | 1 | 0 | 2 né |
| Trượt | Mình | 1 | 1 | 0 | 0 | 0 | 1 đi |
| Khác | Máy | 35 | 12 | 13 | 9 | 1 | 30 né, 3 đứng, 2 farm |
| Khác | Mình | 5 | 4 | 1 | 0 | 0 | 2 né, 3 đứng |
| Khác | Không rõ | 9 | 4 | 3 | 2 | 0 | 4 né, 3 farm, 2 chưa rõ |
| Khác | Dây chuyền | 7 | 5 | 2 | 0 | 0 | 7 né |
| **Tổng** | | **219** | **91** | **85** | **36** | **7** | **201 né, 9 đứng, 6 farm, 1 đi, 2 chưa rõ** |

Tổng theo loại gồm **119 kẹt, 41 né muộn, 3 trượt, 56 khác**. Theo chủ bóng có **133 máy, 37 mình, 49 chưa rõ** (35 ghi không rõ và 14 dây chuyền tách riêng ở bảng).

## 2. Năm kiểu nhiều nhất theo loại và nguồn

B = BLUEE, H = HLM36. Sáu chữ số là giờ bắt đầu trận, số giây tính từ đầu trận.

| Kiểu | Dấu hiệu | Ví dụ |
|---|---|---|
| **1. Kẹt, bóng máy (76)** | Cả 76 đang né. Có lúc đường rút chỉ còn một lối hoặc bot húc vật cản. | [H173147](../tom_tat/20261216_172407_20261216_173147_hlm36_tc15_bo_lo.md) kẹt ô (2,7) lúc 18,7 s, trúng 19,6 s. [B201636](../tom_tat/20261216_201435_20261216_202236_bluee_tc15_bo_lo.md) đang tới chỗ đặt thì húc lúc 36,5 s, chuỗi né → kẹt → né → kẹt, trúng 38,8 s. |
| **2. Bóng máy, thiếu nhãn lỗi (35)** | 30 đang né, 7 có chữ `ket` trong chuỗi việc dù cột lỗi trống. | [H194542](../tom_tat/20261216_194542_20261216_195548_hlm36_tc15.md) kẹt → né, trúng 33,0 s. [B183450](../tom_tat/20261216_183017_20261216_183931_bluee_tc15.md) hai lần đi tới chỗ đặt rồi né, trúng 37,5 s. |
| **3. Kẹt, bóng mình (24)** | 21 kèm né muộn, 22 trúng trước 60 s. | [H205031](../tom_tat/20261216_204203_20261216_205031_hlm36_tc15_bo_lo.md) đặt 24,2 s → húc → kẹt 26,9 s → trúng 27,6 s. [B222251](../tom_tat/20261216_221847_20261216_222655_bluee_tc15_bo_lo.md) đặt 14,4 s → kẹt ở đích rút (11,5) lúc 15,4 s → trúng 18,1 s. |
| **4. Né muộn, bóng máy (20)** | 19 đang né, 1 đang farm. Cả hai ví dụ đều chuyển qua lại giữa tuần tra và né. | [H210638](../tom_tat/20261216_205616_20261216_210638_hlm36_tc15.md) trúng 47,6 s và [B213913](../tom_tat/20261216_213623_20261216_214446_bluee_tc15.md) trúng 41,2 s. |
| **5. Né muộn, nguồn không rõ (14)** | 10 trúng trước 15 s, cả 10 có lắc. Trong đó 7 trúng sau quả đầu 3,4–3,7 s. Chỉ trùng thời điểm, chưa đủ gán bóng mình. | [B175142](../tom_tat/20261216_175142_20261216_175851_bluee_tc15.md) quả đầu 5,2 s → trúng 8,7 s. [H221729](../tom_tat/20261216_220718_20261216_221729_hlm36_tc15.md) 3,7 s → 7,4 s. Cả hai đều lắc → né → lắc → né. |

## 3. Kẹt sau việc gì?

- **Chủ yếu sau né.** Trong 119 ca, 118 đang né khi trúng. Xét ngay trước chữ `ket` cuối trong chuỗi việc, có **88 né, 7 lắc, 2 yên, 1 tuần tra, 21 thiếu bước trước**. Có 53 chuỗi chứa kẹt → né → kẹt.
- **Đặt, farm, nhặt** xuất hiện sớm hơn trong chuỗi. Không thấy đặt hay nhặt ngay sát trước `ket` cuối. Có 4 lần đặt → né → kẹt, 1 lần tới chỗ đặt → né → kẹt và 1 lần nhặt → lắc → né → kẹt ([B204544](../tom_tat/20261216_204341_20261216_205425_bluee_tc15.md)). Chuỗi ngắn nên không biết đầy đủ việc trước khi né. Có 5 lượt trúng trước cả mốc đặt quả đầu.
- **Cơ hội bỏ lỡ** ghi 22 lần né vào ngõ cụt cả trận. Chỉ 7 lần ghi kẹt ở ô có 0–1 lối trong 3 s trước trúng đầu, cả 7 đều mang nhãn kẹt. Ba lần có ghi đặt bóng ngay trước khi kẹt ([B194323](../tom_tat/20261216_193135_20261216_194323_bluee_tc15_bo_lo.md), H205031, B222251). Không cộng các cảnh báo này hay 7 lần “hốc kín không đặt” vào số trúng.
- **Chết gốc** ghi kẹt ở 136/219 lượt, hết Kim ở 159. Chỉ 74/119 ca kẹt lúc trúng đầu cũng ghi kẹt ở chết gốc, 17/119 còn ghi “không chết”.

## 4. Khác biệt theo bản

Mẫu số là số lần trúng đầu từng bản. tu11_kobong có 29/30 lượt ghi trúng. Hai cột cuối là các nhóm con.

| Bản | Trúng | Kẹt | Né muộn | Trượt | Khác | Kẹt, bóng máy | Trúng bóng mình |
|---|---:|---:|---:|---:|---:|---:|---:|
| tu10b | 20 | 9 (45%) | 5 | 0 | 6 | 4 | 4 |
| tu11 | 55 | 31 (56%) | 9 | 0 | 15 | 21 | 9 |
| tu11_kolac | 80 | 46 (58%) | 15 | 1 | 18 | 28 | 19 |
| tu11_kobong | 29 | 13 (45%) | 7 | 0 | 9 | 10 | 1 |
| tu12 | 35 | 20 (57%) | 5 | 2 | 8 | 13 | 4 |

**Kẹt đứng đầu cả năm bản.** Tắt lắc vẫn kẹt 58%, sát tu11 và tu12. Khác biệt rõ nhất ở nguồn bóng mình, từ 19/80 (24%) ở tu11_kolac xuống 1/29 (3%) ở tu11_kobong. Số lượt mỗi bản khác nhau và tu11_kobong tắt hai phần nhận diện bóng. Chưa đủ bằng chứng để kết luận bot tự nhốt ít hơn.
