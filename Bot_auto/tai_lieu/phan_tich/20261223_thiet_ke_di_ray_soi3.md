# Soi vòng 3 (vòng cuối) thiết kế đi theo ray · HLM36 · 23/12/2026 · agent Opus high soi thay Codex

T = `tai_lieu/thiet_ke/di_theo_ray.md` ở HEAD (936 dòng). N = `nao_pro/nao_pro.py`, P = `nao_pro/cua_pro.py`, V = `nao_pro/vong_noi.py`, M = `nao_pro/mon_danh.py`, đều ở nhánh `bot-auto`. Số tôi tự đo có nhãn [ĐO SOI]: chạy não nền trên bàn cảnh, hai trận 232433 và 232748, 11.457 nhịp pha đánh, qua `nang.sh`; phép đo CHƯA THẨM ĐỊNH. Script ở scratchpad `soi3/`: `dem_goi_tim.py`, `dau_san.py`, `noi_tiep.py`.

## Câu 1. Phát hiện của vòng 2 đã hết thật trong văn bản chưa
- **Đã hết (kèm dòng ở T):** #6 (220–234) · #11 (507) · #12 (641, 699, 843) · #15 (288–298) · #17 (251–255) · #20 (415–421, 617) · #22a (575–578) · #30 (796–802) · C76 và 42 (489–497) · C82 và 45 (326–336) · C89 (586) · 31 (376–393) · 32 (398–403) · 34 (530–547) · 38 (641, 815–848) · 40 (307, 312) · 41 (180–191, 249) · 43 (220–234, 288–298) · 44 (77–121, 729–732) · 46 (323, 584, 734) · 47 (743–744, 762) · 48 (745, 754–755) · 49 (779–790) · 52 (879–884) · 53 (A2–A7). Riêng 41, 46, 47, 49 và 53 phải sửa lại theo lời người dùng 16:00 (câu 4).
- **#18, C72: CÒN một nửa.** Cửa lọc N:819–821 đã xử lý. Cửa N:824–826 (`_thoat`, `_thoat_noi`) vẫn loại việc; T:406 chỉ nói "không được loại" mà không nói làm thế nào (#66).
- **#19, 35: CÒN.** Sổ nháp thiếu biến (#62). · **33: CÒN.** Nối tiếp khi `sach` rỗng vẫn bị bỏ (#59); `kq.i0` chưa rõ là ô nào (#56).
- **37: SỬA SAI.** Mô tả dựa vào các hàm đang bị công tắc tắt (#60). · **39: CÒN** một chi tiết (#67).
- **36: hết**, nhưng nay chọi với lời cho đứng dưới 0,1 giây (#63). · **50, 51: CÒN.** Bàn lọc không có kéo và trượt (#61); chưa đếm `cuu_cu`, `cuu_het`, vòng hai quả (T:799 tự nhận).
- **C74: người dùng không bác** cách "đi thẳng qua giữa ô", văn bản chưa cập nhật. · **C80:** còn chờ, đúng hẹn ở gói nối.

## Câu 2. Kiểm dẫn chiếu
Tôi mở code ở khoảng 70 dẫn chiếu của B7–B9 (B7.0: 9, B7.1: 22, B7.2: 11, B7.3–B7.4: 13, B7.5–B7.8: 15 trở lên). **Số dòng: không thấy chỗ nào sai.** Mô tả hành vi sai hoặc thiếu ở năm chỗ:
- T:506 bảo "giữ" `_ra_bi_khoa` và `_tui_lua`. Ở nền hai hàm này không có tác dụng vì `ra_chac` và `tron_diem` đang tắt (`thong_so_pro.json:18`, V:186, V:372).
- T:569 bảo bỏ nửa sau V:262. Ở nền code không bao giờ tới dòng đó: `tha_khe` tắt nên V:270 trả `None` và V:260 trả về trước.
- T:409 chỉ nêu cửa `_tron()`. Bỏ cửa ấy rồi thì V:294–296 vẫn huỷ vòng.
- T:460 bảo thêm tham số sân cho `diem_toi` ở P:433. Hàm này gọi tiếp hàm cha `nao/cua.py:66–72`, hàm cha đọc thẳng `self.san`, mà T:707 cấm sửa `nao/`.
- T:355 thiếu P:401: chỗ đó gọi thẳng `San.tim(san, …)` nên không bao giờ chuyển sang ray.

## Câu 3. Phát hiện mới
**NẶNG**
- **54 · T:288, 296, 355, 370.** Cắm ở lớp sân thì mỗi lần hỏi phải trả đủ mọi ô ngay lập tức. [ĐO SOI] Não nền hỏi 1,35 lượt mỗi nhịp (p99 4, nhiều nhất 8); nhịp có Space hỏi trung bình 3,3 lượt (p90 5), chưa kể `duyet_ray` và `loi_san`. Cả bản đồ của bản mẫu mất 4,0 ms (T:281), nên nhịp có Space tốn khoảng 13 ms, p90 khoảng 20 ms, so với ngân sách 2 ms. T:296 lại bảo hết giờ thì bỏ Space, tức là bỏ gần hết quả nối. Trạng thái DỞ cũng không có chỗ trả: 20 nơi chỉ đọc `kq.sach`; rỗng thì cửa đặt bác oan, còn `_bit_duoc` (N:367) lại hiểu là "bị bịt". *Sửa:* tách hai câu hỏi. `con_loi(sân, tư thế, giờ, dư)` dừng ở lối đủ dư đầu tiên, dùng cho khoảng 16 nơi chỉ hỏi có hay không. Cả bản đồ chỉ dùng cho lần chọn việc và ba nơi cần nhiều đích (`nao/cua.py:99`, N:928, N:2074). Đo giờ cả hai trên `ray.py` 1b trước khi nối; nhịp có Space có ngân sách riêng.
- **55 · T:298, 404.** Dấu sân gồm giờ nổ làm tròn 10 ms. `nao/ban.py:56` lấy `max(now, …)`, nên khoảng 0,1 giây cuối trước khi quả nào đó nổ, giờ ấy trôi theo đồng hồ. [ĐO SOI] Dấu sân đổi 17,9 lần mỗi giây, 81 % số lần chỉ vì giờ nổ. Bản đồ lại chỉ được tính 10 lần mỗi giây, và đang DỞ thì không gọi `_chon`. Bot sẽ mù việc đúng lúc sát giờ nối và lúc thoát. *Sửa:* so theo giờ nổ gốc của quả, chỉ bỏ bản đồ khi giờ nổ sớm lên quá 20 ms; còn lại giữ bản đồ cũ và kiểm lại tuyến.
- **56 · T:298 chọi T:361.** Bản đồ tính từ điểm chốt kế, còn `i0` là "ô của điểm xuất phát". Não dùng `kq.i0` làm ô ĐANG ĐỨNG: `_rut_chac` xem tia của ô ấy để quyết rút (N:900, 918), thêm N:829, 836, 846, 866, 2126. Điểm chốt ở ô kế thì rút nhầm hoặc không rút. *Sửa:* `i0` luôn là ô của thân; điểm xuất phát của bản đồ để ở trường riêng.
- **58 · T:240, 350, 501.** Lớp sân không biết câu hỏi là "ngay bây giờ" hay "giả sử". Bốn nơi đã đẩy thân đi trước 12 ms rồi mới hỏi (`nao/cua.py:94–99`, P:149–156, P:499–503, N:2074); ray cộng thêm trôi phím 28,5 ms là tính hai lần. Các nơi đặt `san.now` ở tương lai (P:452, 506, 552, 572, 604, 620; N:366, 744, 1177) thì không có phím nào đang trôi. T cũng không nói `cho`, `qua`, `cam` nghĩa là gì trên ray. *Sửa:* ghi rõ chữ ký mới, có cờ "bấm thật" như tiền lệ `diem_that` (P:57, 324) và bảng nghĩa của ba tham số.
- **59 · T:409, 573, RAY-14.** Khi chỉ còn chỗ trú, `kq.sach` rỗng nên V:294 cho dư = 0, nhỏ hơn `du_rut` = 0,05, và V:296 gọi `_bo_vong("rut")`. [ĐO SOI] Gọi thẳng hàm với quả 1 đã bấm: ra đúng `rut`, không sinh việc nối. Quả hai luôn bị bỏ, RAY-14 không thể đạt. Cửa thả `nao/cua.py:99–101` cũng chỉ nhận ô trong `sach`. *Sửa:* cho V:294 và cửa thả của quả kế đọc thêm dư ở `tru`.
- **60 · T:352, 506, 565–573.** Cả năm công tắc `tha_khe`, `tron_diem`, `ra_chac`, `hen_chac`, `bang_chac` đang TẮT ở nền. Hệ quả: cửa hỏi trước tính từ chỗ cách tâm 9 px (P:454), còn bot bấm ở vạch cách tâm 17 px. Vòng được duyệt ở một tư thế và bấm ở tư thế khác. *Sửa:* khi ray bật, `_dung_noi` và `diem_cho_tha` trả điểm trên vạch, không phụ thuộc `tha_khe`; ghi rõ bốn công tắc còn lại vẫn tắt và cửa nào vì vậy không có.
- **61 · T:795–801, 867.** Bàn cảnh, bàn trễ và diễn tập chỉ chặn ô ngay trước mặt (`nao_pro/do/canh.py:132–134`, `nao_pro/dien_tap.py:71–73`). Chúng không có kéo vì ô chéo và không có trượt. Ca cắt 1–3 thì thân chạy thẳng qua góc bị chặn; ca 4 thì thân đứng mãi ở giữa ô, mà T:325 cấm gỡ kẹt. Vì vậy số dính, gốc nối, quả cuối sát khi khoá BẬT đều không có nghĩa. *Sửa (Claude chính, trước khi code):* đưa kéo và trượt theo luật đo vào hai bàn, sau một công tắc, rồi chạy lại nền.
- **62 · T:427–436.** Sổ nháp thiếu `mon.o`, `mon.t`, `mon.dg`, `mon.don_t`, `mon.t_thu_luot`, `mon.dl`, `ld.ra`, `nao.hoan`, `nao.cho_tha`, `nao._goc_tam`. Nặng nhất là `mon.dl`: M:433 mở Đinh lướt ngay trong lần thử. Cặp ấy bị bác mà `dl.dang` còn thì nhịp sau N:206 giao phím cho Đinh lướt. *Sửa:* chụp nguyên trạng thái của `MonDanh`, `ld`, `dl`, đừng liệt kê tay; thêm ca "mở Đinh lướt rồi bị bác".

**VỪA**
- **57 · T:366.** Khoá "ô × 16 + khe" phải trùng số khe của `San.khoang`, vì `nao/viec.py:122–124` và N:698–704 dùng nó để lấy hạn nổ. Trên vạch, thân sống cả khi ô đang cháy, lúc đó `San` không có số khe. *Sửa:* `moi_nut` chỉ trả lượt có số khe của `San`; lượt còn lại nằm ở `luot`.
- **63 · T:604.** Game báo hướng (0, 0) bị coi là mất phím và bỏ khúc đã chốt. Nay bot được cố ý đứng dưới 0,1 giây nên lần đứng nào cũng rơi vào luật này. Nhả rồi bấm lại còn khựng 39–46 ms (`SO_DO.md:51`). *Sửa:* chỉ coi là mất phím khi bot đang giữ phím; cộng khoảng 45 ms vào giờ rời sau khi đứng.
- **64 · T:330, 714.** Ngưỡng sửa bám vạch là 2,4 px, còn thước chỉ nhận lệch trong 2,3 px ở đường dưới. Lệch 2,35 px thì không được sửa và cũng không được tính là trên đường. *Sửa:* xem câu 4.
- **65 · T:286, 783, 822.** Bước 0 đòi giờ tính lớn nhất 5 ms, gói 1b là 11,9 ms: thiết kế tự khoá mình. RAY-04 đòi ca 173,73 không bị bịt, nhưng gói 1b cho thấy ca đó do bom của bot thật; giữ nguyên bom thì vẫn dính. *Sửa:* cổng là p99 kèm số nhịp quá 5 ms; bỏ bom của bot thật trong ca 173,73.
- **66 · T:406.** Chưa nói `_thoat` và `_thoat_noi` lấy lối sau thả ở đâu. Tính thật cho từng ứng viên (tới 40) là quá nặng. *Sửa:* bản đầu giữ hai hàm cũ, chỉ ghi số lần chúng loại việc mà ray còn lối ở ứng viên đứng đầu.
- **67 · T:460, 472.** Chép luôn phần thân của `Cua.diem_toi` sang P với tham số sân. Sân sao chép nông (P:413, N:399) dùng chung bộ nhớ khe: phải tạo bộ nhớ mới ở bản sao.
- **68 · T:800–801.** "So hai cây từng quyết định", "dời mốc 1,5 và 2,05 giây" và "ép chuyển việc" không có lệnh. `canh.py:222` ghi cứng mốc đầu 20,0. Cần thêm tham số hoặc script trước.
- **69 · T:745.** Đích trên 75 % sát trần: bot ray ngoài não, bằng thước sửa 2, ở ngoài đường 24,8 % giờ tính cả lý do được phép (NOI_TIEP mục 15:50), tức trên đường khoảng 75,2 %. Cắt và cụt vẫn nằm trong mẫu số của `do_buoc2`. Nên báo trước với người dùng và chốt một định nghĩa.

**GỢI Ý** · **70:** T:241 viết 10 ms kéo là đủ, gói 1b vẫn giữ 27 ms và chưa thử hạ. · **71:** P:401 vô hại khi ray thay `_tru_song`; ghi vào T:355 để người dựng khỏi tìm.

**Cắm ở lớp sân có khả thi không?** Có, cho phần "còn lối sống không". Trong 20 nơi, những nơi KHÔNG tự chuyển đúng: N:2131 (cần `cam`, và phải định nghĩa ô cấm theo khung 40) · N:367 và V:215–216 (hỏi từ tâm ô hoặc trên sân sao chép, dư bị tính thiếu tới 17 px, tức 51 ms) · N:400 (đổi `bong` sau khi dựng sân nên bộ nhớ khe sai) · P:455 (tâm cộng 9 px) · `nao/cua.py:99`, P:156, 501–507, N:2074 (trôi phím tính hai lần) · P:574, 604, 620 (`now` ở tương lai). Tự chuyển được: N:745, 928–929, 1178; P:429, 554–555, 587.

## Câu 4. Chỗ phải đổi theo ba câu trả lời ~16:00
- **Gộp nối rồi mới đánh:** T:3, 774, 776–777 (bỏ cách B), 779, 553 (bỏ "nối cũ"), 857, 922.
- **Đợi dưới 0,1 giây thì đứng, lâu hơn thì nhích dài:** A2 (13), A5 (29–30); B2 184–191; B3 243, 249, 254; B6 323, 337; B7.5 540, 542, 552; B7.6 584, 586; B7.7 604; B10 734, 751–752; B11 812, RAY-09 (827), RAY-29 (847). Mức 12 px đổi thành "dài nhất có thể, từ 20 px". **Có khe hở:** đi về 2 × 20 px mất 120–138 ms chưa kể đảo phím, nên từ 0,10 tới khoảng 0,15 giây chưa có luật. Đề xuất: nhích quãng dài nhất vừa giờ, phần dư dưới 0,1 giây thì đứng. Câu "còn 40 ms thì không trú được" (T:191) cũng phải bỏ khi chỗ đứng qua B2.
- **Bỏ mốc đổi hướng và đoạn thẳng, số chính là % trên đường:** B6 330–336 (bỏ "một lần mỗi ô", "còn 36 px", lý do "tốn đổi hướng"); B10 716, 722–723, 738–746, 762; 935; RAY-05 (823). Ngưỡng bám vạch đề xuất 1,5 px: một lần nhích giữa là 3,0 px, p90 5,3 px (T:203), nên vẫn giữ luật đợi hai nhịp để không lắc qua vạch. Số rẽ chỉ còn dùng khi hai tuyến bằng giờ (T:242). Dòng "đích tạm 50 %" ở T:745 bỏ. Thêm hạ máy vào bảng.
- **Bốn việc người dùng không bác:** A6 (39), B1 132–141, B7.5 536 và 561, B10 725, 728, 742: đổi từ CHỜ NGƯỜI DÙNG thành đã chốt (cụt đi thẳng và đếm riêng; việc bắt buộc cho phép và đếm riêng).

## Câu 5. Số gói 1b
- **Điền:** T:165 ca 38,29 không còn ở hạt 5, `kiem` nay bác tuyến khi trôi 5,6 px là dính · 241 giữ 27 ms · 245 ca 173,73: bỏ bom bot thật thì 0 / 160 · 284, 759: 0,18 / 1,91 / 11,9 ms, 80 / 161.875 nhịp quá 5 ms · 324 bù phím: chưa đo, bỏ nhãn · 741: 108 lần mỗi hạt; hạt 1 theo thước sửa 2: 15 đúng bài, 7 dài quá, **7 sang ô thứ hai, 1 hai lần liền** (đích là 0) · 742: 30 kẹp, 60 cụt · 746: 74,5 % (thước ghim), 76,9 % (thước sửa 2) · 751: khe 13,4, trú 8,7, bị vây 14,2, đứng hoặc lắc 9,7, nhích quanh đích 27,0 giây · 752: 1.521, trong đó 1.288 lúc đợi · 753: 12 ca / 15 lượt, biết trước thì 2 / 15.
- **Giả định bị số bác:** (a) "tới sớm thì đi đường dài hơn" (T:244, A5): chỉ 6 / 268 lần có vòng về kịp; bỏ khỏi bản đầu. (b) Đợi giảm nhờ cách lái: 69,6 → 68,1 trên 370 giây, tức 18 % giờ; chỉ giảm được khi não chọn đích khác. (c) Nhích nhiều không hại đường: quãng "lên đường từ ngoài" tăng 1.804 → 5.625 px vì trôi lúc đảo phím; đây là rủi ro trực tiếp cho số chính. (d) Cắt đúng độ dài hình: ca 2 và 4 p90 56–58 px, dài nhất 89 px so với 48,5.

## Câu 6. Thứ tự dựng nhỏ nhất
KN = `KQ_NEN=do_dac/ban_ghi/kiem_nhanh/20261223_0815_nen bash cham/kiem_nhanh.sh <thư mục mới> 2`. BT = `do_dac/nang.sh "$PY" nao_pro/kiem_pro.py --ban-tay`.
1. Bàn lọc có kéo và trượt, chạy lại nền (KN). Đo giờ `con_loi` và cả bản đồ trên `ray.py` 1b.
2. Hạ tầng chưa có ray: cập nhật mẫu một lần, sổ nháp, `da_gui`. Lọc: BT đủ 347, KN không tụt.
3. Lịch có giờ hiện và chủ bom, công tắc riêng: BT + RAY-20, KN.
4. Ray chạy BÓNG: tính song song, chỉ ghi chênh lệch và giờ, không đổi quyết định. Lọc: trong `nao_pro/do`, `../../do_dac/nang.sh "$PY" canh.py 232433 060434 --buoc 3 --dai 5`.
5. `ne` + bộ lái + `duyet_ray`: `../../do_dac/nang.sh "$PY" dien_tap_dinh.py 1000 1040`, `kiem_canh.py`, `tre.py ca`.
6. `mua`, `nhat`, `farm`, `don` + quả chen: KN. — 7. `noi` một quả, rồi 8. `noi` hai quả: KN, so 74/210 và 50/95, thêm số vòng hai quả.

**Rủi ro nhất:** bước 7–8 (đổi cùng lúc giờ tới, tư thế, cửa hỏi trước và bỏ thả lệch), sau đó là giờ tính ở bước 4. **Bỏ khỏi bản đầu được:** `vong`, khoá con `mon`, đường dài hơn thay đợi, mốc nhặt hụt, lối ray cho `_thoat`. Không bỏ được vòng hai quả, vì sàn "nối không tụt" gồm 30 vòng hai quả.

## GẠT RA NGOÀI
- `ray.py`, `lai_ray.py` và cây `.claude/worktrees/`: đề cấm đọc; có người soi code riêng. Vì vậy giờ "cả bản đồ" 4,0 ms là của bản mẫu, chưa phải của 1b.
- Thước `do_ray_nhap.py` và định nghĩa số "% trên đường": có người soi riêng; tôi chỉ nêu chỗ chọi ở #64 và #69.
- Luật va vật và số gói 1b: nhận theo báo cáo, không chạy lại. Các ca (trận, giây) không tự dựng lại.
- Không chạy KN hay BT: chưa có code để so. Hai phép đếm [ĐO SOI] lấy trên bàn cảnh không độ trễ mạng; trận thật có thể khác.
- Bảng B8 (46 dòng): đã đối chiếu tên hàm và dòng; tình huống ca gốc chỉ xem lướt.

## KẾT LUẬN
**B. Giữ, nhưng phải sửa thêm trước khi giao code.** Có 8 NẶNG, 8 VỪA, 2 GỢI Ý. Hướng cắm và phần an toàn dùng được, không cần viết lại. Trước khi giao: #54 và #58 (chốt cách hỏi ray), #61 (bàn lọc), #55 và #56 (bản đồ). Đưa thẳng vào đề bài gói nối: #59, #60, #62, các mục VỪA và bảng ở câu 4. Đây là vòng cuối mà còn NẶNG, nên theo luật của Claude chính phải báo người dùng.
<!-- DU -->

## Phán quyết Claude chính (23/12 ~16:25)
Đã mở code kiểm: `nao/viec.py:181–225` (nền chốt phím trước rồi gọi `_dat` đúng MỘT lần), `mon_danh.py:660, 699, 715`, `do/canh.py:130–134`, `dien_tap.py:71–73`, `vong_noi.py:294–296`, `kiem_pro.py:24`, `thong_so_pro.json:18` (năm công tắc đều `false`). Chưa mở `nao/ban.py:56` (#55) và các dòng của #56, #58: ba mục này hết đất áp dụng sau quyết định kiến trúc dưới đây.

**Quyết định kiến trúc (thay B7.0–B7.1):** KHÔNG cắm ray ở lớp sân. Dùng lớp con `NaoRay(NaoPro)` + `CuaRay(CuaPro)`, cắm ba chỗ (lái · cửa đặt · vòng nối) theo `tai_lieu/thiet_ke/ke_hoach_noi_ray.md` mục 1. Người soi (#54) và người dựng (số đo riêng, 36.000 nhịp) tới cùng kết luận bằng hai phép đo độc lập: hỏi đường 3 lượt mỗi nhịp, cả bản đồ ray 4 ms, không đủ giờ.

| # | Phán | Xử lý |
|---|---|---|
| 54 | ĐÚNG | hết nhờ đổi kiến trúc; `kq` vẫn theo ô, ray chỉ trả lời "còn lối không" (R4) và "tới ô nối lúc nào" (R6), có trần nút |
| 55 | KHÔNG CÒN ÁP DỤNG (chưa kiểm) | không còn bản đồ ray gắn với dấu sân |
| 56 | KHÔNG CÒN ÁP DỤNG | `kq.i0` vẫn là ô của thân như nền |
| 58 | ĐÚNG, còn áp dụng một phần | R1, R4, R7 phải có tham số trôi phím (0 khi nơi gọi đã đẩy thân đi trước, hoặc `san.now` ở tương lai); đưa vào đề bài |
| 59 | ĐÚNG | bản đầu thoát sau thả tới Ô SẠCH nên `kq.sach` không rỗng vì ray; bỏ RAY-14 khỏi bản đầu; ghi nợ |
| 60 | ĐÚNG | khi ray bật, `_dung_noi` trả điểm trên vạch và cửa hỏi trước hỏi bằng ray từ đúng điểm đó (kế hoạch bước 4); bốn công tắc kia vẫn tắt |
| 61 | ĐÚNG | bước 0: thêm luật va vật vào bàn cảnh + diễn tập sau `VA_VAT=1` (mặc định tắt, tắt = ra y hệt cũ); Claude chính duyệt diff rồi tự chạy số nền mới |
| 62 | KHÔNG CÒN ÁP DỤNG | không có sổ nháp vì không thử nhiều cặp (phím, Space) trong một nhịp |
| 57 | ĐÚNG | `_them_ray` phải dùng số khe mà `nao/viec.py:122–124` và `nao_pro.py:698–704` đọc được; đưa vào đề bài |
| 63 | ĐÚNG | chuyển người sửa `ray.py`: hướng (0, 0) chỉ là mất phím khi bot đang giữ phím; cộng khựng ~45 ms sau khi đứng |
| 64 | ĐÚNG | ngưỡng bám vạch phải nhỏ hơn dung sai của thước (2,3 px); người sửa `ray.py` chọn số ≤ 2,0 bằng đo, giữ luật đợi hai nhịp |
| 65 | ĐÚNG | cổng giờ tính = p99 + số nhịp quá 5 ms; ca 173,73 bỏ bom của bot thật |
| 66 | ĐÚNG | bản đầu giữ `_thoat`, `_thoat_noi` cũ, chỉ đếm số lần chúng loại việc mà ray còn lối |
| 67 | ĐÚNG phần bộ nhớ khe | gộp vào R1 (hai sân không dùng chung gì) |
| 68 | ĐÚNG | bước 0 có `so_tat.py`; mốc cảnh thành tham số |
| 69 | ĐÚNG | báo người dùng: bot ray chạy riêng mới 74,5 % nên lô 28 khó vượt 75 %; mức đạt để người dùng duyệt ở slide |
| 70, 71 | GỢI Ý | ghi nhận |

Câu 4 và câu 5 (chỗ phải đổi theo ba câu trả lời 16:00, số gói 1b): nhận hết, giao người viết thiết kế cập nhật `di_theo_ray.md`. Khe hở 0,10–0,15 giây: nhận đề xuất "nhích quãng dài nhất vừa giờ, phần dư dưới 0,1 giây thì đứng".
**Gạt ra ngoài:** giữ ngoài cả năm dòng (đã có người soi riêng `ray.py` và thước; giá nếu sai: lọc ở bước 0–1 của kế hoạch sẽ lộ).
**Còn NẶNG sau vòng cuối:** không còn mục nào chặn việc giao code; 54, 55, 56, 62 hết nhờ đổi kiến trúc, 58–61 nằm trong đề bài các bước 0–4. Báo người dùng một dòng, chi tiết ở slide kết quả.
