# Shop (Cửa hàng Boom) – Sặc Nước Online

Mở bằng nút **SIÊU THỊ** ở thanh dưới (176, 615): có ở cả sảnh lẫn phòng chờ. Màn tên "CỬA HÀNG BOOM".
Toạ độ ở **cửa sổ 800×632** (tính cả thanh tiêu đề 32 px), bản 2.9.6. **Đã bấm thật ngày 15/12/2026** (mở shop, lật
trang, mua 2 × 999 Khoan bằng vàng, thoát), trừ những chỗ ghi "chưa thử".

Admin game thỉnh thoảng đổi hàng / giá / vị trí: thấy lệch thì sửa file này, ghi ngày.

## Bố cục

| Thứ | Toạ độ |
|---|---|
| Thẻ trên: ĐẶC BIỆT, TRANG PHỤC, NHÂN VẬT, ĐỒ KHÁC, TRANG TRÍ Ô | y 86; x ~62, ~163, ~248, ~332, ~416 (chưa thử) |
| Thẻ con của ĐẶC BIỆT: Chính / **Vật phẩm** | (40, 122) / **(100, 122)**. Mở shop là đang ở "Chính" (quảng cáo + hàng HOT) |
| Ô tìm tên món ("Tìm tên món… (Enter)") | (428, 121) (chưa thử; gõ tiếng Việt có dấu bằng phím ảo khó) |
| Lưới hàng: 2 cột × 5 hàng | nút **MUA** cột trái x 225, cột phải x 453; hàng y 220, 300, 380, 460, 540 |
| Chữ "có N" (số món **đang có**) | ngay trái nút MUA: cột trái x ~185, cột phải x ~412, cùng hàng (chữ vàng nhỏ) |
| Trang 01–05 | y 570; x 185, 220, 254, 288, 322 |
| Số VÀNG / số XU (đèn 7 đoạn vàng) | ~(702, 255) / ~(702, 316) |
| KHO ĐỒ CỦA TÔI | ~(704, 349) (chưa thử) |
| **Thoát shop**: nút ← ở thanh dưới | **(116, 615)**: về lại màn trước (phòng chờ) |

- Dải trên cùng (y ~47, chỗ chữ "CỬA HÀNG BOOM") còn chạy chữ Loa (tin người chơi), đừng nhận màn bằng chỗ đó.

- **Mỗi nick một khác** (tool treo nhiều nick): luôn đọc "có N" của nick đang mở, đừng dùng số ghi ở file này. Món
  nick **chưa có** thì không hiện chữ "có …" (coi là 0 → mua).

## Mua một món

1. Lật tới trang của món, bấm MUA của nó → hiện **BẢNG THÔNG BÁO**:
   - Ảnh + tên món + "Đơn giá N vàng".
   - Chọn tiền: **Vàng (460, 289)** (chọn sẵn, nút sáng chữ vàng) / Xu (460, 310).
   - Số lượng: − (304, 343), −10 (336, 343), **ô số (387, 343)**, +10 (437, 343), + (470, 343). Mặc định 1.
   - "Tổng: … vàng" ~(395, 373). Tặng (484, 373): **không bấm**.
   - **XÁC NHẬN (340, 427)**, HỦY (456, 427).
2. Gõ số: bấm ô số, Backspace (mã Mac 51) 3 lần, gõ 9 9 9 (mã 25) bằng `key stream` (postToPid): game nhận.
   Tổng hiện 24.975 vàng với Khoan.
3. XÁC NHẬN → góc dưới hiện "Đã mua 999 Khoan! Xem ở Cá nhân > Vật phẩm.", số "có N" và số vàng cập nhật ngay.

**Quy tắc người dùng (15/12/2026):** chỉ mua bằng **vàng** (Xu giữ lại). **Chỉ lúc bật tool** (không kiểm trong lúc đánh), tuỳ kiểu treo (chốt 15/12): **BOT 2000: món < 500 thì mua 1 × 999**; **BOT 800: món < 5000 thì mua 7 × 999**; **Dark Hero: món < 30 thì mua 1 × 99** (riêng nick HLM36: < 999 → 1 × 999, chạy bằng `--nguong 999 --so-mua 999`). Đổi ở `QUY_TAC` trong `treo/mua_do.py`.
Chưa thử gõ quá 999 (có thể 999 là trần).

- Bảng mua: tên món ở ~(320, 291), **biểu tượng trong bảng bị thu nhỏ tuỳ món** (Khiên nhỏ hơn ở lưới): nhận món bằng
  tên, đừng bằng biểu tượng. Nút đang chọn (Vàng) có chữ vàng, nút kia chữ trắng.
- Thông báo **"Đã mua 999 <món>! Xem ở Cá nhân > Vật phẩm."** hiện ~0,2 s sau khi bảng tắt, ~3 s, dải chữ trắng nền tối
  ở y ~560–576, giữa màn: **che nút trang 03–05** (bấm / đọc số trang lúc đó là hỏng, đã gặp).
- Con trỏ game nằm ở chỗ bấm cuối; rê lên ô hàng thì hiện **chú thích** (bảng mô tả) che các ô dưới-phải. Sau khi bấm
  trong lưới / bảng, bấm lại số trang đang mở (trang không đổi) để dời con trỏ rồi mới đọc.

**Cẩn thận:** sau khi mua và về phòng chờ thì phòng có **thêm một máy** ở ô hàng dưới thứ 2. Nghi một cú bấm trong
shop lọt xuống phòng ở dưới (ô số (387, 343) trùng ô trống hàng dưới của phòng). Chưa rõ: tool mua đồ nên mua lúc ở
**sảnh**, hoặc kiểm lại phòng (số máy) sau khi thoát shop. Máy thừa thì đá ra: xem SANH.md "Gỡ (đá) máy khỏi phòng".

## Tool tự mua: `treo/mua_do.py` (15/12/2026)

```sh
.venv/bin/python treo/mua_do.py PID bot2000|bot800|darkhero   # đọc "có N", mua theo QUY_TAC (BOT 2000: < 500 → 1 × 999; BOT 800: < 5000 → 7 × 999; Dark Hero: < 30 → 1 × 99)
.venv/bin/python treo/mua_do.py PID darkhero --nguong 999 --so-mua 999   # đè quy tắc cho riêng 1 nick (số mua chỉ 99 / 999: có mẫu ô số)
.venv/bin/python treo/mua_do.py PID bot2000|bot800 --thu      # chỉ đọc + in (vẫn mở / thoát shop)
.venv/bin/python treo/mua_do.py PID bot2000|bot800 --thu-bang # như --thu + mở bảng mua từng món, gõ 999, kiểm, HỦY
.venv/bin/python treo/mua_do.py debug ANH.png                 # đọc 10 ô + số vàng của ảnh shop (không bấm)
```

- Món theo kiểu treo: bot2000 = Bóng điều khiển, Đinh bẫy, Khiên tự động đôi, Khiên tự động, Khiên, Khiên Plus;
  bot800 = Khoan, Lò xo, Đinh bẫy, Nhân sâm; darkhero = Kim, Khiên Plus, Khiên, Khiên tự động đôi, Nhân sâm,
  Đinh bẫy, Khiên tự động, Khiên đội, Radar, Bóng điều khiển (xếp theo trang shop). Vị trí lấy theo bảng dưới (`VI_TRI`); không thấy ở chỗ cũ thì dò cả trang
  01–04 (nhận ô bằng mẫu biểu tượng `X-173,Y-45` 36×36 **và** tên `X-117,Y-54` 135×14, ngưỡng 0,9). Mẫu ở
  `treo/mau/shop/` (`<mon>__anh.png`, `<mon>__ten.png`).
- **Đọc "có N"**: dải `y Y-2..Y+5`, `x X-90..X-18` (X, Y = nút MUA). Chữ vàng nhạt: R > 150 và G > 140. Tách chữ theo
  cột trống, mỗi chữ là mặt nạ 8 hàng; so với mẫu `treo/mau/shop/so.npz` (0–9 và "c", "o" của chữ "có"; lấy từ 33 số
  đã biết ở trang 01–04, phông điểm ảnh nên mỗi chữ chỉ có 1 dạng) cho lệch ≤ 2 điểm. Lấy các chữ số sau cặp "c","o".
  Không có "có" và phần phải trống → 0. Đọc 2 khung khớp nhau mới tin; ô bị chú thích che thì ra None (không đoán).
  Đúng 33/33 số trên ảnh thử.
- **Số vàng**: đèn 7 đoạn xanh lá, 11 ô số, cột trái ô x = 642 652 666 676 686 700 710 720 734 744 754; đoạn sáng nếu
  quanh điểm (x0+4,250) trên, (x0+8,253)/(x0+8,259) phải, (x0+4,262) dưới, (x0,259)/(x0,253) trái, (x0+4,256) giữa có
  G > 170, B < 150. Đọc đúng, khớp số vàng bị trừ.
- **Mua 1 lần**: kiểm đủ vàng → MUA → chờ bảng (mẫu `bang_mua.png` nút −/−10) → so **tên món trong bảng** với tên ở
  lưới (mặt nạ chữ trắng, cắt tới hết chữ + 8 px trống để "Khiên" không khớp "Khiên Plus"; đúng thì lệch 0) → nút Vàng
  đang chọn (chữ vàng) → bấm ô số, Backspace × 4, phím 9 × 3 (giữ 0,12 s, cách 0,35 s) → bấm lại nút **Vàng** (dời con
  trỏ khỏi ô số / dòng Tổng, chắc chắn trả vàng) → kiểm ô số = mẫu `o_so_999.png` và dòng Tổng kết thúc bằng
  `tong_vang.png` ("vàng") → XÁC NHẬN → chờ bảng tắt → (thấy thông báo, mẫu mặt nạ `da_mua_999.png`) → bấm số trang
  đang mở → "có" phải tăng đúng 999, vàng phải giảm (log số trừ / dự tính). Sai một bước: HỦY (nếu bảng mua còn) rồi
  **dừng**, ảnh lưu ở `/tmp/sacnuoc_mua_do/`. Biến môi trường `MUA_DO_ANH=1` lưu ảnh ngay sau mỗi lần mua.
- **Mua 99** (Dark Hero, 15/12/2026): gõ 9 × 2; số 99 nằm sát trái ô số, mẫu `o_so_99.png` (cùng khung 36×16 ở (359, 336)
  như `o_so_999.png`). Thông báo "Đã mua 99 …" nhận bằng mẫu `da_mua_999.png` cắt còn 67 cột ("Đã mua 99", khớp cả 999).
- **Lần mua đầu sau khi mở `key stream`, phím 9 có lúc không vào** (ô số vẫn "1", HLM36 15/12 11:14: hỏng cả 2 lần gõ → tool
  HỦY, dừng). Chạy lại thì được (lần gõ thứ 2 ăn). Chưa sửa: nếu gặp lại thì cho gõ 3 lần hoặc gửi 1 phím mồi trước.
- Thời gian: đọc 6 món ~4 s; mỗi lần mua ~5 s (bot2000 thiếu 5 món ~55 s).
- Mở shop từ sảnh hoặc phòng chờ (đang ở shop thì dùng luôn). Thoát xong kiểm lại: màn phải giống lúc đầu; ở phòng
  chờ thì so vùng phòng trước / sau, khác thì log "CHÚ Ý" + ảnh (chưa thử ở phòng chờ; ở sảnh đã mua 9 lần, không
  lọt cú bấm nào xuống danh sách phòng).
- Lỗi đã gặp khi làm: (1) thông báo "Đã mua" che nút trang 03 → tool tưởng lật trang hỏng, dừng giữa chừng (Khiên tự
  động chỉ kịp mua 1 lần): giờ chờ thấy lại số trang rồi mới bấm. (2) So biểu tượng trong bảng mua với lưới → hỏng ở
  Khiên (biểu tượng thu nhỏ): đổi sang so tên. (3) Dừng khi bảng vừa HỦY còn mờ dần → không thoát shop: giờ chờ bảng
  tắt (≤ 2 s) rồi mới thoát.
- Chạy thật 15/12/2026 trên nick BLUEE (MxD), ở sảnh: Đinh bẫy 671 → 2669, Khiên tự động đôi 66 → 2064, Khiên tự động
  727 → 1726 (1 lần, vì lỗi (1); đã ≥ 1000 nên không mua thêm), Khiên 518 → 2516, Khiên Plus 770 → 2768; vàng
  4.541.021 → 3.931.631 (tiêu 609.390, đúng bằng tổng giá).
- **Chạy thật lần 2 (15/12 05:36–05:44), gọi từ BOT 2000 lúc bật, ở cả sảnh lẫn phòng chờ:** BLUEE Đinh 2669 → 9662
  rồi 4 món khiên lên 8717–9756 (tiêu 2.361.634); maingx Khiên tự động đôi 29 → 7022, Khiên tự động 512 → 7505, Khiên
  Plus 2063 → 9056 (tiêu 2.011.984). **Mua ở phòng chờ được**: thoát shop xong phòng y như cũ, không lọt cú bấm.
  Lỗi gặp thêm, đã sửa: (4) con trỏ game đứng ở chỗ vừa bấm (100, 122) che nửa phải nút "Vật phẩm" → tưởng chưa mở
  thẻ: giờ chỉ so 30 cột trái của mẫu. (5) cú bấm số trang có lúc bị nuốt (vẫn ở trang 03 sau 8 s) → bấm lại sau 2,5 s.
- (6) **Shop nhớ thẻ mở lần trước** (15/12 06:13: mở ra ở NHÂN VẬT → Thú cưng, bấm (100, 122) trúng "Thú cưng"): giờ
  bấm thẻ ĐẶC BIỆT (45, 86) trước rồi mới bấm Vật phẩm.
- **Gọi tự động:** BOT 2000 gọi `mua_do.chay` lúc bật (trong `bot2000.py`, trước `xep_do`); BOT 800 thì app chạy
  `treo/chuan_bi.py PID bot800` (mua + xếp ô) cho từng tab rồi mới phát macro. Mua hỏng vẫn đi tiếp, xếp đồ thấy thiếu
  món mới dừng.
- **Lỗi đã biết (15/12/2026, chưa sửa: tool đang tạm dừng):** thiếu mẫu `treo/mau/shop/kim__anh.png` / `kim__ten.png`
  (chưa từng chụp; git và zip chỉ có `kim_plus__*`). Khoảng 11:5x đổi Kim Plus → Kim thường, `"kim"` được thêm vào
  `KIEU["darkhero"]` và `VI_TRI` (trang 1, hàng 5, cột trái, 24 v), mà mẫu shop chỉ chụp lúc 11:12–11:16. Dòng 50 tạo mẫu
  cho mọi món trong `VI_TRI`, nên lúc import `cv2.imread` báo không đọc được và trả None. Mở shop thật thì văng
  `AttributeError` với **mọi kiểu treo**: `ten_bang()` (mỗi lần mua) gọi `_mat_na_ten("kim")` (`None.min`); `mon_o()` gọi
  `khop(a, None, …)` ở ô không khớp món nào đứng trước `kim` (Radar, Khiên đội, ô trống). Cách sửa: (a) chụp shop
  trang 01 ở 800×632, cắt biểu tượng 36×36 ở (52, 495) và tên 135×14 ở (108, 486) (nút MUA (225, 540)), lưu
  `kim__anh.png` / `kim__ten.png`; (b) trong lúc chờ: chỉ đưa vào `MAU_MON` món có mẫu, cảnh báo 1 lần.

- **Mua riêng Radar, BLUEE, 18/12/2026 21:56 (game 3.0.1, cửa sổ 800×632):** 1 × 999, 25 vàng / cái, Radar 0 → 999, vàng 1.014.718 → 989.743
  (−24.975). Dùng `Bot_auto/do_dac/mua_radar.py PID doc|thu|mua` (hàm của `mua_do.py`, tự bỏ món thiếu mẫu `kim` nên không văng; trước XÁC NHẬN
  so bảng với ảnh đã duyệt). **Trang 04 dời xuống 1 hàng**: Radar giờ ở hàng 2 cột trái, MUA (225, 300); tool tự dò ra (trang 02, 03 có thể cũng dời).

## Hàng ở ĐẶC BIỆT → Vật phẩm (15/12/2026)

Giá vàng / Xu một cái; "có" là số đang có lúc xem (trước khi mua). **Đậm** = món các tool đang dùng.

- **Chạy thật Dark Hero 15/12/2026 ~11:12–11:16** (cả 2 ở sảnh): BLUEE (MxD) đủ hết (≥ 692), không mua, vàng 991.673.
  HLM36: lần 1 (< 30 → 99) Khiên tự động đôi 2 → 101, Bóng điều khiển 0 → 99 (14.256 v); lần 2 (< 999 → 999) Khiên
  209 → 1208, Khiên tự động đôi 101 → 1100, Đinh 200 → 1199, Khiên tự động 199 → 1198, Khiên đội 78 → 1077, Radar
  197 → 1196, Bóng điều khiển 99 → 1098 (449.550 v); vàng 2.038.962 → 1.575.156. Mẫu mới ở `treo/mau/shop/`:
  `radar__*`, `kim_plus__*`, `khien_doi__*`, `o_so_99.png`.

**Trang 01:** Phiếu BingBing 1.000 v / 100 Xu (402) · Búa BingBing 100 Xu · Kính lúp 200 v · Sạc xu Tìm điểm 500 v ·
Thẻ Tăng giới hạn vàng 1.500 Xu · Giỏ trứng 1.000 v (82) · Búa đập trứng 1.000 v / 100 Xu (232) · Phi tiêu 22 v (5472) ·
Kim 24 v (948) · **Lò xo** 18 v (4979).

**Trang 02** (thứ tự trái → phải, trên → dưới):

| Hàng | Cột trái | Cột phải |
|---|---|---|
| 1 | Coin hồi sinh 150 v (15) | Kim đôi 30 v (1551) |
| 2 | Coin hồi sinh Đấu trường 500 v (171) | Thuốc 46 v (439) |
| 3 | **Kim Plus** 36 v (1350) | **Khiên Plus** 96 v (776) |
| 4 | **Khiên** 50 v (522) | Đồng xu giải cứu 12 v (2607) |
| 5 | **Khiên tự động đôi** 96 v (66) | **Nhân sâm** 50 v (1528) |

**Trang 03:**

| Hàng | Cột trái | Cột phải |
|---|---|---|
| 1 | Kính soi 15 v (1996) | Cá hộp 15 v (2185) |
| 2 | Cờ lê 15 v (2158) | Vỏ chuối 15 v (1278) |
| 3 | **Đinh bẫy** 15 v (680) | Bẫy chuột 15 v (1055) |
| 4 | **Khiên tự động** 96 v (732) | **Khiên đội** 120 v (692) |
| 5 | Keo dính 15 v (1283) | **Khoan** 25 v (436 → đã mua lên 2434) |

**Trang 04:**

| Hàng | Cột trái | Cột phải |
|---|---|---|
| 1 (18/12: thành hàng 2, hàng 1 là Keo dính + Khoan) | **Radar** 25 v (1178) | **Bóng điều khiển** 48 v (5268) |
| 2 | Bóng tàng hình 100 v (759) | Bình oxy 15 v (1214) |
| 3 | Nhím giả 10 v (2037) | Siêu nhím 10 v (2294) |
| 4 | Slot mở rộng 9.000 v (4) (mở ô góc trong túi đồ? HLM36 chưa có, 16 ô góc khoá: TUI_DO.md) | Siêu chủ phòng (1 ngày) 648 v |
| 5 | Siêu chủ phòng (7 ngày) 2.520 v | Phản kick (1 ngày) 324 v |

**Trang 05:** đồ premium có hạn (Phản kick 7 ngày, EXP +50%, Vàng +50%, Vé Chí tôn 1/7/30 ngày, Bóng mở Plus): **không
mua tự động**.

Món tool dùng mà < 1000 lúc xem: Khiên Plus 776, Khiên 522, Khiên tự động đôi 66, Đinh bẫy 680, Khiên tự động 732
(Khoan đã mua). Lúc xem nick có ~4,58 triệu vàng. (Số "có" trong bảng là của 1 nick lúc xem; đã mua thêm, xem mục tool.)
