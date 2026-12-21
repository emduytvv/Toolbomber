---
name: codex-soi
description: "Quy trình soi (review) bằng Codex của BomberTool: Codex SOI → Claude chính PHÁN từng phát hiện → phiên Codex KHÁC SỬA → Codex soi kiểm lại, tối đa 3 vòng. Dùng khi xong một lô trận, khi agent nộp code não, khi viết xong đề bài / thiết kế quan trọng, hoặc người dùng nói \"soi\", \"review\", \"codex review\", \"rà soát\", \"soi lô\"."
---

# Soi bằng Codex

Thiết kế người dùng duyệt 21/12/2026: [Bot_auto/tai_lieu/thiet_ke/skill_codex_soi.md](../../../Bot_auto/tai_lieu/thiet_ke/skill_codex_soi.md).
Không có cổng tự động: Claude chính tự gọi skill này. Đường dẫn dưới đây tính từ `~/BomberTool/Bot_auto`.

## Ba vai (không đổi)

- **Soi:** 1 phiên Codex. Chỉ đọc; chỉ được ghi file báo cáo + script tạm trong `/private/tmp`. Còn phiên soi cùng chủ đề thì NỐI, không mở mới.
- **Phán:** Claude chính. Không giao agent Claude / Opus soi thay Codex.
- **Sửa:** 1 phiên Codex KHÁC phiên soi. Chỉ sửa file đề bài cho phép.

## Các bước

0. **Trước khi chạy:** `pgrep -fl "codex exec"` (khỏi chạy trùng). Tra bảng phiên `NOI_TIEP.md` mục 7 để nối phiên cùng chủ đề.
1. **Đề bài soi:** chép [khung_soi.txt](khung_soi.txt) ra `tai_lieu/de_bai/codex_soi_<chu_de>.txt`, điền `<...>`, bỏ dòng `[...]` không dùng.
   Chỉ đưa đường dẫn, không dán code. Câu hỏi phải đòi số thật + file:dòng.
2. **Chạy rời** (lệnh ở cuối file). Đọc `session id:` ở đầu log sau ~30 s, **ghi ngay** vào `NOI_TIEP.md` mục 7 (và `TIEN_DO.md` nếu là việc lớn).
   Chờ bằng lệnh nền theo PID; không ngồi ghé xem log.
3. **Đọc kết quả.** Báo cáo đủ khi có dòng `<!-- DU -->`.
   - Log có "out of credits" / "usage limit": báo người dùng, ĐỢI họ đổi tài khoản, rồi nối phiên.
   - Không hết lượt mà báo cáo thiếu: đọc log tìm lý do, nối phiên bảo viết tiếp.
   - `git status --short` chỉ được thêm đúng file báo cáo; phiên soi lỡ sửa file khác thì báo người dùng, không tự khôi phục.
4. **Phán từng phát hiện.** Mở code / số rồi mới phán, không sửa theo khi chưa kiểm. Không khen, không "bạn nói đúng": chỉ nêu lý do kỹ thuật.
   Ghi mục cuối **"Phán quyết Claude chính"** ngay trong file báo cáo soi:
   - mỗi phát hiện: `<số>. ĐÚNG` hoặc `<số>. SAI — <lý do, số / file:dòng>`;
   - mỗi dòng "Gạt ra ngoài": `Phán: nhận vào phạm vi / giữ ngoài — <lý do> — <giá nếu sai>`.
   Phát hiện chưa hiểu: nối phiên soi hỏi lại trước, chưa giao sửa phát hiện nào liên quan.
5. **Quyết sửa.**
   - Lỗi kỹ thuật đánh ĐÚNG: tự giao sửa, không hỏi (CLAUDE.md: sửa lỗi cứ chủ động).
   - Đụng lối chơi, thước chấm (`cham/`) hoặc điều đã chốt trong `CHOT.md`: không giao sửa; hỏi người dùng dạng trắc nghiệm 2–4 đáp án.
   - GỢI Ý: chỉ liệt kê cho người dùng.
6. **Đề bài sửa:** chép [khung_sua.txt](khung_sua.txt) ra `tai_lieu/de_bai/codex_sua_<chu_de>.txt`. Chạy rời bằng phiên SỬA (nối phiên sửa cùng chủ đề nếu có).
7. **Sửa xong, trước khi soi lại:** Claude chính chạy bàn tay (`do_dac/nang.sh PY nao_pro/kiem_pro.py --ban-tay`), `cham/kiem_nhanh.sh` (chạy rời),
   và kiểm `git diff --stat HEAD -- cham nao mon do_dac nao_pro/dat_lo.py nao_pro/mo_tran.py nao_pro/do nao_pro/vong_pro.py nao_pro/dien_tap.py` rỗng
   (trừ file đề bài cho phép). Rồi **nối phiên soi** để kiểm bản sửa: thêm vào đề bài dòng vòng ≥ 2 (báo cáo vòng trước + phán quyết).
8. **Trần 3 vòng** sửa → soi. Vẫn còn lỗi NẶNG: dừng, báo người dùng danh sách còn lại (file:dòng, mức, vì sao).
9. **Báo người dùng** ngắn: các phát hiện kèm phán quyết, cái đã sửa, cái chờ người dùng quyết; kết luận A / B / C của phiên soi.

## Lệnh chạy Codex (từ `Bot_auto/`; dùng cho MỌI việc Codex, kể cả phân tích)

- Đề bài để trong file, đưa qua stdin (`- < file`); chạy nền mà quên stdin thì Codex treo. Sau ~30 s xem log có chạy thật không.
- Chạy là lưu `session id:` ngay (phiên lưu ở `~/.codex/sessions/`). Đứt giữa chừng thì NỐI phiên cũ, không làm lại từ đầu.
- Hết usage (mọi việc Codex): báo người dùng, ĐỢI đổi tài khoản, rồi nối phiên cũ.

Mới:
```bash
python3 do_dac/chay_roi.py do_dac/ban_ghi/codex_log/<ten>.log bash -c 'cd ~/BomberTool && codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -c approval_policy="never" --skip-git-repo-check -o Bot_auto/do_dac/ban_ghi/codex_log/<ten>.out - < Bot_auto/tai_lieu/de_bai/<de_bai>.txt; echo "XONG_<TEN> ma $?"'
```
Nối: thay `codex exec` bằng `codex exec resume` và thêm `<id phiên>` ngay trước dấu `-` cuối.
`chay_roi.py` in PID; chờ bằng lệnh nền `while kill -0 <PID> 2>/dev/null; do sleep 15; done`.
Mức suy nghĩ `high` (mặc định máy là `xhigh`, tốn lượt hơn). Không dùng `-s read-only`: phiên soi phải ghi báo cáo sớm và phát lại trận.
