# Thiết kế skill `codex-soi` (người dùng DUYỆT 21/12/2026, đã dựng ở `.claude/skills/codex-soi/`)

Người dùng chọn A (21/12): lấy ý từ skill `codex-review` của repo `~/Blue/SuperPowers`, làm bản gọn cho BomberTool, **không có cổng tự động**.
Duyệt xong thì dựng `.claude/skills/codex-soi/SKILL.md` + 2 khung đề bài cạnh nó (`khung_soi.txt`, `khung_sua.txt`).

## 1. Skill làm gì, khi nào chạy

- Gói quy trình đang làm tay thành một chỗ: **Codex SOI → Claude chính PHÁN → Codex SỬA (phiên khác) → Codex SOI kiểm lại**.
- Chạy khi: xong một lô trận (bắt buộc, TIEN_DO mục "Review Codex"); agent nộp code; viết xong đề bài / thiết kế quan trọng;
  người dùng nói "soi", "review", "codex review", "rà soát".
- Không có cổng Stop: không tự bắt soi mỗi lần sửa file (Codex hay hết lượt, soi theo lô / gói chứ không theo từng lần sửa).

## 2. Ba vai (giữ đúng luật CLAUDE.md)

| Vai | Ai | Được làm |
|---|---|---|
| Soi | 1 phiên Codex (nối phiên soi cùng chủ đề nếu còn) | Chỉ đọc code, bản ghi; chạy phát lại qua `do_dac/nang.sh`; ghi DUY NHẤT file báo cáo + script tạm trong `/private/tmp` |
| Phán | Claude chính | Đánh từng phát hiện đúng / sai kèm lý do; quyết phát hiện nào đem sửa; hỏi người dùng khi đụng lối chơi |
| Sửa | 1 phiên Codex KHÁC phiên soi | Chỉ sửa file đề bài cho phép; không đụng thước chấm (danh sách CẤM của `mau_de_bai.md`) |

Sandbox Codex giữ `workspace-write` (mặc định đang dùng), không dùng `-s read-only` của SuperPowers: phiên soi phải ghi báo cáo sớm
(hay hết lượt giữa chừng) và phát lại trận cần ghi file tạm. "Chỉ đọc" giữ bằng luật trong đề bài + Claude chính kiểm
`git status` sau khi phiên soi xong (chỉ được thêm đúng file báo cáo).

## 3. Các bước

0. **Trước khi chạy:** `pgrep -fl "codex exec"` (khỏi chạy trùng); tra bảng phiên ở `NOI_TIEP.md` mục 7: có phiên soi cùng chủ đề thì NỐI, không mở mới.
   Không chạy cùng lúc lô trận thật nặng nếu đề bài bắt phát lại nhiều (lệnh nặng đi qua `nang.sh` nên chỉ chờ, không hỏng).
1. **Viết đề bài soi** vào `tai_lieu/de_bai/codex_soi_<chu_de>.txt` từ `khung_soi.txt` (mục 4). Chỉ đường dẫn, không dán code.
2. **Chạy rời** (`chay_roi.py`, mục 6). Lấy `session id:` ở đầu log, **ghi ngay** vào `NOI_TIEP.md` mục 7 + `TIEN_DO.md`.
   Chờ theo PID bằng lệnh nền, không ngồi ghé xem.
3. **Đọc kết quả.** Báo cáo đủ = có dòng `<!-- DU -->`. Log có "out of credits" / "usage limit" → báo người dùng, ĐỢI đổi tài khoản, rồi nối phiên
   (không giao Opus / agent Claude soi thay). Không có báo cáo mà không hết lượt → đọc log tìm lý do, nối phiên bảo viết tiếp.
4. **Phán từng phát hiện** (học từ `receiving-code-review`): mở code / số, đánh `ĐÚNG` hoặc `SAI — <lý do>`; không sửa theo khi chưa kiểm;
   phát hiện chưa hiểu thì nối phiên soi hỏi lại, chưa giao sửa phần nào của nhóm liên quan.
   Mỗi dòng "Gạt ra ngoài" của Codex: `Phán: nhận vào phạm vi / giữ ngoài — <lý do> — <giá nếu sai>`.
   Ghi phán quyết thành mục cuối "Phán quyết Claude chính" ngay trong file báo cáo soi.
5. **Quyết sửa:** lỗi kỹ thuật (đúng) → tự giao sửa, không hỏi (luật "sửa lỗi cứ chủ động"). Phát hiện đụng lối chơi, thước chấm,
   hoặc điều người dùng đã chốt (CHOT.md) → không giao sửa, hỏi người dùng dạng trắc nghiệm.
6. **Viết đề bài sửa** vào `tai_lieu/de_bai/codex_sua_<chu_de>.txt` từ `khung_sua.txt`: chỉ các phát hiện ĐÚNG, file được sửa, số phải đạt
   (so bản cũ, không ngưỡng tuyệt đối), danh sách CẤM. Chạy rời bằng phiên SỬA (nối phiên sửa cùng chủ đề nếu có).
7. **Sửa xong:** Claude chính chạy bàn tay + `cham/kiem_nhanh.sh` + `git diff --stat` thước chấm phải rỗng; rồi **nối phiên soi** kiểm lại bản sửa.
   Từ vòng 2: đưa file báo cáo vòng trước kèm phán quyết, dặn **không báo lại cái đã bị bác**.
8. **Trần 3 vòng** sửa → soi. Vẫn còn lỗi nặng thì dừng, báo người dùng danh sách còn lại (file:dòng, mức, vì sao).
9. **Báo người dùng** ngắn: phát hiện + phán quyết, cái đã sửa, cái chờ người dùng quyết.

## 4. Khung đề bài SOI (`khung_soi.txt`, Claude chính điền `<...>`)

```
Bạn là PHIÊN CODEX SOI <não / hạ tầng>. Việc: <soi diff / soi lô N / soi đề bài>. CHỈ ĐỌC. ~<25> phút. Tiếng Việt có dấu, câu ngắn. Đường dẫn tính từ ~/BomberTool/Bot_auto.
ĐỌC TRƯỚC: <đề bài gốc của việc được soi>; <báo cáo của người làm>; <ghi chú liên quan>.
PHẠM VI: <commit gốc> → <commit mới> (`git diff <gốc> <mới> -- <file>`) | <lô: do_dac/ban_ghi/lo_loN.json, bảng điểm> | <file đề bài / thiết kế>.
CÂU HỎI: <1..n, mỗi câu đòi số thật + file:dòng>.

LUẬT SOI
- Đề bài / thiết kế im lặng KHÔNG có nghĩa là được phép: chỗ không nói thì xét theo điều người chơi pro kỳ vọng; xếp mức nặng theo tác động trong trận, không theo việc đề có nhắc hay không.
- Soi cả cái "đạt" và trận THẮNG: thắng chậm, món xịt, bom phí, nước đi thừa đều là lỗi (CHOT.md mục 2).
- [Soi đề bài / thiết kế] Đọc như người sẽ DỰNG: liệt kê mọi câu còn phải hỏi mới dựng được; chỉ ra 2 yêu cầu / ngưỡng chọi nhau.
- [Vòng ≥ 2] Đọc <báo cáo vòng trước> + mục "Phán quyết Claude chính": KHÔNG báo lại phát hiện đã bị bác, trừ khi có số mới.
- Mỗi phát hiện: file:dòng | mức NẶNG (sai cách chơi, chết, sai số đo) / VỪA (chạy đúng nhưng phí, chậm, khó sửa) / GỢI Ý | lý do + số thật | cách sửa đề xuất (không tự sửa).
- Trước KẾT LUẬN, mục "GẠT RA NGOÀI": mọi thứ bạn không soi, mỗi thứ một dòng kèm lý do. Rỗng nghĩa là không gạt gì.

LUẬT AN TOÀN
- Không sửa file nào ngoài báo cáo. Không commit git. Không chạy gì đụng game, không gửi phím / chuột, không mở socket /tmp/sacnuoc_*,
  không chạy danh_lo.py / phong_lo.py / truoc_tran.py / vong_pro.py --choi.
- Lệnh nặng qua do_dac/nang.sh, mỗi lệnh chạy xong là thoát (không giữ phiên python -i). Script tạm ở thư mục con mới dưới /private/tmp, chạy python -I.
- PY = ~/SacNuocAutoClick/.venv/bin/python. Đừng in nguyên văn log / bản ghi.
BÁO CÁO: tai_lieu/phan_tich/<ngày>_<chu_de>_soi.md (~40 dòng). VIẾT FILE SỚM rồi bổ sung từng câu. Cuối: KẾT LUẬN (<A giữ / B giữ nhưng sửa / C lùi bản>), dòng cuối <!-- DU -->.
```

## 5. Khung đề bài SỬA (`khung_sua.txt`)

Lấy phần chung của `mau_de_bai.md` (được sửa, CẤM sửa, số phải đạt so bản cũ, kiểm dài không tự chạy, ngân sách, cách sửa file, thư mục tạm,
không game / commit / .bak, báo lại), thêm đầu:
```
Bạn là PHIÊN CODEX SỬA <...>. ĐỌC: <báo cáo soi> (CHỈ làm các phát hiện Claude chính đánh ĐÚNG ở mục "Phán quyết Claude chính": <danh sách số>).
Phát hiện bị bác: KHÔNG làm. Thấy lỗi mới ngoài danh sách: ghi vào báo cáo, không tự sửa.
BÁO CÁO: tai_lieu/phan_tich/<ngày>_<chu_de>_sua<N>.md, viết sớm, dòng cuối <!-- DU -->.
```

## 6. Lệnh chạy (từ `Bot_auto/`)

- Mới: `python3 do_dac/chay_roi.py do_dac/ban_ghi/codex_log/<ten>.log bash -c 'cd ~/BomberTool && codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -c approval_policy="never" --skip-git-repo-check -o Bot_auto/do_dac/ban_ghi/codex_log/<ten>.out - < Bot_auto/tai_lieu/de_bai/<de_bai>.txt; echo "XONG_<TEN> ma $?"'`
- Nối: như trên, thay `codex exec` bằng `codex exec resume` và thêm `<id phiên>` trước dấu `-` (đúng lệnh ở NOI_TIEP mục 6).
- Chờ: lệnh nền `while kill -0 <PID> 2>/dev/null; do sleep 15; done` (không chờ theo dòng chữ trong log).
- Mức suy nghĩ giữ `high` như đang dùng (máy để mặc định `xhigh` trong `~/.codex/config.toml`; xhigh tốn lượt hơn).

## 7. Không lấy từ SuperPowers, và vì sao

| SuperPowers | Lý do bỏ |
|---|---|
| Cổng Stop tự bắt soi khi sửa file | Đốt lượt Codex (hết credits 7 lần / 22 giờ); chặn cả khi sửa 1 dòng; Codex chạy rời thì cổng cho qua trước khi soi xong |
| Claude tự sửa lỗi Critical / Style | Luật repo: phiên Codex khác sửa |
| Hết lượt → Opus soi thay | Luật repo: báo người dùng, đợi; không dùng Opus |
| `-s read-only` | Phiên soi phải ghi báo cáo sớm + phát lại có file tạm |
| verification-before-completion (Unity Play mode), code-review-unity, docs/story | Thay bằng bàn tay `kiem_pro`, `kiem_nhanh.sh`, thước chấm rỗng diff, CHOT.md |
