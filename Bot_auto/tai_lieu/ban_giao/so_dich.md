# Bàn giao bước 1 · Sổ địch (`mon/so_dich.py`) · 20/12/2026

Đề bài: [../thiet_ke/de_bai_buoc1.md](../thiet_ke/de_bai_buoc1.md). Game 3.0.1. **Chỉ đọc và ghi, CHƯA gắn vào vòng chơi, không đổi cách đánh.** Không sửa file có sẵn nào.

## File
| File | Việc |
|---|---|
| `mon/so_dich.py` | `SoDich` (sổ từng người, gọi mỗi nhịp), `HoSo` (cộng hồ sơ nhiều trận), `phat_lai` (đọc bản ghi thành đúng dạng lúc chơi thật) |
| `mon/thong_so_so_dich.json` | số tối đa mỗi món theo chế độ `may` / `rank`, mọi ngưỡng; mỗi số có ghi [ĐO] / [LUẬT] / [ĐOÁN] |
| `mon/kiem_so_dich.py` | bộ kiểm: bàn giả 20 phép + chạy trên bản ghi, in bảng "SỐ PHẢI ĐẠT" |
| `nao_pro/ho_so/<ten>.json` | hồ sơ phản xạ / thói quen từng đối thủ (đang có 4 máy, 4 trận lô 4–5) |

## Cách gọi
```python
sd = SoDich("may")                      # hoặc "rank"; pet={id: "Pet051"}; toi_da_rieng={"xyztt": {"kim": 1, ...}} nếu biết túi thật
sd.nhip(nguon.s)                        # MỖI NHỊP, s = dict của DocGame.doc() (đủ "tho", "hieu_ung", "so_nhot", "goi"). Trả sự kiện mới
x = sd.xem(id)                          # x["het_kim"], x["het_han"], x["het_sach"], x["lop_do"], x["do_cuu"]["khien"]["con_toi_da"], x["dong_ho"]["khien"], x["chi_so"]["toc"]["do_nac"] ...
sd.dong_ho()                            # một bảng [(tên, id, cái gì, giây còn)] cho khiên / bất tử / Sâm / Superman / Radar / nhảy / keo / nguyền của mọi người, kể cả mình
HoSo().cong_tran(sd, "20261220_060434") # hết trận: cộng mẫu vào nao_pro/ho_so (cộng lại cùng trận thì thay, không cộng đôi)
```
Mỗi món có `da` (đã dùng), `con` (còn ÍT NHẤT), `con_toi_da` (còn NHIỀU NHẤT: **tính an toàn thì dùng số này**), `chac` (độ chắc của số đã dùng). `het_kim` chỉ bật khi `con_toi_da` = 0.
`het_han` = định nghĩa C1 (bị nhốt là không còn gì gỡ: Kim 0 và pet hết lượt, hoặc đang bị nhốt quá 0,3 s mà không có hiệu ứng pet). `het_sach` = thêm cả hết khiên.
Kiểm: `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python mon/kiem_so_dich.py [--bang] [--su-kien] [--luu] [tên bản ghi ...]`. Hai bot đấu nhau: `--doi-chieu A B --che-do rank`.

## Ba danh sách
**Đọc thẳng (có ô nhớ ghi sẵn):**
- Khiên đang bật + ms còn lại (người +0xa7, +0xdc), của mọi người kể cả mình. Khiên đội = ms lúc bật > 3200.
- Bị nhốt, bất tử, sống / gục; số lần bị nhốt do game tự đếm (0x7bb550) dùng để soát sót mẫu.
- Hiệu ứng pet cứu (`V/Pet/Pet_EffectSave`), Superman (`LuckyEffectSuperMan`, cờ +0xd7), Sâm (+0xd5), ms Radar (+0xd8), dính keo (+0xd4), lời nguyền (+0xb8), thú đang cưỡi (+0x60), vừa rơi thú (+0xfc).
- Lò xo: đồng hồ nhảy +0x88 / +0x8c (thấy cả ở máy). Khoan: giờ khoan +0xf0.
- Đinh, Bẫy chuột, Keo, Vỏ chuối: danh sách bẫy 0x7bb468 có **id người đặt ở +0x20** (mới tìm ra). Bóng điều khiển: bóng +0x5c. Bóng tàng hình: **bóng +0x60 là id chủ** (mới tìm ra; TOAN_BO ghi nhầm là "đặt lúc cưỡi gì").
- Tốc (+0xb4), tầm và số bom của MÌNH (+0xb0, +0xac); tầm từng quả `pw` khi mình đang bật Radar.

**Đếm bằng dấu:**
- Kim = thoát nhốt mà có cờ bất tử, không có hiệu ứng pet. Bạn chạm cứu = thoát mà KHÔNG có bất tử, bạn cùng đội cách ≤ 40 px. Chết = cờ sống tắt.
- Khiên tự động của người (chỉ chế độ `may`) = khiên bật đúng lúc thân đang chồng tia ≥ 316 px²; còn lại là khiên bấm tay.
- Kim / Khiên / Lò xo… nhặt thêm = món biến mất khỏi sàn lúc có đúng 1 người cách tâm ô ≤ 26 px và không có vụ nổ nào quét ô đó.
- Chủ từng quả bom (số đếm `bst`, kiểu bóng, mình đang đè lên, tầm Radar, khoảng cách) → số bom nhiều nhất cùng lúc, số Bóng điều khiển, tầm.
- Tầm khi không có Radar: máy = 2 + số Nước nhặt, Ultra = tối đa; sửa lại bằng cánh tia thật sau mỗi vụ nổ.
- **Tốc ĐO** = quãng đi thật giữa 2 gói server (xem "Phát hiện" 1).
- Số cái Lò xo mỗi lần nhảy = theo giây bay (0,33–0,39 s: 1 cái; 0,51–0,57: 2; 0,66: 3).

**KHÔNG đọc được (sổ ghi `gia_dinh` hoặc `khong_doc_duoc`, coi như họ CÒN ĐỦ):**
- **Túi của người khác**: không có trong bộ nhớ. Mọi con số "còn" đều = trần giả định − đã thấy dùng.
- **Loại pet**: bản ghi pro không ghi map pet (0x7bd040) → sổ để "chưa rõ, coi như Thủy Long, 2 lượt". Truyền `pet=` thì nhận ra ngay (bàn giả đạt). Chỉ khi thấy hiệu ứng cứu mới chắc là pet cứu.
- **Phi tiêu**: lúc ném không để lại dấu nào trong byte người (+0xe8 không đổi). Sổ chỉ ĐOÁN từ "bom nổ sớm không do lây / Đinh / Bóng điều khiển, có đúng 1 người đứng thẳng hàng quay mặt về nó"; ném hụt thì không thấy. Số này để ở `nghi_dung`, không trừ vào `con_toi_da`.
- Bóng tàng hình bật mà không thả quả nào; Kính soi; Bình oxy; Thuốc; Khiên Plus (giống hệt Khiên 3 s).
- Món lạ trên sàn mã 42 (chưa biết là gì): địch nhặt thì sổ coi như CÓ THỂ là Kim.
- Khiên bật trong khe đứt mẫu > 0,15 s ở chế độ `may`: không biết bấm tay hay tự động → ghi "có thể đã dùng" cho cả hai.

## Phát hiện trong lúc làm (các bước sau nên dùng)
1. **Ô nhớ tốc của MÁY sai 1 nấc khi máy nhặt 1 Giày**: chạy 230 px/s (tốc 7) mà ô nhớ vẫn 6; nhặt Giày thứ 2 mới nhảy 6 → 8. Dính keo: ô nhớ 1, chạy thật tốc 2. 6 / 31 nhóm (máy, tốc) trong 4 trận lệch ≥ 0,5 nấc. Ô nhớ của mình thì đúng từng nấc. Người khác: chưa biết → dùng `chi_so.toc.do_nac`.
2. **Máy nhặt Kim trên sàn** (Zom Kang, 2 / 4 trận) nên tự thoát được lần thứ 4. Đây là lý do "ba lần bất tử chưa đủ kết luận hết Kim" ở review lô 4. Trần đúng = 3 + số Kim nhặt.
3. **Máy bấm Kim NGAY (0,03–0,05 s) khi mình đứng sát < 80 px**, bình thường 0,35–0,47 s.
4. **Khiên của máy bật TRƯỚC khi tia tới** (trung vị 0,14–0,24 s; có lần bật thừa), không phải lúc dính; mỗi máy nhiều nhất 3 lần / trận.
5. **Khiên tự động của người** bật đúng lúc thân chồng tia: 9 / 9 lần ≥ 339 px²; 32 lần bấm tay lớn nhất 142.
6. **Vụ nổ xoá NGAY mọi món trong cả chữ thập**, trước khi hình tia lan tới (trước đây tưởng món tự biến mất).
7. **Tia mới không vẽ đè lên ô đang có tia khác**: quả tầm 9 chỉ ra 2 ô (060434 giây 26,34) → đo tầm từ tia phải bỏ cánh nào đụng tia khác.
8. **Bom thả lên Đinh nổ ngay, thường không kịp hiện trong danh sách bóng**: chỉ thấy các quả quanh nó nổ sớm.
9. **HLM36 từ tối 19/12: số đếm `bst` của bom mình luôn = 1** (2 kiểu bóng xen kẽ Bomb685 / Bomb654); máy vẫn tăng đều. Không dựa riêng vào `bst` để nhận chủ được nữa.
10. **Người cầm tối đa 2 Kim**: 2 trận mình nhặt 2 Kim mà túi chỉ tăng 1.
11. Máy có Lò xo, nhảy qua 2–3 ô một lần (giây bay 0,51–0,66).
12. Bản ghi có khe đứt mẫu > 0,15 s (tới 1,2 s) ở 13 / 42 trận cũ, ở trận lô 6 (7 khe) và 1 khe 0,65 s ở 060749. Sổ đếm `dut_mau`, đối chiếu số lần nhốt với số game tự đếm; 1 mẫu đọc lỗi không xoá sổ.
13. **Ô nhặt chỉ giữ 1 món**: mình đang có 1 Kim nhặt thêm mà nhặt Kính soi thì Kim đó mất (3 / 3 lần ở 070605, 114733, 224704). Sổ CHƯA trừ theo luật này (vẫn coi địch còn Kim nhặt: an toàn hơn).

## Số kiểm (4 trận 232433, 232748, 060434, 060749)
Lệnh: `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python mon/kiem_so_dich.py` (bàn giả 20 / 20 đúng). Sự thật lấy độc lập với sổ: byte thô, túi của mình, log bấm, sổ tay của não, `pw`, các lần Codex đã đếm.
| Việc | Số thật | Kết quả |
|---|---|---|
| Khiên của máy | bắt 32 / 32 lần, lệch giờ lớn nhất 0,012 s, báo nhầm 0 / 32; khớp sổ tay của não (`pro_cham.da_khien`) 28 / 28; khớp 2 / 2 mốc Codex nêu ở lô 5 | ĐẠT |
| Thoát nhốt của máy | xếp loại 65 / 65 lần (48 Kim, 4 bạn chạm cứu, 13 chết; "khác" 0). Kim mỗi máy ≤ 3 + số Kim nhặt ở 16 / 16 lượt; **2 lượt đếm 4 Kim** (Zom Kang 232433, 232748, đều nhặt 1 Kim trên sàn trước đó). Cờ hết Kim đúng 16 / 16, bật cùng nhịp với lần Kim cuối 14 / 14. Khớp game tự đếm 16 / 16, khớp não 28 / 28, khớp Codex lô 4 (29 = 6 chết + 21 bất tử + 2 bạn cứu) | ĐẠT nếu tính trần 3 + Kim nhặt; theo đúng chữ "không vượt 3" thì 2 lượt KHÔNG đạt |
| Sổ của chính mình | Kim, Khiên, Khiên đội, Lò xo: 16 / 16 ô đúng (4 / 4 trận). Trong 4 trận này Kim dùng 0, Lò xo 1, Khiên 5, Khiên đội 4. 10 món khác 40 / 40; Phi tiêu đoán 8 / 8 | ĐẠT (Kim chỉ là "0 = 0") |
| Tốc, tầm bom | tốc sổ = ô nhớ 278.140 / 278.140 mẫu. Tầm quả đặt sau lần nổ đầu sai ≤ 1 ô: có Radar 564 / 564 (đúng hẳn 560), che `pw` 558 / 558 (đúng hẳn 541); 4 quả sổ tự ghi "chưa chắc chủ" | ĐẠT; nhưng ô nhớ tốc của máy tự nó lệch (phát hiện 1) |
| Pet | loại pet KHÔNG nhận ra được: bản ghi không có mã pet. Số lần pet cứu: 0 = 0 (mình không bị nhốt trong 4 trận) | KHÔNG ĐẠT vì thiếu dữ liệu (khoá `pet`) |
| Hồ sơ phản xạ | 4 / 4 máy ra phân bố: đổi hướng có ích trung vị 0,13–0,15 s (p20 0,08–0,10; 58–95 mẫu mỗi máy); rời vùng nổ của bom mình trung vị 0,19–0,23 s (số đo tay cũ 0,23) | ĐẠT |
| Thời gian | trung bình 12–13 µs mỗi nhịp, p99 60–70 µs (cả đường "mỗi nhịp đối tượng mới" như chơi thật); nhịp lâu nhất 1,2 ms | ĐẠT |
| Trung thực | 3 danh sách ở trên | – |

Kiểm thêm ngoài đề bài: chạy thêm 42 bản ghi pro còn lại của HLM36 (không lỗi): khiên máy 270 / 270, không máy nào bật quá 3 lần / trận; thoát nhốt xếp loại 645 / 645, Kim ≤ 3 + nhặt 168 / 168 lượt (9 lượt 4 Kim đều có nhặt);
4 món của mình đúng 39 / 42 trận, 3 trận lệch đều là "Kim trong túi giảm 1 đúng lúc nhặt Kính soi" (món nhặt mới đè món nhặt cũ, không phải dùng; chấm lại 3 trận đó thì khớp); Khoan thiếu 1 ở 9 trận (lần khoan hụt không đổi +0xf0);
Phi tiêu đoán khớp 25 / 42 trận; tầm có Radar 5.406 / 5.408 quả, che `pw` 5.294 / 5.351; trung bình ≤ 17 µs, p99 ≤ 94 µs. Trận lô 6 `091251`: mình bị nhốt 3 lần, Kim 2 (sổ đúng), 1 Khiên tự động rơi vào khe đứt mẫu nên sổ ghi "chưa rõ loại".

## Chưa kiểm / chỗ yếu
- **Mọi dấu của NGƯỜI KHÁC** (khiên bấm tay, Kim, pet, Lò xo, Đinh, Bẫy, Bóng tàng hình của đối thủ là người): mới kiểm lô-gic bằng bàn giả và kiểm dấu trên chính mình + trên máy. Chờ trận HLM36 đấu xyztt (`--doi-chieu`).
- Pet cứu thật: cả 46 bản ghi HLM36 chỉ có 1 lần (121015, sổ đếm đúng 1, Kim 0). Trận lô 6 (091251) mình bị nhốt 3 lần, Kim 2: sổ đúng.
- Lò xo 2–3 cái mỗi lần: suy từ giây bay, chưa đối chiếu túi (mình chỉ nhảy loại 1 cái).
- Chủ bom khi 2 máy đứng sát cùng số đếm: sổ tự đánh dấu "chưa chắc" (~3 quả / trận) và không học tầm từ quả đó. Không Radar thì thỉnh thoảng vẫn gán nhầm (trận cũ: vài quả / trận lệch tầm > 1 ô).
- Phi tiêu đoán: 4 trận chính đúng 8 / 8; 42 trận cũ chỉ khớp 25 trận (báo thừa lúc cuối trận và khi bom bị kích theo cách sổ chưa hiểu; ném hụt thì không thấy).
- Khoan: lần khoan hụt không để lại dấu → đếm thiếu 1 ở 9 / 42 trận cũ.
- Hồ sơ phản xạ: "đổi hướng có ích" phụ thuộc phép tính "đi tiếp hướng cũ có thoát không" (xấp xỉ theo ô); số của máy chỉ để kiểm thước đo. Chưa trừ trễ mạng (Đ1 chưa đo).
- Quỷ xanh lá (−1 tầm) chưa xử lý. Thú cưỡi: chỉ đọc tên thú và giây đứng yên sau khi rơi (4 mẫu, máy).

## Khoá nên ghi thêm vào bản ghi (để bước sau kiểm được)
1. `pet` = {id: mã pet} đọc map 0x7bd040, 1 lần ở sự kiện `vao_tran` (cách đọc có sẵn ở `nao_boss_moi/vong_boss.py`). Không có nó thì không nhận ra Thủy Long.
2. `phi_tieu` = vector phi tiêu đang bay 0x7bd448 (x0, y0, x1, y1, giờ, ms), ghi mỗi khi đổi. Là dấu thật duy nhất của Phi tiêu người khác.
3. `khien_doi` = map 0x7bd1f0 (ai có Khiên đội, từ lúc nào) và `thoat` = map 0x7bd220 + vector 0x7bd208 (ai vừa ra khỏi bóng, chết hay thoát): dấu thứ hai để soát khi đứt mẫu.
4. `ma_nv` = map 0x7bb480 (mã nhân vật từng người): trần tốc / tầm / số bom theo nhân vật của đối thủ.
5. Trận 2 bot: mỗi bên ghi bản ghi riêng có `tui` + `pro_bam` như HLM36 đang ghi (đã đủ cho `--doi-chieu`).
