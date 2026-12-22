# Thêm / thay / bỏ nick phụ khi săn boss (20/12/2026)

1 nick đánh (chủ phòng) + 1 tới 3 nick phụ. Nick phụ đánh boss cùng từ đầu trận (từ 06:50 20/12; trước đó chỉ né), boss gục thì bấm Nhân sâm (nếu có) rồi chạy tới túi đỏ được chia. Tên nick tool tự đọc từ bộ nhớ game, chỉ cần PID.
Lệnh chạy trong `Bot_auto/san_boss/`, `PY=~/SacNuocAutoClick/.venv/bin/python`. PID đổi mỗi lần mở lại game: xem bằng `pgrep -fl SacNuocOnline`, `$PY dieu_phoi.py PID` in ra tên nick (chỉ khi nick đó không có tool nào đang chạy).

## Sau khi máy khởi động lại
`python3 ../do_dac/chay_roi.py ban_ghi/mo_cay.log bash ./mo_cay.sh`: đợi máy bớt nặng, mở + đăng nhập các nick, bật cày và canh. Đổi nhóm nick: biến `NICK="BAN:TEN ..."` (nick đầu đánh chính), hoặc sửa mặc định trong file.

## Thay cả 2 nick phụ
1. **Dừng êm:** `touch DUNG`, đợi `ban_ghi/cay_vang.log` ghi "nghỉ" (hết trận đang đánh).
2. **Người dùng** thêm nick mới vào `treo/tai_khoan.json` (`ten`, `tai_khoan`, `mat_khau`, `kenh`: 6) hoặc qua app. Không ghi mật khẩu vào .md / log.
3. **Tắt 2 game nick cũ** (xem đúng PID trước): `kill PID`, đợi ~5 s cho game tắt hẳn rồi mới mở bản cùng số. Không bấm nút tắt trong game. Nick đánh giữ nguyên.
4. **Mở nick mới**, từng nick một: `$PY mo_nick.py BAN TÊN`. BAN = số bản chưa dùng (20/12 02:20: 1 = HLM39, 2 = BLUEE, 4 = MaiNgx; 3, 5 trống). In ra PID; mã 2 = sai mật khẩu / chưa xác minh email: không thử lại.
5. **Đang ở sảnh Tự do, Kênh 6**: mọi nick phải cùng kênh thì mới vào phòng bằng mã được. `$PY dieu_phoi.py PID1 PID2` phải in đúng 2 tên.
6. **Nhân vật + pet** (làm tay hoặc nhìn ảnh ở phòng chờ): nhân vật tốc độ từ 6 trở lên (Thiên Sứ, Siêu Thiên Sứ, Lucy). Pet hút vàng (Pet054, 056, 057: `PET_HUT` trong `nhat_hut.py`) thì lấy túi từ xa 2,5 ô; pet khác thì tool cho chạy tới tận ô. Kênh Tự do ghi "Ai cũng có thể vào": không đòi level.
7. **Nhân sâm phải nằm ở ô số 1–8** (bảng V chậm ~0,25 s). Xem ô: `ANH_BOSS=/tmp/xep $PY xep_boss.py PID tui nhan_sam 7 thu` rồi mở `/tmp/xep/tui_truoc.png`.
   Sâm ở ô góc: `$PY xep_boss.py PID doi g3 8` (đổi chỗ ô góc 3 với ô 8; trả lại: `doi 8 g3`; thứ tự ô góc = `O_GOC` trong `treo/xep_do.py`). Sâm chỉ có trong túi, ô 7 trống: `tui nhan_sam 7` (kéo từ túi CHƯA thử thật).
8. **Chỉ khi nick hết Sâm và người dùng đồng ý** mới mua (50 vàng / cái): `MON=nhan_sam ANH_RADAR=/tmp/mua $PY ../do_dac/mua_radar.py PID thu`, xem `/tmp/mua/bang_thu.png` rồi chép thành `bang_duyet.png`, sau đó `mua --co N --vang V`.
9. **Thử 2 trận:** `$PY tim_boss.py --chu PID_CHÍNH --khach PID1 PID2 --so 300 --boss 2`. Xem dòng `RƯƠNG` và `sam_guc`.
10. **Chạy cày:** `CHU=PID_CHÍNH KHACH="PID1 PID2" python3 ../do_dac/chay_roi.py ban_ghi/cay_vang.log bash ./cay_vang.sh`

## Bỏ 1 nick ra / thêm lại khi đang chạy (ví dụ cần HLM36 đánh thử não chuyên nghiệp)
- Bỏ: `echo xHyo > BO_NICK` (tên TRONG TRẬN, mỗi dòng 1 nick). Vòng kế tool thả nick đó ra, ghi `BỎ RA nick phụ xHyo`, các nick còn lại chạy tiếp. Thấy dòng đó rồi mới dùng nick vào việc khác.
- Thêm lại: `rm BO_NICK` (nick phải đang ở sảnh hoặc phòng chờ Kênh 6). Luôn giữ ít nhất 1 nick phụ: phòng cần 2 người.
- Nick phụ hỏng 3 vòng liền hoặc chết tiến trình: tự bỏ ra, 5 phút sau thử lại. Nick phụ tự rời trận (có người bấm) hoặc rớt mạng: bỏ ra tới hết cụm.

## Tham số
- `--mau-doi 0,5,1,3` (mặc định): ở phòng chờ mỗi nick 1 màu đội KHÁC nhau (nick đánh đỏ, phụ 1 lam, phụ 2 vàng, phụ 3 lá); `--mau-doi ""` = không đổi màu. Gặp boss thì game tự gộp cả nhóm thành một đội (người dùng 20/12), không phải làm gì.
- `--danh-chinh .xHL` (mặc định, người dùng ~09:40 20/12): HLM39 đánh y như MxD từ đầu trận; nick phụ còn lại (MaiNgx) chỉ né + nhặt. Nhiều nick: cách nhau dấu phẩy.
- `--vao-danh` (mặc định trống; dùng cho nick không đánh chính): `999,999` = đánh từ đầu nhưng không thả bóng bịt đường đồng đội; `60,30`: trận boss còn 60 s (1:00) mà boss chưa gục thì nick phụ 1 (theo thứ tự `KHACH`) vào đánh chung: bật Sâm, xả món; còn 30 s thì nick phụ 2 vào. `--vao-danh ""` = nick phụ chỉ né. Xem dòng `VÀO ĐÁNH CHUNG` trong log.
- `--o-lai 0` (`OLAI=0` ở `cay_vang.sh`, mặc định; người dùng 20/12 ~06:55): bàn thường thì THOÁT NGAY, tạo phòng mới liền (~1,7 s / vòng, ~40 boss / giờ; đứng 5 s: ~6,7 s / vòng, ~25 boss / giờ). Muốn đứng lại: `OLAI=4.5-5.5` = ngẫu nhiên trong khoảng đó. Có bóng người lạ trên sàn thì ra luôn. Gặp boss thì đánh ngay.
- **Công tắc tạm bỏ Dark Hero (người dùng 20/12 ~06:57, đang BẬT):** có file `BO_DARK_HERO` thì gặp Dark Hero là thoát ngay như bàn thường, chỉ đánh Super Fighter; log ghi `BỎ DARK HERO`. Đánh lại: `rm BO_DARK_HERO`. Tool xét mỗi vòng, không cần bật lại.
- `--sam-tre .xHL:15` (mặc định, người dùng ~09:45 20/12): HLM39 đánh từ đầu nhưng bật Sâm lúc giây 15, nối tiếp Sâm 15 s của MxD. Boss gục trước giây 15 thì bấm lúc boss gục để chạy nhặt. `""` = bật ngay đầu trận.
- `--giu-sam .Marcelina` (mặc định, người dùng 20/12 ~09:20): nick này vẫn đánh từ đầu trận nhưng KHÔNG bấm Sâm, để dành tới lúc boss gục mới bấm để chạy nhặt túi + vàng (mỗi trận chỉ có 1 Sâm). Nhiều nick: cách nhau dấu phẩy; `""` = ai cũng bấm đầu trận.
- `--vang-cho phu` (mặc định): sau khi lấy xong túi đỏ, vàng lẻ ưu tiên cho mọi nick phụ, nick đánh nhặt phần họ không kịp; ghi tên nick để chỉ định, `--vang-cho ""` = chia như cũ.
- `--khach PID:TÊN`: ghi tay tên khi không đọc được từ bộ nhớ.

- Ở phòng chờ quá 3 s mà chưa F5: chủ phòng tự khoá mọi ô trống, chừa đúng số chỗ cho nick mình (`Nick.LAU_PHONG`, tin `khoa_o` trong log). Người lạ lọt vào trước F5: bỏ phòng, tạo phòng mới.

## Xem kết quả
- **Ảnh trong trận mặc định TẮT** (20/12 14:54, đầy ổ đĩa): thử não mới thì `touch CHUP_ANH`, xong `rm CHUP_ANH` (xét mỗi trận). Không có ảnh thì không có dòng `RƯƠNG` và `do_tui.py` không dùng được; dòng `túi theo vị trí` vẫn có.
- `$PY do_tui.py 20261220_020000` (từ giờ đó tới nay): từng trận, từng nick CÓ / KHÔNG rương, theo dòng chat "Bạn nhận 1 Rương Hero" trên ảnh của chính nick đó.
- `$PY doc_vang.py PID ...`: vàng từng nick (chỉ khi không có tool đang chạy).

## Đã đo
- 3 nick: lúc boss gục rơi 4 túi đỏ = 3 Rương + 1 túi thường; 2 nick: 3 túi = 2 Rương + 1. Mỗi nick chỉ nhận được 1 Rương. 4 nick: chưa thử.
- Nhân sâm bấm sau khi boss gục: ăn sau 0,06–0,07 s, tốc 6 → 10.
- Thoát SAU khi trận đã bắt đầu (đứng lại > 3 s): nick ra trước làm nick còn lại được xử THẮNG, game tự đưa về phòng sau ~9 s, bấm gì lúc đó cũng lạc chỗ (từng văng ra màn chọn kênh, đó là gốc lỗi "không mở được hộp 32 / bảng TẠO PHÒNG"). Tool mở sẵn hộp thoát rồi Enter cùng lúc, lỡ gặp THẮNG thì đứng chờ. Game ghi "Trận dưới 30 giây có người bỏ: không tính thưởng".
- **Bộ ô chung mọi nick cày (20/12 09:27; xEmma 09:47):** 1 Lò xo, 2 Khiên đội, 3 Khiên, 4 Keo, 5 Bóng điều khiển, 6 Đinh, 7 Phi tiêu (MxD) / Sâm (nick phụ), 8 Kim; Radar ô 21. Nick phụ mới: `$PY xep_boss.py PID bo phu thu` rồi bỏ `thu` (nick ngoài trận, tool đã dừng). Cú kéo không ăn (`ô đổi []`) thì làm nốt bằng `doi`.
- Hết món thì tool KHÔNG báo: MxD hết Radar từ 22:49 19/12 tới 09:26 20/12. Đã mua 999 (24.975 vàng), game tự đưa lại vào ô cũ.
- Ô đồ cũ của .Marcelina trước khi xếp (20/12): Sâm ở ô góc g3, ô 8 trống. .xHL không phải xếp (Sâm ở ô 3 sẵn).
