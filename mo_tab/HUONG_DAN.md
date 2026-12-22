# Mở Tab Game: hướng dẫn

App nhỏ chỉ có một việc: **mở thêm tab game "Sặc Nước Online"** (mỗi tab đăng nhập một nick).
Cần máy đã cài sẵn game (`/Applications/SacNuocOnline.app`). Không cần cài gì khác.

## 1. Giải nén

1. Chép file `MoTabGame.zip` sang máy.
2. Bấm đúp vào file zip: macOS tự giải nén ra app **Mở Tab Game**.
3. Kéo app ra Desktop (hoặc để chỗ nào dễ thấy cũng được).

## 2. Lần đầu mở: macOS có thể chặn

App chưa được Apple ký nên lần đầu macOS có thể báo "không thể mở". Làm một trong ba cách:

- **Cách 1:** bấm **chuột phải** vào app, chọn **Mở**, rồi bấm **Mở** ở hộp thoại hiện ra.
- **Cách 2:** mở app (bị chặn), vào **Cài đặt hệ thống → Quyền riêng tư & Bảo mật**, kéo xuống mục
  Bảo mật, bấm **"Vẫn mở"** cạnh tên app, rồi bấm **Mở**.
- **Cách 3:** mở **Terminal**, gõ lệnh sau (thay đường dẫn đúng chỗ để app, có thể kéo app thả vào cửa sổ Terminal):

  ```
  xattr -cr "/Users/TEN_MAY/Desktop/Mở Tab Game.app"
  ```

  Sau đó bấm đúp mở app bình thường.

Chỉ cần làm một lần.

## 3. Cách dùng

1. Mở app **Mở Tab Game**. Hộp thoại cho biết đang có bao nhiêu tab game chạy.
2. Bấm **"Mở thêm tab"**: một tab game mới hiện ra, hộp thoại hiện lại với số tab mới.
   Bấm bao nhiêu lần thì có bấy nhiêu tab.
3. **Mọi tab mở ra đều ở màn đăng nhập** (app xoá phiên đăng nhập đã lưu trước mỗi lần mở, để tab mới không đá nick
   đang chơi ở tab cũ). Bạn **tự gõ nick / mật khẩu** cho mỗi tab. Tab cũ không bị ảnh hưởng.
4. Xong thì bấm **"Thoát"** (tắt app này không làm tắt các tab game đã mở).

## 4. Nếu không tìm thấy game

Nếu game không nằm ở `/Applications/SacNuocOnline.app`, app sẽ hỏi: bấm **"Chọn game"** rồi chỉ tới file
`SacNuocOnline.app`. App nhớ đường dẫn này cho lần sau (lưu ở
`~/Library/Application Support/MoTabGame/duong_dan.txt`, không ghi gì vào trong app).

## Cho người làm app (build lại)

`bash build.sh` biên dịch `mo_tab.applescript` thành `Mở Tab Game.app` rồi nén ra `MoTabGame.zip`
(dùng `ditto -c -k --keepParent`).
