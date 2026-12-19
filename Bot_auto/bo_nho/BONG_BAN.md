# Bàn, bóng, tia, đồ rơi: đọc từ bộ nhớ game (CHỈ ĐỌC)

Đo 18/12/2026, game **3.0.1** Mac, BLUEE, Đấu trường Xứ Kẹo 6, 4 máy Cực khó. Code: [bong_ban.py](bong_ban.py).
Cách đọc bộ nhớ chung (dylib, socket): [GHI_CHU.md](GHI_CHU.md). Người chơi: [NHAN_VAT.md](NHAN_VAT.md).

## Kết luận nhanh
- Mọi thứ trong trận nằm ở **biến tĩnh của game** (vùng `__bss`), đọc thẳng: **gốc game + offset**, không cần chuỗi con trỏ
  nhiều tầng, không phụ thuộc địa chỉ heap. Gốc game = lệnh `anh`, dòng `SacNuocOnline`.
- Đã kiểm trên **2 tiến trình** (PID 4196 gốc 0x104da0000; game mở lại PID 9565 gốc 0x104d20000) và **> 10 trận**: offset
  giữ nguyên. Game cập nhật bản mới thì offset có thể dời: dò lại theo mục "Dò lại".
- Game là **máy khách của server**: server gửi JSON (`grid`, `bombs`, `blasts`, `items`, `mv`, `bh`…), game chép vào các
  vector dưới đây. Vì vậy **bóng KHÔNG có bộ đếm giờ nổ trong bộ nhớ** (server quyết định lúc nổ) và **tầm nổ của máy không có**.

## Bảng địa chỉ (gốc game + offset)
`std::vector` libc++ = 3 con trỏ 8 byte (begin, end, cap); số phần tử = (end − begin) / cỡ phần tử. Đọc lại begin mỗi lần
(vector cấp phát lại khi lớn lên).

| Offset | Kiểu | Nội dung |
|---|---|---|
| 0x7bb3f0 | vector<vector<int>> 13 hàng × 15 | **LƯỚI SỐNG**: [hàng][cột] 0 sàn, 1 cứng, 2 thùng phá được. Thùng vỡ → 0; hộp đẩy được (Box_Movable) bị đẩy → ô cũ 0, ô mới 2 |
| 0x7bb408 | vector, phần tử 0x158 | người chơi (xem NHAN_VAT.md; x, y f32 ở +0x78/+0x7c, sức nước của mình +0xb0) |
| 0x7bb420 | vector, phần tử **0x90** | **bóng đang nằm** |
| 0x7bb438 | vector, phần tử **0x38** | **tia nước đang cháy** (từng ô) |
| 0x7bb450 | vector, phần tử **0x28** | **đồ rơi trên sàn** |
| 0x7bb540 | f64 | giây trận (0 lúc dựng trận mới) |
| 0x7bb548 | i32 | giây trận còn lại (180 → 0) |
| 0x7bb620 | vector<std::string> | tên hình khối ("O/Tile19/CookieTile03", "Block12", "Box02", "Box_Movable02"…) |
| 0x7bb638 | vector<vector<int>> 13 × 15 | kiểu gạch NỀN (0/1/2 caro, chỉ để vẽ, không đổi) |
| 0x7bb650 | vector, phần tử 0x2c | khối của map lúc dựng: (hàng, cột, kiểu hình, 'B1'/'S1', dx f32, dy f32, ms…). **KHÔNG xoá khi thùng vỡ** (không dùng để biết thùng còn hay mất); hộp đẩy được thì đổi hàng / cột + dx dy = ±40 |
| 0x7bce60 | std::string | id của mình (so với +0x00 của người chơi) |

### Bóng (0x90 byte)
| Off | Kiểu | Trường (khoá JSON) |
|---|---|---|
| +0x00 / +0x04 | i32 | **cột, hàng** (`c`, `r`) |
| +0x08 | u8 / f32 +0x0c, +0x10 | `x`, `y` (toạ độ khi bóng đang bay / bị đá) |
| +0x14 | u8 | `ft` = đang bay |
| +0x18..+0x24 | i32 | `fc`, `fr` (ô đích bay), `fdx`, `fdy` |
| +0x48 | i32 | **id bóng** (`id`, tăng dần trong trận) |
| +0x50 | u8 | **chủ còn đứng trên bóng** (`sk`: 1 → 0 khi chủ bước ra) |
| +0x54 / +0x58 | i32 | `kc`, `kr` (ô đích khi bị đá) |
| +0x78 | i32 | `pw` (sức nổ do server gửi): **luôn 0** ở Đấu trường → tầm máy không có |
| +0x88 | i32 | `bst`: đếm bóng theo từng người (1, 2, 3… riêng mỗi người), không phải giờ |
| +0x2c | i32 | 0 đầu trận, sau ~23 s thành 10 ở mọi bóng (chưa rõ) |

- **Nổ sau ~2,93 s** kể từ lúc bóng xuất hiện trong vector (đo lấy mẫu 30 ms, 54 + 15 quả: 2,90–2,98 s; lấy mẫu 0,1 s, 515 / 536
  quả: thấy-đầu → thấy-cuối trung vị 2,87 s, p10–p90 2,84–2,89). Nổ dây chuyền thì sớm hơn (21 / 536 quả < 2,7 s).
  → `bong_ban.py` tự nhớ giờ trận lúc thấy bóng lần đầu, `no_sau = 2,93 − tuổi`. **Phải đọc dày (≤ 0,1 s)** mới đúng;
  bóng có sẵn lúc bắt đầu đọc giữa trận thì tuổi = không biết (`None`, in "?").
- **Chủ bóng** không ghi trong bóng: `bong_ban` gán = người sống gần tâm ô nhất (< 1 ô) lúc bóng mới xuất hiện. Tầm = sức nước
  của chủ nếu chủ là mình (+0xb0); máy: `None` (game không giữ, coi như tới vật cản như luật bot `TIA_MAY_TAM`).
- Kiểm với log bot (8 phút, 7 trận): 35 lần bot ghi "đặt bóng ở (c, r)" → 27 lần có bóng "của mình" cùng ô trong ±2 s
  (phần lệch: bot ghi đặt nhưng không đặt được / ô làm tròn).

### Tia (0x38 byte)
`(i32 cột, i32 hàng, f32 giây còn lại, i32 loại, i32 hướng)` ở +0x00..+0x13 (khoá `blasts`: `k`, `d`, …); phần còn lại rác.
- Loại: 0 tâm, 1 thân, 2 đầu. Hướng: 0 trái, 1 lên, 2 phải, 3 xuống.
- Giây còn lại bắt đầu ~0,63–0,65 s, giảm đều, xuống < 0 thì bị xoá. Tia **lan dần ra ngoài**: ô xa tâm xuất hiện sau, có
  giây còn lớn hơn. Ô thùng bị phá KHÔNG nằm trong tia (tia dừng trước thùng); thùng vỡ thì lưới đổi 2 → 0.

### Đồ rơi (0x28 byte)
`(i32 cột, i32 hàng, i32 mã món (kind), f32 x, f32 y, i32 đếm bay, …, i32 10)`. Đếm bay > 0 (giảm 33 mỗi khung) = món đang
bay (ví dụ bị hất), −1 = nằm yên.

| Mã | Món | Căn cứ |
|---|---|---|
| 1 | **Bóng** | nhặt → số bóng tối đa của mình +1 (4 lần) |
| 2 | **Nước** | nhặt → sức nước +1 (2 lần) |
| 3 | **Giày** | nhặt → tốc +1 (3 lần) |
| 4 | Ultra (nhím tím đầu lâu) | hình |
| 5 | Giày xanh viền vàng (chưa rõ: đá bóng?) | hình, ít mẫu |
| 6 | **chưa rõ** (mũ đỏ có mặt trắng, chỉ thấy ở hàng 0 bị khung che) | — |
| 7 | Cú | hình |
| 8, 14 | Rùa (2 mã, có thể rùa chậm / nhanh) | hình |
| 9 | Đĩa bay | hình |
| 10 | Ma trắng | hình |
| 11, 12 | Mặt quỷ tím (2 mã cùng hình) | hình |
| 17 | Mặt quỷ xanh lá | hình |
| 33 | Túi xanh | hình |
| 34 | Túi tím | hình |
Ảnh đối chiếu (cắt từ ảnh bot ghi): `scratchpad/bb/do_crop/tong1.png`, `tong2.png` (tạm). Chưa gặp ở Xứ Kẹo 6: Kim, Kính, Quỷ
đỏ (DO_ROI.md: xk6 chưa thấy Kim / Kính) → khi gặp ở map khác thì thêm mã vào `TEN_DO` trong `bong_ban.py`.

## Cách dùng
- `~/SacNuocAutoClick/.venv/bin/python Bot_auto/bo_nho/bong_ban.py PID`: đọc mỗi 0,1 s, in bàn mỗi 0,5 s (`--chu-ky S`, `--mot-lan`,
  `--json`). Ký hiệu: `#` cứng, `x` thùng, `.` sàn, `O` bóng, `~` tia, `M` mình, `1`–`4` máy, chữ thường = đồ
  (b bóng, n nước, g giày, u ultra, k giày xanh, c cú, r rùa, d đĩa bay, m ma, q quỷ tím, v quỷ xanh, t túi, ? chưa biết);
  dưới bàn: từng bóng (ô, id, nổ sau, chủ, tầm), tia (ô:giây còn), đồ.
- Trong code: `from bong_ban import DocBan; d = DocBan(pid); s = d.doc()` (gọi ≤ 0,1 s / lần để giờ nổ, chủ bóng đúng).
  Mỗi lần đọc mở socket rồi đóng (vài ms); socket bận thì tự thử lại 2 s.
- Ngoài trận: vector giữ dữ liệu trận cuối, giờ trận đứng yên; trận mới: giờ về 0, lưới dựng lại. `bong_ban` thấy giờ lùi thì
  quên bóng cũ. (Chưa có cờ "đang trong trận": tool dùng thì xem giờ trận có tăng không.)

## Lỗi khi đọc: lưới đang dựng lại
Server gửi `grid` thì game **xoá rồi dựng lại** lưới 0x7bb3f0; đọc đúng lúc đó ra hàng lệch (ô cứng nhảy chỗ) hoặc số rác
(1053584012…): 6 / 4518 mẫu (8 phút). `bong_ban._luoi_chac` đọc 2 lần liền, chỉ nhận khi giống hệt và mọi ô ∈ {0, 1, 2}.

## Dò lại (game cập nhật)
1. Liệt kê bộ ba (begin, end, cap) trong vùng `__DATA` của game (`otool -l`: `__data`, `__common`, `__bss`, ~0x7b5658..0x7c8000):
   con trỏ heap, begin ≤ end ≤ cap. Vector người chơi (cỡ 0x158) dễ nhận nhất; bóng / tia / đồ nằm NGAY SAU (mỗi bộ 0x18).
   Cỡ phần tử: xem end đổi bước bao nhiêu khi đặt bóng (0x90), khi có nổ (0x38), khi rơi đồ (0x28).
2. Lưới: vector 13 phần tử, mỗi phần tử là vector 60 byte (15 × i32) → 2 bộ (lưới sống + gạch nền); lưới sống là bộ có
   số 2 lúc đầu trận và đổi về 0 khi thùng vỡ.
3. Tra mã máy (cách đã làm): `otool -arch arm64 -tV` game, tìm `adrp ... ; 0x1007bb000` + `add #0x438` (vector tia) → hàm đọc
   JSON server có chuỗi khoá ("blasts", "bombs", "items", "grid", "bh", "mv", "pw", "bst"…); từ đó biết khoá → offset
   (`str w0, [sp, #0x760 + off]`). Chuỗi khoá ở gốc + 0x7197xx..0x719bxx.

## Đã thử mà không được (để khỏi làm lại)
- Tưởng lưới 0x7bb3f0 là tĩnh vì lần đầu xem lúc thùng đã vỡ hết → tốn công dò lưới khác. **Xem lưới ngay lúc đầu trận.**
- Danh sách khối 0x7bb650 không đổi khi thùng vỡ (76 mục tới cuối trận); bản sao thứ 2 ở heap là bộ nhớ cũ đã giải phóng.
- Tìm mảng 195 ô liền nhau (mọi bước 1..64 byte, hàng / cột), bỏ phiếu theo ô có tia / thùng vỡ: không ra (lưới thật là
  13 hàng cấp phát RIÊNG, không liền nhau). Tìm toạ độ điểm ảnh khối (40c, 40r): không có đối tượng hình riêng mỗi khối.
- Bóng không có trường đếm giờ (đã xem byte đổi của từng bóng mỗi 0,2 s suốt đời bóng: chỉ +0x50 đổi).
- Không cần chụp toàn bộ bộ nhớ (1,2 GB) nữa: mọi thứ đọc từ vài trăm byte.

## Còn thiếu
- Tầm nổ bóng máy (game không giữ; chỉ biết sau khi tia lan hết). Mã đồ 6, 5 chưa chắc; 8/14, 11/12 khác nhau ở đâu.
- Chưa kiểm ở map khác (tc15) và PvP; chưa có cờ "trong / ngoài trận" riêng.
- Vector 0x7bd418 (phần tử 12 byte, ví dụ (10,10,3), (8,11,5)) có lúc Kính soi đang bật: có thể là món trong thùng mà Kính
  soi thấy (cột, hàng, mã món); chưa kiểm.
