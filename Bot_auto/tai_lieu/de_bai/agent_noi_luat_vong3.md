Mục tiêu: VÒNG 3 nới luật nửa ô — NÂNG thời gian đi nửa ô ở pha đánh lên > 75 % (thước cham/do_buoc2.py dòng 0) mà vẫn an toàn và nối bom không tụt.   Bản gốc: HEAD (não 3e840e1).
Mục người dùng (CHOT.md mục 4, khối "Mục 90 % làm rõ" + "> 75 %"): chỉ PHA ĐÁNH (sân ≤ 14 thùng); mẫu số = lúc ĐI NỬA Ô ĐƯỢC (bỏ vật cản + hai ô cùng cháy); GIỮ đường ngắn nhất (không đi vòng để tăng %). Lô 23 = 29,9 %.

Đọc trước: tai_lieu/phan_tich/20261222_noi_luat_thoi_gian_bo.md (phân tích 70 % thời gian ngoài đường, có ví dụ cụ thể) — ĐỌC KỸ; CHOT.md mục 4; tai_lieu/ban_giao/buoc2_noi_luat_nua_o_ban_giao.md; tai_lieu/phan_tich/20261222_noi_luat_nua_o_sua1.md (các sửa sau soi 2 + sửa hết đường bộ lọc 1430); cham/do_buoc2.py (thước: đường cột |dx| ≥ 15 và không đang đi ngang; đường hàng 6,2 ≤ dy < 16 và không đang đi dọc; góc = cả hai).

Phần ngoài đường lô 23 (270 s): tia (hai_tia + lich_no) 28,5 %; KHÔNG GHI LÝ DO 28,2 %; vòng nối (noi_giua + di_vong + co_vong) 24,1 %; het_lan 14,7 %. Việc: múa 104 s, chờ 101 s, nối 34 s. "Cắt ngang" (ở đường cột mà đi ngang / ở dải hàng mà đi dọc) 62,7 s. dy < 0 (nửa trên ô) 55 % phần ngoài.

VIỆC (thứ tự):
1. Ghi tên mọi lối thoát im lặng trong _huong_diem (mọi `return self._dnc_ghi(None, False, i0, "")`, nhánh dang_chay, việc bị loại, lech, farm, not sach, q is None...) bằng lý do riêng (thưa như cũ). Phát lại lô 23 có hoãn (script agent_v2 / agent_l23) đếm lại thời gian theo lý do mới → ghi bảng vào bàn giao. Dùng bảng này chọn việc 2–5.
2. GÓC khi rẽ: đang trên đường cột sắp đi ngang (hoặc dải hàng sắp đi dọc) thì nhắm điểm GÓC (lệch ngang ±17 và lệch xuống ~8,5) để cả đoạn đi ngang vẫn trên đường hàng; tương tự đứng chờ thì đứng ở góc khi được. Không đường vòng.
3. Tia: thống nhất cửa sổ nhìn lịch nổ (dnc.xa 0,6 s, dung_xa 1 s) với luật người dùng "một cột có tia vẫn an toàn": chỉ bỏ làn khi làn đó THẬT SỰ chồng ≥ 316 trong thời gian thân ở đó (tính trôi), không bỏ chỉ vì cột / hàng có lịch nổ trong cửa sổ dài.
4. het_lan: chỉ đòi trống tới ô sẽ rời làn (đi nửa ô tới sát chỗ hẹp rồi mới về giữa), không đòi cả quãng / nhìn xa.
5. Vòng nối (noi_giua / co_vong): giữ luật "nối không được tụt" (quả cuối ≤ 0,35 s, vòng đôi); chỉ nới khi số phát lại / bàn tay chứng minh không trễ hộp bấm.
Mỗi đổi có công tắc trong nua_o.dno (mặc định bật; tắt = như cũ). Không nới chuẩn dính 316, không bỏ quét phím / trôi / bom mới bịt.

Được sửa: nao_pro/nao_pro.py (_huong_diem và hàm phụ, _diem_chot_huong, _tra_vong, _dnc_ghi), nao_pro/duong_nc.py (DNO, lan_*_diem, diem_dung, _vet_lan, mot_*, bang_px, quet_phim và hàm phụ mới), nao_pro/thong_so_pro.json khối nua_o (chỉ thêm khoá), nao_pro/kiem_pro.py (chỉ THÊM ca / hàm mới; ca cũ không sửa / xoá).
CẤM sửa: Bot_auto/cham/, nao/, mon/, nao_pro/mon_danh.py, cua_pro.py (một agent khác đang sửa phần Đinh ở worktree riêng, sẽ gộp sau — đừng đụng), vong_noi.py, vong_pro.py, choi_lo.py, danh_lo.py, truoc_tran.py, an_toan.py, nua_o.py, nao_pro/do/, do_dac/ban_ghi/ (bản ghi: không sửa / xoá), CLAUDE.md, CHOT.md, NOI_TIEP.md.
Lệnh nạp module của nao/ ở ĐẦU file.

Tự kiểm (số thật + lệnh, ghi vào bàn giao mục "VÒNG 3"): bàn tay `do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay` đạt hết (đang 289/289) + ca mới; diễn tập 1004, 1012, 1018 sạch; cảnh 232433 g92, 060749 g62 / g152 (phim_tre 1–3), 060434 (cả `canh.py 060434 --buoc 3 --dai 5` và `tre.py tran 060434 --khong-tre --giay 30`) dính 0 hết đường 0; mã băm tắt công tắc mới = mã của 3e840e1 (đo trước khi sửa), tắt diem_nua_o = 7803fbdc1cfb2a72; phát lại có hoãn 3 trận lô 23 + 3 trận lô 22: % nhịp muốn đi nửa ô, ước "thời gian trên đường" nếu đo được, Space, vòng đôi xong, hết đường. Trận thật quyết; phát lại chỉ là chiều hướng.
Luật: không chạy / mở game, không gửi phím / chuột, không commit, không tạo .bak, không chạy cham/kiem_nhanh.sh. Sửa file bằng Edit / Write. Lệnh nặng qua do_dac/nang.sh, mỗi lệnh xong là thoát, tối đa 2 lệnh nặng cùng lúc. Script tạm ở /private/tmp/claude-501/s/457364351353/scratchpad/agent_v3/, chạy python -I. PY = ~/SacNuocAutoClick/.venv/bin/python. Ngân sách ~2 giờ; hết giờ thì dừng, ghi việc dở theo thứ tự.
Bàn giao: mục "VÒNG 3" trong tai_lieu/ban_giao/buoc2_noi_luat_nua_o_ban_giao.md. Báo lại ngắn: bảng lý do sau việc 1, diff theo file : hàm, công tắc, số tự kiểm, điều còn lo, việc dở.
