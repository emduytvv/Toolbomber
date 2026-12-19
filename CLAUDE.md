# BomberTool: tool tự động cho game "Sặc Nước Online" (macOS)

## Đang làm

- **[Bot_auto/](Bot_auto/README.md): bot tự chơi chỉ dùng DỮ LIỆU BỘ NHỚ game** (chỉ đọc, không ghi), viết lại thuật toán từ
  đầu, chỉ giữ tư duy. Đọc trước: [Bot_auto/TIEN_DO.md](Bot_auto/TIEN_DO.md) (tới đâu) và [Bot_auto/CHOT.md](Bot_auto/CHOT.md)
  (mọi điều người dùng chốt; điều mới thêm vào đó). Đang làm song song 2 não: săn boss
  Dark Hero / Super Fighter (BLUEE + xyztt) và chuyên nghiệp (HLM36); đích xa: chơi như người pro (PvP).
- `train/` (bot nhìn ảnh cũ) **đã dừng**, chỉ tham khảo tư duy: [train/DANG_LAM.md](train/DANG_LAM.md).
- Các tool khác (BOT 800, BOT 2000, cặp, treo, shop) tạm dừng: [CLAUDE_TOOL.md](CLAUDE_TOOL.md).
- Tool cũ `~/SacNuocAutoClick/`: chỉ đọc để dùng lại, **không sửa / xoá / di chuyển**; cần code thì chép sang BomberTool.
  Máy mới: [SETUP.md](SETUP.md) rồi [CHUYEN_MAY.md](CHUYEN_MAY.md).

## Người dùng

- Trả lời **tiếng Việt**. Cần hỏi thì đưa trắc nghiệm 2–4 đáp án. Thích **đơn giản** (một công tắc bật / tắt).
- Người dùng là người chơi pro: chỗ chưa rõ về cách chơi thì **hỏi**, nhưng **đọc ghi chú trước** (không hỏi lại cái đã ghi).
- **Tư duy trước, làm sau**: kỹ năng mới / đổi cách làm thì bàn + chốt tư duy vào file trước, người dùng duyệt rồi mới code.
- **Không tự commit git.** Đã chấp nhận rủi ro bị khoá nick. Vật phẩm rẻ: chọn cách nhanh nhất, không tiết kiệm đồ.
- Món ở phím 1–6 người dùng đổi tuỳ lúc: **không gán cứng**.

## An toàn

- Không tự chạy tool / script / binary khi người dùng chưa đồng ý. **Chạy trận thật: hỏi trước**, chạy nền.
- **Tool không chiếm chuột / bàn phím / màn hình của máy**: bấm chuột ngầm qua dylib, phím gửi thẳng vào PID game, chụp
  cửa sổ kể cả khi bị che. Không di chuột thật, không gửi sự kiện HID, không kéo cửa sổ game lên trước, không đổi bộ gõ.
- **Bộ nhớ game: CHỈ ĐỌC, KHÔNG BAO GIỜ GHI.** File dữ liệu game bị mã hoá: không bẻ khoá.
- Không bấm nút tắt game (764, 615). Không bấm THOÁT RA (717, 609) ở phòng chờ (đó là nút Tin nhắn).
- Túi đồ: **không bao giờ bấm `XÓA`**. Claude được **tự mua đồ (chỉ bằng vàng, không tiêu Xu), xếp / chỉnh ô đồ, không cần hỏi**
  (người dùng 19/12/2026); làm xong báo lại món, số lượng, vàng trước / sau.
- Mật khẩu nick không ghi vào .md / log, không gửi ra ngoài.

## Cách làm việc

- **Claude chính điều phối, giao việc cho agent** (chạy nền, việc độc lập thì song song): viết đề bài rõ (mục tiêu, file,
  luật an toàn, cách kiểm, bảo đọc ghi chú liên quan), đọc báo cáo, hỏi người dùng khi cần quyết, báo lại ngắn.
  - **Việc không phải code → Codex** `gpt-6.3-astra` (phân tích, nghiên cứu, ghi tài liệu không phải code;
    dùng tự do): `codex exec -m gpt-6.3-astra -c model_reasoning_effort="high" -s workspace-write -C ~/BomberTool --skip-git-repo-check -o <file> - < de_bai.txt`
    (đề bài để trong file, đưa qua stdin; chạy nền mà quên stdin thì Codex treo; sau ~30 s xem log có chạy thật không).
    Đề bài: chỉ đọc, không sửa .py / .json, không gửi phím / chuột, chỉ ghi đúng file được giao.
  - **Việc tư duy / thiết kế / viết code → agent Claude, LUÔN `model: "fable"` (Fable 5.2), `effort: "high"`** (người dùng chốt 19/12/2026;
    thay luật cũ mặc định `sonnet`). Áp cho agent tạo mới từ lúc đó.
  - **Codex PHÂN TÍCH, Claude TƯ DUY + CODE** (người dùng chốt lại 19/12/2026): Codex đọc trận ghi, video, số liệu rồi rút nhận xét;
    thiết kế tư duy / thuật toán não và viết code là Claude. Cần cắt ảnh / lấy số thì Claude viết script chuẩn bị sẵn cho Codex.
  - **VIỆC ĐỨT GIỮA CHỪNG THÌ NỐI TIẾP, KHÔNG LÀM LẠI TỪ ĐẦU, KHÔNG BỎ DỞ** (người dùng 19/12/2026, vì làm lại phí usage). Hết credits, tắt phiên, reset
    xong thì việc ĐẦU TIÊN là rà cái gì đang dở rồi nối:
    - Codex: `codex exec resume … <id phiên> -` (id ở dòng `session id:` đầu log; phiên lưu ở `~/.codex/sessions/`). Chạy Codex là phải lưu id ngay.
    - Agent Claude: SendMessage theo mã agent (bản ghi ở `~/.claude/projects/-Users-mai-ngx-BomberTool/<phiên>/subagents/agent-<mã>.jsonl`).
      Không nối được mới mở agent mới, và phải lấy phần dở từ bản ghi cũ giao cho nó.
    - Mã agent, id phiên, việc đang dở luôn ghi ở Bot_auto/TIEN_DO.md. Việc lâu chạy tách khỏi phiên (`Bot_auto/do_dac/chay_roi.py`).
  - **Codex hết usage → báo người dùng rồi ĐỢI họ đổi tài khoản**, Claude không làm thay phần phân tích (người dùng 19/12/2026 15:24, thay ý cũ); đổi xong
    thì nối tiếp phiên cũ. Claude không tự đăng xuất / đổi tài khoản.
  - **Review sau mỗi lô trận phải công tâm, tìm lỗi liên tục để sửa**, không đánh giá cho xong: người review khác người viết code, soi cả trận thắng
    (chi tiết: Bot_auto/CHOT.md mục 2). (người dùng 19/12/2026)
  - Song song thì không cho 2 bên sửa chung 1 file. Nhiều lệnh: viết script **bash** (zsh không tách chữ ở `set -- $x`).
- **Không tạo file `.bak`** (git giữ bản cũ).
- Thông tin **dùng chung** (giao diện, toạ độ, vật phẩm, máy, map, cơ chế, bộ nhớ…) ghi ngay vào file theo chủ đề; riêng
  một tool thì ghi trong thư mục tool đó. Admin hay sửa game: ghi kèm ngày đo, bản game, cỡ cửa sổ.
- **Gặp vấn đề tự tìm cách giải quyết**, rồi ghi cách làm (và điều đã thử không được) vào file hợp chủ đề.
- **Tool không đứng im**: cú bấm quan trọng phải kiểm lại và bấm lại, hỏng thì thử lại; dừng thì ghi lý do vào log.
- CLAUDE.md chỉ giữ ý chung, ngắn; chi tiết để file riêng và trỏ tới.

## Môi trường

- macOS 26, Apple Silicon. Game **3.0.1** (SDL, Mach-O C++). Cửa sổ gốc 800×632 (gồm thanh tiêu đề 32 px); máy này để
  1200×932: toạ độ / mẫu vẫn đo ở 800, `cap/phong.py` thu ảnh về 800 và nhân toạ độ bấm ×1,5. Chi tiết: [GAME.md](GAME.md).
- Python: `~/SacNuocAutoClick/.venv/bin/python` (opencv, numpy, pyobjc; không có Pillow).
- **Mở game bằng `~/BomberTool/dylib/mo_game.sh N`** (1 = HLM36, 2 = BLUEE): nạp dylib bấm chuột ngầm + socket đọc bộ nhớ.
  Game mở ngoài script thì không bấm / đọc được. Game tự cập nhật xong mở lại không có dylib: tắt và mở lại bằng script.
- Stage Manager phải tắt; tool chạy từ shell VS Code (quyền macOS cấp cho VS Code): [LOI_HAY_GAP.md](LOI_HAY_GAP.md),
  [QUYEN_MACOS.md](QUYEN_MACOS.md).
- 3 nick: **BLUEE** (Siêu Lucy), **HLM36** (Siêu Thiên Sứ), **xyztt** (Lucy, đi cùng BLUEE săn boss).

## File ghi chú

| File | Nội dung |
|---|---|
| [Bot_auto/](Bot_auto/README.md) | Bot đọc bộ nhớ: tiến độ, luật chốt, đọc bộ nhớ (`bo_nho/`), thiết kế, video tool người khác |
| [CO_CHE.md](CO_CHE.md), [DARK_HERO.md](DARK_HERO.md) | Cơ chế game (số đo mới, đúng hơn: [Bot_auto/do_dac/SO_DO.md](Bot_auto/do_dac/SO_DO.md)); map Dark Hero |
| [GAME.md](GAME.md) | App game, bản game, cỡ cửa sổ |
| [SANH.md](SANH.md), [BOTS.md](BOTS.md) | Kênh, sảnh, tạo phòng Đấu trường, thêm / đá máy, phòng chờ, thoát trận; máy: level, số dame để chết |
| [KEYS.md](KEYS.md), [ITEMS.md](ITEMS.md), [DO_ROI.md](DO_ROI.md), [PETS.md](PETS.md), [CHARACTERS.md](CHARACTERS.md), [TUI_DO.md](TUI_DO.md) | Phím tắt; vật phẩm; đồ rơi từ thùng; pet; chỉ số nhân vật; túi đồ, ô đồ mang vào trận |
| [KY_THUAT.md](KY_THUAT.md), [LOI_HAY_GAP.md](LOI_HAY_GAP.md), [QUYEN_MACOS.md](QUYEN_MACOS.md) | Kỹ thuật dùng lại (cửa sổ, chụp, dylib, phím); lỗi đã gặp; quyền macOS |
| [train/DANG_LAM.md](train/DANG_LAM.md), [train/GHI_CHU.md](train/GHI_CHU.md) | Bot nhìn ảnh cũ (đã dừng): tiến độ cũ, sổ tay kỹ thuật |
| [CLAUDE_TOOL.md](CLAUDE_TOOL.md) | Tool tạm dừng: BOT 800, BOT 2000, cặp, treo + shop |

## Quy ước

- Tên file, thư mục, khoá JSON, log, chú thích: tiếng Việt không dấu. Chữ hiện cho người dùng: có dấu.
- Log dạng `HH:MM:SS nội dung`, flush ngay. Dừng bằng SIGTERM / Ctrl+C; `finally` luôn nhả phím, lưu file.
- Thông số chỉnh được để JSON / biến môi trường cạnh script. Đường dẫn tính theo thư mục script.
- Tool mới phải có cách thử không bấm (chỉ đọc / chỉ nhìn) trước khi gửi phím / chuột thật.
