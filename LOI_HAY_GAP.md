# Lỗi đã gặp, bài học

Chuyển từ CLAUDE.md ngày 15/12/2026. Gặp lỗi mới mà giải được thì ghi thêm vào đây (hoặc file chủ đề), kèm ngày.

## Lỗi đã gặp, bài học

- **Tool tập không kiểm nhân vật → HLM36 chơi nhầm Tia Chớp ~240 trận** (phát hiện 17/12/2026, người dùng báo). Soi chân dung
  HUD (hàng 0 bảng người chơi, `train/du_lieu/ghi/*hlm36*` khung 15): 15/12 11:40 – 16/12 00:44 là Lucy, từ trận `20261216_005302` (lô tu1,
  16/12 00:53) tới 17/12 09:3x là **Tia Chớp**; BLUEE Siêu Lucy suốt. Đổi giữa 00:45 và 00:52 ngày 16/12 (lúc xử lý sự cố "hết trận giả"
  lô tu1, game không mở lại: cùng PID), chưa rõ cú bấm nào (có thể một cú bấm hồi phục / bấm tay rơi vào lưới nhân vật). Chế độ tập (`Dung`,
  `chay_tap`, `chay_tap1`) chưa bao giờ kiểm nhân vật (`phong.chon_lucy` chỉ ở chế độ Dark Hero, mẫu 2.9.6) nên không ai thấy. HLM36 cũng **không có Siêu Lucy** (chỉ Lucy
  thường). Sửa: `train/dieu_khien/nhan_vat.py` kiểm băng rôn trước MỖI trận, sai thì chọn lại, hỏng thì không F5
  (CHARACTERS.md, train/GHI_CHU.md). Bài học: điều kiện của trận (nhân vật, đồ, map, máy) phải KIỂM mỗi trận bằng ảnh, không giả định.
- **Chọn map Thuyền Chiến 15 hỏng (16/12/2026):** game đổi tên hiển thị của map thành "Leo hạng 9" (ô xem trước + khung BẢN ĐỒ), và cú bấm rãnh cuộn
  đầu tiên sau XEM TOÀN BỘ bị nuốt. Không phải bấm trượt dòng. Bài học: mẫu "tên map" dễ cũ khi admin đổi tên, nhận map bằng 2 tên / bằng bàn cờ;
  "trang không đổi" sau 1 cú bấm chưa đủ kết luận cuối rãnh (bấm lại 1 lần). Chi tiết: [SANH.md](SANH.md).
- **Chọn đúng map mà tool vẫn bỏ phòng (21/12/2026, game 3.0.1, cửa sổ 800):** tên và nhóm map trong bộ nhớ đổi theo admin (`olabel` "Leo hạng 9", `map` army); chỉ mã `omap` (`Patrit14` = Thuyền Chiến 15) là chắc. Nhóm Leo hạng có nhiều dòng 5 sao, và dòng đang tô sáng không khớp mẫu: chọn map phải so HÌNH ô xem trước.
- **Luôn gửi cả nhấn lẫn nhả.** SDL lọc lệnh nhả lẻ khi nó tưởng phím đã nhả. Gỡ phím kẹt bằng **nhấp nhanh**
  (nhấn 30 ms rồi nhả) từng mũi tên. Từng có lỗi nhân vật đi mãi sang trận sau vì chỉ gửi lệnh nhả.
- **Bom tự đặt đầu round sau (chưa giải xong):** nick chưa đặt được bom lúc bấm (đứng chung ô, đang bị nhốt bóng)
  có vẻ bị game **giữ lượt bấm** và tự đặt sau đó. Đây mới là phỏng đoán. HANDOFF bảo bấm Space 2 lần cách
  0,15 s; `bomb.py` (mới hơn) đổi thành **bấm 1 lần, giữ 120 ms** vì lần thứ 2 cũng bị giữ lượt.
- Đồng hồ chế độ đặt bom: đứng ở 01:20 lúc đếm ngược rồi mới chạy. Hết round nó đứng yên 1–3 s, rồi round sau lại
  01:20 mà không về phòng chờ. Hết trận về phòng thì vùng này không còn là đồng hồ.
- Phát hiện hết round bằng "**số đứng yên > 1,5 s**", đừng dùng "2 lần đọc giống nhau" (chụp nhanh thì 2 lần trong
  cùng một giây cũng giống nhau). Chỉ hành động khi thấy đồng hồ **đi từ trên mốc xuống** để không bấm lặp. Cho
  dung sai `AT-2` vì chụp chậm có thể lỡ đúng giây.
- Không chụp được (thu nhỏ, khoá màn hình): ghi "không chụp được, chờ", chờ 2 s rồi thử lại. Chỉ dừng khi
  `kill -0 PID` báo game đã tắt.
- Stage Manager thu nhỏ cửa sổ nằm sau, nên tool không thấy gì. Autobot phải kéo game lên trước. Xem thêm mục Stage Manager cuối file.
- Toạ độ bấm phải an toàn ở **mọi màn** (phòng chờ lẫn trong trận) nếu tool bấm liên tục.
- Bấm bằng chuột thật (HID) thì SDL bấm vào chỗ chuột di chuyển tới lần cuối. Nếu người dùng đụng chuột giữa lúc
  tool di chuột và lúc bấm, cú bấm sẽ trượt chỗ. **Kiểm vị trí con trỏ ngay trước mouseDown.** Cửa sổ game có thể
  nằm ở màn hình phụ với toạ độ âm, ví dụ x = -1514.
- Trong túi đồ **không bao giờ bấm `XÓA`**. `TRANG BỊ` / `CHỌN NHIỀU`, kéo thả hay nút túi "+" phải hỏi người dùng
  trước (riêng tool tự mặc đồ người dùng đã yêu cầu, xem mục "Kế hoạch" trong CLAUDE_TOOL.md). Rê chuột là đủ để đọc tooltip.
- Bản 1 mở bằng `autoclick.sh start` thì game phải đang tắt. Bản 2 trở đi dùng `open -n`. Bản mở ngoài tool
  không có dylib nên không bấm chuột được. Hai bản cùng nick thì một bản bị đá ra.
- HANDOFF nói trong file game có chuỗi `BotBan` (cơ chế khoá nick bot). `strings` trên bản 2.9.6 **không thấy**
  chuỗi này (có `lg_Macro`), nên vẫn chưa rõ.
- **Bộ gõ tiếng Việt (Telex) làm sai chữ gõ bằng phím ảo** (15/12/2026): `postToPid` vẫn qua bộ gõ của macOS. Phím đi
  (mũi tên), Space, F5, số phụ không sao; gõ chữ vào ô nhập thì sai. Dùng lệnh `go` của dylib BomberTool (SANH.md).
  Không đổi bộ gõ của máy (luật không chiếm máy, CLAUDE.md).
- Tạo sự kiện chuột phải bằng `mouseEventWithType` có `buttonNumber = 0` → SDL hiểu là chuột trái (KY_THUAT.md).
- **Nhận nhân vật mình theo màu trang phục là hỏng khi đổi đồ** (15/12/2026, BOT 2000): băng đô đỏ của Siêu Lucy bị
  thay bằng mũ / áo Noel đỏ, tool nhận nhầm ô rồi tự "chỉnh" đi chỗ sai. Mũi tên đỏ trên đầu chỉ hiện lúc đếm ngược.
  Cách bền: so với ảnh nền lúc trống ở vùng nhân vật hay đứng (`bot2000/b2k.py` `me_nen`), lấy **mép dưới** của
  vùng khác nền (đầu chibi to tràn lên ô trên). Con trỏ game (đứng ở cú bấm cuối) cũng che hình: dời bằng lệnh `di`.
- **Tự học mẫu nhận diện là nguy hiểm** (15/12/2026, `treo/xep_do.py`): sau cú kéo, ô chưa kịp đổi mà tool đã lưu ảnh ô
  làm mẫu của món mới → lưu ảnh Đinh bẫy thành mẫu "Lò xo ở ô số" và "Khiên tự động đôi ở ô góc", lần sau xếp sai ô
  (BOT 2000 mang Nhân sâm ở ô 5). Giờ chỉ học khi ảnh ô không giống món nào khác (> 0,8) và ô không trống; mẫu sai
  cất ở `treo/mau/do_sai_20261215/`. Bài học: thêm mẫu tự động thì phải kiểm nó không trùng mẫu món khác.
- **Shop / bảng chọn map nhớ trạng thái lần trước** (thẻ shop đang mở, nhóm map đang mở): đừng bấm theo toạ độ cố
  định mà phải kiểm màn trước (SHOP.md lỗi 6, SANH.md mục chọn map).
- **Bật tool ở màn lạ là đứng** (15/12/2026): bật BOT 2000 lúc đang trong trận, cú ĐỒNG Ý của bảng hỏi thoát bị nuốt, bot
  chỉ bấm 1 lần rồi đi mua đồ / xếp ô ở màn sai và tự dừng. Giờ lúc bật luôn gọi `treo/man_hinh.py` `ve_man_quen`: nhận
  màn (bảng hỏi thoát, bảng quà, trong trận, shop / bảng mua, chọn map, tạo phòng, CÁ NHÂN, chọn kênh, sảnh, phòng)
  rồi bấm nút thoát của màn đó, lặp tới sảnh / phòng chờ; màn không nhận ra 3 s thì lưu ảnh `/tmp/sacnuoc_man_la_*`
  và bấm "←". `forfeit` bấm lại ĐỒNG Ý nếu bảng còn sau 1,2 s. Thử thật: shop, CÁ NHÂN, bảng hỏi kẹt đều thoát được.
  Bài học: tool nào cũng phải đưa game về màn quen trước khi làm, và mọi cú bấm quan trọng phải kiểm lại + bấm lại.

- **`pkill -f` của app giết nhầm shell** (15/12/2026): bật Cặp 2 tab thì app chạy `pkill -f "macro.py cap|cap/cap.py"`;
  shell nào có chuỗi đó trong dòng lệnh (vd lệnh vừa mở app vừa `pgrep -fl "cap/cap.py"`) bị giết theo (exit 144).
  Kiểm tiến trình bằng `ps | grep "cap\.py"` ở lệnh riêng, đừng ghép với lệnh mở app.

- **Stage Manager phải TẮT khi treo / train 2 tab** (15/12/2026): Stage Manager chỉ cho mỗi app một chỗ "trên sân khấu" trên
  mỗi màn; mỗi tab game là một app riêng, nên tab mới mở / vừa được kích hoạt thì tab kia **tự bị đẩy ra dải bên**, người
  dùng không hề ẩn gì. Cửa sổ trong dải chụp ra chỉ ~120×143 (thu nhỏ), kéo dài hơn 1 phút; tool không được kéo cửa sổ lên
  trước (luật CLAUDE.md) nên mù tab đó. Đã tắt bằng `defaults write com.apple.WindowManager GloballyEnabled -bool false`
  (kiểm: giá trị 0, cả 2 cửa sổ chụp lại 1200×932). Tắt rồi thì cửa sổ game bị che bởi cửa sổ khác vẫn chụp được, chỉ
  đừng thu xuống Dock. Bật lại: Control Center → Stage Manager, hoặc `... GloballyEnabled -bool true`.

- **Ảnh chụp đổi MÀU khi cửa sổ game nằm ở màn hình khác (16/12/2026, sự cố lô `tu1`: "hết trận" giả sau 12 s)**:
  `CGWindowListCreateImage` trả byte theo hồ sơ màu của màn hình đang chứa cửa sổ. Máy này 2 màn: màn chính (Studio Display,
  P3) nơi đo mọi mẫu / ngưỡng, màn trái (hồ sơ sRGB). Cửa sổ game kéo sang màn trái thì cả ảnh đậm màu hơn (nút THOÁT RA BGR
  222,154,88 → 219,147,35; sàn gỗ R 159 → 179) nên `macro.in_match` (±15 mỗi kênh) sai, não thấy "ngoài trận" 12 s, ghi "het"
  rồi tool dừng giữa trận đang chạy; mẫu ảnh khớp tương quan (sảnh, mời) vẫn đúng nên không ai nghi. Sửa: `dylib/cua_so.py`
  `chuan_mau` đổi ảnh về hồ sơ màn chính (`dylib/man_hinh_chuan.icc`) ở `chup_tho` và ở `M.grab` (`cap/phong.py`); `in_match`
  nới kênh R ±25. Không cần kéo cửa sổ về màn chính. Chẩn đoán nhanh: so trung bình vùng nút THOÁT RA `a[597:622, 650:785]`
  với (222, 154, 88). `CHUAN_MAU=0` tắt. Lần đầu nghi mẫu thiếu hay ảnh 1200: sai (đường chụp luôn đi qua `ve_800`).

- **Game văng ra màn ĐĂNG NHẬP giữa lúc tool tập chạy (16/12/2026 01:40, BLUEE)**: `ve_sanh` không có nhánh cho màn này nên cứ "màn lạ 3 s -> ←"
  mãi, người dùng phải nhắc. Lần `treo/dang_nhap.py` đầu: điền đủ, bấm ĐĂNG NHẬP nhưng 20 s vẫn ở màn đăng nhập (cú bấm bị nuốt?), chạy lại
  thì vào ngay. Sửa: tool tự đăng nhập (`Tab.dang_nhap`, xem train/GHI_CHU.md mục hồi phục) và `dang_nhap.py` bấm lại sau 7 s, tối đa 3 lần.
  Không bấm ← ở màn đăng nhập (vô ích).

- **Game NUỐT PHÍM MŨI TÊN, nhân vật đứng 1 ô cả trận (16/12/2026 01:47–02:32, HLM36)**: Space / numpad (Radar, Kim) vẫn ăn, riêng ←↑→↓ không
  tác dụng; đường gửi phím của tool đúng (cùng `key stream` với nick kia). Tool không biết, đánh tiếp 6 trận vô ích ("hụt đẩy thùng 17/19",
  điểm né vô nghĩa). **Cách nhận**: `lenh.jsonl` / log: giữ 1 hướng >= 1 s mà `p` đổi < 0,1 ô trong khi ô kề là sàn trống; số ô khác nhau mà nhân vật
  đứng qua = 1–2 cả trận (bình thường >= 29). Bộ dò tự động: `nao/phim_chet.py` (công tắc `PHIM_CHET`), log `[nick] PHÍM MŨI TÊN CHẾT ...`.
  **Cách chữa**: tắt hẳn game bằng **`kill -9 PID`** (`SIGTERM` KHÔNG tắt được game) -> `~/BomberTool/dylib/mo_game.sh N` (HLM36 = bản 1,
  BLUEE = bản 2; N lấy từ `AUTOCLICK_FILE` của tiến trình: `ps eww -o command= -p PID`) -> `treo/dang_nhap.py PID_MỚI NICK` -> sửa `TEN_PID` (`chay.py`)
  + `DANG_LAM.md` mục 4. **Mở lại game giữa trận thì máy chủ văng CẢ 2 nick về màn đăng nhập** (phải đăng nhập lại cả hai; `tim.phuc_hoi` tự làm).
  Tool tự làm hết sau trận đó: `dieu_khien/mo_lai.py` + `tim.xu_ly_phim_chet` (công tắc `TU_MO_LAI_GAME`, thử khô `MO_LAI_KHO=1`; hỏng 2 lần thì dừng lô). Gốc
  (vì sao game hỏng phím) chưa rõ: giả thuyết trạng thái nhập liệu SDL của tiến trình game sau khi gục / dựng phòng nhiều lần; chỉ chữa bằng mở lại.
  Kèm: thread né HLM36 trận 014719 chết im sau 2,7 s không dòng lỗi -> `tran.ne` nay bắt `Exception`, ghi traceback vào log (tối đa 10 khung lỗi / trận).
  Đầu mỗi trận tool gửi nhả cả 4 mũi tên cho PID (chỉ key-up).
  **Báo nhầm 16/12 11:45 (lô tu10, HLM36 trận 114458)**: log "PHÍM MŨI TÊN CHẾT (36.2s) ... chỉ đứng 2 ô" KHÔNG phải nuốt phím: nick bị thùng nhốt hốc 2 ô (2,2)-(3,2) giây 6–71, vẫn đổi ô 112 lần bằng mũi tên, rồi đi 59 ô sau khi máy phá thùng (BLUEE cùng trận 83 ô). Đã siết bộ dò kiểu B (`PC_SONG`): [train/GHI_CHU.md](train/GHI_CHU.md) mục PHÍM MŨI TÊN CHẾT. Sau trận đó tool kill + mở lại game HLM36 oan (không hại, nhưng lô sau bị gián đoạn). Chưa có lần nuốt phím thứ 2 thật.

---

- **Mở lại game thì hiện hộp "Có bản mới 2.9.9" (16/12/2026 11:48, HLM36)**: game mở mới ở màn chọn kênh nhưng phủ hộp tối "Máy bạn đang dùng
  bản 2.9.6. Bấm CẬP NHẬT: game tự tải bản mới, cài đè rồi tự mở lại", **chỉ có nút CẬP NHẬT (~(400, 416) ở 800)**; Esc, bấm ra ngoài, bấm Kênh
  đều không ăn (hộp chặn hết). `dang_nhap.py` cũ thấy màn "chon_kenh" (mẫu chỉ nhìn ô tiêu đề, khớp 0,987 qua hộp), bấm Kênh 6 vô ích rồi
  thoát mã 1 ("xong: chon_kenh") -> `mo_lai.py` mở lại 2 lần vô ích, dừng lô. Nhận ra: ảnh `/tmp/sacnuoc_cap_man_dang_nhap_PID_*.png`.
  **Sửa**: `treo/dang_nhap.py` nhận màn `cap_nhat` (mẫu `treo/mau/cap_nhat.png`, tiêu đề hộp, ngưỡng 0,8, kiểm TRƯỚC mọi màn), log lý do rõ,
  thoát **mã 2** (không thử lại). Tool KHÔNG tự bấm CẬP NHẬT (đổi bản game có thể hỏng dylib / mẫu ảnh / toạ độ, 2.9.6 -> 2.9.9): người dùng quyết.
  Trong khi chưa cập nhật, game chạy sẵn (BLUEE, bản 2.9.6 đã đăng nhập) vẫn chơi bình thường; **mở lại game nào cũng gặp hộp này** -> đừng
  `kill -9` game đang sống (xem mục phím mũi tên chết ở trên).
  **Cập nhật 16/12/2026 13:00:** người dùng tự bấm CẬP NHẬT, game lên 2.9.9, dylib vẫn nạp (ad-hoc, không hardened runtime). **Cách cập nhật an toàn với dylib**:
  (1) chỉ người dùng (hoặc agent được người dùng đồng ý) bấm CẬP NHẬT trên tab bị hộp chặn; game tải, cài đè `/Applications/SacNuocOnline.app`, tự mở lại
  KHÔNG qua mo_game.sh (không dylib) hoặc chỉ đóng hẳn (lần này đóng hẳn); (2) kiểm `ps` + `lsof -p PID | grep autoclick`; thiếu dylib thì `kill -9` đúng PID tab đó (không đụng tab kia) rồi
  `dylib/mo_game.sh N`; (3) `treo/dang_nhap.py PID NICK`; (4) kiểm `Info.plist` = bản mới, tiêu đề cửa sổ có số bản. Tab đang sống (BLUEE 2.9.6) cứ để chạy, đừng tắt (mở lại sẽ gặp bản mới).
  Tool tự mở lại game (`dieu_khien/mo_lai.py`, `tim.xu_ly_phim_chet`) khi `dang_nhap.py` thoát mã 2 vì hộp cập nhật: **DỪNG hẳn** (cờ `Tab.cap_nhat`, log "game đòi CẬP NHẬT ... DỪNG"), không thử lại / kill tiếp.

- **Codex không đọc / ghi được dữ liệu trên ổ T5** (16/12/2026): `train/du_lieu/ghi`, `nd_bong`, `cache_mon` là symlink
  sang `/Volumes/Samsung_T5`; sandbox `codex exec -s workspace-write` báo lỗi symlink, chỉ xem được ảnh, không ghi file.
  Cách làm: chép thư mục cần chấm về máy (vd `train/du_lieu/ca_v2_cham/`) rồi cho Codex `-C` vào bản chép, xong chép
  kết quả về.

## App báo "can't use this version ... with this version of macOS" (16/12/2026)

- `SacNuocTool.app` chép từ máy khác có binary `minos 27.2`, máy này macOS 26.6.2 (Info.plist ghi 14.0 nên không lộ).
- Xem: `otool -l <app>/Contents/MacOS/<file> | grep -A4 LC_BUILD_VERSION`.
- Sửa: build lại trên máy đang dùng: `~/SacNuocAutoClick/build_app.sh` (ghi đè app: hỏi người dùng trước). Binary khác (`key`, `keyrec`, `winid`) gặp tương tự thì `swiftc -O` lại.

## Cờ gán lúc chạy không tới module đã `from ... import` (17/12/2026)

- `chay.py tap1` / `tim.chay_tap1` đặt `hang_so.PHONG_RIENG = True` SAU khi `nhan_dien/nhin_ban.py` đã `from chung.hang_so import PHONG_RIENG` → bản chép trong nhin_ban luôn False → `THAN_RIENG` (nhận mũ đỏ bị mép cắt làm mình ở phòng riêng) **chưa từng chạy trong trận thật**: tu12 vẫn mù 43–78 s đầu trận ở hốc hàng 0–1 (9/10 lượt farm tệ 16/12, lô 00:12 17/12), quả bóng đầu 55–83 s.
- Sửa: đọc `hang_so.PHONG_RIENG` lúc gọi (`nhin_ban.toi_o_vien`). Phát lại 17 lượt: quả đầu (tính từ 0 s) 10 lượt mù ~60 s → 4–6 s.
- Bài học: cờ nào gán lúc chạy (không phải env) thì module dùng nó phải đọc `hs.TEN` lúc gọi (như `chan_dung.py`), không `from hang_so import TEN`. Đo phát lại nhớ đặt env `PHONG_RIENG=1` cho lượt tap1.

## BLUEE mang nhầm bộ BOT 2000 từ ~17/12 01h (17/12/2026)

- BLUEE (ô 1 Bóng điều khiển, 2 Đinh, 3 Khiên tự động đôi, 4 Khiên tự động, 5 Khiên, 6 Khiên Plus, 8 Kim; không Radar, Kim nằm ô 8) từ ~17/12 01h (sau lần BOT 2000 / xếp lại) tới 09:51 17/12. Não bấm "Radar" = phím 1 → thực ra là **Bóng điều khiển** → tự nổ (GHI_CHU "Trúng sớm đầu trận"). HLM36 vẫn đúng bộ darkhero nên không bị.
- Sửa 17/12 09:51: `xep_do.py 29349 darkhero` ngay ở phòng chờ (CÁ NHÂN bấm được ở phòng chờ, không cần về sảnh), 8 lần kéo ~15 s, `--thu` báo "ô đã đúng kiểu darkhero".
- Bài học: trước mỗi lô nên kiểm thanh vật phẩm / ô 1–8 (`xep_do.py PID darkhero --thu`, không bấm gì ngoài mở bảng): ô 1 phải là Radar, ô 4 Kim. Đề xuất: `chay.py tap1` tự chạy bước này đầu lô, thiếu Radar / Kim thì log cảnh báo.

## Bảng V bị mở lúc bot đang đánh: nhân vật đứng im rồi chết (19/12/2026, trận boss 115418)
- Dấu hiệu: hướng game nhận = (0, 0) trong nhiều giây dù bot vẫn gửi mũi tên; phím món (1–8) vẫn ăn. Người dùng mở cửa sổ game, bấm V xem đồ → mũi tên chỉ chạy con trỏ trong bảng.
- V là phím bật / tắt: đừng bấm mù để đóng. `san_boss/nick.py` (`_dong_bang_v`) nhìn ảnh, chắc bảng đang mở (mẫu `mau/bang_v_x.png`: mở ≥ 0,95, 8.300 ảnh khác ≤ 0,62) mới bấm V.
  Mới thử trên bàn giả, chưa gặp lại ngoài trận thật. Bot khác (nao_pro) chưa có phần này.

## Cửa sổ game tự nhảy lên trước, chiếm màn hình (20/12/2026, game 3.0.1)
- **Gốc:** `dylib/autoclick.m` giao cú nhấn chuột bằng `[w sendEvent:]`; AppKit thấy LeftMouseDown thì tự kéo cửa sổ lên trên cùng. Đo: 10–45 ms sau mỗi lệnh bấm, đúng cửa sổ đó lên trước. 4 nick cày = nhảy liên tục. Phím gửi vào PID và đọc bộ nhớ thì không gây nhảy.
- **Sửa:** đưa thẳng vào `w.contentView` (`mouseDown:` / `mouseUp:` / `mouseDragged:` / `rightMouseDown:`…). Thử ở màn đăng nhập: bản cũ nhảy 8 / 8 lần bấm, bản mới 0 / 8, cú bấm vẫn ăn. Cày thật 4 nick sau khi thay (14:26): 276 lần bấm, không lần nào nhảy theo cú bấm. Kéo thả xếp đồ: chạy đúng. Chuột phải CHƯA thử. HLM36 chưa mở lại nên vẫn còn bản cũ.
- dylib chỉ nạp lúc mở game: thay file xong phải tắt và mở lại từng game.
