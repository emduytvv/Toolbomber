-- Mở Tab Game: app nhỏ để mở thêm tab game "Sặc Nước Online" (mỗi tab một nick).
-- Chỉ dùng macOS có sẵn: không cần Python, dylib hay công cụ nào khác.

property macDinh : "/Applications/SacNuocOnline.app"

on thuMucLuu()
	return (POSIX path of (path to application support folder from user domain)) & "MoTabGame/"
end thuMucLuu

on fileLuu()
	return my thuMucLuu() & "duong_dan.txt"
end fileLuu

-- Kiểm tra đường dẫn có phải thư mục .app có thật không
on laApp(p)
	if p is "" then return false
	try
		do shell script "test -d " & quoted form of p
		return true
	on error
		return false
	end try
end laApp

-- Đọc đường dẫn đã nhớ (rỗng nếu chưa có)
on docDaNho()
	try
		return do shell script "cat " & quoted form of (my fileLuu()) & " 2>/dev/null | head -n 1"
	on error
		return ""
	end try
end docDaNho

on ghiNho(p)
	try
		do shell script "mkdir -p " & quoted form of (my thuMucLuu()) & " && printf %s " & quoted form of p & " > " & quoted form of (my fileLuu())
	end try
end ghiNho

-- Tìm game không hỏi: mặc định, rồi đường dẫn đã nhớ (rỗng nếu không thấy)
on timGameKhongHoi()
	if my laApp(macDinh) then return macDinh
	set daNho to my docDaNho()
	if my laApp(daNho) then return daNho
	return ""
end timGameKhongHoi

-- Tìm game; không thấy thì hỏi người dùng chọn file .app
on timGame()
	set p0 to my timGameKhongHoi()
	if p0 is not "" then return p0
	display dialog "Không tìm thấy game \"Sặc Nước Online\" trong thư mục Applications." & return & return & "Bấm \"Chọn game\" rồi chỉ tới file SacNuocOnline.app." buttons {"Thoát", "Chọn game"} default button "Chọn game" with title "Mở Tab Game" with icon caution
	if button returned of result is "Thoát" then return ""
	try
		set f to choose file with prompt "Chọn file game SacNuocOnline.app" of type {"com.apple.application-bundle"}
	on error
		return ""
	end try
	set p to POSIX path of f
	-- bỏ dấu "/" ở cuối đường dẫn nếu có
	if p ends with "/" then set p to text 1 thru -2 of p
	my ghiNho(p)
	return p
end timGame

-- Đếm số tiến trình game đang chạy (mỗi tab là một tiến trình)
on demTab()
	try
		return (do shell script "pgrep -x SacNuocOnline | wc -l | tr -d ' '") as integer
	on error
		return 0
	end try
end demTab

-- File phiên đăng nhập của game (mọi tab dùng chung). Dựng từ thư mục home của máy đang chạy.
on fileSession()
	return (POSIX path of (path to home folder)) & "Library/Application Support/BoomViet/data/BoomViet/session.txt"
end fileSession

-- Xoá trắng file (về 0 byte, KHÔNG xoá file, KHÔNG đọc nội dung). File không tồn tại thì bỏ qua.
on xoaTrang(p)
	try
		do shell script "if [ -f " & quoted form of p & " ]; then : > " & quoted form of p & "; fi"
	end try
end xoaTrang

-- Mở thêm đúng một tab game (lỗi thì ném lỗi ra cho nơi gọi xử lý).
-- LUÔN xoá trắng session.txt trước (kể cả tab đầu): tab mới dừng ở màn đăng nhập, không đá nick đang chơi.
on moMotTab(gamePath)
	my xoaTrang(my fileSession())
	do shell script "open -n -a " & quoted form of gamePath
end moMotTab

-- Chế độ thử không hộp thoại: osascript mo_tab.applescript thu [thư mục tạm]
-- KHÔNG mở tab game, KHÔNG đụng session.txt thật. Kiểm: đọc / ghi đường dẫn đã nhớ, xoaTrang trên file giả.
on thu(thuMuc)
	set gamePath to my timGameKhongHoi()
	if gamePath is "" then return "LOI: không tìm thấy game"
	set kq to "game: " & gamePath & return
	set kq to kq & "so tab hien tai: " & (my demTab()) & return
	set kq to kq & "file session that (chi in duong dan): " & my fileSession() & return
	-- kiểm file nhớ đường dẫn
	my ghiNho(gamePath)
	set kq to kq & "nho/doc dung: " & ((my docDaNho()) is gamePath) & return
	-- kiểm xoaTrang trên file giả
	set fGia to thuMuc & "/session_gia.txt"
	do shell script "printf 'vai chu' > " & quoted form of fGia
	my xoaTrang(fGia)
	set cb to do shell script "if [ -f " & quoted form of fGia & " ]; then stat -f %z " & quoted form of fGia & "; else echo MAT_FILE; fi"
	set kq to kq & "file gia sau xoa trang (mong doi 0): " & cb & return
	set fKhong to thuMuc & "/khong_ton_tai_xyz.txt"
	my xoaTrang(fKhong)
	set cb2 to do shell script "if [ -e " & quoted form of fKhong & " ]; then echo 'BI TAO RA'; else echo 'khong tao, khong loi'; fi"
	set kq to kq & "file khong ton tai: " & cb2
	do shell script "rm -f " & quoted form of fGia
	return kq
end thu

on run argv
	try
		if (count of argv) > 0 then
			if (item 1 of argv as text) is "thu" then return my thu(item 2 of argv as text)
		end if
	end try
	set gamePath to my timGame()
	if gamePath is "" then return
	set thongBao to ""
	repeat
		set n to my demTab()
		set noiDung to thongBao & "Đang có " & n & " tab game đang chạy."
		set noiDung to noiDung & return & "Tab mới sẽ mở ở màn đăng nhập."
		set thongBao to ""
		display dialog noiDung & return & return & "Bấm \"Mở thêm tab\" để mở thêm một tab game (mỗi tab đăng nhập một nick)." buttons {"Thoát", "Mở thêm tab"} default button "Mở thêm tab" with title "Mở Tab Game"
		if button returned of result is "Thoát" then exit repeat
		try
			my moMotTab(gamePath)
		on error msg
			-- game bị xoá / đổi chỗ: hỏi lại đường dẫn lần sau
			try
				do shell script "rm -f " & quoted form of (my fileLuu())
			end try
			set thongBao to "Không mở được game (" & msg & ")." & return
			set gamePath to my timGame()
			if gamePath is "" then exit repeat
		end try
		delay 1
	end repeat
end run
