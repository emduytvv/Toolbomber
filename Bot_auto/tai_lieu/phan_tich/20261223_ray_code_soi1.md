# Soi code `ray.py` + `lai_ray.py` vòng 1 · bản `27ff8c1` · 23/12/2026 · agent Opus high soi thay Codex

**KẾT LUẬN: (B) giữ cách làm, nhưng CHƯA được nối vào não.** 9 NẶNG, 8 VỪA, 3 GỢI Ý. Phép tính tia tĩnh đúng; lỗi nằm ở chỗ thân KHÔNG đi đúng tuyến (game kéo, trượt, trôi, đứng đợi) mà `kiem` vẫn báo sống.

**Cách soi.** Chép bản `27ff8c1` ra thư mục tạm, tự viết ca nhỏ và một bàn thử ngẫu nhiên: sân có tường / thùng, bom hiện dần (ngòi 2,975 s, nổ lây), đích đổi liên tục, phím trễ theo phân bố đo được, mỗi cảnh 5 giây. Thân đi bằng `mo_phong.Than` (luật va vật 23/12). Script: `/private/tmp/claude-501/s/072625228524/scratchpad/soi/` (`t1`–`t10.py`, `fz2.py` = bàn thử, `v.py`, `t5*.py` = xem từng nhịp).

| Bàn thử (lịch báo sớm hơn tia thật) | Cảnh | Dính lúc ray đã báo "bí" | Dính lúc ray vẫn báo SỐNG |
|---|---|---|---|
| sớm 116 ms (như ca tay của người viết) | 700 | 4 | 1 |
| sớm 56 ms | 700 (cùng cảnh) | 5 | 3 |
| sớm 116 ms, phím trễ tới 4 khung | 700 | 4 | 4 |
| sớm 116 ms, tốc não = 0,96 tốc thật (như não đang dùng) | 600 | 1 | 1 |
| sớm 0 ms (chấm đúng khoảng ray hứa tránh) | 700 | 16 | 30 |

9 ca "vẫn báo sống" ở bốn dòng đầu: 8 ca là phát hiện 1, 1 ca (455) là phát hiện 3; đã xem từng nhịp cả 9 ca. Đây là sân dựng, không phải tỷ lệ của trận thật.

## NẶNG
1. **Game KÉO thân vào hàng đang cháy khi lố qua giữa ô.** `ray.py:438–448` (`truot`), `:698–700` (`_dung_duoc`), `:778`. Code chỉ tính TRƯỢT (ô trước chặn), không tính KÉO (ô trước trống, ô chéo phía lệch bị chặn). Ca: đứng đường dưới ô (10,5), hàng 5 cháy, bom ở (11,6): tuyến kết thúc ở đó được nhận, `kiem` = sống, S = 240; lố 2,7 px → 326; lố 5,6 px → 419. Trong bàn thử thân vào giữa lúc tia ĐANG cháy (S 316–480), biên giờ không cứu được: cảnh 187, 28, 430, 724, 902, 1149, 1311, 1677. Sửa: cho mọi điểm dừng / quay đầu / rẽ đi qua `vet_di` với quãng lố 28,5 ms, tính S trên vệt đó.
2. **`yen_quanh` xét vật bằng ±12 px thay vì khung ±20.** `ray.py:492`. Thân ở y = 307 (cao hơn vạch 1,5 px) thì không thấy bom ở hàng dưới: trả True; y = 308,5 thì trả False. Đây là cửa dẫn vào phát hiện 1 lúc nhích quanh đích (cảnh 724, 1149, 1311 đang chạy quãng này). Sửa: dùng `o_khung` theo từng điểm như `lui`.
3. **Ép phím vào vật sắp mất.** `ray.py:434–436, 450–460`. `vet_di` coi bom / thùng còn nguyên suốt 0,15 s. Ca: thân (277,260), trên đầu là tường, bom ở ô chéo (7,5) sắp nổ: `nhich_duoc(lên)` = True, S = 195; bom nổ, giữ phím 5 khung → trượt sang cột 7, S = 405. Bàn thử: cảnh 455, và 902 (kéo). Sửa: xét cả sân có vật ấy lẫn sân đã mất vật khi giờ nổ rơi vào quãng xét.
4. **Ray báo sống trong khi bot đứng yên, không phím, ngay chỗ sắp cháy.** `ray.py:766–782`, `lai_ray.py:59–60`. `kiem` giả sử thân đang chạy theo tuyến; chỗ đứng thật chỉ được xét khi cách điểm cuối ≤ 9 px, còn lúc đợi thì xét ở NÚT chứ không ở chỗ thân đợi (cách tới 16 px). Ca: thân (26; 407,8), tuyến cuối (37,380), hai ô dưới thân cháy sau 12 và 45 ms: `kiem` = (True, ''), `nhip` ghi "giu", phím = None, S sắp tới = 480. Bàn thử: cảnh 540 (đứng ≥ 60 ms), 81, 68. Sửa: `kiem` nhận phím sẽ bấm; đang đợi / hết tuyến thì xét chỗ đứng thật tới hết lúc đợi; lệch khỏi điểm cuối quá 7 px thì tính lại.
5. **Đổi phím tại chỗ mà không tính quãng trôi theo phím cũ.** `ray.py:580–589`, `:418–432`. Chỉ cộng 28,5 ms vào GIỜ, không dời VỊ TRÍ. Ca: chạy xuống ở (277,228), hàng 6 cháy: rẽ ngang ngay được nhận ở bậc 0 và 1, `kiem` sống; S tại chỗ 224, trôi 5,6 px → 403, 9,5 px → 480. `kiem` bác cú rẽ ấy khi nó nằm giữa tuyến (`tia_troi`), rồi `_tim_tu_cho` lại nhận đúng cú rẽ ấy. Sửa: đoạn đầu bắt đầu bằng vệt trôi 0 → 28,5 ms theo `giu`, xét mọi mức trôi.
6. **Hết ngân sách nhịp bị coi là HẾT LỐI, mở tuyến cứu chịu đi qua tia.** `ray.py:824`, `:948–953`. 500 cảnh: `cuu` bị gọi 48 lần, 29 lần chỉ vì tìm chưa xong, và **cả 29 lần tìm đủ thì CÓ tuyến sống**. Thiết kế B3 cấm việc này. Sửa: trả bốn trạng thái CÓ / KHÔNG TỚI / HẾT LỐI / DỞ; luôn có sẵn `loi_san`; DỞ thì giữ `loi_san`.
7. **Cắt hai lần liền khi tìm lại từ chỗ đứng.** `ray.py:635–644`, `:822–823`. Cờ "vừa cắt" không truyền vào. 1.561 lần vừa cắt xong mà đổi đích: 899 lần ra tuyến cắt tiếp; tìm từ nút có cờ thì 0. Trái chốt "đúng một ô". Ca tay 4b không bắt được vì chỉ thử tìm từ nút. Sửa: `TheoRay` giữ cờ, `tim_dan` nhận `cat` cả khi bắt đầu từ (x, y).
8. **Đầu vào thiếu so với `San`.** `ray.py:348–350`, `:338`. (a) Không đọc `San.cam_qua` (bom mù giờ nổ / đang bay): ray sẽ đi xuyên trước giờ đoán, `San.tim` thì cấm. (b) `tu_san` không miễn món hại dưới chân: đứng trên ô đó thì `bat_dau` rỗng, tuyến None, phím None kể cả khi tia sắp tới. Sửa cả hai trước khi nối.
9. **Chưa có giao diện cho B7.** `ray.py:592–600`. Chỉ trả MỘT tuyến tới một nhóm đích; chưa có giờ tới mọi ô, dư giây, lượt tới, chỗ trú. Hỏi từng ô: giữa 530 ms, p90 819 ms cho cả bản đồ (150 nhịp trận 100307, chạy `nice`) so với hạn 2 ms. Phải viết hàm lập bản đồ MỘT lượt.

## VỪA
10. `lai_ray.py:107`, `ray.py:34`: hết đợi sớm tới 24 ms (2 × `DOI_KE`); cuối tia của `San` chỉ dư 30 ms. Cảnh 133, 343, 490 (bàn 0 ms) vào sớm 1–2 khung.
11. `ray.py:767`: `kiem` bỏ qua khoảng cách VUÔNG GÓC. Thân bị hất sang (420,140), tuyến ở x = 277: vẫn (True, ''). `LaiRay` chỉ xin tính lại sau 60 ms.
12. `ray.py:806`, `lai_ray.py:21–23`: không có hàm xoá khi sang trận. Đồng hồ lùi (phát lại, sân thử) thì `bo_qua` chặn tìm đích và `t_song` tắt hẳn sửa để sống. Trận thật: tuyến, `viec`, `den` cũ còn nguyên.
13. `ray.py:23`: bậc 2 thu thêm 40 ms biên. Dùng trên `san_gap` (đã thu) thì chỉ còn ~45 ms trước giờ nổ giữa, ít hơn 86 ms trễ mạng. Khi nối: cấm bậc 2 trên sân gấp.
14. `ray.py:658`: lần tìm thoát lồng bên trong không truyền `tran`; `tim()` cũng không trần: tới 40 ms khi không tới được. Không có vòng lặp vô tận.
15. `ray.py:337–350`: miễn bom chỉ theo khung LÚC NÀY. Quả sắp thả ở ô khác chỗ đang đứng thì nút ở đó mất luôn, `tim(tu=...)` = None. Người gọi phải tự đưa ô ấy vào `mien`; cần tham số rõ ràng.
16. `ray.py:344`, `:452`: món hại bị coi như tường nên `vet_di` đoán có kéo / trượt mà game không làm.
17. `ray.py:839–847`: `_san_doi` không so tốc `v`. Được `_kiem` đỡ một phần.

## GỢI Ý
18. `ray.py:796`: miễn bom từ 1 px, trong khi nhiễu đo được tới 2 px. 19. Tách `ray.py` thành mạng / an toàn / tìm / giữ tuyến; dòng dài làm phát hiện 2 rất khó thấy. 20. Hai chú thích sai: lịch "0,116 s" (`:22`) không khớp cách trừ biên trong `nao/duong.py:76–84`; `:27` "~20 us / nút".

## Trả lời 7 câu hỏi
1. **An toàn:** tổ hợp ô cháy, ba ô ở giao điểm, khúc cắt đều đúng: so 534.268 điểm trên cạnh, hụt lớn nhất 0,75 px (~2 ms), nút 0 sai. `_doan_chay` sai 9 / 5.607, chỉ ở lệch 6 px. Dấu biên giờ đúng. Sai ở kéo, trượt, trôi, đợi (1–5).
2. **Mạng và va vật:** đủ 4 ô, bốn ca cắt đúng tâm ô, hàng dưới cùng, cột ngoài cùng, rời hẳn hết miễn: đọc thấy đúng. Sai: 2, 7, 15, 16. Bom lăn: code không biết, người gọi phải chặn cả đường lăn.
3. **Chia nhịp:** `_san_doi` so với sân lúc BẮT ĐẦU nên không trôi dần; kết quả dở được `_kiem` lại. Hổng: 6, 12, 14, 17.
4. **Lái:** 1–5. Phím None lúc nguy: có (4, 8b).
5. **Ba ca tay:** chạy lại 22 đạt, 3 sai (chưa chạy ca 11, 12). 4.4 hai chiều: người viết ĐÚNG, ca đặt thân đè sẵn bom nên được miễn. Ca 2: đúng là lệch lúc chạy vòng, nhưng 2b đạt sát mức (2 / 40, cho phép 2). **Bộ ca che lỗi thật**: lịch báo sớm 116 ms, tốc não = tốc thân, không ca nào có ô chéo bị chặn cạnh hàng cháy.
6. **Nối não:** chưa (6, 8, 9, 15). `Mang` không giữ trạng thái giữa các sân, dựng 0,04 ms: tốt. Bốn sân thử, mỗi sân một lần tìm chỗ sạch: giữa 2,9 ms, p99 14 ms.
7. **Số chỉnh trên ba trận:** `TROI`, `QUA`, `T_TROI`, `TROI_DAO` 15, `TROI_LAC` 20, `NHICH_IT` 12, `QUANH` 20, `VONG_SAU` 0,3, `DOI_KE`, `GIA`, `GIA_DOI` 1,5, `NGAN` 4 / 10, `TRAN` 480 / 48 / 60, `SAI_SONG`, `CHOT` 8, `GAN` 9; `LAC`, 0,022 / 0,036 / 0,06 s trong `lai_ray.py`. Rủi ro nhất: các quãng tính bằng PX đo ở tốc 10 (tốc khác thì sai, nên đổi ra giây × `v`) và `NGAN_GAP` (phát hiện 6).

## Phải làm trước khi nối não
(1) một hàm vệt thật chung (trôi → kéo / trượt → đứng) cho `kiem`, đoạn đầu, điểm dừng, nhích: xử lý 1–5; (2) bốn trạng thái + `loi_san`; (3) cờ vừa cắt; (4) `cam_qua`, món hại, bom lăn, quả sắp thả; (5) bản đồ một lượt; (6) hàm xoá đầu trận; (7) thêm bàn thử ngẫu nhiên vào bộ kiểm: "dính lúc báo sống" phải bằng 0 ở lịch sớm 56 và 116 ms, có tốc 0,96.

## GẠT RA NGOÀI
- Các ca dính lúc ray đã báo "bí" (1–5 ca mỗi dòng ở biên ≥ 56 ms): chưa xét có tránh được không.
- 30 ca của bàn 0 ms: chỉ xem từng nhịp 11 ca; phần còn lại chưa phân loại.
- Chưa chạy lại ba trận lô 27, ca tay 11 / 12, và chưa đối chiếu với 12 ca dính trong bàn giao.
- Bom lăn / bay, trượt lên 15–17 px, đảo phím, cưỡi thú, bị nhốt: không có luật đo hoặc không có trong mô phỏng.
- `mo_phong.py` chỉ đọc; bàn thử dùng chung lớp `Than` của nó, nên nếu `Than` sai luật thì bàn thử sai theo.
<!-- DU -->

## Phán quyết Claude chính (23/12 ~16:40)
Đã chạy lại ca của người soi trên bản `27ff8c1`: `t3.py` (#1: tuyến dừng ở (420; 228,5) được `kiem` báo sống, lố 2,7 px → 326 px², 5,6 px → 419; #7: 1.418 lần cắt, tìm lại từ chỗ đứng ra tuyến cắt liền lần hai), `t8.py` (#2: y = 307 trả True, y = 308,5 trả False), `t9.py` (#4: `kiem` = (True, ''), phím None, S = 480; #8a: `ray.py` không có chữ `cam_qua`). Ra đúng như báo cáo. Ca #1 khớp luật va vật đã đo (ô chéo trước chặn thì qua giữa ô là bị kéo về giữa làn, hơn 14.600 lần). Chưa tự chạy `t4`, `t2`, `t10`, `fz2` (#3, #5, #6 và bảng bàn thử): nhận theo báo cáo, người sửa phải chạy lại trước và sau.

| # | Phán | Xử lý |
|---|---|---|
| 1–5 | ĐÚNG | một hàm "vệt thật" chung (trôi theo phím cũ → kéo / trượt → đứng) dùng cho `kiem`, đoạn đầu, điểm dừng, quay đầu, nhích; ưu tiên MỘT của người sửa `ray.py` |
| 6 | ĐÚNG | bốn trạng thái CÓ / KHÔNG TỚI / HẾT LỐI / DỞ; luôn giữ sẵn lối sống đã duyệt; DỞ không bao giờ mở `cuu` |
| 7 | ĐÚNG | cờ "vừa cắt" đi theo `TheoRay`, `tim_dan` nhận cả khi bắt đầu từ (x, y); trái chốt "cắt đúng một ô" của người dùng |
| 8 | ĐÚNG | đọc `San.cam_qua`; miễn món hại dưới chân |
| 9 | ĐÚNG về số; cách sửa đổi | kiến trúc đã đổi (kế hoạch `ke_hoach_noi_ray.md`): không cần bản đồ cả sân; thay bằng R1–R8 có trần nút |
| 10–12, 14–17 | ĐÚNG | sửa cùng lượt; 15 gộp vào tham số `mien` của R1 |
| 13 | ĐÚNG | cấm bậc 2 trên sân gấp: ghi vào R1 và báo người dựng não |
| 18–20 | GỢI Ý | 18 làm (miễn bom từ 2 px theo nhiễu đo); 19 không tách file lúc này; 20 sửa chú thích |

**Cổng trước khi nối não (mới):** bàn thử ngẫu nhiên của người soi (`fz2.py`, đã chép về `do_dac/thu_nua_o/di_ray/soi1/`) vào bộ kiểm của ray: "dính lúc ray báo SỐNG" = 0 ở lịch sớm 56 và 116 ms, có cả tốc não 0,96 và phím trễ tới 4 khung; thêm ca tay "ô chéo bị chặn cạnh hàng cháy". Sửa xong thì nối người soi này soi lại (vòng 2).
**Gạt ra ngoài:** giữ ngoài; riêng "dính lúc ray đã báo bí" người sửa phải phân loại (tránh được hay không) vì đó là số dính thật của lô.
