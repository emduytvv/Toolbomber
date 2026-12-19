# Thiết kế tư duy + kế hoạch: hạ 2 boss Dark Hero và Super Fighter (bản Claude)

18/12/2026 · Claude (opus) · làm độc lập với 2 bản Codex (`20261218_boss_codex_a.md` / `_b.md`, chưa đọc) · chờ tổng hợp + người dùng duyệt.
Nguồn: NGUOI_DUNG_CHOT (mục 51 + luật cũ), LO_TRINH, DARK_HERO, Bot_auto/bo_nho/VIDEO_TOOL_KHAC + GHI_CHU + `nhan_vat.py`, CO_CHE, ITEMS, KEYS,
CHARACTERS, TUI_DO, SANH, BOTS, PETS, cap/GHI_CHU, train/GHI_CHU (Dark Hero, chế độ `cap`, não né), TU_DUY_CHOI; tự xem lại video
(khung `video_hero/k4`, `k20`, `log_a/b.png`). Ảnh tôi cắt làm bằng chứng (tạm): `/private/tmp/claude-501/s/108735232485/scratchpad/boss_claude/`.

## TÓM TẮT (10 dòng)

1. **Super Fighter = "Chiến binh truyền thuyết"** (log tool kia), map ghi **"Võ sĩ huyền thoại 1 · Đại chiến"**, mã boss `p1160`: gặp khi cuộn phòng **Đấu thường / Đại chiến 2 acc, 0 máy, Rừng 1, kênh Tự do 3**; video gặp 1 / 44 lượt (1 mẫu, chưa phải tỉ lệ thật). Dark Hero: Đại chiến 2 nick gặp sau 6 lần F5 (1 lần), video iPad ~31 % ở Golem.
2. Cách tool kia hạ Super Fighter trong 24,5 s: **Nhân sâm (tầm 2 → tối đa + 1 ngay) + Khiên 3 s + áp sát 1–2 ô + đặt bóng + Đinh (nổ sau 0,08 s)**, kèm Keo làm chậm + Bẫy chuột; nick kia né và bật khiên trước mỗi **đợt nước phủ gần cả bàn ~2,7–3,0 s sau khi boss dùng Kim**.
3. Ý cốt lõi cho bot mình: **không đọ né với boss mà ăn gian thời gian**: Đinh xoá 3 s ngòi nổ, Sâm xoá việc farm, Khiên xoá rủi ro tự nổ trúng mình. Né theo luật 38 chỉ còn là phần "nick đang không đánh".
4. Mô hình đề xuất cho boss (cần đo): **boss như máy Cực khó có kho món** (BOTS.md: mỗi lần dính tiêu 1 món, hết món thì chết). Super Fighter dùng Kim 2 lần rồi chết lần trúng 3; Dark Hero 4–5 lần trúng (khiên trứng + nhốt).
5. 2 nick là cách video làm: **A đánh (Sâm + Khiên), B né + khiên đúng lúc nước phủ bàn; A hết Sâm (15 s) thì đổi vai**. 2 Sâm = 30 s đánh mạnh / trận: phải hạ boss trong cửa sổ đó.
6. Đọc bộ nhớ: đã có vector người chơi (vị trí, hướng, bóng / sức / tốc, id); boss nhiều khả năng nằm trong vector này (id `p1160`). Cần thêm: cờ **bị nhốt / khiên / gục**, **bóng + giờ nổ**, **bàn**, **đồ / vàng trên sàn**, đồng hồ trận, tên map. Ảnh giữ cho sảnh / phòng / thanh vật phẩm / ghi hình.
7. Thứ tự: (a) quyết định của người dùng → (b) đo đồ (Sâm, Đinh, Khiên, Kim Plus) ở phòng không boss → (c) cờ trạng thái + bóng từ bộ nhớ → (d) tool cuộn phòng phát hiện boss bằng bộ nhớ → (e) gặp boss: chỉ sống + ghi 3 lần → (f) combo dame thử trên máy Cực khó → (g) đánh boss → (h) nhặt vàng.
8. Mỗi bước có chỉ số "xong" và cách thử không bấm (chỉ nhìn, phát lại log bộ nhớ) ở mục 5.
9. Rủi ro chính: khoá nick (đọc bộ nhớ + cuộn phòng nhanh trông như bot), tốn đồ (~10 khiên + 2 Sâm + 4 Đinh mỗi boss), lệch luật chặng NÉ "không khiên", socket dylib chỉ phục vụ 1 khách, cửa hàng chưa thử ở 1200 (sợ tiêu Xu).
10. **12 câu hỏi trắc nghiệm** cho người dùng ở cuối mục 6 (dùng đồ chủ động không, 1 hay 2 nick, boss nào trước, phòng cuộn, bộ đồ mang, nhặt vàng, tốc độ cuộn…).

---

## 1. Cách gặp từng boss, thưởng, giới hạn

| | **Super Fighter** (Chiến binh truyền thuyết / Võ sĩ huyền thoại) | **Dark Hero** |
|---|---|---|
| Nguồn số liệu | Video tool người khác (game 3.0.8 Windows, 15/12/2026), 1 trận | 2 video iPad người dùng (DARK_HERO.md) + 1 lần ta gặp (11:23 15/12, GHI_CHU) |
| Phòng gặp | Tool kia: **Đấu thường (FFA, chỉ 2 acc)**, **0 máy**, map chọn **Rừng 1** (`Forest00`), **kênh Tự do 3**; HUD trận ghi "Võ sĩ huyền thoại 1 · Đại ch(iến)" → kiểu phòng nhiều khả năng = **ĐẠI CHIẾN** của ta | **Đại chiến 2 nick** (`chay.py cap`, BLUEE chủ + HLM36): gặp sau 6 lần F5 (~1,5 phút), "không cần chọn map; khác đội cũng được, vào Dark Hero game tự gộp đội"; video iPad: F5 ở map **Golem** ~31 % số trận |
| Chung 1 vòng cuộn? | Tool kia đếm chung "Gặp Boss **Hero/Super**" và có ô "Đánh tay với Dark Hero & Chiến binh truyền thuyết" → **cùng 1 kiểu phòng có thể ra CẢ HAI boss** (suy luận, chưa đo) | như trái |
| Tỉ lệ | 1 / 44 lượt vào trận (1 mẫu nhỏ; chưa biết) | 1 / 6 F5 (1 mẫu); ~31 % (video iPad, map Golem). Chưa biết |
| Nhịp cuộn | Tool kia ~**3 s / lượt**: tạo phòng mới, mời acc phụ, chọn Rừng 1, vào trận, thấy không có boss thì cả 2 thoát (log 17:18:04 → :07 → :10) | Ta (15/12): một vòng F5 → F5 Golem 27–28 s (`cap`); Đại chiến chưa đo |
| Nhận ra boss | Log: "GẶP CHIẾN BINH TRUYỀN THUYẾT (… p1160) \| Bản đồ: Rừng 1 [Forest00]"; chat "Chiến binh truyền thuyết xuất hiện! Cả phòng hợp sức hạ gục nó để nhận thưởng."; bảng người chơi dòng 3 = "Chiến binh truyề…" | Đã có (ảnh): dòng 3 bảng người chơi khác mẫu trống `mau/dong3_trong.png` (1,00 vs 0,28), chữ "Dark Hero" `mau/ten_dark_hero.png`, góc phải "Dark Hero · Đại chiến"; chat "Dark Hero xuất hiện!…" |
| Map | Đấu trường nhỏ sàn gỗ chữ **VS**, đuốc 4 góc, cột đỏ đáy, **4 khối nâu cố định quanh VS** + thùng vàng; đợt nước phủ bàn phá sạch thùng (rơi túi đỏ). Cỡ lưới: chưa đo | Nghĩa địa, bia mộ giữa; tường cố định đá (1,1)(13,1)(1,11)(13,11), chân bia (6,4)(8,4)(5,5)(9,5)(5,7)(9,7)(6,8)(8,8); mạng nhện trên sàn (tác dụng chưa biết) |
| Giới hạn giờ | **3:00** (đồng hồ video) | 2:00 |
| Thưởng | Hạ ở 24,5 s → "rơi 2 Túi vàng! Mỗi người nhặt được 1", "Bạn nhận 1 Túi vàng … Dark Hero — mở trong Túi đồ" (cùng tên túi với Dark Hero); **75 túi / đồng vàng trên sàn (5 túi to)**; bảng kết quả: acc nhặt (có Sâm) **44.900 vàng**, acc đứng yên 5.510; đồ rơi loại [31..35] | Vàng trong trận 14.475 / 28.822 (ai nhặt nhiều được nhiều), 1 Túi vàng / người, **chìa khoá → map BonusDark01** (1 phút nhặt, +17.780), có người không đánh trúng lần nào vẫn có thưởng |
| Giới hạn lượt | Chưa biết (video không thấy) | Bonus "còn 4 lượt hôm nay" → "còn 3" ⇒ có giới hạn ngày (của Bonus hay cả túi: chưa rõ) |
| Lời quảng cáo "1 tiếng 6 triệu vàng" | Chưa kiểm. Tự tính: 3 s / lượt × 1/44 ≈ 27 boss / giờ × (≈45k + giá túi) → chỉ đạt 6 triệu nếu túi ≈ 170k+. Chưa biết giá túi | |

**Mâu thuẫn trong ghi chú của ta (hỏi người dùng):** `cap/GHI_CHU.md` tả map Dark Hero là "sàn gỗ chữ VS, ~40 vàng", còn DARK_HERO.md + train/GHI_CHU tả nghĩa địa bia mộ. Sàn gỗ chữ VS lại giống hệt map Super Fighter trong video. Có thể ghi chú `cap` nhầm boss, hoặc Dark Hero có 2 map.

**Cách đo tỉ lệ (không cần đánh):** tool cuộn phòng ghi mỗi lượt: giờ, kênh, kiểu phòng, map chọn, có boss không, boss nào (id trong vector người chơi + ảnh bảng người chơi). Sau ~200 lượt mỗi cấu hình mới so được (Rừng 1 / map bất kỳ / Golem; kênh 3 / 6).

## 2. Tư duy người chơi giỏi khi đánh từng boss

### 2.1 Điều chung (cả 2 boss)

- **Không đọ né thuần với boss.** Boss nhanh, tia dài, có khiên / Kim. Người giỏi (và tool video) thắng nhờ **3 món phá luật thời gian**:
  - **Nhân sâm** (ITEMS: 15 s, bóng / sức / tốc **vượt tối đa 1 nấc, không quá 10**): log video "tầm nổ 2 → 7" = nhảy thẳng lên mức tối đa + 1, không phải +1 so với hiện tại. Với Siêu Lucy (tối đa 9 / 8 / 10) theo mô tả sẽ là **10 bóng, tầm 9, tốc 10**. Chưa đo trên nick ta (đọc `bong` / `suc` / `toc` trong vector người chơi trước / sau Sâm là ra ngay).
  - **Đinh bẫy** (ITEMS: bóng nằm trên ô có đinh nổ ngay): đặt bóng dưới chân rồi đặt Đinh → **nổ sau ~0,08 s** (log). Boss không có 3 s để chạy. Tối đa 3 Đinh / trận / nick.
  - **Khiên / Khiên Plus** (3 s chống tia): mình đứng trên ô bóng vừa kích, không khiên là tự nhốt. Mở khiên TRƯỚC rồi mới bóng + Đinh.
- **Hình học đòn đánh:** với tầm 9, không cần đứng sát boss; chỉ cần **cùng hàng hoặc cùng cột với boss, khoảng cách ≤ tầm, giữa 2 bên không có khối chặn**. Tool kia vẫn áp sát 1–2 ô vì boss đổi hướng nhanh: gần thì boss ít thời gian lách khỏi hàng / cột. Nhiều bóng đặt trước trên đường đi rồi kích 1 quả bằng Đinh → **nổ dây chuyền cả chuỗi** cùng lúc (log: "rải nhiều Bom + Đinh").
- **Keo dính** (tốc 2 trong 12 s, tia nước xoá keo) rải trên đường boss; **Bẫy chuột** (giẫm là bị nhốt như dính bóng, tia không xoá) đặt chỗ boss sắp đi qua. Cả hai làm boss dễ thẳng hàng hơn.
- **Phương án thay Đinh: Bóng điều khiển** (3 / trận, không tự nổ, bấm lại để kích): đặt sẵn ở ngã tư boss hay đi, **kích lúc boss thẳng hàng còn mình không thẳng hàng** → gây dame mà không cần khiên. Chưa thử; đáng đo vì tiết kiệm khiên.
- **Luật sống:** ngoài lúc đang có khiên, mọi bước vẫn theo luật 38 (không bước vào ô nguy hiểm). Có khiên thì được đi xuyên tia, nhưng phải ra khỏi ô nguy trước khi khiên hết (3 s, trừ độ trễ).
- **Đếm "máu" boss:** coi boss như máy Cực khó (BOTS.md: mỗi lần dính tiêu 1 món, hết món là chết). Mỗi lần thấy boss bị nhốt / bật khiên = 1 dame. Đọc từ bộ nhớ (cờ nhốt / khiên của phần tử boss) chắc hơn đọc ảnh bọt.

### 2.2 Super Fighter (Chiến binh truyền thuyết)

| Câu hỏi | Đã biết (video) | Chưa biết → cách đo |
|---|---|---|
| Boss làm gì | Bị nhốt thì **dùng Kim** thoát; ngay khi dùng Kim, tool kia cảnh báo "cả bản đồ sắp nổ" và bật khiên: lần 1 ngay, lần 2 **sau 2,7 s / 3,0 s**. Khung 20 hình/s thấy **2 đợt nước phủ gần hết bàn** (trừ 4 khối nâu), mỗi đợt tan trong ~0,5 s, cách nhau ~4,8 s (khớp 2 lần Kim cách ~4 s trong log). Đợt nước phá hết thùng | Giờ chính xác từ lúc boss thoát nhốt tới nước phủ; phủ những ô nào; có ô nào an toàn (sau khối nâu?). Đo: log bộ nhớ 20 lần / s (cờ nhốt boss + danh sách tia) + ghi hình |
| Tầm, tốc, bóng của boss | Thấy chuỗi bóng + tia dài quanh boss (không tách được bóng boss với bóng Sâm của người) | Đọc `bong` / `suc` / `toc` trong phần tử boss; tốc = quãng đi / giây từ x, y |
| Khiên của boss | Không thấy rõ khiên riêng | Cờ khiên trong phần tử boss |
| Mấy lần trúng thì chết | Dùng Kim 2 lần (17:18:18, 17:18:22), hạ ở 17:18:36 → **≥ 3 lần trúng**, 24,5 s | Đếm cờ nhốt + số món của boss (nếu tìm được) qua ≥ 3 trận |
| Ta đứng đâu | Nick không đánh: xa boss, chỗ thoáng; sau đợt nước đầu bàn trống, chỉ còn 4 khối nâu | Khối nâu có chặn nước phủ bàn không |
| Khi nào áp sát | Khi đang Sâm + bật khiên; tool kia áp sát 1–2 ô, rải bóng + Đinh, Keo, Bẫy | |
| Cách sống | **Biết trước đợt nước toàn bàn**: boss vừa thoát nhốt → bật khiên sao cho 3 s khiên phủ mốc +2,7…+3,3 s (tool kia tốn 2 khiên / lần vì bật sớm). Kẹt không đường + sắp nổ → khiên. Bị nhốt → Kim | Mốc bật khiên tối ưu = (giờ nước tới) − trễ phím; đo xong chỉ cần 1 khiên / đợt |

**Kịch bản đề xuất (2 nick, mỗi nick tối đa 3 Khiên Plus + 2 Khiên + 1 Khiên đội + 2 Khiên tự động):**
1. Đếm ngược 3-2-1 (không dùng được món lúc đếm ngược: bài học Radar). Hết đếm ngược: A dùng Sâm, B chạy ra xa.
2. A: Khiên → đi tới khi thẳng hàng / cột boss trong tầm (ưu tiên ≤ 2 ô) → Space → Đinh → nếu còn khiên ≥ 1 s và còn Đinh / bóng thì lặp; Keo / Bẫy trên đường boss.
3. Boss bị nhốt → chờ nó dùng Kim (hoặc nó chết). Boss vừa thoát → **cả A và B** canh khiên cho đợt nước toàn bàn.
4. A hết Sâm (15 s) → đổi vai: B dùng Sâm làm bước 2; A về né.
5. Boss chết → nick còn Sâm (hoặc nick nhanh hơn) nhặt túi to trước, rồi đồng vàng gần nhất (tối đa 45 s như tool kia).

### 2.3 Dark Hero

| Câu hỏi | Đã biết (DARK_HERO.md) | Chưa biết → cách đo |
|---|---|---|
| Boss làm gì | Chạy nhanh ~5–6 ô/s, tự lao vào người; đặt chuỗi 4–5 bóng; **tia gần hết hàng / cột**; khi có bóng sắp nổ gần thì bật **khiên trứng trắng 1,5–2 s, khoảng 8–10 s / lần** | Có đòn toàn bàn như Super Fighter không; khiên có kịp bật trước nổ Đinh (0,08 s) không |
| Mấy lần trúng | 4–5 (video 2: 4 lần, video 1: 5 lần); mỗi lần bị nhốt ~0,5 s rồi bất tử ngắn; lần cuối nhốt 2–3 s rồi chết; 3 người giỏi mất 45–50 s | Số món của boss (bộ nhớ) |
| Ta đứng đâu | Người chơi đứng quanh bia mộ, dùng bia làm chắn tia | Bia nào chặn tia (bộ nhớ bàn / ảnh) |
| Khi nào áp sát | **Ngay sau khi khiên trứng tắt** (có 8–10 s hồi): mồi khiên bằng 1 bóng thường gần nó, khiên tắt → Khiên + Sâm + bóng + Đinh | Đo thời gian hồi khiên thật bằng cờ khiên |
| Cách sống | Không đứng cùng hàng / cột với bóng của nó (tia rất dài: coi tầm = cả hàng tới vật chắn); nó lao vào mình → đổi hướng sớm sang chỗ có bia che | Tầm bóng Dark Hero chính xác (bộ nhớ bóng) |

### 2.4 So 2 boss

| | Super Fighter | Dark Hero |
|---|---|---|
| Nguy hiểm chính | Đợt nước toàn bàn sau mỗi lần dùng Kim (đoán trước được nhờ sự kiện) | Tia rất dài + tốc cao + lao vào người (nguy hiểm liên tục) |
| Phòng thủ của boss | Kim (≥ 2) | Khiên trứng (8–10 s / lần) + nhốt ngắn |
| Lần trúng để chết | ≥ 3 (1 mẫu) | 4–5 |
| Thời gian mẫu | 24,5 s (tool 2 acc) | 45–50 s (3 người) |
| Map | Nhỏ, 4 khối cố định, thùng mất sau đợt nước đầu | Bia mộ nhiều, chắn tia |
| Dễ cho bot trước | **Dễ hơn**: có kịch bản mẫu đã chạy được, nguy hiểm theo sự kiện | Khó hơn: cần né liên tục + canh khiên |

## 3. Vai trò: 1 nick hay 2 nick

- **2 nick (khuyên, như video):** A "đánh" (Sâm + khiên + bóng / Đinh / Keo / Bẫy), B "sống" (né theo luật 38, khiên đúng đợt nước toàn bàn, nếu an toàn thì rải bóng chặn đường boss từ xa). A hết Sâm → đổi vai. Tổng 2 Sâm = 30 s đánh mạnh; video hạ trong 24,5 s nên vừa đủ.
  - Một tiến trình điều khiển cả 2 PID (như `chay.py cap`), một bản trạng thái chung đọc từ bộ nhớ (mỗi nick đều thấy cả bàn nên không cần "ghép 2 màn"; khác lý do của NGUOI_DUNG_CHOT 34).
  - Lửa đồng đội: Đấu trường thì bóng nick bạn CÓ trúng (luật 5). Map boss "tự gộp đội" (GHI_CHU) nhưng **chưa biết bóng đồng đội có trúng không** → tới khi đo, A không kích bóng thẳng hàng với B trừ khi B đang khiên.
  - Phòng Đại chiến / Đấu thường cần 2 người mới vào trận (video ghi "chỉ 2 acc"; chưa thử 1 người).
- **1 nick đánh, nick 2 đứng yên:** nick 2 chỉ để đủ người (và vẫn nhận túi vàng: Dark Hero ai trong phòng cũng có thưởng). Đơn giản hơn nhưng chỉ có 1 Sâm (15 s): Super Fighter ≥ 3 lần trúng trong 15 s là khó; nick đứng yên còn dễ chết vì đợt nước toàn bàn.
- **Đổi vai khi nào:** A hết Sâm, hoặc A hết khiên (cả 5 khiên tay), hoặc A vừa bị nhốt (đã tiêu Kim / pet / khiên tự động).
- **Sau khi hạ boss:** 1 nick (còn Sâm hoặc tốc cao hơn) nhặt túi to trước rồi đồng vàng gần nhất; nick kia đứng yên hoặc nhặt phía bên kia bàn (chia đôi bàn để khỏi tranh).

## 4. Đọc gì từ bộ nhớ, cái gì còn nhìn ảnh; thứ tự

Đã có (Bot_auto/bo_nho/nhan_vat.py, game 3.0.1 Mac): vector người chơi tĩnh ở gốc + 0x7bb408, phần tử 0x158 byte: id (`p…`), tên, mã, hướng, thú cưỡi,
x / y điểm ảnh (40 px / ô) + đích đi, `dang_di`, đội, **bóng / sức / tốc**; id mình ở gốc + 0x7bce60; trang phòng sảnh ở gốc + 0x7bc4f4.

| Ưu tiên | Đọc từ bộ nhớ | Dùng cho | Cách tìm (chỉ đọc) |
|---|---|---|---|
| 1 | **Boss trong vector người chơi** (id, x, y, hướng, bóng / sức / tốc) | Phát hiện boss < 1 s sau vào trận (không cần ảnh), vị trí boss chính xác | Vào trận boss lần đầu: in vector; id Super Fighter đoán `p1160` (log tool kia); id Dark Hero ghi lại |
| 2 | **Cờ trạng thái mỗi người**: bị nhốt, khiên đang bật, gục, Sâm / Superman | Đếm dame boss, biết boss vừa dùng Kim (nhốt → tự do sớm) ⇒ báo đợt nước toàn bàn; biết khiên Dark Hero tắt | Dò byte đổi đúng lúc ảnh thấy bọt / vòng khiên; thử trước trên **máy Cực khó** (có khiên + Kim) ở Đấu trường, không cần boss. Ứng viên: `b_a1…b_a6`, `f90`, `f98`, `i130` |
| 3 | **Bóng**: ô, chủ, giờ đặt / còn bao lâu, tầm; **tia đang hiện** | Né chính xác (hết bóng bị che / thấy muộn), biết khi nào đợt nước toàn bàn tới / tan | Agent khác đang dò; đặt bóng mình ở ô biết trước rồi lọc |
| 4 | **Bàn**: thùng, khối cố định, đồ / túi vàng trên sàn (loại, ô) | Đường đi, nhặt vàng sau boss (tool kia đếm "75 túi, 5 túi to" trong 1 khung) | So với ảnh lúc thùng vỡ |
| 5 | Đồng hồ trận, tên / mã map (`Forest00`…), kiểu phòng | Phân biệt trận thường / boss, hết giờ | Dò chuỗi `Forest00` bằng `bo_nho.py chuoi` |
| 6 | Số món của mình còn lại trong trận | Biết còn khiên / Đinh / Sâm | Ảnh đã đọc được 99,8–100 % (`nhin_hud.so_o`), không gấp |

**Vẫn dùng ảnh:** sảnh / tạo phòng / mời / chọn map / phòng chờ / thoát trận (`phong.Tab`, `dung_phong`, `cap`) ; thanh vật phẩm (đã chắc) ; bảng V nếu dùng món ở ô góc ; bảng kết quả cuối trận ; **ghi hình để người dùng + Codex xem lại** ; dự phòng khi đọc bộ nhớ hỏng (admin cập nhật game làm dời địa chỉ).

**Lưu ý kỹ thuật:** socket dylib chỉ phục vụ 1 khách / lúc và `nhan_vat.py` mở-đóng socket mỗi lần đọc → muốn 20 lần / s cho 2 nick + bot + công cụ đo thì cần **1 tiến trình đọc duy nhất mỗi game** phát trạng thái ra file / socket riêng cho các bên khác (hoặc giữ kết nối lâu). Địa chỉ tĩnh dời khi game cập nhật: lưu cách dò lại (mẫu mã máy) như Bot_auto/bo_nho/GHI_CHU "Việc tiếp 3".

**Thứ tự làm:** 1 → 2 → 3 (chung với việc đang làm của agent bộ nhớ) → 5 → 4. Mục 1 + 2 đủ để làm tool cuộn phòng và kịch bản sự kiện; mục 3 cần cho né thật.

## 5. Kế hoạch theo bước nhỏ

Thư mục đề xuất: `boss/` riêng (không thuộc `train/`), dùng lại `Bot_auto/bo_nho/nhan_vat.py`, `cap/phong.py`, `train/dieu_khien/dung_phong.py`, `treo/xep_do.py`.
Mọi bước: thử "chỉ nhìn" (đọc + in quyết định, không gửi phím) trước; chạy trận thật phải hỏi người dùng (CLAUDE.md).

| # | Việc | Xong khi (chỉ số) | Thử an toàn trước |
|---|---|---|---|
| 0 | Người dùng trả lời câu hỏi mục 6 | Có đáp án cho câu 1–6 | |
| 1 | **Đo món** ở phòng không boss (Đại chiến 2 nick hoặc Đấu trường): Sâm đổi `bong / suc / toc` thế nào, kéo dài bao lâu; Đinh kích bóng sau bao lâu từ lúc bấm; Khiên dài bao lâu; **Kim Plus dùng được ở Đại chiến không** (Đấu trường thì không); giới hạn mỗi món / trận; trễ phím → bóng hiện trong bộ nhớ | Bảng số đo ghi vào ITEMS.md / CO_CHE.md; mỗi món ≥ 3 lần | Đọc vector người chơi khi người dùng tự bấm (không cần tool bấm) |
| 2 | **Cờ nhốt / khiên / gục** trong phần tử người chơi | Khớp ảnh ≥ 95 % khung trên ≥ 3 trận (máy Cực khó: ≥ 20 lần nhốt, ≥ 10 lần khiên) | Chạy đọc song song bot BLUEE đang đánh (chỉ đọc, qua 1 tiến trình đọc chung, không tranh socket) |
| 3 | **Bóng + tia từ bộ nhớ** (cùng agent bộ nhớ) | Khớp nhận diện ảnh ≥ 99 % bóng thấy rõ, giờ nổ lệch ≤ 0,1 s, bắt được bóng ảnh bỏ sót | Phát lại: so log bộ nhớ với `du_lieu/ghi/` cùng trận |
| 4 | **Tool cuộn phòng** 2 nick: Đại chiến (hoặc cấu hình câu 5), F5, đọc vector: 3 phần tử / id boss → ở lại, không thì cả 2 thoát + phòng mới | 100 lượt liền 0 kẹt (luật "tool không đứng im": kiểm lại và bấm lại); trung vị ≤ 8 s / lượt (tool kia ~3 s); ghi tỉ lệ gặp mỗi boss | Chế độ chỉ nhìn trên ảnh chụp các màn; rồi 10 lượt thật có người dùng xem |
| 5 | **Gặp boss lần đầu: chỉ sống + ghi** (luật cũ GHI_CHU: "gặp boss lần đầu chỉ né + ghi hình"): né luật 38 bằng dữ liệu bộ nhớ, khiên khi kẹt < 0,45 s, Kim khi nhốt; log bộ nhớ 20 lần / s | ≥ 3 trận mỗi boss có đủ: tốc boss, tầm bóng boss, mốc Kim → nước toàn bàn, chu kỳ khiên Dark Hero, số lần trúng để chết (nếu người khác hạ) | Phát lại log trên bộ né mới; so điểm né với não ảnh hiện tại |
| 6 | **Bot sống trong map boss** (không đánh) | Cả 2 nick sống tới hết giờ ≥ 8 / 10 lần gặp; 0 lần chết vì đợt nước toàn bàn khi còn khiên | Phát lại log bước 5 (bộ né chạy trên trạng thái đã ghi) |
| 7 | **Combo dame trên máy Cực khó** (Đấu trường có sẵn, không phải chờ boss): Sâm + Khiên + thẳng hàng + bóng + Đinh; thử cả Bóng điều khiển | ≥ 80 % combo gây 1 dame (cờ nhốt / khiên máy); 0 lần tự chết vì combo; hạ được máy Cực khó (6 dame) trong ≤ 30 s ≥ 7 / 10 trận | Chỉ nhìn: in "lúc này combo được không" trên log bộ nhớ trận cũ; người dùng duyệt |
| 8 | **Đánh Super Fighter** theo kịch bản mục 2.2 | Hạ boss ≥ 8 / 10 lần gặp, trung vị ≤ 40 s, 0 nick chết | Lần đầu người dùng xem trực tiếp |
| 9 | **Đánh Dark Hero** (mồi khiên trứng rồi combo) | Như bước 8 (TU_DUY_CHOI bậc 4: sống 10/10 + hạ ≥ 8/10) | |
| 10 | **Nhặt vàng sau boss** (đồ sàn từ bộ nhớ, đi túi to trước, ≤ 45 s) | Nhặt ≥ 80 % túi / đồng trong 45 s; vàng trong trận ≥ 30k / lần (mẫu video 44,9k) | Phát lại vị trí đồ trên log |
| 11 | Trọn gói: cuộn + đánh + nhặt + tự mua món thiếu (chỉ vàng) + lắp đồ | Chạy 1 giờ không cần người; ghi vàng / giờ, boss / giờ, món tiêu / boss | Mua đồ: thử `mua_do.py --thu` ở 1200 trước (chưa từng thử) |

Bước 1–3 chạy song song được (khác người làm, khác file). Bước 7 không phụ thuộc gặp boss nên làm sớm được, ngay khi có bước 1–2.

## 6. Rủi ro và câu hỏi

### Rủi ro

| Rủi ro | Mức | Giảm |
|---|---|---|
| Khoá nick do đọc bộ nhớ (dylib nạp vào game) | chưa biết (Mac, không thấy chống gian lận) | Chỉ đọc, không ghi (luật 51); không sửa file game, không bẻ mã hoá (luật 18). Người dùng đã chấp nhận rủi ro khoá nick |
| Khoá nick do **cuộn phòng quá nhanh** (2 acc tạo ~20 phòng / phút như video) | cao hơn đọc bộ nhớ (máy chủ thấy được) | Hỏi người dùng nhịp chấp nhận (câu 7); có nghỉ ngẫu nhiên |
| Tốn đồ | mỗi boss ≈ 2 Sâm, ~10 khiên, ~4 Đinh, ~3 Keo, 1–2 Bẫy, 2–4 Kim (theo log video) | Người dùng nói đồ rẻ; mua chỉ bằng **vàng**, không Xu; `treo/mua_do.py` **chưa thử ở 1200** → thử chế độ xem trước |
| Lắp lại ô vật phẩm (kéo thả / TRANG BỊ) | phải hỏi trước (CLAUDE.md) | Câu 6; không bao giờ bấm XÓA |
| Lệch luật chặng NÉ "không khiên" (LO_TRINH) | quyết định của người dùng | Câu 1: săn boss là chế độ riêng, công tắc riêng; bot train né giữ `DUNG_KHIEN=0` |
| Bấm nhầm nút | THOÁT RA trong trận khác nút (717, 609) ở phòng chờ = Tin nhắn; nút tắt game (764, 615) | Mỗi cú bấm kiểm màn trước (đã có ở `phong.Tab.bam_den`) |
| Tranh socket bộ nhớ với agent / bot khác | trung bình | 1 tiến trình đọc / game, phát trạng thái cho các bên |
| Game cập nhật làm dời địa chỉ / đổi hành vi boss | chắc chắn sẽ xảy ra | Ghi ngày + bản game; dò lại theo mẫu; ảnh làm dự phòng |
| Số trong log video là game 3.0.8 Windows, ta 3.0.1 Mac | trung bình | Mọi số (2,7 s, 0,08 s, tầm 7) coi là "chưa đo trên Mac" |
| Lửa đồng đội trong map boss | chưa biết | Tới khi đo: không kích bóng thẳng hàng với nick bạn khi bạn không khiên |
| Số khiên tool kia dùng (5 lần "tshield" / trận / acc) vượt giới hạn Khiên Plus 3 của ITEMS | chưa rõ "tshield" là món nào, số "còn ~" là tool tự trừ | Đo giới hạn ở bước 1 |

### Câu hỏi cho người dùng (trắc nghiệm)

1. Khi săn boss, bot được dùng vật phẩm chủ động không?
   **A** Dùng hết như video (Sâm, Khiên, Khiên Plus, Khiên đội, Đinh, Keo, Bẫy chuột, Kim) · **B** Chỉ Khiên + Kim (để sống), dame bằng bóng thường · **C** Không khiên tay (như chặng né)
2. Mấy nick đi săn?
   **A** 2 nick cùng đánh, đổi vai khi hết Sâm (như video) · **B** 1 nick đánh, nick kia đứng cho đủ người · **C** 1 nick (nếu phòng cho vào trận 1 mình)
3. Boss nào trước?
   **A** Super Fighter (có kịch bản mẫu, map nhỏ) · **B** Dark Hero · **C** Cả hai trong cùng vòng cuộn: gặp con nào đánh con đó
4. Lần đầu gặp mỗi boss?
   **A** Chỉ sống + ghi 3 trận rồi mới đánh (luật cũ) · **B** Đánh luôn theo kịch bản video
5. Phòng cuộn để gặp boss?
   **A** Đại chiến 2 nick, 0 máy, map Rừng 1, kênh Tự do 3 (như video) · **B** Đại chiến kênh 6 đang dùng, map bất kỳ · **C** Golem truy đuổi (đánh quái) · **D** Thử cả A và B, đo tỉ lệ rồi chọn
6. Bộ đồ mang vào trận săn boss (phải kéo thả lại ô)?
   **A** Bộ mới: 1 Nhân sâm, 2 Khiên Plus, 3 Khiên, 4 Kim, 5 Đinh, 6 Keo, 7 Bẫy chuột, 8 Khiên đội (+ Khiên tự động ở ô góc) · **B** Giữ bộ "darkhero", món thiếu dùng qua bảng V · **C** Người dùng tự xếp
7. Nhịp cuộn phòng?
   **A** Nhanh nhất có thể (~3–5 s / lượt như video) · **B** Vừa (~10 s / lượt, nghỉ ngẫu nhiên, giống người) · **C** Chậm (≥ 20 s / lượt)
8. Train né (bot BLUEE đang chạy nền) thì sao?
   **A** Dừng, dồn sức cho boss · **B** Giữ chạy song song khi không cần 2 nick · **C** Chạy né chỉ khi bot boss nghỉ
9. Sau khi hạ boss, ai nhặt vàng?
   **A** 1 nick còn Sâm nhặt (như video) · **B** Cả 2 chia đôi bàn · **C** Không nhặt, cuộn tiếp ngay
10. Chìa khoá Dark Hero (map Bonus 1 phút, giới hạn lượt / ngày)?
    **A** Bot tự vào Bonus nhặt vàng · **B** Để sau
11. Map sàn gỗ chữ "VS" (ghi chú tool cặp gọi là Dark Hero) có phải là map Super Fighter không?
    **A** Đúng, ghi chú cũ nhầm · **B** Dark Hero có cả map đó · **C** Không nhớ
12. Nhân vật khi săn boss?
    **A** Giữ Siêu Lucy / Siêu Thiên Sứ · **B** Đổi nhân vật có tối đa tầm / tốc cao hơn (Sâm cộng theo mức tối đa) nếu có
