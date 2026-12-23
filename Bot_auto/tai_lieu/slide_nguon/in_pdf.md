# Slide = PDF (người dùng 23/12/2026)
Viết mỗi trang một `<section>` 1920 × 1080 px trong một file HTML, chữ Be Vietnam Pro, `@page{size:1920px 1080px;margin:0}`, `section{break-after:page}`, `print-color-adjust:exact`. In:
`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --user-data-dir=<thư mục tạm> --no-pdf-header-footer --virtual-time-budget=6000 --print-to-pdf=RA.pdf file:///.../in.html`
Nhớ `<!doctype html>` (thiếu thì chữ trong bảng bị đen). In xong mở PDF xem lại từng trang rồi mới gửi. Lưu ở `tai_lieu/`.
