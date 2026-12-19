# Kỹ thuật đã chạy được, tool cũ, môi trường

Chuyển từ CLAUDE.md ngày 15/12/2026. Dùng lại khi viết tool mới: **chép** code sang BomberTool, không import / sửa
tool cũ `~/SacNuocAutoClick/`.

## Kỹ thuật đã chạy được (dùng lại)

**Tìm cửa sổ:** `CGWindowListCopyWindowInfo(kCGWindowListOptionAll, kCGNullWindowID)`, lọc `kCGWindowOwnerPID == pid`
và `kCGWindowLayer == 0`, bỏ cửa sổ cao ≤ 30 px (thanh phụ), lấy cửa sổ diện tích lớn nhất → `kCGWindowNumber`.

**Chụp (cửa sổ bị che vẫn chụp được, thu nhỏ thì không):**
- Nhanh, trong tiến trình (autobot, 15 fps): `CGWindowListCreateImage(CGRectNull, kCGWindowListOptionIncludingWindow,
  wid, kCGWindowImageBoundsIgnoreFraming | kCGWindowImageNominalResolution)` → numpy BGR qua
  `CGDataProviderCopyData`, nhớ cắt theo `bytesPerRow`. API này Apple đã deprecated (ScreenCaptureKit thay thế),
  gọi từ PyObjC vẫn chạy.
- Chậm (1,3–2,5 s một lần): `screencapture -x -o -l WID file.png`. Chụp chậm làm lỡ mốc đồng hồ.

**Bấm chuột ngầm (chỉ có cách này):** dylib trong tiến trình game. Đổi toạ độ sang AppKit (gốc dưới-trái):
`y_appkit = frame.height - Y`. Gửi `mouseMoved` thẳng vào `contentView` **trước** (SDL lấy vị trí bấm từ lần di
chuột cuối), rồi `LeftMouseDown` qua `[w sendEvent:]`, 60 ms sau `LeftMouseUp`. **Không** đưa qua hàng đợi sự kiện
(bị lệch toạ độ). Điều khiển từ ngoài bằng file lệnh (`command.txt` / `commandN.txt`, xoá file = dừng).

**Phím:** có hai đường, tác dụng khác nhau:
- Ngầm theo PID: `CGEvent(keyboardEventSource: CGEventSource(stateID: .privateState), virtualKey:, keyDown:)
  .postToPid(pid)`. Đây là cách `bomb.py`, `hang.py`, `macro.py` dùng (11/2026, bản 2.8.x).
- HID thật: `CGEventPost(kCGHIDEventTap, …)`, chỉ ăn khi game ở trước và giữ bàn phím. `autobot.py` (12/2026, bản
  2.9.6) ghi rằng phím đi / bom / đồ gửi theo PID **bị game bỏ qua, chỉ F5 ăn**. Nên autobot kéo game lên bằng
  `osascript` System Events `set frontmost of (first process whose unix id is PID) to true`
  (`NSRunningApplication.activate` không trao bàn phím). Khi mất bàn phím thì autobot không nhấn phím nào.
- **Chưa rõ** postToPid còn ăn với Space/mũi tên ở 2.9.6 không: thử lại trước khi dựa vào.
- Mã phím Mac: ← 123, → 124, ↓ 125, ↑ 126, Space 49, F5 96, 1–6 = 18 19 20 21 23 22, A 0, S 1, D 2, W 13.

**Đọc đồng hồ 7 đoạn** (không dùng OCR: Vision đọc sai font này; đúng 100% trên ~85 khung): xem `clock.py`. Bên trong
hộp đồng hồ, các chữ số bắt đầu ở x = 17, 47, 89, 119, y = 20, mỗi số 25×34. Đoạn được tính là sáng nếu một pixel
trong vùng 3×3 quanh điểm giữa đoạn có R > 180 và B < 90. Bỏ qua dấu `:` vì nó nhấp nháy.

**Nhận diện (autobot, BGR/HSV OpenCV):**
- Trạng thái màn: trung bình màu vùng `(860,800)-(960,830)` (nút BẮT ĐẦU cam → `room`); vùng `(990,885)-(1150,915)`
  xanh (nút THOÁT RA) → trận; độ sáng V giữa bàn > 160 là `fight`, tối hơn là `result`.
- Mình: mask trắng (HSV V ≥ 225, S ≤ 60) + `matchTemplate(TM_CCOEFF_NORMED)` với `arrow.png`, ngưỡng 0,6, chân =
  mũi tên + 125 px; trừ điểm theo khoảng cách tới vị trí cũ để khỏi nhảy.
- Bot: HSV `[27,120,60]–[48,255,235]`, open + dilate, thành phần lớn nhất ≥ 600 px.
- Bom / tia nước / bóng: HSV xanh `[88,90,140]–[112,255,255]`, **trừ nền xanh sẵn có của map** (baseline chụp
  đầu trận). Ô có bom khi ≥ 22% ô là xanh; dính bóng khi ≥ 62% vòng tròn r = 40 quanh thân, phải thấy 2 khung liền.
- Thùng: dải trên của ô, R ≥ 245, B < 75, G trong 124–147 (thùng cam) hoặc 198–230 (thùng vàng).
- Số đồ: so mẫu `so_0..3` trên mask vàng, ngưỡng 0,75. Toàn bộ ngưỡng nằm ở `autobot.json` mục `nhan_dien`.
- Kiểm offline: `.venv/bin/python autobot.py debug ANH.png` vẽ lưới, ME, BOT, bom ra `autobot_debug.png`.

**Macro** (`macro.py`): file JSON `{"trigger": 80, "sync": bool, "events": [["k", giây, VK, scan, ext, nhấn, (tab)],
["c", giây, x, y]]}`. Phím lưu bằng **mã VK Windows**, để file dùng chung với tool Windows ("ToolGhiPhim"); có
bảng `VK2MAC` / `MAC2VK`. Cột 7 `tab` (0 chủ / 1 phụ) chỉ có ở macro cặp. Sự kiện `"c"` (click BẮT ĐẦU) phát thành
F5. Phát bằng một tiến trình `key stream` (đỡ tốn mỗi phím một tiến trình), chờ bằng `perf_counter`. Kết thúc
hoặc bị huỷ thì nhả mọi phím đang giữ. Khi `sync` = 1, mỗi lần phát bắt đầu lúc đồng hồ chuyển sang `trigger`.

**Tắt tiếng:** interpose `AudioQueueEnqueueBuffer` (section `__DATA,__interpose`), đặt `kAudioQueueParam_Volume`
theo file `mute`; kết quả ghi ra `/tmp/sacnuoc_am_luong_<pid>`.

**Dylib mới (14/12/2026)** (`autoclick.m`, bản cũ `autoclick.m.bak_20261214` và `autoclick.dylib.bak_20261214`):
- Nhịp đọc file 0,05 s (trước 0,2 s).
- Có thêm lệnh **`X Y 1lan`**: dylib bấm 1 lần rồi tự xoá file. Game đứng hình thì lệnh nằm chờ, không mất. Hai
  lệnh `1lan` cách nhau ≥ 0,1 s. Lệnh cũ `X Y GIAY` (bấm lặp) giữ nguyên.
- Lúc nạp, dylib ghi `/tmp/sacnuoc_autoclick_<pid>` (nội dung `1lan`). `click()` trong `macro.py` thấy file này
  thì dùng `1lan` và chờ file lệnh biến mất (thường < 0,07 s). Không thấy thì bấm kiểu cũ.
- Muốn dùng dylib mới thì phải mở lại game bằng `autoclick.sh 1 start` (game tự đăng nhập, vào màn chọn kênh;
  người dùng ở Tự do – Kênh 6, nút Kênh 6 ở (676, 442)).
- Tạo phòng từ 3,4 s còn **1,5–1,6 s**.

**Dylib BomberTool (15/12/2026, `~/BomberTool/dylib/`): bản chép của dylib trên, thêm CHUỘT PHẢI.** Nên mở game bằng bản này:
- Mở game: `~/BomberTool/dylib/mo_game.sh [N]` (thay `autoclick.sh [N] start`). File lệnh giữ chỗ cũ
  (`~/SacNuocAutoClick/command.txt`) nên app SacNuocTool và các tool cũ dùng như trước. Nút "＋ Mở thêm 1 tab game" của app
  gọi `mo_game.sh` từ 15/12/2026; đã có tab thì app xoá trắng `session.txt` trước (xem SANH.md).
- Lệnh `X Y 1lan phai` = bấm phải 1 lần. Dylib ghi `/tmp/sacnuoc_autoclick_<pid>` = `1lan phai`. Python:
  `chuot.phai(cmd, x, y)`, `chuot.co_phai(pid)` trong `~/BomberTool/dylib/chuot.py`.
- **Bài học:** `[NSEvent mouseEventWithType:NSEventTypeRightMouseDown …]` tạo sự kiện có `buttonNumber = 0`, SDL hiểu
  là chuột trái (game không hiện menu). Sửa: chép qua `CGEvent`, đặt `kCGMouseEventButtonNumber = 1`, đổi lại `NSEvent`.
- Lệnh `go HEX` (15/12/2026) = đưa chuỗi UTF-8 thẳng vào ô nhận chữ của SDL (`insertText:replacementRange:` trên
  `SDLTranslatorResponder`), bỏ qua bộ gõ macOS. Ô đó có lúc không gắn vào cửa sổ (firstResponder là `SDLWindow`), nên
  dylib móc `insertText` của lớp này để bắt lấy ô mỗi khi SDL nhận chữ; tool gõ trước 1–2 phím thật để bắt. Gỡ lỗi:
  `/tmp/sacnuoc_go_<pid>` ghi lớp của firstResponder / ô dùng. Python: `chuot.go_chu(cmd, text)`, `chuot.co_go(pid)`.
  File chạy game đã bỏ tên hàm (`nm` không có `SDL_StartTextInput`), không gọi thẳng hàm SDL được.
- Lệnh `di X Y` (15/12/2026) = chỉ di chuột tới (X, Y), không bấm (`mouseMoved` vào `contentView` như lúc bấm), rồi
  xoá file. Con trỏ của game (mũi tên xanh SDL vẽ) đứng ở chỗ di chuột cuối, tức cú bấm cuối của tool, và có lúc che
  nhân vật. BOT 2000 dời nó về (500, 45) (dải tối trên cùng, không có nút) trước mỗi F5. Dylib ghi thêm chữ `di` vào
  `/tmp/sacnuoc_autoclick_<pid>`. Python: `chuot.di(cmd, x, y)`, `chuot.co_di(pid)`. **Phải kiểm `co_di` trước:**
  dylib cũ đọc `di X Y` thành lệnh bấm lặp `X Y GIAY`.
- `mo_game.sh` luôn mở bằng `open -n` (mở thêm được kể cả khi đang có tab khác); chỉ chặn nếu bản N đang chạy.
- **Sửa lỗi văng `TypeText` (15/12/2026, build 14:13):** `gField` (ô nhận chữ bắt ở `MyInsert`) không retain; game dựng lại
  ô (Backspace vào ô mật khẩu trống) thì ô cũ bị giải phóng, lệnh `go` sau đó gửi vào con trỏ treo → SIGSEGV
  (`objc_msgSend` trong `TypeText`). File build **không ARC** (có `#error` nếu bật `-fobjc-arc`): `MyInsert` `retain` ô mới,
  `release` ô cũ. `TypeText` thử firstResponder → cây view → (`fieldEditor:NO` nếu đúng lớp SDL) → `gField`. Hook
  `insertText` cài lười ở `CaiMoc` (mỗi nhịp tới khi móc được; trạng thái ở `/tmp/sacnuoc_moc_<pid>`), vì tab thử đầu (bản 14:08) có
  `gField` rỗng, `go` không vào chữ (nghi lớp `SDLTranslatorResponder` chưa có lúc Init; chưa xác nhận). Lệnh / giao thức / file `/tmp/sacnuoc_autoclick_<pid>`
  giữ nguyên. Build: lệnh `clang -dynamiclib -arch arm64 -arch x86_64 -framework AppKit -framework AudioToolbox` ra file tạm
  rồi `mv` đè (inode mới, tab đang chạy vẫn map bản cũ). **Tab đang chạy giữ dylib cũ tới khi mở lại** (hiện 10956 HLM36,
  11072 BLUEE). Gỡ lỗi `go`: `/tmp/sacnuoc_go_<pid>` có thêm `nguon=` (first / cay_view / field_editor / gField / khong_co_o).
- Dylib chỉ nạp lúc mở game: sửa dylib xong phải tắt game và mở lại. Mở lại có thể dừng ở màn chọn kênh (xem SANH.md).

## Tool cũ (`~/SacNuocAutoClick/`)

| File | Làm gì | Kỹ thuật chính |
|---|---|---|
| `SacNuocTool.swift` → `SacNuocTool.app` | Bảng điều khiển SwiftUI: công tắc BẬT TOOL, danh sách game tự làm mới 2 s, kiểu treo **BOT 800** (14/12/2026: `bot800.json` + `--spawn --taophong`, đánh máy Đấu loại 2 liên tục), **Macro** (phát `macro_gan_nhat.json`, nghỉ giữa các lần, không tự tạo phòng) và **Cặp 2 tab**; BẬT TOOL chạy theo mục BOT 800 / Macro chọn gần nhất (`playMode`, nhớ qua lần mở sau). Tắt tiếng, nhật ký. Build bằng Command Line Tools: SDK mới biến `@State` thành macro mà không có plugin, nên trạng thái để trong `Model` (`@Published`), đừng dùng `@State`. Ngày 14/12/2026 đã gỡ 3 kiểu Đặt bom / Chạy vòng chạm nhau / Đánh bot khỏi app vì người dùng không dùng nữa. Các script `bomb.py`, `hang.py`, `loop.sh`, `autobot.py` không còn được app gọi, chỉ để tham khảo. | Chạy các script Python làm tiến trình con, đọc stdout vào nhật ký; dừng bằng `terminate` + `pkill -f`; cờ `--on`, `--cap CHỦ PHỤ...` |
| `build_app.sh` | Build `.app` | `swiftc -parse-as-library -O`, tự viết Info.plist, `codesign -s -` |
| `autoclick.m` → `autoclick.dylib` | Bấm chuột **ngầm** trong game (không chiếm chuột thật) + tắt tiếng | Nạp vào game bằng `DYLD_INSERT_LIBRARIES`; NSTimer 0,05 s (bản 14/12/2026, trước 0,2 s) đọc file lệnh `"X Y GIAY"` hoặc `"X Y 1lan"`; tạo `NSEvent` rồi giao thẳng cho `NSWindow`; interpose `AudioQueueEnqueueBuffer` để chỉnh âm lượng |
| `autoclick.sh` | `[N] start` mở bản N kèm dylib; `[N] click X Y [S]`; `[N] stop` | `open [-n] --env DYLD_INSERT_LIBRARIES=… --env AUTOCLICK_FILE=… --env SDL_MOUSE_FOCUS_CLICKTHROUGH=1 -a …` |
| `winid.swift` → `winid` | In số cửa sổ chính của PID | `CGWindowListCopyWindowInfo`, lấy cửa sổ layer 0 lớn nhất |
| `key.swift` → `key` | Gửi phím vào PID: `key PID CODE MS`, `arrows`, `tap MS`, `stream` (stdin `PID CODE 1/0`) | `CGEvent(keyboardEventSource: .privateState).postToPid` |
| `keyrec.swift` → `keyrec` | Nghe phím người chơi bấm vào các PID, in `STT CODE 1/0` | `CGEvent.tapCreate(.cgAnnotatedSessionEventTap, listenOnly)`, lọc theo `eventTargetUnixProcessID`, bỏ autorepeat |
| `clock.py` | Đọc đồng hồ 7 đoạn → số giây / `None` / `False` (không chụp được) | `winid` + `screencapture -x -o -l WID`, kiểm từng đoạn có sáng vàng (R > 180, B < 90) |
| `bomb.py AT PID…` | Mỗi round: đầu round mỗi nick đi 1 hướng 1 s, tới mốc AT mọi nick đặt bom | Đọc đồng hồ PID đầu, gửi phím bằng `key` |
| `hang.py` | Chế độ cũ "lây zombie": 2 nick chạy vòng ngoài ngược chiều | Độ tối màn (phòng ~100, trận ~30) + so ảnh đồng hồ với `timer_0130.png` |
| `loop.sh PID cw\|ccw [MS]` | Chạy vòng mù bằng mũi tên | Gọi `key` lặp |
| `macro.py` | `rec`: ghi phím một nick (hoặc cặp chủ/phụ); `play`/`cap`: phát lặp vào nhiều nick | `keyrec` để ghi, `key stream` để phát; đồng bộ round theo đồng hồ (tuỳ chọn) |
| `autobot.py` + `autobot.json` | Đánh bot map **PangLand 13** N trận: bẫy chuột → đinh + bom + khiên, né bom, nhảy qua thùng | Quartz chụp trong tiến trình, OpenCV (template + HSV), BFS / Dijkstra trên lưới; phím qua HID tap |
| `HANDOFF_WINDOWS.md` | Ghi chú bàn giao để làm lại tool trên Windows: sự thật về game, toạ độ, thuật toán đồng hồ, lỗi chưa giải | |

Dữ liệu: `autobot_mau/` (mẫu: `arrow.png` 38×36 mũi tên trên đầu nhân vật mình, `so_0..3.png` 7×11 chữ số số
lượng đồ, `test/` vài khung thử như `room.png`); `autobot_log/` (`HHMMSS_<tag>.png` với tag `tran`,
`bay_chuot`, `dinh_bong_khien`, `ket_qua`, cùng `vet.txt` vết từng khung); `ban_ghi/` (macro);
`shot_<pid>.png` (ảnh chụp tạm của `clock.py`, ghi đè liên tục); `autobot_debug.png` (đầu ra lệnh `debug`).

## Build / chạy tool cũ (tham khảo, đừng tự chạy)

```sh
cd ~/SacNuocAutoClick
./build_app.sh                                    # -> SacNuocTool.app
clang -dynamiclib -arch arm64 -arch x86_64 -framework AppKit -framework AudioToolbox autoclick.m -o autoclick.dylib
swiftc -O key.swift -o key                        # tương tự keyrec, winid (lệnh chính xác không ghi lại; đây là suy ra)
/usr/bin/python3 bomb.py 74 PID_CHU PID2 ...      # 74 = 01:14
/usr/bin/python3 macro.py rec|play|cap ...        # xem docstring
.venv/bin/python autobot.py run PID SO_TRAN [--thu] [--ghi-anh]   # --thu: chỉ in quyết định, không bấm
```

## Môi trường

- macOS 26.6.2, Apple Silicon (arm64). Swift 6.3.2 (Command Line Tools), `swiftc` có sẵn.
- Python hệ thống `/usr/bin/python3` = 3.9.6; Pillow 11.3 nằm ở user site-packages. Các script dùng PIL
  (`bomb.py`, `clock.py`, `hang.py`, `macro.py`) chạy bằng python này.
- `~/SacNuocAutoClick/.venv`: Python 3.9.6, có `opencv-python`, `numpy 2.0.2`, `pyobjc 11.1`
  (Quartz, AppKit, ApplicationServices, CoreText), `pynput 1.8.2` (cài nhưng không file nào dùng). **Không có
  Pillow.** `autobot.py` chạy bằng `.venv/bin/python`. BomberTool chưa có venv riêng.
## Quy ước chi tiết (tool cũ)

- Tên file, thư mục, khoá JSON, log và chú thích bằng **tiếng Việt không dấu**: `ban_ghi` (bản ghi), `autobot_mau`
  (mẫu), `*_gan_nhat.json` (gần nhất = tự lưu lần cuối), `cap_` (cặp 2 tab), khoá `so_luong`, `nhan_dien`,
  `ne_bom`, `cho_…` (chờ). Chuỗi hiển thị cho người dùng thì có dấu.
- Tên bản ghi: `ban_ghi/[cap_]YYYYMMDD_HHMMSS_<độ dài>s.json`. Mỗi lần ghi đều giữ lại bản cũ, không ghi đè.
- Thông số chỉnh được để trong JSON cạnh script (`autobot.json`). Nếu thiếu thì script tự tạo từ `DEFAULT_CFG`,
  và mỗi mục chỉ ghi đè các khoá có trong file.
- Script in log dạng `HH:MM:SS nội dung` (flush ngay) ra stdout để bảng điều khiển hiển thị. Dừng bằng SIGTERM
  hoặc Ctrl+C, và trong `finally` luôn nhả phím, lưu file.
- PID đầu tiên trong danh sách là bản "chủ" (bản đọc đồng hồ / bấm BẮT ĐẦU).
- Đường dẫn tính theo thư mục của script (`os.path.dirname(__file__)`, `${0:A:h}`). Riêng `SacNuocTool.swift`
  ghi cứng `~/SacNuocAutoClick`.

## Khi viết tool mới trong BomberTool

- Dùng lại kỹ thuật ở trên thay vì làm lại từ đầu. Nếu cần chép code thì **chép sang** BomberTool. Đừng import
  từ đường dẫn tool cũ hay sửa tool cũ.
- Ưu tiên chụp trong tiến trình (Quartz / ScreenCaptureKit) thay vì `screencapture`. Luôn kiểm ảnh đúng
  1200×932 trước khi dùng toạ độ cố định.
- Toạ độ trong tool cũ đo trên 2.8.x–2.9.6. Kiểm lại trên ảnh chụp mới trước khi tin.
- Trước khi gửi phím thật, có chế độ "chỉ nhìn, không bấm" (như `--thu`) và lệnh debug trên ảnh tĩnh.
