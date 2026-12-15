# Quyền macOS

Chuyển từ CLAUDE.md ngày 15/12/2026.

## Quyền macOS

**Quan trọng: mọi quyền đều được cấp cho Visual Studio Code, không cấp cho từng tool.** macOS tính quyền theo app
"chịu trách nhiệm" (responsible process) của tiến trình. Vì vậy tool và app tool phải được **chạy từ shell trong
VS Code** thì mới dùng được quyền của VS Code.

- Mở app tool: **đừng dùng `open SacNuocTool.app`**. Lệnh `open` đi qua LaunchServices, nên app tự chịu trách
  nhiệm cho chính nó. App chưa được cấp quyền nên `keyrec` báo `ERR … thiếu quyền Theo dõi đầu vào` và bấm GHI là
  tắt ngay. Lỗi này đã gặp ngày 14/12/2026.
- Cách đúng là chạy thẳng file binary từ shell trong VS Code:
  ```sh
  osascript -e 'tell application id "local.sacnuoc.tool" to quit'   # tắt bản đang chạy (nếu có)
  cd ~/SacNuocAutoClick && nohup ./SacNuocTool.app/Contents/MacOS/SacNuocTool >/dev/null 2>&1 & disown
  ```
- Kiểm tra app nào đang chịu trách nhiệm cho tiến trình: gọi
  `responsibility_get_pid_responsible_for_pid(pid)` trong `/usr/lib/libSystem.B.dylib` (gọi được qua ctypes).
  Kết quả phải là `Visual Studio Code.app`.
- Tool mới trong BomberTool cũng chạy theo cách này: chạy từ terminal hoặc shell của VS Code, không đóng gói thành
  `.app` rồi mở bằng Finder. Nếu muốn mở bằng Finder thì phải cấp quyền riêng cho app đó. App ký ad-hoc, nên mỗi
  lần build lại có thể mất quyền.

- **Theo dõi đầu vào (Input Monitoring):** `keyrec` (event tap) cần, nếu thiếu thì in `ERR …`. Quyền tính cho app
  chạy lệnh (terminal / VS Code).
- **Ghi màn hình (Screen Recording):** cần để chụp cửa sổ game (`screencapture -l`, `CGWindowListCreateImage`).
  Code cũ không ghi rõ, đây là yêu cầu chuẩn của macOS.
- **Trợ năng (Accessibility):** thường cần cho `CGEventPost` / `postToPid`. Code cũ không ghi rõ.
- **Automation → System Events:** cần cho lệnh `osascript` kéo game lên.
