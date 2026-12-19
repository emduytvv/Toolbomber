# Người chơi trong trận: đọc từ bộ nhớ game (CHỈ ĐỌC)

Đo 18/12/2026, game **3.0.1** Mac, PID 4196 (BLUEE, Siêu Lucy, tên trong game "MxD"), Đấu trường Xứ Kẹo 6, 4 máy Cực khó.
Code: [nhan_vat.py](nhan_vat.py). Cách đọc bộ nhớ chung (dylib, socket): [GHI_CHU.md](GHI_CHU.md).

## Kết luận nhanh
- Mọi người chơi trong trận (mình + 4 máy) nằm trong **một `std::vector` TĨNH**: `begin / end / cap` ở
  **gốc game + 0x7bb408 / +0x7bb410 / +0x7bb418** (vùng `__DATA`). Mỗi phần tử **0x158 byte**, nằm liền nhau trong mảng
  (không phải mảng con trỏ, không có vtable). Số người = (end − begin) / 0x158.
- **Không cần chuỗi con trỏ nhiều tầng**: gốc game (lệnh `anh`, dòng SacNuocOnline) + 0x7bb408 → begin → phần tử.
  Mở lại game chỉ cần gốc mới (offset tĩnh giữ nguyên tới khi game cập nhật bản mới).
- **Nhận ra mình**: id của mình là `std::string` tĩnh ở **gốc + 0x7bce60** ("p1716585"); so với trường id (+0x00) của
  từng phần tử. (Tên của mình ở gốc + 0x7bce30 "MxD".) Trong các trận đã xem, mình luôn ở phần tử 0, nhưng code so theo id.
- Đã kiểm qua **5 trận** (16:45, 16:50, 16:56, 16:59, 17:02): mỗi trận game dựng lại các phần tử (mã máy đổi từ N10/N20…
  sang N01…N04, tên đổi "Go Ri" → "Go Ril"), vector tĩnh vẫn trỏ đúng. Vùng đệm heap trong 5 trận này vẫn cùng địa chỉ
  (0xa26d79800) nhưng code luôn đi qua con trỏ tĩnh nên không phụ thuộc chuyện đó.
- Đọc 1 lần (mở socket, đọc tiêu đề + 5 × 0x158 byte + id, đóng) mất **~4 ms**.

## Bảng trường (offset trong phần tử 0x158 byte)
Chuỗi là `std::string` libc++ arm64 kiểu "alternate": 24 byte; chuỗi ngắn = chữ ở byte 0..22, **byte 23 = độ dài**;
chuỗi dài: bit 0x80 ở byte 23, con trỏ ở +0, độ dài ở +8. Chuỗi bị xoá chỉ đặt byte 0 = 0 và độ dài = 0 (chữ cũ còn lại
phía sau, ví dụ "\0" + "28").

| Offset | Kiểu | Trường | Ghi chú / cách kiểm |
|---|---|---|---|
| +0x00 | string | id người chơi | "p1716585" (mình); máy cũng có id "p17…" |
| +0x18 | string | tên | "MxD", "Zom Kang", "Go Ril", "Kong Kong", "Ghost" |
| +0x30 | string | mã | mình "C28" (mã nhân vật Siêu Lucy?), máy "N01".."N04" (trận trước "N10".."N40") |
| +0x48 | string | hướng | "Left" / "Right" / "Up" / "Down" |
| +0x60 | string | **thú đang cưỡi** | "ufobroken" (đĩa bay hỏng, tốc 1), "ufo" (tốc 8), "turtle", "owl"; rỗng = đi bộ |
| +0x78 / +0x7c | f32 | **x, y điểm ảnh** | điểm chân nhân vật trên bàn, ô 40 px: **p = (x/40, y/40)** đúng bằng `p` của bot; ô = (x//40, y//40). Trên ảnh 800×632: (20 + x, 70 + y) |
| +0x80 / +0x84 | f32 | x, y thứ 2 | lệch nhẹ với +0x78 khi đang đi (vị trí gói mạng / đích nội suy), bằng nhau khi đứng |
| +0x90 | f32 | đồng hồ hoạt ảnh? | tăng ~6–11 /s, đứng yên có lúc không tăng; về 0 đầu trận |
| +0x98 | f32 | **giây từ lúc gục** | 0 khi sống, tăng 1/s sau khi gục |
| +0x9c | f32 | 200.0 | hằng (chưa rõ) |
| +0xa0 | u8 | đang đi | 0/1 đổi liên tục khi di chuyển |
| +0xa1 | u8 | **bị nhốt (trong bóng)** | khớp log bot "bị nhốt" (16:47:41, 16:47:47); máy: 0,3–2,8 s rồi về 0 |
| +0xa2 | u8 | **sống** | 1; về 0 lúc gục (16:59:18.0, log "gục" 16:59:18) |
| +0xa3 | u8 | **đã gục** | 0; lên 1 lúc gục, giữ tới khi trận mới dựng lại |
| +0xa4, +0xa5 | u8 | chưa rõ | bật giữa trận, giữ tới hết trận (không phải Kính soi) |
| +0xa6 | u8 | bất tử ngắn | ~0,9 s ngay sau khi thoát bóng (máy sau mỗi lần bị nhốt; mình sau 1 lần bị nhốt ngắn 16:59:13) hoặc rơi khỏi thú (1,4 s) |
| +0xa7 | u8 | **khiên đang bật** | 3 s; khớp log "lẽ ra khiên" (17:01:33, 17:02:23): Khiên tự động bật |
| +0xa8 | i32 | **đội** | mình 0, máy 1 (Đấu trường; PvP chưa đo) |
| +0xac | i32 | **số bóng tối đa** | **chỉ có ở MÌNH** (máy = 0). 2 đầu trận, 3 sau khi nhặt Bóng |
| +0xb0 | i32 | **sức nước (tầm nổ)** | **chỉ có ở MÌNH** (máy = 0). 2 đầu trận; 2→3 lúc nhặt Nước (16:56:52, log "nhặt nuoc… tầm mình 3") |
| +0xb4 | i32 | **tốc** | có ở mọi người: mình 6; máy 6 / 8, 1 khi cưỡi "ufobroken" |
| +0xbc | u8 | cờ lúc bị nhốt | lên 1 cùng lúc với +0xa1 (1 mẫu) |
| +0xd0 | u8 | hiệu ứng ~15 s | thấy ở máy Kong Kong 17:02:01→17:02:16; +0xf4 (i32) = giờ game (ms) lúc bắt đầu / kết thúc |
| +0xd7 | u8 | **chỉ số tối đa tạm** | lúc =1 mình có 9 / 8 / 10 (bóng / sức / tốc = trần Siêu Lucy); ~6 s rồi về (16:47:41–47, 17:03:38–44) |
| +0xdc | i32 | **ms khiên còn lại** | đếm 3000 → 0 khi +0xa7 = 1 |
| +0xfc | u8 | vừa rơi khỏi thú | 1 trong lúc bất tử sau khi rơi |
| +0x118 | string | thú vừa mất | "ufobroken"… (chép từ +0x60 khi rơi khỏi thú) |
| +0x130 | i32 | giờ game (ms) lúc rơi thú | |
| +0x134 | i32 | −1 | hằng |
| +0x150 | f32 | −1.0 | hằng |

**Chưa có trong phần tử này**: số bóng ĐANG đặt (xem danh sách bóng: agent bóng / bản đồ, `BONG_BAN.md`);
bóng / sức của MÁY (game không giữ, chỉ có tốc).

## Vùng tĩnh khác thấy gần đó (gốc game + …)
- 0x7bb3f0, 0x7bb420, 0x7bb438, 0x7bb450: thêm 4 bộ (begin, end, cap) vector khác ngay cạnh vector người chơi
  (chưa xem: có thể là bóng / đồ rơi / thùng; để agent bóng / bản đồ).
- 0x7bc604 / 0x7bc608 (f32): x, y điểm ảnh của mình (bản sao tĩnh, cùng giá trị +0x78/+0x7c), thấy ở lần dò đầu.
- 0x7bce30 tên mình, 0x7bce48 "C00", 0x7bce60 id mình (string).

## Cách kiểm
- `python Bot_auto/bo_nho/nhan_vat.py 4196 --so-sanh`: in bảng mỗi 0,5 s kèm `p` mới nhất của bot.
- So hàng loạt (script tạm `kiem.py`, lấy mẫu 0,15 s, ghép với khung gần nhất ≤ 0,12 s trong `lenh.jsonl`):
  | Trận | Mẫu | Lệch trung vị dx / dy (ô) | |lệch| trung vị | < 0,5 ô | < 1 ô |
  |---|---|---|---|---|---|
  | 165627 | 294 + 526 | −0,05 / +0,03 | 0,14–0,16 | 91 % | 99–100 % |
  | 165932 | 752 | −0,04 / +0,03 | 0,14 | 94 % | 100 % |
  Phần lệch còn lại là độ trễ nhận diện ảnh của bot (~0,1 s khi đang chạy), không phải lệch hệ toạ độ.
- Máy: vẽ vị trí đọc được lên ảnh bot ghi (`train/du_lieu/ghi/20261218_165932…/0095.11.jpg`, 0111, 0130): cả 5 vòng
  tròn rơi đúng chân 5 nhân vật (công thức ảnh (20 + x, 70 + y), bàn 15 × 13 ô).

## Cách đã dò (để dò lại khi game cập nhật)
1. Lấy địa chỉ heap từ lần dò tương quan (`do_vi_tri.py`): 0xa26d79878 có (x, y) f32 đúng vị trí mình.
2. Dump ±0x400 quanh đó: thấy chuỗi "MxD", "Zom Kang", "Go Ri"… lặp lại mỗi **0x158 byte** → mảng phần tử liền nhau;
   phần tử bắt đầu ở chuỗi id ("p17…") vì byte cuối phần tử trước là −1.0f / −1 và 0x18 byte đầu là std::string.
3. Quét mọi vùng đọc được tìm qword trỏ vào [đầu mảng, cuối mảng) (script tạm `timptr.py`, ~16 s): chỉ có **2 chỗ**,
   đều ở `__DATA` của game: gốc + 0x7bb408 (= đầu mảng) và +0x7bb410 (= cuối mảng) → `std::vector` tĩnh.
4. Tìm chuỗi id "p1716585" trong `__DATA` (0x7b0000..0x7c8000) → gốc + 0x7bce60.
5. Ý nghĩa cờ: ghi cả mảng mỗi 0,15 s trong ~7 phút (3 trận, 1 lần gục), ghép giờ với log bot
   (`tran_lientuc.log`: "bị nhốt", "gục", "lẽ ra khiên", "nhặt nuoc") và với ảnh.
Game cập nhật mà dời offset: dò lại bước 1–4 (bước 3 + 4 là đủ khi đã có 1 địa chỉ heap của nhân vật).

## Điều đã thử / lưu ý
- Mẫu tìm thấy ban đầu 0xa26d9e478 / 0xa26d9e47c (cặp i32 cột, hàng) nằm ở chỗ khác, không thuộc phần tử này; không cần.
- Không tìm vtable: phần tử là struct giá trị (không có con trỏ vtable ở +0); nhận diện bằng 3 chuỗi đầu + cỡ 0x158.
- Socket dylib phục vụ 1 khách mỗi lúc: khi agent khác quét toàn bộ bộ nhớ (vd `tim_luoi.py`, ~5 phút) thì mọi lần đọc
  khác bị chờ / "Connection refused" (hàng đợi listen = 4). `nhan_vat.py` mở → đọc → đóng mỗi lần, chờ tối đa 3 s.
  Thời điểm mẫu phải lấy SAU khi đọc xong (mẫu bị chờ socket mà ghi giờ trước khi đọc sẽ lệch vài giây).
- 2 mẫu trong ~2.200 thấy vector thiếu phần tử (vd chỉ 2) (đọc lúc game đang ghi): `doc_tho` đọc lại tiêu đề sau khi đọc mảng,
  khác thì đọc lại (tối đa 3 lần).
- Sau khi hết trận vector vẫn giữ trạng thái trận cũ (mình gục: song 0 / guc 1) tới lúc trận mới dựng lại (~2 s trước khi
  bot thấy trận mới). Chưa xem vector khi ra sảnh / phòng chờ lâu: muốn biết "đang trong trận" cần cờ khác.
- Chưa thấy máy gục (Cực khó: máy bị nhốt rồi tự thoát); +0xa2 / +0xa3 của máy khi gục chưa kiểm.
- Chưa thử mở lại game (luật: không mở / tắt game): offset tĩnh lẽ ra giữ nguyên, cần kiểm lần mở game tới.
- Quan sát phụ: chỉ số mình lên **9 / 8 / 10** (cờ +0xd7) ~6 s ở đầu trận 17:02:47 và sau lần dùng Kim 16:47:41 — có thể
  bot bấm nhầm một món tăng chỉ số tạm trong bảng vật phẩm / nhặt món "Siêu nhân"; chưa xác minh.
