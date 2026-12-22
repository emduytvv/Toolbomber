# Máy (bot) trong Đấu trường – Sặc Nước Online

Máy là đối thủ do game điều khiển, thêm vào phòng Đấu trường bằng cách bấm ô trống hàng dưới (ô 800×632: (75, 318)).
Gỡ máy: **chuột phải** vào ô máy → "Đá người chơi" → ĐỒNG Ý (chuột trái không gỡ được). Level đang chọn nhận được
từ biểu tượng dưới chữ LEVEL trên ô máy (Cực khó = mũ nâu hồng). Chi tiết: [SANH.md](SANH.md) mục tạo phòng.

## Level của máy

Máy có **6 level**, từ thấp tới cao. **Máy mới thêm vào phòng luôn ở mức Thường.** Thắng máy được vàng theo level
(người dùng nói 15/12/2026):

| Level | Vàng mỗi trận thắng | Chết sau | Ghi chú |
|---|---|---|---|
| Rất dễ | 200 | ? | |
| Dễ | 400 | ? | |
| **Thường** (mặc định) | **800** | **1 dame** | BOT 800 đánh mức này (tên tool theo số vàng) |
| Khó | 1200 | ? | |
| Siêu khó | 1600 | ? | |
| **Cực khó** (cao nhất) | **2000** | **4–6 dame**, phần lớn 6 | BOT 2000 đánh mức này. Macro BOT 800 không thắng được |

- Từ Thường lên Cực khó: bấm mũi tên lên **3 lần**; xuống Rất dễ: bấm xuống **2 lần** (**đếm thật 21/12/2026**, game 3.0.1, cửa sổ 1200, nick HLM36:
  sau lần bấm 1 chữ vàng hiện "Dễ", sau lần 2 hiện "Rất dễ"; ảnh ở `Bot_auto/do_dac/ban_ghi/mau_cap/20261221_051716/`).
- **Biểu tượng 3 cấp thấp (21/12/2026, vùng 20×20 dưới chữ LEVEL):** Thường = nắp XANH DƯƠNG + hình sao; Dễ = nắp CAM / VÀNG + bình tròn hồng nhạt;
  Rất dễ = nắp XÁM / TRẮNG + cùng bình tròn đó. Dễ và Rất dễ chỉ khác MÀU NẮP nên điểm khớp mẫu rất gần nhau (Dễ–Rất dễ 0,915; Thường–Dễ 0,77;
  Thường–Rất dễ 0,81): phân biệt phải kèm phép kiểm màu nắp. Tên cấp (chữ vàng) hiện ngay sau cú bấm mũi tên, còn thấy sau 0,1 s; lúc vừa thêm máy thì không có chữ.
- **Máy Rất dễ / Thường tự chết sớm (đo 21/12/2026, 9 trận phòng khoá 2 máy, HLM36 chỉ né + phá thùng, không đánh):** máy yếu hay tự nhốt mình
  bằng bom của chính nó (có con bị nhốt ở giây 7,7), bị nhốt mà không ai cứu thì ~6 s sau chết, hết máy là hết trận. 8 / 9 trận hết ở giây 30–70
  (1 trận đủ 180 s). Cần trận dài (để đo, để tập) thì dùng máy **Cực khó** (có khiên tự động + tự thoát nhốt): 1 máy Cực khó sống đủ 180 s.
- Lúc thêm máy game hiện dòng "Đấu với máy: không tính thưởng vàng/EXP." nhưng người dùng nói thắng vẫn được vàng như bảng.

"Dame" = một lần làm máy dính đòn. Máy **không có máu**: mỗi lần dính, máy dùng 1 món phòng thân (bật khiên, hoặc bị
nhốt rồi dùng kim thoát). Hết món thì lần dính sau là chết. **Số dame để chết = số món + 1**: máy Cực khó thường có 5
món (3 khiên + 2 kim) nên chết ở dame thứ 6 (người dùng giải thích 14/12/2026).

## Đổi level ở đâu

Trong phòng chờ, bên phải hình máy có bảng **LEVEL** với mũi tên lên / xuống và một biểu tượng ở giữa. Ảnh mẫu (máy
Zom Kang lúc tool thêm vào): [anh/may_o_phong_cho.png](anh/may_o_phong_cho.png). Dưới tên máy có ô **ĐỐI THỦ ▼**.

- Tool BOT 800 **không bấm vào bảng LEVEL**, nên máy giữ level mặc định lúc thêm vào. Máy đó là level
  **Thường** (người dùng xác nhận): không khiên, không kim, dính bóng là chết.
- **Chỉnh level** (đo 14/12/2026, cửa sổ 800×632, máy ở ô đầu hàng dưới):
  - Mũi tên **lên (107, 307)**, mũi tên **xuống (107, 349)**. Mỗi lần bấm đổi 1 level.
  - Bấm xong (hoặc rê chuột vào bảng LEVEL) thì tên level hiện bằng chữ vàng ở góc trên-phải ô máy, khoảng
    (78–126, 275–291). Mẫu chữ "Cực khó": `bot2000/mau_cuc_kho.png`.
  - Thứ tự: Rất dễ → Dễ → **Thường** (mặc định) → Khó → Siêu khó → **Cực khó**. **Cực khó là mức cao nhất**: bấm lên
    thêm vẫn là Cực khó, không quay vòng (BOT 2000 bấm lên 6 lần cho chắc rồi kiểm).
  - **Siêu khó = từ Thường bấm lên 2 lần** (thử thật 15/12/2026, cửa sổ 1200). Nhận level bằng mẫu `train/mau/level_sieu_kho.png`: SANH.md mục "Đấu trường + Thuyền chiến 15" (điểm Siêu khó 1,00 / Khó 0,81 / Thường 0,65).
  - Biểu tượng dưới chữ LEVEL cho biết level mà không cần bấm (Cực khó: mũ nâu hồng; Thường: hình xanh trắng). Chưa có
    mẫu cho 4 level còn lại.
  - **Từ 17/12/2026 phòng tập dùng máy Cực khó** (NGUOI_DUNG_CHOT mục 43). Mẫu biểu tượng `train/mau/level_cuc_kho.png` (cắt 17/12 từ ảnh BLUEE, game 2.9.9,
    cửa sổ 1200 thu về 800, vùng 328–348 × 93–113 của ô 1): Cực khó 1,00 / Khó 0,72 / Siêu khó 0,65 (ngưỡng 0,93). `dung_phong.Dung.ck` bấm lên 6 lần rồi kiểm;
    env `LEVEL_MAY=sieu_kho` để quay về Siêu khó. Chi tiết: SANH.md mục "Đấu trường + Thuyền chiến 15".
- **Cực khó** (đo khi làm BOT 2000): máy có khiên tự động (bật khi nước sắp chạm, hiện vòng hồng) và kim (có thể
  nhiều kim hơn mình), thường tổng khoảng 6 món; mỗi lần dính mất 1 món, né bóng rất nhanh
  (~2 ô trong 0,3 s). Số dame để chết không cố định: có lúc 4, có lúc 5, phần lớn là 6 (người dùng nói). Chi tiết: [bot2000/GHI_CHU.md](bot2000/GHI_CHU.md).

## Liên quan

- Cách đánh máy Thường và các mốc thời gian: [TOI_UU.md](TOI_UU.md), [BOT800.md](BOT800.md); tạo phòng: [SANH.md](SANH.md).
- Nhân vật: [CHARACTERS.md](CHARACTERS.md). Vật phẩm: [ITEMS.md](ITEMS.md).
