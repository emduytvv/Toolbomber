# Số đo thật trong game (cho não bot)

Đo 18/12/2026 21:25–21:50, game **3.0.1** Mac, nick **BLUEE, Siêu Lucy**, Đấu trường, Thuyền Chiến 15, cửa sổ 800×632.
8 trận: 1 chỉ đọc (14,6 s, 1 máy Rất dễ, tự chết), 5 trận 1 máy Cực khó, 2 trận 4 máy Cực khó, không Radar. Thêm 3 trận 4 máy có Radar (mục A, F, G).
Số ghi dạng **trung vị (p10–p90, n)**. px = điểm ảnh bàn, ô 40 px; `dx, dy` = tâm mình − tâm ô tia, dy < 0 là mình ở TRÊN.

## Tóm tắt cho não
| Việc | Dùng số | Mức chắc |
|---|---|---|
| Tốc | **33,3 px/s × Tốc** (6 → 200, 10 → 334) | chắc |
| Đi / dừng | tức thì, không tăng / giảm tốc; phím → màn mình 10 ms; → **server 86 ms** | chắc |
| Bóng nổ | **2,975 s** sau khi hiện (~3,06 s sau khi bấm Space) | chắc |
| Tia | lan **33 ms mỗi ô**; mỗi ô có tia **0,76 s** | chắc |
| Tầm máy Cực khó | gốc 2, Nước +1, Ultra = tối đa, Quỷ xanh lá (17) −1; chốt **lúc đặt** | chắc (Quỷ xanh: 1 ca) |
| Vùng trúng | **\|dx\| < 15 và −29 < dy < +6** (không đối xứng!) | khá chắc |
| Đồ trong thùng | **phải dùng Kính soi**; sau đó đọc bộ nhớ đúng 18/18 | chắc |
| Radar → `pw` = tầm bóng máy | **đúng tuyệt đối, có ngay**; hiện sau khi bấm 95 ms; 30 s / cái, 6 cái / trận (mục A) | chắc |
| Chủ bóng máy | **số đếm `bst` (+0x88)** riêng từng người → nhận đúng chủ cả khi 2 máy chung ô (mục F) | chắc |
| Thùng đẩy được (tc15) | chỉ hình **Box03** (26 thùng, vị trí cố định), không phải tên "Box_Movable" (mục 4) | chắc |

## 1. Tốc độ
| Tốc | px/s | n đoạn |
|---|---|---|
| 6 | 199,9 (194–202) | 55 |
| 7 | 233,2 (225–235) | 119 |
| 8 | 264,8 (255–267) | 171 |
| 9 | 300,1 (298–302) | 49 |
| 10 | 333,8 (330–337) | 141 |

Không có tăng tốc: 50 ms đầu không chậm hơn lúc chạy đều. Vị trí đổi mỗi ~8,3 ms (theo khung hình).

## 2. Trễ phím
- Nhấn → vị trí mình vẽ (x, y) đổi: **10 ms (6–16, n 612)**. Nhả → dừng: **1 ms (0–5, n 465)**, trôi thêm ~2 px.
- Nhấn → vị trí server báo lại (x2, y2) đổi: **86 ms (67–108, n 441)**. Đây là khứ hồi, nên vị trí thật ở server trễ hơn màn mình
  một phần của 86 ms (chưa tách được chiều đi / về).
- **Với MÁY thì ngược lại**: (x2, y2) là vị trí mới, (x, y) là hình đang đuổi theo, chậm 15,6 px (4–21). Não phải dùng
  **x2, y2 cho máy**, x, y cho mình.

## 3. Rẽ góc, hai phím
"Làn" = ô trước mặt theo hướng bấm. Mỗi dòng là thử có đặt lệch tâm trước (1–19 px).
| Làn mình | Làn bên phía lệch | Kết quả |
|---|---|---|
| trống | chặn | **luôn rẽ được**, game tự trượt về tâm (11 / 11, lệch tới 18,8 px), mất 25–78 ms |
| trống | trống | đi luôn, **giữ nguyên độ lệch**, không về tâm (9 / 11; 2 ca trượt, chưa rõ) |
| chặn | trống | lệch **≥ 10 px: tự trượt SANG làn bên** rồi đi (8 / 8, mất 75–148 ms); < 10 px: đứng yên (4 / 5) |
- **Phím bấm SAU thắng** khi giữ 2 phím (cả ngược chiều). Bấm mới trước rồi nhả cũ: **không khựng** (≤ 16 ms, 17 / 19; lớn nhất 33 ms).
- Nhả trước 30 ms rồi mới bấm: khựng 39–46 ms. Đúng ý "luôn giữ ≥ 1 phím".

## 4. Vật cản
- Tường, thùng, mép bàn: dừng **đúng tâm ô đang đứng** (0,0 px, ~30 lần).
- Bóng đã rời chân: như tường, dừng ở tâm ô kề. Nhưng lệch tâm ≥ ~10 px và làn bên trống thì bị trượt vòng qua làn bên.
- Đẩy thùng: giữ phím **~0,26 s (0,255–0,285, n 6)** thì thùng nhảy 1 ô. **Thuyền Chiến 15: chỉ hình `O/Tile04/Box03` đẩy được**
  (tra 0x7bb650 → tên ở 0x7bb620; map này KHÔNG có tên `Box_Movable`): mọi lần mình đẩy được trong 11 trận đều là Box03 (9 / 9);
  ép Box00 / 01 / 02 đủ 0,45 s với ô sau trống: 0 / 9. Khối 0x7bb650 tự đổi (hàng, cột) sau khi đẩy. Chưa thấy chắc máy nào đẩy thùng (1 Box03 dời mà không rõ ai).
  138 thùng đầu trận giống hệt nhau ở cả 11 trận; 26 Box03 (cột, hàng): (2,3–6) (3,2) (3,7) (4,1) (4,8) (5,1) (5,9) (6,1) (6,10) (7,2)
  (7,10) (8,1) (8,10) (9,1) (9,9) (10,1) (10,8) (11,2) (11,7) (12,3–6). Map khác: phải dò lại hình nào đẩy được.
- Ra khỏi ô bóng mình vừa đặt: đi bình thường. Chưa đo riêng ngưỡng "ra nửa chừng rồi quay lại".

## 5. Đặt bóng
- Space → bóng hiện: **83 ms (70–104, n 144)**.
- Ô bóng = ô của **vị trí mình vẽ (x // 40, y // 40) lúc bấm**: 138 / 144. 6 ca lệch đều ở sát ranh (cách tâm 20–25 px):
  bấm Space khi còn cách ranh ≥ 5 px thì chắc ô.

## 6. Bóng và tia
- Nằm tới nổ: mình **2,975 s (2,960–3,009, n 137)**, máy **2,974 s (2,959–3,001, n 504)**. Số cũ 2,93 s hơi ngắn (đọc thưa hơn).
- Dây chuyền: nổ **cùng nhịp** (0 ms, n 24).
- Tia tới ô cách k: 33 × (k − 1) ms (k = 5: 132 ms, k = 9: 262 ms). Ô có tia **0,758 s (0,72–0,79, n 7.022)**; số "giây còn" bắt đầu 0,64.
- **Bóng và đồ KHÔNG chặn tia** (tia đi xuyên). Tường / thùng chặn, tia không phủ lên ô thùng. Thùng vỡ 3 ms sau khi nổ, đồ hiện ngay.
- Mọi tia kết thúc bằng ô **loại 2**: thấy loại 2 mà sau nó là sàn thì khoảng cách đó = tầm thật của quả bóng.
- **Nhặt Nước KHÔNG làm dài bóng đã đặt**: 26 / 26 ca máy nhặt giữa lúc đặt và lúc nổ; `pw` bóng mình cũng không đổi.

## 7. Vùng trúng tia
Từ 29 lần mình trúng và các lần đứng yên mà thoát:
| Phía | Trúng xa nhất | Thoát gần nhất |
|---|---|---|
| Ngang (trái / phải) | 14,8 px | 15–16 px, rồi 18 |
| Mình ở TRÊN tia | **dy = −29,3** (lấn ra ngoài ô tia 9 px) | −29, −35 |
| Mình ở DƯỚI tia | dy = +5,5 | **+7,2**, +9,7 (vẫn trong ô tia 10–13 px) |

→ Đứng ô ngay **trên** một ô tia phải ở nửa trên của ô; đứng **dưới** thì rất thoáng. Luật "ô x // 40" là sai theo chiều dọc.
- Cuối đời tia: máy còn trúng khi tia còn 0,05–0,06 s (2 ca); vào lúc còn ≤ 0,05 s thì thoát 5 / 5. Coi như chết tới khi tắt hẳn.
- Máy: 26 / 30 lần trúng là lúc hình vẽ còn ở ô bên, 15 lần trong đó cả x2 cũng chưa vào ô tia (một phần do vùng trúng lấn lên trên): đừng đoán máy theo hình.

## 8. Tầm bóng máy Cực khó
Mô phỏng theo đồ máy nhặt: **gốc 2; Nước +1; Ultra → tối đa; Quỷ xanh lá (mã 17) −1**. Khớp **310 / 310** quả đo được.
Công thức dựng xong ở trận thứ 5; 3 trận sau là kiểm độc lập (178 quả, không lệch quả nào).
| Máy | Tối đa sau Ultra | Số quả đo được |
|---|---|---|
| Zom Kang | 9 | nhiều (mọi trận) |
| Go Ril | 9 (1 trận) | 24 |
| Kong Kong | 8 (1 trận) | 34 |
| Ghost | 8 (1 trận) | 15 |

- Nước +1 kiểm chủ yếu trên Zom Kang; 3 máy kia gần như chỉ thấy tầm gốc và sau Ultra.
- Quỷ xanh lá: chỉ 1 ca (3 → 2), chưa phân biệt được "−1" với "về 2".
- Máy **nhặt đồ khi x2, y2 vừa chạm ranh ô** (cách tâm ≤ ~21 px), sớm hơn hình vẽ ~80 ms. Gán người nhặt phải theo x2, y2.
- Máy Rất dễ: tầm gốc 1, Tốc 1 (1 quả).

## 9 / B. Kính soi, đồ trong thùng
- **Không dùng Kính thì KHÔNG biết**: 2 trận không dùng và mọi trận trước lúc dùng, vector rỗng hoặc còn dữ liệu CŨ.
- Dùng Kính: dữ liệu có sau **~75–100 ms**. Vùng 5×5 quanh ô đứng (±2, đúng với đo cũ). Thùng vỡ ra đúng mã **18 / 18**.
- 1 thùng trong 5×5 không có trong vector mà sau đó ô ấy có Giày (có thể là thùng bị đẩy tới hoặc đồ rơi từ nơi khác).
- **Vector giữ nguyên sang trận sau**: phải xoá trí nhớ đầu trận, chỉ tin khi nó đổi sau lúc mình dùng Kính.
- Mở bảng V → dùng: 0,9–1,0 s, đứng yên. 1 / 4 lần bấm hụt. Kính nằm ô góc nên phải nhìn ảnh bảng V để chọn.

## A. Radar: `pw` = tầm thật của mọi bóng
Đo 18/12/2026 21:59–22:07, 3 trận 4 máy Cực khó (137 + 90 + 119 s, đều gục trước khi hết giờ), Radar ở ô 1, 14 lần bấm.
- **Tin được `pw` để thu hẹp tầm.** Quả nổ riêng lẻ: 443 / 443 nhánh mở của máy đúng bằng `pw`, 747 nhánh bị chặn đều ≤ `pw`, 0 lệch.
  Gộp mọi vụ nổ (cả dây chuyền), dựng vùng từ `pw` + lưới ngay trước nổ: 4.796 ô tia mới, **0 ô nằm ngoài vùng (THIẾU 0)**;
  42 / 5.498 ô dự đoán không có tia (THỪA 0,8 %). 13 quả dây chuyền "lệch" khi chấm từng quả là do tia quả khác đè lên.
- **Có ngay cho bóng đã nằm sẵn** (15 / 15) và bóng đặt sau (418 / 418, ngay mẫu đầu). `pw` không đổi trong đời bóng. Bấm → ms Radar
  (+0xd8) lên và `pw` hiện cùng lúc: **95 ms (89–111, n 7)**. +0xb0 (sức) của máy vẫn 0.
- **Mỗi cái 30,0 s** (4 đoạn chạy tới hết: 30,00–30,02). Hết thì `pw` về 0 **ngay cùng mẫu** (13 / 13 quả) → phải tự nhớ `pw` theo id bóng.
- **Bấm khi còn giờ = ĐẶT LẠI 30 s, không cộng dồn** (7 lần, còn 0,9–3,0 s → 29,96 s), phủ liền không hở (89,9 s và 117,7 s).
- **Mang vào 6 cái mỗi trận** (`radar` = 6 lúc vào). 6 × 30 = 180 s vừa đúng 1 trận: bấm cái sau khi còn ~0,1–0,2 s thì gần như phủ hết;
  bấm sớm 1,5 s mỗi lần thì phủ ~172 s. Tính từ số đo; chưa gặp trận nào sống tới lúc hết cả 6, nên chưa thấy bấm cái thứ 7.
- Dùng được từ giây trận 0,3. Phím 1 hàng số (18) và bàn số (83) như nhau: 8 + 6 lần, **0 hụt**. Xác nhận đã ăn: **+0xd8 tăng** (trong
  ≤ 130 ms; vòng lái thấy chậm nhất 230 ms); số `radar` trong 0x7bcb30 cũng giảm 1 nhưng `ghi.py` chỉ đọc mỗi 0,3 s.
- **Bấm lúc đang giữ hướng: không khựng** (6 / 6 lần giữ thẳng, tốc giữ nguyên suốt 240 ms sau khi bấm). 5 lần khác có đổi hướng nên không chấm.
- Không Radar: `pw` bóng máy luôn 0, `pw` bóng mình = sức nước mình. Có Radar thì `pw > 0` KHÔNG còn là dấu hiệu bóng mình → dùng **kiểu bóng**
  (+0x30: mình `BombDeco/Bomb271`, máy rỗng).

## F. Chủ bóng máy (`bst`) và tầm theo đồ nhặt
Đo trên 2 trận có byte thô (260 bóng máy, 24 bóng mình; trận Radar đầu ghi kiểu cũ nên không có).
- **`bst` (+0x88) = số thứ tự bóng của riêng người đó**, +1 mỗi quả, không nhảy số: cả 4 máy và mình đều liền mạch 1..n ở cả 2 trận.
  → Chủ = máy đã đặt đúng `bst − 1` quả; nhiều máy cùng số thì lấy máy gần nhất theo x2, y2. Phải đếm từ đầu trận.
- Máy gần nhất chỉ đúng 238 / 260; 38 quả có ≥ 2 máy trong 32 px, `bst` chọn ra đúng 1 máy ở 37. Quả còn lại (2 máy cùng số đếm, cùng ô) gán
  nhầm, lộ ra 0,5 s sau khi máy kia đặt quả cùng số ở xa → đổi lại. Lúc còn nhập nhằng: lấy tầm dài hơn. Chủ cách tâm ô ≤ 35 px.
- **Tầm = 2 + Nước, Ultra → tối đa, chấm bằng `pw`**: chủ theo `bst` **258 / 260** (THIẾU 1, THỪA 1, đều từ cặp gán nhầm trên; đổi lại thì
  260 / 260; luật đổi lại mới thử trên đúng 1 ca). Chủ theo máy gần nhất: 244 / 260 (**THIẾU 5**, THỪA 11). Tối đa vẫn 9 / 9 / 8 / 8.
  → Hết Radar vẫn biết tầm, miễn nhận đúng chủ. Trong 2 trận này không máy nào nhặt Quỷ xanh lá.
- Thú của chủ (+0x60) rỗng ở cả 284 quả; +0x8c là rác: không dùng để nhận chủ.

## G. Trường khác của người (byte thô, 2 trận)
- **Lời nguyền +0xb8, 12 s**: món 11 → `diar`: tự rải bóng (Ghost đặt 4 → 14 và 10 → 17 quả trong 12 s); món 12 → `rev`: **đảo phím**
  (mình giữ Phải, mặt quay Trái, 1 ca; Zom Kang 1 ca). Tốc không đổi. Superman xoá lời nguyền.
- Món 10 (Ma) → +0xd0 = 1 trong 15 s. Superman +0xd7: 12 s, chỉ số 9 / 8 / 10.
- **Chưa gặp**: đá / đấm bóng (+0xa4, +0xa5 luôn 0 ở cả 5 người, không quả nào bị đá / bay), +0xd1..+0xd4, trượt +0xe0, bẫy 0x7bb468.
- Gói server cách nhau 33–34 ms (p90 43–49); > 100 ms: 5 và 38 lần mỗi trận, lâu nhất 221 ms.

## C, D, E
- C. Kiểu bóng (+0x30): cả 4 máy đều rỗng, **không phân biệt được máy nào**; mình là `BombDeco/Bomb271`. Chủ bóng máy: người gần nhất lúc bóng hiện.
- D. Màn hình 0x7bc3fc: **4 trong trận, 3 phòng chờ, 2 sảnh** đúng. Cờ xong 0x7bb54c lên 1 khi hết trận và **giữ 1 cả ở phòng / sảnh**.
  Mình gục trước thì cờ vẫn 0: xem thêm cờ gục. Món từng ô 0x7bd430 đọc được. Món còn lại 0x7bcb30: Kính, Kim
  giảm ngay khi dùng, nhưng **khiên tự động cập nhật TRỄ** (bật 2 lần rồi vẫn ghi 2, chỉ về 0 khi có món khác được dùng) →
  bot phải tự đếm số lần cờ khiên bật.
- E. Bóng +0x50 = **mình đang đè lên bóng đó**, bất kể của ai: xác nhận (bật cả trên bóng máy, không bật khi máy đứng trên bóng của nó).

## Số phụ
- Kim: hết nhốt 47–84 ms sau khi bấm (n 5). Không Kim: gục sau 1,6–6,0 s (n 4). Máy tự thoát sau 0,48 s (0,31–0,59).
- Khiên 2,97 s; bất tử sau khi thoát ~1,0 s. Cả 7 trận: đúng **2 lần khiên tự động xanh lá** rồi lần sau bị nhốt;
  khiên tự động **đôi** (cautoshield) không đỡ lần nào, khớp CHOT.md.
- Nhịp đọc: 1 kết nối giữ suốt, gộp lệnh: ~0,06 ms / lần ngoài trận; trong trận mẫu ghi cách nhau 8,3 ms (theo khung hình).

## Cách đo
Bộ ghi đọc bộ nhớ liên tục, chỉ ghi phần đổi, kèm giờ mọi phím đã gửi. Động tác đo chạy ngẫu nhiên, né trước. Phân tích sau trên bản ghi:
`phan_tich.py ban_ghi/*.jsonl.gz --muc di,re,day,dat,bong,tam,trung,nguong,soi`.
Radar: `do_radar.py PID --kieu ngat|noi|don` → `phan_tich_radar.py`. Byte thô (chủ bóng, thùng, lời nguyền): `phan_tich_tho.py`. Từ 22:0x bản ghi có
thêm byte thô của người / bóng / tia / đồ / bẫy / khối (khoá `tho_*`, xem đầu `ghi.py`); nhịp đọc 4.421 → 4.274 lần/s (−3 %), khoá cũ giữ nguyên.
Thêm 9 ô nhớ mới 22:2x (`KHOA_MOI` trong `ghi.py`): nhịp đọc 4.295 → 4.074 lần/s (−5 %); chấm nghĩa bằng `kiem_o_moi.py`.

## Đã vấp
- Lưới đọc giữa lúc game dựng lại ra rác: chỉ nhận khi 2 lần đọc liền giống nhau (`doc_game.py`, sửa từ trận thứ 7; 6 trận trước có vài mẫu rác).
- Nhận tầm theo "ô nào có tia" sai khi nhiều quả nổ chồng: phải theo chuỗi ô cùng hướng tới ô loại 2, bỏ quả dây chuyền.
- Cửa sổ 800: mẫu ảnh `train/` (cắt ở 1200) khớp thấp và con trỏ game che biểu tượng LEVEL. `phong_do.py` có ngưỡng riêng + dời con trỏ.
- Game để sẵn nhân vật Thiên Sứ ở cả 2 nick; HLM36 không còn Siêu Thiên Sứ trong lưới. Kiểm nhân vật trước mỗi trận.
- Để yên ở phòng chờ khoảng 1 phút là bị đưa về sảnh (thấy 2 lần).
