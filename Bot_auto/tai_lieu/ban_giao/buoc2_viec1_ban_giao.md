# Bàn giao bước 2 · VIỆC 1 · ĐƯỜNG MOVE NÂNG CAO · 21/12/2026 ~23:15

Đề bài: [../thiet_ke/de_bai_buoc2_duong_nang_cao.md](../thiet_ke/de_bai_buoc2_duong_nang_cao.md) (mục VIỆC 1). Bản gốc: commit 7525d45. Agent: Claude Fable 5.2 (cùng phiên với việc 0). Chưa commit.
Thư mục tạm: `/private/tmp/claude-501/s/457364351353/scratchpad/agent_buoc2/` (có thể bị dọn khi khởi động lại máy).

## 1. Thiết kế đã chọn (một lớp CHỌN LÀN, không đụng tìm đường và cửa an toàn)
- Não vẫn tìm đường theo ô như cũ. Lớp mới chỉ quyết định, cho từng QUÃNG ĐI THẲNG của đường đó, thân chạy ở đâu trong ô: giữa làn (cũ) hay trên đường nâng cao.
  Hướng trả về vẫn qua `duyet_di`, Space vẫn qua `duyet_dat` / `duyet_don` với px thật. Lớp mới không cho phép thêm bước đi nào.
- Đường CỘT: chạy DỌC ở lệch ngang 17 px (thân vắt sang cột bên 13 px = 195 px², còn 285 px² ở cột mình; game dính từ 316). Đường HÀNG: chạy NGANG ở lệch xuống 8,5 px (giữa dải né cả hai hàng 6,2–10,8).
- Ba luật chọn, dùng chung cho mọi việc (`duong_nc.py`):
  1. LÀN TRỐNG: ô bên (cột) / ô dưới (hàng) của MỌI ô trên quãng đi được, không bom (kể cả lệnh Space chưa hiện), không món hại. Thiếu một ô thì cả quãng đi giữa làn. Có bom mới chặn giữa chừng thì nhịp đó về giữa.
  2. THƯỚC + LỊCH NỔ: ô nào thân sẽ vắt lên mà có đợt tia tới trước lúc chạy xong + 0,6 s thì `nua_o.dinh` ở từng điểm mẫu (mỗi 8 px) trên làn phải báo không dính. Chính cột / hàng mình có tia, hoặc hai cột / hai hàng kề cùng có tia, là bị bác.
     Hai phía cùng được thì lấy: phía đang đi > phía cột bên không có tia > phía gần.
  3. KHÔNG ĐI VÒNG: px lệch ngang phải đi THÊM so với cách cũ không quá `tra` (2 px). Rẽ về phía nào sau quãng thì đường phía đó không tốn px nào (tổng quãng ngang không đổi), nên vào làn ngay CHỖ RẼ (rẽ sớm / muộn).
     Việc "cho" lúc sân thoáng, đứng chỗ sạch, quãng >= 2 ô: cho tốn tới 18 px (`tra_thong_tha`).
- Vào làn chỉ ở chỗ rẽ (phím đang giữ nằm sẵn trên trục căn), lúc đang đứng (việc thong thả), hoặc sửa lệch <= 4,5 px bằng một khung. KHÔNG chen phím vuông góc vào giữa quãng đang chạy:
  mô phỏng cả não cho thấy chen giữa quãng làm đường theo ô đổi qua lại, hai phím đảo nhau từng nhịp.
- Đứng chờ (việc "cho", chỗ sạch): đứng trên đường cột, lắc DỌC trong nửa trên của ô (lệch dọc −13…−2 px), lệch ngang giữ nguyên, luôn có một phím.
- Thoát: thước không cho làn nào mà thân đang chạy dọc sẵn trên đường cột, cột bên không có tia, `San.doan` báo đoạn thẳng tới ô kế không chạm tia thì chạy thẳng (khỏi mất ~35 ms về giữa làn). Cột bên cũng có tia thì về giữa như cũ.
- Bom trên đường (1f): não báo `cua.tren_duong`; `CuaPro.duyet_dat` gặp `sat_ranh` thì hỏi thước `bom_chac` (như lúc kẹt sát ranh). Lệch 17 px đang chạy dọc: cho. Lệch 19,5 px hoặc đang bấm ngang ra ranh: vẫn bác.
- KHÔNG qua lớp này (đi như bản trước): việc đẩy thùng, khoan, chạm, Đinh, ném, kíp, nhảy; việc "noi" và mọi lúc đang có tư thế thả lệch; **mọi lúc đang có vòng nối (`dnc.co_vong` = false)**; quãng có món cần nhặt.

## 2. File : hàm (so với 7525d45: 4 file sửa, 1 file mới)
- MỚI `nao_pro/duong_nc.py`: `MAC_DINH`, `thong_so`, `chay` (tách quãng thẳng), `mo`, `them_px`, `lan_doc`, `lan_ngang`, `diem_dung`.
- `nao_pro/nao_pro.py`: `__init__` (đọc `self.dnc`), `xoa`, `quyet` (1 điều kiện ở dòng nhịp nhẹ: đang bấm căn làn thì tính đủ), `_huong0` (gọi `_huong_nc` trước nhánh đi thường), MỚI `_huong_nc`, `_dnc_can`, `_dnc_ghi`.
- `nao_pro/cua_pro.py`: thuộc tính `tren_duong`; `duyet_dat` thêm `self.tren_duong` vào điều kiện hỏi thước; `xoa`.
- `nao_pro/kiem_pro.py`: MỚI `kiem_duong_nc` (14 ca) + `nua_o_dinh`; 1 dòng gọi trong `--ban-tay`. Không sửa ca cũ.
- `nao_pro/thong_so_pro.json`: khối `nua_o` thêm `duong_nang_cao`, `dnc`, `_dnc`. Không đổi khoá cũ.
- Chỗ "ngầm coi mình đứng giữa ô" đã sửa: chỉ `duyet_dat` (phép so hộp ±12 / ±15 px). `mon_danh.py`, `vong_noi.py`, `nua_o.py`: KHÔNG đụng (các việc đó không đi làn).

## 3. Công tắc và số (`thong_so_pro.json` → `nua_o`)
- `duong_nang_cao`: true. False = y hệt 7525d45.
- `dnc` (thiếu khoá thì lấy `duong_nc.MAC_DINH`, nghĩa từng số ghi ở đó):
  | Khoá | Đang đặt | Nghĩa |
  |---|---|---|
  | `doc` | true | (i) chạy dọc trên đường cột |
  | `ngang` | true | (ii) chạy ngang trên đường hàng |
  | `dung` | true | (iii) đứng chờ trên đường cột |
  | `farm` | true | (iv) pha farm (> 14 thùng) có đi không; có thì chỉ khi không tốn px |
  | `thoat` | true | chạy thẳng theo đường khi đang thoát dọc |
  | `co_vong` | **false** | đang có vòng nối vẫn đổi làn. False vì bật thì 4 ca thả lệch cũ của `kiem_nua_o` đổi quỹ đạo và SAI |
  | `sat_tia` | true | có tia sắp tới thì thước quyết; false = hễ có tia là đi giữa |
  | `thong_tha` | ["cho"] | việc được tốn tới `tra_thong_tha` px |
  | `dx`, `dy` | 17,0; [8,5; 11,5] | lệch mục tiêu. 11,5 chỉ dùng khi hàng mình sắp có tia mà hàng dưới sạch |
  | `tra`, `tra_thong_tha` | 2; 18 | px được đi thêm |
- Sự kiện (1g): `pro_duong_vao` (loai cot | hang, phia, o, viec, px, sach) lúc thân THẬT SỰ lên đường; `pro_duong_roi` (vi, giay); `pro_duong_khong` (vi: het_lan | cho_hep | hai_tia | lich_no | di_vong | lay_mon | toc_doi | may_ban | co_vong).
  Mỗi lý do mỗi ô 1 lần / 1 s (`ghi_cach`); `co_vong` mỗi vòng 1 lần.

## 4. Cách đã chọn cho 1e (dải hẹp đường hàng) và số chứng minh
- ĐO từ bản ghi (đề bài yêu cầu; `do_troi.py`, 6 trận lô 17d + 19, tốc 10, 1.710 lần đổi phím dọc → ngang không đổi lại trong 70 ms): sau lúc đổi phím thân trôi thêm theo hướng cũ **giữa 2,7 px (1 khung), p10 0,0, p90 7,3**;
  chỉ ~60 % nằm trong ±2,3 px quanh số giữa. Ngang → dọc (1.890 lần): cùng số. Tốc 6: giữa 1,6, p90 4,6–7,2 (22–27 mẫu, ít).
- Kết luận: vào dải 4,6 px một phát chỉ trúng khoảng 6 / 10. Vì vậy:
  1. Chỉ đi đường hàng khi HÀNG DƯỚI SẠCH HẲN (không còn đợt tia nào, dù xa). Khi đó trượt xuống tới 16 px vẫn an toàn (chỉ còn chịu tia hàng dưới, mà hàng dưới sạch), trượt lên dưới 6,2 px là như đứng giữa. Sai dải không tốn mạng.
  2. Nhắm 8,5; hàng mình sắp có tia (hàng dưới sạch) thì thước tự chuyển sang 11,5. Hàng dưới có tia: không đi đường hàng (về giữa như cũ).
  3. Lệch còn sai <= 4,5 px sau khi rẽ: sửa bằng nhịp bấm một khung. Lấy quãng trôi đo được (8,5 ms) làm mốc dừng, không dùng `du_doan` 12 ms.
  4. Tốc vừa đổi 0,3 s (`toc_on`) hoặc hai mẫu cách nhau > 30 ms (`nhip_dai`): không VÀO đường hàng.
- Đường cột cũng trôi như vậy: đang chạy RA phía ranh thì nhắm 15,5 thay cho 17 (`ra_bot`) để trôi quá tay không lọt sang ô bên.

## 5. Đã kiểm (số thật)
Mọi số dưới đây chạy trên bản cuối (sau lần sửa code cuối cùng), 21/12 ~23:10.
- **Bàn tay đầy đủ** `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay`: **201 ĐẠT / 0 SAI**, mã thoát 0 (187 cũ + 14 ca `kiem_duong_nc`). Công tắc đang BẬT trong mọi ca cũ.
  Giữa chừng từng có 4 ca cũ SAI (4 ca thả lệch của `kiem_nua_o`): bot đổi làn trước lúc nối nên quỹ đạo trong ca đổi, quả cuối không còn thả lệch. Đã xử lý bằng `co_vong` = false và không chen phím lúc đứng (việc không thong thả).
- **TẮT ≡ 7525d45** (`dem_chen.py --dong-ho`, trận 192205, đồng hồ cố định + gieo hạt): bản gốc chạy 2 lần và bản mới tắt công tắc ra CÙNG mã băm quyết định `9559f4750402` (14.707 nhịp: hướng, Space, việc, đích, lý do bác)
  và cùng mã băm sự kiện `b3827732638b` (1.751 sự kiện). Thêm 2 ca bàn tay: tắt thì `_huong_nc` không bao giờ được gọi.
- **14 ca `kiem_duong_nc`** (thân đi theo não ở lớp `_huong`, bàn trống, tốc 10, không va chạm, phím ăn ngay nhịp sau; CHƯA THẨM ĐỊNH):
  | Ca | Kết quả |
  |---|---|
  | 1a chạy ngang, DỌC 4 ô, rẽ phải (việc múa) | 59 / 63 nhịp dọc trên đường cột (bản tắt 0 / 57); không chậm hơn bản tắt quá 1 nhịp |
  | TẮT (2 ca) | 0 nhịp trên đường; `_huong_nc` không được gọi |
  | 1f đang có vòng nối | vết y hệt bản tắt; ghi `co_vong` đúng 1 lần |
  | 1a / 1e đi lên rồi NGANG 5 ô | >= 85 % nhịp ngang trên đường hàng; từ ô thứ ba lệch xuống trong 6,2–10,8 |
  | 1a / 1d đứng giữa ô rồi dọc 4 ô | việc cho: lệch ra đường rồi chạy; việc múa: không chịu tốn 17 px, đi giữa |
  | 1c thùng chặn hai làn bên giữa quãng | tới hết hàng bị chặn không nhịp nào lệch quá 11 px; ghi `het_lan` |
  | 1b hai cột kề cùng sắp nổ | 0 nhịp trên đường giữa hai cột đó |
  | 1b chỉ một cột bên sắp nổ | chọn đường phía cột kia |
  | đứng chờ (việc cho) | >= 90 % nhịp đứng có lệch ngang 15–20, lệch dọc trong −17…+1, luôn giữ một phím dọc |
  | đứng chờ, hai cột bên đều sắp nổ | thước nua_o ở mọi chỗ đã đứng báo không dính |
  | thoát, cột mình sắp nổ, cột bên sạch | chạy thẳng theo đường, không nhịp nào bấm ngang |
  | thoát, cột bên cũng sắp nổ | bấm về giữa làn như cũ |
  | 1f bom lúc lệch 17 px | không báo trên đường: `sat_ranh`; báo: cho; lệch 19,5 hoặc bấm ngang ra ranh: bác |
- **Phát lại 3 trận lô 19, công tắc BẬT** (`chay_dem.sh`): không văng. Nhịp tính p50 / p99: 3,48 / 7,65; 3,05 / 6,81; 3,01 / 6,82 ms (bản gốc cùng buổi 3,25 / 7,44; 3,05 / 7,00; 3,16 / 7,26): không thấy đổi.
  Sự kiện mỗi trận: 2.661 / 2.517 / 2.516 (bản gốc ~1.750), tức thêm ~770–910 dòng `pro_duong_*`. `pro_duong_khong` theo lý do (192205 / 191851 / 192520): di_vong 201 / 207 / 184; lich_no 199 / 189 / 188; het_lan 183 / 170 / 149;
  co_vong 129 / 112 / 131 (mỗi vòng 1 dòng); lay_mon 43 / 36 / 45; hai_tia 27 / 40 / 42; cho_hep 15 / 17 / 20.
  Phát lại KHÔNG đo được thời gian trên đường (thân là thân của trận cũ).
- **Kẽ `_khong_di_bua` / `giu_mat_chac` huỷ Space sau khi `_dat` đã cho thả:** 0 lần trong 3 trận phát lại (đếm lúc `_dat` trả thả mà quyết định cuối không bấm).
- **Trận giả cả não** (`thu_tran.py`: bom hiện sau 0,08 s, nổ sau 2,975 s, nổ lây, tia cháy 0,45 s, chấm dính bằng công thức diện tích của game; máy đứng yên, không thùng, không va chạm; 30 s mỗi lượt; CHƯA THẨM ĐỊNH):
  | Cấu hình | Trên đường (4 lượt: 2 bàn × 2 hạt) | Chạy dọc trên đường cột | Chạy ngang trên đường hàng | Bom | Đổi phím |
  |---|---|---|---|---|---|
  | tắt | 14–22 % | 0–2 % | 24–38 % | 29–35 | 533–626 |
  | **bật (mặc định)** | **24–25 %** | **11–16 %** | 29–32 % | 29–35 | 584–683 |
  | `co_vong` = true | 36–44 % | 28–48 % | 33–42 % | 24–31 | 677–847 |
  | thêm "mua" vào `thong_tha` | 27–31 % | 21–27 % | 32–37 % | 30–35 | 580–749 |
  Dính 0, hết đường 0 trong cả 18 lượt (9 phút trận giả; 16 lượt trên + 2 lượt `sat_tia` = false ra 28–32 %, tức khác nhau giữa các lượt cỡ ±4 điểm là nhiễu). Vòng nối có mặt ở 48–54 % số nhịp, vì thế `co_vong` = false cắt gần nửa thời gian.
  `co_vong` = true ở bàn 5 khối: bom 24 và 26 (tắt 29 và 35): có thể thả ít đi, mới 2 lượt.

## 6. CHƯA kiểm được ngoài trận thật
- Game có giữ độ lệch 17 px khi chạy dọc dài không (số nền chỉ có cho chạy ngang: 161 quãng, trôi giữa 0 px; chạy dọc trên đường cột chỉ có 1 quãng).
- Lúc một làn bị chặn phía trước game kéo về đâu, mất bao lâu (đề bài ghi 25–78 ms): luật 1 tránh trước, chưa thấy tận mắt.
- Thân lệch 17 px có nhặt được món ở ô mình không (đã tránh: quãng có món cần nhặt thì đi giữa).
- Độ chính xác vào làn với trễ phím thật: mọi mô phỏng ở đây phím ăn ngay nhịp sau.
- Đứng lắc dọc biên độ 11 px ở lệch 17 px: game có trượt làn không khi ô trên / dưới bị chặn (đã giữ thân trong nửa trên của ô để không chạm ô dưới).
- Bom thả lúc lệch 17 px có luôn rơi ô mình không: bộ số có 24 mẫu đứng yên lệch 15–19,5 px, chưa có mẫu đang chạy dọc.
- Số dòng 1–8 của `cham/do_buoc2.py`: thước chỉ đo trận thật.

## 7. Điều còn lo
- **Mặc định hiện tại mới tăng vừa phải.** Trận giả (mục 5): thời gian trên đường 14–22 % → 24–25 %; phần chạy dọc 0–2 % → 11–16 %. Chưa phải "gần như cả trận". Hai công tắc tăng tiếp, đều cần quyết:
  `co_vong` = true (trận giả lên 36–44 %, nhưng 4 ca thả lệch cũ phải dựng lại vì quỹ đạo trong ca đổi, và bom có thể ít đi) và thêm "mua" vào `thong_tha` (27–31 %, mỗi chuyến thả gốc chậm tới ~50 ms).
- Đường hàng: trận giả không thấy tăng (bản tắt vốn đã 24–38 % vì cách cũ rẽ ở lệch 6–10 px khi đi từ dưới lên; trận thật số nền 10,9 %). Lợi của bản mới là giữ đúng 8,5 thay vì tình cờ.
- Đổi phím nhiều hơn khoảng 10 % trong trận giả (584–683 so với 533–626 lần mỗi 30 s).
- `pro_duong_khong` còn 600–700 dòng mỗi trận (phát lại), đã nới từ 0,5 s lên 1 s mỗi lý do mỗi ô.
- Đứng chờ sát cột SẮP NỔ: thước cho (195 px² + sai số 3 px = 240 < 316) nên bot được đứng vắt 13 px sang cột đó. Muốn chặt hơn: `sat_tia` = false (hễ có tia là đi / đứng giữa).
- Trận giả và 14 ca đều KHÔNG có trễ phím thật và va chạm thật: chỗ dễ sai nhất ngoài trận thật là độ chính xác lúc vào làn.
- Tôi đã lỡ dùng `python - <<EOF` một lần để viết lại hai hàm trong file MỚI `duong_nc.py` (trái luật "không sửa code bằng heredoc"); mọi sửa sau đó dùng Edit. Nội dung file đã đọc lại và chạy kiểm.

## 8. Việc dở / chưa làm
- Đứng chờ trên đường HÀNG và ở GÓC: chưa làm (lắc ngang ở lệch xuống dễ bị trượt làn khi ô bên chặn; cần đo trước).
- Pha farm: chỉ có phần "không tốn px" (rẽ sớm / muộn); không có gì riêng cho farm.
- `dung_lech_san` (khoá cũ của gói C): KHÔNG dùng, vẫn false. Đứng chờ trên đường là nhánh `dnc.dung` mới.
- Bóng điều khiển / Phi tiêu / nối sát từ đường: thuộc gói gộp sau, không làm.

## 9. Script (thư mục tạm)
- `chay_dnc.py`: chạy riêng `kiem_duong_nc`. `thu_dnc.py [in]`: lớp chọn làn với đường cho sẵn, in từng nhịp.
- `thu_nao.py`, `thu_tran.py GIÂY HẠT [bat tat co_vong mua ca_hai khong_sat_tia]`: trận giả cả não (bom hiện, nổ, nổ lây; máy đứng yên; không va chạm). CHƯA THẨM ĐỊNH.
- `do_troi.py TRẬN...`: đo quãng trôi sau khi đổi phím (mục 4).
- `dem_chen.py [--goc FILE] [--dong-ho] [--tat-dnc] FILE...`: phát lại, mã băm quyết định; `--dong-ho` nay gieo hạt `random` (lặp lại được). `chay_ab.sh TÊN TRẬN ...`, `chay_dem.sh TÊN ...`.
- `goc7525/nao_pro.py`: bản gốc để so.
