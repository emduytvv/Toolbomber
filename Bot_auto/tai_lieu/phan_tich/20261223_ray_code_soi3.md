# Soi code `ray.py` + `lai_ray.py` vòng 3 (cuối) · bản `760b9cc` (so `9d1adb8`) · 23/12/2026 · agent Opus high

**KẾT LUẬN: (B) giữ. Đánh lô được sau khi sửa C0 và đo lại giờ mẫu → phím của bản mới.** Còn 2 NẶNG: C0 (tuyến sát giờ bị chính thước vệt bác, hiếm, sửa nhỏ) và C1 (giờ tính R4, R6, R7 vượt hạn). Thêm 6 VỪA, 2 GỢI Ý.
**Trận tập 19:24: "dính" ở giây 94,5 KHÔNG phải dính.** Bot tự bấm khiên để lao vào máy (mục dưới).

Script: `/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/` (`fz6` = bàn thử gộp thùng vỡ + khựng khi bấm lại, `w1`–`w9`, `b1`–`b4` đọc bản ghi). Cảnh từ 3000 trở lên chưa ai dùng để chỉnh.

## Bàn thử (dính lúc báo SỐNG / dính lúc đã báo bí)
| Lịch báo sớm | Cảnh | `27ff8c1` | `9d1adb8` | `760b9cc` |
|---|---|---|---|---|
| 56 ms | 0–700 | 3 / 5 | 0 / 9 | **0 / 4** |
| 116 ms | 0–700 | 1 / 4 | 0 / 3 | **0 / 3** |
| 116 ms, trễ tới 4 khung | 700–1400 | 4 / 4 | 0 / 4 | **0 / 3** |
| 116 ms, tốc não 0,96 | 1400–2000 | 1 / 1 | 0 / 2 | **0 / 3** |
| 56 ms, thùng vỡ | 0–1000 | – | 0 / 8 | **0 / 7** |
| 116 ms, thùng vỡ | 0–1000 | – | 0 / 5 | **0 / 5** |
| **56 ms, thùng vỡ + khựng, cảnh mới** | 3000–4400 | – | – | **0 / 5** |
| như trên, luôn bật `dat` | 3000–4000 | – | – | **0 / 5** |
| 0 ms (không phải cổng) | 0–700 | 30 / 16 | 2 / 6 | 6 / 2 |

Dòng 0 ms: tổng vẫn 8 ca; tuyến cứu nay kiểm thấy sống thì không còn mang nhãn "bí" (V3), nên nhãn chuyển cột. Tôi không xem từng ca ở dòng này.

## Câu 1. Phát hiện vòng 2
| # | Nay | Bằng chứng |
|---|---|---|
| N1 trễ thành đợi | HẾT | `u10`: 5 chỗ trên sân trống đều ra phím ngay; 116 chuyến, vá thêm cũng không nhanh hơn |
| N2 HẾT vì `tru` | HẾT phần lây sang nhịp sau | `u11`: 26 lần, nhịp sau HẾT oan 0 (trước 17 / 20). Trong chính nhịp đó còn sai nghĩa: C2 |
| N3 thùng sắp vỡ | HẾT | `u3`: `phim_song`, `nhich_duoc` = False, `vet_chong` 195 → 480 |
| N4 trôi khi đợi tại chỗ | CÒN phần nhỏ | ca (277,228) hết; `thoat` báo CÓ mà nhả phím là trôi vào tia: 30 → 11 trên ~5.780 lần. 4 ca tôi in ra đều ở bậc 2 (bậc này chỉ tính trôi 17 ms) |
| N5 trần nút | HẾT cách tính trần, CÒN giờ | C1 |
| V1, V2, V5, V6 | HẾT, trừ một góc của V2 (C2) | `u3` mục 3; `u5`: `du` sai 0 / 2.379, chạy thẳng bị kéo 0 / 4.558 |
| V3, V4 | HẾT | đọc `:1409`, `:910`, `:953` |
| V7, V8 | CÒN | người sửa đã khai |

`phim_song` True 5.552 lần: 0 lần thân thật ≥ 316 px². `vet_chong`: 0 lần bỏ sót trong 73.105 phép so.

## Câu 2. Cột "bí"
Tôi viết phép thử đối chứng riêng (`w3`): đúng nhịp bắt đầu bí, giữ chỗ đứng và phím, thay lịch + vật bằng bản của nhịp TRƯỚC rồi tìm đủ. Có lối với lịch cũ mà hết với lịch mới = do tin mới.
Chạy trên bàn khó nhất (56 ms, thùng vỡ, khựng), 2.400 cảnh, 14 ca bí:
- **13 ca do tin mới, không tránh được từ lúc đó:** cảnh 18, 143, 167, 361, 426, 535, 808, 842, 888, 3046, 3223, 3778, 3827. 12 ca có bom mới hiện đúng nhịp ấy; ca 888 không có bom mới mà lịch tia đổi.
- **1 ca TRÁNH ĐƯỢC: cảnh 4042** (dính 415 px², 3 khung). Lịch đổi còn 91 ms, ray tìm được tuyến bậc 2, nhưng tay lái không bấm phím của tuyến vì `vet_chong` bác: xem C0. Vá thử thì hết dính.
- 597 nhịp báo HẾT: tìm đủ thì 1 nhịp còn lối (cảnh 3240, giây 0,692; cảnh đó không dính).
- Sáu ca tôi mở xem từng nhịp: 143, 167, 535, 4042 ở vòng này; 18, 426 ở vòng 2. Các ca còn lại chỉ qua phép đối chứng.
**Cách gán nhãn của người sửa: gần đúng, nhưng không đủ tin để làm cổng.** Họ chỉ hỏi "nhịp đó có bom mới hay tia mới không", bom ở xa không liên quan cũng tính. Vì vậy ca 4042 (có tia mới nhưng vẫn còn tuyến) sẽ được họ gán "không tránh được" (cảnh này ngoài dải họ chạy). Cột "bí mà tránh được" bỏ mọi tuyến phải đợi quá 0,3 s (`z.cho < t + .3`), tức có thể đếm thiếu. Nên thay bằng phép đối chứng trên và bỏ điều kiện 0,3 s.
"Không tránh được" ở đây nghĩa là từ lúc có tin mới; tôi không xét chuyện trước đó nên chọn chỗ thoáng hơn (việc của não).

## Câu 3. Tham số mới
- **`dat=True`:** không thêm ca dính (0 / 5 trên 1.000 cảnh). Chạy dọc ở ô đích: 92 % nằm trong 14,5–18 px, 4,5 % dưới 14,5, 3,4 % trên 18; nên có ra khỏi dải thước một ít, không nhiều hơn lúc tắt (5,6 % dưới 14,5). **Lưu ý:** ở mép trong 14,5 px mà cột mình cháy thì S = 322; vạch 17 chỉ 285. `kiem` dùng lệch thật nên bắt được, nhưng tuyến hỏng sớm hơn. Chỉ bật khi thật sự sắp thả.
- **`it_du`:** đúng cách (dời lịch sớm lên). None khi có `it_du` nghĩa là "không đủ dư", KHÔNG phải HẾT LỐI: não không được mở cứu vì nó.
- **`ngay`, `vo`:** không thấy lỗ. `vo` chỉ nhận ô còn là thùng và lấy giờ sớm hơn. `ngay` không cắt ngang khúc đang cắt ô.
- **DỞ:** trong `ray.py` và `lai_ray.py` mọi chỗ đều phân biệt đúng.

## Câu 4. `760b9cc`
Cùng 1.400 cảnh mới, trước và sau commit này: 0 / 5 và 0 / 5, không hại cũng không lợi. Nhưng `_mep` (`:1374–1376`) trả 3 px mà KHÔNG kiểm: 110 / 3.710 lần chỗ đứng vẫn cháy trước giờ rời, 50 lần trong đó chính nút cũng cháy. `kiem` đỡ được nên chưa thành ca dính. Sửa: chỗ nào cũng cháy thì bỏ tuyến, tìm lại.

## Trận tập `20261223_192420`
- **Giây 94,5: không dính.** 94,48 não ghi `pro_khien_lao` (lao vào Go Ril) và bấm món `shield`; 94,508 khiên bật; túi `shield` 2 → 1, `autoshield` không đổi; thân không chồng tia (S = 0) suốt 94,43–94,62. Bộ đếm đang coi "khiên bật" là dính: phải trừ khiên tay. Không liên quan N1 / N4.
- **Giây 51,2: dính thật.** `autoshield` 2 → 1; 50,76 đã báo hết đường; lúc khiên bật S = 273 và sau đó còn ở trong tia tới 480. Tôi không phân tích lối thoát của ca này.

## Câu 5. CÒN LẠI, theo mức nguy hiểm cho trận thật
0. **C0 · NẶNG · Bậc 2 và `vet_chong` chọi nhau.** `ray.py:23` (bậc 2 bớt 40 ms biên), `:1316` (`t.vet`), `lai_ray.py:54`. Khi chỉ còn tuyến sát giờ, `kiem` cho đi với biên đã bớt, còn `vet_chong` dùng biên đủ nên bác đúng phím ấy; tay lái đổi sang phím khác, thân đảo lên xuống tại chỗ rồi hết lối. Trong 14 cảnh trên có 4 nhịp chạy bậc 2, 2 nhịp bị bác. Vá thử (`w9`: tuyến bậc 2 thì thước cũng bớt 40 ms): 14 → 13 cảnh dính, 13 cảnh kia y nguyên. Thêm 300 cảnh 3000–3300: số cảnh dính 2 → 2; 12 / 26 nhịp bậc 2 bị thước bác. Sửa: `t.vet` theo đúng bậc của tuyến. **Cửa phím của não cũng gọi `vet_chong` nên phải biết bậc của tuyến, không thì vẫn bác.** Sân gấp không có bậc 2 nên không bị.
1. **C1 · NẶNG · Giờ tính.** Người sửa đo: R4 6,3 / 11,0, R6 7,3 / 9,1, R7 3,8 / 5,9, R2 khoảng 3 / 11,5 ms. Trận tập (bản cũ) mẫu → phím p99 9,7 ms. Trễ này cộng thẳng vào trễ phím 28,5 ms mà ray tính, nên bớt biên an toàn. Trước lô phải có p99 mẫu → phím của bản mới; giảm thì theo câu 6.
2. **C2 · VỪA · `tt` = "het" oan khi có `tru`** (`:759`, `:1312`). Thân đứng đúng tâm ô mà phím đầu bị bác: ray vẫn chọn tuyến cần phím ấy rồi báo HẾT. Trong 142 lần HẾT kiểu này, 81 lần phím khác vẫn sống. Ở trên đường thì hiếm: 10 và 32 lần HẾT / ~6.000 lần hỏi, khoảng nửa oan. Hại: não phí khiên / lò xo. Sửa: cạnh đầu ra khỏi nút đang đứng cũng phải lọc `tru`. Tạm thời: não thấy `th.vi_tru` thì thử `phim_song` các phím còn lại trước khi mở cứu.
3. **C3 · VỪA · `_mep` trả 3 px không kiểm** (câu 4).
4. **C4 · VỪA · Bậc 2 báo CÓ khi đã sát chết** (N4 còn lại): 41 / 5.777 lần mọi phím đều ≥ 316 px² mà `thoat` vẫn báo CÓ. Não nên coi bậc 2 có `du` < 0,03 là "sắp hết lối", không cho thả bom.
5. **C5 · VỪA · V8:** hai vật nổ lệch giờ, chỉ xét "mất cả" hoặc "còn cả". Kiểm lại mỗi nhịp nên chưa thấy ca.
6. **C6 · VỪA · V7:** hết đợi sớm 12 ms, còn trong biên 30 ms cuối tia.
7. **C7 · VỪA · Bom lăn, trượt khi lệch lên ≥ 15 px, tốc khác 10:** chưa có số đo hoặc còn dùng px đo ở tốc 10.
- Gợi ý: G1 thay cách gán nhãn "bí" (câu 2). G2 sửa bộ đếm dính trừ khiên tay.

Lỗi mới do các commit này: C3, và nghĩa `tt` ở C2. C0 có từ khi `vet_chong` vào tay lái (`cec9498`), vòng 2 tôi chưa thấy.

## Câu 6. Sân thử dùng lại phần đã tính của sân chính: KHÔNG NÊN LÀM, gần như không lợi
- **Số đo** (`w4`, 250 nhịp trận 100307): thêm một quả ở ô thân thì giữa 18 ô đổi lịch. Mỗi lần `thoat` dựng ~112 mục nhớ; chỉ **13 %** nằm ngoài vùng đổi, và **0 %** đã có sẵn ở sân chính (sân chính nhớ ở bậc khác, chỗ khác). Quả mới nằm ngay chỗ thân, đúng vùng phải tìm.
- **Rủi ro nếu vẫn làm:** nổ lây kéo sớm lịch ô ở xa (phải so lịch TỪNG ô, không suy từ tầm quả mới); thùng phụ thuộc lịch ô kề nên phải so cả `_de_vo`; bom và món hại cùng mã "miễn" nhưng khác nhau trong `the_gioi`; `lo` nhìn 9 ô quanh nút; không bao giờ được chung `_xp`, `_cd`, `_bd` (theo chỗ, phím, giờ), `_xa_`; phải cùng `v`, `gap`, `troi`.
- **Đề xuất thay thế:** trước khi gọi `thoat` trên sân thử, đem TUYẾN ĐANG CHẠY ra `kiem` trên chính sân thử đó, cuối tuyến là ô sạch thì trả CÓ luôn. Đo (`w5`): đúng cho **100 / 250 lần hỏi, mỗi lần 0,11 ms** thay cho ~2,4 ms. Không chung bộ nhớ nên không có rủi ro trên. Nó giảm mức trung bình; mức lớn nhất vẫn cần giới hạn số lần hỏi mỗi nhịp.

## GẠT RA NGOÀI
- Không đo lại giờ R2–R7 (máy đang có 4–5 việc nặng); dùng số người sửa.
- Không chạy lại ba trận lô 27, bàn 187 cảnh của não, `kiem_api`, `kiem_ray`; tin số bàn giao.
- `hen_phim`, `co_hen`: không soi lại (mặc định tắt). `do_ranh.py`, `do_lai.py`: chỉ đọc lướt.
- `ngay`, `vo`, `it_du` chỉ đọc code, không dựng ca riêng.
<!-- DU -->

## Phán quyết Claude chính (23/12 ~20:50) — vòng soi CUỐI
Chưa tự chạy lại ca nào của vòng này (script `w9.py` cần tham số; hai vòng trước tôi chạy lại 7 ca của người soi đều ra đúng). Nhận theo báo cáo, đối chiếu với trận tập thật: giây 94,5 đúng là khiên tay (bảng điểm "Mất khiên tự động 1"), giờ mẫu → phím thật p99 9,7 và 12,7 ms ở hai trận tập khớp với C1. Script người soi chép về `do_dac/thu_nua_o/di_ray/soi3/`.

| # | Phán | Xử lý |
|---|---|---|
| C0 | ĐÚNG, NẶNG | thước vệt (`t.vet` / `vet_chong`) dùng đúng bậc của tuyến đang chạy; cửa phím của não gọi `vet_chong` phải truyền cùng bậc. Người sửa ray + người dựng sửa cùng lượt. Kiểm bằng cảnh 4042 và 300 cảnh 3000–3300 của người soi (không mở vòng soi thứ tư) |
| C1 | ĐÚNG, NẶNG | giờ tính: cổng trước lô 28 = giờ mẫu → phím p99 trong TRẬN TẬP THẬT của bản cuối không hơn não nền quá 2 ms (nền ~5 ms) và không nuốt phím thêm |
| C2, C3 | ĐÚNG | người sửa đã sửa ở `44abb3b` theo bản nháp báo cáo: CHƯA được soi; người dựng chạy lại ca của người soi |
| C4 | ĐÚNG | phía não: `thoat` CÓ ở bậc 2 mà `du` < 0,03 s coi là sắp hết lối, không thả bom, sẵn sàng khiên |
| C5–C7 | nhận, ghi nợ | hết đợi sớm 12 ms; hai vật nổ lệch giờ (người sửa báo đã làm V8 ở `2733811`, chưa soi); bom lăn, tốc khác 10, trượt khi lệch lên ≥ 15 px: chưa có số đo |
| Câu 6 | NHẬN ý người soi | KHÔNG dùng lại phần đã tính của sân chính (đo 250 nhịp: 13 % mục nhớ ngoài vùng đổi, 0 % có sẵn). Thay bằng: trước khi gọi `thoat`, `kiem` tuyến đang chạy trên chính sân thử (đúng 100 / 250 lần, 0,11 ms so với 2,4 ms) + giới hạn số lần hỏi mỗi nhịp. Rút lại phép tôi đã cho người sửa lúc 19:50 |
| `it_du` | nhận | None = "không đủ dư", không phải HẾT: não không mở cứu vì nó |

**Còn lại sau vòng cuối (báo người dùng):** C0 (hiếm, đang sửa, kiểm bằng ca của người soi) và C1 (giờ tính). Ba commit sau `760b9cc` (`c329f3c` LÕI C cho phần tìm đường, `2733811`, `b3a3886`, `44abb3b`) CHƯA ai soi: `c329f3c` thêm 459 dòng C (`ray_loi.c`) nên phải có bằng chứng "kết quả bằng đúng bản Python" trước khi dùng trong trận; cho tới lúc đó trận tập chạy với `RAY_LOI_C=0`.
