# Đinh không bật khiên đứng chịu tia · 22/12/2026 · agent Opus (worktree)

Đề: `tai_lieu/de_bai/agent_dinh_khong_khien.md`; luật: CHOT.md mục 8 (~22:20). Gốc d54584d, code e136610, nhánh `worktree-agent-a099c8f3639f616ab`.
Script đo (tạm, CHƯA THẨM ĐỊNH): `/private/tmp/claude-501/s/072625228524/scratchpad/dkk/` (`nen_dinh.py` số nền, `do_luot2.py` + `gop2.py` dịp lướt, `luc_khien.py`, `tho.py`, `dt.py` + `gopdt.py` diễn tập).

## 1. Số nền: lô 21–24, 12 trận (kết quả từng cú lấy từ `cham/bang_diem.py`)
| Kiểu | Cú | Trúng (đều nhốt) | Gặp khiên | Hụt | Chưa rõ | Khiên tốn |
|---|---|---|---|---|---|---|
| Lướt | 13 | 10 | 0 | 2 | 1 (125856, Đinh nằm sàn) | 0 |
| Bật khiên riêng | 23 | 21 | 1 | 1 | 0 | 23 |
| Khiên có sẵn | 0 | | | | | |
| Tổng | 36 (3 / trận) | 31 | 1 | 3 | 1 | 23 |

- Cả 12 trận bấm 29 khiên: 23 cho Đinh, 1 cho đòn Đinh mở rồi bỏ (122709), 5 băng tia / cứu. Tức ~2 khiên / trận mất vì Đinh.
- Kiểu khiên trúng 21 / 23, lướt 10 / 13. Bỏ kiểu khiên là bỏ kiểu trúng cao hơn: đây là cái giá của luật mới.
- Đòn lướt mở 33 lần, 12 lần xong; 20 lần bỏ trước khi tốn Đinh hoặc Đinh không hiện, 1 lần `qua_lau` để sót Đinh.

## 2. Sửa
| File | Làm gì |
|---|---|
| `nao_pro/mon_danh.py : KhiNao.du_khien` | Công tắc bật thì luôn trả False. Hàm này chỉ có 2 chỗ hỏi, đều là "bật khiên cho Đinh": `MonDanh._mo` và `lap_don._p_nhe` (không phải sửa `lap_don.py`). |
| `nao_pro/thong_so_pro.json` khối `mon` | `dinh_khong_khien: true` + ghi chú. `false` = như cũ. |
| `nao_pro/kiem_pro.py` | Thêm `kiem_dinh_khong_khien` (6 ca K1–K6). |

Khiên đang bật sẵn (còn > khien_can + 0,4 = 1,85 s) vẫn mở đòn Đinh, không bấm thêm. Não săn boss không đụng.
- **Kẹt việc `dinh`?** Không: `buoc` chỉ được đặt khi mở đòn; không mở thì không có ứng viên `dinh` (K1).
- **Món khác được chọn thay?** Có (K5, K6). Nhưng xem "còn lo" 2.
- **Đinh sót sàn?** Diễn tập 0 (28 Đinh bấm, 28 đòn xong). Trận thật xem "còn lo" 1.

## 3. Kiểm
- **Bàn tay**: gốc 303 ĐẠT, 0 SAI → sau sửa 309 ĐẠT, 0 SAI.
- **Tắt = bản gốc**: diễn tập hạt 1004, gốc và tắt giống nhau 1047 / 1048 dòng; dòng còn lại chỉ khác thứ tự in của một từ điển.
- **Diễn tập 10 cặp hạt × 60 s** (1004–1010, 1012, 1018, 1021):
  | | Tắt | Bật |
  |---|---|---|
  | Dính / hết đường / văng | 0 / 0 / 0 | 0 / 0 / 0 |
  | Đinh dùng (lướt + khiên) | 30 (17 + 13) | 28 (28 + 0) |
  | Khiên bấm | 12 | 0 |
  | Đòn lướt mở / xong | 28 / 17 | 71 / 28 |
  | Bóng điều khiển · Phi tiêu | 24 · 3 | 25 · 0 |

  Bàn diễn tập không cho biết trúng / hụt (máy đi lang thang).

## 4. Còn bao nhiêu cú Đinh mỗi trận (ƯỚC)
- **Sàn: 1,1 cú / trận** (chỉ giữ 13 cú lướt đã có).
- **Trần: ~2,7 cú / trận**, cú thứ 3 lùi từ ~giây 47 về ~giây 60–135 (đa số 70–100). Cách ước: phát lại 12 trận, giả sử Đinh không hết, đếm lần mở lướt cách nhau ≥ 3 s (221 lần, 2–29 / trận), nhân tỉ lệ xong thật 12 / 33, tối đa 3 cú.
  Yếu: đường đi cố định theo trận cũ, cú sau có thể gặp máy đã đổi trạng thái. Chỉ lô thật mới trả lời được.
- Trước giây 60 chỉ có 2–7 lần mở / trận, nên đầu trận sẽ ít Đinh hơn rõ.

## 5. Vì sao lướt bị từ chối
**23 cú bật khiên, nhìn ngay trước lúc bấm** (một cú có thể có 2 lý do, mỗi bên một): bom ở ô bên / ô dưới 10; tia đang cháy ở đó 8; tường / thùng 6; cửa `het_duong_lui` 5; 3 cú thật ra có lối lướt; 2 cú không có nhịp để xem.
**Cả trận (165 dịp không có lối)**: bom, rồi tia, hàng cuối (hàng 12 không có ô dưới), tường / thùng.
Gốc chung: bài lướt chỉ có MỘT hình (chạy ngang 1 ô rồi rẽ xuống), cần 3 ô trống cùng lúc: ô bên, ô dưới ô bên, ô dưới mình.

### Đề xuất thêm dịp lướt (CHƯA làm, đều ngoài file được sửa hoặc phải người dùng duyệt)
1. **`nhip_tho` (7 / 20 đòn bỏ dở): đợi thay vì bỏ.** `mon/don_no.py : _nhip_luot` bỏ hẳn đòn nếu nhịp vừa rồi thô (> ~22 ms). Bản ghi: nhịp xen kẽ ~5 và ~20–26 ms, nên đợi 1–2 nhịp là thường đạt lại. Giữ nguyên điều kiện bấm, không nới an toàn. File dùng chung với não boss.
2. **Khoá món khác 0,6 s sau đòn lướt bỏ dở** (`nao_pro.py : _nhip_luot` đặt `t_danh`): nếu chưa bấm Đinh thì chỉ nên khoá Đinh.
3. **Tia đang cháy ở ô bên**: `xet_luot` đòi hết tia NGAY BÂY GIỜ dù thân 0,15–0,25 s sau mới tới. Xét theo giờ thân tới sẽ có thêm dịp, nhưng là NỚI: phải người dùng duyệt.
4. **Thêm hình lướt** cho hàng cuối và khi ô dưới bị chặn: phải đo hộp trúng trước.

## 6. Còn lo
1. **Đinh sót.** Lướt là kiểu duy nhất từng để sót Đinh (1 / 14 lần bấm); kiểu khiên 0 / 23. Lướt nhiều hơn thì dịp sót nhiều hơn. Một Đinh nằm sàn còn chặn mọi đòn lướt mới (`not cua.dinh`): 125856 chỉ còn 2 lần mở cả trận. Các sửa `dinh_doi_huong`, `dinh_loi_chac`, `dinh_don` chưa đánh trận thật.
2. **Đòn lướt mở nhiều hơn 2,5 lần làm món khác phải chờ**: diễn tập 600 s, tổng giờ lướt + khoá 16 s → 45 s. Phi tiêu 3 → 0; số lần P đạt cũng chỉ 4 → 1, mẫu quá nhỏ để kết luận. Lô tới xem riêng Phi tiêu, Bóng điều khiển.
3. **Nhốt có thể giảm, nhất là đầu trận** (21 / 31 cú trúng cũ là kiểu khiên).
4. Khiên dư ~2 / trận: não chỉ dùng cho băng tia đi chạm và cứu nguy; chưa có luật mới dùng chúng.

**Lô tới đếm**: khiên bấm cho Đinh phải = 0 (`pro_bam` khiên không kèm `pro_khien_lao` / `pro_khien_cuu`); `pro_dinh_dat luot=false` chỉ được có khi khiên bật sẵn; `pro_luot_xong kq`; Đinh nằm sàn > 2 s; bảng từng món.

## LƯỢT 2 · đề xuất 1 + 2 (22/12 đêm)
Đề xuất 3 (xét tia ô bên theo giờ) KHÔNG làm: nới luật an toàn, chờ người dùng.

| Commit | Công tắc (mặc định bật) | File : chỗ | Làm gì |
|---|---|---|---|
| `1553a60` | `mon.luot_doi_nhip`, hạn `luot_doi_nhip_han` [2 nhịp; 0,06 s] | `mon/don_no.py : _nhip_luot` (tham số `Dinh.doi_nhip`, mặc định None = như cũ, não boss không đổi); `mon_danh.py : xoa` | Đúng chỗ rồi mà nhịp vừa rồi thô: đợi trong hạn thay vì bỏ. Điều kiện nhịp giữ nguyên; cửa đường + canh địch vẫn hỏi lại mỗi nhịp; chưa bấm gì trong lúc đợi. |
| `8923fd7` | `mon.luot_khoa_rieng` | `nao_pro.py : _nhip_luot` (1 dòng thành 3); `mon_danh.py : con`, `xoa` | Bỏ dở khi CHƯA bấm Đinh: chỉ khoá Đinh 0,6 s. Đã bấm Đinh rồi mới bỏ: khoá mọi món như cũ. |

**Vì sao hạn 2 nhịp**: 7 đòn `nhip_tho` của lô 21–24, đếm trên bản ghi: 5 đòn chỉ cần đợi 1 nhịp, 1 đòn 2 nhịp, 1 đòn 4 nhịp.

**Kiểm**
- Bàn tay 317 ĐẠT, 0 SAI (thêm L1–L4, R1–R4). `mon/kiem_mon.py`, `mon/kiem_kim.py`: TẤT CẢ ĐÚNG. `kiem_luot.py`: 10 ĐẠT, 0 SAI. Không chạy bộ kiểm của não boss (`nao_boss_moi/kiem_boss.py`); L4 kiểm mặc định vẫn bỏ ngay.
- Bàn vật lý nhịp lắc 5–24 ms, 900 ca (L1): nổ đúng 234 → 300, dính 0, hao Đinh 0.
- Tắt cả hai = bản `e136610`: diễn tập hạt 1004 + 1012 trùng, chỉ khác thứ tự in một từ điển.
- Diễn tập 10 cặp hạt cũ × 60 s. "Nhịp đều" = bàn cũ (8,3 ms, không bao giờ có nhịp thô nên không thử được đề xuất 1); "nhịp thật" = cho bàn chạy theo khoảng cách nhịp của trận 122046 (tự viết, CHƯA THẨM ĐỊNH):

| | Nhịp đều: gốc (khiên) | đều: lượt 1 | đều: lượt 2 | Nhịp thật: lượt 1 | thật: lượt 2 |
|---|---|---|---|---|---|
| Đinh bấm / nổ xong | 30 / 30 | 28 / 28 | 28 / 28 | 24 / 24 | 25 / 25 |
| Đinh sót sàn | 0 | 0 | 0 | 0 | 0 |
| Dính / hết đường | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 1 | 0 / 0 |
| Đòn lướt mở / bỏ vì nhịp thô | 28 / 0 | 71 / 0 | 62 / 0 | 101 / 19 | 70 / 3 |
| **Giờ món khác phải chờ (600 s)** | **16 s** | **45 s** | **17,5 s** | **70 s** | **19,5 s** |
| Bóng điều khiển | 24 | 25 | 22 | 20 | 24 |
| Phi tiêu | 3 | 0 | 2 | 0 | 0 |

**Đọc số**
- Đề xuất 2 đạt: giờ chờ về gần mức cũ (16 s).
- Đề xuất 1 đạt mục đích hẹp (bỏ vì nhịp thô 19 → 3) nhưng số cú Đinh chỉ 24 → 25: phần lớn đòn bỏ dở là `dich_di_mat` (36 / 45), không phải nhịp.
- Bóng, Phi tiêu: chênh 2–4 cú, mẫu nhỏ, không kết luận.
- Hai công tắc đo chung ở diễn tập, chưa tách tác dụng từng cái lên Đinh / Bóng.
- Lần hết đường ở "nhịp thật, lượt 1" (hạt 1018, giây 17): lúc đang mua / nối bom, không có đòn lướt nào quanh đó. Không phải do Đinh; hai công tắc cũng không phải lời sửa cho nó.
