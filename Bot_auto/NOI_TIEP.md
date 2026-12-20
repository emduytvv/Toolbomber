# NỐI TIẾP · não chuyên nghiệp HLM36 · viết lại 21/12/2026 ~04:50 (ĐỌC FILE NÀY TRƯỚC sau khi compact)

Người dùng dặn 04:50: "note quá trình vào folder để tôi compact". File này là bản ghi đó. Số liệu từng lô + từng vòng sửa: bảng "Tiến độ" cuối [tai_lieu/thiet_ke/ke_hoach_pro_v2.md](tai_lieu/thiet_ke/ke_hoach_pro_v2.md). Bản NOI_TIEP dài của đêm 20 → 21/12 còn trong git (`git show cbd386d:Bot_auto/NOI_TIEP.md`).

## 0a. CẬP NHẬT 05:05 ngày 21/12 (đọc trước mục 0)
- Phiên Codex sửa công cụ đo XONG 04:53 (mã 0). Claude chính chạy lại: `--tu-thu` 3.805 sai 0; `--kho` đủ 3 đợt (41 + 22 + 44 lượt); `kiem_ha_tang.py` 74/74; `kiem_pro.py --ban-tay` 91/91; `--xem` đọc được. **Đã commit `d393f9b`** (cây làm việc hết phần dở của mình). Báo cáo sửa: `tai_lieu/phan_tich/20261221_sua_cong_cu_do.md`.
- Phiên Codex SOI kiểm lại (05:03, `tai_lieu/phan_tich/20261221_soi_cong_cu_do_2.md`): nhả phím + trả quyền ĐẠT, chốt trước khi đặt ĐẠT, đường đánh lô ĐẠT; **vẫn CHƯA CHẠY THẬT** vì cách nhận cấp "Rất dễ" (gián tiếp, ba ảnh khác nhau) có thể nhận nhầm máy "Dễ" khi một lần hạ bị nuốt + ảnh lệch 1 px.
- **ĐANG CHẠY (từ 05:06):** phiên Codex SỬA `01a292e2-…` vòng 2, 4 việc (đề bài `tai_lieu/de_bai/codex_sua_cong_cu_do_2.txt`, log `do_dac/ban_ghi/codex_log/sua_cong_cu_do_2.log`, xong có `HET ma`, báo cáo `tai_lieu/phan_tich/20261221_sua_cong_cu_do_2.md`): (1) chế độ LẤY MẪU cấp máy (dựng phòng khoá 2 máy, hạ 2 lần, lưu ảnh có chữ vàng tên cấp + biểu tượng, KHÔNG F5, rời phòng) và xác minh Rất dễ bằng 3 mẫu đã duyệt `level_thuong / level_de / level_rat_de`; (2) kiểu `noi` theo dõi lối rút tới khi ra khỏi tia; (3) bỏ 3 đối chứng chắc dính ở đợt 2, kế hoạch tay có `dkl` / `noi` < 0,20 đòi `--bo-bac`; (4) `choi_that` giữ khoá "đang đánh" tới hết mổ.
- **05:14 vòng 2 xong, commit `6fb7c61`** (`--tu-thu` 3.824 sai 0; `kiem_ha_tang.py` 79/79; bàn tay 91/91). **05:17 chạy LẤY MẪU thật lần 1** (`PY -u do_dac/do_dinh_luot.py 4339 --lay-mau-cap`, log `do_dac/ban_ghi/lay_mau_cap_1.log`, ảnh `do_dac/ban_ghi/mau_cap/20261221_051716/`): dựng phòng khoá R371, ô 75 hạ 2 lần, chữ vàng hiện đúng "Dễ" rồi "Rất dễ" (Claude chính tự xem ảnh), nhưng tool dừng "chưa xác minh được lần hạ cấp thứ 2" rồi dọn về sảnh đúng (mã 1). Lý do: biểu tượng Dễ và Rất dễ chỉ khác MÀU NẮP (cam so với xám), điểm khớp 0,915 > ngưỡng "khác cấp" 0,90. Đã ghi `../BOTS.md`.
- **05:23 Codex sửa vòng 2b xong, commit `69f287f`** (ngưỡng "khác cấp" 0,95; phép kiểm MÀU NẮP làm bằng chứng chính; `kiem_ha_tang.py` 83/83). **05:24 LẤY MẪU thật lần 2 chạy trọn** (R252, mã 0, log `do_dac/ban_ghi/lay_mau_cap_2.log`, ảnh `do_dac/ban_ghi/mau_cap/20261221_052420/`): hai ô giống nhau 1,0000; màu nắp Thường 101 / −101, Dễ 106 / +104, Rất dễ 4,6 / −4,5; chữ vàng "Dễ", "Rất dễ" đúng ở cả hai ô (đã xem). **Ba mẫu đã duyệt: `nao_pro/mau/level_thuong.png`, `level_de.png`, `level_rat_de.png`, commit `c2cf160`.**
- **05:29 Codex SOI vòng cuối** (`tai_lieu/phan_tich/20261221_soi_cong_cu_do_3.md`): cấp máy ĐẠT (lọt 0/72); còn 2 việc nhỏ → **05:36 Codex sửa vòng 3, commit `0e130b3`** (đọc tham số đóng khi lạ, chạy khô luôn thắng, cấp lạ bị chặn; kiểu `noi` canh lối rút tới khi trả quyền; `--tu-thu` 3.860 sai 0, `kiem_ha_tang.py` 84/84, bàn tay 91/91). Claude chính quyết không mở thêm vòng soi (đủ 3 vòng, hai chỗ sửa hẹp, có ca thử).
- **05:38 TRẬN ĐO THỬ ĐẦU TIÊN chạy sạch** (R042 khoá, 2 máy Rất dễ được xác minh bằng mẫu; log `do_dac/ban_ghi/do_nua_o_1_thu.log`, bản ghi `20261221_053823_luot.jsonl.gz`): dính 0, mất khiên 0, tự về sảnh, mã 0; xong 5 / 41 lượt (4 `hang` + 1 `cot`), bỏ 3 lượt vì máy tới gần / bom lạ (đúng chốt). Số: tia ngang lệch xuống 6,8–11,7 px 0/4 dính (chồng 294 → 138 px², ngưỡng 316); tia dọc lệch ngang 20,9 px 0/1 dính (chồng 227). "Nuốt phím 54" trong log là bộ đếm của não lúc bị giữ đứng yên, không gửi phím (`dk.phim` = None).
- **05:42–05:48 chạy tiếp đợt 1, 3 trận** (R147, log `do_dac/ban_ghi/do_nua_o_1.log`): an toàn đạt (dính 0, mất khiên 0, về sảnh, mã 0) nhưng **xong 0 / 36 lượt**: trận 054240 hết ở giây 40,6 và 054335 hết ở giây 56,8 (hai máy Rất dễ chết sớm); trận 054445 đủ 180 s mà mở 0 lượt, từ giây ~40 chỉ chờ `chua_ngay_lan` (não đứng im lệch làn, công cụ chờ não về làn mãi).
- **ĐANG CHẠY (từ 05:52): Codex sửa vòng 4 (năng suất, không nới chốt an toàn)** `01a292e2-…` (đề bài `tai_lieu/de_bai/codex_sua_cong_cu_do_4.txt`, log `do_dac/ban_ghi/codex_log/sua_cong_cu_do_4.log`, dấu `XONG_CODEX_SUA4 ma`, báo cáo `tai_lieu/phan_tich/20261221_sua_cong_cu_do_4.md`): chẩn đoán trận 054445, cho công cụ tự căn làn khi chỉ còn `chua_ngay_lan` ≥ 1 s, lượt kẹt địa hình thì thử lượt kiểu khác, in tóm tắt cuối trận.
- Kế: chạy lại 4 bộ thử → commit → `truoc_tran.py` → đợt 1 tiếp: `python3 do_dac/chay_roi.py do_dac/ban_ghi/do_nua_o_1b.log bash -c "… PY -u do_dac/do_dinh_luot.py 4339 4 2 --dot 1 --da \"do_dac/ban_ghi/20261221_*_luot.jsonl.gz\"; echo XONG_DO_1B ma $?"` → đọc `PY do_dac/doc_do_luot.py do_dac/ban_ghi/20261221_*_luot.jsonl.gz` → đợt 2 (`--dot 2`, 11 cú ném Phi tiêu) → đợt 3 (`--dot 3`). Nếu máy Rất dễ vẫn chết sớm làm trận ngắn: cứ chạy thêm trận (mỗi trận ngắn chỉ tốn ~1 phút).
- **Bài học chờ Codex:** dòng `HET ma` có thể xuất hiện GIẢ trong log khi Codex in lại một log khác (đã bị 05:19) → chờ theo PID của `bash` do `chay_roi.py` in ra (`while kill -0 <PID>; do sleep 15; done`), hoặc dùng dấu kết thúc riêng. Nối phiên khi nó còn chạy thì Codex báo "already has an active writer" (vô hại).
- Kế (cũ, vẫn đúng từ bước lấy mẫu): Codex sửa xong → Claude chính chạy lại 4 bộ thử → commit → **chạy LẤY MẪU thật 1 lần** (kiểm máy trước), tự xem ảnh có chữ vàng "Rất dễ", chép 3 file mẫu, chỉnh ngưỡng theo bảng điểm thật, commit → Codex soi kiểm ngắn (vòng 3, vòng cuối; còn lỗi nhỏ thì Claude chính quyết theo hướng an toàn) → 1 trận thử đợt 1 → đọc log → đợt 1 → 2 → 3.

## 0. Trạng thái lúc 04:50 ngày 21/12 (cũ hơn mục 0a)
- **Đang ở BƯỚC 2 (nửa ô), gói A (đo số còn thiếu).** Bước 0 và bước 1 đã khép.
- **ĐANG CHẠY đúng 1 việc:** phiên Codex SỬA `01a292e2-fd33-7122-b30c-357fbf6e34c5` làm nốt 3 việc an toàn của công cụ đo (nối lại 04:48 sau khi người dùng báo Codex có lại). Log `do_dac/ban_ghi/codex_log/sua_cong_cu_do.log` (tìm dòng `NOI LAI`; xong có dòng `HET2 ma`), đề bài `tai_lieu/de_bai/codex_sua_cong_cu_do.txt` + lời nối `codex_sua_cong_cu_do_noi.txt`, báo cáo sẽ ở `tai_lieu/phan_tich/20261221_sua_cong_cu_do.md`.
- **Cây làm việc có phần sửa DỞ CHƯA commit** (của phiên Codex trên): `do_dac/do_dinh_luot.py`, `do_dac/ke_hoach_do_nua_o.json`, `nao_pro/dieu_phong.py`, `nao_pro/kiem_ha_tang.py`, `nao_pro/vong_pro.py` (hàm `choi_that`). → **KHÔNG đánh lô, KHÔNG chạy đo từ cây làm việc cho tới khi phiên này xong + được soi.** (`TIEN_DO.md` đang sửa là của phiên cày vàng, không commit hộ.)
- Game HLM36: **PID 4339** (mở 16:00 ngày 20/12 bằng `cd san_boss && PY mo_nick.py 3 HLM36`), nick `xHyo`, Tự do · Kênh 6, đang ở sảnh. Không trận nào đang chạy. Không agent Claude nào đang chạy.
- Codex đã hết usage / credits **4 lần** trong 12 tiếng (16:28, 20:55, 01:33, 03:32); mỗi lần người dùng đổi tài khoản / nạp rồi báo, Claude nối lại bằng `codex exec resume`.

## 1. VIỆC TIẾP THEO, theo thứ tự (làm luôn, không hỏi)
1. Phiên Codex sửa công cụ đo xong → chạy lại 5 bộ thử: `do_dac/nang.sh PY do_dac/do_dinh_luot.py --tu-thu` (0 sai), `PY do_dac/do_dinh_luot.py --kho`, `PY -I -B nao_pro/kiem_ha_tang.py`, `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` (phải 91/91), `PY nao_pro/vong_pro.py --xem do_dac/ban_ghi/20261221_022028_pro.jsonl.gz` → commit.
2. Codex SOI kiểm ngắn bản sửa (phiên soi hạ tầng `01a29274-d1e5-7750-8041-c88192c33f8b`, resume; báo cáo soi lần trước: `tai_lieu/phan_tich/20261221_soi_cong_cu_do.md`). Còn lỗi nhỏ thì giao Codex sửa rồi đi tiếp (tối đa 3 vòng; quá thì Claude chính quyết theo hướng an toàn).
3. `PY nao_pro/truoc_tran.py` → **chạy đo thật** trong phòng khoá, 2 máy Rất dễ (Claude chính chạy, đọc log sau mỗi đợt; lần đầu chỉ thử 1 trận):
   - đợt 1 (N1, N2, N3, không tốn món): `python3 do_dac/chay_roi.py do_dac/ban_ghi/do_nua_o_1.log PY -u do_dac/do_dinh_luot.py 4339 2 2 --dot 1`
   - đợt 2 (N6 Phi tiêu): `… do_nua_o_2.log PY -u do_dac/do_dinh_luot.py 4339 5 2 --dot 2`
   - đợt 3 (N7 Bóng điều khiển + N8 quả nối trễ): `… do_nua_o_3.log PY -u do_dac/do_dinh_luot.py 4339 4 2 --dot 3`
   - nối phần dở: thêm `--da "do_dac/ban_ghi/20261221_*_luot.jsonl.gz"`. Đọc: `PY do_dac/doc_do_luot.py do_dac/ban_ghi/<giờ>_luot.jsonl.gz … [--chi-tiet]`. (Lệnh có thể đổi sau bản sửa: xem mục 14 của `tai_lieu/ban_giao/hlm36.md`.)
   - Mỗi trận chỉ mang 3 Phi tiêu, 3 Bóng điều khiển, 3 Đinh; hết món trong kho thì mua bằng VÀNG (`nao_pro/chuan_bi_do.py`, `treo/mua_do.py`), báo vàng trước / sau.
4. Bảng số đo → ghi `do_dac/SO_DO.md` → báo người dùng.
5. **Gói B** (agent Fable 5.2 high, đề bài theo `tai_lieu/thiet_ke/mau_de_bai.md`): đứng nửa ô ném Phi tiêu / kích Bóng điều khiển không dính, KHÔNG phải rẽ (sửa luôn "cú ném hụt vì đổi hướng sau 4,7 ms" và "cửa ném bác 10 / 12 quả" của lô 10); đứng lệch sẵn làm tư thế thường xuyên. → lọc phòng giả → lô xen kẽ với `07af325` → Codex soi.
6. **Gói C**: thả bom kiểu lướt để nối sát hơn (cần số N3, N8). → lọc → lô → soi.
7. Báo người dùng số trước / sau của bước 2 → họ cho phép mới sang **bước 3** (ba món kích nổ: tính trúng rồi mới bấm).
8. Việc nhỏ đang treo (giao Codex khi rảnh): bảng điểm tách "có nổ" khỏi "xác nhận do tiêu" và không tính "giảm túi do đổi món nhặt" là dùng (`20261221_pro_lo10.md` mục 4); bước 1 phần ghi thêm `o_them` cần kênh đọc riêng ở `nao_pro/doc_o_them.py` (đang TẮT); ước "đồng đội kịp cứu" còn lạc quan (biên đề nghị 350 ms), làm khi tới bước 3–5.

## 2. Kế hoạch 7 bước tới đâu
| Bước | Trạng thái |
|---|---|
| 0. Sửa lỗi nền | **XONG 21/12 02:31.** Chốt bản **`07af325`** làm nền. Lô 8 + 9 (074e5fa so với bản cũ d6f8b83): dính 0 so với 2, hạ 12 so với 17 (không quy được cho bản sửa). Vòng 2 (agent Fable) + vòng 3 (Codex sửa) sửa: huỷ vòng lặp vì "máy khoá", tự ném Phi tiêu rồi bí, mạng trễ + nhịp nhẹ vẫn thả quả nối. **Lô 10** (`fbbc6f8` so với `07af325`): thắng 2/3 so với 2/3 (giây thắng 176,6 / 171,1 so với 114,0 / 97,5), dính 0 so với 0, hết đường 7 so với 1, nhốt do bom mình mỗi phút 2,84 so với 3,98, huỷ lặp 15/66 → 1/36, bảng điểm KẾT LUẬN GIỮ. |
| 1. Tool phân tích địch | **Dùng được để GHI + PHÂN TÍCH** (commit `0487c3f`, soi lần 3 đạt). Chưa dùng cờ "hết đồ cứu" để quyết định đánh; phần ghi thêm khoá (pet, thoát, khiên đội, Phi tiêu) viết xong nhưng TẮT. |
| 2. Nửa ô | **ĐANG LÀM** (người dùng cho phép ~02:40 ngày 21/12). Gói A: công cụ đo viết xong (commit `1ae86c7`), Codex soi nói CHƯA chạy thật, đang sửa 3 việc an toàn. Gói B, C: chưa. |
| 3–7 | chưa. Sau bước 4 mới dựng nick xyztt cho 2 bot đấu. |

## 3. Điều người dùng chốt trong đêm 20 → 21/12 (đã ghi CLAUDE.md / CHOT.md)
- **"Cứ chủ động fix thôi, không cần dừng lại hỏi mấy câu nhỏ"** (01:25): sửa lỗi, chọn ngưỡng, sửa thêm vòng hay đánh luôn, thứ tự giao việc → Claude tự quyết theo hướng an toàn rồi báo. VẪN hỏi: rank / người thật, tiêu Xu, đổi cách chơi lớn, sang bước mới của kế hoạch.
- Bước 0: GIỮ `074e5fa`, chỉ sửa 2 lỗi nhỏ; ba mục cách đánh (dồn máy đã tự cứu 2 lần, giữ mục tiêu chạm, tính trúng Bóng điều khiển) dời sang bước 3–5.
- Ngưỡng ném Phi tiêu mức VỪA: `mon.du_nem` = 0,0 (chỉ chặn cú tính ra không còn đường sống). Muốn chặn cả cú dư mỏng 164315 giây 56,9 thì ≥ 0,023 (chưa đổi).
- Tool đánh lô còn lỗ đường hiếm thì vẫn "đánh có canh, sửa sau" (thử khô → dựng rồi rời → lô).
- Giữ nguyên các luật cũ: Claude Fable 5.2 high = tư duy + code nhiệm vụ chính; một phiên Codex SOI; phần SỬA sau soi do phiên Codex KHÁC làm; mỗi lúc 1 agent Claude; Codex hết usage → báo người dùng rồi ĐỢI, không làm thay; 1 lô = 6 trận xen kẽ; phòng giả chỉ là bộ lọc; chỉ tập trên HLM36 (và xyztt sau bước 4); trận tập thì Claude chủ động dựng và đánh.

## 4. Trạng thái code (nhánh bot-auto, không đẩy lên mạng)
- Não: `d6f8b83` (lô 5, bản cũ nhất còn so) → `074e5fa` (sửa theo soi lô 6) → `fbbc6f8` (mốc: não 074e5fa + hạ tầng vòng 3 + bước 1 sửa 1) → `53fd1f3` (bước 0 vòng 2, agent) → **`07af325` (bước 0 vòng 3, NỀN HIỆN TẠI; dấu bản `2508fba3`)**. `mon.du_nem` 0,0; `rut.nho_s` 0,5; `mon.nghi_ru_nem` 0,6; `o_them.bat` false.
- Hạ tầng đánh lô: `0bb6fc5` (vòng 4) → **`ec6f81e` (vòng 4b; `kiem_ha_tang.py` 66/66, `kiem_bang_diem.py` 150/150; thử thật: thử khô + `phong_lo.py dung_roi` 2 lần + lô 10 chạy trọn)**. `danh_lo.py` có `--dao` (bản mới đánh trước) và ghi `dau_ban`.
- Bước 1: `0487c3f` (`mon/so_dich.py`, `mon/kiem_so_dich.py`, `nao_pro/vong_pro.py` lớp GhiOThem tắt).
- Bước 2 gói A: `1ae86c7` (`do_dac/do_dinh_luot.py` thêm kiểu `hang` / `cot` / `nemn` / `nemd` / `dk` / `dkl` / `datl` / `noi`, `--kho`, `--tu-thu`; `do_dac/doc_do_luot.py`; `do_dac/ke_hoach_do_nua_o.json`). Phần sửa an toàn: ĐANG DỞ, chưa commit.
- Commit tài liệu mới nhất trước file này: `cbd386d`.

## 5. Lệnh hay dùng (từ `Bot_auto/`, PY = `~/SacNuocAutoClick/.venv/bin/python`)
- Kiểm máy: `PY nao_pro/truoc_tran.py`. Trạng thái phòng (chỉ đọc): `PY nao_pro/phong_lo.py kho`. Dựng phòng khoá rồi rời: `PY nao_pro/phong_lo.py dung_roi` (báo BẬN nếu có việc nặng qua `nang.sh` đang chạy: đúng thiết kế).
- Lô 6 trận: `python3 do_dac/chay_roi.py do_dac/ban_ghi/loN.log PY -u nao_pro/danh_lo.py --cu <commit> --moi <commit> --ten loN [--dao]` → `do_dac/ban_ghi/lo_loN.json`. LUÔN dùng commit cho cả hai bên (không dùng `cay` khi cây làm việc có phần dở). Thử khô: thêm `--thu-kho`.
- Chấm: `PY cham/bang_diem.py --lo do_dac/ban_ghi/lo_loN.json --tung-tran` (mã 0 = có KẾT LUẬN); thước cũ: `PY nao_pro/dat_lo.py GIỜ…` (6 số giờ của tên bản ghi).
- Lọc phòng giả: `python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> 4` (~7–10 phút; dòng cuối `XONG ma 0`).
- Codex mới: `codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C ~/BomberTool --skip-git-repo-check -o <file> - < de_bai.txt`. Nối phiên: `codex exec resume -m gpt-6.3-astra -c model_reasoning_effort="high" -c approval_policy="never" --skip-git-repo-check -o <file> <id> - < de_bai.txt`. Chạy rời bằng `python3 do_dac/chay_roi.py <log> bash -c '…; echo "HET ma $?"'`, rồi đặt lệnh chờ nền `until grep -q "^HET ma" <log>; do sleep 20; done`. Hết usage: log có "usage limit" hoặc "out of credits". Đề bài lưu ở `tai_lieu/de_bai/`, log ở `do_dac/ban_ghi/codex_log/`.
- Agent Claude: công cụ Agent, `model: "fable"`, `effort: "high"`, đề bài theo `tai_lieu/thiet_ke/mau_de_bai.md` (không chạy game, không ngồi chờ, ~90 phút, sửa bằng Edit).

## 6. Phiên / agent
- **Codex soi:** não + lô `01a2913b-6e8d-72e0-869d-0ef6acf7de26` (soi lô 6, 8, 9, 10, bước 0 vòng 2 và 3); hạ tầng + công cụ đo `01a29274-d1e5-7750-8041-c88192c33f8b`; bước 1 `01a29165-676f-7f60-9c72-51e9c7160ad7`.
- **Codex sửa:** hạ tầng + công cụ đo `01a292e2-fd33-7122-b30c-357fbf6e34c5` (ĐANG CHẠY); bước 1 `01a292c4-08b4-7aa1-97ec-b51b47306c56`; não bước 0 vòng 3 `01a294ae-6598-7ce2-822b-4b264f3eb3d2`; bảng điểm vòng 2b `01a292a9-3002-7fe3-8728-bb739dadab39`.
- **Agent Fable đã xong (gọi lại bằng SendMessage nếu cần):** bước 0 vòng 2 `a5b6ef417717b1cb5`; bước 2 gói A `a5eab7b6f0db22315`.
- Phiên Claude khác trên máy: "Tool treo cày vàng 3 nick" lo cày vàng; phiên này KHÔNG sửa gì trong `san_boss/`, không commit `TIEN_DO.md` hộ.

## 7. Báo cáo quan trọng (tai_lieu/phan_tich/)
`20261220_pro_lo8.md` (soi lô 8 + 9, 5 mục nên sửa) · `20261220_buoc0_vong2_soi.md` · `20261221_buoc0_vong3_sua.md` · `20261221_buoc0_vong3_soi.md` · **`20261221_pro_lo10.md`** (chốt 07af325; Phi tiêu an toàn đạt, hiệu quả chưa) · `20261220_buoc1_soi2.md`, `20261220_buoc1_sua2.md`, `20261221_buoc1_soi3.md` · `20261220_soi_ha_tang_3.md`, `20261221_sua_ha_tang_4.md`, `20261221_soi_ha_tang_4.md` · **`20261221_soi_cong_cu_do.md`** (3 việc an toàn của công cụ đo). Đề bài bước 2 gói A: `tai_lieu/thiet_ke/de_bai_buoc2_goi_a.md`. Thiết kế nửa ô: `tai_lieu/thiet_ke/pro_nen_tang.md` mục A1–A7 + bảng phép đo 3.1; bản người dùng chốt: `tai_lieu/thiet_ke/thao_luan_slide_20261220.md` mục 5.

## 8. Còn nợ người dùng
- Món mã 42 trong bộ nhớ là gì (chụp hình gửi họ khi gặp).
- Bảng số đo nửa ô (sau khi chạy đo) và số trước / sau của bước 2.
- Game Sặc Nước PID 693 mở không có dylib từ lúc máy khởi động lại chiều 20/12 (tool không dùng, phiên này không đóng): nhắc họ đóng khi tiện.
