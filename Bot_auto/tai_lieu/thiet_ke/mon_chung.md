# Dùng món: PHẦN CHUNG của 2 não (người dùng 19/12/2026 ~11:10)

"Dùng item thì đồng bộ 2 bản, vì đều là kinh nghiệm dùng item. Chỉ khác tư duy: đánh boss là đánh nhanh, chuyên nghiệp là cẩn thận."

| | Phần CHUNG (`mon/`) | Phần RIÊNG của từng não |
|---|---|---|
| Nội dung | Số đo món, điều kiện đặt được, các bước thao tác, nhận biết ăn / xịt, tính địch có kịp thoát không | Khi nào đáng xả, liều tới đâu, chừa lại mấy cái |
| Boss | như nhau | Đánh NHANH: ngưỡng thấp, xả thoải mái, chỉ chừa đồ cứu mạng |
| Chuyên nghiệp | như nhau | CẨN THẬN: ngưỡng cao, đợi thời điểm, đổi kiểu cho khó đoán |

**Đối thủ khác nhau thì là THAM SỐ, không phải code riêng:** giờ phản ứng (boss ~0,18 s, máy Cực khó ~0,23 s, người: đo sau), tốc, khiên, số lần nhốt để chết. Không chép tỉ lệ trúng
từ loại đối thủ này sang loại khác.

**Món trong phần chung:** Đinh (khiên → Đinh → bóng), Bóng điều khiển kiểu nhanh, Phi tiêu bắn bom mình, Keo, Bẫy chuột, Lò xo, các loại khiên, Vỏ chuối, Bóng tàng hình; đường bấm (phím 1–8, bảng V).

**Quy tắc:** sửa cách dùng 1 món = sửa 1 chỗ, cả 2 não cùng hưởng và cùng phải qua bộ kiểm. Số đo món ghi ở `do_dac/SO_DO.md` mục H, I.

**Số lúc bắt đầu gộp (mẫu ít, đối thủ khác nhau):** Đinh: BLUEE 12 / 23 nhốt boss, HLM36 phí 4 / 6. Bóng điều khiển: hai số cũ (2 / 20 và 5 / 6) dùng 2 thước khác nhau, KHÔNG so được; cùng thước "địch bị nhốt": HLM36 3 / 12, BLUEE 8 / 93 (75 bản ghi trước lô 6).

## Mở rộng: cái nào đồng bộ được thì đồng bộ hết (người dùng 19/12/2026 ~11:20)
| Phần | Giờ đang ở | Đích |
|---|---|---|
| Né, đi, farm, nhặt, đọc bộ nhớ | `nao/` | Đã chung |
| Dùng món | `nao_boss/don.py`, `nao_pro/mon_danh.py` | `mon/` |
| Nối bom sát giờ nổ, tính địch kịp thoát không | `nao_boss_moi/tinh_don.py`, `nao_pro/dich_pro.py` | chung 1 chỗ |
| Chống bị bịt lối / ép góc, kiểm ô thoát sau khi thả | mỗi não 1 kiểu | chung 1 chỗ |
| Mổ trận, đếm đòn trúng, món xịt | `mo_bom.py`, `mo_don.py`, `mo_tran.py` | cùng 1 thước đo |
| Tư duy: khi nào xả, liều, giữ đồ, chọn đòn, khó đoán; riêng boss: chiêu, số lần nhốt, thú, nhặt vàng | từng não | GIỮ RIÊNG |

Thứ tự: món → nối bom + giờ thoát → chống bịt lối → thước đo. Nối từng phần, mỗi lần nối phải qua bộ kiểm của CẢ 2 não và không làm tăng số lần dính.

## Phần 1: `mon/` đã viết (19/12/2026 ~11:50), chưa nối vào não nào

| File | Việc |
|---|---|
| `mon/nen_mon.py`, `thong_so_mon.json` | Tình thế, địch (mọi khác biệt boss / máy / người là tham số), vùng nổ, địch kịp ra không, xác suất ăn |
| `mon/don_no.py` | Đinh, Bóng điều khiển, Phi tiêu: `xet` (được không, địch kịp không) → `mo` → `nhip` (bước kế, đã ăn / xịt vì sao) |
| `mon/dat_san.py`, `mon/bam.py` | Keo, Bẫy chuột, Vỏ chuối, Bóng tàng hình, Lò xo; đường bấm (ô số / Ctrl / bảng V) |
| `mon/tinh_the.py` | Bộ nhớ thô → `TinhThe`, dùng chung cho lúc chơi thật và phát lại |
| `mon/do_mon.py` | Thước đo món từ trạng thái thật (dựng lại tia từng khung), không tin sự kiện não tự ghi |
| `mon/kiem_mon.py` | Bàn dựng tay; `--ban-ghi` đoán so với thật; `--bay` phát lại mọi lần bấm Keo / Đinh / Bẫy |

**So 2 bên, cùng một thước** (BLUEE: 85 trận boss; HLM36: 4 trận Cực khó, mẫu ít)

| Món | BLUEE | HLM36 | Vì sao |
|---|---|---|---|
| Đinh: nổ → nhốt | 106 → 71 (67 %) | 8 → 6 (75 %) | Ngang nhau. Báo trước chỉ 0,07 s nên đối thủ nào cũng khó ra |
| Đinh không nổ ngay | 35 / 135 | 5 / 12 | **Cùng 1 lỗi: rời ô sau khi đặt** (27 / 35 và 4 / 5) |
| Bóng điều khiển: nổ → nhốt | 118 → 12 (10 %) | 12 → 3 (25 %) | Địch thấy quả 0,26–0,4 s nên chạy kịp. HLM36 cao hơn vì 4 địch + kéo nhiều bom nổ theo, không phải do thao tác |
| Keo: lên sàn → địch dính | 137 → 41 | 3 → 2 | 48 / 51 lần có người dính là trong 1 s đầu; nằm lâu hơn gần như phí |
| Món đặt sàn bấm không lên | 29 / 298 | 0 | 22 / 29 chặn trước được bằng luật "ô có bẫy / có bom / vừa hụt". 5 lần HLM36 ghi "hụt" Keo là não tự đóng bảng V vì nguy |

**1 biến giải thích cả Đinh lẫn Bóng điều khiển, cả boss lẫn máy:** dư = báo trước − giờ địch cần để chạy khỏi tia. Dư < 0: ăn 33 / 38; 0–0,1 s: 15 / 23; 0,1–0,3 s: 9 / 25; > 0,3 s: 3 / 35
(121 lượt boss). Máy 20 lượt, cùng chiều nhưng chưa đủ để có đường riêng.

**Đã thử, bỏ:** luật "0,07 s nữa còn trong ô mới mở Đinh" (bắt 3 / 33 ca rời ô, chặn oan 16 / 104 đòn tốt); "không đặt Keo lên ô đang có tia" (vẫn sống bình thường, 15 cái).

**Chưa chắc:** Phi tiêu (2 điểm đo), Vỏ chuối (chưa có mẫu), Bẫy chuột (2 cái), Lò xo với ô đáp bị chặn; phản xạ của người; phản xạ thuần của máy (0,15 là tạm).

## Phần 2: nối bom + địch kịp thoát, `mon/noi_bom.py` (19/12/2026 ~12:10), chưa nối vào não nào
Thay cho `tinh_don.py` (boss) và `dich_pro.py` (máy). Xác suất ăn = 2 nửa, đối thủ chỉ khác THAM SỐ (`thong_so_mon.json` → `doi_thu`):

1. **Đang trong tia mà không ra kịp** (`p_an`): 1 đường theo dư = báo trước − giờ chạy ra. Đo 3.287 lượt (`do_thoat.py`), **boss và máy chung 1 đường**. Chấm trên trận giữ lại (Brier, thấp là tốt; 2 mô hình cũ
   đã cho chọn độ lệch có lợi nhất cho chúng): boss 0,161 so với `tinh_don` 0,169 và bảng `kep` 0,167; máy 0,134 so với 0,131 và 0,134 (ngang nhau).
2. **Đang ngoài tia mà tự bước vào tia còn cháy 0,76 s** (`p_vao`, `do_vao.py`, 18.755 lượt, đã loại nhốt do nguồn khác): **thói quen riêng của boss, không chép sang máy.**

| Lúc nổ địch đứng | Boss | Máy Cực khó |
|---|---|---|
| cách 1 ô, quay mặt vào tia | 28 % (142 lượt) | 9 % (611) |
| cách 1 ô, quay chỗ khác | 11 % (546) | 8 % (2.446) |
| cách 2 ô, đang chạy / đứng | 10 % / 1 % | 1,8 % / 0,3 % |
| cách 3–4 ô | 1,4 % | 0,1 % |

**Quả nằm > 0,6 s thì chỗ địch lúc thả không còn nói được gì**, chỉ còn tỉ lệ nền: nối 0,6–2,7 s boss 7,9 %, máy 3,5 %; đủ 3 s boss ~4 %, máy ~1,6 %.
**Bỏ kiểu "bịt lối" của 2 bản cũ:** 28 lượt tưởng địch hết lối, dính thật 1.
**Chưa có bằng chứng nối sát (< 0,6 s) ăn tốt:** boss 1 / 17 lượt, máy 9 / 134 lượt. Mẫu quá ít vì 2 não hầu như chưa nối sát.
Kiểm: `kiem_noi.py` (bàn dựng tay + phát lại mọi bom thường của mình). Trên trận chưa dùng để chỉnh, bom đủ giờ: boss đoán 4,2 % thật 4,3 %; máy đoán 1,4 % thật 1,6 %. Các tham số nền lấy từ chính bộ bản ghi này.

## `mon/vong.py`: VÒNG NỐI SÁT NÚT, chung 2 não (người dùng 19/12 ~12:20)
"Boss hay né những bom đã đặt rồi, nhưng các bom sát nút thì nó không phản ứng kịp." → Cả 2 não đánh theo VÒNG: gốc → quay lại đúng lúc → kéo 1–3 quả nối → thoát.
- **Nhắm đâu:** địch biết né vùng của GỐC nên nó đứng ở ô sạch ngay ngoài vùng đó. Quả nối phải phủ đúng các ô sạch ấy (vùng mới − vùng gốc), lúc gốc còn ~0,3–0,5 s.
- **Phải tính trước:** chờ có gốc rồi mới tìm ô nối thì 584 cụm chỉ 1 cửa (Codex lô 6). Chọn ô nối + đường quay lại + lối thoát NGAY LÚC thả gốc.
- **Tham số đối thủ:** boss phản ứng ~0,18 s, chạy ~320 px/s (dính Keo ~65); máy Cực khó ~0,23 s. Mình thoát được khi gốc còn ~0,3 s (tốc 10), có khiên thì sát hơn.
- **Chưa có số hiệu quả thật với boss:** quả sống < 0,6 s mới 17 quả, nhốt 1, và chưa quả nào đặt theo vòng có tính trước. Phải đo lại sau khi làm.
- Chủ module: agent HLM36 (`a3e30df975f4bbcf0`); não boss gọi lại, chỉ khác tham số + ngưỡng liều.
- **ĐÃ XONG LÕI (19/12 12:30):** `vong.tim(tt)` = vòng cho gốc đang nằm; `vong.tim(tt, goc=[(ô, giờ bấm)])` = thử gốc mới, rỗng thì đừng thả gốc đó; `vong.cham(tt, v)` = {địch: xác suất}; `vong.gan_dich(tt)`
  = ô địch hay trú quanh gốc. Cách dùng trong não: đứng ở ô chờ SẠCH (`v.cho`), chỉ vào khi tới giờ; mỗi Space vẫn phải qua cửa an toàn của não. Tham số ở `thong_so_mon.json` mục `vong`. Kiểm: `kiem_vong.py`.
  Phát lại 2 trận HLM36: 83–85 % quả của mình có vòng khả thi, 72–77 % kéo được 2+ quả, tính p99 1,4 ms.

## Chỗ 2 não còn trùng / chép nhau (rà 19/12/2026 ~12:50, so thân từng hàm)
| Cái gì | Giống | Bản nào đúng hơn | Đưa vào | Ai nối |
|---|---|---|---|---|
| Bấm món + bảng V | chép | **XONG**: `mon/bang_v.py` + `mon/bam.py`, 2 bản chép đã xoá | – | – |
| `dich_pro.py` / `tinh_don.py` (cả lớp TinhDon) | 5 hàm 100 %, 2 hàm 94–99 %, `don` 87 % | Dây chuyền: bản BOSS (lặp tới khi ổn định; bản pro chạy 1 lượt, chuỗi ≥ 3 quả ra giờ sai). Xác suất: `mon/noi_bom.py` + `nen_mon.p_an / p_vao` | gộp vào `mon/noi_bom.py`, thêm `cum`, `danh_gia` (nổ sớm) | pro + boss |
| `_giu_tam` (ở yên trong ô) | 98 % | Bản PRO (biết mình đá được bóng thì không ép vào bóng) | `mon/di_dung.py` | boss + pro |
| Trượt làn `truot`, `diem_toi` | chỉ pro có | PRO (đo 14 trận: ép ngang, lệch xuống ≥ 2 px là trượt). Boss chưa biết luật này | `mon/di_dung.py` | boss |
| Chống kẹt ranh ô (`boss_ket`) | chỉ boss có | BOSS (112007 đứng im 2,7 s). Pro chưa có | `mon/di_dung.py` | pro |
| `kim_ngay` / `bam_kim` | 91 % | BOSS (biết pet không phải Thủy Long, bỏ nick cùng phe) | **XONG phía `mon/`**: `don_no.Kim`; pro đã gọi, boss chưa | boss |
| Đường mình chạy ra: `_ra`, `_thoat_noi`, `_o_thoat` / `_loi_ra` | 58–71 % | `mon/loi_thoat.py` `tre`, `bit` (19/12 15:00) | đã có, CHƯA nối; xem mục Phần 3 | pro trước, boss sau |
| Khiên, nghỉ giữa 2 lần bấm (`_bam`, `_bam_khien`) | 65 % | `mon/don_no.py` Khien (nhớ loại vừa hụt) | đã có | pro + boss |
| Đinh, Bóng điều khiển, Keo / Bẫy | khác code, cùng việc | `mon/don_no.py`, `mon/dat_san.py` | đã có | pro + boss |
| Phi tiêu | khác code | boss đã gọi `mon/don_no.py` PhiTieu; pro còn bản riêng | đã có | pro |
| `duyet_dinh`, `duyet_no`, `_san`, `_lich`, `du_bao_goc` (cửa an toàn) | 57–72 % | chưa so được; là cửa SỐNG CÒN nên gộp sau cùng, từng hàm một | chưa | – |
| Mổ trận: `dem_noi.py`, `mo_tran.py` / `mo_bom.py`, `mo_don.py`, `bang_ab.py` | khác thước | `mon/do_mon.py` (dựng lại tia thật) | phần 4 | – |

## Kim / pet (19/12/2026 15:00)

`mon/don_no.py` lớp `Kim` thay `kim_ngay` (pro) và `bam_kim` + `_theo_minh` (boss). Số chung ở `thong_so_mon.json["kim"]`; não muốn khác thì `Kim(dich_kip=0.45)`.
Lấy bản boss làm gốc vì nó biết pet nào cứu được (chỉ Pet051) và bỏ qua nick cùng phe. Pro hiện chưa xét hai điều này: đổi pet khác là mất 0,12 s mỗi lần bị nhốt.
Kiểm: `kiem_kim.py`; phát lại 43 lần bị nhốt thật, gọi đúng ai cứu 43 / 43 (39 Kim, 4 pet).

## Phần 3: chống bịt lối (19/12/2026 15:00, CHƯA nối vào não)

`mon/loi_thoat.py`: `tre(tt)` = còn trễ được mấy giây nữa mới phải chạy (tính cả nổ dây chuyền, được dừng chờ và băng qua giữa hai đợt tia);
`bit(tt, them)` = số đó lúc xấu nhất nếu một địch gần thả thêm một quả. Kiểm: `kiem_loi.py`. Đo: `do_loi.py` trên 333 bản ghi (37 pro, 296 boss).

| | Pro (13 lần dính) | Boss (60 lần dính) |
|---|---|---|
| AUC đoán dính trong 1,5 s: đếm ô thoát (cũ) / `tre` / `bit` | 0,561 / 0,572 / 0,544 | 0,685 / 0,718 / 0,768 |
| Báo "có thể bị bịt" khi còn lối | 6 / 13 lần | 6 / 56 lần |
| Chỉ thấy khi đã hết lối / không báo gì | 2 / 5 | 34 / 16 |
| Giá: thời gian bị báo | 3,3 % | 0,7 % |
| Thời gian tính `bit` trung vị / p99 | 1,9 / 6,5 ms | 0,3 / 2,9 ms |

Đọc bảng: ở phòng boss, bịt lối không phải lý do dính chính, nối vào được ít. Ở pro có thể có ích nhưng 13 lần dính là quá ít để kết luận, AUC ba thước đều gần 0,5.
`bit` p99 6,5 ms ở pro là quá nặng để gọi mỗi nhịp: chỉ gọi 1 lần cho ô sắp thả. Dùng làm điểm trừ, KHÔNG làm cửa cấm.
Chưa rõ: 34 lần boss mất lối đột ngột trong 0,2 s là do đâu (nghi bom bị kích sớm); chưa mổ.

## Bảng V (19/12/2026 15:00)

`bang_v.noi_vong(v, dang_don, ngung=None, gom=())`: 1 dòng ở cuối `__init__` của vòng chơi. Lý do và cách dùng ở đầu `mon/bang_v.py`. `TinhThe`: trường mới chỉ được thêm ở CUỐI (não đóng băng gọi theo thứ tự).
Boss: đã gọi từ `san_boss/nick.py` (`_vong`), kèm `ngung` = boss đã chết và `gom` = Sâm, Radar, Kính. Pro: CHƯA gọi (chủ `nao_pro/` gắn: cuối `VongPro.__init__`,
`_bv.noi_vong(self, lambda: bool(self.nao.mon.buoc or self.nao.mon.kip or self.nao.cua.xa))`).

Đo 19/12 16:00, phát lại ĐÚNG GIỜ THẬT với phím giả (`mon/do_bang_v.py phat`), cùng bản ghi, có và không có `noi_vong`:

| | Lệnh đặt không có Space (như cũ → có nối) | Kính nhận được ô | p99 nhịp (ms) |
|---|---|---|---|
| Boss, 12 trận × 10 s đầu, não `nao_boss_moi` ở mốc `4b895f3` | 23 / 176 → **0 / 159** | 0 / 12 → 8 / 12 trận | 5,87 → 5,93 |
| Pro, 4 trận đủ (144738, 145019, 150437, 150751), 53.726 nhịp | 10 / 485 → **0 / 487** | não pro không dùng Kính | 5,92 → 5,87 |

Trận thật trước khi sửa (`do_bang_v.py dem`): BLUEE 39 / 920, HLM36 6 / 723, mọi lệnh mất đều lúc bảng mở. Bấm gom (kèm bộ ô `moi2`): Sâm, Radar, Kính xong lúc giây 0,38 / 0,63 / 0,88 thay cho 0,48 / 0,78–0,90 / 1,2–1,6;
tổng giờ khoá 0,83 → 0,69 s (6 trận phát lại; chưa đánh thật). Phát lại không cho game "trả lời" phím nên 2 / 12 trận não bấm lại Radar / Kính lần hai: lỗi của cách thử, trận thật túi vơi thì không bấm lại.

**Trận THẬT 17:15–22:00 (201 trận BLUEE, não đóng băng `1ceffab7`, `mon/` của nó CHƯA có `noi_vong`; `do_bang_v.py dem`):**

| | Số đo |
|---|---|
| Lệnh đặt mất Space | 211 / 8.612 (2,4 %), CẢ 211 lúc bảng V mở; 113 / 201 trận có mất; 184 lệnh ở 5 s đầu (Sâm 109, Radar 50, Kính 25), 27 lúc nối Radar / Kính giữa trận |
| Sâm ăn / Radar có, trung vị (p90) | giây 0,44 (0,53) / 0,86 (1,16) |
| Kính soi ra ô | 139 / 201 trận, trung vị giây 1,15 |
| Radar bấm bằng Ctrl mà không ăn, bấm lại mỗi 0,35 s | 5 trận; 4 trận nặng bấm 24–28 lần, mù tầm tới cuối trận. Lần hỏng đầu bấm lúc Radar cũ còn ~0,16 s, như các lần ăn khác: CHƯA rõ vì sao. `noi_vong` chỉ giãn lần bấm, không chữa gốc |

**Trận thật CÓ `noi_vong`** (7 trận 22:46–22:53, não `48d21383` kèm `mon/` mới): mất Space **0 / 232**, Sâm ăn giây 0,36–0,42, Kính ra ô 5 / 7 trận (giây 0,63–1,30), bảng V 0,50 s mỗi trận (trước ~0,9 s).

## GẮN VÀO NÃO (19/12 22:20, chủ từng não tự gắn; đã thử trên bản chép, CHƯA đánh trận)

Đã gắn sẵn: `noi_vong` ở boss (từ `san_boss/nick.py`) và pro; `Kim` ở pro. Bóng điều khiển bị lây (`nen_mon.vung`): tự hưởng qua `don_no`, `noi_bom`.

**Boss, `Kim` + `TinhDon`** (bản chép của `nao_boss_moi/`: `kiem_boss.py --ban-tay` ĐẠT HẾT, 48 / 48 như bản chưa gắn)
1. `nao_boss.py` đầu file: bỏ `from tinh_don import TinhDon`; SAU dòng thêm `mon/` vào `sys.path`: `from don_no import PhiTieu, Kim` và `from noi_bom import TinhDon`.
2. `__init__`: `self.td = TinhDon(tsb["noi"], "boss")`. `don`, `p_du`, `mep`, `gio_thoat`, `danh_gia`, `vung_no` gọi như cũ; `o_lai` bỏ; `p_du` nhận thêm tốc (không đưa = 265).
3. `xoa()`: thay `self.pet = 0; self.t_minh_nhot = None` bằng `self.kim = Kim(**{k: self.tsb["pet"][k] for k in ("cho", "toi_da", "dich_kip")})`; cho `pet`, `t_minh_nhot` thành property đọc `self.kim.pet`, `self.kim.tu`.
4. `_theo_minh`: giữ phần Superman, thay 2 khối `t_minh_nhot` bằng:
   ```python
   dich = [(n.x2, n.y2) for n in ban.may if n.song and not n.guc and not n.nhot and n.id not in self.phe_minh]
   hieu = any(h and h[0] == m.id and "Pet" in (h[1] or "") for h in s.get("hieu_ung") or ())
   e = self.kim.nhip(now, bool(m.nhot), self.tsb["pet"]["ma_cuu"][0] if self.co_pet else "", dich, m.x, m.y, hieu, bool(m.guc))
   if e: self.sk("minh_thoat", **e)
   ```
5. `bam_kim(now, ban)`: `return self.kim.bam_ngay()`. `vong_boss.py`: `self.vp.da_kim = lambda now: (self.nao.don.t_mon.__setitem__("needle", now), self.nao.kim.da_bam(now))`.
6. `kiem_boss.py`: 2 ca Kim đang gán thẳng `t_minh_nhot`, `pet` → gọi `n.kim.nhip(giờ, True, "Pet051" hoặc "", địch, x, y)` trước khi hỏi `bam_kim`, và gán `n.kim.pet`.
Được gì: quá 0,35 s chưa thoát thì bấm Kim lại, gục trong bọt không bị ghi là "thoát". Não săn boss đang mang pet hút nên phần chờ pet không đổi gì.

**Pro, `TinhDon`** (bản chép của `nao_pro/`: `kiem_pro.py --ban-tay` còn 2 ca SAI, đều do đổi luật, xem dưới)
1. `nao_pro.py`: bỏ `from dich_pro import TinhDon, Don`; `di_dung, _dn, _nb = nap_mon("di_dung", "don_no", "noi_bom"); Kim, TinhDon = _dn.Kim, _nb.TinhDon`; `self.td = TinhDon(tsp, "may_cuc_kho")`.
2. `vong_noi.py`: `from noi_bom import DonNoi as Don` (đặt sau dòng `nap_mon`). `thong_so_pro.json["kep"]` không còn ai đọc.
3. Ca "địch trong ngõ cụt: 1 quả đủ giờ cũng là bịt lối": bỏ ca này (bản chung cố ý bỏ kiểu bịt lối: 28 lượt tưởng hết lối, dính 1). Ca "bảng xác suất": đổi `td.kep(q, w)` thành `td.p_du(w - q)` và so `>=` (đường dư chạm trần 0,84 khi dư < −0,1 s).
Được gì: chuỗi ≥ 3 quả ra đúng giờ nổ (bản pro chỉ lan 1 lượt). Xác suất trúng KHÔNG tốt hơn rõ (Brier máy 0,134 so với 0,134): nếu pro đang có lô so sánh thì để sau lô đó.

**`loi_thoat.bit`**: lợi ít ở cả 2 não (bảng Phần 3), không cần gắn gấp. Nếu thử: `goc, xau, o = loi_thoat.bit(tt, [(ô, tầm, giờ nổ)])` gọi 1 lần cho ô SẮP thả (pro: trong `_dat`, dùng `self._tt_chung(suat)`), `xau < 0` thì trừ điểm, không cấm.

**Bản đóng băng:** `dong_bang_1ceffab7/mon` chưa có `noi_vong`. Đóng băng não mới phải kèm `mon/` + `nao/` cùng lúc (số đo thật của lỗi này: mục Bảng V).

## ĐỀ XUẤT gộp cửa an toàn (CHỜ MAIN DUYỆT, chưa viết dòng code nào)

**So thân hàm 19/12 16:20 (`nao_pro/cua_pro.py` và `nao_boss_moi/cua_boss.py`, cả hai kế thừa `nao/cua.py` bản khoá):**

| Khối | Pro | Boss | Giống / khác |
|---|---|---|---|
| Bóng giả cho Space chưa hiện, Đinh nổ ngay (`gia`, `tb`) | có | có + `cho_no` | cùng ý, boss thêm danh sách chờ nổ |
| Bóng ĐÃ nổ không kéo bóng mới (lỗi bản khoá `nguy.py:92`) | CHƯA tách | tách 2 nhóm rồi trộn | boss đúng hơn (40 / 40 bóng); pro vẫn chịu lỗi gốc |
| Bóng điều khiển: `yen` (chưa bị lây thì bỏ khỏi lịch) | có, thêm `lay` kéo giờ muộn nhất về quả thường | có `yen`, chưa có `lay` | pro đúng hơn (đo 3 / 3 lây) |
| `dinh_ke`, tia thật đang cháy | y hệt | y hệt | chép nguyên |
| Khiên trong `_san` (cắt phần tia trước giờ hết khiên) | y hệt | y hệt + ô chừa, ô vàng | lõi chép nguyên |
| `du_bao_goc` | `no_som`, `xa` | `kich`, `xa`, `ep`, `tre` | khác tham số, cùng khung |
| `duyet_dinh` | `(x, y, i, sap_dat)` → bool, biên `tsp` | `(x, y, i)` → (bool, lý do) | cùng 4 bước, khác kiểu trả |
| `duyet_no` | theo khoảng giờ `no_som`, đòi dư `du_don` | theo `ids` nổ ngay, đòi sạch cả lịch | khác thật: boss chặt quá (Phi tiêu bị bác 160 / 160, lô 9) |
| Riêng | bóng lăn / đá (`_lan_bong`), trượt làn | chiêu boss (`_chu_nhat`), `bit_loi`, `duyet_kich` | GIỮ RIÊNG |

**Cách gộp đề nghị:** lớp `mon/cua_mon.py: CuaMon(Cua)` giữ phần lõi, mỗi não kế thừa và chỉ thêm phần riêng qua 2 móc `_them_rieng(lich)` (chiêu boss / bóng lăn) và `_san_rieng(san)` (ô chừa, ô vàng). Từng bước, bước sau chỉ làm khi bước trước đạt:

1. `_san` phần khiên + tia thật + `dinh_ke` (chép nguyên, không đổi hành vi).
2. Bóng điều khiển: `yen` + `lay` của pro cho cả hai.
3. Tách nhóm bóng đã nổ của boss cho cả hai (đổi hành vi pro: hết báo nhầm kiểu `nguy.py:92`).
4. `du_bao_goc` chung một lớp `BanMon` nhận `kich`, `no_som`, `xa`, `ep`, `tre`.
5. `duyet_dinh`, `duyet_no` chung chữ ký; `duyet_no` lấy bản pro (theo khoảng giờ nổ sớm + dư) vì bản boss đang bác hết Phi tiêu.

**Cửa kiểm mỗi bước** (viết trước khi gộp: `mon/kiem_cua.py --so FILE...`): phát lại bản ghi của CẢ 2 não, mỗi nhịp so lịch nguy (`lich.o`: ô, sớm, muộn, loại) và kết quả `duyet_di / duyet_dat` giữa cửa cũ và cửa gộp. Bước 1, 2, 4: phải y hệt 100 % nhịp. Bước 3, 5: liệt kê mọi nhịp khác, từng nhóm phải giải thích được bằng bản ghi; số nhịp "cửa mới cho mà cửa cũ cấm" ở các nhịp trong 1,5 s trước một lần dính thật phải = 0. p99 không tăng. Rồi mới đánh 2 trận mỗi não.

**Rủi ro:** đây là cửa sống còn, 2 não đang sửa dở cùng lúc, `nao/` là bản khoá. Đề nghị chỉ làm khi cả 2 não đứng yên một bản đã đóng băng, và làm bước 1–2 trước (không đổi hành vi), bước 3–5 cần main duyệt riêng từng bước.

## ĐINH LƯỚT: Đinh + bom mà mình không ăn tia, không tốn khiên (người dùng 19/12/2026 ~15:05) · CHƯA CODE
**Hiện trạng:** `mon/don_no.py` lớp Dinh bắt buộc có khiên (`het_khien` thì bỏ đòn) và đứng giữa ô chịu tia: 1 Đinh = 1 khiên. HLM36 chỉ có 2 Khiên + 1 Khiên đội cho 3 Đinh.
**Vì sao làm được (SO_DO mục 7):** tia chỉ trúng khi |dx| < 15 và −29 < dy < +6 so với tâm từng ô có tia. Ô rộng 40 px → giữa 2 cột có dải trống rộng ~10 px (lệch 15–25), dưới tia thì chỉ cần lệch > 6 px.
Góc dưới ô (|dx| ≥ 15 và dy ≥ 7) nằm ngoài cả tia ngang lẫn tia dọc, rồi rẽ ra là sạch.
**Giờ:** Space trên Đinh → nổ ~0,058–0,073 s; tốc 10 đi được ~21 px = đúng "nửa ô". Bom rơi vào ô đang đứng nếu lúc bấm còn cách ranh ≥ 5 px.
**Bằng chứng hiện có (`do_dac/do_nua_o.py`, 24 trận HLM36):** đang ở TRONG ô có tia nhưng ngoài hộp trúng: 33 lượt, dính 0 (lâu nhất 0,30 s, lệch xuống 17–19 px); trong hộp: 14 lượt, dính 9.
Chưa có lượt nào đứng giữa 2 ô mà CẢ 2 đều có tia → phải đo thật trước khi tin.
**ĐO THẬT 15:34 (153410_luot): DẢI GIỮA 2 CỘT LÀ SAI, dính 2 / 2** (lệch ngang 19,5 và 17,4 px, dy = 0): tia ngang là một dải liền, 2 ô kề cùng có tia thì không có khe. Chỉ còn 1 cửa: **GÓC DƯỚI ô Đinh**
(lệch ngang ≥ 15 VÀ lệch xuống ≥ 6 px), đúng lời người dùng "giẫm ở góc"; đang đo. Space → tia hiện (202 lần Đinh): trung vị 0,059–0,071 s, p05 0,039, p95 0,118 s. Tia chấm theo x, y trên máy mình; chạm 1 khung hình là dính.
**Thứ tự làm:** (1) đo dải giữa 2 cột và góc dưới trên game thật, lúc còn khiên tự động / có khiên dự phòng; (2) kiểu "lướt" trong lớp Dinh, dùng chung 2 não: chọn hướng chạy + điểm bấm theo tốc lúc đó, kiểm cả lúc nổ SỚM nhất và
trễ phím; (3) không đủ điều kiện (tốc thấp, bị chặn, lệch) thì mới dùng kiểu khiên; (4) không giảm tỉ lệ nổ 100 % của Đinh.

**ĐINH LƯỚT: lần đầu làm được thật (155450_luot, 15:55):** Đinh ở ô P, đứng lệch xuống 15 px, chạy NGANG, Space lúc lệch ngang 13,6 px → nổ sau 0,073 s lúc thân đã lệch (28,6 ; 15) px → chạy tới cột bên rồi rẽ xuống: **không dính, không khiên**, tốc 6.
Đứng yên ở góc dưới (18 ; 13,1) suốt lúc tia cháy: cũng không dính. Mỗi kiểu mới 1 lượt. Ô bom theo (y + 4) // 40: lệch xuống ≤ 15 px thì bom vẫn vào ô P, ~17 px là rơi ô dưới. Cần ô bên và 2 ô dưới trống.
