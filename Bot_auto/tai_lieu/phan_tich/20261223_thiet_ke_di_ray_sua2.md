# Sửa thiết kế đi theo ray HLM36 sau soi vòng 2 · 23/12/2026

Người làm: agent Claude Opus high, thay phiên Codex hết lượt. Đề: `tai_lieu/de_bai/codex_sua_thiet_ke_di_ray2.txt`. Bản để so: `tai_lieu/thiet_ke/di_theo_ray.md` ở `5dab785`. NỀN đã đọc: `bot-auto` ở `3d19e2e`; `git diff 12dc93c bot-auto -- nao_pro nao mon` rỗng. Chỉ sửa văn bản. Không chạy não, không chạy bàn kiểm, không đụng game, không commit, không đọc cây `.claude/worktrees/`.

**Kết quả: cả 9 việc xong.** Chưa ai soi lại. Các chỗ CHỜ NGƯỜI DÙNG và CHỜ SỐ GÓI 1b vẫn để mở như đề yêu cầu.

## Diff theo mục

`git diff --numstat 5dab785`: 630 dòng thêm, 247 dòng bỏ. Tệp từ 553 lên 936 dòng.

| Mục | Dòng mới | Thay đổi |
|---|---|---|
| Mở đầu, phần A | 1–47 | A2–A7 sửa lời; thêm một dòng vật cản ở A3; nêu hai câu chờ chọn ở A6. A1, A8 giữ nguyên. Phần A dài 43 dòng. |
| Đầu phần B | 48–54 | Nói rõ NỀN, nhãn [GÓI 1] và CHỜ SỐ GÓI 1b. |
| B1 | 56–147 | Viết lại theo số đo. |
| B2 | 149–211 | Dòng khúc cắt; dư 30 ms; bảng chờ / trú; quãng giữ phím. Các phép tính diện tích giữ nguyên. |
| B3 | 213–298 | Bốn bậc sân, bốn câu trả lời, sổ chờ, luật dừng, thứ tự việc khi giờ có hạn, dấu sân, số CPU gói 1. |
| B5–B6 | 303–338 | Điểm chốt khi cắt, thứ tự chọn nhịp, hai kiểu sửa lệch, giữ phím khi cắt. |
| B7 | 340–637 | Thêm B7.0, B7.7, B7.8. Viết lại B7.1, B7.6. Sửa B7.2–B7.5. |
| B8–B9 | 639–711 | 46 dòng theo NỀN, bỏ dòng của `di_khe.py`. Thêm luật đồng hồ. |
| B10–B12 | 713–891 | Cột gói 1, đích, sàn lô 21, bật khoá, bộ lọc, 30 ca RAY, rủi ro, tái lập số. |
| Phụ lục, lịch sử | 893–936 | Đổi số dòng mã sang NỀN. Thêm mục “Thay đổi sau soi vòng 2”. |

## Từng việc làm thế nào

1. **B1 theo số đo: xong.** Tách ba thứ: thân 32 × 15 chỉ cho tia, khung 40 × 40 chỉ cho vật, P cho ô bom. Bảng cắt mới tính tay: ca 1, 3 = 17 + 8,5 = 25,5 px; ca 2, 4 = 17 + 31,5 = 48,5 px; ở 333 / 290 px/s là 77–88 và 146–167 ms. Cả khúc chỉ có một lần đổi phím.
2. **Hệ quả: xong.** B2, B3, B5, B6, B7.3, B10. Điểm rời so với G nay sớm 8,5 / 31,5 / 17 / 17 px (trước là 8,5 / 11,5 / 17 / 17).
3. **Nền: xong.** Mọi file:dòng ở B7–B9 lấy lại từ NỀN. Danh sách phải chép ở B7.8.
4. **Nối não: xong.** Từng câu 31–39 có đặc tả và ca RAY. Cách cắm: thay lớp sân (`SanRay`) để hai mươi nơi hỏi đường tự chuyển sang ray, thay vì sửa từng nơi.
5. **An toàn: xong.** B2, B3, B7.1–B7.3.
6. **Chọi nhau: xong.** B3, B5, B6, B7.6.
7. **Năm chỗ của gói 1: xong.** Phán quyết ở B6, B7.6, B1; số ở B1, B2, B3, B10, B11, đều ghi là chạy thử ngoài não.
8. **B10–B12: xong.**
9. **Phần A: xong.**

## Tự kiểm

- Script đọc mọi dẫn chiếu dạng tệp kèm số dòng rồi mở đúng commit (`3d19e2e`, riêng B7.8 là `76d4c56`): 333 số dòng, không số nào ngoài tệp hay sai tên tệp. 81 cặp “tên hàm + dòng khai báo” khớp. Chín cặp còn lại là dòng bên trong hàm hoặc nơi gọi, đã xem tay.
- Các tên `_can_goc`, `_cham_duoc`, `_duoi_chay`, `_kip_goc_hai`, `_luat_khe_cu` chỉ có ở `76d4c56` và đều được ghi như vậy. `_mau_ray`, `_quyet_ray` là tên đề xuất.
- `git diff --check` sạch.
- Phép tính mới, tính lại bằng máy: 23/333 = 69 ms; 24/333 và 24/290 = 72 và 83 ms; 11 + 333 × 0,018 = 17,0; 11 + 333 × 0,0345 = 22,5; 240 + 32 × 1,5 = 288; 285 + 15 × 1,5 = 307,5; 0,08 × 333 = 26,6.
- KHÔNG kiểm được: đặc tả có chạy được không. Chưa có dòng code nào.

## Bảng đối chiếu phát hiện → chỗ đã sửa

| Phát hiện | Mục, dòng | Cách xử lý |
|---|---|---|
| #6 | B3 220–234 | `moi_nhip` chỉ dựng sân đủ trễ; `ha_tre` riêng, chỉ sau HẾT LỐI. |
| #11 | B7.3 507; RAY-24 | Giữ cách đếm sáu bước; thêm điều kiện có đường ray thật trên mọi sân thử. |
| #12 | B8 641, 699; RAY-25 | Ghi rõ ca gốc không tự kiểm được ray; đo giờ bấm thật. |
| #15 | B3 288–298; RAY-07 | Mỗi nhịp duyệt sẵn một hướng thoát, bỏ Space, dành giờ cứu trước. |
| #17 | B3 251–255; RAY-06 | Chân trời, luật gộp lượt, trả KHÔNG TỚI. |
| #18, C72 | B7.0 344–372, B7.1 404 | Ray cấp `kq` trước `_chon`, nên cửa lọc ở 819–821 lọc theo ray. |
| #19 | B7.1 423–439; RAY-16 | Sổ nháp; suất và số ngẫu nhiên chỉ mất khi gửi được. |
| #20 | B7.1 415–421, B7.8 dòng `_cham_duoc`; RAY-17, 23 | Mỗi cách cứu thử một lần; bỏ lối trả sớm khi có khiên. |
| #22a | B7.6 575–580; RAY-22 | Chỉ giữ vòng khi có một vệt liền tới → bấm → thoát. |
| #30 | B11 792–804 | Nền 347 ca; tên ca kèm commit; so từng tên. |
| C74 | B1 132–141, B7.5 561, B10 | Viết cả hai cách. Chờ người dùng. |
| C76, 42 | B7.3 489–497; RAY-21 | Tuổi mẫu thật + 30 ms; phím cũ nhả từ 0 tới 28,5 ms; xét mọi ô có thể rơi. |
| C80 | A8, B7.6 582–586, B11 | Cách làm khi chưa có gốc, hết suất. Chờ người dùng ở gói nối. |
| C82, 45 | B6 326–335; RAY-05 | 1,5 px sửa ngay để sống; 2,4 px và 36 px để bám vạch; định nghĩa “lệch kéo dài”. |
| C89 | B7.6 586, B10 | Tách chờ có mã khỏi lặp hai ô. |
| 31 | B7.1 376–393; RAY-10, 11 | Ai nhận ở nhịp 15 → 14, từng thứ đang dở, đổi trận, móc trú. |
| 32 | B7.1 398–403; RAY-12, 13 | `_mau_ray` là nơi duy nhất cập nhật; danh sách huỷ nhịp nhẹ. |
| 33 | B7.0, B7.1 404–412; RAY-14, 15 | `KetQuaRay`; nối tiếp khi `sach` rỗng; bắt `HetLoiNem` ở ba chỗ. |
| 34 | B7.5 530–547 | Bảng từng nhánh của `_huong0`; mốc nhặt hụt. |
| 35 | B7.1 423–451 | Thứ tự ưu tiên, một lần duyệt mỗi cặp, biến phải chụp. |
| 36 | B7.7 588–607; RAY-18 | `da_gui` cuối `VongPro.xu_ly`; mất phím thì bỏ dự báo trôi. |
| 37 | B7.6 565–573; RAY-26, 27, 28 | `VongNoi` giữ lịch; bỏ ba chỗ 14 / v; một phím đầu chung. |
| 38 | B8 641, B11 815–848 | 30 ca RAY. |
| 39 | B7.2 460–474; RAY-20 | Truyền sân; giờ hiện và chủ bom; dựng lại cả chuỗi; 50 và 250 ms. |
| 40 | B5 307, 312 | Lọc sống → vào đúng vạch → muộn nhất. |
| 41 | B2 180–191, B3 249; RAY-09, 29 | Dư 30 ms cả ở điểm đi qua; quãng giữ phím; sổ chờ. |
| 43 | B3 220–234, 288–298 | Bốn bậc sân; kiểm sống không bị ngân sách cắt. |
| 44 | B1 77–121, B2, B3 241, B5 306, B10 729–732 | Cập nhật theo luật đo; tách “dài quá” khỏi “sang ô thứ hai”. |
| 46 | B6 323, B7.6 584, B10 | Không nhả hết phím; bỏ vòng 2 × 2 mặc định; tách ba nhóm đợi. |
| 47 | B10 743–744, 762 | Mốc 6 và 40 ghi CHƯA BẢN NÀO ĐẠT. |
| 48 | B10 745, 754–755 | > 75 %; sàn lô 21; giây về 14 thùng. |
| 49 | B11 779–790 | Bảy bước bật khoá. |
| 50, 51 | B11 792–804 | Lệnh có SO NỀN; việc còn thiếu của thước ghi là của Claude chính. |
| 52 | B12 879–884 | Năm điều để tái lập. |
| 53 | A2–A7 | Đã khớp phần B. |

## Phải chép từ `thu-di-khe-2` (chi tiết ở B7.8)

Dòng là của `76d4c56`. `cua_pro.py`, `nua_o.py`, `mon_danh.py`, `nao/`, `mon/` giống hệt NỀN.

1. `_cham_duoc` (`nao_pro.py:1252–1264`, gọi ở 1206) + `cham.duyet_duong` + 6 ca. Phải sửa chỗ trả True sớm khi có khiên.
2. `keo_px` (`duong_nc.py:665–671`): game kéo về giữa làn. Viết lại theo luật đo.
3. `_duyet_keo` (`di_khe.py:107–127`).
4. Phím dự phòng qua đủ cửa (`di_khe.py:158–182`).
5. So đi tiếp với sửa lệch khi dư mỏng (`di_khe.py:75–104`): chỉ nghĩa vụ.
6. `CAN_LAU` 0,15 s và không căn khi mẫu dài, tốc vừa đổi (`di_khe.py:21,156,197,235,248`).
7. Phanh trước ranh (`di_khe.py:198–211,236–238`).

KHÔNG chép: `_kip_goc_hai` và phần của nó ở `_lech_chon`, `_ke_hoach`; `duong_co_khe` có `lech`; `_can_goc`, `_du`; `huong`, `LAC`, `_duoi_chay`; các ca bàn tay đã sửa; `cham/` (bản đó cũ hơn NỀN).

## CHỜ NGƯỜI DÙNG

1. Thứ tự gói A hay B (B11).
2. Đường cụt: đi thẳng qua giữa ô, hay đổi sang đường bên kia (B1). CHOT.md:135 (22/12) đã có lời gần đúng câu này: giữ đường ngắn nhất, chọn đường đi nửa ô được trong các đường bằng nhau, chỉ đi giữa khi mọi đường ngắn nhất đều sát vật. Nên đưa lời đó ra khi hỏi.
3. Khoan, đẩy thùng, Lò xo, `ra_kip` bắt đứng giữa ô: miễn và đếm riêng, hay tính lỗi (B7.5).
4. Mức đích: số ô mỗi lần rời vô cớ, đổi hướng mỗi giây, đoạn thẳng (B10).
5. Hai câu A8, hỏi ở gói nối.
6. Mượn game để thử tay lái khúc cắt và bom lăn (B11).

## CHỜ SỐ GÓI 1b

Giờ tính p50 / p99 / lớn nhất; giây đợi tách ba nhóm; hai ca 38,29 và 173,73; thời gian chừa cho mỗi lần kéo; bù phím 1,5 / 2,7 px; số lần cắt sang ô thứ hai và hai lần cắt liền; số ca chồng ≥ 316 px². Tên hàm của `ray.py` cũng lấy theo bàn giao 1b.

## Rủi ro không phép lọc nào bắt được trước trận thật

Bảng ở B11 (859–873). Tóm tắt: máy phản ứng với bom và đường đi mới; bot đi đều nên dễ bị đoán và chặn đầu; bom hiện trễ hoặc lệch ô khi P chỉ cách ranh 3 px; máy chủ chấm trúng ở chỗ cũ trong khi biên chỉ 2–2,4 px; kéo và trượt thật khi phím trễ; bom lăn; phím bị nuốt; giờ tính lúc chơi thật; bộ chọn việc đổi thói quen khi giờ tới đến từ ray; nhặt, chạm, ném từ trên vạch; đấu 1 với 1.

## Thay đổi ngoài đề

Không sửa tệp nào ngoài bản thiết kế và báo cáo này. Trong bản thiết kế có mấy lựa chọn kỹ thuật mà đề không nêu sẵn, cần Claude chính duyệt:
- Cắm ray bằng lớp sân `SanRay` thay vì sửa hai mươi nơi gọi.
- Lối thoát sau khi thả phải tới một ô SẠCH theo cách cũ, không tính chỗ trú một bên cháy. Giữ như NỀN cho an toàn, nhưng có thể làm nối ít đi.
- Không mở thả lệch mới trong pha đánh. NỀN đang bật thả lệch, nên quả cuối có thể bớt sát.
- Mốc nhặt hụt và mốc 50 ms để nhận cùng một đợt tia không rõ nguồn là suy luận, chưa đo.
- Phải được phép sửa `nao_pro/vong_pro.py` ở gói nối não.

## Lỗi mới thấy, KHÔNG tự sửa code

1. `_noi_tiep` và `_tru_song` đòi `_tron()`, mà công tắc `tron_diem` ở NỀN đang TẮT. Hai hàm này hiện không bao giờ có tác dụng. Thiết kế đã ghi điều kiện mới cho ray.
2. `xoa()` không xoá `q_cu`, `cho_tha`, `giu_mat` khi đổi trận.
3. Nhiều cảnh mà thiết kế và các báo cáo soi bảo “canh” không có ca bàn tay nào ở NỀN: 145019, 150751, 132359, 153220, 070605, 114418, 130312. Mới có ca RAY cho 132359. Các cảnh còn lại phải dựng riêng hoặc chấp nhận không canh.
4. `mon/thong_so_mon.json` `ngang_len` = 9,5 px có vẻ sai, số đo cho khoảng 16.
5. `keo_px` ở `76d4c56` bỏ qua mép cột, trái luật mép sân như tường.
6. CHOT.md:98 hạ đích nửa ô tạm còn 50 % (23/12 ~04:05). Đề bảo ghi “> 75 %”. Tôi ghi cả hai.

## Điều còn lo

- Gói nối não lớn và chưa có code nào chứng minh cách cắm chạy được. Ước lượng: sửa khoảng 40 hàm sẵn có (`nao_pro.py` ~21, `cua_pro.py` ~9, `vong_noi.py` ~9, `vong_pro.py` 2), thêm khoảng 11 hàm và lớp mới, và 46 hàm ở B8 thôi được dùng trong pha đánh.
- Rủi ro nhất: (1) giờ tính, vì mỗi lần thả hỏi đường nhiều lượt trên nhiều sân thử, mỗi lượt nay là một lần ray tìm, cộng việc dựng lại cả chuỗi nổ; (2) sổ nháp, sót một biến là sai suất hoặc có bom ảo; (3) giờ nối, vì đổi cùng lúc cách tính giờ tới, tư thế bấm và bỏ thả lệch.
- Bản thiết kế dài 936 dòng. Người dựng nên đọc B1, B3, B7.0–B7.2 trước.

## Việc còn dở

Không còn việc nào của đề. Cần soi vòng 3 bởi người khác, và điền số khi gói 1b nộp.

<!-- DU -->
