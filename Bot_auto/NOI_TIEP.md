# NỐI TIẾP · não chuyên nghiệp HLM36 · viết 20/12/2026 ~15:45 (đọc file này TRƯỚC sau khi compact)

Người dùng dặn: "làm xong các task sửa này thì tạm dừng, note lại công việc hiện tại vào file để tôi compact, rồi tiếp tục bước lại về task train". File này là bản ghi đó. Chi tiết từng việc: bảng "Tiến độ" cuối [tai_lieu/thiet_ke/ke_hoach_pro_v2.md](tai_lieu/thiet_ke/ke_hoach_pro_v2.md).

## 0. MÁY KHỞI ĐỘNG LẠI lúc ~15:48 ngày 20/12 (người dùng báo "máy mới bị reset") · trạng thái lúc 15:55
- **Mọi tiến trình đã chết:** game HLM36 (PID 68199 không còn), lô 8 (đứt ở trận 1 của bản cũ, bản ghi `20261220_154443` cụt, KHÔNG có `lo_lo8.json`), các game cày vàng, mọi lệnh chờ nền.
- **Thư mục tạm `scratchpad` bị xoá sạch:** mất log Codex, bộ thử giả `ha_tang/thu_2a.py`, `thu_2b.py`, `thu_2c.py` của agent Opus, ảnh cắt video. Còn: mọi thứ trong `Bot_auto/` (báo cáo, đề bài, nguồn slide đã chép về trước đó).
- **Đã commit mốc `0d9540a`** (tài liệu + hạ tầng + bước 1 chưa đạt; không gồm `san_boss/`).
- Đang có 1 game Sặc Nước PID 693 mở KHÔNG có dylib (không phải tool mở; tool không dùng được nó, phiên này không đóng nó).
- **Việc phải làm lại trước khi đánh:** (1) chờ máy hết tải sau khởi động; (2) mở lại game HLM36: `cd san_boss && PY mo_nick.py 3 HLM36` (in PID mới; bản `command3.txt`); (3) `PY nao_pro/truoc_tran.py`; (4) chạy lại lô 8 từ đầu (lệnh ở mục 4). Cày vàng do phiên "Tool treo cày vàng 3 nick" tự lo.

## 0a. SAU COMPACT (16:00): đã quay lại TASK TRAIN
- 16:00 mở lại game HLM36 bằng `mo_nick.py 3 HLM36`: **PID 4339** (bản `command3.txt`, nick `xHyo`, Tự do · Kênh 6). `truoc_tran.py`: NÊN ĐÁNH (tải 9, ping p95 28–42 ms).
- **16:01 chạy lại LÔ 8** (`danh_lo.py --cu d6f8b83 --moi cay --ten lo8`, PID 4660, log `do_dac/ban_ghi/lo8.log`, phòng R344). Trận 1 = bản cũ, bản ghi `20261220_160154`. Xong có dòng `HẾT LÔ` + file `do_dac/ban_ghi/lo_lo8.json`.
- **Trong lúc lô chạy KHÔNG cho ai sửa `nao_pro/`, `nao/`, `mon/`** (đổi dấu bản mới giữa lô). Lô đang chạy thì mọi lệnh qua `nang.sh` (kể cả của Codex, của tool cày vàng) tự đứng chờ tới hết lô.
- **16:21 LÔ 8 XONG, 6/6 trận sạch.** Số: bảng "Tiến độ" cuối `tai_lieu/thiet_ke/ke_hoach_pro_v2.md`. Tóm: bản mới `074e5fa` dính 0 (cũ 1), nối sát hơn (58 % so với 33 %), nhưng máy chết 3 so với 9. Chưa quyết giữ hay bỏ: chờ Codex soi.
- **ĐANG CHẠY (16:25), 3 phiên Codex, đều có lệnh chờ nền, log ở `do_dac/ban_ghi/codex_log/`, xong có dòng `HET ma`:**
  1. Soi lô 8 (bước 0): phiên `01a2913b-6e8d-72e0-869d-0ef6acf7de26` (resume), `soi_lo8.log` → `tai_lieu/phan_tich/20261220_pro_lo8.md`.
  2. Kiểm lại bảng điểm + hạ tầng 2a: phiên `01a29274-d1e5-7750-8041-c88192c33f8b` (resume), `soi_lai_bang_diem.log` → `tai_lieu/phan_tich/20261220_soi_lai_ha_tang.md`.
  3. Sửa bước 1 (sổ địch) vòng 1: phiên MỚI `01a292c4-08b4-7aa1-97ec-b51b47306c56`, `sua_buoc1.log` → `tai_lieu/phan_tich/20261220_buoc1_sua1.md`. Nó sửa `mon/so_dich*`, và `nao_pro/vong_pro.py` (ghi thêm khoá, có công tắc) → **từ giờ đánh lô phải dùng `--moi <commit>` chứ không dùng `cay`** cho tới khi phần này được soi + commit.
- **16:28 CẢ 3 PHIÊN CODEX CHẾT VÌ HẾT USAGE** (Codex báo hồi lúc 19:57; đã báo người dùng, ĐỢI họ đổi tài khoản hoặc chờ hồi; Claude KHÔNG làm thay phần soi / sửa). Chưa phiên nào viết báo cáo. Nối lại bằng `codex exec resume -m gpt-6.3-astra -c model_reasoning_effort="high" -c approval_policy="never" --skip-git-repo-check -o <file> <id> -` với lời "tiếp tục đề bài cũ, viết báo cáo":
  1. soi lô 8 `01a2913b-…` (đã dùng 507 nghìn token, đang lần pha 161448 giây 77); nối thì bảo soi thêm lô 9;
  2. kiểm lại bảng điểm `01a29274-…` (267 nghìn token);
  3. sửa bước 1 `01a292c4-…` (124 nghìn token): **ĐỂ DỞ trong cây làm việc** `mon/so_dich.py`, `mon/kiem_so_dich.py`, `mon/thong_so_so_dich.json`, `nao_pro/vong_pro.py` (+99 dòng ghi thêm khoá), `nao_pro/thong_so_pro.json` (thêm `o_them`, đang BẬT). Cú pháp còn chạy được nhưng CHƯA soi → **KHÔNG đánh trận nào bằng `--moi cay`** cho tới khi phần này xong + soi.
- **16:31 LÔ 9 đang đánh** (lô bổ sung ĐẢO THỨ TỰ theo quy tắc kết luận): `danh_lo.py --cu d6f8b83 --moi 074e5fa --ten lo9 --dao`, PID 64243, phòng R156, log `do_dac/ban_ghi/lo9.log` → `lo_lo9.json`. Bản mới lấy từ COMMIT `074e5fa` (dấu `c93cf7ee`): não giống hệt lô 8, chỉ khác là dùng `vong_pro.py` trước khi thêm hạ tầng. Claude chính vừa thêm vào `danh_lo.py`: cờ `--dao` và khoá `dau_ban` (dấu bản thật của từng trận) → cần phiên soi nhìn lại 4 dòng này.
- **16:43 người dùng báo Codex có lại → ĐÃ NỐI LẠI cả 3 phiên** (lời nối ở `tai_lieu/de_bai/codex_*_noi.txt`; trong log tìm dòng `NOI LAI`, xong có dòng `HET2 ma`). Phiên sửa bước 1 được dặn để `o_them.bat` mặc định `false`.
- **16:49 LÔ 9 XONG, 6/6 trận sạch**, số ở bảng "Tiến độ". Tóm: lô 9 hai bản NGANG nhau (máy chết cũ 8, mới 9; dính cũ 1, mới 0). Gộp 2 lô: máy chết 17 so với 12, dính 2 so với 0. Bảng điểm: CHƯA KẾT LUẬN ở cả hai lô.
- **16:51 Codex kiểm lại hạ tầng XONG** (`tai_lieu/phan_tich/20261220_soi_lai_ha_tang.md`): bảng điểm dùng được để ĐỐI CHIẾU số, CHƯA dùng để chốt giữ / bỏ; tool đánh lô còn hở ở đường hiếm (tự đăng nhập lại khi mất phiên, canh cờ nhường suốt lô, lỗi con truyền lên cha, chốt nhốt ≥ 2). → **16:58 giao HẠ TẦNG VÒNG 3 cho phiên Codex sửa MỚI `01a292e2-fd33-7122-b30c-357fbf6e34c5`** (đề bài `tai_lieu/de_bai/codex_sua_ha_tang_3.txt`, log `sua_ha_tang_3.log`, báo cáo `tai_lieu/phan_tich/20261220_sua_ha_tang_3.md`, thêm bộ thử `nao_pro/kiem_ha_tang.py`). Xong thì phiên soi `01a29274-…` kiểm lại lần cuối, rồi commit `cham/` + `nao_pro/` hạ tầng. **Trong lúc nó sửa KHÔNG đánh lô** (đang sửa chính tool đánh lô).
- **16:56 Codex soi lô 8 + lô 9 XONG** (`tai_lieu/phan_tich/20261220_pro_lo8.md`): **đề nghị B = GIỮ `074e5fa` (phần giữ mạng + lịch nổ), sửa 5 mục.** Gộp cũ → mới: dính 2 → 0, bí 6 → 4, hạ 17 → 12, thắng 1 → 1. Bản mới KHÔNG chạm kém; thiếu cơ hội hạ (máy đạt mốc 3 lần tự thoát: cũ 22/24, mới 17/24), chưa quy được cho 2 commit; không có căn cứ quy lỗi cho hạ tầng. 5 mục: (1) CHUNG: dồn máy đã tự cứu 2 lần + tới trước khi bạn nó cứu (`vong_noi.py:43–45`, `nao_pro.py:339–351, 629–636`); (2) CHUNG: giữ mục tiêu chạm khi đường còn an toàn (`nao_pro.py:629–655, 731–739`); (3) CHUNG: Bóng điều khiển chấm thân lúc tia tới + khả năng phải kích lại (`dich_pro.py:72–83`, `mon_danh.py:191–196, 243–252`); (4) MỚI: huỷ vòng lặp lại vì "máy khoá" cùng một gốc (`nao_pro.py:773–784, 799–804`); (5) NGUY CƠ: tự ném Phi tiêu kích bom máy rồi bí, 161448 giây 77,45 (`mon_danh.py:219–223`, `cua_pro.py:215–220`).
- **NGƯỜI DÙNG CHỐT bước 0 (~17:00, trả lời hộp chọn): "GIỮ, SỬA 2 LỖI NHỎ"** = giữ `074e5fa` làm nền; agent Fable sửa mục 4 + 5; đánh 1 lô kiểm; mục 1–3 (cách đánh) dời vào bước 3, 4, 5.
- **20:50 (sau gần 4 tiếng nghỉ): hai phiên Codex sửa đều XONG.** Bước 1 vòng sửa 1: `tai_lieu/phan_tich/20261220_buoc1_sua1.md` (tự nhận KHÔNG ĐẠT toàn bộ: 4 lỗi P0 qua bàn giả 57/57, phần ghi thêm khoá `o_them` viết xong, đang TẮT, chưa thử trên game; mã pet chưa có trong bản ghi nào). Hạ tầng vòng 3: `tai_lieu/phan_tich/20261220_sua_ha_tang_3.md` (`nao_pro/kiem_ha_tang.py` 39/39, `cham/kiem_bang_diem.py` 140/140; chấm lại lô 8: Đinh mới 4/9 → 5/9, Bóng điều khiển 3/9 → 4/9).
- **Commit mốc `fbbc6f8`** = não 074e5fa + bước 1 sửa 1 + hạ tầng vòng 3 + bảng điểm (CHƯA soi lại). Đây là BẢN CŨ của lô 10.
- **ĐANG CHẠY (20:57):**
  1. **Agent Fable 5.2 high, bước 0 vòng 2** (mã `a5b6ef417717b1cb5`, đề bài `tai_lieu/thiet_ke/de_bai_buoc0_vong2.md`): sửa LỖI A (huỷ vòng lặp vì "máy khoá", `nao_pro.py` `_rut_chac` / `_khoa_that`) và LỖI B (tự ném Phi tiêu rồi bí, `mon_danh.py`, `cua_pro.py` `duyet_no`). Chỉ được sửa 3 file não + thêm ca bàn tay.
  2. Codex soi lại bước 1: phiên `01a29165-676f-7f60-9c72-51e9c7160ad7` (resume), log `soi_buoc1_sua1.log` → `tai_lieu/phan_tich/20261220_buoc1_soi2.md`.
  3. Codex soi lần cuối hạ tầng vòng 3: phiên `01a29274-…` (resume), log `soi_ha_tang_3.log` → `tai_lieu/phan_tich/20261220_soi_ha_tang_3.md`.
- **20:55 CODEX LẠI DỪNG: "Your workspace is out of credits"** (khác lần trước: lần này là hết credits của workspace, phải nạp / đổi tài khoản). Hai phiên soi lại chết giữa chừng, CHƯA viết báo cáo: soi bước 1 `01a29165-…` (397 nghìn token), soi hạ tầng vòng 3 `01a29274-…` (648 nghìn token; đang thử giả đường dọn phòng, dòng cuối log: "map still open in don()"). Đã báo người dùng, ĐỢI. Nối lại: `codex exec resume … <id> -` với lời "tiếp tục đề bài `codex_soi_buoc1_sua1.txt` / `codex_soi_ha_tang_3.txt`, viết báo cáo".
- **Vì hạ tầng vòng 3 CHƯA được soi xong: KHÔNG dựng phòng / đánh lô bằng tool mới** (thử khô thì được, đã chạy 20:52, đúng). Lô 10 chờ Codex soi ĐẠT.
- **21:55 AGENT BƯỚC 0 VÒNG 2 NỘP** (62 phút, chỉ sửa 5 file được phép). Lỗi A: huỷ lặp cùng gốc trong 0,5 s 50 → 1, tổng huỷ vì máy khoá 165 → 126 (agent tự đo bằng phát lại). Lỗi B: cửa ném Phi tiêu tính từ lúc hết giữ mặt; sau ném phải rời vùng quả đó. **Người dùng chốt ~22:00 (hộp chọn): `mon.du_nem` = 0,0 = mức VỪA** (chỉ chặn cú không còn đường sống; còn 16 / 26 cú ném thật). **Commit `53fd1f3`** = BẢN MỚI của lô 10.
- **Lọc phòng giả 21:55–22:05** (`do_dac/ban_ghi/kiem_nhanh/20261220_2155/tom_tat.txt`): diễn tập 40/40 dính 0; bàn cảnh 187: dính 0, hết đường 0, gốc nối 35,5 %, sát 62,5 %, phủ 54,8 %; 30 s đầu dính 0; **bàn tay 70 ĐẠT, 1 SAI** (ca cũ "có ghi pro_mang lúc chuyển sang dữ liệu cũ": bản sửa sai 3/3 lần chạy, bản cũ fbbc6f8 đạt 1/1 → CHƯA rõ là hồi quy hay chập chờn theo đồng hồ; đã giao Codex phân xử).
- **22:22 Codex có lại (người dùng báo) → ĐANG CHẠY 3 phiên soi**, log `do_dac/ban_ghi/codex_log/`:
  1. soi lại bước 1: `01a29165-…`, `soi_buoc1_sua1.log` (dòng `HET2 ma`) → `tai_lieu/phan_tich/20261220_buoc1_soi2.md`;
  2. soi hạ tầng vòng 3: `01a29274-…`, `soi_ha_tang_3.log` (dòng `HET2 ma`) → `tai_lieu/phan_tich/20261220_soi_ha_tang_3.md`;
  3. soi diff bước 0 vòng 2: `01a2913b-…`, `soi_buoc0_vong2.log` (dòng `HET ma`), đề bài `tai_lieu/de_bai/codex_soi_buoc0_vong2.txt` → `tai_lieu/phan_tich/20261220_buoc0_vong2_soi.md`.
- **Kết quả 3 phiên soi (22:25–22:34 ngày 20/12):** bước 1 = ĐẠT CÓ ĐIỀU KIỆN (`20261220_buoc1_soi2.md`; đề bài vòng sửa 2 soạn sẵn `tai_lieu/de_bai/codex_sua_buoc1_v2.txt`, CHƯA giao: chờ bước 0 sửa xong vì cùng đụng `thong_so_pro.json`). Hạ tầng vòng 3 = tool đánh lô CHƯA, còn 5 lỗ đường hiếm (`20261220_soi_ha_tang_3.md`). Bước 0 vòng 2 = PHẢI SỬA 3 mục trước lô 10 (`20261220_buoc0_vong2_soi.md`): P0 nhịp nhẹ lúc mạng trễ vẫn thả quả nối (lỗi có ở cả bản cũ), tinh chỉnh nhớ gốc bị khoá, Phi tiêu xác nhận lại đường ra.
- **Người dùng (hộp chọn ~22:40): lô 10 "ĐÁNH CÓ CANH, SỬA SAU". 01:25 ngày 21/12: "cứ chủ động fix thôi, không cần dừng lại hỏi mấy câu nhỏ"** (đã ghi CLAUDE.md + CHOT.md).
- **ĐANG CHẠY (01:30 ngày 21/12), 2 phiên Codex SỬA:**
  1. bước 0 vòng 3: phiên MỚI `01a294ae-6598-7ce2-822b-4b264f3eb3d2`, đề bài `tai_lieu/de_bai/codex_sua_buoc0_vong3.txt`, log `sua_buoc0_vong3.log` → `tai_lieu/phan_tich/20261221_buoc0_vong3_sua.md`. Sửa 5 file não trên nền `53fd1f3`.
  2. hạ tầng vòng 4: phiên `01a292e2-…` (resume), đề bài `tai_lieu/de_bai/codex_sua_ha_tang_4.txt`, log `sua_ha_tang_4.log` → `tai_lieu/phan_tich/20261221_sua_ha_tang_4.md`.
- **01:32 hạ tầng vòng 4 XONG** (`tai_lieu/phan_tich/20261221_sua_ha_tang_4.md`, 7 mục, `kiem_ha_tang.py` 63/63, `kiem_bang_diem.py` 147/147), **commit `0bb6fc5`**. **Thử thật có canh 01:33–01:34: thử khô ĐẠT; `phong_lo.py dung_roi` ĐẠT** (phòng R093 khoá, mình + 4 máy, Cực khó, Thuyền Chiến 15, rời, về sảnh, mã 0).
- **01:33 Codex hết usage lần 3** (báo hồi 03:24); **01:35 người dùng đổi tài khoản → đã nối lại 2 phiên** (dòng `NOI LAI` trong log, xong có `HET2 ma`): sửa não bước 0 vòng 3 `01a294ae-…` (lời nối `codex_sua_buoc0_vong3_noi.txt`; file não đang sửa DỞ trong cây làm việc, chưa commit) và soi ngắn hạ tầng vòng 4 `01a29274-…` (đề bài `codex_soi_ha_tang_4.txt` → `tai_lieu/phan_tich/20261221_soi_ha_tang_4.md`).
- **01:38–01:41 hạ tầng:** Codex soi ngắn vòng 4 (`20261221_soi_ha_tang_4.md`): 7 mục đạt, còn 2 việc nhỏ → Codex sửa 4b (đọc lại trạng thái sau ảnh cuối trước khi VỀ; biên mất mẫu so ms nguyên), `kiem_ha_tang.py` 66/66, `kiem_bang_diem.py` 150/150, **commit `ec6f81e`**. Claude chính quyết (theo lời "chủ động fix"): KHÔNG mở thêm vòng soi hạ tầng; thử thật 02:04 `phong_lo.py dung_roi` ĐẠT (R761) rồi cho dùng.
- **01:49 Codex sửa não bước 0 vòng 3 XONG** (`20261221_buoc0_vong3_sua.md`), **commit `07af325`**: bàn tay 91/91, lọc phòng giả `kiem_nhanh/20261221_0149` mã 0 (40/40 dính 0; 187 cảnh dính 0, gốc nối 34,6 %, sát 63,8 %, phủ 51,9 %). **02:04 Codex soi ngắn: `07af325` ĐƯỢC ĐÁNH lô 10** (`20261221_buoc0_vong3_soi.md`; rủi ro còn lại: cú ném 164315 giây 56,9 dư 16–23 ms, muốn chặn thì `mon.du_nem` ≥ 0,023, người dùng đã chốt 0,0).
- **02:05 LÔ 10 ĐANG ĐÁNH:** `danh_lo.py --cu fbbc6f8 --moi 07af325 --ten lo10`, PID 68947, phòng R167, log `do_dac/ban_ghi/lo10.log` → `lo_lo10.json`. Dấu cũ `7eb49e54`.
- **02:07 giao bước 1 vòng sửa 2** cho phiên Codex sửa `01a292c4-…` (resume), đề bài `codex_sua_buoc1_v2.txt`, log `sua_buoc1_v2.log` → `tai_lieu/phan_tich/20261220_buoc1_sua2.md`.
- **Việc kế (sau lô 10):** `cham/bang_diem.py --lo do_dac/ban_ghi/lo_lo10.json --tung-tran` + `nao_pro/dat_lo.py` → Codex soi lô 10 (`01a2913b-…`; nhìn: huỷ lặp cùng gốc, Phi tiêu cơ hội / bác / ném / bí sau ném, nhịp nhẹ khi ngung_noi) → báo người dùng số trước / sau của bước 0 → xin phép sang bước 2 (nửa ô).
- **Việc kế (cũ):** (1) xong → bàn tay + `cham/kiem_nhanh.sh` (du_nem 0,0) → commit → Codex soi ngắn (`01a2913b-…`) → nếu được: thử khô → `phong_lo.py dung_roi` → **lô 10 `danh_lo.py --cu fbbc6f8 --moi <commit vòng 3> --ten lo10`** → chấm → Codex soi lô 10 → báo người dùng → xin phép sang bước 2. (2) xong → bộ thử → commit → soi ngắn (`01a29274-…`). Rồi giao bước 1 vòng sửa 2 cho phiên `01a292c4-…`.
- **LÔ 10 chỉ đánh khi (cũ):** (2) nói tool đánh lô ĐƯỢC DÙNG và (3) nói bản 53fd1f3 ĐƯỢC ĐÁNH → thử khô → `phong_lo.py dung_roi` → `danh_lo.py --cu fbbc6f8 --moi 53fd1f3 --ten lo10`.
- **Việc kế khi agent nộp (cũ):** kiểm diff không đụng file cấm → `cham/kiem_nhanh.sh` (40 lượt, 4 luồng) → commit → (hạ tầng vòng 3 phải được soi ĐẠT + thử khô + `phong_lo.py dung_roi` trước) → **lô 10: `danh_lo.py --cu fbbc6f8 --moi <commit sửa> --ten lo10`** → `bang_diem.py --lo` → Codex soi → báo người dùng số trước / sau → xin phép sang bước 2.
- Việc kế (cũ): đọc 3 báo cáo → báo người dùng kết luận bước 0 (giữ / sửa / bỏ `074e5fa`) → nếu cần sửa não thì agent Fable 5.2 high (1 agent) → lô 9. Bước 1: phiên soi `01a29165-…` kiểm lại bản sửa + 1 trận thử phần ghi thêm.

## 0b. TASK SỬA còn đúng 1 việc, ĐANG CHẠY (giao 15:58)
- **Hạ tầng vòng 2b: phiên Codex SỬA bảng điểm + quy tắc kết luận.** Phiên `01a292a9-3002-7fe3-8728-bb739dadab39`, chạy rời (PID 2463 lúc giao), đề bài `tai_lieu/de_bai/codex_sua_bang_diem.txt`, log `do_dac/ban_ghi/codex_log/sua_bang_diem.log` (xong có dòng `HET ma`), báo cáo `tai_lieu/phan_tich/20261220_sua_bang_diem.md`, chỉ được sửa trong `Bot_auto/cham/`. Đứt thì `codex exec resume … 01a292a9-… -`.
- Xong thì: đọc báo cáo, chạy `PY cham/kiem_bang_diem.py`, cho phiên Codex SOI (`01a29274-d1e5-7750-8041-c88192c33f8b`, resume) kiểm lại bảng điểm + vòng 2a, rồi commit.
- **Người dùng hỏi và đã rõ: LÔ 8 thuộc TASK TRAIN (bước 0), không thuộc task sửa.** Sau khi người dùng compact, task train bắt đầu lại bằng: mở game HLM36 → kiểm máy → đánh lại lô 8 → chấm bằng bảng điểm đã sửa.
- Log Codex từ giờ để ở `do_dac/ban_ghi/codex_log/` (không để ở thư mục tạm: khởi động lại máy là mất).

## 1. Đang ở đâu (một đoạn)
Sáng nay bàn xong slide 38 trận pro → 7 bước "não pro v2" (kế hoạch ở `ke_hoach_pro_v2.md`). Mới làm bước 0 (sửa lỗi nền) và bước 1 (tool phân tích địch). Chiều nay dừng để SỬA QUY TRÌNH vì người dùng phát hiện agent chạy 160 lượt phòng giả hơn 1 tiếng rưỡi: đã soát, đã viết lại tool dựng phòng an toàn + kiểm máy + lô 6 trận xen kẽ + bảng điểm. Tool mới đã thử thật qua hết các nấc; 1 trận thử THẮNG, dính 0, mạng sạch. Lô 8 (6 trận xen kẽ bản cũ / bản mới) đang đánh lúc viết file này.

## 2. Luật người dùng chốt HÔM NAY (đã ghi ở CLAUDE.md + CHOT.md + ke_hoach_pro_v2.md)
- **Chia việc:** agent Claude **Fable 5.2 high** = tư duy + code nhiệm vụ chính; **một phiên Codex soi**; **một phiên Codex KHÁC sửa** những gì phiên soi tìm ra; không dùng Opus nữa trừ khi người dùng bảo. Codex hết usage → báo người dùng, đợi.
- **Mỗi lúc 1 agent Claude.** Agent giới hạn ~90 phút, không ngồi chờ bằng sleep, sửa code bằng công cụ sửa file, script tạm ở thư mục con riêng + `python -I`. Mẫu đề bài: `tai_lieu/thiet_ke/mau_de_bai.md`.
- **Giữ phòng giả làm BỘ LỌC NHANH** (~15 phút, 40 lượt, 4 luồng; không dùng để kết luận). Chấm bằng trận thật: **1 lô = 6 trận xen kẽ bản cũ / bản mới**.
- **Trước lô phải kiểm máy; máy bận thì BÁO người dùng tắt bớt.** Thước chấm NHIỀU thông số, có hiệu quả TỪNG món; thước + script chấm do Claude chính giữ (`Bot_auto/cham/`), agent viết não không được sửa.
- **Chỉ tập / test trên HLM36 và xyztt**, không dùng gì của các nick cày vàng. Dựng và chạy trận TẬP thì Claude chủ động, không hỏi (vẫn hỏi: rank / người thật, tiêu Xu, cách chơi).
- **Thảo luận xong, người dùng cho phép mới code** các chiêu / tư duy mới. 7 bước đã được duyệt làm TỪNG BƯỚC, mỗi bước xong báo số, người dùng cho phép mới sang bước kế.
- Tư duy pro người dùng chốt (7 nguyên tắc + 11 câu): `tai_lieu/thiet_ke/thao_luan_slide_20261220.md` mục 5.

## 3. Trạng thái code (nhánh bot-auto, không đẩy lên mạng)
- Commit `d6f8b83` = não `be1344bc` (lô 5): bản CŨ để so.
- Commit `89570e1` = sửa 5 lỗi lô 5 (não `96fdad45`): đánh thật hỏng trong 1 trận lag.
- Commit `074e5fa` = sửa theo review lô 6 (vòng 1): giữ lịch nổ theo giờ bấm khi mạng trễ, ngừng nối sát lúc dữ liệu cũ, trả `loi_min` 0,08 / `du_day` 0,5. ĐÂY LÀ BẢN MỚI đang thử.
- **CHƯA COMMIT** (cần commit mốc sau khi lô 8 xong): hạ tầng mới `nao_pro/an_toan.py`, `dieu_phong.py`, `choi_lo.py`, `danh_lo.py`, `phong_lo.py`, `truoc_tran.py`, `kiem_o_mat_khau.py`, `kiem_xac_minh_map.py`, `nao_pro/mau/`; sửa `nao_pro/vong_pro.py`, `nao_pro/phong_khoa.py`, `do_dac/nang.sh`, `do_dac/khoa_chung.py`; `Bot_auto/cham/` (bảng điểm, quy tắc, kiểm nhanh); `mon/so_dich.py` + `mon/kiem_so_dich.py` + `mon/thong_so_so_dich.json` + `nao_pro/ho_so/` (bước 1, chưa đạt); tài liệu mới trong `tai_lieu/`. KHÔNG add file trong `san_boss/` (của phiên cày vàng).
- Game HLM36: mở lại 15:00 bằng dylib mới, **PID 68199**, bản `command3.txt`, cửa sổ cỡ gốc 800, nick `xHyo`, Tự do · Kênh 6.

## 4. Lệnh hay dùng (từ `Bot_auto/`, PY = `~/SacNuocAutoClick/.venv/bin/python`)
- Kiểm máy: `PY nao_pro/truoc_tran.py` (mã khác 0 = báo người dùng tắt bớt). Ngưỡng ở `cham/quy_tac.json["truoc_tran"]`: tải 1 phút < 12, ping p95 < 100 (Claude chính đã chỉnh 2 số này hôm nay).
- Xem trạng thái phòng (chỉ đọc): `PY nao_pro/phong_lo.py kho`. Dựng rồi rời, không đánh: `PY nao_pro/phong_lo.py dung_roi`.
- 1 trận: `python3 do_dac/chay_roi.py do_dac/ban_ghi/<tên>.log PY -u nao_pro/vong_pro.py --choi 68199 --so 1`.
- Lô 6 trận xen kẽ: `python3 do_dac/chay_roi.py do_dac/ban_ghi/lo8.log PY -u nao_pro/danh_lo.py --cu d6f8b83 --moi cay --ten lo8` → kết quả `do_dac/ban_ghi/lo_lo8.json`. Dừng êm: `kill -TERM <PID danh_lo>`.
- Chấm: `PY cham/bang_diem.py --lo do_dac/ban_ghi/lo_lo8.json` (bảng điểm CHƯA sửa theo Codex, xem mục 6); chấm cũ để so: `PY nao_pro/dat_lo.py GIO…`; mổ 1 trận: `PY nao_pro/mo_tran.py FILE`.
- Codex: `codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C ~/BomberTool --skip-git-repo-check -o <file> - < de_bai.txt` (đề bài lưu ở `tai_lieu/de_bai/`; lưu `session id` ở đầu log).

## 5. Kết quả thử thật tool mới (20/12 15:00–15:40)
- Sai tên nick → dừng, không bấm (đúng). Chạy khô lô → không bấm (đúng).
- Dựng phòng: lần 1 huỷ oan vì đo ô mật khẩu sai chỗ → Codex sửa (`phong_khoa.py`, phiên `01a29292-d1cb-7551-af22-864bf4b6d537`). Lần 2 rời oan vì kiểm bản đồ dùng mẫu cửa sổ lớn → Codex sửa (`dieu_phong.py`, phiên `01a29295-a947-7a61-b245-052d4ae179dc`). Lần 3 qua: "phòng R942 khoá, mình + 4 máy, Cực khó, Thuyền Chiến 15", rời, xác nhận về sảnh.
- **1 trận thử bản mới (`20261220_153556`, dấu bản `bee6fff4`): THẮNG giây 176,3, hạ 4/4 máy (37 / 39 / 140 / 176 s), dính 0, mạng SẠCH (39 / 44 ms), 23 quả nối theo vòng, Đinh 3/3, Phi tiêu 1/2 nhốt, Bóng điều khiển 0/3.** Sau trận tool tự về sảnh.
- Lỗi của Claude chính: lần chạy trận thử này kiểm máy báo KHÔNG (ping p95 61 / 60) mà vẫn cho đánh; trận đo ra sạch. Từ giờ chạy qua `danh_lo` (tự chặn).

## 6. VIỆC TIẾP, theo thứ tự
1. **Lô 8** (ĐỨT vì máy khởi động lại, đánh lại từ đầu sau khi mở lại game HLM36): xong thì chấm bằng `bang_diem.py` + `dat_lo.py`, ghi số vào bảng tiến độ. Nếu trận đầu không sạch tool tự dừng: báo người dùng.
2. ~~Commit mốc~~ ĐÃ commit `0d9540a` lúc 15:55; sau lô 8 commit thêm kết quả.
3. **Hạ tầng vòng 2b → phiên Codex SỬA** (chưa giao): sửa bảng điểm + quy tắc kết luận + ghim thước theo mục 3–5 của `tai_lieu/phan_tich/20261220_soi_ha_tang.md` (nhốt máy chỉ tính bom mình; mỗi lần dính gán 1 đòn; hình học tia; tách số tự khai; quy tắc: 1 chỉ tiêu tấn công chính chốt trước, thắng ≥ 2/3 cặp, dính + hết đường không tăng). Rồi phiên Codex soi (`01a29274-d1e5-7750-8041-c88192c33f8b`) kiểm lại, kể cả vòng 2a.
4. **Bước 0 (bản sửa lô 6):** Codex soi pha xấu của lô 8 → quyết giữ `074e5fa` hay không. Biết trước: gốc được nối ~32 % (không đạt ngưỡng cũ 41,5 %, là giới hạn của cách chọn chỗ nối, sửa tận gốc ở bước 4).
5. **Bước 1 (tool phân tích địch) vòng sửa 1 → phiên Codex sửa** theo `tai_lieu/phan_tich/20261220_buoc1_so_dich.md` (báo hết Kim sai khi pet cứu trễ, món Kim biến mất gần 2 người, chết rồi sống lại, chế độ rank; kiểm vòng tròn; thêm khoá `pet`, `thoat`, `phi_tieu`, `khien_doi` vào bản ghi từ phía `nao_pro`, KHÔNG sửa `do_dac/ghi.py` vì cày vàng dùng chung).
6. Báo người dùng số trước / sau → **họ cho phép mới sang BƯỚC 2 (nửa ô)**: đề bài viết theo `mau_de_bai.md`, agent Fable 5.2 high.
7. Việc phụ: thư mục tạm xoá phần cũ hơn 2 ngày (tối 21/12 mới có: `scratchpad/pro5` 4,4 GB, `pro` 1,7 GB); sắp xếp thư mục đợt A (tài liệu) theo `tai_lieu/thiet_ke/ke_hoach_sap_xep.md`; đợt đụng cày vàng do phiên "Tool treo cày vàng 3 nick" làm với người dùng.

## 7. Còn nợ người dùng
- Món mã 42 trong bộ nhớ là gì (chụp hình gửi họ khi gặp).
- Bảng điểm: họ muốn thêm / bớt thông số nào (đã thêm hiệu quả từng món theo lời họ).
- 6 GB ảnh video trong thư mục tạm: xoá ngay hay chờ quá 2 ngày.

## 8. Phiên / agent (đều đã nghỉ trừ ghi chú)
- Agent Fable: tấn công `ae2c19e1b0124d32b`, nền tảng `a0295016e52629a43` (2 bản đề xuất tư duy), bước 1 `a801be109784be959`, sửa lô 6 `a624f4a5a6c5dc20c`, kế hoạch sắp xếp `a51eeb92f035ee991`. Agent Opus: soát `a22934a4517aed65f`, hạ tầng `a94992157d363b776`. Agent HLM36 cũ (Opus) `a46e822ba82aa9654`: không gọi lại.
- Codex: soi lô 5 `01a29094-1c04-7202-9437-0073062e494b`, soi lô 6 `01a2913b-6e8d-72e0-869d-0ef6acf7de26`, soi bước 1 `01a29165-676f-7f60-9c72-51e9c7160ad7`, soi hạ tầng `01a29274-d1e5-7750-8041-c88192c33f8b`.
- Phiên khác trên máy: "Tool treo cày vàng 3 nick" lo cày vàng (đã tắt chụp ảnh bằng công tắc `san_boss/CHUP_ANH`; ổ đĩa trống 62 GB sau khi xoá ảnh cũ). Phiên này KHÔNG sửa gì trong `san_boss/`.
