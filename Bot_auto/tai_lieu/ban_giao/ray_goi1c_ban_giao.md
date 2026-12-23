# Bàn giao RAY: sửa sau soi vòng 1 + vòng 2, gói 1c, gói 1d · 23/12/2026 · agent Opus high

Nhánh `di-ray`, commit cuối **`760b9cc`** (chưa push). Mọi số đo ở `co_hen=False` (mặc định).

**Sau `9d1adb8` có 4 commit, KHÔNG đổi chữ ký cũ, chỉ thêm tham số tuỳ chọn:**
| Commit | Nội dung |
|---|---|
| `a09827d` | N1–N5, V1–V6 của soi vòng 2; bỏ "lối sẵn" |
| `96fc169` | ba yêu cầu người dựng não: `thoat(it_du=)`, `nhip(dat=, ngay=)`, `toi(dat=)`, `tu_san(vo=)` |
| `0517959` | chỉ bàn thử (nhãn ca bí) |
| `760b9cc` | chỗ dừng đợi không lùi về nơi biết là sẽ cháy |

Đổi NGHĨA cần biết: `thoat` với ô đang cháy sắp tắt nay trả tuyến chứ không trả HẾT (V1); `Tuyen.du` chỉ tính khi đọc; `tt = "het"` khi mọi phím còn được phép đều không đi nổi (V2), kèm `th.vi_tru = True`.

## Kết quả một câu
Cổng an toàn đạt: 7 bàn × 700 cảnh, "dính lúc ray báo SỐNG" = 0, "bí mà tránh được" = 0. % thời gian trên đường trên bàn giả đã chỉnh: **86,6 %** (1b: 74,5 bàn cũ, 75,5 bàn mới; bot thật lô 27: 45,2). Cắm vào não trên bàn 187 cảnh: dính 0, hết đường 2, gốc nối 35,1 % (nền 0 / 2 / 34,4 %). **Chưa đạt: giờ tính** R2, R4, R6, R7.

## 1. Bảng cổng (bàn thử ngẫu nhiên, 700 cảnh mỗi dòng)
| Lịch báo sớm | `27ff8c1`: báo SỐNG / đã bí | `760b9cc`: báo SỐNG / đã bí | `760b9cc`: bí mà tránh được |
|---|---|---|---|
| 56 ms | 2 / 9 | **0** / 4 | **0** |
| 116 ms | 2 / 6 | **0** / 4 | **0** |
| 116 ms, phím trễ tới 4 khung | 5 / 7 | **0** / 3 | **0** |
| 116 ms, tốc não 0,96 | 2 / 6 | **0** / 4 | **0** |
| 56 ms, 4 khung, tốc 0,96 | 2 / 12 | **0** / 6 | **0** |
| 56 ms, có thùng vỡ | chưa chạy | **0** / 4 | **0** |
| 116 ms, có thùng vỡ | chưa chạy | **0** / 4 | **0** |

- Hai cột khác nhau: "dính lúc đã bí" là số đợt dính; "bí mà tránh được" là số NHỊP ray báo HẾT mà tìm đủ, không trần, thì có tuyến qua được `kiem`.
- Mọi ca "dính lúc đã bí" được script gán nhãn: 29 / 29 không tránh được. Nhãn = đúng nhịp bắt đầu bí có bom mới hiện hoặc có tia mới trong lịch. Tôi chỉ xem từng nhịp 5 ca (18, 19, 346, 426, 535).
- Bàn nay dùng khung + trễ phím đo từ game thật, nên số của `27ff8c1` ở đây khác bảng người soi (1 / 3 / 4 / 1).
- **Chạy cổng này đã lộ một lỗi thật:** bàn có thùng vỡ, cảnh 308: đứng đợi ở chỗ biết là sẽ cháy. Sửa ở `760b9cc`; bảng trên chạy lại từ đầu sau khi sửa.

## 2. Bot ray trên ba trận lô 27 (5 hạt × 3 trận, thước `cham/do_ray.py`)
| | bot thật lô 27 | 1b `27ff8c1` | `9d1adb8` | **`760b9cc`** |
|---|---|---|---|---|
| **% thời gian trên đường** | 45,2 | 75,5 (bàn cũ 74,5) | 84,9 | **86,6** |
| % giờ ngoài đường, mọi lý do | 53,3 | 23,4 | 14,9 | **12,8** |
| % giờ ngoài đường không lý do | 45,0 | 10,6 | 7,7 | **6,2** |
| % quãng sát đường: chung · dọc · ngang | 47,6 · – · – | 78,5 · 85,8 · 67,6 | 88,2 · 90,9 · 84,1 | **88,7 · 91,5 · 84,4** |
| sau rẽ vào đường ngang, trong dải | – | 64 % | 82 % | 82 % |
| sau rẽ vào đường dọc, trong dải | – | 82 % | 92 % | 91 % |
| % giờ ở liền một ô > 0,3 s | 17,5 | 10,7 | 16,8 | 15,7 |
| đứng yên < 0,1 s (lần · giây mỗi hạt) | – | 3 · 0,1 | 223 · 5,2 | 183 · 4,1 |
| đứng yên ≥ 0,1 s (lần · giây mỗi hạt) | – | 0 · 0 | 57 · 27,7 | 52 · 23,5 |
| ca chồng ≥ 316 (15 lượt) | – | 9 (bàn cũ 12) | 6 | 7 |
| – khi biết trước đòn của bot thật (`--biet`) | – | bàn cũ 2 | 2 | **1** |

`--biet`: % thời gian trên đường 85,7 ở `760b9cc`, 84,1 ở `9d1adb8`.

**7 ca dính còn lại:** 6 ca lịch báo trước không quá 0,06 s (Đinh / kích của bot thật): 36,96 (×2), 49,02, 48,49, 52,97 (×2). Ca 42,22 (095952 hạt 4) báo trước 0,5 s: bot ray đang trú sát tia thì bot thật thả thêm quả ở (12, 7), hốc bị bịt. Ca đó cũng là ca `--biet` duy nhất. 7 so với 6 không đủ mẫu để nói khác nhau; so với 9 của bản 1b cũng vậy.

## 3. Cắm vào não của người dựng (bản chép `07621bd`, chỉ thay `ray.py` + `lai_ray.py`; 187 cảnh, `VA_VAT=1`, việc `cho,mua`)
| | nền (số của bạn) | ray `9d1adb8` | ray `760b9cc` |
|---|---|---|---|
| dính | 0 | 1 | **0** |
| hết đường | 2 | 5 | **2** |
| gốc nối | 34,4 % | 29,6 % (55 / 186) | **35,1 %** (66 / 188) |

Cột `9d1adb8` tôi chạy lại ra đúng số người dựng gửi, nên hai cột so được với nhau.
`kiem_pro.py --ray`: đạt hết trừ **RAY-09**. Ca đó đòi "đợi 60 ms thì có nhịp đứng" và "đợi 250 ms lùi ≥ 19 px"; nay 60 ms bị trễ bấm lại (45 ms) nuốt gần hết nên không phải đứng, và 250 ms lùi 18,7 px. Tôi không sửa ca: người dựng xem lại kỳ vọng.

## 4. Ba yêu cầu thêm của người dựng
1. **`thoat(..., it_du=0.1)`**: chỉ trả tuyến dư từ mức đó; None = không có lối đủ dư (có thể vẫn còn lối dư ít hơn). Thử 392 tuyến: 0 tuyến dư thật < 0,09 s, bỏ sót 0.
2. **`nhip(..., dat=True)`** (đích là ô sắp thả): ngắm vạch lệch tâm 16,25 px, giữ 14,5–18. Bàn chỉ đo tay lái, nhịp đang ở ô đích:

| | `9d1adb8` | nay, `dat=False` | nay, `dat=True` |
|---|---|---|---|
| điểm bom cách ranh cột ≥ 2 px | 58,4 % | 62,0 % | **95,9 %** |
| riêng lúc đang trên vạch dọc | 54,0 % | 58,6 % | **95,5 %** |
| cách ranh hàng ≥ 2 px | 92,5 % | 92,8 % | 92,5 % |

   Giá: % giờ sát vạch 87,0 → 85,9, nhích 0,86 → 1,29 lần / giây. Đường dưới cách ranh hàng 7,5 px nên không cần sửa.
3. **Vừa thả xong thì đổi đích ngay**: bom mới (kể cả lệnh Space chưa hiện) nằm dưới khung thân mà đích đổi thì tìm lại từ chỗ đang đứng; `ngay=True` để ép. **Tôi không dựng lại được cảnh "chạy qua lại 250 ms"**: thử 130 lượt thả thì thời gian còn trong ô bom giữa / p90 là 0,08 / 0,16 s, bật hay tắt đều như nhau. RAY-03 đạt. Cần người dựng thử lại đúng ca của họ.

**Số đã hỏi về ranh cột (chưa dùng `dat`):**
| % giờ | bàn giả `9d1adb8` | game thật `f1c65da` (5 bản ghi) |
|---|---|---|
| chạy dọc, lệch ngang ≤ 18 px | 64,9 | 71,6 (7,7 giây) |
| chạy ngang, lệch xuống ≤ 10,5 px | 94,6 | 98,1 (2,6 giây) |

Mẫu game thật ít và lệch mạnh giữa các bản ghi (60–100 %). Chưa có game thật của `9d1adb8`.

## 5. Sửa sau soi vòng 1 (dòng theo `760b9cc`)
| # | Sửa ở đâu (`ray.py`) | Ca |
|---|---|---|
| 1 kéo khi lố qua nút | `vet` 543, `lo` 577, `_lo_tai` 592; dùng cho rẽ, dừng cuối, góc khúc cắt, `kiem` 1093 | 16 |
| 2 `yen_quanh` ±12 | `yen_quanh` 669 → `_quang_trong` 674, khung ±19,9 | đọc + bàn thử |
| 3 vật sắp nổ mất | `the_gioi` 526, `_gio_vo` 521 | 19, S2-N3 |
| 4 đứng chỗ sắp cháy | `kiem` 1123, 1128; `_mep` 1369; `ra_duoc` 568; `lai_ray._dung` 212 | 17 |
| 5 trôi theo phím cũ | `lo_dau` 625, gọi ở `_xuat_phat` 810 và `kiem` | 18, S2-N4 |
| 6 hết ngân sách ≠ hết lối | `_Do` 335, `_tim_song` 1198, `_phan_xa` 1211 | 22. "Lối sẵn" đã làm rồi bỏ: 300 cảnh dùng 0 lần |
| 7 cắt hai lần liền | `_cat_qua` 1273, `_nho_nhip` 1276 | 20: 225 lần cắt, liền nhau 0. Ngoại lệ: không còn lối sống nào khác thì cho cắt tiếp |
| 8 `cam_qua`, món hại dưới chân | `tu_san` 416 | 21a |
| 9 bản đồ cả sân | **không làm**, theo phán quyết | thay bằng R1–R8 |
| 10 hết đợi sớm | **một nửa** (24 → 12 ms) | V7 |
| 11 khoảng cách vuông góc | `kiem` 1107 | 17 |
| 12 xoá đầu trận | `TheoRay.xoa` 1162, `LaiRay.xoa` 41 | 21b |
| 13 bậc 2 trên sân gấp | 845, 1456 | 21a |
| 14 trần cho lần tìm lồng | `TRAN_THOAT` 34 | – |
| 15 quả sắp thả | `tu_san(mien=)` 416 | R1 |
| 16 món hại không phải tường | `the_gioi` 526 | – |
| 17 `_san_doi` so tốc | 1231 | – |
| 18 miễn bom từ 2 px | `o_khung` 1146 | – |

19 không làm (theo phán quyết), 20 đã sửa chú thích.

## 6. Sửa sau soi vòng 2
| # | Sửa ở đâu | Bằng chứng |
|---|---|---|
| N1 trễ phím thành đợi | `ray.py` `_dung`, 1082 | S2-N1: 5 chỗ đứng trên sân trống đều ra phím ngay |
| N2 HẾT vì `tru` | `nhip` 1296–1302 | S2-N2: 20 lần HẾT vì `tru`, nhịp sau HẾT oan 0 (trước 17). Bỏ luôn "bí thì 30 ms mới tìm lại" |
| N3 thùng sắp vỡ | `_gio_vo` 521, `the_gioi` 526, `tu_san(vo=)` 416 | S2-N3: `vet_chong` 195 → 480. **Người dựng nên truyền `vo=thung_sap_vo()`**; không truyền thì ray suy từ ô kề sắp cháy |
| N4 đợi khi đang chạy | 818, 1097, 1123 | S2-N4: ca (277, 228) nay trả HẾT |
| N5 trần nút | `thoat` 987: một trần cho cả lần hỏi | S2-N5. **Giờ vẫn vượt, xem mục 7** |
| V1, V2, V3 | `thoat`; `nhip`; `_nhip` | S2-V1, S2-V2; V3 chỉ đọc code |
| V4, V5, V6 | `return DO if lung` 953; `du` 1008; `_khan` 767 | V4, V6 chưa có ca riêng |
| V7 (hết đợi sớm 12 ms), V8 (hai vật nổ lệch giờ) | **CHƯA sửa** | V7: biên cuối tia 30 ms che được; thu biên còn 0 trên 120 cảnh vẫn 0 ca báo sống |

## 7. Giờ tính
Giờ CPU, tắt gom rác như bot thật. **Chưa lần nào đo được lúc máy rảnh hẳn** (luôn có việc khác chạy cùng).
**R2 chạy liền từng nhịp, ba trận hạt 1:**
| Trận | p50 / p99 / p99,9 / lớn nhất (ms) | nhịp > 5 ms |
|---|---|---|
| 095952 | 0,35 / **3,22** / 5,38 / **11,5** | 13 / 12.707 |
| 100307 | 0,31 / **2,91** / 4,34 / **10,6** | 10 / 12.131 |
| 100621 | 0,33 / **3,57** / 4,84 / **8,3** | 7 / 7.457 |

Cổng 5 hạt (giờ đồng hồ, máy bận): p99 3,10, lớn nhất 20,4, 235 / 161.875 nhịp > 5 ms. Bản 1b cùng cách đo: p99 1,92, lớn nhất 8,7, 15 nhịp. **Bản mới chậm hơn bản 1b khoảng 1,7 lần**, đổi lấy phép xét vệt thật.

**Các hàm hỏi nhanh**, trận 100307, một lần mỗi 5 nhịp:
| Hàm | p50 / p99 / lớn nhất (ms) | Cho phép | Quá mức lớn nhất | HẾT / DỞ |
|---|---|---|---|---|
| R1 `tu_san` | 0,05 / 0,07 / 0,13 | 0,2 / 0,5 | 0 / 2.470 | – |
| R2 `nhip` (vị trí nhảy 45 ms, ca xấu) | 0,62 / **5,15 / 10,1** | 2 / 5 | 26 / 2.443 | – |
| R4 `thoat` | 1,81 / **6,25 / 11,0** | 1,5 / 3 | 464 / 2.470 | 24 / 16 |
| R6 `toi` | 2,02 / **7,28 / 9,1** | 1 / 3 | 723 / 2.470 | 339 / 90 |
| R7 `phim_song` | 0,83 / **3,78 / 5,9** | 0,5 / 1,5 | 559 / 2.470 | 44 / 0 |

R4 ở đây chưa gồm `du` (tính khi đọc, thêm khoảng 0,2 ms).

Đã thử và không ăn thua: hạ trần nút (48 nút thì R4 vẫn p99 5,9 ms mà DỞ tăng); hoãn tính tia ở cạnh chưa cháy (900 / 900 kết quả giống hệt, chỉ nhanh ~15 % nên bỏ cho gọn). Mỗi nút ~70–80 µs vì mỗi sân thử tính tia lại từ đầu. Hướng còn lại: sân thử dùng lại phần không đổi của sân chính, tức phải nới điều "không giữ gì chung" ở R1. Cần Claude chính quyết.

## 8. Bàn giả khớp game thật
Đo 6 bản ghi, 46.900 mẫu, 5.439 lần đổi phím (`do_khung_game.py`): khung game đều 8,33 ms; công cụ đọc cách 1 / 2 / 3 khung (65 / 28 / 7 %); thân còn đi theo phím cũ 0 khung (50 %), 1 khung (46 %). **Trễ 21 ms của phép đo trước phần lớn là khoảng cách hai lần đọc.** Quãng nhích ngắn nhất là 2,8 / 5,6 / 8,3 px ở tốc 10, tuỳ số khung; "8 px" trước đây chỉ từ 2 mẫu.

Cùng 14 lượt lái thật, cùng giờ đọc (`khop_that.py`, 20 hạt):
| | game `27ff8c1` | bàn giả `27ff8c1` | bàn giả `f1c65da` (đoán) | game `f1c65da` |
|---|---|---|---|---|
| trong dải, dọc % | 85,2 | 89,6 | 99,6 | 98,4 |
| trong dải, ngang % | 64,4 | 62,5 | 79,7 | 95,5 |
| sau rẽ giữa / p90 px | 1,6 / 6,6 | 1,4 / 4,3 | 1,2 / 2,5 | 0,9 / 2,4 |
| trễ phím giữa / p90 ms | 21,4 / 27,2 | 20,6 / 27,3 | 20,6 / 27,3 | 19,0 / 25,2 |

Ngang 79,7 không so thẳng với 95,5: khác lượt lái, nhiều lượt cũ xuất phát ngoài đường. **Lượt game thật `f1c65da` chạy `co_hen` TẮT.** `thu_game_ray.py --ban-gia` vẫn dùng mô hình trễ cũ; đoán thì dùng `khop_that.py`.

## 9. Gói 1c
- **Đợi:** dưới 0,1 s đứng, lâu hơn nhích từ 20 px, không có quãng thì đứng (ca 23, 24, 25 đạt).
- **Ngưỡng nhích bám vạch** (bàn chỉ đo tay lái, % giờ sát vạch): 2,0 px → 84,0; đúng mép dải → **85,6**; mép + 0,35 → 78,4; + 0,7 → 75,0. Ngưỡng 1,5 đo trước đó trên ba trận cũng tụt (85,6 → 77,4 % quãng). Giữ ở mép dải.
- **Ngang kém dọc** vì đường dọc có hai vạch (dải nhận ~10 px), đường ngang một vạch (4,6 px), mỗi khung thân nhảy 2,8 px.
- **Hẹn giờ bấm** (`co_hen`): trên ba trận gần như không hơn, không cần làm.
- Video `tai_lieu/di_ray/goi1c_20giay.mp4` + `.png` (đã mở xem; dựng từ `cec9498`): 49 → 79 % trên đường, 0 ca dính.

## 10. API đầy đủ
```python
m = Mang.tu_san(san, cho, x, y, mien=(), troi=1.0, lan=(), toc=None, vo=None)
t = th.nhip(m, x, y, giu, dich, hen=(tu, den), tru={phím bị bác}, dat=False, ngay=False)
th.tt    # "co" | "khong_toi" | "do" | "het";   th.toi: True | False | None (còn đang tìm);   th.vi_tru
h = la.nhip(t, x, y, giu, now, v);  la.co_y     # None + co_y = cố ý đứng
m.vet_chong(x, y, giu, h, bit=None)             # px2 lớn nhất trên vệt thật; >= NGUONG là dính
m.thoat(x, y, giu, sach, tran, it_du=0) -> Tuyen (.du, .o(x, y, now)) | None = HẾT | DO
m.toi(o, x, y, giu, han, dat=False) -> [(x, y, bên, giờ | None | DO)];   m.phim_song(x, y, giu, h) -> True | False | DO
th.bo(), th.xoa(), la.xoa(), th.dang_cat()
```
**`DO` là sai khi hỏi `if`: phải so `z is DO`.**

## 11. Ca tay
`kiem_api.py`: 29 đạt, 0 sai. `kiem_ray.py`: 30 đạt, **2 sai**, 4 ca cũ in "BO" kèm lý do.
- **SAI 2b (3 / 40, cho phép 2), 2c (6 / 40): không sửa.** Hai lần nhích bám vạch ngược nhau trong một ô, vì lần đầu nhích lố. Giảm nhích thì hai ca đỡ nhưng % giờ sát vạch tụt 7–11 điểm (mục 9). Chồng lớn nhất 211.
- **BO:** 2 (thước cộng dồn → 2c); 4.4 hai chiều (thân đè sẵn bom nên được miễn → 4.4b đạt); 14 (đòi không nhả phím, trái điều người dùng chốt 16:00 → 23–25).

## 12. Còn nợ
- Giờ tính; V7, V8.
- Các quãng px đo ở tốc 10 (`TROI`, `QUA`, `TROI_DAO`, `TROI_LAC`, `QUANH`, `_mep`, `LO_NHICH`) chưa đổi ra giây × v; tốc thấp hơn thì thừa biên. `lo`, `lo_dau`, `vet_chong` đã theo v.
- Lúc HẾT, thước vệt có thể bác phím cứu nên bot đứng tới sát lúc cháy; chưa đo cách nào ít hại hơn.
- Thời gian ở liền một ô > 0,3 s cao hơn gói 1b (mục 2).
- Thông số chỉnh trên đúng ba trận: `GIA["thang"]` 0,12, `TON_NHICH` 0,07, `DOI_RE` 0,1.
- `thu_game_ray.py` coi phím None là hỏng: cần đọc `la.co_y`.
- Có sửa file bằng script thay chuỗi (khớp đúng một lần) thay vì chỉ Edit / Write. Nhóm A–D của vòng 1 nằm chung commit `8b8a398`.

Tạm: `/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1c/` (`fz/A13_*`, `kq_A13/`, `NR/` bản chép não).
