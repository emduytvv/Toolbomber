# Mẫu đề bài chuẩn cho agent viết code não (20/12/2026)

Lấy từ báo cáo soát [../phan_tich/20261220_soat_quy_trinh.md](../phan_tich/20261220_soat_quy_trinh.md) mục F + điều người dùng chốt ~14:45. Claude chính điền `<...>`, bỏ dòng không dùng.

```
Mục tiêu: <1 câu>.   Bản gốc: commit <...>, dấu bản <...>.
Đọc trước: <file ghi chú liên quan>.

Được sửa: <danh sách file>.   Được đổi thông số: <danh sách khoá thong_so_pro.json>. Ngoài danh sách = KHÔNG đụng; buộc phải đụng thì dừng và báo.
CẤM sửa (thước chấm, Claude chính giữ): Bot_auto/cham/ (cả quy_tac.json, kiem_nhanh.sh), nao_pro/dat_lo.py, nao_pro/dem_*.py, nao_pro/mo_tran.py,
  nao_pro/do/loai_goc.py, nao_pro/do/gon.py, nao_pro/an_toan.py, truoc_tran.py, danh_lo.py, phong_lo.py, phong_khoa.py, bộ kiểm có sẵn (kiem_pro, kiem_canh,
  dien_tap*, do/canh.py, do/tre.py), san_boss/, nao_boss_moi/, nao/, mon/ (trừ khi đề cho), CLAUDE.md, CHOT.md, TIEN_DO.md.

SỐ NỀN (Claude chính điền TRƯỚC khi giao; chưa có thì chưa giao): bảng chung + từng món của <các trận sạch của bản gốc>.
ĐO TỪNG DÒNG của bước: <dòng người dùng chốt> | <con số đo nó> | <số nền> | <script / sự kiện lấy số>. Code mới phải ghi đủ sự kiện để đo được dòng của nó.
Số phải đạt: KHÔNG có ngưỡng tuyệt đối. Bản mới so với bản <cũ> trên CÙNG thước, đánh xen kẽ cùng buổi (cham/bang_diem.py chấm, Claude chính đọc).
  Agent TỰ KIỂM được: bàn tay (kiem_pro --ban-tay) đạt hết; ca nhỏ của chính lỗi đang sửa; phát lại vong_pro.py --xem không văng.
  Agent KHÔNG tự chấm: bàn cảnh / diễn tập / trễ (cham/kiem_nhanh.sh, Claude chính chạy), trận thật (danh_lo + bang_diem), Codex soi.
  Phép kiểm mới tự viết: ghi "chưa thẩm định", KHÔNG dùng làm số phải đạt.

Kiểm dài: KHÔNG tự chạy. Muốn chạy kiem_nhanh thì chạy rời rồi DỪNG, báo PID:
  python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> 4
  KHÔNG ngồi chờ bằng sleep / vòng lặp. Không chạy 160 lượt. Claude chính gửi kết quả lại sau.

Ngân sách: ~90 phút, tối đa 2 giờ. Hết giờ: DỪNG, bàn giao chỗ dở theo thứ tự ưu tiên, không cố chạy tiếp.
Cách sửa file: dùng công cụ sửa file (Edit / Write). KHÔNG sửa code bằng heredoc `python -` hay `cat >`.
Thư mục tạm: /private/tmp/claude-501/s/<phiên>/scratchpad/<mã agent>/ (tự tạo, riêng của mình). Chạy script tạm bằng `python -I`,
  script tạm có `if __name__ == "__main__":`, không đặt tên trùng module dự án (phong.py, ghi.py, phim.py, choi.py...).
Không chạy / mở game, không gửi phím / chuột, không commit git, không tạo .bak, không in mật khẩu.

Báo lại (ngắn): diff theo file : hàm; mọi thay đổi NGOÀI đề (kể cả thông số); số tự kiểm được (số thật, chạy lệnh gì); điều còn lo; việc còn dở.
```

## Ghi chú cho Claude chính
- Trước khi gửi đề: kiểm "số phải đạt" có ĐẠT ĐƯỢC không (ít nhất 1 bản cũ đạt trên dữ liệu có sẵn), không có 2 yêu cầu chọi nhau.
- Sau khi agent nộp: `git diff --stat -- Bot_auto/cham Bot_auto/nao_pro/dat_lo.py Bot_auto/nao_pro/dem_*.py Bot_auto/nao_pro/mo_tran.py Bot_auto/nao_pro/do/loai_goc.py` phải RỖNG;
  mã băm cuối bảng `bang_diem.py` không đổi.
- Rồi: `cham/kiem_nhanh.sh` (lọc) → Codex soi diff so với đề (10 phút, trước khi đánh; theo skill `codex-soi`) → `truoc_tran.py` → `danh_lo.py` → `bang_diem.py --lo`.
