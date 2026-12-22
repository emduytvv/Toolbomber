#!/bin/zsh
# Mở game kèm dylib BomberTool (bấm trái + PHẢI ngầm, tắt tiếng). Thay cho ~/SacNuocAutoClick/autoclick.sh [N] start.
#   ./mo_game.sh [N]     mở bản N (mặc định 1)
# File lệnh giữ đúng chỗ cũ (~/SacNuocAutoClick/command.txt, commandN.txt) để app SacNuocTool và các tool cũ vẫn dùng
# được như trước (chúng tìm file lệnh qua biến AUTOCLICK_FILE của tiến trình game).
DIR=${0:A:h}
N=${1:-1}
OLD=~/SacNuocAutoClick
if [[ $N == 1 ]]; then CMD=$OLD/command.txt; else CMD=$OLD/command$N.txt; fi
# luôn open -n (mở thêm bản mới, kể cả khi đang có tab khác); chỉ chặn khi file lệnh của bản N đang có game dùng
for P in $(pgrep -f SacNuocOnline.app/Contents/MacOS); do
  ps eww -o command= -p $P | grep -q "AUTOCLICK_FILE=$CMD " && { echo "Bản $N đang mở (PID $P)"; exit 1; }
done
NEW=(-n)
rm -f $CMD
open $NEW --env DYLD_INSERT_LIBRARIES=$DIR/autoclick.dylib --env AUTOCLICK_FILE=$CMD \
     --env SDL_MOUSE_FOCUS_CLICKTHROUGH=1 -a /Applications/SacNuocOnline.app && echo "Đã mở bản $N (dylib BomberTool)"
