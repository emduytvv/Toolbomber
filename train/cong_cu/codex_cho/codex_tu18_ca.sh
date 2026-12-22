#!/bin/bash
# worker: phân tích 1 ca. Dùng: codex_tu18_ca.sh <tên ca>
d=$1
R=$HOME/BomberTool/train/du_lieu/phan_tich_tu18
BC=/private/tmp/claude-501/s/044821898903/scratchpad/codex_tu18
[ -s "$R/$d/phan_tich.md" ] && exit 0
DOC=$(cat $BC/doc.txt); LUAT=$(cat $BC/luat.txt)
if [[ "$d" == *_dau ]]; then
VIEC="Việc: xem 4 s ĐẦU TRẬN của lô tu18 để biết HIỆU ỨNG XUẤT PHÁT trông thế nào và có bị bộ chấm nhầm thành 'trúng' không. Thư mục hiện tại: $R/$d. $DOC
Bối cảnh: bộ chấm báo trúng lúc 0,0 s (BLUEE trận 100700, loại 'khiên vòng răng cưa') và 2,5 s (BLUEE trận 100824), HLM36 không có mốc đầu trận; nghi do hiệu ứng lúc vào trận (vòng sáng / khiên khởi đầu / pet hiện ra) chứ không có nước chạm thân. Đây là ca ĐẦU TRẬN, không có bóng nào gây trúng.
Trả lời trong phan_tich.md đúng 3 mục: (a) trong 4 s đầu có hiệu ứng gì quanh thân (vòng răng cưa? màu? bán kính? kéo dài tới giây nào? có khác khiên thật lúc bị nước chạm không); có nước / bọt chạm thân không (CÓ / KHÔNG, bằng chứng khung ảnh nào); (b) nếu bộ chấm báo trúng ở 0-4 s thì là báo nhầm hay thật; (c) đặc điểm ảnh đơn giản để phân biệt hiệu ứng xuất phát với khiên cứu thật (thời điểm, hình dạng, có bọt nước hay không). 1 dòng độ chắc."
else
VIEC="Việc: phân tích 1 MỐC TRÚNG do bộ chấm báo (có thể báo NHẦM) ở lô tu18. Thư mục hiện tại: $R/$d. $DOC
Bối cảnh lô tu18: game vừa lên bản 3.0.0; máy trong phòng là CỰC KHÓ (mức cao nhất, trước đây Siêu khó); HLM36 chơi map Thuyền chiến 15 (tc15) bằng Siêu Thiên Sứ; BLUEE chơi map Xứ Kẹo 6 (xk6, map MỚI, chưa có số liệu) bằng Siêu Lucy; 2 bóng, sức nước 2. Bộ chấm đang SAI ở mốc này (HLM36 trận 100701 thật là HÒA 191 s, 0 trúng mà chấm gục 24,8 s; BLUEE hay báo trúng 0,0 s / 2,5 s nghi nhầm hiệu ứng xuất phát; 'khiên vòng răng cưa' và 'pet bột ngắn + cầu vàng' hay là báo nhầm), nên mốc trong ca.md CÓ THỂ KHÔNG PHẢI TRÚNG THẬT.
Trong thư mục: ca.md (mốc cần xác nhận, đọc đầu tiên), ~12 ảnh (tên = giây trong trận, vd 0049.27.jpg, từ 6 s trước tới 1 s sau mốc), quyet_dinh.txt (8 s trước mốc: dòng JSON mỗi khung não: t, toi = vị trí thật (cột, hàng, số lẻ), than = ô thân chiếm, bong = ô bóng đã nhận, dh = ô nguy hiểm, te = giây còn lại tới nổ ở chỗ đứng (null = an toàn), duong, viec, bb = nhốt, goc = cửa an toàn; dòng 'giây tên {json}' và '#' là sự kiện / nhật ký như dat_bong, khong_dat, ne, khiên, pet), lenh.jsonl (phím gửi thật nếu có).
XEM từng ảnh theo thứ tự thời gian + đọc quyet_dinh. Phân biệt bóng của mình (dat_bong trong quyet_dinh) với bóng máy / bóng nick kia.
Trả lời trong phan_tich.md, đúng 5 mục:
(0) MỐC NÀY CÓ PHẢI TRÚNG THẬT KHÔNG: kết luận 1 trong THAT / NHAM / KHONG_RO + bằng chứng cụ thể từ ảnh (giây nào): có nước (tia nước / bọt) chạm thân không; khiên XANH LÁ (khiên tự động) tụt từ x2 xuống x1 hay x0 không (nhìn thanh vật phẩm / số nhỏ cạnh ô khiên nếu thấy); pet cứu (pet bay ra đỡ) không; Kim bị dùng / mất không. Nếu NHAM: nhầm với cái gì (hiệu ứng xuất phát, vòng khiên răng cưa vốn có quanh thân, pet đứng cạnh, bóng điều khiển / vật vòm xanh, rung vị trí, món rơi...). Ghi giây xác nhận (lúc nước chạm thân, nếu thật).
Nếu (0) là THAT hoặc KHONG_RO nghiêng về thật, trả lời tiếp (a)-(d); nếu NHAM thì ghi 'bỏ qua (a)-(d)' và nêu thêm 1 dòng đặc điểm ảnh để bộ chấm phân biệt.
(a) THÂN VÀO VÙNG NGUY BẰNG CÁCH NÀO, giây nào: bước vào lúc ô còn an toàn rồi bị chặn (bóng mới đặt bịt đường: của ai, giây nào) / bóng rơi lên chỗ đang đứng / đứng sẵn trong hốc / vào ô nguy do lệnh / bóng máy chặn đầu ra / bóng mình tự nhốt / khác. Ghi mốc giây: 'đặt bóng X lúc ..., mình vào hốc lúc ..., bóng bịt lúc ..., trúng lúc ...'.
(b) Lúc đó còn LỐI THOÁT không (nếu còn: đường nào, tới giây nào còn); não có THẤY bóng đó không (nhận diện đúng / muộn bao lâu / sai / bị che; xem trường bong và dh so với ảnh); kế hoạch né (duong) có đích đúng không. Với map xk6 (mới): có đặc điểm bàn / vật cản nào của map làm khó không.
(c) Người chơi giỏi làm gì khác: cụ thể giây nào, đi ô nào, SỚM hơn bao nhiêu giây; luật đơn giản nào (hợp luật 38: né = không bước vào ô nguy) đủ để tránh ca này.
(d) 1-3 NHÃN lỗi ngắn (vd: vao_hoc_roi_bi_bit, bong_may_dat_lenh_chan_dau_ra, bong_minh_tu_nhot, nhan_dien_bong_muon, den_ngo_cut, ne_muon, chon_dich_sai, khong_loi_thoat_tu_dau, may_cuc_kho_ep_goc) + 1 dòng độ chắc (cao / vừa / thấp)."
fi
codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C "$R/$d" --skip-git-repo-check -o "$BC/ca_$d.txt" \
"$VIEC
Ghi kết quả vào DUY NHẤT file phan_tich.md trong thư mục này. $LUAT" > "$BC/log_ca_$d.txt" 2>&1
