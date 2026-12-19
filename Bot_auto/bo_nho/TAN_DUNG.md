# Thông tin bộ nhớ → bot dùng vào việc gì (bảng kiểm, không để sót)

Người dùng nhắc 18/12/2026: phải tận dụng hết chỉ số trong trận. Mỗi khi thêm trường mới / dùng thêm thì sửa bảng này.
Offset, kiểu dữ liệu: [NHAN_VAT.md](NHAN_VAT.md), [BONG_BAN.md](BONG_BAN.md), [DO_THEM.md](DO_THEM.md).
Trạng thái lúc lập bảng (18/12 22:0x): **DÙNG** = não đã dùng · **THIẾU** = có trong bộ nhớ, chưa dùng · **KIỂM** = nghĩa chưa chắc, phải kiểm trước.

## Đã dùng
Lưới (sàn / cứng / thùng), vị trí mình (x, y) + máy (x2, y2), nhốt / gục / bất tử / khiên, bóng tối đa + sức nước + tốc của mình,
tốc máy, ô bóng + id, bóng đang bay, tầm bóng mình (`pw`), tia đang cháy + giây còn lại, đồ rơi + mã món, kết quả Kính soi, giờ
trận, màn hình, món mang theo + số lượng.

## Còn thiếu, xếp theo lợi ích
| # | Thông tin | Chỗ | Dùng để | Trạng thái |
|---|---|---|---|---|
| 1 | Số đếm bóng riêng từng người (`bst`) | bóng +0x88 | **biết bóng của máy nào** → tính đúng tầm (giờ phải đoán theo người đứng gần) | **ĐÃ KIỂM, đúng** (260 quả, SO_DO mục F); có ghi; não chưa dùng |
| 2 | Có đá bóng / đấm bóng (`kick`, `punch`) | người +0xa4, +0xa5 | máy nào đẩy được bóng về phía mình | THIẾU; có ghi; **chưa gặp** (luôn 0 trong 2 trận) |
| 3 | Ô đích khi bóng bị đá / ném, giờ đá | bóng +0x54 / +0x58, +0x18..+0x24, +0x7c..+0x84 | biết bóng sẽ dừng và nổ ở đâu | THIẾU; có ghi; **chưa gặp** bóng bị đá / ném |
| 4 | Loại thùng: đẩy được (`Box_Movable`) hay không | 0x7bb620 + 0x7bb650 | chọn đúng thùng để đẩy mở đường, không ép nhầm khi trú | **ĐÃ KIỂM**: tc15 là hình `Box03`, không có tên Box_Movable (SO_DO mục 4); có ghi; não chưa dùng |
| 5 | Hiệu ứng xấu lên mình: lời nguyền, bị chậm, bị giữ chân, trượt | người +0xb8, +0xd3, +0xd4, +0xe0 | tốc / phím thật khác thường → phải né sớm hơn | +0xb8 **ĐÃ KIỂM**: `rev` = đảo phím, `diar` = tự rải bóng, 12 s (SO_DO mục G), não chưa dùng; +0xd1..+0xd4, +0xe0 có ghi, **chưa gặp** |
| 6 | Hướng + đang đi của máy | người +0x48, +0xa0 | đoán máy sắp tới đâu, tránh bị chặn đường / bị tranh món | THIẾU (có ghi) |
| 7 | Bẫy trên sàn (`traps`) | 0x7bb468 | ô cấm | THIẾU; có ghi; **chưa gặp** bẫy |
| 8 | Giờ nhận gói server gần nhất | 0x7bc4a0 | mạng khựng → tăng biên, không đặt bóng | THIẾU; có ghi: thường 33 ms, lâu nhất 221 ms |
| 9 | Máy tàng hình / ẩn | người +0xd0, +0xd2 | vẫn biết máy ở đâu dù màn không hiện | THIẾU (+0xd0 có ghi) |
| 10 | Ms khiên còn lại, giây bất tử, Superman, Nhân sâm | +0xdc, +0xa6, +0xd7, +0xd5 | tầm / tốc tạm tăng của mình; thời gian máy không trúng (khi đánh) | THIẾU (có ghi một phần) |
| 11 | Thú của chủ lúc đặt (`hb`), kiểu bóng (`sk`) | bóng +0x60, +0x30 | thêm bằng chứng nhận chủ bóng | **ĐÃ KIỂM**: máy luôn rỗng, chỉ tách được mình / máy; nhận chủ bằng `bst` |
| 12 | Boss: máu, bất tử, giận, vị trí; quái con | 0x7bb308, 0x7bb3b8 | chặng săn boss | Để chặng boss |
| 13 | Công thức dính tia của game: hộp 32 × 15 px chồng ô tia ≥ 316 px² | mã 0x1001b69e0, [TOAN_BO.md](TOAN_BO.md) mục 8 | né sát mà vẫn chắc; chấm đúng "chỗ này có dính không" | **ĐÃ KIỂM** trên 11 bản ghi (22 / 23 lần dính, 0 báo nhầm); não chưa dùng |
| 14 | Hướng game đang nhận (dx, dy) | 0x7bc418 | bắt lỗi game nuốt phím: đang giữ phím mà ở đây 0 → bấm lại | THIẾU; có ghi (22:2x), **chờ chấm** bằng `kiem_o_moi.py` |
| 15 | Giờ server + độ trễ mạng | 0x7b58d0 (giây), 0x7b58c8 (giây) | tính giờ nổ theo server, không lệch khi mạng giật | THIẾU; có ghi (22:2x), **chờ chấm** bằng `kiem_o_moi.py` |
| 16 | Số lần bị nhốt từng người; lần thoát gần nhất | 0x7bb550, 0x7bd220 (map id) | chấm trận sạch, đếm dame đã gây cho máy / boss | THIẾU; 0x7bb550 có ghi, **khớp 5 / 5 người ở trận cuối** (6 / 1 / 5 / 2 / 2 lần), chấm thêm ở lô tới; 0x7bd220 chưa ghi |
| 17 | Bóng mình vừa bấm, server chưa xác nhận | 0x7bd6d0 (0x18: cột, hàng, hạn, số thứ tự) | né bóng mình sớm hơn ~80 ms, không bấm trùng | **SAI, không dùng** (18/12/2026, `kiem_o_moi.py`, 4 trận lô 1: 154 lần Space, 0 lần có mục); não tự nhớ Space đang chờ |
| 18 | Món vừa bị nhặt (mã, cột, hàng, giờ) | 0x7bd238 | đếm Nước / Ultra từng máy không sót | **SAI, không dùng** (18/12/2026, `kiem_o_moi.py`, 4 trận lô 1: hầu như không có mục, Nước / Ultra 0 lần) |
| 19 | Giờ hết đếm ngược đầu trận | 0x7bc4bc | đi / dùng Kính, Radar đúng lúc được phép | THIẾU; có ghi (22:2x), **chờ chấm** bằng `kiem_o_moi.py` |
| 20 | Số lần server sửa vị trí mình | 0x7bc4dc | tăng = đang tưởng sai chỗ đứng → nới biên | THIẾU; có ghi (22:2x), **chờ chấm** bằng `kiem_o_moi.py` |
| 21 | Tốc thật của mình px/s (gồm cả lúc cưỡi thú) | người +0x9c | dùng thẳng thay cho Tốc × 33,3 | **ĐÃ KIỂM** (máy luôn 0); não chưa dùng |
| 22 | Ngưỡng trượt góc theo hướng | TOAN_BO mục 8 | cắt góc sát: dọc lệch ≥ 6 px, ngang xuống bất kỳ, ngang lên > 16 px | KIỂM (số đo cũ gộp hướng: ~10) |
| 23 | Tia không gây dính (`nt`) | tia +0x31 | khỏi né thừa | KIỂM, chưa gặp (luôn 0) |
| 24 | Thùng vừa vỡ / giờ bị đẩy; máy bay thả đồ | 0x7bd2f8, khối +0x18, 0x7bd148 | nhặt sớm, biết ô nào vừa trống | THIẾU, chưa ghi |
| 25 | Hiệu ứng theo người (pet cứu, chiêu boss, Superman) | 0x7bd310 (0x38: id, hình, giờ) | biết pet vừa cứu; biết boss ra chiêu | THIẾU; có ghi (22:2x), **chờ chấm** bằng `kiem_o_moi.py` |
| 26 | Còn hồi sinh không, ô hồi sinh | 0x7bc378, 0x7b57e8, 0x7b57f4 | săn boss / PvP | KIỂM |
| 27 | Boss theo chế độ: hải cẩu, Dark Hero (id trong danh sách người), quái phiêu lưu (máu, động tác) | 0x7bfaa8, 0x7be640, 0x7c1520 | chặng săn boss: biết boss đọc ở đâu | Để chặng boss |

Dòng 14–20, 25: sau lô trận chạy `python do_dac/kiem_o_moi.py` (tự lấy các bản ghi có ô mới) → mỗi ô ra ĐÚNG / SAI / CHƯA GẶP / XEM.

Không có trong bộ nhớ: giờ nổ từng quả (tự tính từ lúc bóng hiện), sức nước của máy (tự đếm Nước / Ultra nó nhặt).

**Tầm bóng máy**: bật Radar thì `pw` (+0x78) đúng tuyệt đối (SO_DO mục A); hết Radar thì đếm đồ theo chủ `bst`.

**Bản ghi trận phải lưu cả byte thô** (đã có từ 18/12/2026 22:0x, khoá `tho_*`) của người / bóng / tia / đồ khi có thay đổi, để sau này tìm ra nghĩa trường nào thì tra lại
được trên trận cũ, không phải đánh lại.
