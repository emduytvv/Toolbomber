# Sửa thước nháp "đi theo ray" vòng 2 · 23/12/2026

**Chưa thẩm định.** Làm thay phiên Codex hết lượt (agent Claude Opus). Cùng bảy bản ghi, chỉ đổi cách đo, không đặt đích.

| Vạch b | Lô 26 trước → sau | Lô 27 trước → sau |
|---|---:|---:|
| **Ô trên đường / lần rời không lý do (SỐ CHÍNH)** | 1,554 → 1,579 | 2,823 → 2,844 |
| Lần rời không lý do | 594 → 589 | 444 → 442 |
| Giờ ngoài đường không lý do | 404,5 s · 69,8 % → 374,7 s · 64,6 % | 169,2 s · 45,7 % → 161,0 s · 43,4 % |
| Giờ ngoài đường, mọi lý do (mới) | 435,9 s · 75,2 % | 204,7 s · 55,2 % |
| Cắt đúng · dài quá · sang ô thứ hai · hai lần liền | 0 · 2 · 2 · 0 | 0 · 11 · 1 · 0 |
| Kẹp · đường cụt (trọn khúc, lần) | 0 · 4 → 0 · 3 | 1 · 8 → 1 · 3 |

- **Kết luận chung không đổi:** số chính gần như đứng yên. Điều đổi là biết giờ ngoài đường nằm ở đâu.
- Tự kiểm **103 / 103 đúng**: 70 dòng cũ (7 dòng đổi kỳ vọng vì luật mới) + 33 dòng mới. 33 dòng mới đều sai trên bản 46abea9.
- Đối chiếu bot ray: khúc ray gọi "đi thẳng / cắt" hợp lệ mà thước xếp "không lý do" giảm từ **90 xuống 56 trên 318 khúc** (28,3 % → 17,6 %). 51 khúc tìm được nguyên nhân kiểm được, **5 khúc (1,6 %) chưa chắc nguyên nhân**. Đích của đề là phần không giải thích được ≤ 5 %. Đạt theo nghĩa đó. Con số lệch thô vẫn là 17,6 %.
- **Một câu cần Claude chính quyết**: có tách quãng "chạy sát vạch mà lệch 1–3 px" ra khỏi khúc rời hay không (mục "Cần quyết").

## Phạm vi và bản chạy
- Trước: commit 46abea9, `ray-nhap-20261223-sua1`. Đã chạy lấy số trước khi sửa.
- Sau: `PHIEN_BAN = "ray-nhap-20261223-sua2"`, mã Git của tệp `95a298631119e3e3efb6eeccbe0c0c13a747ecbd`. Chưa commit.
- Chỉ sửa `do_dac/thu_nua_o/di_ray/do_ray_nhap.py` (thêm 525 dòng, bỏ 141) và viết báo cáo này. Không đụng `cham/`, thiết kế, não, cây `.claude/worktrees/`, không mở game, không gọi não, không phát lại.

```sh
cd ~/Toolbomber/Bot_auto; PY=~/SacNuocAutoClick/.venv/bin/python; F=do_dac/thu_nua_o/di_ray/do_ray_nhap.py
"$PY" "$F" --tu-kiem                     # 103 dòng, ĐÚNG HẾT
do_dac/nang.sh "$PY" "$F" --nguong       # bảy trận
```

## Từng việc: làm thế nào

| Việc | Hàm | Cách làm |
|---|---|---|
| 1. Luật va vật | `o_khung`, `doc`, `di` | Bom mình hay bom máy hiện ra lúc khung 40 × 40 đang đè ô của nó thì được miễn. Khung rời hẳn (đè dưới 0,05 px, như `va_do.py`) thì cứng mãi. Khoá theo mã bom và ô. Bỏ luật thân 32 × 15. Mẫu đầu tiên mà khung đã đè bom thì coi là vừa hiện. Mọi phép xét ô (`co_duong`, kẹp, cụt, đủ 4 ô, góc cắt) đi qua `di` nên dùng chung. Bom từng đổi ô hoặc đang bay: luôn chặn. Số mẫu có nó trong 3 × 3 ô quanh mình: 0 / 50.355 ở lô 26, 177 / 32.450 ở lô 27 (đều ở 100621). |
| 2. Cắt | `goc_thieu`, `gan_tam`, `so_cat`, `cat_o`, `luot_o` | Bốn ca đổi hướng ở đúng (cx, cy). Chuẩn 25,5 px (ca 1, 3) và 48,5 px (ca 2, 4). Xét: hai đường khác trục kề Q, đúng chiều, đúng một ô chéo chặn, P trong Q (ca 2, 4 thêm 9,5 px), vệt đi qua tâm Q ±2,5 / ±2,3, vòng ngược ≤ 2,5 px. Bốn nhãn in riêng, bỏ dòng gộp. Hai cột: khung 40 đè ô chặn > 1 px; tia ở Q hoặc ô kề chồng thân ≥ 316 px². Không nhãn nào nói "bấm sai". |
| 3. Dung sai | `so_cat`, `gop` | Vạch giữ ±2,5 / ±2,3. In thêm "gần đúng" 4,3 / 4,6 px ở điểm rời và điểm gãy, 4,3 / 5,6 px ở điểm lên lại. Gần đúng không được miễn. |
| 4. Đinh xịt | `moc_viec`, `quang_viec` | Lượt mở → xong mà không có `pro_dinh_dat`, không có Đinh lên sàn và không xong bằng "an" là xịt. Nhóm riêng, cửa sổ 40 px như cũ, không cộng vào vô cớ. |
| 5. Kẹp, cụt từng ô | `luot_o`, `xet_o`, `di_thang`, `chia_quang` | Chia khúc thành từng lượt qua một ô, có phía vào và phía ra. Đi thẳng qua ô chỉ được miễn khi không phía nào nối liền. Phía sau xét lúc vào ô, phía trước xét từng bước, nên bom vừa bỏ lại sau lưng không làm đứt đường. Đoạn rẽ giữa ô ngay trước / sau ô kẹp chỉ được miễn khi ô góc trong bị chặn và lệch tâm ≤ 8 px, và in thành dòng riêng "chân vào / ra". Phần dư xét tiếp. |
| 6. D → O → D ngang | `xet_o` | Trục xét là trục thật sự đi qua ô, không phải trục lúc vào. Ca (203, 220) → (237, 220) nay là kẹp. |
| 7. Đủ mẫu | `du_mau`, `in_mang`, `gop` | In bảng từng mảng TRƯỚC bảng gộp: giây, px / s, giây chưa lên lần đầu, % px trên đường / mọi px, đủ hay thiếu. Dưới 40 px trên đường là THIẾU MẪU, kể cả các dòng %. Lô có trận thiếu mẫu thì ghi "(n / N trận thiếu mẫu)". |
| 8. Chạy lặp | `chay_lap` | Ô khác nhau trong từng quãng 10 s trọn; px chạy lại đúng cạnh trong 1 s (hai vạch cùng một kẻ cột tính là một cạnh); vòng kín từ 4 ô khép lại đúng bộ ô trong 10 s. |
| 9. Chia hết giờ | `cong_phan`, `ten_phan`, `do_sau`, `doc` | 21 phần, mỗi phần giây và px, cộng lại đúng giờ pha đánh và tổng px (lệch 0,000 s, 0,0 px ở cả bảy trận). Độ lệch xét đủ hai mép dải. "Hết trận khi còn ở ngoài" tách khỏi "mất vệt". Dòng "đứt vệt" nay đếm mọi nhóm: 2 và 2 (trước luôn 0). |
| 10. Bot ray | (script tạm) | Xem mục riêng. |
| 11. Đường dẫn | `goc_du_an` | Tìm ngược lên tới thư mục có `cham/bang_diem.py`. Đã chạy trận 100621 từ hai bản chép tạm ở `cham/` và `do_dac/thu_nua_o/di_ray/`: cùng 2,703 ô, tự kiểm đúng hết. Không ghi vào `cham/` thật. |
| 12. Tự kiểm | `kiem_sua2` | 33 dòng mới. |

**Các ca đề nêu**: 040409 giây 143,201 và 095952 giây 39,224 hết là "cụt" (nay ở trên đường, không còn khúc rời). 100621 giây 55,216–56,584 là "lệch sát kéo dài", 449 px. 100621 giây 126,841 là "hết trận", dư 1,070 s. Bốn lượt Đinh xịt ở 040723 giây 106,616, 041037 giây 55,174, 100621 giây 51,659 và 78,092 đều sang "Đinh xịt". 095952 giây 146,415 vẫn là kẹp: 39 px qua ô kẹp, 59 px chân vào / ra.

## Tự kiểm

| | Trước | Sau |
|---|---:|---:|
| 70 dòng cũ | 70 đúng theo kỳ vọng cũ | 70 đúng, 7 dòng đổi kỳ vọng |
| 33 dòng mới | 33 sai | 33 đúng |

Trong 33 dòng sai trên bản cũ, **18 dòng ra giá trị sai**, 15 dòng sai chỉ vì bản cũ chưa có số đó. 15 dòng này chỉ chứng minh số mới tồn tại, không chứng minh bản cũ đếm sai.

Bảy dòng cũ đổi kỳ vọng, đầu vào giữ nguyên:

| Dòng | Cũ → mới | Vì sao |
|---|---|---|
| 4.2, 4.4 và hai bản lật (4 dòng) | cắt đúng → không lý do | Vệt đổi hướng ở cy − 20. Luật đo được: game đổi hướng ở đúng cy. Ca đúng mới: V2a. |
| 2c | bom máy chặn cả hai lượt → miễn lượt đầu | Bom máy cũng được miễn. |
| 2g nối hàng trên 9,5 px | cắt đúng → không lý do | Cùng lý do 4.2. Bản đúng tâm: V2h. |
| 2g rời ở y = 215 | không lý do → cắt dài quá | Dài hơn chuẩn 5 px, cho phép 4,8. |

## Bảng chéo với bot ray (hạt 1, ba trận, 318 khúc)

Dữ liệu chép riêng rồi mới đọc. Giờ sửa của tệp gốc: `r_095952_h1` 14:24:05, `r_100307_h1` 14:24:04, `r_100621_h1` 14:24:12; `san_*` 13:27:47, 13:27:53, 13:28:37 (23/12). Lúc xong việc tệp gốc `r_*_h1` vẫn giữ giờ đó. Đây là bot ray TRƯỚC khi agent kia đổi luật miễn bom.

Nhãn ray theo `ly_ray`. Tách thêm "xuất phát": ray vừa tính lại tuyến từ chỗ bất kỳ nên không kiểm điều kiện đi thẳng (`Mang._qua_o`, `vao is None`).

| Thước (sau) \ ray | thẳng | cắt | xuất phát | lên đường | trên đường | Tổng | Tổng trước |
|---|---:|---:|---:|---:|---:|---:|---:|
| kẹp | 8 | 0 | 0 | 0 | 0 | 8 | 3 |
| đường cụt | 12 | 0 | 0 | 0 | 0 | 12 | 1 |
| cắt đúng | 0 | 15 | 0 | 0 | 0 | 15 | 3 |
| cắt dài quá (trước: quá 40 px) | 0 | 1 | 0 | 0 | 0 | 1 | 10 |
| cắt sang ô thứ hai | 0 | 2 | 0 | 0 | 0 | 2 | 0 |
| hai lần cắt liền | 1 | 1 | 0 | 0 | 0 | 2 | 1 |
| lệch nhỏ (mọi loại) | 0 | 0 | 0 | 13 | 112 | 125 | 125 |
| không lý do | 33 | 35 | 18 | 33 | 34 | 153 | 175 |
| Tổng | 54 | 54 | 18 | 46 | 146 | 318 | 318 |

"Lệch nhãn" = khúc vô cớ mà phần dư còn hơn 8 px ray gọi là thẳng / cắt hợp lệ. Trước 90, sau 56. Nguyên nhân từng khúc (mỗi khúc một nguyên nhân, xét theo thứ tự):

| Khúc | Nguyên nhân | Bên nào |
|---:|---|---|
| 24 | Ray chạy dọc một cạnh nhưng trôi lệch vạch 2,6–9,2 px (nửa số khúc ≤ 3,6) từ 6 px trở lên. Thước chưa nhận là đã lên đường, nên lần cắt / đoạn thẳng kề nó dính chung một khúc dài. | Ray trôi. Xem "Cần quyết". |
| 19 | Ray đổi tuyến hoặc đợi tia, quay đầu ở giữa ô. | Ray |
| 6 | Ray thấy sân khác: 3 khúc vì bom sắp hiện, món hại hoặc luật miễn cũ; 3 khúc có bom hiện dưới khung 40 nên theo luật mới giao điểm vẫn đủ ô. | Ray bản 14:24 |
| 1 | Cắt ngược chiều bảng B1: chạy tới rồi quay đầu ngay chỗ rời (095952 giây 133,69). | Ray |
| 1 | Giữ tuyến cũ sau khi ô chặn đã trống (100621 giây 85,22). | Ray |
| **5** | Có lúc ray đổi tuyến giữa khúc, nhưng tôi chưa chứng minh đó là nguyên nhân: 095952 giây 39,94 và 94,48, 100307 giây 143,40 và 169,66, 100621 giây 117,52. | **Chưa chắc** |

- Phân loại dựa trên phép kiểm tự động, tôi mở vệt xem tay khoảng 20 khúc. Nhóm 19 khúc "đổi tuyến / đợi tia" được nhận khi vệt có quay đầu trong ô VÀ ray có đổi tuyến trong khúc.
- Năm khúc ray mang nhãn lỗi cắt: 095952 giây 106,12 dài 33,4 / 25,5 px; 141,82 ra ngoài Q 2,3 px (lố sang vạch bên kia kẻ cột); 165,79 lắc giữa ô rồi mới cắt, dài 86,2 px và khung lấn ô chặn 2,8 px; 166,22 và 100307 giây 106,44 là hai lần cắt liền thật.
- Nếu chỉ tính 193 khúc không phải lệch nhỏ, 56 khúc lệch là 29 %, 5 khúc chưa chắc là 2,6 %.

## Cần quyết: có tách quãng chạy sát vạch không

Bot chạy dọc theo đường nhưng lệch 1–3 px ngoài dải rồi cắt đúng thì cả cụm vẫn là một khúc vô cớ. Tôi đã thử tách quãng đó (từ 6 px, lệch dưới 3 px) thành "lệch sát" riêng, rồi **bỏ, không đưa vào thước**, vì nó đổi hẳn nghĩa của số chính và đề ghi "không miễn tự động".

| | Không tách (bản nộp) | Có tách (đã bỏ) |
|---|---|---|
| Bot ray: khúc lệch nhãn | 56 / 318 | 39 / 451 |
| Lô 26: khúc · vô cớ · số chính · % giờ vô cớ | 659 · 589 · 1,579 · 64,6 % | 1.285 · 724 · 1,285 · 58,1 % |
| Lô 27: khúc · vô cớ · số chính · % giờ vô cớ | 619 · 442 · 2,844 · 43,4 % | 1.127 · 507 · 2,480 · 34,2 % |

Tôi nghiêng về **không tách**, và để ray sửa phần trôi. Muốn thử lại thì bản có tách còn ở `/private/tmp/claude-501/s/072625228524/scratchpad/thuoc_ray2_sua/phuong_an_tach_sat.py` (thư mục tạm, khởi động lại máy là mất).

## Số đổi vì đâu
- **Giờ vô cớ giảm 29,8 s (lô 26) và 8,2 s (lô 27)**. Phần lớn là quãng đi qua ô kẹp / cụt nằm giữa khúc dài, trước đây tính hết vào vô cớ. Nay kẹp + cụt + chân vào / ra là 30,2 s và 9,2 s.
- **Đường cụt trọn khúc 8 → 3 ở lô 27**: hết cụt giả do bom dưới chân. Khúc nào chỉ cụt một phần thì phần còn lại xét tiếp.
- **Cắt dài quá 11 ở lô 27**: 4 khúc trước đây là "quá 40 px", 7 khúc trước đây không có nhãn cắt. Nay thước nhận theo hình nên có nhãn. Vẫn không có lần nào cắt đúng. 11 / 14 góc đi qua tâm ô, nhưng chỉ 1 / 14 rời đúng chỗ (gần đúng 5 / 14).
- Không khúc cắt nào trong bảy trận đè ô chặn hay chồng tia ≥ 316 px².
- **Chạy lặp**: 28,0 % và 31,0 % px là chạy lại đúng cạnh vừa chạy trong 1 s. Vòng kín lặp lại rất ít (2 và 5 lần).

## Thay đổi ngoài đề
- Bốn con số phải tự chọn, đều ghi ở đầu tệp: đủ mẫu ≥ 40 px (một ô); lần cắt được dài hơn chuẩn 4,8 px (2,5 + 2,3); khung đè ô chặn tính từ > 1 px (theo báo cáo luật va vật); dư 8 px khi qua một ô (hằng 8 px cũ, nay dùng cho cả lệch tâm lúc rẽ).
- Đi vào rồi ra cùng một phía của ô dưới 17,5 px (9,5 + 8) thì gộp vào ô kề. Đổi điều này làm giờ vô cớ đổi −0,6 s ở lô 26 và +0,3 s ở lô 27.
- `in_ca` in thêm một dòng số đo cho khúc ở góc thiếu ô.

## Điều còn lo
- Thước chỉ thấy lưới và bom đã hiện. Món hại và bom đã bấm mà chưa hiện thì não thấy, thước không.
- "P chỉ ở trong Q" rất chặt ở phía kẻ cột: vạch cách kẻ 3 px nên trôi hơn 3 px là thành "sang ô thứ hai". Dòng "ra ngoài Q bao xa" để phân biệt với lần sang ô thật.
- Miễn bom theo mã bom. Bom từng lăn thì không bao giờ được miễn, kể cả khi đã dừng.
- `do_sau` vẫn trả 99 khi quanh đó không có đường, và `in_ca` in số này như khoảng cách thật. Có từ trước, ngoài danh sách, chưa sửa.
- Bảng chéo chỉ có một hạt, một bản ray cũ. Ray đổi xong luật miễn thì nên chạy lại.
- Script bảng chéo, phân loại, chạy ngược nằm ở thư mục tạm `/private/tmp/claude-501/s/072625228524/scratchpad/thuoc_ray2_sua/` (`bang_cheo.py`, `phan_loai.py`, `nguoc.py`, `ghep.py`), chưa đưa vào dự án.

## Việc còn dở
Không có trong 12 việc. Còn chờ: Codex soi vòng 3, Claude chính duyệt đưa vào `cham/` và quyết mục "Cần quyết".

## Bảng đầy đủ trước → sau (vạch b)
Một số = không đổi, hoặc là số mới chưa có ở bản cũ (mọi dòng PHẦN, cắt, Đinh xịt, góc thiếu ô, dòng 6). Dải a có trong đầu ra của lệnh.

### Gộp lô

| Dòng | Lô 26 | Lô 27 |
|---|---|---|
| Giây pha đánh (sống, không nhốt) | 580 | 371 |
| 1. Đổi hướng mỗi giây (đoạn thẳng bắt đầu / giây) | 14.0 | 18.4 |
| chỉ tính lúc hướng khác trước | 13.9 | 18.3 |
| 2. Đoạn chạy thẳng: mức giữa | 10.9 px | 8.6 px |
| % đoạn >= 1 ô (40 px) | 10.9 % | 9.7 % |
| % quãng đường trong đoạn >= 2 ô | 17.1 % | 17.7 % |
| Px đi được mỗi giây | 269.7 | 315.8 |
| Mẫu có bom từng lăn / bay trong 3 x 3 ô quanh mình | 0 / 50355 | 177 / 32450 |
| 3a. % quãng đường trên đường, dải thước cũ | 27.9 % | 51.1 % → 51.0 % |
| chạy dọc | 29.4 % | 56.1 % |
| chạy ngang | 26.4 % | 44.5 % → 44.2 % |
| chia cho MỌI quãng (B10), cả chỗ không có đường | 25.4 % → 25.6 % | 47.8 % → 48.0 % |
| 3b. % quãng đường SÁT đường cố định | 25.9 % | 45.8 % → 45.7 % |
| chạy dọc | 28.3 % → 28.4 % | 57.7 % → 57.8 % |
| chạy ngang | 23.4 % → 23.5 % | 29.8 % → 29.6 % |
| chia cho MỌI quãng (B10), cả chỗ không có đường | 23.6 % → 23.8 % | 42.8 % → 43.0 % |
| 4b. Lần rời đường, mọi nhóm (lần · /phút) | 667 · 69.0 → 659 · 68.2 | 623 · 100.9 → 619 · 100.2 |
| Ô trên đường / lần rời không lý do [SỐ CHÍNH] | 1.554 ô → 1.579 ô | 2.823 ô → 2.844 ô |
| Px trên đường | 36929.7 → 37204.1 | 50138.0 → 50286.0 |
| Mảng thiếu mẫu (dưới 40 px trên đường): mảng / tổng · giây | 0 / 4 · 0.000 | 0 / 3 · 0.000 |
| Ngoài đường không lý do (giây · % giờ pha đánh) | 404.463 · 69.8 % → 374.662 · 64.6 % | 169.210 · 45.7 % → 160.994 · 43.4 % |
| i hai bên bị chặn | 0 · 0.0 | 1 · 0.2 |
| cut đường cụt | 4 · 0.4 → 3 · 0.3 | 8 · 1.3 → 3 · 0.5 |
| ii nhặt món | 2 · 0.2 | 1 · 0.2 |
| iii chạm máy nhốt / Đinh (có sự kiện) | 6 · 0.6 → 4 · 0.4 | 8 · 1.3 → 6 · 1.0 |
| xit Đinh xịt (mở rồi bỏ, chưa đặt) | 2 · 0.2 | 2 · 0.3 |
| có quãng Đinh xịt, kể cả khúc còn dư | 21 | 13 |
| gi việc cần giữa ô | 0 · 0.0 | 0 · 0.0 |
| trong gi: Bóng điều khiển | 0 | 0 |
| có quãng Bóng điều khiển, kể cả khúc còn dư | 6 | 4 |
| iv cắt ĐÚNG một ô | 0 · 0.0 | 0 · 0.0 |
| v cắt: dài quá | 2 · 0.2 | 11 · 1.8 |
| v cắt: sang ô thứ hai | 2 · 0.2 | 1 · 0.2 |
| v cắt: hai lần cắt liền | 0 · 0.0 | 0 · 0.0 |
| nho lệch nhỏ | 59 · 6.1 → 55 · 5.7 | 155 · 25.1 → 151 · 24.4 |
| ngắn < 6 px | 4 → 1 | 11 → 5 |
| sát mép < 3 px, dài 6–40 px | 46 | 109 |
| sát kéo dài > 40 px | 8 | 37 |
| het hết trận khi còn ở ngoài | 0 · 0.0 | 1 · 0.2 |
| mat mất vệt (đứt mẫu / nhốt / gục) | 0 · 0.0 | 0 · 0.0 |
| vi KHÔNG CÓ LÝ DO | 594 · 61.5 → 589 · 61.0 | 444 · 71.9 → 442 · 71.6 |
| trong vi: vào lại đúng đoạn cũ | 46 | 37 → 41 |
| trong vi: cắt góc giao điểm đủ ô | 43 → 46 | 53 → 52 |
| trong vi: góc thiếu một ô nhưng không qua tâm | 0 | 2 |
| trong vi: bỏ đường đi giữa ô | 505 → 497 | 354 → 347 |
| trong vi: não đang định chạm / Đinh, không có sự kiện | 0 → 2 | 0 → 1 |
| khúc hết vệt khi chưa lên lại, mọi nhóm | 2 | 2 |
| (không tính là rời) rẽ ở giao điểm đủ ô, hở <= 12 px | 35 | 50 |
| cắt đúng: khung 40 đè ô chặn > 1 px · tia chồng thân >= 316 px² | 0 · 0 / 0 | 0 · 0 / 0 |
| cắt dài quá: khung 40 đè ô chặn > 1 px · tia chồng thân >= 316 px² | 0 · 0 / 2 | 0 · 0 / 11 |
| cắt sang ô thứ hai: khung 40 đè ô chặn > 1 px · tia chồng thân >= 316 px² | 0 · 0 / 2 | 0 · 0 / 1 |
| cắt hai lần cắt liền: khung 40 đè ô chặn > 1 px · tia chồng thân >= 316 px² | 0 · 0 / 0 | 0 · 0 / 0 |
| cắt sang ô thứ hai: P ra ngoài Q bao xa (giữa · nhiều nhất) | 3.4 · 4.7 px | 11.5 · 11.5 px |
| Góc thiếu một ô, điểm rời: đúng vạch · gần đúng / tổng | 2 · 3 / 4 | 1 · 5 / 14 |
| Góc thiếu một ô, điểm gãy: đúng vạch · gần đúng / tổng | 4 · 4 / 4 | 11 · 11 / 14 |
| Góc thiếu một ô, điểm lên lại: đúng vạch · gần đúng / tổng | 1 · 2 / 4 | 4 · 4 / 14 |
| Góc thiếu một ô, điểm cả ba: đúng vạch · gần đúng / tổng | 0 · 1 / 4 | 0 · 0 / 14 |
| PHẦN trên đường (giây · px) | 142.768 · 38623 | 164.597 · 52377 |
| PHẦN rẽ ở giao điểm đủ ô, hở <= 12 px (giây · px) | 1.076 · 259 | 1.368 · 455 |
| PHẦN trước lần lên đường đầu (giây · px) | 3.674 · 1006 | 0.625 · 204 |
| PHẦN lệch nhỏ ngắn (giây · px) | 0.017 · 5 | 0.088 · 33 |
| PHẦN lệch sát mép (giây · px) | 3.536 · 1031 | 8.291 · 2607 |
| PHẦN lệch sát kéo dài (giây · px) | 2.660 · 585 | 11.775 · 3914 |
| PHẦN hai bên bị chặn (giây · px) | 12.377 · 2253 | 2.679 · 807 |
| PHẦN đường cụt (giây · px) | 10.693 · 3018 | 3.935 · 1280 |
| PHẦN chân vào / ra ô kẹp, cụt (giây · px) | 7.105 · 2041 | 2.570 · 811 |
| PHẦN nhặt món (giây · px) | 2.226 · 622 | 1.349 · 434 |
| PHẦN chạm / Đinh (giây · px) | 11.420 · 2140 | 6.497 · 1864 |
| PHẦN việc cần giữa ô (giây · px) | 0.309 · 89 | 0.136 · 45 |
| PHẦN Bóng điều khiển (giây · px) | 1.463 · 427 | 1.077 · 346 |
| PHẦN Đinh xịt (giây · px) | 5.404 · 1156 | 2.077 · 431 |
| PHẦN cắt đúng (giây · px) | 0.000 · 0 | 0.000 · 0 |
| PHẦN cắt: dài quá (giây · px) | 0.200 · 63 | 1.324 · 423 |
| PHẦN cắt: sang ô thứ hai (giây · px) | 0.190 · 63 | 0.194 · 64 |
| PHẦN cắt: hai lần cắt liền (giây · px) | 0.000 · 0 | 0.000 · 0 |
| PHẦN hết trận khi còn ở ngoài (giây · px) | 0.000 · 0 | 1.070 · 361 |
| PHẦN mất vệt khi còn ở ngoài (giây · px) | 0.000 · 0 | 0.000 · 0 |
| PHẦN không có lý do (giây · px) | 374.662 · 102975 | 160.994 · 50615 |
| TỔNG ngoài đường, mọi lý do (giây · % giờ · px) | 435.935 · 75.2 % · 117473 | 204.680 · 55.2 % · 64236 |
| Kiểm: mọi phần cộng lại trừ giờ pha đánh, trừ tổng px | 0.000 s · 0.0 px | 0.000 s · 0.0 px |
| 5. Giây ở liền một ô > 0,3 s (tổng · % giờ · lượt) | 136.4 · 23.5 % · 249 | 64.7 · 17.5 % · 133 |
| Quay lại vùng hai ô trong 0,5 s (lần · giây) | 930 · 90.118 | 927 · 63.857 |
| 6. Số ô khác nhau đã qua mỗi 10 s (giữa · ít nhất · số quãng) | 37.0 · 14 · 56 | 41.0 · 30 · 35 |
| Px chạy lại đúng cạnh vừa chạy trong 1 s (px · % mọi px) | 43754 · 28.0 % | 36285 · 31.0 % |
| Vòng kín từ 4 ô (tổng · lặp lại trong 10 s · giây lặp) | 209 · 2 · 5.5 | 194 · 5 · 5.3 |

### Từng trận

| Dòng | 040054 | 040409 | 040723 | 041037 | 095952 | 100307 | 100621 |
|---|---|---|---|---|---|---|---|
| Giây pha đánh (sống, không nhốt) | 145 | 150 | 140 | 144 | 148 | 139 | 84 |
| 1. Đổi hướng mỗi giây (đoạn thẳng bắt đầu / giây) | 14.9 | 15.2 | 14.2 | 11.7 | 17.0 | 19.2 | 19.5 |
| chỉ tính lúc hướng khác trước | 14.8 | 15.2 | 14.1 | 11.6 | 17.0 | 19.1 | 19.4 |
| 2. Đoạn chạy thẳng: mức giữa | 10.2 px | 11.1 px | 11.0 px | 11.1 px | 8.9 px | 8.4 px | 8.6 px |
| % đoạn >= 1 ô (40 px) | 11.6 % | 11.3 % | 9.3 % | 11.5 % | 11.8 % | 8.7 % | 8.0 % |
| % quãng đường trong đoạn >= 2 ô | 17.7 % | 16.7 % | 15.6 % | 18.4 % | 18.8 % | 17.2 % | 16.5 % |
| Px đi được mỗi giây | 283.7 | 304.5 | 257.3 | 231.2 | 320.3 | 311.4 | 315.3 |
| Mẫu có bom từng lăn / bay trong 3 x 3 ô quanh mình | 0 / 12818 | 0 / 12876 | 0 / 12442 | 0 / 12219 | 0 / 12788 | 0 / 12215 | 177 / 7447 |
| 3a. % quãng đường trên đường, dải thước cũ | 28.4 % → 28.2 % | 25.6 % → 25.7 % | 28.2 % → 28.5 % | 30.0 % | 51.9 % → 52.0 % | 50.8 % → 50.4 % | 50.1 % → 50.2 % |
| chạy dọc | 30.1 % → 30.0 % | 27.5 % → 27.6 % | 27.3 % → 27.4 % | 33.2 % | 57.4 % → 57.5 % | 53.0 % | 58.2 % |
| chạy ngang | 26.5 % → 26.3 % | 23.8 % | 29.2 % → 29.6 % | 26.7 % | 44.3 % | 48.0 % → 47.3 % | 39.0 % |
| chia cho MỌI quãng (B10), cả chỗ không có đường | 25.7 % → 25.8 % | 23.4 % → 23.5 % | 25.3 % → 25.7 % | 28.1 % | 48.5 % → 48.7 % | 46.9 % → 47.0 % | 48.1 % → 48.2 % |
| 3b. % quãng đường SÁT đường cố định | 26.7 % → 26.5 % | 23.8 % → 23.9 % | 26.0 % → 26.2 % | 27.7 % | 47.5 % → 47.6 % | 45.8 % → 45.4 % | 42.8 % |
| chạy dọc | 29.2 % → 29.1 % | 26.4 % → 26.7 % | 26.4 % → 26.5 % | 31.6 % | 59.1 % → 59.2 % | 57.2 % → 57.1 % | 56.1 % |
| chạy ngang | 24.0 % → 23.8 % | 21.1 % | 25.6 % → 26.0 % | 23.7 % | 31.3 % | 31.7 % → 31.1 % | 24.3 % |
| chia cho MỌI quãng (B10), cả chỗ không có đường | 24.2 % → 24.3 % | 21.7 % → 21.9 % | 23.3 % → 23.7 % | 26.0 % | 44.4 % → 44.6 % | 42.2 % → 42.3 % | 41.0 % → 41.1 % |
| 4b. Lần rời đường, mọi nhóm (lần · /phút) | 173 · 71.4 | 175 · 69.8 → 174 · 69.4 | 165 · 70.8 → 160 · 68.6 | 154 · 64.1 → 152 · 63.3 | 251 · 101.9 → 246 · 99.9 | 214 · 92.6 → 215 · 93.1 | 158 · 112.5 |
| Ô trên đường / lần rời không lý do [SỐ CHÍNH] | 1.586 ô → 1.603 ô | 1.571 ô → 1.604 ô | 1.477 ô → 1.523 ô | 1.579 ô → 1.581 ô | 2.935 ô → 2.913 ô | 2.830 ô → 2.855 ô | 2.619 ô → 2.703 ô |
| Px trên đường | 9958.6 → 9999.7 | 9926.2 → 10011.5 | 8389.6 → 8529.2 | 8655.3 → 8663.7 | 21016.5 → 21089.8 | 18227.9 → 18274.3 | 10893.6 → 10921.9 |
| Mảng thiếu mẫu (dưới 40 px trên đường): mảng / tổng · giây | 0 / 1 · 0.000 | 0 / 1 · 0.000 | 0 / 1 · 0.000 | 0 / 1 · 0.000 | 0 / 1 · 0.000 | 0 / 1 · 0.000 | 0 / 1 · 0.000 |
| Ngoài đường không lý do (giây · % giờ pha đánh) | 101.318 · 69.7 % → 95.013 · 65.4 % | 109.431 · 72.7 % → 100.984 · 67.1 % | 96.149 · 68.7 % → 89.988 · 64.3 % | 97.565 · 67.7 % → 88.676 · 61.5 % | 67.071 · 45.4 % → 63.656 · 43.1 % | 67.976 · 49.0 % → 64.332 · 46.4 % | 34.162 · 40.5 % → 33.007 · 39.2 % |
| i hai bên bị chặn | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 1 · 0.4 | 0 · 0.0 | 0 · 0.0 |
| cut đường cụt | 1 · 0.4 → 2 · 0.8 | 1 · 0.4 | 2 · 0.9 → 0 · 0.0 | 0 · 0.0 | 4 · 1.6 → 1 · 0.4 | 4 · 1.7 → 1 · 0.4 | 0 · 0.0 → 1 · 0.7 |
| ii nhặt món | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 2 · 0.8 | 1 · 0.4 | 0 · 0.0 | 0 · 0.0 |
| iii chạm máy nhốt / Đinh (có sự kiện) | 2 · 0.8 | 2 · 0.8 | 1 · 0.4 → 0 · 0.0 | 1 · 0.4 → 0 · 0.0 | 2 · 0.8 | 3 · 1.3 | 3 · 2.1 → 1 · 0.7 |
| xit Đinh xịt (mở rồi bỏ, chưa đặt) | 0 · 0.0 | 0 · 0.0 | 1 · 0.4 | 1 · 0.4 | 0 · 0.0 | 0 · 0.0 | 2 · 1.4 |
| có quãng Đinh xịt, kể cả khúc còn dư | 4 | 3 | 8 | 6 | 1 | 4 | 8 |
| gi việc cần giữa ô | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 |
| trong gi: Bóng điều khiển | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| có quãng Bóng điều khiển, kể cả khúc còn dư | 2 | 2 | 1 | 1 | 3 | 1 | 0 |
| iv cắt ĐÚNG một ô | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 |
| v cắt: dài quá | 0 · 0.0 | 2 · 0.8 | 0 · 0.0 | 0 · 0.0 | 2 · 0.8 | 6 · 2.6 | 3 · 2.1 |
| v cắt: sang ô thứ hai | 0 · 0.0 | 1 · 0.4 | 1 · 0.4 | 0 · 0.0 | 1 · 0.4 | 0 · 0.0 | 0 · 0.0 |
| v cắt: hai lần cắt liền | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 |
| nho lệch nhỏ | 13 · 5.4 | 13 · 5.2 → 12 · 4.8 | 19 · 8.1 → 18 · 7.7 | 14 · 5.8 → 12 · 5.0 | 62 · 25.2 → 57 · 23.1 | 44 · 19.0 → 45 · 19.5 | 49 · 34.9 |
| ngắn < 6 px | 1 | 0 | 1 → 0 | 2 → 0 | 6 → 1 | 2 | 3 → 2 |
| sát mép < 3 px, dài 6–40 px | 10 | 11 | 14 | 11 | 35 | 36 | 38 |
| sát kéo dài > 40 px | 2 | 1 | 4 | 1 | 21 | 7 | 9 |
| het hết trận khi còn ở ngoài | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 1 · 0.7 |
| mat mất vệt (đứt mẫu / nhốt / gục) | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 | 0 · 0.0 |
| vi KHÔNG CÓ LÝ DO | 157 · 64.8 → 156 · 64.4 | 158 · 63.0 → 156 · 62.2 | 142 · 60.9 → 140 · 60.0 | 137 · 57.0 | 179 · 72.7 → 181 · 73.5 | 161 · 69.7 → 160 · 69.3 | 104 · 74.1 → 101 · 71.9 |
| trong vi: vào lại đúng đoạn cũ | 15 | 12 | 9 | 10 | 18 → 19 | 10 → 13 | 9 |
| trong vi: cắt góc giao điểm đủ ô | 15 | 8 → 10 | 10 | 10 → 11 | 19 | 22 → 21 | 12 |
| trong vi: góc thiếu một ô nhưng không qua tâm | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| trong vi: bỏ đường đi giữa ô | 127 → 126 | 138 → 134 | 123 → 121 | 117 → 116 | 142 | 129 → 125 | 83 → 80 |
| trong vi: não đang định chạm / Đinh, không có sự kiện | 0 | 0 → 1 | 0 → 1 | 0 | 0 → 1 | 0 | 0 |
| khúc hết vệt khi chưa lên lại, mọi nhóm | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| (không tính là rời) rẽ ở giao điểm đủ ô, hở <= 12 px | 5 | 9 | 10 | 11 | 21 | 17 | 12 |
| cắt đúng: khung 40 đè ô chặn > 1 px · tia chồng thân >= 316 px² | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 |
| cắt dài quá: khung 40 đè ô chặn > 1 px · tia chồng thân >= 316 px² | 0 · 0 / 0 | 0 · 0 / 2 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 2 | 0 · 0 / 6 | 0 · 0 / 3 |
| cắt sang ô thứ hai: khung 40 đè ô chặn > 1 px · tia chồng thân >= 316 px² | 0 · 0 / 0 | 0 · 0 / 1 | 0 · 0 / 1 | 0 · 0 / 0 | 0 · 0 / 1 | 0 · 0 / 0 | 0 · 0 / 0 |
| cắt hai lần cắt liền: khung 40 đè ô chặn > 1 px · tia chồng thân >= 316 px² | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 | 0 · 0 / 0 |
| cắt sang ô thứ hai: P ra ngoài Q bao xa (giữa · nhiều nhất) | — | 4.7 · 4.7 px | 2.1 · 2.1 px | — | 11.5 · 11.5 px | — | — |
| Góc thiếu một ô, điểm rời: đúng vạch · gần đúng / tổng | 0 · 0 / 0 | 1 · 2 / 3 | 1 · 1 / 1 | 0 · 0 / 0 | 0 · 0 / 4 | 1 · 4 / 7 | 0 · 1 / 3 |
| Góc thiếu một ô, điểm gãy: đúng vạch · gần đúng / tổng | 0 · 0 / 0 | 3 · 3 / 3 | 1 · 1 / 1 | 0 · 0 / 0 | 2 · 2 / 4 | 6 · 6 / 7 | 3 · 3 / 3 |
| Góc thiếu một ô, điểm lên lại: đúng vạch · gần đúng / tổng | 0 · 0 / 0 | 1 · 2 / 3 | 0 · 0 / 1 | 0 · 0 / 0 | 2 · 2 / 4 | 1 · 1 / 7 | 1 · 1 / 3 |
| Góc thiếu một ô, điểm cả ba: đúng vạch · gần đúng / tổng | 0 · 0 / 0 | 0 · 1 / 3 | 0 · 0 / 1 | 0 · 0 / 0 | 0 · 0 / 4 | 0 · 0 / 7 | 0 · 0 / 3 |
| PHẦN trên đường (giây · px) | 35.307 · 10329 | 33.372 · 10364 | 35.859 · 8878 | 38.230 · 9052 | 67.403 · 21891 | 60.151 · 19002 | 37.044 · 11483 |
| PHẦN rẽ ở giao điểm đủ ô, hở <= 12 px (giây · px) | 0.142 · 41 | 0.230 · 75 | 0.345 · 65 | 0.359 · 78 | 0.540 · 188 | 0.515 · 163 | 0.313 · 103 |
| PHẦN trước lần lên đường đầu (giây · px) | 0.783 · 233 | 1.856 · 485 | 0.438 · 147 | 0.596 · 141 | 0.396 · 134 | 0.000 · 0 | 0.229 · 70 |
| PHẦN lệch nhỏ ngắn (giây · px) | 0.017 · 5 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.029 · 11 | 0.010 · 6 | 0.048 · 16 |
| PHẦN lệch sát mép (giây · px) | 0.737 · 219 | 0.819 · 258 | 0.884 · 283 | 1.096 · 271 | 2.601 · 867 | 3.034 · 870 | 2.657 · 870 |
| PHẦN lệch sát kéo dài (giây · px) | 0.533 · 155 | 0.182 · 61 | 1.707 · 305 | 0.238 · 64 | 5.518 · 1839 | 2.126 · 715 | 4.130 · 1360 |
| PHẦN hai bên bị chặn (giây · px) | 2.216 · 604 | 3.428 · 688 | 1.442 · 442 | 5.290 · 519 | 1.209 · 405 | 1.007 · 323 | 0.462 · 78 |
| PHẦN đường cụt (giây · px) | 2.280 · 680 | 3.031 · 979 | 3.165 · 797 | 2.218 · 562 | 1.899 · 622 | 1.684 · 543 | 0.351 · 115 |
| PHẦN chân vào / ra ô kẹp, cụt (giây · px) | 1.967 · 569 | 1.931 · 561 | 1.525 · 488 | 1.682 · 424 | 1.089 · 338 | 1.025 · 321 | 0.456 · 152 |
| PHẦN nhặt món (giây · px) | 0.257 · 80 | 0.486 · 160 | 0.240 · 80 | 1.243 · 302 | 0.386 · 126 | 0.477 · 148 | 0.486 · 160 |
| PHẦN chạm / Đinh (giây · px) | 3.988 · 530 | 2.688 · 587 | 2.226 · 539 | 2.518 · 484 | 1.589 · 445 | 2.704 · 692 | 2.204 · 726 |
| PHẦN việc cần giữa ô (giây · px) | 0.009 · 1 | 0.132 · 32 | 0.164 · 55 | 0.004 · 1 | 0.133 · 45 | 0.003 · 0 | 0.000 · 0 |
| PHẦN Bóng điều khiển (giây · px) | 0.671 · 191 | 0.427 · 146 | 0.039 · 14 | 0.326 · 76 | 0.888 · 284 | 0.189 · 62 | 0.000 · 0 |
| PHẦN Đinh xịt (giây · px) | 1.398 · 303 | 0.565 · 82 | 1.795 · 422 | 1.646 · 349 | 0.007 · 2 | 0.623 · 97 | 1.447 · 332 |
| PHẦN cắt đúng (giây · px) | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 |
| PHẦN cắt: dài quá (giây · px) | 0.000 · 0 | 0.200 · 63 | 0.000 · 0 | 0.000 · 0 | 0.236 · 78 | 0.726 · 234 | 0.363 · 111 |
| PHẦN cắt: sang ô thứ hai (giây · px) | 0.000 · 0 | 0.097 · 32 | 0.093 · 31 | 0.000 · 0 | 0.194 · 64 | 0.000 · 0 | 0.000 · 0 |
| PHẦN cắt: hai lần cắt liền (giây · px) | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 |
| PHẦN hết trận khi còn ở ngoài (giây · px) | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 1.070 · 361 |
| PHẦN mất vệt khi còn ở ngoài (giây · px) | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 | 0.000 · 0 |
| PHẦN không có lý do (giây · px) | 95.013 · 27282 | 100.984 · 31235 | 89.988 · 23457 | 88.676 · 21002 | 63.656 · 19992 | 64.332 · 19989 | 33.007 · 10633 |
| TỔNG ngoài đường, mọi lý do (giây · % giờ · px) | 109.867 · 75.6 % · 30852 | 116.826 · 77.7 % · 35368 | 103.707 · 74.1 % · 27059 | 105.534 · 73.2 % · 24196 | 79.830 · 54.0 % · 25253 | 77.940 · 56.2 % · 23998 | 46.910 · 55.7 % · 14985 |
| Kiểm: mọi phần cộng lại trừ giờ pha đánh, trừ tổng px | 0.000 s · 0.0 px | 0.000 s · 0.0 px | 0.000 s · 0.0 px | 0.000 s · 0.0 px | 0.000 s · 0.0 px | 0.000 s · 0.0 px | 0.000 s · 0.0 px |
| 5. Giây ở liền một ô > 0,3 s (tổng · % giờ · lượt) | 23.9 · 16.5 % · 46 | 26.0 · 17.3 % · 53 | 52.7 · 37.7 % · 88 | 33.7 · 23.4 % · 62 | 20.3 · 13.7 % · 41 | 28.4 · 20.5 % · 57 | 15.9 · 18.9 % · 35 |
| Quay lại vùng hai ô trong 0,5 s (lần · giây) | 271 · 23.267 | 287 · 25.589 | 194 · 19.940 | 178 · 21.323 | 344 · 22.999 | 374 · 22.221 | 209 · 18.637 |
| 6. Số ô khác nhau đã qua mỗi 10 s (giữa · ít nhất · số quãng) | 39.0 · 28 · 14 | 38.0 · 26 · 15 | 33.0 · 14 · 13 | 38.0 · 32 · 14 | 45.5 · 40 · 14 | 38.0 · 30 · 13 | 38.0 · 30 · 8 |
| Px chạy lại đúng cạnh vừa chạy trong 1 s (px · % mọi px) | 11142 · 27.0 % | 14040 · 30.6 % | 11073 · 30.8 % | 7499 · 22.5 % | 13563 · 28.7 % | 14161 · 32.8 % | 8561 · 32.2 % |
| Vòng kín từ 4 ô (tổng · lặp lại trong 10 s · giây lặp) | 61 · 0 · 0.0 | 60 · 1 · 4.5 | 44 · 1 · 1.0 | 44 · 0 · 0.0 | 85 · 1 · 2.6 | 64 · 1 · 0.5 | 45 · 3 · 2.3 |

<!-- DU -->
