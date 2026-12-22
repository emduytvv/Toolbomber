#!/bin/bash
# Codex phân tích lô tu18 (17/12 10:07-10:10): mỗi ca 1 lệnh (song song 10), rồi 1 lệnh tổng hợp. Chạy lại được: ca đã có phan_tich.md thì bỏ qua.
R=$HOME/BomberTool/train/du_lieu/phan_tich_tu18
BC=/private/tmp/claude-501/s/044821898903/scratchpad/codex_tu18
SC=/private/tmp/claude-501/s/044821898903/scratchpad
TH=$HOME/BomberTool/train/tai_lieu/phan_tich/20261217_tu18_tong_hop.md
DOC=$(cat $BC/doc.txt); LUAT=$(cat $BC/luat.txt)
ls $R | grep -v danh_sach | xargs -P 10 -n 1 $SC/codex_tu18_ca.sh
echo "CA XONG $(date +%H:%M) co phan_tich: $(ls $R/*/phan_tich.md 2>/dev/null | wc -l)"
[ -s "$TH" ] && { echo "tong hop da co"; exit 0; }
codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C "$HOME/BomberTool" --skip-git-repo-check -o "$BC/tong_hop.txt" \
"Việc: TỔNG HỢP phân tích $(ls $R | grep -v danh_sach | wc -l) ca (mốc trúng do bộ chấm báo + ca đầu trận) của lô tu18 (17/12 10:07-10:10; game 3.0.0, máy CỰC KHÓ; HLM36 map tc15 Siêu Thiên Sứ, 2 trận; BLUEE map xk6 = Xứ Kẹo 6 mới, Siêu Lucy, 2 trận). $DOC
Đọc: mọi file $R/*/phan_tich.md (ghi rõ ca nào thiếu), $R/danh_sach.md, 2 tóm tắt ~/BomberTool/train/tai_lieu/tom_tat/20261217_100701_20261217_101017_hlm36_tc15.md và 20261217_100700_20261217_100824_bluee_xk6.md (+ _bo_lo.md cùng tên). Tên thư mục ca = <trận>_<nick>_<giây x10> (vd _0259 = 25,9 s) hoặc _dau (đầu trận). Có thể xem lại ảnh / quyet_dinh trong thư mục ca khi 2 ca mâu thuẫn. Có thể đọc ~/BomberTool/train/nao/*.py để hiểu não, NHƯNG KHÔNG SỬA.
Trả lời trong file tổng hợp, các mục:
1. BẢNG MỐC: thư mục | nick | giây | bộ chấm báo | kết luận THAT / NHAM / KHONG_RO | nhầm với cái gì (nếu NHAM) | nhãn lỗi (nếu thật). Dòng cuối: tổng số thật / nhầm / không rõ theo nick.
2. Điểm THẬT của từng trận sau khi bỏ mốc nhầm: lần trúng thật đầu tiên mỗi trận (giây), sống / hòa. So với điểm bộ chấm báo.
3. NHÓM NGUYÊN NHÂN DÍNH THẬT: mỗi nhóm = tên + số ca + số ca mỗi nick + ví dụ (tên thư mục). Phân biệt bóng máy / bóng mình / bóng nick kia, vào hốc rồi bị bịt, nhận diện muộn / sai, đích sai, máy Cực khó ép góc, khác.
4. SO tc15 (HLM36) với xk6 (BLUEE): số mốc thật mỗi phút, kiểu dính, đặc điểm map xk6 gây khó; nhận xét máy Cực khó so với Siêu khó (nếu ca cho thấy).
5. Báo nhầm của bộ chấm: các kiểu nhầm (hiệu ứng xuất phát, khiên vòng răng cưa, pet bột ngắn + cầu vàng, khác), đặc điểm ảnh phân biệt, đề xuất sửa bộ chấm (chỉ chỉ ra file / hàm, không sửa).
6. ĐỀ XUẤT SỬA NÃO ĐƠN GIẢN, hợp luật 38 (né = không bước vào ô nguy): mỗi đề xuất 1 dòng quy tắc, số ca thật cứu được, rủi ro, file / hàm. Không đặt luật phụ rắc rối; xếp theo lợi / công.
7. Điều CHƯA chắc / dữ liệu thiếu.
8. Tối đa 2 CÂU HỎI cho người dùng, mỗi câu trắc nghiệm 2-4 đáp án (chỉ hỏi khi thật cần quyết về lối chơi).
Ghi kết quả vào DUY NHẤT file $TH. $LUAT" > "$BC/log_tong_hop.txt" 2>&1
echo "XONG $(date +%H:%M)"
