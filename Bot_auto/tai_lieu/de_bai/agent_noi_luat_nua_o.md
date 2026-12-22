Mục tiêu: NỚI LUẬT đi nửa ô để não đi trên đường nửa ô gần như cả trận (người dùng muốn > 90 % thời gian ngoài pha farm), theo 4 điều người dùng chốt sau lô 21.   Bản gốc: commit 69a8198 (HEAD 275d90b cùng mã não).
Đọc trước: CHOT.md mục 4 (đọc kỹ khối "NỚI LUẬT NỬA Ô sau lô 21" và "CÁCH ĐI NỬA Ô ĐƠN GIẢN"); NOI_TIEP.md mục 1 (dòng LÔ 21); tai_lieu/ban_giao/buoc2_diem_nua_o_ban_giao.md; tai_lieu/ban_giao/buoc2_tru_nua_o_ban_giao.md; báo cáo tai_lieu/phan_tich/20261222_diem_nua_o_soi4.md (soi kiểm mới nhất) và 20261222_diem_nua_o_sua3.md.
Code chính: nao_pro/nao_pro.py `_huong_diem`, `_diem_chot_huong`, `_diem_gio_tha`, các hàm chỗ trú; nao_pro/duong_nc.py `DNO`, `lan_doc_diem`, `lan_ngang_diem`, `diem_dung`, `_vet_lan`, `them_px`, `truot_vao_tia`; thước dính nao_pro/nua_o.py (chỉ đọc).

4 ĐIỀU NGƯỜI DÙNG CHỐT (22/12 ~09:15):
1. Luật px: BỎ HẲN giới hạn cho MỌI việc ngoài pha farm (hiện chỉ "cho", "nhat" được tra_luon; "mua" và việc khác bị dnc.tra = 2 px; quãng < 3 ô cũng bị ép 2 px ở nao_pro.py ~1318). Chỗ sạch là luôn nhắm điểm nửa ô, chịu đi lệch thêm. Đường theo ô / đích / cửa giữ nguyên.
   Lô 21: di_vong ~285 lần / trận, ~85 % ở pha đánh, việc "mua" ~140, "cho" ~85, "nhat" ~30.
2. Tới ô nối (co_vong): nửa ô là ƯU TIÊN, không bắt buộc. Nguyên văn: "đi nửa chỉ là nên thôi, còn ví dụ đi vào đường bình thường tiện hơn thì vẫn được phép đi, nhưng vẫn khuyên là đi nửa ô để lợi".
   → Bật co_vong, nhưng nếu nhắm nửa ô làm trễ giờ tới ô nối / ô thả (so với đi giữa ô) hoặc làm cửa đặt bác thì đi giữa ô như cũ. Lần bật trước (cd53e51) vòng nối xong tụt 12 → 7 và gây dính cảnh 232433 (đã sửa bằng tre_re ở 78aba09): đọc kỹ sua2 / soi3 trước khi làm. Nối bom phải bình thường (luật người dùng xếp trên tỉ lệ nửa ô).
3. Chỉ CỘT MÌNH (một cột) sắp có tia khi đang ở đường nửa ô: ĐỨNG YÊN giữ chỗ cho tia qua, không về tâm. Nguyên văn: "nổ mình có ăn dame đâu, vẫn coi là an toàn mà cứ đứng thôi". Hai cột cùng tia (hai_tia) vẫn là dính, giữ nguyên.
   Số: thân 32×15 từ y+4; dính khi tổng ≥ 316 px² trên các ô có tia. Lệch ngang dx: phần thân trên cột mình = (36 − dx) × 15 → dx 17: 285; dx 14: 330 (dính); dx 19: 255; dx 20: 240 (cột bên cũng 240). Trôi phím p95 ~9 px (dnc.tre_p95 28,5 ms ở tốc 10).
   → Khi chỉ một cột có tia: chọn điểm đứng xa tia hơn (dx gần 19–20 về phía cột KHÔNG có tia) và nhả / đảo phím sớm để chỗ dừng sau trôi vẫn có biên với 316. Đường hàng tương tự (lệch xuống). Thước an toàn hiện tại (nua_o dt_an_toan 256 tại chỗ, 316 khi xê dịch) có thể đang bác ca này (lich_no ~100 / trận): xét lại cho ca "đứng yên, một cột", nhưng KHÔNG hạ chuẩn dính 316 và vẫn tính trôi / phanh / bom mới bịt (soi3 #1).
4. Pha farm (> 14 thùng): giữ như cũ (chỉ nửa ô khi không tốn), để farm không chậm.
GIỮ NGUYÊN (vật lý): het_lan (lệch 17 px thân lấn 13 px sang cột bên: cột bên có vật cản / bom là va), hai cột cùng tia, việc cần đứng giữa (đẩy, khoan, chạm, Đinh ≤ 12 px, kíp ≤ 15 px, ném), nhặt món (lay_mon).

Được sửa: nao_pro/nao_pro.py (chỉ _huong_diem, _diem_chot_huong, _diem_gio_tha, hàm chỗ trú, và hàm phụ mới của chúng), nao_pro/duong_nc.py (DNO, lan_doc_diem, lan_ngang_diem, diem_dung, _vet_lan, them_px, truot_vao_tia, hàm phụ mới), nao_pro/thong_so_pro.json khối nua_o (dno + dnc), nao_pro/kiem_pro.py (chỉ THÊM ca trong kiem_diem_nua_o / kiem_tru_nua_o / hàm kiểm mới cho việc này).
  Mỗi điều 1–3 có CÔNG TẮC riêng trong nua_o.dno (người dùng thích bật / tắt đơn giản), mặc định BẬT. Tắt cả ba = y hệt 69a8198 (so mã băm như các vòng trước: trận 012959, hạt 20261222, đồng hồ 100). Tắt diem_nua_o vẫn trùng 94bdb85 (SHA-256 7803fbdc1cfb2a72…).
  Lệnh nạp module của nao/ (duong, cua, viec...) PHẢI ở ĐẦU file, không trong hàm (lô 21 trận 1 chết vì vậy; truoc_tran.py nay soát).
  Ngoài danh sách = KHÔNG đụng; buộc phải đụng (vd vong_noi.py, cua_pro.py cho giờ tới ô nối) thì DỪNG và báo Claude chính, không tự sửa.
CẤM sửa (thước chấm, Claude chính giữ): Bot_auto/cham/ (cả quy_tac.json, kiem_nhanh.sh), nao_pro/dat_lo.py, nao_pro/dem_*.py, nao_pro/mo_tran.py,
  nao_pro/do/, nao_pro/an_toan.py, truoc_tran.py, danh_lo.py, phong_lo.py, phong_khoa.py, choi_lo.py, vong_pro.py, vong_noi.py, cua_pro.py, mon_danh.py, nua_o.py, bộ kiểm có sẵn (ca cũ trong kiem_pro: không sửa / xoá), san_boss/, nao_boss_moi/, nao/, mon/, CLAUDE.md, CHOT.md, TIEN_DO.md, NOI_TIEP.md, do_dac/ban_ghi/ (bản ghi git theo dõi: không sửa / xoá).

SỐ NỀN = lô 21 (não 69a8198, 3 trận sạch 20261222_085249 / 085603 / 085916) so lô 20 (012645 012959 013149): xem dòng LÔ 21 trong NOI_TIEP.md mục 1 (bảng chung + từng món).
ĐO TỪNG DÒNG:
  - thời gian trên đường nửa ô | cham/do_buoc2.py dòng 1 + giây pro_duong_vao→roi não tự ghi | 12,4 % ; não ghi 8,7 / 12,1 / ~? s mỗi trận
  - lý do không đi (pro_duong_khong vi) | đếm mỗi trận | di_vong ~285, het_lan ~170, lich_no + hai_tia ~200, co_vong ~110
  - nối bom không tụt | bang_diem [NỐI BOM] gốc nối, quả cuối ≤ 0,35 s, vòng 2 quả | 26,8 %, 53 %, 30
  - dính / hết đường | 0 / 0
  Code mới phải ghi sự kiện đủ để đo: lý do mới (vd "dung_mot_cot" khi đứng cho tia một cột qua; "noi_giua" khi bỏ nửa ô vì giờ nối) qua _dnc_ghi / pro_duong_*.
Số phải đạt: KHÔNG có ngưỡng tuyệt đối. Bản mới so lô 21 trên cùng thước, trận thật (Claude chính đánh + chấm).
  Agent TỰ KIỂM được: bàn tay `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` đạt hết (đang 269/269) + ca mới cho từng điều 1–3 (phải SAI trên 69a8198);
  PHÁT LẠI 3 trận lô 21 (quỹ đạo cố định) đếm lý do pro_duong_khong trước / sau từng công tắc (ước lượng, chưa thẩm định); cảnh 232433 từ 92,0 và 060749 từ 62,0 / 152,0 (`cd nao_pro/do && PY canh.py ...` hoặc như sua3) dính 0, hết đường 0; diễn tập hạt 1004 và 1018 sạch.
  Trận giả thu_dno.py (máy đứng yên, KHÔNG đặt bom) đã cho số sai xa trận thật (26–43 % so 5–7 %): chỉ dùng để thấy chiều hướng, không dùng làm số đạt.
  Agent KHÔNG tự chấm: bàn cảnh đủ / diễn tập đủ (cham/kiem_nhanh.sh, Claude chính chạy), trận thật, Codex soi.

Kiểm dài: KHÔNG tự chạy kiem_nhanh. KHÔNG ngồi chờ bằng sleep / vòng lặp. Lệnh nặng qua do_dac/nang.sh, mỗi lệnh chạy xong là thoát.
Ngân sách: ~90 phút, tối đa 2 giờ. Hết giờ: DỪNG, bàn giao chỗ dở theo thứ tự ưu tiên (1 → 3 → 2), không cố chạy tiếp.
Cách sửa file: dùng công cụ sửa file (Edit / Write). KHÔNG sửa code bằng heredoc `python -` hay `cat >`.
Thư mục tạm: /private/tmp/claude-501/s/457364351353/scratchpad/agent_noi/ (tự tạo). Chạy script tạm bằng `python -I`, có `if __name__ == "__main__":`, không đặt tên trùng module dự án.
Không chạy / mở game, không gửi phím / chuột, không commit git, không tạo .bak, không in mật khẩu. PY = ~/SacNuocAutoClick/.venv/bin/python.

Bàn giao: tai_lieu/ban_giao/buoc2_noi_luat_nua_o_ban_giao.md (viết sớm, bổ sung dần): diff theo file : hàm; công tắc mới + mặc định; số tự kiểm (số thật + lệnh); mọi thay đổi NGOÀI đề; điều còn lo; việc dở.
Báo lại (ngắn) cho Claude chính, tiếng Việt có dấu.

## BỔ SUNG SAU BÀN VỚI NGƯỜI DÙNG (22/12 ~10:35) — ĐIỀU 1 ĐỔI CÁCH LÀM
Agent bị Claude chính dừng giữa chừng để bàn. Phần dở đã cất ở tai_lieu/ban_giao/noi_luat_nua_o_do_dang.patch (cây làm việc đã trả về HEAD; dùng lại phần nào hợp thì áp lại bằng Edit).
Người dùng (nguyên văn): "chỉ đơn giản là về thuật toán tìm đường chứ vốn dĩ nó cũng không tốn hơn move giữa ô gì cả hoặc ít". Đã chọn (A):
- CHỌN LÀN THEO CẢ ĐƯỜNG, không từng quãng bắt đầu từ tâm ô:
  - Đứng / chờ sẵn trên làn nửa ô (không về tâm giữa hai việc), nên chạy thẳng không phải dịch ngang (0 px).
  - Từ hàng rẽ vào cột: dừng phần đi ngang ở x của làn phía mình tới (không đi tới tâm cột): bớt 17 px. Tương tự từ cột rẽ vào hàng với đường hàng (lệch xuống).
  - Chọn bên trái / phải của cột theo cả lối vào và lối ra (rẽ kế tiếp), để tổng px ngang ≤ đường giữa ô.
  - Phép tính px (them_px / tra) đổi sang tính trên CẢ ĐƯỜNG (đến hết các quãng đã biết của `duong`), so với đi giữa ô cả đường.
- Còn tốn thêm (không tránh được) thì vẫn đi nửa ô (điều 1 cũ: bỏ giới hạn), nhưng ưu tiên phương án không tốn. Ghi sự kiện để đo: số px thêm thực tế mỗi chuyến (đặc biệt việc "mua").
- Điều 2, 3, 4 giữ nguyên như trên. Hình minh hoạ: tai_lieu/luat_2px_nua_o.pdf (slide 3) và CHOT.md mục 4 khối "Bàn tiếp về luật 2 px".

## SỬA ĐIỀU 3 (người dùng ~10:45, nguyên văn): "không phải đứng yên và vẫn coi là an toàn và được move ở đường đó"
- Chỉ một cột (cột mình) có tia khi thân đang ở đường nửa ô về phía cột KHÔNG có tia: coi là AN TOÀN, được đứng hoặc ĐI DỌC tiếp trên đường đó (đi dọc thì lệch ngang không đổi, phần thân trên cột có tia không đổi), không bắt về tâm, không bắt đứng yên.
- Cấm: dịch ngang / đổi làn / căn về tâm về phía cột có tia trong lúc tia cháy; quãng trôi khi đổi phím dọc ↔ ngang vẫn phải tính (dnc.tre_p95), chuẩn dính 316 không hạ. Nên chọn lệch ngang có biên (gần 19–20 px về phía cột sạch) khi biết trước cột mình sắp có tia.
- Đường hàng tương tự (chỉ một hàng có tia, đi ngang dọc theo đường hàng).
