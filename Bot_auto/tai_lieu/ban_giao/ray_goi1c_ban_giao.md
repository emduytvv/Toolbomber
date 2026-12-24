# Bàn giao RAY: sửa sau soi vòng 1 + vòng 2, gói 1c, gói 1d · 23/12/2026 · agent Opus high

Nhánh `di-ray`. Mục 1–12 viết cho **`760b9cc`**; **các commit sau đó ở mục 13** (chưa push). Mọi số đo ở `co_hen=False` (mặc định).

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

## 13. Các commit sau `760b9cc` (23/12 ~20:00–23:15)

**Đính chính mục 5:** dòng #7 ("cắt hai lần liền: đã sửa") ở `760b9cc` là SAI. Khi tìm từ chỗ đang đứng, cờ "vừa cắt" không được truyền: 500 / 2.164 tuyến vẫn cắt lần hai. Sửa ở `c329f3c`, ca 20b: 0 / 1.057.

| Commit | Nội dung |
|---|---|
| `c329f3c` | lõi C của phần tìm đường (`ray_loi.c`, cầu nối `ray_loi.py`); sửa cờ "vừa cắt"; `lo_dau` không bỏ sót sân có bom hết miễn |
| `2733811` | V8: vật nổ lệch giờ thì mỗi mốc nổ một sân; ca riêng cho V3, V4, V6, V8 (bản `9d1adb8` sai cả bốn ca) |
| `b3a3886` | tuyến tới sau hạn hẹn bị loại; kéo về vạch ô hẹn khi lệch tới 9,5 px; nhích đợi ngắn vẫn sửa lệch; đứng đúng trên nút vẫn được quay đầu; `dat` chỉ ngắm 48 px cuối |
| `44abb3b` | C2, C3 của soi vòng 3 |
| `b246fa8`, `b3dd9ea` | C0. Bản `b246fa8` còn hại, dùng từ `b3dd9ea` |
| `3ae8264` | sửa một chỗ nhớ đệm sai của bản Python (mục 13a) |
| `16d8d04` | chất lượng đi: hết "ray tự khoá", bậc 1 khi bậc 0 bắt đợi lâu, ngân sách nhịp 12 / 16 |

Chữ ký cũ không đổi. Thêm: `Mang.vet_chong(..., bac=0)`, `Tuyen.bac_thuoc(h)`, `Tuyen.phai_doi(now)`, `TheoRay.song_tren(m, x, y, giu, sach)` (hỏi rẻ trước `thoat`), `ray.trang_thai_loi()`.
Không làm phần "sân thử dùng lại số của sân chính": đã viết thử, có lõi C rồi thì không nhanh hơn (R2 p99 1,16 so 1,20 ms) nên gỡ hẳn.

### 13a. Lõi C có bằng bản Python không
**Có, trên mọi lần đã thử, so bằng đúng từng số thực, không có sai số cho phép.** Mỗi lần tìm chạy cả hai bản trên cùng sân rồi so: nút, toạ độ, giờ tới, giờ rời, hướng, bậc, giờ khởi hành, số nút mở, số lần nhường.

| Nguồn (`so_loi.py`, code `3ae8264`; tệp C không đổi từ đó) | Số lần tìm | Khác |
|---|---|---|
| Bàn thử ngẫu nhiên, 700 cảnh, nửa có thùng vỡ | 34.258 | 0 |
| Cảnh 4 trận thật qua não (đủ việc đang bật) | 32.197 | 0 |
| Sân thật + sân thử: bom giả, sân gấp, giờ tương lai, thùng sắp vỡ | 15.073 | 0 |
| **Tổng** | **81.528** | **0** |

- **Cả bot cũng y nguyên:** bảy bàn cổng ra tệp kết quả giống từng byte; 5 hạt × 3 trận, thường và `--biet` (30 lượt, 323.750 nhịp) giống mọi trường trừ giờ tính. Đo ở `3ae8264`, lúc hai bản cùng ngân sách.
- **Lượt đầu có 1 lần khác trên 95.089.** Lỗi ở bản PYTHON: hỏi `thoat` trước, rồi `nhip` trên cùng `Mang`, thì nó dùng số nhớ từ lúc chưa biết phím cũ còn trôi. Lõi C đúng. Sửa ở `3ae8264`, ca S3-P: 35 / 1.500 → 0.
- **Dựng:** `cc -O2 -ffp-contract=off -shared` (máy này: Apple clang 21), tự dịch lần đầu nạp (~0,6 s), để ở `nao_pro/__pycache__/ray_loi_<băm>_<máy>.dylib`, KHÔNG vào git. Mã băm tính từ `ray_loi.c` + cờ dịch.

| Đã thử | Kết quả |
|---|---|
| Thiếu `cc`, chưa có thư viện | về Python |
| Thiếu `cc`, có thư viện đúng băm | dùng C |
| Sửa `ray_loi.c`, chỉ còn thư viện cũ, thiếu `cc` | về Python, không nạp bản cũ |
| Sửa `ray_loi.c`, có `cc` | tự dịch lại |
| Thư viện hỏng, hoặc `ray_loi.c` không dịch được | về Python (thư viện hỏng thì phải xoá tay, không tự dịch lại) |

- **Về Python thì bot QUYẾT KHÁC** (từ `16d8d04`): ngân sách nhịp chỉ 4 / 10 thay cho 12 / 16, vì Python chậm hơn nhiều. **Trận thật phải là lõi C.** `ray.trang_thai_loi()` → `{"loi": "C" | "Python", "ngan", "bam", "vi"}` để ghi vào `ray_bat` (có ở commit sau `16d8d04`; với `16d8d04` thì xem `ray.LOI_C is not None`).
- Chưa thử trên máy Mac thứ hai: chạy `kiem_api.py` ở đó một lần (ca R18).

### 13b. C0 (tuyến sát giờ bị chính thước vệt bác)
| Bàn của người soi, cảnh 3000–3299 + 4042 | Cảnh dính | Nhịp bậc 2 bị thước bác |
|---|---|---|
| tắt C0 | 3 (3046, 3223, **4042**: 415 px²) | 17 / 35 |
| `b3dd9ea` trở đi | 2 (3046, 3223) | 2 / 32 |

**Cách sửa trong đề (nới thước cho cả tuyến) có hại:** phím "đứng yên" cũng được nới, bot đứng phí giờ. Bản đó dính thêm ba cảnh (58, 376, 601), đều tránh được. Nay chỉ nới cho **đúng phím kế tiếp của tuyến**. Cửa phím của não phải gọi `vet_chong(..., h, bac=t.bac_thuoc(h))` với đúng `h` đang xét.

### 13c. Giờ tính (giờ CPU, tắt gom rác, máy đang bận, trận 100307)
| ms p50 / p99 / lớn nhất | bản Python `3ae8264` | lõi C `16d8d04` | mức cần |
|---|---|---|---|
| R2 `nhip` | 0,58 / 4,94 / 10,0 | **0,41 / 1,20 / 2,3** | p99 2,5 |
| R4 `thoat` | 1,09 / 6,02 / 10,0 | **0,30 / 1,32 / 2,2** | 3 / 6 |
| R6 `toi` | 1,39 / 6,78 / 9,2 | **0,30 / 0,67 / 0,9** | 3 / 6 |
| R7 `phim_song` | 0,66 / 3,56 / 7,6 | **0,39 / 1,12 / 2,8** | p99 1,5 |

Nhịp não trên bàn cảnh (`fd7c165`, việc `cho,mua,don,nhat,farm` + cửa + món, 4 cảnh × 5 s mỗi trận):
| p99 / lớn nhất (ms) | nền | ray `760b9cc` | `16d8d04` |
|---|---|---|---|
| 232433 | 6,6 / 16,9 | 11,7 / 17,8 | **7,6 / 9,5** |
| 060749 | 7,2 / 11,5 | 9,4 / 15,5 | **7,5 / 9,9** |

Hơn nền 1,0 và 0,3 ms. Đây là giờ CPU trên bàn, **không phải mẫu → phím trong trận thật**; số đó phải lấy từ trận tập.

## 14. Hết đứng yên khi đợi (`245c181`, `4a6e3f2`; 23/12 ~23:50)
**Dùng `4a6e3f2`.** Nó chỉ thêm trường và hàm so với `245c181`: 6 lượt mô phỏng ra y nguyên, nên số đo ở `245c181` dùng chung.

**Cách chạy mới:** phải đợi là lùi ngay dọc vạch, hết quãng an toàn rồi về kịp giờ, đợi dưới 0,1 s cũng vậy. Không có quãng định sẵn thì đi tuần dọc vạch, mỗi nhịp hỏi thước vệt. Không vào giữa ô. Tuyến khác không phải đợi được ưu tiên dù dài hơn (giá đợi tăng gấp đôi). Tới đích 0,1 s mà chưa có đích mới thì chạy vòng.

| Bàn giả, 5 hạt × 3 trận (1.848 giây) | `3ae8264` | `245c181` |
|---|---|---|
| **% thời gian đứng yên** (không dịch quá 1 px trong ±40 ms) | 6,19 | **1,04** |
| – đợi tia | 4,46 | 0 |
| – chờ ở đích | 1,28 | 0 |
| – kẹt, mọi chiều trên vạch đều dính | (tính vào đợi tia) | 0,87 |
| – khác | 0,45 | 0,17 |
| **% thời gian trên đường** | 85,8 | **86,7** |
| đảo chiều A → B → A trong 0,5 s (lần mỗi giây) | 2,23 | **2,63** |
| ca chồng ≥ 316 (15 lượt) | 8 | 12 |
| – khi biết trước đòn của bot thật (`--biet`) | 3 | 1 |

- **Cắm vào bản ứng viên `c9153b4`** (28 cảnh × 5 s, chỉ tính lúc ray lái): đứng yên 7,1 % → 1,6 %. Số 1,6 đo trước lần sửa cuối (không giữ phím vào tường), chưa đo lại.
- **Đi qua lại có tăng.** Phần lớn là quãng ngắn (giữa 14 px) do đợi dưới 0,1 s. Muốn giảm nữa thì não đổi đích sớm.
- **Ca chồng 8 → 12 chưa kết luận được là xấu đi.** Các bản trong đêm dao động 7–13. 11 trong 12 ca rơi vào bốn mốc đòn không báo trước đã gặp ở các bản cũ (giây 37,0; 45,0; 48,5; 53,0), ca còn lại ở giây 68,4 cũng đã gặp. Ca `--biet` duy nhất (100621 giây 69,6, 480 px², 16 khung) tôi chưa mổ.

### Cho người dựng não
| Cần | Gọi |
|---|---|
| tuyến còn phải đợi bao lâu | `t.phai_doi(now)` |
| hỏi nhiều đích, đích không phải đợi xếp trước | `m.toi_doi([ô, ...], x, y, giu)` → `[(ô, giờ tới, giây đợi)]`; `(ô, None \| DO, None)` = không tới / chưa rõ |
| log `ray_cho_buoc` | `la.cho`: `"doi_tia"` / `"o_dich"` / `None` |
| vì sao đứng | `la.ly_dung`: `"ket"` / `"trong_o"` (ở ô sắp thả, nhích là ra khỏi ô) / `"thuoc_bac"` / `None` |
| lõi đang chạy | `ray.trang_thai_loi()` |

- `co_y` giữ nghĩa cũ: phím `None` là cố ý.
- `nhip(tru=)` không còn để dấu trên `Mang` (mục 38 của người soi phần ghép).
- **Bỏ được bản vá `_lam_moi`:** ray tự xem lại tuyến đang đợi mỗi 50 ms. Khác bản vá: ray vẫn giữ luật không cắt ô hai lần liền; `_lam_moi` xoá cờ đó nên có lúc chọn tuyến cắt lần hai.
- `QUAY_GIUA_DOAN` (mặc định TẮT): đích đổi thì quay đầu ngay giữa đoạn. Bật lên, đo ở `16d8d04` trên 28 cảnh: tiến tới đích 157 → 182 px/s. Trái điều đã chốt trong `di_theo_ray.md` ("giữa đường chỉ quay đầu khi bị chặn hoặc sắp hết lối") nên cần người dùng duyệt.

### Bảy bàn cổng (700 cảnh mỗi bàn, chạy bằng lõi C)
| Bàn | `3ae8264`: báo SỐNG / bí mà tránh được / đã bí | `16d8d04` | `245c181` |
|---|---|---|---|
| 56 ms | 0 / 0 / 4 | 0 / 0 / 4 | **0 / 0** / 3 |
| 116 ms | 0 / 0 / 4 | 0 / 0 / 3 | **0 / 0** / 2 |
| 116 ms, trễ tới 4 khung | 0 / 0 / 3 | 0 / 0 / 3 | **0 / 0** / 2 |
| 116 ms, tốc 0,96 | 0 / 0 / 4 | chưa chạy | **0 / 0** / 5 |
| 56 ms, 4 khung, tốc 0,96 | 0 / 0 / 6 | 0 / 0 / 5 | **0 / 0** / 6 |
| 56 ms, thùng vỡ | 0 / 0 / 4 | chưa chạy | **0 / 0** / 3 |
| 116 ms, thùng vỡ | 0 / 0 / 2 | chưa chạy | **0 / 0** / 2 |

- `16d8d04` mới chạy bốn bàn và chưa có đủ 5 hạt × 3 trận: tôi dừng nó để nhường máy cho bản này.
- **Một cảnh cần xem thêm:** bàn 116 ms có thùng vỡ, cảnh 675, dính lúc đã bí 480 px², 29 khung. Script gắn nhãn "có thể tránh được" (0,25 s trước đó còn lối, không có bom mới). Chưa mổ.

### Giờ tính (CPU, tắt gom rác, lúc đo máy có khoảng 4 việc nặng khác)
R2 p50 / p99 / lớn nhất 0,43 / 1,34 / 2,4 ms; R4 0,30 / 1,37 / 2,3; R7 0,40 / 1,13 / 2,2.
Nhịp não trong `c9153b4`, p99: 232433 nền 6,8, ray 8,1; 060749 nền 7,4, ray 8,4. Hơn nền 1,3 và 1,0 ms.

### Đang chạy, CHƯA có kết quả lúc nộp
Thư mục `/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1c/`:
- `bz/w10.txt`: cảnh 3000–3299 + 4042 của người soi trên `4a6e3f2`.
- `bz/san.txt`, `bz/ban.txt`: so lại lõi C trên `4a6e3f2` (tệp C không đổi từ `3ae8264`, chỉ đổi giá đợi).
- `c6_Q1lammoi_*.txt` và `c6_Q0_*.txt`: 187 cảnh qua não `c9153b4`, ray mới (tắt `_lam_moi`) và bản đang có. **Đây là phép kiểm dính trong não của bản này, phải xem trước khi đánh.** Xong thì có `z3.xong`.

### Lệch xuống ~6 px lúc chạy ngang (trận 192420)
**Không phải lỗi lái ở mức 6 px.** 1,0 trong khoảng 1,4 giây ấy là một lần nhích đợi duy nhất, thân nằm đúng mép dải 6,2 px. Thước tính `506,2 − 500 = 6,19999…` nên coi là ngoài dải. Nên cho thước dung sai 0,01 px. Phần thật còn lại: nhích đợi quãng ngắn thì không được sửa lệch; đã sửa ở `b3a3886`.
Trên bàn giả, % khung chạy ngang trong dải 6,2–10,8 px: 88,1 (`760b9cc`) → 87,4 (`245c181`). **Không tăng**, vì bàn giả gần như không có ca này.

### Ca tay
`kiem_api.py` 50 đạt, **1 sai**: R16 (vừa thả xong thì đi ngay), 1 / 20 hạt ở lại ô bom 0,17 s, mức cho phép 0,16. `kiem_ray.py` 29 đạt, **1 sai**: 2c, có từ trước. Ca 23 và 25 đòi đứng yên nên hết hiệu lực, thay bằng R20; R11 bỏ phần đòi có nhịp đứng.

### Còn nợ
C4, phần còn lại của N4, V7 (hết đợi sớm 12 ms: có bản thử, chưa so xong); máy Mac thứ hai chưa thử lõi C.

## 15. Từ `87cc535` tới sau lô 28 (24/12)

| Commit | Nội dung | Trong lô 28? |
|---|---|---|
| `87cc535` | tách hai nghĩa của `mep = 0` (cảnh 675, 232748 giây 107,2); đi tuần chỉ rời điểm đợi khi còn kịp về | có |
| `048884e` | luật LÕI 25 px của bom đang miễn, cả lõi C và bàn giả; hết "kẹt" oan ở hàng dưới cùng | có |
| `a9a78a1` | #52: hai thước cãi nhau thì tự xin tuyến khác; #54: đợi ở giữa ô mà vạch bên yên thì lên vạch | có |
| `1f123b9` | tuyến sát giờ được về giữa làn rồi chạy thẳng (060749 giây 113,67) | **có, là bản lô 28** |
| `ca4c0b5` | tay lái không nhích vào lõi; `Mang.dam_loi`; `KET_QUA_LAN` (tắt); sửa bàn giả | **CHƯA GHÉP** |
| `aa3ff01` | #68: phím định bấm vẫn sống ở biên sát giờ thì giữ, không đổi sang phím chỉ yên được một nhịp (cảnh 313, 56 ms thùng vỡ) | **CHƯA GHÉP** |
| `e8e73eb` | #60: bỏ sổ nhớ quãng lùi 30 ms; #61: tuyến không còn xuyên lõi 25 px qua góc rẽ, cả Python lẫn lõi C | **CHƯA GHÉP** |
| `4fb475f` | #67: lắc tại chỗ lúc ray lái, ba nguồn (xem dưới). **Mã cuối** | **CHƯA GHÉP** |

**Lô 28 đã đánh khi `1f123b9` CHƯA qua bàn cổng nào.** Script chạy cổng thiếu quyền thực thi nên không khởi động; tôi đã báo "bắt đầu chạy" mà không kiểm. Cổng chạy bù sau lô, xem bảng dưới.

### Luật lõi 25 px (`048884e`)
- Tôi đo lại độc lập trên 113 bản ghi: 27 lượt bị chặn, cả 27 dừng ở 25,0 px, lệch ngang lớn nhất 24,5. Khoảng 5 lượt đi qua với bom đã hiện từ 0,2 s chưa giải thích được. Ray coi hết là bị chặn.
- Bàn giả, bot tự thả bom, 100 cảnh: khung bị lõi chặn 4.446 → 6.

### Lô 28: ray báo "kẹt"
Chỗ quyết: `LaiRay._tuan`. Các đợt dựng lại được cùng một dạng: vạch dọc có tường ở trên và tia ở dưới, hai bên trống nhưng muốn sang phải băng qua giữa ô. CHOT 23/12 ~23:45 ghi cả "không đứng" lẫn "không vào giữa ô", ca này phải bỏ một. `KET_QUA_LAN = True` thì đi qua lại theo lối giữa hàng, log `la.cho = "ket_lan"`.

| Đoạn | Nhịp nhả phím, tắt | Bật |
|---|---|---|
| 020128 giây 48,2 (1,0 s) | 114 / 121 | **0** |
| 020722 giây 44,95 (0,9 s) | 49 / 110 | **0** |
| 020128 giây 121,5 · 87,6 | 3 / 46 · 2 / 66 | **0** · **0** |
| 020441 giây 141,3 (1,0 s) | 146 / 146 | 146 / 146: kẹt thật trong một ô |

020128 giây 139,8 và 020722 giây 142,9 dựng lại thì bản cũ cũng không kẹt, nên chưa kiểm được.

### `ray_loi_bom`
- Thật: tay lái nhích về vạch nằm trong lõi. Sửa ở `ca4c0b5`: 6 → 0 nhịp trên 5 đoạn của 020441.
- Giả: `_de_bom` của não cấm cả khi còn cách vạch 25 tới 15 px. Nên đổi sang `m.dam_loi(x, y, h)`.

### Đã duyệt 24/12 ~06:20 (cả hai BẬT từ `257521a`, xem mục 16)
1. `KET_QUA_LAN`: vạch cụt vì tường và tia thì đứng yên trên vạch, hay đi qua lại qua giữa ô?
2. `QUAY_GIUA_DOAN`: đích đổi thì có cho quay đầu ngay giữa đoạn không (mục 14)?

### #60, #61 (`e8e73eb`)
- #60: sổ nhớ cho kết quả khác tính mới 170 / 379 lần (`aa3ff01`) → 0 / 379.
- #61: tuyến xuyên lõi 70 / 2.754 → 0 / 2.753, cả hai lõi.

### #65: đi ngang trên vạch dưới sát lửa: không dùng được
Đứng đúng vạch dưới chồng 240 px². Lệch xuống 1,5 px: 288–299. 3,5 px: 352–360. 4 px: 368–375. Vượt 316 khi lệch quá khoảng 2,4 px. Thước vệt chấm phím xuống 468–480 vì một lần bấm ngắn nhất cộng trôi đã đi quá 6–8 px cần đi. Tính trên ba cảnh kẹt: 020128 giây 48,2 và 87,6; 020722 giây 45,0.

### #67: lắc tại chỗ (`4fb475f`)
Định nghĩa của Codex, đo bằng `do_lac.py`. Ba nguồn đã sửa:
1. Não hỏi `TheoRay.nhip` + `LaiRay.nhip` hai lần trong một nhịp. Lần sau `TheoRay` tính `t.doi` theo đoạn kế, rồi `LaiRay` trả `t.k` về đoạn cũ: nhịp nào cũng lùi một đoạn. Nay `TheoRay.nhip` trả `t.k` về đầu nhịp trước khi tính (`self.dau`). Ca R28c. **Bàn giả chỉ hỏi một lần mỗi nhịp nên không bao giờ thấy lỗi loại này.**
2. `GIU_LUI = True`: điểm đợi đổi thì chạy nốt chiều đang chạy.
3. `_len_vach` nhớ vạch đã chọn 60 ms. Ca R28b.

| Bàn giả, 5 hạt × 3 trận | Lắc | Đứng yên |
|---|---|---|
| `1f123b9` (lô 28) | 4,71 % | 0,41 % |
| chỉ 1 + 3 | 4,25 % | 0,47 % |
| 1 + 2 + 3 (**`4fb475f`**) | **3,65 %** | **0,29 %** |
| thêm giữ chiều lúc đi tuần (đã bỏ) | 3,52 % | 0,69 % |

Ca chồng ≥ 316: 12 → 7.

| Phát lại qua não `1b89389`, ba trận lô 28 | `1f123b9` | `4fb475f` |
|---|---|---|
| 107 đoạn 2 giây rải đều (103 chạy được) | 5,5 %, 58 đợt | 4,8 %, 40 đợt |
| các đoạn từng lắc trong trận thật | 15,3 %, 50 đợt | 15,0 %, 52 đợt |

Phát lại giảm ít hơn bàn giả nhiều; ở các đoạn từng lắc gần như không đổi.

Phát lại: `chay()` của `canh.py` nhận GIỜ TRẬN (`gio`), không phải `t` của bản ghi. Tôi từng đưa nhầm và ra kết quả "không lắc".

Còn lại:
- Khoảng 2/3 là lúc buộc phải đợi. Ở vài đoạn lớn nhất đã mở xem, quãng vạch an toàn chỉ khoảng 25 px, đi qua lại là thành lắc. Liên quan câu hỏi `KET_QUA_LAN`.
- 020722 giây 85,5 và 020441 giây 77,3: cửa của não bác phím bằng `ray_bit`, ray lùi khoảng 5 px rồi xin lại đúng phím đó. Đề nghị não giữ lời bác 0,2–0,3 giây hoặc đổi đích. Chưa thử.

### Cổng
| Cổng | `1f123b9` (chạy SAU lô 28) | `4fb475f` (mã cuối, chưa ghép) |
|---|---|---|
| Bảy bàn, 700 cảnh mỗi bàn: nhịp "bí mà tránh được" | 0 ở cả bảy | 0 ở cả bảy |
| Cảnh dính lúc đã bí (116v, 056, xấu, 116, 056v, t96, k4) | 2 / 2 / 4 / 2 / 5 / 5 / 3 | 2 / 1 / 3 / 2 / 2 / 2 / 4 |
| 187 cảnh qua não | dính 0, hết đường 2 (não `2b114d0`) | dính 0, hết đường 1 (não lô 28 `1b89389`) |
| Bot tự thả bom (`--tha`), 400 cảnh | bí mà tránh được 0, dính lúc đã bí 4 | 0, 4 |
| Lõi C so với Python (`so_loi.py`) | khác 0 / 26.826 | khác 0 / 10.078 |
| 5 hạt × 3 trận: chồng ≥ 316 | 12 ca | 7 ca |
| `kiem_api.py` · `kiem_ray.py` | | 69 đạt, 0 sai · 29 đạt, 1 sai (2c, có từ trước) |

`ca4c0b5`, `aa3ff01`, `e8e73eb` không chạy đủ cổng riêng; `4fb475f` chứa cả ba.

Bàn `do_doi.py` (bot tự thả, 100 cảnh), `1f123b9` → `4fb475f`: đứng yên 2,57 → 2,19 %; lắc 32,7 → 29,2 giây; đợi ở giữa ô 12,8 → 13,6 % thời gian đợi, chưa cải thiện.

Giờ (`4fb475f`, trận 100307, máy đang có việc nặng khác), ms p50 / p99 / lớn nhất: R2 0,46 / 1,62 / 2,62; R4 0,83 / 2,05 / 3,09; R6 0,31 / 0,70 / 1,11; R7 0,59 / 1,38 / 3,42. **Vượt mức lớn nhất cho phép:** R7 (1,5 ms) 11 / 2.470 lần, R4 (3 ms) 1 / 2.470 lần. Bản lô 28 cũng có R7 lớn nhất 2,69.

## 16. Hai luật người dùng duyệt 24/12 và phần ngoài đường (81, 82, 83)

| Commit | Nội dung | Công tắc |
|---|---|---|
| `c305d6d` | RAY-52: tắt "theo tiếp vạch đang lên" | (`aea5a10` thay bằng cách khác) |
| `257521a` | đích đổi thì quay đầu ngay giữa đoạn; vạch cụt hai đầu thì băng qua giữa ô | `QUAY_GIUA_DOAN`, `QUAY_XA`, `KET_QUA_LAN`, `VACH_CUT` |
| `aea5a10` | 81: mỗi lượt đợi chọn một vạch, giữ tới nơi | `LEN_LO` |
| `a7f49a3` | 82: đang lên vạch từ giữa ô mà đích đổi thì lên xong đã | `LEN_TRUOC` |
| `56bf509` | 83: đang đi tuần lúc đợi mà lệch vạch thì kéo về. **Mã cuối** | `DOI_SUA` |

### Quay đầu giữa đoạn
- Quay khi tới sớm hơn 60 ms. Không quay khi đang cắt ô, tuyến bậc 2, sân gấp, tuyến cứu.
- Vừa đảo chiều thì chạy đủ 22 px mới quay tiếp. Bỏ điều kiện này thì lắc 3,7 → 4,55 %.

### Vạch cụt hai đầu
- Điều kiện: phải đợi tia; hai phía của vạch cộng lại đi được dưới 26 px; ngang giữa ô; ô bên đi được 34 px và kịp về; không phải ô sắp thả bom.
- 26 px là cách hiểu của Claude, rộng hơn ca "đứng kẹt hẳn". Muốn đúng ca kẹt hẳn: `VACH_CUT = 0`.
- Kèm theo: điểm đợi là chỗ xuất phát mà thân đã rời quá 10 px thì vẫn giữ hẹn đợi. Trước đó hẹn bị xoá, thân chạy về rồi lại đi, lắc ±10 px.

### Số bàn giả, 5 hạt × 3 trận
| | `c305d6d` | `257521a` | `aea5a10` | `56bf509` |
|---|---|---|---|---|
| Ngoài đường, % giờ | 13,3 | 14,0 | 13,6 | 13,5 |
| Đứng yên % | 0,48 | 0,23 | 0,22 | 0,25 |
| Lắc % | 3,65 | 3,70 | 3,84 | 3,81 |
| Ca chồng ≥ 316 | 6 | 7 | 9 | 7 |

### Cổng của `56bf509`
| Cổng | `1f123b9` (lô 28) | `56bf509` |
|---|---|---|
| Bảy bàn × 700 cảnh: nhịp "bí mà tránh được" | 0 | 0 |
| Cảnh dính lúc đã bí, cộng bảy bàn | 23 | 24 (`4fb475f`: 16) |
| 187 cảnh qua não | dính 0, hết đường 2 (não `2b114d0`) | dính 0, hết đường 2 (não `1b89389`) |
| Bot tự thả bom, 400 cảnh | 0, dính lúc đã bí 4 | 0, 3 |
| Lõi C so với Python | khác 0 / 26.826 | khác 0 / 10.078 |
| 5 hạt × 3 trận: chồng ≥ 316 | 12 | 7 |
| RAY-52, lưới 80 giờ bắt đầu: lượt lắc quá 0,4 giây | 15 | 18 |

- **RAY-52 vẫn SAI:** 212222 giây 52 lắc 0,76; 060434 giây 121 lắc 0,50. Dính 0.
- **Nhịp nhả phím ở đoạn kẹt** (lô 28 → nay): 020128 giây 48,2: 114/121 → 1/121; 020722 giây 45,0: 49/110 → 0/115; 020441 giây 141,3: 146/146 cả hai (nhốt thật).
- **Trên đường khi phát lại 103 đoạn** (`257521a` → `56bf509`): 78,1 → 78,0 %. 81 + 82 + 83 không làm số này tăng.
- **Đợi ở giữa ô**, bàn bot tự thả 100 cảnh: 13,6 % (`4fb475f`) → 20,0 % thời gian đợi. Chưa tách phần do luật băng qua giữa ô.

| Phát lại ba trận qua não lô 28 | `1f123b9` | `56bf509` |
|---|---|---|
| 103 đoạn rải đều: lắc | 5,5 %, 58 đợt | 4,2 %, 30 đợt |
| Cùng các đoạn đó: đứng yên | 2,46 giây | 1,54 giây |
| Các đoạn từng lắc trong trận thật: lắc | 15,3 %, 50 đợt | 15,8 %, 54 đợt |
| Các đoạn từng lắc: đứng yên | 1,54 giây | 0,82 giây |

### Đã thử, không dùng
- Chỉ sửa lệch vạch khi đoạn thẳng còn ≥ 24 px (thay 12): đổi trục 6,8 → 6,4 lần / giây nhưng ngoài đường 13,6 → 14,6 %.
- Đi tuần tiếp khi đã quá mép: đứng yên tăng.
- Lùi theo trục kia ở giao điểm; giữ tuyến cũ khi chỗ đợi mới hẹp: không đổi gì ở cảnh cần sửa.

### Nợ
- **Vạch song sinh** (nhích 6 px qua kẻ cột): 0,54 lần / giây, 4,2 giây trên 381 giây thật. Tối đa khoảng 1 điểm.
- **`_qua_o`** cho đi thẳng giữa ô ở ô có vạch cụt một đầu: 5,3 giây trên 186 giây phát lại, chưa tách phần hợp lệ.
- **Đoạn đầu tuyến không gấp ở giữa ô:** 7,2 giây trên 186 giây.
- **020128 giây 87,2:** ô có bốn phía cháy hoặc sắp cháy, vẫn lắc giữa ô khoảng 0,5 giây.
- **212222 giây 59,4:** lên vạch rồi quay ra. Chưa đo lại riêng sau 81.
- **R7 (`phim_song`)** vượt 1,5 ms: 11 / 2.470 lần ở `4fb475f`.
- `kiem_ray` ở `56bf509`: 30 đạt, 1 sai (2c, có từ trước). Ở `257521a` ca 2b cũng sai (3 / 40 hạt, mức 2), nay đạt lại.
- Script đo dùng tạm (đếm nhích, ngoài đường qua não, lưới 80 giờ) nằm ở thư mục nháp, chưa vào git.
