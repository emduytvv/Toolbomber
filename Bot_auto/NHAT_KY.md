# Bot_auto · Nhật ký

Lịch sử theo mốc, số liệu và sự cố cũ. **Trạng thái hiện tại xem [TIEN_DO.md](TIEN_DO.md)**; file này chỉ tra khi cần. Mốc mới thêm vào mục đầu.

## Mốc mới (mới nhất ở trên)
- **19/12 09:07–09:21** Săn boss lô 3 (bản `0f53171b189a`): **hạ 9 / 10** (Super Fighter 8 / 8, Dark Hero 1 / 2; thua 1 do mạng giật). Vàng BLUEE +242.512, xyztt +51.640
  trong 834 s (~1,05 triệu / giờ cho BLUEE). 191 vòng tìm liền không hỏng. Hết lượt map thưởng thì vào vẫn mất 85 s mà 0 vàng.
- **19/12 08:22–08:30** Săn boss lô 2 (bản `dfe8a264bda5`): **hạ 5 / 5**, BLUEE nhốt 1 (pet cứu), xyztt 0. Vàng BLUEE +188.117, xyztt +42.290. 110 vòng tìm liền không hỏng.
  9 / 20 lần boss bị nhốt là do bóng / chiêu của chính nó. Hết 5 lượt map thưởng trong ngày.
- **19/12 10:13–10:19** Não chuyên nghiệp, lô 2 trận đầu có nối theo kế hoạch + món (bản `ea873f5c`): mình 0 dính (2 Khiên tự động còn nguyên cả 2 trận), đòn nối 29 và 26, 5 máy chết đều do chạm,
  nhưng 9 lần hết đường. Trận 1 có 1 NGƯỜI THẬT (mimimi171) vào phòng công khai. Lô đóng băng trước đó (4 trận, `168c5633`): mình dính 0 / 0 / 0 / 1, máy dính có bom mình tb 11,25.
- **19/12 07:02–07:53** Não chuyên nghiệp bước 1 (`nao_pro/`, HLM36, Thuyền Chiến 15, 4 máy Cực khó): 8 trận, sửa code giữa các lô 2 trận. Mình dính 1, 1, 1, 0, 0, 0, 1, 0;
  máy dính có phần bom mình 10, 17, 21, 17, 15, 9, 5, 5 (não né: 0,9 / trận, 10 trận); máy chết 4 (trận 3: 1, trận 4: 3); cả 8 trận hoà. Chi tiết: cuối
  [nao_chuyen_nghiep.md](tai_lieu/thiet_ke/nao_chuyen_nghiep.md).
- **19/12 ~07:25** **Lỗi BÁO THIẾU trong `nao/nguy.py` `tinh()`** (não chuyên nghiệp dính thật: `20261219_070251_pro` giây 16,2). `pha` (giờ sớm nhất thùng vỡ theo
  từng bóng) chỉ ghi ở nhánh "thùng chặn"; quả tới sau mà thùng đã coi là xuyên được thì không được ghi → quả tới trước tưởng mình bị chặn → ô sau thùng báo SẠCH.
  Sửa 1 dòng: `for o, k in chan:` → `for o, k in chan + [z for z in phu if o_luoi(luoi_cua[i], *z[0]) == "2"]:`. Đã đưa vào `nao/nguy.py` (bản riêng trong `nao_pro/` đã xoá).
  Chấm mọi bản ghi (63.681 ô tia): THIẾU 0,3 / 0,5 / 1 / 2 s = 0 / 3 / 113 / 479 → 0 / 3 / 110 / 476 (không nhóm nào tăng); THỪA 2,3–2,4 % → 3,6–3,7 %. 10 trận chuỗi sạch:
  đổi 890 / 220.162 quyết định (0,40 %). `tinh()` p50 +11 % (0,09–0,17 → 0,10–0,18 ms), p99 tối đa 1,07 → 1,85 ms. Bàn tay tái hiện: `nao_pro/kiem_pro.py --ban-tay`.
- **19/12 07:03–07:17** Săn boss lô 1: 5 Dark Hero, hạ 3 (19,1 / 38,5 / 68,2 s), hoà 2 (BLUEE gục). BLUEE dính 8, xyztt 3. Vàng BLUEE +67.608, xyztt +20.060.
  Phát hiện map thưởng sau khi nhặt chìa khoá của Dark Hero; 2 lượt đầu phí vì bot chưa hiểu bàn to, lượt 3 nhặt 287 / 288.
- **19/12 07:02** HLM36 đánh 2 trận đầu bằng não chuyên nghiệp, có dính. Tìm ra lỗi báo thiếu ô sau thùng trong `nao/nguy.py`.
- **19/12 06:46** Não đánh boss bản đầu hạ Super Fighter sau 18,3 s, 2 nick không bị nhốt. Chi tiết: [bo_nho/BOSS.md](bo_nho/BOSS.md).
- **19/12 ~06:30** Xong phân tích 3 video pro từng khung: [tai_lieu/VIDEO_PRO.md](tai_lieu/VIDEO_PRO.md). Tư duy não chuyên nghiệp v1 duyệt, bắt đầu viết.
- **19/12 05:30–05:52** Vòng tìm trận ~12 s → 1,8 s (15 vòng liền không hỏng); 3 boss / 40 lần vào: 1 Super Fighter thắng, 2 Dark Hero hoà (chỉ né).
  Sự cố: 05:33 bấm nhầm phòng người lạ, gõ "001" vào hộp mật khẩu 2 lượt; đã sửa (phải thấy chữ "Số phòng" mới gõ).
- **19/12 00:12–00:49** Não né: chuỗi 10 trận 0 dính.

## Ghi chép cũ (chép nguyên từ TIEN_DO.md tới 19/12 07:00)

### 1. Đọc bộ nhớ game: XONG (18/12/2026)
- Cửa đọc CHỈ ĐỌC trong dylib (socket), dò kiểu Cheat Engine: [bo_nho/GHI_CHU.md](bo_nho/GHI_CHU.md).
- Người chơi (mình + máy): vị trí, nhốt, sống / gục, khiên, tầm, số bóng, tốc: [bo_nho/NHAN_VAT.md](bo_nho/NHAN_VAT.md).
- Bàn 13 × 15, bóng, tia, đồ rơi, giờ trận: [bo_nho/BONG_BAN.md](bo_nho/BONG_BAN.md).
- Mọi địa chỉ là gốc game + offset tĩnh; đã kiểm qua > 10 trận và 1 lần mở lại game (game 3.0.1 Mac).
- Không có trong bộ nhớ: giờ nổ bóng (tự tính: nằm ~2,975 s rồi nổ). Chủ bóng suy ra từ số đếm `bst` (+0x88).
- Dò tĩnh file game (18/12 21:2x, [bo_nho/DO_THEM.md](bo_nho/DO_THEM.md)): tầm bóng máy hiện ở bóng +0x78 khi bật **Radar**
  (đã kiểm trong trận); đồ trong thùng chỉ có sau khi dùng **Kính soi** (đọc ở 0x7bd418); thêm mã màn hình, đồ
  mang theo, máu boss.
- Rà tĩnh TOÀN BỘ dữ liệu trận trong file game ([bo_nho/TOAN_BO.md](bo_nho/TOAN_BO.md)): khoá chung trong trận rõ nghĩa 160 / 171.
  Có công thức dính tia của game (khớp 22 / 23 lần dính). Các ô mới (hướng game nhận, số lần nhốt, độ trễ…) CHƯA kiểm trong
  trận: đã thêm vào bộ ghi, sau lô 2 trận đầu chạy `do_dac/kiem_o_moi.py` là biết. Phần boss còn mờ, phải ghi thô 1 trận boss.

### 2. Thiết kế tư duy: ĐANG BÀN
- Luật chơi mang sang từ bot cũ: [CHOT.md](CHOT.md) mục 1–8.
- Săn boss: 3 bản thiết kế + bản tổng hợp xong ([tai_lieu/thiet_ke/boss_tong_hop.md](tai_lieu/thiet_ke/boss_tong_hop.md));
  người dùng đã trả lời 3 / 8 câu.
- Thiết kế não bot mới: XONG bản tổng hợp ([tai_lieu/thiet_ke/nao_tong_hop.md](tai_lieu/thiet_ke/nao_tong_hop.md): Phần 1 cho người
  dùng duyệt + 5 câu hỏi, Phần 2 cho người viết code). **NGƯỜI DÙNG ĐÃ DUYỆT** (18/12 tối, CHOT mục 9).

### 3. Bot mới (né + di chuyển + farm): ĐẠT MỐC NÉ (10 trận 0 dính, 1 map), người dùng xem 19/12: "quá ổn rồi"
- **Đo số thật: XONG** 8 trận BLUEE, Thuyền Chiến 15 (18/12 tối): [do_dac/SO_DO.md](do_dac/SO_DO.md). Tốc 33,3 px/s × Tốc; nổ sau
  2,975 s; tia 0,76 s; **tầm máy = 2 + số Nước nó nhặt, Ultra → tối đa (khớp 310/310)** nên không bắt buộc có Radar; đồ
  trong thùng phải dùng Kính soi mới biết (5×5 ô). **Radar: XONG** (3 trận 4 máy Cực khó): bóng máy hiện
  đúng tầm (nhánh mở 443/443, thiếu 0/4.796 ô tia), mỗi cái 30 s, bấm nối được. Hết Radar thì nhận chủ bóng bằng số đếm `bst`.
- Phần CHỈ XEM (`nao/`): XONG, đã dùng Radar + `bst` + công thức dính. Chấm trên 11 trận ghi: báo trước 0,3 s không sót ô tia nào;
  có Radar (3 trận) trước 1 s sót 15 / 5.402 ô, chủ yếu do máy đặt bóng mới rồi nổ lây. Báo thừa ở 0,3 s: 1,0 % khi có Radar
  (số 5,8 % trước đó là do cách đếm), 10–22 % khi không có. Đọc `bst` trực tiếp từ game chưa thử.
- Phần TỰ CHƠI (`nao/choi.py`): XONG bản đầu, chấm trên trận ghi (32.451 nhịp): sai với bóng đã thấy 22 nhịp / 8 tình huống, mỗi
  nhịp tính ~1,6 ms. 1 luật cứng (không dính tia + còn đường sống), còn lại 1 hàm chấm điểm (`thong_so_choi.json`). Chưa dùng được
  Kính soi (nằm ô góc).
- **Lô 1: 4 trận, 0 lần dính** (18/12 22:46–23:17; BLUEE, 4 máy Cực khó). Theo ngưỡng chống ăn gian thì 2 SẠCH, 2 KHÔNG TÍNH (trận 1
  đứng 30 %, trận 3 đứng ép thùng 29 s). 5 đợt "hết đường" là do cửa an toàn tính nhầm (đã sửa), không phải thoát nhờ may.
- **Lô 2: 2 trận cùng 1 bản code, 0 dính, cả 2 SẠCH** (23:33–23:42). Phá 72 / 66 thùng, không đợt hết đường nào; > 70 % số bóng máy có lúc
  phủ ô mình hoặc ô kề nên không phải trốn xa. Còn dở: quay đầu 371 / 264 lần (đích: giảm một nửa, chưa đạt), bỏ lỡ món, trễ p99 6,8–8,6 ms.
- **CHUỖI 10 TRẬN: 10 / 10 SẠCH, 0 lần dính, cùng 1 bản code** (19/12 00:12–00:49, Thuyền Chiến 15, 4 máy Cực khó). Claude chính tự kiểm
  lại từ bản ghi: không có id mình trong số đếm bị nhốt, không mẫu nào nhốt / khiên / gục. Phá 57–82 thùng; quay đầu 54–190 lần.
  - Trận 1 ban đầu bị ghi KHÔNG TÍNH vì hở mẫu 0,96 s; khoảng hở nằm sau khi hết giờ nên được tính (sửa `mo_xe.py`, không đổi ngưỡng).
  - Còn 2 đợt bị bịt lối thật (trận 5 và 8, 0,4–0,5 s): vào lối hẹp nhặt đồ khi máy ở sát; thoát có phần may. Đây là chỗ sửa kế tiếp.
  - Chưa kiểm: map khác, tự dừng khi người dùng bấm vào game. Kính soi chưa dùng. Chưa đánh máy. Code chưa commit git.

### 4. Đánh: 2 NÃO (CHOT mục 11), làm NÃO SĂN BOSS trước: ĐANG LÀM (19/12)
- Tư duy đã duyệt: [tai_lieu/thiet_ke/nao_san_boss.md](tai_lieu/thiet_ke/nao_san_boss.md). Đang làm song song: `san_boss/` (xếp đồ, 2 nick, tìm
  boss) và `nao_boss/` (não đánh). Não chuyên nghiệp (HLM36): đang thảo luận với người dùng, chưa code.
- 19/12 sáng: xếp xong 8 ô BLUEE (Radar, Khiên Plus, Đinh, Kim, Sâm, Bóng điều khiển, Khiên đội, Khiên), đủ đồ. xyztt đăng nhập được
  (PID 54943, nhân vật Bé Bỏng, không có Radar). **Đang làm: vòng tìm trận THẬT NHANH, không
  delay** (người dùng 19/12: sửa xong phần này mới train). Đo từng khâu, chờ theo sự kiện bộ nhớ, 2 nick song song, đích ≥ 20 vòng liền không hỏng. Đã từ ~12 s
  xuống ~1,8–2,4 s mỗi vòng (agent báo, chưa xong đủ 20 vòng).
- **19/12 05:38: gặp và THẮNG 1 trận Super Fighter** lúc thử vòng tìm trận (2 nick chỉ né; boss tự dính chiêu của nó). Số đo:
  [bo_nho/BOSS.md](bo_nho/BOSS.md). Chết sau 3 lần nhốt; chiêu nổ gần cả bàn 2,98 s sau khi nó thoát nhốt.
- Trận cho xem thứ 2 (19/12 04:51) tự dừng ở ~2 phút vì game không nhận phím bot giữ quá 1 s; chưa rõ nguyên nhân.
- Vòng tìm trận: ~12 s → **1,8 s** (15 vòng liền không hỏng; đích 20). Đã gặp 3 boss / 40 lần vào: 1 Super Fighter thắng, 2 Dark Hero hoà (mới chỉ né).
- **Não đánh boss (`nao_boss/`): XONG bản đầu**, đạt kiểm offline, chưa đánh thật. 19/12: đang ghép và săn trận đầu.
- **Não chuyên nghiệp:** xong phân tích 3 video ([tai_lieu/VIDEO_PRO.md](tai_lieu/VIDEO_PRO.md)) + 3 lượt hỏi người dùng; tư duy v1 đã duyệt, đang viết bước 1
  ([tai_lieu/thiet_ke/nao_chuyen_nghiep.md](tai_lieu/thiet_ke/nao_chuyen_nghiep.md)): nối bom sát nút + múa, thư mục `nao_pro/`, nick HLM36.

### Sự cố / lưu ý
- 18/12 17:17: game nuốt phím mũi tên, bot cũ tự mở lại game (BLUEE PID 4196 → 9565). Lúc đó đang quét toàn bộ nhớ nhiều
  phút: chưa rõ có liên quan.
- 18/12 17:50: tiến trình bot cũ bị `kill -9` từ ngoài, chưa rõ ai.
- Socket đọc bộ nhớ phục vụ 1 khách mỗi lúc: bot thật cần 1 tiến trình đọc duy nhất mỗi game.
- 18/12 21:3x: đổi nick test HLM36 → BLUEE (HLM36 không còn Siêu Thiên Sứ). Agent đo tự tắt HLM36 (PID 23245), mở BLUEE.
- 18/12 21:4x: BLUEE PID 26282, Siêu Lucy (game để sẵn Thiên Sứ, phải chọn lại). **BLUEE hết Radar** → chưa kiểm được tầm máy qua
  Radar. Sau đó người dùng đã cho mua bằng vàng + kéo vào ô → 18/12 ~22h mua 999 (24.975 vàng), xếp ô số 1, Khoan sang ô 8; sau 3 trận còn 985.

## 19/12/2026, 10:00–15:00 (tóm tắt; số chi tiết: `bo_nho/BOSS.md` lô 4–9, `tai_lieu/phan_tich/`)
- **Boss:** pet hút vàng (10:02) → lô 5 mốc bản cũ → lô 6 não `5ba59ccd` → lô 7 A/B 20 trận → lô 8 → lô 9 não `1ceffab7` (hết xịt Đinh, bấm bảng V, ô mới). BLUEE ~1,93 triệu vàng lúc 10:46 → 2,64 triệu lúc 13:02.
- **HLM36:** đổi bộ đồ 2 lần (Lò xo, Khiên đội; bỏ Khiên Plus; Kim sang V), farm ước lượng theo trận, đánh theo vòng nối, tránh Keo mình, chốt mạng. Thắng trận đầu 105248; nhanh nhất 132145 (giây 120).
- **Phần chung `mon/`** lập theo yêu cầu đồng bộ 2 não: bang_v, vong, noi_bom, don_no, di_dung.
- **Claude tự sai, đã đính chính:** nối sát boss "5 / 19" (thật 3 quả, 16 là Bóng điều khiển); Bóng điều khiển "5 / 6 so với 2 / 20" (2 thước khác nhau); Đinh lên bom "3 / 3" (thật 6 / 9); quên cho Codex review HLM36
  5 lô; bảo "nối để giữ nhịp" làm 84 / 142 quả nối không phủ ai; chạy nhiều việc nặng cùng lúc làm HLM36 giật và dính.
- 13:30–14:42 dừng agent Claude vì hết usage; Codex hết usage 14:01, có lại 14:44.
