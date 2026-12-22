# Bàn giao · CHỖ TRÚ NỬA Ô (`nua_o.dno.tru`) vòng sửa theo soi #9, #10 · 22/12/2026 ~07:50

Lời người dùng (22/12, CHOT mục 4): "không cần y cũ, nó sẽ khác 1 tý, nó sẽ né bom khác hơn 1 tý vì giờ ô an toàn sẽ nhiều hơn nếu move nửa ô thế này".
Luật cứng duy nhất: không để dính. Thước nua_o giữ nguyên 256 / 316.
Bản gốc: HEAD b868251 của worktree (có cd53e51 = đi nửa ô vòng 2). Agent: Claude Opus, worktree `.claude/worktrees/agent-ada4f469728b0d265`, nhánh `worktree-agent-ada4f469728b0d265`. CHƯA commit.
Không đụng phần đi nửa ô (`_huong_diem`, `lan_doc_diem`, `lan_ngang_diem`, DNO trong `duong_nc.py`): Codex đang sửa ở cây chính.

## 1. Lỗi phải sửa (soi `20261222_diem_nua_o_soi1.md`)
- #9: bản cũ đổi lớp MỌI San (`cua._san`), nên chỗ trú vào cả sân thử thả / thử bịt / cửa đặt, nâng dư cửa thả (012959: vòng xong 6 → 2).
- #10: lái theo số ô chứ không theo nút trú (28 / 103 lần); đứng ở điểm trú sân vẫn coi là chưa sạch nên nhịp sau tìm đường né (đi qua lại); không tính trôi theo phím đang giữ,
  phanh khi tới, lắc quanh điểm (ca dựng: trôi lên 20 ms chồng 332,6 px²; từ tâm chồng 348,3).

## 2. Cách làm mới (nao_pro/nao_pro.py, chỉ khối "CHỖ TRÚ NỬA Ô" + 4 chỗ gọi)
1. **Chỉ sân CHÍNH có chỗ trú.** `_boc_tru` bọc `cua.moi_nhip` của thể hiện: sân vừa dựng đổi sang lớp `_lop_tru` (ghi đè `tim2`, không còn ghi đè `tim`).
   Sân thử thả, thử bịt, cửa đặt, sân gấp đều dựng mới bằng `cua._san` nên không bao giờ có chỗ trú. `_them_tru` chỉ thêm khi gọi từ đúng `cua.san`,
   đúng chỗ thân và giờ của nhịp (bản sao `san_them`, `duyet_dung`, `giu_nem`, `duyet_di` không thêm).
2. **Chỉ để NÉ.** `_them_tru` chỉ chạy khi thân KHÔNG đứng chỗ sạch, không ở chế độ dữ liệu cũ. Chỗ trú vào kq khi tới sớm hơn mọi ô sạch ít nhất `tru_som` (0,06 s),
   hoặc đang trú đúng ô đó, hoặc kq không còn ô sạch nào sau lượt "chờ trong vùng" (`cho = 9`; lượt đầu rỗng thì để viec.quyet tìm lại như cũ).
   `_chon` **rút chỗ trú ra khỏi kq trước khi chọn việc** (`_cat_tru`: trả giờ / khoá cũ), nên nối, múa, đòn, chờ nối không thấy nó. Chọn xong, `_chon_tru` chỉ thay
   khi việc chọn được là "cho" (không phải "rút đường chắc" / "rình gốc") và chỗ trú tới sớm hơn ô đó >= `tru_som`, hoặc nhịp trước đang trú ở đó (giữ, không đi qua lại).
   Rút ra mà kq rỗng (ngoài chỗ trú hết lối): `_chi_tru` trú luôn.
3. **Lái theo đúng nút.** `_la_tru`: đường phải là 1 bước, đúng ô và đúng giờ tới của nút trú (khoá ô * 16 + 15). Đường thường tới cùng ô thì đi như cũ.
4. **Duyệt đường tới + vùng đứng** (`_tim_tru`), ô đang đứng và 4 ô kề, có lịch tia mà đợt đầu tới trong `tru_xa` (1,0 s); ô dưới sạch hẳn, đi được, không bom;
   không máy nào cách P dưới `tru_may` (120 px). P = (tâm x, tâm y + `tru_dy` 12).
   - Vùng đứng R: x trong P ± (trôi + 1,5), y từ P − 1 tới P + 2 × trôi + `tru_lac` (3), trôi = v × `dnc.tre_p95` (0,0285 s → 9,1 px ở tốc 10). Thân (không nới) trong R chỉ chạm ô đi được;
     thước `nua_o.dinh` ở mọi mốc đổi độ dốc của R (`duong_nc._moc`) với MỌI đợt tia đã biết của các ô thân (nới sai số) có thể chạm → đứng tới hết tia.
   - Đường tới: thân còn trôi theo phím đang giữ (`cua.diem_toi(x, y, giu, tre_p95)`, vật cản chặn thì dừng), rồi chữ L (dọc trước / ngang trước) tới P, `San.doan` không chạm;
     chạy ngang ở lệch xuống thì cả đường lệch thêm trôi px cũng phải không chạm. Thân (cả sau quãng trôi) đã trong R: tới ngay, chỉ duyệt quãng trôi.
5. **Đứng = lắc dọc, luôn giữ một phím** (`_huong_tru`, CHOT mục 5): đang lên thì đổi xuống khi còn cách P trôi px (trôi hết vẫn >= P); đang xuống thì đổi lên khi quá P + trôi + `tru_lac`.
   Ở tốc 10 vùng lắc tràn xuống ô dưới (sạch): thân qua ranh là đứng chỗ sạch, não đi tiếp như thường. Lệch ngang quá vùng đứng mới kéo ngang lại.
6. **Cửa `duyet_di`** (`_duyet_di_tru`, bọc ở thể hiện): bác vì "het_duong_lui" mà từ chỗ sắp tới, giữ phím đó, vẫn tới được ĐÚNG chỗ trú đã chọn nhịp này (qua `_tim_tru`) thì cho.
   Bác "cham_tia" / "o_cam" giữ nguyên.
7. Sự kiện `pro_tru` (gio, o, moi = lần chọn mới, ly, toi, cu = giờ tới ô cũ đã chọn | None, px, h): lần chọn mới luôn ghi, còn lại tối đa 1 / 0,5 s.

## 3. File : hàm
- `nao_pro/nao_pro.py`: `_lop_tru` (ghi đè tim2), `_TRU` (mặc định số), `NaoPro._boc_tru` (bọc moi_nhip + duyet_di thay cho bọc `_san`), MỚI `_tim_tru`, `_them_tru` (viết lại),
  MỚI `_dat_tru`, `_cat_tru`, `_tot_tru`, `_chi_tru`, `_chon_tru`, `_la_tru`, `_duyet_di_tru`, `_sau_tru`; `_huong_tru`, `_ghi_tru` (viết lại).
  Chỗ gọi: `quyet` (đầu nhịp xoá `_tru_chon`; cuối nhịp `_sau_tru` khi bật), `_chon` (đầu: `_cat_tru` / `_chi_tru`; cuối, trước `self.dang`: `_chon_tru`), `_huong0` (`_la_tru`).
- `nao_pro/thong_so_pro.json`: `nua_o.dno` thêm `tru_dy`, `tru_som`, `tru_xa`, `tru_may`, `tru_lac`, `_tru` (chú thích); `tru` đổi `false` → `true` (mục 5).
- `nao_pro/kiem_pro.py`: MỚI `kiem_tru_nua_o` + 1 dòng gọi trong `--ban-tay`. Ca cũ không sửa.

## 4. Tự kiểm (số thật, máy đang chạy chung với Codex)
- Ca mới `kiem_tru_nua_o` (đồng hồ máy cố định, trận dựng có trễ phím 28,5 ms, dính = luật game >= 316 px²): ĐẠT 6 / 6 trên bản sửa; trên bản gốc bật tru SAI cả 5 ca (a)-(e):
  (a) tia hàng mình, ô dưới sạch: bản sửa chọn trú (5,6), không dính, còn ở hàng 6 thì chỉ ở (5,6) lệch xuống >= 10 px; gốc không chọn trú.
  (b) ô chéo dưới (4,7) cũng có tia: bản sửa không trú (vùng đứng chạm nó); gốc trú (chỉ thử đúng điểm P).
  (c) đứng ở +12 lúc tia đang cháy, giữ LÊN: bản sửa không trú (trôi lên 9 px là 448 px²); gốc trú. Giữ XUỐNG: vẫn là chỗ trú hợp lệ.
  (d) bom (8,6) còn ~0,4 s, quả định thả ở ô đang đứng: bản sửa duyet_dat / duyet_don bật = tắt, sân thử thả không có nút trú; gốc dư duyet_don 0,054 → 0,121 s, sân thử thả có 2 nút trú.
  (e) đứng ở điểm trú lúc tia đang cháy: bản sửa mọi nhịp còn ở (5,6) đích là chỗ trú, không dính; gốc đích chạy sang ô 23 (đi nơi khác), nhịp đầu đã chồng 39 px² (không dính).
- Bàn tay đầy đủ `do_dac/nang.sh ... nao_pro/kiem_pro.py --ban-tay` (cần `do_dac/ban_ghi/` cho bàn cảnh; worktree đã nối tắt từng file vào thư mục đó, thư mục nằm trong .gitignore):
  JSON `tru` = false: 244 ĐẠT, 0 SAI, exit 0; JSON `tru` = true (mặc định mới): 244 ĐẠT, 0 SAI, exit 0. Bản gốc cùng máy: 225 ĐẠT, 0 SAI rồi văng ở bàn cảnh vì thiếu bản ghi (trước khi nối tắt).
  Lần chạy đầu (trước khi cố định đồng hồ trong ca mới) ca (a), (c), (e) SAI do ngân sách giờ của não bị cắt theo tải máy (não chọn "múa" thay "cho"): đã sửa ca (đồng hồ cố định như kiem_v3, không bom trong tay),
  và (c) dùng `_tim_tru` cho vế "giữ xuống" (giữ xuống thì tới ô dưới chỉ chậm hơn 0,028 s, dưới `tru_som`, nên kq không có chỗ trú: đúng ý).
- Ca cũ chỗ trú trong `kiem_diem_nua_o` (8 a-e): ĐẠT cả 5.
- 2 cảnh 060749 giây 62,0 và 152,0 (`Canh.chay(giay, dai=5)`), phim_tre 1, 2, 3, tru bật / tắt: phim_tre 1 và 2: dính 0, hết đường 0 cả bật lẫn tắt.
  phim_tre 3 giây 62,0: dính 1 lần (65,92, việc nhặt) ở CẢ bật lẫn tắt (không do chỗ trú; bàn giao trước ghi 0 trên bản cũ hơn: chưa xét). Bật chạy lại trên code chốt: y hệt.
- Phát lại lô 20 (012645, 012959, 013149; `dem_dno.py` của agent trước, chép sang scratchpad `agent_tru/dem_tru.py`, `--dong-ho`: đồng hồ máy cố định + gieo hạt; thân theo vết cũ nên chỉ đếm QUYẾT ĐỊNH):
  - TẮT tru: mã băm quyết định bản sửa = bản gốc HEAD cả 3 trận: 876b5311ab33 / e5a221c6f323 / 383f2329cd6a (sự kiện b518d9022dda / 235a2fbce216 / 67e2275b4093).
  - BẬT tru: vòng xong 7 / 6 / 8 = 21, y như tắt (7 / 6 / 8); pro_vong theo lý do y hệt tắt; hết đường 0 / 0 / 0. Chọn chỗ trú (lần mới) 1 / 1 / 2;
    chỗ trú tới sớm hơn ô "cho" đã chọn 0,224 / 0,917 / 0,355 và 0,513 s. (Bản gốc bật: 45 / 25 / 48 dòng pro_tru, vòng xong 20 → 14; soi #9: 012959 6 → 2.)
  - Nhịp tính p50 / p99 (ms, máy chạy chung): bật 5,11 / 13,03 · 4,44 / 10,52 · 4,46 / 10,44; tắt 5,10 / 12,72 · 4,33 / 10,31 · 4,42 / 10,48.
- Trận giả `thu_dno.py` của agent trước (chưa thẩm định; máy đứng yên, không va chạm, không trễ phím; 30 s, hạt 7 và 11, 2 bàn):
  bản sửa bật = tắt y hệt: bom 25 / 31 / 26 / 31, vòng xong 4 + 4 + 2 + 2 = 12, dính 0, hết đường 0; `pro_tru` 0 cả 4 lượt (chỗ trú không được chọn lần nào).
  Bản gốc bật tru: bom 28 / 27 / 30 / 33, vòng xong 1 + 1 + 1 + 1 = 4, dính 0.

## 5. Mặc định và điều còn lo
- `tru` để BẬT (theo luật đề bài: mọi kiểm sạch, vòng xong bật = tắt ở cả phát lại lẫn trận giả). Nhưng chỗ trú được chọn RẤT ÍT (4 lần / 3 trận phát lại, 0 ở trận giả):
  lợi thật chưa đo được, chỉ biết không hại theo các phép đo trên. Cần lô thật A / B để thấy nó có ích không; tắt lại = `nua_o.dno.tru` false (y hệt bản trước, đã kiểm mã băm).
- Ở tốc 10, lắc dọc theo p95 trôi luôn tràn xuống ô dưới, nên "trú" thực chất là lối xuống ô dưới đi sớm hơn / lối ngang ở lệch xuống mà đường theo ô không thấy;
  đứng lâu ở hẳn trong ô có tia chỉ xảy ra khi trôi nhỏ. Muốn đứng hẳn ở +12 phải dùng trôi trung vị (2,7 px) thay p95: chưa làm (luật cứng không dính).
- Vùng đứng xét MỌI đợt tia đã biết trên các ô có thể chạm, kể cả đợt rất xa sau đó: an toàn nhưng bác nhiều chỗ trú.
- Chỗ trú không biết bom MỚI (máy thả): nhịp sau tính lại; có máy cách P dưới 120 px thì không trú.
- Trận dựng của ca mới không có va chạm, máy đứng yên; trễ phím mô hình theo p95, chưa đo riêng cho đảo chiều dọc.
- Chưa có lô thật.
