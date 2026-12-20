# Đề bài bước 1 · Tool phân tích địch ("sổ địch") · viết 20/12/2026 ~09:00

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md). Người làm: 1 agent Fable 5.2 high (tư duy + code). Người soi: Codex. **Bước này CHỈ ĐỌC VÀ GHI, KHÔNG đổi cách đánh của HLM36.**

## Vì sao
Người dùng (20/12): "cần làm tool sẵn kiểu phân tích mang pet gì, để tính toán, cùng với tool phân tích địch còn gì, bao nhiêu item, bao nhiêu tốc…"; "phải có cả phân tích dự đoán hướng, địch đang còn bao nhiêu item, còn Kim không"; số phản xạ 0,15 s là số tạm, sau này đánh rank phải cập nhật theo trận thật. Các bước 3, 4, 5 đều cần cái sổ này làm đầu vào.

## Đọc trước
1. `tai_lieu/thiet_ke/thao_luan_slide_20261220.md` mục 5 (bản chốt) và `ke_hoach_pro_v2.md`.
2. `tai_lieu/thiet_ke/pro_nen_tang.md` mục C1 (bảng sổ địch từng món), C2, C4 (đồng hồ), F2 (hồ sơ đối thủ); `pro_tan_cong.md` mục C3 (cách đo phản xạ), C7 (sổ dùng để làm gì). Chỗ nào khác bản chốt thì theo bản chốt (không làm bot "giả người", rank không có khiên tự động, hết giờ là hoà).
3. `bo_nho/TOAN_BO.md`, `bo_nho/NHAN_VAT.md`, `do_dac/SO_DO.md` (mục có khiên, pet, Lò xo, bẫy), đầu file `do_dac/ghi.py` (khoá `tho_*` của bản ghi), `../PETS.md`, `../ITEMS.md`, `../BOTS.md`.
4. `CHOT.md` mục 4, 8, 11.

## Làm gì
Một module dùng chung ở `mon/so_dich.py` (2 não đều gọi được), nhận dữ liệu TỪNG NHỊP (để sau này gắn vào vòng chơi thật không phải viết lại), cho mỗi người khác trong trận giữ một "sổ":
1. **Pet:** mang pet gì (nhận ra Thủy Long), đã cứu mấy lần, còn tối đa mấy lượt.
2. **Đồ cứu:** Kim đã dùng / còn tối đa; khiên bấm tay (Khiên, Khiên đội) đã dùng / còn tối đa; khiên tự động (chỉ có khi đánh máy; chế độ rank thì coi là 0). Có cờ **"hết hẳn đồ cứu"** theo định nghĩa ở C1.
3. **Đồ đánh / chạy:** Lò xo, Đinh, Phi tiêu, Bóng điều khiển, Bẫy chuột… đã thấy dùng mấy lần (đếm bằng dấu để lại; cái nào không có dấu thì ghi rõ "không đọc được").
4. **Chỉ số:** tốc hiện tại, tầm bom (đọc thẳng nếu có, không thì học từ tia thật như đang làm với máy), số bom tối đa đã thấy cùng lúc, đang cưỡi thú không.
5. **Đồng hồ:** khiên của từng người còn bao nhiêu giây (cả của mình), bất tử sau thoát nhốt, Sâm / Superman nếu đọc được.
6. **Hồ sơ phản xạ và thói quen** (ghi, chưa dùng): mỗi lần có bom / tia "bất ngờ" xuất hiện gần họ, đo bao lâu sau họ đổi hướng, rẽ phía nào, bị ép thì chạy về đâu, bật khiên / dùng Kim sau bao lâu. Cộng dồn theo TÊN đối thủ qua nhiều trận vào `nao_pro/ho_so/<ten>.json`.
7. Mỗi mục kèm **độ chắc**: `doc_thang` / `dem_duoc` / `gia_dinh` (chưa chắc thì giả định họ CÒN ĐỦ, cho an toàn).
8. Thông số (số tối đa mỗi món, chế độ `may` / `rank`, ngưỡng) để ở JSON cạnh script, không gán cứng.

Kèm:
- `mon/kiem_so_dich.py`: chạy sổ trên một hay nhiều bản ghi, in bảng dễ đọc cho từng người + đối chiếu với sự thật đã biết (xem "Kiểm").
- `tai_lieu/ban_giao/so_dich.md`: ngắn: đọc được gì, đếm bằng dấu gì, cái gì KHÔNG đọc được, cách gọi, số kiểm.

## Không đụng
- KHÔNG sửa file có sẵn (nhất là `nao_pro/*.py`, `mon/vong.py`, `mon/don_no.py`, `san_boss/`). Chỉ THÊM file mới nêu trên. Chưa gắn vào vòng chơi thật.
- KHÔNG chạy game, không mở game, không gửi phím / chuột, không đọc bộ nhớ game đang chạy (4 game đang mở: 3 nick cày vàng + HLM36). Chỉ đọc file bản ghi.
- **KHÔNG dùng gì của 3 nick cày vàng** (người dùng 20/12 ~09:10: "chúng không liên quan, tập chung test gì chỉ trên 2 nick HLM và xyztt thôi"): không đọc bản ghi `san_boss/ban_ghi/`, không đụng tiến trình cày. Chỉ dùng bản ghi của HLM36 (sau này thêm xyztt).
- Lệnh nặng chạy qua `do_dac/nang.sh` (hạ ưu tiên) để không làm chậm game đang cày. Python: `~/SacNuocAutoClick/.venv/bin/python`.
- Không commit git, không tạo `.bak`. Bộ nhớ game chỉ đọc; không ghi mật khẩu vào đâu.

## Kiểm (bằng bản ghi có sẵn, không đánh trận mới)
- 6 trận HLM36 đấu 4 máy: `20261219_232433`, `232748`, `20261220_060434`, `060749` + 2 trận lô 6 (agent cũ sắp đánh).
- Phần "nhìn NGƯỜI KHÁC dùng đồ" (khiên bấm tay, Kim, Lò xo của đối thủ là người) chưa có bản ghi để kiểm: để tới khi HLM36 đấu xyztt (sau bước 4) mới kiểm, lúc đó so sổ của nick này với log tự bấm của nick kia.

## Số phải đạt (ghi trước khi code)
| Việc | Đạt khi |
|---|---|
| Khiên của máy (khiên tự động bật lúc sắp dính) trong các trận HLM36 | bắt được ≥ 95 % số lần, lệch giờ ≤ 0,10 s, báo nhầm ≤ 5 % (đối chiếu với các lần Codex đã đếm ở lô 4, 5). Khiên bấm tay của người: HOÃN tới khi có trận HLM36 đấu xyztt |
| Thoát nhốt của máy trong 6 trận HLM36 | mỗi lần thoát được xếp loại (Kim / khiên tự động / khác); số Kim đếm cho mỗi máy không vượt 3; máy đã dùng đủ 3 Kim thì cờ "hết Kim" bật đúng lúc |
| Sổ của CHÍNH MÌNH (chạy sổ lên HLM36 như một "địch", so với log bấm món thật của HLM36) | Kim, Khiên, Khiên đội, Lò xo: đếm đúng 100 % trong 6 trận |
| Tốc, tầm bom | tốc khớp số đọc thẳng; tầm bom sau lần nổ đầu sai ≤ 1 ô so với tia thật |
| Pet | nhận ra Thủy Long của HLM36; đếm đúng số lần pet cứu của HLM36 |
| Hồ sơ phản xạ | ra được phân bố cho từng máy (chỉ để kiểm cách đo chạy được; KHÔNG dùng số của máy cho người) |
| Thời gian | trung bình ≤ 0,2 ms mỗi nhịp, p99 ≤ 1 ms (đo trên bản ghi) |
| Trung thực | bảng "không đọc được / chỉ giả định" đầy đủ, không đoán bừa cho đẹp |

Việc nào không đạt vì bộ nhớ / bản ghi KHÔNG CÓ dữ liệu thì ghi rõ thiếu gì và cần ghi thêm khoá nào, không cố làm cho ra số.

## Báo lại (ngắn)
File đã thêm; bảng "số phải đạt" với số thật từng dòng; danh sách đọc thẳng / đếm được / không đọc được; điều chưa chắc; đề xuất khoá cần ghi thêm trong bản ghi (nếu có).
