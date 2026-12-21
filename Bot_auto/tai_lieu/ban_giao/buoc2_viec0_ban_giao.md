# Bàn giao bước 2 · VIỆC 0 (lỗi "tự thả chen làm mất lối") · 21/12/2026

Đề bài: [../thiet_ke/de_bai_buoc2_duong_nang_cao.md](../thiet_ke/de_bai_buoc2_duong_nang_cao.md) (mục VIỆC 0). Bản gốc: commit c09abc6 (não = e6ca429). Agent trước (Opus) dừng theo lệnh Claude chính, chưa commit.
Thư mục tạm của agent trước: `/private/tmp/claude-501/s/457364351353/scratchpad/agent_buoc2/` (có thể bị dọn khi khởi động lại máy).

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

## 2. Đã sửa (chưa commit; `git status`: chỉ ` M nao_pro/nao_pro.py`, ` M nao_pro/kiem_pro.py`; +103/−5 dòng)
`nao_pro/nao_pro.py`
- MỚI `NaoPro._chen_duoc(i0, x, y, h, nhanh)` (~dòng 1236): chỉ chạy khi `self.kh` còn; gọi SAU mọi cửa cũ, ngay trước khi bấm quả chen.
  Dựng sân có quả ở i0 (`cua._lich([(i0, now, suc)])` + `cua._san`), tìm `tim2` từ điểm `cua.diem_toi(x, y, h, du_doan)`. Không ô nào dư >= `du_don` → KHÔNG thả (trả False).
  Còn lối: vòng còn làm được (i0 không phải ô vòng sắp thả; khiên che hết; hoặc `cua.duyet_tai(kh["o"], max(tha, now), ô kế, _may_tai_cho(ô vòng, 150), truoc=[(i0, now)]) >= du_don`) → giữ vòng như cũ.
  Không → `_bo_vong("chen")` + `self._loi_rut` = đường tới ô dư lớn nhất (tới ô sạch đầu tiên) + `self._loi_chen` = ô cuối. Lưu/khôi phục `cua.san_thu, cua.kq_thu`. Ghi sự kiện `pro_chen`
  (gio, o, nhanh, o_vong, tha, giu_vong, du_vong, ra, du).
- `_dat`: gọi `_chen_duoc` ở 3 nhánh: đòn lẻ (sau `_duyet_sau`, ~1200, bác `chen_het_loi`), farm (~1214), múa (~1220). Nhánh món (`mon.nhip`) và `_dat_vong` KHÔNG đụng.
- `_rut_chac` khối giữ lối (~853–869): lối do chen (`_loi_chen == j`) còn dư >= `du_doi` thì giữ tiếp ("rút đường chắc"), không đổi sang đích khác; lối thường giữ nguyên luật cũ.
  `_loi_chen` thêm vào `xoa()` (~139) và thuộc tính lớp (~838).
- Không đổi thông số, không nới cửa nối, không đụng file ngoài 2 file trên.

`nao_pro/kiem_pro.py`: MỚI `kiem_chen()` (~dòng 792) + gọi trong `--ban-tay` sau `kiem_v3()` (~1667). 3 ca:
1. "chen giây 153,16 ..." — bàn dựng đúng cảnh (lùi 25 ms: giây 153,133, mình lệch xuống 12,2 đi lên, tuổi quả −0,025), vòng (104,) lấy từ `vong.tim`, thân đi theo hướng não, quả chen hiện sau 68 ms,
   đồng hồ `perf_counter` cố định (patch `nao_pro.time`, `vong_noi.time`), `random.seed(5)`. Đạt khi: có chen ở 102, `pro_vong vi=chen`, không nhịp nào nhắm 104 sau chen, không hết đường, tới 115 trước gốc nổ, dư nhỏ nhất >= du_don.
2. "chen mà vòng vẫn làm được ..." — patch `cua.duyet_tai` = 0,5: giữ vòng, không ghi lối (bản gốc cũng ĐẠT: chứng minh không đổi hành vi).
3. "chen mà thả xong không còn ô dư >= du_don (hốc thẳng 3 ô, tầm 2)" — gọi thẳng `_chen_duoc`: không thả, giữ vòng.

## 3. Đã kiểm (số thật)
- Chỉ `kiem_chen` (script `scratchpad/agent_buoc2/chay_chen.py`, chạy thẳng, ~1 s):
  BẢN SỬA: 3/3 ĐẠT. Diễn biến (mô phỏng không đồng hồ cố định, `canh_153.py 0.025 12.2`): bấm chen +0,017 s, cùng nhịp bỏ vòng, đi 117→116→115 dư 0,245–0,256 s, tới 115 lúc +0,299 (gốc nổ +0,712).
  BẢN GỐC (`chay_chen.py .../goc/nao_pro.py`): ca 1 SAI — nhắm 104 ở +0,017…+0,042…, `pro_vong khong_muc_tieu`, `pro_het_duong` + cuu_nguy kéo dài, dư nhỏ nhất 0,0; ca 2 ĐẠT; ca 3 SAI (hàm chưa có).
- CHƯA chạy: `kiem_pro --ban-tay` đầy đủ (phải chạy qua `do_dac/nang.sh`, nền 181/181 → nay phải là 184/184); phát lại 192205 quanh 150–156 bằng bản sửa; chưa đo nhịp tính.
- Chú ý sau khi sửa: trong mô phỏng, tới 115 xong não (luật cũ) quay lại 116 làm đòn lẻ dư 0,11–0,13 s, rồi ra lại — hành vi sẵn có, không thuộc việc 0. Thêm: nhớ `self.nho` (đòn quét lúc quả chen chưa hiện)
  có thể còn ô 102 sau khi bóng hiện ("don dich 102" trong bản sửa trước khi thêm `_loi_chen`) — lỗi nhỏ sẵn có, chưa sửa.

## 4. Việc còn lại của việc 0 (theo thứ tự)
1. `cd Bot_auto && do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python nao_pro/kiem_pro.py --ban-tay` → phải đạt hết (khoảng 184 dòng ĐẠT, 0 SAI). Sai ca cũ nào thì soi `_chen_duoc` / khối `_loi_chen`.
2. Phát lại 192205 bằng bản sửa (`scratchpad/agent_buoc2/xem_153.py FILE 150 156` qua nang.sh, hoặc `nao_pro/vong_pro.py --xem FILE`) — ghi: có `pro_het_duong` nào quanh 150–156 do quả chen không (lưu ý phát lại vốn lệch trạng thái, xem mục 1), không văng lỗi.
3. Phát lại thêm 191851, 192520 không văng; xem số `pro_chen` (tha / giu_vong) để biết tần suất.
4. Báo Claude chính theo mẫu "Báo lại" của đề bài (diff ở mục 2 file này).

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
