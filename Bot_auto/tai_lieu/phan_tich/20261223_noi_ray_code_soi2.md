# Soi ghép ray HLM36 vòng 2 · fd7c165 → e98663b · 23/12/2026
Đường dẫn từ Bot_auto. T1/T2/T3 = 192420/202908/212222. Bản mới chỉ đặt RAY_BAT=1. Nối theo giờ trên ray vẫn tắt.
## 1. Kiểm lại vòng 1
34. #7 HẾT ca cũ | nao_pro/ray_nao.py:422–444 | GỢI Ý. Dựng (317,254), tia 98, giữ xuống 28,5 ms, bom 112 hiện sau 16,7 ms. Trong 45 ms chồng cực đại 330,32→247,70 px², đổi trái như nền. Ca (310,260) giảm 305,30→222,69. Giữ kiểm vệt thật ở X7.
35. #9a HẾT ca cũ | nao_pro/ray_nao.py:126–129,432–451 | GỢI Ý. Ô 97 cấm qua, y=260, x=272…279, cháy sau 0,6 s. Cửa duyệt phải 8/8→0/8 như nền. Khoá có qua và giu. Thêm ca qua=False bị bác rồi vào vòng dự phòng gọi lại với True ở dòng 491.
36. #4 CÒN | nao_pro/ray_nao.py:168–178,218, nao_pro/nao_pro.py:222–229 | VỪA. Ép quét nhẹ hỏng rồi chạm ô 96/95/80. Ghi sai chủ 3/3→0/3. Đổi thành ô 111 thì cả hai chọn xuống. Vẫn ghi ray, không xoá tuyến dù lái cũ chốt. Ghi chủ tại nhánh trả quyết định. Xoá cả trạng thái tạm khi tính lại đủ.

---
**Từ đây do agent Opus soi thay Codex (Codex hết lượt 22:46).** Người soi đã soi ruột `ray.py` ba vòng, không viết dòng nào của phần ghép.
Script: `/private/tmp/claude-501/s/072625228524/scratchpad/ng2/s/` (`rp*.py` phát lại bàn cảnh có đếm, `va2.py` luật thử, `v1.py` xem từng nhịp). Mọi lượt: `VA_VAT=1`, không đồ, trễ 1 khung. **40 cảnh** = 8 cảnh T3 của Codex + 32 cảnh rải từ T1, T2, 232433, 060434, 232748 (19.921 nhịp). **50 cảnh nguy** = quanh các giây 50,0–50,8 (T1), 80–81, 90–91, 96–97, 106–107. **57 cảnh** = rải thêm T1, T3, 100307, 125856.

| | nền | `fd7c165` | `e98663b` |
|---|---|---|---|
| dính, cả ba bộ (bản cũ chỉ chạy 40 cảnh) | 0 | 0 | 0 |
| hết đường: 40 / 50 nguy / 57 | 0 / 3 / 1 | 0 / – / – | 0 / **4** / 0 |
| nhả phím, 40 cảnh | 2,8 % | 4,5 % | **5,1 %** |
| đổi đích mỗi giây, 40 cảnh | 8,4 | 8,9 | 8,4 |
| bấm múa · quả nối bấm, 40 cảnh | 106 · 26 | 85 · 26 | 86 · 20 |

## 2. Việc phải sửa trước lô 28
37. **NẶNG, CHẶN · Rút gấp mà ray không quay đầu ngay** | nao_pro/ray_nao.py:58, 203, 206. `ngay` chỉ bật khi có hẹn nối, mà khoá nối tắt nên không bao giờ bật. T1 từ giây 50,5, ngay trước lần dính thật 51,25: lúc 50,63 não đổi sang `cho`, rút về ô (1,9), đường ô chỉ dư 0,06 s. Nền quay đầu, 50,73 đã ở ô sạch. Ray chạy TIẾP sang phải thêm 3 nhịp mới quay, não lại đổi việc, 50,758 hết đường. Vá thử: việc `cho` mà đường ô dư < 0,2 s (hoặc không còn) thì gọi `ngay=True`. 50 cảnh nguy: hết đường 4 → 3, bằng nền; 40 cảnh: không đổi (nhả 1.021 → 1.017, nối 20 → 20).
38. **NẶNG, CHẶN · `phim_song` bị lọc bởi phím vừa bác** | nao_pro/ray_nao.py:438, 443, 542. `TheoRay.nhip(tru=…)` để lại `M.tru` trên cùng `Mang`; `phim_song` sau đó cấm mọi lối thoát bắt đầu bằng phím ấy, nên báo HẾT / DỞ oan cho phím khác. Bản nộp: 2 / 2 lần bác kiểu này là oan. 232433 giây 80,2 với luật bịt chặt hơn: 3 lần oan làm hết đường 2 lần; xoá `M.tru` trước khi hỏi thì hết. Sửa: đặt `M.tru = frozenset()` quanh mọi lần gọi `phim_song`, kể cả vòng "thử hết hướng" của `_cuu_nguy`.
39. **NẶNG, CHẶN · Ngoại lệ của #7 cho qua SAI PHÍM** | nao_pro/ray_nao.py:427–440. `_ray_quet` thử bịt cả ô trước mặt của phím CŨ. Khi chính phím cũ nguy thì phím nào cũng thành "bit", nên ngoại lệ cho giữ nguyên phím nguy. Ca bàn tay có sẵn, giờ thành SAI khi bật ray: chờ ô 97, đang lên, bom bịt 82, tia 98: cửa cho giữ LÊN (331,66 px²), nền đổi trái; 97 → 100, bom bịt 98, tia 112: cửa cho đi tiếp (327,56 px²), nền đổi lên.
    - Phần "0,3 s" thì đủ khi dữ liệu mới: quét chỉ nhìn trước ~0,1 s, máy vào ô sớm nhất 0,3 s. **Không đủ khi dữ liệu cũ**: gói cũ 0,25 s thì chỉ còn 0,05 s, mà `_bit_kip` không xét tuổi dữ liệu.
    - Dùng thật: 97 cảnh có 50 lần; 24 lần tôi in ra thì máy gần nhất cách 68–251 px; 45 lần đứng yên cũng an toàn thêm 0,15 s.
    - **Luật thay:** (a) quãng trôi theo phím cũ là chung cho mọi phím, không lấy nó bác phím MỚI: chỉ thử bịt ô trước mặt theo phím mới; (b) `ngung_noi` hoặc mạng trễ thì không có ngoại lệ; (c) còn phải cho qua thì chọn phím có chồng nhỏ nhất, không mặc nhiên giữ phím đang hỏi. Thử (a) cùng 37 + 38: cửa bác đúng 5 / 5 ca trên; 50 cảnh nguy hết đường 3 = nền; riêng (a), 40 cảnh: nhả 1.021 → 1.007.
    - Nổ lây và thùng vỡ mở tia không thuộc ngoại lệ này (`vet_chong` đã xét). Bom đứng yên bị máy đá tới: `_bit_kip` không thấy tới khi nó lăn; hẹp, để sau.
40. **NẶNG, CHẶN · Phải lên bản ray có `Tuyen.bac_thuoc` (C0)** | nao_pro/ray_nao.py:418–420, lai_ray.py:54. Với ray `760b9cc`, thước vệt bác phím của chính tuyến bậc 2 nên bot đứng. T1–T3 (24 cảnh): 110 nhịp nhả vì đúng lý do này. Trên 40 cảnh, nhóm "ray trả nhả" là 280 nhịp, bản cũ 8: bỏ `ray_mong` làm lộ ra. `_bac_vet` gọi đúng chữ ký của `16d8d04`; tôi chưa chạy bản ghép đó.

## 3. Kiểm lại vòng 1 (tiếp)
41. #10 HẾT | :472–483. Không còn nhớ qua nhịp, khoá có `giu`. **#5** đã bỏ `ray_mong`, nhưng xem 40. **#6** `ray_nhuong` đúng một nhịp: HẾT; riêng cảnh 50,5 vẫn thua nền vì 37.
42. #8 GẦN HẾT | VỪA | :442. Phím nhích / thay ở phần ghép đã qua `phim_song`. Còn sót phím do chính LaiRay đổi (`lai.thay`) vẫn được miễn. Phím được miễn mà `phim_song` báo HẾT: 2 / 11.424 lần ở 32 cảnh, 16 / 3.274 ở 29 cảnh nguy; chưa ca nào dính. Sửa: chỉ miễn khi `not lai.thay`.
43. #9 HẾT | :442–443, 504–505, 530–545. DỞ không còn được miễn, không bị `or` nuốt.
44. #16 HẾT phần ép góc | VỪA | :456–458. 40 cảnh: ép góc 523 → 8 (nền 537), không làm đổi đích nhiều hơn. Lý do không bấm chuyển sang **sát ranh 1.120 nhịp, nền 627**; bấm múa vẫn 86 so với 106.
45. #17a HẾT, nhưng tổng đứng KHÔNG giảm | NẶNG về cách chơi, không chặn. T3: nhả 278 → 167 (nền 145). Cả 40 cảnh lại tăng 888 → 1.021 (nền 548). Trong đó 686 nhịp là tuyến đang đợi, **515 nhịp còn phải đợi hơn 0,3 s mà vẫn đứng**; 347 nhịp là múa, ngoài ô đích. Trái chốt "lâu hơn 0,1 s thì nhích dài".
46. #22 HẾT theo code | :461–468. Mọi nhánh Bóng điều khiển dùng `giua_k`. Chưa chạy lại nguyên kíp T3 giây 54,22.

## 4. Thay đổi mới và ca kiểm
47. (a) Ray đi đoạn xa: ĐẠT. 24 cảnh có 6 lần trao, 5 giữ nguyên phím, 1 rẽ, 0 quay đầu, 0 nhả, 0 trao ngược. Lỡ giờ nối 6, tắt đoạn xa 8; quả nối 9 so với 10. (d) đổi đích không tăng. (e) Khoá tổng tắt = `fd7c165`: 3.314 dòng, khác 0 (2.653 nhịp).
48. **Nối tụt** | báo trước cho người dùng. Người dựng đo 187 cảnh: 26,8 %, nền 34,4 %. Tắt đoạn xa không cứu được (3 / 22 gốc, bật 2 / 23), nên nguyên nhân ở chỗ khác. Người dùng đã cho để nối sau.
49. Ca mới | VỪA. Chạy bộ ca mới trên `fd7c165`: X4, X7, X9a SAI đúng lỗi cũ; X32 cũng bắt được (chạy riêng). **X10, X17a, X22 chỉ xác nhận code mới:** X10 ra CÓ / CÓ / CÓ cả hai bản, hỏng chỉ vì đếm khoá nhớ; X17a bản cũ không hề đứng, hỏng vì đọc biến `hen`; X22 hỏng vì hàm chưa tồn tại. Cần thêm ca cho 37, 38, 39.
50. Bộ ca, bản `e98663b`: `--ray` 57 đạt, 0 sai. `--ban-tay` khoá tắt 404 đạt, 0 sai. `--ray --ban-tay` 334 đạt, 69 sai, RAY 57 / 57 (vòng 1 đúng bộ lô: 325 / 72). Phần lớn 69 ca đòi kiểu đi cũ, nhưng nhóm "bom bịt" là lỗi thật (39). Phải tách nhóm an toàn ra khỏi nhóm kiểu đi.

## 5. Còn lại
**Phải xong trước lô 28:** 37, 38, 39, 40, và giờ mẫu → phím (người dựng báo p99 phát lại 13,5 / 17,2 ms, nền 7,1 / 8,0; tôi không đo lại). Sau đó một trận tập xác nhận.
**Đánh rồi sửa sau:** 45 (đứng khi đợi lâu), 44 (sát ranh), 42, 36 (#4 ghi chủ), 49, 48; bom đứng yên bị đá; `M.phim_cu` không có trên sân `rut` và sân đi nối (:206), nên thước thiếu phím cũ hơn khi đổi phím hai lần liền trong 28 ms.

## GẠT RA NGOÀI
- Không phát lại P3 (thân theo bản ghi). Không chạy 187 cảnh, diễn tập, phòng giả. Mẫu của tôi nhỏ: chênh 1–2 ca hết đường chỉ có nghĩa ở cảnh đã xem từng nhịp (T1 50,5).
- `_lam_moi` 50 ms: đọc code, trả lại trạng thái đúng; không đo riêng lợi và giờ tính.
- Các bản vá 37–39 là bản thử trên bản chép, chưa chạy cả ba cùng lúc trên 40 và 57 cảnh.
- Đường nối theo giờ ray (khoá `noi` tắt), `hen_phim`, ray `16d8d04` ghép vào não: không soi.

## KẾT LUẬN
**(B) Giữ nhưng phải sửa thêm. CHƯA đánh lô 28.** Chặn lô: 37 (rút gấp), 38 (`M.tru`), 39 (ngoại lệ #7), 40 (ray có C0), và đo lại giờ. 37–39 đều là sửa nhỏ, đã thử có tác dụng. Ngoại lệ #7 như bản nộp thì KHÔNG duyệt; dùng luật thay ở 39.
<!-- DU -->

## Phán quyết Claude chính (23/12 ~23:50) — vòng 2 (mục 34–36 của Codex, 37–50 của agent Opus soi thay khi Codex hết lượt)
Đã mở `ray_nao.py` bản `e98663b`: dòng 58 + 206 (`ngay` chỉ được truyền bằng cờ `noi`, tức chỉ khi có hẹn nối: khoá `noi` tắt thì không bao giờ bật → 37 đúng theo code); dòng 427–440 (nhánh `vi == "bit"`: không có phím thay và `_bit_kip` sai thì `vi = ""`, cho qua → 39 đúng theo code; vòng thử bịt xét cả ô trước mặt của phím CŨ). 38 và các số phát lại nhận theo báo cáo, chưa tự chạy.

| # | Phán | Xử lý |
|---|---|---|
| 34, 35 | ĐÚNG | #7 và #9a hết ca cũ |
| 36 | ĐÚNG (VỪA) | ghi chủ phím tại nhánh trả quyết định; sửa cùng lượt nếu nhỏ |
| 37 | ĐÚNG, CHẶN LÔ | việc `cho` (rút / né) mà đường ô dư dưới 0,2 s thì gọi `ngay=True`; ca kiểm từ T1 giây 50,5 |
| 38 | ĐÚNG, CHẶN LÔ | xoá `M.tru` quanh mọi lần gọi `phim_song` (hoặc ray tự không giữ `tru` trên `Mang`: báo người sửa ray) |
| 39 | ĐÚNG, CHẶN LÔ | RÚT LẠI duyệt tạm ngoại lệ #7. Luật thay: chỉ thử bịt ô trước mặt theo phím MỚI; `ngung_noi` hoặc mạng trễ thì không có ngoại lệ; còn phải cho qua thì chọn phím chồng nhỏ nhất; hai nhóm ca "bom bịt" của bàn tay (331,66 và 327,56 px²) phải đạt khi bật khoá |
| 40 | ĐÚNG | bản ứng viên `c9153b4` đã ghép ray `16d8d04` có `Tuyen.bac_thuoc` (chưa ai soi bản ghép đó) |
| giờ | ĐÚNG | trận tập 4 (`c9153b4`, có lõi C): mẫu → phím p99 12,3 ms, lớn nhất 40 ms; chưa đạt cổng +2 ms so nền |
| 41–50 | nhận | "đánh rồi sửa sau" theo đề xuất của người soi, TRỪ mục đứng khi đợi lâu (45): người dùng vừa cấm đứng yên (CHOT 23/12 ~23:15) nên thành việc số một |

**Lô 28 đợi:** 37, 38, 39 + bản "không đứng yên" + một trận tập xác nhận. Sau 02:41 ngày 24/12 (Codex có lượt lại) nối phiên Codex `01a2a358-…` kiểm chéo bản cuối nếu lô chưa đánh.
