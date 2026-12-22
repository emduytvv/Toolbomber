# Nới luật nửa ô trước lô 24 · sửa sau soi vòng 2

Mốc nhận việc 5751f1c, phần não trùng 6e999b3. Đối chứng 69a8198 và 94bdb85.

## Đang kiểm
Quét phím gần tia, giữ điểm cứu, hạn tới hộp đặt, cờ nhịp nhẹ và phép đo quãng đường. Chỉ dùng bàn dựng và bản ghi ngoại tuyến.

## Phần agent Opus làm tiếp (22/12/2026 từ 14:05)
Codex hết lượt giữa chừng. Agent Opus làm tiếp theo cùng đề bài (tai_lieu/de_bai/codex_sua_noi_luat_nua_o.txt).
Patch dở của Codex: tai_lieu/ban_giao/codex_sua_noi_luat_do_dang.patch. Phần nào lấy lại ghi ở từng việc.

### Diff theo file : hàm
- nao_pro/duong_nc.py: DNO (thêm 3 khoá: quet_chung, giu_diem_cuu, toc_quet); hàm mới _moc_nha (lấy từ patch Codex), _doan_h; quet_phim (viết lại).
- nao_pro/nao_pro.py: _nhip_tha (#1 quét phím giữ lại, #6 cờ tren_nhe); _cuu_nguy + hàm mới _cuu_diem, _giu_diem_cuu (#7); _diem_chot_huong (#1 quét chung);
  _huong_diem (gọi _tra_vong mới, None -> noi_giua); _tra_vong (#3); _mot_quet (chú thích); _do_chuyen (#3b).
- nao_pro/kiem_pro.py: chỉ THÊM hàm kiem_sua_soi2 (6 ca) + 1 dòng gọi trong --ban-tay. Ca cũ không đổi.
- Không đụng nao/, mon/, cua_pro.py, thước chấm. thong_so_pro.json không đổi (khoá mới có mặc định trong DNO).

### Việc 1 (#1 NẶNG) · quét phím cuối gần tia, mọi làn
- duong_nc.quet_phim viết lại. Phím cũ nhả ở MỌI mốc 0 -> tre_p95 (lấy _moc_nha của Codex: mốc ranh ô, tâm, ngưỡng trượt). Phím mới ăn chậm tối đa tre_p95,
  giữ hết nhịp (max(dt_mau, nhip_dai)), trôi thêm tre_p95. Tốc xa nhất = toc_quet 333,8; tốc gần nhất = tốc não.
- Khác patch Codex: cắt cửa sổ theo giờ bắt đầu / tắt từng đợt tia. Mỗi khúc chỉ xét chỗ thân có thể ở trong khúc đó.
  Lý do: áp chung cho mọi làn thì bao cả cửa sổ sẽ bác cả lúc băng qua ô trước khi tia tới (đường đã tính giờ), dễ đẩy qua lại rồi hết đường.
- Max chồng lấy ở mốc đổi dốc của bao chữ nhật (_moc): đúng max trên cả chữ nhật. Biên mot_e px mọi phía, ngưỡng 316 không hạ.
- NaoPro._diem_chot_huong: mọi hướng não trả (khi bật diem_nua_o) qua quét. Chạm thì thử: đảo lại, đứng, trục kia (ý của Codex, đổi thứ tự: đứng trước trục kia).
  Hướng thay phải qua cả trượt + quét + duyet_di; không có thì giữ hướng cũ. Ghi pro_duong_khong vi=mot_quet.
- NaoPro._nhip_tha: phím giữ lại ở nhịp nhẹ cũng quét; chạm thì tính đủ.
- Công tắc dno.quet_chung (false = như trước: chỉ mot_cot / mot_hang).

### Việc 2 (#7 NẶNG) · cứu nguy giữ điểm
- NaoPro._cuu_nguy (khi danh) gọi _cuu_diem: chép nguyên cách chọn điểm của BoNao._cuu_nguy (nao/viec.py, không sửa nao/) để biết toạ độ điểm.
- _giu_diem_cuu: đã tới điểm (thân THẬT cách điểm <= tốc x du_doan) thì đứng nếu quét sạch, không thì hướng chồng ít nhất.
  Chưa tới mà toi_diem ĐẢO phím đang giữ và chạm tia: đứng / giữ phím cũ / hướng khác nếu sạch; không có thì như cũ. Không tia gần: y hệt cũ.
- Tia lấy từ cua.lich, bỏ dinh_ke (ý của patch Codex). Công tắc dno.giu_diem_cuu (đọc cả khi tắt diem_nua_o).
- Patch Codex nhận "đã tới" bằng đoán tâm / kẽ / ranh; bỏ, vì chép hàm chọn điểm thì có toạ độ thật.

### Việc 3 (#3 VỪA) · vong_mem kịp hộp bấm
- _tra_vong viết lại (ý của Codex, gọn hơn): giờ tới hộp = giờ tới tâm ô nối - (20 - bien_space)/tốc,
  CỘNG 2 x tre_p95 cho mỗi lần đổi trục (rẽ giữa các quãng, phím đang giữ khác trục, vào làn + ra làn = 2). Không kịp noi_du: None -> đi giữa ô, ghi noi_giua.
- Trước: không kịp vẫn cho 2 px (làn tốn 0 px vẫn vào, nhưng rẽ nhiều). Nay không kịp là giữa ô hẳn.
- Bỏ phần dò nút kq.moi_nut / duong_khoa của patch Codex (khó soát). Ô nối không trên đường: cộng số bước của vòng + 1 lần rẽ; không biết số bước: giữa ô.

### Việc 4 (#6 VỪA) · tren_nhe
- Lấy ý patch Codex: cờ chỉ giữ khi mẫu cách nhịp hoãn <= nhip_dai (30 ms), tốc sân và cấp tốc không đổi, |lệch ngang| vẫn trong dnc.dx_giu (15,3-18,6). Không thì bỏ cờ.
- Đặt cờ sau khi dựng sân mới (patch Codex cũng vậy).

### Việc 5 (#3b) · pro_duong_px cùng mốc
- Lấy nguyên patch Codex: giua = đi giữa ô cả đường (mọi quãng) tới MÉP ô đích; di nội suy tới lúc cắt mép.

### Việc 6 (#4, #5) · ca bàn tay (kiem_pro.kiem_sua_soi2, chỉ thêm)
Chấm bằng chồng tia THẬT của cả họ vết (phím cũ nhả mọi mốc, giữ hết nhịp + trôi, 333,8 px/s, mọi ô có tia trong cửa sổ).
1. #1 phím cũ PHẢI ở (307, 255), nhịp 12,5-31 ms.
2. #1 làn thường (tắt mot_cot) và bật, (308,5, 255) đang xuống, 12,5 / 25 / 31 ms.
3. #7 hết đường ô 175, điểm kẽ dưới, tia ô 190 đang cháy: 3 thế (468,3 lên; 466 lên; 468,5 đứng).
4. #3 hạn bấm thật: ô 67 -> 158 và chữ Z, mọi lần đổi phím trôi 28,5 ms, đồng hồ chạy, hẹn 0,9-3 s.
5. #4 ca Làn 98 / 127 chạy 1,1 s nhiều nhịp, trôi 0 / 8,5 / 28,5 ms, chấm chồng tia thật.

### Số tự kiểm (script ở /private/tmp/claude-501/s/457364351353/scratchpad/agent_sua2/)
Lệnh: kiem.sh (bàn tay `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay`; diễn tập `cd nao_pro/do && PY dien_tap_dinh.py H H+1`; mã băm dem_noi.py CHI_BAM; cảnh canh_head.py, canh_l23.py; phát lại có hoãn phat.py TRAN_DAT=-1).
- Bàn tay: 286 ĐẠT / 0 SAI (282 cũ + 4 ca mới của lượt đầu). Sau đó thêm ca #4 và siết ca #3: chạy riêng kiem_sua_soi2 + kiem_noi_luat_nua_o: 6 / 6 + 13 / 13 ĐẠT.
- Ca mới trên 6e999b3 (nl_rev.py, nạp nao_pro.py + duong_nc.py từ git): #1 phím cũ phải SAI (20-29 ms đi xuống, chồng 392,29; chấm giữ tối thiểu 30 ms nên số lớn hơn 343,89 của soi),
  #1 làn thường SAI (372), #7 SAI (đảo xuống, 480), #3 SAI (67 -> 158 hẹn 1,036 tới hộp 1,05; chữ Z hẹn 0,9 tới 1,2). #4 (98 / 127) ĐẠT cả trên 6e999b3 (chỉ thêm điều kiện chấm).
- Bỏ kiểm bên trong (nl_bo.py): quet_phim luôn True -> 3 ca SAI (bắt được). mot_e = 0, noi_du = 0, mot_lan luôn trả đích: CHƯA ca nào bắt (việc dở).
- Diễn tập 1004 1005 / 1012 1013 / 1018 1019: dính 0, hết đường 0, vắng 0 (cả ba).
- Mã băm 012959: tắt diem_nua_o = 7803fbdc1cfb2a72 (KHÔNG đổi). Tắt ca_duong / vong_mem / mot_cot / tren_nhe = a35293cc24cdb61d (ĐỔI);
  tắt thêm dno.quet_chung = a4e275d66e667464 (trùng mốc). Vậy đổi mã chỉ do quét chung #1 (#7, #3, #6, #3b không đổi mã này).
- Cảnh (phim_tre 1-3): 060749 g62 / g152 sạch (g62 pt1 trước dính 65,921 là ca biết trước, nay không dính). 232433 g92: pt2, pt3 sạch;
  pt1 có HẾT ĐƯỜNG 94,94 (mốc 6e999b3: không). Không dính. Tách: tắt quet_chung vẫn có, tắt giu_diem_cuu vẫn có; bản cây làm việc với _tra_vong CŨ: không có -> do #3.
- Cảnh khép kín 125856 quanh 146,15 (g142 / 144 / 145, pt1-3): không dính; hết đường 146,137-146,146 như mốc. g54 pt2 dính 58,183 (cứu nguy) như mốc (6e999b3 cũng dính 58,183), không thêm.
  125542 g112 / g114: sạch.
- Phát lại có hoãn lô 23 (TRAN_DAT=-1): 125542 Space 151 -> 147, hết đường 1 [116,32] như cũ; 125856 Space 127 -> 126, hết đường 3 [58,14 108,14 146,15] như cũ;
  130210 Space 123 -> 121, hết đường 0. (Mốc = agent_l23/t_mac.txt trên 6e999b3.)
- Chạy quá 2 việc nặng: có MỘT lần ngắn 3 việc cùng lúc (2 cảnh tách + phát lại 130210 còn chạy). Ghi lại cho đúng.
- Phát lại có hoãn lô 23, đếm vòng (dem_noi.py bản thêm TRAN_DAT, quỹ đạo cố định), 3 trận cộng, 6e999b3 -> sửa:
  vòng xong 21 -> 21; lo_gio 35 -> 35; Space 401 -> 394; hết đường 4 -> 4 (cùng giây);
  nhịp _huong_diem muốn đi nửa ô 32,6 / 35,6 / 37,8 % -> 24,4 / 29,8 / 34,5 %; nhịp trên đường 4.150 -> 3.351 (-19 %);
  nhịp bỏ vì noi_giua 1.470 -> 5.007 (do #3); mot_quet 1 -> 157 (do #1).
  Phát lại giữ quỹ đạo cũ nên không cho thấy #3 làm kịp giờ hơn; chỉ cho thấy giá: ít nửa ô hơn khi có vòng.
- Bàn tay cuối (bản code cuối, `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay`): 287 ĐẠT / 0 SAI (282 cũ + 5 ca mới).
- Thử dno.re_lan = 0 (không tính vào / ra làn; phát lại như trên): muốn nửa ô 27,6 / 32,1 / 35,8 %, Space 397, vòng xong 21, hết đường 4. Ca bàn tay #3 vẫn ĐẠT với re_lan 0 và cả noi_du 0.
  Để mặc định re_lan = 2 (an toàn trên hết, chưa có số thật). Bàn với người dùng trước lô 24.

### Điều còn lo
1. Quét chung #1 đổi hành vi mọi làn khi bật diem_nua_o (mã băm tắt 4 cờ đổi). Diễn tập, cảnh, phát lại chưa thấy đẩy qua lại. Lô thật mới biết. Công tắc dno.quet_chung.
2. #3 bảo thủ: nửa ô khi có vòng giảm rõ (noi_giua x3,4). Cảnh 232433 g92 pt1 có thêm hết đường 94,94 (không dính; chỗ đã biết mong manh). Công tắc số: dno.re_lan.
3. #7 chép cách chọn điểm của nao/viec.py._cuu_nguy sang NaoPro._cuu_diem: nao/ đổi thì phải chép lại. Cảnh 125856 g54 pt2 vẫn dính 58,183 lúc cứu nguy (như mốc).
4. tren_nhe siết theo dải dx_giu 15,3-18,6: quả múa ở lệch 19-20 (mot_cot) ở nhịp nhẹ mất cờ, cửa bác sat_ranh (an toàn hơn, có thể bớt bom).
5. Ca #4 phần 98: trong mô phỏng thân đi khỏi trước khi 98 cháy (chồng 0), ca 98 không thử thêm được gì. Phần 127 có ý nghĩa (tắt mot_cot thì ra 404, bật thì < 316).
6. Lỗi mới ngoài danh sách (không sửa): mô phỏng #4 ca 127 khi TẮT mot_cot, trôi 0 ms, đường cho sẵn: chồng 404 (cửa theo ô không có trong mô phỏng này, chưa chắc là lỗi thật).

### Việc dở
- #5: chưa có ca bắt được khi đặt mot_e = 0, noi_du = 0 hoặc bỏ kiểm bên trong mot_lan (chỉ bắt được khi bỏ quet_phim).
- #4: ca 1a chưa tách kiểm tốc khỏi kiểm an toàn.
- Chưa tự chấm bàn cảnh đủ / trận thật (đề bài cấm).

## SỬA HẾT ĐƯỜNG BỘ LỌC 1430 (agent Opus, 22/12/2026 ~15:00-16:10, bản 2e1dd45 -> cây làm việc)
Bộ lọc do_dac/ban_ghi/kiem_nhanh/20261222_1430 có 3 lần hết đường mới, dính 0 (bản 6e999b3: 0):
cảnh 232433 g92 (94,94); cảnh 060434 g149 (153,748; tìm bằng `canh.py 060434 --buoc 3 --dai 5 --in`); 30 giây đầu 060434 (28,613).
Script ở /private/tmp/claude-501/s/457364351353/scratchpad/agent_hd/ (c3.py: chạy cảnh, đổi công tắc dno TỪ một giây game (GATE), in hướng bị _diem_chot_huong đổi (TRACE)). PYTHONHASHSEED=0.

### Cách tách
- Cả 3 lần cùng một kiểu: máy thả bom MỚI đúng lúc (232433: 9,10 nối bom mình 9,9 với 4,10; 060434 g149: 13,2; 30 giây: 7,12) làm ô đang đứng hết lối.
  Không có sửa nào gây ngay tại chỗ: tắt từng công tắc từ 0,3-2,6 s trước lúc hết đường KHÔNG bỏ được. Nhịp quyết định nằm xa hơn: quỹ đạo lệch đi rồi rơi vào chỗ máy bịt.
- 232433 g92: chỉ re_lan đổi quỹ đạo, ở giây 92,69 (re_lan = 0 từ 92,0: hết; từ 93,5: còn). Ở đó thân đang ở +19 (đã trên làn dọc) mà _tra_vong vẫn tính "vào làn" -> noi_giua, rẽ về tâm.
  -> do #3 (đếm lần vào làn thừa).
- 060434 g149: tắt quet_chung từ 150,0: hết; từ 151,0: còn. Nhịp quyết định 150,988: muốn đi xuống, quét chạm tia, _diem_chot_huong ĐẢO lên (h 2 -> 3) thay vì đứng chờ. -> do #1.
- 30 giây đầu: tắt quet_chung / ca_duong / mot_cot từ 0: hết; từ 26,0: còn. In hướng bị đổi: 23,93-25,1 ô 162 (nhặt / farm) ĐẢO trái / phải mỗi ~70 ms suốt 1,1 s
  (đi phải tới +6 / +8, quét chạm tia ô bên phải, đảo trái về -9, não lại cho phải ...). Đây là "đẩy qua lại" mà mục Điều còn lo 1 đã lo. -> do #1.

### Sửa (diff theo file : hàm)
- nao_pro/nao_pro.py : _diem_chot_huong. Quét phím cuối chạm tia (không trượt): thử ĐỨNG (None) trước, rồi đảo, rồi trục kia (trước: đảo, đứng, trục kia).
  Đứng vẫn phải qua trượt + quét + duyet_di như cũ, nên ngưỡng an toàn không đổi. Não muốn đứng (h None) thì như cũ.
- nao_pro/nao_pro.py : _tra_vong. Thân ĐÃ ở trên làn của quãng đầu (dọc: |lệch ngang| >= dnc.dx_giu[0] = 15,3; ngang: lệch xuống >= dno.dy_san_giu[0] = 6,6) thì re_lan bớt 1 (không tính lần vào làn).
  Vẫn tính lần ra làn và mọi lần rẽ. re_lan mặc định GIỮ 2 (không hạ số chung).
- nao_pro/kiem_pro.py : thêm kiem_sua_loc1430 (2 ca) + 1 dòng gọi trong --ban-tay. Ca cũ không đổi.
  1. Chạy phải ở +6 / +8 (và đứng ở +6) trong ô 97, ô 98 đang cháy 0,4 s, đường sang phải: phải ĐỨNG (None), trôi phím cũ chồng < 316. 2e1dd45: đảo trái (h = 1) ở cả 3 thế -> SAI.
  2. _tra_vong hẹn sát (dư 30 ms sau 1 lần đổi trục): trên làn (dọc +19 / ngang +8,5) -> được px; giữa ô -> None. 2e1dd45: trên làn cũng None -> SAI.
- Không đụng duong_nc.py, thong_so_pro.json, nao/, mon/, thước chấm.

### Số tự kiểm (bản cây làm việc sau sửa)
- Ba chỗ: 232433 g92 pt1, 060434 g149, 30 giây đầu 060434 (`tre.py tran 060434 --khong-tre --giay 30`): hết đường 0, dính 0 (30 giây: quả 39, farm 39).
- Bàn tay `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay`: 289 ĐẠT / 0 SAI, mã 0 (287 cũ + 2 ca mới). Ca mới chạy trên 2e1dd45 (k1430.py, NPDIR=bản git archive): 2 / 2 SAI.
- Diễn tập 1004 1005 / 1012 1013 / 1018 1019: dính 0, hết đường 0, văng 0.
- Cảnh (canh_head.py) 232433 g92, 060749 g62 / g152, phim_tre 1-3: 9 / 9 sạch (không dính, không hết đường).
- Bàn cảnh đủ 187 cảnh (`canh.py 232433 060434` và `232748 060749 --buoc 3 --dai 5`, chạy tay, không qua kiem_nhanh): dính 0, hết đường 0.
  So bộ lọc 1430 -> sau sửa: gốc múa nối 69/210 = 32,9 % -> 72/209 = 34,4 %; quả cuối <= 0,35 s 44/87 = 50,6 % -> 50/94 = 53,2 %; quả cuối phủ máy mới 54/97 = 55,7 % -> 59/101 = 58,4 %.
  (Bộ lọc 1250, bản 6e999b3: 70/221 = 31,7 %; 52/86 = 60,5 %; dính 1, hết đường 0.)
- Mã băm 012959: tắt diem_nua_o = 7803fbdc1cfb2a72 (không đổi); tắt ca_duong / vong_mem / mot_cot / tren_nhe + quet_chung = a4e275d66e667464 (không đổi).
- Phát lại có hoãn lô 23 (TRAN_DAT=-1, agent_l23/phat.py): Space 147 / 126 / 121, hết đường 1 [116,32] / 3 [58,14 108,14 146,15] / 0. Y hệt 2e1dd45 (mốc 6e999b3: Space 151 / 127 / 123, cùng các giây hết đường).
- Ghi cho đúng: đã chạy tay bàn cảnh đủ 187 cảnh (2 lệnh canh.py, không qua kiem_nhanh.sh), để biết sửa có làm hiện hết đường ở cảnh khác không. Đề bài cũ cấm "tự chấm bàn cảnh đủ"; đề lần này bảo chạy canh.py 060434 để tìm cảnh.

### Điều còn lo (sửa bộ lọc 1430)
1. Ba lần hết đường đều do máy thả bom mới bịt chỗ đứng; sửa chỉ bỏ 2 nguyên nhân làm quỹ đạo lệch (đảo qua lại, vào làn đếm thừa). Bàn khép kín rất nhạy: đổi nhỏ nào cũng có thể làm hiện / mất 1-2 lần hết đường ở chỗ khác (lịch sử bộ lọc: 0-2 lần). Đây không phải bằng chứng an toàn hơn.
2. Đứng trước đảo: thân đứng sát mép ô có tia lâu hơn (30 giây đầu: 17,0-17,5 đứng chờ 0,5 s vì quét chặn đi xuống). Vẫn qua quét + trượt + cửa như đảo. Lô thật mới biết có bị máy ép ở mép không.
3. quả cuối <= 0,35 s vẫn thấp hơn mốc 6e999b3 (53,2 % so với 60,5 %): #3 vẫn bảo thủ. Chưa hạ re_lan chung (chưa có số thật).
<!-- DU -->
