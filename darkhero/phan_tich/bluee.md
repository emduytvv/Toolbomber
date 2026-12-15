# Phân tích trận BLUEE (MxD) – tập né với máy, Thuyền chiến 15

## 11:44 trận 20261215_114428_bluee_tap_boss
Bản code: ~11:44 (bản sau `bak_chudong`, trước `bak_hocchan`). Tool bật giữa trận.

- **Sống:** mất mũi tên ở 25,4 s (lên hàng 0), bị trúng nổ ~29,5 s nhưng khiên tự động (vòng hồng) đỡ; bị bọt nhốt ở hàng 0
  ô (11,0) ~35 s, gục ~40–44 s. Trận hết 51 s.
- **Nguyên nhân chết (lỗi tool):** đi lên hàng 0 rồi "mù".
  1. 25,36 s mũi tên mất khi đang ở mép trên hàng 1 (toi 11,5/1,9). Nhánh `p = p_cu` (hàng < 2, giữ 2 s) giữ **vị trí cũ
     đứng yên 2 s** (JSON 25,36→27,33 toi luôn [11.5, 1.9]). Đường là sang trái [(10,1)...] nên bước căn hàng
     `lech_y = 0,4 > 0,28 → LEN` được bấm liên tục theo vị trí cũ → nhân vật **tự đi lên hàng 0** (ảnh 0025.78, 0026.42:
     tên MxD sát mép trên).
  2. Ở hàng 0: `p is None → continue` nên **bỏ qua cả kiểm bọt nhốt (Kim), khiên, né** – chỉ bước mù. Máy đặt bóng (10,0)
     và (11,1) kẹp 2 bên (ảnh 0027.83, 0028.93); 35,97 bị nhốt (bọt xanh) mà **không dùng Kim** (Kim còn 1, log không có
     "Kim"), gục.
- **Lỗi khác:**
  - `ke_dich` báo 7–10 "máy" mỗi khung (4 máy thật): tên 2 chữ ("Zom Kang", "Kong Kong") tách thành 2 khối + vệt đỏ khác
    → BFS né cả vùng không có ai. Đề xuất: gộp khối gần nhau (dilate ngang rộng hơn, (3,15)) và bỏ trùng ô; giới hạn ≤ 6.
  - 0–4,1 s và 14,5–15,4 s `duong = null` (đứng yên): map lạ không biết tường → `vung()` tầm 15 xuyên cả bàn → gần như ô
    nào cũng "nguy hiểm".
- **Đề xuất sửa (ưu tiên):**
  1. `ne()`: bỏ giữ `p_cu` 2 s. Mất mũi tên khi `p_cu[1] < 2,2` thì coi **đang ở hàng 0**: `p = (p_cu[0], 0.5)` (cột cũ,
     hàng 0) rồi chạy bình thường (bóng, Kim, khiên, BFS từ (c,0)) – không `continue`. Khi vị trí là đoán (không thấy mũi
     tên) **không căn hàng** (bỏ nhánh `lech_x/lech_y`).
  2. `tim_cho`/`di_duoc`: cấm đi vào hàng 0 (r == 0 coi như tường đi, không phải tường chắn nước) – hiện chỉ cộng phạt 3.
  3. `ne()`: kiểm bọt nhốt (`cap.bong_bong`) và khiên **trước** nhánh `p is None` (bị nhốt ở hàng 0 vẫn bấm Kim).
  4. Khi `duong is None`: đừng đứng yên – chọn ô đi tới được có `te` muộn nhất (BFS sẵn có, lấy max te) thay vì None.
  5. Ghi bước mù vào quyet_dinh.txt (`{"t":..,"mu":phim}`) để phân tích.

## 11:46 trận 20261215_114644_bluee_tap_boss
Bản code: 11:46:40 (có "học chặn"). Tool bật giữa trận.

- **Sống:** ~83 s (JSON cuối 76,47; bọt nhốt ở hàng 0 ô (3,0) lúc 78,95; 83,03 thành hồn). Trận hết 93 s.
  Dùng hết 6 khiên trong 47 s (9,5 / 13,5 / 20,8 / 24,1 / 33,4 / 46,6), Kim 72,2.
- **Nguyên nhân chết:** **vẫn còn** lỗi hàng 0 của trận trước: 74,07→76,2 toi đứng im [3.7, 1.95] (vị trí cũ giữ 2 s),
  căn hàng bấm LEN → lên hàng 0 (ảnh 0074.24, 0075.04); 76,24 xuống được hàng 1 rồi lại lên hàng 0 (0076.60); bị nhốt
  ở (3,0) 78,95, không còn khiên / Kim (mà có còn cũng không bấm vì `p is None → continue`).
- **Lỗi mới gây phí khiên – "đẩy vào tường" 2 s không học được:**
  - 18,84→20,76: đường [(7,6),(6,6)] không đổi, bấm LEN từ (7,7) vào **sàn tàu** (7,6) suốt 1,9 s, không nhích
    (ảnh 0018.94–0020.61) → 20,81 khiên. 44,7→46,5: bấm TRÁI từ (1,9) vào **thùng gỗ** (0,9) 1,8 s (ảnh 0045.04–0046.53)
    → 46,58 khiên đội. 69,4→71,4: bấm LEN từ (0,2) vào (0,1) 2 s không đi → hết khiên → trúng nổ, bọt nhốt.
  - Lý do: học chặn reset khi toi lệch > 0,08 ô, mà mũi tên **nhấp nhô 0,1–0,3 ô** theo hoạt ảnh (toi y 7,4↔7,7;
    9,4↔9,53; 2,4↔2,67) → không bao giờ đủ 0,35 s. JSON chỉ có 4 lần "chan" cả trận.
- **Lỗi phụ:** đường lật qua lại mỗi khung (7,3–9,5: [(2,9)..] ↔ [(2,11)..]; 70,1–71,4: (0,1) ↔ (0,3)) vì `radar`
  nhảy 6↔24 ô giữa các khung liền nhau và `dh` 7–10 khối nhiễu → không đi hẳn hướng nào.
  Kim (ô 4, phím 86) bấm 72,17 → game hiện "Chưa dùng được" (ảnh 0072.43–0074.24): đúng là Kim Plus chưa đổi.
- **Đề xuất sửa (ưu tiên):**
  1. Học chặn (`ne()`, khối "học vật cản"): đo **tiến độ theo hướng đi** thay vì độ lệch:
     `tien = (p[0]-p_dung[0])*dc + (p[1]-p_dung[1])*dr`; nếu sau 0,4 s `tien < 0,2` → `ban.hoc.add(duong[0])`
     (bỏ điều kiện reset khi lệch > 0,08). Hoặc so tâm ô làm tròn: toi_o_nguyen không đổi 0,5 s mà vẫn giữ cùng hướng → chặn.
  2. Hàng 0 (vẫn còn, xem trận trước) – đây là lỗi gây chết cả 2 trận.
  3. Chống lật đường: giữ đích cũ (`dich_cu`) nếu nó vẫn an toàn và đi tới được; chỉ đổi khi đích cũ nguy hiểm.
     `lan_radar`: lấy OR/đa số 3 khung gần nhất để làn không nhấp nháy.
  4. Khiên: còn ≤ 2 khiên thì chỉ dùng khi thật sự không có đường (duong is None), không dùng khi có đường nhưng chậm.

## 11:49 trận 20261215_114914_bluee_tap_boss
Bản code: 11:49:14 (phần né giống bản 11:46:40). Tool bật giữa trận.

- **Sống:** ~53–55 s. 6 khiên hết lúc 35,9 s (6,4 / 10,4 / 16,3 / 28,2 / 32,5 / 35,9). JSON cuối 40,9 s; từ 41,2 s nhân
  vật đứng yên ở **(7,1)** 12 s (ảnh 0041.26 → 0050.03), 53,03 bị bọt nhốt cạnh máy Kong Kong, không Kim.
- **ĐÍNH CHÍNH 2 trận trước: vùng mù là hàng 0 VÀ hàng 1**, không chỉ hàng 0. Thanh HUD trên (y ~32–68) che mũi tên khi
  chân ở hàng 1 (mũi tên ở y ≈ 130 − 78 = 52). Bằng chứng: mọi trận, toi y nhỏ nhất đo được = 1,85–2,0 (chưa lần nào thấy
  < 1,85); ảnh 0041.26–0050.03 chân ở hàng 1 (y ~150), chỉ còn chóp đỏ mũi tên lộ dưới thanh HUD.
- **Nguyên nhân chết:** vẫn là vùng mù, nặng hơn: lần thấy cuối toi y = **2,0** nên điều kiện `p_cu[1] < 2.0` SAI → không
  giữ vị trí, không bước mù, không Kim, không né: **đứng im 12 s** tới khi bị nhốt.
- **Vẫn còn:** đẩy vào vật cản không học được: 4,1→6,4 bấm LEN từ (2,10) vào thùng (2,9) (ảnh 0003.97–0006.53, toi y
  10,4↔10,53) → khiên 6,41; tương tự 1,65–3,3 và 17,7–19,6 cùng ô (2,10). `dh` vẫn 5–10 khối / khung.
- **Đề xuất sửa (thay đề xuất "hàng 0" ở trên):**
  1. `Ban.di_duoc`: **cấm hàng 0 và 1** (`r <= 1` → False) trên map lạ (hoặc chỉ cho khi BFS không còn ô nào khác).
     `tim_cho`: bỏ phạt "+3 hàng 0", đứng ở r ≤ 1 coi như không an toàn để tự đi xuống.
  2. `ne()` khi mất mũi tên: ngưỡng `p_cu[1] < 2.0` → **`< 2.4`**; không giữ p_cu đứng im mà gán `p = (p_cu[0], 1.5)`
     (giả định hàng 1), không căn hàng, bấm XUONG trước; và chạy kiểm bọt nhốt + Kim + khiên **trước** `continue`.
  3. Học chặn theo tiến độ hướng đi (đề xuất trận 11:46) – mỗi trận phí 2–3 khiên vì lỗi này.

- **Bổ sung (ảnh 0012.05, 0029.99 trận này): `ke_dich` nhận cả chính mình.** Phần đỏ của MxD (áo / nơ đỏ, thú cưng,
  mũi tên) thành 1–2 "máy" ở (3,11),(2,12) sát chân mình; mỗi máy thật cũng ra 2 ô (tên + phần đỏ trên người, ô dưới).
  Vì `tim_cho` đòi `kc_dh(tu) >= 3` mới đứng yên, mình luôn "gần máy" → không bao giờ chịu đứng ở ô an toàn, đường lật
  qua lại. Đề xuất: trong `ne()` lọc `dh = [d for d in dh if abs(d[0]-toi[0]) + abs(d[1]-toi[1]) > 1]`; trong
  `ke_dich` gộp các ô cùng cột lệch ≤ 1 hàng (giữ 1), và chỉ nhận khối chữ mỏng (h trước dilate ≤ 10, tỉ lệ w/h ≥ 2,5).

## 11:55 trận 20261215_115550_bluee_tap_boss
Bản code: 11:55 (= `dh.py.bak_20261215_pt4`: cấm hàng 0, đoán vị trí, chống lật, học chặn theo tiến độ, Kim thường).
Trận từ đầu (có đếm ngược), map đầy thùng gỗ. BLUEE đội mũ đỏ to.

- **Sống:** ~87 s (JSON cuối 86,74; bọt nhốt ở (11,7) lúc 86,04, "SẶC NƯỚC" 88,46). Hết 6 khiên (18,4 → 74,8), Kim 56,4
  (lần này không thấy "Chưa dùng được"). Không lên vùng mù lần nào (`doan` = 0) – lỗi hàng 0/1 chưa tái hiện.
- **Lỗi chính – tự nhốt mình bằng "học chặn":** `duong = null` **80 %** thời gian, đứng quanh (11,7)–(11,8) gần cả trận
  (đứng im 8,3–14,4; 15,9–20,4; 27,4–34,1; 73,1–76,8…). Cả 7 ô học chặn đều học trong 7,2 s đầu: (9,7) 0,44 s, (10,6),
  (11,6), (12,7), (12,8), (11,9), (10,8) – bao kín 2 ô (11,7),(11,8).
  - (9,7) học lúc **0,44 s đang đếm ngược** (ảnh 0000.33 thanh đếm ngược, 0001.98 chữ "UI!!") – chưa đi được nên ô nào
    cũng "chặn".
  - `ban.hoc` **không bao giờ quên**: thùng vỡ rồi vẫn là tường. Ảnh 0055.01: (12,7),(12,8),(11,9),(10,8) là sàn trống mà
    tool vẫn đứng im, null.
- **Lỗi nhận bóng (mới, gây null + khiên phí):**
  - Tia nước lúc tan vỡ thành khúc ≤ 52 px → mỗi khúc thành **bóng mới** (đồng hồ 2,85 s mới): 86,63 có 18 "bóng", cả cột
    (4,0)…(4,12) (ảnh 0086.74 – ô xanh dọc cột 4; 0086.04 cột 11).
  - **Vật phẩm** bị nhận là bóng: bình thuốc xanh, vật phẩm bóng có mắt (ảnh 0055.01 ô (4,3),(7,3),(14,3); 0030.08).
  - Hào quang xanh của xHyo (HLM36) → bóng ở (4,0),(5,0),(6,0) đầu trận (ảnh 0000.33). Ô chân mình cũng hiện bóng mỗi
    ~0,8 s (2,05 / 2,96 / 3,56 / 4,36 / 5,04 / 6,80 s: te nhảy về 2,85) vì `bong_va_nuoc` chỉ bỏ ô mình khi bị nhốt.
- **Đề xuất sửa (ưu tiên):**
  1. `ban.hoc` thành dict ô → lúc học; **quên sau 3 s** (`di_duoc` chỉ chặn nếu `now - hoc[o] < 3`). Không học khi
     `now < 3.5` hoặc chưa từng thấy mình di chuyển trong trận (đếm ngược). Cần **2 lần** không tiến mới học.
     BFS: nếu không có ô an toàn, thử lại BFS **bỏ qua `hoc`** trước khi trả None.
  2. `bong_va_nuoc`: (a) khúc nhỏ nằm thẳng hàng / thẳng cột với ≥ 2 khúc nhỏ khác cách ≤ 1 ô = nước, không phải bóng;
     (b) bỏ khối có điểm tối (tổng BGR < 150) > 3 % trong khung (mắt / viền vật phẩm) hoặc cao > rộng × 1,3 (bình thuốc);
     (c) luôn bỏ khối ở ô mình nếu chưa thấy ô đó có bóng ≥ 2 khung trước khi mình đứng vào; (d) bóng mới chỉ nhận
     khi thấy 2 khung liền ở cùng ô.
  3. Vẫn cần: cấm cả **hàng 1** (vùng mù là hàng 0–1, xem đính chính 11:49); đoán `p = (p_cu[0], 1.5)` chứ không 0,5.

