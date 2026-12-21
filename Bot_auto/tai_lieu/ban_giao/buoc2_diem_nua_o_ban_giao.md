# Bàn giao · ĐIỂM NỬA Ô (đi nửa ô kiểu đơn giản) + CHỖ TRÚ NỬA Ô · 22/12/2026 ~06:30

Lời người dùng (22/12 ~06:10, CHOT mục 4): "đi nửa ô chỉ khác điểm đứng của ô thôi mà vẫn ở ô đó, vẫn move kiểu bình thường thôi, làm thuật toán mới 1 xíu là ổn mà".
Bổ sung (~06:20): "không cần y cũ, nó sẽ né bom khác hơn 1 tý vì giờ ô an toàn sẽ nhiều hơn nếu move nửa ô thế này".
Bản gốc: HEAD c36686a / fe67776 (não e403f2a). Agent: Claude Opus. CHƯA commit. Bản tư duy mạng / Dijkstra (`tai_lieu/thiet_ke/tim_duong_nang_cao.md`) KHÔNG dùng.

## 1. Cách làm
- Tìm đường, chọn việc, chọn đích, giờ tới, mọi cửa (`duyet_di`, `duyet_dat`): GIỮ NGUYÊN theo ô. Không có lớp tìm đường thứ hai.
- Chỉ đổi ĐIỂM NHẮM trong ô: `NaoPro._huong_diem` thay `_huong_nc` (lớp chọn làn của lô 20). Dùng lại toàn bộ thước / trôi / phanh / trượt / thoát
  của `duong_nc.py` (`_vet_lan`, `_moc`, `_o_quet`, `thoat_doc`, `mo`, `diem_dung`). Điểm nhắm: đi dọc lệch ngang 17 px về một phía, đi ngang lệch xuống 8,5 px
  (11,5 khi chỉ hàng mình sắp có tia), rẽ ở toạ độ lệch đó. Trục nào không được (ô bên / dưới chặn, thước bác, tốc vừa đổi...) thì trục đó về tâm như cũ.
- Khác `_huong_nc` (đúng 6 điểm, mọi thứ khác giữ):
  1. Đi TỚI ô nối khi đang có vòng nối cũng nhắm điểm nửa ô: công tắc con `dno.co_vong`, **để TẮT** (trận giả bật thì vòng xong ít hẳn, mục 4).
     Đang ở chính ô nối (canh bấm, `_dat_vong`), thả lệch: luôn như cũ.
  2. Làn bên (đi dọc) / làn dưới (đi ngang) chỉ phải trống ở `dno.nhin` = 3 ô đầu của quãng (cũ: cả quãng, thiếu 1 ô là bỏ: "het_lan" 30 s ở lô 20).
     Lịch nổ + thước vẫn quét CẢ quãng như cũ (`duong_nc.lan_doc_diem`).
  3. Đường hàng: hàng dưới còn đợt tia ở XA (ngoài cửa sổ giờ thân chạy) thì KHÔNG bỏ cả quãng (lô 20: 251 / 285 lần `lich_no` là vì vậy), chỉ cho lệch tới
     `dno.dy_san` = 8 px (San.o_trung còn coi thân ở ô mình / kẽ, cửa `duyet_di` không coi là bước xuống hàng dưới). Đợt tia trong cửa sổ: thước quyết như cũ
     (`duong_nc.lan_ngang_diem`).
  4. Px được đi thêm: như cũ (2 px; việc trong `dno.thong_tha` = ["cho"], đứng chỗ sạch, ngoài farm: 18 px). Tức đường không dài ra, farm không chậm.
     (Thử 18 px cho mọi việc: ca bàn tay 1a múa chậm 6 nhịp, nên bỏ.)
  5. Đứng chờ ở điểm nửa ô (đường cột, lắc dọc) với việc `dno.dung_viec` = cho, nhặt, farm (cũ: chỉ cho).
  6. Món cần nhặt: chỉ trục NGANG về tâm khi đi dọc (lệch ngang 15–21 px mới 2 mẫu nhặt, SO_DO M); đi ngang vẫn lệch xuống (lệch dọc tới +15 px nhặt 800 / 817).
- CHỖ TRÚ NỬA Ô (`dno.tru`, mặc định TẮT, xem mục 5): mọi San của cửa đổi sang lớp con có `tim()` thêm chỗ trú. Ô đang đứng và 4 ô kề, nếu có lịch tia mà
  điểm lệch xuống 12 px qua thước nua_o với MỌI đợt tia đã biết trên các ô thân chạm (ô dưới phải sạch hẳn; thân chỉ còn 128 px² trên ô đó), và tới được
  bằng đường chữ L mà `San.doan` báo không chạm tia, thì thêm vào kết quả như ô sạch, giờ tới = lúc tới điểm (chỉ khi sớm hơn đường sạch sẵn có của ô đó).
  Não lái tới đúng điểm theo đúng kiểu chữ L đã duyệt, tới nơi lắc quanh đó. Điểm lệch ngang (tia dọc chỉ cột mình) thước 256 luôn bác (285 px²): không có.
  Không sửa `nao/`, `cua_pro.py`: chỉ bọc hàm `_san` của thể hiện cửa (`NaoPro._boc_tru`), đổi lớp (`_lop_tru`) để bản sao `san_them` vẫn đúng.

## 2. File : hàm
- `nao_pro/nao_pro.py`: MỚI `_lop_tru` (mức module), `NaoPro._huong_diem`, `_boc_tru`, `_them_tru`, `_huong_tru`, `_ghi_tru`; `__init__` (đọc `self.dno`, bọc sân khi `tru`);
  `quyet` (xoá `_tru_o` đầu nhịp; ghi `pro_tru`); `_huong0` (đích là chỗ trú thì `_huong_tru`; `_huong_diem` thay `_huong_nc` khi bật).
- `nao_pro/duong_nc.py`: THÊM `DNO`, `thong_so_diem`, `lan_doc_diem`, `lan_ngang_diem`. Hàm cũ không đổi.
- `nao_pro/thong_so_pro.json` khối `nua_o`: THÊM `diem_nua_o`, `dno`, `_dno`. Khoá cũ không đổi.
- `nao_pro/kiem_pro.py`: THÊM `kiem_diem_nua_o` (15 ca) + 1 dòng gọi trong `--ban-tay`. Không sửa ca cũ, không đụng `kiem_kich_ra_bom`.

## 3. Công tắc
- `nua_o.diem_nua_o` (mặc định true): false = y hệt HEAD (`_huong_nc`). Cần `duong_nang_cao` = true (dùng chung số `dnc`).
- `nua_o.dno` (đè `duong_nc.DNO`): `co_vong` (vòng 1 false; VÒNG 2 true), `tru` (false), `luon` (vòng 2, true), `luon_viec`, `tra_luon`, `ve_noi`, `thong_tha`, `nhin`, `dung_viec`, `dy_san`, `dy_san_giu`, `tru_dy`, `tru_dx`.
- Sự kiện: `pro_duong_vao / roi / khong` như cũ; MỚI `pro_tru` (o, viec, toi = giây tới chỗ trú, cu = giây tới ô sạch sớm nhất cách cũ, px), tối đa 1 / 0,5 s.

## 4. Số tự kiểm (số thật, chạy qua `do_dac/nang.sh`; script tạm ở `/private/tmp/claude-501/s/457364351353/scratchpad/agent_td/`)
- **Bàn tay** `kiem_pro.py --ban-tay` trên bản cuối: **236 ĐẠT / 0 SAI, mã 0** (`ban_tay_5.txt`). Trong đó 14 ca mới `kiem_diem_nua_o` (CHƯA THẨM ĐỊNH):
  đi ngang rồi dọc (múa): trên đường cột >= 85 % nhịp dọc, không chậm hơn cách cũ quá 1 nhịp; đi ngang nhắm 6,2–10,8; hàng dưới có tia ở xa: vào đường hàng ở 6,2–9 px,
  không báo `lich_no` (cũ báo); thùng chặn hai làn bên ở hàng 7: hàng 2–3 vẫn trên đường, hàng 6–7 về giữa làn (<= 11 px); cột bên sắp nổ: chỉ lệch phía kia;
  pha farm (15 thùng): không chậm hơn quá 1 nhịp; đi tới ô nối (co_vong bật / tắt / đang ở ô nối); tắt = không gọi `_huong_diem`;
  chỗ trú (a) tia ngang hàng mình, ô dưới sạch: trú ở lệch xuống 12 px, tới sớm hơn ô dưới, lái xuống, thước không dính; (b) hàng dưới cũng sắp có tia: không trú;
  (c) tia dọc cột mình chạy qua cả ô dưới: không trú; (d) ô kề: tia sau ~0,37 s chọn được, tia ngay (~0,05 s) không chọn; (e) tắt: không có khoá trú.
  Lần chạy trước đó (`ban_tay_4.txt`, lúc co_vong còn bật) có 1 ca cũ SAI đúng như dự kiến ("đường nâng cao 1f", ca này đòi đang có vòng thì không đổi làn) và
  2 ca "Space kích" của Codex đang sửa dở; bản cuối hết cả.
- **TẮT ≡ HEAD**: phát lại 192205, đồng hồ cố định, gieo hạt (`dem_dno.py --dong-ho`): HEAD (bản `git show HEAD:nao_pro.py`) và bản mới tắt `diem_nua_o`
  cùng mã băm quyết định **d7576f4df8f4**, cùng mã băm sự kiện **065026072b7d** (14.707 nhịp, 2.771 sự kiện). Chạy lại sau khi thêm phần chỗ trú: vẫn y hệt.
- **2 cảnh 060749 giây 62,0 và 152,0** (`do/canh.py`, phim_tre 1, 2, 3; cả `dno.tru` tắt và bật): **dính 0, hết đường 0** cả 12 lượt.
- **Phát lại 192205 bật** (chạy lúc `co_vong` còn bật; bản cuối tắt `co_vong` thì xem số phát lại lô 20 "không trú" ở dưới): không văng; nhịp tính p50 / p99 4,00 / 8,79 ms (HEAD cùng buổi 3,94 / 8,62; tắt 3,89–3,99 / 8,60–8,82); hết đường 1 (153,38, như HEAD).
  `pro_duong_khong` (HEAD → mới): lich_no 224 → 97, co_vong 140 → 19, het_lan 202 → 316, di_vong 198 → 532 (ghi theo nhịp nên nhiều hơn khi bot muốn vào đường thường hơn).
- **Trận giả** (`thu_dno.py`, chưa thẩm định: máy đứng yên, không thùng, không va chạm, 30 s, 2 bàn × 2 hạt; "trên đường" theo luật do_buoc2):
  | Cấu hình | Trên đường | Bom | Vòng xong / lỡ giờ | Dính / hết đường |
  |---|---|---|---|---|
  | cũ (`diem_nua_o` false = HEAD) | 31, 24, 28, 25 % | 32, 30, 29, 33 = 124 | 10 / 16 | 0 / 0 |
  | mới, co_vong TẮT (mặc định) | 27, 29, 28, 24 % | 33, 31, 32, 37 = 133 | 16 / 16 | 0 / 0 |
  | mới, co_vong BẬT | 38, 37, 35, 39 % | 30, 27, 33, 26 = 116 | 7 / 17 | 0 / 0 |
  Đọc: trận giả không có thùng / chỗ hẹp nên phần "nhìn 3 ô" và "hàng dưới có tia ở xa" ít tác dụng; chênh 24–31 % giữa các lượt là nhiễu.
  co_vong bật tăng thời gian trên đường ~10 điểm nhưng vòng xong 7 so với 16, bom 116 so với 133 → để TẮT (nối sát có thể xấu đi). Claude chính quyết bằng lô thật.
- **Chỗ trú trên phát lại lô 20** (`dem_dno.py --dong-ho --tru`, 3 trận; thân phát lại theo vết cũ nên chỉ đếm QUYẾT ĐỊNH, không đếm né thật):
  - Bản đầu (chưa chặn): `pro_tru` 45 / 25 / 48 lần, "cũ − mới" giữa −0,063 / +0,050 / −0,063 s: chỗ trú thường CHẬM hơn ô sạch gần nhất mà vẫn được chọn (vì điểm vị trí,
    cho cả nối, đòn, múa, farm). → Thêm chặn: chỉ thêm chỗ trú khi tới SỚM hơn mọi ô sạch của cách cũ (`_them_tru`).
  - Bản cuối: `pro_tru` (ghi tối đa 1 / 0,5 s) **21 / 16 / 23 lần**, theo việc chủ yếu "cho" (12 / 9 / 12), còn lại nối 6 / 2 / 6, đòn, múa, farm, nhặt.
    Chỗ trú mới thay cho ô sạch cũ **xa hơn 0,069 / 0,069 / 0,076 s (giữa)**, từ 0,001 tới 0,113 s. Hết đường 0 / 0 / 0. Nhịp p50 / p99 3,56–3,94 / 7,47–8,49 ms
    (cùng bản không trú: 3,45–3,80 / 7,88–8,41).
  - Vòng xong (pro_vong xong) trên cùng phát lại: không trú 7 / 6 / 7 = 20; có trú 6 / 2 / 6 = 14.
- **Trận giả có chỗ trú** (bản cuối, co_vong tắt): trên đường 29, 21, 31, 28 %; bom 30, 32, 28, 29 = 119 (không trú 133); vòng xong 7 (không trú 16); dính 0, hết đường 0.

## 5. Chưa kiểm / điều còn lo
- Thân lệch 17 px khi chạy dọc dài, rẽ ở toạ độ lệch, trượt / kéo làn: chỉ có ở bàn tay / trận giả (phím ăn ngay, không va chạm). Lô thật mới đo được.
- `dno.co_vong` để TẮT nên phần lớn nhất (thời gian có vòng nối, 103 s ở lô 20) vẫn đi như cũ. Muốn "gần như cả trận" thì phải bật và đo nối sát ở lô thật.
- `dno.tru` để TẮT dù bàn tay, 2 cảnh, trận giả đều dính 0 / hết đường 0: cả phát lại lô 20 (vòng xong 20 → 14) lẫn trận giả (bom 133 → 119, vòng xong 16 → 7)
  đều cho thấy nối / múa có thể kém đi, chưa rõ vì sao (đoán: ô trú được tính là "sạch" nên cửa thả / cửa nối thấy thêm lối và chọn khác). Muốn bật: lô thật A / B.
- Chỗ trú: thước dùng mọi đợt tia ĐÃ BIẾT; bom mới (máy thả) sau đó thì nhịp sau tính lại. Ô trú vẫn bị `San.sach_diem` coi là chưa sạch (luật theo ô của `nao/`),
  nên lúc đứng ở điểm trú não vẫn "muốn ra" (cờ sach = false): đúng phía an toàn, nhưng có thể thấy đi qua lại giữa điểm trú và ô sạch kề.
- `pro_duong_khong` di_vong / het_lan ghi nhiều hơn (phát lại 192205: 3.328 sự kiện so với 2.771).
- Script tạm viết 1 file bằng heredoc (`chay_dno.py`, chỉ là trình chạy ca thử trong thư mục tạm, không phải code dự án).
- Chưa tự chạy `cham/kiem_nhanh.sh` (Claude chính chạy), chưa lô thật.

## Vòng 2 (22/12 ~06:40–07:30; người dùng: 25–37 % là quá ít, muốn "gần như cả trận")
### Đã đổi
- `dno.luon` (MỚI, mặc định true): ngoài pha farm, đứng chỗ sạch thì không giới hạn px đi thêm (`tra_luon` 40), được bấm căn giữa quãng, đứng chờ ở điểm nửa ô với mọi việc.
  Chỉ áp cho việc trong `dno.luon_viec` (mặc định ["cho", "nhat"]); việc khác (múa, nối, đòn, farm...) vẫn 2 px = chỉ chọn phía không làm đường dài thêm. Lý do ở bảng dưới.
- `dno.co_vong` BẬT (mặc định true) + `dno.ve_noi` 0,4 s: đi tới ô nối bằng điểm nửa ô; còn < 0,4 s tới giờ bấm quả kế (`kh["tha"]`) hoặc đang ở ô nối thì về cách đi cũ
  (hướng (b) của đề). Pha farm, chỗ không sạch: như vòng 1. Đích, đường theo ô, cửa: không đổi. `nao_pro.py:_huong_diem`, `duong_nc.DNO`, `thong_so_pro.json nua_o.dno`.
### Kiểm giả thuyết "lệch giờ làm vòng kém" (trận giả, 4 lượt mỗi cấu hình; vòng xong = pro_vong xong)
| Cấu hình | Trên đường (4 lượt) | Bom | Vòng xong | Dính / hết đường |
|---|---|---|---|---|
| cũ (HEAD tắt diem_nua_o) | 31, 24, 28, 25 % | 124 | 10 | 0 / 0 |
| vòng 1 (luon tắt, co_vong tắt) | 27, 29, 28, 24 % | 133 | 16 | 0 / 0 |
| luon mọi việc, co_vong tắt | 31, 33, 43, 35 % | 108 | 3 | 0 / 0 |
| luon mọi việc, co_vong bật, ve_noi 0,4 | 53, 41, 60, 46 % | 108 | 5 | 0 / 0 |
| luon mọi việc, co_vong bật, ve_noi 0 | 53, 46, 62, 47 % | 106 | 6 | 0 / 0 |
| **luon chỉ cho + nhặt, co_vong bật, ve_noi 0,4 (MẶC ĐỊNH)** | **47, 41, 47, 40 %** | **113** | **12** | 0 / 0 |
| luon chỉ cho + nhặt, co_vong tắt | 31, 28, 29, 23 % | 119 | 10 | 0 / 0 |
- Giả thuyết KHÔNG đúng: ve_noi 0,4 và 0 cho cùng số; co_vong bật / tắt không làm vòng kém (12 so với 10). Thứ làm bom và vòng tụt là cho MỌI việc (múa, nối...) tốn px để
  vào điểm nửa ô (108 bom, 3–6 vòng xong). Giới hạn ở cho + nhặt giữ vòng xong 12 (bản tắt co_vong 10), bom 113 (bản tắt co_vong 119, cũ 124; chênh trong nhiễu nhưng vẫn thấp hơn chút).
  Muốn cao hơn nữa (~50 %): `dno.luon_viec` = null, giá là bom / vòng nối ít đi rõ (trận giả). Trận giả chưa thẩm định: máy đứng yên, không thùng, không va chạm.
### het_lan (đề mục 2): đo, KHÔNG nới
- Phát lại 012959 đếm chi tiết từng lần bác het_lan (lượt gọi, nhiều lượt mỗi nhịp): ô dưới / ô bên bị chặn ngay ở ô ĐANG ĐỨNG 641 + 539 (chỗ hẹp thật, người dùng: "đứng giữa
  bình thường"); ở ô KẾ 286 + 200 (cần: game kéo / trượt làn khi tới); ở ô thứ ba 59 + 28 (nhỏ); đứng chờ: ô trên chặn 182, ô dưới chặn 169, cột bên có ô chặn 81; mép bàn 107.
- Phần có thể nới: ô thứ ba (nhin 3 → 2, ~5 % số lần) và "đứng chờ khi ô dưới chặn" (lắc ở nửa trên ô). Cả hai chưa có số chứng minh an toàn (lắc có quãng trôi p95 9 px có thể chạm ô
  dưới bị chặn → trượt làn, đúng ca soi1 #6) nên GIỮ.
### Số tự kiểm (bản cuối)
- Bàn tay đầy đủ: **237 ĐẠT / 1 SAI** (mã 1). SAI duy nhất: ca CŨ "đường nâng cao 1f" (đòi đang có vòng thì không đổi làn, viết cho `_huong_nc`): đúng thiết kế vì co_vong nay bật.
  Đổi `dno.co_vong` = false thì ca này đạt (đã đạt ở vòng 1). Ca mới: 16 ca `kiem_diem_nua_o` đạt hết (thêm: luon chỉ cho + nhặt; múa đi giữa ở mặc định / farm / tắt; còn < ve_noi thì như cũ).
- Tắt `diem_nua_o` ≡ 94bdb85: phát lại 192205 `--dong-ho`, bản 94bdb85 (`--goc`) và bản mới tắt cùng mã băm quyết định d7576f4df8f4, sự kiện 065026072b7d.
- 2 cảnh 060749 giây 62 và 152, phim_tre 1, 2, 3: dính 0, hết đường 0.
- Phát lại lô 20 (bản cuối): hết đường 0 / 0 / 0; vòng xong 7 / 6 / 8 (vòng 1: 7 / 6 / 7); nhịp p50 / p99 3,88 / 8,30; 3,44 / 8,13; 3,58 / 7,35 ms (vòng 1: 3,45–3,80 / 7,88–8,41).
  `pro_duong_khong` (vòng 1 → vòng 2, 3 trận cộng): co_vong 358 → 155, di_vong 680 → 1.071, het_lan 499 → 694, lich_no 131 → 208, hai_tia 193 → 274, lay_mon 63 → 70.
  Số lần ghi tăng vì giờ não MUỐN vào đường ở nhiều chỗ hơn (mỗi lý do mỗi ô 1 lần / 1 s); không phải số giây. di_vong còn lại là pha farm + chỗ không sạch + việc ngoài luon_viec.
  Phát lại giữ vết thân cũ nên KHÔNG đo được thời gian trên đường thật: phải lô thật (`cham/do_buoc2.py` dòng 1).
### Còn lo
- Trận giả chưa thẩm định; chênh giữa các lượt lớn (bom 25–33 cùng cấu hình). Lô thật mới nói được bom / nối sát.
- `dno.tru` vẫn TẮT, chưa làm theo báo cáo Codex (báo cáo `20261222_diem_nua_o_soi1.md` lúc đọc chưa có phần tru).
