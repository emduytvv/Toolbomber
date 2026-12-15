# Tool cặp 2 tab (map Golem truy đuổi): ghi chú

Làm lại tool "Cặp 2 tab" cũ (`~/SacNuocAutoClick/macro.py cap cap_gan_nhat.json`, phát phím theo giờ, hay trượt).
Bắt đầu 15/12/2026. Cửa sổ 800×632, game 2.9.6.

## Cách chơi (người dùng chốt)

- 2 nick cùng phòng chế độ đánh quái, map **Golem truy đuổi**. Nick **chính** ăn vàng (maingx, nhân vật Marcelina,
  tab 23276 lúc thử). Nick **phụ** là chủ phòng, bấm F5 (BLUEE, MxD, tab 17848).
- Ô vật phẩm lúc thử: chính 1 Khoan, 2 Lò xo, 3 Đinh, 5 Sâm, 6 Khiên Plus (+ Coin hồi sinh ở ô Ctrl);
  phụ 1 **Xu giải cứu**, 2 Lò xo, 3 Đinh, 5 Sâm, 6 Khiên Plus.
- Trận: nick chính tự sát ngay → nick phụ đi lên tới sát tường dưới kho vàng → bấm Xu giải cứu: nick chính **hồi sinh
  ngay cạnh nick phụ** (kênh khoảng 3 s) → nick chính nhảy lò xo vào kho, pet hút vàng → **THOÁT RA, không tự sát**
  (người dùng chốt 15/12/2026) → nick phụ tạo phòng, nick chính tìm phòng tự vào.
- Trận trúng: bảng kết quả nick chính 3400–3600 vàng. Trận trượt: 0.
- Nick chính đã bỏ hết khiên tự động, nhưng **pet hút vàng có 40% cứu khỏi bóng, tối đa 1 lần mỗi trận** (người dùng
  nói 15/12/2026): tự sát mà được cứu thì phải tự sát lại. Biết đã gục hẳn = mất mũi tên đỏ trên đầu.
- Map Golem truy đuổi **không khoan được** (admin chặn, người dùng nói 15/12/2026): chỉ đi đường + lò xo.
- **Dark Hero** (map đặc biệt, sàn gỗ chữ VS, được khoảng 40 vàng): chưa xử lý, người dùng để sau. Chat hệ thống:
  "Dark Hero xuất hiện! Cả phòng hợp sức hạ gục hắn — ai nhặt được chìa khoá rơi ra sẽ vào được map thường."
- **Phòng chờ chế độ này để lâu thì chủ phòng bị chuyển quyền** ("10 giây nữa chuyển cho …"), lâu hơn nữa thì cả
  2 nick bị đẩy ra sảnh. Thử xong trận nào phải F5 ngay.

## Tool `cap/cap.py` (chạy thật 15/12/2026)

`.venv/bin/python cap/cap.py PHU CHU [--1tran]`; log `cap/log/chay_YYYYMMDD.txt`. Kết quả thử (khoảng 15 trận):
mọi trận Golem đều tới kho, hết xu; map đặc biệt tự thoát dựng lại. **Một vòng F5 → F5 ~27–28 s** (pet cứu: ~35 s);
bản macro cũ > 70 s.

- Định vị: cột = x mũi tên (bản đồ rộng đúng 15 ô, không cuộn ngang); hàng = so khung hình với bản đồ ghép
  `mau/ban_do_golem.png` (dò quanh vị trí cũ ~0,6 ms). Mũi tên nhấp nhô ±0,1 ô: "bị chặn" = 0,25 s không tiến > 0,15 ô.
- **Lò xo chỉ ăn khi đang giữ phím hướng** (giữ lên rồi bấm số phụ 2); nhả phím trước thì không nhảy.
- Đi mượt: bấm hướng mới trước rồi mới nhả hướng cũ, rẽ sớm ~0,3 ô; đi ngang chỉ cần mũi tên.
- Nick chính tự sát (đinh + bóng) → gục sau ~6,5 s. Tự sát lại nếu 8 s vẫn sống (pet cứu). **Tự sát lại sớm (7 s)
  làm hỏng: nick gục muộn tới 14 s.**
- Hồi sinh xong: nick phụ thoát trận + tạo phòng + chọn Lucy **song song** lúc nick chính nhặt vàng (người dùng dặn);
  nick chính ra sảnh là được mời ngay.
- Hết xu: so sàn kho với `mau/kho_sach.png` (bỏ vùng thân nhân vật), < 3% hoặc 1 s không giảm. Xu thường hết ~2 s
  sau khi vào kho. Đường trong kho có thêm bước cuối xuống 1 ô (người dùng thấy sót 3 xu).

## Nick chính chết đầu trận bằng quái (người dùng chỉ, 15/12/2026)

- Quái thật là **con bụi đá rêu** phía trên đường đất, quanh cột 3 (đếm từ 0; người dùng gọi "cột 4", đếm từ 1).
  Xe đỏ chạy trên đường đất **không phải** quái giết người: đụng vào thì xe biến mất.
- Đường: lên đường đất (hàng 2) → sang cột 3 → giữ lên tới khi bị chặn → **lò xo qua vật chắn** (giữ phím lên) → chạm
  quái là gục (~4 s, đinh + bóng ~6,3 s). Lò xo: 1 ở đây + 2 trong kho = đủ 3 / trận. 6 s chưa gục thì dùng đinh + bóng.
- Đếm cột: tool đếm từ 0 (cột 0–14), người dùng đếm từ 1. Khi người dùng nói "cột N" thì hỏi lại / trừ 1.

## Mời nhanh (15/12/2026)

- Nick chính **phải đang ở sảnh** mới nhận được lời mời (game báo "ra sảnh mới nhận lời mời được"): mời lúc còn trong
  trận / đang thoát thì mất lời mời.
- Nick phụ tạo phòng xong thì mở sẵn TIN NHẮN + menu trên tên nick chính; nick chính gục → THOÁT RA → ĐỒNG Ý, vừa thấy
  sảnh là nick phụ bấm "Mời", nick chính thấy bảng là ĐỒNG Ý: từ lúc bấm thoát tới lúc vào phòng ~1,6 s.
- Mẫu bảng mời chỉ lấy chữ "mời bạn vào phòng" (mẫu cũ dính số phòng R330 → phòng khác số không khớp, bảng mời che
  nút, tool kẹt). Gặp bảng mời cũ khi đang về sảnh thì HỦY BỎ.
- Kiểm vào đúng phòng: so số phòng trên tab nick chính với số **đang hiện** trên tab nick phụ (ảnh số lưu lúc vừa tạo
  phòng có khi khác cỡ → báo nhầm).

## Vàng khi thoát trận (thử 15/12/2026, đọc vàng ở Siêu thị)

- **Vàng được cộng TRỄ** (~10–30 s sau khi thoát): đọc ngay sau trận sẽ tưởng là mất. Muốn kiểm thì đọc lại sau 30 s.
- Nhặt xong THOÁT RA lúc **còn sống**: không có vàng (đọc lại 2,5 phút sau vẫn không thấy).
- Tự sát, gục rồi chờ 2 s / 4 s / 6 s mới THOÁT RA, hoặc chờ trận tự hết: được 3.900–4.300 / trận.
- Gục là THOÁT RA ngay (0 s): 1 lần thử được 2.800 (ít hơn, chưa rõ do thoát sớm hay do trận đó ít xu).
- Mặc định tool: gục là thoát luôn (`CAP_CHO_SAU_GUC=0`; -1 = chờ trận tự hết). Người dùng: vàng mỗi trận ngẫu nhiên, có vàng là được.
- Nick chính đã tháo Coin hồi sinh (người dùng tháo 15/12/2026): gục là hiện "SẶC NƯỚC" luôn, không còn 5 s đếm ngược.
- Pet cứu: nhận bằng bong bóng (điểm xanh quanh nick: bị nhốt ~0,30–0,35, tự do < 0,05); bong bóng vỡ mà còn mũi
  tên = được cứu -> tự sát lại ngay.

## Ra trận, dựng lại phòng (`cap/phong.py`, chạy thật được 15/12/2026)

- `phong.py dung PHU CHU`: cả 2 về sảnh (THOÁT RA + ĐỒNG Ý nếu đang trong trận) → nick phụ tạo phòng → chọn Siêu
  Lucy → **mời** nick chính → nick chính ĐỒNG Ý → chọn Siêu Lucy. Thử thật: tạo phòng tới lúc nick chính vào khoảng 1 s.
- Tạo phòng: TẠO PHÒNG (285,113) → thẻ KIỂU NHIỆM VỤ (400,290) → XÁC NHẬN (340,510) → CHỌN BẢN ĐỒ (706,484) →
  dòng "Golem truy đuổi 01" (nhóm thu thì bấm "+" ở x 333) → XÁC NHẬN (340,548). Phòng mới mặc định map Ngẫu nhiên.
- Mời: nút TIN NHẮN (717,609) ở phòng chờ mở danh sách bạn → bấm **trái** vào tên (chuột phải không ra menu) → menu
  Nhắn / Xem thông tin / **Mời** / Xoá bạn (dòng Mời ~55 px dưới tên; tool tìm chữ "Mời" bằng mẫu, không bấm mò vì
  ngay dưới là **Xoá bạn**) → bảng "Mời" ĐÓNG LẠI (400,410). Nick chính (phải đang ở sảnh cùng kênh): bảng
  "'MxD' mời bạn vào phòng (R…)" → ĐỒNG Ý (340,427). Nick chính vào là tự SẴN SÀNG (ô TỰ ĐỘNG đã tick).
- Dự phòng khi mời hỏng: nick chính lọc phòng ▼ → Đấu quái, **ra màn chọn kênh rồi vào lại Kênh 6 để làm mới danh
  sách** (không làm mới thì phòng mới không hiện), tìm thẻ "ĐANG CHỜ" có số phòng trùng (so ảnh chữ số), vào rồi so
  lại số phòng.
- Sảnh lúc lọc Đấu quái không khớp mẫu sảnh "b0" của `man_hinh.py`: nhận sảnh bằng nút TẠO PHÒNG (`nut_tao_phong.png`).
- Nhân vật: Siêu Lucy (người dùng dặn). Nhận bằng chữ "Siêu Lucy" trên băng rôn phòng chờ; ô Lucy ở hàng cuối bảng
  nhân vật (cuộn xuống bằng mũi tên (778,276)).
- Lỗi đã gặp: 2 luồng cùng gọi hàm chụp Quartz lần đầu → pyobjc `KeyError: CGWindowListCreateImage`: chụp 1 lần ở
  luồng chính trước khi tách luồng.

## Bản đồ và nhận diện (đo 15/12/2026)

- Camera dùng chung cho 2 tab, cuộn cả ngang lẫn dọc. Ô 40 px; vùng bàn trong cửa sổ x 20–620, y 70–590
  (15 × 13 ô trên màn).
- Sau F5: màn giới thiệu (Golem, "BẮT ĐẦU", camera lướt từ kho vàng xuống) khoảng 5 s rồi mới điều khiển được.
- Chỗ xuất hiện: hàng dưới cùng, 4 ô ngăn bởi 3 cột đá (cột màn 1, 5, 9, 13 khi camera ở sát đáy). Trên đó là đường
  đất (hàng 10) có xe Golem đỏ chạy qua lại.
- Mũi tên đỏ trên đầu = nick của tab đó (`cap/mau/mui_ten.png`, khớp có mặt nạ, ≥ 0,93). Nick gục thì mất mũi
  tên (bị nhốt trong bóng vẫn còn). Giữa ô nhân vật đứng = tâm mũi tên + 78 px.
- Khối đá xám có hoa văn (`cap/mau/khoi_da.png`): nick phụ đứng dưới khối đá đầu tiên rồi lò xo qua. Map có nhiều
  khối giống thế, chọn khối gần nick nhất.
- Đường của nick phụ trong bản cũ: lên đường đất → giữ phải ~3 s cho sát mép phải → trái ~1 s tới dưới khối đá →
  lò xo qua → đi lên, lò xo thêm 2 lần → tới sát tường dưới kho → Xu (ô 1).
- Nick chính sau hồi sinh (bản cũ, giây từ F5): xuống, xuống, lên, lò xo ×2, phải, lên, phải, giữ trái 1,5 s, xuống.

## Đã thử bấm (tab thật)

- Đinh (ô 3) rồi bóng (Space) tự nhốt ngay. Sâm (ô 5) ăn ngay; có sâm đi khoảng 4 ô trong 0,6 s.
- Đổi hướng ngay sau khi vừa đi có thể bị nuốt phím (đi phải ngay sau đi xuống thì không đi): phải chờ tới ô rồi
  mới bấm hướng mới, kiểm vị trí bằng mũi tên.

## Thời gian trận trúng bản cũ (63 s từ F5 tới về phòng)

0–5 giới thiệu · 5–13 chính tự sát (nhốt ~5 s) · 6–15 phụ đi lòng vòng (phí) · 15–25 phụ đi lên · 26 hồi sinh ·
28–35 nhặt vàng · 36–44 đứng chờ (phí) · 44–55 tự sát + đếm ngược 5 s · 55–63 "SẶC NƯỚC", bảng kết quả.
