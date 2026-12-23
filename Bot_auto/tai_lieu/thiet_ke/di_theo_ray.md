# Đi theo ray: tìm đường thẳng trên mạng đường nâng cao · bản thiết kế · 23/12/2026 (sửa sau soi vòng 2)

Bản này sửa sau soi vòng 2. Luật va vật ở B1 nay là số đo. Còn các câu **CHỜ NGƯỜI DÙNG** ở B1, B7.5, B10, B11 và A8, và các chỗ **CHỜ SỐ GÓI 1b**. Nếu có chỗ trái nhau, theo khối “ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY” ở mục 3 của CHOT.md. Hàng H1–H13 tính từ trên xuống. Cột C1–C15 tính từ trái sang phải. Người dùng đã duyệt hình trong `tai_lieu/di_theo_ray_duyet.pdf`. Xem các thay đổi ở cuối tệp.

# PHẦN A. Cho người chơi (đọc phần này là đủ)

## A1. Vì sao trong hình thì thẳng mà vào trận lại bừa
Bot đang **tìm đường theo Ô**. Nó tính "đi H5C3 → H5C4 → H6C4", rồi trong từng ô mới tính "đứng lệch chỗ nào", và tính lại gần trăm lần mỗi giây. Thiếu một điều kiện là nó chạy song song ngoài đường. Sửa = viết lại phần đi, không vá tiếp.

## A2. Tìm theo RAY là gì
- Bỏ ô ra khỏi việc đi. Trên sân chỉ còn các **đường cố định** và các **giao điểm**, giống bản đồ tàu điện.
- Bot tính một tuyến, ví dụ: "chạy đường phải của C6, tới giao điểm với đường dưới của H4 thì rẽ phải, chạy tới C9". Rồi chạy đúng tuyến đó.
- **Rẽ ở giao điểm, giữa hai giao điểm chạy thẳng.** Chỉ khác đi trong bốn lúc: phía trước bị chặn hoặc sắp hết an toàn; nhích 6 px sang đường ngay bên cạnh; cắt qua một ô (A6); nhích dọc đường để chờ giờ nối.
- So hai tuyến thì so **giờ tới nơi** trước. Bằng giờ mới lấy tuyến ít rẽ, rồi giữ hướng đang chạy. Đường ngang và đường dọc ưu tiên như nhau.

## A3. Mỗi ô có đúng 3 đường cố định: trái, phải, dưới
- Mép trên của ô không có đường (bạn đã tự test trong game). Đường là một vạch cố định, bot nhắm đúng vạch đó.
- **Đường trái, đường phải:** cách đường kẻ cột 3 px, nằm trong ô. Đứng đường phải của C6 thì bom rơi C6; nhích 6 px sang đường trái của C7 thì bom rơi C7. Nhích như vậy không phải là rời đường.
- **Đường dưới:** thuộc ô trên. Đứng đường dưới của H5 thì bom rơi H5. Muốn bom rơi H6 thì dùng đường trái, phải hoặc dưới của H6.
- Đường trái / phải né tia chạy theo cột của ô đó. Đường dưới né tia chạy theo hàng của ô đó.
- **Gặp tường, thùng, bom** (đo từ 183 trận đã ghi, hình `tai_lieu/di_ray/luat_va_vat_2.png`). Vật nằm ngay bên cạnh thì mất đường phía đó. Vật ở ô chéo phía trước thì đường chỉ còn tới giữa ô; cứ giữ phím thì game tự kéo người vào giữa rồi chạy tiếp. Bom vừa hiện dưới chân thì chưa chặn, đi hướng nào cũng được. Ra khỏi hẳn rồi thì nó cứng như tường.

## A4. Khi có tia
- Một bên cháy thì vẫn đi trên đường, miễn là đứng đúng vạch. Lệch chừng 2 px về phía lửa là có thể dính, nên bot phải canh. Rẽ mà còn trôi về phía lửa thì chọn lúc khác. Đang đi mà lệch về phía lửa thì nhích ra ngay. Đừng lao vào góc có ba ô cháy.
- Hai bên cùng cháy thì đứng đó là dính, vào giữa ô cũng dính. Phải chạy dọc đường qua đoạn khác TRƯỚC khi cháy, hoặc đợi tắt ở chỗ an toàn. **Tia không bao giờ là lý do vào giữa ô.**

## A5. Thả bom, nối bom
- Thả ngay trên đường, không dừng. Ví dụ, muốn thả ở H8C6 từ đường phải C6 thì bot phải thấy chắc bom rơi đúng C6 và còn lối chạy lên H7 rồi mới thả. Nhích sang đường trái C7 khi đã ra đủ xa. Phải tránh cả tia ngang của H8 lẫn tia dọc của C6.
- Tới sớm thì nhích dọc đường chờ tối đa 0,3 giây. Còn lâu hơn thì chọn đường dài hơn cho vừa giờ. Không kịp nối an toàn thì bỏ hẹn, tìm đòn khác.
- **Mục tiêu là lúc nào cũng đang nối** (giữ 2–3 quả gốc nằm lệch giờ). Chưa đo được bot giữ được bao nhiêu phần trận. Hết thật thì chạy quanh đoạn vừa nối. Bỏ việc "đứng chờ" và "lắc".

## A6. Bốn lý do được rời đường
1. Hai bên đều bị chặn ở đúng đoạn đó. 2. Nhặt món. 3. Chạm máy bị nhốt, dùng Đinh. 4. Rẽ ở giao điểm thiếu một ô (bạn chọn A). Ngoài ra là lỗi và bị đếm.

**Lý do 4 làm thế nào.** Ô chéo có bom, thùng hoặc tường thì không rẽ thẳng trên đường được. Bot giữ phím cho game kéo vào giữa ô, qua giữa ô rồi lên lại đường ngay, **đúng một ô**. Bot đếm riêng các lần cắt này. Sang tới ô thứ hai là lỗi.
- Trận 100307, giây 42,617, bot đang chạy trái ở H10. H11C7 có bom. Bot bấm xuống rồi bị kéo về giữa C6 và chạy giữa hai ô liền. Cách A chỉ cắt trong H10C6, lên đường dưới của ô đó rồi sang đường phải C5 để đi xuống.
- Cách B đi vòng xa thêm khoảng 1,6 ô ở ca này. Với tia và tốc độ của đúng đoạn này, tính ra đi vòng sẽ dính.

**Còn hai chỗ chờ bạn chọn (sẽ hỏi bằng hình).** (1) Đường đang chạy bị cụt mà bên kia vẫn trống: đi thẳng qua giữa ô, hay phải đổi sang đường bên kia. (2) Khoan, đẩy thùng, Lò xo bắt bot đứng giữa ô: cho phép và đếm riêng, hay tính là lỗi.

## A7. Đang chạy mà đổi đích thì sao
Bot không khoá đích. Ví dụ, địch rời H5C6 thì bot đổi chỗ thả và rẽ ở giao điểm gần nhất còn kịp lái. Giữa đường chỉ quay đầu khi bị chặn hoặc sắp hết lối an toàn. Vừa thả bom hoặc sắp lỡ giờ thì xét lối ra ngay.

## A8. Còn hai câu, hỏi khi làm tới phần nối bom (gói 3–4), chưa cần trả lời bây giờ
1. **Đang có 2 quả gốc nằm sẵn, vẫn còn bom trong tay.** (A, đề xuất) thả thêm quả gốc thứ 3 nếu sau đó còn ít nhất 1 quả để nối; (B) dừng ở 2 gốc; (C) thả tới 3 gốc dù hết bom.
2. **Hết thật, chạy quanh đoạn vừa nối.** (A) vòng nhỏ quanh 1 ô, khoảng 0,5 giây; (B) vòng quanh 2 × 2 ô, khoảng 1 giây; (C, đề xuất) đổi qua lại giữa hai cỡ và đổi chiều cho khó đoán.

# PHẦN B. Cho người code

**NỀN ĐỂ DỰNG.** Gói nối não dựng trên nhánh `di-ray`. Code não ở đó giống nhánh `bot-auto`. Gọi đó là NỀN. Bản đã đọc là `3d19e2e`; `nao_pro/`, `nao/`, `mon/` ở đó không đổi so với `12dc93c`. NỀN không có `nao_pro/di_khe.py`, đạt 347 bàn tay và nối 35,2 % gốc trên bàn cảnh. KHÔNG dựng trên `thu-di-khe-2` (`76d4c56`, bản đánh lô 27): bản ấy đạt 359 và sai 17 bàn tay, nối 24,0 % gốc trên cùng bàn cảnh. B7.8 ghi những gì phải chép từ đó sang.

Nhãn: [ĐO] có lệnh / file; [MÃ] file:dòng ở NỀN; “chỉ ở thu-di-khe-2” là dòng ở `76d4c56`; [SUY] tính tay hoặc suy luận; **[ĐO LẠI]** số lấy từ bản mẫu có lỗi đã biết (B3), không dùng làm nền hay đích; **[GÓI 1]** số chạy thử NGOÀI NÃO: đích lấy từ bot thật, bot ray không tự thả bom, chỉ có mặt đúng ô thả 49 / 254 lần (19 %) nên không nói gì về nối; **CHỜ SỐ GÓI 1b** là chỗ đợi bản sửa của gói 1. Script: `do_dac/thu_nua_o/di_ray/ray_*.py`, gọi tắt là `ray_X` (cách chạy ở B12). Phép đo đều **chưa thẩm định**.

“Soi #” dẫn tới `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi1.md`, “soi2 #” tới `..._soi2.md`. “Va vật” là `tai_lieu/phan_tich/20261223_luat_va_vat.md`. “Gói 1” là `tai_lieu/ban_giao/ray_goi1_ban_giao.md`. Tên tệp não viết gọn tính từ `nao_pro/`. `SO_DO.md` nằm trong `do_dac/`, dòng tính ở `48b00fb`. `ray.py` và `lai_ray.py` là hai tệp của gói 1. `duyet_ray`, `SanRay`, `_quyet_ray`, `_mau_ray` và các tên có chữ `ray` khác là phần **đề xuất**, chưa có.

## B1. Mạng đường
**Toạ độ.** (x, y) = vị trí hình. Ô (c, r) đánh số từ 0, tâm cx = 40c + 20, cy = 40r + 20.

| Vật để tính | Hình | Chỉ dùng cho |
|---|---|---|
| **Thân** | hộp 32 × 15 px từ y + 4 tới y + 19 | TIA. Dính khi tổng diện tích thân trên các ô có tia ≥ 316 px² [ĐO SO_DO L]. |
| **Khung va vật** | ô vuông 40 × 40 px quanh (x, y) | VẬT: tường, thùng, bom, mép sân [ĐO va vật, câu 3]. |
| **Điểm xếp ô P** | (x, y + 4) | nhân vật thuộc ô nào, bom rơi ô nào; mọi hình vẽ theo P (SO_DO mục L). |

Không dùng thân để xét vật, không dùng khung để xét tia.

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

- **Giờ mất khi bị kéo** = quãng lệch / tốc. Lệch 8,5 px mất 26 ms, lệch 17 px mất 51 ms ở 333 px/s. Đo thật lệch khỏi phép tính ấy: p5 −17, giữa −1, p95 +8 ms.
- **Chỗ kéo là đúng giữa ô**, không phải ở đường kẻ. Lệch 1 px cũng bị kéo.
- **Bom được miễn.** Chỉ cần hỏi: khung 40 lúc này có đè ô của quả đó hơn 1 px không. Đè thì miễn, đi hướng nào cũng được, kể cả rẽ và đâm qua nó. Hết đè thì quả ấy cứng như tường và không vào lại được (1.598 / 1.598 lần). Không cần nhớ quả của ai hay hiện lúc nào. Khi mô phỏng một vệt, xét lại theo từng điểm trên vệt: quả đã rời thì chặn phần vệt còn lại.
- **Quả sắp đặt.** Miễn tính ở giờ quả HIỆN, không phải giờ bấm. Từ lúc bấm tới lúc hiện mất 36–90 ms [ĐO SO_DO.md:221]. [SUY] Chạy ngang ra khỏi ô từ đường phải thì khung rời ô sau (cx + 40) − (cx + 17) = 23 px, tức 69 ms ở 333 px/s. Quả có thể hiện khi khung đã rời. Khi đó nó chặn ngay.
- **Trượt sang làn bên** xảy ra khi ô TRƯỚC MẶT bị chặn còn ô bên phía lệch và ô chéo trước trống [ĐO va vật câu 4]. Ép ngang: lệch xuống từ 1 px là trượt (550 / 552), lệch lên 1–14 px thì đứng, từ khoảng 17 px lại trượt, 15–17 px chưa đủ mẫu. Ép dọc: lệch từ 6 px là trượt cả hai bên (337 / 338). Vậy đứng đúng vạch trái, phải hoặc dưới mà ô trước bị bịt thì luôn trượt. `mon/di_dung.py:34–44` đã tính kiểu này nhưng không tính kiểu kéo vì ô chéo (B7.8). `mon/thong_so_mon.json` đang để mức lệch lên là 9,5 px, số đo cho khoảng 16. Không sửa trong gói này.

**Nút và cạnh.** D là đoạn dọc giữa hai cột. N là đoạn ngang dưới một ô. G là chỗ hai vạch cụ thể gặp nhau. Mỗi nút mang toạ độ hình, tên vạch, ô chủ và bên của D. Cùng một đường kẻ cột có hai vạch D. Ở một góc lưới có hai vị trí G cách nhau 6 px, mỗi vị trí ứng với một bên. Không gộp chúng thành một điểm giữa.

| Loại | Cách lập mạng trước khi bỏ vật cản [SUY từ sân 15 × 13 ô] |
|---|---|
| D | Có 14 × 13 = 182 cặp ô kề ngang. Với mỗi cặp, tạo riêng đường phải của ô trái và đường trái của ô phải. |
| N | Có 15 × 12 = 180 cặp ô kề dọc. Mỗi cặp chỉ tạo đường dưới của ô trên. |
| Nút giữa ô | Mỗi vạch có thêm một nút ở đúng giữa ô. Luật ô chéo bắt đầu hoặc hết tác dụng tại đó, nên mỗi ô chia vạch làm hai nửa. |
| G | Có 14 × 12 = 168 góc trong sân. Tách mỗi góc theo bên của D. Giữ cùng một mã góc khi kiểm hai bên. |
| O | Có 15 × 13 = 195 tâm ô. Chỉ dùng cho khúc cắt, đoạn bị kẹp, đoạn cụt và lúc nhập đường từ chỗ thật. Không nối tự do các vạch qua O. |

Chia vạch tại G và nút giữa ô. Chèn điểm hiện tại, điểm làm việc và điểm đổi bên khi cần. Nối theo thứ tự toạ độ. Độ dài cạnh thẳng bằng hiệu tuyệt đối của toạ độ thay đổi. Đổi bên là một đoạn ngang thật dài 6 px, bằng 2 × 3. Kiểm cả quãng này và tính thời gian một lần. Không mặc định mọi cạnh dài 20 px.

Một ô đi được khi nằm trong sân, `San.di` cho qua, không có bom đang chặn (trừ bom được miễn) và không có lệnh đặt đang chờ trong `cua.cho`. Lệnh chờ cũng theo luật miễn. Khoang có bom lăn (`cua.lan`) thì mọi ô từ chỗ nó tới ô nó sẽ dừng đều coi như chặn.

**Qua G.** Muốn đi thẳng hoặc rẽ TRÊN ĐƯỜNG qua G thì cả bốn ô quanh G phải đi được, trừ ô có bom được miễn. Khi rẽ, gọi ô chung của hai đoạn là Q. Hai đoạn chỉ bảo đảm Q và hai ô kề Q. Phải xét riêng ô chéo đối diện Q. Nếu chỉ ô chéo bị chặn, dùng cách A dưới đây. Nếu Q hay một ô kề bị chặn, bỏ khúc rẽ đó. Mép sân không sinh thêm ô.

**Cắt đúng một ô [ĐO va vật câu 4–5].** Lấy s = +1 khi ô chéo ở bên phải Q và −1 khi ở bên trái. Cả bốn ca đều đổi hướng ở đúng tâm Q (cx, cy). Khung không có chỗ dư nào: dư 0 px.

| Ca | Ô chéo bị chặn | Rời đường tại | Đi qua | Lên lại đường tại | Ngoài đường |
|---|---|---|---|---|---|
| 1. đang xuống ở đường phía s của Q → rẽ ra đường dưới của Q, chạy hướng −s | (c+s, r+1) | (cx+17s, cy) | (cx, cy) | (cx, cy+8,5) | 17 + 8,5 = 25,5 px |
| 2. đang lên ở đường phía s của Q → rẽ ra đường dưới của ô TRÊN Q, hướng −s | (c+s, r−1) | (cx+17s, cy) | (cx, cy) | (cx, cy−31,5) | 17 + 31,5 = 48,5 px |
| 3. đang chạy hướng s trên đường dưới của Q → rẽ LÊN đường phía s của Q | (c+s, r+1) | (cx, cy+8,5) | (cx, cy) | (cx+17s, cy) | 8,5 + 17 = 25,5 px |
| 4. đang chạy hướng s trên đường dưới của ô TRÊN Q → rẽ XUỐNG đường phía s của Q | (c+s, r−1) | (cx, cy−31,5) | (cx, cy) | (cx+17s, cy) | 31,5 + 17 = 48,5 px |

- **Không canh phím để vào giữa ô. Giữ nguyên phím đang chạy, game tự đưa vào tâm Q.** Ca 1, 2 và 3 là bị kéo về giữa làn vì ô chéo trước. Ca 4 là trượt xuống vì ô ngay trước mặt bị chặn, dài 31,5 px, tức 95 ms. Sau đó giữ tiếp đúng phím ấy tới điểm lên lại đường. Cả khúc cắt chỉ có MỘT lần đổi phím, ở điểm lên lại.
- Giờ của cả khúc = quãng ngoài đường / tốc. Ca 1 và 3 mất 77–88 ms, ca 2 và 4 mất 146–167 ms ở 333 và 290 px/s. Cộng 8 ms khi xét an toàn. Nếu đang ở bên kia của D, đổi bên trên đường trước khi vào khúc cắt. Tính riêng 6 px ấy.
- P chỉ ở trong Q. Riêng ca 2 và 4 có thêm 31,5 − 20 − 4 = 7,5 px trong ô trên Q, sát đường dưới của ô đó. Vậy vẫn là “đúng một ô”. Không được kéo dài đoạn nối sang ô khác.
- Không được cắt ở G đủ bốn ô hay thiếu nhiều hơn một ô. Nếu phải rẽ và cách A hợp lệ thì dùng A. Không lấy đường vòng để né cắt, kể cả khi bằng giờ.
- Trong lúc cắt không thể trôi lấn vào vật. Nhưng TIA vẫn phải tính suốt khúc, vì thân đi qua tâm Q. Từ lúc rời đến khi lên lại, Q phải không có tia và cả thân phải qua B2. Không đạt thì tìm thời điểm khác hoặc tuyến khác.
- Vào khúc cắt thì ghi cờ “vừa cắt”. Chỉ xoá khi đã thực sự qua một G đủ bốn ô. Cấm cắt tiếp trước đó. Được kết thúc việc trên đoạn vừa lên nếu còn lối sống. Đổi đích, đổi việc và huỷ cắt theo B5.
- [GÓI 1] Trong 371 s có 116 lần cắt. Đối chiếu lại bằng luật đo thì 115 lần vẫn cần. Vệt thật lô 27 chưa có bài cắt nào bấm trọn từ đầu tới cuối (soi #3). Vì vậy tay lái của khúc cắt vẫn phải thử trong game (B11). Luật thì không cần thử nữa.

**Ca thật 100307, giây 42,58–42,98.** [ĐO bản ghi, `tai_lieu/slide_nguon/di_ray_viet.py:71,78–88`, soi #4a.] Dưới đây dùng (x, y) của hình. Trên slide, cộng 4 vào y để ra P. Lúc 42,617, bot chạy trái ở H10 tại x = 241,4 và y = 380. Slide lấy mốc 42,627 tại đầu đường vẽ. Đó không phải giờ của mẫu này. Bom nằm ở H11C7. Bot bấm xuống lúc 42,647. Từ 42,657 tới 42,689, game kéo x từ 228,5 về 220. Đó chính là luật ô chéo trước. Sau đó bot chạy giữa C6 từ y = 380 tới 428 qua hai ô. Đó là lỗi theo luật mới.

- [SUY] So hai cách từ cùng mẫu 42,617. Đi trái 241,4 − 237 = 4,4 px để nhập đường phải C6 tại (237, 380). Đây là chỗ bắt đầu so hình của ca 1, Q = H10C6 và s = +1. Vệt thật chưa chạy dọc trên vạch đó. Cần kiểm riêng thao tác nhập và đổi phím.
- A đi qua (220, 380), (220, 388.5), (197, 388.5), (197, 428.5) rồi tới (180, 428.5). Tại x = 197, bot xuống theo đường phải C5 qua góc đủ bốn ô. Từ chỗ nhập, A dài 17 + 8,5 + 23 + 40 + 17 = 105,5 px. B vòng lên y = 348,5, đi trái tới x = 197, xuống y = 428,5 rồi trái tới x = 180. B dài 31,5 + 40 + 80 + 17 = 168,5 px.
- Từ mẫu đầu, tổng lần lượt là 109,9 và 172,9 px. B xa hơn 63 px, tức 63/40 ≈ 1,6 ô và 0,19–0,22 s. [ĐO lại trong soi #4a] Giữ tia theo mẫu t, đi từng 0,01 px từ mốc chung và lấy S lớn nhất. Ở 290 rồi 333 px/s, A cho 0 ở cả hai tốc độ. B cho 330,24 rồi 31,59 px². B dính ở tốc thật khoảng 290 px/s. Đây là so hình trên lịch tia đã ghi, không phải luật chung.

**Đi thẳng khi hai bên bị chặn.** Chỉ đi giữa ở đúng quãng bị kẹp cả hai bên. Vào lại vạch từ giữa ô ngay khi ô bên đã mở, theo luật ô chéo sau. Hành lang hẹp liên tiếp phải kiểm từng ô. Đây là lý do 1. Không dùng đường qua tâm để nối hai lần cắt.

**CHỜ NGƯỜI DÙNG về đường cụt.** Phân biệt chỗ bị kẹp thật với chỗ vẫn còn ô bên trống nhưng đường đang đi không thông tới đầu kia. Hình minh hoạ nhìn từ trên xuống cho thấy bot đi xuống ở đường phải C6. Dấu × là ô bị chặn. Cột C5 thông.

```text
        C5    C6    C7
H4      ·     · ↓   ·
H5      ·     Q ↓   ·
H6      ·     ·     ×
```

Theo luật đo, giữ phím xuống thì game tự kéo bot vào giữa C6 ở H5 rồi chạy tiếp giữa ô. Cách thứ nhất cho đi thẳng qua giữa ô ở chỗ cụt và tính vào lý do 1. Cách thứ hai buộc đổi sang đường trái C6 từ chỗ còn đổi được. Nếu không đổi được thì tìm lối khác. [SUY] Hai cách tốn quãng ngang như nhau: cách thứ hai chạy 2 × 17 = 34 px trên đường dưới H4, cách thứ nhất bị kéo 17 px vào giữa rồi mất 17 px để lên lại đường. Ghi riêng hai kết quả cho tới khi chốt. [GÓI 1] Trong 138 lần đi thẳng giữa ô có 108 lần cụt và 30 lần kẹp thật. Đổi luật va vật không giảm được số này; chỉ đổi cách chọn tuyến mới giảm. Lời chốt cũ gần nhất là CHOT.md:135 (22/12): giữ đường ngắn nhất, trong các đường bằng nhau chọn đường đi nửa ô được, chỉ đi giữa khi mọi đường ngắn nhất đều sát vật. Lời ấy có trước cách đi theo ray, nên vẫn phải hỏi lại. Nếu cần rẽ ngang ở góc khuyết thì theo bảng cắt.

**Bom vừa thả.** Miễn vật cản theo luật ở trên, đi hướng nào cũng được cho tới khi khung rời hẳn. Bỏ luật cũ “còn dính bom thì chỉ chạy thẳng qua G”. Bốn điều không đổi: không miễn tia; đã rời thì không quay vào; không miễn những ô khác mà khung chưa đè; chưa chứng minh được lối ra thì không thả. Lối ra còn đi qua G thì G ấy xét như thường, trừ đúng ô của quả đang được miễn.
[ĐO `ray_ra_bom`, 33 bản ghi 22–23/12] Khi chạy tiếp sau thả, cả 22 lần đi dọc đều không bị kéo ngang quá 3 px. Đi ngang bị kéo 2/87 lần. Khớp với số đo lớn: đang trong ô bom chạy bình thường 3.647 / 3.734 quãng.

**Liên thông và ô đặt được đều PHẢI ĐO LẠI.** [ĐO cũ `ray_do_mang` trên 371 s pha đánh lô 27.] Đếm theo cặp ô thì 89 % đoạn dọc và 88 % đoạn ngang có đường. Trong các góc, 78 % đủ bốn ô, 18 % thiếu một ô và 4 % thiếu nhiều hơn. Các tỷ lệ này chỉ mô tả ô trống.
Bỏ kết luận cũ về 0,0 % ô thiếu đường, 99,4 % có đường dọc, 99,3 % có đường ngang và cụm nối được 94 % hay 100 %. Đo lại cùng các mẫu và trọng số thời gian. Tách từng bên D, chỉ nhận N của ô chủ theo P. Đếm ô có điểm đặt qua B7 trên tổng ô trống. Tính phần mạng tới được theo cả hai chiều, với quyền cắt và miễn bom đúng từng trạng thái. Tách kết quả chỉ đi trên vạch và kết quả có các đoạn nối hợp lệ.

## B2. An toàn trên đường
Tại giờ t, lấy tập các ô q có t thuộc `San.khoang[q]`. Tính **S(x, y, t) bằng tổng diện tích THÂN đè lên các ô ấy**. Chỉ tính mỗi ô một lần, kể cả khi nhiều tia chồng nhau. Dùng `nua_o.chong` [MÃ `nua_o.py:74–89`]. Khi di chuyển phải có S < 316 px² ở mọi thời điểm. Điểm chờ còn phải qua phép thử riêng dưới đây.

**Phạm vi so với giữa ô.** [SUY] Khi thân chỉ đè hai ô của D hoặc N và đứng đúng vạch, nếu Q sạch thì nhiều nhất ô bên kia cháy. Trên D phần cháy tối đa là 19 × 15 = 285. Trên N nó là 32 × 7,5 = 240. Giữa Q mà Q cháy thì S = 32 × 15 = 480. Vì vậy nếu giữa Q an toàn thì vạch sẵn có trên đoạn ấy cũng an toàn ở đúng lúc đó. Lập luận này không áp dụng tại G, khi thân vắt thêm ô, lúc trôi hoặc cho cả hành trình. Muốn P vào hàng dưới thì y + 4 ≥ cy + 20, tức y ≥ cy + 16. Khi ấy thân đã nằm trọn trong hàng dưới. Ô dưới không có thêm đường ngang ở phía trên.

**Biên khi vừa rẽ vào một bên cháy.** [SUY] Bề rộng thân trong cột chủ là 16 + 3 = 19 px. Cột kia nhận 16 − 3 = 13 px. Bảng tính theo hướng trôi bất lợi, với đuôi trôi p95 7,1 px ở bảng đo bên dưới. Làm tròn để đọc, luôn xét bất đẳng thức gốc.

| Vị trí và phần cháy | S ngay trên vạch và quãng tới ngưỡng 316 | Biên còn lại sau trôi p95 đã bù |
|---|---|---|
| D, cột chủ cháy, kể cả khi cần thả vào cột đó | S = 285. Biên là (316 − 285)/15 ≈ 2,07 px. | Trôi 7,1 − 2,7 = 4,4 px. Còn 2,07 − 4,4 = −2,33 px. |
| D, cột bên kia cháy | S = 195. Biên là (316 − 195)/15 ≈ 8,07 px. | Còn 8,07 − 4,4 = 3,67 px. |
| N, một trong hai hàng cháy | S = 240. Biên là (316 − 240)/32 ≈ 2,38 px. | Trôi 7,1 − 1,5 = 5,6 px. Còn khoảng 2,38 − 5,6 = −3,22 px. |
| G, cháy trọn một cột hoặc một hàng | Tính theo D hoặc N tương ứng. | Chỉ dùng biên cùng trục ở trên nếu tập ô cháy không đổi. Nếu thay đổi, tính lại S. |
| G, ba hoặc bốn ô cháy | Ba ô cháy cho S ít nhất 480 − 19 × 7,5 = 337,5. Bốn ô cháy cho S = 480. | Đã dính ở G ngay khi chưa trôi. Phải ra khỏi vùng nguy trước khi tia bật. |
| Trong khúc cắt | Q cháy thì S có thể tới 480. Q sạch vẫn phải cộng các ô khác. | Vật không còn là rủi ro trôi (B1). Tia: xét thêm trường hợp kéo dài hơn phép tính 8 ms. |

Nếu biên không đủ, không cho rẽ với hướng trôi ấy trong lúc tia đang bật. Thử vào sớm để ổn định kịp, đổi bên hợp lệ, đi dọc tới đoạn an toàn hoặc đợi tia tắt ở chỗ sạch. Không cấm cả đường vì một bên cháy. Trên vạch đã ổn định thì xét vị trí thật và lệnh còn trôi. Lệch 3 px về cột cháy có thể cho 285 + 15 × 3 = 330. Lệch 3 px về hàng cháy cho 240 + 32 × 3 = 336. [GÓI 1] Ca chặn: 095952 giây 38,29, hạt 5, rẽ sát cột cháy trôi quá tay thành 336 px² một khung. Giữ làm ca tay. **CHỜ SỐ GÓI 1b.**

**Vùng nguy theo hướng đi.** [SUY] Khi chỉ hai ô đối diện qua D của cùng một hàng cháy, phần cao bị đè gần mép là 20 + 7,5 − d. Ở đây d là khoảng cách từ tâm thân tới tâm hàng. S đạt 316 khi d = 27,5 − 316/32 = 17,625 px. Tâm vùng tính theo y là cy − 11,5. Tương tự, hai ô đối diện qua N của cùng một cột cháy cho giới hạn 20 + 16 − 316/15 ≈ 14,93 px quanh cx.

Tại G có ba ô cháy, gọi w là bề rộng thân đè Q sạch ở G. Khi đi sâu d px về Q, giữ nguyên trục kia, cần phần sạch lớn hơn 480 − 316 = 164 px². Trong phần chưa đổi dốc, tính như sau.

| Hướng đi về Q | w = 13 px | w = 19 px |
|---|---|---|
| Đi dọc. Cần 480 − w × (7,5 + d) < 316. | d > 164/13 − 7,5 ≈ 5,12 px. | d > 164/19 − 7,5 ≈ 1,13 px. |
| Đi ngang. Cần 480 − (w + d) × 7,5 < 316. | d > 164/7,5 − 13 ≈ 8,87 px. | d > 164/7,5 − 19 ≈ 2,87 px. |

Ví dụ, với w = 13, đi dọc 4 px về Q vẫn cho 480 − 13 × 11,5 = 330,5. Khi đi ngược hoặc có trôi, lấy d thực sự còn được về phía sạch sau khi trừ quãng trôi ngược. Chẳng hạn, nếu còn trôi ngược 5,6 px dọc thì phải có d > 164/13 − 7,5 + 5,6 ≈ 10,72 px trước khi trôi. Đi ngang với w = 19 và trôi ngược 4,4 px thì cần d > 164/7,5 − 19 + 4,4 ≈ 7,27 px. Nếu hai trục đều thay đổi, tính lại phần sạch bằng rộng nhân cao. Không dùng một bán kính chung cho G.

**Kiểm suốt tuyến.** Chia vệt tại đầu và cuối lệnh, lúc đổi trục, tốc, bắt đầu hay hết trượt và kéo, đổi ô theo hình và theo P, mỗi lúc cạnh thân x ± 16, y + 4 hay y + 19 qua đường kẻ, cùng mọi giờ bật và tắt tia. Kiểm cả hai phía mỗi mốc và chính mốc đó. Trên từng khúc thẳng một trục giữa các mốc, S tuyến tính theo quãng đi. Lấy cực đại ở hai đầu. Nếu vị trí chưa chắc, bao mọi vị trí có thể đến trong từng khoảng giờ bằng hình chữ nhật. Chia cả hai trục tại mọi mốc đổi dốc rồi xét các đỉnh từng phần [MÃ `duong_nc.py:90–107,520–560`]. Tìm cả điểm S chạm ngưỡng trong khúc khi tính giờ vào và giờ ra. Không lấy mẫu cách 4 px hay cách 1–2 px. Gặp một khúc sai thì bỏ phương án đó và tìm tiếp.

**Dư 30 ms khi đi qua (soi2 #41).** Mọi chỗ sẽ cháy mà thân chỉ đi QUA đều phải ra trước giờ cháy ít nhất `du_qua` = 30 ms [MÃ `nao/thong_so_choi.json:4`], kể cả điểm an toàn lúc đi qua nhưng không trú được. Giữa hai đợt phải đợi đợt trước tắt hẳn. Chỉ bỏ dư này khi đã ở mức gấp (B3).

**Điểm chờ và chỗ trú là hai quyền khác nhau.**

| | Chờ hẹn hoặc chờ khe mở | Trú để sống |
|---|---|---|
| Để làm gì | cho vừa giờ nối, hoặc đợi lối đi tắt tia | qua hết một đợt tia khi không đi tiếp được |
| Thời gian | cộng dồn tối đa 0,30 s cho một hẹn hoặc một khe (B3) | tới khi đợt tắt hẳn, có thể quá 0,30 s |
| Điều kiện ở điểm | S < 256 tại điểm; xê theo sai số 3–4 px vẫn S < 316 [MÃ `nua_o.py:26–27,79–89`] | như bên trái, với MỌI đợt tới lúc tan |
| Điều kiện quãng | cả quãng nhích dọc ≥ 12 px qua hai phép trên | phải **chứng minh có quãng giữ phím sống tới hết tia**, kể cả lúc quay đầu và trôi |

Quãng giữ phím là đoạn dọc vạch mà bot chạy đi chạy về trong lúc trú, luôn giữ một phím. Đi về 2 × 12 = 24 px tốn 72–83 ms chưa kể đảo phím. Vì vậy còn dư 40 ms thì không trú được: phải đi tiếp hoặc bỏ hẹn. Ép vào tường kín cũng là một quãng giữ phím nếu B1 cho biết không trượt. Không có quãng như vậy thì điểm đó không phải chỗ trú; tìm lối khác. Ví dụ, 240 đủ ở đúng vạch N nhưng xê 3 px về lửa thành 336 nên không được chọn. Thử cả máy áp vào và thả theo B7. Giữ quyền trú tới khi tia tan dù `tim2` không thấy ô sạch. Không đưa thân về giữa ô vì tia.

**Chọn bên D.** Xét an toàn trước. Muốn đặt bom thì phải dùng bên thuộc cột định đặt. Nếu chưa cần đặt và chỉ một cột có tia, ưu tiên vạch thuộc cột sạch. Còn lại, chọn bên gần nhất theo hướng tới. Giữa đoạn chỉ đổi bên để đặt hoặc tránh tia. Nếu trôi sang bên kia, cập nhật bên thực, kiểm lại ô đặt và căn về vạch đích theo B6. Đổi bên ở 290 px/s cần 6/290 s + 28,5 ms ≈ 49,2 ms trước cả nhịp đọc [SUY]. Khoảng trống giữa hai đợt dưới 0,05 s vẫn coi như liền. Trên mức đó cũng phải đủ giờ đổi và kiểm cả vệt.

**Trôi đo được** (lô 26 + 27, tốc 10) [ĐO `ray_do_troi`, từ vệt thật]:

| Việc | Số |
|---|---|
| Chạy thẳng một phím, lệch vuông góc | dọc: 93 % không đổi, p95 2,8 px (589 quãng); ngang: 90 % không đổi, p95 4,0 px (622 quãng) |
| Rẽ, trôi thêm theo phím cũ | giữa 2,7 px (một khung), p90 3,0–3,3, p95 6,6–7,1 (2.250 lần) |
| Giả lập rẽ vào đường dưới, bù 1,5 px | Có 79 % vào trong ±2,4 px. Có 15 % quá và 6 % thiếu. |
| Rẽ vào đường trái / phải, bù 2,7 px | 0,1 % quá 8,07 px; 6 % lọt sang đường của cột bên |
| Nhích một nhịp phím | giữa 3,0 px, p10 0, p90 5,3 (438 lần) |

[SUY] Lệch 2,4 px về hàng cháy đã cho 240 + 32 × 2,4 = 316,8. Không dùng tỷ lệ 79 % làm xác suất an toàn. Chưa rõ vì sao một số quãng thẳng vẫn lệch. Trôi p95 giúp dựng ca thử, không bảo đảm an toàn cho từng nhịp.

[MÃ `nao/duong.py:76–79,95–130`, `nao/thong_so_choi.json:6–7`] Sân thường dùng ngưỡng 316 − 2 × 25 = 266 trong `San.cham` và còn xét `o_trung`. Vì vậy không dùng trực tiếp `San.cham` hay `San.doan` để kết luận cho ray. B7.2 chuyển từng điều kiện của cửa đi sang kiểm bằng thân. Giữ các cửa riêng của món.

**Thoát chữ thập của chính quả vừa thả.** [SUY, soi #23] Xét tia dọc còn phủ cột bom và tia ngang phủ hàng bom. Gọi h là số px chiều cao thân còn đè hàng bom. Trước đổi bên D, S = 19 × 15 + (32 − 19)h = 285 + 13h. Sau đổi bên, S = 13 × 15 + (32 − 13)h = 195 + 19h. Với h = 6, kết quả là 363 rồi 309 px². Nếu đã cháy trước khi đổi thì vẫn dính. Phải kiểm cả lúc đổi.

Từ y = cy trên vạch dọc của cột bom, đi lên d px thì đáy thân ở cy − d + 19. Để còn đè hàng bom 6 px, cần cy − d + 19 = cy − 20 + 6. Vậy d = 33 px. Cộng 6 px đổi bên được 39 px. Lấy 39/333 và 39/290 được khoảng 117–134 ms, chưa tính trễ. Xuất phát ở G dưới thì phải lên thêm 8,5 px. Với hướng khác, tính lại từ thân thật. Đây là ví dụ, không phải mốc cho mọi quả. Phép tính chỉ xét tia. Vật cản xét riêng theo B1, trong đó quả vừa thả được miễn tới khi khung rời hẳn.

## B3. Tìm đường có giờ
**Dựng sân mỗi nhịp.** Lấy đúng sân của `CuaPro.moi_nhip`, kể cả nhịp nhẹ [MÃ `cua_pro.py:64–76,107–127,192–250,276–321`]. Dùng `San.di`, `San.bong`, `San.v`, `San.khoang`, `cam_qua` và `cua.cho` trên cùng sân. Giữ đối chiếu giờ Space với bom hiện đúng ô hoặc lệch ô. Nếu mạng trễ hoặc còn Đinh thì tiếp tục giữ lệnh theo `_doi_chieu`. Thử lại ca 091251 [soi #6]. Ghép từng giờ Space với giờ hiện của đúng quả rồi lấy hiệu. Kiểm lại hai độ trễ 349 ms và 2,8 s.

Giữ Đinh, Bóng điều khiển, kích sớm, bom lăn tới chỗ dừng, thùng vỡ, nổ lây cả chuỗi, tia thật, khiên đã xác nhận và trễ mạng. Tầm bom lấy từ `tam_ne`. Thiếu hồ sơ thì lấy `tam_may_dai` [MÃ `nao/tam.py:50–52,83–98`, `nao/cua.py:105–113`]. Với máy giả định thả, dùng cùng cận cho mọi lần thử. Không mặc định tầm 8 khi thiếu dữ liệu, như `nao_pro.py:358,1083,2053` và `vong_noi.py:206` đang làm. Thử lại cảnh 060749 giây 65,92 [soi #6].

Sân thường đã trừ 86 ms ở đầu đợt, hoàn 30 ms cho tia dự báo và trừ 70 ms ở cuối. Sân gấp dùng bộ biên riêng [MÃ `nao/duong.py:76–92`, `nao/thong_so_choi.json:4–7`]. Không cộng trễ mạng lần nữa. Tách trễ phím của B5 khỏi biên mạng.

**Dựng sân đủ trễ tách khỏi chọn sân (soi2 #6, #43).** Ở NỀN, `cua_pro.py:124–125` tự bỏ phần trễ mạng ngay khi `tim2` rỗng. Lúc đó ray chưa được hỏi. Sửa như sau.

- `moi_nhip` chỉ dựng sân đủ trễ. Khi ray đang bật thì bỏ qua điều kiện ở dòng 124. Khi ray tắt thì giữ y như cũ.
- Tách nội dung dòng 125 thành hàm `CuaPro.ha_tre()`. Chỉ `_quyet_ray` gọi nó, và chỉ sau khi ray trả **HẾT LỐI**.
- Thử lần lượt bốn bậc. Mỗi bậc hỏi đủ: đi tiếp, lối thoát, trú. Mạng sạch thì không có bậc 3 và 4.

| Bậc | Sân | Trễ mạng | Được đặt bom, mở món |
|---|---|---|---|
| 1 | thường | đủ | được |
| 2 | gấp (`san_gap`) | đủ | cấm đặt thường, như `muc` = 1 hiện nay |
| 3 | thường | đã hạ, `tre_bo` = True | cấm |
| 4 | gấp | đã hạ | cấm |

- Thứ tự bỏ biên vì vậy là: biên thân và biên giờ của mình trước, trễ mạng sau cùng. Ngưỡng 316, vật cản và tầm bom không bao giờ bỏ.
- Nhịp sau bắt đầu lại từ bậc 1. Nhịp liền sau một nhịp đã xuống bậc 2–4 phải là nhịp đủ, không được là nhịp nhẹ. Ghi bậc vào log.

**Bốn câu trả lời của ray.** Mọi lần hỏi trả đúng một trong bốn: **CÓ** tuyến sống; **KHÔNG TỚI** (đích này vô nghiệm hoặc lỡ hạn, nhưng vẫn còn lối sống khác); **HẾT LỐI** (đã xét hết, kể cả trú); **DỞ** (hết ngân sách, chưa kết luận). Không bao giờ dùng DỞ như HẾT LỐI. [GÓI 1] Có 61 / 32.499 nhịp không có tuyến tới đích. Đó là KHÔNG TỚI, chưa phải hết lối.

**Tìm trực tiếp.** Mỗi trạng thái lưu nút với toạ độ thật, bên, hướng vào, khe giờ an toàn, quyền cắt, giờ tới, giờ có thể bấm, hạn bấm và thời gian đã chờ cho hẹn đó. Mang theo tập bom đang được miễn cho tới khi khung rời từng quả. Khe là khoảng thời gian qua B2 tại vị trí ấy. Tách các khe trước, giữa và sau các đợt tia. Tính khe khi cần và dùng lại trong cùng lần tìm trên cùng sân. Đừng dừng ở khe tới được đầu tiên.

1. Bắt đầu tại x, y và giờ mẫu thật. Mô phỏng phím đang trôi và phần đã chốt theo B5. Kiểm đường nhập, mọi điểm bấm trước G và lối ra. Không nối tắt tới G đầu. Rẽ trên đường qua G chỉ khi đủ bốn ô. Nếu thiếu đúng ô chéo, xét khúc cắt B1 theo cờ vừa cắt.
2. Mở từng cạnh vào mọi khe có thể đến. Tính giờ thật bằng quãng từng trục chia tốc tương ứng, cộng thời gian chờ, đổi bên, trôi và chạy bù chưa tính trong quãng. Khúc cắt là một cạnh liền 25,5 hoặc 48,5 px, đã gồm quãng game kéo. Khi xét an toàn thì thử cả giờ ra muộn thêm 8 ms. Gói 1 đang chừa 27 ms cho mỗi lần kéo; số đo cho thấy khoảng 10 ms là đủ. **CHỜ SỐ GÓI 1b.** Tính hai lượt trôi mỗi góc theo B7. Đối chiếu hạn từ giờ thật tới tư thế bấm.
3. **Lọc rồi mới so.** Chỉ xét tuyến sống và kịp hạn. So giờ tới thực trước. Với việc có hẹn, tính tới đúng lúc có thể làm việc, kể cả phần chờ hợp lệ. Khi bằng giờ mới so số rẽ, rồi giữ hướng hiện tại. Nếu vẫn hoà thì ưu tiên tuyến đang đi còn hợp lệ. Nếu vẫn chưa phân được thì chọn tuyến ít đoạn có một bên cháy hơn. Ngang và dọc ngang quyền. Không cộng phạt theo lần rẽ hoặc qua tâm. Áp luật A trước khi so, không dùng số rẽ để né cắt.
4. Muốn chờ nối hay chờ mở khe, chỉ được nhích dọc D hoặc N sạch trên cả quãng ít nhất 12 px theo B2 và B6. Tổng chờ cho cùng hẹn hoặc cùng khe tối đa 0,30 s. Không chờ tại O, giữa khúc cắt hay trên vùng thân sẽ dính. Trú để sống là quyền riêng ở B2, không dùng để kéo dài hẹn.
5. Nếu tới sớm trên 0,30 s, tìm đường dài hơn hoặc lượt tới muộn hơn sao cho phần còn phải chờ hợp lệ. Đặc biệt, trong khoảng trên 0,30 tới 0,48 s, không mặc định có thể chạy một vòng. Ví dụ, còn 310 ms thì chờ quá hạn. Vòng 4 × 40 = 160 px ở 333 px/s đã mất 160/333 ≈ 0,48 s chưa tính rẽ. Nếu không có cách đi vừa giờ thì bỏ hẹn và xét đòn khác. Với khoảng dài hơn cũng phải kiểm giờ và hình của từng vòng.
6. Tới điểm đặt chỉ là xong lượt đi. Thêm quả vào lịch, kiểm từ giờ bấm tới lúc thoát theo B7. Tới điểm làm việc khác cũng phải còn lối ra sau động tác. Kết thúc tuyến sống ở D hoặc N sạch qua các đợt đã biết, hoặc trú qua tia rồi đi tiếp được. Trước khi vào một ô, xét cả trường hợp các bom đang đếm làm mất nốt lối ra. [GÓI 1] Ca chặn: 095952 giây 173,73, hạt 2, vào H10C10 rồi bốn phía bị bom bịt, 480 px². **CHỜ SỐ GÓI 1b.** Kiểm toàn tuyến theo B2. Bác một tuyến thì xét tiếp các khe và tuyến khác.

Kiểm thoát chữ thập theo B2 trên từng lối sau thả. Không dùng giờ tới điểm bấm làm giờ đã thoát.

**Sổ chờ: nhận ra cùng một hẹn, cùng một khe (soi2 #41).** Cộng dồn giây đã chờ theo một mã, kể cả khi đổi nút, đổi bên hoặc tìm lại. Mã hẹn = (ô thả, mã bom gốc, quả thứ mấy). Mã khe = (mã bom gây đợt tia đang đợi, vạch đang đứng). Mã bom lấy từ `Khoang.nguon` trong `cua.lich.o`, vì `San.khoang` đã gộp mất nguồn. Mã này không đổi khi lịch xê vài ms. Tia thật không rõ nguồn thì dùng ô và giờ tắt, coi là một khi lệch không quá 50 ms. Bỏ sổ khi quả gốc nổ xong, đợt tia tắt hoặc hết trận.

**Khi nào dừng tìm (soi2 #17).** Vòng 160 px sinh ra vô số lượt tới muộn sau đợt tia cuối. Cắt như sau.

- Chân trời: việc có hẹn thì bỏ mọi lượt tới sau hạn bấm muộn nhất. Việc không có hẹn thì bỏ mọi lượt tới sau giờ tắt của đợt tia cuối đã biết, trừ lượt SỚM NHẤT tới mỗi trạng thái (nút, bên, hướng vào, quyền cắt).
- Gộp lượt: hai lượt cùng nút, bên, hướng vào, quyền cắt, tập bom miễn và cùng khe. Bỏ lượt muộn nếu chứng minh được lượt sớm chờ thay được: hiệu hai giờ tới không vượt phần còn lại của hạn 0,30 s VÀ chỗ đó có quãng chờ hợp lệ ≥ 12 px. Thiếu một điều thì giữ cả hai.
- Đã xét hết mà không lượt nào tới đích thì trả KHÔNG TỚI. Nhớ kết quả ấy cho đúng đích đó tới khi dấu sân đổi, để nhịp sau không tìm lại.

**LỖI ĐÃ BIẾT của hai bản mẫu** (soát lại 23/12 chiều, chạy trên ba trận lô 27, dưới 1 phút):
1. `tuyen.py` (vẽ hình đoạn 2, 3): chỉ kiểm từng đoạn nên bỏ sót ô chéo. Đoạn 2 có 3 chỗ rẽ sát bom không đi được: giây 84,33 (thiếu H10C11), 85,78 (thiếu H9C13), 85,92 (thiếu H10C11). Đoạn 3: 0 chỗ.
2. `ray_thu_ray.py` đã kiểm đủ bốn ô ở giữa tuyến. Trong 2.010 lần rẽ không có lần nào rẽ ở G thiếu ô giữa tuyến. Bản mẫu vẫn nới ở G đầu khi thân đang đè bom. Theo luật đo thì phải nới theo khung 40, không theo thân. Mẫu còn cho cắt hai lần liền ở 79/3.379 tuyến tới đích, tức 2,3 %. Mẫu chưa chọn bên và chưa nhớ hướng vào.

**SỐ PHẢI ĐO LẠI** sau khi có `ray.py` đúng luật. Cột phải là lần thử vá nhanh "cấm cắt hai lần liền" trên bản chép ở scratchpad, chỉ để biết cỡ sai. Gói 1 chưa đo bảng này.

| Số ở bản sáng | Từ đâu | Vá thử |
|---|---|---|
| Đoạn 2: đổi hướng 33 → 11, quãng đường 813 → 653 px, "100 % trên đường" | `tuyen.py` | chưa đo; 3 chỗ phải cắt. Mỗi khúc cắt chỉ đổi phím một lần nhưng vệt gãy thêm 1–2 khúc → ước 14–17 [SUY]. Đoạn 3 (49 → 10) không dính lỗi này |
| Không thấy chỗ an toàn: theo ô 48 lần, theo ray 6 / 3.470 (chỉ ray có 44, chỉ ô có 2) | `ray_thu_ray` | 48; **7** (44; 3) |
| Đi nối, 277 thời điểm: theo ô kịp 239, theo ray 232 (−3 %) | `ray_soi_ca` | 239; **225 (−6 %)** |
| Không có tuyến tới đích: 3 / 3.382 | `ray_thu_ray` | **11** |
| Tới chỗ sạch gần nhất: ray sớm hơn 34 ms (giữa), chậm hơn > 8 ms: 9 % | `ray_thu_ray` | chưa đo |
| Tới chỗ thả: ray sớm hơn 11 ms (giữa), p90 chậm 104 ms, > 60 ms: 15 % (đứng sẵn trên ray 11 %, ngoài ray 19 %) | `ray_thu_ray` | giữa như cũ, p90 thêm ~9 ms |
| 17 % chuyến có qua O, O chiếm 4,3 % số nút; số lần rẽ giữa 1, p90 3 | `ray_thu_ray` | chưa đo; phải tách "cắt" và "đi thẳng" |
| CPU, bảng dưới | `ray_thu_ray` | cả bản đồ thêm ~10 %; còn thiếu luật chọn bên và hướng vào |

→ Chỉ thay đường mà không đổi gì thì có thể mất 3–6 % lượt nối, nên giờ tới của ray phải được dùng ngay từ lúc nhận hẹn nối (B7).

**CPU** (Python thuần, chạy ở `nice`, nên hơi bi quan):

| Lần tính | giữa | p90 | p99 | lớn nhất |
|---|---|---|---|---|
| Bản mẫu, dừng khi tới đích [ĐO LẠI] | 0,55 ms | 1,5 | 3,2 | |
| Bản mẫu, cả bản đồ [ĐO LẠI] | 4,0 ms | 4,6 | 5,1 | |
| `San.tim2` hiện nay (không dính lỗi mẫu) | 1,1 ms | 1,5 | 2,1 | |
| `ray.py` gói 1, mỗi nhịp [GÓI 1] | 0,25–0,28 ms | | **13** | **~80** |
| `ray.py` gói 1b | CHỜ SỐ GÓI 1b | | CHỜ SỐ GÓI 1b | CHỜ SỐ GÓI 1b |

80 ms ở 333 px/s là 26,6 px chạy mù. Vì vậy gói 1 chưa được nối vào não. Đích của gói 1b là p99 ≤ 2 ms và lớn nhất ≤ 5 ms.

**Thứ tự việc trong một nhịp khi giờ có hạn (soi2 #15, #43).** Ngân sách thử là 2 ms cho phần ray. Kiểm sống không bị ngân sách cắt. Tìm đích và lập bản đồ thì được chia nhịp.

1. Dựng sân, cập nhật mẫu.
2. Kiểm sống lệnh đang giữ (B5).
3. **Duyệt sẵn MỘT hướng thoát** từ đúng chỗ và giờ này: hướng, tuyến tới chỗ sạch hoặc chỗ trú, giờ bấm cuối còn kịp. Cất vào `loi_san`. Nhịp nào cũng có, kể cả nhịp nhẹ. Đây là phần được dành giờ trước.
4. Tìm đích mới, lập bản đồ, chấm việc, trong phần giờ còn lại.
5. Duyệt cặp hướng và Space (B7.2).

Hết giờ ở bước 4 hoặc 5 thì **bỏ Space**, giữ tuyến cũ nếu bước 2 báo còn sống. Tuyến cũ hỏng thì đi theo `loi_san`. Không có `loi_san` thì mới xuống bậc sân kế, rồi tới cứu nguy. Kết quả DỞ không bao giờ mở cứu cũ. [Ca dựng, soi #15] 100307 giây 42,942, trễ 28,5 ms, quay ngay vẫn tới 339 / 327 px². Phải thấy nguy từ trước mẫu ấy.

Bản đồ cả sân tính tối đa 10 lần/s. **Bản đồ tính từ điểm chốt kế**, tức điểm bấm tiếp theo và giờ tới điểm đó, cộng nhánh quay đầu từ chỗ đang đứng. Nhờ vậy giờ tới trong bản đồ còn đúng cho tới khi bot qua điểm ấy hoặc dấu sân đổi. **Dấu sân** gồm: lưới, từng bom (mã, ô), từng lệnh chờ (ô, giờ), giờ nổ dự báo từng quả làm tròn 10 ms, tốc, giờ hết khiên, trễ mạng, bậc sân. Khi dấu sân đổi, bỏ kết quả cũ và phần tìm dở. Khi đích, hạn hoặc tư thế xuất phát đổi, chỉ dùng phần còn khớp sau khi kiểm lại từ thân và giờ hiện tại. Đường cũ chỉ là ứng viên.

## B4. (đã chuyển xuống PHỤ LỤC: giữ đích, TẠM GÁC)
Không có khoá đích, không có danh sách sự kiện được đổi đích. Phần chọn đích của não giữ nguyên. Việc đích đổi do B5 chịu.

## B5. Đích đổi, giữ tuyến
**Đích tự do, khúc đã bấm phải lái cho xong.** Bộ chọn việc có thể đổi đích mỗi nhịp. Lưu đích mới nhất và ghi từng lần đổi. Giữa đoạn giữ hướng đã duyệt. Địch rời vùng gốc thì nhắm chỗ thả mới tại cơ hội rẽ gần nhất còn kịp. Không khoá đích.

1. Với mỗi lối, tìm **điểm chốt**, tức chỗ cuối cùng còn chọn được lối khác. Khi rẽ thường, đó là điểm bấm đầu tiên, lấy giao của hai vạch làm mốc hình. Khi cắt, đó là điểm RỜI ở B1, vì qua đó game tự kéo dù chưa bấm gì. So với G, bốn điểm rời lần lượt sớm 8,5 px, 31,5 px, 17 px và 17 px. Điểm bấm duy nhất của khúc cắt nằm ở chỗ lên lại đường. Nếu phải đổi bên, tính cả thao tác đó. G thiếu ô không phải nơi để đứng quyết định.
2. **Chọn nhịp rẽ theo đúng thứ tự này (soi2 #40).** Từ vị trí thật, liệt kê các nhịp có thể đổi phím, có thời gian đọc, phím còn trôi và trễ tới 28,5 ms. (a) Bỏ nhịp nào làm thân dính hoặc mất đường lui. (b) Trong các nhịp còn lại, giữ những nhịp đưa thân vào đúng vạch đích, dự báo bằng bù 1,5 / 2,7 px ở B6. (c) Trong các nhịp ấy, chốt ở **nhịp muộn nhất**. Nếu bước (b) không còn nhịp nào nhưng (a) còn, lấy nhịp vào gần vạch nhất và sửa sau. Nếu đợi sẽ hụt thì chốt ngay. Nếu đã hụt, loại lối đó. 8 px chỉ là mốc thử để đo, không phải lệnh chốt cứng. Không trừ hai lần cùng một quãng trôi. Khi đích đổi sau chốt, dùng giao điểm gần nhất còn lái được sau phần đã bấm.
3. Trước khi vào đoạn, chứng minh có đường ra hoặc có thể kết thúc an toàn. Xét cả G cụt, mép sân và hai G khuyết liên tiếp. Sau một lần cắt mà lối duy nhất đòi cắt tiếp thì loại ngay từ đầu. Ở G đủ ô, xét cả bốn hướng, kể cả quay lại. Nếu bị bịt giữa đoạn, quay theo `chan` trước khi tới giữa ô kề vật. Không đi tới G khuyết để thử.
4. Nếu chỉ đổi đích trong khi cắt, đi hết khúc đã duyệt. Giữ cờ vừa cắt qua mọi lần đổi đích, đổi chủ phím và tìm lại. Khi Q hoặc ô kề bị bịt, đường ra mất hay thân sắp chạm tia, huỷ khúc cắt ngay. Tìm đường lui từ đúng chỗ đang bị kéo. Không xoá cờ để cắt bù.
5. [SUY, soi #13] Với mốc thử 8 px, đổi ngay sau chốt và cách lần bấm kế thêm 40 px thì tệ nhất phải đợi khoảng 48 px cộng trễ phím. Hai đầu là 48/333 s + 8,5 ms ≈ 153 ms và 48/290 s + 28,5 ms ≈ 194 ms. Đây là ca 40 px. Khoảng giữa các vạch có thể là 2 × 17 = 34 hoặc 80 − 34 = 46 px. Không suy ra trần chung 333/40 ≈ 8,3 lần rẽ mỗi giây.

**Chỉ `nguy` và `chan` được phá khúc đã chốt khi đang chạy.** Hẹn còn 94 ms được xét ngay trong nhịp, nhưng không được quay đầu giữa đoạn vì hẹn.

**Ưu tiên trước khi lỡ hạn.** Xét ngay quả chen, đường rút sau bấm và việc có hạn ngắn hơn thời gian đợi lần bấm kế, nhất là khi còn dưới khoảng 100 ms [soi #22a]. Dùng thời gian còn thật, không thêm ngưỡng cấu hình. Xét cả khi việc khác đang lái. Có thể nhận ngay nếu làm được trên đường đang chạy hoặc còn kịp bấm hợp lệ. Nếu không, bỏ hẹn chưa bấm. Lối thoát sau bấm được ưu tiên ngay, không đợi G như đổi đích thường.

**Kiểm sống ở mọi nhịp.** Từ x, y thật, xét các nhánh giữ tiếp, đổi ngay và quay ngay. Bao cả lệnh đang trôi, thời gian tới lần đọc sau, trễ phím p95 28,5 ms [MÃ `duong_nc.py:33–35`], quãng bị kéo và đường lui tới chỗ sống. Tìm giờ bấm cuối còn quay kịp bằng cách xét các giờ đổi lệnh theo mốc B2. Nếu giữ tới nhịp sau sẽ qua giờ ấy và không có đường đi tiếp an toàn, phát `nguy` ngay. Đừng đợi tới lúc S đạt 316. Khi đoạn hoặc lối ra bị chặn, phát `chan`. Chỉ hai mã này cho quay giữa đoạn ngoài động tác chờ đã duyệt. Ghi mã, giờ, vị trí và lối còn lại.

[Ca dựng, soi #15] Trên lịch tia 100307, giả sử đi xuống từ (197, 354) lúc 42,942. H10C6 cháy lúc 42,975 và H10C5 lúc 43,000. Dựng lại bằng cách giữ lịch tia, đổi lên ngay với trễ 8,5 rồi 28,5 ms, lấy đỉnh S theo B2 ở 290 và 333 px/s. Ở trễ cao, báo cáo soi cho 339 và 327 px². Phải phát hiện nguy từ trước mẫu này. Đây không phải vệt bot thật.

**Khi nào tìm lại tuyến nếu đích giữ nguyên.** Giữ các mốc thử cũ [SUY]. Chưa đo độ xê của lịch giữa hai nhịp. Xét lại nếu lịch xê quá 20 ms hoặc có đợt mới, mất đoạn hay mất ô ở G, tới trễ quá 40 ms, bị đẩy hoặc trượt lệch quá 6 px mà một nhịp sửa không được, hay tốc thay đổi. Khi kiểm lại từ đầu mà tuyến cũ vẫn hợp lệ và kịp giờ thì giữ tuyến. Tuyến thay cũng theo điểm chốt còn kịp ở trên, trừ khi có `nguy` hoặc `chan`. Không lấy các mốc ấy để bỏ kiểm sống. Chẳng hạn 19 ms xê lịch cộng 39 ms chậm chân đã mất 58 ms mà chưa chạm mốc nào. Ghi giờ đợi, G đã qua, lần quay lại và đoạn lặp giữa hai G, kể cả khi đích đảo A → B → A.

## B6. Lái
- Chạy một trục và giữ ít nhất một phím hướng khi đang lái. Bấm phím mới trước khi nhả phím cũ [ĐO SO_DO.md:50–51]. Trên đoạn thẳng giữ cùng phím. **Không nhả hết phím để đợi**, kể cả đợi dưới 0,2 s. Bản gói 1 đang nhả; phán quyết là sửa (soi2 #46).
- **Bù phím khi rẽ thường.** Giữ các giá trị thử 1,5 px khi rẽ vào N và 2,7 px khi rẽ vào D. Ở tốc khác, quy đổi xấp xỉ 1,5/333 s ≈ 4,5 ms và 2,7/333 s ≈ 8 ms. Dùng bù này để DỰ BÁO điểm vào ở B5. Không đổi thông số trước khi đo. **CHỜ SỐ GÓI 1b.**
- **Khi cắt: giữ phím, để game kéo.** Vào khúc cắt bằng đúng phím đang chạy. Không bấm gì ở điểm rời và ở tâm Q. Bấm một lần ở điểm lên lại, với bù của vạch đích: ca 1 và 2 lên đường dưới, bù 1,5 px; ca 3 và 4 lên đường dọc, bù 2,7 px. Trong lúc bị kéo, thân không tiến theo hướng phím. Đừng coi đó là kẹt và đừng gọi gỡ kẹt. Mỗi nhịp đọc lại vị trí thật rồi tính lại điểm bấm.
- **Hai kiểu sửa lệch, không dùng chung ngưỡng (soi2 #45, C82).**

| | Sửa để SỐNG | Sửa để BÁM VẠCH |
|---|---|---|
| Khi nào | lệch khỏi vạch quá **1,5 px về phía ô đang cháy hoặc sắp cháy**; hoặc đang ở sai bên D mà cột ấy sắp cháy | lệch kéo dài quá **2,4 px** VÀ còn chạy thẳng ít nhất **36 px**; hoặc cần cho `bom_chac` đạt |
| Làm lúc nào | ngay nhịp đó, không đợi mẫu sau, không cần còn 36 px | nhích một nhịp, tối đa một lần mỗi ô |
| Vì sao | ở N, lệch 1,5 px cho 240 + 32 × 1,5 = 288, lệch 2,4 px cho 316,8; ở D, cột chủ cháy, 1,5 px cho 285 + 15 × 1,5 = 307,5 | CHOT đòi nhắm đúng vạch; nhích nhiều thì tốn đổi hướng |
| Không sửa được thì | đi theo `loi_san` | giữ độ lệch, chạy tiếp |

- **“Lệch kéo dài”** = phím cũ đã hết trôi (quá 28,5 ms từ lần đổi phím cuối) VÀ hai mẫu liên tiếp cùng lệch quá 2,4 px về cùng một phía [SUY, ghép từ luật đợi hai nhịp ở dưới]. Kiểm cả nhích lẫn trở lại hướng chạy. Không nhận vạch khác chỉ vì thân trôi sang đó. Không bấm Space khi chưa đúng bên.
- Bình thường, sau một lần nhích, đợi thấy vị trí mới qua ít nhất hai nhịp trước khi nhích tiếp. **Nếu nhích hụt 0 px hoặc quá tay, xét `nguy` ngay trong nhịp phát hiện.** Không đợi hai nhịp hay tới ngưỡng tìm lại tuyến.
- Chờ nối hoặc chờ khe mở thì nhích dọc giữa hai điểm cách nhau ít nhất 12 px trên cùng vạch. Kiểm cả lượt trở lại và sổ chờ ở B3. Khi trú thì chạy trong quãng giữ phím đã chứng minh ở B2 tới khi tia tan. Không biến trú thành chờ nối.
- Nhịp đọc dài hơn 30 ms hoặc tốc vừa đổi trong 0,3 s thì không bắt đầu cắt [MÃ `duong_nc.py:50–51`]. Chỉ hoãn rẽ nếu đi thẳng vẫn an toàn và còn lối ra. So quãng cần căn chia tốc với cả mức 0,15 s và thời gian còn dư. Mức 0,15 s là `CAN_LAU`, chỉ ở thu-di-khe-2 `di_khe.py:21`; NỀN không có, phải chép (B7.8). Không đủ thì bỏ thao tác căn ấy và xét lại lối ra. Ca gốc: 125856 giây 89,55, bị chậm mà vẫn căn 21 px mất 350 ms rồi bí.

## B7. Nối vào não: ai quyết hướng và Space trong pha đánh

Mọi file:dòng ở B7–B9 là của NỀN. Chỗ ghi “chỉ ở thu-di-khe-2” là của `76d4c56`.

### B7.0. Cắm ở đâu, ai giữ gì

Có bốn chỗ cắm. Ngoài bốn chỗ này không rải thêm nhánh `if` ray khắp não.

| Chỗ cắm | Làm gì |
|---|---|
| 1. `CuaPro._san` [MÃ `cua_pro.py:297–321`] | Khi ray bật, đổi lớp sân vừa dựng sang `SanRay`, lớp con của `San`. Cách này đã có tiền lệ ở `SanDiem` (307–310) và `_lop_tru` (`nao_pro.py:33–44`). `SanRay` chỉ thay `tim` và `tim2`: hỏi ray rồi trả `KetQuaRay`. `cham`, `doan`, `sach_diem`, `o_trung` giữ nguyên của `San` cho cửa món. |
| 2. `NaoPro.quyet` [MÃ `nao_pro.py:182–240`] | Chèn đúng một dòng rẽ nhánh giữa dòng 201 và 202: ray bật thì `return self._quyet_ray(...)`. Phần 183–201 chạy y như cũ, một lần, cho cả hai đường. |
| 3. `VongNoi` [MÃ `vong_noi.py`] | Giờ tới, tư thế bấm và lịch hai quả lấy từ ray (B7.6). |
| 4. `VongPro.xu_ly` [MÃ `vong_pro.py:343–354`] | Xác nhận lệnh nào đã gửi thật (B7.7). Đề bài gói nối não phải cho phép sửa tệp này. |

Nhờ chỗ cắm 1, hai mươi nơi đang hỏi đường tự chuyển sang ray mà không phải sửa từng nơi: `nao_pro.py:367,400,745,928–929,1178,2074,2131`; `cua_pro.py:156,429,455,501,503,507,554–555,574,587,604,620`; `vong_noi.py:215–216`; `nao/cua.py:99`. Mỗi nơi vẫn có ca kiểm riêng (B11). `nao/viec.py:189–191` và `nao/cua.py:86–87` không còn được gọi trong pha đánh.

**`KetQuaRay` phải có cùng mặt với `KetQua`** [MÃ `nao/duong.py:39–70`], vì 126 dòng của não, món và vòng nối đang đọc nó.

| Trường, hàm | Ý nghĩa khi ray cấp |
|---|---|
| `i0` | ô theo hình (`o_cua`) của điểm xuất phát, như cũ |
| `sach[i]` | giờ sớm nhất tới một vạch của ô i, khi ô i sạch theo `San.sach_tu` VÀ thân đứng được ở vạch ấy. Ô chỉ có chỗ trú thì KHÔNG vào `sach`, nằm riêng ở `tru`. |
| `tru[i]` | điểm trú theo B2, chỉ việc “cho” được dùng. Không dùng nó để nâng dư cho cửa đặt hay múa (lý do cũ, `nao_pro.py:33–36`: chỗ trú nâng dư cửa thả thì vòng nối xong tụt 6 → 2). Vậy lối thoát sau khi thả phải tới một ô trong `sach`. Ngoại lệ duy nhất là quả kế của vòng đang dở, khi chỉ còn chỗ trú (B7.6). |
| `du(i)` | giây dư nhỏ nhất trên tuyến: giờ S chạm 316 trừ giờ thân đã rời chỗ ấy. Giờ cháy lấy từ `San.khoang` nên biên y như cũ. Không qua vùng sẽ cháy thì `MAI`. |
| `duong(i)` | tuyến chiếu ra ô theo P: [(ô, giờ vào, giờ rời)]. Phần tử đầu luôn là ô đang đứng. |
| `moi_nut()` | mọi lượt tới (ô, khe), kể cả ô chưa sạch. Khoá vẫn là ô × 16 + khe. Mỗi khe một lượt sớm nhất. |
| `luot[i]` (mới) | MỌI lượt tới ô i: điểm, bên, khe, hướng vào, giờ tới, hạn rời, dư, mã tuyến. Vòng nối dùng cái này, không dùng `moi_nut`. |
| `lay_dich(i)` | nhận ô chưa sạch làm đích ở lượt còn kịp hạn. Không có lượt nào thì trả False, không văng lỗi. |
| `o_qua`, `qua.nut`, `nut`, `khoa_sach`, `buoc_dau` | giữ tên. Mỗi nút vẫn là bộ năm (giờ tới, khoá cha, giờ rời, dư, ô bước đầu). `o_qua` = các ô mà tuyến tới đó có dư hữu hạn. |
| `tinh_trang` (mới) | CÓ / HẾT LỐI / DỞ (B3) |

**Ai giữ trạng thái.** `NaoPro` giữ một cụm `self.rs` cho cả trận: cờ `bat`, tuyến đang chạy, `loi_san`, cờ vừa cắt, sổ chờ, chủ phím, giờ mẫu đã cập nhật, bản đồ kèm dấu sân, lệnh chờ xác nhận. `VongNoi` giữ hẹn và lịch hai quả. `MonDanh` giữ bước của từng đòn món. `lai_ray` chỉ nhận tuyến rồi trả đề nghị phím. `CuaPro` giữ sân, lệnh chờ hiện và giờ khiên. `ray.py` không nhớ gì giữa hai lần gọi, trừ bộ nhớ khe theo dấu sân.

### B7.1. Một nhịp của `_quyet_ray`

**Lúc nào bật (soi2 #31).** Khoá tổng bật VÀ `ban.luoi` còn tối đa 14 thùng, cùng mốc với `duong_nc.py:31` và `thong_so_pro.json` `vong.thung`. Đếm từ mẫu của nhịp này, trước khi tính độ muốn farm ở `_pha` (456–477). `self.pha` “farm / xen / danh” là chuyện khác, không dùng để bật. Một khi đã bật thì giữ tới hết trận. Chưa có lưới thì là ngoài trận.

**Nhịp chuyển 15 → 14 thùng.** `NaoPro` nhận trong đúng nhịp ấy, từ x, y, phím thật. Xét từng thứ đang dở:

| Đang dở | Xử lý |
|---|---|
| Đang bay Lò xo (202–205) | Để bay hết. Ray nhận ở nhịp `_xong_nhay`, từ chỗ đáp thật. |
| Đinh lướt `mon.dl.dang`, đòn món lệch `mon.nl` / `kl` / `dung` | Để bài ấy làm hết (B7.5, chủ phím là món). Ray nhận khi bài trả `None`. |
| Hẹn nối chưa bấm quả nào (`kh`, k = 0) | Giữ hẹn. Tính lại giờ tới bằng ray ngay nhịp đó. Không kịp thì `_bo_vong`. |
| Đã bấm ít nhất một quả (k ≥ 1) | Giữ hẹn, coi là đang thoát: ray tìm lối ra trước, rồi mới xét quả kế. |
| Thả lệch chưa bấm (`lech`, `t_bam` rỗng) | `_bo_lech("ray")`. |
| Thả lệch đã bấm | Ray lái lối thoát từ chỗ thật. `_ket_qua_bom` vẫn chạy để chốt sổ. |
| `cho_tha`, `can_thu`, `_dnc_*`, `_khe_*`, `_chuyen`, `_tru_*`, đẩy thùng `day` | Xoá. |
| `giu_mat`, `giu_ranh`, `cua.cho`, `_loi_rut`, `_loi_chen`, `cam_tha`, `cam_goc` | Giữ nguyên tới khi hết hạn của chúng. |

**Đổi trận.** `xoa()` (154–164) không xoá `q_cu`, `cho_tha`, `giu_mat`, `_rut`, `_chac` và các biến trú. Khi ray có mặt, thêm `_ray_xoa()` do `xoa()` gọi, xoá cả `self.rs` và những biến ấy. Khoá tổng tắt thì không gọi, để nhánh cũ không đổi.

**Móc trú cũ.** `_boc_tru` (1743–1753) bọc `cua.moi_nhip` và `cua.duyet_di` ngay lúc khởi tạo (152). Không gỡ. Cho `_them_tru` (1796) thoát ngay khi `rs.bat`. Khi đó `_tru_o` luôn rỗng, `_cat_tru` ở 794 và `_chon_tru` ở 863 tự không chạy, `_tru_chon` rỗng nên lớp bọc `duyet_di` cũng không xen vào.

**Các bước trong nhịp.**

1. **Ngoài trận.** Nếu chưa vào, thiếu người hoặc lưới, đã xong, đã gục hoặc không còn sống, bỏ lệnh chờ gửi rồi trả `_viec.NGOAI` [MÃ `nao/viec.py:22,183`]. Phần chốt sổ ở 187–190 đã chạy trước đó.
2. **Cập nhật mẫu đúng một lần (soi2 #32).** `_mau_ray(ban, tam, s, sks, giu)` là nơi DUY NHẤT gọi, theo thứ tự: `tt.cap_nhat` → `suc` → `cua.moi_nhip` (trong đó đã có `_lay_mon`, tức đọc món, Đinh, khiên, tốc) → `san` → `_ghi_mang` → suất → `_nhin_dich` → `can`, `do_can`, `da_pha`, `_thung`, `muc_nho`. Suất = số bom của mình trừ bom mình đang nằm trừ `len(cua.cho)`. `rs` nhớ giờ mẫu; gọi lại cùng mẫu thì trả kết quả cũ. Ở NỀN, ba nhánh `_nhip_luot` (263–264), `_nhip_mon_lech` (296–297) và `_nhip_tha` (328–332, 342–343) tự cập nhật rồi có thể trả rỗng, nên nhịp đủ cập nhật lần hai. Thêm cho ba hàm này một tham số nhận mẫu đã cập nhật; có tham số thì bỏ qua các dòng ấy, không có thì y như cũ.
   `cua.tren_duong` tính lại mỗi nhịp, kể cả nhịp nhẹ, từ thân thật: đang chạy dọc, |lệch ngang| trong `dnc.dx_giu` và ô bên đi được. Không dùng lại `_tren_cu` (183, 340).
3. **Bị nhốt.** Huỷ đẩy thùng, lướt, món lệch, thả lệch chưa bấm, lệnh chờ và Space. Giữ Kim và pet ở 194–200. Trả hướng `huong_tru` như `nao/viec.py:186`. Khi thoát, nhận lại từ mẫu thật.
4. **Phần game hoặc món đang ép:** đang bay, Đinh lướt, đòn lệch. Lấy đề nghị phím của chúng, đi tới bước 9.
5. **Kiểm sống** lệnh đang giữ và duyệt sẵn `loi_san` (B3, B5). Có `nguy` hoặc `chan` thì bỏ qua việc mới, đi theo `loi_san`.
6. **Nhịp nhẹ** (có `cho_tha` hoặc `can_thu` từ nhịp trước). Giữ tuyến và phím đang chạy, chỉ duyệt lại rồi thử quả đã hoãn. Huỷ nhịp nhẹ và tính đủ ngay, KHÔNG cập nhật mẫu lại, khi có một trong các điều: ô thả đổi, vừa nhốt được máy, có bom mới, thùng vỡ hoặc bị đẩy, mất khoang tia, dữ liệu cũ, tiêu đã ném chưa nổ [MÃ 323–333]; thêm: tốc đổi (nay chỉ bỏ cờ ở 340), lịch xê quá 20 ms, hẹn đổi, nhịp trước ở bậc sân 2–4.
7. **Cho ray cấp lượt tới rồi mới chọn việc (soi2 #33, #18, C72).** Lấy `KetQuaRay` từ bản đồ còn khớp dấu sân. Bản đồ đang DỞ thì nhịp này không gọi `_chon`; giữ việc và tuyến cũ nếu còn sống. Có bản đồ thì gọi `_chon(kq, suat, giu, sach)` (792–866). `_chon` không phải sửa chỗ lọc: dòng 819–821 lọc theo `kq.moi_nut()`, mà `kq` nay là của ray.
   - Giữ cách sinh việc, điểm, `giu_dich`, thứ tự xét, lọc dữ liệu cũ, bom chờ, thử bịt, trừ điểm.
   - `_thoat` (`nao/viec.py:61–79`) và `_thoat_noi` (557–571) ước lối ra theo bước ô từ tâm. Khi ray cấp được lối sau thả tại vạch thì dùng lối đó. Hai hàm này không được loại một việc mà ray thấy còn lối.
   - `_thu_loi` (856) vẫn chạy TRƯỚC `_rut_chac` (858). `_ke_hoach` chỉ gọi một lần mỗi nhịp: ở 664 khi chọn việc thường, ở 800 khi dữ liệu cũ và đang trong vùng tiêu, hoặc trong `_noi_tiep` khi `sach` rỗng.
   - `HetLoiNem` có thể ném từ 811, từ `_xac_nhan_ra` gọi ở 857 và ở 860. Bắt cả ba bằng một `try` quanh `_chon`, chuyển thẳng sang bước cứu nguy, mã `het_loi_nem`. Không mở lại đòn nào trong vùng tiêu ở nhịp đó.
   - **`sach` rỗng** thì không cứu ngay. Thử nối tiếp trước, rồi trú. `_noi_tiep` (1888–1897) đòi `_tron()`, mà `_tron()` chỉ đúng khi công tắc `tron_diem` bật; ở NỀN nó TẮT nên hàm này luôn trả rỗng. Khi ray bật, đổi điều kiện thành: đang có hẹn và đã bấm ít nhất một quả. `_tru_song` (1876–1886) đang hỏi `cua.diem_tru` theo ô; hỏi ray tại chỗ trú của nó, cùng các kịch bản `_may_tai_cho`.
   - Đích đầu vô nghiệm thì xét ứng viên kế theo cùng cách chấm. Chưa có việc thì theo B7.6.
8. **Lái và thao tác.** `lai_ray` trả hướng theo tuyến. `ck.nhip` (1274) gọi đúng một lần, với ô kế của tuyến và hạn rời 30 ms, trừ khi đang chờ, trú, bị kéo trong khúc cắt, khoan, đẩy, Đinh. Phím nó trả chỉ là đề nghị. Rồi hỏi thao tác `_dat` (dưới đây).
9. **Duyệt cuối** cặp (hướng, Space) bằng `duyet_ray` (B7.2).
10. **Ghi lệnh chờ gửi**, trả `QuyetDinh`. Chưa ghi là “đã bấm” (B7.7). Những biến mà phần khác của não đọc vẫn phải đặt như NỀN: `self.kq`, `self.dich` (điểm cộng `giu_dich` đọc nó), `self.dang`, `self.giu_h`, `self.q_cu`. Việc ghi sổ cuối nhịp ở 234–240 (`_ghi_o_bom`, `nho_ranh`, `dt_tinh`) cũng giữ.

**Cứu nguy (soi2 #20).** Chỉ vào khi ray trả HẾT LỐI ở cả các bậc sân B3, hoặc khi `HetLoiNem`. Thứ tự giữ như 1106–1118: đá bóng mở lối, nhảy Lò xo, bật khiên, rồi điểm ít tia nhất.
- Mỗi cách chỉ được THỬ MỘT LẦN trong một nhịp. Duyệt hỏng thì ghi là đã thử và sang cách kế. Cấm gọi lại `_da_mo_loi`, `_nhay_thoat`, `mon.cuu` trong nhịp đó.
- `_nhay_thoat` (1184) và `mon.cuu` (`mon_danh.py:1177–1182`) tự xếp phím món và tự ghi giờ dùng. Chạy chúng trong sổ nháp dưới đây.
- Điểm ít tia nhất chọn trên ray trước. Kiểm đường bóng lăn, chỗ dừng, đường bay, lúc đáp, khiên và đường ra. Khi đang bay hoặc đang thoát sau Đinh, tính cả phần game còn ép đi.
- Cách cứu cũ `_cuu_diem` (1120–1162), gồm cả điểm giữa ô, là lưới cuối. Mỗi lần dùng ghi mã `cuu_cu`, giờ, chỗ đứng, hướng, bậc sân, lý do cạn lối, kết quả. **Đếm mỗi lần là lỗi**, kể cả khi cứu được. Không gộp theo khoảng ghi thưa 0,5 s của `pro_het_duong`.
- Nếu cả lưới cuối cũng bị `duyet_ray` bác: **không lặp lại bước cứu**. Trong các lệnh đã quét ở nhịp này (bốn hướng và giữ nguyên), lấy lệnh có S lớn nhất nhỏ nhất. Bỏ Space. Ghi `cuu_het`.
- Ca phải giữ: 125856 giây 146,25 [`kiem_pro.py:1758–1769`].

**Hỏi thao tác, thử nhiều cặp mà không ghi bừa (soi2 #35, #19).** Thứ tự ưu tiên khi trùng nhau giữ như NỀN: **thoát bắt buộc → món → hẹn nối → đòn lẻ → farm → múa** [MÃ `_dat` 1993–2047]. `_dat` đã gọi `_dat_vong` ở 2003; không gọi thêm lần nào từ ngoài. Phải gọi qua `self._dat`, vì `mon/bang_v.py:129–149` bọc hàm này để hoãn Space khi bảng V đang mở.

Trong lúc thử, `_dat`, món và cứu nguy ghi thẳng vào nhiều biến. Bọc mỗi lần thử bằng một **sổ nháp**: chụp các biến dưới đây, chạy, rồi duyệt. Bị bác thì trả lại hết.

| Ghi ở đâu [MÃ] | Biến phải chụp và trả lại |
|---|---|
| `mon_danh.py:323–353,382–392,660–725,1005–1014` | `t_mon`, `da_dung`, `nao.bam`, `cho_gui`, `cho_space`, `t_kich`, `kip`, `kl`, `nl`, `buoc`, `khien_tay`, `dai_khien`, `t_danh`, `kieu_cu`, `don_o`, `giu_mat`, `cho_nem`, `cho_kq`, `theo`, `cho_bom_kich`, `ld` |
| `cua_pro.py:102–112,254–256`; `mon_danh.py:673,807` | `cua.cho`, `dang_no`, `kich_space`, `ranh_thuoc`, `thu_ke`, `san_thu`, `kq_thu` |
| `nao_pro.py:1184,2021–2045,2085–2086,2148–2150` | `nhay`, `het_nhay`, `noi_dem`, `so_don`, `kieu_cu`, `nho`, `hang`, `t_cum`, `n_cum`, `o_cum`, `qua`, `nghi`, `cach`, `_loi_rut`, `_loi_chen`, `t_space`, `lech`, `giu_ranh`, `do_bom` |
| `vong_noi.py:329–395,235–239` | `kh` (chép sâu), `som_hai`, `tron_den`, `cam_goc`, `t_dong` |
| `nao_pro.py:2044–2045` | trạng thái bộ số ngẫu nhiên. Trả lại để lần thử sau rút đúng số ấy. |
| mọi `self.sk(...)` trong lúc thử | đưa vào hàng đợi; chỉ ghi ra khi lệnh được gửi, hoặc ghi kèm nhãn `thu` khi bị bác |

KHÔNG trả lại các biến ghi nhớ lý do bác: `cam_tha` (cấm nhánh khác lách cửa 0,25 s ở cùng ô, 2113 và 2122), `bac_dat`, `dem_bac`, `vi_don`, `t_vi`. Suất và số ngẫu nhiên chỉ mất khi lệnh gửi thành công. Ca thử: bác cặp đầu, nhận cặp sau, suất chỉ trừ một lần và số ngẫu nhiên chỉ rút một lần.

**Thu mọi đề nghị trước khi duyệt.** Những nhánh dưới đây không được tự trả phím.

| Nơi đang chen vào quyết định [MÃ `nao_pro.py`] | Cách đưa về cùng một nơi |
|---|---|
| 202–217, 259–307 | Hướng bay từ `q_cu`, Đinh từ `_nhip_luot`, món lệch từ `_nhip_mon_lech` là đề nghị ở bước 4. Giữ cả thời hạn game tự lái. |
| 309–317 `_khong_di_bua` | Bỏ. Nó trả lại hướng đã bị bác hoặc nhả hết phím. Thay bằng `loi_san`. Thử ca 130312 giây 153,5. |
| `nao/viec.py:197–214` | Không chạy trong pha đánh. Căn đẩy và farm tại đích thành đề nghị của việc đó (B7.5). |
| 224 `_go_ranh` (2156–2172) | Đề nghị nhích về vùng chắc. Trên vạch hiếm khi cần. |
| 225–227 `_nhay_thoat(..., False)` | Nhảy đổi bên là đề nghị, trong sổ nháp. Không dùng khi vừa chốt lối ra. |
| 228 `_giu_sau_ranh` (2174–2184) | Chỉ còn là phép KIỂM. Dòng 2184 nhả hết phím để giữ ô: bỏ. Thay bằng: trước khi bấm, phải chứng minh hướng đang chạy giữ nguyên ô tới hết quãng chốt; không được thì bác Space từ trước. |
| 229–233 giữ mặt ném, `_giu_mat_chac` (283–288) | Đề nghị có hạn. Phải còn một hướng hợp lệ trong suốt quãng giữ. Hết đường thật thì bỏ giữ mặt. |
| 1244–1267, 1269–1274 | Lắc khe, chạy thẳng giữa hai quả, giữ tâm, gỡ kẹt: `lai_ray` hoặc việc riêng đề nghị. |

**Chuỗi cặp phải thử mỗi nhịp.** (hướng tuyến, Space nếu có) → (hướng tuyến, không Space) → (`loi_san`, không Space) → cứu nguy. Hướng bị bác thì bỏ cả cặp. Nếu chỉ bỏ Space, kiểm lại đường khi không có quả đó. Không gọi `_dat` với hướng vừa bị bác. Nếu còn ai thay hướng sau duyệt thì duyệt lại cả cặp trước khi trả phím.

### B7.2. Từng điều kiện của `duyet_ray`

`CuaPro.duyet_ray(san, x, y, giu, h, tuyen, dat=None)` trả (được, lý do, dư, lối rút, S lớn nhất). `dat` là danh sách quả định đặt hoặc kích, với giờ hiện của từng quả. `NaoPro` gọi đúng một lần cho mỗi cặp. Nó thay các việc của `duyet_di` [MÃ `nao/cua.py:74–89`, `nao/duong.py:143–204`]. Duyệt mọi phím ray, kể cả giữ nguyên, nhích, quay, rẽ, cắt, gỡ kẹt, cứu, nhịp nhẹ và phím dự phòng. **Phím dự phòng phải qua đủ mọi điều kiện như phím đầu**; ở NỀN, `_diem_chot_huong` (1417–1443) vẫn trả lại phím gốc khi mọi phím tránh đều bị bác.

1. Chọn đúng sân theo bốn bậc ở B3. Sân thường giữ ô cấm, món hại, bẫy và biên thường. Ghi rõ bậc. Không nới vật cản, tầm bom hoặc ngưỡng thân.
2. Từ x, y, phím thật và tốc thật, tính vị trí giữa và cuối lệnh trong `tam_xet` = 30 ms [MÃ `nao/thong_so_choi.json:10`]. Bác `o_cam` nếu vào ô không đi được. Kiểm vật bằng khung 40: ô mới quét qua, bom thật, bom chờ và ô cấm thêm, với luật miễn B1. Tính đường bị gãy khi trượt và khi bị kéo, không nội suy một đường thẳng nối hai đầu.
3. Giữ phép thử `_phim_duoc` (1413), `_truot_tia` (1404), `_mot_quet` (1698), `truot_vao_tia` và `quet_phim` [MÃ `duong_nc.py:491–589`]. Quét mọi thời điểm nhả phím cũ từ 0 tới 28,5 ms. Xét cả hai phía của mốc đổi ô, tâm và ngưỡng trượt. Lấy tốc não cho đầu gần và ít nhất 333,8 px/s cho đầu xa [MÃ `duong_nc.py:527–531`]. Lấy nhịp dài hơn giữa mẫu thật và 30 ms. Với mẫu 30 ms, quét giữ tới 30 + 28,5 = 58,5 ms, đổi tới 30 + 2 × 28,5 = 87 ms.
   **Truyền sân vào, không đọc `self.san` (soi2 #39).** `_truot_tia` (1406), `_mot_quet` (1702) và `diem_toi` (`cua_pro.py:433–436`) đang đọc sân chính. Thêm tham số sân; không truyền thì y như cũ. Khi thử Space hay món, truyền sân của đúng khả năng đang thử.
4. Thử cả sân thật và giả sử có thêm bom bịt trước mặt trong quãng ấy, kể cả sau khi phím cũ trôi. Xét trượt vào tia khi thùng chéo vỡ. Nếu trượt, tính thêm 35 ms theo `cua_pro.py:433–436` đúng một lần. Nếu ô trước thông mà ô chéo bịt, tính quãng kéo về giữa làn tại giữa ô theo B1, rồi kiểm lại từ chỗ và giờ hết kéo. Phép tính kéo chỉ có ở thu-di-khe-2, phải chép (B7.8).
5. Thay phép thử `San.cham` bằng B2 ở giữa, cuối và mọi mốc trong lệnh. Bác `cham_tia` khi thân dính. Thay `sach_diem` bằng phép kiểm các đợt còn lại tại thân ở điểm đi và điểm tới. Một bên cháy không tự làm cả vạch thành vùng cấm.
6. Khi đi từ sạch vào vùng thân sẽ bị trúng, bắt buộc có quyền đi qua trên tuyến đã duyệt. Cấm đi xuyên `cam_qua` của bom mù giờ hoặc đang bay. Nếu sai thì bác `tu_sach_vao_nguy`. Phải ra trước giờ cháy với dư 30 ms (B2). Đây là dư đi qua, tách với 30 ms đã hoàn cho dự báo ở B3. Nếu xuất phát đã nguy, tìm lối rút ngay theo giờ thật.
7. Nếu cuối lệnh chưa sạch, tìm lại từ từng chỗ tới có thể có và đúng giờ tới sau trôi, trượt hay kéo. Giữ lượt thử cứu thứ hai tương ứng `cho=9.0` ở `nao/cua.py:86–89` để tìm khe sau và chỗ trú hợp lệ. Khoảng tìm 9 s không cấp quyền đứng trong vùng nổ hay chờ nối quá 0,3 s. Sau khi trú vẫn phải đi tiếp được. Không còn lối thì bác `het_duong_lui`. Phục hồi sân và giờ sau từng lần thử.

**Sân thử có bom chưa hiện (soi2 #39).** Ở NỀN có ba chỗ sai giờ và sai chủ:

| Ở NỀN | Phải làm |
|---|---|
| `_lich` gán mọi quả thêm là của MÌNH (`cua_pro.py:279`) | `them` = [(ô, giờ HIỆN, tầm, chủ)]. Quả của máy lấy tầm theo B3. |
| Vòng nổ lây không xét quả bị lây đã hiện chưa (`nao/nguy.py:90–94`) | Quả hiện sau khi tia tắt thì không bị lây. Hiện lúc tia còn thì nổ ở giờ muộn hơn giữa (giờ hiện) và (giờ tia tới). Hiện trước thì như cũ. Không sửa `nao/`: chép `nguy.tinh` (66–106) thành hàm riêng trong `nao_pro/`, thêm đúng điều kiện này, gọi từ `_tinh` (259–274) khi ray bật. |
| `san_them` (411–418) chỉ ghép tia của một quả, không cho quả ấy kéo nổ quả khác | Khi ray bật, `san_them` dựng lại `_lich` với mọi quả giả đã có trên sân đó cộng quả mới, rồi `_san`. Sân phải nhớ danh sách quả giả và `no_som` đã dùng để dựng nó. Nơi gọi giữ nguyên: 425; `nao_pro.py:366,926`; `vong_noi.py:215`. |

Máy thả tại chỗ thì quả hiện sau 50 ms. Máy đi thêm 0,2 s rồi mới thả thì quả hiện sau 200 + 50 = 250 ms, không phải 50 ms như `cua_pro.py:423` và `nao_pro.py:926` đang tính cho cả hai kịch bản của `_may_tai_cho` (2049–2054). Mỗi kịch bản mang giờ hiện của nó. Thử ba ca quanh giờ hiện: tia tắt trước, tia còn cháy, tia tới sau. Ca gốc: H9C9 rút từ 2,424 s còn 199 ms. Dựng lại cả lịch nặng hơn ghép tia; đo riêng giờ tính. Nhánh `nua-o-goi2-tach` có công tắc `bit.no_lay` sửa cùng lỗi này nhưng chưa lọc, chưa soi; không gộp vào đây.

### B7.3. Ô thả, tư thế và cửa đặt

[MÃ `nao/duong.py:27`, `cua_pro.py:130–190`, `nua_o.py:22–32,47–57`] `o_cua(x,y)` lấy hàng theo y. Bom lấy theo P = (x, y + 4). Trong 4 px cuối hàng hai cách có thể cho hai ô khác nhau. Muốn dùng `bom_chac`, ô của P trong cả quãng chốt phải trùng ô định thả và `o_cua` lúc bấm.

| Ô thả | Điểm trên ray và điều phải kiểm |
|---|---|
| Ô A khi đi ngang | Nhắm y = cy + 8,5 trên đường dưới của A. P cách biên hàng dưới 20 − 8,5 − 4 = 7,5 px. Xét cả quãng chạy ngang còn lại trước khi chốt ô. |
| Ô A khi đi dọc | Nhắm x = cx ± 17. P cách biên cột 3 px. Muốn đặt vào cột bên thì đổi sang đúng vạch của nó cách 6 px. Duyệt lại từ vị trí thật. |
| Hàng kế khi đi xuống | Từ G dưới của A đi 10 px thì y = cy + 18,5. P đã sang hàng sau nhưng `o_cua` vẫn ở A. Không bấm. Chỉ xét khi y đã sang hàng, P đủ biên và cả quãng chốt đạt. |
| Hàng trên khi đi lên | Tại G dưới của ô hàng trên, P cách biên dưới của hàng đó 7,5 px và đang đi xa biên. Kiểm đúng cột và toàn bộ quãng chốt. Không tự động bấm khi vừa tới G. |
| Ô ngay dưới A khi đang đi ngang ở A | Không nhích xuống để đặt. Tìm đường trái, phải hoặc dưới của chính ô muốn đặt. |
| Đang trong khúc cắt | Không đặt. Đợi lên lại đường. |

**Quãng chốt ô phải quét theo tuổi mẫu thật (soi2 #42, C76).** NỀN xét 6 + 30 = 36 ms, với phím cũ ăn thêm đúng 6 + 12 = 18 ms [MÃ `cua_pro.py:175–179`, `thong_so_pro.json` `tre_mau`, `tre_phim`, `quyet`]. Hai số ấy quá hẹp. Lô 27 có 56 / 254 lần bấm mẫu đã cũ hơn 6 ms, p95 là 8,04 ms, lớn nhất nêu ra là 14,04 ms ở 100307 giây 130,750. Phím cũ có thể trôi tới 28,5 ms. [SUY] Ví dụ trên N, đang sang phải ở x = cx + 11 rồi đảo trái: sau 18 ms chỉ tới +17,0 nhưng sau 6 + 28,5 ms tới +22,5, đã sang cột khác. Sửa:

- Quãng xét = tuổi mẫu thật lúc duyệt + 30 ms. Tuổi mẫu = đồng hồ lúc này trừ `s["t"]`, cùng đồng hồ như `_con_lech` (2226–2231). Bàn giả không có đồng hồ thật thì thử cả 6 và 14 ms.
- Trong quãng đó, thử phím cũ nhả ở mọi lúc từ 0 tới 28,5 ms. Gom mọi ô bom có thể rơi. Mọi ô ấy phải qua cửa đặt, qua `thu_ke`.
- Chỉ bấm khi P luôn cách mọi mép ít nhất 2 px, tức −18 ≤ x − cx ≤ 18 và −22 ≤ y − cy ≤ 14, hoặc mọi ô có thể rơi đều còn lối.
- Kiểm lại tuổi mẫu ngay trước khi trả lệnh. Nếu đã quá mức dùng để duyệt thì bỏ Space nhịp đó.
- Sau Space chỉ xét phần thời gian còn lại. Không nhả hết phím để chờ giữ ô.

Đây là rủi ro tính ra. Chưa có quả nào rơi sai được xác nhận vì lý do này.

**Sau khi thả (B1).** Khi quả hiện mà khung còn đè ô bom thì đi hướng nào cũng được, kể cả rẽ ngay. Rời hẳn thì quả ấy là tường. Lối thoát vì vậy chỉ còn bị giới hạn bởi tia, bởi vật khác và bởi việc không quay lại được.

**Chỉ thay câu hỏi tìm đường thoát** của `duyet_dat`, `duyet_don`, `duyet_tai` bằng tìm trên ray, từ tư thế và giờ thật của từng lần thử. Chỗ cắm 1 lo việc này. Giữ nguyên các cửa sau.

- [MÃ `nao/cua.py:92–102`, `nao_pro.py:1993–2047`] Giữ điều kiện theo việc, suất sau khi trừ bom còn nằm và bom chờ, cấm trùng ô, nghỉ giữa hai Space, mạng khựng, dữ liệu cũ, `tre_bo`, mức gấp, hạn, lợi ích, giữ suất và tránh đốt món. Kiểm khả năng bị kích sớm. Không để đổi nhánh xoá lý do vừa bị bác.
- [MÃ `nao/thong_so_choi.json:10–11`, `thong_so_pro.json:17`, `cua_pro.py:130–168,438–459`] Giữ hộp thường và hộp đòn ở đầu và sau `du_doan`. Nửa rộng tương ứng là 20 − 8 = 12 và 20 − 5 = 15 px. Khi bị `sat_ranh`, ray chỉ dùng lối đã có là `tren_duong` đúng thực tế và `bom_chac` đạt. Không nới hộp. Giữ dư đặt thường 0,15 s và dư đòn 0,04 s. Khi hỏi trước bằng `duyet_tai`, truyền điểm thật qua `dung`, cả giờ, quả trước và máy gần. So dư theo cửa đang hỏi.
- Với mỗi ô có thể nhận bom, dựng sân thử riêng. Giữ cả ô chính và các khả năng kề của `do_bom`, `thu_ke`. Bác ô kề bị chặn, có bom, có lệnh chờ hoặc không đủ dư. Lấy dư thấp nhất giữa các khả năng. Giữ `_duyet_sau` (2090–2105) gọi `_duyet_mot_o` (2107–2122) trên từng sân với giờ nổ của quả tương ứng. **Phải có một PHÍM ĐẦU dùng chung, sống trên mọi sân khả dĩ**, khi chưa biết bom rơi ô nào. Hai lối thoát đòi hai phím đầu trái nhau thì bác.
- [MÃ `nao_pro.py:352–368,2090–2146`, `vong_noi.py:182–233,329–381`] Giữ `_bit_duong`, `_bit_sau_tha`, `_bit_duoc`, `_con_thoat`, `_bi_bit_cuoi`, `_ra_bi_khoa`, `_het_cua`, `_tui_lua` và `song_neu_may_tha`. Dùng đúng điều kiện từng nhánh cho khiên, máy sát, quả gần nổ, số cửa và số ô thoát. Không áp `_het_cua` của quả giữa cho quả cuối.
- **Đếm ô thoát giữ cách cũ, rồi mới kiểm đường (soi2 #11).** `_con_thoat` (2140–2146) và `_o_thoat` (621–635) chỉ xét khi có máy trong 7 ô. Chúng đếm số ô SẠCH tới được trong sáu bước, không đi qua ô sát máy, trên từng sân. Giữ nguyên cách đếm và các mức: 4 cho đòn lẻ, 2 cho vòng, 8 hoặc 10 cho múa, 4 từ quả thứ hai của vòng (2119). KHÔNG thay bằng đếm ô dọc một tuyến: tuyến dài có thể đi qua ô nguy, tuyến ngắn có thể có nhiều lối. Thêm một điều: trong các ô đã đếm, ít nhất chừng ấy ô phải có đường ray thật tới nơi, trên cả sân chính lẫn từng sân `thu_ke`. Hai bên của cùng một D chỉ tính một ô. Ca gốc 132359.
- [MÃ `cua_pro.py:259–321,420–431`, `nao_pro.py:2049–2054`] Thử máy thả tại chỗ và ở chỗ dự báo sau 0,2 s, mỗi kịch bản với giờ hiện riêng (B7.2). Chạy các phép thử bịt trên chính các ô khung và thân đi qua. Canh các cảnh 150751 giây 95,34, 232433 giây 165,13, 145019 giây 138,6 và chuỗi lây ở H9C9 [soi #11].

### B7.4. Cửa món

Giữ các cửa món dưới đây. Chỉ câu hỏi còn đường đi sau động tác là chuyển sang ray, qua chỗ cắm 1. Không sửa cơ chế món, cách chọn lúc kích hoặc các biên riêng. Ở đó `san.cham` và `san.doan` vẫn là của `San`, chặt hơn B2; đứng ở vạch của cột đang cháy có thể bị bác kích dù thân mới chồng 285 px². Chấp nhận, ghi số lần.

| Cửa hiện có [MÃ `cua_pro.py`] | Điều phải giữ |
|---|---|
| 461–510 | Với Bóng điều khiển, `_san_thu_kich` phải dựng cả trường hợp kích nổ và trường hợp Space đặt bom thường vào từng ô có thể rơi. Kể cả khi bấm lại, `duyet_no` và `_duyet_no_san` phải qua trên mọi sân. Nếu qua ranh thì thử đường từ cả hai đầu. Space kích không được tạo bom chờ ảo (254–256). |
| 513–558 | Giữ `duyet_kich_lech` và `duyet_dung`. Kiểm tư thế, phía dựa, từng đợt, máy thả, khiên và lối sau khi tia cuối tắt. |
| 489–510, 560–577; `nao_pro.py:283–288,796–812` | Giữ `giu_nem`. Với Phi tiêu, thử cả cuối quãng giữ mặt và hết trôi. Giữ hướng ít nhất 50 ms [ĐO SO_DO.md:232]. Không dời giờ nổ. Hỏi đường từ đúng giờ hết giữ, đủ dư và ra ngoài vùng ném. Thử ca 161448 giây 77,45 [`kiem_pro.py:593–613`]. |
| 579–620 | Giữ `duyet_dinh`, `duyet_goc` và `duyet_luot` theo từng kiểu Đinh. Giữ cửa khiên đã xác nhận ở kiểu cần khiên. Kiểm đường vào, chờ, giờ Space, nổ sớm và muộn, đường ra và lối sau khi hết khiên. Không lấy cửa của kiểu này thay kiểu kia. |

### B7.5. Giao và nhận quyền lái

[MÃ `nao_pro.py:1195–1274,2156–2184,2269–2304`] Một việc chỉ được đề nghị phím trong phần đã nhận. Quyền này không bao gồm quyền tự gửi phím. Kể cả việc chưa bật khoá con cũng phải qua nơi chốt B7.1 khi khoá tổng đang bật ở pha đánh.

1. Khi giao từ ray cho việc riêng, truyền giờ mẫu, x, y thật, tốc, hướng đang giữ, lệnh chưa ăn và phần còn trôi. Gửi cả bom chờ và giờ bấm, ô có thể rơi, khiên đã xác nhận cùng giờ hết, điểm phải tới, hạn, bên đặt, cờ vừa cắt, hẹn và lối thoát đã duyệt. Ghi rõ ai đang lái, phần game buộc đi, lúc hết quyền và lý do được rời đường.
2. Bên nhận dựng lại từ đúng trạng thái ấy. Kiểm đường tới tư thế, quãng giữ, điểm và giờ trở ra, kể cả khi hẹn khác xen vào. Nếu không đủ thời gian hoặc mất lối thì không nhận. Bỏ hẹn không còn làm được. Với quả đã bấm, giữ đường thoát cho tới khi thân sạch hoặc có lối thay thế đã duyệt.
3. Khi trả về ray, truyền lại đủ các trường trên theo mẫu mới. Không giả định đã về tâm, hết trôi, hết tia hay đã dùng xong khiên. Ray kiểm phần còn bị ép đi, đường nhập lại vạch, hướng đầu, lối sau đó và hạn kế. Chỉ đổi chủ sau khi bên nhận qua kiểm. Nếu hỏng thì giữ bài thoát còn sống, bỏ hẹn và gọi cứu khi cần. Ghi cả lần nhận lẫn lần từ chối.
4. Không dùng `_huong_lech` (2285–2297) trả `None` rồi đòi cả hai hướng đều nhả trong `_san_sang_lech` (2299–2304). Trong pha đánh không mở thả lệch mới: `_lech_cho` (2269) không được gọi. Quả cuối thả ngay trên vạch hoặc ở G. Nếu không có hướng giữ được tư thế trên đường thì bỏ cơ hội đặt đó.

**Ai lái từng đoạn của `_huong0` cũ (soi2 #34).** `_huong0` (1195–1242) và `_huong` (1269–1274) không chạy khi ray bật. Từng nhánh của chúng:

| Nhánh ở NỀN | Khi ray bật |
|---|---|
| 1197–1202 chạm máy nhốt | Ray tới vạch gần nhất trong tầm chạm. Chỉ đoạn cuối giao cho `toi_diem`, khi `_cham_duoc` cho (B7.8). Hỏi lại mỗi nhịp. |
| 1203 Đinh đang ở ô của nó | Giao `_giu_tam` cho tới khi bài Đinh xong và thân sạch. |
| 1204–1207 `ra_kip` (kéo thân về giữa khi lệch dưới −8 hoặc trên 3 px) | Nhánh này có vì cửa kích cũ bác khi thân thấp ≥ 9 px. Kiểm lại: đứng đúng vạch sạch mà `duyet_no` cho thì kích ngay tại vạch. Vẫn bị bác thì theo câu CHỜ NGƯỜI DÙNG dưới đây. |
| 1208–1209 khoan (căn khi lệch quá 8 px) | Giao phần căn và quay mặt khi đã nhận quyền. |
| 1211–1213 ném | Ray tới vạch cùng hàng hoặc cột với quả. Giao phần quay mặt `huong_nem`. |
| 1214–1218 sau khi bấm quả thả lệch | Không để bài cũ lái. Lối thoát đã duyệt của ray lái ngay, trước chờ nối và trước chạy thẳng. |
| 1219–1225 đợi trong ô nối | `lai_ray`: chờ trên vạch theo sổ chờ. |
| 1226–1227 `_thang_noi` | `lai_ray`: tuyến thẳng giữa hai quả. |
| 1228 chỗ trú cũ | Trú trên vạch theo B2. |
| 1229–1242 chọn làn, `huong_dung`, `chon_huong` | Bỏ. Không có phím dự phòng theo ô. |
| 1274 `ck.nhip` | Một lần mỗi nhịp, chỉ đề nghị (B7.1 bước 8). |
| `_khe_dem` (1684), `_do_chuyen` (1712) | Bỏ. Thay bằng log ở B10. |

**Mốc nhặt hụt.** Ray đi qua vạch của ô món trước. Coi là hụt khi thân đã ra khỏi vùng nhặt, tức lệch dọc quá 16 px hoặc lệch ngang quá 20 px, thêm 86 ms trễ máy chủ (`tre_server`) và một nhịp mẫu, mà món vẫn còn trong `mau.do` và không có máy nào ở ô đó. Khi ấy mới được rời vạch đúng quãng lấy món (lý do 2), nếu còn lối. [SUY] Mốc này chưa đo; ghi giờ món mất sau mỗi lần đi qua để chỉnh.

| Việc và tỷ lệ thời gian trong pha đánh lô 27 [ĐO phát lại, bản trước B7] | Ai lái và khi nào phải giao |
|---|---|
| Múa chiếm 48,1 %. Đòn lẻ chiếm 1,8 %. | Ray tới đúng điểm thả trên vạch, đặt và thoát. Địch rời vùng thì theo B5. |
| Việc chờ chiếm 29,8 %. Cứu nguy chiếm 0,1 %. | Ray đưa thân tới chỗ sạch, trú, nhích đúng hẹn hoặc chạy vòng. Khi chưa có việc, vẫn để ray lái. Cứu theo B7.1. |
| Nối chiếm 10,8 %. | Khi đã bật nối, ray lái từ lúc đi tới, trong lúc giữ thế bấm, giữa các quả và lúc rút. Trước khi bật, kiểm giao hai chiều với nối cũ. Không trao quyền chỉ vì cùng ô. |
| Nhặt chiếm 2,8 %. | Đi đường dưới hoặc đường dọc của ô món trước. Lệch dọc 8–16 px nhặt được 76/77 lần. Lệch ngang 14–20 px được 26/28 [ĐO `ray_do_nhat`]. Hụt mới rời vạch. |
| Chạm chiếm 2,6 %. | Như bảng trên. Canh 060749 giây 156,4. |
| Đinh, Đinh góc và Đinh lướt | Ray tới điểm vào. Giữ bài riêng theo lý do 3 cho tới khi đã thoát sạch. Thử 100621 giây 52,959 khi Đinh không khiên tại x = 438,9 và y = 195,2. Giao sớm về tâm có thể đưa thân vào tia [soi #22]. |
| Bóng điều khiển, Phi tiêu và khiên | Ray tới chỗ đặt, kích hoặc ném. Giữ thao tác riêng đã duyệt ở B7.4. Với Bóng điều khiển, kiểm bài đặt, chạy một ô, đổi bên rồi kích theo đường thoát chữ thập. Chỉ kích từ 120 ms sau đặt [ĐO SO_DO.md:231]. Dùng khiên theo giờ đã xác nhận. Không tự miễn rời đường cho Bóng điều khiển cũ. |
| Khoan, đẩy thùng, Lò xo và `ra_kip` | Chỉ giao đúng phần căn bắt buộc hoặc lúc game tự lái. Lò xo phải xác nhận đáp. Xử lý cách đếm theo câu hỏi bên dưới. Đá mở lối do nhánh cứu B7.1 xét. |
| Farm chiếm 2,8 % trong pha đánh. | Khi còn tối đa 14 thùng, ray lo cả hướng ở ô đích. Khi còn nhiều hơn 14 thùng, giữ cách cũ. |

**CHỜ NGƯỜI DÙNG về việc buộc vào giữa ô.** Cách thứ nhất cho phép và đếm riêng đúng phần game buộc vào giữa ô khi khoan, đẩy thùng, dùng Lò xo hoặc làm `ra_kip`. Cách thứ hai tính là lỗi nếu quãng đó không thuộc bốn lý do. Trong lúc chờ, ghi tách phần này để có thể trình cả hai cách tính. Chưa thêm lý do miễn.

### B7.6. Nối, quả chen và lúc chưa có hẹn

**Ai giữ lịch (soi2 #37).** `VongNoi` giữ, cho từng quả của hẹn: ô, giờ bấm, bên, điểm bấm, gốc, số thứ tự, giây đã chờ. Ray giữ đường và dư theo từng sân thử. Hai bên nói với nhau qua `luot[i]` và mã tuyến.

- **Giờ tới.** `_toi` (49–54) đang gộp mỗi ô còn một giờ sớm nhất. Thay bằng danh sách `luot[i]`: mỗi điểm, mỗi bên, mỗi khe một lượt. Không gộp.
- **Bỏ cả ba chỗ hiệu chỉnh 14 / v**, vì giờ của ray đã tính tới đúng điểm bấm: (1) `mep` ở 160, dùng ở 161 lúc nhận hẹn; (2) cũng `mep` ấy ở 173 trong `_lich_hai`; (3) hai lần ở `_uv_noi`, 297 và 299. Khi ray tắt thì giữ nguyên.
- **Tư thế.** `_dung_noi` (268–271) và `diem_cho_tha` (273–283) trả điểm trên vạch do lượt tới chỉ ra. Không lấy tâm ô, không lấy chỗ lệch 9 px (`cua_pro.py:454`). **Cấm hỏi lại từ chỗ gần tâm khi thiếu dư**: bỏ nửa sau của dòng 262.
- **Hỏi hai quả.** Duyệt cả hai giờ trước khi nhận vòng hai quả, như `_lich_hai` (166–180). Đường từ điểm bấm quả đầu tới điểm bấm quả hai phải là một tuyến ray đã duyệt, có quả đầu trên sân. Đừng đổi hẹn một quả đang kịp sang cặp hai quả mà quả hai không tới kịp. Khi quả đầu đã bấm thì cập nhật sân và thử lại quả sau.
- **Khi nào lịch cũ hết đúng.** `_dau_ban` (94–96) chỉ nhớ lưới, mã bom và SỐ lệnh chờ. Thêm: ô và giờ của từng lệnh chờ, giờ nổ dự báo từng quả làm tròn 10 ms. Khác đi thì bỏ cả phần duyệt dở `_cho_duyet`.
- Giữ `_bam_con`, `_han_bam` và khoảng nghỉ giữa hai quả. Mỗi góc tính trôi theo phím cũ và thời gian bù lại, tương ứng hai lượt trôi trong phép thử hạn [MÃ `nao_pro.py:1622–1648`]. Không cộng lại quãng vào vạch nếu thân đã ở đó. Kiểm giờ tới cho cả lượt sau khi xen việc khác.
- Giữ cách chọn gốc, lịch và lợi ích. Sân đổi, hẹn không còn kịp hoặc lối rút mất thì bỏ hẹn. Giữ nghĩa vụ `_noi_tiep` và `_tru_song` với điều kiện mới ở B7.1. Nếu chỉ còn chỗ trú trên ray, vẫn xét nối tiếp khi đủ dư và thử máy thả vẫn sống.

**Quả chen: nối liền vệt trước rồi mới giữ vòng (soi2 #22a).** Phải có ngay từ gói 2. [MÃ `nao_pro.py:897–963,1094–1104,2017–2087`] Khi đòn lẻ, farm hoặc múa xin đặt trong lúc đang có vòng, giữ `_chen_duoc` sau các cửa cũ. Ở NỀN nó giữ vòng quá dễ: dòng 2071 giữ chỉ vì khiên còn đủ; dòng 2072 chỉ xét dư ở ô hẹn mà không xét có tới được ô ấy sau khi chen không. Sửa: chỉ được giữ vòng khi có MỘT vệt liền, trên sân đã có quả chen, từ chỗ và giờ này → bấm quả chen → tới điểm bấm của hẹn trước hạn → bấm → thoát. Khiên chỉ làm bớt tia trên sân đó, không thay phép thử này.
- Có vệt liền thì giữ vòng. Không có nhưng còn lối đủ dư thì bỏ vòng khi thực sự bấm và giao ngay lối vừa duyệt cho `_rut_chac`. Không còn lối thì bác quả chen.
- Giữ lối rút của quả chen sắp nổ kể cả khi không có máy gần. Mỗi nhịp thử lại khả năng bị bịt. Không đi theo hẹn đã bỏ. Không chờ G kế để bắt đầu rút.
- `_rut_chac` tự thay cây đường của `kq` ở dòng 947. Với `KetQuaRay` thì thay cả đối tượng, gồm `luot` và `tru`, và báo tuyến mới cho `rs`.

[ĐO, soi #22a] Lọc lần hỏi `pro_chen` ở 100307 giây 134,809. Từ ô 119 tới 88 chỉ dư 94 ms, ít hơn ca đợi 153–194 ms ở B5. Đối chiếu 100621 giây 67,709 từ 125 ra 171 dư 221 ms. Lô 27 có 46 + 32 + 29 = 107 lần hỏi chen. Canh ca mất lối vì theo hẹn cũ ở 192205 giây 153,16 bằng `kiem_pro.py:799–898`.

**Khi chưa có hẹn.** Giữ 2–3 gốc lệch giờ là MỤC TIÊU. Con số 49 % của `ray_vi_dich` là phần mẫu có hẹn, không cho biết thời gian có đủ gốc. Chưa có gốc đầu thì tìm chỗ thả gốc qua cách chấm hiện có. Nếu chưa có suất hay chưa có điểm đặt hợp lệ thì đi tiếp trên tuyến an toàn để chuẩn bị đòn sau. Không tự thả hết suất.

**Vòng quanh đoạn vừa nối chỉ chạy khi hết việc thật (soi2 #46).** Tới đích mà chưa có việc mới KHÔNG tự động chạy vòng 2 × 2 như gói 1 đang làm; mỗi vòng ấy mất ít nhất 0,96 s. Chỉ chạy khi không còn mối nối, không có gốc cần thả và không có việc nào khác được chấm. Tìm vòng kín quanh đoạn vừa nối hoặc gốc gần nhất. Kiểm từng vạch, mọi góc đủ bốn ô và giờ qua từng điểm. Hai vòng minh hoạ có chu vi 4 × 40 = 160 và 4 × 80 = 320 px. Chia cho 333 được khoảng 0,48 và 0,96 s trước trễ. Nếu chưa có gốc nào thì đi quanh vùng của đòn dự kiến. Không có vòng kín thì đi sang đoạn sạch còn lối tiếp. Đang chạy mà bị chặn thì bỏ vòng. Có đích mới thì rời vòng theo B5.

**Cấm chạy lặp hai ô thay cho vòng (C89).** Tách hai thứ nhìn giống nhau. Chờ hợp lệ: có mã hẹn hoặc mã khe trong sổ chờ, ở một vạch, tổng ≤ 0,30 s. Quay lại vô ích: vào lại ô vừa rời trong 1 s mà không có mã chờ, không phải trú, không phải `nguy` / `chan`. Loại sau là lỗi, ghi `lap_hai_o` kèm việc đang giữ phím. Nếu chỉ còn trú để sống thì ghi lý do và thời gian. **CHỜ NGƯỜI DÙNG ở gói nối** về suất giữ lại và cỡ vòng theo cả hai câu A8.

### B7.7. Gửi phím và xác nhận đã gửi (soi2 #36)

Sau khi não trả quyết định, vòng ngoài còn làm nhiều việc có thể đổi hoặc nuốt phím:

| Nơi [MÃ] | Có thể xảy ra |
|---|---|
| `vong_pro.py:291–318` (`_phim_la`, chạy giữa `quyet` và lúc gửi hướng) | Nhả hết phím 0,4 s để thử xem người dùng có đang bấm không. |
| `nao/choi.py:111–115` | Gửi hướng, rồi Space, rồi món thụ động. |
| `mon/bang_v.py:31–40` | Bảng V đang mở hoặc đang thử người: hướng, Space và món đều bị nuốt. `space()` trả False nhưng nơi gọi không đọc. |
| `nao/choi.py:127–136` | Bấm lại phím khi giữ hướng 0,3 s mà không nhúc nhích. |
| `vong_pro.py:349–350` | Bảng V vừa đóng: nhả hết rồi giữ lại. |
| `vong_pro.py:353` | Gửi món não đã xếp, SAU Space. Có thể không gửi được. |

- `NaoPro` chỉ giữ **lệnh chờ gửi**: hướng, Space đặt hay kích, danh sách món, sổ nháp trước lệnh. Không gọi `da_bam_space`, không ghi `t_space` ở `_quyet_ray`.
- Cuối `VongPro.xu_ly`, sau dòng 353, gọi `nao.da_gui(...)` với bốn sự thật: hướng đang giữ (`dk.giu`), Space đã gửi hay chưa và lúc nào (`dk.t_space` có mới hơn lúc bắt đầu nhịp không), từng món gửi được hay không (`BamMon.bam` trả `None` là không; `_bam` ở 278–283 phải trả kết quả ấy ra), có lần nhả hết phím nào trong nhịp không.
- Gửi đủ thì chốt sổ: `t_space`, `cua.da_bam_space` đúng một lần cho lệnh đặt, đẩy các dòng log đang đợi. Space hoặc món không gửi được thì trả lại sổ nháp của phần ấy, ghi `khong_gui` kèm lý do. Nhịp sau tính lại từ đầu, không coi là đã thả.
- **Mất phím** (có nhả hết, bảng V mở, hoặc game báo nhận hướng (0, 0)): bỏ dự báo trôi cũ, coi như không giữ phím nào, `cua.giu` = None, bỏ khúc đã chốt. Nhịp sau nhận lại từ mẫu thật. Nếu khi đó `loi_san` không còn kịp thì xét cứu.
- Bảng V chỉ được mở khi `yen_bang` (172–175) cho. Khi bảng đang mở thì ray không lái được; `yen_bang` phải hỏi thêm: chỗ đang đứng có an toàn suốt 0,35 s ở đúng thân hiện tại không.
- Không đụng cơ chế nhường người dùng. Bấm hướng mới rồi mới nhả hướng cũ như `phim.py` đang làm.
- Phát lại và bàn giả không gửi phím thật: `da_gui` coi là gửi đủ, trừ ca kiểm cố ý báo hỏng.

### B7.8. Phải chép gì từ `thu-di-khe-2` (76d4c56)

[ĐO `git diff bot-auto 76d4c56 -- Bot_auto/nao_pro Bot_auto/nao Bot_auto/mon`: khác ở `di_khe.py` (mới), `duong_nc.py`, `nao_pro.py`, `vong_noi.py`, `kiem_pro.py`, `thong_so_pro.json`. `cua_pro.py`, `nua_o.py`, `mon_danh.py`, `nao/`, `mon/` giống hệt.] Dòng ghi dưới đây là dòng ở `76d4c56`.

**Phải chép vì là sửa lỗi an toàn:**

| Mục | Ở đâu | Lý do | Chép thế nào | Ca bàn tay canh |
|---|---|---|---|---|
| `_cham_duoc` + chỗ gọi + công tắc `cham.duyet_duong` | `nao_pro.py:1252–1264`, gọi ở 1206; `thong_so_pro.json:52` | 060749 giây 156,4: nhánh nhắm máy nhốt giữ phím lao vào ô đang cháy. Bản ấy: 123 ca, dính 2 → 0. | Chép, thay phần tìm lối bằng ray, và **sửa một lỗ**: dòng 1258 trả True ngay khi khiên đủ tới lúc chạm. Phải kiểm cả đường ra từ chỗ chạm sau khi hết khiên. Sân của `CuaPro._san` đã trừ khiên sẵn (NỀN `cua_pro.py:315–320`), nên chỉ cần bỏ lối trả sớm ấy. | Chép 6 ca `kiem_pro.py:2348–2354`. Thêm ca có khiên tới chạm nhưng hết khiên không còn lối. |
| `keo_px`: game kéo về giữa làn vì ô chéo trước | `duong_nc.py:665–671` | NỀN không tính kiểu kéo này. Đi xuống ở ô 97 khi ô chéo bịt sẽ trễ 51 ms so với dự báo. | Chép ý, viết theo luật B1: kéo ở đúng giữa ô, có miễn bom theo khung 40, mép sân như tường (bản ấy bỏ qua mép cột). | Chép 2294–2302 và 2303–2306. |
| `_duyet_keo`: kiểm lại đường từ cuối quãng kéo | `di_khe.py:107–127` | Cửa đi cũ coi như thân tiến ngay. Ô 97 còn 60 / 75 ms thì dính. | Thành điều kiện 4 của `duyet_ray`, áp cho mọi phím. | 2294–2302 |
| Phím dự phòng qua đủ cửa | `di_khe.py:158–182` | NỀN `_diem_chot_huong` trả lại phím đã bị bác. | Đã thành luật ở B7.2. | 2286–2292, và ca ép hướng dự phòng ở B11 |
| Dư mỏng thì so đi tiếp với sửa lệch, ở hai mức trễ | `di_khe.py:75–104` | Ô 69, tia chữ thập, dư dưới 50 ms: bốn biến thể lên 349–369 px². | Chép nghĩa vụ, không chép hàm: `duyet_ray` xét cả hai nhánh. | 2247–2288, 2289–2292 |
| Giới hạn căn khi chậm `CAN_LAU` = 0,15 s; không căn khi mẫu dài hay tốc vừa đổi | `di_khe.py:21,156,197,235,248` | 125856 giây 89,55: căn 21 px mất 350 ms rồi bí. | Chép số và điều kiện vào `lai_ray` (B6). | 2196–2197 |
| Phanh trước ranh khi gần mép ô | `di_khe.py:198–211,236–238` | Trôi quá tay lọt sang ô bên lúc định đặt hoặc lúc cột bên sắp cháy. | Thành luật chọn nhịp ở B5 và quét ô bom ở B7.3. | 2307–2312 |

**Không chép, chỉ giữ nghĩa vụ hoặc bỏ hẳn:**

| Mục | Vì sao |
|---|---|
| `_can_goc`, `_du` (`di_khe.py:41–72`) | Vá cho giờ tới tính theo ô. Ray tính giờ thật tới điểm bấm. Giữ tình huống 2313–2316 làm ca hẹn 720 ms, ba góc. |
| `_kip_goc_hai`, tham số `thu` của `_lech_chon`, đoạn lọc trong `_ke_hoach` (`vong_noi.py:87–106,183–186`; `nao_pro.py:2265`) | Chỉ phục vụ thả lệch và chỉ chạy khi `di_khe` bật. Ray không mở thả lệch trong pha đánh. Nghĩa vụ còn lại là “đừng bỏ hẹn một quả đang kịp để lấy cặp không kịp”, đã ghi ở B7.6. Ca gốc `giu_qua_lech` (`kiem_pro.py:228–240`). |
| `duong_co_khe` thêm phần kéo, `_doi_duong` thêm `lech` | Đổi đường theo ô. Ray tính quãng kéo ngay trong giờ của tuyến. |
| `di_khe.huong`, `LAC`, `_duoi_chay`, `nua_o.di_khe` | Cách đi cũ. `_duoi_chay` trái điều đã chốt về một bên cháy. |
| `_do_chuyen` gọi sớm, log `pro_khe_giay` | Chỉ để đo. Thay bằng log B10. |
| `_luat_khe_cu` và các ca bàn tay đã sửa trong `kiem_pro.py` | Chỉ ghim công tắc cũ. Không được chép đè lên ca của NỀN. |
| `cham/` ở `76d4c56` | CŨ hơn NỀN: thiếu SO NỀN, `do_rung.py`, `mat_do.py`. Không chép ngược. |

Bản sửa sau đó của `di_khe` là `d531ce2`, chưa lọc và chưa soi. Không lấy gì từ đó.

## B8. Hàm bị bỏ và nghĩa vụ chuyển sang ray

Bảng áp dụng khi ray nhận việc trong pha đánh. Giữ nguyên đường cũ lúc tắt và trong pha farm nhiều thùng. Cột cuối là dòng của `kiem_pro.py`: số trơn là ở NỀN, số có dấu * chỉ có ở thu-di-khe-2 và phải chép tình huống sang. **Ca gốc KHÔNG tự kiểm được ray (soi2 #12, #38).** Nhiều ca chỉ hỏi một hàm cũ có trả rỗng không, hoặc đòi lệch 12, 19–20, 11,5 px hay chạy giữa ô, trái với ba vạch cố định. Dùng lại tình huống; điều kiện đạt viết mới theo bảng ca RAY ở B11. Không sửa, không xoá ca cũ.

| Nơi bỏ cách lái cũ [MÃ NỀN] | Ai chịu trách nhiệm khi ray nhận việc | Tình huống gốc |
|---|---|---|
| `nao_pro.py:1195` · `_huong0` | Bảng ở B7.5. `lai_ray.py` nhận đúng chủ phím và giữ cửa chạm ở đoạn cuối. | 2348–2354* |
| `nao_pro.py:1269` · `_huong` | `duyet_ray` kiểm lại cả đề nghị gỡ kẹt trước khi đổi phím. | 1026 |
| `nao_pro.py:1278` · `_huong_nc` | `ray.py` tìm thẳng trên các vạch và phân biệt kẹt một bên với hai bên. | 959–961, 2191–2193* |
| `nao_pro.py:1445` · `_huong_diem` | `duyet_ray` xét thân, trôi và vật mới bịt trên cả hướng định dùng lẫn hướng thay. | 1752–1756 |
| `nao_pro.py:1919` · `_dnc_can` | `lai_ray.py` bỏ lần căn quá lâu khi nhịp dài hoặc tốc vừa đổi. | 1042–1047, 2196–2197* |
| `nao_pro.py:1379` · `_diem_gio_tha` | `ray.py` tính lúc vào hộp sau khi bẻ hướng thật. | 1799–1800 |
| `nao_pro.py:1417` · `_diem_chot_huong` | `duyet_ray` bắt buộc quét trượt và thử bịt với mọi phím cuối. | 1253–1264 |
| `nao_pro.py:1672` · `_doi_duong` | `ray.py` xét lối qua 96 khi đường xuống bị kéo muộn. | 2009, 2303–2306* |
| `nao_pro.py:1255` · `_thang_noi` | `lai_ray.py` giữ thẳng giữa hai quả khi cả đoạn còn thông. | 2061 |
| `nao_pro.py:1244` · `_lac_khe` | `lai_ray.py` kiểm lệnh còn trôi, ô thả và hạn chờ trước mỗi lần nhích. | 2053, 1416 |
| `nao_pro.py:1616` · `_tra_ban` | `ray.py` tính dư của cả đường và giờ cháy tại chỗ đang đứng. | 1989 |
| `nao_pro.py:1622` · `_tra_vong` | `ray.py` kiểm hạn kể cả khi việc khác xen vào hẹn. | 1869 |
| `nao_pro.py:1633` · `_gio_hop` | `ray.py` tính hai lượt trôi mỗi góc và không cộng lại phần đã vào vạch. | 1800, 1869 |
| `nao_pro.py:1652` · `_thu_khe` | `duyet_ray` kiểm cả dư lúc vào và quyền nhích ra xa tia. | 1989–1992 |
| `nao_pro.py:1662` · `_hen_lai` | `ray.py` loại hẹn đã lỡ và kiểm lại hẹn khi tới lượt lái. | 1997 |
| `nao_pro.py:2285` · `_huong_lech` | `lai_ray.py` giữ một hướng hợp lệ và chuyển đúng bên đặt. | 2053 |
| `nao_pro.py:2299` · `_san_sang_lech` | `duyet_ray` xét tư thế đang đi và hạn gửi. Không đòi nhả hai phím. | 2053, 2082 |
| `nao_pro.py:33` · `_lop_tru` | Giữ lớp bọc trên nhánh nền. `ray.py` tách trạng thái trú khỏi đường theo ô. | 1498 |
| `nao_pro.py:1743` · `_boc_tru` | Không gỡ móc. `_them_tru` thoát ngay khi ray bật (B7.1). Không cho kết quả trú lọt sang sân thử đặt. | 1491, 1498 |
| `nao_pro.py:1755` · `_tim_tru` | `ray.py` kiểm đường vào, vùng trôi và quãng giữ phím suốt đợt. | 1474–1482 |
| `nao_pro.py:1796` · `_them_tru` | `ray.py` giữ phương án trú trên vạch khi đường ô rỗng. | 1495 |
| `nao_pro.py:1811` · `_dat_tru` | `ray.py` lưu riêng điểm, bên, giờ tới và dư của lần trú ở `tru`. | 1533 |
| `nao_pro.py:1814` · `_cat_tru` | `ray.py` tách chỗ trú khỏi đích đánh cùng ô khi đổi việc. | 1533 |
| `nao_pro.py:1824` · `_tot_tru` | `ray.py` truyền đúng tuyến trú đã chọn cho bộ lái. | 1495 |
| `nao_pro.py:1827` · `_chi_tru` | `ray.py` nhận lối trú duy nhất nếu qua kiểm máy áp. | 1566 |
| `nao_pro.py:1831` · `_chon_tru` | `ray.py` so lại dư khi máy tới gần. Không để lựa chọn trú xoá đường rút. | 1533 |
| `nao_pro.py:1845` · `_la_tru` | `lai_ray.py` kiểm đúng điểm và giờ của tuyến trú, không chỉ so ô. | 1533 |
| `nao_pro.py:1849` · `_duyet_di_tru` | `duyet_ray` kiểm lại từ cuối lệnh tới đúng điểm trú sau trôi. | 1482, 1533 |
| `nao_pro.py:1856` · `_sau_tru` | `lai_ray.py` cập nhật trạng thái trú theo quyết định cuối. | 1495 |
| `nao_pro.py:1860` · `_huong_tru` | `lai_ray.py` không đảo vào tia. Giữ thân trong quãng đã duyệt. | 1482, 1495 |
| `nao_pro.py:1899` · `_huong_diem_tru` | `lai_ray.py` tính cả độ trôi khi giữ điểm và lúc ra khỏi đó. | 2045–2050 |
| `nao_pro.py:1912` · `_ghi_tru` | `lai_ray.py` ghi khi nhận và mất chỗ trú cùng chủ phím. | 1533 |
| `duong_nc.py:665` · `duong_co_khe` | `ray.py` kiểm lại giờ, vật cản và tia của tuyến thay thế. | 2009 |
| `duong_nc.py:347` · `bang_px` | `ray.py` cộng quãng thật từ phía đang đi tới phía rẽ. | 1617–1621 |
| `duong_nc.py:320` · `quang_duong` | `ray.py` lưu đúng trục, hướng vào và số lần đổi phím. | 1800 |
| `duong_nc.py:339` · `px_ca_duong` | `ray.py` tính quãng từ x, y thật, kể cả khi đã nằm trên đường. | 1629 |
| `duong_nc.py:211` · `lan_doc` | `ray.py` kiểm riêng hai vạch dọc, ô bên và đợt cháy. | 1648–1655 |
| `duong_nc.py:234` · `lan_ngang` | `ray.py` xét ô dưới theo giờ, không cấm vì một hàng cháy. | 1660, 2292* |
| `duong_nc.py:377` · `lan_doc_diem` | `duyet_ray` thử bom mới khi phím cũ còn trôi dọc. | 1206, 1264 |
| `duong_nc.py:592` · `lan_ngang_diem` | `duyet_ray` kiểm trượt vì bịt phía trước lúc chạy ngang. | 1258, 1660 |
| `duong_nc.py:455` · `mot_cot` | `ray.py` giữ khả năng chạy tiếp khi chỉ cột chủ cháy. | 1652 |
| `duong_nc.py:460` · `mot_lan` | `ray.py` cộng mọi ô có tia đồng thời. Không sinh vạch mới. | 1655, 1660 |
| `duong_nc.py:188` · `thoat_doc` | `duyet_ray` kiểm trôi khi đảo và quãng phải chạy bù. | 1826 |
| `duong_nc.py:631` · `diem_dung` | `ray.py` kiểm cả quãng chờ, vật bịt và hướng trượt. | 1018, 1254 |
| `nao/giu_phim.py:16` · `chon_huong` | `lai_ray.py` dùng hướng của tuyến đã duyệt thay cho hướng tìm theo ô. | 2184–2190* |
| `nao_pro.py:120` · `huong_dung` | `duyet_ray` ngăn ép tường gây trượt sang lửa hoặc vô tình đá bom. | 1018, 1264 |

Các dòng của `di_khe.py` và `keo_px` không có ở NỀN nên không nằm trong bảng. Nghĩa vụ an toàn của chúng nằm ở B7.8.

**Ca cần dựng thêm cho các dòng trên.** [ĐO, soi #8–#12, `tai_lieu/phan_tich/20261223_di_khe_soi2.md:3–6,10–11`]

- Ở ô 97, thử bịt 112 làm trượt vào 98. Thử bịt 98 sau 8,33 ms và bịt 82 sau 12,5 ms [MÃ `kiem_pro.py:1253–1264`]. Thử cả phím dự phòng, mẫu dài và khi vừa đổi tốc. Canh thêm cảnh ép tường 070605 giây 40 và thùng chéo vỡ 114418 theo SO_DO.md:48.
- Với ô 69, giữ ba mốc 226, 228, 230 ms (2286–2288*). Dựng thêm bốn biến thể dư dưới 50 ms theo báo cáo soi đi khe. Với ô 97, bịt chéo 113 và cho tia tới sau 60 hoặc 75 ms. Không để dự phòng trả lại phím xuống vừa bị bác.
- Từ cùng vị trí lệch xuống 12 px của ca cũ, thử giữ lên rồi giữ xuống. Phải phân biệt trôi vào lửa với trôi ra. Từ ô 95 cho tia tới sau 85 ms, cho máy áp sát và thử cả khi `tim2` rỗng. Tại điểm chờ phải có S < 256. Khi xê dịch phải có S < 316. Vị trí khởi đầu của ca cũ không tạo thêm vạch.
- Kiểm hẹn 67 → 158, đường chữ Z và hẹn xen việc khi đã lệch 19 px [MÃ `kiem_pro.py:1799–1800,1869`]. Thử lại 232433 giây 92 và 94,94 cùng 125856 giây 89,55 [soi #12]. Đo giờ bấm THẬT, kể cả khi xen việc, không chỉ hỏi còn được căn không.

**Giữ phép thử dù bỏ nơi gọi cũ.** B7.2 vẫn cần `_phim_duoc`, `_truot_tia`, `_mot_quet`, `quet_phim`, `truot_vao_tia`, `di_dung.truot` và `di_dung.diem_truot`. Dùng `nua_o.chong`, `bom_roi`, `bom_roi_diem` và `CuaPro.bom_chac`. Không khôi phục `_duoi_chay`. Không nối lại móc trú trong `_chon`. Giữ xử lý nối tiếp và thử máy áp ở B7.6.

## B9. Đặt phần mới và bật theo việc

- `nao_pro/ray.py` dựng mạng, tìm tuyến có giờ, kiểm lối ra, lập bản đồ giờ tới và tìm vòng. Gói 1 đã có `Mang` (`tim`, `kiem`, `cuu`), `Tuyen`, `TheoRay` [GÓI 1]. Gói 1b có thể đổi tên; lấy tên theo bàn giao gói 1b. Phải trả được: từng điểm, bên, hướng vào, giờ tới, giờ bấm, hạn đổi hướng, quyền cắt, dư nhỏ nhất, đường lui, sân đã dùng và một trong bốn câu trả lời ở B3. Luật va vật nằm ở MỘT bảng cấu hình trong tệp này.
- `nao_pro/lai_ray.py` nhận tuyến và bản bàn giao B7.5. Việc đang làm phải đưa **điểm, hạn, bên thả, quyền điều khiển và lý do rời**. Bộ lái giữ hướng đã chốt, bước cắt đang làm và cờ vừa cắt. Mỗi nhịp trả đề nghị hướng, phần phải giữ, thời điểm đổi phím và lý do cần trả quyền hoặc tìm lại. Bộ lái không tự gửi Space.
- `nao_pro/cua_pro.py` thêm `SanRay`, `duyet_ray`, `ha_tre`, tham số sân cho `diem_toi`, bản lịch có giờ hiện. `nao_pro/vong_noi.py` dùng giờ tới và tư thế của ray. `nao_pro/nao_pro.py` là nơi duy nhất chốt cả hướng và Space. `nao_pro/vong_pro.py` xác nhận lệnh đã gửi. Không sửa `nao/` hay `mon/`.
- Chỉ có **một khoá tổng `nua_o.ray`**. Nếu thiếu hoặc tắt, mọi khoá con vô hiệu. Không tạo trạng thái hay cài móc của ray, không đổi thứ tự gọi, giờ bấm, phím, Space hay log của nền. Pha farm trên 14 thùng cũng dùng nguyên lối cũ.
- Bật tổng trong pha đánh thì dùng chung sân, duyệt cuối, cứu nguy, bàn giao, xác nhận gửi và ghi log. Khoá con chỉ chọn việc nào giao ray lái: `ne`, `mua`, `nhat`, `farm`, `don`, `noi`, `vong`, `mon`. Việc chưa bật vẫn phải đề nghị qua B7.1. `noi` cần giờ tới, đặt và thoát. `vong` cần `noi`. `mon` cần bàn giao và các cửa B7.4. Thứ tự bật ở B11.

- `ray.py` không tự gọi đồng hồ. Não truyền vào hàm xem giờ và hạn của nhịp. Bàn diễn tập thay đồng hồ của `nao_pro` và `vong_noi` bằng đồng hồ giả (`nao_pro/do/dien_tap_dinh.py`); tệp nào tự gọi `time` thì chạy sai giờ ở đó.

## B10. Đo
**Phạm vi.** Thước đọc bản ghi, không gọi lại não. Dùng mẫu (t, x, y) của mình, `luoi`, `bong`, `tia`, `do` và sự kiện `sk`. Chỉ lấy pha đánh còn tối đa 14 thùng, mình sống và không bị nhốt. Bỏ cặp mẫu cách trên 0,1 s hoặc nhảy quá 12 px. Ô tính theo P. Đoạn thẳng gồm các bước liên tiếp cùng trục và cùng chiều, mỗi bước ít nhất 0,5 px. Đứng trên 0,06 s thì ngắt. Giữ dung sai nhận vệt của bản trước. Khi đi dọc, độ lớn lệch ngang nằm trong 17 ± 2,5 px. Khi đi ngang, độ lệch xuống nằm trong 8,5 ± 2,3 px. Chỉ nhận vạch đi được theo B1, với luật miễn bom theo khung 40. Dung sai này chỉ dùng để đo vệt.

**Số chính khi rời đường không lý do** bằng (tổng px chạy trên đường / 40) chia cho số lần rời không lý do. Đơn vị là ô chạy trên đường mỗi lần rời. Cùng hàng phải báo số lần, lần/phút và **% giờ ở ngoài không lý do** bằng 100 × tổng thời gian ở ngoài không lý do chia tổng thời gian hợp lệ. Nếu đã đi trên đường mà không rời sai lần nào thì ghi 0 lỗi và để trống thương số. Không đi trên đường thì ghi thiếu mẫu cho thương số. Vẫn báo thời gian ở ngoài. Mức đích **đặt sau số gói 1b, bàn với người dùng**. Luật chơi vẫn là mọi lần rời ngoài bốn lý do đều tính lỗi.

**Ba số nửa ô có mẫu số khác nhau.** [ĐO cũ, soi #28] Dòng 0 của `do_buoc2` lấy 100 × `muc_tren` / `muc_co` theo giây [MÃ `cham/do_buoc2.py:97–114`]. Với % px có đường, chia số px trên vạch cho số px đi ở nơi có đường cho hướng đó. Với % mọi px, chia số px trên vạch cho toàn bộ px hợp lệ. Nhân từng thương với 100. Không đem mức đích của dòng 0 áp cho hai số đo bằng px. Dùng cùng phiên bản thước để đo lại hai lô 26 và 27 trước khi so.

| Số | Tính từ bản ghi |
|---|---|
| 1. Đổi hướng / giây | số đoạn thẳng bắt đầu ÷ giây pha đánh (cách của `do_dac/thu_nua_o/ly_do_ngoai_khe/doan.py`). Số này gồm cả lần khởi hành lại sau khi dừng, nên mọi bản phải đo bằng đúng cách này. |
| 2. Đoạn thẳng mức giữa | trung vị độ dài px các đoạn thẳng; kèm % đoạn ≥ 40 px, % quãng đường nằm trong đoạn ≥ 80 px |
| 3. Lần rời đường không lý do | Tính từ mẫu cuối trên đường tới mẫu đầu lên lại hoặc hết quãng. Đổi bên 6 px và rẽ đúng G đủ bốn ô với chỗ hở không quá 12 px theo quy ước cũ không phải rời đường. Chỉ trừ đúng phần thực hiện một trong bốn lý do. |
| Hai bên bị chặn | Kiểm từng đoạn thực sự bị kẹp theo B1. Đoạn cụt để thành nhóm RIÊNG, không tự miễn, tính theo cả hai phương án. |
| Nhặt món | Đối chiếu món ở ô P hoặc ô kề và lúc lấy món trong khúc rời hay trong 0,3 s sau đó. Chỉ tính phần đi lấy món. |
| Chạm hoặc Đinh | Đối chiếu `pro_cham`, `pro_dinh_dat` hoặc `pro_luot_mo` tới `pro_luot_xong` với phần làm việc thực tế. Không miễn cả khúc chỉ vì có sự kiện. |
| Việc bắt buộc ở giữa ô | Tách đúng phần B7.5 còn chờ quyết định. Trình cả kết quả tính lỗi và kết quả đếm riêng. Bóng điều khiển cũ không tự được miễn. |
| 4. Cắt đúng một ô | Hai vạch khác trục, chung Q, thiếu đúng ô chéo; đúng thứ tự rời → qua tâm Q → lên lại; P chỉ ở Q, trừ phần nối 7,5 px ở ô trên của ca 2 và 4, với dung sai đo cũ 2 px. Báo số lần, lần/phút, giây ở ngoài. |
| – cắt DÀI QUÁ | P không sang ô thứ hai nhưng quãng ngoài đường dài hơn chuẩn của đúng ca ấy: 25,5 px cho ca 1 và 3, **48,5 px** cho ca 2 và 4, cộng dung sai của thước. Bỏ mức chung 40 px, vì ca 2 và 4 đúng luật đã dài hơn. Theo dõi, chưa gọi là lỗi. |
| – cắt SANG Ô THỨ HAI (**LỖI**) | P sang ô khác ngoài phần nối ở trên. Đích 0. |
| – HAI LẦN CẮT LIỀN (**LỖI**) | ở giữa không qua G đủ 4 ô. Đích 0. |
| 5. Phần quãng đường trên vạch | Báo riêng % px có đường và % mọi px. Tách dọc và ngang. |
| 6. Đợi | Tách ba nhóm: chờ hợp lệ (có mã trong sổ chờ, ≤ 0,30 s), trú, đứng hoặc lặp hai ô. Chỉ nhóm cuối là lỗi. Đo cả số hẹn lỡ vì đợi. |

Cột “gói 1” là số **CHẠY THỬ NGOÀI NÃO**, hạt 1, 371 s, ba trận lô 27. Đích lấy từ chỗ đứng của bot thật. Bot ray không thả bom, máy không phản ứng với nó, bỏ 10,8 s việc nó chưa lái. **Không dùng cột này để nói bản ray đã đạt gì trong trận.**

| Dòng người dùng chốt | Con số | Nền lô 27 | Gói 1 (ngoài não) | Đích | Script |
|---|---|---|---|---|---|
| Không rời đường vô lý | Số ô trên đường mỗi lần rời vô cớ, số lần, lần/phút và % giờ ở ngoài vô cớ | Nhãn cũ có 149 lần trong 371 s. Phải đo lại cùng thước. | 72,0 → 28,0 lần/phút theo thước nháp cũ. Trong 173 khúc còn lại: 72 đi giữa, 37 cắt, 32 lên đường, 32 lệch 3–6 px. Hai bên đang gọi tên khác nhau, phải thống nhất trước. | bàn với người dùng | thước gói 0 |
| Cắt đúng một ô | lần cắt / phút · sang ô thứ hai · hai lần liền | chưa có | 116 lần · CHỜ SỐ GÓI 1b · CHỜ SỐ GÓI 1b | theo dõi · 0 · 0 | gói 0 |
| Đường cụt | lần đi thẳng giữa ô: kẹp · cụt | chưa có | 30 · 108 | CHỜ NGƯỜI DÙNG | gói 0 |
| Chạy một mạch | đổi hướng mỗi giây | 18,3–18,4 | 6,6 | Mốc cũ 6: **CHƯA BẢN NÀO ĐẠT.** Đặt lại cùng người dùng. | `doan.py` |
| Chạy một mạch | đoạn thẳng mức giữa | 8,6 px | 30,6 px; 33,7 % đoạn đạt một ô | Mốc cũ 40 px: **CHƯA BẢN NÀO ĐẠT.** Đặt lại cùng người dùng. | `doan.py` |
| Nửa ô theo giờ | % giờ trên đường trong thời gian đi nửa ô được ở pha đánh, dòng 0 | 51,38 % | chưa đo bằng `do_buoc2` | **> 75 %** (CHOT.md:132). Đích tạm từ 23/12 là 50 % (CHOT.md:98), lô 27 đã qua mốc tạm. | `cham/do_buoc2.py` |
| Nửa ô theo quãng | % quãng đi sát vạch | 45,7 % | 75,3 % (dọc 80,5, ngang 68,6) | không có; không thay được dòng trên | gói 0 đo lại |
| Nửa ô theo quãng có đường | % px có đường | 45,8 % theo thước nháp [soi #28] | | | gói 0 đo lại |
| Nửa ô theo toàn quãng | % mọi px | 42,93 % theo thước nháp [soi #28] | | | gói 0 đo lại |
| Ngang = dọc | cách bot chọn khi hai tuyến cùng giờ, cùng số rẽ; kèm % trên đường lúc đi dọc · ngang | 49,2 · 38,2 % | chênh 11,9 điểm theo px, chưa nói được gì về quyền chọn | chọn ngang quyền | log + `do_buoc2.py` |
| Luôn đang nối | % thời điểm có hẹn nối; giây giữ 2–3 gốc; giây ở cùng một ô > 0,3 s | 49 %; chưa đo; 17,8 % giờ | không đo nối; ở một ô 18,3 % giờ (riêng 100621 tăng 20,1 → 24,4) | mục tiêu, chưa có mức đo; gói 4 | `ray_vi_dich.py`; gói 0 |
| Không đợi vô ích | giây chờ hợp lệ · trú · đứng hoặc lặp | chưa có | tổng 72 / 371 s, chưa tách: CHỜ SỐ GÓI 1b | nhóm cuối 0 | gói 0 |
| Không quay qua quay lại | cặp A → B → A liền nhau | 1.937 | 275 | tách khỏi chờ có hẹn rồi mới đặt | gói 0 |
| Không dính | dính / hết đường | 0 / 1 | chồng ≥ 316 px²: 3 ca ở hạt 1; 13 ca ở 5 hạt × 3 trận, trong đó 12 ca vì Đinh của bot thật, 1 ca lỗi ray; biết trước tia của mình thì 1 / 9 lượt. CHỜ SỐ GÓI 1b | 0 / 0 | `do_buoc2`, `bang_diem` |
| Nối không tụt | gốc nối · quả cuối ≤ 0,35 s · vòng hai quả | 22,6 % · 42 % · 16 (KHÔNG làm sàn) | không đo | **sàn lô 21: 26,8 % · 53 % · 30 vòng trên ba trận, dính / hết đường 0 / 0** | `bang_diem` |
| Farm không chậm | giây sân còn 14 thùng | 32, 41, 44 (lô 26: 35, 30, 40, 36; lô 21: 41, 29, 34) | không đo | không chậm hơn | `bang_diem` |
| Đinh | Số lần dùng, trúng, gặp khiên và hụt | 9 lần dùng, 9 trúng, 0 khiên, 0 hụt | | Không tụt. | `bang_diem` |
| Bóng điều khiển | Ghi riêng lệnh, ô bom hiện, lây và ích. | Có 3 lần gặp khiên và 6 lần hụt. Trong 3 + 6 = 9 lần dùng, có 0 lần trúng [soi #29] | | | `bang_diem` và đối chiếu lệnh với bom. |
| Phi tiêu | Tách dùng, trúng, gặp khiên và hụt. | Không có lần ném. | | Thiếu mẫu. | `bang_diem` |
| CPU | nhịp não p50 / p99 | đo lại ở gói 0 | riêng ray p99 13 ms, lớn nhất ~80; CHỜ SỐ GÓI 1b | ≤ +0,5 / +2 ms; máy ≤ 50 % | phát lại |
| (theo dõi, KHÔNG có đích) | đổi đích khi chưa tới, mỗi giây | 7,1 | | – | `ray_dich_nhay.py` |

Hai số “chạy một mạch” đo bằng cùng bộ lọc mẫu của `cham/do_buoc2.py:41–76` (pha đánh, bỏ mẫu cách quá 0,1 s) cho mọi bản đem so. Trong 30 trận cũ, số tốt nhất từng có là 10,91 lần/s và 17,4 px, ở hai trận khác nhau [soi2 #47]. Chưa ai chứng minh 6 và 40 là không thể đạt.

Nền chạy lại 23/12: `do_buoc2.py --cu 040054 040409 040723 041037 --moi 095952 100307 100621`, `doan.py`; gốc nối, từng món, 149 lần, bảng lô 21: NOI_TIEP.md.

**Đối chiếu Bóng điều khiển.** Ghi từng lệnh đặt, kích và bấm lại với giờ, ô định đặt, hướng và tư thế. Ghép với mã bom mình, giờ hiện và ô hiện thật. Tách đúng ô, lệch ô, kích thành đặt và chưa rõ. Ghi riêng quả nào lây, lúc lây và ích thực tế theo kết quả trúng, khiên hoặc hụt. Không lấy 0 trúng làm sàn “không tụt”. Đối chiếu cách nhận quả ở `nao_pro.py:2312–2329,2344–2361`. Để đối chiếu số nền, lọc từng món ở cùng pha của ba trận lô 27 trong `bang_diem`. Đếm riêng từng kết quả rồi cộng số lần dùng. Nếu thiếu bằng chứng thì ghi chưa rõ.

**Log từ gói nối não.** Mỗi nhịp ghi giờ mẫu, tuổi mẫu lúc duyệt, vị trí, phím đang giữ, chủ đề nghị, chủ được giao, bậc sân, lệnh cuối, đã gửi hay chưa và lý do bị bác hoặc đổi chủ. Ghi từng lần đổi đích trước và sau chọn, kể cả A → B → A, lúc chốt, G dự kiến và G thực qua. Ghi từng hẹn nhận, dời, bỏ hoặc bấm cùng gốc, điểm, hạn, bên, giờ tới, dư và kết quả thoát. Ghi từng khúc cắt: ca, giờ rời, giờ qua tâm, giờ lên lại, quãng. Ghi riêng `cuu_cu`, `cuu_het`, `khong_gui`, `lap_hai_o`. Không suy các lần đổi ấy từ `qd` thưa. Log này thay `_khe_dem` và `_do_chuyen` cũ.

Đo thời gian có 2–3 gốc bằng cách cộng thời lượng các khoảng có đúng số gốc đang nằm. Ghi thời gian không có vòng kín, thời gian ở lại hay quay lại vùng hai ô và số lần đảo sau G. Phân biệt nhích có hẹn với chạy lặp không có việc. Kiểm ngang dọc ngang quyền bằng các lựa chọn cùng giờ và cùng số rẽ.

## B11. Chặng và lô thật đầu tiên

**CHỜ NGƯỜI DÙNG chọn thứ tự.** Cả hai cách đều giữ nguyên chiến thuật, khoá tổng ở B9 và bộ kiểm dưới đây. Lọc trên bàn giả và bàn với người dùng trước khi qua gói sau. Lô thật đầu tiên chỉ đánh bản mới.

- **A. Claude chính đề xuất gộp gói 2 và 3 trước lô thật đầu tiên.** Làm và lọc từng gói. Chỉ đánh lô khi cả múa và nối đều chạy trên ray. [ĐO lô 27, soi #22] Lọc các quyết định `qd` pha đánh chuyển từ múa, chờ, nhặt, farm hoặc đòn lẻ sang nối. So độ lệch lớn nhất trên hai trục với 15 px. Có 79/139 lần ở ngoài hộp. Chiều ngược lại có 58/143 lần. Ví dụ ở 095952 giây 47,333 và 60,124. Từ lệch 17 px về tâm mất 17/333 tới 17/290 s, tức 51–59 ms trước trễ. Gộp hai gói tránh phải về tâm theo cách nối cũ và mất giờ nối khi đổi việc.
- **B. Giữ thứ tự cũ.** Sau gói 2, đánh lô đầu chỉ với bản mới. Múa chạy trên ray, nối vẫn dùng cách cũ. Đo riêng các lần bàn giao ngoài hộp, thời gian căn và hẹn lỡ. Phải kiểm giờ tới, thoát và bàn giao hai chiều trước lô này. Sau đó mới làm gói 3 và so lại. Rủi ro là nối trễ và thân rời đường khi chuyển việc.

**Nếu chọn A, bật khoá con theo thứ tự này (soi2 #49).** Mỗi bước lọc xong mới bật bước sau.

| Bước | Bật | Phải có trước |
|---|---|---|
| 0 | chưa bật gì | Thước gói 0 đã duyệt. Gói 1b đạt mức giờ tính. Vẽ lại hình. Thử tay lái khúc cắt trong game. |
| 1 | khoá tổng, mọi khoá con tắt | Tắt tổng khớp nền từng lệnh và log. Bật tổng: sân bốn bậc, kiểm sống, duyệt cuối, cứu, sổ nháp, xác nhận gửi, bàn giao hai chiều. **Có ngay từ bước này, dù khoá con món tắt:** cửa món, lối ra sau khiên khi chạm, Đinh, kích thành đặt, giữ mặt ném. |
| 2 | `ne` | Lối thoát, trú, bậc sân. |
| 3 | `mua`, `nhat`, `farm` ≤ 14 thùng, `don` | Quả chen (B7.6), quét ô bom theo tuổi mẫu, đếm ô thoát. |
| 4 | `noi` một quả | Giờ tới, đặt, thoát, xét lại sau bấm. |
| 5 | `noi` hai quả | Lịch hai quả ở `VongNoi`, một phím đầu chung cho mọi ô rơi. |
| 6 | lọc đủ rồi mới đánh lô | Chờ đúng luật, bỏ hẹn 301 ms nếu không có lượt vừa giờ, biết xử lý hết suất và không có vòng kín. |
| sau lô | `vong`, rồi `mon` | `vong` chỉ sau khi nối ổn. Khoá lái tới món để sau khi giao và cửa món đạt. |

**Bộ lọc từng gói, kèm lệnh (soi2 #50).** Chạy từ `Bot_auto/`. PY như B12.

1. Người viết, sau mỗi chặng code: `do_dac/nang.sh "$PY" nao_pro/kiem_pro.py --ban-tay`.
2. Claude chính, mỗi gói nộp, HAI lần: khoá tổng TẮT rồi BẬT. `KQ_NEN=do_dac/ban_ghi/kiem_nhanh/20261223_0815_nen bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<thư mục mới> 2`. Lệnh tự đi qua `nang.sh`. Phần SO NỀN (`cham/tom_kiem.py`, commit `3005709`) trả mã 1 nếu mất ca bàn tay nền đã đạt, gốc nối / quả cuối sát / phủ máy tụt quá 2 điểm hoặc số lần tụt quá 5 %, dính hay hết đường nhiều hơn nền ở bàn cảnh và diễn tập, dính nhiều hơn ở bàn trễ.
   - Số nền: 347 ca; diễn tập dính 0, hết đường 2; 187 cảnh dính 0, hết đường 0; gốc nối 74/210 = 35,2 %; quả cuối sát 50/95 = 52,6 %; phủ máy mới 58/103 = 56,3 %; bàn trễ ca 51,95 dính 5. Nền có sẵn 2 lần hết đường ở diễn tập nên tự nó cũng ra mã 1; đọc mục SO NỀN, đừng chỉ đọc mã.
   - Khoá TẮT: phải đủ 347 và không tụt gì.
   - Khoá BẬT: nhiều ca cũ đòi đúng cách đi cũ nên sẽ SAI. Bản `di_khe` từng SAI 17 ca. Liệt kê từng ca SAI: tên, vì sao, ca RAY nào thay. Ca nào canh dính, lối thoát, giờ bấm hay ô bom rơi mà SAI thì CHẶN gói.
   - SO NỀN chưa đếm `cuu_cu`, `cuu_het` và chưa so số vòng hai quả. Claude chính thêm trước gói 2 (thước do Claude chính giữ).
3. So khoá TẮT với nền: phát lại cùng bản ghi qua hai cây, đối chiếu từng quyết định, hướng, Space, hẹn và log. Báo riêng sai khác với `76d4c56`; không lấy bản ấy làm nền.
4. Ngoài bộ trên: 153220 giây 135 [soi #30]; ép chuyển việc hai chiều ở 095952 giây 47,333 và 60,124; chạy bàn cảnh với mốc giờ dời thêm 1,5 và 2,05 s, vì từng tụt 33 → 24 vòng ở đó; giờ tính p50 / p99 toàn não trên cùng máy, trần +2 ms ở p99.
5. **Tên ca gắn với phiên bản.** Ghi `<tên ca>@<commit>`. `76d4c56` thêm ba nhóm ca nên có 359 đạt và 17 sai; 17 tên sai ấy đều từng đạt ở nền. Không so tổng số ca giữa hai bản, phải so từng tên.

**Bộ kiểm bắt buộc ở từng gói từ 0 đến 5.** Chạy lại đủ **347 bàn tay, 187 cảnh và diễn tập**. Kể cả phương án A cũng kiểm riêng từng gói. Giữ nguyên mọi ca cũ. Với mỗi gói, ghi dính, bí, farm, nối, từng món và chi phí nhịp. Ghi ngoại lệ, thiếu mẫu và ca không chạy được. Không suy từ kết quả nền ra kết quả mới.

| Gói | Phần làm và kiểm thêm ngoài bộ chung | Điều dễ sai |
|---|---|---|
| 0 | Chốt phiên bản thước B10. Claude chính duyệt trước khi đưa thước vào `cham/`. Thử vệt dựng tay và đo lại lô 26, 27. Đo CPU nền trên cùng máy. | Một lần rời dài có thể làm số lần/phút giảm trong khi giờ ngoài đường tăng. |
| 1, 1b | Chạy tìm và lái ngoài não trên sân lô 27. Đo lại liên thông B1 và mọi số đánh dấu ở B3. Giữ cả đích tồn tại dưới 0,1 s. Vẽ lại hình đoạn 2 và 3, cùng vệt thật và vệt thử theo P của SO_DO.md:214. Cho người dùng xem video đặt hai vệt cạnh nhau trước lô. Kiểm từng khúc theo B2, kể cả khi trôi. | Mô phỏng có thể bỏ sót kéo sớm, khe sạch sau và giờ tới sai ở G đầu. |
| 2 | Nối ray vào múa, né, nhặt, đòn lẻ và farm ít thùng. Bật luồng chung B7, log, quả chen, xác nhận gửi và bàn giao. Thử hết hướng ở chỗ sạch, nhịp nhẹ, cứu khi đường ô rỗng và đổi đích sát hạn. Giữ yêu cầu cũ là không dính. | Phím dự phòng có thể lọt cửa hoặc làm mất lối rút sau Space. |
| 3 | Nối theo giờ ray, thả trên đường và kiểm thoát sau từng quả. So gốc nối, nối sát và vòng hai quả với nền. Giữ yêu cầu gốc nối trên bàn giả không thấp hơn nền. | Hẹn có thể trễ vì tính thiếu trôi hoặc trừ hai lần quãng tới hộp. Mất đòn thả lệch có thể làm quả cuối bớt sát. |
| 4 | Giữ 2–3 gốc, chọn vòng và đến đúng giờ. Thử khi chưa có gốc, hết suất, không có vòng kín và hạn 301 ms, tức nhiều hơn 300 ms đúng 1 ms. Đo tỷ lệ có hẹn, thời gian ở một chỗ và thời gian lặp hai ô. | Bot có thể lắc thay cho đi vòng hoặc dùng hết suất nối. |
| 5 | Nối đường tới chạm và Đinh. Kiểm Bóng điều khiển và Phi tiêu. So bảng từng món. Dựng ca kích thành đặt, qua ranh và giữ mặt sau ném khi chưa đủ mẫu thật. | Kích có thể sinh bom kề. Giao lại quá sớm sau Đinh hoặc Phi tiêu có thể mất lối ra. |

**Ca bàn tay PHẢI THÊM (soi2 #38).** Mã RAY-nn. Mọi ca chạy với trễ phím 0, 8,5 và 28,5 ms, cả hai chiều và hai bên khi có nghĩa. Nhóm A viết cùng gói 1b hoặc bước 1; nhóm B trước bước 3; nhóm C trước bước 4.

| Mã | Nhóm | Dựng | Đạt khi |
|---|---|---|---|
| RAY-01 | A | Bốn ca cắt B1, vật là tường, thùng, bom nằm sẵn; giữ một phím | Vệt qua tâm Q, đúng một lần đổi phím, P không sang ô thứ hai, quãng 25,5 hoặc 48,5 px |
| RAY-02 | A | Bom hiện dưới khung: của mình, của máy; đi bốn hướng, rẽ ngay; rời hẳn rồi quay lại | Còn đè thì không bị coi là chặn; rời hẳn thì chặn |
| RAY-03 | A | Bom hiện muộn 36, 70, 90 ms sau bấm, đang chạy ngang ra khỏi ô | Quả hiện sau khi khung rời thì chặn ngay, tuyến không quay vào |
| RAY-04 | A | 095952 giây 38,29 (hạt 5) và 173,73 (hạt 2, biết trước) | Không chạm 316 px²; không vào ô rồi bị bịt cả bốn phía |
| RAY-05 | A | Lệch N 1,6 px về hàng sắp cháy; lệch 2,5 px khi không có tia, còn 30 và 40 px | Ca đầu sửa ngay nhịp đó; ca sau chỉ sửa khi còn ≥ 36 px |
| RAY-06 | A | Đích vô nghiệm trên sân có vòng kín; đích tới được sau đợt tia cuối | Dừng trong ngân sách, trả KHÔNG TỚI; không trả HẾT LỐI |
| RAY-07 | A | Hết giờ giữa lúc tìm; tuyến cũ vừa hỏng | Bỏ Space, theo `loi_san`; không gọi `cuu_cu` |
| RAY-08 | A | Mạng trễ, sân đủ trễ không còn lối theo ô nhưng còn lối trên ray | Không hạ trễ, không cấm đặt oan; chỉ `ha_tre` khi ray trả HẾT LỐI |
| RAY-09 | A | Chỗ sạch, dư 40 ms, quãng nhích 12 px; và chỗ trú có quãng đủ | Ca đầu không được trú; ca sau trú tới khi tia tắt, luôn giữ một phím |
| RAY-10 | B | Lưới 15 → 14 thùng lúc: có hẹn k = 0, k = 1, đang bay, đang Đinh lướt, thả lệch đã bấm | Không mất quả đã bấm, không nhảy phím, chủ phím đúng một |
| RAY-11 | B | Đổi trận khi `q_cu`, `giu_mat`, `cho_tha` còn dở | Trận mới không dùng lại gì |
| RAY-12 | B | Lướt và món lệch trả rỗng rồi tính đủ trong cùng mẫu | `cap_nhat`, `_lay_mon`, `_nhin_dich` mỗi cái đúng một lần |
| RAY-13 | B | Nhịp nhẹ gặp từng điều kiện huỷ ở B7.1 | Tính đủ ngay, không cập nhật mẫu lại |
| RAY-14 | B | `sach` rỗng, đang có hẹn k = 1, còn chỗ trú; `tron_diem` tắt | Vẫn xét nối tiếp, `_ke_hoach` gọi một lần |
| RAY-15 | B | `HetLoiNem` ném từ 811, 857 và 860 | Cả ba vào cứu, không đặt gì |
| RAY-16 | B | Bác cặp đầu, nhận cặp sau; có món, đòn lẻ, múa cùng lúc | Suất trừ một lần, số ngẫu nhiên rút một lần, log không ghi quả ảo, `cam_tha` còn giữ |
| RAY-17 | B | Mọi hướng bị bác khi đang ở chỗ sạch; cứu cuối cũng bị bác | Không rơi xuống `_dat`; mỗi cách cứu thử một lần; chọn lệnh ít hại nhất |
| RAY-18 | B | Space bị nuốt vì bảng V; món không gửi được; nhả phím 0,4 s; bảng vừa đóng | Không có bom chờ ảo, suất không mất, bỏ dự báo trôi |
| RAY-19 | B | Ô 97: bịt 112 / 98 / 82, chéo 113, tia sau 60 / 75 ms, ép dùng phím dự phòng | S < 316 trên mọi vệt; phím bị bác không quay lại |
| RAY-20 | B | Quả giả hiện trước, trong, sau lúc tia còn; H9C9; máy đi thêm 0,2 s rồi thả | Không lây trước khi hiện; kéo nổ cả chuỗi; giờ hiện 50 và 250 ms |
| RAY-21 | B | Tuổi mẫu 6 và 14 ms; đang chạy ngang tới +11 px rồi đảo | Mọi ô có thể rơi đều được xét, hoặc không bấm |
| RAY-22 | B | Quả chen: khiên đủ nhưng không tới được ô hẹn; dư 94 ms | Bỏ vòng, đi lối vừa duyệt ngay |
| RAY-23 | B | Chạm: có khiên tới lúc chạm, hết khiên không còn lối; đổi chủ ngay sau chạm | Không chạm; trả phím cho ray với lối sống |
| RAY-24 | B | Đòi bốn ô thoát ở quả thứ hai (132359): tuyến dài qua ô nguy; tuyến ngắn nhiều lối | Đếm như cũ, cộng điều kiện có đường thật |
| RAY-25 | C | Hẹn 720 ms, bốn bước ba góc; hẹn xen việc; 67 → 158; chữ Z | So giờ BẤM thật với hạn, không chỉ hỏi được căn không |
| RAY-26 | C | Hai bên của cùng ô có giờ tới khác nhau; khe sớm không chờ được | Hẹn nhận đúng lượt, không gộp mất lượt muộn |
| RAY-27 | C | Lịch hai quả đang duyệt dở, giờ nổ đổi mà số lệnh chờ không đổi | Bỏ lịch dở, duyệt lại |
| RAY-28 | C | Bom có thể rơi hai ô, hai lối thoát đòi hai phím trái nhau | Bác quả đó |
| RAY-29 | C | Chờ 200 ms, đổi nút, chờ tiếp; lịch xê 10 ms; hẹn 301 ms | Cộng dồn đúng một mã, dừng ở 300 ms, bỏ hẹn khi không có lượt vừa giờ |
| RAY-30 | C | Ghi trú: nhận và mất chỗ trú; đá nhầm bóng khi ép tường | Mỗi sự kiện ghi đúng một lần; không đá nhầm |

**Thử ở gói 1.** Cho cả hai bên, hai chiều, hai trục và các mức trễ 0, 8,5 và 28,5 ms. Thử một bên cháy, hai bên cháy, tia cắt ngang, G có ba ô cháy, bốn ca cắt, hai G thiếu liền, đường cụt, mép sân, bịt trước mặt, rẽ sau thả, nhích hụt và quá tay. Thử đổi đích A → B → A, nhịp quá 2 ms, mất lối quay và đổi sân khi đang tính. Không nối tắt tới G đầu, không chờ ở O, không bỏ khe đến muộn và không dùng tầm giả khi thiếu hồ sơ. [GÓI 1] 18 ca tay đạt, nhưng hai ca cho phép tối đa 2 / 40 hạt lệch luật rời đường và thực tế mỗi ca lệch 1 / 40.

**Thử trong game thật trước gói nối não.** Không cần để biết luật va vật nữa. Chỉ còn ba điều phải nhìn tận mắt [va vật câu 7]:
1. **Tay lái khúc cắt.** Ô chéo dưới phải có thùng, chạy xuống trên đường phải, giữ xuống tới khi y = cy + 8,5 rồi bấm trái. So tổng thời gian với (17 + 8,5)/333 = 77 ms. Thử đủ bốn ca, hai phía khi sân cho phép. Góc chữ L ở ô xuất phát dùng được. Ghi ca không dựng được.
2. **Bom lăn.** Đứng đường dưới, cho bom lăn qua ô dưới, giữ phím ngang. Xem y có bị kéo không. Cần món đá bóng. Chưa thử thì vẫn coi bom lăn là chặn.
3. **Trượt lên khi lệch lên 15–17 px.** Không gấp.

Cần người dùng cho mượn game. Đây là phép thử góc riêng, không phải lô đánh đầu ở A hay B. Hỏi hai câu A8 khi làm tới nối và chọn vòng.

**RỦI RO KHÔNG PHÉP LỌC NÀO BẮT ĐƯỢC TRƯỚC TRẬN THẬT.** Phải nói với người dùng trước lô đầu.

| Rủi ro | Vì sao bàn giả không thấy |
|---|---|
| Máy phản ứng với bom mới và đường đi mới của mình | Máy trên bàn cảnh chạy theo bản ghi, diễn tập thì máy không thả bom. |
| Bot đi thẳng, đều trên vạch nên dễ đoán, bị chặn đầu | Chưa từng có trận nào bot đi như vậy. Người chơi thật sẽ nhìn ra nhanh hơn máy. |
| Bom hiện trễ hoặc lệch ô khi mạng thật dao động, lúc P chỉ cách ranh cột 3 px | Bàn giả cho bom rơi đúng theo (x, y + 4). Lô 27 đã có 4 quả nối rơi khác ô trong ba trận. |
| Máy chủ chấm trúng ở chỗ nó còn thấy mình, khi biên trên vạch chỉ có 2–2,4 px | Mô hình trễ dựng từ đúng một trận. |
| Kéo và trượt thật khi phím trễ, nhất là đúng lúc thùng chéo vỡ hoặc bom vừa hiện | Mô phỏng kéo theo công thức; bàn giả không có trượt làn. |
| Bom lăn, bom bay đi qua sát người | Luật va vật chưa đo. |
| Phím bị nuốt, cửa sổ mất tiêu điểm, bảng V mở giữa lúc đang thoát | Không bàn nào gửi phím thật. |
| Giờ tính khi game, ghi hình và não cùng chạy | Đo ngoài trận luôn nhẹ hơn. |
| Bộ chọn việc đổi thói quen khi giờ tới đến từ ray | Gói 1 dùng đích của bot thật, nên vòng “đi khác → chọn việc khác → đi khác nữa” chưa ai thấy. |
| Nhặt, chạm, ném, kích từ trên vạch | Nhặt ở lệch 18–20 px mới 7 / 9; Phi tiêu lô 27 không có mẫu; mốc nhặt hụt chưa đo. |
| Đấu 1 với 1 | Mọi bàn và mọi lô đều là 4 máy. |

## B12. Chạy lại số đo; điều chưa chắc
`PY=~/SacNuocAutoClick/.venv/bin/python`. Script `ray_*` đọc / ghi `.pkl` cạnh nó; dữ liệu tạm đang ở scratchpad `ray_tk/`. Thứ tự: `ray_doc_vet.py TRẬN…` (vết, phím) → `ray_do_mang`, `ray_do_troi`, `ray_do_nhat`, `ray_ra_bom`; `ray_dump_san.py CÂY_76d4c56 TRẬN s_TRẬN.pkl` qua `do_dac/nang.sh` → `ray_thu_ray`, `ray_soi_ca`, `ray_su_kien`, `ray_dich_nhay`, `ray_vi_dich`.
Bản chép trong `do_dac/` đã chạy thử lại với trận 100621, trừ `ray_dump_san` và `ray_soi_ca` (chỉ chạy bản gốc ở scratchpad). Xoá `.pkl` sau khi dùng. Soát bản mẫu ở B3: scratchpad `ray_gom/soat_mau2.py` (đọc `ray_tk/s_*.pkl`, ~50 s); chỗ rẽ sai của đoạn 2: `ray_slide/kt_goc.py`; ca thật B1: `ray_slide/ca.py`. Luật va vật: `va_rut.py` → `va_do.py`, `va_bom_de.py`, `va_cheo_sau.py`, `va_anh_huong.py`, `va_ve.py`. Gói 1: `mo_phong_san.py` → `mo_phong.py` → `do_goi1.py`, `kiem_ray.py`, hiện chỉ có ở nhánh `di-ray`.

**Để ai cũng chạy lại ra đúng số (soi2 #52).** `ray_dump_san.py:14–24` đang có ba chỗ hỏng: chỉ lưu sân cách nhau từ 100 ms, tự chèn tầm 8, và nuốt lỗi bằng `except: pass`. Mọi số ở B3 và B10 dùng làm nền phải theo năm điều:
1. Lưu sân mỗi lần dấu sân đổi, không theo nhịp 100 ms. Lưu cả đích sống dưới 0,1 s.
2. Tầm và lệnh chờ lấy đúng của não lúc đó. Thiếu tầm thì dùng cận ở B3 và ghi là thiếu.
3. Đếm lỗi và in ra. Có lỗi thì số ấy không dùng làm nền.
4. Mỗi bảng ghi: commit của não, commit của `ray.py`, tên phiên bản thước, hạt, danh sách trận, câu lệnh.
5. Dữ liệu trung gian để ở chỗ còn lại sau khi khởi động máy, hoặc có lệnh dựng lại từ bản ghi trong git. Scratchpad không phải chỗ lưu.

Chưa chắc:
- Đuôi lệch lúc chạy thẳng: chưa rõ gốc.
- Tay lái khúc cắt: chưa có vệt thật nào bấm trọn. Luật thì chắc.
- Va vật: trong hơn 14.600 lần kéo có 2 lần qua thẳng, và 16 đợt đè thùng, 16 lần đè bom nằm sẵn chưa xem từng ca.
- Nhặt ở lệch 18–20 px: 7 / 9, mẫu nhỏ.
- Số gói 1 chỉnh nhiều vòng trên đúng ba trận lô 27. Chưa phải bằng chứng cho trận khác.

# PHỤ LỤC. Giữ đích: TẠM GÁC, chỉ theo dõi số (KHÔNG code)
Người dùng ~13:25: "kể cả đổi thì do đoạn thuật toán move chứ 9,2 làn/s kh liên quan". Có ray rồi thì đo lại cảnh chạy ra rồi quay lại; chỉ mở lại phần này nếu người dùng bảo.
- **Số nền** [ĐO phát lại lô 27, 375 s, `ray_dich_nhay`, `ray_su_kien`, `ray_vi_dich`; phát lại nên có thể khác lúc chơi thật một ít]: đích đổi 9,2 lần / s; chưa tới đã đổi 7,1; nhảy xa hơn 1 ô 5,7; quay lại đích vừa bỏ trong 0,3 s: 1,9. Một đích giữ được giữa 0,055 s. 84 % lần đổi khi chưa tới: trong 30 ms trước đó không có bom mới, bom mất hay lưới đổi. Đổi nhiều nhất: múa → múa 766, chờ → chờ 618, múa ↔ chờ 1.064.
- **Chỗ chọn lại mỗi nhịp** [MÃ], để tra khi cần: `nao/viec.py:194` gọi `_chon` ở mọi nhịp đủ; `nao_pro.py:813–850` xếp điểm, 865 ghi đè `self.dang`; điểm cộng `giu_dich` chỉ khi cùng việc và cùng ô (`nao/viec.py:111, 120, 131`, `nao_pro.py:676, 688, 705`); thay đích sau khi chọn: `_thu_loi` 856, `_rut_chac` 858, `_chon_tru` 863, `_noi_tiep` 1897.
- Luật khoá đích và bảng sự kiện của bản sáng: xem `git show c9db599:…` mục B4. Không dùng.

# Thay đổi 23/12 chiều (so với bản sáng)
1. Giữ đích: A7 / B4 thành phụ lục TẠM GÁC. Bỏ khoá đích khỏi B5, B6, B8, B9, B11; ở B10 chỉ còn là số theo dõi, không có đích. A1 bỏ "lỗi thứ hai: đổi ý liên tục".
2. B5 viết lại: đích đổi thì chạy tới giao điểm kế mới rẽ; quay đầu giữa đoạn chỉ vì `nguy` / `chan`; ghi rõ giới hạn 8,3 lần rẽ / s.
3. Giao điểm thiếu một ô: chốt A, là lý do thứ tư. B1 có bảng 4 ca với toạ độ rời / lên lại đường, 5 điều cấm, ca thật 100307, số của cách B bị bác.
4. Tách "cắt một ô" (lý do 4) khỏi "đi thẳng qua giữa ô" (lý do 1), có điều kiện hình học cho từng loại.
5. Cách gọi: mỗi ô có 3 đường cố định trái / phải / dưới; toạ độ và cách vẽ theo điểm (x, y + 4). Bỏ cách nói đường ngang chung của hai hàng.
6. Điều kiện rẽ: đủ 4 ô, chỉ rõ ô thứ tư là ô chéo với Q. Bộ tìm đường thêm trạng thái "vừa cắt".
7. Lỗi bản mẫu: `tuyen.py` thiếu ô chéo (3 chỗ ở đoạn 2); soát thêm thấy `ray_thu_ray.py` không dính lỗi đó nhưng cho cắt hai lần liền (2,3 % tuyến). Thêm bảng SỐ PHẢI ĐO LẠI; bỏ "33 còn 11" và "48 còn 6" khỏi phần A.
8. A8: câu 1 đã trả lời (A), câu 2 lấy B; hai câu còn lại chuyển sang hỏi ở gói 3–4.
9. B10: thêm cách tính từng số từ bản ghi, thước riêng cho lần cắt và "cắt quá một ô", % quãng đường trên đường.
10. B11: gói 1 đo lại số của bản mẫu và thêm ca tay (bốn ca cắt, hai giao điểm thiếu ô liền nhau, đích đổi giữa đoạn); gói 2 không còn khoá đích.

# Thay đổi sau soi vòng 1

So với chính bản thiết kế ở `541265e` (nội dung từ `12dc93c`), các thay đổi là những mục sau. Chỗ nào vòng 2 đã thay thì theo mục cuối tệp.

1. A4–A7 làm rõ lúc rẽ gặp lửa, thả, chờ, cắt và đổi đích.
2. B1 tách nút theo bên và theo ca cắt. Ví dụ 100307 có riêng quãng nhập vạch. Các số liên thông phải đo lại.
3. B2 giới hạn chứng minh ở thân đoạn. Phần này tính lại biên sau trôi và đường thoát chữ thập. Phải kiểm mọi mốc đổi ô, đổi dốc và đổi tia.
4. B3 giữ các lượt tới khác giờ, so giờ thật trước và bỏ kết quả hết hiệu lực. B5–B6 chốt theo điểm bấm đầu, kiểm đường lui từng nhịp và ưu tiên lối thoát sau quả chen.
5. B7 quy về một nơi duyệt hướng cùng Space. Giữ các cửa đi, đặt và món. Hai bên phải kiểm trước khi giao phím. Cứu cũ luôn tính lỗi.
6. B8 đối chiếu từng hàm với nghĩa vụ và bàn tay. B9 thống nhất khoá tổng và các khoá theo việc.
7. B10 tách ba mẫu số nửa ô, lấy số ô trên đường mỗi lần rời vô cớ làm chính và ghi kèm giờ ở ngoài. Bổ sung log và đối chiếu Bóng điều khiển.
8. B11 trình hai thứ tự đánh lô. Phải thử góc trong game trước khi nối não. Đường cụt, việc buộc vào giữa ô, suất dự trữ và cỡ vòng vẫn chờ người dùng.

# Thay đổi sau soi vòng 2

So với bản `5dab785`.

1. **B1 theo số đo.** Khung va vật 40 × 40 tách khỏi thân trúng tia 32 × 15. Bảng luật ô bên / ô chéo trước / ô chéo sau. Bom hiện dưới khung được miễn, kể cả bom máy, tới khi khung rời hẳn. Bốn ca cắt đều qua đúng tâm Q, dư 0 px, ca 2 và 4 dài 48,5 px. Bỏ các đoạn “chờ đo”, bỏ luật “còn dính bom thì chỉ chạy thẳng”.
2. **Hệ quả.** B2 bỏ rủi ro trôi vào vật, giữ rủi ro tia. B3 coi khúc cắt là một cạnh. B5 dời điểm chốt về chỗ rời. B6 giữ phím cho game kéo, một lần đổi phím. B7.3 cho đi mọi hướng ngay sau thả. B10 tách “dài quá” khỏi “sang ô thứ hai”.
3. **Nền để dựng là `bot-auto`.** Mọi dòng mã ở B7–B9 tính lại theo nền. B7.8 là danh sách phải chép và không chép từ `thu-di-khe-2`. B8 bỏ các dòng của `di_khe.py`.
4. **Nối não.** Thêm B7.0 (bốn chỗ cắm, `SanRay`, `KetQuaRay`, ai giữ gì), viết lại B7.1 (nhịp chuyển pha, cập nhật mẫu một lần, ray cấp lượt tới trước khi chọn, sổ nháp), B7.6 (ai giữ lịch, bỏ ba chỗ 14 / v, quả chen phải có vệt liền), thêm B7.7 (xác nhận đã gửi). B7.2 có sân thử mang giờ hiện và chủ bom.
5. **An toàn.** Bốn bậc sân, chỉ hạ trễ khi ray trả HẾT LỐI. Mỗi nhịp duyệt sẵn một hướng thoát. Trú phải có quãng giữ phím. Dư 30 ms cả ở điểm đi qua. Quét ô bom theo tuổi mẫu thật. Giữ cách đếm ô thoát cũ.
6. **Hết chọi nhau.** Thứ tự chọn nhịp rẽ, cách dừng tìm, sổ chờ theo mã, “lệch kéo dài”, sửa để sống tách khỏi sửa để bám vạch, chạy lặp hai ô là lỗi.
7. **Số gói 1** vào B1, B2, B3, B10, B11, ghi rõ là chạy thử ngoài não. Chỗ trống mang nhãn CHỜ SỐ GÓI 1b.
8. **B10–B12.** “> 75 %”. Sàn nối lấy lô 21. Mốc 6 lần/s và 40 px ghi là chưa bản nào đạt. Thêm giây về 14 thùng, thứ tự bật khoá con, lệnh lọc có SO NỀN, 30 ca RAY, tên ca theo phiên bản, danh sách rủi ro không lọc được, năm điều để tái lập số.
9. **Phần A** sửa A2–A7 cho khớp, thêm một dòng về vật cản, nêu hai câu còn chờ chọn.
