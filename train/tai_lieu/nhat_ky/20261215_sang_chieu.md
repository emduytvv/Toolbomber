# Quá trình làm tool Dark Hero – sáng 15/12/2026 (dừng ~12:00, chiều làm tiếp)

> Ghi chú đổi tên (15/12 tối): thư mục `darkhero` nay là `train`, `dh.py` nay là `chay.py`, file này trước là `qua_trinh/20261215_sang.md`; các file code nằm trong `chung/ nhan_dien/ nao/ dieu_khien/ cong_cu/`: xem `train/GHI_CHU.md`. Tên file `*.bak_*` nhắc dưới đây đã xoá (git giữ bản cũ).

Đọc kèm: [../GHI_CHU.md](../GHI_CHU.md) (cách chạy, nhận diện), [../../DARK_HERO.md](../../DARK_HERO.md) (Dark Hero là gì,
thưởng), phân tích từng trận: [../phan_tich/bluee.md](../phan_tich/bluee.md), [../phan_tich/hlm36.md](../phan_tich/hlm36.md).

## Đã làm theo thứ tự

1. Phân tích 2 video iPad người dùng quay (Downloads): Dark Hero chết sau **4–5 lần trúng** (bị nhốt bóng), tia nước dài
   cả hàng, khiên trứng trắng; thưởng ~14–29k vàng trận + túi vàng (~100k theo người dùng) + chìa khoá vào map Bonus
   (+17,7k, giới hạn lượt / ngày). Người dùng: không cần quan tâm giới hạn lượt.
2. Đồ (bộ "darkhero", `treo/xep_do.py`, `treo/mua_do.py`): 1 Radar, 2 Khiên Plus, 3 Khiên, **4 Kim thường** (Kim Plus
   không dùng được trong trận – game báo "Chưa dùng được"), 5 Đinh, 6 Bóng điều khiển, 7 Khiên đội, 8 Nhân sâm (tạm
   không dùng: chỉ ~10 s). Khiên tự động + tự động đôi ở ô góc (HLM36 ô góc bị khoá). HLM36 mua 999 mỗi món (người dùng).
   Kim đổi tay 11:5x cho cả 2 nick (kéo từ túi trang 2 vào ô 4); mẫu mới `treo/mau/tui/kim.png`, `treo/mau/do/kim__so.png`.
3. Tìm Dark Hero: 2 nick chung **phòng Đại chiến** (không chọn map), không gặp thì THOÁT RA → tạo phòng → mời → F5.
   Gặp Dark Hero sau 6 lần F5 (~1,5 phút). Trận Dark Hero đầu (11:23, bản đầu): cả 2 gục ~47 s.
   Người dùng: **chỉ mời, bỏ kiểu tìm số phòng**; nick khách phải SẴN SÀNG → nay tick ô TỰ ĐỘNG (732, 567) 1 lần.
   Super Fighter (biến thể) cũng ở lại né + ghi.
4. **Tập né với máy** (người dùng: tập với máy trước rồi mới vào Dark Hero): phòng Đấu trường 952, map **Thuyền chiến 15**,
   2 nick + 4 máy Siêu khó (Zom Kang, Go Ril, Kong Kong, Ghost). Chủ phòng hiện là **HLM36** (BLUEE bị game đẩy ra vì chủ
   phòng không bắt đầu lâu → quyền chuyển cho HLM36). Lệnh: `dh.py tap 63626 17848 --mot` (1 trận: mời BLUEE vào, tick
   TỰ ĐỘNG, F5, né; hết trận BLUEE ra sảnh để chủ ở lại một mình không bị đẩy).
5. Nhịp người dùng chốt: **mỗi trận → 2 agent phân tích (mỗi agent 1 nick, chỉ đọc) → mình sửa code → chơi trận tiếp**.
6. BLUEE đội **Mũ Bóng Chày đỏ** (người dùng chọn) → tool nhận vị trí theo mũ khi mất mũi tên (`toi_o_mu`). HLM36 CHƯA đội.

## Thời gian sống (tập với 4 máy Siêu khó)

| Trận | BLUEE | HLM36 | Ghi chú |
|---|---|---|---|
| 11:33 | ~57 s | chết 2,7 s | tool chưa né 3,3 s đầu |
| 11:40 | sống hết 129 s? | đứng góc (12,12) cả trận | HLM36 "đứng yên" = góc an toàn |
| 11:44 / 11:46 | ~40 / ~83 s | – / ~60 s | chết vì vùng mù hàng 0–1 |
| 11:49 | ~55 s | – | đứng im 12 s ở hàng 1 |
| 11:55 (trận 3) | ~87 s (lâu nhất) | ~26 s | BLUEE: "học chặn" tự nhốt; HLM36: cánh xanh bị coi là nước → đứng yên |

## Các lỗi đã sửa (theo phân tích agent)

- Radar: bấm lúc đếm ngược không ăn → bấm 3,3 s; bấm lặp liên tục (lỗi logic) → 1 lần + 30 s / lần; nhận làn radar bằng
  so với ảnh nền (mọi map), OR 3 khung chống nhấp nháy.
- Đầu trận màn tối (Đấu trường): rời phòng chờ = vào trận; chưa từng thấy trận thì không coi là hết trận.
- Né từ giây 0 (trước chỉ chụp nền 3,3 s đầu). Kim: 4 khung bị nhốt liền, sau 2,5 s; không khiên khi đang bị nhốt.
- Quái giọt nước xanh (map Dark Hero) / bóng skin: lọc theo G (bóng thật G ~200).
- **Vùng mù hàng 0–1** (thanh trên che mũi tên): dò mũi tên từ y 30; mất mũi tên ở trên hàng 2,6 → đoán (cột cũ, hàng 1,5),
  không căn hàng; bước mù xuống nếu chưa từng thấy; **cấm đi vào hàng 0–1**; mũ đỏ.
- Vật cản map lạ: đoán theo màu SAI (Thuyền chiến có 2 loại sàn) → **học khi đi**: giữ hướng 0,4 s mà tiến < 0,2 ô → chặn.
- Đồng hồ nổ bị đặt lại (bóng nhấp nháy): khớp ±1 ô giữ lúc thấy đầu, bóng khuất giữ 0,5 s.
- Tia nước đứt khúc thành "bóng": dilate 7×7, khối ≤ 52 px = bóng, sát nước = nước.
- `ke_dich` (máy = tên chữ đỏ): màu R>150 G<110 (sàn gỗ G~136), gộp tên 2 chữ, gộp cùng cột, bỏ trong 1 ô quanh mình.
- Chủ động né (người dùng): giữ ≥ 3 ô với máy; không có ô an toàn → chạy tới ô nổ muộn nhất; giữ đích cũ chống lật đường;
  còn ≤ 2 khiên chỉ bật khi không có đường.

## Chưa làm / việc chiều

- Cả 2 nick ĐÃ đội mũ đỏ (người dùng, ~12:05) → tool tự nhận (`co_mu`, log "nhận ra mũ đỏ của mình"); kiểm ở trận 4.
- Ổ hộp lúc xuất hiện (4 phía bị chặn, đứng yên cả trận): đề xuất đặt bóng + khiên để phá – **cần hỏi người dùng** (tốn khiên).
- Phần ĐÁNH Dark Hero (Đinh / Bóng điều khiển khi nó thẳng hàng, không bật khiên trứng) – chưa làm, né ổn trước.
- Tối ưu vòng tìm Dark Hero (`dh.py cap`): đã có nhận boss theo dòng 3 bảng người chơi, F5 kiểm TỰ ĐỘNG; chưa chạy lại.
- Nhận Dark Hero (vị trí) trên map DH: `ke_dich` chữ đỏ – chưa thử lại trên map DH.

## Trạng thái máy lúc dừng

- Tab game: BLUEE PID 17848 (MxD, ở sảnh), HLM36 PID 63626 (xHyo, chủ phòng Đấu trường 952 + 4 máy, Thuyền chiến 15).
  PID đổi nếu mở lại game → sửa `TEN_PID` trong `dh.py` (cuối file).
- Không còn tiến trình `dh.py` chạy. Bản lưu code: `dh.py.bak_20261215_*` (mới nhất `_mu`).
- Mẫu mời: `mau/ten_ban_hlm36.png` (xHyo trong TIN NHẮN của BLUEE), `mau/ten_ban_bluee.png` (MxD trong TIN NHẮN của HLM36).

## Sửa sau trận 3 (11:55) – CHƯA chạy thử trận nào (bản `dh.py` mới nhất, lưu cũ `dh.py.bak_20261215_pt6`)

Theo phân tích 2 agent (`phan_tich/*.md` mục 11:55 / 11:57):
- Cánh xanh của xHyo (±42 px quanh chân) bị nối thành "tia nước" → ô mình luôn "có nước" → đứng yên: xoá mặt nạ xanh vùng
  quanh mình trừ khi là khối đặc (bóng thật dưới chân, ≥ 700 px). Kiểm 5/6 ảnh: ô mình hết dính nước.
- Kim: dùng `bong_bong_xy` theo vị trí đang biết (không dò lại mũi tên), ngưỡng 0,30 (thường 0,13–0,19, nhốt 0,41),
  2 khung liền là bấm (máy chạm vỡ ~0,5 s sau khi nhốt).
- Radar: gom ảnh nền ngay khi vào trận (trước khi tìm mũi tên); chỉ bấm Radar lần 1 khi có ≥ 5 khung nền.
- Chết: mất dấu > 3 s → ghi `{"chet": true}`, ngừng bước mù.
- Vùng mù = hàng 0 VÀ 1 (thanh trên che mũi tên): cấm đi vào hàng 0–1; mất mũi tên → đoán (cột cũ, hàng 1,5); mũ đỏ.
- "Học chặn": không học trong 3,5 s đầu; 2 lần không tiến mới chặn; quên sau 3 s; không có đường thì tìm lại bỏ qua ô học.
- Lọc bóng: bỏ khối cao hơn rộng × 1,3 (bình thuốc) và khối có > 3 % điểm tối nếu nhỏ (đồ vật có mắt); bóng mới phải
  thấy 2 khung liền.
- `ke_dich`: bỏ "máy" trong 1 ô quanh mình (đồ đỏ của chính mình), gộp cùng cột.

### Việc đầu tiên chiều nay
1. Kiểm 2 tab còn đúng PID (17848 BLUEE ở sảnh, 63626 HLM36 chủ phòng 952 + 4 máy). Nếu HLM36 bị đẩy khỏi phòng: dựng
   lại phòng Đấu trường tay (map Thuyền chiến 15, 4 máy Siêu khó: thêm máy ô (75|181|287|395, 318), LEVEL lên 2 lần
   (x+32, 307)).
2. Bật 2 agent phân tích (mỗi agent 1 nick, chỉ đọc, ghi `phan_tich/<nick>.md`) – brief như sáng (xem lịch sử).
3. Chạy `cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/train/chay.py tap 63626 17848 --mot` (nền), chờ
   "bluee ra sảnh" trong log → đọc phân tích → sửa → chạy lại. Mỗi trận một vòng (người dùng chốt).
4. Còn hỏi người dùng: ổ hộp lúc xuất hiện → đặt bóng + khiên để phá? (tốn khiên).
5. Né ổn (sống hết trận đều) → quay lại tìm Dark Hero (`dh.py cap`, phòng Đại chiến) + làm phần ĐÁNH.

## Người dùng dặn thêm lúc dừng (~12:10)

- **Đã tháo hết trang phục**, 2 nick chỉ còn **mũ đỏ** + nhân vật cơ bản → hết cánh xanh / hào quang (lỗi "cánh xanh = tia
  nước" có lẽ hết, nhưng vẫn giữ phần xoá vùng quanh mình). Mẫu nhận mũ / màu cần kiểm lại ở trận đầu chiều.
- **Bị chặn 4 phía thì đẩy được thùng** (đi vào thùng là đẩy) → "học chặn" phải phân biệt thùng đẩy được với tường:
  giữ hướng lâu hơn với ô thùng trước khi coi là chặn; ổ hộp lúc xuất hiện → thử đẩy trước (không cần đặt bóng).
- **Mục tiêu lâu dài: không chỉ Dark Hero mà đánh cả NGƯỜI (đấu PvP)**. Thiết kế tool theo hướng chung: nhìn bàn (tường,
  hộp, thùng đẩy, bóng, tia, đồ rơi, người / máy) → mô hình nguy hiểm → chọn việc: né / đánh / nhặt đồ; học theo từng map.
  Tập với máy là bước 1; sau đó thêm phần ĐÁNH (đặt bóng chặn đường, Đinh, Bóng điều khiển) rồi mới thử với người.
- **Lộ trình người dùng chốt: tập từng kỹ năng một** – (1) NÉ (đang làm, xong khi sống hết trận đều với 4 máy Siêu khó)
  → (2) NHẶT ĐỒ (đồ rơi từ hộp vỡ: tăng bóng / sức nước / tốc độ…) → (3) GÂY DAME (đặt bóng nhốt đối thủ, Đinh, Bóng
  điều khiển) → … Mỗi kỹ năng tập xong mới sang kỹ năng sau.

## Kế hoạch chiều (người dùng chọn cả 4, làm TRƯỚC khi tập né tiếp)

1. **Đo cơ chế game** (thay số đoán): tốc độ đi 1 ô (`BUOC` đang đoán 0,24 s), tầm nước theo nhân vật / sau nhặt đồ,
   thời gian nổ dây chuyền, tia nước còn bao lâu (`NUOC_LAU` 0,7), độ trễ chụp màn → bấm phím, thùng đẩy được.
2. **Tách code thành phần** (`dh.py` đang là đống vá): nhìn (mũi tên / mũ, bóng, tia, radar, máy, vật cản) – nguy hiểm
   (Ban, giờ nổ) – chọn việc (né; sau thêm nhặt đồ, dame, đánh người) – điều khiển (phím, đi theo đường, học chặn) –
   ghi hình. Giữ lệnh chạy cũ (`dh.py tap|cap|debug`).
3. **Bộ ảnh kiểm tra**: lấy ảnh từ `ghi/` các trận đã chạy, đánh dấu đáp án (vị trí mình, ô bóng, ô nước, làn radar,
   máy); lệnh chạy kiểm vài giây sau mỗi lần sửa để không làm hỏng cái cũ (vd lỗi "cánh xanh = nước" sinh ra từ sửa
   "nối khúc tia nước").
4. **Chấm điểm tự động** mỗi trận (từ `quyet_dinh.txt` + log): sống bao lâu, chết vì gì, khiên / Kim / Radar dùng,
   thời gian đứng yên / `duong=null`, số lần học chặn; bảng tiến bộ theo bản code.
Sau đó mới quay lại vòng tập né (mỗi trận → 2 agent phân tích → sửa).
Về sau: dữ liệu ảnh ghi được dùng để huấn luyện bộ nhận diện ô (tường / hộp / bóng / người) thay dò màu.

## Chiều 15/12 – người dùng dặn thêm (khi đang làm việc 2–4)

- **Đứng lệch nửa ô thì không dính dame**: thò nửa chân vào ô bom nổ vẫn không sao; người chơi giỏi hay đứng / đi lệch
  1/2, 1/4 ô. → Việc 1 (đo cơ chế) phải TEST: lệch bao nhiêu (theo vị trí chân / tâm nhân vật, ngang và dọc) thì tia nước
  không trúng; ô "của mình" khi tính dame là ô nào (tâm? phần lớn thân?). Kết quả dùng cho né sát nút (không phải chạy hẳn
  sang ô khác) và về sau đánh người.

## Chiều 15/12 – đã làm (việc 2, 3, 4 xong; việc 1 xong phần đo từ ảnh)

- **Tách code**: hang_so / nhin_ban / nguy_hiem / nao (thuần, `NaoNe.buoc`) / tran / tim / dh (lệnh cũ giữ nguyên).
  Kiểm: `dh.py debug` bản cũ và mới giống hệt trên 67 ảnh. Bản lưu: `dh.py.bak_20261215_tach`, `nhin_ban.py.bak_20261215_moc`.
- **Bộ ảnh kiểm tra** `kiem_tra/` (20 ảnh, đáp án ghi tay `nhan.json`, `kiem.py`, mốc `moc.json`) + `kiem_thoi_gian.py`
  (không cần đáp án). Mốc trước → sau sửa nhìn:
  bóng 38%/50% → 98%/96% (chính xác / đủ); nước 53%/98% → 99%/99%; mình 90% → 100%; mũ 95% → 100%; máy 41%/25% → 46%/25%.
  Trên ~10.000 ảnh: 1.559 vệt bóng, 0 vệt > 3,5 s, 96% thành nước.
- Lỗi nhìn tìm ra: tia nước lấn ô bên (nở 7x7) → hết; bóng sát tia nước bị nuốt → xét từng ô; mảnh tia / bình thuốc /
  "quái xanh có mắt" bị coi là bóng → thực ra là ĐỒ RƠI; mũ đỏ bắt nhầm nick bạn (cả 2 đội mũ) → chỉ nhận mũ gần chỗ cũ;
  đồng hồ cam bị coi là máy → bỏ vùng đồng hồ. Máy (tên đỏ bán trong suốt): CHƯA giải được (thử màu, so mẫu đều hỏng).
- **Chấm điểm** `cham_diem.py` → `BANG_DIEM.md` (sống, chết vì, kẹt, đứng, nguy, mù, khiên/Kim/Radar/chặn, theo bản code).
  `phat_lai.py`: chạy não trên ảnh ghi. So 22 trận: kẹt 0,92 → 0,57 s, nguy 0,83 → 0,45 s, khiên 0,64 → 1,09 / trận.
- **Đo cơ chế** (`do_co_che.py`, ghi ở ../CO_CHE.md): nổ ~3,0 s; tia ~0,5 s; tầm 1–4 ô (có vụ tới 12 – máy nhặt nước);
  đi ~0,5 s/ô → `BUOC` 0,24 → 0,5. Bản code mới: `PHIEN_BAN = "nhin2"` (chưa chạy trận thật).
- Người dùng dặn: đứng lệch nửa ô không dính dame (cần đo trong game); thùng rơi 3 món farm (giày, bom, nước) + đồ bất
  lợi + Kim… (ghi ở CO_CHE.md).
- Còn: đo trong game (tốc độ chính xác, lệch nửa ô, thùng đẩy, độ trễ); nhận máy; chạy trận thật bản nhin2.

## Chuyển máy (15/12 tối)

- Người dùng đổi sang máy Mac khác: KHÔNG dùng GitHub; 1 file `~/Desktop/BomberTool_chuyen_may.zip` (BomberTool +
  SacNuocAutoClick + ảnh ghi + `treo/tai_khoan.json`, trừ .venv và bot2000/log) gửi qua drive. `.git` cục bộ có commit đầu.
  Trí nhớ Claude chép vào `claude_nho/`. Hướng dẫn máy mới + train tiếp: `../../CHUYEN_MAY.md`.

## Máy mới: cửa sổ 1200×932 (15/12 tối)

- Máy mới màn lớn (5K + 1080p), người dùng chọn mặc định **1200x900** → cửa sổ 1200×932. Mọi toạ độ / ngưỡng / mẫu của
  tool mới đo ở 800×632. `window.txt`: 0 = 800x600, 1 = 1200x900, 5 = tự động (sửa trong ../../GAME.md).
- Game phóng ×1,5 **mượt (nội suy)**, không nhân điểm ảnh → không lấy lại được ảnh 800 gốc.
- Sửa `cap/phong.py` (bản cũ: `git show HEAD:cap/phong.py`): `ve_800` thu 1200×932 về 800×632 (INTER_AREA, thanh tiêu đề
  32 px) rồi làm nét (`addWeighted(b, 1,6, Gauss σ1, −0,6)`); `chup()` đặt `self.lon`; `bam()` đổi x×1,5,
  y = 32 + (y−32)×1,5. Mọi tool qua `phong.Tab` (darkhero, cặp) chạy cả 2 cỡ; não, ngưỡng, mẫu giữ nguyên.
- Kiểm `kiem.py` (20 ảnh, giả lập 800 → ×1,5 → `ve_800`), đúng/thừa/sót: toi, mu, nhot, nuoc = mốc; bóng 53/1/1 (mốc
  52/1/2); máy 20/22/45 (mốc 16/19/49). Không làm nét thì bóng 47/1/7 (luật `BONG_R` ≤ 114 sát mép, bóng thật 108–114,2).
- Chụp thật ở 1200 (không bấm): màn chọn kênh 0,98; nút TẠO PHÒNG 0,70 (ngưỡng 0,6); ô TỰ ĐỘNG vẫn nhận (0,20 / 0,00).
  `man_hinh` miếng `b0` lệch 14,2 (ngưỡng < 10) → sảnh bị nhận "la": darkhero không sao, hỏng `treo/man_hinh.ve_man_quen`.
- **Chưa kiểm ở 1200** (chỉ kiểm được khi chạy): mẫu chữ mời qua TIN NHẮN (`mau/ten_ban_*.png`, `cap/mau/menu_moi`,
  `bang_moi_*`), nhận tên Dark Hero và các mẫu khác.
- **Chưa sửa, vẫn chỉ chạy 800×632** (người dùng: để sau): BOT 800, BOT 2000, phần riêng của Cặp, `treo/` (dang_nhap,
  ban_do, mua_do, xep_do, man_hinh.ve_man_quen), bot2000, phần BOT 800 trong `~/SacNuocAutoClick/macro.py`.
- Việc tiếp: game đang chạy (PID 818) mở ngoài tool, không có dylib → cần người dùng đồng ý mở 2 tab bằng
  `~/BomberTool/dylib/mo_game.sh`, rồi chạy trận thật bản nhin2 ở 1200 và kiểm các mẫu chữ mời.

## Bản nhin3 (15/12 chiều, sửa theo phân tích trận nhin2 15:02) – CHƯA chạy trận thật

Game tắt giữa chừng (coordinator báo): chỉ sửa code + kiểm, KHÔNG đánh trận. `PHIEN_BAN = "nhin3"`.
Đã làm (nao.py / nguy_hiem.py / nhin_ban.py / tran.py / hang_so.py):
- a) Kim: bỏ `kim_con`, chỉ cách nhau 1,5 s (nao.py, nhánh `nhot >= 2`).
- b) Lỗi `elif`: đoán hàng 1,5 chỉ khi KHÔNG thấy mũi tên / mũ (`p is None`), ngưỡng 2,4.
- c) Nước: `keo_dai_tia` (nhin_ban.py) kéo dài đầu tia bị mũ / người / máy che hoặc sát mép; nước nhớ `NUOC_LAU` = 0,6 s sau lần thấy cuối (`nuoc_nho`); BFS cấm cả ô nước nhớ + ô đầu tia. Nước KHÔNG trừ ô bóng bị loại (xem d); ô vẫn là bóng thì vẫn không tính nước (giữ mốc kiem).
- d) Bóng giả: ô trông như bóng nằm TRONG dãy tia thẳng (kẹp 2 bên hoặc ≥ 2 ô liền một bên, khối ≥ 3 ô) và < 450 điểm xanh (`BONG_DAC`; bóng thật 514–795) thì là nước. `Ban.cap_nhat` viết lại: chỉ thừa hưởng t0 từ ô cũ VỪA MẤT so với khung trước (hết chuỗi); bóng thấy liên tục ≥ 1 s mà khuất thì giữ tới t0 + NO_SAU + 0,15.
- e) Map Thuyền chiến 15: 4 trụ đá `TUONG_THUYEN` chắn tia + không đi vào; `tam` 5 rồi tự chỉnh theo tia đo được (max 30 s gần nhất, 5–12, `tam_dong`); ô `chan` học 2 lần → `chan_vinh` (nhớ cả trận, bỏ khi nước phủ ô); Radar `te` = max(lúc thấy làn + 1,5, t + 0,5) (đếm ngược, không gây khiên). BỎ: thùng cột 0 cố định (ảnh 0086.95: thùng cột 0 vỡ, rơi đồ → không cố định).
- f) Căn hàng: hysteresis (thôi khi vượt tâm / |lệch| < 0,12, không căn lại trong 0,5 s), không căn về phía ô có nước / te < 1,5 s, ô đứng đổi khi vượt mép > 0,12 ô (`toi_cu`). `BUOC` 0,5 → 0,2, thêm `PHAN_HOI` 0,1 (số đo: CO_CHE.md).
- g) tran.py: khung nguy hiểm (bóng ≥ 3, te < 1,5 s, bấm khiên / Kim; cờ `Viec.png`) ghi PNG (nén 1), còn lại jpg q75. `phat_lai.py`, `cham_diem.py` đọc cả png.
Kiểm: `kiem_tra/kiem.py` thêm 8 ca 15:02 (`150204_*`, 28 ảnh), mốc mới = hành vi nhin2 (BONG_DAC=0) trên 28 ảnh; sau sửa = mốc ở mọi dòng (toi 27/1/0, mu 28/0/0, nhot 24/0/0, bong 87/1/2, nuoc 165/2/1, dich 16/19/49). Ca 0083.34 `toi` thất bại đã biết (mũi tên nhấp nhô 1,95 → int = 1; nao.py có hysteresis). Ảnh jpg KHÔNG tái hiện bóng giả nên bộ kiểm chưa chứng minh được d: cần PNG trận thật. `phat_lai` không kiểm được dao động (ảnh tĩnh, phím không tác động).
Việc tiếp: chạy trận thật nhin3 (cần mở lại game bằng `dylib/mo_game.sh`, cập nhật `TEN_PID` trong dh.py), `cham_diem.py`, so nhin2 (HLM36 63,5 / 122 s; BLUEE 83,9 / 161 s). Cân nhắc: nhận hộp / thùng map Thuyền chiến 15 (mẫu hop_* hiện của Dark Hero).

PID game mở lại 18:33 (game cũ bị tắt, không rõ lý do; không có crash report mới): HLM36 = 58407 (chủ phòng), BLUEE = 58534. Cả 2 đã ở sảnh Kênh 6 (cửa sổ 1200×932). `TEN_PID` trong dh.py đã đổi sang 2 PID này.

### Trận thật nhin3 (15/12 18:34, ghi `du_lieu/ghi/20261215_183418_{hlm36,bluee}_tap_boss`)
- HLM36 64,9 điểm, sống 85,4 / 120,5 s (nhin2: 63,5 / 122 s / 171 s); BLUEE 83,2, sống 110,0 / 120,6 s (nhin2: 83,9 / 161 / 171 s). Điểm ngang, thời gian sống tuyệt đối NGẮN hơn. Cả 2 chết vì nhốt (HLM36 nhốt 81,99 s ở (1,2) bb ~0,4–0,5 tới 88 s; BLUEE nhốt 106,5 s ở (7,2–3) tới 113 s); Kim bấm 3 lần liền cuối trận mà bọt vẫn còn = hết Kim (bỏ giới hạn không cứu được khi hết thật; ô 4 hiện bao nhiêu thì chưa đọc).
- Khiên đầu trận dùng SỚM (HLM36 14,2 s; BLUEE 17,2 / 22,5 / 26,2 s): bot đứng hốc góc dưới-phải (12,11) đẩy vào (11,11) là thùng chưa biết → `chan` 12,6 s, 13,9 s, `chan_vinh` (11,11) 24,9 s. Nguyên nhân gốc vẫn là map Thuyền chiến 15 chưa nhận thùng (hop): việc ưu tiên tiếp theo.
- Số khung PNG: HLM36 391 (jpg 258), BLUEE 467 (jpg 180); thư mục 236 MB / 269 MB. `chan_vinh`: HLM36 1, BLUEE 2 (không thấy chặn nhầm rõ). `ket` (trong vùng nổ mà không có đường) tăng: HLM36 5,9 s / BLUEE 3,6 s (nhin2: 1,8 / 2,6) – nghi do `tam_dong` + nước nhớ 0,6 s; `duong None` 96 / 52 khung; chưa kiểm riêng tam_dong (không log `tam`) → thêm log `tam` ở bản sau.
