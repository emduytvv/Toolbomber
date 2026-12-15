# Cơ chế game (bóng, tia nước, đi lại): số ĐO

Game 2.9.6, cửa sổ 800×632, bàn 15 cột × 13 hàng, ô 40 px (x 20–620, y 70–590). Đo 15/12/2026.

## Đo từ ảnh đã ghi (`darkhero/do_co_che.py`, ~10.000 ảnh tập né ở Thuyền chiến 15 + Dark Hero, ~7 khung/s, sai số ~0,15 s)

| Cơ chế | Số đo | Ghi chú |
|---|---|---|
| Bóng nổ sau khi đặt | ~3,0 s: từ lúc tool thấy tới lúc thành nước, trung vị 2,75 s, 90% ≤ 3,01 s, 99% ≤ 3,11 s | Người dùng: 3 s. Tool dùng `NO_SAU` 2,85 s từ lúc thấy |
| Tia nước còn trên ô | trung vị 0,48 s, 90% ≤ 0,64 s | Cuối đời tia "vỡ" thành mảnh băng: chưa biết còn gây dame không, tool coi như còn |
| Tầm nước (máy Siêu khó) | 1–4 ô là chính; ~3,5% vụ ≥ 6 ô (có cả nổ dây chuyền) | Tầm tăng khi nhặt bình thuốc |
| Tốc độ đi | trung vị 1,6 ô/s, 80% ≤ 2 ô/s → ~0,5 s/ô đi thẳng | Tool dùng `BUOC` 0,5 s (trước đoán 0,24: sai) |
| Bóng sống | 1.559 vệt bóng, 0 vệt > 3,5 s, 96% kết thúc bằng nước tại ô | Kiểm `darkhero/kiem_tra/kiem_thoi_gian.py` |

## Nhận biết trên ảnh (chi tiết code: `darkhero/nhin_ban.py`)

- **Bóng**: luôn nằm giữa ô. Lõi ô 32×32 có ≥ 150 điểm xanh (B > 200, G > 160, B − R > 80), R trung bình ≤ 114, điểm trắng ≤ 6%.
- **Tia nước**: R trung bình 118–126, nhiều vân trắng. Mảnh vỡ cuối đời tia R ≤ 130, nằm thành dãy.
- **Đồ rơi** (nhặt được), KHÔNG phải bóng: R trung bình 125–141, ít điểm xanh. Cần cho kỹ năng NHẶT ĐỒ.
  Người dùng (15/12): thùng vỡ rơi **3 món farm được: GIÀY (tốc độ), BOM (thêm bóng), NƯỚC (tầm nước)**; ngoài ra rơi
  **đồ BẤT LỢI** (không nên nhặt) hoặc món dùng được như **Kim**. Đoán hình (CHƯA kiểm): bóng xanh có mắt = bom,
  bình thuốc xanh = nước, xe đỏ = giày?, rùa xanh / nhím tím đầu lâu = bất lợi?, phi tiêu đỏ = Kim / Đinh?, quạt xanh = ?
  Kiểm: nhặt từng món rồi xem tầm / số bóng / tốc độ đổi thế nào (hoặc hỏi người dùng tên từng hình).
- **Tên máy** (Zom Kang, Go Ril, Kong Kong, Ghost, Dark Hero): chữ đỏ BÁN TRONG SUỐT, trên sàn gỗ R ~180, G ~120 →
  ngưỡng màu cố định không bắt được; so mẫu dính chi tiết đỏ cố định của map (cột buồm). Chưa giải được (xem dưới).

## Cần đo TRONG GAME (chưa làm, cần người dùng cho phép chạy)

- Tốc độ đi chính xác: giữ 1 phím N giây, đo quãng đường; có / không giày.
- **Đứng lệch nửa ô** (người dùng 15/12): thò nửa chân vào ô bom nổ thì không dính dame; người giỏi hay đứng lệch
  1/2, 1/4 ô. Đo: lệch bao nhiêu thì an toàn, ngang và dọc, ô "của mình" tính theo tâm hay chân.
- Thùng đẩy được: đi vào thùng giữ bao lâu thì đẩy; thùng nào đẩy được.
- Độ trễ chụp → bấm phím → nhân vật nhúc nhích.
- Mảnh tia vỡ còn gây dame không.
