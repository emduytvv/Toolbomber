# NỐI TIẾP · não chuyên nghiệp HLM36 · viết lại 21/12/2026 ~14:00 (ĐỌC FILE NÀY TRƯỚC sau khi compact)

Người dùng dặn 13:59: "tóm tắt vào folder để tôi compact". File này là bản ghi đó. Số liệu từng lô + từng vòng: bảng "Tiến độ" cuối [tai_lieu/thiet_ke/ke_hoach_pro_v2.md](tai_lieu/thiet_ke/ke_hoach_pro_v2.md). Bản NOI_TIEP dài của sáng 21/12 (từng mốc 04:50 → 13:22): `git show 4d38cbe:Bot_auto/NOI_TIEP.md`.

## 0b. CẬP NHẬT 15:15 ngày 21/12 (MỚI NHẤT; đọc mục này trước)
- **Nền đang dùng: `cf33657` = bước 3 gói A đã qua Codex sửa 1** (báo cáo [20261221_buoc3_goi_a_sua1.md](tai_lieu/phan_tich/20261221_buoc3_goi_a_sua1.md); Codex hết lượt lần 8 lúc 14:45 giữa chừng, người dùng báo có lại ~14:51, đã làm nốt). Bàn tay chạy RIÊNG 144/144; lọc `1504`: diễn tập 40/40 + bàn cảnh 187/187 dính 0, hết đường 0, văng 0. Lượt lọc đó bàn tay báo 7 SAI giả vì máy quá tải (người dùng mở League of Legends + Codex + 8 luồng, tải 25): **bàn tay có ca nhạy giờ thật, máy nặng thì chạy lại riêng**.
- **ĐANG CHẠY 3 thứ:**
  1. **Agent Fable gói 3B** `a1537ee689314babe` (từ 15:13; đề bài [de_bai_buoc3_goi_b.md](tai_lieu/thiet_ke/de_bai_buoc3_goi_b.md), gốc `cf33657`, thư mục tạm `scratchpad/buoc3_goi_b/`). Xong → kiểm diff ngoài danh sách → lọc → commit → lô → Codex soi → Codex khác sửa → báo người dùng số bước 3 → HỎI sang bước 4.
  2. **Phiên Codex soi `01a2913b-…` kiểm lại bản sửa** (từ 15:05, PID bash `21277`, đề bài `tai_lieu/de_bai/codex_soi_buoc3_goi_a_sua1.txt`, log `do_dac/ban_ghi/codex_log/soi_buoc3_goi_a_sua1.log`, dấu `XONG_CODEX_SOI_SUA1 ma`, báo cáo `tai_lieu/phan_tich/20261221_buoc3_goi_a_soi_sua1.md`).
  3. **Lệnh chờ lô 17** (chạy rời PID `32841`, log `do_dac/ban_ghi/lo17.log`, script `scratchpad/lo17/cho_lo17.sh` → `lo17.sh`): mỗi 60 s hỏi `truoc_tran.py`; khi người dùng đóng League of Legends thì TỰ đánh lô 17 `--cu ee8f5d7 --moi cf33657 --ten lo17` (khoá bận thì thử lại). Dấu kết thúc `XONG_LO17 ma`. Xong → `PY cham/bang_diem.py --lo do_dac/ban_ghi/lo_lo17.json` → nối phiên Codex soi để soi lô 17.
- **15:17 Codex soi kiểm lại bản sửa XONG** ([20261221_buoc3_goi_a_soi_sua1.md](tai_lieu/phan_tich/20261221_buoc3_goi_a_soi_sua1.md), commit `150a5c9`): **B · GIỮ `cf33657`, sửa thêm TRƯỚC khi tin dùng cho 3B**: (1) `mon_danh.py` 234–266 tách "hụt chắc / gặp khiên / không rõ" (chỉ bồi khi hụt chắc); (2) `tinh_trung.py` `_du` 251–274 sai 2 / 10 ca trên đường né (cả hai chiều); (3) giữ `chi_ghi = ["remote"]`, đo riêng P đặt kíp cho cụm dày. Việc (1) + (2) giao phiên Codex sửa não `01a294ae-…` SAU KHI agent 3B nộp (đang chung file). Đã nhắn agent 3B 4 điều này (SendMessage 15:20).
  Số quan trọng: trên 75 cú KHÔNG bị P chọn (11 trận lô 14–16), Brier phép cũ / `0abbb53` / `cf33657` = 0,369 / 0,260 / 0,262 (Bóng điều khiển lúc kích 0,464 / 0,203 / 0,210; lúc đặt 0,427 / 0,362 / 0,436; Đinh 0,255 / 0,248 / 0,246; Phi tiêu 0,411 / 0,387 / 0,387) → P hơn phép cũ trong trận thật, trừ P lúc đặt Bóng điều khiển.
- **ĐANG CHẠY thứ 4 (từ 15:19): phiên Codex MỚI sửa BẢNG ĐIỂM `01a297af-222e-7e51-aa54-3d9f6a847c1a`**, PID bash `33853`, đề bài `tai_lieu/de_bai/codex_sua_bang_diem_3.txt`, log `do_dac/ban_ghi/codex_log/sua_bang_diem_3.log`, dấu `XONG_CODEX_SUA_BANG_DIEM3 ma`, báo cáo `tai_lieu/phan_tich/20261221_sua_bang_diem_3.md`. Lý do: bảng điểm tính dư "món ích" khi khiên máy bật TRƯỚC nổ (lô 14–16: 78 → 51 cú ích nếu bỏ). Xong → kiểm `cham/kiem_bang_diem.py` → commit → phiên soi kiểm lại ngắn → chấm lô 17 bằng bảng mới. **Chưa chấm lô 17 khi bảng điểm còn đang sửa.**
- Sau các việc trên, Codex còn nợ: bộ mẫu đòn món việc B + D.

## 0a. (cũ) CẬP NHẬT 14:20 ngày 21/12
- **Game HLM36 ĐÃ ĐƯỢC TRẢ QUYỀN** (người dùng 14:11 "bạn làm đi"): gỡ cờ, tool rời phòng R1011 về sảnh 14:15, `truoc_tran.py` = NÊN ĐÁNH.
- **Codex soi lô 15 + 16 XONG 14:15** ([20261221_pro_lo15_16.md](tai_lieu/phan_tich/20261221_pro_lo15_16.md), commit `b49c4ff`): **A · GIỮ `0abbb53`**. Lô 16 đảo chiều lô 15 (máy chết 2 → 10; gộp nhốt do bom mình / phút 2,33 → 2,68; Phi tiêu ích 4/8 → 6/7; dính 0). Nhưng P mới trong trận thật chưa hơn phép cũ (Brier 40 cú rõ 0,234 → 0,274) + 2 lỗi tính + nhãn `pro_mon_kq` sai + giờ đặt → nổ của Bóng điều khiển ước trễ gấp đôi.
- **ĐANG CHẠY (từ 14:17): phiên Codex SỬA não `01a294ae-…`**, PID bash `82181`, đề bài `tai_lieu/de_bai/codex_sua_buoc3_goi_a.txt` (7 việc), log `do_dac/ban_ghi/codex_log/sua_buoc3_goi_a.log`, dấu kết thúc `XONG_CODEX_SUA_3A ma`, báo cáo `tai_lieu/phan_tich/20261221_buoc3_goi_a_sua1.md`. Được sửa: `tinh_trung.py`, `mon_danh.py`, `kiem_pro.py` (thêm ca), khối `trung`.
- **Sau khi Codex sửa xong:** kiểm diff ngoài danh sách rỗng → `cham/kiem_nhanh.sh … 8` → commit → lô 17 `--cu ee8f5d7 --moi <bản sửa>` (+ lô đảo nếu cần) → cùng lúc giao **agent Fable gói 3B** trên bản sửa (đề bài nháp đã có: [de_bai_buoc3_goi_b.md](tai_lieu/thiet_ke/de_bai_buoc3_goi_b.md), commit `0d9889e`; trước khi giao: sửa mục HIỆN TRẠNG theo kết quả sửa) → phiên Codex soi `01a2913b-…` kiểm lại bản sửa + lô 17.
- Lưu ý mới: Codex soi từng giữ một phiên python tương tác trong `nang.sh` suốt buổi → khoá chung bị giữ, tool không rời được phòng (đã dặn trong đề bài sửa: lệnh nặng chạy xong là thoát).

## 0. (cũ, 14:00 ngày 21/12)
- **Đang ở BƯỚC 3 (ba món kích nổ), gói 3A đã code xong, đang chờ chấm.** Bước 0, 1, 2 đã khép.
- **GAME HLM36 ĐANG BỊ TOOL TỰ KHOÁ (cờ nhường quyền):** 13:58:02 giữa trận 6/6 của lô 16, tool thấy cửa sổ game được đưa lên trước ("người dùng đã cầm game") → không gửi phím / chuột nữa, KHÔNG dọn phòng. HLM36 (PID 4339, nick `xHyo`) đang ở PHÒNG CHỜ của phòng khoá **R1011** cùng 4 máy. **KHÔNG đụng game cho tới khi người dùng nói "trả quyền"**; khi đó: `PY nao_pro/an_toan.py --tra-quyen 4339` → `PY nao_pro/phong_lo.py dung_roi` hoặc đường dọn của tool để về sảnh → `PY nao_pro/truoc_tran.py` phải ra NÊN ĐÁNH. Chưa trả quyền thì `truoc_tran.py` báo KHÔNG NÊN ĐÁNH (đúng).
- **Codex:** hết credits lần 7 lúc 12:32; **người dùng báo 13:59 "có codex rồi"**. **ĐANG CHẠY đúng 1 việc (từ 14:01): Codex SOI lô 15 + 16 + diff gói 3A** (mục 1 việc 1; chạy rời, PID bash `80815`, kết thúc có dòng `XONG_CODEX_SOI_LO1516 ma` trong log; lúc 14:02 đã chạy thật, 0 lỗi credits). Sau compact: `kill -0 80815` còn sống thì đặt lệnh chờ nền theo PID; đã xong thì đọc báo cáo `tai_lieu/phan_tich/20261221_pro_lo15_16.md`; log có "out of credits" thì báo người dùng. Không agent Claude nào đang chạy. Không lô nào đang chạy.
- Cây làm việc sạch phần của mình (`TIEN_DO.md` và `san_boss/` là của phiên cày vàng, không commit hộ).

## 1. VIỆC TIẾP THEO, theo thứ tự (làm luôn, không hỏi, trừ chỗ ghi HỎI)
1. **Codex SOI lô 15 + 16 + diff gói 3A** (phiên soi não `01a2913b-6e8d-72e0-869d-0ef6acf7de26`, resume; đề bài `tai_lieu/de_bai/codex_soi_lo15_16.txt`, log `do_dac/ban_ghi/codex_log/soi_lo15_16.log`, báo cáo `tai_lieu/phan_tich/20261221_pro_lo15_16.md`). Câu hỏi chính: (a) bản 3A hạ ít máy hơn hẳn ở lô 15 (8 → 3; chạm chết 8/18 → 3/12) dù nhốt ngang nhau: vì sao; (b) P mới đúng tới đâu trong trận thật (`pro_xet_mon`, `pro_mon_kq`); (c) họ gói C hạ máy đầu muộn hơn gói B ~55 s ở cả 3 lô 12 / 13 / 14: vì sao; (d) chọn: giữ `0abbb53` / giữ nhưng tắt công tắc / về `ee8f5d7`.
2. Sau soi: lỗi thì giao phiên Codex SỬA não `01a294ae-6598-7ce2-822b-4b264f3eb3d2` → `cham/kiem_nhanh.sh <thư mục mới> 8` → commit → lô (cần người dùng TRẢ QUYỀN game trước) → báo người dùng số trước / sau của gói 3A.
3. Codex làm nốt bộ mẫu đòn món (việc B: phân bố phản xạ của máy + bảng "quãng phải đi × trễ → tỉ lệ thoát"; việc D: hướng ở ngã rẽ): resume phiên `01a2913b-…` với đề bài `tai_lieu/de_bai/codex_bo_mau_don_mon.txt` + lời "làm nốt B, D, ghi nối báo cáo". Chỉ chạy khi không có phiên Codex khác.
4. **Gói 3B** (agent Fable 5.2 high; viết đề bài theo `tai_lieu/thiet_ke/mau_de_bai.md`, thiết kế `tai_lieu/thiet_ke/pro_tan_cong.md` mục C4, C5, C6, B4): kéo 2–3 quả rồi kích; Bóng điều khiển làm KÍP cho cụm dày (đây là chỗ gỡ Bóng điều khiển: P lúc KÍCH đoán tốt 23/24, P lúc ĐẶT đoán kém); hụt thì bồi món khác trong 0,76 s; chọn món theo P; bom địch làm gốc cho Phi tiêu. → lọc → lô → soi → báo.
5. Báo người dùng số trước / sau của bước 3 → **HỎI phép sang bước 4** (dồn địch hết đường + nối tự do; sau bước 4 dựng nick xyztt cho 2 bot đấu).
6. Việc nhỏ treo (giao Codex khi rảnh): bảng điểm tách "có nổ" khỏi "xác nhận do tiêu" + không tính "giảm túi do đổi món nhặt" là dùng (`20261221_pro_lo10.md` mục 4); bước 1 kênh đọc riêng `nao_pro/doc_o_them.py`; "đứng lệch sẵn khi rình" (A2 của nửa ô) và ném Phi tiêu lối đứng lệch (0 lần dùng được) xem lại khi bước 3–4 đổi cách đánh.

## 2. Kế hoạch 7 bước tới đâu
| Bước | Trạng thái |
|---|---|
| 0. Sửa lỗi nền | XONG 21/12 02:31, nền `07af325`. |
| 1. Tool phân tích địch | Dùng được để GHI + PHÂN TÍCH (`0487c3f`); chưa nối vào quyết định đánh (não không chạy `mon/so_dich.SoDich`). |
| 2. Nửa ô | **KHÉP 11:45 ngày 21/12** (người dùng chọn "Sang bước 3"). Gói A (đo trực tiếp) dừng sau 13 trận / 11 lượt, thay bằng rút số từ 86 bản ghi (`do_dac/SO_DO.md` mục L). Gói B `e4ed044`: thước `nao_pro/nua_o.py`, gỡ kẹt sát ranh, thả lệch quả nối. Gói C `4759c22` → vá `ee8f5d7`: Phi tiêu giữ hướng ≥ 50 ms, Bóng điều khiển kích sau ≥ 120 ms, ném lệch (chưa dùng được lần nào), kích lệch TẮT. Được: 30 trận lô 11–14 dính 0; thả lệch 6/6 đúng ô + nổ cùng + không dính (tuổi quả ~232 ms so với 333 ms); Phi tiêu 7/7 trúng; ĐK bấm lại 0/18. Chưa được: nửa ô dùng còn ít (< 1 lần thả lệch / trận); chưa thấy đánh mạnh hơn. |
| 3. Ba món kích nổ | **ĐANG LÀM** (từ 11:45). Gói 3A `0abbb53` code xong + lọc sạch, lô 15 xong, lô 16 được 5/6 trận, chờ Codex soi. Gói 3B: chưa. |
| 4–7 | chưa. Sau bước 4 mới dựng nick xyztt cho 2 bot đấu. |

## 3. Điều người dùng chốt hôm 21/12 (đã ghi CLAUDE.md / CHOT.md)
- 01:25 "cứ chủ động fix thôi không cần dừng lại hỏi mấy câu nhỏ": sửa lỗi, chọn ngưỡng, sửa thêm vòng hay đánh luôn, thứ tự giao việc → Claude tự quyết theo hướng an toàn rồi báo. VẪN hỏi: rank / người thật, tiêu Xu, đổi cách chơi lớn, sang bước mới.
- 06:18 hỏi "sao lại có máy Rất dễ": chỉ ở trận ĐO; máy yếu tự nhốt mình rồi chết (8/9 trận hết ở giây 30–70); đã bỏ. Lô luôn đánh **4 máy Cực khó**.
- 06:45 (nguyên văn) **"đứng 1 phần ở hàng, cột đó, vẫn đặt bom được ở hàng, cột đó, nhưng không dính dame"** = định nghĩa nửa ô (CHOT.md mục 4). Và lời cũ 20/12 "không chờ đo hết mới làm": Claude đã sa vào đo trực tiếp gần 4 tiếng, sai với lời này.
- 08:48–08:52 "máy không bật gì nhiều nên cứ cho chạy nhanh" + "các agent thì vẫn làm từ từ, không nhiều agent song song quá, hết usage" → phần MÁY tăng tốc (`kiem_nhanh.sh … 8` luồng; lọc sạch là đánh lô luôn, Codex soi sau / lúc lô chạy; Codex được chạy phép thử song song); AGENT: mỗi lúc tối đa 1 agent Claude + 1 phiên Codex.
- 11:45 (hộp chọn) **"Sang bước 3"**.
- Giữ nguyên: Claude Fable 5.2 high = tư duy + code; một phiên Codex SOI; phần SỬA sau soi do phiên Codex KHÁC làm; Codex hết credits → báo người dùng rồi ĐỢI, không làm thay; 1 lô = 6 trận xen kẽ; phòng giả chỉ là bộ lọc; chỉ tập trên HLM36; trận tập phòng khoá thì Claude chủ động dựng và đánh; tool không chiếm chuột / bàn phím; bộ nhớ game chỉ đọc.

## 4. Trạng thái code (nhánh bot-auto, không đẩy lên mạng)
- Não: `07af325` (nền bước 0) = `9d87ee7` → **`e4ed044` (bước 2 gói B)** → `4759c22` (gói C) → **`ee8f5d7` (NỀN BƯỚC 3: gói C vá + `mon.kip_lech` false)** → **`0abbb53` (bước 3 gói A, chờ chấm)**.
- Gói 3A: `nao_pro/tinh_trung.py` (mới; `TinhTrung.tinh` = phép tính trúng C1, `_nhanh` = dự đoán hướng C2), `nao_pro/mon_danh.py` (`KhiNao.P`, `_xet*`, `_ghi_xet`, `_kq_*`), khối `trung` trong `nao_pro/thong_so_pro.json`: `bat` true; Phi tiêu bấm theo P; Đinh qua cả P lẫn công thức cũ (`boc: ["pin"]`); **Bóng điều khiển chỉ ghi P** (`chi_ghi: ["remote"]`); ngưỡng giết 0,6 / bào 0,7; `phan_xa.may` 0,20 s, `nguoi` 0,15 s. Sự kiện: `pro_xet_mon` (mỗi lần xét; lý do từng địch ở `P_vi`), `pro_mon_kq` (kết quả thật từng địch), `pro_xet_loi`.
- Sự kiện bước 2: `pro_tha_lech_vao / _bo / pro_tha_lech / _gui / _kq / pro_tha_lech_khong`, `pro_go_ranh`, `pro_o_ngo`, `pro_nem_kq`, `pro_kip_kq`, `pro_nem_khong` (có `vi`), `pro_nem_lech_*`, `pro_kip_lech_*`, `pro_dung_lech`.
- Bộ mẫu đòn món (thước chấm P): `do_dac/ban_ghi/bo_mau_don_mon.json` (289 đòn, 618 cặp đòn × máy, 40 trận lô 5–13) + `tai_lieu/phan_tich/20261221_bo_mau_don_mon.md`. Phép tính cũ Brier 0,226 (Đinh 0,092, Phi tiêu 0,241, ĐK 0,351) → mới 0,170 (tập kiểm lô 5–11: 0,208 → 0,177); hụt ở nhóm P ≥ 0,9: 27 → 8.
- Hạ tầng đánh lô `ec6f81e` + `vong_pro.choi_that` vá ở gói A bước 2 (canh người tới hết dọn, mã 11 khi phòng có thể còn mở, mã 7 = cổng khoá cần người). Công cụ đo `do_dac/do_dinh_luot.py` tới `2119f46` (không dùng nữa). Mẫu cấp máy: `nao_pro/mau/level_thuong.png`, `level_de.png`, `level_rat_de.png`.
- Commit tài liệu mới nhất trước file này: `4d38cbe`.

## 5. Số các lô hôm 21/12 (4 máy Cực khó, mỗi bên 3 trận; cũ → mới)
| Lô | Cặp bản | Bảng điểm | Dính | Nhốt do bom mình / phút | Máy chết | Ghi chú |
|---|---|---|---|---|---|---|
| 10 | `fbbc6f8` → `07af325` | GIỮ | 0 → 0 | 2,84 → 3,98 | 11 → 11 | chốt nền bước 0 |
| 11 | `9d87ee7` → `e4ed044` | GIỮ | 0 → 0 | 2,15 → 3,22 | 6 → 7 | thả lệch chỉ 1 lần (chốt nhịp dài 12 ms đặt sai) |
| 12 | `e4ed044` → `4759c22` | chưa kết luận | 0 → 0 | 2,57 → 2,00 | 7 → 6 | hạ máy đầu 68 → 123 s |
| 13 (đảo) | `e4ed044` → `4759c22` | chưa kết luận | 0 → 0 | 2,89 → 2,33 | 9 → 9 | hạ máy đầu 66 → 116 s |
| 14 (đảo) | `e4ed044` → `ee8f5d7` | GIỮ | 0 → 0 | 2,21 → 2,99 | 8 → 9 | hạ máy đầu 44 → 107 s |
| 15 | `ee8f5d7` → `0abbb53` | chưa kết luận | 0 → 0 | 2,56 → 2,67 | **8 → 3** | Phi tiêu dùng 6 ích 3 → dùng 3 ích 3; Đinh 6/9 → 5/9; ĐK 4/9 → 7/9; chạm chết 8/18 → 3/12 |
| 16 (đảo) | `ee8f5d7` → `0abbb53` | không chấm được (mã 7) | 0 trong 5 trận sạch | chưa chấm | chưa chấm | 5 trận sạch: mới 134115 (172,8 s), 134737, 135408 (138,6 s); cũ 134422, 135051. Trận 6 (cũ, 135641) hỏng vì tool tự khoá |
Dao động của cùng một bản qua các lô rất lớn (gói B: 3,22 / 2,57 / 2,89 / 2,21): 3 trận mỗi bên chỉ đủ để bắt hồi quy an toàn, không đủ để kết luận mạnh / yếu hơn 20 %.

## 6. Lệnh hay dùng (từ `Bot_auto/`, PY = `~/SacNuocAutoClick/.venv/bin/python`)
- Kiểm máy: `PY nao_pro/truoc_tran.py`. Trạng thái phòng (chỉ đọc): `PY nao_pro/phong_lo.py kho`. Dựng phòng khoá rồi rời: `PY nao_pro/phong_lo.py dung_roi`.
- Lô 6 trận: `python3 do_dac/chay_roi.py do_dac/ban_ghi/loN.log bash -c "cd ~/BomberTool/Bot_auto && PY -u nao_pro/danh_lo.py --cu <commit> --moi <commit> --ten loN [--dao]; echo XONG_LON ma \$?"` → `do_dac/ban_ghi/lo_loN.json`. LUÔN dùng commit cho cả hai bên. Hai lô liền: mẫu script `/private/tmp/claude-501/s/756992140192/scratchpad/lo11/hai_lo.sh` (có thể đã bị dọn; viết lại dễ).
- Chấm: `PY cham/bang_diem.py --lo do_dac/ban_ghi/lo_loN.json [--tung-tran]`.
- Lọc phòng giả (8 luồng, ~5 phút): `python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash -c 'cd ~/BomberTool/Bot_auto && bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> 8; echo "XONG_KIEM_NHANH ma $?"'` (mã 0 = sạch). Bàn tay: `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` (đang 134/134).
- Codex nối phiên: `python3 do_dac/chay_roi.py do_dac/ban_ghi/codex_log/<tên>.log bash -c 'cd ~/BomberTool && codex exec resume -m gpt-6.3-astra -c model_reasoning_effort="high" -c approval_policy="never" --skip-git-repo-check -o Bot_auto/do_dac/ban_ghi/codex_log/<tên>.out <id phiên> - < Bot_auto/tai_lieu/de_bai/<đề bài>.txt; echo "XONG_<TÊN> ma $?"'`. `chay_roi.py` in ra PID: **chờ theo PID** (`while kill -0 <PID> 2>/dev/null; do sleep 15; done`, chạy nền), KHÔNG chờ theo dòng `HET ma` (Codex có thể in lại log khác). Hết credits: log có "out of credits" / "usage limit" → báo người dùng, đợi. Nối khi phiên còn chạy thì báo "already has an active writer" (vô hại). Dặn Codex viết báo cáo SỚM rồi bổ sung.
- Agent Claude: công cụ Agent, `model: "fable"`, `effort: "high"`, đề bài để trong file rồi bảo agent đọc; gọi lại agent cũ bằng SendMessage theo mã agent. Agent hay sửa nhầm ca bàn tay cũ / dùng heredoc cho script tạm: kiểm `git diff HEAD -- nao_pro/kiem_pro.py | grep "^-"`.
- Sau khi ai đó nộp code: `git diff --stat HEAD -- cham nao mon do_dac nao_pro/dat_lo.py nao_pro/mo_tran.py nao_pro/do nao_pro/vong_pro.py nao_pro/dien_tap.py` phải RỖNG (trừ file đề bài cho phép).
- zsh không tách chữ ở `$BIEN` chứa nhiều tên file: ghi thẳng tên file hoặc viết script bash.

## 7. Phiên / agent
- **Codex soi:** não + lô + phân tích số `01a2913b-6e8d-72e0-869d-0ef6acf7de26` (soi lô 6–14, gói B, gói C, rút số nửa ô, dựng bộ mẫu); hạ tầng + công cụ đo `01a29274-d1e5-7750-8041-c88192c33f8b`; bước 1 `01a29165-676f-7f60-9c72-51e9c7160ad7`.
- **Codex sửa:** não `01a294ae-6598-7ce2-822b-4b264f3eb3d2` (bước 0 vòng 3, gói B sửa 1, gói C sửa 1); hạ tầng + công cụ đo `01a292e2-fd33-7122-b30c-357fbf6e34c5`; bước 1 `01a292c4-08b4-7aa1-97ec-b51b47306c56`.
- **Agent Fable đã xong (gọi lại bằng SendMessage nếu cần):** bước 2 gói B `a79e71a7f7e97c157`; gói C `ae129bfe7040ebf07`; **bước 3 gói A `a7ea99e4f1fe2a4e4`** (kết quả tạm ở `/private/tmp/claude-501/s/756992140192/scratchpad/buoc3_goi_a/`).
- Codex hết credits 7 lần trong 22 tiếng (16:28, 20:55, 01:33, 03:32, 07:02, 08:39, 12:32). Phiên Claude khác trên máy: "Tool treo cày vàng 3 nick"; phiên này KHÔNG sửa gì trong `san_boss/`, không commit `TIEN_DO.md` hộ.

## 8. Báo cáo quan trọng (tai_lieu/phan_tich/) và đề bài
`20261221_so_nua_o_tu_ban_ghi.md` (số nửa ô từ 86 bản ghi) · `20261221_buoc2_goi_b_soi.md`, `20261221_buoc2_goi_b_sua1.md` · `20261221_pro_lo11.md` · `20261221_pro_lo12_13.md` · `20261221_buoc2_goi_c_sua1.md` · `20261221_bo_mau_don_mon.md` · `20261221_pro_lo10.md`. Đề bài: `tai_lieu/thiet_ke/de_bai_buoc2_goi_b.md`, `de_bai_buoc2_goi_c.md`, **`de_bai_buoc3_goi_a.md`**; `tai_lieu/de_bai/codex_*.txt`. Thiết kế: `tai_lieu/thiet_ke/pro_tan_cong.md` (bước 3–4: mục C, A, B), `pro_nen_tang.md` (nửa ô, khiên, Lò xo), bản người dùng chốt `thao_luan_slide_20261220.md` mục 5.

## 9. Còn nợ người dùng
- Số trước / sau của gói 3A (sau khi soi lô 15 + 16) và nhận định "bản 3A hạ ít máy hơn".
- Câu chưa giải thích: họ gói C hạ máy đầu muộn hơn gói B ~55 s ở 3 lô.
- Món mã 42 trong bộ nhớ là gì (chụp hình gửi khi gặp). Game Sặc Nước PID 693 mở không có dylib từ chiều 20/12 (tool không dùng): nhắc đóng khi tiện.
