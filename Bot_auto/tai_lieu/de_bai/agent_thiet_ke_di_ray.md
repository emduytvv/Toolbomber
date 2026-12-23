# Đề bài: THIẾT KẾ "đi theo ray" (tìm đường thẳng trên mạng đường nâng cao) · 23/12/2026 ~12:40 · Claude chính giao

Mục tiêu: viết bản THIẾT KẾ để người dùng duyệt, CHƯA code não. Ra file `tai_lieu/thiet_ke/di_theo_ray.md`.
Bản gốc: nhánh `bot-auto` (commit 027c9bc). Bản đã đánh lô 27: nhánh `thu-di-khe-2` (76d4c56). Thư mục làm việc: `/Users/duy/Toolbomber/Bot_auto`.

## Đọc trước (theo thứ tự)
1. `../CLAUDE.md`; `CHOT.md` mục 3 dòng "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" (23/12, MỚI NHẤT, thắng mọi dòng cũ trái với nó) và dòng "★ LỐI CHƠI"; mục 4 các dòng nửa ô 21–22/12.
2. `NOI_TIEP.md` hai mục đầu (23/12 ~11:45 và ~11:05): số đo lô 27 và 5 nguyên nhân.
3. `tai_lieu/thiet_ke/tim_duong_nang_cao.md`: bản thiết kế CÙNG Ý viết 22/12, khi đó người dùng chọn cách đơn giản hơn nên không dùng. NAY người dùng chọn lại hướng này. LẤY NÓ LÀM NỀN, sửa theo điều chốt mới, không viết lại từ đầu. Phần số đo, ca nguy (mục 5), cách đo (mục 6) còn dùng được thì giữ, ghi rõ số nào đã cũ.
4. Code: `git show thu-di-khe-2:Bot_auto/nao_pro/di_khe.py`, `nao_pro/duong_nc.py`, `nao/duong.py` (lớp `San`: lịch tia theo ô `khoang`, `tim`, `doan`, `sach_diem`), `nao_pro/nao_pro.py` (`_huong0`, `_doi_duong`, `_phim_duoc`), `nao/cua.py` (`duyet_di`), `nao_pro/vong_noi.py`, `nao_pro/nua_o.py`. Số đo hình học: `do_dac/SO_DO.md` mục L.
5. Script đo đã có: `do_dac/thu_nua_o/ly_do_ngoai_khe/doan.py`, `lydo_bac.py`; thước cũ `cham/do_buoc2.py` (chỉ đọc).

## Điều người dùng ĐÃ CHỐT (không bàn lại, thiết kế phải theo đúng)
- Viết lại phần tìm đường: tìm thẳng trên mạng đường nâng cao. Không vá tiếp kiểu "tìm theo ô rồi dịch chỗ đứng trong ô".
- Bot CHỈ được rời đường khi: (1) hai bên đều bị chặn ở đúng đoạn đó; (2) nhặt món; (3) chạm máy bị nhốt, dùng Đinh. Ngoài ba cái đó = lỗi.
- Tia KHÔNG BAO GIỜ là lý do vào giữa ô. Một bên cháy: cứ ở trên đường. Hai bên cùng cháy: chạy DỌC THEO đường sang đoạn khác. Bỏ luật cũ "phía đang cháy / hàng dưới cháy thì không vào đường".
- Thả bom ngay trên đường: muốn bom rơi ô nào thì nhích vài px về bên đó. Tới sớm hơn giờ nối: được nhích qua lại dọc theo đường để chờ, tối đa ~0,3 s.
- Đường NGANG và đường DỌC ưu tiên như nhau.
- Đã lên một đường thì chạy tới giao điểm mới rẽ; không quyết lại mỗi 8 ms. Hạn chế đứng / lắc một chỗ: pro move liên tục, nối liên tục.
- Toạ độ đường = số đã đo sẵn (SO_DO mục L), không đo lại. Claude chính quyết: nhắm đúng đường kẻ (tâm thân trên đường kẻ), không lùi 3 px vào trong ô.
- Giữ mọi điều cũ: dính 0, hết đường 0; nối không được tụt; CPU máy <= 50 %; một công tắc bật / tắt, tắt = y hệt bản nền; chỉ pha đánh (<= 14 thùng) trước, pha farm giữ như cũ.

## Bản thiết kế phải trả lời
1. MẠNG ĐƯỜNG: nút, cạnh, điều kiện có cạnh (hai ô hai bên đi được), giao điểm cần gì khi một trong bốn ô quanh nó bị chặn, đoạn "nối qua giữa ô" khi hai bên chặn, chỗ ra vào để nhặt món / chạm / Đinh. Kèm số: ở lô 27 (pha đánh) bao nhiêu % cạnh có đường, bao nhiêu giao điểm đủ bốn ô.
2. AN TOÀN TRÊN ĐƯỜNG: một công thức theo diện tích thân chồng lên các ô có tia theo giờ (dùng lại `San.khoang`), cho điểm trên đường dọc, đường ngang, giao điểm. Nêu rõ dung sai px mỗi loại và trôi phím đo được (tre 8,5 ms, p95 28,5 ms). Đường ngang hẹp: cho nhắm giữa dải, nói rõ giữ được hay không theo số đo trôi khi chạy thẳng.
3. TÌM ĐƯỜNG CÓ GIỜ trên mạng: dùng lại gì của `San` (lịch tia, nổ lây, biên giờ), viết mới gì. Chọn đường: ngắn nhất theo giờ; bằng nhau thì ít rẽ, giữ hướng đang chạy. Ước chi phí CPU mỗi lần tính.
4. GIỮ TUYẾN: tính tuyến một lần rồi lái theo; liệt kê ĐỦ các sự kiện được phép tính lại (bom mới, lịch tia đổi, việc / đích đổi, bị đẩy, tuyến hết an toàn...). Giữa hai lần tính lại không đổi tuyến.
5. LÁI: chạy một trục; khi nào mới bấm sửa lệch; rẽ ở giao điểm thế nào để không hụt, không bậc thang (nhả phím sớm bao nhiêu px theo trễ đo được).
6. CÁC VIỆC KHÁC NỐI VÀO RAY: nối bom (`vong_noi.py`), múa, chờ, nhặt, chạm, Đinh, Bóng điều khiển, khiên. Việc nào nay tự lái thân (danh sách `BAC` trong `di_khe.py`, và 11,1 % "code khác lái" ở lô 27): cái nào chuyển sang ray, cái nào giữ, vì sao. Đích là ô thì đổi thành điểm nào trên ray. Thả bom trên đường: cần nhích bao nhiêu px ở đường dọc / ngang để bom rơi đúng ô (ô bom = ô chứa (x, y + 4)).
7. BỎ GÌ CỦA CODE CŨ: phần nào của `di_khe.py`, `duong_nc.py`, `_huong_diem`, `duong_co_khe`... không còn dùng khi bật công tắc mới.
8. ĐO: bảng "dòng người dùng chốt | con số đo nó | số nền lô 27 | script lấy số". Ba số mới người dùng đã duyệt: số lần rời đường ngoài ba lý do (nền 149 lần / 371 s), đổi hướng mỗi giây (18,4), đoạn chạy thẳng mức giữa (8,6 px); cùng % nửa ô (51,4 %), dính, hết đường, gốc nối, từng món. Đề xuất đích cho từng số, ghi rõ đích nào là đoán.
9. CHIA CHẶNG: các gói nhỏ theo thứ tự, mỗi gói lọc được bằng bàn giả và có số đo riêng; gói đầu phải cho người dùng XEM được (video trận giả hoặc hình) trước khi đánh trận thật. Rủi ro lớn nhất của từng gói.
10. CÂU HỎI CHO NGƯỜI DÙNG: chỉ câu về CÁCH CHƠI mà thiết kế thật sự cần, mỗi câu 2–4 đáp án, có đáp án đề xuất. Câu kỹ thuật thì tự quyết và ghi lý do.

## Hình thức
- Phần đầu (<= 60 dòng) viết cho NGƯỜI DÙNG: người chơi pro, không đọc code. Tiếng Việt có dấu, câu ngắn, không tên hàm, không nhãn nội bộ, mỗi ý một ví dụ bằng ô (H1–H13, C1–C15). Phần sau cho người code: được dùng tên hàm, file:dòng.
- Mỗi con số ghi nhãn [ĐO] (kèm lệnh / file), [MÃ] (file:dòng) hoặc [SUY]. Không có số bịa. Số chưa đo được thì ghi "chưa đo".
- Một agent khác đang vẽ hình hai đoạn ví dụ vào `tai_lieu/di_ray/` (đề `tai_lieu/de_bai/agent_hinh_di_ray.md`): chỉ cần trỏ tới thư mục đó, không vẽ lại.

## Giới hạn
Được tạo / sửa: `tai_lieu/thiet_ke/di_theo_ray.md`; script đo tạm ở `/private/tmp/claude-501/s/072625228524/scratchpad/ray_tk/` (chạy bằng `~/SacNuocAutoClick/.venv/bin/python -I`, không đặt tên trùng module dự án), script đáng giữ thì chép vào `do_dac/thu_nua_o/di_ray/`.
CẤM sửa: mọi file trong `nao/`, `nao_pro/`, `mon/`, `cham/`, `CLAUDE.md`, `CHOT.md`, `CHOT_BOSS.md`, `TIEN_DO.md`, `NOI_TIEP.md`, `san_boss/`. Không commit git, không tạo .bak, không mở / chạy game, không gửi phím / chuột, không in mật khẩu, không gửi gì ra ngoài máy.
Lệnh nặng (phát lại trận): qua `do_dac/nang.sh`, tối đa 2 tiến trình cùng lúc, mỗi lệnh xong trong ~1–2 phút (chia nhỏ). Không chạy `cham/kiem_nhanh.sh`. Không ngồi chờ bằng sleep.
Ngân sách: ~60 phút, tối đa 90 phút. Hết giờ thì dừng, ghi chỗ dở vào cuối file.

## Báo lại (ngắn)
Đường dẫn file; 5–8 dòng tóm tắt thiết kế bằng lời thường; các câu hỏi cho người dùng (nguyên văn, kèm đáp án); số đã đo mới (lệnh gì); điều còn lo; chỗ thiết kế buộc phải trái với một điều đã chốt (nếu có) thì nêu rõ, không tự quyết.
