# Cài BomberTool trên một máy Mac mới

Đây là hướng dẫn chuyển việc làm tool sang một máy Mac **chưa có gì**: chưa có VS Code, chưa có game, chưa có
tool. Phần 1 do **người dùng** làm, phần 2 do **agent Claude** trên máy mới làm.

Máy cũ lúc đóng gói: macOS 26.6.2, Apple Silicon (arm64), Command Line Tools (Swift 6.3.2), Python
`/usr/bin/python3` 3.9.6, VS Code với extension Claude Code.

## Gói chuyển máy

File `BomberTool_chuyen_may.zip` được tạo trên Desktop của máy cũ (bản mới nhất 15/12/2026, ~1,2 GB, người dùng gửi qua
drive). Giải nén ra 3 thứ. **Sau khi cài xong theo phần 2, đọc [CHUYEN_MAY.md](CHUYEN_MAY.md) để khôi phục trí nhớ Claude và
train tiếp.**

| Thứ | Đặt ở máy mới | Ghi chú |
|---|---|---|
| `BomberTool/` | `~/BomberTool` | Repo này: CLAUDE.md (việc đang làm: train né) và các file ghi chú (*.md, mục lục ở CLAUDE.md mục File ghi chú); tool tạm dừng: CLAUDE_TOOL.md |
| `SacNuocAutoClick/` | `~/SacNuocAutoClick` | App tool đang dùng (`SacNuocTool.app`: Macro có nhận diện spawn trên/dưới, Cặp 2 tab) cùng `macro.py`, kèm các script cũ để tham khảo. Phải đúng tên và vị trí này vì `SacNuocTool.swift` ghi cứng `~/SacNuocAutoClick`. |
| `SacNuocOnline.app` | `/Applications` | Game bản 2.9.6 (dự phòng). |

Bản 15/12/2026 có thêm: ảnh ghi trận `BomberTool/train/du_lieu/ghi` (~1 GB), **`BomberTool/treo/tai_khoan.json` (mật khẩu
nick – người dùng chọn gửi kèm; đừng chia sẻ file zip)**, `.git` cục bộ của 2 thư mục.

Không mang theo:
- `.venv`: phải tạo lại trên máy mới.
- `BomberTool/bot2000/log/` (18 GB log BOT 2000), `autobot_log/` (ảnh debug cũ), ảnh vẽ `train/kiem_tra/ve/`.

## Phần 1: người dùng tự làm

1. Lấy `BomberTool_chuyen_may.zip` qua **iCloud**, vì 2 máy dùng chung iCloud. File đã nằm trong **iCloud Drive →
   Desktop**. Nếu máy mới cũng bật đồng bộ Desktop & Documents thì file hiện thẳng trên Desktop.
   Chờ file tải xong (không còn biểu tượng đám mây) rồi kéo ra ngoài iCloud, ví dụ vào Downloads, và nhấp đúp để
   giải nén.
2. Đặt các thứ vào đúng chỗ:
   - Mở thư mục nhà bằng Finder → `⇧⌘H`.
   - Kéo `BomberTool` và `SacNuocAutoClick` vào thư mục nhà.
   - Kéo `SacNuocOnline.app` vào **Applications**. Cũng có thể tải game bản mới nhất ở trang chủ
     `https://boomviet.com/client/`. Link này lấy từ trong file game, chưa mở thử.
3. Cài **VS Code** từ `https://code.visualstudio.com/`, kéo vào Applications, rồi mở lên.
4. Trong VS Code, bấm `⇧⌘X` (Extensions), tìm **Claude Code** của nhà phát hành **Anthropic**, bấm Install, rồi
   đăng nhập tài khoản Claude.
5. Vào **File → Open Folder…** và chọn `~/BomberTool`. Mở Claude Code rồi gõ:
   `Đọc SETUP.md rồi cài đặt theo phần 2`.
6. Khi agent nhờ, bạn tự làm các việc sau:
   - bấm **Install** ở hộp thoại Command Line Tools;
   - bật quyền trong **System Settings**;
   - đăng nhập game.
   Agent không được nhập mật khẩu game.

## Phần 2: agent làm (theo thứ tự)

Nguyên tắc: **không** chạy tool cũ và **không** gửi click hay phím vào game trong lúc cài. Chỉ được chụp màn
hình để kiểm tra.

### 2.1 Kiểm tra máy và file

```sh
sw_vers; uname -m
ls ~/BomberTool ~/SacNuocAutoClick /Applications/SacNuocOnline.app
```

Nếu thiếu thứ gì thì dừng lại và hỏi người dùng xem đã đặt đúng chỗ ở bước 1.2 chưa.

### 2.2 Command Line Tools (cho swiftc, clang, git, /usr/bin/python3)

```sh
xcode-select -p || xcode-select --install
```

Lệnh `--install` mở một hộp thoại. Người dùng bấm Install rồi chờ vài phút. Xong thì kiểm tra:

```sh
swiftc --version && /usr/bin/python3 --version
```

### 2.3 Gỡ cờ cách ly cho các app chép qua zip

App chép qua zip hoặc AirDrop sẽ bị gắn cờ cách ly. Game và tool cũ đều ký ad-hoc, nên Gatekeeper sẽ chặn mở.
Gỡ cờ bằng:

```sh
xattr -dr com.apple.quarantine /Applications/SacNuocOnline.app ~/SacNuocAutoClick
```

Bỏ qua bước này nếu người dùng tải game từ trang chủ và game mở được bình thường.

### 2.4 Python cho tool mới

```sh
cd ~/BomberTool
/usr/bin/python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install numpy opencv-python pillow pyobjc-framework-Quartz pyobjc-framework-Cocoa pyobjc-framework-ApplicationServices
.venv/bin/python -c "import cv2, numpy, PIL, Quartz, AppKit; print('ok')"
```

Phiên bản trên máy cũ để đối chiếu: numpy 2.0.2, opencv-python 5.1.0.95, pyobjc 11.1, pillow 11.3.0. Python 3.9
không cài được numpy mới hơn 2.0.x. Pip tự chọn bản hợp lệ.

**Bắt buộc:** app tool (Macro có nhận diện spawn) chạy `macro.py` bằng `~/SacNuocAutoClick/.venv/bin/python`.

```sh
cd ~/SacNuocAutoClick && /usr/bin/python3 -m venv .venv
.venv/bin/pip install numpy opencv-python pyobjc-framework-Quartz pyobjc-framework-Cocoa pyobjc-framework-ApplicationServices
.venv/bin/python macro.py test && /usr/bin/python3 macro.py test      # cả hai phải in "ok"
/usr/bin/python3 -m pip install --user pillow   # chỉ cần cho script cũ dùng PIL (clock.py khi sync, bomb.py, hang.py)
```

### 2.5 Binary của tool cũ

`key`, `keyrec` và `winid` được build cho **arm64**. `autoclick.dylib` là universal. Nếu `uname -m` ra `x86_64`
(máy Intel) thì build lại:

```sh
cd ~/SacNuocAutoClick
for f in key keyrec winid; do swiftc -O $f.swift -o $f; done
./build_app.sh
```

### 2.6 Quyền macOS (người dùng bật, agent mở sẵn trang cài đặt)

```sh
open "x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture"   # Ghi màn hình
open "x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility"   # Trợ năng
open "x-apple.systempreferences:com.apple.preference.security?Privacy_ListenEvent"     # Theo dõi đầu vào
```

- Ở cả 3 trang, bật cho **Visual Studio Code**. Nếu chạy lệnh trong Terminal riêng thì bật thêm cho Terminal.
  Sau đó **thoát hẳn VS Code (⌘Q) và mở lại** thì quyền mới có hiệu lực.
- **Automation → System Events:** lần đầu chạy `osascript` kéo game lên trước, macOS sẽ hỏi. Người dùng bấm OK.
- Mọi quyền đều cấp cho **VS Code**. Tool và app tool cũ phải **chạy từ shell trong VS Code** thì mới được dùng các
  quyền đó. Không mở bằng `open` hay nhấp đúp trong Finder. Lệnh mở app tool xem [QUYEN_MACOS.md](QUYEN_MACOS.md).

- **Stage Manager phải tắt:** chạy `defaults read com.apple.WindowManager GloballyEnabled`; nếu ra 1 thì hỏi người dùng rồi tắt
  bằng `defaults write com.apple.WindowManager GloballyEnabled -bool false` (bật thì tab game nằm sau bị đẩy ra dải bên, tool không chụp được; xem LOI_HAY_GAP.md).

### 2.7 Kiểm tra với game

1. Người dùng mở game và đăng nhập.
2. Agent viết một script nhỏ chụp riêng cửa sổ game, dùng `.venv/bin/python` và `CGWindowListCreateImage` với cờ
   `kCGWindowImageNominalResolution`. Cách làm xem [KY_THUAT.md](KY_THUAT.md).
3. Ảnh phải là **800×632** (game 800x600) hoặc **1200×932** (game 1200x900, máy màn to) và không bị đen. Nếu ảnh đen
   thì quyền Ghi màn hình chưa bật hoặc VS Code chưa được mở lại. Cỡ do người dùng chọn trong Cài đặt game; tool
   train / cặp nhận cả 2 cỡ (CLAUDE.md mục Môi trường), các tool khác hiện chỉ chạy ở 800×632.
4. Chỉ chụp. Không click, không gửi phím.

### 2.8 Mở app tool (từ shell trong VS Code, KHÔNG dùng `open`)

```sh
cd ~/SacNuocAutoClick && nohup ./SacNuocTool.app/Contents/MacOS/SacNuocTool >/dev/null 2>&1 & disown
```

Người dùng tự bật **BẬT TOOL**. Agent chỉ mở app, không tự bật.

### 2.9 Xong

Báo cho người dùng biết bước nào xong, bước nào còn thiếu. Trước khi làm tool mới, đọc lại
[CLAUDE.md](CLAUDE.md), [ITEMS.md](ITEMS.md), [CHARACTERS.md](CHARACTERS.md) và [KEYS.md](KEYS.md); làm lại tool đang tạm
dừng (BOT 800, BOT 2000, cặp, treo) thì đọc [CLAUDE_TOOL.md](CLAUDE_TOOL.md).

## Ghi chú

- Chuyển máy 15/12/2026: 1 file zip qua drive (không GitHub), mỗi thư mục có `.git` cục bộ – xem
  [CHUYEN_MAY.md](CHUYEN_MAY.md). Vẫn **không tự commit** khi người dùng chưa bảo.
- Mọi đường dẫn trong các file .md đều viết dạng `~/…`, nên tên user trên máy mới khác cũng không sao.
- Toạ độ, ngưỡng màu và phím trong tài liệu đo trên game 2.9.6. Nếu máy mới tải bản game mới hơn thì kiểm lại
  trên ảnh chụp trước khi tin.
