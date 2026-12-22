# NỐI TIẾP · não chuyên nghiệp HLM36 · viết lại 21/12/2026 ~20:05 để chuyển agent

Đọc file này trước, rồi [CLAUDE.md](../CLAUDE.md) và [CHOT.md](CHOT.md) (mục 3, mục 8 và các dòng ghi ngày 21/12). Bản dài trước đó (từng mốc giờ trong ngày): `git show 6813401:Bot_auto/NOI_TIEP.md`.

## 1. Đang ở đâu (cập nhật 21/12 ~22:00)
- **Mục tiêu:** bot HLM36 tự chơi bằng dữ liệu bộ nhớ game (chỉ đọc), đích là đánh như pro. Kế hoạch 7 bước: [ke_hoach_pro_v2.md](tai_lieu/thiet_ke/ke_hoach_pro_v2.md).
- **Bản não đang dùng: `e6ca429`** (nhánh `bot-auto`, chưa đẩy lên mạng). Đầu nhánh `c09abc6` (não y hệt, thêm thước `cham/do_buoc2.py` + đề bài).
- **ĐANG LÀM: bước 2 mở lại = ĐƯỜNG MOVE NÂNG CAO** (người dùng bàn + duyệt 21/12 ~21:30–21:57, CHOT.md mục 4 khối "BÀN LẠI BƯỚC 2"). Đề bài + SỐ NỀN: [de_bai_buoc2_duong_nang_cao.md](tai_lieu/thiet_ke/de_bai_buoc2_duong_nang_cao.md).
- **Người dùng ~22:10: agent từ nay là FABLE 5.2 high.** Agent Opus `a902e2002d1bbdf79` đã dừng, bàn giao ở `tai_lieu/ban_giao/buoc2_viec0_ban_giao.md` (bản sửa việc 0 nằm trong cây làm việc, CHƯA commit: `nao_pro/nao_pro.py` + `nao_pro/kiem_pro.py`, +103 / −5; ca riêng 3/3, chưa chạy bàn tay đầy đủ).
- **Việc 0** xong (`7525d45`). **Việc 1** = đường nâng cao, commit `4f72369` (lớp chọn làn `nao_pro/duong_nc.py`, công tắc `nua_o.duong_nang_cao`, `dnc.co_vong` FALSE). Agent Fable `a303b4da56e3d3233` hết lượt lúc 23:2x, CHƯA sửa gì cho vòng sửa 1; không gọi dậy. Từ 22/12 ~00:45 agent là Opus high.
- **Vòng 1 (22/12):** lọc phòng giả mã 1 (2 cảnh 060749 dính: giây 62,0 và 152,0) + Codex soi (B). Claude chính quy trách nhiệm bằng bàn cảnh: tắt đường nâng cao 0 dính, bật 2, bật + `sat_tia` false 0 → lỗi ở nhánh đứng sát cột sắp nổ (khớp phát hiện 5 / 16). 3 ca bàn tay ném lệch SAI trong bộ lọc = do máy bận (máy rảnh 0 / 9 lượt sai).
- **Codex SỬA vòng 1 XONG 01:09** (phiên `01a294ae-…`, báo cáo `tai_lieu/phan_tich/20261222_buoc2_duong_nc_sua1.md`), commit `7423c3f`: 2 cảnh 060749 hết dính, bàn tay 213 / 0 lúc máy rảnh, trận giả đi trên đường 24,0 → 25,3 %.
- **Lọc `20261222_0113` SẠCH** (mã 0: 187 cảnh dính 0, hết đường 0; bàn tay 213 / 0). **Codex soi vòng 2 (B):** còn #4 (trượt phím cũ khi bom vừa bịt ô trước, cột bên đang cháy); Claude chính hạ xuống VỪA, cho đánh lô tập, sửa ở vòng kế (trước khi đi rank PHẢI sửa). Báo cáo `20261222_buoc2_duong_nc_soi2.md`.
- **LÔ 20 XONG 01:35** (não `7423c3f`, trận 012645 / 012959 / 013149, 3/3 sạch, HLM36 đã về sảnh). Lô 19 → 20: dính 0 → 0; hết đường 3 → 1; **đi theo đường 5,9 → 12,4 %** (dọc 0,6 → 10,8 %, quãng dọc >= 1 ô 0 → 31, trôi giữa 0 px); bom bấm trên đường 34/34 đúng ô; quả cuối sát 30/58 → 29/50; sân còn <= 14 thùng giây 37, 42, 41 → 34, 40, 31; nhốt / phút 2,11 → 3,03; máy chết 4 → 8; thắng 0/3 → 1/3 (giây 95,7). Kém đi: gốc nối 75/244 → 38/182 (lô 17d + 18 cũng 21,2 %); Đinh 7 / 0 / 2 → 5 / 0 / 3 (1 chưa rõ); Bóng điều khiển 3 / 6 / 0 → 0 / 5 / 3 (1 chưa rõ).
- **ĐÁNH GIÁ:** an toàn thì ổn, giữ bản này; CHƯA đạt ý "gần như cả trận". Lý do không đi: `lich_no` 490, `het_lan` 487, `di_vong` 423, `co_vong` 305, `lay_mon` 111, `hai_tia` 101.
- **Codex soi lô 20 XONG 01:49 (B, giữ)**, có phán quyết: `tai_lieu/phan_tich/20261222_pro_lo20.md`. Hết đường 013149 do Space kích lại ra bom thường tự chặn lối, không do đường nâng cao. **Nhích 20 px và cho đi vòng thêm chỉ +0,01 điểm %**: hai đề xuất đó của Claude chính (01:45) đã rút lại. Lớn nhất là lúc có vòng nối (103 s) + tới ô nối (26 s) trên 356 s không đi đường.
- **Người dùng chọn 02:00: LÀM LẠI CÁCH TÌM ĐƯỜNG, CHỈ PHẦN DI CHUYỂN** (chưa gộp nối bom / món; CHOT mục 4). Đang làm song song (02:0x):
  - **06:10 người dùng chốt cách đơn giản** (CHOT mục 4): tìm đường theo ô giữ nguyên, chỉ đổi điểm nhắm trong ô sang điểm nửa ô; né cũng tính điểm nửa ô là chỗ an toàn. Bản tư duy mạng / Dijkstra KHÔNG dùng.
  - **Agent Opus `a4a961b74efaf0846` XONG 06:40, commit `967476d`** (bàn giao `tai_lieu/ban_giao/buoc2_diem_nua_o_ban_giao.md`): công tắc `nua_o.diem_nua_o` BẬT; `nua_o.dno.co_vong` (đi nửa ô tới ô nối) và `nua_o.dno.tru` (chỗ trú nửa ô) có nhưng TẮT vì trận giả / phát lại thấy vòng nối xong ít đi (16 → 7). Bàn tay 236 / 0.
  - **Space kích ra bom thường: Codex sửa vòng 2 XONG, commit `94bdb85`** (17 / 18 kíp kích đúng nhịp, 0 bỏ; ca lô 20 được cứu bằng phần nhận bom).
  - **06:45 đang chạy:** lọc `kiem_nhanh/20261222_0645` + Codex soi cả hai (`01a2913b-…`, đề bài `codex_soi_diem_nua_o.txt`, báo cáo `20261222_diem_nua_o_soi1.md`). **Đổi 06:55 theo người dùng (muốn > 90 %):** agent `a4a961b74efaf0846` sửa vòng 2: bỏ luật 2 px ngoài farm, bật `co_vong` + tính giờ nối theo đi nửa ô, xem `tru` sau báo cáo soi. Lô 21 đánh bản sửa này (không đánh bản mặc định).
  - **Agent vòng 2 XONG, commit `cd53e51`** (dno.luon cho chờ + nhặt, co_vong BẬT, về tư thế cũ khi còn < 0,4 s; trận giả trên đường 40–47 %, vòng xong 12 so với 10). Codex soi bản 967476d (B): sửa #5 (trượt khi bom bịt ô giữa bước), #6 (dải giữ / phanh đường hàng), #7 (chỉ đứng chờ nửa ô với việc cho); KHÔNG bật tru. **06:52 Codex SỬA bị HẾT LƯỢT giữa chừng** ("workspace is out of credits"; phiên `01a294ae-6598-7ce2-822b-4b264f3eb3d2`, đề bài `codex_sua_diem_nua_o.txt`). Cây làm việc có phần sửa DỞ chưa commit (duong_nc.py, nao_pro.py, kiem_pro.py, thong_so_pro.json, +76 / −11; cú pháp chạy được), báo cáo `20261222_diem_nua_o_sua1.md` mới viết phần đầu. Người dùng đổi tài khoản ~06:58; **06:59 đã NỐI phiên** (đề bài `codex_sua_diem_nua_o_tiep.txt`, log `codex_log/sua_diem_nua_o_tiep.log`). Xong → bàn tay + lọc + soi vòng 2 → lô 21.
  - **SONG SONG từ ~07:03: agent Opus `ada4f469728b0d265` trong GIT WORKTREE** sửa chỗ trú nửa ô (`dno.tru`, soi #9 #10) để bật được mà không hại nối; bàn giao `tai_lieu/ban_giao/buoc2_tru_nua_o_ban_giao.md` trong worktree. Xong thì Claude chính GỘP vào nhánh bot-auto (sau khi Codex sửa xong), rồi lọc + soi.
  - Claude chính đã sửa thước `bang_diem.py` (soi lô 20 #8): Bóng điều khiển lô 20 = 0 trúng / 5 gặp khiên / 4 hụt.
- **Nợ cho vòng kế:** Space kích ra bom thường; #4 soi vòng 2 (trượt phím cũ, PHẢI sửa trước rank); đường hàng bỏ cả quãng vì hàng dưới còn lịch xa; Đinh (<= 12 px) và kíp (<= 15 px) không bấm được ở lệch 17 px; `bang_diem.py` ghép kíp quá 900 ms.
- **Máy (22:00):** game HLM36 PID 4339 (3.0.1) còn mở. Không lô, không Codex đang chạy. Game đã có bản 3.0.2: HLM36 cập nhật thì mở bằng `dylib/mo_game.sh 1` và kiểm lại ô nhớ.

## 2. VIỆC KẾ TIẾP (người dùng chốt 21/12 ~21:57)
1. Việc 0 xong → `git diff --stat` kiểm file cấm → commit → giao việc 1.
2. Việc 1 xong → `cham/kiem_nhanh.sh` → Codex soi diff (gọi skill `codex-soi` trước) → `truoc_tran.py` → lô 20 (3 trận, chỉ bản mới) → `bang_diem.py` + `do_buoc2.py --cu 191851 192205 192520 --moi …` → báo người dùng 2 bảng (chung + từng món; từng dòng). **Rồi THẢO LUẬN với người dùng về hiệu quả (ổn / không ổn, vì sao) trước khi mở vòng kế** (luật mới 21/12 ~22:05, CLAUDE.md + CHOT.md mục 3).
3. **Sau đường nâng cao: GỘP bước 2 + bước 3 làm chung** (người dùng): Bóng điều khiển "đặt → sang ô kề → nổ", nối sát từ đường, Phi tiêu (kiểm phòng giả, trận thật ghi "chưa đủ mẫu"), rồi "kéo 2–3 quả rồi mới Đinh / tiêu / kích" (`cum.keo_kich`). Trước đó sửa `cham/do_buoc3.py` (mục 5).
4. Đủ các dòng của bước 2 + 3 mới xin người dùng sang bước 4.
- Người dùng đã trả lời: đi nửa ô GẦN NHƯ CẢ TRẬN; chỗ hẹp đứng giữa bình thường; đầu trận farm là chính; dải hẹp của đường hàng Claude tự tìm cách. Nói chuyện ô với người dùng bằng H1–H13 / C1–C15.

## 2b. BẢNG THEO DÕI cạnh game (bước 1 hiện ra cho người dùng xem, xong 21/12 ~20:05)
- `nao_pro/bang_theo_doi.py`: **hai cửa sổ** "Theo dõi ĐỊCH" và "Theo dõi MÌNH" (bảng di chuyển), icon cắt từ game ở `nao_pro/mau/icon/`. Ảnh: [đánh máy](tai_lieu/bang_theo_doi_danh_may.jpg), [rank 1 đấu 1](tai_lieu/bang_theo_doi_rank.jpg) (rank là giả lập, chưa có trận thật).
- `danh_lo.py` **tự mở** khi vào lô; tắt bằng `BANG_THEO_DOI=0`. Mở tay: `PY nao_pro/bang_theo_doi.py`. Xem lại trận cũ: thêm `--xem FILE [--tu GIAY] [--png RA.png]`.
- Chỉ đọc `/private/tmp/hlm36_truc_tiep.jsonl` do `dieu_phong.BoGhiGac` chép ra, không nối game. Nhớ chỗ người dùng kéo cửa sổ; về mặc định: `defaults delete bombertool.bang_theo_doi`.
- Dấu ≤ = còn nhiều nhất, ≥ = ít nhất (game không cho thấy túi địch). Mã pet của địch chưa đọc được: hiện "Pet chưa rõ", coi như Thủy Long 2 lượt.
- CPU ~9 % một nhân. mẫu→phím hai trận thử 3,9 / 8,7 và 4,1 / 10,2 ms (lô 19 không bảng 3,6–3,8 / 7,9–8,4; lô 17d không bảng 4,1–4,2 / 9,9–10,9): chưa thấy bot chậm đi rõ, lô tới nhìn lại số này.
- Còn thiếu: icon Bóng tàng hình; Bẫy chuột + Vỏ chuối khuyết một góc; ảnh mặt đối thủ người.

## 3. Số ba lô gần nhất (mỗi lô 3 trận sạch, 4 máy Cực khó, Thuyền Chiến 15)
| | Lô 17d (chưa có gói B) | Lô 18 (gói B, có giữ quả) | **Lô 19 (`e6ca429`)** |
|---|---|---|---|
| Trận | 170501 170815 171132 | 182502 182816 183131 | 191851 192205 192520 |
| Trễ mạng p95 (ms) | 40–42 | 63–67 | 41–47 |
| Dính bom | 0 | 0 | 0 |
| Hết đường (bot tự khai) | 2 | 0 | **3** |
| Thắng | 0/3 | 0/3 | 0/3 |
| Máy chết | 5 | 4 | 4 |
| Nhốt do bom mình | 22 | 15 | 19 |
| Bào khiên do bom mình | 9 | 7 | 6 |
| Gốc nối được | 49/231 | 50/236 | **75/244** |
| Quả cuối nối sát ≤ 0,35 s | 30/56 | 16/47 | 30/58 |
| Đinh: trúng / gặp khiên / hụt | 8 / 0 / 1 | 3 / 0 / 6 | 7 / 0 / 2 |
| Phi tiêu: trúng / gặp khiên / hụt | 0 / 1 / 3 | 0 / 1 / 0 | 1 / 0 / 0 |
| Bóng điều khiển: trúng / gặp khiên / hụt | 2 / 5 / 2 | 2 / 0 / 7 | **3 / 6 / 0** |
| Bóng điều khiển, đặt → kích: giữa / lâu nhất (s) | 0,17 / 0,44 | 0,20 / 0,68 | 0,16 / **0,18** |
| Phi tiêu ném vào bom địch (cấm) | 4 | 0 | 0 |

- **Đọc số:** bỏ giữ quả + chỉ tính bom mình cho kết quả tốt hơn lô 18 ở nối bom và cả ba món. Nhưng mạng lô 18 trễ hơn, và mỗi lô chỉ 9 cú mỗi món, nên CHƯA chứng minh được phần nào do code.
- **Không coi là lỗi (người dùng ~20:05: máy chỉ để train):** cả 9 trận hết 180 s không thắng. Nhốt nhiều nhưng ít giết: lô 17d có 19 lần nhốt không thành gục, 15 lần do bom nổ lúc mình ở xa, máy tự thoát trước khi mình tới.
- 3 lần hết đường lô 19 (đã soi, mục 2 việc 1):  191851 giây 124,88; 192205 giây 153,37 (bật khiên cứu); 192520 giây 49,15. Không lần nào dính.
- Bóng điều khiển còn 6/9 cú nổ đúng chỗ nhưng máy đang có khiên; 7/9 cú lúc kích P chưa đạt ngưỡng.

## 4. Từng dòng của bước 2 và bước 3
**Bước 2 (số thô, 9 trận trên; chưa có script đo):**
| Dòng | Thực tế |
|---|---|
| Đứng lệch nửa ô sẵn làm tư thế thường xuyên | CHƯA làm (`mon.dung_lech_san` tắt) |
| Giẫm Đinh kiểu nửa ô, không dính | Đạt: 27 cú Đinh, dính 0 |
| Đứng nửa ô bắn Phi tiêu | 0 lần |
| Đứng nửa ô kích Bóng điều khiển | Đa số có đứng lệch lúc kích, dính 0; `mon.kip_lech` tắt |
| Dùng nửa ô để nối sát hơn | Chỉ 4 lần thả lệch / 212 quả thả trong vòng nối. Lý do không thả lệch nhiều nhất: `chua_toi_qua_cuoi`, rồi `hai_tha_mot`, `tia_cheo`, `khong_kip_toi_goc`, `thieu_khoi` |

**Bước 3 (còn 8 dòng, người dùng bỏ 2):**
| Dòng | Trạng thái |
|---|---|
| 1. Chỉ bấm khi tính ra trúng | MỘT PHẦN: Đinh 9/9, Phi tiêu có; Bóng điều khiển vẫn đặt theo cách cũ (`trung.chi_ghi = ["remote"]`) vì P lúc ĐẶT đoán kém, P lúc KÍCH đoán tốt |
| 2. Địch chạy tiếp hướng cũ 0,15 s | Có (người 0,15, máy 0,20). Đo thô 0,12–0,14 s |
| 3. Dự đoán hướng địch | MỘT PHẦN, còn đoán sai lúc máy rẽ |
| 4. Bắn xa hay gần không quan trọng | Có, chỉ xét trúng hay không |
| 5. Địch đứng yên núp thì chủ động kích | CHƯA chủ động đi tìm |
| 6. Kéo 2–3 quả rồi mới Đinh / tiêu / kích | **CHƯA** (`keo_kich` tắt; các cú nổ kèm nhiều quả là bom nằm sẵn) |
| 7. Bóng điều khiển nổ nhanh, không để dành | ĐẠT ở lô 19 (lâu nhất 0,18 s) |
| 8. Đan xen bom với món | MỘT PHẦN: xoay vòng 3 món, cách nhau 5–7 s |

## 5. Số nào CHƯA tin được
- `cham/do_buoc3.py` (viết 21/12) còn sai, Codex chỉ ra ở [20261221_buoc3_goi_b_soi2.md](tai_lieu/phan_tich/20261221_buoc3_goi_b_soi2.md) mục 11–18: ghép sai mốc giờ đặt / Space, chỉ lấy máy nhắm đầu tiên, dòng 6 không tách bot kéo với bom nằm sẵn, chia nguồn máy dính sai. Các dòng 2–8 của script chỉ để tham khảo. Sửa trước khi làm tiếp bước 3.
- `cham/bang_diem.py` (bảng chung, từng món) tin được, có bộ thử riêng.
- **Phòng giả (`cham/kiem_nhanh.sh`) chỉ bắt lỗi tự hại mình** (dính, bí đường, văng): máy trong đó không né, không phản ứng. Không cho biết đánh trúng hay không. Bản hiện tại: dính 0, văng 0, 1 cảnh hết đường (060434 giây 65,593) đã chứng minh có sẵn ở bản cũ.

## 6. Người dùng chốt hôm 21/12 (đã ghi CLAUDE.md / CHOT.md)
- **Bóng điều khiển:** đặt → lách nửa ô sang ô kề → NỔ NGAY. Không giữ quả chờ máy.
- **Đinh / kích nổ là bom của mình đặt ra:** không chọn chỗ vì có bom địch nằm gần.
- **Phi tiêu: CẤM HẲN ném vào bom địch** (`mon.nem_bom_dich` false; không rõ chủ thì không ném).
- **Bỏ 2 luật bước 3:** "kích hụt thì bồi / không kích chỉ để lùa" và "bom địch cũng bắn Phi tiêu vào được".
- **Luật đo:** mỗi bước đo số nền trước khi code, đo từng dòng, báo 2 bảng sau mỗi lô (chung + từng món; từng dòng). Dòng chưa đạt thì không xin sang bước kế.
- **1 lô = 3 trận chỉ bản mới**, so với số đã có của bản trước.
- **Chủ động hỏi** khi vướng, thấy cần đổi, hoặc thắc mắc. Lỗi kỹ thuật nhỏ tự sửa.
- **Agent Claude = Opus, effort high** (người dùng chốt 22/12 ~00:45). Không gọi dậy agent Fable cũ. **Được chạy song song 2–3 agent / phiên Codex (người dùng 22/12 ~07:00), không sửa chung file.**
- **Gọi skill thật** (công cụ Skill), không chỉ đọc file. Chưa gọi `codex-soi` thì `codex exec` bị chốt `.claude/hooks/chan_codex.py` chặn; dấu dùng được 2 giờ.
- Dựng và đánh trận TẬP phòng khoá thì chủ động làm, không hỏi. Chỉ tập trên HLM36 (và xyztt).

## 7. Phiên Codex (nối, không mở mới)
- **Soi não + lô:** `01a2913b-6e8d-72e0-869d-0ef6acf7de26`. **Sửa não:** `01a294ae-6598-7ce2-822b-4b264f3eb3d2`.
- Soi hạ tầng: `01a29274-d1e5-7750-8041-c88192c33f8b`. Sửa hạ tầng: `01a292e2-fd33-7122-b30c-357fbf6e34c5`. Sửa bảng điểm: `01a297af-222e-7e51-aa54-3d9f6a847c1a`.
- Hết lượt thì báo người dùng rồi đợi (hôm nay hết một lần ~17:50, người dùng cho lại ~18:03).

## 8. Lệnh hay dùng (từ `Bot_auto/`, PY = `~/SacNuocAutoClick/.venv/bin/python`)
- Kiểm máy: `PY nao_pro/truoc_tran.py`. Trạng thái phòng (chỉ đọc): `PY nao_pro/phong_lo.py kho`. Rời phòng còn sót: `PY nao_pro/phong_lo.py roi --ma-phong R…`.
- Đánh lô: `python3 do_dac/chay_roi.py do_dac/ban_ghi/loN.log bash -c "cd ~/BomberTool/Bot_auto && PY -u nao_pro/danh_lo.py --cu <commit> --moi <commit> --so 3 --ten loN; echo XONG_LON ma \$?"` (lệnh in ra PID, chờ nền theo PID; thay PY bằng đường dẫn đầy đủ).
- Chấm: `PY cham/bang_diem.py --cu <3 trận trước> --moi <3 trận mới>` và `PY cham/do_buoc3.py --cu … --moi … [--tung-cu]`.
- Bàn kiểm (~1,5 phút, chạy RIÊNG lúc máy rảnh): `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` (đang 181/181). Hạ tầng: `PY nao_pro/kiem_ha_tang.py` (104/104).
- Phòng giả (~5 phút, 8 luồng): `bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<tên mới> 8` (mã 0 sạch, 1 có lỗi, 2 có bàn không xong).
- Sau khi ai nộp code: `git diff --stat HEAD -- cham nao mon do_dac nao_pro/dat_lo.py nao_pro/mo_tran.py nao_pro/do nao_pro/vong_pro.py nao_pro/dien_tap.py` phải rỗng (trừ file đề bài cho phép).
- zsh không tách chữ trong biến: lệnh có danh sách trận thì viết script bash.

## 9. Còn nợ
- Hạ tầng: cú XÁC NHẬN tạo phòng bị nuốt khi cửa sổ game được đưa lên trước rồi ra sau (17:01) → lô dừng mã 7, hộp TẠO PHÒNG còn mở (bấm HỦY rồi chạy lại). Người dùng thao tác cùng lúc với tool ([20261221_canh_nguoi_soi.md](tai_lieu/phan_tich/20261221_canh_nguoi_soi.md)). Chế độ lô "chỉ bản mới" cho `danh_lo.py`.
- KHÔNG làm: đổi chỗ rút để giết máy đã hết Kim. Người dùng ~20:05: máy chỉ để train, không cần giết; sau này đánh người 1 đấu 1 (CHOT.md mục 3). Số máy chết / thắng chỉ để xem, không dùng để chê bản mới.
- **Vòng đã chết theo cửa mà bot vẫn đuổi** (agent Fable đo 21/12 22:40, bàn giao việc 0 mục 4b): 9 / 206 vòng (~3 mỗi trận) cửa báo chết sớm 0,18–0,71 s trước giờ thả mà vẫn đuổi 4–15 nhịp; ca 192205 giây 153 nằm trong số này. "Cửa báo chết là bỏ ngay" sẽ mất oan ~1 / 9 vòng (cửa hỏi từ xa không ổn định). Đề xuất: thôi đuổi khi cửa báo chết 2–3 nhịp liền vì bom thật. CHƯA sửa (việc 0 đã chặn ca nguy hiểm); làm thành việc riêng có số nền, bàn với người dùng khi gộp bước 2 + 3.
- Não: giữ đích CHẠM khi đường còn an toàn (soi vòng 1 #6); máy chặn dọc lối tới ô trú (#2); P của Đinh quá cao khi máy bật bất tử sát lúc nổ; mạng trễ làm huỷ 30 vòng nối (`du_lieu_cu`, soi vòng 2 #8).
- Ý đã nói với người dùng, chưa làm: chấm công thức tính trúng trên 289 cú món thật (`do_dac/ban_ghi/bo_mau_don_mon.json`) trước mỗi lô, thành bước cố định cạnh phòng giả.
- Codex còn nợ bộ mẫu đòn món việc B + D (`tai_lieu/de_bai/codex_bo_mau_don_mon.txt`).
- `CLAUDE.md` có sửa đổi chưa commit (lẫn phần của phiên khác). `TIEN_DO.md`, `san_boss/` là của phiên cày vàng: không sửa, không commit hộ.

## 10. Báo cáo nên đọc (tai_lieu/phan_tich/)
`20261221_buoc3_goi_b_soi2.md` (mới nhất, có phán quyết) · `20261221_buoc3_goi_b_soi1.md` · `20261221_buoc3_goi_b_sua1.md`, `_sua2.md` · `20261221_so_nua_o_tu_ban_ghi.md`, `20261221_buoc2_goi_b_soi.md`, `20261221_buoc2_goi_c_sua1.md` (nửa ô, cần cho bước 2) · `20261221_bo_mau_don_mon.md`. Thiết kế: `tai_lieu/thiet_ke/pro_nen_tang.md` (nửa ô), `pro_tan_cong.md` (món, kéo quả).
