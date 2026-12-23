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
- **SỬA 19/12 (14 trận HLM36, `nao_pro/cua_pro.py` hàm `truot`): trượt sang làn bên KHÔNG đối xứng.** Làn mình bị chặn (tường / thùng / bóng), ô bên + ô chéo trống:
  ép phím NGANG mà lệch XUỐNG ≥ ~2 px → trượt xuống ngay (6 / 6, sau 5–30 ms); lệch LÊN tới 9 px → đứng yên (0 / 19). Ép phím DỌC: lệch ngang 1–5 px đứng yên (0 / 27), ≥ 6 px trượt (2 / 2).
  Ép mép bàn: không trượt. Hay chết vì: đang ép thùng đứng trú, bom nổ làm vỡ thùng CHÉO → làn dưới vừa mở vừa có tia → bị trượt vào (trận 114418: giây 4,0, 38,9, 120,3). Dùng chung được cho `nao/`.
  **Kiểm lại bằng 70 trận BLUEE (`mon/do_truot.py`): ép ngang lệch XUỐNG trượt 82 / 83, kể cả chỉ 0,5–1,5 px (8 / 8)** → coi như lệch xuống chút nào cũng trượt; lệch lên và ép dọc < 4,5 px: như nhiễu (~7 %). Hàm chung: `mon/di_dung.py`.
- **Phím bấm SAU thắng** khi giữ 2 phím (cả ngược chiều). Bấm mới trước rồi nhả cũ: **không khựng** (≤ 16 ms, 17 / 19; lớn nhất 33 ms).
- Nhả trước 30 ms rồi mới bấm: khựng 39–46 ms. Đúng ý "luôn giữ ≥ 1 phím".

## 4. Vật cản
- **KHUNG VA VẬT 40 × 40 px quanh vị trí hình (x, y)** (đo 23/12/2026 từ 183 bản ghi 19–23/12, 2,52 triệu mẫu, game 3.0.2 cho cùng kết quả; báo cáo `tai_lieu/phan_tich/20261223_luat_va_vat.md`, hình `tai_lieu/di_ray/luat_va_vat_2.png`, script `do_dac/thu_nua_o/di_ray/va_*.py`). Khung này TO HƠN thân trúng tia (32 × 15) và không lấn được vào ô có tường / thùng / bom nằm sẵn dù 1 px (tường: lớn nhất 2 px, cỡ nhiễu). Hệ quả:
  - Chạy lệch tâm (ngang hay dọc, lệch bao nhiêu cũng vậy, 1 px cũng bị) mà ô chéo PHÍA TRƯỚC bên lệch bị chặn: tới đúng GIỮA ô thì game kéo thân về giữa làn rồi mới cho đi tiếp (hơn 14.600 lần kéo, 2 lần qua; đối xứng bốn hướng). Mất = lệch / tốc: 8,5 px ≈ 26 ms, 17 px ≈ 51 ms ở 333 px/s (p95 +8 ms). Ô chéo PHÍA SAU bị chặn: từ giữa ô trở đi lên đường được ngay (2.800 / 2.810).
  - Ô ngay BÊN (phía lệch) bị chặn: không bao giờ đứng lệch về phía đó được.
  - **Bom hiện ra lúc khung đang đè ô của nó (bom mình hoặc bom MÁY): chưa rời hẳn thì đi hướng nào cũng được** (chạy dọc cạnh 6.611 / 6.708, đâm thẳng vào 516 / 531); đã rời hẳn thì cứng như tường (1.598 / 1.598 bị chặn). Bom đang lăn / bay: chưa đo.
  - Trượt sang làn bên khi ô TRƯỚC MẶT bị chặn, ô chéo trống (số đo lại): ép ngang lệch xuống ≥ 1 px là trượt (550 / 552); lệch lên 1–14 px đứng yên (10 / 373), ≥ ~17 px trượt (4 / 4), 15–17 px chưa đủ mẫu; ép dọc lệch ≥ 6 px trượt cả hai bên (337 / 338). **NỢ: `mon/thong_so_mon.json` `di_dung.truot.ngang_len` = 9,5 px có vẻ sai (nên ~16); chưa sửa.**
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

## H. Bảng V, ô Ctrl, Lò xo, bẫy (19/12/2026 10:03–10:06, HLM36, 3 trận 1 máy Rất dễ, `do_dac/do_bang_v.py`)
- **Bảng V: con trỏ LUÔN bắt đầu ở ô X giữa (2,2)**, 3 / 3 lần mở; bảng xếp đúng như màn túi. Tới món bằng số bước cố định: Khoan ←← ↑↑, Radar ← ↑, Khiên đội ←← ↑, Keo → ↑↑, Bẫy chuột →→ ↑↑,
  Bóng tàng hình → ↑, Vỏ chuối →→ ↑, Kính soi ← ↓ (theo bộ xếp 10:02; tính từ `o_do`: ô góc k của màn túi = cột / hàng cùng chỗ trên bảng).
- **V → mũi tên → Ctrl = chọn + DÙNG luôn, bảng tự đóng.** Cả chuỗi 0,21–0,36 s (V 40 ms, chờ 30, mỗi mũi tên 20–25 + nghỉ 15–20, Ctrl 40 ms), 8 / 8 lần trúng món. Món ăn ~0,05–0,08 s sau Ctrl.
- **Đừng dùng Enter:** bảng chưa mở mà bấm Enter là MỞ Ô CHAT, phím sau gõ vào chat. Lúc đếm ngược V không mở được bảng (bấm 1 lần).
- **Ô Ctrl = số thứ HAI ở 0x7b5804** (chỉ số bảng 39 tên); −1 thì Ctrl dùng số thứ nhất. Nó đổi theo **món vừa dùng gần nhất (kể cả bằng phím số)** và **món vừa NHẶT**.
  → Trước khi bấm Ctrl phải đọc lại; khác món mình muốn thì đi đường bảng V.
- Ctrl khi đang giữ phím hướng: ăn (1 lần). Bấm Ctrl lần nữa với cùng món: ăn sau ≤ 0,056 s (3 lần).
- **Lò xo** (`spring`, phím số): bấm → bắt đầu ~0,06 s; bay **0,33 s** (người +0x88 đếm ngược từ 0,33, +0x8c = 0,33); đi đúng **2 ô: nhảy qua 1 ô vật cản** rồi đáp tâm ô sau nó. Đã nhảy qua bóng (1) và qua thùng
  (1), mỗi lần tốn 1 cái. Ô đáp phải trống (chưa thử ô đáp bị chặn). Vị trí server (x2, y2) chạy đều, hình vẽ đuổi theo chậm ~0,2 s.
  **Đang bay thì TIA KHÔNG CHẠM** (3 / 3, 10:10): bóng nổ ngay dưới lúc mới bay được 0,04–0,14 s mà không dính; chỉ dính 0,01–0,08 s SAU khi đáp vì ô đáp còn tia. → Nhảy ngang tia được, ô đáp phải sạch.
- **Khiên Plus** ở Đấu trường dùng được: ăn sau ~0,09 s, 2,97 s; đứng trên ô bóng mình nổ mà không sao (1 lần). Mỗi trận: Khiên Plus 3, Khiên 2, Khiên đội 1 (4,87 s).
- **Bẫy chuột** (`trap`, trong vector bẫy tên `net`): ô kẹp giữa 2 thùng trên / dưới thì đặt được, ô không kẹp thì không (1 / 1, không mất món). Khớp lời người dùng.
- Keo (`glue`) đặt được ở ô trống. Vỏ chuối không đặt được ở ô đang có keo (1 lần). Bóng tàng hình tên `hbomb`.
- **Thêm 19/12 chiều (bản ghi trận thật, `mon/do_bang_v.py dem`, nháp `khe_v.py`, `sau_chet.py`):**
  - Bảng V đang mở thì **Space bị nuốt**: BLUEE 39 / 920 lệnh đặt (24 trận 130544 → 144747), HLM36 6 / 723 (4 trận 144738 → 150751); mọi lệnh mất đều rơi đúng lúc bảng mở. Não vẫn ghi "đã đặt" → `bang_v.noi_vong` hoãn lệnh đặt.
  - **Mở bảng liền 2 lần được:** khe giữa Ctrl nhả và V kế 13–49 ms, món sau ăn 22 / 22 (khe 50–250 ms: 35 / 36). → Sâm + Radar + Kính bấm liền trong 1 lần khoá phím (`gom` trong `bang_v.py`).
  - **Boss chết rồi thì Radar không ăn:** 0 / 15 lần bấm (10 Ctrl hụt rõ, 5 lần hết bản ghi trước khi kịp xem), trước lúc boss chết 55 / 55. Lúc đó cờ `xong` = 0, `man` = 4: phải dựa vào cờ boss gục của não.
  - Ô Ctrl nhảy theo MỌI món vừa dùng (131718: Bóng điều khiển, Khiên, Keo, Đinh, Phi tiêu đều kéo Ctrl về mình); món dùng xong mà hết thì Ctrl sang món khác. Radar nối bằng Ctrl chỉ khi Radar là món dùng gần nhất: 9 / 55 lần.

## I. Phi tiêu, Bóng điều khiển, máy rời vùng nổ (19/12/2026, HLM36, trận thật)
- **Phi tiêu:** bấm → bom nổ 0,16 s (cách 2 ô), 0,37 s (cách 7 ô) → ước ~0,08 s + 0,042 s / ô (2 điểm, chưa chắc); kéo nổ theo cả chuỗi (1 lần, 3 quả). 1 lần ném cách 1 ô mà bom không nổ.
  Vector phi tiêu đang bay 0x7bd448 chưa bắt được mẫu nào.
- **Bóng điều khiển:** bấm → hiện 0,06–0,08 s; Space → nổ 0,12–0,18 s; cả đòn 0,25–0,34 s (4 đòn). 1 lần Space đầu không kích, bấm lại sau 0,36 s mới nổ.
- **Máy Cực khó rời vùng nổ của bom mình sau khi bóng hiện:** p25 0,17 / **trung vị 0,23** / p75 0,33 / p90 0,53 s (2.718 lượt, 14 trận; đo theo ô của x2, y2). Còn trong vùng lúc nổ: báo trước < 0,5 s 9 / 46,
  0,5–0,8 s 3 / 48, 0,8–2 s 17 / 179.

- **Phi tiêu, thêm số (19/12, 4 trận 104934 / 105248 / 111312 / 111626):** bấm → bom nổ 0,20 s (cách 2), 0,21 s (cách 3), 0,29 s (cách 4), 0,33 s (cách 5), 0,36 s (cách 6), 0,36 và 0,45 s (cách 7). 1 lần bom không nổ theo
  (cách 4), 1 lần ném xong bom tự nổ đúng giờ (0,82 s). Chưa rõ vì sao.
- **Bóng điều khiển:** 12 đòn / 4 trận: cả đòn 0,28–0,44 s, kích → nổ 0,14–0,19 s.
- **Bóng điều khiển BỊ BOM KHÁC LÂY NỔ** (19/12, `mon/do_lay.py`, 209 bản ghi, 352 quả của mình): 3 quả nằm trong chữ thập của bom khác lúc bom đó nổ (cách 1, 2 và 3 ô, tầm bom 8–10), **cả 3 nổ theo ngay trong cùng mẫu**,
  mình không bấm Space (121026 giây 7,29; 130544 giây 17,39; 133011 giây 14,68). 0 quả nằm trong tia mà không nổ. Mẫu chỉ 3 vì não tránh đặt chỗ sắp nổ và kích trong ~0,3 s. → Mọi chỗ tính coi như BỊ LÂY
  (`nen_mon.vung`, `loi_thoat.lich` đã sửa; cửa an toàn 2 não còn coi là không lây).
- **Phi tiêu bay theo hướng MẶT lúc game nhận món, không phải lúc bấm** (soi 6 lần ném ở 114733, 120700, 121015): 2 lần đổi phím hướng 6 và 10 ms sau khi bấm → bom nhắm tới KHÔNG nổ; 4 lần đổi sau 13–55 ms →
  nổ đúng. → Giữ nguyên hướng ≥ 50 ms sau khi bấm ném (chưa thử riêng từng mốc, mẫu ít). Không cần đứng yên.
- **Phi tiêu trúng ít với máy là do NGƯỠNG XẢ:** 12 lần ném / 4 trận, 4 lần ném khi xác suất ăn ~0 (chỉ vì phủ nhiều ô).
- **Bẫy chuột của MÌNH nhốt được chính mình** (121015: đặt ô 162 giây 26,4, giẫm lại giây 27,9 → nhốt, Khiên tự động KHÔNG bật). Với máy: 0 / 3. Vỏ chuối: lên sàn vài lần, chưa thấy máy nào trượt.
- **Keo, đặt qua bảng V:** 9 lần lên sàn (0,28–0,30 s từ lúc mở bảng), máy dính 6 (0,1–1,1 s sau). Các lần hụt trước đó là bot tự đóng bảng, chưa tốn món. Keo làm máy chậm bao nhiêu: CHƯA đo.
- **Bẫy chuột:** lên sàn 2, máy dính 0. **Bóng tàng hình:** tác dụng chưa đo được. **Vỏ chuối:** chưa dùng.
- **Bảng V đang mở thì phím số bị nuốt** (trận 105248 giây 43,9: khiên không lên).

- **MÁY CỰC KHÓ CHỈ TỰ THOÁT NHỐT ĐÚNG 3 LẦN** (19/12, 18 trận HLM36, 293 lần nhốt): đã thoát 0 / 1 / 2 lần → còn nhốt sau 0,7 s chỉ 4 / 2 / 3 %, chết 1 / 193. Đã thoát ≥ 3 lần → sau 0,7 s còn 65–100 %, sau 1 s 42–75 %,
  chết 39 / 100; phần còn lại thoát chủ yếu nhờ MÁY KHÁC TỚI CHẠM (34). → Lần nhốt thứ 4 trở đi: lao tới chạm ngay, chọn con ở xa đồng đội nó.

## K. Đá bóng: lần đầu gặp (19/12/2026, trận 101333, giây 32–180, 32 cú)
- **Quỷ đỏ (mã 13) cho ĐÁ ĐƯỢC BÓNG:** nhặt xong người +0xa4 (`kick`) = 1 tới hết trận (không chỉ tăng tốc). Khớp lời người dùng ở CHOT mục 7. Giày đá (mã 5) có thể giống, chưa đo.
- Đi / ép phím vào quả bóng kề: bóng **lăn thẳng tới khi gặp vật cản / mép bàn** (dài nhất 11 ô), ~0,055 s / ô (0,024–0,09), giờ nổ KHÔNG đổi. Ô của bóng trong bộ nhớ đổi theo từng ô nó lăn qua.
- Trận đó bot không biết mình đá được: ép vào bom để đứng yên là đá nó đi; 6 / 7 lần hết đường của trận nằm sau mốc này.

## L. Nửa ô: đứng lệch, bom rơi ô nào, quả nối trễ (21/12/2026, game 3.0.1, HLM36)
- **QUY ƯỚC VẼ ĐƯỜNG NÂNG CAO (người dùng duyệt 23/12/2026 ~15:10, hình mẫu `tai_lieu/di_ray/ba_phia_cua_o.png`, script `do_dac/thu_nua_o/di_ray/ve_ba_phia.py`; THAY dòng "vẽ theo thân" ngay dưới):** vẽ theo ĐIỂM XẾP Ô = (x, y + 4) (điểm game dùng để quyết nhân vật thuộc ô nào, bom rơi ô nào; là mép trên của thân). Mỗi ô có đúng BA đường, vẽ VẠCH MẢNH, không vẽ dải: đường trái và đường phải cách đường kẻ cột 3 px (nằm trong ô), đường dưới cách đường kẻ hàng phía dưới 7,5 px (nằm trong ô). MÉP TRÊN CỦA Ô KHÔNG CÓ ĐƯỜNG: phía dưới đường kẻ hàng không vẽ gì. Vệt bot vẽ theo cùng điểm đó. Lý do đổi: vẽ theo tâm thân thì đường ngang nằm cân trên đường kẻ hàng, người dùng tưởng ô dưới cũng có đường ("ĐƯỜNG NGANG LÀM GÌ ĐƯUOCJ CHO PHÍA DỨOI"). `ly_do_ngoai_khe/video.py`, `cham/mat_do.py`, `di_ray/ve.py` còn theo cách cũ: dùng lại thì sửa trước.
- **(CŨ, đã thay bằng dòng trên) VẼ / XEM HÌNH thì vẽ theo THÂN, không theo toạ độ hình (người dùng bắt lỗi 23/12/2026):** hộp thân 32 × 15 px nằm từ y + 4 tới y + 19, tâm thân = (x, y + 11,5). Lệch xuống 8,5 px = tâm thân đúng trên đường kẻ hai hàng. Vẽ ở (x, y) thì đường ngang trông lệch lên 11,5 px. Đã làm đúng ở `do_dac/thu_nua_o/ly_do_ngoai_khe/video.py`, `cham/mat_do.py`.
Hai nguồn: (1) 13 trận đo trực tiếp bằng `do_dac/do_dinh_luot.py` (11 lượt xong, đọc bằng `do_dac/doc_do_luot.py do_dac/ban_ghi/20261221_*_luot.jsonl.gz`);
(2) Codex rút từ 86 bản ghi sẵn có (66 trận pro + 20 trận đo, 1,09 triệu mẫu): báo cáo `tai_lieu/phan_tich/20261221_so_nua_o_tu_ban_ghi.md`, bảng thô `do_dac/ban_ghi/so_nua_o_tu_ban_ghi.json`.
- **Bom rơi ô nào (chắc cao):** ô chứa điểm **(x, y + 4) của vị trí HÌNH** ở mẫu cuối trước khi bấm Space: đúng 11.536 / 11.563. So với tâm ô: ranh ngang ±20 px, ranh dọc −24 (lên) và +16 (xuống).
  Đứng yên: lệch dọc từ −13,4 tới +15,8 px bom giữ hàng (664 lần); từ +16,2 tới +19,8 px bom xuống hàng dưới (18 lần); |lệch ngang| 15–19,5 px vẫn cùng cột (24 lần).
  Đang chạy ngang: lệch về phía trước 12–<15 px đổi cột 0/71; 15–<16 px 2/5; 16–<18 px 1/6 → khi lướt chừa ≥ 6 px tới mép phía trước, không bấm ở nhịp vừa đảo chiều (6 quả rơi ô phía sau đều sát lúc đổi hướng).
  Trễ Space → bom hiện: nhỏ nhất 35,6, p50 69,5, p90 89,9 ms.
- **Luật một phần ba (chắc cao với vị trí hình của mình, x2 / y2 với máy):** ngưỡng 316 px² giữ: dưới 316 mình dính 1 / 3.058 đợt (ca đó máy chủ đạt 480 ngay sau), từ 316 dính 22 / 23.
  **Phải CỘNG diện tích trên mọi ô có tia** (thân phủ hai ô, mỗi ô < 316 nhưng tổng 480 vẫn dính: 2 ca). Tia đơn: an toàn khi lệch xuống > 6,1 px (tia ngang ở hàng mình) hoặc lệch ngang > 14,9 px
  (tia dọc ở cột mình); nên chừa ~4 px: nhắm xuống 10–13 px hoặc ngang 19–20 px. Đo trực tiếp: lệch xuống 6,8 / 6,9 / 8,6 / 11,7 px 0/4 dính (chồng 294 / 291 / 237 / 138 px²);
  lệch ngang 16,5 / 20,9 px 0/2 dính (chồng 292 / 227). Không áp dụng khi đang bị game kéo trượt làn (ca dính 063435 giây 35,0: ép phím vào tường lúc lệch dọc, bị kéo xuống, chồng 272 → 358).
- **Cửa sổ "đặt được mà không dính" của HÀNG:** đứng lệch xuống 7–15 px: bom vẫn vào hàng đó, tia ngang của hàng đó không trúng. Của CỘT: lệch ngang 15–19 px (hẹp hơn).
  Bom của chính mình còn nhánh vuông góc: muốn nổ ngay mà không dính thì đứng ở góc ô (lệch cả hai chiều), như Đinh lướt.
- **Quả nối trễ (chắc vừa):** tuổi quả B (từ lúc HIỆN) lúc quả A nổ: < 150 ms nối 5/24; 150–<175: 3/7; 175–<200: 12/12; 200–<250: 41/41; ≥ 250: gần hết. Tính từ lúc BẤM: < 200 ms 0/16;
  200–<250: 2/7; 250–<300: 28/28; ≥ 300: 4.633 / 4.636. Quả chưa hiện lúc A nổ: 0/3. → nhắm quả hiện trước ≥ 200 ms, tức bấm trước ≥ 290 ms.
- **Bóng điều khiển (148 lần, chắc vừa):** đặt → hiện p50 72, p90 89 ms; Space kích → nổ p50 150, p90 182 ms (lần Space cuối), nhanh nhất không có bom khác kéo theo 105 ms.
  Bấm kích sớm hơn 120 ms sau khi đặt thì 13/38 lần phải bấm lại; từ 120 ms trở lên 0/110.
- **Phi tiêu (102 lần, chắc vừa):** trúng 92, hụt 9, chưa rõ 1; trễ bấm → nổ p50 240, p90 354 ms. **Rẽ dưới 10 ms sau khi bấm: trúng 12/21; rẽ sau 10–50 ms: 42/42; từ 50 ms: 38/39** → giữ hướng ≥ 50 ms sau ném.
  Lệch so với làn lúc ném: < 4 px trúng 58/60; 4–<8 px 28/33; 8–<10 px 6/9; chưa có mẫu ≥ 10 px. Cách bom 3 ô: trúng 32/34.
- **Máy để đo / tập:** máy Rất dễ và Thường tự nhốt mình rồi chết, 8/9 trận hết ở giây 30–70; máy Cực khó sống đủ 180 s nhưng bom tầm dài quét khắp sân (xem `../../BOTS.md`).
- **Chấm dính theo HÌNH trên máy mình, không theo vị trí máy chủ báo** (23/12/2026, game 3.0.2, máy rtt 11 ms, 18 cú Đinh lướt lô 25: 7 cú chỗ máy chủ ≥ 316 px² mà hình < 316: 0 dính; 4 cú hình ≥ 316: dính cả 4). Đứng yên > 0,15 s thì hình = máy chủ, lệch 0 px (28.156 mẫu, `cham/do_chong.py`).
- **Space → nổ trên Đinh theo máy:** rtt 36–50 ms: 40 / 66 / 96 ms (12 cú); rtt 11 ms: 17 / 40 / 75 ms (30 cú).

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

## M · Nhặt món khi thân đứng lệch (22/12/2026, bản 3.0.1, 45 bản ghi HLM36 ngày 20–21/12, chỉ đọc)
Lấy chỗ thân gần tâm ô có món nhất trước khi món mất (nhặt) hoặc trước khi đi khỏi (không nhặt).
- Lệch NGANG (lệch dọc < 10 px): dưới 12 px nhặt 757 / 773; 12–15 px 12 / 13; **15–21 px 2 / 2 (ít mẫu)**; từ 21 px 3 / 86.
- Lệch DỌC (lệch ngang < 10 px): từ 24 px trên tâm tới 15 px dưới tâm nhặt 800 / 817; từ 24 px trên trở lên và từ 18 px dưới trở xuống gần như không nhặt.
- Đọc số: khớp luật "món thuộc ô chứa (x, y + 4)", giống ô bom rơi. Đi trên đường nâng cao (lệch ngang 17, lệch xuống 8,5–11,5) nhiều khả năng VẪN nhặt được món ở ô mình và KHÔNG chạm món ở ô bên. Khoảng 15–20 px mới 2 mẫu: xem lại ở lô 20.
