# Đi theo ray: tìm đường thẳng trên mạng đường nâng cao · bản thiết kế · 23/12/2026

Trạng thái: **CHỜ NGƯỜI DÙNG DUYỆT, chưa code não.**
**Người dùng đã trả lời 23/12 ~13:25–14:10 (Claude chính ghi; chỗ nào dưới đây trái thì theo mấy dòng này):** (1) KHÔNG thêm luật giữ đích: mục A7 / B4 TẠM GÁC, chỉ giữ ý "đổi đích thì chạy tới giao điểm kế rồi mới rẽ" như một phần của thuật toán move; đo lại sau khi có ray. (2) Câu 1 (giao điểm có một ô bị chặn): NGƯỜI DÙNG CHỌN A ~15:50 (cắt qua giữa ô bên cạnh đúng một ô rồi lên đường ngay; là lý do thứ tư được rời đường, đếm riêng). (3) Câu 2: lấy đáp án B làm mặc định. Câu 3, 4: để tới gói nối bom. (4) Người dùng tự test trong game: nửa ô chỉ đi được 3 phía của ô, khớp A3; ~15:10 duyệt cách gọi và cách vẽ "mỗi ô có 3 đường cố định: trái, phải, dưới" (SO_DO.md mục L). Phần B Claude chính CHƯA kiểm, Codex chưa soi. Nền: bản 22/12 `tim_duong_nang_cao.md`, sửa theo CHOT.md mục 3 (23/12). Ô: H1–H13 trên xuống, C1–C15 trái sang phải.

# PHẦN A. Cho người chơi (đọc phần này là đủ)

## A1. Vì sao trong hình thì thẳng mà vào trận lại bừa
Hai lỗi chồng lên nhau, phải sửa cả hai:
1. **Bot tìm đường theo Ô.** Nó tính "đi H5C3 → H5C4 → H6C4", rồi trong từng ô mới tính "đứng lệch chỗ nào", và tính lại gần trăm lần mỗi giây. Thiếu một điều kiện là nó chạy song song ngoài đường.
2. **Bot đổi ý liên tục.** Ở lô 27, chưa tới nơi nó đã đổi đích khoảng 7 lần mỗi giây (đo bằng phát lại trận); 84 % số lần đó trên sân không có quả bom nào mới hiện hay mới nổ. Đang chạy tới H5C7 thì đổi sang H9C4, rồi đổi lại. Có ray mà vẫn đổi ý thì bot vẫn chạy ra rồi quay lại.

## A2. Tìm theo RAY là gì
- Bỏ ô ra khỏi việc đi. Trên sân chỉ còn các **đường kẻ cố định** và các **giao điểm**, giống bản đồ tàu điện.
- Bot tính một tuyến, ví dụ: "lên đường C6|C7, chạy tới giao điểm với đường H4|H5, rẽ phải, chạy tới C9". Rồi chạy đúng tuyến đó.
- **Chỉ rẽ ở giao điểm.** Giữa hai giao điểm không tính lại, trừ khi tuyến hết an toàn.
- Hai tuyến dài bằng nhau: lấy tuyến ít rẽ, giữ hướng đang chạy. Đường ngang và đường dọc ưu tiên như nhau.
- Hình so sánh: `tai_lieu/di_ray/doan2_ray.png`, `doan3_ray.png`. Đoạn 2: đổi hướng 33 lần còn 11 lần, quãng đường 813 px còn 653 px (tuyến vẽ minh hoạ, chưa phải não chạy thật).

## A3. Mỗi đường là đường cố định, không phải dải (đúng ý bạn)
- **Đường dọc có 2 đường**, mỗi bên đường kẻ một đường, cách đường kẻ 3 px. Ở C6|C7: đứng đường trái thì bom rơi C6, đứng đường phải thì bom rơi C7. Đổi bên = 6 px, khoảng 2 khung hình.
- **Đường ngang chỉ có 1 đường.** Ở H5|H6: bom luôn rơi H5. Muốn bom rơi H6 thì cả thân đã xuống hẳn H6, tức là đã rời đường. Muốn thả H6 thì dùng đường H6|H7, hoặc đường dọc bên cạnh H6.
- Cột nào sắp cháy thì đứng đường phía bên kia. C6 sắp cháy: đứng đường phải của C6|C7, lệch thêm tới 8 px vẫn không dính.

## A4. Khi có tia
- Một bên cháy: cứ chạy trên đường. Hai bên cùng cháy: chạy dọc theo đường sang đoạn khác. **Không bao giờ vào giữa ô để né.**
- Tia cắt ngang đường cũng là "hai bên cùng cháy": đang chạy dọc C6|C7 mà cả hàng H5 cháy thì đoạn H5 không qua được, phải qua trước hoặc đợi tắt.
- Thử trên 3.470 thời điểm thật của lô 27: tìm theo ô có 48 lần không thấy chỗ an toàn, tìm theo ray còn 6 lần.

## A5. Thả bom, nối bom
- Thả ngay trên đường, không dừng. Sau đó chạy tiếp 1 ô rồi đổi bên là ra khỏi tia của chính quả đó. Ví dụ: thả H8C6 từ đường trái C6|C7, chạy lên H7, sang đường phải: cột C6 cháy không trúng.
- Tới sớm hơn giờ nối: còn dưới 0,3 giây thì nhích dọc đường; còn lâu hơn thì chọn vòng dài hơn cho vừa giờ, không đứng đợi.
- **Bình thường là lúc nào cũng đang nối** (giữ 2–3 quả gốc nằm lệch giờ). Hết thật thì chạy vòng quanh đoạn vừa nối. Bỏ hẳn việc "đứng chờ" và "lắc" (ở lô 27 việc "chờ" chiếm 30 % thời gian).

## A6. Khi nào được rời đường
1. Hai bên đều bị chặn ở đúng đoạn đó. 2. Nhặt món. 3. Chạm máy bị nhốt, dùng Đinh. Ngoài ra là lỗi và bị đếm.
- Nhặt món hầu như không phải rời: thân lệch 14–20 px vẫn nhặt được 26 / 28 lần.
- **Một chỗ vướng cần bạn quyết (câu 1):** giao điểm có 1 trong 4 ô quanh nó là thùng hoặc bom thì game không cho rẽ gọn ở đó.

## A7. Đã chọn đích thì giữ tới nơi
Chỉ đổi giữa chừng khi: đích hỏng (có bom, mất món), không còn an toàn, có bom mới chặn tuyến, tới giờ phải đi nối, hoặc có máy vừa bị nhốt kịp chạm. Các lý do không gấp thì đợi tới giao điểm kế mới đổi.

## A8. Câu hỏi cho bạn
1. **Giao điểm có một ô bị chặn, mà phải rẽ ở đó.** (A, đề xuất) cắt qua giữa ô bên cạnh đúng một ô rồi lên đường ngay, quãng đường không dài thêm; (B) không cắt, đi vòng tới giao điểm trống dù xa thêm khoảng 2 ô.
2. **Đang chạy tới chỗ thả bom gốc mà địch đã bỏ đi khỏi vùng quả đó sẽ phủ.** (A) vẫn tới thả; (B, đề xuất) tới giao điểm kế thì đổi sang chỗ thả khác; (C) quay đầu đổi ngay.
3. **Đang có 2 quả gốc nằm sẵn, vẫn còn bom trong tay.** (A, đề xuất) thả thêm quả gốc thứ 3 nếu sau đó còn ít nhất 1 quả để nối; (B) dừng ở 2 gốc, giữ hết phần còn lại để nối; (C) thả tới 3 gốc dù hết bom.
4. **Hết thật, chạy quanh đoạn vừa nối.** (A) vòng nhỏ quanh 1 ô, khoảng 0,5 giây một vòng; (B) vòng quanh 2 × 2 ô, khoảng 1 giây; (C, đề xuất) đổi qua lại giữa hai cỡ và đổi chiều cho khó đoán.

# PHẦN B. Cho người code

Nhãn: [ĐO] có lệnh / file; [MÃ] file:dòng ở `thu-di-khe-2` (76d4c56); [SUY] tính tay hoặc suy luận. Script: `do_dac/thu_nua_o/di_ray/ray_*.py`, gọi tắt là `ray_X` (cách chạy ở B12). Phép đo mới đều **chưa thẩm định**; phần phát lại dùng vị trí của trận thật nên não không phản hồi theo tuyến mới.

## B1. Mạng đường
Thân = hộp 32 × 15 px, tâm thân = (x, y + 11,5); dính khi tổng diện tích trên các ô có tia ≥ 316 px² [ĐO SO_DO L].

| Nút | Số lượng | Tâm thân | Có khi |
|---|---|---|---|
| D: cạnh dọc, ranh cột c \| c+1 ở hàng r | 182 | x = 40(c+1) ± 3 | cả 2 ô hai bên đi được |
| N: cạnh ngang, ranh hàng r \| r+1 ở cột c | 180 | y = 40(r+1) − 11,5 (lệch xuống 8,5) | cả 2 ô trên / dưới đi được |
| G: giao điểm | 168 | giao của hai đường | cả 4 ô đi được |
| O: giữa ô | 195 | tâm ô | chỉ để nối (dưới đây), hoặc điểm bắt đầu |

"Đi được" = `San.di` và không có bom (kể cả Space chưa hiện: `cua.cho`). Cạnh của mạng: D–G và N–G, mỗi cạnh 20 px; G tới G kế = 40 px.

**Số ở lô 27, pha đánh 371 s, tính theo thời gian** [ĐO `ray_do_mang`]:
- Cạnh dọc có đường 89 %, cạnh ngang 88 %. Giao điểm đủ 4 ô 78 %, thiếu đúng 1 ô 18 %, thiếu từ 2 ô 4 %.
- Ô trống không có đường nào quanh nó: 0,0 %. Bot đứng ở ô có đường dọc 99,4 %, có đường ngang 99,3 % thời gian. Vậy ở pha đánh "hai bên đều chặn" gần như không xảy ra.
- Riêng đường ray: cụm lớn nhất chứa 94 % số cạnh. Thêm nối qua giữa ô: 100 %.

**Giao điểm thiếu 1 ô.** Thân ở giao điểm đè 120 px² lên mỗi ô. Làn mình trống mà ô bên phía lệch bị chặn thì game tự kéo thân về giữa làn, 11 / 11 lần, mất 25–78 ms [ĐO SO_DO 3]. Nên không rẽ gọn ở đó được. Cách nối: D → O → N (hoặc ngược lại), cũng 40 px như qua G [SUY hình học]. Cho đi qua O chỉ khi:
- rẽ, và G ở góc đó thiếu ô; hoặc
- đi thẳng, và cả hai phía đều không có chuỗi G–D–G để vòng (hành lang 1 ô).
Trong bản thử, 17 % chuyến có qua O, O chiếm 4,3 % số nút trên tuyến [ĐO `ray_thu_ray`]. **Đây là chỗ thiết kế chạm vào điều đã chốt** (chỉ 3 lý do rời đường): xem câu 1. Thước đếm riêng loại này, không gộp vào "không lý do".

**Bom vừa thả.** Ô có bom làm mất cạnh hai bên nó. Khi đang ở trên đó, miễn chặn cho các ô thân ĐANG đè để đi ra. Thả lúc thân vắt hai cột rồi chạy tiếp: đi đủ tốc, dọc 22 lần không lần nào bị kéo ngang > 3 px; ngang 87 lần, bị kéo 2 [ĐO `ray_ra_bom`, 33 bản ghi 22–23/12]. Trường hợp thả xong RẼ ngay ở giao điểm kế: chưa đo.

## B2. An toàn trên đường
**Một công thức cho mọi điểm:** `S(x, y, t) = Σ diện tích thân chồng lên ô q, với mọi q có t nằm trong San.khoang[q]`; an toàn khi S < 316. Dùng `nua_o.chong`.

| Chỗ đứng | Một bên cháy | Dung sai tới 316 |
|---|---|---|
| Đường dọc TRÁI (x = kẻ − 3) | cột phải cháy: 195; cột trái cháy: 285 | 8,07 px; 2,07 px |
| Đường dọc PHẢI | ngược lại | 2,07 px; 8,07 px |
| Đường ngang (lệch xuống 8,5) | hàng trên 240; hàng dưới 240 | 2,38 px mỗi phía |
| Giao điểm, 2 ô cháy | 195–285 | như trên |
| Giao điểm, 3 hoặc 4 ô cháy | 338–480 | luôn dính |

[ĐO `ray_dich_nhay`, công thức game; dòng giao điểm: SUY tính tay]

**Đường ngang có lấy được 2 đường không: không.** Bom rơi hàng dưới từ lệch xuống 16 px, lúc đó thân nằm trọn hàng dưới (480 px²), không còn né được gì. Trong dải 6,2–10,8 bom luôn rơi hàng trên.

**Vì sao đường không bao giờ kém giữa ô.** Ô q không cháy thì mọi cạnh quanh q nhiều nhất một bên cháy, tức an toàn (đứng đúng bên). Giữa ô q an toàn chỉ khi q không cháy. Vậy chỗ nào giữa ô an toàn thì các cạnh quanh nó cũng an toàn [SUY chứng minh]. Đo: chỗ sạch hoàn toàn chiếm 68 % số ô nhưng 79 % số cạnh; không thấy chỗ sạch: ô 48 lần, ray 6 lần / 3.470 (chỉ ray có: 44; chỉ ô có: 2, cả hai lúc bắt đầu từ giữa ô) [ĐO `ray_thu_ray`].

**Vùng nguy dọc theo đường** [SUY từ công thức], dùng để tính giờ vào / ra từng nút:
- D, hai cột cùng cháy: ±17,6 px quanh giữa cạnh. N, hai hàng cùng cháy: ±14,9 px. G, từ 3 ô cháy: ±2,8 px (dọc), ±5,9 px (ngang).

**Luật chọn bên ở đường dọc** (xét theo thứ tự, quyết lúc lên đường):
1. Sắp thả bom vào một cột: đứng bên cột đó.
2. Chỉ một cột có tia lúc mình ở đoạn đó: đứng bên kia (dung sai 8 px).
3. Còn lại: bên gần nhất theo hướng tới. Sau khi rẽ, thân lọt sang bên nào thì nhận bên đó, không sửa.
Đổi bên giữa đoạn chỉ vì luật 1 hoặc 2. Hai cột cháy lần lượt, khoảng hở giữa hai đợt dưới 0,05 s: coi như cùng cháy [SUY: đổi bên ~18 ms + trễ phím p95 28,5 ms].

**Trôi đo được** (lô 26 + 27, tốc 10) [ĐO `ray_do_troi`]:

| Việc | Số |
|---|---|
| Chạy thẳng một phím, lệch vuông góc | dọc: 93 % không đổi, p95 2,8 px (589 quãng); ngang: 90 % không đổi, p95 4,0 px (622 quãng) |
| Rẽ, trôi thêm theo phím cũ | giữa 2,7 px (một khung), p90 3,0–3,3, p95 6,6–7,1 (2.250 lần) |
| Rẽ vào đường ngang, bù 1,5 px | 79 % vào trong ±2,4 px; 15 % quá, 6 % thiếu |
| Rẽ vào đường dọc, bù 2,7 px | 0,1 % quá 8,07 px; 6 % lọt sang bên kia đường kẻ |
| Nhích một nhịp phím | giữa 3,0 px, p10 0, p90 5,3 (438 lần) |

→ **Đường ngang giữ được khi chạy thẳng; chỗ khó là lúc rẽ vào.** Khoảng 1 / 5 lần rẽ phải nhích thêm một nhịp. Lệch về phía hàng KHÔNG cháy là vô hại, nên chỉ phải sửa khi lệch về phía hàng sắp cháy. Đuôi 7–10 % quãng thẳng có đổi lệch: chưa rõ vì sao, nghi trượt làn cạnh vật cản.
Số cũ nay thay: trôi p95 9,1 px (lô 19–20) → 6,6–7,1.

**Không dùng được `San.cham` / `doan` cho ray** [MÃ nao/duong.py:79, 95–117]: ngưỡng của nó là 316 − 2 × 25 = 266 px², nên đường dọc phía cột cháy (285) bị coi là dính, đường ngang lệch 0,8 px đã bị bác; `o_trung` chỉ để hở lệch xuống 8–9 px. Đây là một gốc của "cửa bác". Phải có thước riêng (B9), `nao/` không sửa.

## B3. Tìm đường có giờ
- **Dùng lại:** `San.khoang` (đã có trễ server, biên, nổ lây), `San.di`, `San.bong`, `cua.cho`, tốc `San.v`.
- **Viết mới:** tìm đường theo (nút, khe an toàn), cùng ý "khe giờ" với `San.tim` nhưng nút là D / N / G / O. Khoảng nguy của nút: D, N = giao của hai ô; G = lúc có từ 3 ô; O = của ô đó. Tính lười, nhớ trong lần tìm.
- **Giá:** giờ tới + 3 ms mỗi lần rẽ + 10 ms mỗi lần qua O [SUY, để phân xử khi bằng nhau]. Hoà nữa thì giữ hướng đang chạy, rồi tới số đoạn chỉ một bên cháy ít hơn. Nút phải nhớ hướng vào, bản thử chưa làm phần này.
- **Được chờ trên đường:** tại nút còn an toàn, chờ khe kế mở (nhích dọc).
- **Tuyến hợp lệ** phải kết thúc ở nút sạch hẳn. Tuyến tới chỗ thả = đoạn tới + đoạn thoát sau khi cộng quả sắp thả.
- Tuyến xong thì kiểm lại từng 4 px bằng công thức B2, gồm trôi p95 ở mỗi chỗ rẽ.

**So với tìm theo ô trên cùng thời điểm** [ĐO `ray_thu_ray`, `ray_soi_ca`]:
- Tới chỗ sạch gần nhất: ray sớm hơn 34 ms (giữa); chậm hơn > 8 ms: 9 %.
- Tới chỗ thả được bom: ray sớm hơn 11 ms (giữa), nhưng p90 chậm 104 ms, 15 % chậm hơn > 60 ms. Khi đã đứng sẵn trên ray: 11 % (ngoài ray 19 %).
- Đi nối, 277 thời điểm: theo ô kịp 239, theo ray kịp 232. **Mất khoảng 3 % lượt nối nếu chỉ thay đường**, nên giờ tới của ray phải được dùng ngay từ lúc nhận hẹn nối (B6).
- Số lần rẽ mỗi chuyến: giữa 1, p90 3.

**CPU** (Python thuần, chạy ở `nice`, nên hơi bi quan) [ĐO cùng lệnh]:

| Lần tính | giữa | p90 | p99 |
|---|---|---|---|
| Ray, dừng khi tới đích | 0,55 ms | 1,5 | 3,2 |
| Ray, cả bản đồ | 4,0 ms | 4,6 | 5,1 |
| `San.tim2` hiện nay | 1,1 ms | 1,5 | 2,1 |

Tính lại nhiều nhất khoảng 11 lần / s (8 giao điểm + 3 lần bàn đổi) → trung bình thêm ~0,07 ms mỗi nhịp (phát lại có ~87 nhịp / s) [SUY]. Bản đồ cả sân chỉ cho chọn hẹn nối, tối đa 10 lần / s, đặt vào nhịp nhẹ. Nhịp nào quá 2 ms thì cắt sang nhịp sau, giữ tuyến cũ. Vẫn giữ `San.tim2` để chấm điểm đích.

## B4. Giữ đích (lỗi gốc thứ hai)
**Số** [ĐO phát lại lô 27, 375 s, `ray_dich_nhay`, `ray_su_kien`, `ray_vi_dich`]:
- Đích đổi 9,2 lần / s; chưa tới đã đổi 7,1; nhảy xa hơn 1 ô 5,7; quay lại đích vừa bỏ trong 0,3 s: 1,9. Một đích giữ được giữa 0,055 s.
- 84 % lần đổi khi chưa tới: trong 30 ms trước đó không có bom mới, bom mất hay lưới đổi.
- Đổi nhiều nhất: múa → múa 766, chờ → chờ 618, múa ↔ chờ 1.064.

**Chỗ đang chọn lại mỗi nhịp** [MÃ]:
- `nao/viec.py:194` gọi `_chon` ở mọi nhịp đủ. `nao_pro/nao_pro.py:814–851`: xếp điểm, lấy điểm cao nhất; dòng 866 ghi đè `self.dang`.
- Thứ duy nhất giữ đích là điểm cộng `giu_dich`, chỉ khi cùng việc VÀ cùng ô: `nao/viec.py:111, 120, 131`, `nao_pro.py:677, 689, 706`. Đổi múa ↔ chờ thì mất điểm cộng này.
- Điểm phụ thuộc giờ tới, vị trí địch và chỗ đang đứng nên dao động từng nhịp.
- Sau khi chọn còn bốn chỗ thay đích: `_thu_loi` (857), `_rut_chac` (859), `_chon_tru` (864), `_noi_tiep` (1929).

**Luật mới.** Khoá = (việc, ô đích, điểm trên ray, tuyến, giờ nhận). Còn khoá thì `_chon` chỉ kiểm ứng viên đó còn hợp lệ, không so điểm. Các sự kiện được đổi (danh sách đóng, mỗi lần đổi ghi `pro_doi_dich` kèm mã):

| Mã | Sự kiện | Đổi lúc nào |
|---|---|---|
| xong | đã tới / đã thả / đã nhặt | ngay |
| hong | đích có bom, món mất, gốc mất, hẹn nối bị huỷ | giao điểm kế |
| nguy | tuyến hoặc chỗ thoát hết an toàn, và tính lại tới cùng đích không được | ngay, được quay đầu |
| chan | bom mới làm mất cạnh trên tuyến, và tuyến khác tới cùng đích trễ hạn | ngay |
| noi | tới giờ phải rời đi để kịp ô nối | ngay |
| cham | máy bị nhốt, chạm kịp (điều kiện `cham` cũ) | ngay |
| mon | món cần hiện cách tuyến ≤ 2 ô, không làm trễ hẹn | giao điểm kế |
| dich | địch rời vùng quả gốc sẽ phủ | theo câu 2 |
| day | bị đẩy, trượt, lệch tuyến > 6 px mà không sửa được | ngay |
| lau | giữ quá 1,5 s mà không gần thêm [SUY] | giao điểm kế |

"Điểm ô khác cao hơn" KHÔNG phải sự kiện. Bốn chỗ thay đích ở trên chỉ được chạy khi có mã `nguy` / `chan`.

## B5. Giữ tuyến
Tính lại tuyến (đích giữ nguyên) chỉ khi: (a) đổi đích theo B4; (b) lịch tia của các ô trên tuyến đổi quá 20 ms, hoặc có thêm đợt; (c) tuyến mất một cạnh; (d) trễ kế hoạch quá 40 ms; (e) lệch tuyến > 6 px; (f) tốc đổi (Sâm, Keo, Superman).
- (b), (c) mà tuyến cũ kiểm lại vẫn an toàn và kịp giờ: **giữ tuyến cũ**.
- Tuyến mới ngang giá thì giữ tuyến cũ. Mức 20 / 40 ms và 6 px là [SUY], chỉnh ở gói 1. Lịch tia rung bao nhiêu ms giữa hai nhịp: chưa đo.
- Mỗi nhịp chỉ kiểm: tuyến còn an toàn không, và phím cho 30–60 ms tới.

## B6. Lái
- Mỗi lúc chạy một trục. Trên đoạn thẳng giữ nguyên một phím.
- **Rẽ:** ở nhịp mà quãng còn lại tới đường mới gần nhất với mức bù (đường ngang 1,5 px, đường dọc 2,7 px) thì bấm phím mới rồi nhả phím cũ. Tốc khác 10 thì bù theo giây: 4,5 ms và 8 ms [SUY quy đổi].
- **Sửa lệch** = nhích đúng một nhịp phím vuông góc, chỉ khi: (1) đường ngang lệch > 1,5 px về phía hàng sắp cháy trong lúc mình còn ở đoạn đó; (2) đường dọc sai bên theo luật B2; (3) sắp thả bom mà `bom_chac` chưa đạt. Không sửa vì "chưa đúng số".
- Sau một lần nhích, đợi thấy vị trí mới (≥ 2 nhịp) rồi mới xét lần hai. Không đảo phím ngược chiều trong cùng đoạn.
- Luôn giữ ≥ 1 phím (CHOT 5). Chờ trên đường = nhích dọc giữa hai điểm an toàn, biên độ ≥ 12 px để không rung, tổng ≤ 0,3 s.
- Nhịp đọc > 30 ms hoặc tốc vừa đổi 0,3 s: chạy tiếp đoạn thẳng, hoãn rẽ nếu tuyến còn an toàn.

## B7. Các việc khác nối vào ray
**Ô thả → điểm trên ray** (ô bom = ô chứa (x, y + 4); chừa 2 px, `nua_o.bom_roi_diem`):

| Đang ở | Bom rơi vào | Nhích |
|---|---|---|
| đường ngang, cạnh dưới của ô | ô trên đường | 0 px; thả được từ lúc qua ranh cột 5 px |
| đường dọc | cột của bên đang đứng | 0 px nếu đúng bên; đổi bên 6 px |
| đường dọc, chạy lên / chạy xuống qua giao điểm | hàng mới | ngay tại giao điểm / sau giao điểm ~10 px |
| đường ngang, muốn hàng dưới | – | không làm (B2), chọn cạnh khác của ô đó |

`duyet_dat` đòi hộp ±15 px [MÃ thong_so_pro `bien_space` 5] nên ray phải đi nhánh `tren_duong` + `bom_chac` (cua_pro.py:163); đường thoát sau khi thả hỏi mạng ray, không hỏi `San`.

**Thoát khỏi bom vừa thả:** thả ở cột trái, chạy dọc đường tới khi thân đè hàng đó không quá 6 px, sang đường phải: còn 195–316 px² → khoảng 25 px, 75 ms [SUY]. Đây là lý do ray giúp nối sát hơn; trận thật chưa đo.

| Việc (% giờ pha đánh lô 27, phát lại) | Nay ai lái [MÃ nao_pro.py] | Thiết kế mới |
|---|---|---|
| múa / thả gốc `mua` 48,1; đòn lẻ `don` 1,8 | di_khe | **ray**, đích = điểm thả |
| chờ `cho` 29,8 | di_khe, lắc | **bỏ như một việc đứng**: còn 3 nghĩa, đều đi ray: né (tới nút sạch), chờ giờ nối, vòng quanh (dưới) |
| nối `noi` 10,8 | di_khe + 1219–1232, `_lac_khe`, `_thang_noi`, `_lech_*` | **ray** cả tới ô nối, thả và thoát; hẹn nối lấy giờ tới của ray (`vong_noi._toi`, dòng 49 và 181) |
| nhặt `nhat` 2,8 | về giữa ô | **ray**: cạnh dưới ô món (lệch dọc 8–16 px nhặt 76 / 77) hoặc cạnh bên (lệch 14–20 px nhặt 26 / 28) [ĐO `ray_do_nhat`]; hụt thì mới vào giữa ô |
| chạm `cham` 2,6 | 1201–1207 | ray tới cạnh sát máy nhốt, đoạn cuối `toi_diem` như cũ (được rời) |
| Đinh, Đinh lướt | 1208, `_nhip_luot` 260 | ray tới ô Đinh, trong ô giữ bài cũ (được rời) |
| Bóng điều khiển | `_nhip_mon_lech` 291 | ray: đặt, chạy 1 ô, đổi bên, kích (≥ 120 ms sau khi đặt). Gói 5 |
| Phi tiêu `nem` | 1217 | ray tới đoạn cùng hàng / cột, giữ hướng ≥ 50 ms như cũ. Gói 5 |
| khoan, đẩy thùng, `ra_kip`, Lò xo | 1209–1216 | giữ cách cũ (cần giữa ô hoặc game tự lái); xong thì lên ray |
| farm 2,8 (còn ≤ 14 thùng) | di_khe | ray; farm > 14 thùng giữ y cũ |
| cứu nguy 0,1 | `_cuu_nguy` | thử mạng ray trước, bí thật mới dùng cách cũ |
| khiên | – | không đổi đường; tuyến qua tia bằng khiên giữ luật cũ |

Một nơi ra phím duy nhất: các chỗ đang chen phím sau khi đã quyết (`nao/viec.py:210` vòng thử phím khác, `_go_ranh`, `_giu_sau_ranh`, `giu_mat`, `ck.nhip` dòng 1298) phải báo mã lý do, và khi có tuyến thì chỉ được chọn phím nằm trên ray.

**Lúc chưa có gì để nối** (người dùng 23/12):
- Trạng thái thường = luôn có gốc để nối. Lô 27 chỉ 49 % thời điểm có hẹn nối [ĐO `ray_vi_dich`]. Số gốc giữ cùng lúc theo câu 3; các gốc lệch giờ như `mua` hiện có.
- Còn > 0,3 s tới giờ nối: tìm tuyến tới đúng giờ (thêm vòng 160 px ≈ 0,48 s hoặc 320 px ≈ 0,96 s, hoặc nhánh dài hơn), không tới sớm rồi đợi.
- Không có hẹn: vòng kín trên ray quanh ô vừa nối hoặc gốc gần nhất, cỡ theo câu 4, chọn vòng có mọi nút an toàn lúc đi qua. Việc mới xuất hiện (mã `noi`, `cham`, `mon`, hoặc có chỗ thả gốc) thì rời vòng ở giao điểm kế.
- Thước: % thời gian có hẹn nối, và giây ở trong cùng một ô > 0,3 s (nền: chưa đo).

## B8. Bỏ gì khi bật công tắc mới
Công tắc `nua_o.ray` (tắt = y hệt nền). Bật thì ở pha đánh KHÔNG gọi:
- `di_khe.py`: cả file (`huong`, `_can`, `_can_goc`, `_du`, `_sua_mong`, `_duyet_keo`, `_duoi_chay`, `LAC`).
- `nao_pro.py`: `_huong_nc`, `_huong_diem`, `_diem_chot_huong`, `_doi_duong`, `_thang_noi`, `_lac_khe`, `_tra_ban`, `_tra_vong`, `_gio_hop`, `_hen_lai`, nhóm chỗ trú `_tim_tru` … `_huong_tru`.
- `duong_nc.py`: `duong_co_khe`, `keo_px`, `bang_px`, `quang_duong` và phần chọn làn. `chon_huong`, `huong_dung` cũng không gọi.
Giữ dùng: `nua_o.chong`, `bom_roi*`, `CuaPro.bom_chac`, `di_dung.truot` / `diem_truot`. Code cũ để nguyên cho pha farm và lúc tắt; xoá sau khi ray đã chạy ổn vài lô.

## B9. Đặt code
- MỚI `nao_pro/ray.py`: `Mang(san, cho)`; `tim(x, y, giu, dich, han)` → tuyến; `ban_do(x, y)` → giờ tới mọi nút; `kiem(tuyen, now)`; `vong(o, giay)`. Bản mẫu chạy được: `ray_thu_ray.py`.
- MỚI `nao_pro/lai_ray.py`: tuyến + vị trí + phím đang giữ → phím. Không biết việc gì đang làm.
- `nao_pro/nao_pro.py`: khoá đích ở đầu `_chon`; `_huong0` gọi ray khi bật. `cua_pro.py`: `duyet_ray` thay `duyet_di` cho phím của ray (chồng < 316 theo giờ + còn tuyến tới nút sạch), không nới ngưỡng game. Không sửa `nao/`, `mon/`.

## B10. Đo
| Dòng người dùng chốt | Con số | Nền lô 27 | Đích | Script |
|---|---|---|---|---|
| Không rời đường vô lý | lần rời ngoài 3 lý do | 149 lần / 371 s (~24 / phút) | ≤ 2 / phút [đoán]; giao điểm thiếu ô đếm riêng | `lydo_bac.py`; thước mới ở `cham/` |
| Chạy một mạch | đổi hướng mỗi giây | 18,4 | ≤ 6 [đoán; hình đoạn 2: 11 lần / 2,4 s = 4,6] | `doan.py` |
| Chạy một mạch | đoạn thẳng mức giữa | 8,6 px | ≥ 40 px = 1 ô [đoán] | `doan.py` |
| Đi nửa ô | % dòng 0 | 51,4 % | ≥ 75 % (người dùng đã đặt); đoán 80–85 % | `cham/do_buoc2.py` |
| Giữ đích | đổi đích khi chưa tới, mỗi giây | 7,1 | ≤ 1 [đoán] | `ray_dich_nhay.py` |
| Ngang = dọc | % trên đường lúc đi dọc · ngang | 49,2 · 38,2 % | chênh ≤ 5 điểm [đoán] | `do_buoc2.py` |
| Luôn đang nối | % thời điểm có hẹn nối | 49 % | ≥ 70 % [đoán], gói 4 | `ray_vi_dich.py` |
| Không dính | dính / hết đường | 0 / 1 | 0 / 0 | `do_buoc2`, `bang_diem` |
| Nối không tụt | gốc nối; quả cuối ≤ 0,35 s | 22,6 %; 42 % | không thấp hơn nền | `bang_diem` |
| Từng món | Đinh; Bóng điều khiển; Phi tiêu (dùng·trúng·khiên·hụt) | 9·9·0·0; 9·0·3·6; 0 | không tụt | `bang_diem` |
| CPU | nhịp não p50 / p99 | đo lại ở gói 0 | ≤ +0,5 / +2 ms; máy ≤ 50 % | phát lại |

Nền chạy lại 23/12: `do_buoc2.py --cu 040054 040409 040723 041037 --moi 095952 100307 100621`, `doan.py`; gốc nối, từng món, 149 lần: NOI_TIEP.md. Thước "rời đường" phải nhận cả đường kẻ nhìn từ hai ô (nhích sang bên kia không phải là rời).

## B11. Chặng (mỗi gói một công tắc, lọc bàn giả, bàn với người dùng rồi mới qua gói sau)
| Gói | Làm gì | Lọc bằng | Rủi ro lớn nhất |
|---|---|---|---|
| 0 | Ba số thước mới + "đổi đích / s" vào `cham/` (Claude chính) | lô 26, 27 | đếm nhầm lúc cắt ngang giao điểm |
| 1 | `ray.py` + `lai_ray.py` chạy ngoài não: trên sân thật lô 27, đích cho sẵn, có mô phỏng trôi. **Ra video cho người dùng XEM** cạnh vệt thật | ca tay: một bên cháy, hai bên cháy, tia cắt ngang, giao điểm thiếu ô, bom hiện trước mặt; không lần nào ≥ 316 px² | mô phỏng trôi quá đẹp so với game |
| 2 | Khoá đích + ray cho múa, né, nhặt, đòn lẻ, farm ít thùng; `duyet_ray`. Nối vẫn cách cũ | `kiem_nhanh` (Claude chính), dính 0; tắt = y hệt | **dính** (cửa mới); đích giữ quá lì |
| 3 | Nối trên ray: hẹn theo giờ ray, thả trên đường, thoát 1 ô | gốc nối ở bàn giả không thấp hơn nền | trễ giờ nối (B3: −3 %) |
| 4 | Thay "chờ" bằng vòng quanh + tới đúng giờ; giữ 2–3 gốc | % có hẹn nối, giây ở một chỗ | hết bom lúc cần nối |
| 5 | Bóng điều khiển, Phi tiêu, đường tới chạm / Đinh | bảng từng món | món tụt |
Lô thật đầu tiên sau gói 2, chỉ bản mới. Khoá đích và ray có công tắc con riêng để biết cái nào gây ra gì.

## B12. Chạy lại số đo; điều chưa chắc
`PY=~/SacNuocAutoClick/.venv/bin/python`. Script `ray_*` đọc / ghi `.pkl` cạnh nó; dữ liệu tạm đang ở scratchpad `ray_tk/`. Thứ tự: `ray_doc_vet.py TRẬN…` (vết, phím) → `ray_do_mang`, `ray_do_troi`, `ray_do_nhat`, `ray_ra_bom`; `ray_dump_san.py CÂY_76d4c56 TRẬN s_TRẬN.pkl` qua `do_dac/nang.sh` → `ray_thu_ray`, `ray_soi_ca`, `ray_su_kien`, `ray_dich_nhay`, `ray_vi_dich`.
Bản chép trong `do_dac/` đã chạy thử lại với trận 100621, trừ `ray_dump_san` và `ray_soi_ca` (chỉ chạy bản gốc ở scratchpad). Xoá `.pkl` sau khi dùng.

Chưa chắc:
- Rẽ ngay sau khi thả bom trên đường: chưa đo. Đuôi lệch lúc chạy thẳng: chưa rõ gốc.
- Số lần đổi đích lấy từ phát lại, có thể khác lúc chơi thật một ít.
- Nhặt ở lệch 18–20 px: 7 / 9, mẫu nhỏ.
- Bản tìm đường thử chưa có luật chọn bên và chưa nhớ hướng vào nút; số CPU sẽ tăng, chưa biết bao nhiêu.
