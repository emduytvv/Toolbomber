# Toàn bộ thông tin trong trận: rà hết file chương trình (18/12/2026)

Câu hỏi của người dùng: đã tìm hết thông tin trong trận chưa? File này liệt kê **mọi thứ game nhận và giữ khi đang chơi**.
Game 3.0.1 Mac arm64 (sha1 `03e48f3f…`). Chỉ đọc file chương trình, không đụng game đang chạy, không đụng mạng.
Mức chắc: **ĐO** = đã đối chiếu với bản ghi trận trong `do_dac/ban_ghi/` · **MÃ** = đọc từ mã máy, chưa thấy trong trận ·
**ĐOÁN** = suy từ tên khoá / tên hình. Giờ game = ms tính từ lúc mở game (so với 0x7bc4a0). Offset cũ: [DO_THEM.md](DO_THEM.md).

## 1. Đã rà được bao nhiêu
| Thứ | Tổng | Rõ nghĩa |
|---|---|---|
| Mã gói nhị phân server → game | **54** mã có người đọc + **17** mã con cho phần `boss` | tên gói rõ cả 71 |
| Dải 0x2001..0x2020 | 11 mã dùng, 21 mã không có hàm nào đọc | — |
| Tên gói ở hàm đọc chính (0x10002a300) | **56** tên + nhóm quảng trường / câu cá (`sq_*`, `fish_*`, hàm riêng 0x1000df66c) | 15 gói liên quan tới trận |
| Khoá chung trong trận | **171** (state 107, dựng trận 19, 12 gói còn lại 45) | **160 (94 %)** |
| Khoá riêng của 14 chế độ / boss | **140** | **81 (58 %)** |
| **Cộng khoá trong trận** | **311** | **241 (77 %)** |
| Khoá ngoài trận (sảnh, hội, bạn bè, thưởng…) | 96 | chỉ đọc tên, không tra chỗ lưu |
| Ô nhớ tĩnh có mã trong trận đụng tới | **1.066** địa chỉ | **722 (68 %)** nằm trong bảng mục 3–7; còn lại là giao diện / sảnh / bộ nhớ hình |

Vector tính 2–3 địa chỉ. Cách đếm "ô nhớ" là tự động theo luồng lệnh, có thể sót vài địa chỉ tính gián tiếp.

## 2. Mười thứ mới đáng giá nhất
| # | Thứ | Dùng cho bot | Chắc |
|---|---|---|---|
| 1 | **Công thức dính tia** trong mã (mục 8): hộp 32 × 15 px, phần chồng với ô tia ≥ 316 px² | né sát, biết đúng đứng đâu là thoát | **ĐO**: 22 / 23 lần mình dính; 0 / 1.804 mẫu không dính bị báo nhầm |
| 2 | **`bst` (bóng +0x88) = quả thứ mấy của CHỦ** | biết chủ mọi bóng, kể cả khi 2 máy đứng sát | **ĐO**: 284 / 284 quả khớp, 85 % ra ngay 1 chủ duy nhất; "người gần nhất" sai khoảng 10 % |
| 3 | **Hướng game đang nhận** 0x7bc418 (dx, dy) | bắt ngay lỗi **game nuốt phím**: bot giữ phím mà ở đây vẫn 0 | MÃ |
| 4 | **Giờ server** 0x7b58d0 + **độ trễ** 0x7b58c8 | tính giờ nổ theo đồng hồ server, không lệch khi mạng giật | MÃ |
| 5 | **Số lần bị nhốt của từng người** 0x7bb550 | đếm dính dame của mình chính xác; đếm dame đã gây cho máy / boss | MÃ |
| 6 | **Bóng mình vừa bấm, server chưa xác nhận** 0x7bd6d0 | biết mình đã đặt bóng sớm hơn ~80 ms, không bấm trùng | **SAI, không dùng** (18/12/2026, `kiem_o_moi.py`, 4 trận lô 1: 0 / 154 lần Space có mục) |
| 7 | **Món vừa bị nhặt** 0x7bd238 (mã, ô, giờ) | đếm Nước / Ultra máy nhặt mà không sót | **SAI, không dùng** (18/12/2026, `kiem_o_moi.py`, 4 trận lô 1: hầu như không có mục) |
| 8 | **Giờ hết đếm ngược** 0x7bc4bc | bấm phím đầu tiên đúng lúc, dùng Kính / Radar ngay | MÃ |
| 9 | **Số lần server sửa vị trí mình** 0x7bc4dc | biết bot đang tưởng sai chỗ đứng; ngừng cắt góc sát | MÃ |
| 10 | **Quái + trùm map phiêu lưu** 0x7c1520, hải cẩu 0x7bfaa8, Dark Hero 0x7be640 | máu, vị trí, đang ra chiêu gì | MÃ |

## 3. Có ích ngay
| Gốc game + | Kiểu | Nội dung |
|---|---|---|
| 0x7b57e4 | i32 | món hồi sinh dùng được (2 = `revive_aib`, 1 = `revive`) |
| 0x7b57e8 | i32 | cột hồi sinh (sự kiện `RVP`), −1 = không có |
| 0x7b57f0 | i32 | `aq`: số thứ tự lệnh đi / đặt bóng cuối mà server đã nhận |
| 0x7b57f4 | i32 ×2 | hàng hồi sinh, ms còn lại |
| 0x7b5804 | i32 ×2 | món đang chọn ở ô Ctrl (chỉ số trong bảng 39 tên), món trước đó |
| 0x7b5870 | i32 | hướng dọc cuối cùng (chạy không dừng được khi dính Quỷ đỏ) |
| 0x7b58c8 | f64 | độ trễ mạng khứ hồi (giây, đã làm mượt) |
| 0x7b58d0 | f64 | GIỜ SERVER (giây) của gói `state` cuối |
| 0x7b5b18 | con trỏ ×39 | bảng tên 39 món mang theo |
| 0x7bb3d8 | string | chế độ (`mode`: FFA, BOSS, SEAL, SURV…) |
| 0x7bb3f0 | vector | lưới bàn |
| 0x7bb408 | vector | người chơi |
| 0x7bb420 | vector | bóng |
| 0x7bb438 | vector | tia |
| 0x7bb450 | vector | đồ rơi |
| 0x7bb468 | vector | bẫy |
| 0x7bb498 | map<id, string> | kiểu bóng từng người |
| 0x7bb540 | f64 | giây trận (client tự cộng) |
| 0x7bb548 | i32 | giây còn lại (`tl`) |
| 0x7bb54c | u8 | trận đã xong |
| 0x7bb550 | map<id, i32> | SỐ LẦN BỊ NHỐT của từng người trong trận (client tự đếm) |
| 0x7bb620 | vector<string> | tên hình khối |
| 0x7bb650 | vector | khối của map |
| 0x7bb668 | string ×3 | nhãn map, nhạc, mã map |
| 0x7bb6b0 | map<ô, cờ> | chặn theo CẠNH ô (map có tường mỏng / một chiều): +0x1c cột, +0x20 hàng, +0x24 cờ đi, +0x28 cờ thứ hai (ném / lăn?) |
| 0x7bb6f8 | u8 ×4 | đang tự đoán vị trí; đang bị nhốt; đang nhảy; CLIENT ĐÃ ĐOÁN MÌNH DÍNH TIA |
| 0x7bb6fc | f32 ×2 | vị trí mình do client đoán (x, y), trước server ~86 ms |
| 0x7bb704 | f32 ×2 | phần lệch còn lại đang được kéo về theo server |
| 0x7bb70c | u32 | giờ game lúc client đoán mình dính tia (đứng hình ≤ 451 ms chờ server) |
| 0x7bb710 | set<ô> | ô bóng mình đang được đi xuyên |
| 0x7bc378 | u8 | CÒN hồi sinh được không |
| 0x7bc379 | u8 ×2 | đang đếm ngược đầu trận / đầu phần |
| 0x7bc3b2 | u8 | lần bấm Space này là ĐẤM bóng |
| 0x7bc3b3 | u8 ×2 | phím Space: vừa nhấn, đang giữ |
| 0x7bc3b5 | u8 | mình đang cưỡi đĩa bay (được đi trên thùng) |
| 0x7bc3b6 | u8 | đang trượt và đã đụng vật cản |
| 0x7bc3f0 | i32 | hộp thoại đang mở (0 = không) |
| 0x7bc3fc | i32 | màn hình (4 = trong trận) |
| 0x7bc418 | i32 ×2 | HƯỚNG ĐANG BẤM mà game nhận được: dx, dy (−1 / 0 / 1) |
| 0x7bc434 | i32 | ô nhập chữ đang có con trỏ (khác 0 = phím đang vào ô chữ) |
| 0x7bc4a0 | u32 | giờ nhận gói `state` cuối |
| 0x7bc4a4 | u32 | giờ bắt đầu mất kết nối máy trận (0 = bình thường) |
| 0x7bc4ac | u32 | giờ dựng trận |
| 0x7bc4b4 | u32 | hạn chờ hồi sinh (`RVT`) |
| 0x7bc4b8 | u32 | giờ báo ô hồi sinh |
| 0x7bc4bc | u32 ×2 | GIỜ HẾT ĐẾM NGƯỢC đầu trận; số đang đếm |
| 0x7bc4c8 | u32 | hạn Kính soi |
| 0x7bc4cc | u32 | hạn chữ "Hết vật phẩm / Chưa dùng được" |
| 0x7bc4d0 | u32 | giờ đoán lên thú (khoá đi ≤ 450 ms) |
| 0x7bc4d8 | i32 ×2 | số gói sửa vị trí; SỐ LẦN server sửa vị trí mình (`pfix`) |
| 0x7bc4e0 | u32 | hạn hiệu ứng mình đang LƯỚT (`DASH`) |
| 0x7bc5d8 | i32 | hướng ngang cuối cùng (khi dính Quỷ đỏ) |
| 0x7bc5dc | u32 | giờ mình bấm KHIÊN |
| 0x7bc5f4 | i32 | số thứ tự lệnh cuối mình gửi |
| 0x7bc604 | f32 ×2 | x, y của người đang xem (mình) |
| 0x7bc740 | f64 | độ lệch nhỏ nhất giờ server → giờ máy trong 4 s |
| 0x7bc9e8 | json | số món lúc đầu trận |
| 0x7bca28 | json | danh sách kênh của thẻ đang xem (`name`, `tab`, `id`, `count`, `cap`) (ĐO 20/12/2026 14:40, 1 lần, HLM36 ở sảnh) |
| 0x7bca38 | json | **KÊNH ĐANG VÀO** `{"name": "Kênh 6", "tab": "free", "id": "free6"}` (ĐO 20/12/2026 14:40 lúc ở Tự do · Kênh 6; chưa đo lúc ở Siêu cấp; `nao_pro/an_toan.py` dùng để chặn bấm khi sai kênh) |
| 0x7bca48 | json | danh sách phòng ở sảnh (`code`, `mode`, `state`, `locked`, `count`/`cap`) (ĐO 20/12/2026, 1 lần) |
| 0x7bca58 | json | phòng đang ở (người, map, trạng thái) |
| 0x7bcb30 | json | số món còn lại |
| 0x7bce30 | string | tên mình |
| 0x7bce48 | string | mã nhân vật mình |
| 0x7bce60 | string | id mình |
| 0x7bd148 | vector, 0xc | MÁY BAY thả đồ: (giờ, hàng, x bắt đầu) |
| 0x7bd1f0 | map<id, giờ> | ai đang có KHIÊN ĐỘI (khiên > 3,2 s) + từ lúc nào |
| 0x7bd208 | vector, 0x10 | NGƯỜI VỪA RA KHỎI BÓNG: (x, y, giờ, 1 = chết) |
| 0x7bd220 | map<id, giờ> | lần cuối từng người THOÁT nhốt |
| 0x7bd238 | vector, 0x10 | MÓN VỪA BỊ NHẶT: (mã, cột, hàng, giờ). SAI trong trận thật, không dùng |
| 0x7bd250 | map<món+ô, …> | từng món đang nằm: +0x28 giờ hiện ra, +0x44 số khung chờ |
| 0x7bd2f8 | vector | THÙNG VỪA VỠ: (hình, ô, giờ) |
| 0x7bd310 | vector, 0x38 | HÀNG ĐỢI HIỆU ỨNG THEO NGƯỜI: id +0, tên hình +0x18, giờ +0x30, số vòng +0x34 |
| 0x7bd418 | vector, 0xc | đồ trong thùng (Kính soi) |
| 0x7bd430 | vector<string> | món ở từng ô |
| 0x7bd448 | vector, 0x1c | PHI TIÊU đang bay: x0, y0, x1, y1, giờ, ms |
| 0x7bd460 | vector | phím hướng đang giữ |
| 0x7bd478 | string | chữ "Chưa dùng được / Hết vật phẩm" |
| 0x7bd490 | map<khoá, hàng đợi> | vết vị trí từng người (`p` + id), bóng lăn (`b`), bóng bay (`f`) để vẽ mượt: giờ server, x, y |
| 0x7bd6d0 | vector, 0x18 | BÓNG MÌNH VỪA BẤM, server chưa xác nhận: cột, hàng, hạn, số thứ tự lệnh. SAI trong trận thật, không dùng |
| 0x7bdca0 | map<id bóng, giờ> | LÚC TỪNG QUẢ BÓNG ĐƯỢC VẼ LẦN ĐẦU (khoá +0x20, giờ +0x28); không xoá khi sang trận |

## 4. Boss
| Gốc game + | Kiểu | Nội dung |
|---|---|---|
| 0x7bb308 | struct | boss chung + vector quái con (DO_THEM.md) |
| 0x7bc4a8 | i32 | phần của map (phiêu lưu) |
| 0x7bc4b0 | i32 | chuỗi map thứ mấy (`chain`) |
| 0x7bd358 | vector, map | hiệu ứng bắn / xoáy cát (`SPIN`) |
| 0x7bd3a0 | vector | tia lửa map S2 |
| 0x7bd3b8 | vector ×3 | quái vừa biến mất / đổi dạng |
| 0x7be640 | struct | chế độ Thiên thần trắng – Dark Hero (`ncap`): id 2 NPC +0x08 / +0x20, điểm 2 đội +0x38 / +0x3c, đội thắng +0x40 |
| 0x7bfaa8 | struct | boss HẢI CẨU (`seal`): id người làm hải cẩu +0x08, đang làm gì +0x20, hp +0x38, max +0x3c, giây còn +0x40, hồi 2 chiêu +0x48 / +0x50, bất tử +0x58, ô sắp nổ lớn +0x60 |
| 0x7c14c0 | struct | PHIÊU LƯU / quái mùa 2 (`vng`): bật +0, tên +0x08, map +0x20, giây còn +0x50, số quái +0x54, vùng cột được đi +0xd4..+0xdc; máu người +0x78 |
| 0x7c1520 | vector, 0xc8 | QUÁI + TRÙM của map phiêu lưu (bảng riêng) |

**Quái / trùm phiêu lưu** (0x7c1520, mỗi con 0xc8): +0x00 / +0x04 rộng, cao (`gp`, +0x08 = có) · +0x09 là trùm (`bs`) · +0x0c `fh` ·
+0x10 id · +0x18 hình · +0x30 **động tác đang làm** (`a`: stop, attack…) · +0x48 hướng · +0x60 câu nói · +0x78 loại (bossrobot,
bossturtle, bossgolem, snowbear…) · **+0x90 / +0x94 x, y** · +0x98 / +0x9c x, y đang vẽ · +0xa0 `t` · **+0xa4 máu, +0xa8 máu tối đa** ·
+0xac `an` · +0xb0 `g`, +0xb1 `lk`, +0xb2 `v` · **+0xb3 đã chết** · +0xb4 `ds`, +0xb8 `bl`, +0xbc `sp`, +0xc0 `st` · +0xc4 giờ nói.

- **Boss là NGƯỜI CHƠI** trong vector 0x7bb408 ở chế độ hải cẩu và Dark Hero (tìm theo id). Khi đó nhốt / khiên / bất tử / cưỡi đọc như người
  thường: +0xa1, +0xa7, +0xdc, +0xa6; số lần bị nhốt ở 0x7bb550. Không thấy thanh máu riêng cho Dark Hero trong mã (MÃ).
- "Dark Hero · Đại chiến" (map boss) và "Chiến binh truyền thuyết" đi qua đường nào trong 4 đường (0x7bb308, 0x7be640, 0x7c1520, người chơi): **chưa biết**,
  phải gặp 1 trận. Sự kiện `SFLK:<id>` vẽ hình chiêu "FighterOfLegend" lên người có id đó → nghiêng về "là người chơi" (ĐOÁN).

## 5. PvP
| Gốc game + | Kiểu | Nội dung |
|---|---|---|
| 0x7bb480 | map<id, string> | mã nhân vật từng người |
| 0x7bb4b0 | map<id, …> ×6 | danh hiệu, màu chữ, hội, hạng, bậc leo hạng, cấp (`title`, `ccol`, `cgr`, `lgrade`, `slad`, `slvl`) |
| 0x7bb568 | struct | chế độ SuperFighter nhiều hiệp (sự kiện `SFR`, `SFE`, `SFS`, `SFK`): hiệp, tỉ số 0x7bb578 / 0x7bb57c, đếm ngược, hạ liên tiếp, đội thắng |
| 0x7bd040 | map<id, string> | pet của từng người |
| 0x7bf8a8 | struct | sống sót (`surv`): điểm hạ / chết từng người |

## 6. Chế độ khác (không phải sân bot)
| Gốc game + | Kiểu | Nội dung |
|---|---|---|
| 0x7bd160 | vector, 0x18 | bóng ma / vật bay của chế độ ma: (id, loại, x, y, …, giờ) |
| 0x7bd280 | map<id, giờ> | ai đang mang thưởng lớn (`bri`) |
| 0x7be490 | struct | lưới sương mù (chế độ zombie): ô nào bị che |
| 0x7be4d8 | struct | chế độ rác / sâu (`wrig`) |
| 0x7be6e0 | struct | đua xe (`kart`) |
| 0x7be738 | struct | thỏ (`rabb`) |
| 0x7bf758 | struct | bom hẹn giờ (`tb`): giai đoạn, ai đang cầm |
| 0x7bfa20 | struct | nam châm (`magn`) |
| 0x7bfbd0 | struct | bắt nhím (`hg`, `capt`) |
| 0x7bfc70 | struct | bong bóng (`bula`) |
| 0x7bfd10 | struct | cỏ may mắn (`clov`) |
| 0x7bfdc8 | struct | ném tuyết (`snowf`) |
| 0x7c0300 | struct | zombie (`zomb`): ai là zombie, mức nhiễm |

Khoá chưa rõ nghĩa (59): surv rv pr kl · tb h e np nb · capt sp fk wh · zomb nh zi st bc bo · kart ncp · rabb rb · wrig gg cb dm wfx ·
bula dd own · clov ps bs fx · snowf av fx · magn ps rv fx · seal tr · phiêu lưu zn bk kf rk rw stn av sk sh rms pass fi rrk dn rv an fh g lk v ds
bl sp gp sx sw ea (27).

## 7. Không dùng cho bot
**Nội bộ mạng / đoán vị trí**

| Gốc game + | Kiểu | Nội dung |
|---|---|---|
| 0x7b57ec | i32 | `fseq` gói loadout cuối |
| 0x7b58d8 | u64 | món thú vừa đoán là nhặt (mã <<32, cột <<16, hàng) |
| 0x7bc37b | u8 | đã đo độ trễ mạng |
| 0x7bc37c | u8 ×2 | đã có gói `state`; vừa bị server sửa vị trí |
| 0x7bc4d4 | u32 | giờ dùng món cuối có chờ (bóng điều khiển) |
| 0x7bc514 | i32 ×2 | số món đang tạm trừ; món đang chờ kết quả |
| 0x7bc598 | u32 | giờ gửi đo mạng |
| 0x7bc5cc | i32, f32 ×2 | số lần, tổng, lớn nhất độ lệch vị trí đoán khi bị nhốt |
| 0x7bce18 | — | lưới đang ghi dở |
| 0x7bd4c0 | set | bóng điều khiển mình vừa cho nổ |
| 0x7be228 | deque, 0xc | lệnh đi đã gửi chưa xác nhận (số thứ tự, x, y) |
| 0x7be258 | deque | mẫu đo độ lệch giờ |
| 0x7be288 | deque, 0x10 | vết vị trí đoán của mình 0,x giây qua (giờ, x, y) |

**Giao diện**

| Gốc game + | Kiểu | Nội dung |
|---|---|---|
| 0x7b5658 | i32 ×4 | hình chữ lớn giữa màn đang chiếu (bắt đầu, 10 giây cuối, qua ải…): loại, giờ bắt đầu, số |
| 0x7b57e0 | i32 | ms chờ trước khi đưa về phòng sau trận (12000) |
| 0x7b580c | i32 | món thoát nhốt đang được gợi ý |
| 0x7bb3d0 | i32 | chủ đề nền map (`theme`) |
| 0x7bb618 | u8 | map dựng kiểu `omap` |
| 0x7bb638 | vector | gạch nền |
| 0x7bb6c8 | — | phần phụ của map `omap` |
| 0x7bc35d | u8 | đang rời phòng / đã về phòng |
| 0x7bc35f | u8 ×3 | nút màn trận đang bật |
| 0x7bc37e | u8 | đã kêu hình chữ lớn |
| 0x7bc37f | u8 ×2 | thắng; trận luyện tập |
| 0x7bc390 | u8 | cờ hình chữ lớn |
| 0x7bc391 | u8 | vừa đổi món ở ô Ctrl |
| 0x7bc43c | u32 | giờ tắt của dòng thông báo |
| 0x7bc498 | u32 | giờ gửi lệnh đổi phòng |
| 0x7bc49c | u32 | giờ nhận kết quả trận |
| 0x7bc4c4 | u32 | mốc đếm ngược đổi phần |
| 0x7bc4e4 | u32 ×2 | giờ kết thúc trận để chiếu hình |
| 0x7bc504 | i32 ×3 | mốc chiếu chữ của map phiêu lưu |
| 0x7bc5b0 | f32 ×2 | vị trí bàn trên màn (cuộn) |
| 0x7bc5bc | i32 ×2 | ô vật phẩm đang nháy + giờ |
| 0x7bc6d8 | ptr | ô nhập đang mở |
| 0x7bcae0 | json | hộp thưởng phiêu lưu |
| 0x7bcfc8 | map ×3, vector… | bộ nhớ hình nhân vật |
| 0x7bd058 | vector | phi tiêu cắm trên người / đất |
| 0x7bd100 | string | mã phòng |
| 0x7bd118 | string | dòng kết quả |
| 0x7bd178 | map<…> | hình tạm theo người |
| 0x7bd190 | string | lý do về phòng |
| 0x7bd1a8 | string ×2 | map vừa chọn |
| 0x7bd268 | vector | món vừa biến mất (vẽ nốt) |
| 0x7bd328 | vector, 0x20 | dòng chữ nổi: chữ, số, giờ |
| 0x7bd4d8 | vector | quà nhận được |
| 0x7bd6a0 | string | người đang xem |
| 0x7bd6b8 | vector | nút trên màn |
| 0x7bd6e8 | vector<i32> | thứ tự món ở ô Ctrl |
| 0x7be074 | u8 ×2 | đã chiếu chữ trùm map S2 |
| 0x7be3e0 | struct | chữ đếm ngược + màn giới thiệu quái |
| 0x7be520 | struct | cuộn màn khi đổi ô xem |

## 8. Luật game đọc được từ mã (client tự đoán trước server)
**Dính tia** (hàm 0x1001b69e0, gọi với vị trí mình): hộp `[x − 16, x + 16] × [y + 4, y + 19]`; cộng diện tích chồng với mọi ô tia có
`giây còn > 0,25` và `nt` = 0 (mỗi ô tính 1 lần); **tổng ≥ 316 px² là dính**. Suy ra lệch ngang < 15,0; mình ở trên tia dy > −29,2;
ở dưới dy < 6,2: trùng số đo tay ở SO_DO mục 7.
- Kiểm trên 11 bản ghi: 22 / 23 lần mình dính có diện tích ≥ 316 (nhỏ nhất 318; lần còn lại 188). Với ngưỡng 0,25 s: không mẫu nào
  ≥ 316 mà lại thoát. Với ngưỡng 0,05 s: 12 mẫu ≥ 316 mà vẫn thoát, đều trong 1 lúc của 1 trận → có vẻ tia còn ≤ 0,25 s không
  gây dính, **nhưng mới 1 ca**; CHOT.md mục 4 vẫn là luật (cấm vào tới khi tia tan).
- Client bỏ qua khi đang có khiên, bất tử, cưỡi thú. Hải cẩu dùng hộp to hơn (ngưỡng 736).

**Tốc độ** (0x10006e594..0x10006ea10): dùng `mpx` (+0x9c, px/s) nếu > 0, không thì tốc × 33,3. Bị nhốt vẫn trôi **16,7 px/s**. ĐO: `mpx` =
200 / 233,3 / 266,7 / 333,3 ở tốc 6 / 7 / 8 / 10, 166,7 khi cưỡi cú; **chỉ có ở mình**, máy luôn 0. Tốc khi cưỡi (dùng khi thiếu `mpx`): cú, larva, xe tăng 5; rùa,
đĩa bay hỏng, bạch tuộc 2; rùa đỏ, bạch tuộc đỏ 9; cá mập 7; đĩa bay 10.

**Trượt góc** (0x10006f738..0x10006f97c), d = số px lệch khỏi tâm làn về phía làn bên đang trống, làn mình bị chặn:
đi dọc: trượt sang khi **d ≥ 6**; đi ngang, làn trống ở **dưới**: lệch xuống chút nào cũng trượt; làn trống ở **trên**: phải lệch lên **> 16**.
SO_DO đo gộp các hướng ra ~10. MÃ, cần đo lại tách từng hướng.

**Khác:** Quỷ đỏ (+0xd1): không bấm gì vẫn chạy tiếp hướng cũ. `cur` = `rev`: đảo phím; `diar`: tự rải bóng (ĐO). +0xd3 = 1: không đi được.
+0xe0 / +0xe4 khác 0: bị đẩy trượt theo hướng đó tới khi đụng. Đĩa bay đi được trên thùng. Món vừa rơi: client chờ 31 ms × `hw` (10) ≈ 310 ms
mới coi là nhặt được, và chỉ áp dụng cho món thú cưỡi (MÃ).

**Đã thử, sai:** ô đặt bóng tính theo `(y + 4) // 40`: khớp 159 / 176, kém `y // 40` (165 / 176). Giữ công thức cũ.

## 9. Sự kiện tức thời: còn dấu vết ở đâu
Gói `event` chỉ có 1 chuỗi `name`. Có đầu ngữ thì xử lý riêng; không thì **phát tiếng rồi quên** (không có danh sách tên, server gửi gì phát nấy).
| Sự kiện | Dấu vết đọc được |
|---|---|
| **Ai đặt bóng** | gói không ghi chủ. Dùng `bst` + người gần nhất. Danh sách `st` (id những người đang đứng trên bóng, lúc mới đặt có cả chủ) **có trên đường truyền**, nhưng game chỉ giữ "mình có trong đó không" (+0x50) |
| **Ai nhặt món** | gói không ghi. 0x7bd238 cho mã, ô, giờ → ghép với người ở ô đó (theo x2, y2) |
| **Ai trúng** | +0xa1 bật; 0x7bb550 tăng 1 |
| **Ai thoát nhốt** | 0x7bd220 (id → giờ); 0x7bd208 (chỗ, giờ, chết hay thoát) |
| **Boss / máy dùng Kim** | không phân biệt được với tự thoát: chỉ thấy hết nhốt. Kim đôi có hiệu ứng ở 0x7bd310 |
| **Boss / máy bật khiên** | +0xa7, +0xdc; khiên đội 0x7bd1f0 |
| Khiên đỡ được | hiệu ứng `V/Item/ShieldFlash` ở 0x7bd310, gắn cho **mọi người đang có khiên**, không riêng người đỡ |
| Pet cứu, Superman, Sâm, lên cấp, chiêu FighterOfLegend | 0x7bd310: id, tên hình, giờ |
| Bóng bị đá / ném | bóng +0x08 (đang lăn), +0x54 / +0x58 ô đích; +0x14 đang bay, +0x18 / +0x1c ô đích |
| Phi tiêu, bắn kiếm | 0x7bd448 |
| Thùng vỡ / bị đẩy | 0x7bd2f8; khối 0x7bb650 +0x18 = giờ bị đẩy, +0x10 / +0x14 = lệch px |
| Máy bay thả đồ | 0x7bd148 |
| Hồi sinh | `RVH` 0x7bc378 + 0x7b57e4, `RVP` 0x7b57e8 / 0x7b57f4, `RVT` 0x7bc4b4 |
| Dùng món bị từ chối | 0x7bd478 (chữ) + 0x7bc4cc (hạn); gói `useres` |
| Sắp nổ cả map | chỉ hải cẩu có danh sách ô (0x7bfb08). Map thường: **không có báo trước** |
| Giờ server | 0x7b58d0 |

## 10. Có trên đường truyền nhưng game KHÔNG lưu
Chỉ ghi nhận, không làm gì với gói tin.
- Bóng: danh sách id đầy đủ `st`. Người: `s2dd`, `s2kb` (map quái mùa 2). Gói dựng trận: `bot`, `cid`, `deco`, `guild`, `gmark` của từng người không được
  hàm dựng trận đọc (mã nhân vật lấy lại từ `state`).
- `parts` (số phần của map), `dmg` (phiêu lưu), `dh`, `drop` (sống sót), `bx` (bom hẹn giờ), `ct` (thỏ), `dt`, `ld` (sâu), `src` (hộp thưởng).
- Lưu nhưng không mã nào dùng: `kick` (+0xa4), tia `tb` / `mf`.

## 11. Chắc chắn KHÔNG có trong bộ nhớ
- **Giờ nổ của bóng** (gói không có khoá nào). Tự tính: lúc hiện + 2,975 s.
- **Tầm nước, số bóng tối đa của máy** (server gửi 0). Tầm từng quả có ở `pw` khi bật Radar (ĐO: 2 trận, mọi bóng máy có `pw` ≥ 2).
- **Đồ trong thùng** khi chưa dùng Kính soi, và ngoài vùng 5×5.
- **Tên chủ bóng, tên người nhặt** dạng ghi sẵn (chỉ suy ra được, mục 9). **Máy định đi đâu**, phím máy bấm.
- Máu của máy thường.

## 12. Từng byte của các phần tử
"—" = không mã nào đụng (đệm). Phần không nhắc lại nghĩa: xem NHAN_VAT.md, BONG_BAN.md.

**Người (0x158):** +0x00 id · +0x18 tên · +0x30 mã · +0x48 hướng · +0x60 thú · +0x78, +0x7c x, y vẽ · +0x80, +0x84 x2, y2 server · +0x88 đang nhảy
(giây còn) · +0x8c tổng giây nhảy · +0x90 nhịp hoạt ảnh · +0x94 giây đã bị nhốt · +0x98 giây từ lúc gục · +0x9c px/s (chỉ mình) · +0xa0 đi · +0xa1 nhốt ·
+0xa2 sống · +0xa3 gục · +0xa4 đá được (không ai đọc) · +0xa5 đấm được · +0xa6 bất tử · +0xa7 khiên · +0xa8 đội · +0xac bóng · +0xb0 tầm · +0xb4 tốc ·
+0xb8 lời nguyền (chuỗi) · +0xd0 tàng hình (ma) hoặc nguỵ trang · +0xd1 Quỷ đỏ · +0xd2 ẩn · +0xd3 dính bẫy · +0xd4 dính keo · +0xd5 Sâm · +0xd6 có Radar
(không ai đọc) · +0xd7 Superman · +0xd8 ms Radar · +0xdc ms khiên · +0xe0, +0xe4 hướng trượt · +0xe8 giờ ném · +0xec giờ bắt đầu Sâm · +0xf0 giờ khoan ·
+0xf4 giờ đổi nguỵ trang · +0xf8 giờ bắt đầu `chg` (đang đổi thú?) · +0xfc vừa rơi thú · +0xfd đi lùi (MoonWalk) · +0xfe nguỵ trang · +0xff lặn ·
+0x100 `tg` (người khác có cờ này thì coi như không có mặt) · +0x101 thành nhím · +0x104 giờ thành nhím · +0x108, +0x10c giờ ngất / nháy mắt của nhím ·
+0x110 `se` (0–2, chưa rõ) · +0x114 giờ cá mập ăn bóng · +0x118 thú vừa mất · +0x130 giờ mất thú · +0x134..+0x154 map quái mùa 2: máu, cấp bóng, cấp nước,
xe tăng, `s2f`, `s2iv`, `s2cl`, hồi chiêu nổ lớn (+0x150), `s2sp`. Không còn khoảng trống.

**Bóng (0x90):** +0x00 cột · +0x04 hàng · +0x08 đang lăn · +0x09 — · +0x0c, +0x10 x, y · +0x14 bay · +0x15 bóng xe tăng mùa 2 (đi xuyên được) · +0x16 — ·
+0x18, +0x1c ô đích bay · +0x20, +0x24 hướng bay · +0x28 giây bay · +0x2c — (rác) · +0x30 kiểu · +0x48 id (8 byte) · +0x50 mình đang đè lên · +0x51 — ·
+0x54, +0x58 ô đích lăn · +0x5c bóng điều khiển · +0x5d — · +0x60 đặt lúc cưỡi gì (`hb`) · +0x78 tầm · +0x7c, +0x80 nơi bị ném · +0x84 giờ ném (bay
480 ms) · +0x88 quả thứ mấy của chủ · +0x8c hình bóng phiêu lưu · +0x8d —.

**Tia (0x38):** +0x00, +0x04 cột, hàng · +0x08 giây còn · +0x0c loại · +0x10 hướng · +0x14 — · +0x18 kiểu bóng · +0x30 `tb` (không ai đọc) · **+0x31 `nt`: tia
không gây dính** · +0x32 `mf` (không ai đọc) · +0x33 —. Trong 2 trận ghi thô cả 3 cờ luôn 0.

**Đồ (0x28):** +0x00, +0x04 cột, hàng · +0x08 mã · +0x0c, +0x10 bay từ đâu · +0x14 ms bay · +0x18 `ex`[0] (1, 2 = món có hạn) · +0x1c, +0x20 `ex`[1], [2] ms
tới hạn · +0x24 `hw` số khung chờ. Đấu trường: `ex` luôn 0, `hw` luôn 10 (ĐO). Mã 30–38, 67–70, 90–98 là nhóm xu / túi vàng (gồm 33, 34).

**Bẫy (0x50):** +0x00, +0x04 cột, hàng · +0x08 loại: `trap`, `pin`, `banana`, `glue`, `web`, `net` · +0x20 id người liên quan (tơ nhện nối tới) · +0x38 chuỗi,
bắt đầu bằng `h` thì vẽ kiểu khác. **Khối (0x2c):** +0x00 hàng · +0x04 cột · +0x08 kiểu hình · +0x0c lớp (`B1`, `S1`) · +0x10, +0x14 lệch px ·
+0x18 giờ bị đẩy · +0x1c..+0x24 trạng thái hoạt ảnh · +0x28 cờ vẽ. **Boss, quái con:** DO_THEM.md, không có khoảng trống.

## 13. Gói trong trận (mã, khoá, nơi lưu)
| Mã | Tên | Khoá → nơi lưu |
|---|---|---|
| 0x2001 | match_start | theme mode grid players omap boss chain cd: 0x7bb3d0.., 0x7bb480..0x7bb538, 0x7bc4b0, 0x7bc4bc |
| 0x2002 | loadout | remaining slots you field fseq: 0x7bcb30, 0x7bd430, 0x7bce60 |
| 0x2003 | state | người, bóng, tia, đồ, bẫy, boss, mv (thùng bị đẩy), pb (bỏ khối), bh (đổi hình khối), grid, ts, tl |
| 0x2004 | event | name: mục 9 |
| 0x2005 | rpg_map | grid omap part cd: dựng lại bàn phần kế; `parts` bỏ |
| 0x2015 | useres | ok cid remaining: 0x7bcb30, chữ báo |
| 0x2016 | pfix | f x y: server sửa vị trí mình |
| 0x2017 | dart | c0 r0 c1 r1 ms: 0x7bd448 |
| 0x2018 | scan | cells secs: 0x7bd418, 0x7bc4c8 |
| 0x2019 | match_result | rows winner winnerTeam…: cờ 0x7bb54c, bảng kết quả |
| 0x2020 | emote | pid code st: chỉ vẽ biểu cảm |
| 0x23f8 | stage_result | chỉ hiện chữ |
| 5 | pong | c: 0x7b58c8 |
| không có mã riêng | match_over, match_link | reason, up: 0x7bc49c, 0x7bc4a4 |

Mã con của `boss`: 0x2100 surv, 2110 tb, 2120 hg, 2130 capt, 2140 ncap, 2160 zomb, 2170 kart, 2180 rabb, 2190 wrig, 21a0 bula, 21b0 clov, 21c0 snowf, 21d0 magn,
21e0 seal, 2200 vng, 2300 rpg, 23f0 boss thường. Mã ngoài trận: 3, 6, 0x202–0x20e, 0x303–0x315, 0x402–0x422, 0x680, 0x880–0x883, 0xa80–0xa83, 0xc02, 0xd02,
0xe01, 0xe03, 0xf02, 0x21f0, 0x21f1, 0x3002.

## 14. Cách kiểm trong trận
| Thứ | Cách kiểm |
|---|---|
| Hướng game nhận 0x7bc418 | bấm 4 phím, thấy (−1, 0), (1, 0), (0, −1), (0, 1). Lần tới game nuốt phím: xem có về 0 không |
| Giờ server 0x7b58d0 | tăng ~0,033 mỗi gói; hiệu 2 gói so với giờ máy |
| Số lần nhốt 0x7bb550 | so với số lần +0xa1 bật; đầu trận mới có về 0 không |
| Bóng vừa bấm 0x7bd6d0 | hiện ngay khi bấm Space, mất khi bóng thật có trong 0x7bb420 |
| Món vừa nhặt 0x7bd238 | máy nhặt Nước thì có dòng (2, cột, hàng, giờ) |
| Lúc bóng hiện 0x7bdca0 | chỉ tin khi (giờ game − giờ ghi) < 3,1 s, vì id bóng lặp lại mỗi trận và bảng không xoá |
| Hết đếm ngược 0x7bc4bc | nhân vật bắt đầu đi được đúng lúc đó không |
| Trượt góc | đặt lệch 3 / 8 / 14 / 18 px, tách riêng 4 hướng |
| Boss | ghi thô 0x7bb308, 0x7be640, 0x7bfaa8, 0x7c14c0, 0x7c1520 và danh sách người suốt 1 trận boss |

## 15. Chưa rà được
- **59 khoá của chế độ khác + 11 khoá chung** (`camo` `tg` `se` `tb` `mf` `bri` `ex` `s2f` `s2iv` `s2cl` `s2sp`): tên 1–3 chữ, mã chỉ dùng để vẽ hoặc không dùng; phải
  thấy trong trận mới chắc.
- **344 ô nhớ tĩnh** không nêu tên: phần lớn là sảnh, hội, đồng hồ hoạt ảnh, bộ nhớ hình mà hàm vẽ trận cũng đụng tới.
- **Tên tiếng / sự kiện server gửi**: nằm ở server, file chương trình không có danh sách.
- **Vùng heap** không có con trỏ tĩnh: không thấy dữ liệu trận nào chỉ nằm ở đó, nhưng phân tích tĩnh không chứng minh được hoàn toàn.
- Phần x86_64 của file: không rà (máy chạy arm64).

## 16. Làm lại khi game lên bản mới
`lipo -thin arm64` → `otool -tV` → đọc bảng đầu hàm (LC_FUNCTION_STARTS) → theo luồng thanh ghi: `adrp + add` ra địa chỉ tĩnh, `ldp` từ vector ra con trỏ phần tử,
truyền qua lời gọi hàm → mọi lần đọc / ghi từng offset. Tên khoá lấy từ chuỗi ngay trước lời gọi đọc JSON.

## 17. Bản 3.0.2 (đo 22/12/2026, HLM36, máy mới; sha1 `5b9cb984…`)
- **Dời +8 byte** (đọc JSON thật ở sảnh): món lúc đầu trận 0x7bc9e8 → 0x7bc9f0; danh sách kênh 0x7bca28 → 0x7bca30; **kênh đang vào 0x7bca38 → 0x7bca40**; danh sách phòng 0x7bca48 → 0x7bca50;
  **phòng đang ở 0x7bca58 → 0x7bca60**. Triệu chứng khi còn địa chỉ cũ: `truoc_tran.py` báo SAI KÊNH 'None' dù màn đang ở Kênh 6. Đã sửa: an_toan, phong_khoa, kiem_ha_tang, san_boss/nick, san_boss/vung_boss.
- **Chỗ cũ vẫn đúng** (1 trận 185332, 143 s): màn, hộp, tên, người, bóng, tia, hướng game nhận, đếm ngược 3-2-1, số món còn (0x7bcb30), món từng ô, giờ gói.
- **CHƯA kiểm:** Kính soi (0x7bd418, 0x7bc4c8: trận này không dùng Kính), số lần server sửa vị trí (luôn 0), các ô riêng của săn boss (0x7be640, 0x7c14c0 không còn thấy mã tham chiếu trực tiếp).
- Đếm "địa chỉ còn được mã tham chiếu" KHÔNG đủ để kết luận khớp: 0x7bca38 vẫn có tham chiếu vì đã thành con trỏ của ô bên cạnh. Phải đọc giá trị thật.
- Code giờ theo 3.0.2: máy còn game 3.0.1 mà kéo code này về thì cũng báo SAI KÊNH, phải cập nhật game.
