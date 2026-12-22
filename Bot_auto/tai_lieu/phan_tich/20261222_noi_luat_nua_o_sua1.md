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
<!-- DU -->
