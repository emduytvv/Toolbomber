#!/bin/bash
# Codex phân tích lô tu19 (10:36-10:40) + tu20 (11:10-11:14): mỗi ca 1 lệnh (song song 9), rồi 1 lệnh tổng hợp. Chạy lại được: ca đã có phan_tich.md thì bỏ qua; tổng hợp đã có thì bỏ qua.
R=$HOME/BomberTool/train/du_lieu/phan_tich_tu19_20
BC=/private/tmp/claude-501/s/044821898903/scratchpad/codex_tu19_20
SC=/private/tmp/claude-501/s/044821898903/scratchpad
TH=$HOME/BomberTool/train/tai_lieu/phan_tich/20261217_tu19_20_tong_hop.md
DOC=$(cat $BC/doc.txt); LUAT=$(cat $BC/luat.txt)
ls $R | grep -E '^2026' | xargs -P 9 -n 1 $SC/codex_tu19_20_ca.sh
echo "CA XONG $(date +%H:%M) co phan_tich: $(ls $R/*/phan_tich.md 2>/dev/null | wc -l) / $(ls $R | grep -E '^2026' | wc -l)"
[ -s "$TH" ] && { echo "tong hop da co"; exit 0; }
T=$HOME/BomberTool/train/tai_lieu/tom_tat
codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C "$HOME/BomberTool" --skip-git-repo-check -o "$BC/tong_hop.txt" \
"Việc: TỔNG HỢP phân tích $(ls $R | grep -E '^2026' | wc -l) ca (lần dính CHẮC do bộ chấm luật 45 báo + lúc gục) của lô tu19 (17/12 10:36-10:40) và tu20 (17/12 11:10-11:14); game 3.0.0, máy CỰC KHÓ; HLM36 map tc15 Siêu Thiên Sứ (4 trận), BLUEE map xk6 = Xứ Kẹo 6 Siêu Lucy (4 trận). tu19 = tu18 + DAY_HOC + DIA_THAN_VAO + BONG_GIA; tu20 = tu19 + BAN_HOC_HAT + MU_VIEN + LUU_NUOC=0 (BLUEE tu19 trận 1 không đặt bóng 36 s đầu vì thiếu bản học xk6; tu20 đã sửa). $DOC
Đọc: mọi file $R/*/phan_tich.md (ghi rõ ca nào thiếu), $R/danh_sach.md, 4 tóm tắt $T/20261217_103626_20261217_103845_hlm36_tc15.md, 20261217_103627_20261217_103805_bluee_xk6.md, 20261217_111007_20261217_111214_hlm36_tc15.md, 20261217_111005_20261217_111123_bluee_xk6.md (mục 'Điểm LUẬT 45', 'Trúng theo thời gian', _bo_lo.md cùng tên), và BẢN TỔNG HỢP LÔ TRƯỚC ~/BomberTool/train/tai_lieu/phan_tich/20261217_tu18_tong_hop.md (mục 3 nhóm nguyên nhân, mục 6 năm đề xuất cũ). Tên thư mục ca = <trận>_<nick>_<giây x10> (vd _0259 = 25,9 s). Có thể xem lại ảnh / quyet_dinh trong thư mục ca khi 2 ca mâu thuẫn. Có thể đọc ~/BomberTool/train/nao/*.py để hiểu não, NHƯNG KHÔNG SỬA.
Trả lời trong file tổng hợp, các mục:
1. BẢNG MỐC: thư mục | nick | bản | giây | bộ chấm báo | kết luận THAT / NHAM / KHONG_RO | nhầm với gì (nếu NHAM) | nhãn lỗi (nếu thật). Dòng cuối: tổng thật / nhầm / không rõ theo nick và theo bản (tu19, tu20); tỷ lệ bộ chấm luật 45 báo đúng.
2. NHÓM NGUYÊN NHÂN DÍNH THẬT: mỗi nhóm = tên + số ca + số ca mỗi nick (và mỗi bản) + ví dụ (tên thư mục). Phân biệt bóng máy / bóng mình / bóng nick kia, vào hốc rồi bị bịt, nhận diện muộn / bóng khuất (buồm, trụ), lệnh đưa thân vào tia, đích sai, máy Cực khó ép góc, khác. Gộp nhãn lỗi thành nhóm đếm được.
3. SO tc15 (HLM36) với xk6 (BLUEE): số dính thật mỗi phút, kiểu dính, đặc điểm map gây khó; tu19 vs tu20 (có đỡ hơn không, theo số ca; nhớ 2 trận / nick nhiễu lớn).
4. ĐỀ XUẤT CŨ CỦA tu18 (mục 6 năm đề xuất): mỗi cái còn LẶP ở lô này không (số ca lô này còn dính vì cái đó, ví dụ), tu19 / tu20 đã sửa phần nào (xem snap_tu19 / snap_tu20 trong DANG_LAM.md nếu cần, chỉ đọc).
5. ĐỀ XUẤT MỚI ĐƠN GIẢN, hợp luật 38 (né = không bước vào ô nguy, đi tự do giữa ô an toàn; không thêm luật rắc rối): mỗi đề xuất 1 dòng quy tắc, số ca thật cứu được, rủi ro, file / hàm. Xếp theo lợi / công.
6. Báo nhầm còn lại của bộ chấm luật 45 (kiểu nhầm, đề xuất sửa; chỉ ra file / hàm, không sửa).
7. Điều CHƯA chắc / dữ liệu thiếu.
8. Tối đa 2 CÂU HỎI cho người dùng, mỗi câu trắc nghiệm 2-4 đáp án (chỉ hỏi khi thật cần quyết về lối chơi; không cần thì ghi 'không cần').
Ghi kết quả vào DUY NHẤT file $TH. $LUAT" > "$BC/log_tong_hop.txt" 2>&1
echo "XONG $(date +%H:%M)"
