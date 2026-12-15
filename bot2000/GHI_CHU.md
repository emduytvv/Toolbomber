# BOT 2000: đánh máy level Cực khó (map Sự kiện 2)

Ghi chú 14/12/2026: lời người dùng tả và những gì đã thử thật. Script thử: `thu1.py` (chơi 1 trận có nhìn màn),
`b2k.py` (nhận diện + bản đồ), `probe.py` (phát phím theo giờ + chụp).

## Kết quả thử

- Trận thử 9 (`ESC=3 WAIT=4.0 thu1.py`): **THẮNG**, chữ THẮNG ở ~41 s sau F5. Dùng hết 3 đinh + 3 bóng điều khiển
  + 5 khiên bấm tay. Sau trận game tự về phòng chờ (đếm ngược ~5 s), phòng vẫn giữ máy và map.
- Các trận trước (chưa có quy tắc "máy phải đi ≥ 3 bước mới né được") chỉ dính 3/6 lần, không thắng.

## Map Sự kiện 2

- Lưới 15×13, ô 40 px, gốc (20, 72) ở cửa sổ 800×632. Ô (cột, hàng).
- **Lỗ đen cố định** (trận nào cũng vậy), 27 ô, danh sách `HOLES` trong `b2k.py`.
- **Bóng nổ ngay trên một lỗ đen thì cả 27 lỗ nổ**, mỗi lỗ nổ chữ thập 1 ô (bị khối chặn). Nước chảy qua lỗ đen
  (bóng nổ ở ô bên cạnh) thì **không** kích dây chuyền: bóng phải nằm đúng trên lỗ.
- Lỗ đen **đứng lên được**.
- Mình spawn ngẫu nhiên trong khu cột 0–1, hàng 0–3 (có cột xanh bao quanh). Lỗ đen trong khu đó là **(1,1)**.
- Thùng vàng (2,1) chịu được nước, không vỡ, nhưng **đẩy được** nếu giữ phím đi vào nó lâu (giữ D 0,7 s là đẩy đi;
  0,3–0,4 s thì chưa). Thùng gỗ nâu thì vỡ.
- Game cho đi lúc ~3,25 s sau F5, có trận tới ~3,55 s: phím đi trước lúc đó bị mất.
- Bản đồ ô đi được (`WALK`) lấy theo độ sáng dải dưới mỗi ô (sàn sáng, khối có chân tối). Ô dính nước khi nổ
  dây chuyền: `DANGER` = lỗ đen + ô đi được sát lỗ.

## Đi tới lỗ đen (1,1)

- Tốc độ Siêu Lucy ~285 px/s (~0,14 s một ô). Nhìn màn để dừng thì hay trượt quá ô (trễ chụp + trễ nhả phím).
- Cách chắc: giữ A 0,35 s + W 0,6 s (dồn vào góc (0,0)) → S 0,14 s (xuống (0,1)) → D 0,4 s (thùng vàng (2,1) chặn,
  dừng đúng trên (1,1)). Không cần nhìn màn. Tới nơi khoảng 4,9 s sau F5.
- Nhận vị trí mình: băng đô đỏ trên tóc (cỡ ~18×7 px), tâm ô = (giữa băng đô + 4, mép trên + 44). Mũi tên đỏ trên đầu
  nhấp nháy to nhỏ và bị che ở hàng 0–1, chỉ dùng làm phụ.

## Kích nổ

- Ô vật phẩm lúc thử: 1 bóng điều khiển x3, 2 đinh x3, 3 khiên tự động đôi x1, 4 khiên tự động x2, 5 khiên x2,
  6 khiên Plus x3. Số phụ 1–6 = mã Mac 83–88.
- Thứ tự: bật khiên (ô 6 hoặc 5) → 0,08 s → đinh (ô 2) hoặc bóng điều khiển (ô 1) → 0,03 s → Space. Nước tới máy
  khoảng 0,25 s sau khi bấm.
- **Đang có khiên thì bấm khiên mới không ăn** (số lượng không giảm). Khiên của mình chỉ hiện vòng hồng khi nước
  chạm, nhấp nháy khi sắp hết (~2,2–2,5 s sau khi bật). Khiên tự động (ô 4) có tự bật cứu mình.

## Máy Cực khó (Zom Kang)

- Dính: bị nhốt trong bóng ~0,5 s rồi bóng vỡ, sau đó mờ nhấp nháy ~0,6 s.
- **Né rất nhanh**: thấy bóng là chạy, ~2 ô trong 0,3 s. Nên chỉ kích nổ khi máy đứng ở ô dính nước mà phải đi
  **≥ 3 bước** mới ra chỗ khô (`escape_steps` trong `b2k.py`).
- **Khiên của máy**: vòng hồng hiện lúc nước chạm. Kích nổ lần 2 chỉ ~2 s sau lần dính đầu thì bị khiên chặn; chờ
  4 s sau khi bóng vỡ thì dính. Đang dùng: chờ 4 s sau mỗi lần dính.
- Không có thanh máu ở khung người chơi. Lúc chết máy nằm bẹp, ~1,5 s sau hiện chữ THẮNG.
- Máy tự đặt bom và hay làm nổ dây chuyền. Khiên tự động của mình đỡ được.

## Thử thêm

- Trận thử 9 thắng là **hên** (người dùng xác nhận): máy chết sau 5 dame, có 1 lần xịt. Bình thường cần đủ 6.
- Đinh dùng xong là mất, không nằm lại trên lỗ: thử 10 chỉ bấm Space ở các lần sau thì bóng thường nổ sau
  **~3,05 s**, máy né hết. Mỗi trận chỉ có 6 lần nổ ngay (3 đinh + 3 bóng điều khiển), nên không được trượt lần nào.
- Quy tắc "≥ 3 bước mới né được": 6/7 lần dính (thử 9 + 10). Lần trượt máy ở (7,12) (có thể khiên máy chặn mà
  không bắt được vòng hồng).

## Bản chạy được: `bot2000.py PID [SO_TRAN] [--anh]` (14/12/2026)

- Lượt 5 trận cuối (`ESC=1`): **thắng 3/5**, trận thắng xong trong **24–30 s**, dính 18/27 lần nổ. Bỏ trận thì
  tự vào lại phòng từ sảnh trong 2–4 s (TẠO PHÒNG → ĐẤU TRƯỜNG → thêm máy → LEVEL lên tới "Cực khó" → CHỌN BẢN
  ĐỒ → "Sự kiện 2" → XÁC NHẬN; làm tiếp từ màn đang hiện).
- Thêm quy tắc "cả thân" (người dùng nói: máy đứng vắt nửa ô nước nửa ô khô thì không dính; tool xét tâm máy
  ± 12 px phải cùng nằm trong vùng nước): **thắng 4/5**, dính 21/25, trận thắng 30–35 s.
- Quy tắc nổ: máy ở ô đen hoặc 4 ô quanh ô đen (ô đi được), **trừ khi** đoán theo hướng chạy thì 0,3 s sau máy
  đã ra khỏi vùng nước (máy đang chạy khỏi bóng của chính nó thì đừng nổ). Ô cần ≥ 3 bước để né thì nổ luôn.
- Sau khi máy dính: chờ 4 s (tính từ lúc máy hiện lại) mới nổ tiếp, vì dame xong máy hay bật khiên. Bị khiên chặn
  thì chờ 3,5 s.
- Chấm dính: ngay sau nổ mà thân máy biến mất khỏi nhận diện ≥ 0,25 s (bóng nước che màu) = dính. Đếm điểm xanh
  của bóng thì sai ở hàng dưới cùng.
- Phím: mỗi phím giữ **40 ms** (20 ms thì game hay bỏ phím: bóng điều khiển nằm đó không nổ, máy thấy bóng trên
  lỗ đen là đứng yên chỗ an toàn). Bấm xong 0,3 s chưa thấy nổ dây chuyền thì bấm Space lại.
- Nhận máy: thân xanh vàng, tìm từ y = 34 (máy ở hàng 0 thì đầu tràn lên trên mép bàn), tâm ô = mép dưới thân.
- **Số dame để máy chết không cố định: có lúc 4, có lúc 5, phần lớn là 6** (người dùng nói 14/12/2026). Vì vậy
  có trận thắng chỉ sau 3–4 lần mình làm dính (thêm vài lần máy tự dính bóng của nó), có trận dùng hết 6 lần nổ vẫn
  chưa chết. Tool không đếm được máu máy (khung người chơi không có thanh máu): cứ đánh tới khi thấy THẮNG.

## Đường đi quen của máy (rút từ 24 trận đã chụp, `log/`)

Máy đi gần như cùng một lộ trình mỗi trận (lúc bị mình đánh):
- 3,2 s ở (14,10) → (14,11) → (14,12) → (13,12) → (12,12) → **(11,12) lúc ~4,3 s, đứng 1–4,6 s** (đặt bom).
- Về **(14,10) lúc ~8–10 s, đứng ~3 s** (ô khô, chỗ nấp).
- ~11,5–13 s đi vòng dài: (13,12) → … → (4,12) → (4,11) → (4,10) → (3,10) → (3,9) → (2,9) → (2,8) → (1,8) → (1,7)
  → (0,7) → (0,6) → (0,5) → (1,5) → (2,5) → (3,5) → (3,4), rồi đi ngược lại. Gần hết là ô dính nước liền nhau,
  ~0,2 s một ô. Gặp bom ở lỗ đen thì máy hay quay đầu (người dùng nói).
- Lần dame 1 hay dính ở (11,12)/(13,12) ~5 s; lần 2 ở (14,11)/(13,10) ~13 s; lần 3 ở (1,5)/(2,5)/(2,8) ~18–20 s.

## Lượt thử 14/12 17:42 (đi tới lỗ đen theo ô spawn)

- Thắng 1/4. **Trận spawn (0,1): cả 6 lần "chưa nổ"** (bóng không nằm trên lỗ (1,1)): đường đi tắt `D 0,3 s` từ
  (0,1) hỏng, phải xem lại ảnh `log/20261214_1743*` (có thể bắt đầu giữ phím quá sớm, trước ~3,25 s game chưa cho đi).
- Các trận khác vẫn dính lần 1 ở ~5,1–5,7 s.

## Máy không có máu: "dame" = máy mất 1 món phòng thân (người dùng giải thích 14/12/2026)

- Mỗi lần nổ trúng, máy phải dùng 1 món: **bật khiên** (vòng hồng) hoặc **bị nhốt rồi dùng kim** thoát (~0,5 s). Hết
  món thì bị nhốt luôn và chết (thấy máy bị nhốt ~6 s rồi chết).
- **Máy giống mình: có khiên tự động (sắp dính là tự bật, hiện vòng hồng) và kim (bị nhốt thì thoát ~0,5 s), có
  thể nhiều kim hơn** (người dùng nói 14/12). "khiên" và "dính" trong nhật ký đều là máy mất 1 món.
- **Người dùng nói lại (14/12 19:27): máy thường có khoảng 6 món (kim + khiên)**, mỗi dame máy mất 1 món. Vậy
  thường phải trúng ~7 lần, mà mỗi trận chỉ có 6 lần nổ ngay: trận thắng là gặp máy ít món hoặc máy tự dính bóng
  của nó. Muốn thắng nhiều hơn cần thêm lần nổ ngay (ý: Phi tiêu x3, ném trúng bóng là nổ ngay).
- (Ghi trước đó) **Số dame = số món + 1**: thường máy có 5 món (3 khiên + 2 kim) nên lần trúng thứ 6 là chết; có máy ít món hơn
  (chết sau 4, 5 dame). Hai trận 18:22:55 và 18:30:09 trúng 6 lần (3 dính + 3 khiên) mà máy vẫn sống: có thể 1 lần
  "khiên" là nổ trúng lúc khiên cũ còn hiệu lực (không mất thêm món), hoặc máy có 6 món.
- ⇒ Kết quả **"khiên" cũng là trúng**, chỉ "trượt" là phí. Tính lại: bóng điều khiển 17/18 lần có tác dụng (8 dính +
  9 khiên), không kém đinh.
- Mỗi trận chỉ có 6 lần nổ ngay, nên với máy 5 món thì **phải trúng cả 6 lần**, không được trượt lần nào.

## So thứ tự dùng đồ (game mới mở, đi đúng 12/12, 14/12 18:54 và 19:21)

- Đinh trước, bóng điều khiển sau: **thắng 4/6**, trận thắng 21–32 s; đinh 18/18 dính.
- Bóng điều khiển trước: **thắng 0/6**; bóng điều khiển 10/18 bị khiên; 2 trận trúng đủ 6 (2 khiên + 4 dính) vẫn
  không chết. ⇒ Giữ **đinh trước** (mặc định). `DIEU_KHIEN_TRUOC=1` chỉ để thử.

## Game kẹt không nhận phím đi (14/12 19:01–19:17)

- Giữa lượt chạy, game bỗng bỏ qua mọi phím đi (chữ lẫn mũi tên, ngầm lẫn khi game ở trước), phím đồ / Space / F5
  vẫn ăn. **Mở lại game là hết** (thử 12 lần đi tới lỗ đen sau khi mở lại: 12/12 đúng, ảnh `thu_di_anh/`).
- Tool đi bằng phím mũi tên (đổi lúc nghi ô chat nuốt phím chữ; sau mở lại game thì chữ lẫn mũi tên đều ăn).
- Dấu hiệu nhận ra: nhân vật đứng yên ở ô spawn, mọi lần nổ đều "chưa nổ". Gặp thì mở lại game.

## Khiên của máy đi theo bóng điều khiển (thử 14/12 18:00–18:33)

- Đinh trước, bóng điều khiển sau (mặc định): lần 1–3 dính 55/63, **không lần nào bị khiên**; lần 4–6 khiên 11/38.
- Đảo lại (bóng điều khiển trước, `DIEU_KHIEN_TRUOC=1`): bóng điều khiển khiên 9/18, dính 8; đinh 0 khiên.
  ⇒ Máy **thấy quả bóng điều khiển nằm trên lỗ** (khoảng 60–90 ms từ lúc đặt tới lúc Space) là kịp bật khiên. Đinh
  thì bóng vừa đặt đã nổ, máy không kịp.
- Nhấn Space khi ô 1 còn giữ (`DK_CHONG=1`): game chưa đặt bóng kịp, phải bấm Space lại sau 0,3 s: 0/12 dính.
- Đinh ở lần 4–6 (sau khi máy đã dùng khiên vào bóng điều khiển): 12/12 dính.
- Ô hay xịt (máy luôn thoát): (11,6) 0/5, (12,10) 0/3, (10,8) 2/7. Tool tự tránh ô dính < 40% sau ≥ 3 lần
  (`thong_ke_o.json`, tự cập nhật sau mỗi lần nổ, không tính lần bị khiên).
- Đi tắt tới lỗ đen theo ô spawn (nhận bằng băng đô; mũi tên chạm mép trên = hàng 0): lần dame đầu ~3,5–4,3 s.

## Trạng thái cuối ngày 14/12/2026 (bản mặc định: đinh trước, phím mũi tên, ESC=1, WAIT=1,5)

- Các lượt 10 trận gần nhất: 8/9 (19:30), 6/7 (19:44, dừng giữa), 6/10 (19:48), 4/10 (19:54, mạng có vẻ chậm:
  tạo phòng 5,6–6,7 s thay vì 2,2–3,5 s). Trận thắng 22–36 s.
- Đã sửa hôm nay: phần đi (12/12 đúng sau khi mở lại game), thoát nhanh khi thắng / hết đồ (quay vòng ~1,5–2 s),
  bóng điều khiển: chờ 0,25 s sau khi bật khiên (dùng đồ liền nhau game đợi ~0,2 s), thấy bóng đặt muộn thì Space lại.
- **Còn lỗi cho mai:**
  1. Bóng điều khiển vẫn hay "chưa nổ" / trượt khi mạng chậm (lần 4–6). Đinh ổn.
  2. Sau khi thắng + tạo phòng, đôi khi F5 không vào trận 2–3 lần liền ("F5 không ăn") rồi mới vào: xem màn lúc đó.
  3. Một lần "đinh" cũng chưa nổ 2 lần liền (trận 19:58:12): xem ảnh `log/20261214_1958*`.

## Sửa ngày 15/12/2026 (bản trước: `bot2000.py.bak_20261215`)

Xem lại ảnh `log/20261214_19*` (nhật ký chữ hôm qua đã mất):
- **Trận 19:58:12 thua vì bóng thường của chính mình nằm dưới chân.** 13,24 s đinh dùng được nhưng Space bị game bỏ
  qua (dùng đồ xong ~0,2 s game không nhận Space); "Space lại" thì nổ, nhưng còn 1 bóng thường đặt muộn nằm ở (1,1)
  từ 13,9 s, tự nổ lúc 17,7 s (bóng thường ~3–3,8 s mới nổ) khi khiên đã hết -> mình bị nhốt -> máy giết.
  Bóng dưới chân thấy ở ~5/140 trận. Sửa: `bubble_under()` (điểm xanh đậm nửa dưới ô (1,1): bóng ~700–830, lúc thường
  < 280, bị nhốt ~300) + `guard()`: thấy bóng >= 0,4 s thì giữ khiên tới khi bóng nổ (hết khiên cũ là bấm ngay).
- Máy cũng đặt bóng lên lỗ (vd. (11,12) lúc 7,5 s, nổ 10,43 s = ~2,9 s): nổ dây chuyền trúng cả mình. Lần đó khiên tự
  động (vòng hồng) cứu.
- **Bóng điều khiển**: Space bấm lúc game chưa cho dùng đồ thì bị **bỏ qua** (không thành bóng thường). Có lần bóng đặt
  muộn ~1 s mà số trên ô 1 đổi quá ít, tool không nhận ra -> không Space thêm -> máy bật khiên. Sửa: từ 0,2 s cứ 0,1 s
  Space lại tới khi nổ (tối đa 1 s), không chờ nhận ra bóng. Log "bóng điều khiển: đặt X ms, nổ Y ms, Space thêm N".
  Lúc mạng tốt bóng điều khiển nổ sau 110–190 ms.
- **F5**: giờ trận tính theo lúc thấy rời phòng chờ (−0,1 s), không theo lúc bấm F5 (F5 vào muộn thì cả phần đi lệch
  giờ). F5 không ăn thì 1,5 s bấm lại, tối đa 6 s; lần đầu hỏng lưu ảnh `log/f5_*.png` và đóng bảng che nếu có.
  Hai lần "F5 không vào trận" hôm qua: một lần sau trận thua (game tự về phòng sau bảng kết quả), một lần sau khi thắng
  + tạo phòng. Chưa biết nguyên nhân, chờ ảnh.
- `ESC` mặc định đổi 3 -> **1** (app chạy không truyền biến nên trước đây app chạy ESC=3, khác bản đã thử).
- Lượt 10 trận 03:28 (bản giữa: Space thêm sau khi nhận ra bóng): **thắng 9/10**, trận thua là hết đồ (1 trượt + 2
  khiên). F5 không hỏng lần nào, tạo phòng 2,2–2,7 s (2 lần 4,9–5,6 s).
- Lượt 10 trận 03:34 (bản cuối: Space thêm từ 0,2 s): **thắng 7/10**, 3 trận thua đều hết đồ (máy né / khiên).
  `guard()` chạy thật 1 lần (bóng thường từ Space thêm sau khi bóng điều khiển đã nổ, nằm 20,8 -> 23,27 s): đã bật
  khiên, mình không bị nhốt.
- Gộp 20 trận: **16/20**. Đinh dính 54/60. Bóng điều khiển 25/30 trúng (15 dính + 10 khiên). Nổ sau 107–192 ms, 4 lần
  324–420 ms (Space đầu không ăn, phải chờ Space thêm). F5 không hỏng lần nào (chưa có ảnh `f5_*`).
- Trận thua giờ chủ yếu do **chọn lúc nổ**: trượt khi máy ở ô chỉ cần 1–2 bước để né (vd. (13,10)), và có lần nổ
  nhanh, máy ở ô cần 3–4 bước mà vẫn ghi trượt (có thể nhận diện dính còn sót).

- **Kiểm phòng trước F5** (`room_wrong()`): đúng 1 máy, level Cực khó (biểu tượng LEVEL), map Sự kiện 2 (chữ ở khung
  BẢN ĐỒ). Trước đây chỉ kiểm "có máy", nên phòng tạo tay (map Làng, level thường) hay phòng thừa máy (cú bấm lọt từ
  shop) vẫn bị đánh. Sai level / map thì chỉnh lại; thừa máy thì `kick_extra()` đá ra bằng chuột phải (cần game mở bằng
  `~/BomberTool/dylib/mo_game.sh`). Đã thử hàm nhận trên 6 ảnh, đúng cả. Chạy thật 04:04 (phòng tạo tay: map Làng, máy thường): nhận "máy chưa Cực khó",
  sửa level + map trong 1,7 s rồi đánh. Lượt 5 trận đó: thắng 3/5 (2 trận hết đồ: máy né ở ô chỉ cần 1–2 bước).

## Nhận ô của mình không phụ thuộc trang phục (sửa 15/12/2026, bản trước: `*.bak_20261215_trangphuc`)

- Lỗi: nick maingx (vẫn Siêu Lucy) mặc đồ Noel, không có băng đô đỏ; mũ / áo đỏ thành băng đô giả -> `me()` ra
  "(1, 2)" lúc đang đứng đúng (1,1) -> `verify_hole` "chỉnh" đi W lên (1,0) -> cả trận nổ không trúng lỗ.
- Mũi tên đỏ trên đầu **chỉ hiện lúc đếm ngược** (hết ~2,9–4,5 s), và ở hàng 0–1 bị cắt mép trên: không dùng làm
  chính được.
- Cách mới `b2k.me_nen()`: so khu spawn (cột 0–1, hàng 0–3) với ảnh nền lúc trống (`mau_nen_spawn.png` sáng,
  `mau_nen_spawn_toi.png` lúc đếm ngược; trung vị từ ảnh `log/`, dựng lại bằng `kiem_me.py nen`). Cột có nhiều điểm
  khác nền nhất là cột của mình; **mép dưới** vùng khác nền (hàng thấp nhất có >= 12 điểm trong dải 28 px, 3 hàng
  liền) - 17 px = tâm ô. Lấy mép dưới vì đầu chibi to tràn lên ô trên. Bỏ điểm nước nổ (nhiều nước -> None), bỏ
  vùng quanh máy (máy đứng (1,4)–(1,5) thò đầu vào hàng 3). `me()` = `me_nen()`, không có thì mũi tên; băng đô cũ giữ
  ở `me_bang_do()` chỉ để so.
- Kiểm offline (`kiem_me.py so|spawn|dong`): ảnh nick 1 (14/12 + 15/12 sáng), khung đứng yên băng đô thấy cùng ô:
  **11311 đúng, 23 khác** (đều là lúc đang đi ~3,4–5 s, ranh 2 ô), 1516 None (đang nổ nước trong khu). Ô spawn 168
  trận: trùng cách cũ, trừ 7 "trận" thật ra là màn phòng chờ (cũ ra (0,3) giả, mới ra None) và 1 trận cũ ra None.
  Ảnh maingx 15/12 05:12–05:13: mới ra đúng spawn (1,3)/(1,2), thấy rõ trận 05:13:08 nhân vật đứng (1,1) tới 6,1 s rồi
  bị "chỉnh" lên (1,0).
- Con trỏ game: dylib có lệnh `di X Y` (chỉ di chuột, KY_THUAT.md); `park_mouse()` dời con trỏ về (500, 45) trước mỗi
  F5 (cả F5 bấm lại). Cần game mở bằng dylib mới (`chuot.co_di`), không có thì bỏ qua và báo lúc bật.
- Chạy thật 15/12 05:32 (maingx, PID 23276, 5 trận): **thắng 4/5** (24,6–33,1 s), trận thua là hết đồ. Spawn
  (1,3), (0,1), (0,2), (1,3), (0,3): cả 5 trận đứng đúng (1,1) suốt trận, không còn "đứng lệch" / "kiểm vị trí: None",
  không lần nào "chưa nổ". Không thấy con trỏ trên bàn.

## Treo nhiều nick + tự mua đồ (15/12/2026, bản trước: `bot2000.py.bak_20261215_muado`)

- Lúc bật: (đang trong trận thì bỏ trận) → `mua_do.chay(pid, "bot2000")` (món < 500 thì mua 1 × 999 bằng vàng; quy tắc
  ở `QUY_TAC` trong `treo/mua_do.py`) → `xep_do.xep` → treo. Không mua trong lúc treo (người dùng chốt).
- App chạy **mỗi tab bật "Phát" một `bot2000.py` riêng**; dòng log trong app có `[tên nick]` ở đầu. Thư mục ảnh `log/`
  và ảnh F5 có thêm `_PID` ở tên. `thong_ke_o.json` dùng chung: mỗi lần nổ khoá file, đọc lại rồi cộng (`luu_thong_ke`).
- Thử 15/12 05:36 (2 nick cùng lúc, 3 trận mỗi nick): BLUEE 1/3, maingx 1/3. BLUEE chạy một mình 5 trận 05:44: 2/5 →
  chạy song song không phải lý do. Thua đều kiểu: dính 3–4 lần rồi máy bật khiên, hết 6 lần nổ máy chưa chết (máy lúc
  này cần 5–6 dame). Tỉ lệ thắng giảm dần trong ngày: 9/10 (03:28), 7/10 (03:34), 3/5 (04:04), 2/8 (05:36–05:47).

- **Log ra file** (15/12 06:33): mọi dòng của bot (cả `[mua đồ]`, `[xếp đồ]`, lỗi văng ra) ghi thêm vào
  `log/chay_<PID>.txt`; lúc dừng ghi lý do ("tắt từ app", "LỖI …", "main xong"). Thêm vì 1 bot trong app tự dừng mà log
  chỉ có trên màn app, không xem lại được.

## Còn phải làm

- Tỉ lệ thắng giảm (xem mục trên): tìm cách làm máy dính nhiều hơn trong 6 lần nổ (ít "khiên"/"trượt").

- Ô vật phẩm: phím vẫn gán cứng (1 bóng điều khiển, 2 đinh, 5 khiên, 6 khiên Plus) nhưng từ 15/12/2026 lúc bật BOT 2000
  tự xếp ô cho đúng (`treo/xep_do.py`, TUI_DO.md); thiếu món thì dừng và báo.

- Chạy thêm nhiều trận để xem tỉ lệ thắng, thời gian mỗi trận.
- Nhận diện "dính" còn sót (cú giết lần 6 bị ghi là trượt).
- Hết 6 lần kích nổ mà máy chưa chết: **bỏ trận, tạo lại phòng** (người dùng chốt 15/12/2026, giữ như cũ).
