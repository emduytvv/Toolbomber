#!/bin/bash
# Build app "Mở Tab Game.app" + đóng gói MoTabGame.zip (chạy từ bất kỳ đâu).
set -e
cd "$(dirname "$0")"
rm -rf "Mở Tab Game.app" MoTabGame.zip
osacompile -o "Mở Tab Game.app" mo_tab.applescript
# ditto giữ đúng cấu trúc .app; --keepParent để trong zip có thư mục "Mở Tab Game.app"
ditto -c -k --keepParent "Mở Tab Game.app" MoTabGame.zip
echo "Xong: $(pwd)/MoTabGame.zip"
