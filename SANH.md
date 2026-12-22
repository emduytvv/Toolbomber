# Sảnh, phòng chờ, tạo phòng – Sặc Nước Online

Các màn ngoài trận mà tool nào cũng đi qua: đăng nhập, chọn kênh, sảnh, tạo phòng, phòng chờ, chọn bản đồ, thoát trận.
Toạ độ ở **cửa sổ 800×632** (tính cả thanh tiêu đề 32 px), bản game 2.9.6, đo ngày 14–15/12/2026. Cửa sổ 1200×932
thì nhân 1,5 (giữ thanh tiêu đề), xem `grab` trong `~/SacNuocAutoClick/macro.py`. Code mẫu đã chạy thật:
`remake()` trong `macro.py` (BOT 800) và `make_room()` trong `bot2000/bot2000.py`.

Admin game thỉnh thoảng sửa giao diện: thấy lệch thì đo lại và sửa file này, ghi ngày sửa.

## Đăng nhập, kênh

- Mở game bằng `~/SacNuocAutoClick/autoclick.sh 1 start` (có dylib để bấm chuột ngầm). Hiện game **tự đăng nhập**
  bằng tài khoản đã lưu, rồi tự vào kênh cũ: ngày 15/12/2026 mở xong khoảng 10 s đã ở sảnh "Tự do · Kênh 6", có
  chữ "Đã vào kênh Tự do · Kênh 6".
- **Đổi từ kênh khác về Tự do – Kênh 6 (đo 20/12/2026, game 3.0.1, HLM36 đang ở "Siêu cấp · Siêu cấp 4"):** ở sảnh bấm ← (116, 615) → màn chọn kênh (thẻ đang chọn là SIÊU CẤP) → bấm thẻ TỰ DO (506, 205) → bấm Kênh 6 (676, 442), ~3 s sau vào sảnh. Ở kênh Siêu cấp nút TẠO PHÒNG mở bảng phòng **Leo hạng** (Đội 1:1 / 2:2 / 3:3, không có thẻ ĐẤU TRƯỜNG; HỦY ở (458, 422)): tool tạo phòng Đấu trường sẽ báo "dựng phòng hỏng".
- Người dùng chơi ở **Tự do – Kênh 6**. Có lần mở game là vào thẳng sảnh, có lần dừng ở **màn chọn kênh** (2 lần mở
  lại ngày 15/12/2026): bấm Kênh 6 (676, 442), ~2,5 s sau vào sảnh. Màn chọn kênh: thẻ ANH HÙNG, TỰ DO (đang chọn,
  cam), SIÊU CẤP, ĐẶC BIỆT, SỰ KIỆN ở y ~215; danh sách kênh 2 cột: Kênh 1/2 y 336, 3/4 y 392, 5/6 y 442; cột trái
  x ~512, phải x ~676.
- **Tự đăng nhập & nhiều tab** (tìm ra 15/12/2026): game lưu phiên đăng nhập ở
  `~/Library/Application Support/BoomViet/data/BoomViet/session.txt` (đăng xuất thì file bị xoá trắng). Mọi tab game
  **dùng chung file này**: mở tab mới là nó tự vào nick đang lưu, máy chủ báo trùng (`SESSION_ELSEWHERE` trong file
  chạy) và **đá tab cũ** cùng nick. Cách làm: **trước khi mở mỗi tab mới, xoá trắng `session.txt`** → tab mới dừng ở
  màn đăng nhập → tool gõ nick của tab đó (`treo/dang_nhap.py`; app SacNuocTool: mục **Tài khoản**, nút Đăng nhập; nút mở thêm
  tab tự xoá trắng file khi đã có tab). Không cần đăng xuất tab cũ. Nội dung file là phiên
  đăng nhập: không in ra, không chép đi đâu. (Chưa thử với 2 nick thật.)
- **Đăng xuất:** CÀI ĐẶT (53, 615) → menu bật lên (Giftcode, Siêu thị, Vật phẩm, Cá nhân, Hội, Nhiệm vụ, Tin nhắn,
  **Cài đặt (80, 504)**, Hướng dẫn, Quay lại, **Thoát game ~(94, 582): không bấm**) → bảng **LỰA CHỌN** → dòng
  "Đăng xuất: Thoát tài khoản này" **(437, 378)** → về màn đăng nhập ngay, không hỏi lại.
  Bảng LỰA CHỌN còn có: "Vào bằng mã: Nhập số phòng" (437, 328), "Đổi kênh: Về màn chọn kênh" (437, 353), Bàn phím
  (437, 427), Nhạc nền / Âm thanh (thanh trượt), XÁC NHẬN (340, 545), HỦY (456, 545).
- **Màn đăng nhập** (ảnh tool chụp 15/12/2026): chữ "SẶC NƯỚC ONLINE", khung cam "NGƯỜI CHƠI 1":
  ô **NHÂN VẬT** (tên tài khoản) **(448, 457)**, ô **MẬT KHẨU (448, 482)**; nút TÌM MK (236, 559), ĐĂNG KÝ (345, 559),
  **ĐĂNG NHẬP (454, 559)**, THOÁT RA (563, 559) (chưa bấm, chắc là tắt game). Góc trên-trái "Chơi khách — chọn nhân
  vật" + nút VÀO (290, 82): không dùng.
  - **Gõ chữ: đừng gõ bằng phím ảo.** Máy người dùng bật bộ gõ tiếng Việt **Simple Telex**; phím ảo (postToPid) vẫn đi
    qua bộ gõ nên chữ bị soạn kiểu Telex, thêm cơ chế "bù" chữ riêng của game (log `boot.txt`: "gõ chữ: 2 lần bấm
    phím chữ không ra chữ -> dựng lại ô nhận chữ, bù [..]") → "BLUEE" thành "BLUE" / "YBLUEE". Cách đúng: dylib
    BomberTool lệnh `go` đưa thẳng chuỗi vào ô nhận chữ của SDL (`chuot.go_chu`), sau khi gõ trước 2 phím số thật rồi
    xoá (để game bật lại ô nhận chữ, dylib bắt được ô). Làm trong `treo/dang_nhap.py` (`Game.go`). Đã thử: đúng cả
    chữ hoa / thường / số, kể cả sau lần đăng nhập hỏng.
  - Gõ tay thì tài khoản / mật khẩu **hoa hay thường như nhau** (người dùng nói 15/12/2026), nhưng **đưa thẳng chữ HOA
    vào ô (lệnh `go`) thì máy chủ báo sai**: tool phải đưa **chữ thường** (`dang_nhap.py` tự `.lower()`). Đã đăng nhập
    thật được nick 1 bằng cách này (04:43).
  - **Tab (48)** chuyển từ ô NHÂN VẬT sang MẬT KHẨU (mật khẩu hiện "*"). Backspace (51) xoá.
  - Sai tài khoản / mật khẩu: game hiện dòng "Sai tên đăng nhập hoặc mật khẩu." ở ~(400, 570) vài giây, ô vẫn giữ chữ
    (mẫu `treo/mau/sai_mk.png`). Nick chưa xác minh email thì báo "Hãy xác minh email tại id.boomviet.com để chơi
    tiếp" (mẫu `treo/mau/xac_minh_email.png`): không vào được, phải xác minh trên web. Đăng nhập đúng thì sang màn
    chọn kênh hoặc sảnh.
  - Sau khi đăng xuất, game **tự điền sẵn** tài khoản + mật khẩu cũ: luôn xoá ô trước khi điền.
  - **Cửa sổ 1200×932** (15/12/2026): `dang_nhap.py` làm như `cap/phong.Tab`: `Game.anh()` thu ảnh về 800×632 (`ve_800`
    chép từ `phong.py`), `Game.bam()` nhân toạ độ ×1,5 (y: 32 + (y − 32) × 1,5); cả đường `moi` (`mo_tab_moi`,
    `chon_tab`). Game 1200 vẽ gói ảnh nét cao nên phải chỉnh 3 chỗ (chỉ khi cửa sổ 1200, cửa sổ 800 giữ luật cũ: 1.523
    ảnh 800 cho kết quả y hệt):
    nút ĐĂNG NHẬP khớp mẫu cũ chỉ 0,87–0,89 (< 0,9) → thêm mẫu `treo/mau/dang_nhap_1200.png` (1,00 / 0,99; màn khác
    ≤ 0,25), lấy điểm cao hơn; sảnh: mẫu `b0_0` lệch màu ~14 (> 10) → so tương quan > 0,9 (sảnh 0,99, ảnh khác ≤ 0,30);
    ô mật khẩu: mỗi "*" chỉ ~3 điểm tối, con trỏ nhập 1 cột × 13 điểm → thêm điều kiện ≥ 3 cột tối.
    Đã kiểm trên ảnh chụp thật, không bấm: màn đăng nhập, chọn kênh (0,98), sảnh. **Chưa kiểm ở 1200:** mẫu `sai_mk` /
    `xac_minh_email` (chưa có ảnh; không nhận ra thì sau 20 s báo "đăng nhập chưa xong"). Xem màn + điểm:
    `dang_nhap.py PID --thu`, hoặc `dang_nhap.py debug ANH.png` (ảnh 800 hoặc 1200).
    **Thử thật 15/12/2026 (đường `moi` của app, game nằm sau, không kéo lên):** lần đầu HLM36 **game văng** (SIGSEGV trong
    `TypeText` của dylib). Nguyên nhân: ở 1200 **con trỏ chuột của game** (mũi tên xanh to, viền tối) đứng ở chỗ vừa
    bấm, đè lên 2 ô nhập → `co_chu` tưởng ô mật khẩu trống có chữ (21 điểm, 9 cột) → Backspace vào ô trống → game "dựng
    lại ô nhận chữ" → dylib gõ vào ô cũ đã bị huỷ (`gField` không giữ tham chiếu) → văng. Sửa: `Game.bam()` ở cửa sổ 1200,
    bấm xong 0,1 s thì `chuot.di` dời con trỏ về `CHO_CHUOT` (1150, 60) (cửa sổ 800 không đổi). Sau sửa: HLM36 (bản 1) và
    BLUEE (bản 2) mỗi nick 1 lần là vào sảnh Tự do · Kênh 6, 8–10 s từ lúc bấm (điền 1,0 s). Tab mới mở ra thì ô nhận chữ
    của SDL chưa có (cửa sổ chưa từng giữ bàn phím) nên luôn đi nhánh gõ 2 phím số thật rồi đưa chữ. **Lỗi dylib đã sửa
    15/12/2026 (build 14:13):** `gField` không retain nên game dựng lại ô (vd. Backspace vào ô trống) rồi lệnh `go` là
    văng. Giờ `MyInsert` retain ô bắt được, thay ô thì nhả ô cũ; `TypeText` ưu tiên ô đang sống (firstResponder, cây view)
    rồi mới tới `gField`; hook `insertText` cài lười (`CaiMoc`, thử lại mỗi nhịp, ghi `/tmp/sacnuoc_moc_<pid>`) vì tab thử đầu (bản dylib 14:08)
    có `gField` rỗng, `go` không vào chữ (nghi lớp SDL chưa có lúc Init; chưa xác nhận). Đã thử thật trên tab riêng: bấm ô →
    `go` → Backspace dồn vào ô trống → `go` lại → đổi ô → `go`: không văng, chữ vào đúng ô. **Tab đang chạy giữ dylib cũ
    tới khi mở lại (hiện 10956 HLM36, 11072 BLUEE): vẫn còn lỗi cũ ở 2 tab đó**, nên `Game.bam()` vẫn phải dời con trỏ.
  - **App: nút Đăng nhập** (mục Tài khoản) = `dang_nhap.py moi NICK`: xoá trắng `session.txt` → mở tab mới
    (`mo_game.sh`, bản số nhỏ nhất còn trống) → chờ màn đăng nhập (~3 s) → điền (0,5 s: nhìn ô, trống thì đưa thẳng chữ; ô còn chữ
    cũ mới xoá; chữ không vào mới gõ 2 phím số để game bật lại ô) → Kênh 6. Tổng ~4 s (thử 15/12/2026). Bấm 2 lần cùng nick
    thì lần sau bỏ qua (khoá). Tab mở bằng dylib cũ thì không gõ (chữ sẽ sai), báo mở lại tab.
  - Trạng thái từng nick (tab PID nào, đã đăng nhập / đang / lỗi gì) ghi ở `treo/trang_thai.json` (không có mật khẩu);
    app đọc mỗi 2 s, hiện ở mục "Nick & tab game" (mỗi nick: trạng thái, Xem, Phát, Đăng nhập; nút Khoá 🔒 chặn sửa
    tài khoản / mật khẩu, nhớ qua lần mở sau).
  - **Vàng cày được** (15/12/2026, hiện ngay trong khối từng nick, nút "Đặt lại vàng" ở đầu mục): mỗi nick 1 dòng "lần bật này" + "tổng": vàng, số trận thắng, giờ treo, vàng /
    giờ. Vàng = trận thắng trong log × 2.000 (BOT 2000, máy Cực khó) hoặc × 800 (BOT 800, máy Thường); dòng log
    BOT 2000 `[nick] … trận N: THẮNG ở`, BOT 800 `PID x: THẮNG -> THOÁT RA`. Số vàng thật: dòng `[mua đồ] vàng: …`
    lúc bật tool. Tổng lưu ở `treo/vang.json`, nút "Đặt lại vàng" xoá. Hiện 1 dòng: vàng hiện tại (số thật + thắng thêm
    từ lúc đọc) · Tổng + (kiểu treo) · vàng/h. **Đổi kiểu treo (BOT 2000 ↔ BOT 800) thì tổng / giờ / vàng/h của nick đó
    tính lại từ 0** (người dùng dặn 15/12/2026), vàng hiện tại giữ nguyên.

- **Mật khẩu có chữ HOA (nick xyztt, 19/12/2026):** `treo/dang_nhap.py` (cả `cap/phong.Tab.dang_nhap`) đổi mật khẩu sang chữ thường → game báo sai.
  Đưa nguyên dạng thì vào được → dùng `Bot_auto/san_boss/mo_nick.py BAN NICK` (tự xoá trắng `session.txt`, mở bản riêng, đăng nhập; BLUEE không văng).
  Cùng ngày: mẫu sảnh `b0_0` lệch 11,1 (> 10) ở cả 2 game nên `dang_nhap.py` báo "chưa xong" dù đã tới sảnh; `mo_nick.py` kiểm thêm bằng bộ nhớ
  (0x7bc3fc = 2). Con trỏ game đè nút ĐĂNG NHẬP cũng làm không nhận ra màn: dời con trỏ trước.

## Đi nhanh giữa sảnh / phòng / trận bằng BỘ NHỚ (19/12/2026, game 3.0.1, cửa sổ 800): `Bot_auto/san_boss/nick.py`

- **Hộp thoại đang mở: i32 ở 0x7bc3f0** (0 không, 7 TẠO PHÒNG, 8 nhập số phòng, 11 menu CÀI ĐẶT, 24 hỏi thoát trận, 32 LỰA CHỌN); màn ở 0x7bc3fc.
  Phòng đang ở: json 0x7bca58 → mã phòng, chế độ, từng người + `ready` + mã nhân vật (`vung_boss.doc_phong`). Cần ảnh rất ít.
- **Vào bằng mã:** phòng "R413" gõ số là đủ; phòng "S41" (S + 2 số) phải gõ CẢ CHỮ "S41", gõ "41" thì hộp đóng mà vẫn ở sảnh (20/12: gõ số hỏng hết, gõ đủ vào 5 / 5).
- **Enter = XÁC NHẬN** ở bảng TẠO PHÒNG, số phòng, hỏi thoát. **Esc = đóng hộp** (ở sảnh; trong trận Esc không mở hộp nào). **F5 ở nick khách = SẴN SÀNG**.
- Tạo phòng Đại chiến: bấm TẠO PHÒNG → Enter, ~0,25 s (thẻ nhớ lần chọn trước; kiểm `mode` = FFA).
- **Vào phòng bằng mã, không cần bấm TIN NHẮN, không cần là bạn bè**: CÀI ĐẶT → Cài đặt → "Vào bằng mã" (437, 328) → đưa số (`go`) → Enter.
- **Phòng người khác có thể đòi MẬT KHẨU bằng hộp trông giống hệt** (chữ "Mật khẩu" thay "Số phòng"): phải nhìn chữ "Số phòng" mới gõ. Không bao giờ
  bấm mù HỦY ở sảnh: rơi vào danh sách phòng (đã xảy ra 1 lần, 05:33).
- Hộp hỏi thoát **khoá ~0,5 s** sau khi hiện: Enter / ĐỒNG Ý sớm hơn bị bỏ qua.
- Khách thoát trước chủ một chút thì chủ bấm thoát được đưa về PHÒNG cũ (trận tính thắng), khách luôn ra sảnh.

## Sảnh

Đọc từ ảnh sảnh và phòng chờ ngày 15/12/2026 (tool chụp, 800×632). Chỉ TẠO PHÒNG đã bấm thật.

| Nút | Toạ độ |
|---|---|
| TẠO PHÒNG | (284, 113): đã dùng thật |
| ĐI TẮT | ~(420, 113) |
| PHÒNG CHỜ / LUYỆN TẬP | ~(621, 113) / ~(723, 113) |

**Thanh nút dưới** (có ở sảnh, phòng chờ, shop; y = 615): CÀI ĐẶT 53, ← (quay lại) 116, SIÊU THỊ 176 (mở shop, xem
[SHOP.md](SHOP.md)), ĐẠI SẢNH 256, BẢNG XẾP HẠNG 378, ĐẬP TRỨNG 505, NHIỆM VỤ 582, CÁ NHÂN 660, hộp thư? 721,
**nút tắt game 764: đừng bấm**.

- Nhận ra sảnh: mẫu `b0_0` ở (284, 113) trong `~/SacNuocAutoClick/tao_phong_mau.npz`.
- Danh sách phòng giữa màn: bấm nhầm vào đó là vào phòng người khác. Đừng bấm lung tung ở sảnh.

## Tạo phòng Đấu trường (đánh máy)

Mỗi bước chờ màn của bước đó hiện (so mẫu 24×24 `b<i>_<j>`, lệch trung bình < 10) rồi mới bấm:

| Bước | Bấm | Ghi chú |
|---|---|---|
| 0 | TẠO PHÒNG (284, 113) | ở sảnh |
| 1 | ĐẤU TRƯỜNG (546, 280) | bảng chọn kiểu phòng |
| 2 | XÁC NHẬN (341, 510) | bấm nối ngay sau bước 1 được |
| 3 | ô trống hàng dưới (75, 318) | thêm máy, xem [BOTS.md](BOTS.md) |
| – | LEVEL lên (107, 307) / xuống (107, 349) | chỉnh level máy, xem BOTS.md |
| 4 | CHỌN BẢN ĐỒ (706, 484) | |
| 5 | bảng CHỌN BẢN ĐỒ: rãnh cuộn (637, 460) để xuống cuối | nhận bảng bằng tiêu đề (mẫu `b5_0`) |
| 6 | chọn map | xem dưới |
| 7 | XÁC NHẬN (340, 547) | chỉ bấm khi bảng còn mở: chỗ này sát ô chat |

- Vừa thêm máy thì dòng "Đấu với máy: không tính thưởng vàng/EXP." đè lên nút XÁC NHẬN ~1,7 s; nút vẫn bấm được.
- Phòng đã có máy: nhãn "[Máy] …" dưới ô (75, 382), mẫu `b4_0`.
- **Gỡ (đá) máy khỏi phòng** (đã làm thật 15/12/2026): **chuột phải** vào ô máy (x, 318) → menu nhỏ "Đá người chơi"
  hiện ngay bên phải chỗ bấm, bấm (x + 64, 318) → bảng "Bạn có chắc muốn đá '<tên>' ra khỏi phòng không?" → ĐỒNG Ý
  (340, 427) (bảng này khớp mẫu `dy_0` như bảng hỏi thoát trận). Ô máy hàng dưới: x = 75, 181, 287, 395. Chuột trái
  vào ô máy không làm gì. Cần dylib BomberTool (chuột phải), xem [KY_THUAT.md](KY_THUAT.md) "Dylib BomberTool". Code mẫu: `kick_extra()`
  trong `bot2000/bot2000.py`.
- **Nhận ra phòng đúng chưa** (ảnh tĩnh, không cần bấm), code `room_wrong()` trong `bot2000/bot2000.py`:
  - Ô máy có / trống: độ lệch điểm ảnh (std) vùng (x ± 40, y 285–360): ô trống ~62,8, có máy ≥ 76 (ngưỡng 70).
  - Level máy: **biểu tượng dưới chữ LEVEL** trên ô máy, vùng (82–121, 318–356). Cực khó là mũ nâu hồng (mẫu
    `bot2000/mau_level_cuc_kho.png`, khớp 1,0; Bình thường 0,68). Chữ "Cực khó" chỉ hiện lúc vừa bấm mũi tên LEVEL.
  - Map: chữ tên map ở khung BẢN ĐỒ, vùng (640–775, 370–402), vd. mẫu `bot2000/mau_phong_sukien2.png`
    (Sự kiện 2 khớp 1,0; "Làng · ngẫu nhiên" 0,31). Phòng mới tạo có map mặc định "Làng · ngẫu nhiên".
- Bấm vào ô trống hàng dưới là thêm máy, kể cả cú bấm lọt từ màn khác (xem SHOP.md): sau thao tác ngoài phòng thì kiểm
  lại số máy (thanh "N/N" dưới ô TỰ ĐỘNG, hoặc nhãn "[Máy]" từng ô).
- Dylib mới (`X Y 1lan`) cộng nối bước: tạo phòng 1,3–2,7 s; mạng chậm thì 5–6 s.

### Đấu trường + Thuyền chiến 15 + 4 máy Siêu khó ở cửa sổ 1200×932 (đo 15/12/2026, game 2.9.6)

Code: `train/dieu_khien/dung_phong.py` (`Dung.dung()`), `chay.py tap` gọi tự động. Toạ độ 800 (đi qua `phong.Tab`, ×1,5 khi 1200); mẫu ở `train/mau/`.
- Bảng TẠO PHÒNG: thẻ ĐẤU TRƯỜNG (546, 280), đã chọn thì viền tím (mẫu `the_dau_truong_chon`, vùng 470–630 × 186–242: chọn 1,00 / chưa
  0,04; ngưỡng 0,85), XÁC NHẬN (340, 510). Phòng mới tạo ~2 s, lời chào "Chủ phòng bấm ô trống để thêm MÁY".
- Bảng CHỌN BẢN ĐỒ của Đấu trường (khác bảng của phòng Đại chiến một chút; cả 2 có 2 nút **XEM ĐƯỢC CHỌN (415,165) / XEM TOÀN BỘ
  (565, 165)**): bấm XEM TOÀN BỘ để có cây đủ nhóm. Nhóm **"Thuyền Chiến (20)"** (dấu +/− ở x = 333; mẫu `nhom_thuyen_chien` mặt nạ chữ,
  `nhom_cong` / `nhom_tru`). Thu thì bấm "+", rồi cuộn: bấm rãnh cuộn (637, 470) = xuống 1 trang, (637, 300) / (637, 236) = lên 1 trang
  (nhảy cả trang, vị trí xê dịch tuỳ lần trước). Dòng 15 = hàng thứ 16 dưới dòng nhóm (14 px / dòng); bấm giữa dòng (415, y).
  **Nhận dòng "Thuyền Chiến 15"**: dòng có **5 sao** ở cột Mức độ (mẫu `sao5_dong_map`, 1,00, dòng khác <= 0,53) VÀ chữ khớp
  (`map_thuyen_chien_15`; chữ 13 / 15 chỉ khác 3 % nên không đủ một mình). Chọn xong: ô trái-trên ghi "Thuyền Chiến 15" (mẫu
  `ban_do_tc15_ten`, vùng 150–310 × 148–172, 1,00 / lúc khác 0,39), "Độ khó" 5 sao. XÁC NHẬN (340, 548). Khung BẢN ĐỒ của phòng ghi
  "Thuyền Chiến 15" (mẫu `ten_map_tc15_phong`, vùng 640–780 × 372–402, 1,00 / sai 0,40).
- Thêm máy: bấm ô trống (x, 318) với x = 75 / 181 / 287 / 395 (máy mới là **Thường**), LEVEL lên (x + 32, 307) 2 lần = **Siêu khó**.
  Có máy: độ lệch ảnh vùng (x ± 40, y 285–360) 76–82 (trống 62,7; ngưỡng 70). **Nhận level**: biểu tượng 20×20 (mẫu `level_sieu_kho` =
  ảnh 328–348 × 93–113 của ô 1, cửa sổ tìm ±5 px quanh ô): Siêu khó **1,00**, Khó 0,81, Thường 0,65 (ngưỡng 0,93). Mẫu cũ cắt cả
  nhân vật bên cạnh nên điểm lẫn lộn (Thường 0,88 / Siêu khó 0,98), đã thay.
- Chạy thật: HLM36 ở sảnh -> tạo phòng 2 s, chọn map 3 s, 4 máy Siêu khó ~10 s (tổng ~17 s). Đã ở phòng chờ thì chỉ kiểm (1 s).
- **Từ 17/12/2026 máy = CỰC KHÓ** (NGUOI_DUNG_CHOT mục 43; đo 17/12 BLUEE game 2.9.9, cửa sổ 1200 thu về 800): `dung_phong.LEVEL_MAY` (env `LEVEL_MAY=cuc_kho` mặc định | `sieu_kho`).
  Cực khó là mức cao nhất, bấm lên không quay vòng: `Dung.ck` chưa đúng thì bấm LEVEL lên 6 lần rồi kiểm (3 lượt). Mẫu `train/mau/level_cuc_kho.png`
  (biểu tượng mũ nâu hồng, cùng vùng 328–348 × 93–113 như `level_sieu_kho`): Cực khó **1,00** / Siêu khó 0,65 / Khó 0,72 (ngưỡng `NGUONG_CK` 0,93).
  Phòng đang có máy Siêu khó / Khó thì "sửa cho đủ" nâng lên (thử thật 17/12 09:44: hạ 2 máy xuống Siêu khó / Khó rồi `dung_phong.py 29349 xk6` -> "đủ 4 máy Cực khó", 8 s).
- **16/12/2026 (cửa sổ 1200x900): đổi tên + cú bấm rãnh cuộn bị nuốt** (lô tu8 08:25 dừng vì chọn map hỏng 3 lần). Hai nguyên nhân thật:
  (1) Game đặt tên map của dòng "Thuyền Chiến 15" (5 sao) là **"Leo hạng 9"** ở ô xem trước trái-trên VÀ khung BẢN ĐỒ phòng chờ (bàn cờ
  vẫn là Thuyền chiến 15: thumbnail giống, HUD trận hôm trước ghi "Thuyền Chiến 15"); dòng bấm đúng, mẫu tên cũ khớp 0,43 / 0,40.
  Thêm mẫu `train/mau/ban_do_leo9_ten.png` (82x18, vùng 150-310 x 148-172) và `ten_map_leo9_phong.png` (72x18, vùng 640-780 x 372-402),
  khớp 1,00; `ban_do_chon_tc15` / `map_phong_tc15` nhận 1 trong 2 tên. (2) **Cú bấm rãnh cuộn (637, 470) ĐẦU TIÊN ngay sau XEM TOÀN BỘ bị game nuốt**
  (đo: bấm 0 không đổi, bấm 1-2 cuộn tới cuối): code cũ thấy "trang không đổi" liền đảo hướng cuộn lên nên không thấy dòng TC15 (khi bảng mở ra
  với nhóm Thuyền Chiến ở đầu danh sách); sửa `Dung.cuon`: không đổi thì bấm lại 1 lần rồi mới kết luận. Dòng đang được tô chọn thì
  `dong_tc15` không nhận ra (nền khác, chữ 0,27): chỉ cần ô xem trước đã ghi map thì khỏi bấm dòng, XÁC NHẬN luôn. Thử thật HLM36 3 lần liên
  tiếp (đặt lại về "Ngẫu nhiên toàn bộ" rồi `chon_map`): đúng cả 3, ~3,8 s/lần, khung BẢN ĐỒ ghi "Leo hạng 9" + 5 sao.
- Lúc thử ở phòng Đại chiến (bảng CHỌN BẢN ĐỒ cũng có XEM TOÀN BỘ), bảng tự biến mất và HLM36 rớt về sảnh ngay sau cú bấm dòng map (nguyên nhân
  chưa rõ, không lặp lại ở Đấu trường). Tool luôn kiểm bảng còn mở / dòng đã chọn rồi mới bấm tiếp, thấy lạ thì dừng + lưu ảnh.

### Chọn map khác trong Đấu trường: Xứ Kẹo 3, Giải đấu 10 (đo 16/12/2026, BLUEE game 2.9.6, cửa sổ 1200 thu về 800)

- Chế độ `chay.py tap1` (2 nick 2 phòng riêng) cho BLUEE map **Xứ Kẹo 3** (người dùng chốt, NGUOI_DUNG_CHOT mục 35); HLM36 vẫn Thuyền Chiến 15. `dung_phong.Dung(t, map)` với map `tc15` | `xk3` | `gd10`; chạy riêng: `dung_phong.py PID xk3`.
- **Xứ Kẹo 3**: nhóm "Xứ Kẹo (6)" (nằm sau Nhà máy (24), trước Hầm mỏ (24)) → "Xứ Kẹo - chọn ngẫu…", Xứ Kẹo 1..6; 8 người, độ khó 1 sao (cột Mức độ có sao nhỏ). Bàn hồng caro, khối sô-cô-la nâu ở 4 góc + giữa các cạnh, cụm bánh / khối vàng giữa bàn, chậu hoa (bánh kem có dâu). Nhận bằng 4 mẫu cắt từ ảnh 800:
  `ban_do_xk3_ten` (ô xem trước, vùng 148–172 × 150–310, 1,00 / map khác <= 0,48), `ten_map_xk3_phong` (khung BẢN ĐỒ phòng chờ, 372–402 × 640–780, 1,00 / <= 0,49), `dong_xk3` + `dong_xk3_so`, `nhom_xu_keo`.
  **Cả 6 dòng Xứ Kẹo giống nhau 0,92–0,97 (chỉ khác chữ số)** → `dong_map` lọc dòng >= 0,9 rồi so chữ số cuối tên (`dong_xk3_so`: đúng 1,00, dòng khác <= 0,70, dòng đang tô chọn 0,81; ngưỡng 0,95).
- **Giải đấu 10** (đã làm, người dùng bỏ ý): nhóm "Giải đấu (21)" (sau "Bản đồ Ex (13)"), dòng ngay dưới "Giải đấu 9"; mẫu `*_gd10_*`, `nhom_giai_dau`. Thử đúng, nhưng vẫn là map lạ với não.
- Cách chọn như Thuyền Chiến 15 (`chon_map`: mở nhóm nếu thu, cuộn bảng, bấm dòng, kiểm ô xem trước, XÁC NHẬN, kiểm khung BẢN ĐỒ). Thử lật qua lại gd10 → xk3 → tc15 → xk3 trong cùng phòng: đúng cả 4 lần, ~3–5 s mỗi lần. Cú bấm cuộn / chọn đầu tiên đôi khi bị nuốt (đã có bấm lại).
- **2 nick 2 phòng riêng cùng lúc** (thử 16/12 14:00 BLUEE xk3 + HLM36 tc15 song song): dựng phòng độc lập, không vướng nhau; mỗi nick là chủ phòng, không cần mời. Hết trận cả 2 ở lại phòng chờ riêng.
- Nick đang ở phòng của nick kia (còn lại từ chế độ `tap`) thì `tap1` bấm ← về sảnh rồi tạo phòng mới (phòng cũ do nick chủ cũ bỏ lại).

### Xứ Kẹo 6 cho BLUEE (đo 17/12/2026, BLUEE game 2.9.9, cửa sổ 1200 thu về 800)

- Người dùng chốt 17/12 (NGUOI_DUNG_CHOT mục 42): HLM36 Thuyền Chiến 15, **BLUEE Xứ Kẹo 6** (thay Xứ Kẹo 3). `dung_phong.py PID xk6`; `chay.MAP_MAC_DINH["bluee"] = "xk6"`.
- Dòng **cuối** nhóm "Xứ Kẹo (6)" (dưới Xứ Kẹo 5, trên "Hầm mỏ (24)"), 8 người, cột Mức độ ghi **"??"** (Xứ Kẹo 1–5 có 1 sao). Bàn hồng caro + ô trắng,
  khối nâu (sô-cô-la) + khối vàng (bánh quy) xếp hình 2 trái tim, chậu hoa ở 4 góc. Ảnh: ô xem trước bảng CHỌN BẢN ĐỒ / khung BẢN ĐỒ phòng chờ.
- Mẫu (cắt 17/12 từ ảnh chụp ngầm 29349): `dong_xk6` (dòng chưa chọn 82×16, top 404 khi nhóm Xứ Kẹo mở, bảng ở đầu), `dong_xk6_so` (chữ số "6"; dòng "5" 0,84,
  dòng khác <= 0,51; ngưỡng 0,95), `ban_do_xk6_ten`, `ten_map_xk6_phong`, **`ban_do_xk6_anh`** (ảnh thu nhỏ bàn ở ô xem trước, 164–296 × 184–296) và
  **`phong_xk6_anh`** (ảnh thu nhỏ ở khung BẢN ĐỒ phòng chờ, 496–630 × 386–500).
- **Tên "Xứ Kẹo N" không phân biệt số**: mẫu tên xk3 khớp ô xem trước Xứ Kẹo 5 / 6 0,98–0,99, khung BẢN ĐỒ 0,96 (ngưỡng cũ 0,9) -> map Xứ Kẹo phải khớp
  thêm ẢNH THU NHỎ (> 0,8; đúng 1,00, Xứ Kẹo khác / Thuyền Chiến <= 0,12). Xk3 mới có `ban_do_xk3_anh` (ô xem trước); CHƯA có `phong_xk3_anh` nên
  `Dung(t, "xk3")` đứng trong phòng Xứ Kẹo 6 vẫn tưởng đúng map (không dùng xk3 nữa; cần thì cắt mẫu khung BẢN ĐỒ xk3).
- Thử thật 17/12 09:44 (BLUEE chủ phòng): tc15 -> xk6 trong cùng phòng: chọn đúng ~3 s, khung BẢN ĐỒ ghi "Xứ Kẹo 6".

### Danh sách bản đồ

- Bản đồ chia **nhóm**, có dấu "+" / "−" ở x = 333 để mở / thu nhóm. **Mở bảng ra thì chỉ nhóm của map đã chọn lần
  trước là mở sẵn**, các nhóm khác thu (người dùng chỉ ra 15/12/2026). Mở lại game thì các nhóm đều thu. Vì vậy **danh
  sách xê dịch tuỳ lần trước chọn map nào**: đừng bấm theo toạ độ cố định, phải kiểm nhóm nào đang mở.
  - Ví dụ lỗi 15/12: BOT 2000 vừa chọn Sự kiện 2 (nhóm Sự kiện mở sẵn, nằm ngay dưới Đấu loại) rồi bật BOT 800: macro
    tưởng (398, 384) là Đấu loại 2 nhưng ở đó là dòng của nhóm Sự kiện → lần đầu chọn sai, từ lần 2 mới đúng (lúc đó
    Đấu loại mới là nhóm mở sẵn). Đổi kiểu treo trên cùng 1 tab thì phải xếp lại cây trước (thu nhóm cũ, mở nhóm mới).
  - Cách sửa: `treo/ban_do.py PID` (app gọi trong bước chuẩn bị BOT 800, trước mua đồ): nhóm Sự kiện mở (thấy chữ
    "Sự kiện 2") thì bấm "−" của nhóm; nhóm Đấu loại thu (mẫu `dl_0`) thì bấm "+"; cuộn cuối; khớp mẫu `b6` thì chọn
    Đấu loại 2, XÁC NHẬN. Rồi phòng có máy Cực khó / máy thừa thì đá ra, thêm 1 máy (mặc định Thường). Thử thật 15/12
    06:13 trên 2 tab: đúng; mở lại bảng thì Đấu loại 2 nằm đúng chỗ macro bấm. `ban_do.py debug ANH.png` để xem ảnh.
- **Đấu loại 2** (tên trong game `Tournament02`): nhóm Đấu loại, sau khi cuộn xuống cuối dòng ở (398, 384); dấu "+"
  của nhóm ở (340, 413) (mẫu `dl_0`, ngưỡng chặt 4).
- **Sự kiện 2**: nhóm "Sự kiện (5)". Tìm bằng mặt nạ chữ sáng (R > 200, G > 170) trong vùng (325–630, 205–510), so
  mẫu `bot2000/mau_sukien2.png` (dòng đang chọn) / `mau_sukien2_b.png` (chưa chọn), ngưỡng 0,9; Sự kiện 1/3 giống
  ~0,77. Chữ nhóm: `mau_nhom_sukien.png`.

## Phòng chờ

Bố cục (ảnh tool chụp 15/12/2026): 8 ô người (2 hàng × 4) bên trái, ô đầu hàng trên là mình (TRƯỞNG PHÒNG), ô đầu
hàng dưới là máy. THÔNG TIN (394, 104). Bên phải: chọn nhân vật (lưới ảnh, x 490–770, y 145–285), CHỌN ĐỘI 8 màu
(y ~330), khung BẢN ĐỒ (tên map ~(707, 386)), CHỌN BẢN ĐỒ (706, 484), **BẮT ĐẦU (608, 555)**, ô TỰ ĐỘNG (732, 567).
Khung chat dưới trái, ô nhập "Nhập tin nhắn rồi bấm Enter…" ~(265, 565).

- Nhận ra: nút BẮT ĐẦU cam, `in_room()` trong `macro.py` (đo ở toạ độ 1200×932).
- **F5 = BẮT ĐẦU.** Game thỉnh thoảng bỏ qua F5: 1,5 s chưa rời phòng thì bấm lại. Game rời phòng ~0,1 s sau F5.
- Sau trận thắng / thua (không bấm THOÁT RA) game hiện bảng kết quả rồi "Tự về phòng chờ sau 1 giây": về lại phòng cũ,
  máy, level và map vẫn còn.
- **Không bấm (717, 609) ở phòng chờ**: chỗ đó là nút Tin nhắn.
- **Chọn nhân vật** (đo 17/12/2026, game 2.9.9, cửa sổ 1200 thu về 800): băng rôn trên lưới = nhân vật đang chọn (rê chuột
  lên ô thì băng rôn xem trước ô đó); lưới 4 × 3 ô thấy được, tâm x 521 / 593 / 665 / 737, y 169 / 216 / 263; cuộn (779, 153) /
  (779, 274), phải rê chuột lên nút rồi mới bấm. Tool kiểm + chọn trước mỗi trận: `train/dieu_khien/nhan_vat.py`. Chi tiết, mẫu,
  nhân vật từng nick: [CHARACTERS.md](CHARACTERS.md).
- **Phòng Đại chiến + mời ở cửa sổ 1200×932 (thử thật 15/12/2026, HLM36 chủ phòng, BLUEE mời):** `tim.tao_phong_dc` → `phong.moi` →
  `tim.bat_tu_dong` → `Tab.ve_sanh` chạy đúng 2 lần liền (tạo phòng ~2 s, mời + vào phòng ~2,4 s, ve_sanh ~1,8 s). Điểm mẫu thật
  (ảnh 1200 thu về 800): `co_tao_phong` 0,95 (ngưỡng 0,8), thẻ ĐẠI CHIẾN 0,99 (0,85), `co_moi_phu` 0,96 (0,8), `co_sanh` 0,71
  (0,6), `menu_moi` 0,86 (0,8). **Hỏng ở 1200, đã cắt mẫu riêng `__1200.png` (cửa sổ 800 vẫn dùng mẫu cũ):** `co_moi_chu` 0,42 <
  0,85 (mẫu cũ `bang_moi_chu` dính số phòng "(R33", phòng R306 thì lệch; mẫu mới `cap/mau/bang_moi_chu__1200.png` = chữ "mời bạn
  vào phòng", 1,00) và `ten_ban` 0,71 < 0,8 (`train/mau/ten_ban_bluee|hlm36__1200.png`, 1,00); `menu_moi__1200.png` (1,00).
  `phong.LON` bật thì `co_moi_chu` / `ten_ban` / `menu_moi` dùng mẫu 1200 với ngưỡng gốc; `tim.py` nạp `ten_ban_<nick>__1200`.
  Ô TỰ ĐỘNG (`tu_dong_bat`, vùng 727–742 × 562–575): chưa tick 0,000, đã tick 0,154 (ngưỡng 0,08); game nhớ ô đã tick.
  Lời mời hiện ở nick khách là bảng THÔNG BÁO "'xHyo' mời bạn vào phòng (R306 · Phòng của Lucy). Bạn có đồng ý không?" (ĐỒNG Ý (340, 427)).
  Chưa đo ở 1200 (không dùng khi tập): bảng CHỌN BẢN ĐỒ, KIỂU NHIỆM VỤ, lọc Đấu quái, ô Lucy (vẫn dùng `phong.ng()` hạ ngưỡng 0,10).

## Trong trận: thoát

- Nhận ra trong trận: nút THOÁT RA xanh, `in_match()` trong `macro.py`.
- THOÁT RA (717, 609). Đã thắng thì ra sảnh luôn. Trận chưa xong thì game hỏi "Bạn có chắc muốn thoát khỏi trận
  đấu?": ĐỒNG Ý (340, 427), nhận bảng bằng mẫu `dy_0` ở (270, 241).
- Thoát xong là ra **sảnh**, không phải phòng chờ: phải tạo phòng lại. Thoát ngay khi thấy THẮNG nhanh hơn chờ bảng
  kết quả ~10 s.
- Bảng hỏi còn khớp mẫu lúc đang mờ dần: bấm xong thì 1,5 s không bấm lại, kẻo cú bấm rơi xuống danh sách phòng ở sảnh.

## Bảng bật lên

- **NHẬN KỸ NĂNG** (quà, chọn 1 trong 3 lá), hay hiện ở sảnh sau trận: tiêu đề (395, 296) mẫu `qua_0` (ngưỡng 30), bấm
  lá đầu (271, 411), 0,6 s sau XÁC NHẬN (397, 483).

## Game nuốt cú bấm

Thỉnh thoảng game đứng hình vài giây (chờ máy chủ), cú bấm bị mất. Sau 1,5 s mà màn của cú bấm trước vẫn còn thì bấm
lại. Lệnh `1lan` của dylib nằm chờ tới khi game chạy lại, không mất.

## Phòng chờ Đại chiến: màu đội, khoá ô trống (đo 20/12/2026, 3.0.1, toạ độ 800)
- **CHỌN ĐỘI:** 8 ô màu ở y 331, x = 505 + 36 × k: 0 đỏ, 1 vàng, 2 cam, 3 lá, 4 ngọc, 5 lam, 6 tím, 7 hồng; ô đang chọn có dấu tick. Bấm trái là đổi ngay (~0,1 s), chọn trước khi SẴN SÀNG.
  Bộ nhớ: json phòng 0x7bca58 `players[].team`: đỏ 1, vàng 2, **lam 0** (màu khác chưa đo). Chủ phòng giữ màu giữa các phòng, khách vào phòng mới thường bị đổi màu.
- **Ô TỰ ĐỘNG (cạnh nút BẮT ĐẦU / SẴN SÀNG):** bật thì nick vào phòng là sẵn sàng ngay, và **sẵn sàng rồi thì không đổi được màu đội** (20/12 10:55–11:45: 507 vòng sai màu đều có nick tự sẵn sàng [SUY RA từ số đo, chưa chụp ô]). Tỉ lệ ra boss không đổi.
- **Khoá ô trống (chủ phòng):** bấm TRÁI ô trống = "Khoá ô", bấm lại = "Mở ô"; chuột phải = thêm máy (khác phòng Đấu trường: ở đó bấm trái là thêm máy). Tâm ô x = 75 / 181 / 287 / 393, y 175 (ô 0–3) và 318 (ô 4–7).
  Bộ nhớ: `room.closed` = mặt nạ bit các ô khoá (khoá ô 3–7 = 248), `room.cap` = số chỗ còn lại.
- **Màn chọn kênh** (màn 1): mũi tên (285, 112) / (517, 112) đổi trò chơi Boom / Hidden Catch; bấm lạc chỗ nút TẠO PHÒNG lúc đang ở màn này là sang Hidden Catch, bấm (517, 112) để về rồi chọn Kênh 6 (676, 442). Kênh Tự do: "Ai cũng có thể vào".
- Trận thường thoát sau khi đã bắt đầu: nick còn lại cuối cùng được xử THẮNG (hộp 10), ~9 s sau game tự đưa về phòng. "Trận dưới 30 giây có người bỏ: không tính thưởng."
