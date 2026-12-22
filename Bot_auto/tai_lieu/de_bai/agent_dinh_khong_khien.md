# Đề bài: ĐINH không bật khiên đứng chịu tia (22/12/2026 ~22:25)
Người dùng: "không dùng khiên để chịu dame như vậy, phí khiên." → Đinh chỉ bấm khi LƯỚT được. Không có lối lướt thì chưa bấm Đinh, chờ dịp khác. Khiên đang bật sẵn vì việc khác thì vẫn được tận dụng để Đinh (không bấm thêm khiên). Chỉ não chuyên nghiệp; não săn boss giữ nguyên.
Đọc trước: CLAUDE.md, CHOT.md mục 8 (Đinh), `tai_lieu/ban_giao/dinh_luot_ban_giao.md`, `tai_lieu/thiet_ke/mau_de_bai.md` (luật chung + danh sách CẤM sửa), `nao_pro/mon_danh.py` (nhánh `_bam_khien` ~707–715, 1058–1077).

Làm trong git worktree của bạn. Được sửa: `nao_pro/mon_danh.py`, khối `mon` trong `nao_pro/thong_so_pro.json`, THÊM ca vào `nao_pro/kiem_pro.py`. Không đụng `nao_pro.py`, `duong_nc.py`, khối `nua_o` (agent khác đang sửa ở cây chính).
1. SỐ NỀN trước khi code, từ bản ghi lô 21–24 (12 trận): mỗi cú Đinh thuộc kiểu nào (lướt / bật khiên riêng cho nó / khiên có sẵn), trúng · gặp khiên · hụt, tốn mấy khiên. Ước nếu bỏ kiểu bật khiên thì còn bao nhiêu cú mỗi trận.
2. Công tắc `mon.dinh_khong_khien` (mặc định bật); tắt = y hệt bản gốc. Xét kỹ: Đinh không bấm thì não có kẹt ở việc `dinh` không, món khác có được chọn thay không, Đinh sót sàn có tăng không.
3. Nếu số cú Đinh tụt mạnh: nêu lý do lướt bị từ chối nhiều nhất + đề xuất cách có thêm dịp lướt. KHÔNG tự nới luật an toàn của lướt.
Tự kiểm: bàn tay (`do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay`, chạy bản gốc trước làm nền), diễn tập `nao_pro/do/dien_tap_dinh.py` vài cặp hạt bật / tắt: dính, hết đường, số cú Đinh. Tối đa 4 luồng.
Được commit trong nhánh worktree của mình (không push, không gộp). Không mở game, không gửi phím, không chạy codex, không sinh agent con. Python `~/SacNuocAutoClick/.venv/bin/python`. Worktree thiếu dữ liệu nặng / bản ghi mới thì đọc từ `/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/`.
Bàn giao: `tai_lieu/ban_giao/dinh_khong_khien_ban_giao.md` trong worktree. Ngân sách ~75 phút.
