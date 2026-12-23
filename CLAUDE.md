# BomberTool: tool tự động cho game "Sặc Nước Online" (macOS)

## Đang làm

- **[Bot_auto/](Bot_auto/README.md)**: bot tự chơi bằng **dữ liệu bộ nhớ game** (chỉ đọc). Đang làm não chuyên nghiệp (HLM36); đích: chơi như pro (PvP).
  Đọc trước: [TIEN_DO.md](Bot_auto/TIEN_DO.md) (tới đâu), [CHOT.md](Bot_auto/CHOT.md) (điều người dùng chốt cho NÃO PRO + luật chung; điều mới thêm vào đó).
  **Săn boss TẠM HOÃN (người dùng 23/12/2026): tập trung não pro.** Điều chốt riêng về boss / cày vàng nằm ở [CHOT_BOSS.md](Bot_auto/CHOT_BOSS.md), làm pro thì không cần đọc.
- `train/` (bot nhìn ảnh cũ) **đã dừng**, chỉ tham khảo tư duy: [train/DANG_LAM.md](train/DANG_LAM.md).

## Người dùng

- Trả lời **tiếng Việt**. Cần hỏi thì đưa trắc nghiệm 2–4 đáp án. Thích **đơn giản** (một công tắc bật / tắt).
- Người dùng là người chơi pro: chỗ chưa rõ về cách chơi thì **hỏi**, nhưng **đọc ghi chú trước** (không hỏi lại cái đã ghi).
- **CHỦ ĐỘNG HỎI (người dùng 21/12/2026):** gặp khó khăn, thấy điều gì cần thay đổi (luật, cách chơi, cách làm, thước đo), hoặc có thắc mắc thì hỏi ngay để người dùng bổ sung thông tin; không tự đoán, không im lặng làm tiếp, không đợi hỏng rồi mới nói.
  Hỏi kèm: đang vướng gì, số / ảnh đã thấy, đề xuất của mình. Vừa hỏi vừa làm tiếp phần không phụ thuộc câu trả lời. Trả lời xong ghi vào CHOT.md. Lỗi kỹ thuật nhỏ thì vẫn tự sửa.
- **GIẢI THÍCH / HỎI ĐIỀU PHỨC TẠP: KÈM HÌNH, có ví dụ bằng hình ảnh game / trận thật** (người dùng 23/12/2026: "cái nào giải thích phức tạp thì mô tả bằng cả hình ảnh game ví dụ tôi mới dễ hiểu"). Câu hỏi cách chơi cần hình thì làm slide PDF có hình rồi mới hỏi; không giải thích hộp thân, px, toạ độ chỉ bằng chữ.
- **ĐIỀU QUAN TRỌNG ĐO RA MÀ KHÁC VỚI CÁCH NGƯỜI DÙNG ĐANG NGHĨ (giới hạn của game, luật hình học) PHẢI BÁO SỚM, nói rõ, có hình** (người dùng 23/12/2026: "lẽ ra phần này quan trọng bạn phải báo sớm"; ca gốc: nửa ô chỉ đi được 3 phía của ô, ghi ở CHOT từ 21/12 mà chưa từng đưa hình cho người dùng). Ghi vào file chưa đủ: phải nói thẳng với người dùng.
- **BÁO CÁO + HỎI GOM VÀO MỘT SLIDE (người dùng 23/12/2026 ~14:35: "cần gì thì cứ làm rồi lát báo cáo và hỏi slide 1 thể nhé chứ tôi kh ngồi đọc từng câu 1 được").** Đang chạy một vòng việc dài thì tự làm tiếp, giữa chừng chỉ một dòng ngắn; cuối vòng làm MỘT slide PDF gồm kết quả + mọi câu hỏi (có hình) rồi hỏi bằng option. Không nhắn từng đoạn dài, không hỏi rải rác. Việc khẩn chặn tiến độ (Codex hết lượt, cần mượn game) vẫn báo ngay.
- **NGƯỜI DÙNG CHỦ YẾU KIỂM VÀ DUYỆT (23/12/2026 ~16:05: "tôi nghĩ phần lớn tôi check duyệt là chính").** Phần kỹ thuật Claude chính tự quyết theo điều đã chốt và ghi lại; chỉ đưa lên cái cần duyệt (kết quả, lựa chọn cách chơi), gom trong một slide, ít câu hỏi nhất có thể.
- **Tư duy trước, làm sau**: kỹ năng mới / đổi cách làm thì bàn + chốt tư duy vào file trước, người dùng duyệt rồi mới code.
- Món ở phím 1–6 người dùng đổi tuỳ lúc: **không gán cứng**.
- **Báo kết quả lô trận: LUÔN kèm bảng từng món trước / sau** (Đinh, Phi tiêu, Bóng điều khiển: dùng, trúng, gặp khiên, hụt), không chỉ dính / nhốt / máy chết (mẫu: CHOT.md mục 3).
- **Mỗi bước não pro: đo SỐ NỀN trước khi code, và đo TỪNG DÒNG của bước** (CHOT.md mục 3). Chưa có số nền thì chưa code; dòng nào chưa đo thì chưa được coi là xong.
- **SAU MỖI VÒNG PHẢI THẢO LUẬN VỚI NGƯỜI DÙNG VỀ HIỆU QUẢ rồi mới qua vòng tiếp** (người dùng 21/12/2026 ~22:05). Ổn thì nói rõ là ổn và ổn ở đâu; không ổn thì nêu lý do, bàn thêm cách xử lý. Không tự mở vòng kế khi chưa bàn.

## An toàn

- Không tự chạy tool / script / binary khi người dùng chưa đồng ý. **Chạy trận thật: hỏi trước**, chạy nền.
  **Ngoại lệ (người dùng 20/12/2026): việc dựng và chạy trận TẬP của não chuyên nghiệp thì Claude CHỦ ĐỘNG làm, KHÔNG hỏi.**
- **Tool không chiếm chuột / bàn phím / màn hình của máy**: bấm chuột ngầm qua dylib, phím gửi thẳng vào PID game, chụp
  cửa sổ kể cả khi bị che.
- Túi đồ: **không bao giờ bấm `XÓA`**. Claude được **tự mua đồ (chỉ bằng vàng, không tiêu Xu), xếp / chỉnh ô đồ, không cần hỏi**.

## Cách làm việc

- Claude chính **điều phối**, giao việc cho agent. **Từ 22/12/2026 ~15:00 (người dùng): được chạy NHIỀU agent song song để tăng tốc (bỏ giới hạn 2–3).** **Từ 23/12/2026 ~16:00 (người dùng: "từ nay các agent ở opus high hết nhé"): MỌI agent đều Opus high (`model: "opus"`, `effort: "high"`), kể cả việc đo, đếm, vẽ hình, slide; không dùng Sonnet nữa.** Máy vẫn phải chịu được: lệnh nặng chung qua do_dac/nang.sh. Việc song song không sửa chung file (dùng git worktree nếu cần). Đề bài viết trong file (mẫu: [mau_de_bai.md](Bot_auto/tai_lieu/thiet_ke/mau_de_bai.md)).
- **Tư duy / code → agent Claude Opus 5.6 high** (người dùng 22/12/2026 ~09:25: "từ nay các agent sinh ở opus 5.6 high"; công cụ Agent chỉ có tên chung `model: "opus"` + `effort: "high"`, không chọn được số bản: máy phục vụ bản Opus nào thì chạy bản đó; người dùng chốt 22/12/2026 ~00:45, Fable hết lượt). Không gọi dậy agent Fable cũ (gọi dậy vẫn chạy Fable): mở agent Opus mới đọc file bàn giao làm tiếp.
- **Codex** (`gpt-6.3-astra`) phân tích + soi; **sửa sau soi = một phiên Codex khác**. **Trước MỌI lần chạy `codex exec` (soi, sửa, phân tích) phải GỌI skill `codex-soi` bằng công cụ Skill** (có chốt chặn `.claude/hooks/chan_codex.py`, dấu dùng được 2 giờ); đề bài chép NGUYÊN khung, không rút gọn phần luật.
- **Mọi phiên (người dùng 21/12/2026): việc nào có skill thì GỌI skill bằng công cụ Skill trước khi làm**, không chỉ mở file skill ra đọc rồi tự làm.
- **Review lô trận phải công tâm**: người soi khác người viết, soi cả trận thắng (CHOT.md mục 2).
- **Việc đứt thì nối tiếp**, không làm lại, không bỏ dở: agent → SendMessage theo mã; Codex → nối phiên. Mã, id, việc dở ghi ở TIEN_DO.md.
- Việc lâu chạy rời (`Bot_auto/do_dac/chay_roi.py`). **Không ngồi chờ** bằng `sleep`: đặt lệnh chờ nền.
- Lô thử, phòng giả, kiểm máy, thước chấm (Claude chính giữ `Bot_auto/cham/`): [ke_hoach_pro_v2.md](Bot_auto/tai_lieu/thiet_ke/ke_hoach_pro_v2.md).
- 2 bên không sửa chung 1 file. Nhiều lệnh: viết script **bash** (zsh không tách chữ).
- **Không tạo `.bak`**. **Lỗi kỹ thuật tự giải** (vướng lâu hoặc phải đổi cách làm thì hỏi, xem mục Người dùng), ghi cách làm (cả cách hỏng) vào file hợp chủ đề.
- Thông tin dùng chung ghi ngay vào file theo chủ đề; game hay đổi nên ghi kèm ngày đo, bản game, cỡ cửa sổ.
- **Tool không đứng im**: cú bấm quan trọng kiểm lại, hỏng thì thử lại; dừng thì ghi lý do vào log.
- CLAUDE.md chỉ giữ ý chung; chi tiết để file riêng.

## Môi trường

- macOS 26, Apple Silicon. Game **3.0.2** (22/12/2026). Máy này để cửa sổ 1200×932; toạ độ đo ở 800 rồi ×1,5 ([GAME.md](GAME.md)).
- Python: `~/SacNuocAutoClick/.venv/bin/python` (không có Pillow).
- **2 máy Mac, chung iCloud (người dùng 22/12/2026).** Code + ghi chú + bản ghi trận: git `origin` = `https://github.com/emduytvv/Toolbomber.git` (PRIVATE, có mật khẩu nick: không bao giờ để public). Dữ liệu nặng KHÔNG vào git (video / ảnh pro, ảnh slide, bot2000, BOT 800...): iCloud Drive `~/Library/Mobile Documents/com~apple~CloudDocs/BomberTool_du_lieu/`, đồng bộ bằng `bash dong_bo_icloud.sh day|keo|xem` (danh sách trong script; thêm dữ liệu cần giữ thì thêm vào đó). Đổi máy: `git pull` rồi `keo`; xong việc: commit + push rồi `day`.
- **Mở game bằng `dylib/mo_game.sh N`** (1 = HLM36, 2 = BLUEE). Mở cách khác (kể cả game tự mở lại sau cập nhật) thì tool không bấm / đọc được.
- Tắt Stage Manager; chạy tool từ shell VS Code ([LOI_HAY_GAP.md](LOI_HAY_GAP.md), [QUYEN_MACOS.md](QUYEN_MACOS.md)).
- Nick: **BLUEE** (Siêu Lucy), **HLM36** (Siêu Thiên Sứ), **xyztt** (Lucy).

## File ghi chú

| File | Nội dung |
|---|---|
| [Bot_auto/](Bot_auto/README.md) | Bot đọc bộ nhớ |
| [CO_CHE.md](CO_CHE.md), [DARK_HERO.md](DARK_HERO.md) | Cơ chế game (số mới hơn: [SO_DO.md](Bot_auto/do_dac/SO_DO.md)); map Dark Hero |
| [GAME.md](GAME.md) | App, bản game, cửa sổ |
| [SANH.md](SANH.md), [BOTS.md](BOTS.md) | Sảnh, phòng, vào / thoát trận; máy |
| [KEYS.md](KEYS.md), [ITEMS.md](ITEMS.md), [DO_ROI.md](DO_ROI.md), [PETS.md](PETS.md), [CHARACTERS.md](CHARACTERS.md), [TUI_DO.md](TUI_DO.md) | Phím; vật phẩm; đồ rơi; pet; nhân vật; túi đồ |
| [KY_THUAT.md](KY_THUAT.md), [LOI_HAY_GAP.md](LOI_HAY_GAP.md), [QUYEN_MACOS.md](QUYEN_MACOS.md) | Kỹ thuật dùng lại; lỗi đã gặp; quyền macOS |
| [train/DANG_LAM.md](train/DANG_LAM.md), [train/GHI_CHU.md](train/GHI_CHU.md) | Bot nhìn ảnh (đã dừng) |

## Quy ước

- Tên file, khoá JSON, log, chú thích: **không dấu**. Chữ hiện cho người dùng: có dấu.
- Log `HH:MM:SS nội dung`, flush ngay. Dừng bằng SIGTERM / Ctrl+C; `finally` nhả phím, lưu file.
- Thông số để JSON / biến môi trường cạnh script; đường dẫn tính theo thư mục script.
- Tool mới phải có chế độ thử không bấm trước khi gửi phím / chuột thật.
