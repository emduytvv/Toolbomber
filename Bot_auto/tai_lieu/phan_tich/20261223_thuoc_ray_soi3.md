**Soi thước "đi theo ray" vòng 3 (vòng cuối) · 23/12/2026** · agent Opus high soi thay Codex, khác người viết.
M = `do_dac/thu_nua_o/di_ray/do_ray_nhap.py` @6db5960 (cây hiện tại không lệch). Tự chạy lại: tự kiểm đúng hết; bảy trận ra đúng số báo cáo sửa 2. Bot ray = `ray_goi1b/b16`, hạt 1 trừ khi ghi khác. Script soi: `/private/tmp/claude-501/s/072625228524/scratchpad/soi3/` (`so_soi3.py`, `doi.py`, `ca.py`, `giadinh.py`, `cuoi.py`).

## 1. Phát hiện ĐÚNG của vòng 2
- **19 HẾT.** 040723 giây 106,616 · 041037 giây 55,174 · 100621 giây 51,659 và 78,092: cả bốn ra "Đinh xịt", không còn hưởng lý do Đinh.
- **20 HẾT.** 040409 giây 143,201 và 095952 giây 39,224 không còn khúc rời (khúc kế bắt đầu 143,357 và 39,375). 095952 giây 146,415 = kẹp 39,1 px + chân vào / ra 31,0 và 28,2 px.
- **21 HẾT.** Vệt tự dựng ca 1: đúng tâm và rời sớm 2,4 px ra "cắt đúng"; vòng ngược 5 px ra "dài quá"; muộn 2 px in khung đè 2 px; Q cháy in tia 480 px². Còn sót: muộn 4,4 px ra "lệch sát mép" nên 4,4 px đè ô chặn không được in (phát hiện 34).
- **23 HẾT ca gốc** (7 px rồi đứng 10 s ra THIẾU MẪU). Cửa 40 px rất thấp: 45 px rồi đứng 10 s vẫn "0 lỗi", 100 %. Phải chặn bằng số phụ (câu 2).
- **24 HẾT.** Lắc 12 px: 96,5 % px lặp cạnh. Vòng vuông: 94,6 % px lặp, 8 ô / 10 s.
- **25 HẾT.** 100621 giây 126,841 = "hết trận", dư 1,070 s, món 80 px. Tổng các phần lệch 0,000 s ở cả bảy trận.
- **26 HẾT phần in riêng, CÒN gốc**: 100621 giây 55,216–56,584 (449 px) chạy ở x = 320,3, tức NGAY trên đường kẻ cột. Xem phát hiện 30.
- **27 HẾT.** Việc giữa ô, Bóng, Đinh xịt đều có dòng giây riêng. **28 HẾT**: nạp với đường dẫn `cham/do_ray.py`, tự kiểm sai 0.
- **8 (ca thêm) HẾT.** D → O → D băng ngang 34 px ra "kẹp", thử thêm ở cột khác cũng đúng.

## 2. Số chính
| Số | Tử / mẫu | Lô 26 | Lô 27 | Ray | Trả lời câu gì |
|---|---|---:|---:|---:|---|
| 3a có đường | px trong dải cũ / px chỗ có đường theo hướng chạy | 27,9 | 51,0 | 80,4 | lúc CHẠY có ở dải rộng không |
| 3a mọi px | như trên / mọi px | 25,6 | 48,0 | 78,1 | như trên, tính cả chỗ hẹp |
| 3b có đường (dọc · ngang) | px sát vạch cố định / px chỗ có đường | 25,9 (28,4 · 23,5) | 45,7 (57,8 · 29,6) | 77,0 (83,0 · 67,8) | lúc CHẠY có sát vạch không |
| 3b mọi px | như trên / mọi px | 23,8 | 43,0 | 74,8 | như trên, tính cả chỗ hẹp |
| PHẦN trên đường | giây giữa các khúc rời / giây pha đánh | 24,6 | 44,4 | 75,0 | thời gian, có trễ 6 px |
| `do_buoc2` dòng 0 | giây trong dải cũ / giây có đường, trừ hai ô cùng cháy | 28,0 | 51,4 | 78,8 | đích > 75 % ngày 22/12 |
| **ĐỀ XUẤT** | giây ở đúng vạch / MỌI giây pha đánh | **24,5** | **45,3** | **77,4** | 100 giây đánh có mấy giây trên đường |

(Bảng có sẵn ghi 3b của ray là 76,9; tôi ra 77,0 vì miễn bom theo khung 40 như M, `do_goi1.py: mang` còn miễn theo thân.)

**Đề xuất: "% thời gian trên đường nâng cao = trong 100 giây đánh nhau, bot có bao nhiêu giây ở đúng trên đường (đứng trên đường hoặc chạy dọc theo nó; băng ngang qua thì không tính)."**
Cách tính: từng cặp mẫu của M, P trong dải b của đường có thật; hướng = trục dịch nhiều hơn trong ±40 ms, dưới 1 px là đứng; đứng thì đường nào cũng tính, chạy thì phải cùng trục; dải dọc 14,5–20 px (đã sửa 30), ngang 6,2–10,8 px. Mẫu số không trừ gì.
- **Vì sao theo giây, chia cho tất cả:** số theo px không thấy lúc đứng. Vệt giả chạy vạch 1,2 s rồi đứng giữa ô 8 s: 3b = 95,9 %, số đề xuất 13,1 %. Không trừ lý do nào thì xếp nhãn sai hay thêm lý do không làm đẹp được số.
- **Không dùng dòng 0:** dải ngang 6,2–16 px rộng hơn đường cố định người dùng chốt 13:05, và nó trừ lúc hai ô cùng cháy, điều người dùng đã bác 12:15.
- **Buộc đi giữa ô (kẹp, cụt, cắt góc), nhặt, Đinh:** tính là KHÔNG trên đường, in cạnh bên dòng "được phép rời": 7,5 / 4,5 / 4,0 % giờ. Trần thật vì vậy khoảng 95 %, không phải 100.
- **Đứng đợi:** trên vạch thì tính, giữa ô thì không. **Lệch sát vạch:** không tính, in riêng: chạy song song lệch dưới 3 px 8,1 / 12,5 / 8,9 % giờ, lệch 3–6 px 7,6 / 7,0 / 3,1 %. **Phá thùng:** ngoài số này (chỉ tính khi còn ≤ 14 thùng); `do_buoc2` cho pha đó 17,1 / 14,9 %, nên ghi một dòng riêng.
- **Vẫn gian được:** đứng yên hoặc lắc 12 px trên vạch đều 100 %. Chặn bằng hai số phụ đã có, không được tệ hơn lô 27: **% giờ ở liền một ô > 0,3 s** (23,5 / 17,5 / 10,0) và **số ô khác nhau mỗi 10 s** (37 / 41 / 45). Hạ máy, bảng món và nối không tụt chặn phần còn lại. "% px lặp cạnh" không phân biệt được (28,0 / 31,0 / 33,9), chỉ để tham khảo.

## 3. Dựng lại 25 khúc "không lý do"
- **Lô 27: 10 / 10 đúng. Lô 26: 5 / 5 đúng** (hạt 303, 304). Không thấy khúc nào đủ lý do mà bị bỏ sót.
- **Bot ray: 7 / 10 đúng, 2 sai, 1 tranh cãi** (hạt 305). SAI: 100307 giây 126,75 là cắt đúng một ô nhưng lên bằng x = 240,2, rơi vào khe của phát hiện 30; 095952 giây 142,17 là cắt đúng sau khi trôi 2,1 px khỏi dải ngang. Tranh cãi: 100621 giây 49,06 ray chạy lố giao điểm 8,5 px, bom ở ô chéo vừa cứng lại, cắt qua tâm 22,3 px nhưng ngược chiều bảng; cả ba trận hạt 1 chỉ có một ca như vậy.
- Số khúc "không lý do" vì thế còn báo oan bot ray. Số đề xuất không dùng nhãn nên không bị.

## Phát hiện
- **29 · NẶNG** | M:41, 745 | "[SỐ CHÍNH]" vẫn gắn vào "ô trên đường / lần rời", trái chốt 16:00, và chưa có dòng nào in số theo giây ở đúng vạch. Sửa: thêm dòng đề xuất ở đầu bảng, chuyển nhãn sang đó, sửa hai ca tự kiểm dùng nhãn (M:971, 1143).
- **30 · NẶNG** | M:76 | Hai vạch dọc cách nhau 6 px, mỗi dải ±2,5, nên hở 1 px ngay trên đường kẻ (x = 40k ± 0,5) bị tính là ngoài đường. Bot ở đó 1,9 / 3,0 / 3,7 % giờ. Lấp khe: số đề xuất 23,7 → 24,5, 43,3 → 45,3, 74,5 → 77,4. Sửa: `cot=(14.5, 20.01)` cho dải b, thêm ca x = 320,3.
- **31 · NẶNG khi báo cáo** | `goi1b_thuoc_sua2_h1.txt`, CHOT.md:93 | 76,9 % của bot ray là hạt 1, hạt TỐT NHẤT trong 5. Trung bình 5 hạt: 3b 74,5; số đề xuất **74,5** (72,5–77,4). Bot ray lại chưa nối, chưa nhặt, chưa dùng món, nên đây là mức tham khảo, không phải dự báo lô 28. Báo người dùng trung bình 5 hạt.
- **32 · VỪA** | M:257–279, 587–604 | "PHẦN trên đường" cần chạy 6 px dọc vạch mới nhận. Bước vuông góc vào vạch rồi đứng 5 s: PHẦN 10,8 %, số đề xuất 97,3 %. Trận thật mới 0,7–1,1 % giờ, nhưng lô 28 thả bom ngay trên đường nên sẽ tăng. Đừng lấy PHẦN làm số chính.
- **33 · VỪA** | M:76 | Số chính nhạy với bề rộng dải: nới thêm 3 px thì lô 27 từ 45,3 lên khoảng 57,8. Khoá dải và `PHIEN_BAN` trước lô 28, sau đó không đổi; đo lại lô 26, 27 bằng đúng bản khoá.
- **34 · GỢI Ý** | M:765–766 | In khung đè ô chặn cả cho khúc "lệch nhỏ" ở góc thiếu ô.

## 4. Đủ để chép vào `cham/` chưa
**CHƯA, còn hai việc NẶNG trong code: 29 và 30** (vài dòng, cộng ca tự kiểm: đứng trên vạch, chạy vạch rồi đứng giữa ô, vào vạch vuông góc rồi đứng, x = 320,3). Xong thì chạy lại bảy trận phải ra 24,5 / 45,3 rồi chép; không cần soi vòng nữa nếu ra đúng. 31 là việc báo cáo, 33 là kỷ luật khoá bản.
Cần người dùng: đích > 75 % đặt trên dòng 0 (dải rộng). Giữ 75 trên số mới thì khó hơn: bot ray 5 hạt mới 74,5.

## GẠT RA NGOÀI
- Trận thật có bot ray: chưa có. Mọi số ray là mô phỏng trên sân của lô 27, gồm cả bom của bot thật.
- Số đề xuất tính bằng script soi, chưa nằm trong M; người sửa phải tự viết lại và đối số.
- Không soi thiết kế, não, `ray.py`, luật va vật. Không kiểm được ai nhặt món ở máy chủ.
- Dải ngang 6,2–10,8 px có đúng là an toàn với tia hay không: lấy theo số đã đo, không đo lại.
## KẾT LUẬN
**(B) Giữ bản sửa 2, sửa thêm 29 và 30 rồi mới chép vào `cham/`.** Phát hiện vòng 2 đã hết, trừ gốc của #26 (= 30).
<!-- DU -->

## Phán quyết Claude chính (23/12 16:25)
Cách kiểm: đọc bảng mục 2 và đối chiếu với `do_dac/ban_ghi/goi1b_thuoc_sua2_h1.txt` (3b ray 76,9 so với 77,0: khớp, chênh do miễn bom theo khung); phép thử vệt giả "chạy vạch rồi đứng giữa ô 8 giây" (95,9 % theo quãng, 13,1 % theo giây) đúng với cách tính của hai số. Không tự dựng lại 25 khúc.

- 19–28 và ca thêm của 8: nhận là HẾT như nêu.
- 29. ĐÚNG. Số chính của thước đổi theo chốt người dùng 23/12 ~16:00.
- 30. ĐÚNG. Khe 1 px ngay trên đường kẻ cột là lỗi của thước (hai vạch dọc cách nhau 6 px, điểm giữa không được rơi ra ngoài cả hai dải); sửa như đề xuất.
- 31. ĐÚNG. Từ nay báo số bot ray là TRUNG BÌNH 5 hạt kèm khoảng, và luôn ghi "chạy thử, chưa nối, chưa nhặt, chưa dùng món".
- 34 (4,4 px đè ô chặn không được in): ĐÚNG, mức vừa, sửa cùng lượt.

**Quyết về số chính (không hỏi lại người dùng; họ đã nói "tập trung check cái % trên đường ray"):** số báo người dùng là **"% thời gian trên đường nâng cao" = trong 100 giây đánh nhau bot có bao nhiêu giây ở đúng trên đường** (định nghĩa mục 2; mẫu số là mọi giây pha đánh, không trừ lý do nào). Nền: lô 26 = 24,5; lô 27 = 45,3; bot ray chạy thử gói 1b = 74,5 trung bình 5 hạt (72,5–77,4). In kèm: "được phép rời" (kẹp, cụt, cắt góc, nhặt, Đinh) theo % giờ; hai số chặn gian: % giờ ở liền một ô > 0,3 s (lô 27: 17,5) và số ô khác nhau mỗi 10 giây (lô 27: 41), không được tệ hơn lô 27. Đích: người dùng đã đặt tạm > 50 % (23/12 ~04:05) và gốc > 75 % (22/12) trên dòng 0 của `cham/do_buoc2.py` (dải rộng hơn: lô 27 = 51,4); ở lô 28 báo CẢ HAI số cạnh nhau và nói rõ số mới chặt hơn; không tự đổi đích.
Bề rộng dải khoá từ bản này (dọc 14,5–20 px quanh giữa cột, tức ±2,5 quanh vạch 17 cộng phần lấp khe; ngang 6,2–10,8 px): đổi dải = đổi thước, phải đo lại nền.

Gạt ra ngoài: nhận như báo cáo.
Kết luận (B): NHẬN. Giao người viết thước sửa lượt 3 (29, 30, 34, bốn ca tự kiểm mới, hai khúc cắt đúng của bot ray bị xếp sai); chạy lại bảy trận phải ra 24,5 / 45,3; xong thì Claude chính chép thành `cham/do_ray.py`, không soi thêm vòng nữa (đã đủ ba vòng).
