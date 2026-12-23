# Đi theo ray: tìm đường thẳng trên mạng đường nâng cao · bản thiết kế · 23/12/2026 (gom lại ~16:00)

Trạng thái: **mọi câu cách chơi cần cho gói 1–2 đã chốt; chờ Codex soi, chưa code não.** Nguồn đúng nhất: CHOT.md mục 3, dòng "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" và các dòng con; chỗ nào ở đây trái thì theo CHOT. Bản sáng: `git show c9db599:Bot_auto/tai_lieu/thiet_ke/di_theo_ray.md`; đã sửa gì: mục cuối file. Ô: H1–H13 trên xuống, C1–C15 trái sang phải. Slide đã duyệt: `tai_lieu/di_theo_ray_duyet.pdf`.

# PHẦN A. Cho người chơi (đọc phần này là đủ)

## A1. Vì sao trong hình thì thẳng mà vào trận lại bừa
Bot đang **tìm đường theo Ô**. Nó tính "đi H5C3 → H5C4 → H6C4", rồi trong từng ô mới tính "đứng lệch chỗ nào", và tính lại gần trăm lần mỗi giây. Thiếu một điều kiện là nó chạy song song ngoài đường. Sửa = viết lại phần đi, không vá tiếp.

## A2. Tìm theo RAY là gì
- Bỏ ô ra khỏi việc đi. Trên sân chỉ còn các **đường cố định** và các **giao điểm**, giống bản đồ tàu điện.
- Bot tính một tuyến, ví dụ: "chạy đường phải của C6, tới giao điểm với đường dưới của H4 thì rẽ phải, chạy tới C9". Rồi chạy đúng tuyến đó.
- **Chỉ rẽ ở giao điểm.** Giữa hai giao điểm chạy thẳng, trừ khi phía trước hết an toàn hoặc bị chặn.
- Hai tuyến dài bằng nhau: lấy tuyến ít rẽ, giữ hướng đang chạy. Đường ngang và đường dọc ưu tiên như nhau.

## A3. Mỗi ô có đúng 3 đường cố định: trái, phải, dưới
- Mép trên của ô không có đường (bạn đã tự test trong game). Đường là một vạch cố định, bot nhắm đúng vạch đó.
- **Đường trái, đường phải:** cách đường kẻ cột 3 px, nằm trong ô. Đứng đường phải của C6 thì bom rơi C6; nhích 6 px sang đường trái của C7 thì bom rơi C7. Nhích như vậy không phải là rời đường.
- **Đường dưới:** thuộc ô trên. Đứng đường dưới của H5 thì bom rơi H5. Muốn bom rơi H6 thì dùng đường trái, phải hoặc dưới của H6.
- Đường trái / phải né tia chạy theo cột của ô đó. Đường dưới né tia chạy theo hàng của ô đó.
- Ô bên kia là tường, thùng hoặc bom thì mất đường phía đó.

## A4. Khi có tia
- Một bên cháy: cứ chạy trên đường. Hai bên cùng cháy: chạy dọc theo đường sang đoạn khác. **Tia không bao giờ là lý do vào giữa ô.**
- Tia cắt ngang đường cũng là "hai bên cùng cháy": đang chạy dọc giữa C6 và C7 mà cả hàng H5 cháy thì phải qua H5 trước, hoặc đợi tắt.

## A5. Thả bom, nối bom
- Thả ngay trên đường, không dừng. Sau đó chạy tiếp 1 ô rồi sang đường của cột bên là ra khỏi tia của chính quả đó. Ví dụ: thả H8C6 từ đường phải của C6, chạy lên H7, nhích sang đường trái của C7: cột C6 cháy không trúng.
- Tới sớm hơn giờ nối: còn dưới 0,3 giây thì nhích dọc đường; còn lâu hơn thì chọn vòng dài hơn cho vừa giờ, không đứng đợi.
- **Bình thường là lúc nào cũng đang nối** (giữ 2–3 quả gốc nằm lệch giờ). Hết thật thì chạy quanh đoạn vừa nối. Bỏ việc "đứng chờ" và "lắc".

## A6. Bốn lý do được rời đường
1. Hai bên đều bị chặn ở đúng đoạn đó. 2. Nhặt món. 3. Chạm máy bị nhốt, dùng Đinh. 4. Rẽ ở giao điểm thiếu một ô (bạn chọn A). Ngoài ra là lỗi và bị đếm.

**Lý do 4 làm thế nào.** Thân rộng nên ở giao điểm nó đè lên cả 4 ô. Một ô có bom, thùng hoặc tường thì game không cho rẽ ở đó. Bot cắt qua giữa ô bên cạnh **đúng một ô**, rồi lên lại đường ngay. Quãng đường không dài thêm.
- Ca thật (trận 2 lô 27, giây 42,6): bot chạy sang trái ở H10, muốn xuống cột C6, nhưng H11C7 có bom. Hôm đó nó chạy giữa cột C6 qua cả H10 lẫn H11. Theo luật mới: chỉ cắt trong H10C6, lên đường dưới của H10C6, sang đường phải của C5 rồi xuống.
- Đi vòng (cách B, đã bỏ): xa thêm 1,6 đến 2 ô, và ở ca này đi vòng thì dính tia.
- Bot đếm riêng các lần cắt này. Rời quá một ô là lỗi.

## A7. Đang chạy mà đổi đích thì sao
Chạy tới giao điểm kế rồi mới rẽ theo đích mới, không quay đầu giữa đoạn. Chỉ được quay đầu ngay khi phía trước hết an toàn hoặc bị chặn. Không thêm luật "giữ đích" (bạn đã nói không liên quan); chỉ theo dõi con số để biết. Vì vậy, đang chạy tới chỗ thả bom gốc mà địch đã bỏ đi thì tới giao điểm kế bot mới đổi chỗ thả.

## A8. Còn hai câu, hỏi khi làm tới phần nối bom (gói 3–4), chưa cần trả lời bây giờ
1. **Đang có 2 quả gốc nằm sẵn, vẫn còn bom trong tay.** (A, đề xuất) thả thêm quả gốc thứ 3 nếu sau đó còn ít nhất 1 quả để nối; (B) dừng ở 2 gốc; (C) thả tới 3 gốc dù hết bom.
2. **Hết thật, chạy quanh đoạn vừa nối.** (A) vòng nhỏ quanh 1 ô, khoảng 0,5 giây; (B) vòng quanh 2 × 2 ô, khoảng 1 giây; (C, đề xuất) đổi qua lại giữa hai cỡ và đổi chiều cho khó đoán.

# PHẦN B. Cho người code

Nhãn: [ĐO] có lệnh / file; [MÃ] file:dòng ở `thu-di-khe-2` (76d4c56); [SUY] tính tay hoặc suy luận; **[ĐO LẠI]** số lấy từ bản mẫu có lỗi đã biết (B3), không dùng làm nền hay đích cho tới khi đo lại. Script: `do_dac/thu_nua_o/di_ray/ray_*.py`, gọi tắt là `ray_X` (cách chạy ở B12). Phép đo đều **chưa thẩm định**; phần phát lại dùng vị trí của trận thật nên não không phản hồi theo tuyến mới.

## B1. Mạng đường
**Toạ độ.** (x, y) = vị trí hình. Ô (c, r) đánh số từ 0, tâm cx = 40c + 20, cy = 40r + 20. Thân = hộp 32 × 15 px từ y + 4 tới y + 19. **Điểm xếp ô P = (x, y + 4)**: P ở ô nào thì nhân vật thuộc ô đó, bom rơi ô đó; mọi hình vẽ theo P (SO_DO mục L). Dính khi tổng diện tích thân trên các ô có tia ≥ 316 px² [ĐO SO_DO L].

**Ba đường của ô (c, r)** (vạch cố định, bot nhắm đúng số này):

| Đường | Toạ độ hình | P cách đường kẻ | Có khi |
|---|---|---|---|
| trái | x = cx − 17 | 3 px, trong ô | ô này và ô (c−1, r) đi được |
| phải | x = cx + 17 | 3 px, trong ô | ô này và ô (c+1, r) đi được |
| dưới | y = cy + 8,5 | 7,5 px, trong ô | ô này và ô (c, r+1) đi được |

Phía trên không có đường: vạch nằm ngay trên đó là đường DƯỚI của ô (c, r−1).

**Nút của bộ tìm đường** (đoạn 20 px mỗi cạnh; giao điểm tới giao điểm kế = 40 px):

| Nút | Số lượng | Là gì |
|---|---|---|
| D | 182 | đoạn dọc giữa ô (c, r) và (c+1, r): gồm HAI đường, đường phải của ô trái và đường trái của ô phải, cách nhau 6 px. Bên nào do B2 quyết, đổi bên không phải là rời đường |
| N | 180 | đường dưới của ô (c, r): MỘT đường, thuộc ô (c, r), không thuộc ô (c, r+1) |
| G | 168 | giao điểm: chỗ đoạn dọc gặp đường dưới |
| O | 195 | giữa ô: chỉ để cắt / đi thẳng theo hai luật dưới đây, hoặc điểm bắt đầu |

"Đi được" = `San.di` và không có bom (kể cả Space chưa hiện: `cua.cho`). Nút D tính theo giữa hai đường nên quãng đường sai ≤ 6 px mỗi lần đổi bên (18 ms): kiểm giờ sát thì cộng vào.

**Điều kiện rẽ ở G: đủ CẢ 4 ô quanh G.** Gọi **Q = ô chung** của đoạn đang chạy và đoạn sắp vào. Hai đoạn tồn tại mới bảo đảm được 3 ô: Q và hai ô kề Q. **Ô thứ tư, chéo với Q qua G, phải kiểm riêng.** Đi thẳng qua G thì hai đoạn thẳng hàng đã gồm đủ 4 ô.

**Luật cắt một ô (lý do thứ 4).** Khi phải rẽ ở G mà ô chéo bị chặn. Lúc đó thân ở G đè khoảng 100–140 px² lên ô chéo (tuỳ đứng đường bên nào); ép phím thì game tự kéo thân về giữa làn (11 / 11 lần, mất 25–78 ms) [ĐO SO_DO 3]. Đi D → O → N hoặc N → O → D, O là tâm Q. Gọi s = +1 nếu ô chéo ở bên phải Q, −1 nếu bên trái:

| Ca | Ô chéo | Rời đường tại | Đi qua | Lên lại đường tại | Ngoài đường |
|---|---|---|---|---|---|
| 1. đang xuống ở đường phía s của Q → rẽ ra đường dưới của Q, chạy hướng −s | (c+s, r+1) | (cx+17s, cy) | (cx, cy) | (cx, cy+8,5) | 25,5 px |
| 2. đang lên ở đường phía s của Q → rẽ ra đường dưới của ô TRÊN Q, hướng −s | (c+s, r−1) | (cx+17s, cy−20) | (cx, cy−20) | (cx, cy−31,5) | 28,5 px |
| 3. đang chạy hướng s trên đường dưới của Q → rẽ LÊN đường phía s của Q | (c+s, r+1) | (cx, cy+8,5) | (cx, cy) | (cx+17s, cy) | 25,5 px |
| 4. đang chạy hướng s trên đường dưới của ô TRÊN Q → rẽ XUỐNG đường phía s của Q | (c+s, r−1) | (cx, cy−31,5) | (cx, cy−20) | (cx+17s, cy−20) | 28,5 px |

[SUY hình học.] Ràng buộc gốc: thân không được chạm ô chéo, nên khi thân còn vắt sang hàng của ô chéo thì |lệch ngang về phía s| ≤ 4 px, và khi thân còn vắt sang cột của ô chéo thì y ≤ cy + 1 (ô chéo ở dưới) hoặc y ≥ cy − 24 (ô chéo ở trên; bảng lấy −20 để chừa 4 px trôi). Vượt vài px thì game kéo đúng về phía cần đi, không phải sửa.
- Tổng quãng đường BẰNG đường đi qua G; thêm 2 lần đổi hướng và khoảng 77–86 ms ở ngoài đường (tốc 333).
- Trong lúc cắt, P chỉ được nằm trong Q (ca 2, 4: cộng 7,5 px cuối / đầu ở ô trên Q, là khúc nối tới đường dưới của nó).
- Đang ở đường của ô BÊN Q (phía bên kia đường kẻ cột) thì khúc ngang dài thêm 6 px; 6 px đó là đổi bên, không tính là ngoài đường.
- **Cấm:** (a) cắt lần nữa khi chưa chạy qua ít nhất một G đủ 4 ô, tức không có D → O → N → O' (trừ khi O' là đi thẳng trong hành lang 1 ô, lý do 1); (b) cắt khi G đó đủ 4 ô; (c) chạy dọc giữa ô sang ô thứ hai; (d) cắt lúc Q có tia trong khoảng [rời đường, lên lại đường] cộng biên: chờ trên đường hoặc lấy tuyến khác; (e) chọn đi vòng CHỈ để khỏi cắt. Hai tuyến ngang giờ mà một tuyến không phải cắt thì lấy tuyến đó.
- Tuyến được phép kết thúc ngay ở đoạn vừa lên (thả bom, nhặt món, né).
- Đã bắt đầu cắt thì cắt cho xong rồi mới xét đích mới; chỉ bỏ ngang khi Q hết an toàn.

**Ca thật: trận 100307 giây 42,58–42,98** [ĐO bản ghi + `scratchpad/ray_slide/ca.py`; số px là tính trên hình]. Bot chạy sang trái ở H10, x = 241,4 lúc 42,617; bom ở H11C7. Bấm XUỐNG lúc 42,647; 42,657–42,689 game kéo từ x = 228,5 về 220; rồi chạy giữa cột C6 từ y = 380 tới 428, qua H10 lẫn H11: **rời hai ô, theo luật mới là lỗi.**
- Đúng luật (ca 1, Q = H10C6, s = +1, ô chéo H11C7): đường phải của C6 tại (237; 380) → (220; 380) → (220; 388,5) → chạy trái trên đường dưới của H10C6 → giao điểm ở đường kẻ x = 200 (đủ 4 ô) → đường phải của C5 xuống tới đường dưới của H11C5. Tổng 110 px, 0,33 s ở tốc 333, chồng tia lớn nhất 0 px² ở cả tốc 333 và 290.
- Cách B (đi vòng lên giao điểm trống, đã bị bác): 173 px, xa thêm 63 px = 1,6 ô = 0,19 s; đích ngay sát góc thì xa thêm 80 px = 2 ô = 0,24 s. Hàng H10 cháy từ ~42,98–43,00: tốc 333 thì vừa lọt (32 px²), ở **tốc thật ~290 px/s thì dính (336 px²)**.

**Đi thẳng qua giữa ô (thuộc lý do 1, không phải lý do 4).** D → O → D hoặc N → O → N chỉ khi cả HAI phía của Q đều không có đường nối liền: phía nào cũng thiếu ít nhất một trong hai G ở phía đó (không đủ 4 ô). Hành lang rộng 1 ô thì được qua nhiều O liền nhau. [SUY: cách hiểu "hai bên đều bị chặn" khi ô bên trống nhưng đường ở đó cụt; Claude chính xác nhận.]

**Bom vừa thả.** Ô có bom làm mất các đường quanh nó. Đang ở trên đó thì miễn chặn cho các ô thân ĐANG đè để đi ra. Thả lúc thân vắt hai cột rồi chạy tiếp: đi đủ tốc, dọc 22 lần không lần nào bị kéo ngang > 3 px; ngang 87 lần, bị kéo 2 [ĐO `ray_ra_bom`, 33 bản ghi 22–23/12]. Thả xong RẼ ngay ở G kế: chưa đo → coi G đó là thiếu ô, chạy thẳng qua rồi mới rẽ. Bản mẫu đang cho rẽ (~3 % tuyến, 93 / 3.379).

**Số ở lô 27, pha đánh 371 s, tính theo thời gian** [ĐO `ray_do_mang`, đếm ô trực tiếp, không dính lỗi bản mẫu]:
- Đoạn dọc có đường 89 %, đường dưới có 88 %. Giao điểm đủ 4 ô 78 %, thiếu đúng 1 ô 18 %, thiếu từ 2 ô 4 %.
- Ô trống không có đường nào quanh nó: 0,0 %. Bot ở ô có đoạn dọc kề 99,4 %, có đường ngang kề (của ô mình hoặc ô trên) 99,3 % thời gian.
- Riêng đường ray: cụm lớn nhất chứa 94 % số đoạn. Thêm nối qua giữa ô: 100 %.

## B2. An toàn trên đường
**Một công thức cho mọi điểm:** `S(x, y, t) = Σ diện tích thân chồng lên ô q, với mọi q có t nằm trong San.khoang[q]`; an toàn khi S < 316. Dùng `nua_o.chong`.

| Chỗ đứng | Một bên cháy | Dung sai tới 316 |
|---|---|---|
| Đường phải của ô A (ô bên phải nó là B) | B cháy: 195; A cháy: 285 | 8,07 px; 2,07 px |
| Đường trái của ô B | B cháy: 285; A cháy: 195 | 2,07 px; 8,07 px |
| Đường dưới của ô A (ô dưới nó là B) | A cháy 240; B cháy 240 | 2,38 px mỗi phía |
| Giao điểm, 2 ô kề nhau cháy | 195–285 | như trên |
| Giao điểm, 3 hoặc 4 ô cháy | 338–480 | luôn dính |
| Giữa ô Q lúc cắt | Q cháy: tới 480 | luôn dính |

[ĐO `ray_dich_nhay`, công thức game; dòng giao điểm và giữa ô: SUY tính tay]

**Vì sao ô dưới không có thêm đường ngang ở phía trên nó:** muốn bom rơi ô dưới thì phải lệch xuống ≥ 16 px so với giữa ô trên; lúc đó thân nằm trọn trong hàng dưới (480 px²), không né được gì.

**Vì sao đường không bao giờ kém giữa ô.** Ô q không cháy thì mọi đoạn quanh q nhiều nhất một bên cháy, tức an toàn (đứng đúng bên). Giữa ô q an toàn chỉ khi q không cháy. Vậy chỗ nào giữa ô an toàn thì các đoạn quanh nó cũng an toàn [SUY chứng minh]. Đo: chỗ sạch hoàn toàn chiếm 68 % số ô nhưng 79 % số đoạn [ĐO `ray_thu_ray`; chỉ đếm, không dính lỗi mẫu].

**Vùng nguy dọc theo đường** [SUY từ công thức], dùng để tính giờ vào / ra từng nút:
- D, hai cột cùng cháy: ±17,6 px quanh giữa đoạn. N, hai hàng cùng cháy: ±14,9 px. G, từ 3 ô cháy: ±2,8 px (dọc), ±5,9 px (ngang). O: suốt khúc cắt.

**Luật chọn bên ở đoạn dọc** (xét theo thứ tự, quyết lúc lên đường):
1. Sắp thả bom vào một cột: đứng đường thuộc cột đó.
2. Chỉ một cột có tia lúc mình ở đoạn đó: đứng đường của cột kia (dung sai 8 px).
3. Còn lại: bên gần nhất theo hướng tới. Sau khi rẽ, thân lọt sang bên nào thì nhận bên đó, không sửa.
Đổi bên giữa đoạn chỉ vì luật 1 hoặc 2. Hai cột cháy lần lượt, khoảng hở giữa hai đợt dưới 0,05 s: coi như cùng cháy [SUY: đổi bên ~18 ms + trễ phím p95 28,5 ms].

**Trôi đo được** (lô 26 + 27, tốc 10) [ĐO `ray_do_troi`, từ vệt thật]:

| Việc | Số |
|---|---|
| Chạy thẳng một phím, lệch vuông góc | dọc: 93 % không đổi, p95 2,8 px (589 quãng); ngang: 90 % không đổi, p95 4,0 px (622 quãng) |
| Rẽ, trôi thêm theo phím cũ | giữa 2,7 px (một khung), p90 3,0–3,3, p95 6,6–7,1 (2.250 lần) |
| Rẽ vào đường dưới, bù 1,5 px | 79 % vào trong ±2,4 px; 15 % quá, 6 % thiếu |
| Rẽ vào đường trái / phải, bù 2,7 px | 0,1 % quá 8,07 px; 6 % lọt sang đường của cột bên |
| Nhích một nhịp phím | giữa 3,0 px, p10 0, p90 5,3 (438 lần) |

→ **Đường dưới giữ được khi chạy thẳng; chỗ khó là lúc rẽ vào.** Khoảng 1 / 5 lần rẽ phải nhích thêm một nhịp. Lệch về phía hàng KHÔNG cháy là vô hại, nên chỉ sửa khi lệch về phía hàng sắp cháy. Đuôi 7–10 % quãng thẳng có đổi lệch: chưa rõ vì sao, nghi trượt làn cạnh vật cản. Số cũ nay thay: trôi p95 9,1 px (lô 19–20) → 6,6–7,1.

**Không dùng được `San.cham` / `doan` cho ray** [MÃ nao/duong.py:79, 95–117]: ngưỡng của nó là 316 − 2 × 25 = 266 px², nên đứng đường của cột đang cháy (285) bị coi là dính, đường dưới lệch 0,8 px đã bị bác; `o_trung` chỉ để hở lệch xuống 8–9 px. Đây là một gốc của "cửa bác". Phải có thước riêng (B9), `nao/` không sửa.

## B3. Tìm đường có giờ
- **Dùng lại:** `San.khoang` (đã có trễ server, biên, nổ lây), `San.di`, `San.bong`, `cua.cho`, tốc `San.v`.
- **Viết mới:** tìm đường theo (nút, khe an toàn, **vừa cắt hay chưa**), cùng ý "khe giờ" với `San.tim` nhưng nút là D / N / G / O. Trạng thái "vừa cắt" bắt buộc phải có thì mới cấm được cắt hai lần liền; qua một G thì xoá. Khoảng nguy của nút: D, N = giao của hai ô; G = lúc có từ 3 ô; O = của ô đó. Tính lười, nhớ trong lần tìm.
- **Điều kiện rẽ:** G phải đủ 4 ô, kể cả ô chéo với Q; thiếu thì chỉ còn cách cắt qua Q theo B1.
- **Giá:** giờ tới + 3 ms mỗi lần rẽ + 10 ms mỗi lần qua O [SUY, chỉ để phân xử khi bằng nhau, không đủ lớn để sinh ra đi vòng]. Hoà nữa thì giữ hướng đang chạy, rồi tới số đoạn chỉ một bên cháy ít hơn. Nút phải nhớ hướng vào, bản mẫu chưa làm phần này.
- **Được chờ trên đường:** tại nút còn an toàn, chờ khe kế mở (nhích dọc). Không chờ ở O.
- **Tuyến hợp lệ** phải kết thúc ở nút D hoặc N sạch hẳn. Tuyến tới chỗ thả = đoạn tới + đoạn thoát sau khi cộng quả sắp thả.
- **Điểm bắt đầu khi đang chạy:** G kế trên hướng đang chạy, với giờ tới G đó (B5), không phải chỗ đang đứng; trừ mã `nguy` / `chan`.
- Tuyến xong thì kiểm lại từng 4 px bằng công thức B2, gồm trôi p95 ở mỗi chỗ rẽ và cả khúc cắt.

**LỖI ĐÃ BIẾT của hai bản mẫu** (soát lại 23/12 chiều, chạy trên ba trận lô 27, dưới 1 phút):
1. `tuyen.py` (vẽ hình đoạn 2, 3): chỉ kiểm từng đoạn nên bỏ sót ô chéo. Đoạn 2 có 3 chỗ rẽ sát bom không đi được: giây 84,33 (thiếu H10C11), 85,78 (thiếu H9C13), 85,92 (thiếu H10C11). Đoạn 3: 0 chỗ.
2. `ray_thu_ray.py`: CÓ kiểm đủ 4 ô (0 lần rẽ ở G thiếu ô giữa tuyến, trên 2.010 lần rẽ; chỉ nới ở G đầu tiên khi thân đang đè bom, xem B1). Lỗi của nó là chỗ khác: **cho cắt hai lần liền** ở 79 / 3.379 tuyến tới đích (2,3 %), trái chốt "đúng một ô"; và chưa có luật chọn bên, chưa nhớ hướng vào.

**SỐ PHẢI ĐO LẠI** sau khi có `ray.py` đúng luật. Cột phải là lần thử vá nhanh "cấm cắt hai lần liền" trên bản chép ở scratchpad, chỉ để biết cỡ sai:

| Số ở bản sáng | Từ đâu | Vá thử |
|---|---|---|
| Đoạn 2: đổi hướng 33 → 11, quãng đường 813 → 653 px, "100 % trên đường" | `tuyen.py` | chưa đo; 3 chỗ phải cắt, mỗi chỗ thêm 2 lần đổi hướng → ước 17 [SUY]. Đoạn 3 (49 → 10) không dính lỗi này |
| Không thấy chỗ an toàn: theo ô 48 lần, theo ray 6 / 3.470 (chỉ ray có 44, chỉ ô có 2) | `ray_thu_ray` | 48; **7** (44; 3) |
| Đi nối, 277 thời điểm: theo ô kịp 239, theo ray 232 (−3 %) | `ray_soi_ca` | 239; **225 (−6 %)** |
| Không có tuyến tới đích: 3 / 3.382 | `ray_thu_ray` | **11** |
| Tới chỗ sạch gần nhất: ray sớm hơn 34 ms (giữa), chậm hơn > 8 ms: 9 % | `ray_thu_ray` | chưa đo |
| Tới chỗ thả: ray sớm hơn 11 ms (giữa), p90 chậm 104 ms, > 60 ms: 15 % (đứng sẵn trên ray 11 %, ngoài ray 19 %) | `ray_thu_ray` | giữa như cũ, p90 thêm ~9 ms |
| 17 % chuyến có qua O, O chiếm 4,3 % số nút; số lần rẽ giữa 1, p90 3 | `ray_thu_ray` | chưa đo; phải tách "cắt" và "đi thẳng" |
| CPU, bảng dưới | `ray_thu_ray` | cả bản đồ thêm ~10 %; còn thiếu luật chọn bên và hướng vào |

→ Chỉ thay đường mà không đổi gì thì có thể mất 3–6 % lượt nối, nên giờ tới của ray phải được dùng ngay từ lúc nhận hẹn nối (B7).

**CPU [ĐO LẠI]** (Python thuần, chạy ở `nice`, nên hơi bi quan):

| Lần tính | giữa | p90 | p99 |
|---|---|---|---|
| Ray, dừng khi tới đích | 0,55 ms | 1,5 | 3,2 |
| Ray, cả bản đồ | 4,0 ms | 4,6 | 5,1 |
| `San.tim2` hiện nay (không dính lỗi mẫu) | 1,1 ms | 1,5 | 2,1 |

Số lần tính lại: đích đổi ~9 lần / s, nhưng chỉ cần tính MỘT lần cho mỗi giao điểm, ngay trước lúc chốt hướng (B5) → tối đa ~8 lần / s, cộng các lần vì `nguy` / `chan` → trung bình thêm dưới 0,1 ms mỗi nhịp [SUY]. Bản đồ cả sân chỉ cho chọn hẹn nối, tối đa 10 lần / s, đặt vào nhịp nhẹ. Nhịp nào quá 2 ms thì cắt sang nhịp sau, giữ tuyến cũ. Vẫn giữ `San.tim2` để chấm điểm đích.

## B4. (đã chuyển xuống PHỤ LỤC: giữ đích, TẠM GÁC)
Không có khoá đích, không có danh sách sự kiện được đổi đích. Phần chọn đích của não giữ nguyên. Việc đích đổi do B5 chịu.

## B5. Đích đổi, giữ tuyến
**Khi đích đổi** (bất kể vì sao, kể cả việc gấp như nối, chạm máy, địch bỏ đi khỏi vùng quả gốc):
1. Đang ở giữa đoạn: chạy tiếp tới **G kế** trên hướng đang chạy, rồi mới rẽ theo đích mới. Tệ nhất chờ thêm 40 px = 0,12 s.
2. Hướng ở G chốt khi còn cách điểm bấm rẽ 8 px (~3 nhịp) [SUY, chỉnh ở gói 1]. Đích đổi sau lúc đó thì để G kế nữa. Chỉ đích ở lúc chốt mới có tác dụng, các lần đổi ở giữa bỏ qua.
3. Ở G được chọn cả bốn hướng, kể cả quay lại. G thiếu ô chéo cho hướng cần rẽ thì cắt theo B1, hoặc đi tiếp tới G sau nếu không lâu hơn.
4. Đang cắt qua Q thì cắt xong đã.
5. **Quay đầu giữa đoạn chỉ khi:** `nguy` = đoạn trước mặt hết an toàn (không còn tuyến an toàn nào đi tiếp qua G kế); `chan` = đoạn trước mặt hoặc G kế vừa bị chặn (bom mới, thùng đẩy tới). Mỗi lần ghi log kèm mã. Nhích dọc để chờ (B6) là việc riêng, không tính là quay đầu.

**Khi đích giữ nguyên**, tính lại tuyến chỉ khi: (a) lịch tia của các ô trên tuyến đổi quá 20 ms, hoặc có thêm đợt; (b) tuyến mất một đoạn, hoặc một G phải rẽ vừa thiếu ô; (c) trễ kế hoạch quá 40 ms; (d) bị đẩy / trượt, lệch tuyến > 6 px mà nhích một nhịp không sửa được; (e) tốc đổi (Sâm, Keo, Superman).
- (a), (b) mà tuyến cũ kiểm lại vẫn an toàn và kịp giờ: **giữ tuyến cũ**. Tuyến mới ngang giá thì giữ tuyến cũ.
- Tuyến mới cũng áp dụng từ G kế như trên, trừ `nguy` / `chan`.
- Mức 20 / 40 ms và 6 px là [SUY], chỉnh ở gói 1. Lịch tia rung bao nhiêu ms giữa hai nhịp: chưa đo.
- Mỗi nhịp chỉ kiểm: tuyến còn an toàn không, và phím cho 30–60 ms tới.

**Giới hạn phải biết trước:** không khoá đích thì đích có thể khác ở mỗi G; tệ nhất bot rẽ ở mọi G = 333 / 40 = 8,3 lần / s. Luật này chặn được "chạy ra rồi quay lại" trong một đoạn, KHÔNG chặn được đi loằng ngoằng qua nhiều G. Đo ở gói 1 (đích lấy từ bot thật), rồi báo người dùng.

## B6. Lái
- Mỗi lúc chạy một trục. Trên đoạn thẳng giữ nguyên một phím.
- **Rẽ ở G đủ 4 ô:** ở nhịp mà quãng còn lại tới đường mới gần nhất với mức bù (đường dưới 1,5 px, đường trái / phải 2,7 px) thì bấm phím mới rồi nhả phím cũ. Tốc khác 10 thì bù theo giây: 4,5 ms và 8 ms [SUY quy đổi].
- **Cắt một ô:** ba lần rẽ liền ở các điểm của bảng B1, cùng cách bù. Lần rẽ vào đường mới bù như trên; hai lần kia bù 2,7 px. Thấy game đang kéo về giữa làn thì cứ giữ phím, không đảo. Lên lại đường xong giữ thẳng ít nhất tới G kế.
- **Sửa lệch** = nhích đúng một nhịp phím vuông góc, chỉ khi: (1) ở đường dưới, lệch > 1,5 px về phía hàng sắp cháy trong lúc mình còn ở đoạn đó; (2) ở đoạn dọc, sai bên theo luật B2; (3) sắp thả bom mà `bom_chac` chưa đạt. Không sửa vì "chưa đúng số".
- Sau một lần nhích, đợi thấy vị trí mới (≥ 2 nhịp) rồi mới xét lần hai. Không đảo phím ngược chiều trong cùng đoạn (trừ `nguy`, `chan`, chờ).
- Luôn giữ ≥ 1 phím (CHOT 5). **Chờ trên đường** = nhích dọc giữa hai điểm an toàn của cùng một đường, biên độ ≥ 12 px để không rung, tổng ≤ 0,3 s, chỉ khi có hẹn nối hoặc khe tia sắp mở.
- Nhịp đọc > 30 ms hoặc tốc vừa đổi 0,3 s: chạy tiếp đoạn thẳng, hoãn rẽ nếu tuyến còn an toàn; không bắt đầu cắt.

## B7. Các việc khác nối vào ray
**Ô thả → điểm trên ray** (ô bom = ô chứa P; chừa 2 px, `nua_o.bom_roi_diem`):

| Đang ở | Bom rơi vào | Nhích |
|---|---|---|
| đường dưới của ô A | ô A | 0 px; thả được từ lúc P qua đường kẻ cột 5 px |
| đường trái hoặc phải của ô A | ô A | 0 px; muốn ô bên kia đường kẻ cột thì nhích 6 px sang đường của ô đó |
| đoạn dọc, chạy lên / chạy xuống qua giao điểm | hàng mới | ngay tại giao điểm / sau giao điểm ~10 px |
| đường dưới của ô A, muốn bom vào ô ngay dưới A | – | không nhích xuống (B2); đi đường trái, phải hoặc dưới của chính ô đó |

`duyet_dat` đòi hộp ±15 px [MÃ thong_so_pro `bien_space` 5] nên ray phải đi nhánh `tren_duong` + `bom_chac` (cua_pro.py:163); đường thoát sau khi thả hỏi mạng ray, không hỏi `San`.

**Thoát khỏi bom vừa thả:** thả từ đường của cột A, chạy dọc tới khi thân đè hàng đó không quá 6 px, nhích sang đường của cột bên: còn 195–316 px² → khoảng 25 px, 75 ms [SUY]. Đây là lý do ray giúp nối sát hơn; trận thật chưa đo.

| Việc (% giờ pha đánh lô 27, phát lại) | Nay ai lái [MÃ nao_pro.py] | Thiết kế mới |
|---|---|---|
| múa / thả gốc `mua` 48,1; đòn lẻ `don` 1,8 | di_khe | **ray**, đích = điểm thả. Địch rời vùng quả gốc sẽ phủ: tới G kế thì đổi chỗ thả (câu 2 bản sáng, lấy B) |
| chờ `cho` 29,8 | di_khe, lắc | **bỏ như một việc đứng**: còn 3 nghĩa, đều đi ray: né (tới nút sạch), chờ giờ nối, vòng quanh (dưới) |
| nối `noi` 10,8 | di_khe + 1219–1232, `_lac_khe`, `_thang_noi`, `_lech_*` | **ray** cả tới ô nối, thả và thoát; hẹn nối lấy giờ tới của ray (`vong_noi._toi`, dòng 49 và 181) |
| nhặt `nhat` 2,8 | về giữa ô | **ray**: đường dưới của ô món (lệch dọc 8–16 px nhặt 76 / 77) hoặc đường trái / phải của nó (lệch 14–20 px nhặt 26 / 28) [ĐO `ray_do_nhat`]; hụt thì mới vào giữa ô (lý do 2) |
| chạm `cham` 2,6 | 1201–1207 | ray tới đường gần máy nhốt nhất, đoạn cuối `toi_diem` như cũ (lý do 3) |
| Đinh, Đinh lướt | 1208, `_nhip_luot` 260 | ray tới ô Đinh, trong ô giữ bài cũ (lý do 3) |
| Bóng điều khiển | `_nhip_mon_lech` 291 | ray: đặt, chạy 1 ô, đổi bên, kích (≥ 120 ms sau khi đặt). Gói 5 |
| Phi tiêu `nem` | 1217 | ray tới đoạn cùng hàng / cột, giữ hướng ≥ 50 ms như cũ. Gói 5 |
| khoan, đẩy thùng, `ra_kip`, Lò xo | 1209–1216 | giữ cách cũ (cần giữa ô hoặc game tự lái); xong thì lên ray. Thước ghi riêng, không gộp vào "không lý do" |
| farm 2,8 (còn ≤ 14 thùng) | di_khe | ray; farm > 14 thùng giữ y cũ |
| cứu nguy 0,1 | `_cuu_nguy` | thử mạng ray trước, bí thật mới dùng cách cũ |
| khiên | – | không đổi đường; tuyến qua tia bằng khiên giữ luật cũ |

Một nơi ra phím duy nhất: các chỗ đang chen phím sau khi đã quyết (`nao/viec.py:210` vòng thử phím khác, `_go_ranh`, `_giu_sau_ranh`, `giu_mat`, `ck.nhip` dòng 1298) phải báo mã lý do, và khi có tuyến thì chỉ được chọn phím nằm trên ray. Các chỗ thay đích sau khi chọn (`_thu_loi`, `_rut_chac`, `_chon_tru`, `_noi_tiep`) coi như một lần đổi đích bình thường: có tác dụng ở G kế; đoạn trước mặt nguy thật thì `nguy` của ray tự lo.

**Lúc chưa có gì để nối** (người dùng 23/12):
- Trạng thái thường = luôn có gốc để nối. Lô 27 chỉ 49 % thời điểm có hẹn nối [ĐO `ray_vi_dich`]. Số gốc giữ cùng lúc theo câu 1 ở A8 (hỏi ở gói 3–4); các gốc lệch giờ như `mua` hiện có.
- Còn > 0,3 s tới giờ nối: tìm tuyến tới đúng giờ (thêm vòng 160 px ≈ 0,48 s hoặc 320 px ≈ 0,96 s, hoặc nhánh dài hơn), không tới sớm rồi đợi.
- Không có hẹn: vòng kín trên ray quanh ô vừa nối hoặc gốc gần nhất, cỡ theo câu 2 ở A8, chọn vòng có mọi nút an toàn lúc đi qua và mọi góc đủ 4 ô. Có việc mới thì rời vòng ở G kế.

## B8. Bỏ gì khi bật công tắc mới
Công tắc `nua_o.ray` (tắt = y hệt nền). Bật thì ở pha đánh KHÔNG gọi:
- `di_khe.py`: cả file (`huong`, `_can`, `_can_goc`, `_du`, `_sua_mong`, `_duyet_keo`, `_duoi_chay`, `LAC`).
- `nao_pro.py`: `_huong_nc`, `_huong_diem`, `_diem_chot_huong`, `_doi_duong`, `_thang_noi`, `_lac_khe`, `_tra_ban`, `_tra_vong`, `_gio_hop`, `_hen_lai`, nhóm chỗ trú `_tim_tru` … `_huong_tru`.
- `duong_nc.py`: `duong_co_khe`, `keo_px`, `bang_px`, `quang_duong` và phần chọn làn. `chon_huong`, `huong_dung` cũng không gọi.
**Không đụng phần chọn đích** (`_chon`, `giu_dich`, xếp điểm): giữ y nguyên. Giữ dùng: `nua_o.chong`, `bom_roi*`, `CuaPro.bom_chac`, `di_dung.truot` / `diem_truot`. Code cũ để nguyên cho pha farm và lúc tắt; xoá sau khi ray đã chạy ổn vài lô.

## B9. Đặt code
- MỚI `nao_pro/ray.py`: `Mang(san, cho)`; `tim(tu, giu, dich, han)` → tuyến (`tu` = nút + giờ bắt đầu, thường là G kế); `ban_do(tu)` → giờ tới mọi nút; `kiem(tuyen, now)`; `vong(o, giay)`; `re_duoc(g, q)` (đủ 4 ô) và `cat(g, q)` → ba điểm của bảng B1 | None. Tham khảo `ray_thu_ray.py`, nhớ hai lỗi ở B3.
- MỚI `nao_pro/lai_ray.py`: tuyến + vị trí + phím đang giữ → phím. Tự giữ "G kế, đã chốt hướng chưa, đang cắt không" (B5, B6). Không biết việc gì đang làm.
- Hai file này đang được viết ở gói 1 (nhánh `di-ray`); tên hàm theo bản bàn giao của gói đó, luật theo file này.
- `nao_pro/nao_pro.py`: `_huong0` gọi ray khi bật; không sửa `_chon`. `cua_pro.py`: `duyet_ray` thay `duyet_di` cho phím của ray (chồng < 316 theo giờ + còn tuyến tới nút sạch), không nới ngưỡng game. Không sửa `nao/`, `mon/`.

## B10. Đo
**Quy ước chung của thước mới** (chỉ đọc bản ghi, không gọi não, không phát lại): mẫu của mình (t, x, y), `luoi`, `bong`, `tia`, `do`, sự kiện `sk`; chỉ pha đánh (≤ 14 thùng), mình sống, không bị nhốt; bỏ cặp mẫu cách > 0,1 s hoặc nhảy > 12 px. Ô theo P. "Đoạn thẳng" = các mẫu liên tiếp cùng trục, cùng chiều, bước ≥ 0,5 px; đứng > 0,06 s thì ngắt. "Đang trên đường" (theo trục đang chạy, ô bên kia của đường đó phải đi được): chạy dọc |lệch ngang| trong 17 ± 2,5 px; chạy ngang lệch xuống trong 8,5 ± 2,3 px.

| Số | Tính từ bản ghi |
|---|---|
| 1. Đổi hướng / giây | số đoạn thẳng bắt đầu ÷ giây pha đánh (cách của `doan.py`) |
| 2. Đoạn thẳng mức giữa | trung vị độ dài px các đoạn thẳng; kèm % đoạn ≥ 40 px, % quãng đường nằm trong đoạn ≥ 80 px |
| 3. Lần rời đường không lý do | một lần rời = từ mẫu cuối còn trên đường tới mẫu đầu lên lại một đường bất kỳ (hoặc hết quãng). KHÔNG phải rời: nhích 6 px sang đường của cột bên; rẽ ở G đủ 4 ô, chỗ hở quanh G ≤ 12 px [SUY]. Xếp vào MỘT nhóm theo thứ tự dưới; còn lại = "không lý do" |
| – nhóm hai bên bị chặn | trong suốt khúc rời, ô đang qua thoả điều kiện "đi thẳng qua giữa ô" ở B1 |
| – nhóm nhặt món | có món (`do`) ở ô của P hoặc ô kế, và món đó mất trong khúc rời hoặc ≤ 0,3 s sau |
| – nhóm chạm / Đinh | khúc rời giao với `pro_cham` (0,5 s trước đó), `pro_dinh_dat`, hoặc khoảng `pro_luot_mo` → `pro_luot_xong` |
| – nhóm việc cần giữa ô | khoan, đẩy thùng, Lò xo, Bóng điều khiển cũ (B7): đếm riêng, không gộp |
| 4. **Lần cắt ở giao điểm** | đường trước và đường sau khác trục, cùng kề một ô Q; đúng ô chéo với Q bị chặn lúc rời; P chỉ ở trong Q (cho thêm 7,5 + 2 px ở ô trên Q); khúc rời ≤ 40 px. Đếm số lần, mỗi phút, và giây ở ngoài đường |
| – **cắt quá một ô (LỖI)** | như trên nhưng P sang ô thứ hai hoặc khúc rời > 40 px; hoặc hai lần cắt liền mà ở giữa không qua G đủ 4 ô. Đích 0 |
| 5. % quãng đường trên đường | px đi trên đường ÷ tổng px, tách dọc / ngang. Cần số này vì bot chạy suốt ngoài đường thì số 3 không đếm được |

| Dòng người dùng chốt | Con số | Nền lô 27 | Đích | Script |
|---|---|---|---|---|
| Không rời đường vô lý | lần rời ngoài 4 lý do | 149 lần / 371 s (~24 / phút), đếm bằng nhãn của não; **thước mới phải chạy lại lô 27 để có nền cùng thước** | ≤ 2 / phút [đoán] | nền cũ `lydo_bac.py`; mới: gói 0 |
| Cắt đúng một ô | lần cắt / phút · cắt quá một ô | chưa có | theo dõi · 0 | gói 0 |
| Chạy một mạch | đổi hướng mỗi giây | 18,4 | ≤ 6 [đoán; xem giới hạn ở B5] | `doan.py` |
| Chạy một mạch | đoạn thẳng mức giữa | 8,6 px | ≥ 40 px = 1 ô [đoán] | `doan.py` |
| Đi nửa ô | % dòng 0 | 51,4 % | ≥ 75 % (người dùng đã đặt); đoán 80–85 % | `cham/do_buoc2.py` |
| Ngang = dọc | % trên đường lúc đi dọc · ngang | 49,2 · 38,2 % | chênh ≤ 5 điểm [đoán] | `do_buoc2.py` |
| Luôn đang nối | % thời điểm có hẹn nối; giây ở cùng một ô > 0,3 s | 49 %; chưa đo | ≥ 70 % [đoán], gói 4 | `ray_vi_dich.py`; gói 0 |
| Không dính | dính / hết đường | 0 / 1 | 0 / 0 | `do_buoc2`, `bang_diem` |
| Nối không tụt | gốc nối; quả cuối ≤ 0,35 s | 22,6 %; 42 % | không thấp hơn nền | `bang_diem` |
| Từng món | Đinh; Bóng điều khiển; Phi tiêu (dùng·trúng·khiên·hụt) | 9·9·0·0; 9·0·3·6; 0 | không tụt | `bang_diem` |
| CPU | nhịp não p50 / p99 | đo lại ở gói 0 | ≤ +0,5 / +2 ms; máy ≤ 50 % | phát lại |
| (theo dõi, KHÔNG có đích) | đổi đích khi chưa tới, mỗi giây | 7,1 | – | `ray_dich_nhay.py` |

Nền chạy lại 23/12: `do_buoc2.py --cu 040054 040409 040723 041037 --moi 095952 100307 100621`, `doan.py`; gốc nối, từng món, 149 lần: NOI_TIEP.md.

## B11. Chặng (mỗi gói một công tắc, lọc bàn giả, bàn với người dùng rồi mới qua gói sau)
| Gói | Làm gì | Lọc bằng | Rủi ro lớn nhất |
|---|---|---|---|
| 0 | Thước B10 (năm số, đọc bản ghi). Bản nháp `do_ray_nhap.py` đang viết; Claude chính duyệt rồi mới vào `cham/` | vệt giả dựng tay; lô 26, 27 | đếm nhầm lúc cắt ở giao điểm |
| 1 | `ray.py` + `lai_ray.py` chạy ngoài não: trên sân thật lô 27, đích lấy từ bot thật, có mô phỏng trôi. **Ra video cho người dùng XEM** cạnh vệt thật. Đo lại bảng "SỐ PHẢI ĐO LẠI" ở B3 | ca tay: một bên cháy, hai bên cháy, tia cắt ngang, bốn ca cắt ở B1, hai giao điểm thiếu ô liền nhau, bom hiện trước mặt, đích đổi giữa đoạn; không lần nào ≥ 316 px² | mô phỏng trôi quá đẹp so với game |
| 2 | Ray cho múa, né, nhặt, đòn lẻ, farm ít thùng; `duyet_ray`; đích đổi thì rẽ ở G kế (B5). Nối vẫn cách cũ, phần chọn đích không đổi | `kiem_nhanh` (Claude chính), dính 0; tắt = y hệt | **dính** (cửa mới); đích đổi liên tục làm bot rẽ ở mọi G |
| 3 | Nối trên ray: hẹn theo giờ ray, thả trên đường, thoát 1 ô | gốc nối ở bàn giả không thấp hơn nền | trễ giờ nối (B3: −3 đến −6 %) |
| 4 | Thay "chờ" bằng vòng quanh + tới đúng giờ; giữ 2–3 gốc. Hỏi hai câu A8 trước khi làm (câu 1 có thể cần từ gói 3) | % có hẹn nối, giây ở một chỗ | hết bom lúc cần nối |
| 5 | Bóng điều khiển, Phi tiêu, đường tới chạm / Đinh | bảng từng món | món tụt |
Lô thật đầu tiên sau gói 2, chỉ bản mới.

## B12. Chạy lại số đo; điều chưa chắc
`PY=~/SacNuocAutoClick/.venv/bin/python`. Script `ray_*` đọc / ghi `.pkl` cạnh nó; dữ liệu tạm đang ở scratchpad `ray_tk/`. Thứ tự: `ray_doc_vet.py TRẬN…` (vết, phím) → `ray_do_mang`, `ray_do_troi`, `ray_do_nhat`, `ray_ra_bom`; `ray_dump_san.py CÂY_76d4c56 TRẬN s_TRẬN.pkl` qua `do_dac/nang.sh` → `ray_thu_ray`, `ray_soi_ca`, `ray_su_kien`, `ray_dich_nhay`, `ray_vi_dich`.
Bản chép trong `do_dac/` đã chạy thử lại với trận 100621, trừ `ray_dump_san` và `ray_soi_ca` (chỉ chạy bản gốc ở scratchpad). Xoá `.pkl` sau khi dùng. Soát bản mẫu ở B3: scratchpad `ray_gom/soat_mau2.py` (đọc `ray_tk/s_*.pkl`, ~50 s); chỗ rẽ sai của đoạn 2: `ray_slide/kt_goc.py`; ca thật B1: `ray_slide/ca.py`.

Chưa chắc:
- Rẽ ngay sau khi thả bom trên đường: chưa đo. Đuôi lệch lúc chạy thẳng: chưa rõ gốc.
- Bốn ca cắt ở B1 là hình học + luật trượt làn đã đo; chưa có lần cắt nào đúng luật mới trong bản ghi để đối chiếu.
- Khoảng thời gian game kéo (25–78 ms) có thể dài hơn thời gian tự chạy 17 px (51 ms): giờ tới của khúc cắt nên cộng biên ~27 ms khi kiểm tia [SUY].
- Nhặt ở lệch 18–20 px: 7 / 9, mẫu nhỏ.

# PHỤ LỤC. Giữ đích: TẠM GÁC, chỉ theo dõi số (KHÔNG code)
Người dùng ~13:25: "kể cả đổi thì do đoạn thuật toán move chứ 9,2 làn/s kh liên quan". Có ray rồi thì đo lại cảnh chạy ra rồi quay lại; chỉ mở lại phần này nếu người dùng bảo.
- **Số nền** [ĐO phát lại lô 27, 375 s, `ray_dich_nhay`, `ray_su_kien`, `ray_vi_dich`; phát lại nên có thể khác lúc chơi thật một ít]: đích đổi 9,2 lần / s; chưa tới đã đổi 7,1; nhảy xa hơn 1 ô 5,7; quay lại đích vừa bỏ trong 0,3 s: 1,9. Một đích giữ được giữa 0,055 s. 84 % lần đổi khi chưa tới: trong 30 ms trước đó không có bom mới, bom mất hay lưới đổi. Đổi nhiều nhất: múa → múa 766, chờ → chờ 618, múa ↔ chờ 1.064.
- **Chỗ chọn lại mỗi nhịp** [MÃ], để tra khi cần: `nao/viec.py:194` gọi `_chon` ở mọi nhịp đủ; `nao_pro/nao_pro.py:814–851` xếp điểm, 866 ghi đè `self.dang`; điểm cộng `giu_dich` chỉ khi cùng việc và cùng ô (`nao/viec.py:111, 120, 131`, `nao_pro.py:677, 689, 706`); thay đích sau khi chọn: `_thu_loi` 857, `_rut_chac` 859, `_chon_tru` 864, `_noi_tiep` 1929.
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
