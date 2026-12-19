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
| `kim_ngay` / `bam_kim` | 91 % | BOSS (biết pet không phải Thủy Long, bỏ nick cùng phe) | `mon/don_no.py` cạnh lớp Khien | pro |
| Đường mình chạy ra: `_ra`, `_thoat_noi`, `_o_thoat` / `_loi_ra` | 58–71 % | chưa rõ, 4 bản 4 nghĩa hơi khác | phần 3 (chống bịt lối), nền là `nen_mon.ra_khoi` | làm phần 3 rồi nối |
| Khiên, nghỉ giữa 2 lần bấm (`_bam`, `_bam_khien`) | 65 % | `mon/don_no.py` Khien (nhớ loại vừa hụt) | đã có | pro + boss |
| Đinh, Bóng điều khiển, Keo / Bẫy | khác code, cùng việc | `mon/don_no.py`, `mon/dat_san.py` | đã có | pro + boss |
| Phi tiêu | khác code | boss đã gọi `mon/don_no.py` PhiTieu; pro còn bản riêng | đã có | pro |
| `duyet_dinh`, `duyet_no`, `_san`, `_lich`, `du_bao_goc` (cửa an toàn) | 57–72 % | chưa so được; là cửa SỐNG CÒN nên gộp sau cùng, từng hàm một | chưa | – |
| Mổ trận: `dem_noi.py`, `mo_tran.py` / `mo_bom.py`, `mo_don.py`, `bang_ab.py` | khác thước | `mon/do_mon.py` (dựng lại tia thật) | phần 4 | – |

