# Thời gian thân KHÔNG trên đường nửa ô (pha đánh, đi nửa ô được): đi đâu? Lô 22 + 23 (22/12/2026)

Phân tích số, chỉ đọc (agent Sonnet; script tạm ở scratchpad `agent_pt/`, không sửa dự án). Dùng `cham/do_buoc2.py` (`doc`, `loai`, `vi_tri`) để lấy cùng mẫu số với dòng 0.
Mẫu = vết của mình ở pha đánh (≤ 14 thùng) mà hướng đang đi có làn nửa ô ĐƯỢC (như `muc_co` của do_buoc2: dọc → ô trái/phải đi được, ngang → ô dưới đi được, đứng → bất kỳ; trừ hai ô cùng cháy). Khớp thước: lô 23 = 115,2 / 385,7 s = **29,9 %**; lô 22 = 124,2 / 379,6 s = 32,7 %.
Phần KHÔNG trên đường: lô 23 = **270,5 s (70,1 % mẫu số)**; lô 22 = 255,4 s.

## Tóm tắt (lô 23; lô 22 gần như y hệt, xem số bên dưới)

Gom theo LÝ DO não ghi (`pro_duong_khong`, cùng ô, ≤ 1,05 s trước mẫu; ghi thưa 1 lần / lý do / ô / giây nên cửa sổ 1,05 s là cách ghép gần đúng):

| # | Nhóm | Giây | % ngoài đường | % mẫu số | Bản chất |
|---|---|---|---|---|---|
| A | Không có lý do ghi (não trả "" hoặc "dang_chay", hoặc đang nhận làn mà chưa tới) | 76,4 | 28,2 | 19,8 | CHƯA BIẾT: log không phân biệt |
| B | Tia: `hai_tia` 40,4 + `lich_no` 36,7 | 77,1 | 28,5 | 20,0 | vật lý + biên an toàn (xa 0,6 s) |
| C | Vòng nối (`noi_giua` 24,9 + `di_vong` 24,6 + `co_vong` 15,7) | 65,2 | 24,1 | 16,9 | LUẬT thời gian bỏ (chọn của não) |
| D | `het_lan` (làn bên bị chặn: thùng / bom / ô sắp đặt bom / trượt) | 39,7 | 14,7 | 10,3 | vật cản (thước chỉ xét ô mình) |
| E | còn lại: `sat_ranh` 5,8, `lay_mon` 3,9, `cho_hep` 1,1, `may_ban` 0,6, `toc_doi` 0,5, `mot_quet` 0,1 | 12,0 | 4,4 | 3,1 | nhỏ |

(Tổng 270,5 s. Cách gom theo QUÃNG liên tiếp cho cùng thứ tự: tia 92,6 / không lý do 68,2 / vòng nối 64,1 / het_lan 35,7 s.)

Ước lượng trần thô: gỡ hết A + C (phần do não tự bỏ) thì lô 23 lên khoảng 29,9 + 36,7 ≈ **66 %**: vẫn dưới 75 %. Muốn > 75 % còn phải lấy lại ≥ 9 điểm từ B + D (tia / vật cản).

### Việc đang làm (qd `viec` gần nhất trước mẫu)
`mua` 104,5 s (38,6 % ngoài; 27,1 % mẫu số) · `cho` 100,8 (37,3) · `noi` 33,9 (12,5) · `nhat` 12,1 · `cham` 7,7 · `don` 6,2 · `farm` 2,1 · `dinh` 1,0 · `ra_kip` 0,9 · `nhay` 0,5 · `nem` 0,4 · `cuu_nguy` 0,2 · `day` 0,2.
→ 88 % thời gian ngoài đường là ba việc `mua` / `cho` / `noi`: việc chính của pha đánh, không phải việc lạ.
Việc bị loại thẳng khỏi `_huong_diem` (`day khoan cham dinh ra_kip nhay nem da`): ~ 10,7 s (4,0 % ngoài), không đáng kể; nhưng cả 10,7 s này nằm trong mẫu số.

### Kiểu di chuyển
| Kiểu | Giây | % ngoài |
|---|---|---|
| đi NGANG (95,8) trong đó **đang ở đường cột mà đi ngang** (thước không tính) 32,1 | 95,8 | 35,4 |
| đi DỌC (95,4) trong đó **đang ở dải hàng mà đi dọc** 30,6 | 95,4 | 35,3 |
| đứng yên | 16,7 | 6,2 |
(Dòng "cắt ngang" là CON của hai dòng trên: ngang + cột 32,1 s và dọc + hàng 30,6 s, tổng 62,7 s = 23 % ngoài. Đó là lúc thân đang ở một đường nhưng đang chạy trục kia: vào / ra làn hoặc chạy xuyên qua.)

### Thân lệch bao nhiêu
- |dx| (ngang): < 3: 77,1 s (28,5 %) · 3-6: 47,9 · 6-9: 49,6 · 9-12: 34,4 · **12-15: 29,4 (10,9 %: sát dải 15 px, chưa đủ)** · ≥ 15: 32,1 (đang đi ngang).
- dy (dọc): **dy < 0: 150,1 s (55,5 %)** · 0-3: 61,4 · 3-6,2: 28,4 · 6,2-16 (đang ở dải hàng, đi dọc): 30,6.
- Đứng yên và lệch: dx 3-9, dy ≈ 0 hoặc -8 ~ 4 s: không đáng kể. Não coi mình đang trên đường (`pro_duong_vao` chưa `roi`) nhưng thân ngoài dải: chỉ 9,5 s (3,5 %): gần như mọi lúc ngoài dải thì não cũng chưa nhận là đang trên đường.
- Làn cho hướng đang đi: cả cột lẫn hàng sẵn 91 % thời gian ngoài đường; chỉ cột 8,5 %; chỉ hàng 0,5 %: tức ngoài đường KHÔNG phải vì thiếu làn ô theo thước.

### Hình dạng đường đi (quan trọng)
- Quãng "không trên đường" liên tiếp (lô 23): 1.412 quãng, trung vị 105 ms; quãng 0,2-0,4 s: 68,4 s; 0,4-0,8 s: 80,9 s; ≥ 0,8 s: 55,3 s (48 quãng); < 0,2 s chỉ 65,8 s. Tức **76 % thời gian ngoài là quãng ≥ 0,2 s**, không phải nháy nhỏ.
- Chạy chia theo "run" (liên tiếp cùng hướng dọc / ngang): ~1.500 run dọc và ~1.400 run ngang ngắn < 25 px trong 3 trận (ẩn trong bước múa / lắc / né), và **mọi cỡ run đều chỉ ~ 23-46 % thời gian trên đường** (dọc 0-25 px 29 %, 25-85 px 29-30 %, 85-125 px 46 %; ngang 25-36 %). Run ≥ 2 ô (≥ 80 px) cũng không hơn: không phải chỉ do run ngắn.
- Theo vị trí trong run (lô 23, % ngoài): run không bao giờ lên đường: ngang+dọc ngắn < 25 px 37,4 %; 25-80 px 31,7 %; ≥ 80 px 11,8 %. Đoạn VÀO làn (trước lúc lên) 8,5 %; đoạn RA làn 4,1 %; lên rồi rớt giữa run 0,4 %; đứng yên 6,2 %.
  → **~ 81 % thời gian ngoài là run mà cả run không lên đường lần nào**; chỉ ~ 13 % là chuyển tiếp vào / ra làn. Vậy vấn đề là quyết định chọn / không chọn làn, không phải độ trễ vào làn.

## Gợi ý chỗ code nên nhắm (theo độ lớn)

1. **Nhóm A (28 %, không lý do): gắn tên cho mọi `return self._dnc_ghi(None, False, i0, "")` trong `_huong_diem`** (nao_pro.py ~1385-1575): việc loại, `self.lech`, farm, đứng chờ mà `not dv` / `not sach`, `q is None` (chưa có quãng), `c["doc"/"ngang"]` tắt, `"dang_chay"` (không ghi, quãng nằm ở `k is None`: đang chạy dọc theo quãng chưa lên làn và không được căn). Hiện không thể tách A thành "bỏ làn chủ ý" và "nhận làn mà chưa tới". Chưa có tên thì chưa biết sửa gì; ghi tên (thưa như pro_duong_khong) rồi đo lại một lô là đủ. Dấu hiệu sơ bộ trong A: 80 % là run không lên đường lần nào, 91 % não không coi là đang trên đường, lệch dọc `|dx|` 3-15 hoặc ngang `dy` < 6,2 (nhiều khả năng đi giữa ô "như cũ").
2. **Nhóm B (28 %, tia): `duong_nc._vet_lan` / `lan_doc_diem` / `lan_ngang_diem` + `dnc.xa` (0,6 s), `dnc.dung_xa` (1,0 s)**: `lich_no` = có đợt tia tới trước lúc chạy xong + `xa` mà thước `nua_o.dinh` báo dính. Thước do_buoc2 chỉ loại "hai ô cùng cháy HIỆN TẠI", còn não loại cả tia SẮP TỚI trong cửa sổ `xa` (+ lệch giờ + sai số): hai thước khác nhau → cần so lại với nhau (hạ `xa` / bỏ biên có lợi? hay thêm lịch nổ vào thước chấm?). `hai_tia` là hai cột / hàng kề cùng có tia: vật lý thật (thước đã loại phần "hiện tại").
3. **Nhóm C (24 %, vòng nối): `_tra_vong` (nao_pro.py ~1590) → `noi_giua`; nhánh `di_vong` trong `_huong_diem` (vừa thả phải rẽ ngay, "ô kế") và `bo()` đổi `di_vong` thành `noi_giua`; `self.kh` trả `co_vong` sớm** (dòng đầu sau `farm`). `co_vong` chỉ ghi 1 lần mỗi vòng nên 15,7 s này là cận dưới: phần thời gian còn lại của vòng rơi vào nhóm A (không lý do). Tham số: `dno.noi_du`, `dno.ve_noi`, `dno.re_lan`, `dno.vong_mem`.
4. **Nhóm D (15 %, het_lan): `duong_nc.mo()` + `truot()` + `dno.nhin`**: não đòi ô bên TRỐNG ở mọi ô trên quãng + `nhin` ô trước mặt, KHÔNG có ô sắp đặt bom (`cho`), bom, món hại; thước chỉ xét ô đang đứng (`duoc` ở ô mình). Hai bên lệch nhau: thước chấm "đi được" sớm hơn não. Hoặc nới não (chỉ xét ô thân thật sự vắt qua theo bước), hoặc siết mẫu số cho cùng luật ("đi được" = ô bên trống suốt quãng 1-2 ô tới).
5. Nhỏ: `sat_ranh` 5,8 s (đứng chờ gần ranh, trả phím về ô), `lay_mon` 3,9 s, việc bị loại 10,7 s (hoặc loại khỏi mẫu số thước).

Giới hạn của phép đo:
- Ghép lý do theo ô + cửa sổ 1,05 s: một mẫu có thể mang lý do đã cũ (ô vừa đổi). Nhóm A một phần là chỗ này (94-96 % mẫu A có sự kiện `pro_duong_*` ở ô KHÁC trong 1,05 s trước: não vẫn đang xét, chỉ ô này không ghi).
- Không có log "đã nhận làn" cho đến lúc thân thật sự lên đường (`pro_duong_vao` ghi khi `tren`).
- Dải lệch lấy theo `loai()` của do_buoc2 (|dx| ≥ 15 và không đi ngang; 6,2 ≤ dy < 16 và không đi dọc).


## Lô 22 để đối chiếu (khớp lô 23)
Mẫu số 379,6 s; trên đường 124,2 s (32,7 %); ngoài 255,4 s. Lý do: không lý do 71,0 s (27,8 %) · hai_tia 45,2 (17,7) · lich_no 34,2 (13,4) · het_lan 33,7 (13,2) · di_vong 23,7 (9,3) · noi_giua 22,0 (8,6) · co_vong 12,9 (5,0). Việc: mua 109,2 (42,8) · cho 90,6 (35,5) · noi 31,4 (12,3). Kiểu: dọc 90,3 · ngang 88,4 · (cắt ngang 30,5 + 29,2) · đứng 16,9.

## Ví dụ cụ thể (lô 23; quãng liên tiếp dài nhất, mỗi nhóm 5 quãng, cách nhau ≥ 3 s; "gio" = giờ trận, ô = hàng × 15 + cột, ô = ô thân đi qua trong quãng)
Nhóm gom theo lý do chủ yếu của cả quãng. 3 nhóm lớn nhất + het_lan.
### tia(hai_tia+lich_no)
- trận 125856 gio 87.2-90.6 (3.42s), ô [111, 112, 125, 126, 127, 142], việc mua, lý do lich_no, doc, dx -20..20, dy -24..16
- trận 125542 gio 109.3-111.7 (2.41s), ô [84, 99, 112, 113, 114, 115, 130, 131], việc noi, lý do hai_tia, ngang, dx -20..20, dy -23..16
- trận 125542 gio 56.4-58.0 (1.61s), ô [3, 4, 5, 6, 7, 8, 9, 10, 11, 26, 27], việc cho, lý do lich_no, ngang, dx -20..20, dy -24..11
- trận 125542 gio 99.1-100.6 (1.45s), ô [140, 141, 152, 153, 154, 155], việc mua, lý do hai_tia, ngang, dx -19..20, dy -23..16
- trận 125856 gio 80.7-82.1 (1.42s), ô [143, 144, 145], việc cho, lý do hai_tia, ngang, dx -20..20, dy -16..-6

### khong_ly_do
- trận 130210 gio 27.2-29.3 (2.10s), ô [44, 59, 74, 89, 104], việc nhat, lý do khong_ly_do, doc, dx -14..0, dy -24..16
- trận 125542 gio 135.5-136.6 (1.12s), ô [91, 92, 93, 94, 95], việc mua, lý do khong_ly_do, ngang, dx -20..20, dy -22..6
- trận 125856 gio 110.9-112.0 (1.10s), ô [175, 190], việc mua, lý do khong_ly_do, yen, dx -16..0, dy -17..14
- trận 125542 gio 65.0-66.0 (1.00s), ô [105, 120, 135, 136, 150], việc noi, lý do khong_ly_do, doc, dx -16..18, dy -22..14
- trận 125856 gio 169.1-170.1 (0.96s), ô [55, 63, 64, 65, 66, 67, 68, 69, 70], việc cham, lý do khong_ly_do, ngang, dx -19..20, dy -22..15

### vong_noi(noi_giua+di_vong+co_vong)
- trận 130210 gio 109.8-111.2 (1.38s), ô [108, 109, 123, 124, 125, 126, 141], việc mua, lý do hai_tia, doc, dx -16..19, dy -24..16
- trận 125542 gio 154.6-155.6 (1.09s), ô [36, 51, 52, 53, 54, 55], việc mua, lý do noi_giua, ngang, dx -19..19, dy -23..15
- trận 125542 gio 105.7-106.8 (1.04s), ô [92, 93, 107, 108, 122], việc cho, lý do co_vong, doc, dx -20..19, dy -23..16
- trận 130210 gio 63.0-63.9 (0.94s), ô [41, 56, 57, 72, 73, 87, 88, 102], việc mua, lý do di_vong, doc, dx -17..20, dy -24..15
- trận 125856 gio 76.1-76.9 (0.82s), ô [132, 147, 148, 162], việc cho, lý do noi_giua, doc, dx -19..18, dy -24..14

### het_lan
- trận 125856 gio 137.9-139.4 (1.60s), ô [13], việc cho, lý do het_lan, yen, dx -8..-8, dy 0..0
- trận 125542 gio 34.0-35.0 (1.00s), ô [128, 129, 141, 142, 143, 156], việc cho, lý do het_lan, ngang, dx -19..20, dy -23..15
- trận 125856 gio 143.6-144.6 (0.99s), ô [190], việc mua, lý do het_lan, yen, dx 6..6, dy -20..0
- trận 130210 gio 115.6-116.4 (0.89s), ô [86, 100, 101, 115, 116], việc cho, lý do het_lan, ngang, dx -20..18, dy -22..16
- trận 125856 gio 117.2-118.0 (0.80s), ô [189], việc mua, lý do het_lan, yen, dx -8..-8, dy 0..0


Gợi ý xem: ví dụ không lý do `130210 gio 27,2-29,3` (việc `nhat`, đi dọc 2,1 s, dx -14..0: thân chưa bao giờ lệch tới 15 px, ô 44 → 104 dọc cột); `125856 gio 110,9-112,0` (việc `mua`, ĐỨNG yên 1,1 s, dx -16..0); `125542 gio 135,5-136,6` (mua, đi ngang qua 5 ô 91-95 mà không lệch xuống). Ví dụ tia: `125856 gio 87,2-90,6` (3,4 s, mua, `lich_no`, đi dọc + ngang qua 6 ô).

## Phụ lục: bảng đầy đủ lô 23
## Lô 23: mẫu 'đi nửa ô được' 385.7 s; trên đường 115.2 s = 29.9 %; KHÔNG trên đường 270.5 s

### 1. Việc
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| mua | 104.5 | 38.6 | 27.1 |
| cho | 100.8 | 37.3 | 26.1 |
| noi | 33.9 | 12.5 | 8.8 |
| nhat | 12.1 | 4.5 | 3.1 |
| cham | 7.7 | 2.9 | 2.0 |
| don | 6.2 | 2.3 | 1.6 |
| farm | 2.1 | 0.8 | 0.6 |
| dinh | 1.0 | 0.4 | 0.2 |
| ra_kip | 0.9 | 0.3 | 0.2 |
| nhay | 0.5 | 0.2 | 0.1 |
| nem | 0.4 | 0.1 | 0.1 |
| cuu_nguy | 0.2 | 0.1 | 0.1 |
| day | 0.2 | 0.1 | 0.1 |

### 2. Kiểu di chuyển
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| ngang | 95.8 | 35.4 | 24.8 |
| doc | 95.4 | 35.3 | 24.7 |
| ngang (cắt ngang: ở đường cột nhưng đi ngang) | 32.1 | 11.9 | 8.3 |
| doc (cắt ngang: ở đường hàng nhưng đi dọc) | 30.6 | 11.3 | 7.9 |
| yen | 16.7 | 6.2 | 4.3 |

### 3. Lý do não (pro_duong_khong cùng ô trong 1,05 s)
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| khong_ly_do | 76.4 | 28.2 | 19.8 |
| hai_tia | 40.4 | 15.0 | 10.5 |
| het_lan | 39.7 | 14.7 | 10.3 |
| lich_no | 36.7 | 13.6 | 9.5 |
| noi_giua | 24.9 | 9.2 | 6.4 |
| di_vong | 24.6 | 9.1 | 6.4 |
| co_vong | 15.7 | 5.8 | 4.1 |
| sat_ranh | 5.8 | 2.1 | 1.5 |
| lay_mon | 3.9 | 1.4 | 1.0 |
| cho_hep | 1.1 | 0.4 | 0.3 |
| may_ban | 0.6 | 0.2 | 0.2 |
| toc_doi | 0.5 | 0.2 | 0.1 |
| mot_quet | 0.1 | 0.0 | 0.0 |

### 4a. Lệch |dx|
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| |dx|<3 | 77.1 | 28.5 | 20.0 |
| 6-9 | 49.6 | 18.3 | 12.9 |
| 3-6 | 47.9 | 17.7 | 12.4 |
| 9-12 | 34.4 | 12.7 | 8.9 |
| ≥15 | 32.1 | 11.9 | 8.3 |
| 12-15 | 29.4 | 10.9 | 7.6 |

### 4b. Lệch dy
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| dy<0 | 150.1 | 55.5 | 38.9 |
| 0-3 | 61.4 | 22.7 | 15.9 |
| 6,2-16 (dải hàng) | 30.6 | 11.3 | 7.9 |
| 3-6,2 | 28.4 | 10.5 | 7.4 |

### 4c. dx × dy (top 12)
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| |dx|<3 ; dy<0 | 42.4 | 15.7 | 11.0 |
| 3-6 ; dy<0 | 27.0 | 10.0 | 7.0 |
| 6-9 ; dy<0 | 25.1 | 9.3 | 6.5 |
| 9-12 ; dy<0 | 19.8 | 7.3 | 5.1 |
| ≥15 ; dy<0 | 18.6 | 6.9 | 4.8 |
| 12-15 (gần dải cột) ; dy<0 | 17.1 | 6.3 | 4.4 |
| |dx|<3 ; 0-3 | 15.4 | 5.7 | 4.0 |
| 6-9 ; 0-3 | 13.8 | 5.1 | 3.6 |
| |dx|<3 ; 6,2-16 (dải hàng) | 11.7 | 4.3 | 3.0 |
| 3-6 ; 0-3 | 9.3 | 3.5 | 2.4 |
| ≥15 ; 0-3 | 9.2 | 3.4 | 2.4 |
| |dx|<3 ; 3-6,2 | 7.5 | 2.8 | 1.9 |

### 5. Não có coi mình đang trên đường (pro_duong_vao chưa roi)
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| nao_khong | 261.0 | 96.5 | 67.7 |
| nao_dang_tren_cot | 6.4 | 2.4 | 1.7 |
| nao_dang_tren_hang | 3.1 | 1.2 | 0.8 |

### 6. Làn có sẵn
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| cot hang | 246.3 | 91.0 | 63.8 |
| cot  | 23.0 | 8.5 | 6.0 |
| hang | 1.2 | 0.5 | 0.3 |

### 7. Việc × lý do (top 15)
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| cho × khong_ly_do | 22.9 | 8.5 | 5.9 |
| mua × khong_ly_do | 22.0 | 8.1 | 5.7 |
| mua × hai_tia | 18.5 | 6.8 | 4.8 |
| noi × khong_ly_do | 17.5 | 6.5 | 4.5 |
| mua × het_lan | 17.3 | 6.4 | 4.5 |
| cho × het_lan | 17.1 | 6.3 | 4.4 |
| cho × lich_no | 16.1 | 6.0 | 4.2 |
| mua × lich_no | 16.1 | 6.0 | 4.2 |
| cho × hai_tia | 15.4 | 5.7 | 4.0 |
| mua × di_vong | 14.7 | 5.4 | 3.8 |
| cho × noi_giua | 12.5 | 4.6 | 3.2 |
| mua × noi_giua | 7.9 | 2.9 | 2.0 |
| cho × di_vong | 7.1 | 2.6 | 1.8 |
| cham × khong_ly_do | 6.5 | 2.4 | 1.7 |
| cho × co_vong | 5.6 | 2.1 | 1.4 |

### 8. Việc × kiểu (top 12)
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| mua × ngang | 53.1 | 19.6 | 13.8 |
| cho × ngang | 49.0 | 18.1 | 12.7 |
| cho × doc | 45.7 | 16.9 | 11.8 |
| mua × doc | 44.0 | 16.3 | 11.4 |
| noi × doc | 18.4 | 6.8 | 4.8 |
| noi × ngang | 14.0 | 5.2 | 3.6 |
| mua × yen | 7.3 | 2.7 | 1.9 |
| nhat × doc | 7.2 | 2.7 | 1.9 |
| cho × yen | 6.1 | 2.2 | 1.6 |
| nhat × ngang | 4.0 | 1.5 | 1.0 |
| cham × ngang | 3.8 | 1.4 | 1.0 |
| cham × doc | 3.8 | 1.4 | 1.0 |

### 9. Lý do × kiểu (top 12)
| nhóm | giây | % không-trên-đường | % mẫu số |
|---|---|---|---|
| khong_ly_do × doc | 39.4 | 14.6 | 10.2 |
| khong_ly_do × ngang | 34.2 | 12.6 | 8.9 |
| hai_tia × ngang | 20.8 | 7.7 | 5.4 |
| lich_no × ngang | 20.2 | 7.5 | 5.2 |
| hai_tia × doc | 18.7 | 6.9 | 4.9 |
| het_lan × ngang | 17.1 | 6.3 | 4.4 |
| het_lan × doc | 14.7 | 5.5 | 3.8 |
| lich_no × doc | 13.7 | 5.1 | 3.6 |
| noi_giua × ngang | 13.5 | 5.0 | 3.5 |
| di_vong × doc | 12.4 | 4.6 | 3.2 |
| di_vong × ngang | 12.0 | 4.4 | 3.1 |
| noi_giua × doc | 10.9 | 4.0 | 2.8 |



## Phụ lục: run (vị trí trong run) lô 23
Lô 23: mẫu số 385.7 s, trên đường 115.2 s = 29.9 %, ngoài 270.5 s
| nhóm | giây | % ngoài | % mẫu số |
|---|---|---|---|
| doc: run không bao giờ lên đường, ngắn < 25 px | 52.9 | 19.6 | 13.7 |
| ngang: run không bao giờ lên đường, ngắn < 25 px | 48.0 | 17.8 | 12.5 |
| doc: run không bao giờ lên đường, 25-80 px | 46.9 | 17.3 | 12.2 |
| ngang: run không bao giờ lên đường, 25-80 px | 38.9 | 14.4 | 10.1 |
| ngang: run không bao giờ lên đường, >= 80 px (>= 2 ô) | 18.2 | 6.7 | 4.7 |
| yen | 16.7 | 6.2 | 4.3 |
| ngang: lên đường rồi (đoạn vào làn trước lúc lên) | 16.3 | 6.0 | 4.2 |
| doc: run không bao giờ lên đường, >= 80 px (>= 2 ô) | 13.7 | 5.1 | 3.5 |
| doc: lên đường rồi (đoạn vào làn trước lúc lên) | 6.8 | 2.5 | 1.8 |
| ngang: sau khi rời đường (đoạn ra) | 5.6 | 2.1 | 1.5 |
| doc: sau khi rời đường (đoạn ra) | 5.5 | 2.0 | 1.4 |
| ngang: rớt ra giữa run (đã lên rồi rớt) | 0.8 | 0.3 | 0.2 |
| doc: rớt ra giữa run (đã lên rồi rớt) | 0.2 | 0.1 | 0.1 |

run doc 0-25 px: 1535 run, 84.1 s, trên đường 24.2 s = 29 %, có lên đường 34 % run
run doc 25-45 px: 269 run, 38.5 s, trên đường 11.2 s = 29 %, có lên đường 33 % run
run doc 45-85 px: 165 run, 37.3 s, trên đường 11.0 s = 30 %, có lên đường 35 % run
run doc 85-125 px: 35 run, 12.0 s, trên đường 5.5 s = 46 %, có lên đường 51 % run
run doc 125-9999 px: 16 run, 8.0 s, trên đường 1.9 s = 23 %, có lên đường 25 % run
run ngang 0-25 px: 1404 run, 75.5 s, trên đường 18.9 s = 25 %, có lên đường 35 % run
run ngang 25-45 px: 268 run, 36.6 s, trên đường 13.1 s = 36 %, có lên đường 49 % run
run ngang 45-85 px: 162 run, 36.8 s, trên đường 9.5 s = 26 %, có lên đường 39 % run
run ngang 85-125 px: 53 run, 16.8 s, trên đường 5.7 s = 34 %, có lên đường 43 % run
run ngang 125-9999 px: 30 run, 14.3 s, trên đường 4.9 s = 34 %, có lên đường 43 % run


## Phụ lục: nhóm A (không lý do) lô 23
```
G2 không lý do: 76.4 s = 28.2 % ngoài, 19.8 % mẫu số
- viec: cho 22.9s (30%); mua 22.0s (29%); noi 17.5s (23%); cham 6.5s (9%); nhat 3.8s (5%); don 1.1s (1%); ra_kip 0.8s (1%); farm 0.6s (1%); nhay 0.5s (1%); dinh 0.3s (0%)
- mv: doc 39.4s (52%); ngang 34.2s (45%); yen 2.8s (4%)
- vị trí trong run: khong_len 61.0s (80%); vao 7.9s (10%); ra 4.2s (5%); yen 2.8s (4%); rot 0.5s (1%)
- nao: None 69.8s (91%); cot 4.7s (6%); hang 1.9s (2%)
- khoảng cách tới đường của hướng đang đi: ngang dy=<0 20.1s (26%); doc |dx|=3-9 16.5s (22%); ngang dy=0-6,2 14.1s (18%); doc |dx|=<3 12.8s (17%); doc |dx|=9-15 10.0s (13%); yen 2.8s (4%)
```

<!-- DU -->

## BỔ SUNG 22/12 ~20:30 (Claude chính): cái gì CHẶN đi nửa ô ở lô 24 (`cham/do_chan_nua_o.py`, não 201a5d6, phát lại mở, quỹ đạo cố định)
Mẫu 381,3 s (3 trận, pha đánh, đi nửa ô được); thật sự đi 28,6 %; não MUỐN đi 31,6 %.
1. **Hẹn nối ảo.** Có hẹn nối (`self.kh`) 158 s = 41 % mẫu; trong đó não chỉ muốn nửa ô 27 s. Bản ghi thật: 304 hẹn kết thúc, 255 (84 %) bỏ trước khi đặt quả 1. Có hẹn là `noi_giua` / `co_vong` giữ thân ở giữa ô, dù đang làm việc khác.
2. **Nhìn quá xa.** Bốn lý do hai_tia / lich_no / het_lan / di_vong bỏ 113 s; đối chiếu 0,4 s sau đó: 101 s làn VẪN đi được, chỉ 12,4 s (3,3 % mẫu) vướng thật. Qua một ô chỉ mất ~0,13 s, não xét tia tới 0,6–1,0 s và đòi 3 ô bên trống.
3. Bỏ riêng ràng buộc hẹn nối: muốn 41,1 %. Thêm het_gan + tia_gan: 43,7 %. Chỉ nới dư giờ nối (noi_du, re_lan = 0): 35,3 %. Phải sửa CẢ HAI gốc; cộng phần làn vẫn đi được (bo_vong) thì trần ~79 %.
Giới hạn: máy / thân đi theo bản ghi; đối chiếu biết trước tương lai và không kiểm lúc VÀO làn có an toàn không, nên là trần, không phải kết quả sẽ đạt. Lần trước bỏ hẳn luật cửa sổ thì cảnh 060749 g152 dính 1, 060434 hết đường 1.
