# Dò thêm: tầm nổ bóng máy + đồ trong thùng (phân tích tĩnh mã máy, 18/12/2026)

Chỉ đọc file chương trình bằng `otool`, **chưa kiểm trên game đang chạy** (lúc làm không có game mở bằng dylib).
File `/Applications/SacNuocOnline.app/Contents/MacOS/SacNuocOnline`: bản **3.0.1**, sha1 `03e48f3f…`, phần arm64.
Địa chỉ lệnh dưới đây = địa chỉ trong file (gốc 0x100000000). Script kiểm: [do_them.py](do_them.py).

## Kết luận
| Câu hỏi | Trả lời | Mức chắc |
|---|---|---|
| Tầm bóng máy | Client **có đọc và có lưu**: khoá `pw` → bóng **+0x78**. Đã đo = 0 lúc thường; hình vùng tia khi bật **Radar** được vẽ từ chính `pw` → bật Radar thì `pw` phải là tầm thật của từng quả, kể cả bóng máy | Mã máy: chắc. "Server chỉ gửi `pw` khi mình bật Radar": suy luận mạnh, **chưa đo** |
| Tầm của máy (+0xb0) | Gói nhị phân có sẵn 1 byte `power` cho mỗi người; máy ra 0 nghĩa là server gửi số 0. Không thấy chỗ lưu thứ hai | Mã: chắc. "Server cố ý che": suy luận |
| Đồ trong thùng chưa vỡ | **Không có từ đầu trận.** Chỉ tới bằng gói riêng `scan` → vector **0x7bd418**, (cột, hàng, mã món) | Cấu trúc + chỗ lưu: chắc. Gói chỉ tới khi dùng Kính soi: suy luận mạnh, chưa đo |

→ **Radar**: 30 s mỗi cái, tối đa 6 mỗi trận (ITEMS.md) = đủ 180 s, có thể biết tầm mọi bóng cả trận.
→ **Kính soi**: vẫn phải dùng, nhưng đọc kết quả từ bộ nhớ, không cần nhìn ảnh.

## Bằng chứng: tầm bóng
- Đọc khoá `pw` (0x100034100) → `str w0,[sp,#0x7d8]` (0x100034108) = phần tử bóng +0x78. Cả file chỉ có 2 chỗ dùng chuỗi `pw`:
  chỗ này và bộ giải gói nhị phân (0x100372e78, byte +0xa của bản ghi bóng, đọc ở 0x10038b71c, luôn có mặt).
- Hàm vẽ `V/Game/Sensor`: lấy trường +0xd8 của người có id = mình (0x1000644c4); ≤ 0 thì bỏ (0x1000644d4); > 0 thì duyệt
  vector bóng, bỏ bóng đang bay và bóng có +0x78 < 1 (0x100064538), rồi vẽ từ tâm ra 4 phía, mỗi phía tối đa `pw` ô, dừng ở
  ô lưới khác 0. Không lọc theo chủ bóng. Nhịp chớp nhanh hơn khi +0xd8 ≤ 5000 → +0xd8 (khoá `rad`) là **ms Radar còn lại**.
- `V/Item/Sensor` là hình món `cons:radar` (0x1002ad5a8): Sensor = Radar.
- Người chơi: `maxBombs` / `power` / `speed` → +0xac / +0xb0 / +0xb4 (0x100032db4, 0x100032dd4, 0x100032df4). Thiếu khoá `power`
  thì mặc định là 2 (0x100032db8), mà máy đọc ra 0 → server có gửi, giá trị 0. Byte gốc đọc ở 0x10038ae84.
- Gói tia `blasts` không có chủ và không có tầm.

## Bằng chứng: đồ trong thùng
- Gói `scan` (so tên ở 0x10002fa58): làm rỗng 0x7bd418, đọc `cells` là mảng [a, b, c], đẩy từng phần tử 12 byte (0x100031c5c);
  `secs` (mặc định 10) × 1000 + giờ game → **0x7bc4c8** = lúc hết hiệu lực (0x100031c9c).
- Hàm vẽ (0x1000760d4–0x1000763e0): chỉ vẽ khi chưa tới 0x7bc4c8 và lưới[phần tử+4][phần tử+0] == 2, lấy hình theo
  phần tử+8 → thứ tự đúng là **(cột, hàng, mã món)**.
- Chỉ 3 chỗ trong mã chạm 0x7bd418: làm rỗng, đẩy thêm, vẽ. Gói `match_start` và `state` không có khoá nào về đồ trong thùng;
  `items` là đồ đã rơi; lưới chỉ có 0 / 1 / 2.
- **Vector không tự xoá** khi hết giờ / sang trận mới (chỉ xoá khi có gói `scan` mới): có lợi là hết giờ vẫn đọc được,
  nhưng phải lọc lưới == 2 và nhớ lúc vector đổi để không dùng nhầm dữ liệu trận trước.

## Khoá → chỗ lưu (gói `state`, trừ khi ghi khác)
### Người chơi (0x7bb408, phần tử 0x158): phần mới / rõ thêm
| Off | Khoá | Nghĩa |
|---|---|---|
| +0x88 / +0x8c f32 | `jump` / `jt` | đang bật nhảy (Lò xo?) / thời gian: suy luận theo tên |
| +0x94 f32 | (client tự đếm) | đặt về 0 khi không bị nhốt → thời gian đang bị nhốt |
| +0x9c f32 | `mpx` | giá trị 200 đã đo, nghĩa chưa rõ |
| +0xa4 / +0xa5 | `kick` / `punch` | có đá bóng (Giày đá) / đấm bóng (Găng): trước ghi "chưa rõ" |
| +0xa6 / +0xa7 | `inv` / `shield` | bất tử / khiên |
| +0xb8 chuỗi | `cur` | lời nguyền / hiệu ứng xấu: suy luận theo tên |
| +0xd0 | `gh` hoặc `camo` | tàng hình / nguỵ trang |
| +0xd1..+0xd4 | `dev`, `hid`, `root`, `slw` | quỷ?, ẩn, bị giữ chân, bị chậm: suy luận theo tên |
| +0xd5 / +0xd7 | `gin` / `sup` | đang có Nhân sâm / Superman |
| **+0xd8 i32** | `rad` | **ms Radar còn lại** (+0xd6 = cờ) |
| +0xdc i32 | `shT` | ms khiên còn lại |
| +0xe0, +0xe4 i32 | `slip` [2 số] | trượt vỏ chuối (hướng?) |
| +0x134..+0x154 | `s2hp`, `s2lv`, `s2lg`, `s2tk`, `s2f`, `s2iv`, `s2cl`, `s2nk`, `s2sp` | map Super Fighter (mã map chứa "MonS2"); `s2hp` mặc định −1. Máu của ai: chưa đo |

### Bóng (0x7bb420, phần tử 0x90)
| Off | Khoá | Nghĩa |
|---|---|---|
| +0x15 | `s2` | bóng của map MonS2? |
| +0x28 f32 | `ft` | thời gian bay (+0x14 = có bay) |
| +0x30 chuỗi | `sk` | kiểu (hình) bóng → gợi ý chủ, xem dưới |
| **+0x50** | `st` | **SỬA BONG_BAN.md**: không phải "chủ còn đứng trên" mà là **id của MÌNH có trong danh sách `st`** (so với 0x7bce60 ở 0x100034018). Bóng máy thì luôn 0 trừ khi mình cũng đứng đó |
| +0x5c | `rm` | bóng điều khiển (suy luận) |
| +0x60 chuỗi | `hb` | so với "tank", "ufo", "ufobroken": có thể là thú chủ đang cưỡi |
| **+0x78 i32** | `pw` | **tầm nổ** (> 0 khi bật Radar) |
| +0x7c / +0x80 / +0x84 | `spx`, `spy`, `spt` | điểm xuất phát + giờ của cú đá / ném |
| +0x88 / +0x8c | `bst` / `mb` | số đếm / cờ, chưa rõ |

+0x2c không được hàm đọc gói ghi: là rác, bỏ qua. **Giờ nổ và chủ bóng: gói không có khoá nào** → vẫn tự nhớ lúc thấy bóng.
Gợi ý chủ: `match_start` cho mỗi người một kiểu bóng (`players[].bomb`) → `std::map<id, kiểu>` ở **0x7bb498**; so với +0x30. Chỉ
phân biệt được khi các máy có kiểu bóng khác nhau (chưa đo).

### Tia (0x7bb438) và đồ rơi (0x7bb450)
- Tia: +0x18 chuỗi `sk` (kiểu bóng của quả nổ, cùng cách đoán chủ); +0x30 `tb`, +0x31 `nt`, +0x32 `mf` (cờ, chưa rõ).
- Đồ: +0xc, +0x10, +0x14 = `fx` (x, y, ms bay); +0x18..+0x20 = `ex` (3 số, chưa rõ); +0x24 = `hw` (mặc định 10).

### Biến tĩnh khác (gốc game + …)
| Offset | Nội dung |
|---|---|
| **0x7bc3fc** i32 | **màn hình: 4 = đang trong trận** (ghi ở 0x1000311f0 lúc dựng trận), 3 = phòng, 2 = sảnh, 7 = quảng trường; 0 / 1 = trước khi vào kênh (đoán) |
| **0x7bb54c** u8 | trận đã xong (`match_result`): giây trận ngừng tăng |
| 0x7bc4a0 u32 | giờ game (ms) lúc nhận gói `state` gần nhất (game còn nhận dữ liệu không) |
| 0x7bb3d8 / 0x7bb698 chuỗi | chế độ (`mode`) / mã map |
| **0x7bd430** vector<string> | món ở từng ô (`slots`, gói `loadout`) |
| **0x7bcb30** json | **số món còn lại** (`remaining`): {"radar": n, …}; loại ở +0 (1 = object), con trỏ `std::map` ở +8 |
| 0x7bb468 vector, 0x50 | bẫy `traps`: (cột, hàng, 3 chuỗi ở +8, +0x20, +0x38) |
| **0x7bb308** struct | **boss** chung: có boss +0; `kind` +0x08, `name` +0x20, `st` +0x38, hướng +0x50, x / y f32 +0x68 / +0x6c, **hp +0x7c, max +0x80**, `floor` +0x84, `inv` +0x88, `angry` +0x89, `stage` +0x8c, `left` +0x90, `time` +0x94 |
| 0x7bb3b8 vector, 0x40 | quái con `mobs`: `k` +0, hướng +0x18, x / y +0x30 / +0x34, `d` +0x38 |

Một số chế độ (hải cẩu, zombie, đua xe…) cũng dùng khoá `boss` nhưng rẽ sang hàm khác. Dark Hero / Super Fighter có đi qua struct
này không: chưa đo.

Tên món trong `slots` / `remaining`: dart, needle, shield, spring, potion, revive, ginseng, sginseng, scanner, can, spanner, banana,
pin, trap, autoshield, cloak, tshield, glue, drill, radar, remote, hbomb, oxygen, cautoshield, cneedle, needleplus, shieldplus…
(bảng 39 tên ở 0x1007b5b18).

### Mã món đầy đủ (dùng cho cả `scan` và đồ rơi; theo tên hình trong game)
1 ItemBomb · 2 ItemFire (Nước) · 3 ItemRoller (Giày) · 4 ItemMaxPower (Ultra) · 5 ItemShoe (Giày đá bóng) · **6 ItemPunch (Găng)** ·
7 Owl · 8 Turtle · 9 Airship · 10 Hollow (Ma) · 11 / 12 Skeleton0 / 1 · **13 RedDevil (Quỷ đỏ)** · 14 Turtle1 · 15 AirshipBroken ·
16 SuperMan · 17 GreenDevil · 27 ItemWildGinseng · 40 Dart · **41 Niddle (Kim)** · 42 Bond · 43 Scanner (Kính soi) · 44 Spring ·
45 Shield · 46 Oxygen · 47 Trap · 48 Banana · 49 Drill · 50 Pushpin · 51 RadioBomb · 52 HollowBomb · 54 Sensor (Radar).
Còn 18–26, 28, 58–66, 72–79, 99, 104, 105 cho thú / map riêng. 33 / 34 (túi) không có trong 3 bảng này.

## Offset cũ còn khớp không
Còn khớp, bản trên đĩa vẫn 3.0.1: mã máy tham chiếu đúng 0x7bb3f0, 0x7bb408, 0x7bb420, 0x7bb438, 0x7bb450, 0x7bb540, 0x7bb548,
0x7bb620, 0x7bb638, 0x7bb650, 0x7bc4f4, 0x7bc604, 0x7bce30, 0x7bce60; cỡ phần tử 0x158 / 0x90 / 0x38 / 0x28 cũng khớp.

## Cần kiểm khi có game
Chạy `~/SacNuocAutoClick/.venv/bin/python Bot_auto/bo_nho/do_them.py PID --theo-doi` trong 1 trận Đấu trường, rồi:
1. Dùng **Radar**: +0xd8 lên ~30000 và `pw` mọi bóng (cả bóng máy) > 0? So `pw` với chiều dài tia thật. Hết Radar `pw` về 0?
   +0xb0 của máy có đổi không?
2. Dùng **Kính soi**: 0x7bd418 đổi đúng lúc dùng? Phá thùng xem món rơi có khớp mã. Có món ngoài khối 5×5 không?
3. Vào trận mới, chưa dùng Kính: vector còn dữ liệu trận trước? (đọc mã thì có)
4. 0x7bc3fc = 4 trong trận, 3 ở phòng, 2 ở sảnh? `remaining` giảm khi dùng món?
5. `sk` của bóng có khớp 0x7bb498 và khác nhau giữa 4 máy không?
6. Gặp boss: 0x7bb308 hp / max và `s2hp` của người chơi.

## Cách dò lại (bản game mới)
`lipo -thin arm64`, `otool -tV`, ghép `adrp` + `add` thành địa chỉ, tìm chuỗi khoá ("scan", "pw", "rad"…). Phần tử dựng trên ngăn xếp
ở `sp+0x760`: lệnh `str …,[sp,#0x760+off]` ngay sau khoá cho biết offset. Gói nhị phân được đổi sang JSON trước (hàm 0x10036ab90,
mã gói 0x2001..0x2020; `state` = 0x2003, `scan` = 0x2018) rồi mới vào hàm đọc JSON, nên tra ở hàm đọc JSON là đủ.

## Mở gấu: máy mình không biết trước quà (21/12/2026, đọc mã máy arm64 bản 3.0.2)
- **Đã bắt gói thô lúc mở bảng, bộ 6 gấu thường mới** (xyztt mở bằng `mo_nick.py 4 xyztt`): lớp ngoài chỉ có `bear`, `ok`, `profile`; `bear` = blood, bpay, cost, freeRegen, gauge, gmax, held, hits, key, keyItem, keys, klist, lcost, lk, lucky, mode, pvLeft, r, regenCost, used, thêm `hot` = 5 món HOT trên bảng (id, tên, giá, grade). **Không có món của con nào.** `lk` rỗng ở gấu thường.
- Mọi thao tác gửi server `/api/gacha`, `game=bear`, `op` = open / hit (kèm `idx`) / regen / key / bstart / refund / close.
- Gấu thường: game chỉ lấy số con còn lại `r`, 6 ô để trống. Gấu tím (12 con, `lk`): mỗi con có `open`, và chỉ con đã mở mới lấy món `got`.
- Món về sau khi đập (`got`) hoặc sau khi mua Xem trước (`preview`, 100 điểm may mắn). Đập gấu thường xong game hiện `others` (món các con khác) rồi xáo lại.
- Chưa bắt gói lúc đập / Xem trước / gấu tím (tốn chìa, điểm). `hot` đổi mỗi lần mở bảng dù không đập con nào, không gắn với con nào.
- Bắt gói: quét vùng ghi được ≤ 64 MB tìm `"bear":{` ngay lúc bấm; để vài giây là bị ghi đè. Đang Thách thức thì không đóng được bảng; lượt dở server giữ qua mở lại game.
- Địa chỉ 3.0.2 (gốc +): số con `r` 0x7c0e08, gấu tím 0x7c0e19, các ô 0x7c0ce0 (mỗi ô 0x18), gói trả lời lần đập 0x7c0e38.
