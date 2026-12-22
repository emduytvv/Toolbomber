# Né tối 16/12/2026 · Đề xuất chờ người chơi duyệt

**Ưu tiên giữ lối rẽ còn kịp, bỏ ngay cửa đã tắc.** Trong [219 lần báo trúng đầu](20261216_toi_tong_tom_tat.md), 119 ghi kẹt. Trong đó 118 đang né và 53 lặp kẹt → né → kẹt. Riêng ca 03 còn đường xuống nhưng bot bác bước né **25/27 khung**.

## 20 ca thuộc kiểu nào?

Mỗi [thư mục](../../du_lieu/phan_tich_chet_1612/danh_sach.md) tính một lần theo mốc chấm đầu. Hai chữ số đầu là mã ca.

| Kiểu gốc | Số ca và nhãn cụ thể | Ví dụ thư mục | Ước thô trong 219 |
|---|---|---|---|
| 1 · Bỏ dở đường rút còn kịp | **3** · 01 phanh giữa đường, 03 bỏ đường sau đặt, 04 bỏ lối rẽ xuống | [03_ket_20261216_200512_hlm36](../../du_lieu/phan_tich_chet_1612/03_ket_20261216_200512_hlm36/ca_phan_tich.md) | ≈57 (26%) |
| 2 · Chọn lối cụt hoặc cố qua cửa bị chặn | **4** · 02 vào hốc, 06 đích có thùng X, 07 đích có bóng, 12 cố rẽ vào cửa tắc | [07_ket_20261216_193922_hlm36](../../du_lieu/phan_tich_chet_1612/07_ket_20261216_193922_hlm36/ca_phan_tich.md) | ≈41 (19%) |
| 3 · Tính sai ô hoặc giờ tia tới | **3** · 05 quay lại hàng sắp nổ, 08 nhầm ô đặt, 09 chờ trên cột tia | [08_ne_muon_20261216_210004_bluee](../../du_lieu/phan_tich_chet_1612/08_ne_muon_20261216_210004_bluee/ca_phan_tich.md) | ≈16 (7%) |
| 4 · Lắc, trượt hoặc đổi việc đưa chân vào tia | **5** · 10 lắc chạm, 13 tuần trượt, 14 rời ô trú vào tia mình, 15 trượt qua chỗ rẽ, 16 đi đặt vào tia đang lan | [16_truot_20261216_215350_hlm36](../../du_lieu/phan_tich_chet_1612/16_truot_20261216_215350_hlm36/ca_phan_tich.md) | ≈11–12 (5%) |
| 5 · Nhận diện sai vị trí mình | **1** · 17 mất dấu mép trên | [17_khac_20261216_181000_bluee](../../du_lieu/phan_tich_chet_1612/17_khac_20261216_181000_bluee/ca_phan_tich.md) | ≈4–5 (2%) |
| 6 · Chấm nhầm hoặc nghi nhầm khiên | **4** · 00, 11, 18 nghi, 19 sai mốc đầu | [19_khac_20261216_200945_hlm36](../../du_lieu/phan_tich_chet_1612/19_khac_20261216_200945_hlm36/ca_phan_tich.md) | ≈11–12 (5%) kể cả nghi |

**Cách ước.** Đếm một lần theo thứ tự 119 kẹt → 41 né muộn → 3 trượt → 56 khác. Không cộng lại 93 ca vừa kẹt vừa muộn.

Chia theo tỷ lệ mẫu trong từng nhóm gốc có ≥2 ca mẫu (kẹt máy 76, kẹt mình 24, muộn máy 20, muộn mình 7, khác chưa rõ nguồn 9). Ví dụ kiểu 1 ≈ 76 × 2/3 + 24 × 1/4. Đếm trực tiếp cả 3 ca trượt. Hai nhóm chỉ có một mẫu thì chỉ tính chính ca đó (00, 19). **Ước được 141/219, còn 78 chưa quy gốc.** Mẫu nhỏ và chọn lọc, chỉ dùng để xếp ưu tiên.

## Bốn thay đổi theo thứ tự nên làm

Nối tiếp [tư duy hiện có](../TU_DUY_CHOI.md) và [luật đã chốt](../NGUOI_DUNG_CHOT.md). Ngưỡng dưới đây để thử. Đo lỗi trên số cơ hội của từng nick, không có mẫu thì chưa kết luận.

**1 · Rẽ cho hết.** Ca 04 còn 0,97 s để từ (6,4) xuống (6,5) mà lại quay phải.

- Bước trên `duong` bị bác → so ngay đi tiếp, rẽ và phanh. Mỗi bước lấy giờ tia tới sớm nhất theo `dh` trừ giờ cả `than` ra hết ô, tính cả trễ và biên. Giữ lối cũ nếu mọi bước còn dư giờ và sạch nước. Nếu phải đổi, so bước gấp nhất của mỗi đường an toàn, chọn bên dư giờ hơn.
- **Đạt** khi còn đường rút kịp mà không lần nào đứng ≥0,5 s hoặc quay lại hàng sắp nổ.

**2 · Nhìn cửa trước khi vào hốc.** Ca 06 húc thùng vẫn còn 2,42 s để quay lên.

- Trước khi đặt hoặc đổi đường, loại cửa và đích có bóng trong `bong`, thùng vừa dịch hoặc món cấm. Nếu phải quay ra qua hàng sắp nổ, chọn lối khác. Một ô trú sạch suốt đợt vẫn đủ. Đáng lẽ đi 0,4 ô mà tiến <0,1 ô thì khóa bước đó tới khi thấy thông, thử ngay lối vừa qua hoặc đi thẳng.
- **Đạt** khi 0 lần nhắm ô đã bị chiếm và 0 lần cố húc tiếp khi còn lối khác.

**3 · Bóng khuất vẫn có thể nổ ngay.** Ca 09 báo còn 2,53 s nhưng tia tới trong chưa đầy 0,9 s.

- Tâm thật lệch ô đặt, thùng chắn vỡ hoặc bóng hiện lại → tính lại tia ngay, hủy đích vừa mất an toàn. Giữ hạn sớm từ lần đầu nghi có bóng. Dù `te=null` (chưa có giờ nổ tại chân), tránh chờ trên làn Radar hoặc tia dự báo từ bóng vừa khuất.
- **Đạt** khi 0 lần giữ đích sai sau khi thấy tâm thật và 0 lần tia đã tới thân mà `te` trống hoặc còn ≥0,5 s dù đã có cảnh báo.

**4 · Đừng tự rời ô khô vào tia.** Ca 10 lắc 0,05 s đã lấn hàng 7.

- Trước khi lắc, tuần hoặc đi đặt, quét `than` tới điểm dừng theo tốc hiện tại và [biên ±0,3 ô](../../../CO_CHE.md). Bác hướng chạm tia sắp tới hoặc chưa tan. Còn một ô thì lắc ngắn vào trong. Khi rẽ như ca 15, ra hết cột nguy rồi mới bẻ lên.
- **Đạt** khi 0 lần lấn tia do lắc, trượt qua chỗ rẽ hoặc bước đầu sau đổi việc, kể cả khi tâm chưa qua ranh.

## Tách lỗi nhìn và chấm trước khi so điểm

- **5 · Mất dấu mép trên.** Ca 17 đoán (9,1) suốt 56 khung dù chân ở (10,0). Khi `doan=true`, dùng mũ, chân và hướng vừa đi để khoanh các ô khả dĩ. Chỉ đi hướng an toàn cho cả nhóm. **Đạt** khi tìm lại hàng 0 và báo nguy cột 10 từ lúc thấy bóng (10,2) ở 73,18 s.
- **Lỗi nhìn đi kèm.** 08 trúng bóng **mình** (10,8), danh sách ghi máy. 09 mất bóng góc. 15 sót (1,10), bắt muộn (0,11). 06 chưa rõ nhìn sai hay cập nhật thùng chậm. 12 chỉ nghi bóng ẩn. 05 chưa rõ sai tầm hay chưa bỏ vật chắn. Riêng 07 đã thấy bóng ở đích mà vẫn chọn.
- **6 · Nghi nhầm khiên** ở **00 (22,4 s), 11 (41,2 s), 18 (25,9 s)**. Go Ril che người, thiếu ảnh đúng mốc, chưa thấy tia chạm hay vòng rõ. **19 báo nhầm lúc 26,9 s** vì cả 543 điểm tím nằm trên Go Ril. Trúng thật **57,18 s**, vòng rõ 57,34 s. Bot đi qua quỷ tím vào hốc rồi bị bóng khóa cửa (kiểu 2). Chưa chắc món đó sinh bóng.
- Xác minh vòng quanh đúng người, đối chiếu số khiên giảm, bọt và tia. Chữ S riêng không tính. **Đạt** khi sửa đúng mốc 19, giữ ba ca nghi chờ duyệt và vẫn tính 01, 14 có vòng rõ dù khiên còn ×2.

## Ba câu xin duyệt

1. **Đường cũ còn kịp, đường mới phải quay đầu. Khi nào đổi?** A · Ra hết hàng nổ mới đổi. B · Đổi nếu lợi ít nhất một nhịp đi một ô. C · Cứ dư giờ hơn là đổi.
2. **Máy vừa che cửa rẽ, đi thẳng vẫn kịp vòng ra. Chọn gì?** A · Đi thẳng. B · Thử rẽ một nhịp nếu còn kịp quay ra. C · Chỉ rẽ khi vừa thấy sàn trống sau máy.
3. **Ô gần khô nhưng sát tia, đi thêm một ô thì ra chỗ rộng. Chọn gì?** A · Ra rộng nếu còn dư một bước ngoài biên an toàn. B · Trú gần tới khi tia tan. C · Ra rộng ngay khi đủ biên.
