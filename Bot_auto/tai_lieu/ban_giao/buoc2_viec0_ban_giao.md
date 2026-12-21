# Bàn giao bước 2 · VIỆC 0 (lỗi "tự thả chen làm mất lối") · 21/12/2026

Đề bài: [../thiet_ke/de_bai_buoc2_duong_nang_cao.md](../thiet_ke/de_bai_buoc2_duong_nang_cao.md) (mục VIỆC 0). Bản gốc: commit c09abc6 (não = e6ca429). Agent trước (Opus) dừng theo lệnh Claude chính, chưa commit.
**Cập nhật 21/12 ~22:45: agent Fable 5.2 đã soát lại bản sửa, đổi 4 chỗ (mục 2), chạy đủ bàn tay + phát lại 3 trận (mục 3). VIỆC 0 XONG phần agent, chờ Claude chính commit. Mục 1 là của agent trước, giữ nguyên.**
Thư mục tạm dùng chung của hai agent: `/private/tmp/claude-501/s/457364351353/scratchpad/agent_buoc2/` (có thể bị dọn khi khởi động lại máy).

## 1. Nguyên nhân (tự dựng lại từ bản ghi, đã xác nhận bằng số)
Bản ghi `do_dac/ban_ghi/20261221_192205_pro.jsonl.gz`. Phím mac: 123 trái, 124 phải, 125 xuống, 126 lên; hướng não: 0 phải, 1 trái, 2 xuống, 3 lên.
- Lưới lúc đó gần trống (khối cứng: (1,1) (13,1) (6..8,6) (1,11) (13,11)). Quả (id ô cột,hàng tầm · hiện lúc t): 268 ô 101 (11,6) tầm 8 CỦA MÌNH hiện 155,970; 269 (12,2) 156,164; 270 (13,3) 156,545;
  271 (14,4) 156,923; 272 (14,8) 157,032; 273 (13,9) 157,655; 274 (12,10) 158,179 (máy, tầm 3). Quả chen 275 ô 102 tầm 8 bấm 158,262 (giây 153,16), hiện 158,330. 268/269/274/275 nổ cùng lúc 158,946.
- Mình: đi LÊN từ 117 vào 102 (giây 153,158: x 500, y 263,8 = 102 lệch xuống 3,8). Vòng đang chạy: 1 quả ở 104, gốc 101, `ra` = (103, 118), tha ≈ gốc còn 0,35 s.
- 153,13 qd `noi 104`; 153,16 `pro_don noi_nhieu o=102 du 0.228` (đòn lẻ, nao_pro.py `_dat` nhánh `td.don` ~dòng 1188–1199). Cửa đòn lẻ thấy lối 117→116→115 (dư ~0,23–0,25 s).
- Sau đó qd vẫn `noi 104` (dư 0,36→0,29), sang 103 thì `di:het_duong_lui`, đảo trái/phải, 153,37 `pro_het_duong`, 153,41 bật khiên. Vòng chỉ bỏ ở 153,58 `lo_gio`.
- Gốc rễ (đã xác nhận bằng bàn dựng): sau quả chen KHÔNG ai xét lại vòng. (a) `_chon` nhánh `noi` tin luôn lối ra cũ `tr = (self.kh["ra"][-1], False)` (~dòng 789), không kiểm lối thoát;
  (b) `_rut_chac` chỉ giữ lối khi có máy trong 170 px (`_may_tai_cho`), và có `return tot` khi đang ở ô nối (~869–871) → không giữ lối 117 cửa vừa thấy. Bot đuổi 104, mất lối 117.
- Thêm: `cua.duyet_tai(104, tha, 103, ...)` = −1,0 CẢ khi không có quả chen → vòng 104 lúc đó vốn đã không thả được theo cửa (chỉ dựng được lúc ~152,07). Đây là lỗi sẵn có
  (vòng chết vẫn đuổi), chưa sửa riêng; bản sửa bỏ vòng tại lúc chen nên cảnh này hết lỗi.
- Phát lại `vong_pro --xem` KHÔNG tái hiện được (não phát lại lệch trạng thái: ở 152,5 đã huỷ vòng gốc 101 vì `re:` máy khoá, kh=None lúc 153,1). Vì vậy dựng tay.
  (Agent Fable đo lại: phát lại LÚC ĐƯỢC LÚC KHÔNG, vì các ngân sách giờ `tran_*` cắt theo đồng hồ máy. 4 / 5 lần chạy có lại đúng cảnh (vòng 104, chen ở 102 giây 153,14–153,16); đồng hồ cố định thì lần nào cũng có.)

## 2. Đã sửa (chưa commit; chỉ ` M nao_pro/nao_pro.py`, ` M nao_pro/kiem_pro.py`; +135 / −6 dòng so với HEAD)
`nao_pro/nao_pro.py` (bản CUỐI, sau khi agent Fable soát)
- MỚI `NaoPro._chen_duoc(i0, x, y, h, nhanh)` (~dòng 1239): chỉ chạy khi `self.kh` còn; gọi SAU mọi cửa cũ, ngay trước khi bấm quả chen.
  1. Xét lại vòng: i0 là ô vòng sắp thả → vòng hết làm được; khiên che hết → còn; không thì `cua.duyet_tai(kh["o"], max(tha, now), ô kế, _may_tai_cho(ô vòng, 150), truoc=[(i0, now)]) >= du_don` → còn.
     Vòng còn → trả True ngay, không tính gì thêm, không ghi lối (y như bản gốc).
  2. Vòng hết làm được → dựng sân có quả chen (`cua._lich` + `cua._san`), `tim2` từ `cua.diem_toi(x, y, h, du_doan)`. Không ô nào dư >= `du_don` → KHÔNG thả (trả False, giữ vòng).
     Còn lối → `_bo_vong("chen")`. Quả chen SẮP NỔ (`san.khoang[i0][0][0] − now < 1,3 s`, cùng mốc 1,3 s với `_rut_chac`) thì ghi `self._loi_rut` = đường tới ô dư lớn nhất (tới ô sạch đầu tiên)
     và `self._loi_chen` = ô cuối. Quả chen còn lâu mới nổ (gốc múa / farm 2,9 s) thì chỉ bỏ vòng, KHÔNG ghi lối.
  Lưu / khôi phục `cua.san_thu, cua.kq_thu`. Sự kiện `pro_chen` (gio, o, nhanh, o_vong, tha, giu_vong, du_vong, ra, du, giu_loi).
- `_dat`: gọi `_chen_duoc` ở 3 nhánh: đòn lẻ (sau `_duyet_sau`, ~1203, bác `chen_het_loi`), farm (~1217), múa (~1223). Nhánh món (`mon.nhip`) và `_dat_vong` KHÔNG đụng.
- `_rut_chac` khối giữ lối (~853–872): lối do chen (`_loi_chen == j`) còn dư >= `du_doi` thì ĐỔI `tot` sang "cho j, rút đường chắc" rồi ĐI TIẾP xuống phần xét "máy thả bom ngay" (không trả về sớm).
  Không có máy gần thì phần đó trả `tot` = lối giữ. Có máy gần mà phần đó đổi sang lối khác (~900) thì lối mới thừa hưởng `_loi_chen`. Lối thường: luật cũ, không đổi.
  `_loi_chen` thêm vào `xoa()` (~139) và thuộc tính lớp (~838); đầu mỗi lần `_rut_chac` chạy là xoá, chỉ đặt lại ở 3 nhánh giữ lối và chỗ đổi lối.
- Không đổi thông số, không nới cửa nối, không đụng file ngoài 2 file trên.

**Agent Fable đổi gì so với bản của agent Opus** (kèm lý do, số ở mục 3):
1. `_rut_chac`: bản trước `return` ngay khi giữ lối chen → BỎ QUA phần xét "máy gần thả bom ngay" đúng lúc đang chạy thoát. Nay đi tiếp xuống phần đó. Ca bàn tay mới "GIẢ có máy đứng ở 116": bản trả về sớm SAI (cứ đi 117 → 116 → 115 qua ô máy đứng), bản này ĐẠT.
2. `_chen_duoc`: bản trước ghi lối giữ cho MỌI lần bỏ vòng, kể cả quả múa / farm 2,9 s mới nổ (phát lại: 17 / 27 lần bỏ vòng là kiểu này) → ép bot về ô dư lớn nhất, cắt ngang cụm múa / farm. Nay chỉ giữ lối khi quả chen nổ trong 1,3 s (10 / 27 lần).
3. `_chen_duoc`: bản trước lần nào cũng dựng 2 sân (~3,7 ms giữa, 5,4 ms lớn nhất, đo dưới `nang.sh`). Nay xét vòng trước, vòng còn thì thôi (80 % số lần): ~2,0 ms giữa, 4,5 ms lớn nhất.
   Phép "không còn lối thì không thả" chỉ còn chạy khi vòng hết làm được: các cửa trước (`duyet_don` / `duyet_dat`, cùng lịch, cùng điểm, biên >= du_don) đã bảo đảm điều này: 2 lượt phát lại bản trước (phép này còn chạy ở mọi lần gọi) ra 0 lần "không thả" trên 293 lần gọi.
4. `_rut_chac` chỗ đổi lối (~900): lối mới thừa hưởng `_loi_chen` (bản trước mất dấu, não quay lại "don 102" do nhớ `self.nho` cũ).

`nao_pro/kiem_pro.py`: MỚI `kiem_chen()` (~dòng 792) + gọi trong `--ban-tay` sau `kiem_v3()`. 6 ca (3 ca đầu của agent Opus, đã siết; 3 ca sau mới). Phép kiểm tự viết: **chưa thẩm định**.
1. "chen giây 153,16 ..." — bàn dựng đúng cảnh (lùi 25 ms: giây 153,133, mình lệch xuống 12,2 đi lên, tuổi quả −0,025), vòng (104,) lấy từ `vong.tim`, thân đi theo hướng não, quả chen hiện sau 68 ms,
   đồng hồ `perf_counter` cố định (patch `nao_pro.time`, `vong_noi.time`), `random.seed(5)`. Đạt khi: có chen ở 102, `pro_vong vi=chen`, không nhịp nào nhắm 104 sau chen, không hết đường, tới 115 trước gốc nổ, dư nhỏ nhất >= du_don.
   Siết thêm: trên đường ra không lạc sang ô ngoài 102 / 117 / 116 / 115; `pro_chen` phải có `giu_loi`, `ra` = 115.
2. "chen mà vòng vẫn làm được (GIẢ cửa ...)" — patch `cua.duyet_tai` = 0,5. Bản trước ĐẠT cả trên bản gốc (không chứng minh gì về hàm mới); nay đòi thêm đúng 1 `pro_chen` có `giu_vong`, `du_vong` = 0,5.
3. MỚI "chen 153,16 + GIẢ có máy đứng ở 116" — `_may_tai_cho` (tầm 170) báo máy tầm 8 ở 116 từ lúc bấm: phải có `pro_rut_chac` bỏ ("cho", 115), 10 nhịp sau đi lối không qua 116, không hết đường trong 0,3 s.
4. MỚI "chen cửa thật: thả ở 102 lúc vòng 104 vừa dựng" — cảnh 1,06 s trước (5 quả, chưa có 2 quả máy chặn lối 103 → 118), không giả cửa: `du_vong` 0,085 >= du_don → giữ vòng.
5. MỚI "chen cửa thật: thả ở 115" — tia hàng 7 cắt lối ra 118: `du_vong` −1 → bỏ vòng; quả chen 2,9 s mới nổ → không ghi lối.
6. "chen mà thả xong không còn ô dư >= du_don (hốc thẳng 3 ô, tầm 2)" — vòng giả nay đặt ngay ô mình (bản trước đặt `ra` = (0,) làm `duyet_tai` tính từ điểm lệch 54 px, chỉ đạt nhờ thứ tự phép kiểm cũ).

## 3. Đã kiểm (số thật, 21/12 ~22:20–22:45, bản cuối)
- **Bàn tay đầy đủ** `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay`: **187 ĐẠT / 0 SAI**, mã thoát 0 (181 cũ + 6 ca chen). Bản của agent Opus trước khi đổi: 184 / 0.
- Riêng `kiem_chen` (`chay_chen.py`): bản sửa 6 / 6 ĐẠT; bản gốc 6 / 6 SAI (ca 1 sai thật: nhắm 104 ở +0,017…, hết đường; 5 ca kia sai vì chưa có hàm / sự kiện).
- **Phát lại 3 trận lô 19** (`dem_chen.py`, VongPro `xem=True`, qua `nang.sh`): cả 3 trận KHÔNG văng, ở cả bản gốc lẫn bản sửa.
  | Đồng hồ máy thật, bản sửa | 192205 | 191851 | 192520 |
  |---|---|---|---|
  | `_chen_duoc` gọi lúc có vòng | 47 | 44 | 57 |
  | theo nhánh múa / farm / đòn lẻ | 33 / 13 / 1 | 29 / 6 / 9 | 38 / 14 / 5 |
  | không thả | 0 | 0 | 0 |
  | thả, giữ vòng | 43 | 31 | 47 |
  | thả, bỏ vòng (trong đó giữ lối) | 4 (2) | 13 (8) | 10 (0) |
  | giờ một lần gọi: giữa / lớn nhất | 1,93 / 4,22 ms | 2,03 / 3,62 ms | 2,00 / 4,52 ms |
  | nhịp tính p50 / p99 (bản gốc, lượt chạy khác) | 3,31 / 7,55 (3,25 / 7,44) | 3,16 / 7,14 (3,05 / 7,00) | 3,19 / 7,31 (3,16 / 7,26) |
  Giờ đo dưới `nang.sh` (chậm ~1,4 lần) và lúc máy đang chạy 2–3 việc nặng; lượt bản sửa chạy lúc máy nhẹ hơn ra 3,28 / 7,45, 3,02 / 6,70, 2,99 / 6,84: không thấy nhịp tính đổi.
  27 lần bỏ vòng gồm: 10 lần quả chen rơi vào ô của vòng (trước đây vòng đó kết bằng `lo_gio`), 14 lần cửa báo −1, 3 lần cửa còn 0,027–0,031 s (< du_don 0,04).
  So gốc / sửa bằng ĐỒNG HỒ CỐ ĐỊNH (lặp lại được; 3 trận cộng): quả farm 191 → 192, quả múa 263 → 261, quả vòng (`pro_vong_tha`) 55 → 53, vòng `xong` 24 → 23, `pro_het_duong` 3 → 3.
- **192205 quanh giây 150–156:** phát lại KHÔNG chứng minh được "hết báo hết đường" vì thân trong phát lại là thân của trận thật (đã đi sang 103): cả hai bản vẫn ghi `pro_het_duong` 153,38.
  Cái thấy được: nhịp 153,158 bản sửa bấm chen, bỏ vòng, ghi lối (102, 117, 116, 115) dư 0,227 s; 5 nhịp kế (thân còn ở 102) nhắm 115 dư 0,222 → 0,148 s, bản gốc cùng các nhịp đó nhắm 104.
  Chứng minh đi tới nơi là ca bàn tay 1 (thân đi theo não): tới 115 lúc +0,299 s, dư 0,234–0,256 s, gốc nổ +0,712 s.
- Phát lại không lặp lại y hệt giữa các lần chạy (ngân sách giờ cắt theo đồng hồ máy): số ở bảng trên lệch ±2–4 mỗi lần; muốn so sạch thì dùng `dem_chen.py --dong-ho`.
  **SỬA (agent Fable, lúc làm việc 1):** dòng "so gốc / sửa bằng ĐỒNG HỒ CỐ ĐỊNH (lặp lại được)" ở trên SAI ở chữ "lặp lại được". Lúc đó `--dong-ho` chưa gieo hạt `random` (não dùng random cho số quả / quãng nghỉ của cụm múa)
  nên hai lần chạy cùng một bản vẫn khác nhau (đo lại: bản gốc chạy 2 lần ra 2 mã băm quyết định khác nhau). Các số 191 → 192, 263 → 261, 55 → 53, 24 → 23 vì vậy lẫn cả nhiễu đó, chỉ nên đọc là "không thấy đổi rõ".
  Từ việc 1 `--dong-ho` gieo hạt cố định: bản gốc chạy 2 lần ra cùng một mã băm.
- Chú ý (hành vi sẵn có, không thuộc việc 0): trong mô phỏng, tới 115 xong não quay lại 116 làm đòn lẻ dư 0,11–0,13 s rồi ra lại. Nhớ `self.nho` có thể còn ô vừa thả sau khi bóng hiện.
- Còn một kẽ sẵn có: `_khong_di_bua` và `giu_mat_chac` có thể đổi `space` thành False SAU khi `_dat` đã cho thả. Khi đó vòng đã bị bỏ mà bóng không ra (bản gốc cũng đã ghi `t_space` + `cua.cho` cho quả không ra đó). Chưa đo tần suất.

## 4. Việc 0 còn lại
- Phần agent: hết. Claude chính: kiểm file cấm (đã tự kiểm: `git diff --stat HEAD -- cham nao mon do_dac nao_pro/vong_pro.py nao_pro/thong_so_pro.json nao_pro/cua_pro.py nao_pro/vong_noi.py ...` rỗng), `cham/kiem_nhanh.sh`, Codex soi, commit.
- Trận thật mới cho biết: số `pro_chen` bỏ vòng mỗi trận (phát lại 4–15), quả vòng có giảm không (phát lại −2 / 55), nhịp mẫu → phím.

## 4b. Lỗi sẵn có "vòng đã chết theo cửa mà bot vẫn đuổi" (CHƯA sửa, chờ Claude chính quyết)
Đo bằng `dem_chen.py --c` trên 3 trận: mỗi nhịp não đang nhắm ô nối (quả đầu, không khiên) thì hỏi `duyet_tai(ô vòng, max(tha, now), ô kế, máy 150)` KHÔNG có quả chen.
- 206 vòng có nhịp đuổi (69 / 63 / 74). 22 vòng có ít nhất 1 nhịp cửa báo chết; nhịp chết / nhịp đuổi = 123 / 3402 = 3,6 % (48 / 1188, 12 / 910, 63 / 1304).
- 13 / 22 vòng chỉ chết quanh giờ thả (còn −0,07 … +0,02 s): cửa sổ bấm đóng, kết `cua_dong` / `lo_gio`, không phải lỗi.
- **9 / 206 vòng (4,4 %, ~3 mỗi trận) chết SỚM (còn 0,18–0,71 s tới giờ thả) mà vẫn đuổi 4–15 nhịp.** 192205: ô 143 (48,41), 144 (75,20), **104 (153,084, 8 nhịp, chỉ vì bom: đúng ca việc 0)**, 145 (157,52);
  191851: 168 (92,54), 163 (116,20); 192520: 89 (121,23), 159 (164,86), 177 (168,00). 5 vòng chết chỉ vì bom, 4 vòng chỉ chết trong kịch bản "máy gần thả bom".
- Cửa hỏi từ xa KHÔNG ổn định: vòng 159 báo chết 15 nhịp rồi sống lại và thả xong (`xong`); vòng 143 và 163 nhịp cuối cũng sống lại. Nên "cửa báo chết là bỏ vòng ngay" sẽ mất oan khoảng 1 / 9 vòng.
- Ca 153: vòng 104 chết từ 153,084 (lúc quả máy #274 hiện), 75 ms TRƯỚC quả chen. Sửa lỗi này tận gốc thì ca việc 0 không xảy ra; bản sửa việc 0 chỉ chặn ở đúng lúc chen.

## 5. Ghi chú cho VIỆC 1 (đường nâng cao)
- Vòng một nhịp: `nao/viec.py BoNao.quyet` (dòng 181–219): `cua.moi_nhip` → `san.tim2(x, y)` → `_chon` → `kq.duong(dich)` → `_huong(...)` → `cua.duyet_di` (thử lần lượt hướng khác nếu bị bác) → `_dat` → `cua.da_bam_space`.
  `nao/` là file chung: KHÔNG sửa; ghi đè trong `nao_pro/nao_pro.py`.
- Chọn hướng: `NaoPro._huong` → `_huong0` (~1100–1136): các nhánh đặc biệt (chạm, Đinh `_giu_tam` → `di_dung.giu_tam`, ra_kip kéo về giữa ô, khoan về giữa làn, thả lệch `_huong_lech`,
  đợi ô nối `diem_cho_tha` lệch `vong.lech_dung` px), còn lại `giu_phim.chon_huong(ts, v, x, y, ô kế, giu)` (đi về TÂM ô kế) và `huong_dung` (~103, đứng trú quanh TÂM ô, ép tường; có luật trượt làn đo 19/12).
  Sau đó `self.ck.nhip` (`di_dung.ChongKet`) gỡ kẹt ranh ô. Đây là chỗ chính để thêm làn lệch 17–18 px / dy đường hàng.
- Chỗ ngầm coi mình ở giữa ô: `_thoat`, `_thoat_noi` (~525, tính theo ô trọn + `ra_noi`), `_ra_kip`, `_o_thoat`, `_bit_duoc` (dùng `tam_px` ô trước), `_diem_cham`, `_may_tai_cho`, `cua.duyet_tai` (giả sử đứng tâm ô ± 9 px về phía ra),
  `vong.lech_dung`/`diem_cho_tha`, `_nhay_thoat` (|lệch| <= 12), `_da_mo_loi` (<= 10), khoan (<= 10 / <= 8), `huong_dung` (biên −7..+9). Ô bom = `o_cua(x, y)` = (x//40, (y+4)//40).
- Thước nửa ô có sẵn: `nao_pro/nua_o.py` (`bom_roi_diem`, `vung_chac`, `o_goc`, `dinh`, `giu_yen`); cửa dùng: `cua_pro.do_bom`, `bom_chac`, `ket_ranh`, `duyet_dung`, `diem_toi` (đã gọi `di_dung.truot`/`diem_truot` cho trượt làn).
  Đoán trượt: `mon/di_dung.py` (`truot`, `diem_truot`, `giu_tam`, `ChongKet`) — dùng lại, không viết bộ đoán thứ hai.
- Bẫy: `san.cham`/`sach_diem` tính theo px thật (thân 32×15) nên đứng lệch đúng thì cửa tự hiểu; nhưng tìm đường `tim/tim2` theo ô. Ép phím ngang khi lệch xuống + ô bên chặn + ô chéo trống → game trượt xuống hàng dưới (đo 82/83).
  Phím: luôn giữ >= 1 hướng (CHOT mục 5). Nhịp nhẹ `_nhip_tha` giữ hướng cũ nếu cửa còn cho. Đồng hồ: các ngân sách `tran_nhip`, `tran_dat`, `tran_chon` dùng `perf_counter` → bàn kiểm phải patch `nao_pro.time`/`vong_noi.time` (như `kiem_v3`, `kiem_chen`).

## 6. Lệnh / script hữu ích (thư mục tạm `/private/tmp/claude-501/s/457364351353/scratchpad/agent_buoc2/`)
- Sự kiện + phím + vị trí thật quanh một giây: đọc thẳng jsonl.gz (dòng có `sk`, `phim`, `nguoi`, `bong`); kết quả mẫu: `that_153.txt`. Bóng hiện/mất: đoạn quét `bong` theo id (đã dùng, xem mục 1).
- `xem_153.py FILE TU DEN`: phát lại bằng VongPro, in quyết định + kh + khoang từng nhịp trong khoảng (chạy qua `do_dac/nang.sh`, ~1 phút). Kết quả bản gốc: `goc_153.txt`.
- `canh_153.py T0 LY`: dựng tay cảnh 153,16 lùi T0 giây, lệch y LY, mô phỏng 0,6 s, in từng nhịp. `chay_canh.sh` (chưa chạy được lần nào: bị ngắt) = cùng thứ đó với đồng hồ cố định.
- `chay_chen.py [đường dẫn nao_pro.py gốc]`: chạy riêng `kiem_chen` trên bản sửa / bản gốc. Bản gốc lấy bằng `git show HEAD:Bot_auto/nao_pro/nao_pro.py > .../goc/nao_pro.py`.
- Bàn tay đầy đủ: `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python nao_pro/kiem_pro.py --ban-tay` (~1,5 phút).
- (Fable) `dem_chen.py [--goc ĐƯỜNG_DẪN_nao_pro_gốc] [--dong-ho] [--c] [--in TỪ ĐẾN] FILE...`: phát lại cả trận, đếm `pro_chen` / `pro_vong` / `pro_don` / `pro_het_duong`, đo giờ `_chen_duoc` và nhịp tính;
  `--dong-ho` = đồng hồ máy cố định (lặp lại được, để so gốc / sửa); `--c` = đo mục 4b; `--in` = in quyết định từng nhịp trong khoảng giây. `chay_dem.sh TÊN_KQ [tham số]` chạy 3 trận lô 19 qua `nang.sh` (~3–5 phút).
  Kết quả: `dem_goc_1.txt`, `dem_sua_1.txt` (bản agent Opus), `dem_c_1.txt` (mục 4b), `dem_sua_3.txt` (bản cuối), `dem_dh_goc.txt` / `dem_dh_sua.txt` (đồng hồ cố định), `ban_tay_3.txt` (187 / 0).
- (Fable) `thu_song.py` (cửa thật lúc vòng vừa dựng), `thu_may.py Ô` (giả máy đứng ở Ô trên lối giữ), `banA/nao_pro.py` (bản "trả về sớm" để đối chứng ca 3).
