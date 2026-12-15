# Phân tích né – HLM36 (xHyo), tập với 4 máy Siêu khó, Thuyền chiến 15

## 11:50 trận 20261215_114644_hlm36_tap_boss (+ 114820, 114914, 114348/114428)
Bản code: bản chạy 11:46:44 (trước lần sửa dh.py 11:49:14)

- **Sống ~60 s** (114644). Chết: bị tia nước bắt ở (1,9) lúc 54,2 s (ảnh 0054.22 → 0055.02 bong bóng), nhốt 6 s,
  máy chạm nổ ~60,3 s (0060.26). Kim đã tiêu ở 8,5 s → hết Kim; Khiên đội (89) bấm 55,9 s **trong lúc đang bị nhốt** →
  game báo "Chưa dùng được lúc này" (0057.52). 114820: chết ~28,6 s (bong bóng 0028.67), khiên 84 bấm 28,51 s cũng hiện
  "Chưa dùng được lúc này".
- **Còn đứng yên cả trận (114348 + 114428, ~85 s, 0 dòng JSON)**: xuất hiện ở **(9,0) trong ổ hộp** (hàng 1 dưới là hộp,
  2 bên hộp) – ảnh 114348/0000.36 → 0038.95, 114428/0000.14. Mũi tên bị khung che + bước mù XUỐNG đụng hộp, không
  bao giờ thoát (tool không đặt bóng). 114914: tool bật lại khi HLM36 đã chết từ trận trước → 0 JSON (bình thường).

### Lỗi (ưu tiên gây chết)
1. **Đồng hồ nổ bị đặt lại** (`Ban.cap_nhat`): bóng nhấp nháy / lệch tâm 1 ô làm mất 1–5 khung rồi hiện lại = bóng
   mới, `thay` = lúc này → nổ +2,85 s. 114644: 162 lần; `te` nhảy lên > 0,5 s 28 lần (vd 51,33 te 1,75 → 51,43 0,38 →
  51,54 1,54; 54,06 bóng (4,9) thành (4,8)/(4,10) → `te` None ở 54,17–54,49 rồi bị tia bắt). Khiên vì vậy bấm muộn: log
  "nổ sau -0.00s" ×4.
   **Sửa**: `cap_nhat` khớp bóng mới với bóng cũ trong **±1 ô** (giữ thời điểm cũ, lấy sớm nhất); bóng không thấy
   **giữ thêm 0,5 s** (trừ khi ô đó đã có nước = đã nổ); bóng quá NO_SAU+NUOC_LAU thì xoá.
2. **Tia nước bị nhận là nhiều bóng** (`bong_va_nuoc`): tia có vân sóng đứt khúc → mỗi khúc ≤ 46 px thành "bóng"
   (vd 51,0 s bong (5,2)(6,2)(7,2)(8,2); 76 khung có ≥ 3 "bóng" thẳng hàng). Bóng giả làm `te` sai + chặn đường
   (`di_duoc` cấm ô trong `thay`). **Sửa**: `cv2.dilate(m, np.ones((7,7)))` trước `connectedComponentsWithStats` (khúc tia
   nối thành khối dài → nước), ngưỡng bóng thành w,h ≤ 52; thêm: khối nhỏ nằm cạnh (≤ 1 ô) ô nước → coi là nước.
3. **`ke_dich` bắt nhầm, có cả mũi tên đỏ của chính mình**: TB 8,2 "máy"/khung (có 4 máy); 254/1084 khung có "máy" ở ô
   mình / 1–2 ô trên (= mũi tên đỏ trên đầu). Hậu quả: `kc_dh(tu)` luôn < 3 → không bao giờ đứng yên được, đường đổi
   liên tục (bước đầu đổi 316 lần / 1084 khung; 49,5–52 s kẹt ở (1,8) đòi đi (0,8) – là hộp, chỉ học "chan" lúc 51,96).
   **Sửa**: `ke_dich(a, p)` bỏ khối trong ±30 px quanh tâm mũi tên (x = 20+40·p0, y = 70+40·p1−78); yêu cầu
   `st[i][2] >= 30` (tên máy ≥ 30 px, mũi tên ~16 px); hoặc so mẫu tên máy. Tạm thời: kc_dh chỉ phạt khi ≤ 1 ô.
4. **Bóng ở ô mình bị bỏ** (`bong_va_nuoc`: `if toi and (c,r)==toi: continue`): máy đặt bóng sát / dưới chân thì tool
   không thấy (114820 ~28,1–28,5: tia dọc cột 12 bắt ở (11–12,2)). **Sửa**: chỉ bỏ khi khối có màu váy / bong bóng
   (`cap.bong_bong`) hoặc khối không tròn; nếu là bóng thì giữ (và coi ô mình nguy hiểm).
5. **Ổ hộp lúc xuất hiện (đứng yên cả trận)**: bước mù chỉ XUỐNG/TRÁI/PHẢI. **Sửa**: (a) nhận vị trí bằng **chữ tên
   mình** (cắt mẫu tên trắng lúc thấy mũi tên, tâm ≈ chân − 45 px; ở hàng 0 tên vẫn thấy ở y ~55–65) để khỏi mù;
   (b) đứng 1 chỗ > 4 s, không có bóng nguy hiểm, 4 hướng đều bị chặn (`hoc`/hộp) → **đặt bóng (SPACE)** rồi bật Khiên
   khi `te` < 0,4 s (hoặc lùi vào ô khác của ổ nếu có ô chéo-L) – người dùng cần đồng ý vì tốn khiên.
6. Kim dùng sớm (8,5 s ở 114644, 2,9 s ở 114820, 2,5/1,9 s ở 2 trận trước): chỉ 1 cây → lúc bị nhốt thật ở cuối trận
   không còn. Không bấm khiên khi đang bị nhốt (`nhot > 0`). **Sửa**: trước khi bấm Kim kiểm có máy trong 2 ô (sắp bị
   chạm) — nếu không có máy gần thì chờ (bong bóng tự vỡ?) – cần đo thời gian nhốt tối đa; khiên: bỏ qua khi `bb > 0.22`.

## 11:57 trận 20261215_115550_hlm36_tap_boss
Bản code: 11:55 (đã áp đề xuất 11:50; dh.py còn sửa lúc 11:56:07 khi trận đang chạy)

- **Sống ~26 s.** Xuất hiện (3,0) trong ổ hộp, bước mù xuống được (3,2) (mũi tên thấy lúc 6,3 s). **Đứng yên 9,25 → 25,9 s
  (16,7 s), `duong` = null cả 327 khung.** Kong Kong đi vào sát (2–3,1), bóng nổ → bị nhốt 25,5 s (0025.53), máy chạm vỡ
  ~26,0 s (0026.01 chớp sao, 0026.50 mặt chết). Không bấm Kim. Sau khi chết tool vẫn "đoán" hàng 0 + bước mù tới 95 s.

### Lỗi mới (ưu tiên)
1. **Hào quang xanh của xHyo bị nhận là tia nước (do nối khúc dilate 7×7 mới thêm)** → ô mình + quanh (2..4, 1..2) luôn
   ở `nuoc` (chạy `bong_va_nuoc` trên ảnh 0009.98, 0011.96, 0015.04, 0018.01, 0021.07: lần nào cũng có
   (2,1)(2,2)(3,1)(3,2)(4,1)). `an_toan(tu)` sai + BFS bỏ mọi ô kề (`n in nuoc`) → `duong` null → **đứng yên**. Hai bóng
   cạnh mình (≈(2,2), (1,3) ảnh 0024.44) cũng bị nuốt vào khối "nước" này → không tính giờ nổ, không khiên.
   **Sửa** (`bong_va_nuoc`): trước dilate xoá mặt nạ xanh vùng người mình: x = 20+40·p0 ± 24, y từ chân−75 tới chân−30
   (đầu + hào quang; bóng dưới chân nằm chân−38…chân, phần dưới vẫn giữ). Thêm: khối dài chứa ô mình mà không kéo dài
   ≥ 2 ô thẳng hàng ra ngoài ô mình → không phải nước. Thử lại bằng `dh.py debug` trên 5 ảnh trên: (3,2) không được có trong nước.
2. **Không bấm Kim khi bị nhốt**: `cap.bong_bong` (dò lại mũi tên bằng `nhin.mui_ten`, chỉ từ y 70) ra 0,43 ở 25,53 rồi
   **0** ở 25,68 / 25,86 trong khi `bong_bong_xy` = 0,41 → `nhot` bị reset, cần 4 khung liền nên không bao giờ đủ. Máy
   chạm vỡ chỉ ~0,5 s sau khi nhốt. **Sửa**: luôn dùng `bong_bong_xy(a, 20+40·p0, 70+40·p1)` (p từ `toi_o`); ngưỡng
   **0,30** (bình thường xHyo 0,13–0,19 vì hào quang; nhốt 0,41–0,43); bấm Kim khi **2 khung liền** (hoặc 2/3 khung)
   > 0,30, bỏ điều kiện chờ.
3. **Radar vô dụng cả trận** (`radar` = 0 mọi khung): ảnh nền chỉ lấy khi `now < 3,3` **sau** nhánh mất mũi tên
   (`continue`), trận này thấy mũi tên lúc 6,3 s → `nen_ds` rỗng → `nen` None mãi → `lan_radar` toàn 0; Radar lần 2 bấm
   lại ở 11,3 s (vì "chưa thấy làn") cũng phí. **Sửa**: gom `nen_ds` ngay sau `in_match` (trước `toi_o`), và chỉ bấm Radar
   lần 1 khi `nen` đã có (≥ 5 khung nền).
4. Vẫn còn: ổ hộp lúc xuất hiện (lần này bước mù thoát được 1 ô nhưng ổ (3,1)–(3,2) vẫn kín, không đặt bóng mở đường);
   `dh` vẫn 5–6 ô/khung với 4 máy (vd [1,9],[0,9],[2,10] lặp nhiều khung – xem lại mẫu chữ đỏ).
5. Không biết mình đã chết: sau 26 s tool vẫn đoán vị trí + bấm phím tới hết trận. **Sửa**: mất mũi tên > 3 s mà thấy
   tên "xHyo" không có thân / chữ "SẶC NƯỚC" → ghi "chết" vào quyet_dinh.txt, ngừng bấm.
