# Đi theo ray: tìm đường thẳng trên mạng đường nâng cao · bản thiết kế · 23/12/2026 (lượt 3, bản cuối trước khi code)

Tệp này nói **luật** và **vì sao**. Từng bước dựng, tên hàm, ca kiểm của mỗi bước nằm ở [ke_hoach_noi_ray.md](ke_hoach_noi_ray.md) (đã duyệt cho code). Chọi nhau thì theo khối “ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY” ở mục 3 của CHOT.md, rồi tới các phán quyết của Claude chính, rồi kế hoạch dựng. Hàng H1–H13 tính từ trên xuống, cột C1–C15 tính từ trái sang phải. Còn chờ người dùng: mức đạt của lô 28 (B10) và hai câu A8.

# PHẦN A. Cho người chơi (đọc phần này là đủ)

## A1. Vì sao trong hình thì thẳng mà vào trận lại bừa
Bot đang **tìm đường theo Ô**. Nó tính "đi H5C3 → H5C4 → H6C4", rồi trong từng ô mới tính "đứng lệch chỗ nào", và tính lại gần trăm lần mỗi giây. Thiếu một điều kiện là nó chạy song song ngoài đường. Sửa = viết lại phần đi, không vá tiếp.

## A2. Tìm theo RAY là gì
- Bỏ ô ra khỏi việc đi. Trên sân chỉ còn các **đường cố định** và các **giao điểm**, giống bản đồ tàu điện.
- Bot tính một tuyến, ví dụ: "chạy đường phải của C6, tới giao điểm với đường dưới của H4 thì rẽ phải, chạy tới C9". Rồi chạy đúng tuyến đó.
- **Rẽ ở giao điểm, giữa hai giao điểm chạy thẳng.** Chỉ khác đi trong bốn lúc: phía trước bị chặn hoặc sắp hết an toàn; nhích 6 px sang đường ngay bên cạnh; đi qua giữa một ô (A6); đợi trên đường (A4, A5).
- So hai tuyến thì so **giờ tới nơi** trước. Bằng giờ mới lấy tuyến ít rẽ. Đường ngang và đường dọc ưu tiên như nhau.

## A3. Mỗi ô có đúng 3 đường cố định: trái, phải, dưới
- Mép trên của ô không có đường (bạn đã tự test trong game). Đường là một vạch cố định, bot nhắm đúng vạch đó và được nhích sửa bao nhiêu lần cũng được.
- **Đường trái, đường phải:** cách đường kẻ cột 3 px, nằm trong ô. Đứng đường phải của C6 thì bom rơi C6; nhích 6 px sang đường trái của C7 thì bom rơi C7. Nhích như vậy không phải là rời đường.
- **Đường dưới:** thuộc ô trên. Đứng đường dưới của H5 thì bom rơi H5. Muốn bom rơi H6 thì dùng đường trái, phải hoặc dưới của H6.
- Đường trái / phải né tia chạy theo cột của ô đó. Đường dưới né tia chạy theo hàng của ô đó.
- **Gặp tường, thùng, bom** (đo từ 183 trận đã ghi, hình `tai_lieu/di_ray/luat_va_vat_2.png`). Vật nằm ngay bên cạnh thì mất đường phía đó. Vật ở ô chéo phía trước thì đường chỉ còn tới giữa ô; cứ giữ phím thì game tự kéo người vào giữa rồi chạy tiếp. Bom vừa hiện dưới chân thì chưa chặn, đi hướng nào cũng được. Ra khỏi hẳn rồi thì nó cứng như tường.

## A4. Khi có tia
- Một bên cháy thì vẫn đi trên đường, miễn là đứng đúng vạch. Lệch chừng 2 px về phía lửa là có thể dính, nên lệch là nhích ra ngay. Đừng lao vào góc có ba ô cháy.
- Hai bên cùng cháy thì đứng đó là dính, vào giữa ô cũng dính. Phải chạy dọc đường qua đoạn khác TRƯỚC khi cháy, hoặc đợi tắt ở chỗ an toàn. **Tia không bao giờ là lý do vào giữa ô.**
- **Không đứng yên nữa (bạn chốt 23/12 ~23:15–23:45, thay “dưới 0,1 giây thì đứng”).** Đích nào phải đợi thì não đổi sang đích hoặc việc khác không phải đợi. Ca đặc biệt không còn lối nào, buộc phải chờ: **đi qua lại trên vạch**, quãng dài, không rung tại chỗ, không vào giữa ô. Chỉ đứng khi mọi chuyển động đều không an toàn.
- **Vạch đang đứng bị cụt hai đầu** (ví dụ tường phía trên, lửa phía dưới) mà ô bên cạnh còn trống, phải chờ lửa tắt: **băng qua giữa ô sang ô trống rồi đi qua lại ở đó** (bạn chọn 24/12 ~06:20; công tắc `KET_QUA_LAN`). Đây là chỗ DUY NHẤT việc đợi được qua giữa ô. Lô 28 chưa có luật này nên bot đứng (trận 020128 giây 48,3: 0,73 giây).

## A5. Thả bom, nối bom
- Thả ngay trên đường, không dừng. Ví dụ, muốn thả ở H8C6 từ đường phải C6 thì bot phải thấy chắc bom rơi đúng C6 và còn lối chạy tới một ô sạch rồi mới thả. Phải tránh cả tia ngang của H8 lẫn tia dọc của C6.
- Tới ô nối sớm thì đợi trên đường, tối đa 0,3 giây, cùng kiểu ở A4. Không kịp nối an toàn thì bỏ hẹn, tìm đòn khác.
- **Mục tiêu là lúc nào cũng đang nối** (giữ 2–3 quả gốc nằm lệch giờ). Chưa đo được bot giữ được bao nhiêu phần trận, và bản đầu chưa làm phần này.

## A6. Bốn lý do được rời đường
1. Hai bên đều bị chặn ở đúng đoạn đó. 2. Nhặt món. 3. Chạm máy bị nhốt, dùng Đinh. 4. Rẽ ở giao điểm thiếu một ô (bạn chọn A). Ngoài ra là lỗi và bị đếm.

**Lý do 4 làm thế nào.** Ô chéo có bom, thùng hoặc tường thì không rẽ thẳng trên đường được. Bot giữ phím cho game kéo vào giữa ô, qua giữa ô rồi lên lại đường ngay, **đúng một ô**. Sang tới ô thứ hai là lỗi. Ví dụ trận 100307, giây 42,617: bot chạy trái ở H10, H11C7 có bom, nó bấm xuống rồi chạy giữa C6 qua hai ô liền. Làm đúng thì chỉ cắt trong H10C6, lên đường dưới của ô đó rồi sang đường phải C5 để đi xuống. Đi vòng thì xa thêm khoảng 1,6 ô và ở ca này tính ra là dính.

**Hai việc đã chốt thêm** (nêu ở slide 23/12, bạn không bác). Đường đang chạy bị cụt mà bên kia vẫn trống: đi thẳng qua giữa ô, đếm riêng. Khoan, đẩy thùng, Lò xo bắt bot đứng giữa ô: cho phép, đếm riêng.

## A7. Đang chạy mà đổi đích thì sao
Bot không khoá đích. Ví dụ, địch rời H5C6 thì bot đổi chỗ thả và rẽ ở giao điểm gần nhất còn kịp lái. **Đích đổi lúc đang chạy giữa đoạn thì quay đầu ngay** (bạn chọn 24/12 ~06:20, thay câu cũ “giữa đường chỉ quay đầu khi bị chặn hoặc sắp hết lối an toàn”; công tắc `QUAY_GIUA_DOAN`). Đang cắt một ô thì cắt xong đã; đang chạy thoát thì an toàn trước. Vừa thả bom hoặc sắp lỡ giờ thì xét lối ra ngay.

## A8. Còn hai câu, hỏi khi làm vòng quanh và giữ gốc (sau lô 28)
1. **Đang có 2 quả gốc nằm sẵn, vẫn còn bom trong tay.** (A, đề xuất) thả thêm quả gốc thứ 3 nếu sau đó còn ít nhất 1 quả để nối; (B) dừng ở 2 gốc; (C) thả tới 3 gốc dù hết bom.
2. **Hết thật, chạy quanh đoạn vừa nối.** (A) vòng nhỏ quanh 1 ô, khoảng 0,5 giây; (B) vòng quanh 2 × 2 ô, khoảng 1 giây; (C, đề xuất) đổi qua lại giữa hai cỡ và đổi chiều cho khó đoán.

# PHẦN B. Cho người code

**NỀN** = nhánh `bot-auto`. Mọi file:dòng là của NỀN; `nao_pro/`, `nao/`, `mon/` ở đó không đổi từ `12dc93c` tới `13dc10b`. KHÔNG dựng trên `thu-di-khe-2` (`76d4c56`, bản đánh lô 27): bản ấy sai 17 bàn tay và nối 24,0 % gốc trên bàn cảnh, nền là 35,2 %. Dòng của bản ấy ghi “ở 76d4c56”.

Nhãn: [ĐO] có lệnh / file; [MÃ] file:dòng; [SUY] tính tay; **[1b]** số chạy thử NGOÀI NÃO của gói 1b (nhánh `di-ray`, `27ff8c1`): đích và bom của bot thật, bot ray chưa nối, chưa nhặt, chưa dùng món, chỉnh nhiều vòng trên đúng ba trận lô 27, nên chỉ để tham khảo. Nguồn viết gọn: “va vật” = `tai_lieu/phan_tich/20261223_luat_va_vat.md`; “bàn giao 1b” = `tai_lieu/ban_giao/ray_goi1b_ban_giao.md`; “soi3 #” = `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi3.md`; “kế hoạch” = `ke_hoach_noi_ray.md`. Tên tệp não tính từ `nao_pro/`, `SO_DO.md` ở `do_dac/`.

## B1. Mạng đường
**Toạ độ.** (x, y) = vị trí hình. Ô (c, r) đánh số từ 0, tâm cx = 40c + 20, cy = 40r + 20.

| Vật để tính | Hình | Chỉ dùng cho |
|---|---|---|
| **Thân** | hộp 32 × 15 px từ y + 4 tới y + 19 | TIA. Dính khi tổng diện tích thân trên các ô có tia ≥ 316 px² [ĐO SO_DO L]. |
| **Khung va vật** | ô vuông 40 × 40 px quanh (x, y) | VẬT: tường, thùng, bom, mép sân [ĐO va vật, câu 3]. |
| **Điểm xếp ô P** | (x, y + 4) | nhân vật thuộc ô nào, bom rơi ô nào; mọi hình vẽ theo P. |

**Ba đường của ô (c, r)** (vạch cố định, bot nhắm đúng số này):

| Đường | Toạ độ hình | P cách đường kẻ | Có khi |
|---|---|---|---|
| trái | x = cx − 17 | 3 px, trong ô | ô này và ô (c−1, r) đi được |
| phải | x = cx + 17 | 3 px, trong ô | ô này và ô (c+1, r) đi được |
| dưới | y = cy + 8,5 | 7,5 px, trong ô | ô này và ô (c, r+1) đi được |

Phía trên không có đường: vạch nằm ngay trên đó là đường DƯỚI của ô (c, r−1).

**Luật va vật [ĐO, 183 bản ghi, 2,52 triệu mẫu; va vật câu 1–5].** Khung 40 × 40 không lấn được vào ô có vật nằm sẵn, dù 1 px. Dọc, ngang và bốn hướng như nhau. “Ô bên” là ô kề phía đường đang chạy. Với đường dưới, đó là ô dưới.

| Vật | Ô bên | Ô chéo TRƯỚC | Ô chéo SAU |
|---|---|---|---|
| tường, thùng, bom nằm sẵn, mép sân | **Mất** đường ở cả ô này, và mất nửa đường kề nó của hai ô nối tiếp | Đường **còn tới đúng giữa ô rồi mất**. Giữ phím thì game kéo về giữa làn rồi cho đi tiếp. | **Mất** tới giữa ô. **Từ giữa ô trở đi còn đường**, lên được ngay. |
| bom hiện ra lúc khung đang đè ô của nó (bom mình hoặc bom MÁY), chưa rời hẳn | còn | còn | còn |
| bom đang lăn hoặc bay | CHƯA BIẾT, coi như chặn | CHƯA BIẾT, coi như chặn | CHƯA BIẾT, coi như chặn |

- **Giờ mất khi bị kéo** = quãng lệch / tốc: 8,5 px mất 26 ms, 17 px mất 51 ms ở 333 px/s. Đo thật lệch khỏi phép tính: p5 −17, giữa −1, p95 +8 ms. Chỗ kéo là đúng giữa ô, không phải ở đường kẻ. Lệch 1 px cũng bị kéo.
- **Bom được miễn.** Chỉ cần hỏi: khung 40 lúc này có đè ô của quả đó hơn 1 px không. Đè thì miễn mọi hướng. Hết đè thì quả ấy cứng như tường và không vào lại được (1.598 / 1.598 lần). Khi mô phỏng một vệt, xét lại theo từng điểm: quả đã rời thì chặn phần vệt còn lại.
- **Quả sắp đặt.** Miễn tính ở giờ quả HIỆN, 36–90 ms sau lúc bấm [ĐO SO_DO.md:221]. [SUY] Chạy ngang ra khỏi ô từ đường phải thì khung rời ô sau 23 px, tức 69 ms, nên quả có thể hiện khi khung đã rời và chặn ngay.
- **Trượt sang làn bên** khi ô TRƯỚC MẶT bị chặn còn ô bên phía lệch và ô chéo trước trống [ĐO va vật câu 4]. Ép ngang: lệch xuống từ 1 px là trượt; lệch lên 1–14 px thì đứng, từ khoảng 17 px lại trượt. Ép dọc: lệch từ 6 px là trượt. Vậy đứng đúng vạch mà ô trước bị bịt thì luôn trượt. `mon/di_dung.py:34–44` có kiểu này nhưng không có kiểu kéo vì ô chéo. `mon/thong_so_mon.json` để mức lệch lên 9,5 px, số đo cho khoảng 16; chưa sửa.

**Nút và cạnh.** D là đoạn dọc giữa hai cột, N là đoạn ngang dưới một ô, G là chỗ hai vạch gặp nhau. Mỗi nút mang toạ độ hình, tên vạch, ô chủ và bên của D. Sân 15 × 13 có 182 cặp ô kề ngang (mỗi cặp hai vạch D cách nhau 6 px), 180 cặp kề dọc (mỗi cặp một N), 168 góc (mỗi góc hai vị trí G). Mỗi vạch có thêm một nút ở **giữa ô**, vì luật ô chéo bắt đầu hoặc hết tác dụng tại đó. Tâm ô O chỉ dùng cho khúc cắt, đoạn kẹp, đoạn cụt và lúc nhập đường từ chỗ thật; không nối tự do các vạch qua O. Đổi bên là một đoạn ngang thật dài 6 px, phải kiểm và tính giờ.

Một ô đi được khi nằm trong sân, `San.di` cho qua, không có bom đang chặn và không có lệnh đặt đang chờ trong `cua.cho` (cũng theo luật miễn). Có bom lăn (`cua.lan`) thì mọi ô từ chỗ nó tới ô nó sẽ dừng đều coi như chặn.

**Qua G.** Muốn đi thẳng hoặc rẽ TRÊN ĐƯỜNG qua G thì cả bốn ô quanh G phải đi được. Khi rẽ, gọi ô chung của hai đoạn là Q. Nếu chỉ ô chéo đối diện Q bị chặn, dùng cách A dưới đây. Nếu Q hay một ô kề bị chặn, bỏ khúc rẽ đó.

**Cắt đúng một ô [ĐO va vật câu 4–5].** Lấy s = +1 khi ô chéo ở bên phải Q và −1 khi ở bên trái. Cả bốn ca đều đổi hướng ở đúng tâm Q (cx, cy). Khung không có chỗ dư nào.

| Ca | Ô chéo bị chặn | Rời đường tại | Đi qua | Lên lại đường tại | Ngoài đường |
|---|---|---|---|---|---|
| 1. đang xuống ở đường phía s của Q → rẽ ra đường dưới của Q, chạy hướng −s | (c+s, r+1) | (cx+17s, cy) | (cx, cy) | (cx, cy+8,5) | 25,5 px |
| 2. đang lên ở đường phía s của Q → rẽ ra đường dưới của ô TRÊN Q, hướng −s | (c+s, r−1) | (cx+17s, cy) | (cx, cy) | (cx, cy−31,5) | 48,5 px |
| 3. đang chạy hướng s trên đường dưới của Q → rẽ LÊN đường phía s của Q | (c+s, r+1) | (cx, cy+8,5) | (cx, cy) | (cx+17s, cy) | 25,5 px |
| 4. đang chạy hướng s trên đường dưới của ô TRÊN Q → rẽ XUỐNG đường phía s của Q | (c+s, r−1) | (cx, cy−31,5) | (cx, cy) | (cx+17s, cy) | 48,5 px |

- **Không canh phím để vào giữa ô: giữ nguyên phím đang chạy, game tự đưa vào tâm Q.** Ca 1–3 bị kéo vì ô chéo trước. Ca 4 trượt xuống vì ô trước mặt bị chặn, 31,5 px, 95 ms. Cả khúc chỉ MỘT lần đổi phím, ở điểm lên lại.
- Giờ của khúc = quãng / tốc: 77–88 ms cho ca 1, 3 và 146–167 ms cho ca 2, 4. P chỉ ở trong Q, riêng ca 2 và 4 thêm 7,5 px trong ô trên Q.
- Không cắt ở G đủ bốn ô hay thiếu nhiều hơn một ô. Phải rẽ mà cách A hợp lệ thì dùng A, không đi vòng để né. Không cắt hai lần liền: giữ cờ “vừa cắt” tới khi qua một G đủ bốn ô.
- Không trôi lấn vào vật được, nhưng TIA vẫn phải tính suốt khúc: Q phải không có tia và cả thân phải qua B2.
- [1b] 108 lần cắt mỗi hạt. Quãng thật dài hơn hình: ca 2, 4 giữa 45–47 px, p90 56–58, dài nhất 89. Hạt 1 đo bằng thước: 15 đúng bài, 7 dài quá, **7 sang ô thứ hai, 1 hai lần liền**. Hai số cuối là lỗi, đích 0, chưa đạt. Trận thật lô 26 và 27 chưa có lần nào bấm đúng bài.

**Ca thật 100307, giây 42,617.** [ĐO bản ghi, soi #4a] Bot ở (241,4; 380), bom ở H11C7. Từ 42,657 tới 42,689 game kéo x từ 228,5 về 220, rồi bot chạy giữa C6 tới y = 428 qua hai ô. Cách A đi (237, 380) → (220, 380) → (220, 388.5) → (197, 388.5) → (197, 428.5) → (180, 428.5), tổng 109,9 px. Cách B đi vòng 172,9 px. Trên lịch tia đã ghi, A chồng 0 px² ở cả 290 và 333 px/s; B chồng 330 px² ở 290.

**Đi thẳng giữa ô: hai loại, đều được phép (đã chốt).** *Kẹp*: hai bên bị chặn. *Cụt*: đường đang chạy không thông tới đầu kia dù ô bên còn trống; giữ phím thì game tự kéo vào giữa rồi chạy tiếp. Đếm RIÊNG hai loại, cộng vào phần “được phép rời”, vẫn tính là không ở trên đường. Lên lại vạch từ giữa ô ngay khi ô bên đã mở. Không dùng đường qua tâm để nối hai lần cắt. Khi chọn tuyến vẫn theo CHOT.md:135: trong các tuyến bằng giờ, lấy tuyến đi trên đường được. [1b] kẹp 30, cụt 60 lần mỗi hạt.

**Bom vừa thả.** Đi hướng nào cũng được cho tới khi khung rời hẳn. Không miễn tia, đã rời thì không quay vào, chưa chứng minh được lối ra thì không thả. Bỏ luật cũ “còn dính bom thì chỉ chạy thẳng qua G”.

**Liên thông và ô đặt được: chưa đo lại.** Số cũ trên lô 27 chỉ mô tả ô trống: 89 % đoạn dọc và 88 % đoạn ngang có đường; 78 % góc đủ bốn ô, 18 % thiếu một ô. Không dùng các kết luận “100 % nối được” của bản sáng.

## B2. An toàn trên đường
Tại giờ t, lấy tập các ô q có t thuộc `San.khoang[q]`. **S(x, y, t) = tổng diện tích THÂN đè lên các ô ấy**, mỗi ô tính một lần [MÃ `nua_o.py:74–89`]. Khi di chuyển phải có S < 316 px² ở mọi thời điểm.

**So với giữa ô.** [SUY] Trên đoạn D hoặc N, đứng đúng vạch, một bên cháy cho nhiều nhất 285 (D) hoặc 240 (N); giữa ô mà ô ấy cháy thì 480. Vì vậy giữa ô không bao giờ an toàn hơn vạch cạnh nó. Lập luận này không áp dụng tại G, lúc trôi hoặc cho cả hành trình.

**Biên khi có một bên cháy** [SUY], với đuôi trôi p95 7,1 px:

| Vị trí và phần cháy | S trên vạch, quãng tới 316 | Còn lại sau trôi p95 đã bù |
|---|---|---|
| D, cột chủ cháy | 285; 2,07 px | −2,33 px |
| D, cột bên kia cháy | 195; 8,07 px | 3,67 px |
| N, một trong hai hàng cháy | 240; 2,38 px | −3,22 px |
| G, một cột hoặc một hàng cháy | như D hoặc N nếu tập ô cháy không đổi | tính lại S khi tập ô đổi |
| G, ba hoặc bốn ô cháy | ít nhất 337,5 | đã dính, phải ra trước khi tia bật |
| Trong khúc cắt | Q cháy thì tới 480 | xét thêm giờ kéo dài hơn phép tính |

Biên âm thì không cho rẽ với hướng trôi ấy trong lúc tia đang bật. Thử vào sớm để ổn định, đổi bên, đi dọc tới đoạn khác hoặc đợi. Không cấm cả đường vì một bên cháy. [1b] `kiem` nay bác tuyến nếu trôi 5,6 px là dính; ca 095952 giây 38,29 không còn ở hạt 5.

**Vùng nguy.** Hai ô đối diện qua D của cùng một hàng cháy: nguy trong ±17,6 px quanh y = cy − 11,5. Hai ô đối diện qua N của cùng một cột: ±14,9 px quanh cx. Tại G có ba ô cháy, phải vào sâu Q sạch: đi dọc hơn 5,12 px (thân đè Q 13 px) hoặc 1,13 px (19 px); đi ngang hơn 8,87 hoặc 2,87 px; cộng thêm quãng trôi ngược. Không dùng một bán kính chung cho G.

**Kiểm suốt tuyến.** Chia vệt tại mọi lần đổi phím, đổi trục, đổi tốc, bắt đầu và hết kéo hay trượt, đổi ô, mỗi lúc cạnh thân x ± 16, y + 4, y + 19 qua đường kẻ, và mọi giờ bật, tắt tia. Kiểm cả hai phía mỗi mốc. Giữa hai mốc S tuyến tính nên lấy hai đầu. Vị trí chưa chắc thì bao bằng hình chữ nhật [MÃ `duong_nc.py:90–107,520–560`]. Không lấy mẫu cách vài px.

**Dư 30 ms khi đi qua.** Mọi chỗ sẽ cháy mà thân chỉ đi QUA đều phải ra trước giờ cháy ít nhất 30 ms [MÃ `nao/thong_so_choi.json:4`]. Giữa hai đợt phải đợi đợt trước tắt hẳn. Chỉ bỏ dư này ở sân gấp.

**Điểm đợi và điểm trú** cùng một phép thử vị trí: S < 256 tại điểm, xê theo sai số 3–4 px vẫn S < 316 [MÃ `nua_o.py:26–27,79–89`], với mọi đợt tia trong lúc ở đó. Ví dụ, 240 đúng vạch N nhưng xê 3 px thành 336 nên không đạt. Đợi là cho vừa giờ; trú là để sống qua một đợt tia khi không đi tiếp được. Cách đứng và nhích ở B6. Trú xong phải còn lối đi tiếp. Không đưa thân về giữa ô vì tia.

**Chọn bên D.** An toàn trước. Muốn đặt bom thì dùng bên thuộc cột định đặt. Chỉ một cột có tia thì ưu tiên vạch của cột sạch. Còn lại lấy bên gần theo hướng tới. Đổi bên cần khoảng 49 ms ở 290 px/s, chưa kể nhịp đọc.

**Trôi đo được** (lô 26 + 27, tốc 10) [ĐO `ray_do_troi`]:

| Việc | Số |
|---|---|
| Chạy thẳng một phím, lệch vuông góc | dọc: 93 % không đổi, p95 2,8 px; ngang: 90 %, p95 4,0 px |
| Rẽ, trôi thêm theo phím cũ | giữa 2,7 px, p90 3,0–3,3, p95 6,6–7,1 (2.250 lần) |
| Giả lập rẽ vào đường dưới, bù 1,5 px | 79 % vào trong ±2,4 px, 15 % quá, 6 % thiếu |
| Rẽ vào đường trái / phải, bù 2,7 px | 0,1 % quá 8,07 px; 6 % lọt sang đường của cột bên |
| Nhích một nhịp phím | giữa 3,0 px, p10 0, p90 5,3 (438 lần) |

`San.cham` dùng ngưỡng 266 và còn xét `o_trung` [MÃ `nao/duong.py:76–79,95–117`]. Không dùng nó để kết luận cho phím của ray; các cửa cũ và cửa món thì giữ nó.

**Thoát chữ thập của chính quả vừa thả.** [SUY] Thân còn đè hàng bom 6 px thì trước khi đổi bên D là 363 px², sau khi đổi là 309 px². Từ y = cy trên vạch dọc của cột bom phải đi lên 33 px rồi đổi bên 6 px, tức 39 px, 117–134 ms chưa tính trễ. Đây là ví dụ; mỗi lối phải tính từ thân thật.

## B3. Tìm đường có giờ
**Sân.** Lấy đúng sân của `CuaPro.moi_nhip` [MÃ `cua_pro.py:115–127`]: Đinh, Bóng điều khiển, kích sớm, bom lăn, thùng vỡ, nổ lây, tia thật, khiên, trễ mạng và lệnh chờ `cua.cho` đều đã ở trong đó. Không cộng trễ mạng lần nữa. Khi mạng trễ, `cua_pro.py:124–125` tự bỏ phần trễ nếu tìm theo ô không còn lối. Khi ray bật thì hỏi ray trên sân đủ trễ trước; ray còn lối thì giữ sân đủ trễ. Thứ tự bỏ biên: sân thường đủ trễ → sân gấp đủ trễ → mới hạ trễ (`tre_bo`, cấm đặt). Ngưỡng 316, vật cản và tầm bom không bao giờ bỏ.

**Ray trả lời ba câu hỏi, không dựng bản đồ cả sân.** Lý do là giờ tính [ĐO, hai phép độc lập: kế hoạch mục 0, soi3 #54]: não nền đã hỏi đường khoảng 3 lần mỗi nhịp, mỗi lần 0,5 ms; cả bản đồ theo ray mất 4 ms.

| Câu hỏi | Dùng ở đâu |
|---|---|
| Đi tới đích này bằng phím nào? | lái |
| Từ đây còn lối tới một Ô SẠCH không, dư bao nhiêu? | cửa đặt, cứu nguy |
| Tới từng điểm bấm của ô nối lúc nào? | vòng nối |

**Bốn câu trả lời, không được trộn:** CÓ tuyến; KHÔNG TỚI (đích này vô nghiệm hoặc lỡ hạn, vẫn còn lối sống khác); HẾT LỐI (đã xét hết); DỞ (hết trần nút, chưa kết luận). DỞ không bao giờ được coi là HẾT LỐI.

**Trôi phím là một tham số (soi3 #58).** Hỏi “bấm ngay bây giờ” thì tính phím cũ còn trôi. Trôi = 0 khi nơi gọi đã đẩy thân đi trước (`nao/cua.py:94–99`, `cua_pro.py:149–156,499–503`, `nao_pro.py:2074`) hoặc đặt `san.now` ở tương lai (`cua_pro.py:452,506,552,572,604,620`, `nao_pro.py:366,744,1177`). Hai sân không dùng chung bộ nhớ khe, kể cả sân sao chép nông (`cua_pro.py:413`, `nao_pro.py:399`).

**Cách tìm.**
1. Bắt đầu từ x, y, giờ mẫu và phím thật. Kiểm đường nhập. Không nối tắt tới G đầu.
2. Mỗi trạng thái giữ nút, bên, hướng vào, khe giờ an toàn, cờ vừa cắt, giờ tới, bom đang được miễn. Khúc cắt là một cạnh liền 25,5 hoặc 48,5 px. Khi xét an toàn chừa thêm 27 ms cho mỗi lần kéo; số đo cho thấy khoảng 10 ms có thể đủ nhưng chưa thử hạ.
3. **Lọc rồi mới so.** Chỉ xét tuyến sống và kịp hạn. So giờ tới, kể cả phần đợi. Bằng giờ mới so số rẽ, rồi giữ hướng hiện tại, rồi ít đoạn có một bên cháy. Ngang và dọc ngang quyền.
4. **Tới sớm thì đợi trên đường (B6), không đi đường dài hơn cho vừa giờ.** [1b] Chỉ 6 / 268 lần có vòng về kịp. Hẹn nối đợi tối đa 0,30 s cộng dồn, kể cả khi đổi nút hay tìm lại; hơn thế thì bỏ hẹn.
5. Tới điểm đặt chỉ là xong lượt đi. Phải còn lối ra sau khi thả, tới một ô sạch. Trước khi vào một ô, xét cả trường hợp các bom đang đếm làm mất nốt lối ra. [1b] Ca 095952 giây 173,73 vào H10C10 rồi bị bịt là do bom của bot thật; bỏ các quả ấy thì 0 / 160 lượt dính. Dùng bản đã bỏ làm ca kiểm.
6. Dừng: có hẹn thì bỏ lượt tới sau hạn; không hẹn thì sau đợt tia cuối chỉ giữ lượt sớm nhất tới mỗi trạng thái.

**Trần đếm bằng số nút, không bằng đồng hồ**, để chạy lại ra y hệt. `ray.py` không tự gọi `time`. Giờ cho phép từng loại câu hỏi: kế hoạch mục 4. Dở thì nhịp sau tìm tiếp; vật cản đổi, có đợt tia mới hoặc lịch xê quá 20 ms thì bỏ phần dở. Mỗi nhịp vẫn kiểm sống tuyến đang chạy. Tuyến chết thì tìm chỗ sạch ngay trong nhịp, không giữ.

| Giờ tính mỗi nhịp của ray, ngoài não | p50 | p99 | lớn nhất | nhịp quá 5 ms |
|---|---|---|---|---|
| Gói 1 | 0,27 ms | 12,3 | 89,6 | 3.565 / 161.875 |
| Gói 1b | 0,18 ms | 1,91 | 11,9 | 80 / 161.875 |

Cổng để nối là **p99 kèm số nhịp quá 5 ms**, không phải riêng số lớn nhất.

**Chưa đo lại** (số của bản mẫu cũ, không dùng làm nền): ray tới chỗ thả sớm hơn 11 ms ở giữa nhưng p90 chậm 104 ms. Số mới hơn, đo trên não nền [ĐO kế hoạch mục 0]: ray tới ô NỐI trễ hơn đường ô quá 50 ms ở 20–28 % số nhịp. Vì vậy hẹn nối phải nhận theo giờ ray (B7.6).

## B4. (đã chuyển xuống PHỤ LỤC: giữ đích, TẠM GÁC)

## B5. Đích đổi, giữ tuyến
- **Đích tự do.** Bộ chọn việc đổi đích mỗi nhịp cũng được. Đang giữa đoạn thì giữ hướng, rẽ ở cơ hội gần nhất còn kịp.
- **Điểm chốt** là chỗ cuối cùng còn chọn được lối khác. Rẽ thường: điểm bấm đầu tiên. Cắt: điểm RỜI ở B1, sớm hơn G 8,5 / 31,5 / 17 / 17 px cho ca 1–4, vì qua đó game tự kéo dù chưa bấm.
- **Chọn nhịp rẽ:** (a) bỏ nhịp làm thân dính hoặc mất đường lui; (b) trong phần còn lại lấy nhịp đưa thân vào đúng vạch đích; (c) trong số ấy chốt nhịp muộn nhất. Không còn nhịp nào ở (b) thì lấy nhịp vào gần vạch nhất rồi sửa. Đã hụt thì loại lối đó.
- Trước khi vào đoạn phải có đường ra, xét cả đoạn cụt, mép sân, hai G khuyết liền.
- Đổi đích trong khúc cắt thì đi hết khúc. Q hoặc ô kề bị bịt, mất đường ra hay thân sắp chạm tia thì huỷ ngay, tìm lui từ chỗ thật.
- **Chỉ hai mã được phá khúc đã chốt:** `nguy` (giữ tới nhịp sau thì không còn quay kịp, tính cả trễ phím 28,5 ms) và `chan` (đoạn hoặc lối ra bị bịt). Hẹn gấp không được quay đầu giữa đoạn. Lối thoát ngay sau khi bấm bom thì được ưu tiên, không đợi G.
- **Kiểm sống ở mọi nhịp**, tách khỏi việc tìm lại tuyến. Tìm lại khi lịch xê quá 20 ms, có đợt mới, mất đoạn, tới trễ quá 40 ms, lệch quá 6 px hoặc đổi tốc. Các mốc này không được dùng để hoãn kiểm sống: xê 19 ms cộng chậm 39 ms đã mất 58 ms mà chưa chạm mốc nào.
- [SUY] Đổi đích ngay sau chốt thì tệ nhất đợi thêm khoảng 48 px, 153–194 ms.

## B6. Lái
- Chạy một trục. Bấm phím mới trước khi nhả phím cũ [ĐO SO_DO.md:50–51]. Luôn giữ ít nhất một phím, trừ lúc bị kẹt (mọi chuyển động đều không an toàn).
- **Bám đúng vạch là ưu tiên thứ hai, ngay sau an toàn.** Được nhích sửa bao nhiêu lần cũng được, không tính giá đổi hướng, không đợi còn quãng thẳng dài.

| | Sửa để SỐNG | Sửa để BÁM VẠCH |
|---|---|---|
| Khi nào | lệch quá **1,5 px về phía ô đang hoặc sắp cháy**, hoặc sai bên D mà cột ấy sắp cháy | lệch quá ngưỡng bám vạch, phím cũ đã hết trôi (quá 28,5 ms từ lần đổi phím), hai mẫu liên tiếp cùng phía |
| Làm lúc nào | ngay nhịp đó | nhích một nhịp, đợi thấy vị trí mới qua hai mẫu rồi mới nhích tiếp |
| Vì sao | N: 240 + 32 × 1,5 = 288, lệch 2,4 px là 316,8 | thước chỉ nhận lệch trong 2,3 px ở đường dưới |

- **Ngưỡng bám vạch phải ≤ 2,0 px**, tức nhỏ hơn dung sai của thước. Người sửa `ray.py` chọn số bằng đo; người soi đề xuất 1,5. Giữ luật đợi hai mẫu, vì một lần nhích đi giữa 3,0 px, p90 5,3 px nên nhích liền tay sẽ lắc qua vạch.
- **Nhích nhiều có giá.** [1b] Quãng “lên đường từ ngoài” tăng từ 1.804 lên 5.625 px vì trôi quá tay lúc đảo phím. Đây là chỗ mất % trên đường trực tiếp, phải giảm trước khi nối.
- **Khi cắt:** giữ phím cho game kéo, bấm một lần ở điểm lên lại. Đang bị kéo thì không tiến theo hướng phím; đừng coi là kẹt, đừng gọi gỡ kẹt.
- **Bù khi rẽ:** nhắm sớm 1,5 px vào N, 2,7 px vào D. Chưa đo lại.
- **Đợi (người dùng chốt lại 23/12 ~23:15–23:45, thay bản ~16:00).** Áp cho đợi tia, đợi giờ nối và trú:
  1. **Não tránh đợi trước:** đích phải đợi thì đổi sang đích / việc khác không phải đợi (ray báo qua `Tuyen.phai_doi`, `Mang.toi_doi`).
  2. Ca đặc biệt không còn lối nào, buộc chờ (kể cả dưới 0,1 giây): **đi qua lại dọc vạch, quãng dài nhất còn an toàn và vừa giờ**; không đứng, không vào giữa ô. Ghi log `ray_cho_buoc`.
  3. Đợi trong ô nối thì P không được ra khỏi ô và cách mép ít nhất 2 px.
  4. Không có quãng nhích nào an toàn mà điểm đứng đạt B2 tới khi tia tắt: được đứng, ghi riêng. An toàn thắng luật nhích.
- [1b] Đợi thật trên đường 69,6 → 68,1 trên 370 s, tức 18 % giờ: khe tia 13,4 s, trú 8,7, bị tia vây 14,2, đứng hoặc lắc 9,7, nhích quanh đích 27,0. Đổi cách lái không làm giảm được. Muốn giảm thì não phải chọn đích không phải đợi; **chưa làm ở bản đầu**.
- **Hướng (0, 0) chỉ là mất phím khi bot đang giữ phím (soi3 #63).** Đang cố ý đứng thì không được bỏ khúc đã chốt.
- Mẫu cách nhau quá 30 ms hoặc tốc vừa đổi trong 0,3 s thì không bắt đầu cắt [MÃ `duong_nc.py:50–51`]. Bị chậm mà căn mất quá 0,15 s thì bỏ lần căn: 125856 giây 89,55 căn 21 px mất 350 ms rồi bí.

## B7. Nối vào não

### B7.0. Kiến trúc: lớp con, cắm ba chỗ
Đã chốt 23/12 ~16:25. Tệp mới `ray_nao.py` có `NaoRay(NaoPro)` và `CuaRay(CuaPro)`. Khoá tắt thì vòng chơi tạo `NaoPro` như cũ, code ray không được nạp. Không cắm ray vào lớp sân cho mọi lần hỏi đường, không viết lại cả nhịp quyết định, không có sổ nháp.

| Chỗ cắm | Ray làm | Não cũ vẫn làm |
|---|---|---|
| **A. Lái** | đổi (việc, đích) thành phím; duyệt phím; tìm lối trước khi cứu nguy | chọn việc, chấm điểm, bản đồ `kq` theo ô |
| **B. Cửa đặt** | thêm lối thoát trên ray vào sân THỬ; xác nhận lối ấy trước khi cho bấm | suất, ô bom, máy thả ngay, đếm ô thoát, hạn |
| **C. Vòng nối** | giờ tới ô nối, điểm bấm, cách đợi | chọn gốc, chọn vòng, lịch, giờ bấm |

Một nhịp khi bật, tên hàm đè và số dòng: kế hoạch mục 1. Vì sao được: NỀN chốt phím trước rồi gọi `_dat` đúng một lần với phím ấy [MÃ `nao/viec.py:204–217`], nên không có chuyện thử nhiều cặp phím và Space rồi phải hoàn tác.

### B7.1. Luật chung khi ray bật
- **Bật** khi khoá bật và sân còn ≤ 14 thùng, giữ tới hết trận. `self.pha` “farm / xen / danh” là chuyện khác, không dùng để bật.
- **Hẹn và quả đang dở lúc chuyển 15 → 14 thùng:** hẹn chưa bấm thì tính lại giờ tới bằng ray, không kịp thì bỏ. Đã bấm thì tìm lối thoát trước. Đang bay, Đinh lướt, món lệch thì để bài ấy làm hết rồi ray nhận từ chỗ thật. Không mất quả đã bấm, chủ phím luôn đúng một.
- **Đổi trận:** `xoa()` của NỀN không xoá `q_cu`, `cho_tha`, `giu_mat`. `NaoRay.xoa()` phải xoá cả ba và trạng thái ray.
- **`kq` vẫn theo ô, `kq.i0` vẫn là ô của thân.** Ray chỉ THÊM lối vào `kq` khi thiếu. Khoá nút thêm vào phải để `nao/viec.py:122–124` và `nao_pro.py:698–704` đọc đúng: hai nơi ấy lấy phần dư của khoá làm số khe của `San.khoang` (soi3 #57).
- **Cứu nguy:** chỉ vào khi ray trả HẾT LỐI, kể cả trên sân gấp, hoặc khi `HetLoiNem`. Rồi mới tới đá bóng, nhảy, khiên như cũ. Cách cứu cũ `_cuu_diem` (1120), gồm cả điểm giữa ô, là lưới cuối: mỗi lần dùng ghi `cuu_cu` và **đếm là lỗi**.
- **Lối thoát sau khi thả phải tới một ô SẠCH**, không tính chỗ trú một bên cháy (đã chốt). Hệ quả: đang giữa vòng nối mà chỉ còn chỗ trú thì rút, không bấm quả kế. Nối tiếp từ chỗ trú (`_noi_tiep`, 1888) **chưa làm ở bản đầu**; muốn làm phải sửa cả `vong_noi.py:294–296` và cửa thả (soi3 #59).

### B7.2. Duyệt phím
Mọi phím, kể cả phím dự phòng, giữ nguyên, nhích và gỡ kẹt, phải qua đủ các phép dưới đây. NỀN `_diem_chot_huong` (1417–1443) vẫn trả lại phím đã bị bác khi mọi phím tránh đều hỏng; ray không được làm vậy.

1. Phím của ray: tuyến còn sống từ x, y, giờ và phím thật, và quét phím `_mot_quet` (1698) dưới 316 px².
2. Phím khác: ô tới đi được theo khung 40, quét dưới 316, và từ chỗ sẽ tới còn tuyến thoát.
3. Quét gồm mọi lúc nhả phím cũ từ 0 tới 28,5 ms, giữ hết nhịp rồi trôi khi nhả, tốc tới 333,8 px/s [MÃ `duong_nc.py:491–560`]. Thử thêm trường hợp ô trước mặt vừa bị bịt làm thân trượt vào tia [MÃ `duong_nc.py:563–589`], và trường hợp bị kéo về giữa ô vì ô chéo.
4. **Phím đã bị bác thì không được thả bom kèm nó.** Khi mọi phím đều bị bác mà chỗ đứng sạch, `nao/viec.py:208–217` vẫn gọi `_dat` với phím vừa bị bác rồi ghi `da_bam_space`, trước khi `_khong_di_bua` kịp đổi phím. `NaoRay._dat` phải trả “không bấm” trong ca này, nếu không sẽ có bom chờ ảo.
5. Từ chỗ sạch chỉ được vào chỗ sắp cháy khi tuyến có quyền đi qua, dư 30 ms, và không xuyên tia của bom mù giờ hoặc đang bay (`cam_qua`).

**Chưa làm ở bản đầu, thành gói riêng** (lỗi sẵn có của NỀN, không do ray): quả giả có giờ hiện và chủ bom; nổ lây không kéo quả chưa hiện [MÃ `cua_pro.py:279`, `nao/nguy.py:90–94`]; `san_them` (411) kéo nổ cả chuỗi; máy đi thêm 0,2 s rồi mới thả thì quả hiện sau 250 ms chứ không phải 50 ms (423, `nao_pro.py:926`). Khi làm, nhớ `diem_toi` (433) gọi tiếp `nao/cua.py:66–72`, hàm ấy đọc thẳng `self.san`; không sửa `nao/` thì phải chép cả thân hàm (soi3 #67).

### B7.3. Ô thả và cửa đặt
[MÃ `nao/duong.py:27`, `cua_pro.py:130–190`] `o_cua` lấy hàng theo y, bom rơi theo y + 4. Ô của P trong cả quãng chốt phải trùng ô định thả và `o_cua` lúc bấm.

| Ô thả | Điểm trên ray |
|---|---|
| Ô A khi đi ngang | y = cy + 8,5. P cách biên hàng dưới 7,5 px. |
| Ô A khi đi dọc | x = cx ± 17. P cách biên cột 3 px. Muốn thả cột bên thì đổi sang vạch của nó, cách 6 px. |
| Hàng kế khi đi xuống | Chỉ bấm khi cả y lẫn P đã sang hàng và đủ biên 2 px. |
| Ô ngay dưới khi đang đi ngang ở A | Không nhích xuống để đặt. Dùng đường của chính ô muốn đặt. |
| Đang trong khúc cắt | Không đặt. |

- **Trên vạch dọc** thân lệch 17 px, quá hộp 12 và 15 px của cửa. Dùng lối có sẵn: `cua.tren_duong` tính từ thân thật mỗi nhịp, và `bom_chac` đạt [MÃ `cua_pro.py:163–168`].
- **Hỏi cả hai chiều, khoá `cua`.** Cửa ô bác vì hết lối mà ray còn lối tới ô sạch, đủ đúng mức dư cũ, thì cho. Cửa ô cho mà ray hết lối thì bác. Đây là chỗ DUY NHẤT nới cửa an toàn so với NỀN. Hết đường hoặc dính sau khi thả tăng thì tắt khoá và báo.
- Giữ mọi cửa còn lại: suất, trùng ô, nghỉ giữa hai Space, dữ liệu cũ, dư 0,15 s và 0,04 s, ô bom có thể rơi ở ô kề (`thu_ke`), `_duyet_sau` (2090), `_bit_duong`, `_bit_sau_tha`, `_bit_duoc`, `_bi_bit_cuoi`, `song_neu_may_tha`. `_ra_bi_khoa` và `_tui_lua` **không có tác dụng ở NỀN** vì `ra_chac` và `tron_diem` đang tắt; không bật ở gói này.
- **Đếm ô thoát giữ nguyên** [MÃ 621–635, 2140–2146]: số ô sạch tới được trong sáu bước, tránh ô sát máy, khi có máy trong 7 ô. Không thay bằng đếm ô dọc một tuyến.
- `_thoat` (`nao/viec.py:61`) và `_thoat_noi` (557) vẫn lọc việc theo ô như cũ. Chỉ ghi số lần chúng loại một việc mà ray còn lối (soi3 #66).
- **Quét ô bom theo tuổi mẫu thật: chưa làm ở bản đầu.** NỀN xét 36 ms với mẫu cũ 6 ms. Lô 27 có 56 / 254 lần bấm mẫu cũ hơn 6 ms, p95 8,04. Chưa có quả nào rơi sai được xác nhận vì lý do này.

### B7.4. Cửa món
Giữ mọi cửa món [MÃ `cua_pro.py:461–620`]: kích có thể thành đặt thường, qua ranh thử cả hai đầu, giữ mặt 50 ms sau khi ném, khiên đã xác nhận, đường ra của từng kiểu Đinh. Lô 28 chấm bằng bảng món, nên phải sửa **điều kiện vị trí** lúc mở đòn, khoá `mon`:

- Bóng điều khiển đòi thân lệch ≤ 15 px [MÃ `mon_danh.py:661,699`]; đường dọc lệch 17 nên không bao giờ mở được. Khi ray bật: cho mở từ trên vạch nếu `bom_chac` đạt.
- Đinh khiên đòi ≤ 8 px [MÃ `mon_danh.py:715`]; đường nào cũng không đạt. Khi ray bật: cho mở khi lệch ≤ 18 px, rồi bộ lái cũ đưa thân về giữa ô (lý do 3). Khiên bị ăn bớt khoảng 51 ms vì đi thêm 17 px.
- Đo số lần mở và kết quả từng món trên bàn có món. Không được kém NỀN.

### B7.5. Ai lái việc nào
| Việc | Ai lái ở bản đầu |
|---|---|
| Né, múa, đòn lẻ, nhặt, farm ≤ 14 thùng, nối | ray, khoảng 96 % giờ pha đánh theo số phát lại lô 27 |
| Chạm máy nhốt, Đinh khiên, `ra_kip`, khoan, ném, đẩy thùng | `_huong0` cũ (1195), đếm riêng vào phần rời đường |
| Đinh lướt, ném và kích lệch, đang bay | bài cũ, trả phím trước khi tới `_huong` |
| Rút chắc, quả chen, bịt lối, giữ mặt ném | logic cũ chỉ đổi ĐÍCH, ray lái tới đó |
| Sân > 14 thùng | toàn bộ cách cũ |

- **Giao:** đổi sang việc cũ lái thì ray bỏ tuyến. **Nhận:** dựng tuyến từ x, y, phím thật, không giả định đã về tâm, hết trôi hay hết tia. Sau quả đã bấm, lối thoát được lái trước mọi việc khác. Ghi mỗi lần đổi chủ.
- **Nhặt:** đi qua vạch của ô món trước. Lệch dọc 8–16 px nhặt 76 / 77 lần, lệch ngang 14–20 px 26 / 28 [ĐO `ray_do_nhat`]. Đã đi qua mà món còn thì mới rời vạch lấy món. Mốc “đã đi qua” chưa đo; bản đầu dùng “thân đã ra khỏi vùng nhặt”.
- **Việc game bắt đứng giữa ô** (khoan, đẩy thùng, Lò xo, `ra_kip`): **đã chốt**, cho phép và đếm riêng đúng phần đó.
- **Chạm:** chép `_cham_duoc` (B7.8), chỉ có hiệu lực trong `NaoRay`.

### B7.6. Nối trên ray
Lô 28 chỉ đánh khi phần này đã chạy trên ray (đã chốt). `VongNoi` giữ hẹn, giờ bấm và lịch hai quả; ray giữ đường.

- **Nhận hẹn theo giờ tới của ray.** Ray không tới kịp thì KHÔNG nhận, tìm vòng khác. Không cắt về giữa ô để kịp.
- **Bỏ hiệu chỉnh 14 / v** khi đã dùng giờ ray: `mep` ở `vong_noi.py:160`, dùng ở 161 và 173; và 297, 299.
- **Hỏi và bấm cùng một tư thế (soi3 #60).** NỀN tắt cả năm công tắc `tha_khe`, `tron_diem`, `ra_chac`, `hen_chac`, `bang_chac` [MÃ `thong_so_pro.json:18`]. Vì vậy cửa hỏi trước đang tính từ chỗ cách tâm 9 px (`cua_pro.py:454`) còn bot sẽ bấm ở vạch cách tâm 17 px. Khi ray bật, `_dung_noi` (268) và `diem_cho_tha` (273) luôn trả điểm bấm trên vạch, không phụ thuộc `tha_khe`, và câu hỏi thoát hỏi bằng ray. Có điểm ấy rồi thì bỏ lần hỏi lại từ gần tâm ở dòng 262 (lúc `tha_khe` tắt, code dừng ở 260 nên dòng 262 vốn không chạy). Bốn công tắc kia vẫn tắt.
- [ĐO kế hoạch mục 0] Từ cùng điểm trên ray, hỏi thoát theo ô chỉ còn 67–74 % quả đủ dư, hỏi theo ray còn 82–87 %.
- **Vòng hai quả:** giờ tới ô đầu theo ray; quãng giữa hai điểm bấm là một tuyến trên sân đã có quả 1. `_dau_ban` (94) thêm ô và giờ từng lệnh chờ, và giờ nổ. Giờ nổ dự báo trôi theo đồng hồ trong khoảng 0,1 giây cuối (`nao/ban.py:56`), nên phải so theo giờ nổ gốc hoặc chỉ coi là đổi khi sớm lên quá 20 ms; làm tròn 10 ms suông thì lịch bị duyệt lại liên tục đúng lúc sắp bấm.
- **Không mở thả lệch khi ray lái** (đã chấp nhận). Quả cuối sát tụt quá 2 điểm thì DỪNG và báo.
- **Quả chen:** giữ `_chen_duoc` (2056) như cũ. Đo số lần bỏ hẹn sau khi chen. Bắt buộc có một vệt liền chen → ô hẹn → thoát: **chưa làm ở bản đầu**.
- **Vòng quanh đoạn vừa nối, giữ 2–3 gốc: chưa làm ở bản đầu.** Hai câu A8 hỏi khi làm. Tới đích mà chưa có việc mới thì nhích trên đường theo B6. Vào lại ô vừa rời trong 1 giây mà không phải đợi, trú hay `nguy` / `chan` thì đếm là chạy lặp.

### B7.7. Gửi phím
NỀN chưa xác nhận lệnh đã gửi thật. **Chưa làm ở bản đầu**; lệnh bị nuốt tự hết hiệu lực sau 0,25 giây như nay. Khi làm thì xem các nơi có thể đổi hoặc nuốt phím sau `quyet`: `vong_pro.py:291–318` (nhả 0,4 s để thử người dùng), `mon/bang_v.py:31–40` (bảng V mở thì nuốt hướng, Space, món), `vong_pro.py:349–353` (nhả rồi giữ lại; món gửi sau Space), `nao/choi.py:127–136`. Bản đầu chỉ cần: nhận lại tuyến từ mẫu thật sau mỗi lần mất phím, và gọi `self._dat` qua bản đã bọc ở `mon/bang_v.py:129–149`.

### B7.8. Lấy gì từ `thu-di-khe-2` (dòng ở 76d4c56)
| Mục | Xử lý |
|---|---|
| `_cham_duoc` (`nao_pro.py:1252–1264`) và 6 ca `kiem_pro.py:2348–2354` | **Chép** ở bước 3 của kế hoạch. 060749 giây 156,4: 123 ca, dính 2 → 0. Sửa chỗ trả True ngay khi có khiên: phải kiểm cả đường ra sau khi hết khiên. |
| `keo_px` (`duong_nc.py:665–671`), `_duyet_keo` (`di_khe.py:107–127`) | Nghĩa vụ: tính quãng kéo rồi kiểm lại đường. `ray.py` đã tính kéo theo luật B1; phím không do ray sinh cũng phải tính (B7.2). |
| `CAN_LAU`, phanh trước ranh ô, so đi tiếp với sửa lệch khi dư mỏng (`di_khe.py:21,75–104,198–211`) | Nghĩa vụ, đã ghi ở B5, B6. |
| `_kip_goc_hai`, `duong_co_khe` có `lech`, `_can_goc`, `huong`, `_duoi_chay`, các ca bàn tay đã sửa, `cham/` | Không chép: vá cho cách đi cũ, hoặc cũ hơn NỀN. |

Nghĩa vụ nào người dựng bỏ thì ghi vì sao trong bàn giao.

## B8. Phần lái cũ thôi dùng trong pha đánh
Khi ray lái một việc, các hàm dưới đây không được gọi. Khoá tắt, pha farm và các việc cũ lái vẫn dùng. Dòng ca gốc là của `kiem_pro.py`. **Ca gốc không tự kiểm được ray**: nhiều ca đòi lệch 12, 19–20, 11,5 px hoặc chạy giữa ô. Chỉ dùng lại tình huống. Không sửa, không xoá ca cũ.

| Nhóm hàm [MÃ] | Nghĩa vụ phải còn khi ray lái | Tình huống gốc |
|---|---|---|
| Chọn làn: `_huong_nc` 1278, `_huong_diem` 1445, `_dnc_can` 1919, `_doi_duong` 1672; `duong_nc.py` 211, 234, 377, 455, 460, 592, 665 | kẹp một bên hay hai bên; hàng dưới xét theo giờ; một cột cháy vẫn chạy tiếp; không căn khi chậm | 959–961, 1042–1047, 1206, 1258, 1648–1660, 1752–1756, 2009 |
| Chốt phím: `_diem_chot_huong` 1417, `_thu_khe` 1652 | phím nào cũng qua quét và thử bịt trước mặt | 1026, 1253–1264, 1989–1992 |
| Giờ tới: `_diem_gio_tha` 1379, `_tra_ban` 1616, `_tra_vong` 1622, `_gio_hop` 1633, `_hen_lai` 1662; `duong_nc.py` 320, 339, 347 | tính trôi mỗi góc, không cộng lại quãng vào vạch, hẹn xen việc vẫn đúng hạn | 1617–1629, 1799–1800, 1869, 1997 |
| Đợi: `_lac_khe` 1244, `_thang_noi` 1255, `huong_dung` 120; `duong_nc.py` 188, 631 | không trượt, không đá nhầm bóng, giữ đúng ô bom | 1018, 1254, 1416, 1826, 2053, 2061 |
| Thả lệch: `_huong_lech` 2285, `_san_sang_lech` 2299 | không đòi nhả hết phím để bấm | 2053, 2082 |
| Chỗ trú: 1755–1870, 1899–1916 | vùng đứng và trôi qua phép thử B2, giữ tới khi tia tắt, máy áp sát thì xét lại | 1474–1498, 1533, 1566, 2045–2050 |
| `nao/giu_phim.py:16` `chon_huong` | hướng lấy từ tuyến, không về giữa làn trước khi rẽ | 2184–2190 ở 76d4c56 |

Vẫn dùng: `_truot_tia`, `_phim_duoc`, `_mot_quet`, `quet_phim`, `truot_vao_tia`, `di_dung.truot`, `nua_o.chong`, `CuaPro.bom_chac`. Không khôi phục `_duoi_chay`.

Cảnh hay được nhắc mà NỀN chưa có ca bàn tay: 145019, 150751, 132359, 153220, 070605, 114418, 130312. Không ghi là “đã canh” khi chưa dựng ca.

## B9. Tệp và khoá
- `ray.py`, `lai_ray.py`: của gói 1, đang được sửa riêng (gói 1c). Người dựng não KHÔNG sửa hai tệp này. Những hàm não cần và giờ cho phép: R1–R8, kế hoạch mục 4.
- `ray_nao.py`: `NaoRay`, `CuaRay`, sân thử có lối ray, hàm chọn lớp theo khoá. NỀN sửa năm chỗ, mỗi chỗ một dòng, mặc định y như cũ (kế hoạch bước 0). Không sửa `nao/`, `mon/`.
- Khoá `nua_o.ray` = {`bat`, `viec`, `cua`, `noi`, `mon`}. Thiếu hoặc `bat` tắt thì mọi khoá con vô hiệu và quyết định giống NỀN từng lệnh, từng dòng log.

## B10. Đo
**SỐ CHÍNH = % THỜI GIAN TRÊN ĐƯỜNG NÂNG CAO** (người dùng chốt 23/12 ~16:00): trong 100 giây đánh nhau, bot có bao nhiêu giây ở đúng trên đường. Đứng trên đường hoặc chạy dọc theo nó thì tính; băng ngang qua thì không.

- Pha đánh: sân ≤ 14 thùng, mình sống, không bị nhốt. **Mẫu số là MỌI giây**, không trừ lý do nào.
- Dải: đường dọc lệch 14,5–20 px so với giữa cột, đường dưới lệch xuống 6,2–10,8 px. Chỉ nhận đường có thật theo B1. Dải đã khoá; đổi dải là đổi thước, phải đo lại nền.
- Thước: `cham/do_ray.py` (chép từ bản nháp sửa 3, 23/12 ~16:30). Không ai tự viết phép đo khác.
- In cạnh số chính: **“được phép rời”** theo % giờ (kẹp, cụt, cắt một ô, nhặt, chạm, Đinh, việc game bắt giữa ô). Trần thật vì vậy khoảng 95 %.

| Số | Lô 26 | Lô 27 | Bot ray 1b, NGOÀI NÃO | Mức |
|---|---|---|---|---|
| **% thời gian trên đường** | 24,5 | 45,3 | **74,5** (trung bình 5 hạt, 72,6–77,3) | **CHỜ NGƯỜI DÙNG duyệt ở slide** |
| Chặn gian 1: % giờ ở liền một ô > 0,3 s | 23,5 | 17,5 | 10,0 (hạt 1) | không tệ hơn lô 27 |
| Chặn gian 2: số ô khác nhau mỗi 10 giây | 37 | 41 | 45 (hạt 1) | không tệ hơn lô 27 |
| Dòng 0 của `do_buoc2` (dải rộng hơn), in cạnh cho so | 28,0 | 51,4 | 78,8 (hạt 1) | đích cũ > 75 đặt trên số này |
| Dính / hết đường | 0 / 1 | 0 / 1 | 12 ca chồng ≥ 316 px² trong 15 lượt; biết trước tia của mình thì 2 / 15 | **0 / 0** |
| Gốc nối · quả cuối ≤ 0,35 s · vòng hai quả | 21,8 % · 39 % · 24 | 22,6 % · 42 % · 16 | không đo | **không tụt; sàn lô 21: 26,8 % · 53 % · 30 vòng** |
| Hạ máy · thắng | 7 · 0 (4 trận) | 8 · 1 (3 trận) | không đo | báo kèm |
| Đinh: dùng · trúng · khiên · hụt | 12 · 11 · 0 · 1 | 9 · 9 · 0 · 0 | không đo | không tụt |
| Bóng điều khiển | 12 · 1 · 3 · 8 | 9 · 0 · 3 · 6 | không đo | báo kèm; 0 trúng không phải là sàn |
| Phi tiêu | 1 · 0 · 1 · 0 | 0 | không đo | thiếu mẫu |
| Giây sân còn 14 thùng | 35, 30, 40, 36 | 32, 41, 44 | không đo | farm không chậm |

**Nói trước với người dùng:** bot ray chạy một mình, không phải nối, nhặt hay dùng món, mới được 74,5 %. Vì vậy mức “trên 75 %” sát trần. Lô 28 báo cả số mới lẫn dòng 0, nói rõ số mới chặt hơn. Không tự đặt mức, không tự đổi đích. Báo số bot ray thì luôn lấy trung bình 5 hạt.

**Đã bỏ khỏi thước chấm:** đổi hướng mỗi giây và đoạn chạy thẳng mức giữa. Vẫn có thể in để người code tham khảo, không dùng đánh giá, không đưa vào báo cáo cho người dùng. “Số ô mỗi lần rời đường vô cớ” cũng chỉ còn để tìm lỗi.

**Số để tìm lỗi:**

| Số | Cách tính |
|---|---|
| Rời đường không lý do | chỉ trừ đúng phần thực hiện một trong các lý do, không miễn cả khúc vì có sự kiện |
| Cắt một ô | bốn nhóm: đúng bài; dài quá chuẩn của ca đó (25,5 hoặc 48,5 px cộng dung sai), chỉ theo dõi; **sang ô thứ hai: lỗi**; **hai lần liền: lỗi** |
| Kẹp · cụt · việc game bắt giữa ô | đếm riêng từng nhóm, đều được phép |
| Đợi | đứng dưới 0,1 s; nhích dài; trú; bị tia vây; **đứng hoặc lắc > 0,3 s không lý do: lỗi** |
| Chạy lặp | cặp A → B → A lúc không đợi [1b: 1.521 cặp, 1.288 lúc đợi] |
| Bóng điều khiển | tách lệnh đặt, kích, bấm lại; ô hiện thật; lây; ích |

**Log:** kế hoạch bước 6, cộng với giờ mẫu và tuổi mẫu lúc duyệt, chủ phím, lý do bác, từng lần đổi đích, từng hẹn nhận / bỏ / bấm kèm giờ tới, từng khúc cắt. Không suy từ `qd` thưa.

## B11. Chặng và lô 28
**Đổi ~21:45 (bạn: “nối trên ray tôi dạy sau, cứ tập trung zô đi nửa ổn đã”): lô 28 chỉ gồm phần ĐI trên đường** (né, múa, đòn lẻ, nhặt, farm). Nối trên ray và cách dùng món bạn dạy sau; code bước nối giữ, khoá `noi` tắt. Cổng lô 28 (~23:35): đi trên đường ổn (60–75 % thời gian), không đứng yên, dính 0; hạ máy, nối, món chỉ báo kèm. (Bản ~16:00 “gộp đi và nối rồi mới đánh” đã bị thay.) Thứ tự dựng bảy bước 0–6 ở kế hoạch mục 2 giữ làm tham khảo; bước 4–5 (nối) dừng.

**Lọc.**
- **Bàn cảnh, diễn tập và bàn trễ của NỀN không kéo, không trượt thân** [MÃ `do/canh.py:130–134`, `dien_tap.py:71–73`]. Chạy ray trên đó thì khúc cắt sai và mọi số đều vô nghĩa. Phải thêm luật va vật sau `VA_VAT=1`, mặc định tắt ra y hệt cũ, rồi Claude chính chạy lại SỐ NỀN MỚI. So với số nền mới, không so với 35,2 %.
- Khoá TẮT: đủ 347 ca bàn tay, `so_tat.py` khác 0 dòng. Khoá BẬT: 347 ca không nói gì về ray vì `kiem_pro.py:24` dựng thẳng `NaoPro`; dùng `--ray`.
- Lọc đủ: `KQ_NEN=<nền mới> bash cham/kiem_nhanh.sh <thư mục mới> 2`, từ `Bot_auto/`. SO NỀN chưa đếm `cuu_cu` và số vòng hai quả; Claude chính thêm.
- **Dừng chung:** mất ca nền đã đạt, thêm một lần dính hoặc hết đường, gốc nối tụt quá 2 điểm. Giờ nhịp não p99 không hơn NỀN quá 2 ms.
- So từng TÊN ca kèm commit, không so tổng số ca.

**Ca RAY.** Mỗi ca chạy với trễ phím 0, 8,5 và 28,5 ms, hai chiều, hai bên khi có nghĩa. Các ca `RAY-T, L, D, M, N, V` do kế hoạch đặt: xem mục 2 của nó, không chép ở đây.

| Mã | Bước | Dựng | Đạt khi |
|---|---|---|---|
| 01 | ray | bốn ca cắt B1, vật là tường, thùng, bom | qua tâm Q, một lần đổi phím, không sang ô thứ hai |
| 02 | 2 | bom hiện dưới khung, của mình và của máy; rẽ ngay; rời rồi quay lại | còn đè thì không chặn, rời hẳn thì chặn |
| 03 | 2 | bom hiện 36, 70, 90 ms sau khi bấm, đang chạy ra khỏi ô | tuyến không quay vào quả đã rời |
| 04 | 1 | 095952 giây 38,29; giây 173,73 **đã bỏ bom của bot thật** | S < 316, không bị bịt bốn phía |
| 05 | ray | lệch 1,6 px về hàng sắp cháy; lệch quá ngưỡng bám vạch khi không có tia, kể cả khi sắp hết đoạn | ca đầu sửa ngay nhịp đó; ca sau sửa sau hai mẫu, không đòi còn 36 px |
| 06 | ray | đích vô nghiệm trên sân có vòng kín | KHÔNG TỚI, không phải HẾT LỐI, trong trần nút |
| 07 | 1 | hết trần giữa lúc tìm, tuyến cũ vừa hỏng | theo lối ray, không gọi `cuu_cu` |
| 08 | 1 | mạng trễ, hết lối theo ô, còn lối trên ray | giữ sân đủ trễ |
| 09 | 1 | phải đợi 60 ms; đợi 125 ms; đợi 250 ms; điểm đứng đạt B2 nhưng không có quãng nhích | đứng; nhích vừa giờ; nhích từ 20 px; đứng và ghi riêng. Không lần nào chạm 316 |
| 10 | 3 | 15 → 14 thùng khi có hẹn, đã bấm một quả, đang bay, đang Đinh lướt | không mất quả đã bấm, một chủ phím |
| 11 | 3 | đổi trận khi `q_cu`, `giu_mat`, `cho_tha` còn dở | trận mới không dùng lại |
| 13 | 1 | nhịp nhẹ gặp bom mới, tốc đổi, thùng vỡ | tính đủ ngay |
| 17 | 1 | mọi phím bị bác khi đang ở chỗ sạch | không trả lại phím đã bị bác, không bấm Space, không có lệnh chờ ảo |
| 18 | 3 | bảng V nuốt phím; đang cố ý đứng mà game báo (0, 0) | nhận lại từ mẫu thật; lúc cố ý đứng thì không bỏ khúc |
| 19 | 1 | ô 97: bịt 112 / 98 / 82, chéo 113, tia sau 60 / 75 ms, ép dùng phím dự phòng | S < 316 trên mọi vệt |
| 21 | 2 | bấm sát ranh cột từ vạch dọc, phím cũ chưa hết trôi | bom rơi đúng ô theo `bom_chac` của NỀN, hoặc không bấm |
| 22 | 2 | quả chen khi còn 94 ms | đi lối vừa duyệt ngay |
| 23 | 3 | có khiên tới lúc chạm, hết khiên không còn lối | không chạm |
| 24 | 2 | đòi bốn ô thoát ở quả thứ hai (132359) | đếm như cũ, và ray có lối tới ô sạch |
| 25 | 4 | hẹn 720 ms, ba góc; hẹn xen việc; 67 → 158; chữ Z | so giờ BẤM thật với hạn |
| 26 | 4 | hai bên của cùng ô có giờ tới khác nhau | nhận đúng điểm bấm |
| 27 | 5 | giờ nổ đổi thật giữa lúc duyệt lịch; giờ nổ chỉ trôi theo đồng hồ | ca đầu duyệt lại; ca sau thì không |
| 28 | 5 | bom có thể rơi hai ô, hai lối đòi hai phím trái nhau | bác quả đó |
| 29 | 4 | đợi 200 ms, đổi nút, đợi tiếp; hẹn phải đợi 301 ms | cộng dồn đúng một hẹn; quá 300 ms thì không giữ hẹn |

Bỏ khỏi bản đầu cùng phần của chúng: 12, 15, 16 (không cập nhật mẫu lại, không có sổ nháp, `HetLoiNem` vẫn đi đường cũ); 14 (nối tiếp từ chỗ trú); 20 (giờ hiện của quả giả); 30 (log trú cũ).

**Thử trong game thật.** Người dùng đã cho dùng game (23/12 16:15). Lượt đầu **chưa chạy được trận nào** (`tai_lieu/phan_tich/20261223_thu_tay_lai_game.md`): cả 8 chỗ sinh ra đều không có đoạn đường nâng cao dài quá một ô, nên phải lái giữa trận, chờ Claude chính duyệt. Độ bám vạch, độ dịch mỗi lần nhích và khúc cắt vì vậy vẫn chưa có số thật. Cần nhìn: bốn ca cắt có qua tâm rồi lên lại đường trong một ô không, tổng giờ so với 77 và 146 ms. Bom lăn thử khi có món đá bóng.

**RỦI RO KHÔNG PHÉP LỌC NÀO BẮT ĐƯỢC TRƯỚC TRẬN THẬT.** Nói với người dùng trước lô 28.

| Rủi ro | Vì sao bàn giả không thấy |
|---|---|
| Máy phản ứng với bom mới và đường đi mới; bot chạy đều nên dễ bị đoán | máy trên bàn chạy theo bản ghi hoặc không thả bom |
| Bom hiện trễ hoặc lệch ô khi P chỉ cách ranh cột 3 px | bàn cho bom rơi đúng theo (x, y + 4); lô 27 có 4 quả nối rơi khác ô |
| Máy chủ chấm trúng ở chỗ nó còn thấy mình, biên trên vạch chỉ 2–2,4 px | mô hình trễ dựng từ một trận |
| Kéo và trượt thật khi phím trễ, khi thùng chéo vỡ, khi bom vừa hiện | bàn mới chép luật từ số đo |
| Bom lăn, bom bay sát người | luật chưa đo |
| Phím bị nuốt, bảng V mở lúc đang thoát | không bàn nào gửi phím thật |
| Não và game cùng chạy làm nhịp dài ra | đo ngoài trận luôn nhẹ hơn |
| Đi khác → việc được chọn khác → đi khác nữa | gói 1b dùng đích của bot thật |
| Nhặt, chạm, mở món từ trên vạch | mẫu nhỏ; Phi tiêu lô 27 không có |
| Đấu 1 với 1 | mọi bàn và mọi lô đều là 4 máy |

## B12. Chạy lại số đo; điều chưa chắc
`PY=~/SacNuocAutoClick/.venv/bin/python`. Va vật: `va_rut.py` → `va_do.py`, `va_bom_de.py`, `va_cheo_sau.py`, `va_anh_huong.py`. Trôi, nhặt: `ray_doc_vet.py` → `ray_do_troi`, `ray_do_nhat`. Bot ray ngoài não: bàn giao 1b mục File. Số chọn kiến trúc: kế hoạch mục 0. Mỗi bảng dùng làm nền phải ghi commit của não và của `ray.py`, tên bản thước, hạt, danh sách trận, câu lệnh; có lỗi bị nuốt thì không dùng (`ray_dump_san.py:14–24` đang nuốt lỗi và tự chèn tầm 8). Dữ liệu ở scratchpad mất khi khởi động lại máy.

Chưa chắc:
- Tay lái khúc cắt trong game thật; bot ray ngoài não còn 7 lần sang ô thứ hai ở hạt 1.
- Trôi khi đảo phím nhiều, đang ăn trực tiếp vào số chính.
- Ray tới ô nối trễ hơn đường ô ở 20–28 % nhịp: rủi ro lớn nhất cho phần nối.
- Va vật: 2 lần qua thẳng trên hơn 14.600 lần kéo, chưa soi kỹ.
- Mọi số [1b] chỉnh trên đúng ba trận lô 27.

# PHỤ LỤC. Giữ đích: TẠM GÁC, chỉ theo dõi số (KHÔNG code)
Người dùng ~13:25: "kể cả đổi thì do đoạn thuật toán move chứ 9,2 làn/s kh liên quan". Có ray rồi thì đo lại; chỉ mở lại nếu người dùng bảo. Số nền [ĐO phát lại lô 27]: đích đổi 9,2 lần / s, chưa tới đã đổi 7,1, quay lại đích vừa bỏ trong 0,3 s 1,9; một đích giữ được giữa 0,055 s. Chỗ chọn lại: `nao/viec.py:194`, `nao_pro.py:813–850`; điểm cộng `giu_dich`: `nao/viec.py:111,120,131`, `nao_pro.py:676,688,705`.

# Lịch sử sửa
Bản cũ xem bằng `git show <commit>:Bot_auto/tai_lieu/thiet_ke/di_theo_ray.md`.
- `12dc93c` (23/12 trưa): gom điều đã chốt, bỏ khoá đích, chốt cách A ở giao điểm thiếu một ô.
- `5dab785` (sau soi vòng 1): tách hai bên của D, biên sau trôi, một nơi duyệt phím.
- `e4d2845` (sau soi vòng 2): B1 theo luật va vật đo được, đặc tả nối não bằng lớp sân và sổ nháp.
- Lượt này (sau soi vòng 3, kế hoạch dựng và ba câu trả lời ~16:00): đổi kiến trúc sang lớp con cắm ba chỗ; gộp nối rồi mới đánh lô 28; đợi dưới 0,1 giây đứng, lâu hơn nhích dài; số chính là % thời gian trên đường, bỏ mốc đổi hướng và đoạn thẳng; đường cụt và việc game bắt giữa ô thành đã chốt; bỏ “đường dài hơn để tới vừa giờ”; số gói 1b. Chi tiết: `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_sua3.md`.
- 23/12 ~23:55 (Claude chính, theo các chốt 21:45 → 23:45 trong `CHOT.md`): lô 28 chỉ gồm phần đi; không đứng yên kể cả đợi dưới 0,1 giây (đổi đích trước, buộc chờ thì đi qua lại trên vạch); cổng lô 28 bỏ chỉ số hạ máy. Chưa soi lại tài liệu sau lần sửa này.
- 24/12 ~06:30 (Claude chính, theo bốn lựa chọn của bạn sau lô 28, `CHOT.md` khối “SAU LÔ 28”): đích đổi thì quay đầu ngay giữa đoạn; vạch cụt hai đầu thì băng qua giữa ô. Luật va mới “lõi 25 px” của bom vừa thả: `tai_lieu/phan_tich/20261224_luat_25px.md` (chưa viết vào B1). Chưa soi lại tài liệu sau lần sửa này.
