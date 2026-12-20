# Kế hoạch sắp xếp lại thư mục Bot_auto · 20/12/2026 ~15:30

Người viết: agent khảo sát (chỉ đọc). **Chưa di chuyển, đổi tên hay xoá file nào.** Người dùng duyệt rồi mới làm, theo từng đợt.
Số liệu đo lúc 14:35–15:15 ngày 20/12/2026 bằng lệnh liệt kê / tìm kiếm; hai script tạm chỉ-đọc nằm ở `/private/tmp/claude-501/s/756992140192/scratchpad/sap_xep/` (`do_thi.py`: ai nạp ai; `link.py`: link gãy).

---

## 1. Cho người dùng (đọc phần này là đủ)

**VIỆC GẤP, không liên quan sắp xếp nhưng phải nói trước: ổ đĩa sắp đầy.**
Ảnh chụp màn hình lúc cày vàng đang chiếm **34 GB** (925 thư mục ảnh trong `san_boss/ban_ghi/`). Ổ còn trống **29 GB**. Mỗi giờ cày thêm khoảng 1,1–1,7 GB. Cứ để vậy thì **khoảng 1 ngày nữa ổ đầy**, lúc đó game, bot và cả Claude đều có thể hỏng. Thư mục tạm của phiên này cũng đã 7,4 GB. Cần bạn chọn cách giữ ảnh (câu hỏi 1, 3).

**Đang lộn xộn ở đâu (7 ý):**
1. **Code đang chạy thật nằm lẫn trong đống dữ liệu.** Bản não mà cày vàng đang dùng nằm ở `san_boss/ban_ghi/dong_bang_1ceffab7/`, chung một thư mục với 34 GB ảnh và 5.900 file trận ghi. Ai dọn dữ liệu cũ mà lỡ tay là cày vàng chết. Bản đóng băng của HLM36 cũng vậy, nằm trong `do_dac/ban_ghi/`.
2. **Bản đóng băng nằm 3 chỗ, 3 kiểu tên** (`dong_bang_<mã>/moi_<mã>`, `nao_dong_bang/cu_<mã>`, `nao_dong_bang/pro_<mã>`), lẫn cả 2 thư mục làm dở từ hôm 19/12.
3. **Hai thư mục não boss**: `nao_boss/` (cũ, không còn chạy) và `nao_boss_moi/` (đang dùng). 9 file trùng tên nhau. Người mới vào dễ sửa nhầm bản cũ.
4. **File "đang ở đâu" (`TIEN_DO.md`) không còn đáng tin.** Đầu file ghi cập nhật 20/12, nhưng khoảng 60 % nội dung là chuyện tối 19/12 (3 agent đã tắt, "đang chạy cả 5"…). Hai phiên Claude (cày vàng và HLM36) cùng ghi vào file này nên dễ đè nhau.
5. **Thư mục tư duy (`tai_lieu/thiet_ke/`) trộn 4 loại**: tư duy đã duyệt, 6 bản nháp cũ không ai đọc nữa (có 19 đường dẫn hỏng), kế hoạch đang chạy, và đề bài giao agent.
6. **File thử một lần nằm cạnh file đang dùng.** `nao_pro/do/` có 31 file, trong đó 10 file `goc_*` là một lần nghiên cứu đã xong; tên kiểu `thu1.py`, `thu2.py`, `thu3.py` không nói lên việc gì, mà lại đang được thước chấm nạp.
7. **Thư mục tạm dùng chung**: 29.000 file, 7,4 GB, mọi agent bỏ chung một chỗ (đã từng gây chuyện nạp nhầm file).

**Sắp lại thành thế nào** (thư mục code giữ nguyên chỗ, chỉ thêm 2 thư mục mới và dọn tài liệu):

```
Bot_auto/
├─ README · TIEN_DO · CHOT · NHAT_KY   4 file vào cửa; TIEN_DO chỉ còn 1 trang, trỏ tới từng việc
├─ nao/  mon/  nao_pro/  nao_boss_moi/   các bộ não: GIỮ NGUYÊN CHỖ
├─ cham/                                 thước chấm (Claude chính giữ; đang được tạo)
├─ san_boss/  do_dac/  bo_nho/           cày vàng, nền đọc game, ghi chú bộ nhớ: GIỮ NGUYÊN CHỖ
├─ dong_bang/        MỚI  mọi bản não đóng băng về một mối: boss_<mã>/, pro_<mã>/
├─ luu/              MỚI  kho đồ cũ không ai dùng nữa (não boss cũ, bản nháp, file thử)
├─ tai_lieu/         có thêm mục lục: cái nào là bản hiện hành, cái nào là lịch sử
└─ …/ban_ghi/        chỉ còn dữ liệu trận (không còn code), có luật giữ bao lâu
```

**Được lợi gì:** agent mới đọc 5 phút là biết đang ở đâu; dọn dữ liệu không còn sợ xoá nhầm não đang chạy; ổ đĩa không đầy; tìm kiếm không ra 15 bản sao của cùng một file; hai phiên Claude không ghi đè nhau.

**Rủi ro:** phần tài liệu gần như không có rủi ro. Phần dời bản đóng băng phải dừng cày vàng khoảng 10 phút; làm sai thì cày vàng không bật lại được, nên có bước thử khô trước khi bật và cách lùi lại trong 1 phút.

**Mất bao lâu:** dọn ảnh 10 phút. Tài liệu 40–60 phút (một agent). Gom file thử 30 phút. Dời bản đóng băng 30 phút, trong đó cày vàng nghỉ khoảng 10 phút.

**Điều tôi cố ý KHÔNG làm:** không đổi tên / đổi chỗ `nao/`, `mon/`, `nao_pro/`, `nao_boss_moi/`, `san_boss/`, `do_dac/`, `bo_nho/`. Khoảng 95 dòng code tìm nhau bằng "thư mục anh em bên cạnh"; đổi một tên là phải sửa hàng chục file và mọi bản đóng băng cũ hỏng theo. Đang chạy ổn thì để yên.

---

## 2. Bản đồ hiện tại

Tổng: 37 GB, khoảng 268.000 file. Bỏ dữ liệu ra thì code + tài liệu chỉ khoảng 5 MB. Git theo dõi 491 file của `Bot_auto/`, file lớn nhất 660 KB: **git sạch, không có file nặng.**

| Thư mục | Để làm gì | Ai dùng | Số file · dung lượng | Ghi chú |
|---|---|---|---|---|
| `README.md`, `TIEN_DO.md`, `CHOT.md`, `NHAT_KY.md` | Cửa vào, trạng thái, luật chốt, lịch sử | Mọi phiên, mọi agent | 4 · 61 KB | `README` liệt kê `nao_pro/` hai lần, thiếu `nao_boss_moi/`, `ban_giao/`, `cham/`. `TIEN_DO` lẫn chuyện cũ (117 dòng). `CHOT` 208 dòng, ổn |
| `nao/` | Não né + farm, bản khoá | **Mọi não và cày vàng** nạp (`choi`, `duong`, `kieu`, `nguy`…) | 20 · 240 KB | 13 module + 3 bộ kiểm / mổ (`kiem_*`, `mo_xe`) + 3 JSON. Không đụng |
| `mon/` | Phần chung 2 não | `nao_pro/` (bản sống), `nao_boss_moi/`; cày vàng dùng bản đóng băng cạnh não | 30 · 396 KB | 11 module chạy, 9 `kiem_*`, 7 `do_*` (thước), 2 JSON, 1 ảnh mẫu. 3 file mới chưa vào git (`so_dich*`) |
| `nao_pro/` | Não chuyên nghiệp HLM36 | `vong_pro.py` (điểm vào), agent đang sửa | 22 ở gốc + `do/` 34 + `ho_so/` 4 · 656 KB | Gốc trộn: não (`nao_pro`, `cua_pro`, `vong_noi`, `mon_danh`, `dich_pro`, `goc`), điểm vào (`vong_pro`, `phong_khoa`, `an_toan` mới), thước (`dat_lo`, `dem_*`), bộ kiểm (`kiem_*`, `dien_tap`), mổ (`mo_tran`). `ho_so/` là dữ liệu do tool sinh ra |
| `nao_pro/do/` | Bàn chấm offline + nghiên cứu | `kiem_canh.py` → `canh.py`; `dat_lo.py` → `loai_goc.py` | 31 .py + 2 JSON + README | Đang dùng: `canh`, `tre`, `loai_goc`, `gon`, `chung`, `ban_cham`, `mo_hinh`, `khop` và chuỗi `thu1/2/3`, `bang_dinh`, `ai_dinh_f` (bị `loai_goc` nạp). Nghiên cứu đã xong: 10 file `goc_*`. `goc_bang.json` có 2 bản y hệt |
| `nao_boss_moi/` | Não boss hiện tại (`09019810`, tạm dừng) | Bản đóng băng `1ceffab7` của nó đang cày vàng | 11 · 268 KB | Y hệt bản đóng băng `dong_bang_09019810/moi_09019810` |
| `nao_boss/` | Não boss CŨ (`0f53171b`) | Không ai chạy. Chỉ còn là giá trị mặc định dự phòng ở `nick.py:14`, `tim_boss.py:30` | 10 · 164 KB | Y hệt bản đóng băng `nao_dong_bang/cu_0f53171b`. 9 tên file trùng với `nao_boss_moi/` |
| `cham/` | Thước chấm, bảng điểm | Claude chính | đang được tạo (15:1x đã có 2 file) | Của agent khác, tôi không đụng |
| `san_boss/` (code) | Cày vàng / săn boss | **Phiên cày vàng, chạy 24/24** | 37 file ở gốc + `mau/` 7 + `du_lieu/` 2 | Chạy thật: `canh_cay.sh` → `cay_vang.sh` → `tim_boss.py` → `nick.py` × 4, `chup_anh.py`, `dieu_phoi`, `vung_boss`, `nhat_hut`, `nhat_thuong`, `do_tui`, `doc_vang`, `xep_boss`, `mo_nick`. Bàn thử: `thu_*`, `kiem_*`. Bảng / mổ: `bang_*`, `gop_lo`, `mo_bom`, `san_trong`, `xem_boss`, `sot_that`, `do_hut`. Lẫn file trạng thái: `luot_thuong.json` (đang trong git, đổi mỗi trận), `.khoa`, `BO_DARK_HERO`, `nhat_ky.jsonl` 15 MB |
| `san_boss/ban_ghi/` | Dữ liệu trận boss | Cày vàng ghi liên tục | ~265.000 · **35 GB** | Ảnh 33,7 GB (19/12: 13 GB; 20/12 tới 14:39: 20,6 GB). Trận ghi `.jsonl.gz` 1,2 GB. ~120 file log. **Lẫn code đang chạy**: `dong_bang_1ceffab7/`, `dong_bang_09019810/`, `dong_bang_48d21383/`, `nao_dong_bang/` |
| `do_dac/` (code) | Tên là "đo đạc" nhưng thật ra có 3 thứ | Xem ghi chú | 21 · 230 KB | (a) **Nền mà ai cũng nạp**: `doc_game`, `ghi`, `phim`, `phong_do`, `lai`, `chay_roi.py`, `nang.sh`, `mua_radar` (bị `doc_vang` nạp). (b) Công cụ đo một lần: `chay_do`, `do_*`, `phan_tich*`, `kiem_o_moi`, `xep_radar`. (c) `SO_DO.md` (37 file khác trỏ tới) |
| `do_dac/ban_ghi/` | Trận ghi HLM36 + kết quả kiểm | `vong_pro`, `dat_lo`, `canh`, `tre`, `kiem_so_dich` | 1.244 · 602 MB | 87 trận ghi (~126 MB). `gon_hlm36/` 464 MB (file gọn, sinh lại được). `kq_buoc0_vong1/`. **Lẫn code**: `nao_dong_bang/` có 10 bản `pro_<mã>` + 2 thư mục dở `boss_ke_opus_dang_do`, `dang_do_1556` |
| `bo_nho/` | Ghi chú ô nhớ + công cụ dò | Tra cứu; code không nạp | 31 · 24 MB | 7 .md, 5 .py, `do/` 19 file số liệu (1 file 24 MB ngoài git). Ổn, không đụng |
| `tai_lieu/thiet_ke/` | Tư duy / thiết kế | Mọi agent | 17 · 592 KB | Hiện hành: `ke_hoach_pro_v2`, `nao_chuyen_nghiep`, `mon_chung`, `nao_san_boss`, `nao_tong_hop`, `boss_tong_hop`, `thao_luan_slide_20261220`, `pro_tan_cong`, `pro_nen_tang`. Nháp cũ: `boss_claude`, `boss_codex_a/b`, `nao_claude`, `nao_codex_a/b` (3 file sau không ai trỏ tới). Đặt nhầm chỗ: 2 file `de_bai_*` |
| `tai_lieu/ban_giao/` | Trạng thái + cách làm tiếp từng việc | Agent nối việc | 4 · 92 KB | `hlm36` (233 dòng, 12 mục), `nao_boss`, `phan_chung`, `so_dich`. Thiếu file cho cày vàng |
| `tai_lieu/phan_tich/` | Review từng lô (Codex, Opus) | Tra cứu | 28 · 728 KB | Tên `<ngày>_<việc>.md`: tốt. `video/` 11 file. 2 file `.id` (mã phiên Codex) |
| `tai_lieu/de_bai/` | Đề bài giao Codex | Tra cứu | 5 · 20 KB | Chỉ có đề 19/12; đề 20/12 lại nằm ở `thiet_ke/` |
| `tai_lieu/video_pro/`, `video_pro2/`, `VIDEO_*.md`, PDF | Phân tích video người pro (xong 38/38) | Tra cứu | 50 + 1.240 · 1,8 GB | Phần nặng đã ngoài git. Xong việc, không đụng |

**Phụ thuộc ra ngoài `Bot_auto/`** (đổi chỗ những thứ này là hỏng cả cày vàng lẫn HLM36): `cap/phong.py`, `dylib/chuot.py`, `dylib/cua_so.py`, `treo/xep_do.py`, `treo/mua_do.py`, `treo/dang_nhap.py`, **`train/chung/` + `train/dieu_khien/` + `train/mau/v_x.png`** (qua `do_dac/phong_do.py`; `train/` ghi là "đã dừng" nhưng phần này vẫn đang được nạp), `~/SacNuocAutoClick/` (module `macro`, môi trường Python).

**Cày vàng nạp những gì** (mỗi cụm 10 trận mở lại tiến trình mới): `san_boss/*.py` + `*.sh` bản đang nằm trên đĩa; `do_dac/` (7 file nền + `nang.sh`, `chay_roi.py`); `nao/` bản sống (qua `nick.py`); não + `mon/` + `nao/` trong `san_boss/ban_ghi/dong_bang_1ceffab7/` (trong đó `do_dac` là liên kết mềm trỏ ngược về `Bot_auto/do_dac`); `cap/`, `dylib/`, `treo/`, `train/` như trên.

**Não pro nạp những gì**: `nao_pro/` + `nao/` + `mon/` bản sống; `do_dac/` (nền); `cap/`, `train/` (dựng phòng), `treo/` (mua / xếp đồ). Ghi trận vào `do_dac/ban_ghi/`, tự đóng băng vào `do_dac/ban_ghi/nao_dong_bang/pro_<mã>` (`vong_pro.py:196`). **Dấu bản `BAN`** = băm mọi file `.py` / `.json` ở tầng gốc của `nao_pro/`, `nao/`, `mon/`: sửa cả một dòng chú thích ở đó cũng đổi dấu bản.

**Trùng tên module** (13 tên): 9 tên giữa `nao_boss/` và `nao_boss_moi/`; `do_bang_v` (`do_dac/` và `mon/`, hai việc khác nhau); `cua_so` (`nao/` và `dylib/`); `goc` (`nao_pro/` và `tai_lieu/video_pro/`); `thu1` (`nao_pro/do/` và `bot2000/`).

**Tài liệu nói ngược / lỗi thời:** `TIEN_DO.md` (mục BÀN GIAO 22:05, "TỐI NAY", bảng agent Fable cũ, PID cũ); `README.md` (bảng cây thư mục); `CHOT.md` mục 3 còn "sân test chỉ 1 nick BLUEE" song song với phần HLM36 mới (hai dòng luật cũ mà báo cáo soát quy trình nêu đã được sửa). 21 link gãy: 19 trong 3 bản nháp `boss_*`, 2 trong `*_tom_tat.md`.

---

## 3. Cấu trúc đích và lý do

### Nguyên tắc
1. **Bốn loại không để lẫn:** code đang sống · bản đóng băng · dữ liệu (trận ghi, ảnh, log) · tài liệu.
2. **Thư mục code giữ phẳng, giữ tên.** Code tìm nhau bằng `os.path.join(D, "..", "nao")`; bản đóng băng cũng dựa vào cách đó.
3. **Tên file nói loại file** (quy ước này đã có sẵn và `tim_boss.py:32` đang dựa vào nó để tính mã bản): `kiem_` bộ kiểm · `do_` thước đo · `thu_` bàn thử · `mo_` mổ trận · `dem_` đếm · `bang_` bảng · `xem_` xem. Không tiền tố = code chạy thật.
4. **Mỗi file trạng thái chỉ một phiên được ghi.**

### Từng nhóm

| Nhóm | Đích | Lý do |
|---|---|---|
| 4 file vào cửa | Giữ chỗ. `TIEN_DO.md` rút còn 1 trang: bảng "việc · trạng thái 1 câu · file chi tiết · phiên nào ghi". Chi tiết từng việc nằm ở `tai_lieu/ban_giao/<việc>.md` | Đọc 5 phút biết đang ở đâu; hai phiên không còn ghi chung một file dài |
| `tai_lieu/` | Thêm `tai_lieu/README.md` (mục lục: hiện hành / lịch sử). `thiet_ke/` chỉ giữ tư duy đã duyệt + kế hoạch đang chạy. Đề bài về `de_bai/`. Nháp cũ về `luu/`. Thêm `ban_giao/cay_vang.md` | Hết cảnh mở `thiet_ke/` thấy 17 file không biết đọc cái nào |
| `dong_bang/` (mới, ngoài git) | `dong_bang/boss_<mã>/` và `dong_bang/pro_<mã>/`, kèm `README.md` ghi bản nào đang chạy thật. Chỗ cũ để lại liên kết mềm nên **không phải sửa dòng code nào** | Code đang chạy không nằm trong thư mục dữ liệu nữa; một kiểu tên; tìm kiếm trong `nao_pro/`, `san_boss/` hết ra bản sao |
| `luu/` (mới, trong git) | `luu/nao_boss_cu/`, `luu/thiet_ke_nhap/`, `luu/do_goc/`, `luu/san_boss_thu/`. Kèm `README.md`: "trong này không ai nạp, không ai sửa, chỉ tra cứu" | Một chỗ duy nhất cho đồ cũ; không xoá gì nên không mất gì |
| `…/ban_ghi/` | Giữ nguyên hai chỗ (`san_boss/ban_ghi/`, `do_dac/ban_ghi/`), chỉ còn dữ liệu. Thêm luật giữ: ảnh giữ ngắn, trận ghi giữ lâu | Đổi chỗ phải sửa `tim_boss`, `nick`, `vong_pro`, `dat_lo`, `canh`, `tre`, `kiem_so_dich` và mọi tài liệu: không đáng |
| Git | Bỏ theo dõi file trạng thái (`luot_thuong.json`), thêm `.gitignore` cho công tắc và `dong_bang/` | `git status` hết báo "đã sửa" giả mỗi trận |

### KHÔNG đụng, và vì sao
- **`nao/`, `mon/`, `nao_pro/` (tầng gốc), `nao_boss_moi/`, `san_boss/*.py`, `do_dac/*.py`, `bo_nho/`**: đang chạy hoặc đang được agent khác sửa; đổi tên thư mục phải sửa ~95 dòng `sys.path` và làm hỏng mọi bản đóng băng.
- **Tên `do_dac/`**: tên không đúng nghĩa (chứa cả nền đọc game) nhưng 10 file của `san_boss/`, 6 của `nao/`, 4 của `nao_pro/` trỏ vào. Chỉ ghi rõ trong `README` 7 file nào là nền.
- **Tên `nao_boss_moi/`**: để nguyên tới khi làm lại não boss; lúc đó mới bàn đổi thành `nao_boss/`.
- **`tai_lieu/video_pro/`, `video_pro2/`, `phan_tich/video/`**: việc đã xong, 1,8 GB, `.gitignore` đang chặn đúng theo đường dẫn hiện tại; dời là có nguy cơ đưa nhầm 1,8 GB vào git.
- **`san_boss/thu_*.py`, `kiem_*.py`**: tên là "thử" nhưng là bàn thử có ghi trong bàn giao, còn dùng.
- **`cap/`, `dylib/`, `treo/`, `train/chung`, `train/dieu_khien`, `~/SacNuocAutoClick/`**: cày vàng và HLM36 đang nạp.
- **Chưa khuyên làm bây giờ** (lợi có, nhưng phải sửa nhiều file sống): tách `kiem_*` / `do_*` ra thư mục con riêng trong `mon/`, `nao_pro/`; chia `do_dac/` thành "nền" và "đo"; chia `san_boss/ban_ghi/` theo ngày.

---

## 4. Việc theo ĐỢT

**Điều kiện chung trước mọi đợt:**
- Người dùng cho phép **commit một mốc** trước khi bắt đầu (hiện `Bot_auto/` có 11 file đã sửa + 18 file mới chưa commit; không có mốc thì không lùi sạch được). Mỗi đợt xong là một commit riêng. Lùi = `git revert <commit của đợt>`.
- Một người làm một đợt. Báo phiên cày vàng trước khi đụng file nó hay ghi (`TIEN_DO.md`, `CHOT.md`, `san_boss/`).
- File chưa vào git thì dùng `mv` thường; file đã vào git dùng `git mv`. Không tạo `.bak`.
- Mọi lệnh dưới đây chạy từ `/Users/mai.ngx/BomberTool/Bot_auto`.

### Đợt B0 · GẤP · dọn ảnh (cần người dùng cho phép xoá; không ảnh hưởng tiến trình nào)
- **Ứng viên xoá:** các thư mục `san_boss/ban_ghi/2026*_anh/` cũ hơn mức người dùng chọn (câu hỏi 1). Cày vàng chỉ ghi và đọc ảnh của trận đang đánh, nên xoá thư mục cũ không ảnh hưởng nó.
- **Liệt kê trước, chưa xoá:** `find san_boss/ban_ghi -maxdepth 1 -type d -name '2026*_anh' -mmin +360 | wc -l` (ví dụ mức 6 giờ), kèm `du -sck` để biết thu về bao nhiêu.
- **Không đụng:** `*.jsonl.gz`, `*.don.txt`, log, `ket/` (57 MB ảnh lúc kẹt), `dong_bang_*`, `nao_dong_bang/`.
- **Sau đó** (việc của phiên cày vàng, sửa `cay_vang.sh` lúc đổi cụm): thêm một dòng tự dọn ảnh cũ ở đầu mỗi cụm, để không phải nhớ.
- **Ứng viên khác, cần cho phép:** `do_dac/ban_ghi/gon_hlm36/` 464 MB (sinh lại được bằng `nao_pro/do/gon.py`; chỉ xoá khi thiếu chỗ); thư mục tạm của phiên (câu hỏi 3).
- **Kiểm:** `df -h /Users` thấy chỗ trống tăng; `tail san_boss/ban_ghi/cay_vang.log` vẫn chạy.
- **Lùi:** không lùi được (xoá thật). Vì vậy mới cần người dùng cho phép.

### Đợt A · chỉ tài liệu và ghi chú (không ảnh hưởng tiến trình nào)
**Điều kiện:** agent `a94992157d363b776` đã xong (nó đang đọc / ghi `ke_hoach_pro_v2.md`, `hlm36.md`, `mau_de_bai.md`). Báo phiên cày vàng: "5 phút tới đừng ghi `TIEN_DO.md`".

| # | Việc | Lệnh / quy tắc | Phải sửa link ở |
|---|---|---|---|
| A1 | Nháp thiết kế cũ vào kho | `mkdir -p luu/thiet_ke_nhap` rồi `git mv tai_lieu/thiet_ke/{boss_claude,boss_codex_a,boss_codex_b,nao_claude,nao_codex_a,nao_codex_b}.md luu/thiet_ke_nhap/` | `thiet_ke/boss_tong_hop.md:274` (3 link, vốn đang gãy vì trỏ `20261218_boss_*.md`) → `../../luu/thiet_ke_nhap/boss_*.md`. Link gãy bên trong 3 file nháp: để nguyên (lịch sử) |
| A2 | Đề bài về đúng chỗ | `mv tai_lieu/thiet_ke/de_bai_buoc0_vong1.md tai_lieu/thiet_ke/de_bai_buoc1.md tai_lieu/de_bai/` (2 file chưa vào git). `mau_de_bai.md` của agent đang làm: cũng nên nằm ở `tai_lieu/de_bai/` | `ban_giao/hlm36.md:190`, `ban_giao/so_dich.md:3`: `../thiet_ke/de_bai_…` → `../de_bai/de_bai_…`. CLAUDE.md dòng "Mẫu đề bài" (Claude chính sửa) |
| A3 | `TIEN_DO.md` còn 1 trang | Viết lại theo khung dưới. Mọi đoạn của 19/12 (BÀN GIAO 22:05, TỐI NAY, bảng agent Fable cũ, mục 1–4, bảng "Review Codex") chuyển nguyên văn xuống cuối `NHAT_KY.md` dưới tiêu đề "Trạng thái tối 19/12" | Không |
| A4 | Trạng thái cày vàng có file riêng | Tạo `tai_lieu/ban_giao/cay_vang.md`: chuyển đoạn "CÀY VÀNG 3 NICK…" + bảng Nick / PID + mục "Cần nhớ" về map vàng từ `TIEN_DO.md` sang. **Chỉ phiên cày vàng ghi file này** | `TIEN_DO.md` trỏ tới; `san_boss/THEM_NICK.md` giữ nguyên |
| A5 | Mục lục tài liệu | Tạo `tai_lieu/README.md`: bảng 3 cột "đang hiệu lực · đọc khi nào · file"; mục "lịch sử, chỉ tra cứu" (phan_tich theo ngày, video, `luu/`) | `Bot_auto/README.md` trỏ tới |
| A6 | Sửa `Bot_auto/README.md` | Bỏ dòng `nao_pro/` lặp; `nao_boss/` ghi "cũ"; thêm `nao_boss_moi/`, `cham/`, `dong_bang/`, `luu/`, `tai_lieu/ban_giao/`; thêm đoạn "7 file nền trong `do_dac/`: `doc_game`, `ghi`, `phim`, `phong_do`, `lai`, `chay_roi.py`, `nang.sh`: cấm đổi tên"; thêm bảng tiền tố tên file (mục 5) | Không |
| A7 | Link gãy lẻ | `phan_tich/20261219_boss_lo1_tom_tat.md`, `20261219_pro_lo1_tom_tat.md`: link viết theo gốc kho → sửa thành tên file trần | Không |
| A8 | `CHOT.md` mục 3 | Thêm 1 dòng đầu mục: "phần sân test BLUEE là của giai đoạn né 18/12; HLM36 xem mục 11 + `ke_hoach_pro_v2.md`". Không xoá chữ nào của người dùng | Không |

**Khung `TIEN_DO.md` mới (≤ 40 dòng):**
```
# Bot_auto · Đang ở đâu        Cập nhật: <ngày giờ> · <ai>
| Việc | Trạng thái (1 câu) | Chi tiết, việc kế | Phiên được ghi |
| Não pro HLM36 | … | tai_lieu/thiet_ke/ke_hoach_pro_v2.md mục "Tiến độ" + ban_giao/hlm36.md | phiên HLM36 |
| Cày vàng | … | tai_lieu/ban_giao/cay_vang.md + san_boss/THEM_NICK.md | phiên cày vàng |
| Não boss | tạm dừng 19/12 23:30 | ban_giao/nao_boss.md | — |
| Phần chung mon/ | … | ban_giao/phan_chung.md | — |
## Đang chạy lúc này (agent, Codex: mã + việc + giờ mở)
## Người dùng đang chờ gì
## Luật chạy chung (5 dòng) + lệnh hay dùng (5 dòng)
```
**Kiểm sau khi làm:** chạy lại `link.py` (số link gãy không tăng, 5 link ở A1 / A7 hết gãy); `grep -rn "thiet_ke/de_bai_buoc\|thiet_ke/boss_c\|thiet_ke/nao_c" --include='*.md' . ../CLAUDE.md` ra rỗng; `git status --short` chỉ có `R` / `M` / `A` của file `.md`; `wc -l TIEN_DO.md` ≤ 40.
**Lùi:** `git revert` commit của đợt (hoặc trước khi commit: `git mv` ngược + `git checkout -- <file>`).

### Đợt B · gom file thử, rác, dữ liệu lẫn trong code

| # | Ứng viên | Đề xuất | Điều kiện | Ghi chú |
|---|---|---|---|---|
| B1 | `san_boss/luot_thuong.json` (trong git, đổi mỗi trận) | `git rm --cached san_boss/luot_thuong.json` (file trên đĩa giữ nguyên) + thêm vào `.gitignore` | Không ai phải dừng | Thêm luôn vào `Bot_auto/.gitignore`: `san_boss/*.khoa`, `san_boss/BO_DARK_HERO`, `san_boss/TAT_CANH`, `san_boss/DANG_SUA`, `dong_bang/`, `.DS_Store` |
| B2 | 10 file nghiên cứu "chỗ thả gốc" đã xong: `nao_pro/do/goc_thu.py`, `goc_thu2.py`, `goc_re.py`, `goc_re2.py`, `goc_re3.py`, `goc_test.py`, `goc_dl.py`, `goc_lay.py`, `goc_gop.py`, `goc_bang.py` + `nao_pro/do/goc_bang.json` (bản trùng; bản đang dùng là `nao_pro/goc_bang.json`) | `mkdir -p luu/do_goc && git mv nao_pro/do/goc_*.py nao_pro/do/goc_bang.json luu/do_goc/`. Chạy lại khi cần: `PYTHONPATH=nao_pro/do:nao_pro:nao python luu/do_goc/<file>` | Agent đang sửa `nao_pro/` đã xong; không có lô trận đang chạy | Sửa `nao_pro/do/README.md` bước 4. **Không sửa** chú thích trong `nao_pro/goc.py:5` (sửa là đổi dấu bản `BAN`) |
| B3 | `nao_pro/do/thu1.py`, `thu2.py`, `thu3.py`, `khop.py`, `bang_dinh.py`, `ai_dinh_f.py` | **Để nguyên.** Tên xấu nhưng `loai_goc.py` (thước chấm) nạp cả chuỗi. Ghi chú trong `do/README.md`. Đổi tên có nghĩa: để người giữ thước làm khi gom về `cham/` | — | Đây là chỗ đáng lo nhất về lâu dài: thước chấm đang đứng trên 3 file tên "thử" |
| B4 | `nao_pro/do/loai.py`, `chot.py`, `hieu_chuan.py`, `tieu.py`, `soi_vong.py`, `dien_tap_goc.py`, `dien_tap_dinh.py`, `cham_test.py` | **Để nguyên** (dụng cụ chẩn đoán còn ghi trong README và bàn giao) | — | |
| B5 | `do_dac/ban_ghi/nao_dong_bang/boss_ke_opus_dang_do/`, `dang_do_1556/` (ảnh chụp code làm dở hôm 19/12, ngoài git) | Chuyển vào `dong_bang/_do_dang_1219/` ở đợt C1, hoặc **cần người dùng cho phép xoá** | Đi cùng C1 | Việc của 2 agent đó đã có bản commit sau |
| B6 | `san_boss/thu_luoi.py`, `san_boss/tach_moc.py` (không file nào nhắc tới) | `mkdir -p luu/san_boss_thu && git mv san_boss/thu_luoi.py san_boss/tach_moc.py luu/san_boss_thu/` | Báo phiên cày vàng. Hai file này không nằm trong đường chạy | Lợi ít; bỏ qua cũng được |
| B7 | `nao_pro/ho_so/*.json` (4 hồ sơ máy do `so_dich` sinh, chưa vào git) | **Giữ chỗ** (code đọc ở đó). Cho vào git khi bước 1 "sổ địch" đạt | — | Dữ liệu học được, nhỏ (~130 KB), đáng giữ |
| B8 | `tai_lieu/CHIEU_PRO_38_TRAN.pdf` (6,3 MB, chưa vào git); nguồn slide ở thư mục tạm `scratchpad/slide/dung.py` | Chép `dung.py` về `tai_lieu/slide_38_tran/dung.py` (thư mục tạm có thể bị hệ thống dọn); PDF thêm vào `.gitignore` | Không ai phải dừng | Nguồn slide hiện CHỈ có ở thư mục tạm: dễ mất |
| B9 | `do_dac/do_bang_v.py` trùng tên `mon/do_bang_v.py` | Để nguyên, ghi chú trong README (bản `do_dac` là phép đo trong trận 19/12, bản `mon` là thước phát lại) | — | Không ai `import do_bang_v` nên chưa gây lỗi |
| B10 | `nao_boss/` cũ | Xem C2 (phải sửa 2 dòng code sống nên xếp vào đợt C) | — | |

**Kiểm sau B1:** `git status --short san_boss/` không còn `luot_thuong.json`; file vẫn còn trên đĩa; log cày vàng vẫn chạy.
**Kiểm sau B2:** `~/SacNuocAutoClick/.venv/bin/python -m py_compile nao_pro/do/*.py`; chạy lại `do_thi.py`, mục "FILE NAP GI" của `nao_pro/do/*` không còn tên `goc_thu`, `goc_re*`, `goc_dl`; `python nao_pro/kiem_canh.py` và bộ kiểm nhanh (`kiem_nhanh` agent đang viết) vẫn qua; dấu bản `BAN` không đổi (in bằng `vong_pro.py --xem <một trận>` trước và sau).
**Lùi:** `git revert`, hoặc `git mv` ngược.

### Đợt C · di chuyển code (phải dừng tiến trình liên quan)

**C1 · gom bản đóng băng về `Bot_auto/dong_bang/`** (thư mục ngoài git: dùng `mv`, không phải `git mv`)

Bảng đổi tên:
| Cũ | Mới |
|---|---|
| `san_boss/ban_ghi/dong_bang_1ceffab7/` (**đang cày vàng**) | `dong_bang/boss_1ceffab7/` |
| `san_boss/ban_ghi/dong_bang_09019810/`, `dong_bang_48d21383/` | `dong_bang/boss_09019810/`, `dong_bang/boss_48d21383/` |
| `san_boss/ban_ghi/nao_dong_bang/` (`cu_0f53171b`, `moi_5ba59ccd`) | `dong_bang/boss_cu/` |
| `do_dac/ban_ghi/nao_dong_bang/pro_<mã>/` (10 bản) | `dong_bang/pro_<mã>/` |
| `do_dac/ban_ghi/nao_dong_bang/{boss_ke_opus_dang_do,dang_do_1556}/` | `dong_bang/_do_dang_1219/` |

Cách làm để **không phải sửa dòng code nào**:
1. `mv` từng thư mục theo bảng.
2. **Làm lại liên kết mềm bên trong** (chúng viết theo độ sâu cũ `../../../`): trong mỗi `dong_bang/boss_*/`: `ln -sfn ../../do_dac do_dac`; nơi có `san_boss` thì `ln -sfn ../../san_boss san_boss`; trong `boss_cu/`: thêm `ln -sfn ../../nao nao`.
3. **Để lại liên kết mềm ở chỗ cũ**: `ln -s ../../dong_bang/boss_1ceffab7 san_boss/ban_ghi/dong_bang_1ceffab7` (tương tự 2 bản boss kia và `nao_dong_bang → ../../dong_bang/boss_cu`); `ln -s ../../dong_bang do_dac/ban_ghi/nao_dong_bang`. Nhờ vậy `tim_boss.py:253` (đường mặc định của não cày vàng), `vong_pro.py:196` (chỗ tự đóng băng), biến `NAO_CU`, và mọi tài liệu cũ vẫn đúng. `vong_pro.py` không bị sửa nên dấu bản `BAN` không đổi.
4. Viết `dong_bang/README.md`: bảng "mã · commit · ai đang dùng · đánh thật chưa".

**Điều kiện an toàn:**
- Phần `pro_*` (C1a): không có trận HLM36, không có bàn kiểm nào đang chạy với `NAO_CU`. Cày vàng không cần dừng.
- Phần `boss_*` (C1b): **cày vàng phải dừng hẳn**: `touch san_boss/TAT_CANH; touch san_boss/DUNG`, đợi tới khi không còn tiến trình `tim_boss.py`, `nick.py`, `chup_anh.py`, `cay_vang.sh`, `canh_cay.sh` (hết trận đang đánh, thường 3–5 phút). Việc dừng / bật là của phiên cày vàng hoặc người dùng, không phải agent sắp xếp.
- Trước khi làm, tìm lại mọi chỗ nhắc (agent khác có thể vừa thêm): `grep -rn "nao_dong_bang\|dong_bang_" --include='*.py' --include='*.sh' --include='*.json' --include='*.md' . | grep -v "/ban_ghi/2026"`.

**Kiểm trước khi bật lại cày vàng** (đều không đụng game):
- `ls -L san_boss/ban_ghi/dong_bang_1ceffab7/moi_1ceffab7/nao_boss.py dong_bang/boss_1ceffab7/do_dac/ghi.py dong_bang/boss_1ceffab7/mon/bang_v.py` đều ra file.
- `find dong_bang san_boss/ban_ghi do_dac/ban_ghi -maxdepth 2 -type l ! -exec test -e {} \; -print` ra rỗng (không có liên kết chết).
- Thử khô: `cd san_boss && NAO_BOSS=san_boss/ban_ghi/dong_bang_1ceffab7/moi_1ceffab7 python thu_kho.py ban_ghi/<một trận MT mới nhất>_MT.jsonl.gz MT` chạy hết, không báo thiếu module; `python kiem_tim.py` qua.
- HLM36: `NAO_CU=do_dac/ban_ghi/nao_dong_bang/pro_be1344bc python nao_pro/do/tre.py ca` chạy như trước.
- Bật lại theo `san_boss/THEM_NICK.md`; dòng đầu log cụm mới phải có `não boss: san_boss/ban_ghi/dong_bang_1ceffab7/moi_1ceffab7` và trận đầu kết thúc bình thường.

**Lùi (1 phút):** xoá các liên kết mềm ở chỗ cũ, `mv` ngược theo bảng, chạy lại `ln -sfn ../../../do_dac do_dac` (và `../..` cho `san_boss`, `../../../nao` cho `nao`) trong từng thư mục.

**Về sau (không gấp):** khi sửa `tim_boss.py` vì lý do khác thì đổi luôn đường mặc định sang `dong_bang/boss_1ceffab7/moi_1ceffab7`, rồi bỏ liên kết mềm.

**C2 · cất não boss cũ**
- `mkdir -p luu && git mv nao_boss luu/nao_boss_cu`
- Sửa 2 dòng code sống: `san_boss/nick.py:14` (`or "nao_boss"` → `or "nao_boss_moi"`), `san_boss/tim_boss.py:30` (`"nao_boss"` → `"nao_boss_moi"`). Hai chỗ này chỉ dùng khi không ai đặt biến `NAO_BOSS`; cày vàng luôn đặt.
- Sửa chữ: `nick.py` dòng 8–9 (lời mô tả), `README.md`, bảng "Thư mục code" của `TIEN_DO.md`, `nao_pro/cua_pro.py:1` thì **không sửa** (đổi dấu bản).
- **Điều kiện:** làm cùng lúc dừng cày vàng của C1b (vì đụng `nick.py`, `tim_boss.py`); phiên cày vàng đồng ý.
- **Kiểm:** `grep -rnE "\"nao_boss\"|\.\./nao_boss\b" --include='*.py' --include='*.sh' . | grep -v "/ban_ghi/\|^./luu/\|nao_boss_moi"` ra rỗng; `python san_boss/kiem_tim.py` qua; thử khô như C1.
- **Lùi:** `git revert`, hoặc `git mv luu/nao_boss_cu nao_boss` + `git checkout -- san_boss/nick.py san_boss/tim_boss.py`.

**C3 · để sau, chưa khuyên làm** (ghi lại để khỏi bàn lại từ đầu): `vong_pro.py` tính dấu bản `BAN` bỏ qua file có tiền tố `kiem_`, `do_`, `mo_`… như `tim_boss.py:32` đang làm (để phiên khác thêm bộ kiểm vào `mon/` không làm đổi dấu bản HLM36); tách bộ kiểm ra thư mục con; chia `do_dac/` thành nền và đo; chia `ban_ghi/` theo ngày; đổi `nao_boss_moi/` thành `nao_boss/`.

### Thứ tự khuyên
B0 (ngay khi người dùng trả lời câu 1) → B1 (ngay) → A (khi agent `a94992157d363b776` xong) → B2 (giữa hai lô HLM36) → C1a (lúc HLM36 nghỉ) → C1b + C2 (lần tới cày vàng dừng).

---

## 5. Quy ước giữ gọn về sau

**File mới để ở đâu**
| Loại | Chỗ | Tên |
|---|---|---|
| Code não / phần chung | thư mục não đó, tầng gốc | không tiền tố |
| Bộ kiểm, thước, bàn thử, mổ trận | cạnh code nó kiểm | `kiem_`, `do_`, `thu_`, `mo_`, `dem_`, `bang_`, `xem_` + việc. **Cấm tên `thu1.py`, `test2.py`, `tam.py`**: tên phải nói việc |
| Thước chấm + ngưỡng | `cham/` | chỉ Claude chính sửa |
| Thử một lần rồi bỏ | thư mục tạm riêng của agent, **không** để trong kho. Muốn giữ làm bằng chứng: `luu/<việc>_<ngày>/` | |
| Bản đóng băng | `dong_bang/boss_<mã>/`, `dong_bang/pro_<mã>/` | tool tự tạo; người không sửa bên trong |
| Trận ghi, ảnh, log, kết quả kiểm | `san_boss/ban_ghi/`, `do_dac/ban_ghi/` (ngoài git). Kết quả kiểm cần giữ: `do_dac/ban_ghi/kq_<việc>/` | `<ngày>_<giờ>_<nick hoặc loại>.…` |
| Thông số chỉnh được | JSON cạnh script | `thong_so_<việc>.json` |
| Trạng thái lúc chạy (công tắc, khoá, đếm lượt) | cạnh script, **luôn có trong `.gitignore`** | công tắc viết HOA: `DUNG`, `TAT_CANH` |
| Tư duy đã duyệt, kế hoạch | `tai_lieu/thiet_ke/` | không ngày (sửa đè); bản thay thế thì bản cũ vào `luu/` |
| Trạng thái + cách nối việc | `tai_lieu/ban_giao/<việc>.md` | một phiên ghi |
| Review, báo cáo | `tai_lieu/phan_tich/` | `<YYYYMMDD>_<việc>.md`, không sửa sau khi viết. Mã phiên Codex: file `.id` cùng tên cạnh nó |
| Đề bài giao agent / Codex | `tai_lieu/de_bai/` | `<YYYYMMDD>_<việc>.md` |

**Không được để lẫn**
- Code vào thư mục dữ liệu (`ban_ghi/`), dữ liệu vào thư mục code.
- Hai file cùng tên module ở hai thư mục cùng được nạp. Trước khi đặt tên mới: `find Bot_auto cap treo dylib -name '<tên>.py' -not -path '*/ban_ghi/*' -not -path '*/dong_bang/*'`.
- File `.py` ở tầng gốc thư mục tạm.
- Sửa chú thích trong `nao_pro/`, `nao/`, `mon/` giữa một lô trận (đổi dấu bản).

**Thư mục tạm**
- Mỗi agent một thư mục con: `scratchpad/<việc>_<4 ký tự cuối mã agent>/`. Chạy script tạm bằng `python -I`. Script tạm có `if __name__ == "__main__":`.
- Xong việc: thứ cần giữ chép về kho (theo bảng trên) rồi ghi trong báo cáo; còn lại coi như bỏ được. Thư mục tạm có thể bị hệ thống dọn bất cứ lúc nào: **không tài liệu nào trong kho được trỏ tới thư mục tạm như nguồn duy nhất** (hiện `TIEN_DO.md` trỏ `scratchpad/slide/dung.py`).
- Việc ăn chỗ (cắt ảnh, bản ghi giải nén) phải tự xoá khi xong.

**Hai phiên cùng làm một kho**
- Mỗi phiên chỉ ghi file trạng thái của mình (`ban_giao/cay_vang.md` hoặc `ke_hoach_pro_v2.md` / `ban_giao/hlm36.md`). `TIEN_DO.md`, `CHOT.md`, `CLAUDE.md`: sửa bằng công cụ Edit từng đoạn nhỏ, không ghi đè cả file.
- Phiên cày vàng không sửa `mon/`, `nao/` khi đang có lô HLM36.

**Câu đề xuất thêm vào CLAUDE.md** (Claude chính tự sửa, tôi không sửa):
> - **Giữ kho gọn** (chi tiết: `Bot_auto/tai_lieu/thiet_ke/ke_hoach_sap_xep.md` mục 5): code sống ở thư mục não; bản đóng băng ở `Bot_auto/dong_bang/`; dữ liệu trận ở `…/ban_ghi/` (không để code trong đó); đồ cũ vào `Bot_auto/luu/` chứ không xoá; tên file nói loại (`kiem_`, `do_`, `thu_`, `mo_`, `dem_`, `bang_`), cấm tên kiểu `thu1.py`.
> - **Thư mục tạm:** mỗi agent một thư mục con riêng, chạy `python -I`, không để `.py` ở tầng gốc; thứ cần giữ phải chép về kho trước khi báo xong.
> - **Ổ đĩa:** ảnh chụp trận chỉ giữ theo mức đã chốt; trước mỗi phiên dài xem `df -h`, dưới 20 GB thì báo người dùng.
> - **`TIEN_DO.md` chỉ 1 trang** trỏ tới `tai_lieu/ban_giao/<việc>.md`; mỗi file trạng thái chỉ một phiên ghi.

---

## 6. Câu hỏi cho người dùng

**1. Ảnh chụp màn hình lúc cày vàng đang chiếm 34 GB, ổ còn 29 GB, khoảng 1 ngày nữa đầy. Giữ ảnh thế nào?**
- A. (khuyên) Chỉ giữ ảnh 6 giờ gần nhất (khoảng 8 GB), tool tự xoá phần cũ hơn. Số liệu trận vẫn giữ đủ.
- B. Tắt hẳn chụp ảnh khi cày vàng, xoá ảnh cũ. Chỉ chụp khi thử bản não mới.
- C. Giữ hết, bạn sẽ tự chép sang ổ khác.

**2. File số liệu trận đã ghi (nhẹ, tổng khoảng 1,3 GB, dùng để kiểm bản não mới) giữ bao lâu?**
- A. (khuyên) Giữ hết, vì nhẹ và còn dùng.
- B. Giữ 7 ngày gần nhất, cộng các trận được nhắc trong báo cáo.
- C. Chỉ giữ các trận được nhắc trong báo cáo.

**3. Thư mục tạm của phiên làm việc này đã 7,4 GB (29.000 file). Dọn thế nào?**
- A. (khuyên) Chép thứ còn cần về kho (nguồn slide…), rồi xoá mọi thứ cũ hơn 2 ngày.
- B. Chép thứ còn cần về kho rồi xoá hết.
- C. Để nguyên.

**4. Thư mục não boss cũ (`nao_boss/`, không còn chạy, git vẫn giữ bản sao) xử lý sao?**
- A. (khuyên) Chuyển vào kho đồ cũ `luu/`, không xoá.
- B. Xoá khỏi thư mục làm việc (cần thì lấy lại từ git).
- C. Để nguyên.

**5. Việc dời bản não đóng băng ra chỗ riêng cần dừng cày vàng khoảng 10 phút. Làm lúc nào?**
- A. (khuyên) Lần tới cày vàng tự dừng hoặc bạn mở lại game thì làm luôn.
- B. Dừng cày vàng 10 phút ngay hôm nay để làm.
- C. Không dời, chỉ ghi biển "cấm xoá" trong thư mục đó.

*(Ngoài 5 câu trên: mỗi đợt cần bạn cho phép commit một lần trước và một lần sau, để lùi lại được.)*

---

## 7. Điều tôi không chắc

- **Tốc độ đầy ổ** tính từ dung lượng ảnh theo giờ của hôm nay (1,1–1,7 GB / giờ). Nếu đổi số nick hoặc số trận boss mỗi giờ thì khác.
- **`thu_kho.py` có chạy được với trận ghi của nick `MT`** (nick mới thay BLUEE từ 11:43) hay không: tôi chưa chạy, chỉ đọc lời mô tả đầu file. Nếu không, cần một phép thử khô khác trước khi bật lại cày vàng ở C1b.
- **Liên kết mềm đi qua liên kết mềm** (chỗ cũ → `dong_bang/` → `do_dac`): tôi đã lần theo cách `nick.py`, `vong_boss.py` ghép đường dẫn và thấy đúng, nhưng chưa thử thật. Vì vậy C1 có bước thử khô và làm phần `pro_*` trước.
- **Agent `a94992157d363b776` đang thêm file** (`cham/`, `nao_pro/an_toan.py`, sửa `do_dac/nang.sh`, `phong_khoa.py`, `vong_pro.py`, sắp có `danh_lo`, `kiem_nhanh`, `mau_de_bai.md`): bản đồ ở mục 2 chụp lúc 14:35–15:15, phần `nao_pro/` và `cham/` sẽ khác khi nó xong. Trước B2 và C1 phải chạy lại `do_thi.py` và lệnh `grep` nêu ở C1.
- **Bộ phân loại "đang dùng / đã xong" trong `nao_pro/do/`** dựa trên ai nạp ai và README, không dựa trên việc chạy thử. File tôi xếp "nghiên cứu đã xong" (`goc_*`) vẫn chạy lại được từ `luu/` bằng `PYTHONPATH`, nhưng `goc_re.py` có dùng đường dẫn theo vị trí file: cần xem lại 1 dòng đó khi dời.
- **`nao_pro/ho_so/`** tôi coi là dữ liệu nên giữ; chưa hỏi người viết `so_dich.py` có định đổi chỗ không.
- **Gốc `BomberTool/`** (ngoài phạm vi chính, chỉ nhận xét): `CLAUDE_TOOL.md`, `DO_ROI.md`, `PETS.md`, `dylib/cua_so.py`, `mo_tab/` đang **chưa vào git** (mất là không lấy lại được) trong khi luật ghi "chỉ commit `Bot_auto/`"; nên hỏi người dùng có cho commit cả ghi chú ở gốc không. Các thư mục tool tạm dừng (`bot2000/`, `toi_uu/`, `windows/`, `mo_tab/`, `anh/`, `claude_nho/`) có thể gom về một thư mục `tam_dung/` sau này, nhưng `cap/`, `treo/`, `dylib/`, `train/` thì KHÔNG được dời vì bot đang nạp.
