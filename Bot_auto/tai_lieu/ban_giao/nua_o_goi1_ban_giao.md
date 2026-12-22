# Bàn giao gói 1: ĐI + NÉ nửa ô (23/12/2026 ~01:00, agent Opus)

Đề: `tai_lieu/de_bai/agent_nua_o_goi1.md` + 6 điểm sửa theo soi `tai_lieu/phan_tich/20261222_tu_duy_nua_o_soi1.md`. Gốc: d54584d (não 201a5d6). Làm ở cây chính, chưa commit.
Mọi số là TRẬN GIẢ (máy không phản ứng, không trượt, không trễ mạng). Chưa có trận thật. Phép đo tự viết, CHƯA THẨM ĐỊNH.

## 1. Kết luận
- Code xong cả bốn công tắc, **để TẮT cả bốn**. Tắt hết thì y hệt bản gốc: mã băm trùng, bàn tay 311 / 311.
- Giữ biên an toàn (256 / 316, xê 3–4 px) thì nửa ô chỉ tăng **29,8 → 36,1 %** (285 cảnh). Con số 57 % của bản tư duy có được nhờ bỏ biên px và bỏ hẳn hẹn nối.
- Trúng máy không còn giảm (251 → 252). Đổi lại: hết đường 2 → 4, lỡ giờ nối 56 → 68, vòng đủ 2 quả 69 → 62. Mốc giờ thứ hai (149 cảnh) nối tụt rõ hơn: vòng 34 → 20, quả cuối 52 / 86 → 35 / 73. **Nối tụt là lý do chính để chưa bật.**
- Phần đáng lấy riêng: sửa ca "chạm Ghost" (mục 4), dính 9 → 0 trên 123 lần chạy ca bắt buộc. Hiện nằm trong công tắc `gio_than`.

## 2. Việc 0: vì sao trúng máy giảm 227 → 189
Đo trên bản vá cũ (`khep_kin6` dựng lại, không có luật 6) và trên code lúc đầu (biên px đã bỏ).
- **Chưa tách được hoàn toàn. Nhiễu lớn; không có bằng chứng do riêng luật 5.**
- Thước cũ (lấy mẫu một thời điểm): vẫn giảm ở cả ba mốc giờ 0 / +1 / +2 s, gộp 593 cảnh 445 → 373 (z −3,2). Nguồn: ít quả nổ hơn (−6 %), tỉ lệ trúng mỗi quả thấp hơn (−5 %). Khoảng cách tới địch không đổi (191 → 192 px).
- Thước mới (từng máy, 316 px², giờ tia thật, chỉ bom mới, hạt cố định), hai trận bị nghi 153220 + 085603, dời −50 / 0 / +50 ms:

| Bản | −50 ms | 0 | +50 ms | Tổng |
|---|---|---|---|---|
| Gốc | 28 | 55 | 34 | 117 |
| Luật 2–4 (bỏ biên px) | 38 | 33 | 42 | 113 |
| Chỉ luật 5 (hẹn không bao giờ lái khi làm việc khác) | 36 | 45 | 36 | 117 |
| Luật 2–5 + khe 11 | 37 | 35 | 31 | 103 (z −1,1) |

  Mốc 0 của bản gốc tình cờ cao, nên mức giảm lớn ở hai trận này là nhiễu. Phần giảm nhỏ còn lại (khoảng −5 tới −15 %) chưa loại trừ được, nghi khe hàng 11.
- Bản cuối đo lại bằng thước mới: hết giảm với luật 2–5; bật thêm khe 11 + luật 6 thì lại giảm (122 → 103, z −2,0).

## 3. Bảng số
Lô 24 + 21, 155 cảnh, mốc 0. "Trúng" = thước mới. "Hẹn bấm" = hẹn bấm được quả 1 / tổng hẹn (khác cột "27 %" của bản tư duy, cột đó thật ra là gốc nối).

| Bật | Nửa ô | Dính | Hết đường | Trúng máy | Hẹn bấm | Vòng đủ 2 | Lỡ giờ | Quả cuối ≤ 0,35 s |
|---|---|---|---|---|---|---|---|---|
| Không (gốc) | 31,9 % | 0 | 1 | 122 | 18,1 % | 32 | 28 | 47 / 82 |
| `hen_khi_noi` | 34,0 % | 0 | 1 | 118 | 15,0 % | 33 | 32 | 42 / 70 |
| `gio_than` | 35,1 % | 0 | 1 | 125 | 18,2 % | 33 | 28 | 44 / 83 |
| `gio_than` + `hen_khi_noi` | 37,7 % | 0 | 2 | 129 | 16,9 % | 32 | 34 | 46 / 80 |
| … + `khe_hang_11` | 39,1 % | 0 | 1 | 112 | 15,3 % | 29 | 33 | 39 / 71 |
| … + `duong_co_khe` (không khe 11) | 39,1 % | 0 | 2 | 117 | 16,3 % | 30 | 37 | 40 / 75 |
| Đủ bốn | 39,1 % | 0 | 2 | 103 | 16,9 % | 32 | 42 | 44 / 80 |

`khe_hang_11` và `duong_co_khe` chưa đo riêng lẻ, chỉ đo khi bật cùng luật 2–5.

285 cảnh, 11 trận, gốc → `gio_than` + `hen_khi_noi`: nửa ô 29,8 → 36,1 %; dính 0 → 0; hết đường 2 → 4 (thêm 153220 giây 59,21 và 125856 giây 96,98); trúng 251 → 252; hẹn bấm 20,2 → 19,0 %; vòng 2 quả 69 → 62; lỡ giờ 56 → 68; quả cuối 104 / 170 → 99 / 169; gốc nối 27 → 30 %.
Mốc giờ thứ hai (+2,05 s, lô 24 + 21, 149 cảnh), cùng cặp: nửa ô 30,4 → 37,7 %; dính 0 → 0; hết đường 2 → 1; trúng 98 → 98; hẹn bấm 19,4 → 17,8 %; vòng 2 quả 34 → 20; lỡ giờ 22 → 30; quả cuối 52 / 86 → 35 / 73.
Nhịp não, 1 trận (152905), chỉ 1 tiến trình của tôi: p99 gốc 7,4 ms, luật 5 7,2, luật 2–5 7,1, đủ bốn 7,1.

**Ca bắt buộc** (6 trận, 41 cảnh bắt đầu trước các giây trong đề 1–5 s; thêm dời ±50 ms thành 123):

| Bật | Mốc chuẩn: dính / bí / sạch | Từ sạch sang xấu | Cả ±50 ms: dính / bí / sạch |
|---|---|---|---|
| Gốc | 2 / 4 / 35 | | 9 / 10 / 104 |
| `hen_khi_noi` | 2 / 4 / 35 | không | 8 / 11 / 104 |
| `gio_than` | 0 / 4 / 37 | 152905 từ giây 93 (bí 97,91) | 0 / 11 / 112 |
| `gio_than` + `hen_khi_noi` | 0 / 4 / 37 | 152551 từ giây 147,5 (bí 151,24) | 0 / 11 / 112 |
| Đủ bốn | 0 / 4 / 37 | không | 0 / 12 / 111 |

- Ở mốc ±50 ms mỗi bản đều có 1–3 cảnh từ sạch sang bí, và 0–2 cảnh từ bí sang sạch. Các ca tôi lần vết (97,91; 151,24; 95,21): não thả quả nối cuối khi đường ra chỉ dư 0,05–0,15 s, rồi máy thả đúng lối đó. Đây là việc gói 2.
- 153220 từ giây 115,05: sạch ở mọi bản.

**Vì sao vẫn thấp** (285 cảnh, % thời gian đi nửa ô được, gốc → luật 2–5): `noi_giua` 14,9 → 11,1; đang vào khe 8,0 → 9,3; `het_lan` 7,2 → 7,1; `di_vong` 5,7 → 6,8; `co_vong` 5,8 → 4,9; `lich_no` 4,8 → 4,2; `hai_tia` 8,4 → 4,1.

## 4. Diff theo file : hàm
- `nao_pro/duong_nc.py`
  - `DNO`: thêm `gio_than`, `sau_gio` 0,2, `dung_gio` 0,6, `du_vao` 0,3, `hen_khi_noi`, `hen_du` 0,15, `khe_hang_11`, `dy_khe` 11, `duong_co_khe`, `duong_toi_da` 12. `het_gan` mặc định None (tắt với luật cũ, bật với `gio_than`).
  - `_vet_gio` (`hep`), `lan_doc_diem` / `lan_ngang_diem` (`gt`, `thu`), `diem_dung` (`gt`): cửa sổ nhìn chỉ tới lúc thân chạy xong + 0,2 s, cắt tại mốc bật / tắt tia, bỏ chỗ thân chắc đã qua. Biên px giữ nguyên. Ưu tiên phía cột không có tia.
  - MỚI `duong_co_khe` (luật 6): giữ đường cũ nếu có chỗ phải chờ hoặc ô mới sắp cháy.
- `nao_pro/nao_pro.py`
  - `_huong_diem`: bốn luật chỉ ngoài pha farm. MỚI `_thu_khe` (luật 3 + 4), `_truot_tia` + `_phim_duoc` (thước phím chung cho chỗ chọn và chỗ bấm; `_diem_chot_huong` dùng `_truot_tia`), `_hen_lai` (luật 5), `_gio_hop` (tách từ `_tra_vong`), `_doi_duong` (luật 6), `_khe_dem`.
  - Luật 5: hẹn lái thân khi việc là `noi`, đích là ô nối, đã bấm quả 1, hoặc đi khe có thể trễ mà đi giữa ô còn kịp.
  - `_huong0`, việc `cham`: ô mình sắp nổ, đường bảo ra ngoài rồi mới quay lại, dư < 0,3 s thì theo đường. Chỉ khi `gio_than` bật. **Ngoài phạm vi 4 luật; cần duyệt.**
- `nao_pro/thong_so_pro.json`, khối `nua_o.dno`: 4 công tắc (false) + `du_vao`, `dy_khe` + ghi chú `_goi_1`.
- `nao_pro/kiem_pro.py`: chỉ thêm `kiem_goi1_nua_o` (8 ca) + 1 dòng gọi.
- Sự kiện mới: `pro_khe_giay` (mỗi ~10 s, giây theo từng lý do), `pro_duong_doi`; lý do mới trong `pro_duong_khong`: `phim_chay`, `du_mong`.

## 5. Bàn tay
Không viết lại ca nào. Cây chính (tắt hết): 311 / 311. Riêng `hen_khi_noi`: 310 / 310. `gio_than` + `hen_khi_noi`: 303 đạt, 7 sai, đều là ca đòi luật cũ:
- 5 trong 6 ca đã biết: 1c, ô chéo thứ ba bị bịt, thùng chặn hai làn ở hàng 7, hai hàng kề 98 / 113, mot_cot 64 / 79. Ca "chạy phải về 98" nay đạt.
- Thêm 2 ca: "thoát, cột bên (4) cũng sắp nổ" (hai cột cháy sau ~0,9 s, thân qua xong trong ~0,4 s) và "tia 112 tới khi phanh, +6,8 đi ngang" (nay thước phím chặn sớm ngay ở chỗ chọn).
- Ca mới chạy các cảnh kiểu đó với đồng hồ thật và trôi phím 0 / 8,5 / 28,5 ms: không cảnh nào chồng tia ≥ 316 mà bản tắt thì không.
- Bật khe 11 còn sai thêm ~5 ca đòi dải 6,2–10,8 px (đo trên bản giữa chừng, chưa chạy lại trên bản cuối).

## 6. Còn lo
- Tách sửa Ghost ra công tắc riêng thì lấy được phần an toàn mà không cần `gio_than`. Chưa làm, chưa đo riêng.
- Không vặn tiếp cho % tăng: phần lớn còn lại là hẹn nối và đổi hướng, thuộc gói 2 và việc giảm đổi hướng.
- Các công tắc nền: `gio_than` cần `ca_duong` + `tia_that`; `hen_khi_noi` cần `vong_mem`.
- Bàn tay nhạy với máy bận: lúc CPU đầy, chính bản tắt hết cũng sai các ca món (chốt nhịp dài). Chạy lúc máy rảnh.
- Trận giả dễ hơn trận thật: chưa biết trượt, trễ mạng, máy phản ứng.

## 7. Việc dở
- Chưa tìm vì sao nối tụt khi bật luật 2–5 (mục 1). Nghi: vào / ra khe làm trễ giờ bấm và đứng lệch > 12 px bị cửa bác `sat_ranh`; chưa kiểm.
- Chưa thử đủ 16 tổ hợp công tắc. Chưa thử 191547 giây 135,8 (mất mạng). `cham/kiem_nhanh.sh` chưa chạy (Claude chính).
- Code cũ xoá được khi lô thật đạt: nhánh cửa sổ `xa` / `dung_xa` và `_vet_lan` trong `lan_doc_diem` / `lan_ngang_diem` / `diem_dung`; `tia_gan`; `nhin` 3.

## 8. Lệnh
Thư mục `/private/tmp/claude-501/s/072625228524/scratchpad/goi1/` (thư mục tạm, muốn giữ thì chép vào dự án). `goc/` = bản gốc đóng băng, `v7/` = bản cuối. Chạy bằng `nice -n 15`, tối đa 2 tiến trình.
- Trận giả: `GOC_BA=$PWD/v7 PY ks2.py co10.json TRẬN,... --lech 0 --luong 2 --ra cuoi.jsonl`; ca bắt buộc: thêm `--gio ca`. Đọc: `v0.py`, `ly.py`, `ca.py`.
- Mã băm: `GOC_BA=... PY bam_chuoi.py 152551 060434`. Lần vết một cảnh: `vet.py`. Kết quả: `cuoi.jsonl`, `ca7g.jsonl`, `ca6g.jsonl` (luật 5), `v0.jsonl`, `nhieu.jsonl`, `p99.jsonl`.
