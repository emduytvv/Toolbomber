# Kế hoạch dựng gói NỐI RAY VÀO NÃO · bước 0 · 23/12/2026 ~16:20 · agent Opus high

Chưa viết dòng code não nào. Dòng mã ghi theo cây chính nhánh `bot-auto` (`00508cc`). Ray đọc ở `27ff8c1`. Tên tệp không có thư mục là ở `nao_pro/`.
Nhãn: [MÃ] đọc thấy trong code · [ĐO] tôi vừa đo bằng script tạm, **chưa ai thẩm định** · [TK] lấy từ `di_theo_ray.md` · [ƯỚC] ước lượng.

## 0. Số đo để chọn kiến trúc [ĐO]
Bàn cảnh, não NỀN lái, bốn trận (060749 + 232433 | 100307 + 100621), 76 cảnh × 4 s, khoảng 36.000 nhịp, chạy ở `nice` lúc máy còn việc khác. Ray chỉ được hỏi thêm bên cạnh, không lái. Script: `/private/tmp/claude-501/s/072625228524/scratchpad/kh_noi_ray/do_cam.py`, kết quả `a.txt`, `b.txt` cạnh đó.

| Câu hỏi | 060749 + 232433 | 100307 + 100621 |
|---|---|---|
| Nhịp não nền, p50 / p99 | 3,7 / 7,7 ms | 3,9 / 8,2 ms |
| Số lần gọi `San.tim` mỗi nhịp, p50 / p99 · giờ mỗi lần | 3 / 7 · 0,53 ms | 3 / 7 · 0,51 ms |
| Ray tìm MỘT đích, p50 / p99 / lớn nhất (không đặt trần nút) | 0,3 / 10,2 / 160 ms | 0,3 / 15,9 / 175 ms |
| Ray tìm chỗ thoát tới ô sạch trên SÂN THỬ, p50 / p99 | 1,1 / 4,8 ms | 1,1 / 4,5 ms |
| Ray tới ô NỐI trễ hơn đường ô quá 50 ms · mức giữa | 20 % · −6 ms | 28 % · +14 ms |
| Hỏi trước quả nối, còn trễ được ≥ 40 ms: hỏi theo ô từ chỗ lệch 9 px → từ điểm trên ray | 75,6 → 73,9 % | 78,4 → 67,1 % |
| – cùng điểm trên ray đó, hỏi theo RAY | **86,9 %** | **82,0 %** |
| Đứng trên đường, cửa ô bác `khong_co_o_tru`: ray vẫn còn ≥ 40 ms | 5 / 13 | 16 / 20 |
| Đứng trên đường, cửa ô CHO mà ray hết lối | 5 / 103 | 1 / 102 |
| Đường ô hết sạch lối mà ray còn · ray hết mà đường ô còn (nhịp) | 126 · 121 | 155 · 187 |

Đọc ra bốn điều: (1) không đủ giờ để thay mọi lần tìm theo ô bằng ray; (2) thả trên đường mà vẫn hỏi thoát theo ô thì mất lượt nối, vì đường ô bắt thân dạt về gần giữa ô trước; (3) hẹn nối phải lấy giờ tới của ray; (4) hai cách tìm bất đồng cả hai chiều nên cửa đặt phải hỏi cả hai.

## 1. Kiến trúc: lớp con `NaoRay`, cắm ở ba chỗ
**Chọn:** tệp mới `ray_nao.py` chứa `class NaoRay(NaoPro)` và `class CuaRay(CuaPro)`. Khoá `nua_o.ray.bat` tắt thì vòng chơi tạo `NaoPro` như cũ, code ray không được nạp. Khoá bật thì tạo `NaoRay`; ray nhận việc khi sân còn ≤ 14 thùng, giữ tới hết trận.

| Chỗ cắm | Ray làm gì | Vẫn của não cũ |
|---|---|---|
| **A. LÁI** | đổi (việc, đích) thành phím; duyệt phím; tìm lối trước khi cứu nguy | chọn việc, chấm điểm, bản đồ `kq` theo ô |
| **B. CỬA ĐẶT** | thêm lối thoát trên ray vào sân THỬ; xác nhận lối ấy trước khi cho bấm | mọi cửa: suất, ô bom, máy thả ngay, đếm ô thoát, hạn |
| **C. VÒNG NỐI** | giờ tới ô nối, điểm bấm, cách chờ trong ô | chọn gốc, chọn vòng, lịch, giờ bấm |

**Vì sao không cắm ở lớp sân như thiết kế B7.0:**
- `tim` / `tim2` phải trả đường tới MỌI ô. `ray.py` chỉ có tìm tới một nhóm đích. Bản đồ cả sân theo ray đo được 4,0 ms [TK B3] so với khoảng 0,5 ms của `San.tim`, mà mỗi nhịp gọi 3 lần. Riêng bản đồ chính đã làm nhịp não dài gấp đôi; `tran_chon` 2,8 ms sẽ cắt bớt việc được xét, nối tụt theo.
- `tim` còn mang `cam=`, `cho=9`, `qua=True` với nghĩa theo ô (`nao_pro.py:367,929,2131`, `cua_pro.py:429`). Ray chưa có nghĩa tương ứng.
- Cách tôi chọn đã có tiền lệ đang chạy: `SanDiem` (`cua_pro.py:50–61,307–310`) thêm một chỗ trú vào `kq` của sân thử. Ray làm đúng kiểu ấy.
- Tắt khoá giống nền vì không đi qua code mới, không phải vì rải `if` đúng chỗ.

### Một nhịp khi bật
```text
NaoPro.quyet (182, giữ nguyên) → BoNao.quyet (nao/viec.py:181, giữ nguyên)
 1 cua.moi_nhip → sân + lịch nguy           CuaRay: sân đủ trễ hết lối theo ô → hỏi ray trước khi chịu hạ trễ
 2 san.tim2 → kq theo Ô                     kq rỗng → _them_ray thêm chuỗi ô của tuyến ray (khoá ô*16+13)
 3 _chon → (việc, đích)                     giữ nguyên
 4 _huong(đích)          ★A: Mang(san) → TheoRay.nhip → LaiRay.nhip → phím; đặt cua.tren_duong từ thân thật
 5 cua.duyet_di(phím)    ★A: tuyến còn sống + quét phím < 316; hỏng thì vòng dự phòng của viec.py:210 thử phím khác qua cùng cửa
 6 _dat → cửa đặt        ★B: sân thử biết lối ray; ★C: _dat_vong bấm theo giờ ray
 7 đuôi quyet (224–240)  _khong_di_bua trả phím lối ray; _nhay_thoat, giữ mặt ném, _giu_sau_ranh giữ nguyên
```
**Ai giữ gì.** `NaoRay.rs`: cờ bật, `TheoRay`, `LaiRay`, chủ phím, `Mang` theo sân của nhịp, phím đã tính trong nhịp (`_huong` có thể bị gọi hai lần, `TheoRay.nhip` chỉ được gọi một). `VongNoi.kh`: hẹn. `CuaRay`: sân thử, số lần đã hỏi ray trong nhịp. `xoa()` xoá hết `rs`.

### Chỗ thiết kế nói mà code không cho, hoặc không cần
1. **Bóng điều khiển sẽ gần như không mở được trên đường dọc.** Mở đòn đòi thân lệch ≤ 15 px cả hai trục (`mon_danh.py:661,699`), đường dọc lệch 17. Đinh khiên đòi ≤ 8 px (`:715`, `lech_dinh`), đường nào cũng không đạt (đường dưới lệch 8,5). Thiết kế B7.4 ghi "chấp nhận, ghi số lần". Lô 28 chấm bằng bảng món nên không chấp nhận được. Đinh lướt không có điều kiện vị trí ở `mo_luot` / `xet_luot`; cửa đường vào vẫn xét.
2. **Bàn cảnh không kéo, không trượt thân** (`do/canh.py`, đoạn "mình đi": chỉ dừng ở giữa ô). Khúc cắt của ray dựa vào việc game kéo thân. Chạy ray trên bàn này thì khúc cắt không bao giờ xong đúng bài, số lọc sai. Phải thêm luật va vật vào bàn rồi chạy LẠI số nền (bước 0).
3. **347 ca bàn tay không kiểm bản bật**: `kiem_pro.py:24` dựng thẳng `NaoPro`. Bật khoá vẫn báo 347 đạt mà không nói gì về ray. Phải có chế độ dựng `NaoRay`.
4. **Farm tại đích không qua `_huong`** (`nao/viec.py:203` trả thẳng phím đang giữ). Bản đầu chấp nhận: thân chạy tiếp trên vạch, cửa phím mới vẫn duyệt.
5. **Không cần viết `_quyet_ray` chép lại `BoNao.quyet`, không cần sổ nháp.** Nền chốt phím trước rồi gọi `_dat` đúng một lần với phím ấy. Sổ nháp chỉ cần khi thử nhiều cặp (phím, Space) trong một nhịp; kiến trúc này không thử như vậy.

## 2. Các bước dựng
Làm ở cây mới, nhánh `noi-ray` từ `bot-auto`; `ray.py`, `lai_ray.py` lấy nguyên từ `di-ray`, tôi không sửa. PY = `~/SacNuocAutoClick/.venv/bin/python`. Mỗi bước một commit.
Khoá trong `thong_so_pro.json`: `nua_o.ray = {bat, viec: [...], cua, noi, mon}`; thiếu hoặc `bat` tắt thì mọi khoá con vô hiệu.
**Lọc nhanh** (mỗi bước): `do_dac/nang.sh "$PY" nao_pro/kiem_pro.py --ray` (chỉ ca RAY) + bàn cảnh con 060749, 232433, 100307, 100621 bước 7 s. **Lọc đủ** (bước 3, 5, 6): `KQ_NEN=<nền mới> bash cham/kiem_nhanh.sh <thư mục mới> 2`.

### Bước 0 · Khung lớp, bàn có va vật, phép so tắt = nền (~120 dòng)
- `ray_nao.py` mới: `NaoRay`, `CuaRay` rỗng, hàm `tao_nao(...)` chọn lớp theo khoá.
- Sửa nền đúng 5 chỗ, mỗi chỗ 1 dòng, giá trị mặc định y như cũ: `vong_pro.py:256` gọi `tao_nao`; `nao_pro.py:151` dùng `self.LOP_CUA`; `nao_pro.py:332` `h = self._huong_nhe(q)` (mặc định `q.huong`); `mon_danh.py:661` và `:715` hỏi `n.vung_mon(...)` (mặc định False).
- `do/canh.py`, `do/dien_tap.py`: biến môi trường `VA_VAT=1` dùng luật kéo / trượt đã đo (lấy lớp `Than` của `mo_phong.py`), mặc định tắt. `kiem_pro.py`: thêm `--ray`.
- `do_dac/thu_nua_o/di_ray/so_tat.py`: chạy cùng cảnh qua cây nền và cây mới, so từng quyết định và từng dòng log.
- Ca: `RAY-T1` tắt khoá thì lớp là `NaoPro`, module ray chưa nạp; `RAY-T2` thân trong bàn có va vật đi đúng bốn ca cắt B1.
- **Xong khi:** `so_tat` khác 0 dòng; 347 ca đạt; có thư mục số nền mới với `VA_VAT=1`. Rủi ro: số nền mới khác 35,2 %; so với số mới, không so với số cũ.

### Bước 1 · Ray lái "né" và "múa" (~170 dòng) — chạy trọn vẹn được từ đây
- `NaoRay`: `_ray_bat`, `_mang(san)`, `_ray_phim(dich)` (gọi `TheoRay` + `LaiRay`, nhớ trong nhịp), `_huong` (đè 1269; việc ngoài `viec` thì `super()`), `_huong_nhe`, `_them_tru` (đè 1796: chuyển sang `_them_ray`), `_cuu_nguy` (đè 1106: ray còn tuyến sống trên sân gấp thì đi; hết thật thì đá, nhảy, khiên như cũ, rồi `Mang.cuu`, cuối cùng `_cuu_diem` ghi `cuu_cu`), `_khong_di_bua` (đè 309), `xoa`.
- `CuaRay`: `duyet_di` (bọc ngoài lớp bọc 1750): phím của ray → tuyến còn sống + `_mot_quet` (1698); phím khác → `nhich_duoc` + quét + còn tuyến thoát từ chỗ sẽ tới. `moi_nhip`: bị hạ trễ mà ray còn lối trên sân đủ trễ thì dựng lại sân đủ trễ.
- **Giao / nhận phím:** đổi sang việc cũ lái thì bỏ tuyến (`rs.tuyen = None`); đổi về ray thì dựng tuyến từ x, y, phím thật. Ghi `ray_chu` mỗi lần đổi.
- Bật: `viec: ["cho", "mua"]`. Ca: RAY-04, 07, 08, 09, 13 [TK B11]; thêm `RAY-L1` đổi việc cho → nối cũ → cho; `RAY-L2` cửa bác phím ray thì phím thay cũng qua cửa; `RAY-L3` hết lối theo ô, ray còn: không vào cứu nguy.
- **Xong khi:** cảnh con dính 0, hết đường không hơn nền; nhịp do ray lái đi trên vạch > 75 % thời gian; gốc nối chưa tính ở bước này. Rủi ro: hai bộ lái thay nhau làm thân giật ở chỗ giao.

### Bước 2 · Cửa đặt biết lối ray (~80 dòng)
- `CuaRay._san`: sân thử đổi lớp `SanRayThu`. `tim(qua=False)`: chạy cách cũ trước; dư lớn nhất đã ≥ 0,2 s thì thôi; thiếu thì hỏi `Mang.thoat` tới Ô SẠCH, thêm vào `kq` cả chuỗi ô (các cửa `_bit_duoc`, `_bi_bit_cuoi`, `_ra_bi_khoa` đọc chuỗi này). Sân sao của `san_them` giữ lớp nên phép thử máy thả tự xét lại.
- `duyet_dat`: cho rồi thì hỏi thêm ray có lối trên đúng sân thử không; không có thì bác `ray_het_loi`. Đang giữa khúc cắt thì không đặt.
- Trần: tối đa 2 lần hỏi ray mỗi nhịp, đếm lượt chứ không đo giờ; quá trần thì chỉ dùng kết quả theo ô (chặt hơn).
- Ca: RAY-02, 03, 21, 22, 24; `RAY-D1` đứng vạch dọc, cửa ô bác, ray còn 60 ms → cho; `RAY-D2` cửa ô cho, ray hết → bác; `RAY-D3` máy thả ngay bịt lối ray → bác.
- **Xong khi:** không có lần hết đường nào ngay sau quả thả trên cảnh con; số quả múa không ít hơn nền quá 5 %. Rủi ro: đây là chỗ DUY NHẤT nới cửa an toàn so với nền, nên có khoá riêng `cua`.

### Bước 3 · Đòn lẻ, nhặt, farm ≤ 14 thùng, món (~70 dòng) → LỌC ĐỦ lần 1
- `viec` thêm `don`, `nhat`, `farm`. Nhặt: đi qua vạch của ô món trước; thân đã ra khỏi vùng nhặt mà món còn thì `super()._huong` lái đúng đoạn đó.
- `vung_mon`: trên vạch và `bom_chac` đạt → cho mở Bóng điều khiển; Đinh khiên cho mở khi lệch ≤ 18 px, sau đó việc `dinh` do bộ lái cũ đưa về giữa ô (lý do 3 người dùng cho phép).
- Ca: RAY-10, 11, 18 (phần bảng V), 23; `RAY-M1` mở Bóng điều khiển từ vạch dọc: bom rơi đúng ô, còn lối; `RAY-M2` mở Đinh khiên từ vạch: thân về giữa trước khi đặt; `RAY-N1` đi qua món ở lệch 17 px, nhặt hụt thì mới rời vạch.
- **Xong khi:** lọc đủ dính 0, hết đường không hơn nền; số lần mở từng món trên bàn không ít hơn nền. Bàn cảnh tắt món mặc định nên phải chạy riêng một lượt có món.

### Bước 4 · Nối MỘT quả trên ray (~100 dòng)
- `NaoRay._ray_toi(o)`: giờ tới từng điểm bấm của ô `o`, nhớ trong nhịp.
- `_ke_hoach` (đè, nhánh `_cho_duyet` 130–139): vòng sắp nhận mà ray không tới kịp giờ bấm thì cho vào `vong_hong` như khi cửa bác, bộ tìm lấy vòng khác. `_uv_noi` 297–299: giờ tới của `kh["o"]` lấy từ ray, bỏ 14 / v. `_dung_noi` (268): trả điểm bấm trên vạch; bỏ lần hỏi lại từ gần giữa ô (262).
- Lái việc `noi`: đích = ô nối kèm khoảng giờ [tha − sớm, hạn bấm]; tới sớm thì `TheoRay` nhích dọc trong đúng ô đó. Sau khi bấm: tuyến thoát ngay trong nhịp kế.
- Không mở thả lệch khi ray lái (nhánh 1220 không chạy).
- Ca: RAY-25, 26, 29; `RAY-V1` hẹn còn 200 ms, tới sớm 120 ms: nhích trong ô, bấm đúng hạn; `RAY-V2` ray trễ 60 ms: không nhận hẹn; `RAY-V3` quả cuối bấm xong thoát chữ thập.
- **Xong khi:** cảnh con gốc nối không thấp hơn nền quá 2 điểm. Rủi ro: cao nhất cả gói.

### Bước 5 · Nối HAI quả (~50 dòng) → LỌC ĐỦ lần 2
- `_lich_hai` (166): giờ tới ô đầu theo ray; quãng từ điểm bấm 1 tới điểm bấm 2 hỏi một tuyến trên sân đã có quả 1. `_dau_ban` (94): thêm ô + giờ từng lệnh chờ và giờ nổ dự báo làm tròn 10 ms.
- Ca: RAY-27, 28; `RAY-V4` hai ô liền trên cùng vạch: không đổi phím giữa hai quả.
- **Xong khi:** SO NỀN không tụt gốc nối, quả cuối sát, phủ máy; số vòng hai quả không ít hơn nền quá 5 %.

### Bước 6 · Log, giờ tính, chốt gói (~40 dòng) → LỌC ĐỦ lần 3
- Log: `ray_chu`, `ray_ly`, `ray_cat`, `cuu_cu`, `ray_het_loi`, `ray_hen_tre`; mỗi 10 s một dòng tổng.
- **Xong khi:** nhịp não p99 không hơn nền quá 2 ms trên cùng máy; chạy thêm 153220 giây 135 và 095952 giây 47,3 và 60,1; dời mốc cảnh 1,5 và 2,05 s; bàn giao cho soi.

**Tổng [ƯỚC]:** 7 bước, khoảng 630 dòng code + 250 dòng ca. Phần tôi viết khoảng nửa giờ; phần còn lại là máy chạy lọc. Lọc đủ một lượt cộng lại 7.337 s việc (đo ở `20261223_0815_nen`), tức khoảng 1 giờ với 2 luồng, nửa giờ với 4 luồng. Cần ít nhất 4 lượt đủ (số nền mới + bước 3, 5, 6) cộng lọc nhanh và các lần sửa: **5–7 giờ với 2 luồng**, chưa kể Codex soi.

## 3. Giữ nguyên, và cách giao / nhận phím
| Việc | Ai lái | Giao / nhận |
|---|---|---|
| Đinh lướt, ném / kích lệch, đang bay Lò xo | bài cũ (`quyet` 202–216, trả phím trước khi tới `_huong`) | ray bỏ tuyến khi bài bắt đầu; nhận lại từ chỗ thân thật ở nhịp đầu tiên `_huong` được gọi |
| Đinh khiên, chạm máy nhốt, `ra_kip`, khoan, ném, đẩy thùng | `_huong0` cũ | như trên, theo tên việc; các việc này bản đầu ĐẾM RIÊNG vào phần rời đường |
| Rút chắc, quả chen, bịt lối, khoá gốc, giữ mặt ném | logic cũ | chỉ đổi ĐÍCH; ray lái tới đích đó |
| Sân > 14 thùng | toàn bộ cách cũ | sang ≤ 14 thì bật, không tắt lại |
| Đá bóng mở lối, nhảy, khiên cứu, `_cuu_diem` | logic cũ | chỉ sau khi ray báo hết lối |
| Kim, pet, bảng V, nhường người dùng | không đụng | – |

Theo bảng giờ của thiết kế B7.5, các việc giao cho ray chiếm khoảng 96 % thời gian pha đánh; chạm chiếm 2,6 %.

## 4. Ray phải có trước khi nối (gửi người sửa `ray.py`)
| # | Cần | Dùng ở bước | Giờ cho phép p99 / lớn nhất |
|---|---|---|---|
| R1 | `Mang.tu_san(san, cho, x, y)` nhận cả `san.luoi`; dựng được trên sân thử, sân gấp, và khi `san.now` ở tương lai; không giữ gì chung giữa hai sân | 1 | 0,2 / 0,5 ms |
| R2 | `TheoRay.nhip(m, x, y, giu, dich, hen=None)`; `hen = (tu, den)`: phải có mặt ở ô đích trong khoảng đó, tới sớm thì nhích ≥ 12 px mà P không ra khỏi ô (cách mép ≥ 2 px); dưới 0,1 s thì đứng | 1, 4 | 2 / 5 ms |
| R3 | `TheoRay.bo()`: quên tuyến, nhận lại từ chỗ bất kỳ kể cả giữa ô | 1 | – |
| R4 | `Mang.thoat(x, y, giu, sach, tran)` → tuyến tới nút thuộc ô trong tập `sach`, hoặc HẾT, hoặc DỞ; không trộn DỞ với HẾT | 2 | 1,5 / 3 ms |
| R5 | `Tuyen.du` = giây trễ thêm được mà cả tuyến vẫn < 316; `Tuyen.o()` = [(ô bom, giờ vào, giờ rời)] | 2 | gồm trong R4 |
| R6 | `Mang.toi(o, x, y, giu, han)` → mỗi điểm bấm của ô `o`: (x, y, bên, giờ tới) hoặc không tới | 4 | 1 / 3 ms |
| R7 | `Mang.phim_song(x, y, giu, h)`: giữ phím h hết nhịp + trôi vẫn an toàn và còn tuyến | 1 | 0,5 / 1,5 ms |
| R8 | Đếm nút, không gọi đồng hồ, không ngẫu nhiên; tuyến đang nằm trong khúc cắt thì hỏi được (`dang_cat`) | 1 | – |

Tổng một nhịp xấu nhất: 1 R2 + 2 R4 + 1 R6. Hôm nay R4 đo được p99 4,5–4,8 ms và R6 10–16 ms khi không đặt trần nút, nên R4 và R6 là hai mục PHẢI có trần. Bước 0 và 1 không cần R4, R6.

## 5. Câu hỏi cho Claude chính
1. **Kiến trúc.** Bỏ `SanRay` ở mọi sân, dùng lớp con + ba chỗ cắm? *Đề xuất: đồng ý; sửa B7.0–B7.1 của thiết kế cho khớp.*
2. **Bàn cảnh thêm luật va vật + chạy lại số nền.** Việc này đổi bàn đo (tuy mặc định tắt). Tôi làm hay Claude chính làm? *Đề xuất: tôi thêm sau `VA_VAT=1`, Claude chính duyệt rồi tự chạy số nền mới.*
3. **Cho mở Bóng điều khiển và Đinh khiên từ trên vạch?** Trái câu "không sửa cơ chế món" của B7.4. *Đề xuất: cho, chỉ đổi điều kiện vị trí, sau khoá `mon`. Không cho thì phải báo trước với người dùng là số lần dùng hai món này sẽ giảm mạnh.*
4. **Nới cửa đặt khi đang trên vạch:** cửa ô nói hết lối nhưng ray còn lối tới ô sạch, dư đủ đúng mức cũ. *Đề xuất: cho, kèm chiều ngược lại (ray hết lối thì bác); khoá riêng `cua`; hết đường sau thả tăng thì tắt.*
5. **Hẹn mà ray tới trễ:** *Đề xuất: không nhận hẹn, tìm vòng khác; không cắt về giữa ô để kịp.* Hệ quả: có thể ít hẹn hơn, đổi lấy ít hẹn lỡ.
6. **Mất thả lệch.** Nền đang bật `tha_lech` cho quả cuối; ray lái thì không dùng. *Đề xuất: chấp nhận; quả cuối sát tụt quá 2 điểm thì dừng, báo trước khi đi tiếp.*
7. **Chép `_cham_duoc` từ `76d4c56`** (060749 giây 156,4, dính 2 → 0 trên 123 ca [TK])? Bản đầu chạm vẫn do bộ lái cũ. *Đề xuất: chép ở bước 3, chỉ có hiệu lực trong `NaoRay`.*
8. **Bản `ray.py` nào.** *Đề xuất: bước 0–1 dùng `27ff8c1` hoặc bản 1c đã soi; chỉ đổi bản ở ranh giữa hai bước, ghi mã commit.*

## 6. Cắt khỏi bản đầu mà lô 28 vẫn có nghĩa
| Cắt | Vì sao được |
|---|---|
| Bản đồ giờ tới cả sân theo ray, chấm việc theo giờ ray | việc chọn vẫn hợp lệ, chỉ kém chính xác; riêng hẹn nối đã dùng giờ ray |
| Sổ nháp, xác nhận đã gửi (B7.7) | nền cũng chưa có; không làm tệ thêm. Lệnh bị nuốt vẫn tự hết sau 0,25 s như nay |
| Bom giả có giờ hiện, chủ bom (B7.2, soi2 #39), quét ô bom theo tuổi mẫu | lỗi sẵn có của nền, không do ray; làm thành gói riêng |
| Quả chen phải có vệt liền (B7.6) | giữ `_chen_duoc` cũ; đo số lần bỏ hẹn sau chen ở bước 5, xấu thì làm |
| Vòng quanh đoạn vừa nối, giữ 2–3 gốc (gói 4, hai câu A8) | chiến thuật mới, không thuộc "đi trên đường, nối trên đường" |
| Ray lái tới Đinh, ném, khoan, chạm | đã là lý do được rời đường, đếm riêng |

Còn lại đủ để người dùng thấy: bot chạy trên đường lúc né, múa, nhặt, farm ít thùng, đòn lẻ và nối; thả bom ngay trên đường.

## 7. Năm rủi ro lớn nhất
1. **Nối tụt** vì ray tới ô nối trễ hơn đường ô quá 50 ms ở 20–28 % số nhịp đang đi nối. Chặn: bước 4 và 5 có mức dừng riêng.
2. **Giờ tính.** Nền p99 đã 7,7–8,2 ms; ray hỏi sân thử p99 4,5–4,8 ms. Không có trần nút (R4, R6) thì chưa sang bước 2.
3. **Bí sau khi thả**, vì não chấm việc theo ô còn thân thoát theo ray. Chặn: cửa hỏi cả hai chiều, khoá `cua` riêng.
4. **Bảng món tụt** vì điều kiện mở món đòi thân gần giữa ô (câu hỏi 3).
5. **Bàn lọc chưa giống game**: kéo, trượt mới chép từ số đo; máy không phản ứng với bom mới; chưa có vệt thật nào của khúc cắt. Lô 28 là lần đầu các thứ này gặp nhau, nên nên thử tay lái khúc cắt trong game trước.

## 8. Phán quyết Claude chính (23/12 ~16:25): DUYỆT, cho code
Đã kiểm trong code: `nao/viec.py:181–225`, `mon_danh.py:660, 699, 715`, `do/canh.py:130–134`, `dien_tap.py:71–73`, `kiem_pro.py:24`. Người soi thiết kế vòng 3 (`tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi3.md` #54, #61) tới cùng kết luận bằng phép đo riêng.
1. **Kiến trúc:** đồng ý lớp con + ba chỗ cắm. Thiết kế B7.0–B7.1 do người viết thiết kế sửa cho khớp (người dựng không sửa `di_theo_ray.md`).
2. **Bàn có va vật:** người dựng thêm sau `VA_VAT=1` ở `do/canh.py`, `dien_tap.py` (và bàn trễ nếu nó tự di chuyển thân), gồm cả luật miễn bom hiện dưới khung. Mặc định tắt phải ra Y HỆT cũ (so từng dòng trên hai cảnh). Claude chính duyệt diff rồi tự chạy số nền mới.
3. **Món:** cho mở Bóng điều khiển từ trên vạch khi `bom_chac` đạt; Đinh khiên cho mở khi lệch ≤ 18 px rồi bộ lái cũ đưa thân về giữa ô (người dùng đã cho rời đường vì Đinh). Sau khoá `mon`. Phải đo: số lần mở và kết quả từng món trên bàn có món không kém nền; khiên bị ăn bớt ~51 ms vì đi thêm 17 px.
4. **Nới cửa đặt trên vạch:** cho, cả hai chiều, khoá `cua`. Hết đường hoặc dính sau thả tăng so với nền thì tắt khoá và báo.
5. **Hẹn mà ray tới trễ:** không nhận, tìm vòng khác; không cắt về giữa ô (điều người dùng chốt: tia không là lý do vào giữa ô).
6. **Mất thả lệch:** chấp nhận; quả cuối sát tụt quá 2 điểm thì DỪNG và báo.
7. **`_cham_duoc`:** chép ở bước 3, chỉ có hiệu lực trong `NaoRay`. Các món khác của B7.8 (`keo_px`, `_duyet_keo`, `CAN_LAU`, phanh trước ranh ô): cái nào bỏ thì ghi rõ vì sao trong bàn giao.
8. **Bản `ray.py`:** bước 0 dùng `27ff8c1`; từ bước 1 dùng bản 1c + R1–R8 khi người sửa `ray.py` nộp; chỉ đổi bản ở ranh giữa hai bước, ghi mã commit. Người dựng KHÔNG sửa `ray.py`, `lai_ray.py`: cần gì thì nhắn Claude chính.

Thêm từ bản soi vòng 3: #57 (số khe của `_them_ray`), #58 (tham số trôi phím ở R1, R4, R7), #59 (bỏ RAY-14 khỏi bản đầu), #60, #65, #66, #68. Số "% trên đường" đo bằng thước `do_dac/thu_nua_o/di_ray/do_ray_nhap.py` (sau này là `cham/do_ray.py`), không tự viết phép đo khác. Mức dừng chung: mất ca bàn tay nền đã đạt, dính hoặc hết đường thêm, gốc nối tụt quá 2 điểm.
