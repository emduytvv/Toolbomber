# Đề bài gói 1: ĐI + NÉ theo tư duy nửa ô (22/12/2026 ~22:25)
Mục tiêu: đưa luật 2, 3, 4, 5, 1 (khe hàng 11 px), 6 của `tai_lieu/thiet_ke/tu_duy_nua_o_di_ne.md` từ script thử vào code não. Bản gốc: cây làm việc (HEAD d54584d, não = 201a5d6).
Đọc trước: CLAUDE.md, CHOT.md mục 4 (các dòng 22/12 từ ~20:40) + mục 5, `tu_duy_nua_o_TONG_HOP.md`, `tu_duy_nua_o_di_ne.md` (mục 4–8, 11), `tai_lieu/thiet_ke/mau_de_bai.md` (luật chung, danh sách CẤM sửa vẫn áp dụng). Script thử: `do_dac/thu_nua_o/di_ne/` (`khep_kin6.py` bản cuối, chế độ `ca7`, `DYS=11`; đọc bản ghi .pkl ở `/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/`).

**Người dùng chốt thêm:** múa chờ GIỮ lắc nhanh như cũ: KHÔNG thêm luật bắt chạy dài mới đổi hướng. Pha farm như cũ. Giữ đường ngắn nhất. Thả bom / nối / món là gói 2: không đụng.

## Việc, theo thứ tự
0. **TRƯỚC KHI CODE: vì sao trúng máy giảm 227 → 189 trong trận giả?** Tách theo luật (từng luật bật / tắt, lô 24 + 21 là nơi giảm rõ) và theo nguồn (ít bom hơn, bom rơi chỗ khác, tới trễ, đứng xa hơn). Tính mức nhiễu: chạy hai bản với xê dịch giờ bắt đầu nhỏ. Kết luận một trong ba: do luật nào / do nhiễu / chưa tách được. Do luật thì sửa trong lúc code. Tối đa ~40 phút.
1. Luật 2 + 3 + 4 CÙNG NHAU: một hàm hỏi tia theo giờ thân có mặt, dùng chung cho chỗ chọn và chỗ bấm. Một công tắc `nua_o.dno.gio_than`.
2. Luật 5: hẹn nối chỉ lái thân khi việc là `noi`. Công tắc `nua_o.dno.hen_khi_noi`.
3. Khe hàng 11 px (hàng dưới phải sạch lúc thân ở đó). Công tắc `nua_o.dno.khe_hang_11`.
4. Luật 6: chọn trong các đường cùng số bước, đường có khe (3 hình đã duyệt: `tai_lieu/chon_duong_nua_o_3_vi_du.png`). Công tắc `nua_o.dno.duong_co_khe`.
Tắt cả bốn = y hệt bản gốc (chứng minh bằng mã băm chuỗi phím trên 2 bản ghi). Mặc định bật cái nào đạt.
Code cũ bị thay: để nguyên sau công tắc; liệt kê phần xoá được khi lô thật đạt. Mỗi luật ghi đủ sự kiện để đo được nó trong trận thật.

Được sửa: `nao_pro/nao_pro.py`, `nao_pro/duong_nc.py`, khối `nua_o` trong `nao_pro/thong_so_pro.json`, và chỉ THÊM ca mới vào `nao_pro/kiem_pro.py`. Không đụng `mon_danh.py`, khối `mon` (agent khác đang sửa trong worktree), `nao_pro/an_toan.py`, `kiem_ha_tang.py`, `phong_khoa.py` (có sửa dở của việc khác).
6 ca bàn tay cũ viết theo luật cửa sổ giây: được viết lại theo giờ, nhưng mỗi ca phải ghi ca cũ đòi gì, vì sao luật mới vẫn an toàn (tính bằng thước 316), để Claude chính duyệt. Không nới ca nào khác.

## Số nền (não 201a5d6)
Trận thật lô 24: nửa ô 28,6 %, gốc nối 15,1 %, vòng 2 quả 10, quả cuối ≤ 0,35 s 35 %, dính 0, hết đường 3. Trận giả 285 cảnh: nửa ô ~30 %, dính 0, hết đường 2, hẹn bấm được quả 1 27 %, vòng đủ 2 quả 69, trúng máy 227, p99 7,4–8,6 ms.

## Tự kiểm (số thật, ghi lệnh)
- Bàn tay `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` (303 ca). Bản gốc chạy trước để lấy nền trên máy này.
- Trận giả 285 cảnh bằng CODE THẬT (không vá bộ nhớ), bảng như mục 5 của bản tư duy, từng công tắc + đủ bộ.
- 060749 giây 150–154 trễ phím 1–3 nhịp; 060434; 3 ca hết đường lô 24. Không được thêm dính so bản gốc.
- Nhịp p99. `cham/kiem_nhanh.sh` do Claude chính chạy, bạn KHÔNG chạy.
Mỗi lệnh chạy song song tối đa 6 luồng, chia nhỏ để ~1–2 phút một lượt.

## Kết thúc
KHÔNG commit, không mở game, không gửi phím, không chạy codex, không sinh agent con. Bàn giao: `tai_lieu/ban_giao/nua_o_goi1_ban_giao.md` (diff theo file : hàm; bảng số; ca viết lại; điều còn lo; việc dở). Ngân sách ~2,5 giờ; hết giờ thì dừng ở bước đã sạch, công tắc chưa đạt để TẮT.
Thư mục tạm: `/private/tmp/claude-501/s/072625228524/scratchpad/goi1/`.
