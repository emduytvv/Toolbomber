# Đinh lướt bỏ dở + thước dinh_ke · 22/12/2026 · agent Opus (worktree, song song việc "đi nửa ô")

Đề: lỗi "SAU LÔ 23" mục 3.1–3.2 của `buoc2_noi_luat_nua_o_ban_giao.md` (Đinh lướt bỏ dở → Đinh nằm sàn → `dinh_ke` phủ hàng + cột → hết đường / dính ở 125856).
Phần `_cuu_nguy` (3.3) là phần move ở cây chính: KHÔNG đụng. Script tạm: `/private/tmp/claude-501/s/457364351353/scratchpad/agent_dinh/`
(`dem2.py` đếm Đinh lướt, `song_dinh.py` đời sống mọi Đinh trên sàn, `ai_dat.py` bom mới + người quanh, `phat.py` / `dem_noi.py` / `canh_l23.py` chép từ agent_l23 / agent_noi trỏ về worktree).

## 1. Đo trước khi sửa (bản ghi 20–22/12, game 3.0.1)
### 1.1 Đinh lướt lô 22–23 (122046 122353 122709 · 125542 125856 130210)
| | Lô 22 | Lô 23 |
|---|---|---|
| Mở đòn | 17 | 8 |
| Ăn (Space lên Đinh) | 4 | 2 |
| Xịt TRƯỚC khi bấm Đinh (không tốn Đinh) | 12 | 5 |
| Xịt SAU khi bấm Đinh | 1 | 1 |
Xịt trước khi bấm (17): nhip_tho 7, dich_di_mat 6, roi_o 3, het_duong_lui 1. Không để lại Đinh, không thuộc lỗi này.
Xịt SAU khi bấm (2):
- 122709 g41,40 → 41,87 `dinh_khong_len`: Đinh KHÔNG BAO GIỜ hiện trong bộ nhớ (bấm hụt). Không có Đinh trên sàn.
- **125856 g56,68 → 58,00 `qua_lau` (vi duong_ra)**: Đinh hiện 56,83. 56,79 máy (Zom Kang (160,462) đứng sát / Go Ril (116,465)) thả bom 113 (pw 9) vào ô (3,11) = ĐÚNG ô chạy sang (đòn chạy trái).
  Cửa `duyet_luot` bác "duong_ra" suốt 1,3 s (thân đứng yên (−8,0; +15,3)), `qua_lau` bỏ đòn. Không có lối đổi hướng (hướng phải (5,11) + (5,12) + (4,12) trống).
  Đinh nằm ô 169 từ 56,83 tới hết trận (123 s). Đây là gốc 3 hết đường + 1 dính của trận.
### 1.2 Cơ chế (đo, không đoán)
- **Tia đi qua Đinh KHÔNG làm Đinh nổ / mất**: 125856 tia phủ ô 169 ít nhất 10 đợt (59,7; 76,0; 83,5; 88,9; 93,0; 95,2; 97,6; 102,2; 106,6 …), Đinh còn tới hết trận.
- **Bom đặt lên Đinh thì nổ ngay**: 021722 Đinh ô 130 (10,8) nằm 46,6 s, mất ở 92,59 cùng lúc tia chữ thập tâm (10,8) hiện, mình ở (7,8–9) không bấm Space → máy thả bom lên.
- Đinh nằm sàn lâu (5 cái, 20–22/12): 013149 o175 157 s, 164629 o112 143 s, 125856 o169 123 s, 093436 o152 97 s, 021722 o130 47 s. Máy đứng TRÊN ô Đinh tổng 13,5 s, đứng sát (≤ 1,3 ô) ~37 s; thả lên đúng 1 lần (021722). Nguy có thật nhưng hiếm.
- Tầm máy lúc 125856: Zom Kang hồ sơ chắc nhưng đã nhặt Ultra; Kong Kong / Go Ril hồ sơ không chắc (`mon_chua_ro`) → theo luật né bom máy (nao/cua.py) đều là tam_may_dai 14.

## 2. Sửa (3 công tắc khối `mon` của thong_so_pro.json, mặc định BẬT; tắt cả 3 = y như 2e1dd45, mã băm trùng)
| Công tắc | File : hàm | Làm gì |
|---|---|---|
| `dinh_doi_huong` | `nao_pro/mon_danh.py : duyet_luot` (cũ đổi tên `_duyet_luot`), `mon/don_no.py : Dinh.doi_huong` | Đòn lướt ĐÃ bấm Đinh (hoặc Đinh đã nằm) mà cửa bác hướng đang chạy: thử hướng kia bằng `xet_luot` + cửa `duyet_luot`; cùng duyệt thì đổi hướng (log `pro_luot_doi_huong`). Giờ bấm Đinh giữ nguyên (qua_lau vẫn 1,3 s). |
| `dinh_don` | `mon/don_no.py : Dinh.bo` (chỉ GHI ô Đinh đã bấm → `sot`), `mon_danh.py : doc` (gom + tỉa `dinh_sot`), `_dinh.bo` (kiểu khiên, Đinh đã nằm), `nhip` → `_don_dinh`, `ghi` (đánh dấu `don`) | Đinh MÌNH bấm mà đòn bỏ dở, còn nằm sàn: lúc thân đứng trên ô đó, ô không có nguy trong 1 s, có đường lướt sống (xet_luot + cửa duyet_luot, thử cả 2 hướng) thì mở Đinh lướt DỌN: không cần địch trong vùng, không canh (t_pin = lúc mở), tốn 1 suất bóng, không tốn Đinh. Log `pro_dinh_don_mo` / `pro_dinh_don_khong`; Space ghi `pro_mon kieu=dinh don=true`. |
| `dinh_ke_may` | `mon_danh.py : doc` → `_dinh_ke`; `cua_pro.py : _lich` (chỉ dòng dinh_ke: nhận (ô, bắt đầu, hết)) | Thước dinh_ke theo cái nổ được thật: tầm = tầm bom của MÁY đứng sát theo đúng luật né bom máy (hồ sơ không chắc / Ultra = tam_may_dai 14; chắc = 2 + Nước nhặt), thay sức MÌNH; bắt đầu khi máy kịp bước vào ô Đinh (px tới mép ô − 4 px, chia tốc máy), dài 0,95 s như cũ. Máy đứng trên Đinh: bắt đầu ngay. Không nới gì khi không biết tầm. |

Không sửa: nao_pro.py, duong_nc.py, nao/, cham/, do_dac/. `Dinh.bo` có thêm ghi `sot` cho cả não boss (chỉ ghi, não boss không đọc).

## 3. Tự kiểm (worktree, nhánh worktree-agent-a7473c51cd6902df9, gốc 2e1dd45)
- **Bàn tay** `do_dac/nang.sh PY -u nao_pro/kiem_pro.py --ban-tay`: **293 ĐẠT, 0 SAI** (287 cũ + 6 ca mới `kiem_dinh_sot`).
  Ca mới trên mã 2e1dd45 (git archive + kiem_pro mới): A1, A2, B1, C1, C2 **SAI**; A3 ĐẠT (ca chặn nới: hồ sơ không chắc vẫn tầm dài).
- **Diễn tập** `dien_tap_dinh.py` 1004 1005 / 1012 1013 / 1018 1019: dính 0, hết đường 0, văng 0 cả ba.
- **Mã băm** (phát lại 012959, hạt 20261222, đồng hồ 100, 7.746 nhịp): gốc 2e1dd45 `b405ffc834475de6`; tắt 3 công tắc `b405ffc834475de6` (TRÙNG); bật cả 3 cũng `b405ffc834475de6` (trận này không có Đinh nằm sàn).
- **Phát lại có hoãn** (`TRAN_DAT=-1`, quỹ đạo cố định; Đinh 169 vẫn nằm theo dữ liệu):
  | Trận | 2e1dd45 / tắt công tắc | Bật 3 công tắc |
  |---|---|---|
  | 125856 | Space 126, hết đường 3 (58,14 · 108,14 · 146,15) | Space 126, hết đường 2 (58,14 · 146,15) |
  | 125856 tắt riêng dinh_ke_may | | hết đường 3 (như gốc) → 108,14 hết nhờ dinh_ke_may |
  | 125542 | (6e999b3: 1 · 116,32 máy khoá thật) | Space 147, hết đường 1 (116,32) |
  | 130210 | (6e999b3: 0) | Space 121, hết đường 0 |
  108,14: Kong Kong (128,460) cách Đinh 1,3 ô, hồ sơ không chắc → tầm vẫn 14, nguy bắt đầu sau 0,138 s (28 px / 200 px/s) thay vì ngay → có đường.
  58,14 / 146,15 còn: máy sát Đinh là Zom Kang (Ultra) / Kong Kong (không chắc), cách ≤ 1 ô → tầm 14, bắt đầu 0,05 s. Phát lại quỹ đạo cố định không cho Đinh biến mất (dữ liệu), nên không đo được tác dụng của đổi hướng / dọn.
- **Cảnh khép kín** (`canh_l23.py`, 6 s, phim_tre 1–3; 125856 từ 54, 56, 105, 106,5, 142, 144 (+ 54, 56 có món); 125542 từ 112, 114):
  | | dính | hết đường |
  |---|---|---|
  | tắt 3 công tắc (= 2e1dd45) | 3 (58,183 ô (8,11) cứu nguy ×2 [không món + có món]; 108,602 ô (9,11) ×1) | 8 (56,84 ×4 · 108,136 · 146,138 ×2 · 146,146) |
  | bật | 2 (58,183 ×2, y như gốc) | 4 (56,84 ×4) |
  125542: 0 / 0 cả hai. 56,84 và 58,183: Đinh vừa hiện (dữ liệu) với Zom Kang đứng trên / sát → tầm 14 bắt đầu ngay, cảnh dựng Đinh theo dữ liệu nên đổi hướng / dọn không xoá được nó.
- Tác dụng THẬT của `dinh_doi_huong` + `dinh_don` (Đinh không còn nằm) chỉ đo được ở trận thật / lô sau: đếm `pro_luot_doi_huong`, `pro_dinh_don_mo`, `pro_luot_xong kq` sau `pro_dinh_don_mo`, và Đinh nằm sàn > 2 s (`song_dinh.py`).

## 4. Cần hỏi người dùng
1. Máy (Cực khó) có CỐ Ý thả bom lên Đinh không? Đo: máy đứng trên ô Đinh 13,5 s / 5 Đinh, thả lên 1 lần. Nếu người dùng xác nhận máy không nhắm Đinh thì có thể chỉ tính nguy khi máy ĐỨNG TRÊN Đinh (bỏ "đứng sát 1,3 ô") — đây là NỚI, chưa làm.
2. Dọn Đinh sót tốn 1 bóng, Space không nhắm ai (bảng món sẽ thấy 1 lần Đinh "hụt" có cờ `don`). Chấp nhận? Hay muốn não chủ động đi tới Đinh sót để dọn (bây giờ chỉ dọn khi tình cờ đi qua)?
3. Tầm máy khi hồ sơ không chắc / đã nhặt Ultra vẫn là 14 (luật chung). Có Radar thì bom máy có pw thật lúc đặt; dùng pw gần nhất làm tầm máy là NỚI (máy có thể nhặt thêm Nước) → cần người dùng / Claude chính chốt.

## 5. Còn lo / đề xuất cho Claude chính (file cấm, KHÔNG sửa)
1. `_cuu_nguy` (nao_pro.py / nao/viec.py) vẫn coi khoảng `dinh_ke` (nguồn −3) ngang tia thật: 58,183 trong cảnh vẫn dính kiểu này. Đề xuất cũ (SAU LÔ 23 mục 3.3) vẫn đúng.
2. `cham/` bảng món: `pro_mon kieu=dinh` có `don=true` là Space dọn Đinh sót, nên tách khỏi "dùng / trúng / hụt" của Đinh.
3. Dọn chỉ chạy khi thân tình cờ đứng trên ô Đinh sót (không có việc "đi tới dọn"); việc "đi tới" phải sửa nao_pro.py (ngoài phạm vi).
4. `Dinh.bo` (mon/don_no.py) dùng chung với não boss: chỉ thêm ghi `sot`, não boss không đọc.
