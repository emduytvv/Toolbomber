# Bàn giao · NỚI LUẬT NỬA Ô sau lô 21 · 22/12/2026

Đề bài: `tai_lieu/de_bai/agent_noi_luat_nua_o.md` (gồm mục "BỔ SUNG SAU BÀN" ~10:35 = cách (A) cho điều 1, và "SỬA ĐIỀU 3" ~10:45).
Bản gốc: 69a8198 (HEAD ef21020 cùng mã não). Agent: Claude Opus. CHƯA commit. Sửa thẳng cây chính.
Lần đầu bị dừng giữa chừng (bản cũ của điều 1 cất ở `noi_luat_nua_o_do_dang.patch`); lần này áp lại phần điều 2, 3 bằng Edit, điều 1 làm lại theo (A).

## 1. Ba công tắc (trong `nua_o.dno`, mặc định BẬT; tắt cả ba = y hệt 69a8198)
- **`ca_duong` (ĐIỀU 1, cách (A))**: chọn làn theo CẢ ĐƯỜNG.
  - `duong_nc.px_ca_duong`: tách `duong` thành các quãng thẳng (`quang_duong`); hai trục tách nhau (x chỉ đổi ở quãng dọc, y ở quãng ngang), mỗi trục tìm
    tổng |Δ| nhỏ nhất khi quãng đầu chạy ở làn đang xét, các quãng sau chọn làn tốt nhất (cột: giữa / ±17 nếu làn bên trống cả quãng; hàng: giữa / +8,5 nếu
    hàng dưới trống). So với đi giữa ô cả đường, từ chỗ thân thật → px đi thêm (có thể âm).
  - Thay `them_px` từng quãng trong `lan_doc_diem` / `lan_ngang_diem` (tham số `px_f`). Chọn phía: không tốn (≤ dnc.tra 2 px) trước, rồi ít px hơn, rồi như cũ
    (phía đang đi, phía không tia, gần hơn). Hệ quả: vào làn ngay tại chỗ rẽ ở phía mình tới, chọn bên theo lối ra, chạy thẳng từ làn sẵn có 0 px.
  - Còn tốn: ngoài pha farm vẫn đi (ô sạch: tới `tra_luon` 40; ô CHƯA sạch: chỉ trong phần dư của đường tới đích `kq.du(đích)` − `px_du` 0,3 s, × tốc).
    Pha farm (> 14 thùng): chỉ khi cả đường không tốn (điều 4). Bỏ luật "quãng < 3 ô thì 2 px". Được bấm căn giữa quãng (px đã gồm phần căn).
  - Đứng chờ trên làn (lắc dọc, `diem_dung`) với MỌI việc ngoài pha farm, trừ `dung_khong` = nhặt, farm (cũ: chỉ "cho") → không về tâm giữa hai việc.
  - Đo: `pro_duong_px` mỗi chuyến (cùng việc + đích) lúc tới đích: `giua` (px đi giữa ô cả đường từ chỗ bắt đầu), `di` (px thân thật đã đi), `them` = di − giua,
    `ke` (px đi thêm não tính lúc chọn làn đầu của chuyến; None = chưa chọn làn). Chuyến bỏ dở không ghi.
- **`vong_mem` (ĐIỀU 2)**: có vòng nối vẫn nhắm nửa ô (như co_vong), nhưng px đi thêm ≤ (giờ bấm `kh.tha` − giờ tới ô nối theo đường − `noi_du` 0,1 s) × tốc
  (`_tra_vong`; ô nối không trên đường thì cộng `kh.buoc`; không biết thì 2 px = chỉ nửa ô khi không tốn). Thiếu → đi giữa ô, ghi `pro_duong_khong vi=noi_giua`
  (cả lần `tre_re` bác). Ở chính ô nối / còn < `ve_noi` 0,4 s: như cũ (ghi `co_vong`). `co_vong` true = như bản cũ.
- **`mot_cot` (ĐIỀU 3, theo SỬA ~10:45)**: chỉ đường của MÌNH có tia (cột mình cho đường cột; hàng mình cho đường hàng), không ô nào của cột / hàng khác có tia
  trong vùng quét → `duong_nc.mot_lan`: thân ở đường phía sạch là AN TOÀN, được đứng hoặc đi dọc tiếp, không về tâm, không căn về phía tia; nhích ra có biên
  (cột: `mot_dx` 19,5; hàng: dy lớn nhất 11,5). Chuẩn dính 316 KHÔNG hạ: an toàn = ở lệch trong cùng thân có thể tới (chỗ thật và sau quãng trôi phím đang giữ,
  v × tre_p95) xê thêm `mot_e` 1 px về phía tia, chồng < 316 ở mọi mốc dọc đường. Chưa ở đường (vd từ tâm): mép trong (19,0) phải an toàn và quãng vào
  (căn + tre_p95 + nhip_dai) phải xong trước tia. Làn bên / hàng dưới phải trống cả quãng; vẫn qua thử trượt khi bom mới bịt (cùng thước 316 + mot_e).
  Ghi `pro_duong_mot_cot` (mỗi ô 1 lần / ghi_cach; hàng: phia 0).

## 2. File : hàm
- `nao_pro/duong_nc.py`: `DNO` + `ca_duong, px_du, dung_khong, vong_mem, noi_du, mot_cot, mot_dx, mot_tol, mot_e`; MỚI `quang_duong`, `_chuoi`, `px_ca_duong`,
  `mot_cot`, `mot_lan`; `lan_doc_diem` (tham số `mot`, `px_f`), `lan_ngang_diem` (`px_f`, `mot`), `diem_dung` (`mot`); `truot_vao_tia`: chỉ bỏ 2 dòng nạp trong hàm.
  `nap_mon`, `SimpleNamespace`, `O_PX` nạp ở ĐẦU file (trước nạp trong hàm ở `lan_doc_diem`, `truot_vao_tia`).
- `nao_pro/nao_pro.py`: `_huong_diem`; MỚI `_tra_ban`, `_tra_vong`, `_ghi_mot`, `_do_chuyen`, `_ke_chuyen`. `_diem_chot_huong`, `_diem_gio_tha`, chỗ trú: KHÔNG đổi.
- `nao_pro/thong_so_pro.json` khối `nua_o.dno`: thêm khoá trên + chú thích `_noi_luat`.
- `nao_pro/kiem_pro.py`: MỚI `kiem_noi_luat_nua_o` (13 ca) + 1 dòng gọi trong `--ban-tay`. Ca cũ không sửa.

Thêm sau cùng (cảnh 232433): `tre_re` (không căn qua tâm khi làm trễ ô đầu) chạy cả khi `ca_duong` bật, không chỉ khi có vòng.

## 3. Số tự kiểm (script ở `/private/tmp/claude-501/s/457364351353/scratchpad/agent_noi/`, chạy từ Bot_auto qua `do_dac/nang.sh`)
- **Mã băm** (`dem_noi.py`, trận 012959, hạt 20261222, đồng hồ 100, 7.746 nhịp): tắt cả ba = 69a8198 `a4e275d66e667464` (cùng mã bản 69a8198 chạy cùng script);
  tắt `diem_nua_o` = 94bdb85 `7803fbdc1cfb2a72`. Chạy trước 2 sửa cuối (`bang_px`, `tre_re`), hai sửa này chỉ chạy khi `ca_duong` bật (đọc mã), CHƯA chạy lại mã băm.
- **Bàn tay tắt cả ba** (`ban_tay_tat.py '{"ca_duong": false, "vong_mem": false, "mot_cot": false}'`): 269 ca cũ ĐẠT hết; SAI chỉ là 10 ca mới (ca mới đòi công tắc bật).
- **Bàn tay mặc định** (`kiem_pro.py --ban-tay`): 250 ĐẠT, 18 SAI, toàn ca CŨ ghi luật cũ / hành vi cũ. Tách theo công tắc (bật riêng từng cái):
  - `vong_mem` riêng: 3 SAI (1f "đang có vòng không đổi làn", "đi tới ô nối co_vong tắt thì y hệt cũ", "35 → 65 mặc định tắt"): đúng thiết kế điều 2.
  - `ca_duong` riêng: 11 SAI. Đúng thiết kế: múa đi giữa (1a/1d, điểm nửa ô 1 và VÒNG 2), "Làn · chạy phải về 98 sắp nổ" (nay dừng căn rồi đi dọc, h = 2 thay vì đảo 1),
    1b + "thoát, cột bên cũng sắp nổ" (thước cho làn phía kia). **Đáng lo: "Phi tiêu ×2" và "Bóng điều khiển kiểu lệch"**: gỡ lỗi thấy nhịp trước `hoan` = True vì
    `_dat` quá `tran_dat` 2,4 ms (đồng hồ thật, 3,65 ms so với 3,32 khi tắt) → nhịp nhẹ → không tìm chỗ ném. Bảng px chỉ ~32 µs / nhịp (`do_gio.py`), phần thêm
    chắc là `lan_doc_diem` nay xét đủ cả hai phía (trước bị loại sớm vì px). Ba ca này vốn hay SAI giả khi máy bận (NOI_TIEP mục 0); cần Claude chính đo lại lúc máy rảnh.
    "phanh tại 36 khi còn trong hộp đặt" (h = 3 nhưng `_dnc_dc` / cửa đặt khác): chưa xem.
  - `mot_cot` (còn lại): "thoát … chạy thẳng không bấm ngang" (nay nhích RA 19,7 = có biên), "Làn · thoát qua 112 gặp tia 127" (127 cùng cột: theo SỬA ĐIỀU 3 giữ đường), 1b (làn phía cột 6 chỉ chạm một cột).
- **Ca mới** `kiem_noi_luat_nua_o` (13 ca, `chay_ca.py kiem_noi_luat_nua_o`): bản trước 2 sửa cuối ĐẠT 13/13; trên 69a8198 (`chay_goc.py 69a8198 …`) SAI 10, ĐẠT 2
  (ca "ngang rồi rẽ xuống dừng ở làn trái" và "hai cột": bản cũ cũng đạt). **Sau sửa `tre_re` cuối: 12/13, SAI ca "dọc 3 ô rồi rẽ PHẢI" (có nhịp dọc ở làn trái, chưa xem).**
- **Phát lại lô 21** (`dem_noi.py sua 085249 085603 085916`, quỹ đạo cũ, chỉ đếm quyết định; trước 2 sửa cuối):
  | | 085249 | 085603 | 085916 |
  |---|---|---|---|
  | nhịp não muốn đi nửa ô (_huong_diem trả hướng), nền → mới | 12,2 → 35,9 % | 14,0 → 41,1 % | 10,6 → 34,5 % |
  | di_vong | 310 → 136 | 262 → 77 | 281 → 99 |
  | co_vong | 134 → 58 | 119 → 51 | 110 → 54 |
  | noi_giua (mới) | 173 | 142 | 131 |
  | lich_no / hai_tia | 98 / 113 → 129 / 187 | 107 / 69 → 127 / 136 | 102 / 96 → 142 / 181 |
  | het_lan | 163 → 227 | 187 → 245 | 191 → 253 |
  | pro_duong_mot_cot | 36 | 34 | 28 |
  | vòng xong / hết đường | 12 → 11 / 0 | 10 → 10 / 0 | 10 → 10 / 0 |
  `ke` (px não tính mỗi chuyến, `pro_duong_px`): múa trung bình 4,8 / −2,0 / 1,5 px, cho 3,6 / 3,3 / 5,7, nhặt âm; > 17 px: 1 chuyến / 3 trận. Số lần ghi lý do tăng vì não
  muốn vào đường ở nhiều chỗ hơn (mỗi lý do mỗi ô 1 lần / 1 s), không phải số giây. Phát lại giữ vết cũ: KHÔNG đo được thời gian trên đường thật.
- **Cảnh** (`canh_noi.py`, dài 5 s; `canh2.py` cho 2 cảnh hỏng × từng công tắc): trước sửa `tre_re`: 232433 từ 92 phim_tre 1 **hết đường 94,94** (chỉ khi `ca_duong` bật; đúng giây
  của lỗi co_vong cũ) → sau sửa: 0 / 0. **060749 từ 152 phim_tre 2: DÍNH 156,288 (việc chạm Ghost đang nhốt)** chỉ khi bật CẢ BA (từng cái riêng: sạch); còn sau sửa. Các cảnh khác
  (232433 92 / 060749 62, 152 × phim_tre 1–3): 0 / 0.
- **Diễn tập** `dien_tap_dinh.py 1004 1005`, `1018 1019` (trước 2 sửa cuối): dính 0, hết đường 0, văng 0.

## 4. Ngoài đề / còn lo / việc dở
- Ngoài danh sách: KHÔNG. (Chỉ bỏ 2 dòng nạp trong hàm `truot_vao_tia`, dời lên đầu `duong_nc.py`.) Không commit, không chạy kiem_nhanh / trận thật.
- **Còn lo 1 (điều 3, cửa nao/):** `nao/duong.py` San (cấm sửa): ngang = 15 + 2, diện tích 316 − 2 × 25 = 266 → đứng +17 lúc cột mình đang cháy San coi là chạm (285 ≥ 266),
  cửa `duyet_di` có thể bác đi dọc ở +17; ở 19,5 (255) thì qua. Muốn "đi tiếp ở +17" đúng lời người dùng phải đổi cửa nao/ → Claude chính quyết.
- **Còn lo 2 (điều 3, thước):** `mot_e` 1 px thay cho 256 ở điểm + sai số 3–4 px theo tốc (chỉ khi một đường có tia, thân ở đường phía sạch). Chuẩn dính 316 giữ. Cần soi.
- **Còn lo 3:** nhịp nhẹ (Phi tiêu / Bóng điều khiển) ở bàn tay khi bật `ca_duong`; 060749 152 phim_tre 2 dính khi bật cả ba.
- **Việc dở:** (1) ca "dọc 3 ô rồi rẽ PHẢI" SAI sau sửa `tre_re`; (2) chạy lại mã băm, bàn tay, phát lại, diễn tập trên bản cuối; (3) xem dính 060749 156,288;
  (4, VẪN DỞ) chỗ trú lệch ngang (điều 3 khi ô mình CHƯA sạch: đứng yên trong ô có tia cột) chưa làm — hiện chỉ đường đi / đứng ở ô sạch; (5) `noi_giua` ~130–170 lần / trận: `noi_du` 0,1 s có thể chặt.

## LƯỢT 2 (22/12 ~11:00–12:05, sau trả lời của Claude chính: giữ cửa nao/ 266, giữ `mot_e` 1 px (cho Codex soi), giữ `noi_du` 0,1 s)
### Sửa code (đều chỉ chạy khi công tắc mới bật)
- `duong_nc.lan_doc_diem`: (1) phía phải tốn thêm px (> dnc.tra) thì nhìn lịch nổ `dung_xa` (1 s) thay `xa` (0,6 s); (2) `ca_duong`: cột mình VÀ cột bên phía s cùng có tia
  trong dung_xa thì bác `hai_tia` (không vào đường giữa hai cột sắp nổ dù tia tới sau lúc chạy xong). Gốc: ca 1b + "thoát, cột bên cũng sắp nổ" (làn trái giữa cột 4 và 5)
  và cảnh 060749 từ 152 phim_tre 2 (dính 156,288 hết sau sửa này).
- `duong_nc.lan_ngang_diem`: như (1); hai làn cùng không tốn thì giữ thứ tự cũ (8,5 né cả hai hàng trước 11,5; trước đó xếp theo px làm ca "đi lên rồi ngang" ra 11,0).
- `duong_nc.bang_px` (MỚI): dựng bảng làn 1 lần / nhịp (đo 32 µs / nhịp cho bảng + 3 lần gọi); `px_ca_duong` gọi nó. `_huong_diem` dùng `bang_px`.
- `duong_nc.diem_dung` (tham số `ca`): làn nhớ (s_cu) chỉ ưu tiên khi thân đang ở phía đó. Gốc ca "phanh tại 36": làn nhớ +1 từ nhịp dựng bàn mà thân ở −9,4 → đi xa 26 px
  sang phải (không căn, `_dnc_dc` False); nay lấy phía gần −17 như cũ → ca đạt, không sửa ca.
- `nao_pro._huong_diem`: `tre_re` chạy cả khi `ca_duong` bật (cảnh 232433 giây 94,94 hết đường → 0); đã nhích ra 19–20 px (mot_cot bật) thì coi là trên đường, không căn ngược về 17
  (về phía cột có tia). `_tra_vong`: giờ tới ô nối lấy max(giờ trên đường, now).
- Ca mới "dọc 3 ô rồi rẽ PHẢI" (b): KHÔNG phải lỗi code. Sau `tre_re`, ở ô 80 não không căn qua tâm xuống làn hàng (trễ ô 81) mà rẽ phải ở lệch xuống 4,7 rồi căn xuống
  TRONG ô 81: nhịp bấm xuống đó (lệch −18,8 của ô 81) bị ca tính nhầm là "nhịp dọc làn trái". Sửa phép đếm của CA MỚI (chỉ quãng dọc ô 35–80), không sửa code.
### Ca cũ được cập nhật (vì luật mới chốt; ca an toàn không nới; mỗi dòng có chú thích "nới luật 22/12" trong kiem_pro.py)
| Ca | Kỳ vọng cũ → mới | Luật |
|---|---|---|
| đường nâng cao 1a (ngang 2, dọc 4, rẽ phải, múa) | không chậm hơn bản tắt quá 1 → 8 nhịp | ca_duong: đường hàng lệch xuống 8,5 khi rẽ từ trên xuống tốn 8,5 px, còn tốn vẫn đi |
| đường nâng cao 1f (có vòng không đổi làn) | thêm tắt `vong_mem` trong ca (ca kiểm luật co_vong cũ) | vong_mem |
| đường nâng cao 1a / 1d (múa đi giữa) | múa `m[0] == 0` → múa lệch >= 70 % nhịp dọc | ca_duong (bỏ giới hạn px mọi việc) |
| đường nâng cao 1b (cột 4 và 5 cùng sắp nổ) | "không nhịp nào trên đường" → "không nhịp nào ở làn TRÁI (giữa hai cột sắp nổ)"; làn phải chỉ chạm một cột có tia | ca_duong + mot_cot |
| thoát, cột bên sạch | chỉ phím 3 → phím 3 hoặc 1 (nhích RA xa tia) và lệch luôn <= −15 (không về giữa) | mot_cot (lệch có biên) |
| thoát, cột bên (4) cũng sắp nổ | cấm mọi nhịp \|dx\| >= 15 → cấm làn trái (dx <= −15); vẫn đòi nhịp đầu bấm về giữa | mot_cot (làn phải là một cột) |
| Làn · chạy phải về 98 sắp nổ thì bỏ căn | h == 1 → h in (1, 2) (dừng căn rồi chạy dọc cũng là bỏ căn) | ca_duong |
| Làn · thoát qua 112 gặp tia 127 | bỏ làn h == 1 → giữ đường, nhích ra h == 0 (127 cùng cột mình) | mot_cot (SỬA ĐIỀU 3) |
| điểm nửa ô 1 (luon tắt không chậm hơn) | "luon tắt" nay tắt cả ca_duong | ca_duong |
| VÒNG 2 luon (mặc định múa đi giữa) | `md[0] == 0` → md lệch >= 70 %; "luon tắt" tắt cả ca_duong | ca_duong |
| đi tới ô nối (tắt = y hệt cũ) | "tắt" = co_vong + vong_mem tắt | vong_mem |
| 35 → 65 lệch +17 (mặc định tắt) | ca tắt `vong_mem` (kiểm cơ chế co_vong / ve_noi cũ) | vong_mem |
Không cập nhật: "phanh tại 36" (sửa code, xem trên), "1a / 1e ngang" và "điểm nửa ô ngang hàng 6" (sửa code thứ tự làn), Phi tiêu ×2, Bóng điều khiển lệch.
### Phi tiêu ×2 + Bóng điều khiển kiểu lệch (d): VẪN SAI, không phải do chậm
- Đo lúc máy rảnh (không việc nặng nào của tôi; tải máy ~3,2): vẫn SAI. Đo giờ: `_huong_diem` 0,03–0,1 ms / nhịp (bảng px 0,01–0,03 ms), nhịp cả não 3,5–4,2 ms ở CẢ bật lẫn tắt.
- Gốc: chuỗi nhịp dựng bàn của kiem_v3 đi khác (ca_duong chọn làn khác ở nhịp trước) → nhịp trước đó `hoan` = True (qua `_dat`, nhịp đã > tran_dat 2,4 ms ở cả hai chế độ:
  ca này phụ thuộc đồng hồ thật) → nhịp ném là nhịp nhẹ → `_cho_nem` bỏ qua. Tắt `ca_duong`: đạt. Không nới tran_dat, không sửa ca. Cần Claude chính quyết
  (ca dựa đồng hồ thật + trạng thái nhịp trước; đề nghị cho ca đặt `n.hoan = False` trước nhịp ném hoặc cố định đồng hồ như kiem_tru_nua_o).
### Số tự kiểm trên bản cuối (trừ ghi chú)
- Mã băm (012959, hạt 20261222, đồng hồ 100, 7.746 nhịp): tắt cả ba `a4e275d66e667464` (= 69a8198); tắt diem_nua_o `7803fbdc1cfb2a72` (= 94bdb85). Chạy trên mã não cuối
  (`kiem2.sh`, sau mọi sửa code; sau đó chỉ sửa phép đếm trong kiem_pro.py).
- Bàn tay mặc định (`do_dac/nang.sh PY -u nao_pro/kiem_pro.py --ban-tay`): **278 ĐẠT, 3 SAI** (Phi tiêu ×2, Bóng điều khiển kiểu lệch: xem trên), mã 1.
- Cảnh (`canh_noi.py`, 5 s): 232433 từ 92 phim_tre 1–3: 0 / 0. 060749 từ 152 phim_tre 1–3: 0 / 0 (lượt 1 dính 156,288 → hết). 060749 từ 62 phim_tre 2, 3: 0 / 0.
  **060749 từ 62 phim_tre 1: DÍNH 65,921** (việc cho "rình gốc sắp nổ", ô (12,2), lệch (12, 7); trước đó nhặt (13,0) chạy dọc cột 13 ở lệch 6, rẽ trái ở lệch xuống 7);
  tắt cả ba: sạch. MỚI trong lượt 2 (lượt 1, trước sửa `tre_re`: sạch; chưa tách sửa nào gây). Chưa tìm nhịp quyết định — hết giờ.
- Diễn tập 1004 + 1005, 1018 + 1019: dính 0, hết đường 0, văng 0 (mã não cuối).
- Phát lại lô 21 (quyết định, quỹ đạo cũ) bản cuối: nhịp muốn đi nửa ô 28,6 / 33,2 / 25,8 % (nền 12,2 / 14,0 / 10,6; lượt 1: 35,9 / 41,1 / 34,5); di_vong 281 / 222 / 231
  (tăng lại vì `tre_re` chạy cả khi không có vòng, ghi "di_vong"); hai_tia 232 / 172 / 234; noi_giua 168 / 136 / 123; mot_cot 39 / 30 / 32; vòng xong 11 / 10 / 10; hết đường 0.
### Việc dở lượt 2
1. Cảnh 060749 từ 62 phim_tre 1 dính 65,921 (mới, bản cuối). 2. Phi tiêu ×2 + Bóng lệch (chờ Claude chính quyết cách sửa ca). 3. (xong: mã băm + diễn tập trên mã não cuối.)
4. `tre_re` khi không có vòng kéo tỉ lệ đi nửa ô xuống (35,9 → 28,6 %): có thể chỉ chặn khi việc có hẹn giờ (nối / múa) thay vì mọi việc. 5. Chỗ trú lệch khi ô chưa sạch.

## LƯỢT 3 (22/12 ~11:22–, lượt dọn; agent Opus mới; script `/private/tmp/claude-501/s/457364351353/scratchpad/agent_noi3/`)
### Diff theo file : hàm
- `nao_pro/duong_nc.py` : `DNO` thêm `"tre_viec": ["mua", "noi"]`.
- `nao_pro/nao_pro.py` : `_huong_diem` (hàm trong `tre_re`): `self.kh or cd` → `self.kh or cd and viec in dm["tre_viec"]`. Chỉ chạy khi `ca_duong` bật.
- `nao_pro/kiem_pro.py` : `kiem_v3` (ca "Phi tiêu: vừa bác 99…" và "hết nghỉ 0,6 s…"): thêm `n.nhe = n.hoan = False` sau `n.luot = 2`.
  `kiem_goi_c.kip` (ca "Bóng điều khiển kiểu lệch"): nhịp dựng bàn (`ban(...)`) chạy dưới đồng hồ tất định `DongHo` (như `chay`). Kỳ vọng các ca: KHÔNG đổi.
- Không đổi `thong_so_pro.json` (khoá mới lấy mặc định từ `DNO`).

### a. Cảnh 060749 từ 62 phim_tre 1, dính 65,921: KHÔNG phải lỗi luật mới, là giả định của thước cảnh. CHƯA sạch (không sửa code để né)
- Tách (`tach.py`: nạp não từ cây làm việc, thay từng sửa của lượt 2 trong bộ nhớ): bỏ riêng sửa `hai_tia` (cột mình + cột bên cùng có tia trong dung_xa) → sạch;
  bỏ riêng `tre_re` chạy khi không có vòng → sạch. Bỏ riêng các sửa khác (dung_xa dọc / ngang, thứ tự làn ngang, `diem_dung ca`, `mot_cot tren`, `_tra_vong now`) → vẫn dính.
  Cả hai sửa chỉ đổi QUỸ ĐẠO sớm (vd `tre_re` bắn ở 62,767 việc múa, không có vòng); từ đó đường đi khác hẳn.
- Nhịp quyết định 65,794: việc nhặt (13, 0), đường theo ô của nao/duong đi (13, 2) → (12, 2) → (12, 1) → (12, 0). `_huong_diem` trả None (lich_no): đi giữa ô như cũ.
  Bom máy 131 ở (12, 5): trong bản ghi sức = 0 (không biết); não ước tầm theo máy đặt = 2 (chắc), nên thấy (12, 2) chỉ có tia từ 67,17 (bom mình (14, 2)).
  `do/canh.py` coi sức không biết là 8 (`self.pw[...] or 8`) → tia cột 12 tới (12, 2) lúc 65,92 → dính.
- Kiểm: cho bom 131 sức 2 (chỉ trong script chẩn đoán, `PW=131:2`): bản mới sạch; sức 3: dính. 8 hạt (`hat.py`, canh `hat` 0–7), sức 8 như thước:
  bản mới dính hạt 0 và 7; TẮT CẢ BA (= 69a8198) dính hạt 1 (cùng 65,921, cùng ô (12, 2), việc nhặt). Sức 2: cả hai bản 8 / 8 sạch.
  → Bản cũ cũng dính ở cảnh này, tuỳ quỹ đạo. Sửa code cho hạt 0 sạch là né may rủi, không sửa gì thật. Cần Claude chính quyết (thước cảnh, hoặc nhận cảnh này).

### b. 3 ca bàn tay cũ
- Phi tiêu ×2 (`kiem_v3`): đồng hồ ĐÃ cố định (100,0) trong ca; nhịp nhẹ KHÔNG do `tran_dat` mà do `_thu_loi` (máy gần, đường băng qua vùng sắp nổ) đặt `hoan` ở nhịp dựng bàn
  cuối (ca_duong đổi đường nên `_thu_loi` bắn thêm 1 nhịp). Sửa: `n.nhe = n.hoan = False` trước nhịp ném. Nay ĐẠT.
- Bóng điều khiển kiểu lệch (`kiem_goi_c`): nhịp dựng bàn trước chạy đồng hồ THẬT (lúc tắt ca_duong còn thấy `hoan_nhip_sau` khi dựng). Sửa: dựng bàn dưới `DongHo`. Nay tất định,
  nhưng VẪN SAI, không phải do đồng hồ: kỳ vọng "kiểu lệch không muộn hơn cách cũ". Bật ca_duong: kiểu lệch Space 13,3577 (dat_kich 0,149), cách cũ (kip_lech tắt)
  Space 13,3494 (0,141): cách cũ nay chạy xuống ô 113 theo làn, nhanh hơn 6 nhịp; kiểu lệch nhanh hơn 2 nhịp. Tắt ca_duong (đã tất định): 13,3743 / 13,3992 → ĐẠT.
  Không đổi kỳ vọng. Đề nghị Claude chính chọn: (1) "cách cũ" của ca = kip_lech tắt VÀ ca_duong tắt (như các ca "luon tắt" ở lượt 2); hoặc (2) xem lại lối lệch Bóng điều khiển khi có ca_duong.

### c. `tre_re` chỉ với việc có hẹn giờ
- `tre_viec` = múa, nối (có vòng nối: mọi việc như cũ). Lý do chọn: `log_tre` cho thấy cảnh 232433 bắn `tre_re` không có vòng ở việc múa (93,47–93,64) và 1 lần "don" (91,998);
  chỉ múa đã đủ giữ sạch (thử cả múa + don: cũng sạch).
- Phát lại lô 21 (`dem_noi.py sua 085249 085603 085916`): nhịp muốn đi nửa ô 28,6 / 33,2 / 25,8 % → **31,2 / 35,9 / 28,3 %** (lượt 1: 35,9 / 41,1 / 34,5; nền 12,2 / 14,0 / 10,6).
  di_vong 281 / 222 / 231 → 219 / 163 / 168. Vòng xong 11 / 10 / 10, hết đường 0 / 0 / 0. Phần còn thiếu so lượt 1 là các sửa an toàn khác của lượt 2 (vd `hai_tia`: 231 / 174 / 236).

### Số tự kiểm trên bản cuối (lượt 3)
- Bàn tay `do_dac/nang.sh PY -u nao_pro/kiem_pro.py --ban-tay`: **280 ĐẠT, 1 SAI** (Bóng điều khiển kiểu lệch, xem b), mã 1. Chưa đạt "HẾT (mã 0)".
- Cảnh (`agent_noi/canh_noi.py`, 5 s): 232433 từ 92 phim_tre 1–3: 0 / 0; 060749 từ 152 phim_tre 1–3: 0 / 0; 060749 từ 62 phim_tre 2, 3: 0 / 0;
  **060749 từ 62 phim_tre 1: dính 65,921** (xem a).
- Diễn tập `cd nao_pro/do && PY dien_tap_dinh.py 1004 1005`: dính 0, hết đường 0, văng 0; `1018 1019`: 0 / 0 / 0.
- Mã băm (`agent_noi/bam.sh`, 012959, 7.746 nhịp): tắt cả ba `a4e275d66e667464` (= 69a8198); tắt diem_nua_o `7803fbdc1cfb2a72` (= 94bdb85).
- Phát lại lô 21: như mục c.
### Còn lo / việc dở lượt 3
1. Cảnh 060749 g62 pt1: chờ Claude chính quyết thước (sức bom máy không biết = 8 trong canh; não ước theo máy). 2. Bóng điều khiển kiểu lệch: chờ quyết (1) hay (2) ở mục b.
3. Tỉ lệ đi nửa ô vẫn dưới lượt 1 (31 / 36 / 28 % so 36 / 41 / 35 %). 4. (vẫn dở, ngoài lượt này) chỗ trú lệch khi ô chưa sạch.

## SỬA SAU SOI 1 (22/12 ~12:05–12:40, agent Opus thay Codex hết lượt; báo cáo soi `tai_lieu/phan_tich/20261222_noi_luat_nua_o_soi1.md`; script `/private/tmp/claude-501/s/457364351353/scratchpad/agent_sua_nl/`)
### Diff theo file : hàm
- `nao_pro/duong_nc.py` : MỚI `quet_phim` (quét phím cuối bằng thước dính).
- `nao_pro/nao_pro.py` : `_huong_diem` (3 nhánh mot: đứng chờ, chạy dọc, chạy ngang) gọi MỚI `_mot_quet`; `_ghi_mot` dời xuống sau lúc quét đạt (chỉ ghi khi thật sự giữ đường).
  `quyet` (dòng ~233, giữ mặt sau ném): thêm 1 nhánh `elif`, công tắc `mon.giu_mat_bo` (mặc định BẬT trong code, KHÔNG thêm vào JSON vì khối `mon` ngoài danh sách được sửa).
  **Ngoài danh sách hàm của đề `agent_noi_luat_nua_o.md`**: `quyet` không thuộc danh sách; sửa theo chỉ dẫn #2 của Claude chính (soi chỉ nao_pro.py ~229–232). Claude chính duyệt lại.
- `nao_pro/kiem_pro.py` : `kiem_noi_luat_nua_o` thêm 1 ca (ca cũ không sửa).
### #1 (NẶNG) mot_cot sau phanh
- Gốc: `diem_dung` chỉ thử mot_cot trên dải lắc cũ [cy − 13 − trôi, cy − 2 + trôi]. Phanh cắt căn ngang (k = 0) rồi dòng `h = 2 if ey < 0 else 3` giữ XUỐNG (về tâm). Phím đó giữ hết nhịp
  (25 ms) + trôi 28,5 ms ra ngoài dải, thân x lệch +7 (29 px trên cột 7) xuống 12 px vào ô 112 đang cháy. Cửa nao/cua.py chỉ nhìn 30 ms nên không chặn.
- Sửa: `duong_nc.quet_phim`: vết thân = phím cũ trôi v × tre_p95 (nếu đổi phím) rồi phím h giữ v × (max(dt_mau, nhip_dai) + tre_p95), trượt theo vật cản (diem_truot).
  Mọi tia (mọi cột / hàng) trên ô quét được trong [now, now + 2 × tre_p95 + nhịp]. Mỗi mốc 1 px, xê mot_e (1 px) cả 9 phía: chồng < dt_dinh 316 (không hạ).
  Gọi sau khi chốt h ở cả 3 nhánh mot (cả nhánh `sat_ranh` đảo ngang, cả khi phanh đổi hướng). Không đạt → nhịp đó như tắt mot_cot (`_dnc_ghi None`, ghi `pro_duong_khong vi=mot_quet`).
- Ca soi (`ca1.py`): trước sửa nhịp 20 / 22 / 25,1 ms → giữ XUỐNG, chồng 295,5 / 314,9 / 344,9 (mô hình của tôi; soi đo 353,3). Sau sửa: LÊN, 101,9 ở mọi nhịp (= tắt mot_cot).
- Ca bàn tay mới "ĐIỀU 3 · sửa sau soi 1 #1 …" (nhịp 12,5 / 20 / 22 / 25,1 ms): cây làm việc ĐẠT; 7b79daa SAI ({12,5: 222,9, 20: 295,5, 22: 314,9, 25,1: 344,9}, đều h = xuống).
### #2 (VỪA) diễn tập hạt 1012
- Nhịp quyết định (`vet1012.py`): +5,395 ném Phi tiêu từ ô 51 (+13,4, −5,5), giữ mặt PHẢI 50 ms. +5,403: `duyet_di(phải)` bác `het_duong_lui`, `_giu_mat_chac` False → não đi XUỐNG
  (đã quay mặt). +5,412 và +5,420: `duyet_di(phải)` lại cho (thân xuống 2,7 px) → ép quay lại PHẢI (`giu_mat_nem`) vào ô 52 → +5,428 trú nửa ô "hết lối khác", +5,445 `pro_het_duong`.
  Đảo xuống / phải mất dư thoát. Lỗi cũ (soi: tắt cả ba từ +4,70 vẫn bí); ca_duong + vong_mem chỉ đổi quỹ đạo dẫn tới tình huống này.
- Sửa: nhịp giữ mặt mà cửa không cho giữ (cả `duyet_di` lẫn `_giu_mat_chac` bác) thì não đã quay mặt (tiêu đã lệch như ca #128): xoá `giu_mat`, nhịp sau không ép quay lại.
  Sau sửa: +5,412 sang trái căn rồi xuống ô 66 → 67, không hết đường. Mã băm tắt ba công tắc vẫn `a4e275d66e667464` (trận 012959 không có ca này).
### Ca "C sửa 1 · Máy áp sát lúc chờ 120 ms, bỏ góc ngay"
- Chạy riêng `kiem_goi_c` 3 lần lúc rảnh (tải ~2,6; 1 việc nặng khác chạy song song): ĐẠT 3 / 3. Bàn tay đủ bên dưới cũng ĐẠT. → Chỉ SAI khi máy bận.
  Đoán (CHƯA xác minh): ca `cho_98` dựng não bằng `ban_tay` theo đồng hồ thật; máy bận thì `_nhip_dai` (dt_tinh) bật → `_lech_vi` ra "dk:nhip_dai", lý do bỏ khác "cho:may_tha". Không sửa ca.
### Số tự kiểm trên bản cuối (`kiem_cuoi.sh`, `bam.sh` của agent_noi)
- Bàn tay `do_dac/nang.sh PY -u nao_pro/kiem_pro.py --ban-tay` (tải 2,98): **282 ĐẠT, 0 SAI, "ĐẠT HẾT", mã 0** (281 + 1 ca mới).
- Diễn tập `cd nao_pro/do && PY dien_tap_dinh.py 1004 1005`, `1018 1019`, `1012 1013`: dính 0, hết đường 0, văng 0 cả ba (1012 trước sửa #2: hết đường 1).
- Cảnh (`agent_noi/canh_noi.py`): 232433 từ 92 phim_tre 1–3: 0 / 0; 060749 từ 152 phim_tre 1–3: 0 / 0; 060749 từ 62 phim_tre 2, 3: 0 / 0;
  060749 từ 62 phim_tre 1: dính 65,921 (ô (12, 2), "rình gốc sắp nổ") = ca biết trước, không thêm ca dính mới.
- Mã băm (012959, 7.746 nhịp): tắt cả ba `a4e275d66e667464`; tắt diem_nua_o `7803fbdc1cfb2a72`. Đều trùng.
- Phát lại lô 21 (`dem_noi.py sua 085249 085603 085916`): nhịp muốn đi nửa ô **31,2 / 35,9 / 28,3 %** (= lượt 3); vòng xong 11 / 10 / 10; hết đường 0 / 0 / 0;
  `mot_quet` 0 lần (quét chưa bác nhịp nào trên quỹ đạo cũ); pro_duong_mot_cot 36 / 28 / 28.
### Còn lo
1. `quet_phim` chỉ chạy khi não đã chọn giữ đường kiểu một cột / hàng; bác thì giao về đường cũ nhịp đó (cùng mức an toàn bản trước mot_cot), không tự chọn hướng khác.
2. Quét bảo thủ (tia trong cửa sổ coi như cháy suốt vết; nhịp ≥ 30 ms): có thể bác thừa. Phát lại lô 21 chưa thấy bác lần nào; trận thật chưa đo.
3. Sửa #2 nằm trong `quyet` (ngoài danh sách hàm), đổi hành vi ở mọi chế độ (không gắn ba công tắc). Tắt: `tsp["mon"]["giu_mat_bo"] = false`. Mất khả năng "quay lại cứu cú tiêu" nếu game lấy hướng muộn hơn 8 ms (chưa đo).

## VÒNG 2 (sau lô 22) · 22/12 ~12:45– · agent Opus · đề `tai_lieu/de_bai/agent_noi_luat_vong2.md`
Script: `/private/tmp/claude-501/s/457364351353/scratchpad/agent_v2/` (chan.py, mua_tren.py, o_lau.py, dung.py, truoc_bom.py đọc bản ghi; dem2.py / soi_mua.py phát lại).
**CÂY LÀM VIỆC KHÔNG ĐỔI MÃ NÃO.** Sửa tìm được nằm ngoài danh sách hàm được sửa (`quyet` dòng đầu + `_nhip_tha`) → theo đề: KHÔNG tự áp, để bản vá
`tai_lieu/ban_giao/vong2_tren_nhe.patch` (`git apply --check` sạch) cho Claude chính duyệt. Số tự kiểm bên dưới chạy trên bản sao đã vá (`agent_v2/cay/`).

### 1. Chẩn đoán (bản ghi thật; lô 21 = 085249 085603 085916, lô 22 = 122046 122353 122709)
| | lô 21 | lô 22 |
|---|---|---|
| pha farm (> 14 thùng): giây / bom / bom mỗi phút | 44, 32, 37 s · 59, 36, 48 · 80, 68, 78 | 51, 49, 30 s · 44, 33, 35 · 52, 40, 70 |
| pha đánh: bom / bom mỗi phút | 114, 108, 122 · 49, 44, 57 | 85, 82, 92 · 41, 37, 36 |
| quả múa cả trận (pro_don) | 82, 72, 87 | 64, 63, 54 (−25 %) |
| giây việc MÚA (pha đánh) thân ở đường CỘT (\|lệch ngang\| ≥ 15) / quả múa bấm lúc đó | 35,5 s / **0** | 63,9 s / **0** |
| giây việc múa ngoài đường cột / quả múa | 140,8 s / 235 (1,67 quả/s) | 122,7 s / 176 (1,43) |
| bấm ở \|lệch ngang\| ≥ 12 (mọi quả) | (chỉ 085249) múa 0, farm 0, vòng 3 | (3 trận) múa 3, farm 2, vòng 4 |
| ở trong ô trước khi bấm (giữa, múa / farm / vòng) | 0,04–0,07 / 0,05–0,07 / 0,08–0,10 s | 0,04–0,07 / 0,04–0,07 / 0,07–0,14 s |
| px đi thật mỗi chuyến so đi giữa ô (`pro_duong_px` them, múa) | — | −19 / −23 / −18 px (đường KHÔNG dài ra) |
| vòng lên kế hoạch 2 quả (k = 1, K = 2) / xong 2 quả | 18, 20, 18 / 9, 11, 10 | 12, 9, 22 / 4, 3, 10 |
| vòng 2 quả bỏ sau quả 1 (dung_keo + rut) | 8, 9, 8 | 8, 6, 12 (tỉ lệ như cũ) |
| đứng yên: pha farm / pha đánh (s) | 11,3 11,0 11,8 / 8,3 7,5 6,7 | 10,2 13,5 9,2 / 6,3 7,8 10,3 |
**Gốc (lỗi, không phải luật):** trận thật nhịp đủ ~3,5–4,2 ms > `tran_dat` 2,4 ms → quả múa và farm (có thùng) gần như LUÔN bị hoãn (`hoan_nhip_sau`) sang NHỊP NHẸ
`_nhip_tha`. Đầu `quyet` (nao_pro.py:183) đặt `cua.tren_duong = False`; nhịp nhẹ không gọi `_huong_diem` nên cờ vẫn False → `cua_pro.duyet_dat` bác `sat_ranh`
bằng hộp 15 px (lệch 17 > 15) mà KHÔNG được hỏi thước `bom_chac` → nhịp đủ kế lại hoãn → … Trên đường cột quả múa / farm KHÔNG BAO GIỜ bấm được (trừ kẹt 0,5 s
`ket_ranh`). Lô 21 ít ở đường cột nên khó thấy; lô 22 gấp đôi giây múa trên đường cột → mất ~25 % quả múa → ít gốc → ít vòng 2 quả (vòng xây trên gốc), gốc nối tụt.
Đường hàng (lệch xuống 8,5 < 15) không dính lỗi này: quả múa trên đường hàng 39 → 40.
Farm chậm: farm cũng qua nhịp nhẹ nên dính cùng lỗi khi trên đường cột (ít: farm chỉ đi đường khi không tốn); phần lớn chênh là trận (122709 farm nhanh nhất cả 6 trận, 30 s;
122046 / 122353 dài 51 / 49 s nhưng đứng yên pha farm không khác). Chưa tách được thêm.
**Phát lại (quỹ đạo lô 22, đồng hồ cố định = KHÔNG hoãn):** công tắc không đổi số quyết định bấm: Space mặc định 166 / 156 / 158; tắt ca_duong 167 / 155 / 159; tắt vong_mem
166 / 149 / 151; tắt mot_cot 165 / 156 / 158; tắt cả ba 166 / 147 / 148. → Không công tắc nào tự làm ít bom; phát lại đồng hồ cố định không tái hiện lỗi (không có nhịp nhẹ).
**Phát lại như trận thật** (`TRAN_DAT=-1`: quả nào cũng hoãn sang nhịp nhẹ; `soi_mua.py`, 122353 / 122046):
| | trước vá | sau vá (tren_nhe) |
|---|---|---|
| quả múa bấm trên đường cột | **0 / 0** (khớp trận thật) | 28 / 14 |
| quả múa / farm | 67 / 62 · 33 / 37 | 84 / 73 · 38 / 40 |
| Space cả trận | 122 / 124 | 145 / 138 (+19 / +11 %; không hoãn: 156 / 166) |
| hết đường | 0 / 0 | 0 / 0 |
Còn lại trên đường cột: bác `sat_ranh` khi `bom_chac` sai (đang chạy dọc sát ranh hàng: bom có thể rơi hàng kế, đúng vật lý) hoặc thân lệch ≥ 15 mà não không ở trạng thái đường.

### 2. Bản vá đề xuất (CHƯA áp): `tai_lieu/ban_giao/vong2_tren_nhe.patch`
- `nao_pro.py : quyet` dòng 183: lưu `self._tren_cu = self.cua.tren_duong` trước khi xoá.
- `nao_pro.py : _nhip_tha`: có quả hoãn (`tha`, cùng ô với nhịp hoãn: đã có sẵn điều kiện `i0 == tha[0]`) và `dno.tren_nhe` → `cua.tren_duong = self._tren_cu`.
- `duong_nc.py : DNO` thêm `"tren_nhe": True` (công tắc; false = như cũ). Không đổi JSON.
An toàn: chỉ cho cửa đặt dùng `bom_chac` (bom CHẮC rơi ô đang đứng, có tính phím đang giữ + trôi) như nhịp đủ đã làm; cửa sống còn (`_duyet_sau`, `thu_loi`, `_chen_duoc`) không đổi.
Mã băm tắt ba công tắc không đổi theo cách dựng (đồng hồ cố định không có nhịp nhẹ có `tha`); đã chạy lại, xem mục 3.
Đáng lo: trận thật CHƯA từng bấm quả múa / farm từ đường cột (thân lấn 13 px sang cột bên lúc bấm); diễn tập dùng đồng hồ tăng dần (có nhịp hoãn) nhưng CHƯA đếm số lần nhánh mới thật sự chạy trong diễn tập.

### 3. Số tự kiểm (bản sao đã vá `agent_v2/cay/` = nao_pro + nao + mon chép từ HEAD, cham / do_dac là link; `chay_kiem.sh`, `chay_kiem2.sh`)
- Bàn tay `cay/nao_pro/kiem_pro.py --ban-tay` (qua nang.sh): **282 ĐẠT, 0 SAI, "ĐẠT HẾT"**.
- Diễn tập `NAO_CU=cay dien_tap_dinh.py` 1004 1005 / 1012 1013 / 1018 1019: dính 0, hết đường 0, văng 0 cả ba.
- Cảnh (`canh_cay.py`, 5 s): 232433 từ 92 phim_tre 1–3: 0 / 0; 060749 từ 152 phim_tre 1–3: 0 / 0; 060749 từ 62 phim_tre 2, 3: 0 / 0;
  060749 từ 62 phim_tre 1: dính 65,921 ô (12, 2) "rình gốc sắp nổ" = ca biết trước (lượt 3 mục a), không thêm ca mới.
- Mã băm (012959, 7.746 nhịp): tắt ba công tắc `a4e275d66e667464`; tắt diem_nua_o `7803fbdc1cfb2a72`. Đều trùng.
- Phát lại 3 trận lô 21 + 3 trận lô 22 (bản HEAD, đồng hồ cố định; `t_l21_mac.txt`, `t_mac_dinh.txt`): nhịp muốn đi nửa ô 31,2 / 35,9 / 28,3 % và 32,8 / 35,8 / 34,2 %;
  vòng xong 11 / 10 / 10 và 8 / 7 / 10; Space 190 / 167 / 180 và 166 / 156 / 158; hết đường 0 cả 6. Bản vá không đổi các số này (đồng hồ cố định không có nhịp nhẹ có quả hoãn);
  số của bản vá là bảng "phát lại như trận thật" ở mục 1.

### 4. Việc 3 (tăng thời gian đi nửa ô): CHƯA làm (hết ngân sách sau chẩn đoán + bản vá). Số để làm tiếp
- Nhịp não muốn đi nửa ô (phát lại quỹ đạo lô 22): 32,8 / 35,8 / 34,2 %; tắt ca_duong 25,0 / 25,0 / 25,5; tắt vong_mem 22,0 / 24,7 / 20,5; tắt mot_cot 31,9 / 34,4 / 33,1;
  tắt cả ba 16,3 / 16,5 / 14,5. Quỹ đạo lô 21 (bản hiện tại): 31,2 / 35,9 / 28,3.
- Lý do không đi tính theo NHỊP (không theo lần ghi; 122046 mặc định): het_lan 1900, di_vong 1210, hai_tia 1146, lich_no 911, co_vong 806, noi_giua 472, lay_mon 343, cho_hep 328.
  Lô 21 quỹ đạo: het_lan 1863 / 2313 / 2230, hai_tia 1466 / 1109 / 1391, di_vong 1101 / 871 / 761, noi_giua 919 / 800 / 620.
- Gợi ý (chưa thử): het_lan = 3 ô nhìn trước (`nhin` 3) phải trống làn bên → thử "đi trên đường tới ô trước chỗ bị chặn rồi mới về" (nhin 2 + về giữa ở ô cuối);
  hai_tia: cửa `dung_xa` 1 s của sửa lượt 2 (cột mình + cột bên cùng có tia trong quãng + 1 s) có thể rộng; noi_giua: `noi_du` 0,1 s.
  Nên làm SAU khi lô 23 (có bản vá) cho số bom thật: bản vá đổi quỹ đạo, lý do sẽ đổi theo.

### 5. Còn lo / việc dở (thứ tự ưu tiên)
1. Claude chính duyệt + áp `vong2_tren_nhe.patch` (ngoài danh sách hàm), cho Codex soi, đánh lô 23: đo quả múa trên đường cột, bom / phút pha farm và đánh, gốc nối, vòng 2 quả.
2. Việc 3 (mục 4). 3. Farm chậm: tách thêm sau lô 23 (nếu còn chậm khi đã bấm được trên đường cột).

## SAU LÔ 23 · 22/12 ~13:05–13:35 · agent Opus · chẩn đoán dính 1 + hết đường 4 (não 6e999b3)
Script: `/private/tmp/claude-501/s/457364351353/scratchpad/agent_l23/` (`xem.py` in cửa sổ bản ghi; `phat.py` phát lại quyết định, quỹ đạo cố định, `TRAN_DAT=-1` có hoãn như trận thật,
`DBG=giây` in khoảng nguy / lịch quanh thân; `tach.sh` tách công tắc; `canh_l23.py` + `canh.sh` cảnh khép kín theo bản não (`cay_69a8198`, `cay_42370f0` = git archive)).
**KẾT LUẬN: cả 4 lần hết đường và lần dính đều do cơ chế CŨ, không do gói nới luật / tren_nhe. KHÔNG sửa code (chỗ gây ra nằm ở file cấm). Cây làm việc không đổi.**

### 1. Từng lần
| Lần | Thân lúc quyết | Nguồn nguy làm hết đường | Gói mới? |
|---|---|---|---|
| 125856 g58,14 | ô 169 (4,11), vừa rời tư thế Đinh lướt (−8, +15,3), đang đi LÊN giữa cột 4 (lệch ngang +0,4), việc múa | **Đinh của mình nằm trên sàn ở (4,11)** (Đinh lướt bấm 56,68, Đinh hiện 56,83, không có bóng theo → `xit:qua_lau` 58,00; Đinh nằm tới hết trận). Máy đứng sát Đinh → `cua_pro` thêm khoảng `dinh_ke` (now → now+0,95) trên cả hàng 11 + cột 4 (`mon_danh.doc`: `phu(i)` theo sức MÌNH) → mọi ô với tới đều "nổ ngay" | Không. Việc "dinh" thoát sớm khỏi `_huong_diem`. Dùng khiên cứu (con 0,03) |
| 125856 g108,14 | ô 173 (8,11), đường cột phía +1 (lệch +16,1), đứng lắc dọc chờ tia hàng 10 (bom 192) tắt để lên 158, việc múa | **cùng Đinh (4,11)**: `dinh_ke` cả hàng 11 (171–175: 0,03 → 0,88 s) + tia thật hàng 10 → hết đường | Không. Bản 69a8198 cũng hết đường ở cảnh khép kín (108,16 / 108,35). Không dính |
| 125856 g146,15 + **DÍNH 146,28** | ô 175 (10,11) GIỮA ô (nửa ô không bật: hai_tia / lich_no / di_vong), việc chờ 175 `thu_loi` rồi múa 190 `khong_co_o_tru` | **cùng Đinh (4,11)**: `dinh_ke` hàng 11 (174–177). Tia THẬT: hàng 12 (bom 250 = quả nối vòng 1 của mình ở 188, sức 8) tới ~146,6; cột 9 + hàng 10 (bom 247) từ 146,2. `_cuu_nguy` (nao/viec.py) chọn điểm "ít tia nhất" = kẽ dưới (cx, cy+8,5), coi khoảng GIẢ ĐỊNH `dinh_ke` như tia thật → đi XUỐNG vào tia thật hàng 12: lệch +8,3 chồng 234 → trôi tới +11,0 chồng 320 → dính | Không. Đứng yên giữa 175 là sống (máy không thả lên Đinh; S = 0 ở tâm suốt quãng). 69a8198 cảnh khép kín cũng hết đường 146,14 / 146,16 |
| 125542 g116,32 | ô 104 (14,6) giữa cột 14, sau vòng 2 quả (132, 133), việc chờ / múa lên 89 | Máy thả bom 216 (sức 3) ở 89 (14,5) đúng lúc → túi {104, 119} kín: 103 tia chuỗi của mình (0,04–3,8 s), 119 → 118 / 134 đang cháy, 104 nổ sau 2,88 s. Hết đường THẬT (máy khoá). Lò xo nhảy qua 74 | Không. 69a8198 + tắt 4 công tắc cảnh khép kín từ 114: hết đường 116,32 (phim_tre 2, 3); 6e999b3: 0 |

### 2. Số tách
- **Phát lại có hoãn** (`TRAN_DAT=-1`, quỹ đạo cố định; Space · hết đường), 125542 / 125856 / 130210:
  | Bản | Space | hết đường |
  |---|---|---|
  | 6e999b3 mặc định | 151 / 127 / 123 | 1 / 3 / 0 (116,32; 58,14 108,14 146,15) — khớp trận thật từng giây |
  | tắt tren_nhe (= 42370f0, cùng số) | 144 / 115 / 105 | 1 / 3 / 0 |
  | tắt ca_duong | 153 / 128 / 122 | như trên |
  | tắt vong_mem | 150 / 127 / 117 | như trên |
  | tắt mot_cot | 154 / 128 / 122 | như trên |
  | tắt ba | 156 / 129 / 117 | như trên |
  | tắt ba + tren_nhe (= 69a8198, cùng số) | 153 / 120 / 110 | như trên |
  Trận thật bấm Space 149 / 137 / 136. tren_nhe: +7 / +12 / +18 Space so với tắt, không thêm hết đường.
- **Cảnh khép kín** (`canh.py`, dài 6 s, phim_tre 1–3; 125856 từ 54, 56, 105, 106,5, 142, 144; 125542 từ 112, 114):
  6e999b3 = tắt tren_nhe = 42370f0 (y hệt): hết đường 56,84 ×2 (Đinh), 108,14 ×1, 146,14 ×3; dính 58,18 ×1 (ô (8,11), cứu nguy, Đinh); 125542: 0.
  69a8198 = tắt bốn công tắc (y hệt): hết đường 56,84 ×3, 58,87, 108,16, 108,35, 146,14, 146,16, 116,32 ×2; **dính 2** (58,22 ô (9,11); 61,29 ô (4,12)), đều cứu nguy cạnh Đinh.
  → Bản cũ gặp NHIỀU hơn, không ít hơn.

### 3. Nguyên nhân gốc (bản cũ cũng có) + đề xuất cho Claude chính (file cấm, tôi KHÔNG sửa)
1. **Đinh lướt bỏ dở sau khi Đinh đã nằm trên sàn** (`mon/don_no.py` ~212 `qua_lau`): 125856 Đinh (4,11) nằm từ 56,83 tới hết trận (~75 s). Mỗi lần máy đứng sát, cả hàng 11 + cột 4 thành "nổ ngay" → cả 3 hết đường + dính của trận này. Đề xuất: đặt Đinh rồi thì không bỏ (hoặc tự thả bóng lên Đinh lúc an toàn để dọn), hoặc nhớ ô Đinh để tránh đứng trong hàng / cột của nó khi có máy gần.
2. **Thước `dinh_ke`** (`mon_danh.doc` ~487, `cua_pro` 246): khoảng bắt đầu NGAY (không có giờ báo trước), tầm theo sức MÌNH (8) chứ không theo sức máy đứng sát. Đúng là có thể xảy ra, nhưng làm não "hết đường" ở cách 4–6 ô.
3. **`_cuu_nguy` (nao/viec.py, NaoPro._cuu_nguy) coi nguy GIẢ ĐỊNH ngang tia THẬT**: g146,15 rời chỗ chỉ bị nguy giả định để đi vào tia thật → dính. Đề xuất: khi điểm đang đứng chỉ có khoảng `dinh_ke` (nguồn −3) thì không đổi sang điểm có tia thật; hoặc chấm tia thật nặng hơn.
4. 125542 g116,32 là máy khoá thật (đã có Lò xo cứu). Không đề xuất.
"Chắc chắn và rẻ" trong danh sách hàm được sửa: không có (nguồn nằm ở mon/, mon_danh.py, cua_pro.py, nao/viec.py, `NaoPro._cuu_nguy`, đều ngoài danh sách).

### 4. Ca bàn tay mới: KHÔNG thêm (không sửa lỗi nào của gói mới).

### 5. Tự kiểm trên bản cuối (= 6e999b3, cây làm việc không đổi; `agent_l23/kiem.sh`)
- Bàn tay `do_dac/nang.sh PY -u nao_pro/kiem_pro.py --ban-tay`: **282 ĐẠT, 0 SAI**.
- Diễn tập `dien_tap_dinh.py` 1004 1005 / 1012 1013 / 1018 1019: dính 0, hết đường 0, văng 0 cả ba.
- Cảnh (`canh_head.py`, 5 s): 232433 từ 92 phim_tre 1–3: 0 / 0; 060749 từ 152 phim_tre 1–3: 0 / 0; 060749 từ 62 phim_tre 2, 3: 0 / 0; 060749 từ 62 phim_tre 1: dính 65,921 ô (12, 2) = ca biết trước.
- Mã băm (012959, 7.746 nhịp): tắt ba công tắc + tắt tren_nhe `a4e275d66e667464`; tắt diem_nua_o `7803fbdc1cfb2a72`. Đều trùng.
- Phát lại có hoãn 3 trận lô 23: mục 2.

### 6. Còn lo
1. Lô 24 vẫn có thể gặp lại cùng cơ chế (Đinh lướt bỏ dở → Đinh nằm sàn). Lô 22: Đinh lướt xịt 13 / 17 lần (nhiều lần nhip_tho, dich_di_mat); lô 23: 6 / 8 (1 lần qua_lau sau khi Đinh đã nằm sàn). Cần Claude chính quyết mục 3.1–3.3.
2. Phát lại quỹ đạo cố định không trả lời được "gói mới có đưa thân tới chỗ đó không"; cảnh khép kín trả lời được cho 4 lần này (bản cũ cũng tới), nhưng mỗi cảnh chỉ 6 s.

## VÒNG 3 (22/12 ~15:26–16:40, agent Opus, đề `tai_lieu/de_bai/agent_noi_luat_vong3.md`; bản gốc 3e840e1; CHƯA commit)
Script: `/private/tmp/claude-501/s/457364351353/scratchpad/agent_v3/` (`do_ly.py` = phát lại có hoãn `TRAN_DAT=-1`, quỹ đạo cố định, gắn NHÃN lý do cho từng nhịp rồi cộng GIÂY theo
đúng mẫu thước `cham/do_buoc2.py` dòng 0 (pha đánh, đi nửa ô được); `kiem.sh` tự kiểm; `k*.sh` các lượt chạy). Giữa chừng Claude chính báo lô 24 nối tụt: việc 5 BỎ, mọi sửa phải đo vòng xong / lo_gio không tụt.

### Việc 1 · tên lối thoát im lặng + bảng giây theo lý do
- Code: `_dnc_ghi(..., lang="")` ghi sự kiện MỚI `pro_duong_lang vi=<tên>` (thưa: mỗi tên mỗi ô 1 lần / ghi_cach); `pro_duong_khong` / `pro_duong_roi` giữ y hệt (ca bàn tay đếm chúng).
  Tên trong `_huong_diem`: `viec_loai`, `lech`, `farm_tat`, `dung_tat`, `dung_viec`, `dung_ban` (đứng chờ ở ô CHƯA sạch), `khong_quang`, `truc_tat`, `dang_chay_doc` / `dang_chay_ngang`.
- Nhãn trong phát lại (`do_ly.py`): lý do cuối cùng của `_huong_diem`; `muon:<làn>_<vao|tren>:<can|chay>` = não TRẢ hướng (muốn nửa ô) mà thân (quỹ đạo cũ) chưa trên đường thước;
  `chot:<ly>` = `_diem_chot_huong` đổi hướng; `ngoai:<việc>` = nhịp `_huong_diem` không được gọi (`_huong0` rẽ nhánh trước: canh trong ô nối, chạm...); nhịp nhẹ mang nhãn nhịp trước.
- **Lô 23 (125542 125856 130210), 3e840e1 + tên** (= tắt 2 công tắc mới; mẫu 385,7 s, trên đường 115,2 s = 29,9 %, ngoài 270,5 s; não muốn nửa ô 31,9 % thời gian mẫu):

| Nhãn (ngoài đường) | giây | % ngoài |
|---|---|---|
| muon (não muốn, thân chưa lên) | 55,6 | 20,6 |
| · trong đó vào làn: cot_vao:can 19,5 · hang_vao:can 11,5 · cot_vao:chay 8,3 · hang_vao:chay 5,8 | 45,1 | 16,7 |
| · não coi đang trên làn mà thước không tính (cot_tren 7,2 · hang_tren 4,2: cắt ngang / lệch quỹ đạo cũ) | 11,4 | 4,2 |
| noi_giua | 47,1 | 17,4 |
| hai_tia | 38,4 | 14,2 |
| het_lan | 30,1 | 11,1 |
| co_vong | 28,6 | 10,6 |
| lich_no | 20,3 | 7,5 |
| di_vong | 17,1 | 6,3 |
| ngoai:noi (đứng canh trong ô nối, `_huong0`) | 10,3 | 3,8 |
| viec_loai 7,2 · dung_ban 3,6 · lay_mon 3,3 · cho_hep 1,6 · dung_viec 1,6 · ngoai:cham 1,5 · lech 1,2 · khác < 1 | ~20 | ~7 |

  Lô 22 (122046 122353 122709) gần y hệt: muon 57,6 · noi_giua 40,5 · hai_tia 37,2 · co_vong 26,9 · het_lan 26,4 · lich_no 19,1 · di_vong 15,7 · ngoai:noi 9,9 (ngoài 255,4 s).
  → Nhóm "không lý do" 76 s của bản phân tích = ~45 s ĐANG VÀO LÀN + ~11 s não đã coi trên làn + ~20 s lối im lặng (viec_loai, ngoai:noi, dung_ban...). `dang_chay` ~0 (ca_duong bật thì luôn được căn).
  → Vòng nối (noi_giua + co_vong + ngoai:noi) = 86 s = 32 % phần ngoài: LỚN NHẤT, nhưng việc 5 đã bỏ (nối tụt ở lô 24). Không gỡ vòng nối thì trần > 75 % không với tới bằng các việc 2–4.

### Việc 2 · góc khi rẽ: KHÔNG sửa code (đã có sẵn)
- Chạy bàn tay (`vet_goc.py`: dọc cột 5 trên làn +17 rồi rẽ phải): vào ô rẽ ở (+15,9; −19), `lan_ngang_diem` nhận làn hàng 8,5 → thân đi xuống tới (+18,6; +4,7) rồi sang phải ở lệch xuống 7,4 = đúng GÓC, cả đoạn ngang trên đường hàng.
  Ngang → dọc cũng vậy (vào ô rẽ ở mép −20 là đã ở làn trái). Góc hỏng chỉ khi làn hàng bị bác (hai_tia / het_lan / lich_no) hoặc `tre_re` (múa / nối hẹn giờ, đi xuống 8,5 làm trễ ô đầu) — lần rẽ trong bàn tay có 1 nhịp `di_vong` vì `tre_re`.
- "Đứng ở góc": dải lắc [6,6 .. 12] chỉ rộng ~5 px, trôi 9 px là sang hàng dưới (ô bom đổi ở +16): KHÔNG làm (rủi ro, thước đứng hiện đã tính đứng lắc trên làn cột là trên đường).

### Việc 3 · tia theo giờ (`dno.tia_that`, BẬT) + `dno.tia_gan` (TẮT)
- `duong_nc._vet_gio` (MỚI): như `_vet_lan` nhưng cắt cửa sổ [now, den] theo giờ bắt đầu / tắt của từng đợt tia; mỗi khúc chỉ cộng chồng các tia CÓ MẶT trong khúc, ở chỗ thân có thể ở
  (trục chạy: từ chỗ đứng tới tối đa tốc cao × thời gian + trôi, không quá cuối quãng; trục lệch: cả căn + trôi + phanh như cũ). Thước `nua_o.dinh` (256 / 316) KHÔNG đổi.
  `duong_nc._cung_luc` (MỚI): luật cửa sổ "cột mình + cột bên cùng có tia trong dung_xa" (hai_tia) chỉ bác khi hai khoảng giờ CHỒNG NHAU.
  Dùng ở `lan_doc_diem`, `lan_ngang_diem`, `diem_dung` (`tg`), `_huong_diem` truyền `tg`.
- `tia_gan` (TẮT): bỏ chỗ thân CHẮC đã qua (gần nhất = 0,9 v × (t − tre_p95 − nhip_dai − giờ căn)). Lượt đầu tôi để BẬT → bàn tay SAI 3 ca cũ: "Làn · Hai hàng kề nổ lệch 220 ms" (98 / 113 có lúc
  cùng cháy, ca đòi bỏ làn), "Làn · Chạy phải về phía 98 sắp nổ thì bỏ căn", "ĐIỀU 3 mot_cot ô 64 / 79 nhích ra 19–20" (bàn tay đồng hồ đứng yên: ca đòi bác theo cả cửa sổ). Bỏ luật cửa sổ hẳn
  thì SAI thêm "thoát: cột bên (4) cũng sắp nổ" (hai cột cùng cháy từ 0,86 s) → thay bằng `_cung_luc`. Thu hẹp trục lệch sau lúc căn xong cũng làm SAI "hai hàng kề" → bỏ.
  Ca cũ không sửa (đề bài) nên `tia_gan` để TẮT; muốn bật thì Claude chính duyệt đổi 3 ca trên (luật: hai đợt không cùng lúc / thân đã qua thì không cộng).
### Việc 4 · `dno.het_gan` (TẮT)
- Làn bên / hàng dưới chỉ đòi trống ở ô đang đứng + ô kế (nhìn 2 thay `nhin` 3); nơi gọi truyền `nhin` (`lan_doc_diem`, `lan_ngang_diem` thêm tham số `nhin`).
  Bật thì SAI 3 ca cũ vốn đòi về giữa TRƯỚC 1 ô: "đường nâng cao 1c", "Làn · Đang thoát có ô chéo thứ ba bị bịt thì về tâm", "điểm nửa ô · thùng chặn hai làn bên ở hàng 7". → TẮT, chờ duyệt.
  Bàn tay mới: khi bật, thân về tới lệch ≤ 8,5 px trước ô chặn (như `chon_huong` cũ, phần còn lại game trượt), không lấn vào ô chặn.
### Việc 5 · BỎ (Claude chính, nối tụt lô 24).

### Diff theo file : hàm
- `nao_pro/nao_pro.py` : `_dnc_ghi` (tham số `lang`, sự kiện `pro_duong_lang`; thuộc tính lớp `_dnc_lang`); `_huong_diem` (tên lối im lặng; `tg`, `nhin` truyền xuống `diem_dung` / `lan_doc_diem` / `lan_ngang_diem`).
- `nao_pro/duong_nc.py` : `DNO` + `tia_that` (True), `tia_gan` (False), `het_gan` (False); MỚI `_cung_luc`, `_vet_gio`; `lan_doc_diem` (`tg`), `lan_ngang_diem` (`nhin`, `tg`), `diem_dung` (`tg`).
- `nao_pro/kiem_pro.py` : MỚI `kiem_vong3` (3 ca) + 1 dòng gọi trong `--ban-tay`. Ca cũ không đổi. `thong_so_pro.json`: không đổi (khoá mới có mặc định trong DNO).

### Số tự kiểm (bản cuối)
- Bàn tay `do_dac/nang.sh PY -u nao_pro/kiem_pro.py --ban-tay`: **292 ĐẠT / 0 SAI** (289 cũ + 3 ca `kiem_vong3`). Ca mới khi tắt công tắc (= 3e840e1): ca #3 tia_that và #4 het_gan ra kết quả cũ (b = None) đúng như ca đòi.
- Diễn tập `cd nao_pro/do && PY dien_tap_dinh.py` 1004 1005 / 1012 1013 / 1018 1019: dính 0, hết đường 0, văng 0 cả ba.
- Cảnh (`agent_l23/canh_head.py`): 232433 g92, 060749 g62 / g152, phim_tre 1–3: 9 / 9 sạch.
- `canh.py 060434 --buoc 3 --dai 5` (51 cảnh): dính 0, hết đường 0. `tre.py tran 060434 --khong-tre --giay 30`: dính 0, hết đường 0 (quả 39).
- Mã băm 012959 (`agent_sua2/dem_noi.py`, CHI_BAM): tắt `tia_that` + `het_gan` = **9fad370e7a640e38** = 3e840e1 (đo trên git 3e840e1 trước khi sửa); tắt diem_nua_o = **7803fbdc1cfb2a72**. Đều trùng.
- Phát lại có hoãn (`do_ly.py`, `TRAN_DAT=-1`, quỹ đạo cũ; "muốn nửa ô" = % giây mẫu thước dòng 0 mà `_huong_diem` trả hướng):

| | lô 23: muốn nửa ô | vòng xong | lo_gio | Space | hết đường | lô 22: muốn nửa ô | vòng xong | lo_gio | Space | hết đường |
|---|---|---|---|---|---|---|---|---|---|---|
| 3e840e1 (tắt mới) | 31,9 % | 11/6/4 = 21 | 35 | 394 | 1/3/0 | 34,4 % | 10/8/10 = 28 | 39 | 430 | 0 |
| bản cuối (mặc định) | 32,4 % | 21 | 35 | 394 | 1/3/0 (cùng giây) | 34,8 % | 28 | 39 | 430 | 0 |
| + tia_gan + het_gan (CHƯA bật, 6 ca cũ SAI) | 34,2 % | 22 | 34 | 393 | 1/3/0 | 37,0 % | 27 | 36 | 429 | 0 |

  Bản cuối: hai_tia 38,4 → 38,0 s, lich_no 20,3 → 19,9 (lô 23). Bật cả hai: hai_tia 33,3, het_lan 28,0, lich_no 19,3.
  Lượt đầu (bỏ hẳn luật cửa sổ + tia_gan + het_gan bật): lô 23 35,7 %, lô 22 37,8 %, NHƯNG bàn tay SAI 7 ca cũ, cảnh **060749 g152 phim_tre 2 DÍNH 156,288** (chạm Ghost nhốt, như lỗi cũ lượt 1)
  và **060434 hết đường 1** → đã lùi về bản cuối. Bật lại phải chạy lại cảnh.
  "Thời gian trên đường" thật KHÔNG đo được bằng phát lại (quỹ đạo cố định: 29,9 % / 32,7 % ở mọi bản). Quả cuối ≤ 0,35 s: chưa đo (do_ly không đếm).

### Điều còn lo / kết luận cho Claude chính
1. **Việc 3–4 trong giới hạn "ca cũ không sửa" chỉ thêm ~0,5 điểm % (phát lại).** Phần lợi thật (bỏ chỗ thân đã qua, nhìn 2 ô) trái 6 ca bàn tay cũ viết theo luật cửa sổ / về giữa trước 1 ô.
   Bật cả hai: +2,3 / +2,6 điểm trên phát lại, vòng xong 21 → 22 / 28 → 27, lo_gio 35 → 34 / 39 → 36 (không tụt rõ). Cần quyết: đổi 6 ca (danh sách ở Việc 3, 4) rồi bật, hay giữ.
2. **Trần**: vòng nối (noi_giua + co_vong + canh ô nối) 86 s = 32 % phần ngoài; vào làn 45 s = 17 %. Không gỡ vòng nối thì > 75 % không tới được; gỡ vòng nối thì đụng luật "nối không tụt".
3. `_vet_gio` với `tia_gan` tắt vẫn bảo thủ bằng `_vet_lan` ở trục chạy (thân có thể còn ở chỗ đứng); chỉ bỏ phần cộng chồng hai đợt KHÔNG cùng lúc. Chưa có trận thật.
### Việc dở (thứ tự)
1. Claude chính quyết đổi 6 ca cũ để bật `tia_gan` + `het_gan` (rồi chạy lại cảnh 060749 g152 pt2, 060434, phát lại vòng / quả cuối).
2. Đo quả cuối ≤ 0,35 s trên phát lại (thêm vào `do_ly.py`). 3. "Vào làn" 45 s: xem vì sao thân đi nhiều quãng ngắn từ tâm (run < 25 px) — có thể giữ làn qua các việc (không về tâm giữa hai việc). 4. Đứng ở góc: chưa làm (dải lắc hẹp).
