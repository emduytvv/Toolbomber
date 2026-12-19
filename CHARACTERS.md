# Nhân vật – Sặc Nước Online

Nhân vật người dùng dùng là **Siêu Lucy**, cả bây giờ lẫn sau này. Với tool, chỉ cần quan tâm **chỉ số** của
nhân vật này.

Số liệu đọc từ tooltip trong game (bản 2.9.6, 14/12/2026): rê chuột lên ô nhân vật trong phòng chờ sẽ hiện bảng
chỉ số.

## Cách đọc thanh chỉ số

Có 3 chỉ số: **Bóng nước** (số bóng đặt được cùng lúc), **Sức nước** (độ dài tia nước), **Tốc độ**. Mỗi thanh
có 10 ô.

- Ô xanh **sáng** = **Mặc định**, chỉ số lúc bắt đầu trận. Game có chú thích riêng cho màu này.
- Ô xanh **đậm** = phần tăng thêm được tới **Tối đa** bằng cách nhặt đồ trong trận. Game cũng có chú thích riêng.
- Ô trống = vượt quá mức tối đa của nhân vật.
- **10 là trần cứng.** Vật phẩm **Nhân sâm** ([ITEMS.md](ITEMS.md)) đẩy cả 3 chỉ số vượt mức tối đa 1 nấc, không
  quá 10, trong 15 giây.

## TOOL WINDOWS (BOT 800 / BOT 2000): nhân vật = THIÊN SỨ hoặc SIÊU THIÊN SỨ (người dùng chốt 18/12/2026, game 3.1.4)

- Người dùng: "từ nay nhân vật mặc định là **Thiên Sứ** vì nick nào cũng có", rồi chốt thêm: **Thiên Sứ / Siêu Thiên Sứ**
  đều được. Đang là 1 trong 2 thì để nguyên; chưa đúng thì chọn Thiên Sứ, nick không có thì Siêu Thiên Sứ.
- Thiên Sứ: tóc bạc, nơ xanh, mắt xanh to, cánh trắng; băng rôn chữ "THIÊN SỨ" **xanh lá**. Siêu Thiên Sứ: tóc trắng, mắt nhỏ
  hơn; băng rôn "Siêu / Thiên Sứ" chữ **vàng** (như Siêu Lucy, Lucy).
- **Lưới nhân vật mỗi nick xếp khác nhau** (3.1.4): bluee có Thiên Sứ ở hàng 1 cột 4 (lưới ở đầu); WhyNot ô đó là con gấu,
  Siêu Thiên Sứ ở hàng 2 cột 4, Thiên Sứ không có trong 3 hàng đầu. Tool tìm ô theo hình (`windows/SacNuocTool/SacNuocAutoClick/nhan_vat.py`).

## Siêu Lucy

| Chỉ số | Mặc định | Tối đa | Có Nhân sâm (15 giây) |
|---|---|---|---|
| Bóng nước | 2 | 9 | 10 |
| Sức nước | 2 | 8 | 9 |
| Tốc độ | 6 | 10 | 10 (đã chạm trần) |

Đầu trận chỉ đặt được **2 bóng** và tia nước ngắn (sức nước 2; 1 nấc có đúng bằng 1 ô hay không thì chưa kiểm),
nhưng chạy khá nhanh. Bóng và sức nước phải nhặt đồ
trong trận mới tăng lên.

## Nhân vật từng nick + chọn trong phòng chờ (đo 17/12/2026, game 2.9.9, cửa sổ 1200×932 thu về 800×632)

- **17/12 09:56, SAU KHI TẮT + MỞ LẠI 2 game (game lên 3.0.0): HLM36 vẫn KHÔNG có Lucy Rô** (`nhan_vat.py` rê cả lưới + cuộn: không thấy; giữ Lucy thường, băng rôn "Lucy"). BLUEE vẫn Siêu Lucy (băng rôn ghi "Siêu Lucy" ở 3.0.0). Ảnh: `/private/tmp/claude-501/s/044821898903/scratchpad/reset/hlm36_phong_cho.png`, `bluee_phong_cho.png`.
- **Tên mới: người dùng báo bản 2.9.9 Siêu Lucy đổi tên thành "Lucy Rô" (17/12).** Băng rôn phòng chờ của BLUEE (2.9.9) vẫn ghi
  "Siêu Lucy"; tên "Lucy Rô" có thể hiện ở chỗ khác (shop / CÁ NHÂN), chưa thấy. Tool nhận bằng ảnh băng rôn (mẫu `nv_sieu_lucy_bang`),
  không đọc chữ, nên đổi tên cũng không sao.
- **BLUEE (MxD): Siêu Lucy** (ô đầu hàng cuối của lưới). Chơi Siêu Lucy suốt từ 15/12 11:55 (soi chân dung HUD 254 trận).
- **HLM36 (xHyo): KHÔNG có Siêu Lucy.** Lưới của HLM36 có 13 ô: Ngẫu nhiên, Bé Bỏng, Khò Khò, Tí Điệu / Mắt Biếc, Tí Bảnh,
  Tia Chớp, Siêu Thiên Sứ / Mọt Sách Sang Trọng, Đầu Đinh Sang Trọng, Mặt Ngọt Sang Trọng, Lei / **Lucy** (ô đầu hàng cuối,
  phải cuộn xuống 1 nấc), còn lại ô khoá "X". Quét lại 17/12 10:0x (rê cả 24 vị trí, 2 nấc cuộn): **không có ô "Lucy Rô"**,
  không ô nào khớp mẫu băng rôn Siêu Lucy của BLUEE (cao nhất 0,31; ô "Lucy" -0,13: Lucy của HLM36 là nhân vật khác, tóc đen mắt tím). Sáng 17/12 tool tạm dùng Lucy thường; **từ 17/12 10:0x HLM36 dùng Siêu Thiên Sứ** (mục dưới). Chỉ số Lucy theo nghiên cứu (chưa đo trong game): Bóng 2→9, **Sức 1→7**, Tốc 6→10
  ([nghiên cứu](train/tai_lieu/nghien_cuu/boom_online_co_che.md)).
- HLM36 đã chơi **nhầm Tia Chớp từ 16/12 00:53 đến 17/12 09:4x (~240 trận)**; trước đó 15/12 11:40 – 16/12 00:44 là Lucy.
  Xem LOI_HAY_GAP.md.
- Phòng chờ, bên phải: **băng rôn** (x 490–770, y 52–138 ở 800) vẽ ảnh + tên nhân vật ĐANG CHỌN ("Siêu Lucy" chữ vàng
  trên nền tím; "Lucy" chữ vàng; "TIA CHỚP" chữ xanh lá). Dưới là **lưới 4 cột × 3 hàng thấy được**, tâm ô x 521 / 593 /
  665 / 737, y 169 / 216 / 263; ô đang chọn viền trắng + dấu tick xanh góc trên-phải. Mũi tên cuộn ở mép phải: lên
  (779, 153), xuống (779, 274). Bấm ô = đổi nhân vật ngay, hiện dòng "Đã đổi sang <tên>" dưới khung chat. Tên phòng tạo
  mới lấy theo nhân vật ("Phòng của Siêu Lucy", "Phòng của Tia Chớp").
- **Rê chuột lên một ô thì băng rôn hiện nhân vật của ô đó** (xem trước, cả khi chưa bấm). Ô khoá "X" thì băng rôn giữ
  nhân vật đang chọn. Bản 2.9.9 **không còn bảng chỉ số** khi rê (rê 3 s, 17/12); số ở bảng trên đo ở 2.9.6.
- Nút cuộn / ô lưới **chỉ ăn cú bấm khi con trỏ đã rê lên trước** (bấm thẳng bằng `Tab.bam` thì game bỏ qua 2 lần liền,
  đo 17/12): rê (`chuot.di`) rồi mới bấm.
- Mẫu `train/mau/nv_<ten>_bang.png` (260×76, cắt `a[56:132, 495:755]` của ảnh 800): `sieu_lucy` (BLUEE), `lucy`, `tia_chop`
  (HLM36). Đúng nhân vật 1,00; nhân vật khác <= 0,31 (thử 25 ảnh). Tool: `train/dieu_khien/nhan_vat.py` (train/GHI_CHU.md mục
  "Kiểm nhân vật Siêu Lucy (17/12)").
- Mẫu cũ `cap/mau/o_lucy.png`, `chu_lucy.png` (`cap/phong.chon_lucy`, đo 2.9.6 cửa sổ 800) **không dùng được ở 2.9.9**:
  `chu_lucy` (chữ "Siêu Lucy" kiểu cũ) 0,16; `o_lucy` khớp nhầm ô Lucy thường của HLM36 0,85.

## xyztt: 12 nhân vật đang có + chỉ số (đọc 19/12/2026, game 3.0.1)

**Mở bảng CHỌN NHÂN VẬT: ở phòng chờ bấm vào BĂNG RÔN (630, 95)** (rê lên trước rồi bấm). Bấm 1 ô là xem trước tên + 3 thanh; **HUỶ (456, 577)** thì
không đổi gì, XÁC NHẬN (340, 577) mới đổi. Số = mặc định → tối đa.

| Nhân vật | Bóng | Tia | Tốc | | Nhân vật | Bóng | Tia | Tốc |
|---|---|---|---|---|---|---|---|---|
| **Thiên Sứ** | 2→9 | 1→7 | 6→10 | | Tia Chớp | 2→8 | 1→8 | 6→10 |
| **Lucy** (mã `C26`) | 2→9 | 1→7 | 6→10 | | Đầu Đinh Sang Trọng | 2→9 | 1→9 | 6→8 |
| Lei | 2→9 | 1→7 | 6→10 | | Mọt Sách Sang Trọng | 1→9 | 1→8 | **7**→9 |
| Tí Điệu | **3**→9 | 1→7 | 5→10 | | Mật Ngọt Sang Trọng | 2→9 | 2→8 | 5→9 |
| Mắt Biếc | 2→9 | 1→7 | 5→9 | | Tí Bảnh | 2→8 | 1→9 | 5→9 |
| Bé Bỏng (`C02`) | 1→6 | 2→7 | 5→8 | | Khò Khò | 1→6 | 1→7 | 5→9 |

**Đang dùng: Lucy** (19/12 05:43). Đo trong trận: bóng 2, tầm 1, tốc 6, mã C26.
Không có Siêu Lucy, không có Siêu Thiên Sứ. Siêu Lucy để so: 2→9, 2→8, 6→10.

**19/12/2026 07:01 (3.0.1): HLM36 CÓ Siêu Thiên Sứ trong lưới** (ô (737, 169) sau khi cuộn; trái với ghi chú 18/12), không có Siêu Lucy. Chỉ số đầu trận đọc từ bộ nhớ: bóng 2, tia 2, tốc 6
(8 trận); cao nhất đọc được khi không có Sâm: 9 / 8 / 10.

## Siêu Thiên Sứ = Siêu Lucy (người dùng chốt 17/12/2026, NGUOI_DUNG_CHOT mục 44; game 3.0.0)

- Người dùng: **Siêu Thiên Sứ chỉ số giống Siêu Lucy** (2 bóng, tầm 2), nên nhân vật ĐÚNG = **Siêu Lucy HOẶC Siêu Thiên Sứ**.
  BLUEE giữ Siêu Lucy; HLM36 (không có Siêu Lucy) dùng **Siêu Thiên Sứ** (ô cột 4 hàng 2 của lưới: (737, 216) khi lưới ở trên cùng,
  (737, 169) khi đã cuộn xuống). Tool: `train/dieu_khien/nhan_vat.py` (đúng 1 trong 2 thì không bấm; sai thì chọn Siêu Lucy nếu có,
  không thì Siêu Thiên Sứ; không có cả hai thì không bắt đầu trận).
- Mẫu băng rôn `train/mau/nv_sieu_thien_su_bang.png` (cắt 17/12 ở 3.0.0, cửa sổ 1200 thu về 800): khớp 1,00 ở 6 ảnh liền + ảnh rê
  chuột 2.9.9; nhân vật khác <= 0,31. Mẫu `nv_sieu_lucy_bang` (cắt ở 2.9.9) vẫn khớp 1,00 ở 3.0.0. Bố cục phòng chờ, lưới, nút cuộn
  ở 3.0.0 như 2.9.9.
- **Bản 3.0.0 có bảng "CHỌN NHÂN VẬT"** (thấy mở sẵn trên BLUEE 17/12 ~10:00, chưa rõ mở bằng nút nào): ảnh + tên + 3 thanh chỉ số
  (Bóng / Tia nước / Tốc độ, 10 ô: xanh sáng = mặc định, xanh đậm = tối đa), lưới nhân vật, thẻ lọc Tất cả / Thường / Cao cấp / Siêu / ★,
  XÁC NHẬN / HUỶ. Siêu Lucy đọc ở đó (3.0.0): **Bóng 2→9, Tia nước 2→8, Tốc độ 6→10**, y như bảng 2.9.6 ở trên. Chỉ số Siêu Thiên Sứ chưa
  đọc trực tiếp (người dùng nói giống Siêu Lucy).
- Người dùng báo bản 2.9.9 Siêu Lucy đổi tên thành "Lucy Rô"; ở phòng chờ và bảng CHỌN NHÂN VẬT 3.0.0 vẫn ghi "Siêu Lucy".
