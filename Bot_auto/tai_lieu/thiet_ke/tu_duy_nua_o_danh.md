# Tư duy lại nửa ô · VIỆC B: ĐÁNH TỪ NỬA Ô (22/12/2026 tối, agent Opus, chỉ đọc + đề xuất, chưa code)

Ô ghi theo lối của người dùng: H1–H13 trên xuống, C1–C15 trái sang phải. Nhãn: [ĐO] rút từ bản ghi, [CODE] đọc trong code, [SUY] suy luận chưa kiểm.
Bản ghi: lô 24 (152551, 152905, 153220), lô 21 (085249, 085603, 085916), và "63 trận" = mọi trận pro từ 10:00 ngày 21/12 còn đọc được.
Script: `/private/tmp/claude-501/s/072625228524/scratchpad/viec_b/` (`m1`–`m12`).

## 1. Tóm tắt
1. **Game cho đánh từ nửa ô; chính não tự kéo thân về giữa ô để bấm.** Quả bấm lúc thân vắt hai cột rơi đúng ô 121/123, lúc đứng góc 27/27 [ĐO 63 trận].
2. **Đứng góc (lệch 17 ngang, 8–12 xuống) thì quãng thoát khỏi tia quả của chính mình chỉ còn khoảng 1/3:** ~12 px (0,04 s) so với ~37 px (0,13 s) từ giữa ô, ở tốc 9 [tính bằng thước].
3. **Vòng 2 quả đứt chủ yếu vì cửa an toàn chỉ biết trốn vào GIỮA một ô sạch.** Lô 24 có 25 vòng đứt sau quả 1 mà còn giờ bấm quả 2.
   Trốn vào giữa ô sạch: 3/25 còn dư ≥ 0,20 s. Trốn vào điểm nửa ô: 17/25 [ĐO, phát lại].
4. **Đề xuất 5 luật**, gốc là: *một cách trốn duy nhất (điểm mà thân không dính), dùng chung cho né, nối và món; bấm khi đi ngang qua góc, không về giữa ô, không dừng.*
5. **Bóng điều khiển và Phi tiêu: nửa ô an toàn hơn, nhưng CHƯA chứng minh được là trúng nhiều hơn khi đánh máy** (mục 2.4, 2.5).
6. **% đi nửa ô:** quanh các lần thả gốc / nối / dùng món, thân rời nửa ô chiếm 28 % thời gian pha đánh. Luật mới còn khoảng 6–7 %.
   Riêng phần đánh thì trần là 28,6 → ~50 %. **Chưa tới 75 %**: 43 % còn lại không dính tới đánh, thuộc việc A.

## 2. Hiện não nghĩ thế nào, sai ở đâu

### 2.1 Giới hạn thật của game và giới hạn code tự đặt
| Việc | Game cho (thật) | Code đang đòi (tự đặt) | Nhận xét |
|---|---|---|---|
| Bom rơi ô nào | ngang ±20 px, xuống < 16, lên < 24; chốt trong 0–0,03 s sau lúc bấm [ĐO, SO_DO L] | ≤ 15 px mỗi chiều; chỉ được hơn khi cờ "đang trên đường nửa ô" bật | Lúc canh nối cờ này luôn tắt, nên đường cột 17 px bị bác [CODE] |
| Quả cuối vòng nối | hiện trước ≥ 0,20 s, tức bấm khi gốc còn ≥ 0,29 s [ĐO, SO_DO L] | đường tới ô sạch phải còn dư, sau khi đã trừ biên ~0,2 s | Biên giữ. Cái sai là "ô sạch" |
| Bóng điều khiển, lúc đặt | như bom: 184/184 đúng ô, kể cả 29 lần lệch ≥ 12 px [ĐO] | ≤ 15 px | Nới được tới 18 px |
| Bóng điều khiển, lúc kích | ≥ 0,12 s sau khi đặt (sớm hơn thì 13/38 lần phải bấm lại) | như game | Giữ |
| Đinh lướt | lúc nổ (0,04–0,13 s sau Space) thân phải ra ngoài; cửa sổ bấm chỉ rộng ~6 px [ĐO + tính] | lệch ngang ≤ 9 lúc bấm Đinh, xuống 11,6–15,5 | **Hẹp thật**, giữ nguyên |
| Đinh kiểu khiên | chỉ cần bom vào đúng ô Đinh | ≤ 8 px lúc mở, ≤ 12 px lúc bấm | Code đặt. Nới ít lợi (0,2 % thời gian) |
| Phi tiêu ném ngang | lệch dọc < 8 px trúng 86/93; 8–<10 px 6/9; ≥ 10 px chưa có mẫu [ĐO, SO_DO L] | lệch > 12 px thì không ném | **Chưa biết** giới hạn thật ở 10–14 px |
| Phi tiêu ném dọc | 1 cú lệch 19,8 px, trúng [ĐO, n = 1] | 19,0–19,85 px | Mẫu quá ít |

Đề bài ghi "Đinh ≤ 12, kíp ≤ 15": cả hai số đó là do code đặt. Riêng Đinh **lướt** thì hẹp thật.

### 2.2 Vì sao chỉ 2/49 quả cuối bấm trên đường nửa ô
- **Code cố ý kéo về.** Đã vào ô nối, hoặc sắp tới giờ bấm, là não bỏ đường nửa ô để "về đúng tư thế cũ" (gần giữa ô, nghiêng 9 px về phía lối ra) [CODE].
- **Lại hay đứng nửa TRÊN của ô: 19/49** [ĐO]. Đó là phía tệ nhất: từ lệch lên 10 px phải đi 47 px mới thoát, từ góc dưới chỉ 12 px.
- Tính cả lúc chạy cắt ngang thì có 6/49 quả bấm khi lệch đủ (5 đường hàng, 1 đường cột). Số 2/49 của đề bài dùng thước chặt hơn, không chọi nhau.
- **Thả gốc thì bấm từ đường nửa ô được:** lô 24 có 50/218 gốc bấm lúc vắt cột hoặc ở góc. Vậy không phải game cản.
- "Thả lệch" (đòn góc đã có sẵn) gần như không chạy: lô 24 vào 4 lần, xong 0. 318/373 lần xét dừng vì vòng chết trước khi tới quả cuối [ĐO].

### 2.3 Vì sao vòng 2 quả đứt: trốn theo Ô chứ không theo ĐIỂM
Giờ cần để thoát sau quả cuối, tính từ đúng chỗ thân lúc bấm [ĐO 1.056 quả cuối, tia thật của trận]:

| Trốn kiểu | Giữa | Cộng biên 0,2 s | So với mốc game 0,29 s |
|---|---|---|---|
| Vào giữa ô sạch (gần cách đang dùng) | 0,19 s | 0,39 s | trễ hơn 0,10 s: quả cuối phải bấm sớm, hoặc bỏ |
| Ra điểm nửa ô, từ chỗ đang đứng | 0,12 s | 0,32 s | hơi trễ |
| Ra điểm nửa ô, bấm sẵn ở góc | 0,04 s | 0,24 s | **kịp, còn thừa** |

Ví dụ (lô 24):
- 153220 giây 177,98: quả 2 định ở H4C13, gốc còn 0,33 s, não báo "không có ô trú". Có điểm nửa ô với dư 0,26 s; giữa ô sạch chỉ dư 0,16 s.
- 152551 giây 139,54: quả 2 ở H12C10, rút, rồi hết đường. Điểm nửa ô dư 0,29 s; giữa ô 0,21 s.

Cả 63 trận: 449 vòng đứt mà còn giờ, dư ≥ 0,20 s là **340 (điểm nửa ô) so với 85 (giữa ô)**.
Giới hạn: phát lại biết trước tia thật và máy không phản ứng thêm, nên 17/25 là trần, không phải số vòng sẽ cứu được.

**Đã thử một lần và hỏng, phải nhớ:** cho cửa thả biết chỗ trú nửa ô thì vòng xong tụt 6 → 2 (soi 1 điểm #9). Lý do: não đợi tới khi "dư chỉ còn 0,075 s" mới bấm quả cuối. Dư tăng thì nó đợi lâu hơn, rồi rút.
Vậy phải đổi **luôn cả cách chờ** (luật 3), không chỉ thêm chỗ trú.

### 2.4 Bóng điều khiển
- Luật người dùng chốt ("đặt → bước sang ô kề ở nửa ô → nổ ngay") **đã viết thành code nhưng đang TẮT** (`kip_lech`) từ lô 12–13, vì mới có 2 cú và có ca dựng bỏ lọt máy thả bom. Bản đó còn bắt thân đứng yên.
- Hiện: từ đặt tới kích giữa 0,20 s (lô 24), 0,18 s (63 trận). Não kích gần như ngay khi thân vừa ra khỏi tia, nên chậm là do **chỗ đặt**, không phải do chờ. Đặt ở góc thì chạm sàn 0,12 s.
- Cơ hội (tính bằng bảng "máy còn kẹt" có sẵn, mỗi 0,1 s một lần hỏi): số lúc đáng đặt tăng 11,1 → 14,5 % ở lô 24, nhưng **không tăng ở lô 21** (11,2 → 11,2 %). Đếm theo dịp: 65 → 73 và 65 → 65.
- **Kích nhanh hơn chưa thấy trúng nhiều hơn** [ĐO 110 cú]: ≤ 0,15 s trúng 8/35; 0,15–0,20 s 13/36; 0,20–0,25 s 4/19; > 0,25 s 7/20. Đừng hứa Bóng điều khiển sẽ trúng hơn khi đánh máy.

### 2.5 Phi tiêu
- Có quả của mình thẳng hàng để ném: 17 % thời gian (lô 24). Trong đó đứng nửa ô mà không dính: **591/662 lúc**; đứng giữa ô: 0/662 [ĐO bằng thước].
- Nhưng lúc ném mà đáng (xác suất ≥ 60 %) thì **0/662 ở lô 24, 1/729 ở lô 21**. Nửa ô gỡ phần an toàn, không gỡ phần thiếu mục tiêu. Phải chờ "kéo 2–3 quả rồi ném" như người dùng đã chốt.

### 2.6 Chấm địch theo Ô thì đếm sai người đứng nửa ô
- Máy cũng ở thế nửa ô 31 % thời gian (vắt cột 16, vắt hàng 12, góc 3) [ĐO].
- Lúc bom mình vừa nổ, trong 177 máy đủ diện tích để dính, **73 (41 %) có ô đứng KHÔNG có tia**. Ngược lại, 39/143 máy có ô đứng nằm trong tia lại chưa đủ dính, vì đang vắt.
- Phần chọn vòng nối đang chấm theo ô, nên mù cả hai kiểu [CODE]. Phần tính trúng của món đã dùng diện tích thân.

## 3. Nên nghĩ thế nào: 5 luật

**Luật 1. Thế đánh gốc là GÓC, bấm lúc đi NGANG QUA, không dừng.**
Lệch 17–19 px sang bên, xuống khoảng 0–12 px. Ví dụ đứng ở H5C7, dựa về phía C8 và H6: bấm thì bom rơi H5C7, đi thêm ~12 px là ngoài cả hai tia.
Đang chạy xuống trên khe C7|C8 thì bấm khi lệch xuống không quá ~5 px (bom chốt ô chậm tới 0,03 s, thân đi thêm ~9 px), rồi chạy tiếp. Không bấm lúc đang dạt ra phía C8.
Đi dọc đường mà chưa bấm thì giữ lệch xuống ~8,5 px: ở đó không tia ĐƠN nào trúng. Xuống tới 12 px thì tia ngang của hàng DƯỚI đã trúng (352 px²), nên 12 px chỉ dùng lúc thoát, khi biết hàng dưới sạch.
Không cần giữ góc, nên việc "dải lắc chỉ ~5 px" không còn là vấn đề.

**Luật 2. "Trốn được" = có ĐIỂM thân không dính, kịp tới; không phải "có ô sạch".**
Một phép hỏi dùng chung cho né, thả gốc, nối, Bóng điều khiển, Phi tiêu. Điểm trốn phải: qua thước 256 / 316, sạch tới khi tia tắt hẳn, sau đó còn đường đi tiếp, và máy gần thả thêm 1 quả vẫn sống.
Ví dụ vừa thả H4C13: khe H4|H5 lệch sang C14 đứng được dù H4 có tia, miễn H5 và C14 sạch.

**Luật 3. Quả cuối bấm theo ĐỒNG HỒ, không theo "dư còn bao nhiêu".**
Có chỗ trốn (luật 2) thì bấm khi gốc còn ~0,30–0,33 s (hiện lúc còn ~0,21–0,24 s). Dư chỉ để trả lời được hay không, không để kéo dài giờ chờ. Đang chờ mà chỗ trốn sắp mất thì bấm ngay nếu còn trốn kịp, không thì rút.

**Luật 4. Vòng 2 quả = chạy thẳng một đường nửa ô, bấm hai lần.**
Khe C7|C8 chạy xuống: bấm ở H5C7, 40 px sau (0,14 s, đủ nhịp nghỉ 0,12 s) bấm ở H6C7, chạy tiếp xuống H7. Hai quả thắp C7, H5, H6; mình ở phía C8.
Ô nối nào không có góc (kẹt tường / thùng) thì mới về giữa ô như cũ.

**Luật 5. Đánh người đứng nửa ô: chọn tia CẮT NGANG chỗ họ dựa, hoặc hai làn kề.**

| Địch đang | Một tia nào là đủ | Tia nào vô ích một mình |
|---|---|---|
| vắt hai CỘT (khe C7\|C8, H5) | tia ngang H5 | tia dọc C7 hoặc C8 |
| vắt hai HÀNG (khe H5\|H6, C7) | tia dọc C7 | tia ngang H5 hoặc H6 |
| GÓC (lệch 17 ; 8,5) | không tia đơn nào | cần H5 + H6, hoặc C7 + C8, hoặc một ngang + một dọc |

Nên hai quả kéo ra phải **kề nhau** hoặc **vuông góc**, đừng xếp để thắp lại đúng một làn. Lời người dùng "địch phải chiếm 2 ô mới dame được" đúng hẳn cho thế GÓC; vắt một chiều thì tia cắt ngang vẫn trúng.
Chấm bằng diện tích thân, không bằng ô.

### Từng món theo các luật trên
| Món | Bấm ở đâu | Sau đó | Mình dính? | Rời nửa ô |
|---|---|---|---|---|
| Nối, gốc | góc, đang chạy | chạy tiếp ~12 px, tới điểm trốn | không, nếu ô chéo và ô dưới sạch | 0 s; ô không có góc ~0,5 s |
| Bóng điều khiển | đặt ở góc | sang ô kề, vẫn lệch xuống ≥ 12 px (8,5 là thiếu biên); đủ 0,12 s là nổ, không dừng | không | 0 s |
| Phi tiêu ngang | đường hàng; lệch xuống 10–12 | giữ hướng 0,05 s rồi đi dọc đường | không, nếu hàng dưới sạch | 0 s |
| Phi tiêu dọc | khe cột, lệch 19–20 | như trên | biên chỉ ~1 px | 0 s; ưu tiên thấp |
| Đinh lướt | như đang có: vào từ đường hàng | lướt ngang rồi xuống ô chéo | 71 cú đã bấm đúng thế này | ~0,3 s (lùi về lệch ngang ≤ 9) |
| Đinh khiên | giữa ô (khiên che) | đứng tới hết tia | khiên đỡ | ~0,15 s |

## 4. Bỏ được gì, giữ gì
**Bỏ (thay bằng luật 1–3):** đòn "thả lệch" riêng (bắt đứng yên trong ô 8 × 3,5 px); "về đúng tư thế cũ" khi sắp nối; chỗ chờ nghiêng 9 px; chờ tới khi dư ≤ 0,075 s; kéo thân về giữa ô để được kích Bóng điều khiển; kiểu kích lệch phải đứng yên; hai danh sách chỗ trú (né có nửa ô, thả thì không).

**Giữ (an toàn, vật lý):** thước 256 / 316; tia chết tới khi tắt hẳn; hai làn kề cùng cháy là dính; biên giờ nổ ~0,2 s; kiểm máy thả bom chặn lối; 0,12 s mới kích; giữ hướng 0,05 s sau ném; cửa sổ Đinh lướt; cấm ném vào bom địch; không có khiên mà không có điểm trốn thì không thả.

## 5. Nửa ô được bao nhiêu % (mẫu 381 s, lô 24) [ĐO]
| Lúc rời nửa ô | Hiện | Theo luật mới (ước) |
|---|---|---|
| Quanh thả gốc (0,3 s trước → 0,3 s sau) | 20,7 % | ~4,5 % (ô không có góc) |
| Quanh quả nối (0,35 s trước → 0,3 s sau) | 6,7 % | ~1,5 % |
| Quanh ba món | 0,7 % | ~0,4 % |
| **Cộng phần đánh** | **~28 %** | **~6–7 %** |
| Không dính tới đánh | 43,4 % | việc A |

- Góc dùng được ở 80 % thời gian (lô 21: 84 %); có đường cột ít nhất một bên ở 98 %.
- Trần của phần đánh: 28,6 + ~22 = **~50 %**. Muốn > 75 % thì việc A phải lấy thêm ~25 điểm trong 43 %.
- Đây là trần: "quanh lúc thả" không có nghĩa là "vì thả". Riêng quanh thả gốc có phần do cách đi, trùng với việc A. **Đừng cộng thẳng hai bản.**

## 6. Rủi ro và cách kiểm rẻ nhất
| Rủi ro | Kiểm |
|---|---|
| Lặp lại lần tụt 6 → 2 (dư tăng, chờ lâu, rồi rút) | Luật 2 và 3 phải bật CÙNG NHAU. Phát lại 012959: giây 58,8 / 65,6 / 71,7 phải bấm, không được đợi rồi rút |
| Trốn vào điểm hẹp rồi máy thả thêm bom | Giữ kịch bản máy thả; chạy cảnh 060749 giây 152 và 060434 (hai ca từng dính / hết đường), cộng ba ca hết đường của lô 24 |
| Bấm lúc chạy, bom rơi ô kế | 11 quả bấm trên đường hàng rơi sai ô; phần lớn đang chạy XUỐNG. Thước đoán ô bom đã tính quãng 0,03 s: chỉ bấm khi nó báo chắc |
| Bóng điều khiển kích sớm hơn mà không trúng hơn | Chấm bằng "không dính + không rời đường", không hứa số trúng |
| Lệch 10–14 px ném Phi tiêu trượt hàng | Chưa có mẫu. Đo trong lô thường, không mở buổi đo riêng (người dùng đã chốt không sa vào đo) |

Thứ tự kiểm: bàn tay → phát lại lô 21 + 24 (vòng xong, giờ hiện quả cuối) → cảnh → 1 lô xen kẽ với bản nền trên máy này.

## 7. Thứ tự làm
1. **Luật 2 + 3 cho quả nối** (gốc của vòng đứt; lợi rõ nhất). Đo: vòng xong, quả cuối ≤ 0,35 s, hết đường.
2. **Luật 1 + 4:** bỏ kéo về giữa ô, bấm khi qua góc, cho gốc và nối. Đo: quả bấm trên đường, bom đúng ô, % nửa ô.
3. **Luật 5:** chấm vòng bằng diện tích thân. Làm riêng được, không đụng đường đi.
4. **Bóng điều khiển** theo luật 1–2, thay `kip_lech` cũ.
5. Phi tiêu: chờ xong "kéo 2–3 quả". Đinh: không đổi.

## 8. Câu hỏi cho người dùng
1. **Ô nối đẹp nhất về địch nhưng không đứng góc được (kẹt tường / thùng), ô bên phủ địch kém hơn chút nhưng có góc. Chọn ô nào?**
   (a) Ô có góc, trừ khi ô kia phủ thêm hẳn một địch — **khuyên**. (b) Luôn ô phủ địch tốt nhất, về giữa ô mà bấm. (c) Chỉ nối ở ô có góc.
2. **Gặp người đứng góc giỏi, 2 quả nên xếp kiểu nào trước?**
   (a) Hai quả kề nhau, thắp hai làn liền — **khuyên** (hợp với chạy thẳng bấm hai lần). (b) Một ngang một dọc, cắt chéo chỗ họ. (c) Đan xen cho khó đoán.
3. **Đinh khi không có lối lướt:** hiện bật khiên rồi đứng giữa ô ăn tia (lô 24: 6/9 cú; 63 trận: 113/184).
   (a) Chỉ dùng khi tính ra hạ được mạng, còn lại để dành khiên — **khuyên**. (b) Giữ như hiện tại. (c) Bỏ hẳn, chỉ Đinh lướt.

Chỗ các điều đã chốt hơi chọi nhau: mục 5 "luôn giữ ≥ 1 phím hướng", còn kiểu ném / kích lệch trong code lại bắt đứng yên. Bản này theo mục 5.

## 9. Chỗ code phải đổi
| Luật | Chỗ | Hiện |
|---|---|---|
| 1, 4 | `nao_pro.py:1397` `_huong_diem` (`kh["o"] == i0` hoặc còn dưới `ve_noi`), `_huong0` nhánh `("noi", i0)`, `vong_noi.diem_cho_tha` (`lech_dung` 9) | kéo về gần giữa ô |
| 1 | `nao_pro.py:1179` tắt `cua.tren_duong` mỗi nhịp; `cua_pro.py:120` `duyet_dat`; `bien_space` 5 | bác `sat_ranh` khi lệch > 15; nên hỏi thẳng `bom_chac` |
| 2 | `nao/duong.py:154` `San.tim` (đích = tâm ô); `nao_pro.py:33` `_lop_tru` (chỗ trú chỉ cho sân chính); `cua_pro.duyet_don`, `duyet_tai`, `duyet_no` | trốn theo ô |
| 3 | `vong_noi.py:247` `_dat_vong` (`du_sat`, `doi_sat`), `_uv_noi` (`du_rut`) | chờ theo dư |
| 5 | `mon/vong.py:308` `Doan.phu`, `:326` `loi_ich` (mặt nạ ô) → diện tích như `tinh_trung._cham` | chấm theo ô |
| Bóng | `mon_danh.py:653` (`giua` ≤ 15), `:943` `_kl_mo`, `_kl_nhip` (đứng yên); `_huong0` nhánh `ra_kip` | đặt gần giữa, về giữa để kích |
| Phi tiêu | `mon_danh.py:766` (`lech > 12`) | sửa sau |

`mon/vong.py` và `nao/duong.py` dùng chung với não săn boss: thêm nhánh riêng, đừng đổi mặc định.

## 10. Chưa làm được
- Chưa chạy phát lại / cảnh với luật mới (chưa có code), nên chưa có số "vòng xong sẽ là bao nhiêu".
- Đinh: chưa đếm cơ hội theo thế đứng; chỉ tính hình học và đọc lại các cú đã bấm.
- Bảng "máy còn kẹt" đo trên máy Cực khó. Chưa có số cho người.
- Chưa tách được bao nhiêu trong 20,7 % quanh thả gốc là do thả, bao nhiêu do cách đi.
- Hai bản ghi hỏng gzip, hỏng cả trong git: `20261220_154443`, `20261221_161828`. Đã bỏ khỏi mẫu; máy cũ nếu còn bản lành thì nên chép lại.
